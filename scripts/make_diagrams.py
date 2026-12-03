#!/usr/bin/env python3
"""Generate the pillar diagrams (SVG for the article body, PNG for Article schema / og:image).

Usage:
    .venv/bin/python scripts/make_diagrams.py          # write SVGs and render PNGs
    .venv/bin/python scripts/make_diagrams.py --svg    # SVGs only (no Playwright needed)

Output: content/images/diagrams/<name>.svg and .png (1200x675). Both are committed;
Cloudflare does not run this script. PNG rendering needs Python Playwright with Chromium
(not in requirements.txt; install it in any venv you like).

Every number in a diagram must come from the article it illustrates.
"""
from __future__ import annotations

import argparse
import math
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "content" / "images" / "diagrams"

W, H = 1200, 675
SLATE9, SLATE6, SLATE4, SLATE2, SLATE50 = "#0f172a", "#475569", "#94a3b8", "#e2e8f0", "#f8fafc"
CYAN, INDIGO, EMERALD = "#0891b2", "#4f46e5", "#059669"
FONT = "Inter, 'Helvetica Neue', Arial, sans-serif"
MONO = "'JetBrains Mono', 'DejaVu Sans Mono', Menlo, monospace"


class Svg:
    def __init__(self, title: str, eyebrow: str):
        self.parts: list[str] = []
        self.title = title
        self.rect(0, 0, W, H, fill=SLATE50, stroke="none")
        self.text(60, 70, eyebrow.upper(), size=16, fill=CYAN, font=MONO, weight=700)
        self.text(60, 112, title, size=34, fill=SLATE9, weight=800)
        self.line(60, 136, W - 60, 136, stroke=SLATE2, width=2)
        self.text(W - 60, H - 28, "venturi-labs.eu", size=14, fill=SLATE4, font=MONO, anchor="end")

    def rect(self, x, y, w, h, fill="none", stroke=SLATE6, width=2, rx=4, dash=None):
        d = f' stroke-dasharray="{dash}"' if dash else ""
        self.parts.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="{width}"{d}/>')

    def line(self, x1, y1, x2, y2, stroke=SLATE6, width=2, dash=None, arrow=False):
        d = f' stroke-dasharray="{dash}"' if dash else ""
        m = ' marker-end="url(#arrow)"' if arrow else ""
        self.parts.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{stroke}" stroke-width="{width}"{d}{m}/>')

    def text(self, x, y, s, size=18, fill=SLATE9, weight=400, font=FONT, anchor="start"):
        self.parts.append(
            f'<text x="{x}" y="{y}" font-family="{escape(font, quote=True)}" font-size="{size}" font-weight="{weight}" '
            f'fill="{fill}" text-anchor="{anchor}">{escape(s)}</text>'
        )

    def lines(self, x, y, rows, size=16, fill=SLATE6, gap=None, **kw):
        for i, r in enumerate(rows):
            self.text(x, y + i * (gap or size * 1.4), r, size=size, fill=fill, **kw)

    def box(self, x, y, w, h, head, rows=(), color=SLATE6, fill="#ffffff", head_size=18, row_size=15):
        self.rect(x, y, w, h, fill=fill, stroke=color)
        self.text(x + 16, y + 30, head, size=head_size, fill=color if color != SLATE6 else SLATE9, weight=700)
        self.lines(x + 16, y + 56, rows, size=row_size)

    def render(self) -> str:
        return (
            f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" '
            f'aria-label="{escape(self.title, quote=True)}"><title>{escape(self.title)}</title>'
            f'<defs><marker id="arrow" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">'
            f'<path d="M0,0 L10,5 L0,10 z" fill="{SLATE6}"/></marker></defs>'
            + "".join(self.parts) + "</svg>\n"
        )


def niche_economics() -> Svg:
    # Numbers from economics-commercializing-niche-scientific-instrument.md (NRE table).
    s = Svg("€250,000 of engineering, spread over the units sold", "Niche instrument economics")
    rows = [("10,000 units", 25, "€25 per unit"), ("120 units (30/yr × 4)", 2083, "≈ €2,080 per unit"), ("40 units", 6250, "€6,250 per unit")]
    x0, bar_max, y = 330, 700, 200
    s.text(60, 180, "Lifetime units sold", size=15, fill=SLATE6, font=MONO)
    s.text(x0, 180, "NRE carried by each unit (log scale)", size=15, fill=SLATE6, font=MONO)
    lo, hi = math.log10(10), math.log10(10000)
    for label, v, val in rows:
        w = max(6, bar_max * (math.log10(v) - lo) / (hi - lo))
        color = SLATE4 if v < 100 else CYAN
        s.text(60, y + 42, label, size=20, weight=700)
        s.rect(x0, y + 12, w, 48, fill=color, stroke="none", rx=2)
        s.text(x0 + w + 16, y + 44, val, size=20, fill=SLATE9, weight=700)
        y += 110
    for tick in (10, 100, 1000, 10000):
        tx = x0 + bar_max * (math.log10(tick) - lo) / (hi - lo)
        s.line(tx, 520, tx, 532, stroke=SLATE4)
        s.text(tx, 552, f"€{tick:,}", size=13, fill=SLATE4, font=MONO, anchor="middle")
    s.line(x0, 520, x0 + bar_max, 520, stroke=SLATE4)
    s.text(60, 610, "Before parts, assembly, calibration and warranty. Low volume makes every euro of engineering count.", size=18, fill=SLATE6)
    return s


def ce_marking() -> Svg:
    # Directives and standards named in ce-marking-requirements.md.
    s = Svg("CE marking route for a laboratory instrument", "CE marking")
    cols = [
        ("Low Voltage Directive", "2014/35/EU", "EN 61010-1", "Electrical safety"),
        ("EMC Directive", "2014/30/EU", "EN 61326-1", "Emissions and immunity"),
        ("RoHS Directive", "2011/65/EU", "EN IEC 63000", "Restricted substances"),
    ]
    y = 180
    for i, (name, ref, std, what) in enumerate(cols):
        yy = y + i * 140
        s.box(60, yy, 330, 110, name, [ref, what], color=INDIGO)
        s.line(390, yy + 55, 470, yy + 55, arrow=True)
        s.box(470, yy, 230, 110, std, ["Harmonised standard", "(presumption of conformity)"], color=SLATE6)
        s.line(700, yy + 55, 790, 375 if i != 1 else 355, arrow=True)
    s.box(790, 300, 160, 110, "Technical file", ["Risk assessment,", "test reports, BOM"], color=SLATE6, row_size=14)
    s.line(950, 355, 990, 355, arrow=True)
    s.rect(990, 300, 150, 110, fill="#ffffff", stroke=CYAN, width=3)
    s.text(1065, 340, "EU DoC", size=20, fill=CYAN, weight=800, anchor="middle")
    s.text(1065, 370, "+ CE mark", size=20, fill=CYAN, weight=800, anchor="middle")
    s.text(1065, 395, "on the product", size=13, fill=SLATE6, anchor="middle")
    s.text(60, 630, "Self-declared by the manufacturer for most lab equipment: design to the standards from the first prototype.", size=18, fill=SLATE6)
    return s


def big_science() -> Svg:
    # Two-layer split from best-practices-custom-instrument-prototyping-big-science.md.
    s = Svg("Standard core, per-facility adapter", "Big Science instrument prototyping")
    s.rect(60, 175, 1080, 150, fill="#ecfeff", stroke=CYAN, dash="8 6")
    s.text(80, 208, "APPLICATION ADAPTER  ·  configured per customer", size=15, fill=CYAN, font=MONO, weight=700)
    for i, (h, r) in enumerate([("Chamber flange", ["mates to the facility"]), ("Payload optics", ["wavelength-specific"]), ("EPICS / TANGO map", ["thin layer on the HAL"])]):
        s.box(80 + i * 355, 225, 330, 80, h, r, color=CYAN, row_size=14)
    for x in (245, 600, 955):
        s.line(x, 325, x, 380, arrow=True, dash="6 6")
    s.rect(60, 385, 1080, 190, fill="#ffffff", stroke=SLATE6)
    s.text(80, 418, "STANDARD CORE  ·  frozen after unit two, never redesigned", size=15, fill=SLATE6, font=MONO, weight=700)
    core = [("Power & interlocks", ["backplane"]), ("Timing & DAQ", ["TTL / NIM / White Rabbit"]), ("HAL", ["one Python API"]), ("Thermal", ["management"]), ("Rack enclosure", ["EN 61010-1 / 61326-1"])]
    for i, (h, r) in enumerate(core):
        s.box(80 + i * 212, 440, 196, 110, h, r, color=SLATE6, head_size=16, row_size=13)
    s.text(60, 625, "Reuse the core across facilities; sell options with part numbers instead of new engineering hours.", size=18, fill=SLATE6)
    return s


def funding() -> Svg:
    # Schemes and figures from funding-deep-tech-non-dilutive-grants.md (table, checked 2026-12-02).
    s = Svg("Non-dilutive funding by technology readiness", "Deep-tech hardware funding in Europe")
    x0, x1 = 200, 1140
    def tx(trl): return x0 + (trl - 3) * (x1 - x0) / 6
    for t in range(3, 10):
        s.line(tx(t), 170, tx(t), 560, stroke=SLATE2)
        s.text(tx(t), 590, f"TRL {t}", size=15, fill=SLATE6, font=MONO, anchor="middle")
    bars = [
        ("NWO Take-off 1", 3, 4, "€30–60k subsidy, ≤ 6 months", EMERALD),
        ("Eurostars", 4, 7, "NL share ≤ €500k, ≤ 36 months, consortium", INDIGO),
        ("EIC Transition", 4, 6, "grant ≤ €2.5M, builds on EU-funded results", INDIGO),
        ("EIC Accelerator", 6, 8, "grant ≤ €2.5M + €1–10M equity", CYAN),
        ("WBSO (NL)", 3, 9, "R&D wage-tax credit, throughout", SLATE4),
    ]
    for i, (name, a, b, note, color) in enumerate(bars):
        y = 185 + i * 74
        s.text(60, y + 30, name, size=17, weight=700)
        bw = tx(b) - tx(a)
        s.rect(tx(a), y + 6, bw, 38, fill=color, stroke="none", rx=3)
        if len(note) * 8.6 + 24 < bw:  # label fits inside the bar
            s.text(tx(a) + 12, y + 31, note, size=15, fill="#ffffff" if color != SLATE4 else SLATE9, weight=700)
        else:
            s.text(tx(b) + 12, y + 31, note, size=15, fill=SLATE9, weight=700)
    s.text(60, 635, "Check each call before applying: budgets and conditions change between rounds.", size=18, fill=SLATE6)
    return s


def carve_out() -> Svg:
    # Routes from the decision table in asset-carveout-vs-spinoff.md.
    s = Svg("Three routes from university IP to a product", "Alternatives to university spin-offs")
    s.rect(60, 300, 200, 110, fill="#ffffff", stroke=SLATE9)
    s.text(160, 345, "University IP", size=20, weight=800, anchor="middle")
    s.text(160, 372, "+ bench prototype", size=15, fill=SLATE6, anchor="middle")
    routes = [
        ("Licence", "Established company", ["Has supply chain, QA and sales", "Risk: never fits their roadmap"], SLATE6),
        ("Spin-off", "New company + investors", ["Fits venture-scale markets", "Risk: PI becomes CEO; VC math"], INDIGO),
        ("Asset carve-out", "Execution partner", ["Fits tens of units a year", "PI stays in research; royalties"], CYAN),
    ]
    for i, (route, who, rows, color) in enumerate(routes):
        y = 170 + i * 150
        s.line(260, 355, 520, y + 55, arrow=True, stroke=color)
        s.text(330, (y + 40, y + 20, y + 85)[i], route, size=17, fill=color, weight=700)
        s.box(530, y, 610, 115, who, rows, color=color, head_size=20, row_size=16)
    s.text(60, 635, "Choose by market size and by who will carry engineering, certification and support.", size=18, fill=SLATE6)
    return s


def hal_stack() -> Svg:
    # Architecture from labview-to-python.md and the HAL article.
    s = Svg("Instrument software on a hardware abstraction layer", "LabVIEW to Python")
    layers = [
        ("User interface", "PyQt / PySide: plots, controls, operator workflow", SLATE6),
        ("Application logic", "measurement sequences, data logging, alarms, reports", SLATE6),
        ("Hardware abstraction layer", "one stable Python API per device type: Camera, Stage, DAQ", INDIGO),
    ]
    y = 165
    for name, desc, color in layers:
        s.rect(60, y, 760, 78, fill="#ffffff" if color == SLATE6 else "#eef2ff", stroke=color, width=2 if color == SLATE6 else 3)
        s.text(80, y + 32, name, size=20, weight=700, fill=SLATE9 if color == SLATE6 else INDIGO)
        s.text(80, y + 58, desc, size=15, fill=SLATE6)
        y += 92
    drivers = ["Camera driver", "Stage driver", "DAQ driver"]
    for i, d in enumerate(drivers):
        x = 60 + i * 260
        s.line(x + 120, 431, x + 120, 447, arrow=True)
        s.box(x, 450, 240, 70, d, ["PyVISA, vendor SDK"], color=SLATE6, head_size=16, row_size=13)
        s.rect(x, 545, 240, 44, fill=SLATE2, stroke="none")
        s.text(x + 120, 573, ["sCMOS camera", "motorised stage", "DAQ board"][i], size=15, fill=SLATE6, font=MONO, anchor="middle")
    s.rect(870, 450, 270, 139, fill="#ecfeff", stroke=CYAN, dash="8 6")
    s.text(890, 485, "Part discontinued?", size=17, fill=CYAN, weight=700)
    s.lines(890, 515, ["Write one new driver that", "meets the HAL contract.", "UI and logic stay unchanged."], size=15)
    s.line(820, 485, 868, 485, arrow=True, stroke=CYAN, dash="6 6")
    s.text(60, 635, "Plain-text Python under Git: reviewable, testable and supportable for a fleet of instruments.", size=18, fill=SLATE6)
    return s


DIAGRAMS = {
    "niche-instrument-nre-per-unit": niche_economics,
    "ce-marking-route-lab-instrument": ce_marking,
    "big-science-core-and-adapter": big_science,
    "deep-tech-funding-by-trl": funding,
    "university-ip-routes-carve-out": carve_out,
    "instrument-software-hal-stack": hal_stack,
}


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--svg", action="store_true", help="write SVGs only")
    args = ap.parse_args()
    OUT.mkdir(parents=True, exist_ok=True)
    for name, fn in DIAGRAMS.items():
        (OUT / f"{name}.svg").write_text(fn().render(), encoding="utf-8")
    if args.svg:
        return 0
    from playwright.sync_api import sync_playwright
    with sync_playwright() as pw:
        browser = pw.chromium.launch()
        page = browser.new_page(viewport={"width": W, "height": H})
        for name in DIAGRAMS:
            page.goto((OUT / f"{name}.svg").as_uri())
            page.screenshot(path=str(OUT / f"{name}.png"))
        browser.close()
    print(f"wrote {len(DIAGRAMS)} diagrams to {OUT.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
