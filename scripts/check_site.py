#!/usr/bin/env python3
"""Validate content and build the site the way Cloudflare Pages does.

Usage:
    .venv/bin/python scripts/check_site.py                  # check everything
    .venv/bin/python scripts/check_site.py --strict FILE..  # new/edited content: warnings fail too

Checks:
  * article frontmatter: required fields, known Category, known CTA_Target tokens,
    ISO Date, unique slugs, SEO_Title <= 60 chars, Summary present (warning)
  * {filename}/... links point at files that exist
  * llms-full.txt is built and contains every LLMS_FULL_SLUGS page, each listed in llms.txt
  * category_hubs.json: an entry for every category, reading-path slugs are live articles
  * production build (publishconf.py) succeeds with no Pelican WARNING/ERROR
  * root-relative links in content and _redirects targets resolve in the built output

Exit code 0 = clean, 1 = errors (or warnings under --strict for the named files).
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import re
import runpy
import subprocess
import sys
import tempfile
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CONTENT = ROOT / "content"

REQUIRED = ["Title", "Category", "Tags", "CTA_Target", "Date"]
CATEGORIES = {"Researchers", "TTOs", "Engineering", "Ecosystem", "Insights", "Grants & Funding"}
CTA_TOKENS = {"PI", "TTO", "Engineering", "Ecosystem"}  # the /resources/ filter buttons
SEO_TITLE_MAX = 60
SUMMARY_MAX = 160  # longer meta descriptions are truncated with '...' in the template and SERPs

FILENAME_LINK = re.compile(r"\{filename\}(/[^)\s#\"']+)")
ROOT_LINK = re.compile(r"\]\((/[^)\s#]*)")


def slugify(title: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", title.lower()).strip("-")


def frontmatter(path: Path) -> dict[str, str]:
    meta = {}
    for line in path.read_text(encoding="utf-8").splitlines():
        if not line.strip():
            break
        m = re.match(r"^([A-Za-z_]+):\s*(.*)$", line)
        if not m:
            break
        meta[m.group(1)] = m.group(2).strip()
    return meta


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("files", nargs="*", help="content files to check strictly (warnings become errors)")
    ap.add_argument("--strict", action="store_true", help="treat warnings on the named files as errors")
    ap.add_argument("--no-build", action="store_true", help="skip the Pelican build")
    args = ap.parse_args()

    strict_files = {Path(f).resolve() for f in args.files}
    errors: list[str] = []
    warnings: defaultdict[Path, list[str]] = defaultdict(list)

    def warn(path: Path, msg: str) -> None:
        if args.strict and (not strict_files or path.resolve() in strict_files):
            errors.append(f"{path.relative_to(ROOT)}: {msg}")
        else:
            warnings[path].append(msg)

    articles = sorted(CONTENT.glob("*.md"))
    pages = sorted((CONTENT / "pages").glob("*.md"))
    slugs: dict[str, Path] = {}
    root_links: list[tuple[Path, str]] = []

    for path in articles + pages:
        rel = path.relative_to(ROOT)
        text = path.read_text(encoding="utf-8")
        meta = frontmatter(path)
        is_page = path.parent.name == "pages"

        if not is_page:
            for field in REQUIRED:
                if not meta.get(field):
                    errors.append(f"{rel}: missing required field '{field}'")
            cat = meta.get("Category")
            if cat and cat not in CATEGORIES:
                errors.append(f"{rel}: unknown Category '{cat}' (allowed: {', '.join(sorted(CATEGORIES))})")
            for tok in filter(None, (t.strip() for t in meta.get("CTA_Target", "").split(","))):
                if tok not in CTA_TOKENS:
                    warn(path, f"CTA_Target '{tok}' has no /resources/ filter (use {', '.join(sorted(CTA_TOKENS))})")
            if meta.get("Date"):
                try:
                    dt.date.fromisoformat(meta["Date"][:10])
                except ValueError:
                    errors.append(f"{rel}: Date '{meta['Date']}' is not ISO (YYYY-MM-DD)")
            if not meta.get("Summary"):
                warn(path, "missing Summary (used for meta description)")
            if not meta.get("SEO_Title"):
                warn(path, "missing SEO_Title")

        if len(meta.get("SEO_Title", "")) > SEO_TITLE_MAX:
            warn(path, f"SEO_Title is {len(meta['SEO_Title'])} chars (> {SEO_TITLE_MAX})")
        if len(meta.get("Summary", "")) > SUMMARY_MAX:
            warn(path, f"Summary is {len(meta['Summary'])} chars (> {SUMMARY_MAX}); it is cut off as meta description")

        slug = meta.get("slug") or meta.get("Slug") or slugify(meta.get("Title", path.stem))
        if slug in slugs:
            errors.append(f"{rel}: slug '{slug}' already used by {slugs[slug].relative_to(ROOT)}")
        slugs[slug] = path

        for target in FILENAME_LINK.findall(text):
            if not (CONTENT / target.lstrip("/")).exists():
                errors.append(f"{rel}: broken link {{filename}}{target}")
        root_links += [(path, link) for link in ROOT_LINK.findall(text)]

    hubs = {k: v for k, v in json.loads((ROOT / "category_hubs.json").read_text(encoding="utf-8")).items()
            if not k.startswith("_")}
    for cat in sorted(CATEGORIES - hubs.keys()):
        errors.append(f"category_hubs.json: no entry for category '{cat}'")
    for cat, hub in hubs.items():
        for step in hub.get("reading_path", []):
            if step["slug"] not in slugs or slugs[step["slug"]].parent.name == "pages":
                errors.append(f"category_hubs.json: {cat} reading_path slug '{step['slug']}' is not a live article")
        for field in ("seo_title", "description"):
            if field not in hub:
                errors.append(f"category_hubs.json: {cat} is missing '{field}'")
        if len(hub.get("description", "")) > SUMMARY_MAX:
            warn(ROOT / "category_hubs.json", f"{cat} description is {len(hub['description'])} chars (> {SUMMARY_MAX})")

    if not args.no_build:
        python = ROOT / ".venv" / "bin" / "python"
        if not python.exists():
            python = Path(sys.executable)
        with tempfile.TemporaryDirectory() as out:
            proc = subprocess.run(
                [str(python), "-m", "pelican", "content", "-s", "publishconf.py", "-o", out],
                cwd=ROOT, capture_output=True, text=True,
            )
            log = proc.stdout + proc.stderr
            if proc.returncode != 0:
                errors.append(f"pelican build failed:\n{log}")
            for line in log.splitlines():
                if re.search(r"\b(WARNING|ERROR|CRITICAL)\b", line):
                    errors.append(f"pelican: {line.strip()}")

            outdir = Path(out)

            def resolves(url: str) -> bool:
                p = outdir / url.split("?")[0].lstrip("/")
                return p.is_file() or (p / "index.html").is_file()

            for path, link in root_links:
                if not resolves(link):
                    errors.append(f"{path.relative_to(ROOT)}: link {link} does not exist in the build")
            conf = runpy.run_path(str(ROOT / "pelicanconf.py"))
            llms = (CONTENT / "extra" / "llms.txt").read_text(encoding="utf-8")
            full = outdir / "llms-full.txt"
            full_text = full.read_text(encoding="utf-8") if full.is_file() else ""
            if not full_text:
                errors.append("llms-full.txt was not generated (plugins/llms_full.py)")
            for slug in conf.get("LLMS_FULL_SLUGS", []):
                if f"/{slug}/" not in llms:
                    errors.append(f"LLMS_FULL_SLUGS: '{slug}' is not listed in content/extra/llms.txt")
                if full_text and f"/{slug}/" not in full_text:
                    errors.append(f"llms-full.txt: missing '{slug}'")
            redirects = CONTENT / "extra" / "_redirects"
            for n, line in enumerate(redirects.read_text().splitlines(), 1):
                parts = line.split()
                if len(parts) >= 2 and not line.lstrip().startswith("#"):
                    if parts[1].startswith("/") and not resolves(parts[1]):
                        errors.append(f"_redirects:{n}: target {parts[1]} does not exist in the build")
                    # "/x /x/ 301" only canonicalises the slashless URL; it can't shadow /x/.
                    trailing_slash = parts[1] == parts[0].rstrip("/") + "/" != parts[0]
                    if resolves(parts[0]) and parts[0] != "/" and not trailing_slash:
                        errors.append(f"_redirects:{n}: source {parts[0]} is a live page (redirect would shadow it)")

    n_warn = sum(len(v) for v in warnings.values())
    if warnings:
        print(f"Warnings ({n_warn} across {len(warnings)} files):")
        for path, msgs in sorted(warnings.items()):
            for msg in msgs:
                print(f"  {path.relative_to(ROOT)}: {msg}")
    if errors:
        print(f"\nErrors ({len(errors)}):")
        for e in errors:
            print(f"  {e}")
        return 1
    print(f"\nOK: {len(articles)} articles, {len(pages)} pages checked" + ("" if args.no_build else ", production build clean"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
