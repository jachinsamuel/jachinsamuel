#!/usr/bin/env python3
"""
Render data/contributions.json as an EXACT 860px-wide GitHub-style contribution
heatmap SVG styled with the Midnight Sapphire design system.
"""
import datetime
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
IN_PATH = os.path.join(HERE, "..", "data", "contributions.json")
OUT_PATH = os.path.join(HERE, "..", "contrib-heatmap.svg")

# Midnight Sapphire palette: obsidian navy -> royal -> electric blue -> sky cyan -> ice
PALETTE = ["#0c182e", "#0e3a75", "#1558b0", "#1d7be6", "#38bdf8", "#bae6fd"]

CANVAS_W = 860
PAD = 22
LEFT_LABEL_W = 28
TOP_LABEL_H = 22
TITLEBAR_H = 34
STATS_H = 62

BG = "#050b14"
BG2 = "#0a1529"
FRAME = "#1b2f52"
MUTED = "#7c93b5"
DIM = "#64748b"
TEXT = "#f1f5f9"
ACCENT = "#38bdf8"
ICE = "#bae6fd"

COL_T = 0.016
ROW_T = 0.038
CELL_DUR = 0.38


def level_for(count):
    if count == 0:
        return 0
    if count <= 5:
        return 1
    if count <= 15:
        return 2
    if count <= 30:
        return 3
    if count <= 50:
        return 4
    return 5


def build_grid(days):
    first = datetime.date.fromisoformat(days[0]["date"])
    lead_pad = (first.weekday() + 1) % 7
    grid = []
    col = [None] * lead_pad
    for d in days:
        date = datetime.date.fromisoformat(d["date"])
        weekday = (date.weekday() + 1) % 7
        while len(col) < weekday:
            col.append(None)
        col.append((d["date"], d["count"], level_for(d["count"])))
        if len(col) == 7:
            grid.append(col)
            col = []
    if col:
        while len(col) < 7:
            col.append(None)
        grid.append(col)
    return grid


def render(data):
    days = data["days"]
    grid = build_grid(days)
    n_cols = len(grid)

    # Fit 53 columns EXACTLY into 860px canvas
    avail_w = CANVAS_W - PAD * 2 - LEFT_LABEL_W
    step = avail_w / n_cols
    gap = 2.8
    cell = step - gap
    art_h = 7 * step
    canvas_h = round(TITLEBAR_H + TOP_LABEL_H + art_h + 26 + STATS_H + 8)

    month_labels = []
    seen = set()
    for ci, column in enumerate(grid):
        for c in column:
            if c is None:
                continue
            dt = datetime.date.fromisoformat(c[0])
            key = (dt.year, dt.month)
            if key not in seen and dt.day <= 7:
                seen.add(key)
                month_labels.append((ci, dt.strftime("%b")))
            break

    css = (
        "@keyframes cell{0%{opacity:0;transform:translateY(-5px)}100%{opacity:1;transform:translateY(0)}}"
        f".c{{opacity:0;animation:cell {CELL_DUR:.2f}s cubic-bezier(.2,.8,.2,1) both}}"
        "@media (prefers-reduced-motion: reduce){.c{opacity:1!important;transform:none!important;animation:none!important}}"
    )
    mono = 'font-family="ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace"'

    parts = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{CANVAS_W}" height="{canvas_h}" '
        f'viewBox="0 0 {CANVAS_W} {canvas_h}" {mono}>',
        f"<style>{css}</style>",
        '<defs><linearGradient id="hbg" x1="0" y1="0" x2="0" y2="1">'
        f'<stop offset="0" stop-color="{BG2}"/><stop offset="1" stop-color="{BG}"/></linearGradient></defs>',
        f'<rect width="{CANVAS_W}" height="{canvas_h}" rx="12" fill="url(#hbg)"/>',
        f'<rect x="0.5" y="0.5" width="{CANVAS_W-1}" height="{canvas_h-1}" rx="11.5" fill="none" stroke="{FRAME}"/>',
        f'<line x1="0" y1="{TITLEBAR_H}" x2="{CANVAS_W}" y2="{TITLEBAR_H}" stroke="{FRAME}" stroke-opacity="0.75"/>',
    ]
    for i, dotcol in enumerate(["#ff5f56", "#ffbd2e", "#27c93f"]):
        parts.append(f'<circle cx="{PAD + i*14}" cy="{TITLEBAR_H/2}" r="4.5" fill="{dotcol}"/>')
    parts.append(
        f'<text x="{CANVAS_W/2}" y="{TITLEBAR_H/2 + 4}" fill="{MUTED}" font-size="11" text-anchor="middle">'
        f'jachin@github: ~/contributions --verified</text>'
    )

    grid_top = TITLEBAR_H + TOP_LABEL_H
    grid_left = PAD + LEFT_LABEL_W

    for ci, label in month_labels:
        x = grid_left + ci * step
        parts.append(f'<text x="{x:.1f}" y="{TITLEBAR_H + 15}" fill="{DIM}" font-size="9.5">{label}</text>')

    for wi, wname in [(1, "Mon"), (3, "Wed"), (5, "Fri")]:
        y = grid_top + wi * step + cell * 0.78
        parts.append(f'<text x="{PAD}" y="{y:.1f}" fill="{DIM}" font-size="9">{wname}</text>')

    for ci, column in enumerate(grid):
        gx = grid_left + ci * step
        for ri, c in enumerate(column):
            if c is None:
                continue
            date_s, count, lvl = c
            gy = grid_top + ri * step
            delay = ci * COL_T + ri * ROW_T
            plural = "s" if count != 1 else ""
            parts.append(
                f'<rect class="c" x="{gx:.1f}" y="{gy:.1f}" width="{cell:.1f}" height="{cell:.1f}" rx="2.4" '
                f'fill="{PALETTE[lvl]}" style="animation-delay:{delay:.3f}s">'
                f'<title>{date_s}: {count} contribution{plural}</title></rect>'
            )

    # Legend right below grid
    leg_y = grid_top + art_h + 7
    lx_start = CANVAS_W - PAD - (len(PALETTE) * 13 + 34)
    parts.append(f'<text x="{lx_start - 8:.1f}" y="{leg_y + 9:.1f}" fill="{DIM}" font-size="9.5" text-anchor="end">Less</text>')
    lx = lx_start
    for col in PALETTE:
        parts.append(f'<rect x="{lx:.1f}" y="{leg_y:.1f}" width="10" height="10" rx="2" fill="{col}"/>')
        lx += 13
    parts.append(f'<text x="{lx + 4:.1f}" y="{leg_y + 9:.1f}" fill="{DIM}" font-size="9.5">More</text>')

    # Footer divider + crisp real stats
    sep_y = leg_y + 22
    parts.append(f'<line x1="0" y1="{sep_y:.1f}" x2="{CANVAS_W}" y2="{sep_y:.1f}" stroke="{FRAME}" stroke-opacity="0.6"/>')

    cs = data["current_streak"]["length"]
    ls = data["longest_streak"]["length"]
    total = data["total_contributions"]
    best = data["best_day"]
    rng = data["range"]

    ly = sep_y + 23
    parts.append(
        f'<text x="{PAD}" y="{ly:.1f}" font-size="12.5" fill="{ACCENT}">'
        f'<tspan font-weight="700">{total:,}</tspan>'
        f'<tspan fill="{MUTED}"> verified contributions in the last year</tspan></text>'
    )
    parts.append(
        f'<text x="{CANVAS_W - PAD}" y="{ly:.1f}" font-size="11" fill="{DIM}" text-anchor="end">'
        f'{rng["start"]} &#8594; {rng["end"]}</text>'
    )
    ly += 21
    parts.append(
        f'<text x="{PAD}" y="{ly:.1f}" font-size="11.5" fill="{MUTED}">'
        f'current streak <tspan fill="{TEXT}" font-weight="700">{cs} days</tspan>'
        f'<tspan fill="#3a5275">   &#183;   </tspan>'
        f'longest <tspan fill="{TEXT}" font-weight="700">{ls} days</tspan></text>'
    )
    parts.append(
        f'<text x="{CANVAS_W - PAD}" y="{ly:.1f}" font-size="11.5" fill="{MUTED}" text-anchor="end">'
        f'best day <tspan fill="{ICE}" font-weight="700">{best["count"]}</tspan> on {best["date"]}</text>'
    )

    parts.append("</svg>")
    return "".join(parts)


if __name__ == "__main__":
    data = json.load(open(IN_PATH, encoding="utf-8"))
    svg = render(data)
    with open(OUT_PATH, "w", encoding="utf-8") as f:
        f.write(svg)
    print(f"wrote {OUT_PATH} ({len(svg) / 1024:.1f} KB)")
