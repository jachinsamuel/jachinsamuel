#!/usr/bin/env python3
"""
Render a sleek horizontal Monthly Contribution Velocity & Telemetry card (stats.svg, 860 x 192)
from data/contributions.json. Replaces the old oversized 840x880 card so it pairs harmoniously
right underneath the 860px contribution heatmap.
"""
import datetime
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "..", "data", "contributions.json")
OUT = sys.argv[2] if len(sys.argv) > 2 else os.path.join(HERE, "..", "stats.svg")

W, H = 860, 192
BG_TOP = "#0a1529"
BG_BOT = "#050b14"
TILE = "#071122"
FRAME = "#1b2f52"
MUTED = "#7c93b5"
DIM = "#64748b"
INK = "#f1f5f9"
CYAN = "#38bdf8"
BLUE = "#1d4ed8"
ICE = "#bae6fd"

MONO = 'font-family="ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace"'
SANS = "font-family=\"ui-sans-serif, -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif\""


def short(d):
    dt = datetime.date.fromisoformat(d)
    return f"{dt.strftime('%b')} {dt.day}"


def main():
    data = json.load(open(SRC, encoding="utf-8"))
    monthly = data["monthly"][-12:]  # Clean 12-month window
    n_days = len(data["days"])
    best = data["best_day"]
    active = data["active_days"]
    avg = data["avg_per_active_day"]
    peak = max((m["total"] for m in monthly), default=1) or 1

    css = (
        "@keyframes grow{to{transform:scaleY(1)}}"
        ".bar{transform-box:fill-box;transform-origin:bottom;transform:scaleY(0);animation:grow 0.65s cubic-bezier(.2,.8,.2,1) both}"
        "@media (prefers-reduced-motion: reduce){.bar{transform:none!important;animation:none!important}}"
    )

    parts = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">',
        f"<style>{css}</style>",
        '<defs>'
        f'<linearGradient id="st-bg" x1="0" y1="0" x2="0" y2="1">'
        f'<stop offset="0" stop-color="{BG_TOP}"/><stop offset="1" stop-color="{BG_BOT}"/></linearGradient>'
        '<linearGradient id="st-bar" x1="0" y1="0" x2="0" y2="1">'
        '<stop offset="0%" stop-color="#3b82f6"/><stop offset="100%" stop-color="#1e3a8a"/></linearGradient>'
        '<linearGradient id="st-peak" x1="0" y1="0" x2="0" y2="1">'
        '<stop offset="0%" stop-color="#7dd3fc"/><stop offset="100%" stop-color="#0284c7"/></linearGradient>'
        '</defs>',
        f'<rect width="{W}" height="{H}" rx="12" fill="url(#st-bg)"/>',
        f'<rect x="0.5" y="0.5" width="{W-1}" height="{H-1}" rx="11.5" fill="none" stroke="{FRAME}"/>',
        # Left header
        f'<text x="24" y="30" fill="{MUTED}" font-size="10.5" font-weight="700" letter-spacing="1.1" {MONO}>'
        f'MONTHLY VELOCITY &#183; <tspan fill="{CYAN}">12 MONTHS</tspan></text>',
    ]

    # Plot area (left ~560px)
    pl, pr = 24, 592
    pt, pb = 54, 152
    # Subtle horizontal gridlines
    for frac in (0.0, 0.5, 1.0):
        gy = pb - (pb - pt) * frac
        parts.append(f'<line x1="{pl}" y1="{gy:.1f}" x2="{pr}" y2="{gy:.1f}" stroke="{FRAME}" stroke-opacity="0.45" stroke-dasharray="2,4"/>')

    slot = (pr - pl) / len(monthly)
    bar_w = slot * 0.56
    for i, m in enumerate(monthly):
        bh = max(3, (pb - pt) * m["total"] / peak) if m["total"] > 0 else 2
        bx = pl + i * slot + (slot - bar_w) / 2
        is_peak = m["total"] == peak and peak > 0
        fill = "url(#st-peak)" if is_peak else ("url(#st-bar)" if m["total"] > 0 else "#10203b")
        delay = 0.08 + i * 0.045
        parts.append(
            f'<rect class="bar" x="{bx:.1f}" y="{pb - bh:.1f}" width="{bar_w:.1f}" height="{bh:.1f}" '
            f'rx="3.5" fill="{fill}" style="animation-delay:{delay:.2f}s">'
            f'<title>{m["month"]}: {m["total"]} contributions</title></rect>'
        )
        mon = datetime.date.fromisoformat(m["month"] + "-01").strftime("%b")
        parts.append(
            f'<text x="{bx + bar_w/2:.1f}" y="172" fill="{INK if is_peak else DIM}" '
            f'font-size="9.5" text-anchor="middle" {MONO}>{mon}</text>'
        )
        if is_peak:
            parts.append(
                f'<text x="{bx + bar_w/2:.1f}" y="{pb - bh - 7:.1f}" fill="{ICE}" '
                f'font-size="9.5" font-weight="700" text-anchor="middle" {MONO}>{peak:,}</text>'
            )

    # Vertical divider separating chart & summary tiles
    parts.append(f'<line x1="612" y1="22" x2="612" y2="{H-22}" stroke="{FRAME}" stroke-opacity="0.7"/>')

    # 3 crisp stacked telemetry tiles on right (x=632..836)
    tiles = [
        ("ACTIVE DAYS", f"{active}", f"/ {n_days} ({active / n_days:.0%})", CYAN),
        ("AVG / ACTIVE DAY", f"{avg:.1f}", "contributions", "#60a5fa"),
        ("PEAK DAY", f"{best['count']}", f"on {short(best['date'])}", ICE),
    ]
    ty = 22
    for label, val, note, accent in tiles:
        parts.append(
            f'<rect x="632" y="{ty}" width="204" height="44" rx="8" fill="{TILE}" stroke="{FRAME}" stroke-opacity="0.8"/>'
            f'<text x="646" y="{ty + 17}" fill="{DIM}" font-size="8.8" font-weight="600" letter-spacing="0.8" {MONO}>{label}</text>'
            f'<text x="646" y="{ty + 35}" fill="{INK}" font-size="16" font-weight="700" {SANS}>{val}</text>'
            f'<text x="822" y="{ty + 34}" fill="{accent}" font-size="10" font-weight="600" text-anchor="end" {MONO}>{note}</text>'
        )
        ty += 52

    parts.append("</svg>")
    svg = "".join(parts)
    with open(OUT, "w", encoding="utf-8") as f:
        f.write(svg)
    print(f"wrote {OUT} ({W}x{H}, {len(svg)/1024:.1f} KB)")


if __name__ == "__main__":
    main()
