"""Write /llms-full.txt at build time: the llms.txt preamble plus the full Markdown of the pillar articles.

Settings (pelicanconf.py):
    LLMS_FULL_SLUGS     ordered list of article slugs to include
    LLMS_FULL_PREAMBLE  path (relative to the content dir) of llms.txt; everything before
                        its "## Guides" heading is reused as the introduction

{filename} and {static} links are rewritten to absolute URLs so the file reads on its own.
"""
from __future__ import annotations

import logging
import os
import re
from pathlib import Path

from pelican import signals

log = logging.getLogger(__name__)
LINK = re.compile(r"\{(filename|static)\}/?([^)\s#\"']+)")
_state: dict = {}


def _collect(generators) -> None:
    for gen in generators:
        if hasattr(gen, "articles"):
            _state["articles"] = list(gen.articles)
            _state["settings"] = gen.settings
        if hasattr(gen, "pages"):
            _state["pages"] = list(gen.pages)


def _write(pelican) -> None:
    settings = _state.get("settings") or pelican.settings
    slugs = settings.get("LLMS_FULL_SLUGS") or []
    if not slugs:
        return
    content = Path(settings["PATH"])
    site = (settings.get("LLMS_FULL_SITEURL") or "https://www.venturi-labs.eu").rstrip("/")
    docs = _state.get("articles", []) + _state.get("pages", [])
    by_source = {os.path.relpath(d.source_path, content).replace(os.sep, "/"): d for d in docs}
    by_slug = {d.slug: d for d in _state.get("articles", [])}

    def absolutise(text: str) -> str:
        def repl(m: re.Match) -> str:
            kind, target = m.groups()
            if kind == "filename" and target in by_source:
                return f"{site}/{by_source[target].url}"
            return f"{site}/{target}"
        return LINK.sub(repl, text)

    preamble = (content / settings.get("LLMS_FULL_PREAMBLE", "extra/llms.txt")).read_text(encoding="utf-8")
    preamble = preamble.split("\n## Guides", 1)[0].rstrip()
    parts = [preamble, "", "This file contains the full text of the guides listed in https://www.venturi-labs.eu/llms.txt.", ""]
    for slug in slugs:
        art = by_slug.get(slug)
        if art is None:
            log.warning("llms_full: no article with slug %r", slug)
            continue
        body = Path(art.source_path).read_text(encoding="utf-8").split("\n\n", 1)[1].strip()
        body = re.sub(r"^(#+) ", lambda m: "#" + m.group(1) + " ", body, flags=re.M)  # demote: article is H2
        updated = getattr(art, "modified", None) or art.date
        parts += [
            "---", "",
            f"## {art.title}", "",
            f"URL: {site}/{art.url}  ",
            f"Updated: {updated.date().isoformat()}", "",
            absolutise(body), "",
        ]
    out = Path(pelican.output_path) / "llms-full.txt"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text("\n".join(parts).rstrip() + "\n", encoding="utf-8")


def register() -> None:
    signals.all_generators_finalized.connect(_collect)
    signals.finalized.connect(_write)
