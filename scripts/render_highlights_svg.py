#!/usr/bin/env python3
"""
Render the live 4-card KPI highlights strip (assets/highlights.svg, 860 x 102)
directly from verified data/contributions.json + verified academic/project records.
Auto-refreshed daily by .github/workflows/update-profile-art.yml.
"""
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "..", "data", "contributions.json")
OUT = os.path.join(HERE, "..", "assets", "highlights.svg")

SANS = "ui-sans-serif, -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif"
MONO = "ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace"


def render():
    data = json.load(open(SRC, encoding="utf-8"))
    total = data["total_contributions"]
    cur = data["current_streak"]["length"]
    lng = data["longest_streak"]["length"]

    cards = [
        ("ACADEMIC STANDING", "8.93", "/ 10.0", "B.Tech CSE · Karunya Institute", "#38bdf8"),
        ("CONTRIBUTIONS (1Y)", f"{total:,}", "", "Verified public GitHub activity", "#60a5fa"),
        ("LONGEST STREAK", f"{lng}", "days", f"Current streak: {cur} days", "#38bdf8"),
        ("SHIPPED SYSTEMS", "1 PyPI", "· 3 Live", "5 featured builds in production", "#7dd3fc"),
    ]

    w, h = 860, 102
    gap = 16
    cw = (w - gap * 3) / 4

    css = (
        "@keyframes hlin{0%{opacity:0;transform:translateY(6px)}100%{opacity:1;transform:translateY(0)}}"
        ".hl-c{opacity:0;animation:hlin 0.42s cubic-bezier(.2,.8,.2,1) both}"
        "@media (prefers-reduced-motion: reduce){.hl-c{opacity:1!important;transform:none!important;animation:none!important}}"
    )
    defs = (
        '<linearGradient id="hl-bg" x1="0" y1="0" x2="0" y2="1">'
        '<stop offset="0%" stop-color="#0b162b"/><stop offset="100%" stop-color="#07101f"/>'
        '</linearGradient>'
    )
    items = []
    for i, (label, big, suffix, sub, accent) in enumerate(cards):
        x = i * (cw + gap)
        delay = 0.07 * i
        big_x = x + 18
        suffix_svg = f'<tspan fill="{accent}" font-size="13" font-weight="600"> {suffix}</tspan>' if suffix else ""
        items.append(
            f'<g class="hl-c" style="animation-delay:{delay:.2f}s">'
            f'<rect x="{x:.1f}" y="0" width="{cw:.1f}" height="{h}" rx="12" fill="url(#hl-bg)"/>'
            f'<rect x="{x+0.5:.1f}" y="0.5" width="{cw-1:.1f}" height="{h-1}" rx="11.5" fill="none" stroke="#1b2f52"/>'
            f'<line x1="{x+18:.1f}" y1="1" x2="{x+64:.1f}" y2="1" stroke="{accent}" stroke-width="1.6" stroke-opacity="0.85"/>'
            f'<text x="{big_x:.1f}" y="27" fill="#7c93b5" font-family="{MONO}" font-size="9.5" font-weight="600" letter-spacing="0.9">{label}</text>'
            f'<text x="{big_x:.1f}" y="61" font-family="{SANS}" font-weight="800">'
            f'<tspan fill="#f1f5f9" font-size="27">{big}</tspan>{suffix_svg}</text>'
            f'<text x="{big_x:.1f}" y="84" fill="#64748b" font-family="{SANS}" font-size="10.8">{sub}</text>'
            f'</g>'
        )

    svg = (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">'
        f'<style>{css}</style><defs>{defs}</defs>{"".join(items)}</svg>'
    )
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w", encoding="utf-8") as f:
        f.write(svg)
    print(f"wrote {OUT} ({w}x{h}, {len(svg)/1024:.1f} KB)")


if __name__ == "__main__":
    render()
