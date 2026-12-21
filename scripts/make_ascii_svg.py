#!/usr/bin/env python3
"""
Convert color cutout (source-color.png) into a crisp, faithful TRUE-COLOR animated
ASCII portrait SVG styled for the Midnight Sapphire design system.

Key visual fixes over the old monochrome negative:
  - Uses real median-cut quantized RGB colors from the photo (smooth skin tones, no banding).
  - Normal (non-inverted) brightness ramp so dark hair/blazer stay dark and skin/shirt stay bright.
  - Grouped translucent mosaic backing (fill-opacity=0.56) beneath crisp true-color ASCII glyphs
    so the portrait reads both unmistakably like Jachin AND unmistakably as terminal ASCII art.
  - Row-trimmed x anchoring eliminates leading-space horizontal drift across browsers.
  - Single smooth top-to-bottom scanline reveal animation (plays once, freezes cleanly).
"""
import html
import os
import sys
import numpy as np
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.environ.get("ASCII_SRC") or os.path.join(HERE, "..", "source-color.png")
OUT = os.path.join(HERE, "..", "jachin-ascii.svg")
STATIC = bool(os.environ.get("STATIC"))

PANEL_W = 360
PANEL_H = 448
PAD_X = 12
TITLEBAR_H = 34
STATUS_H = 32

BG_TOP = "#0a1529"
BG_BOT = "#050b14"
BORDER = "#1b2f52"
MUTED = "#7c93b5"
INK = "#f1f5f9"
ACCENT = "#38bdf8"

COLS = 102
CHAR_ASPECT = 1.66
RAMP = ".:-=+*#%@"
MOSAIC_OPACITY = 0.56
N_COLORS = 64
FG_BOOST = 1.20
LIFT_DARK = 0.08
REVEAL_DUR = 2.0


def rgb_hex(c):
    return f"#{int(c[0]):02x}{int(c[1]):02x}{int(c[2]):02x}"


def quantize_palette(rgb_arr, alpha_arr, n_colors=N_COLORS):
    h, w, _ = rgb_arr.shape
    mask = alpha_arr > 0.25
    fg_px = rgb_arr[mask]
    strip = Image.fromarray(fg_px.reshape(1, -1, 3).astype(np.uint8), mode="RGB")
    q = strip.quantize(colors=n_colors, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE)
    pal = np.array(q.getpalette()[: n_colors * 3], dtype=np.uint8).reshape(-1, 3)
    flat = rgb_arr.reshape(-1, 3).astype(np.float32)
    dists = np.sum((flat[:, None, :] - pal[None, :, :].astype(np.float32)) ** 2, axis=2)
    return pal[np.argmin(dists, axis=1)].reshape(h, w, 3)


def build_panel_inner(src_path=SRC, panel_w=PANEL_W, panel_h=PANEL_H, id_prefix="ap"):
    """Return (defs_svg, body_svg) for a 360x448 true-color animated ASCII portrait panel."""
    if not os.path.exists(src_path):
        print(f"Error: {src_path} not found. Run scripts/prep_photo.py first.", file=sys.stderr)
        sys.exit(1)

    rgba = Image.open(src_path).convert("RGBA")
    arr = np.array(rgba)
    crop_rgb, crop_alpha = arr[:, :, :3], arr[:, :, 3].astype(np.float32) / 255.0
    src_h, src_w = crop_rgb.shape[:2]

    art_w = panel_w - PAD_X * 2
    avail_h = panel_h - TITLEBAR_H - STATUS_H - 10
    cell_w = art_w / COLS
    cell_h = cell_w * CHAR_ASPECT
    target_h = art_w * (src_h / src_w)
    rows = min(int(avail_h / cell_h), round(target_h / cell_h))
    art_h = rows * cell_h
    art_top = TITLEBAR_H + 5 + (avail_h - art_h) / 2
    art_bot = art_top + art_h

    rgb_s = np.array(Image.fromarray(crop_rgb).resize((COLS, rows), Image.Resampling.LANCZOS))
    a_s = np.array(
        Image.fromarray((crop_alpha * 255).astype(np.uint8)).resize((COLS, rows), Image.Resampling.LANCZOS)
    ).astype(np.float32) / 255.0

    q_rgb = quantize_palette(rgb_s, a_s, N_COLORS)
    lum = (0.299 * rgb_s[:, :, 0] + 0.587 * rgb_s[:, :, 1] + 0.114 * rgb_s[:, :, 2]) / 255.0

    defs = (
        f'<linearGradient id="{id_prefix}-bg" x1="0" y1="0" x2="0" y2="1">'
        f'<stop offset="0" stop-color="{BG_TOP}"/><stop offset="1" stop-color="{BG_BOT}"/></linearGradient>'
        f'<radialGradient id="{id_prefix}-rim" cx="50%" cy="42%" r="50%">'
        f'<stop offset="0%" stop-color="#1e40af" stop-opacity="0.30"/>'
        f'<stop offset="100%" stop-color="{BG_BOT}" stop-opacity="0"/></radialGradient>'
        f'<linearGradient id="{id_prefix}-scan" x1="0" y1="0" x2="1" y2="0">'
        f'<stop offset="0%" stop-color="{ACCENT}" stop-opacity="0"/>'
        f'<stop offset="50%" stop-color="{ACCENT}" stop-opacity="0.95"/>'
        f'<stop offset="100%" stop-color="{ACCENT}" stop-opacity="0"/></linearGradient>'
    )
    if not STATIC:
        defs += (
            f'<clipPath id="{id_prefix}-rev">'
            f'<rect x="0" y="{art_top - 4:.1f}" width="{panel_w}" height="0">'
            f'<animate attributeName="height" from="0" to="{art_h + 10:.1f}" '
            f'dur="{REVEAL_DUR:.2f}s" fill="freeze" calcMode="spline" keySplines="0.25 0.1 0.25 1"/>'
            f'</rect></clipPath>'
        )

    parts = [
        f'<rect width="{panel_w}" height="{panel_h}" rx="12" fill="url(#{id_prefix}-bg)"/>',
        f'<rect x="1" y="{TITLEBAR_H + 1}" width="{panel_w - 2}" height="{panel_h - TITLEBAR_H - STATUS_H - 2}" '
        f'fill="url(#{id_prefix}-rim)"/>',
        f'<rect x="0.5" y="0.5" width="{panel_w - 1}" height="{panel_h - 1}" rx="12" '
        f'fill="none" stroke="{BORDER}"/>',
        f'<line x1="0" y1="{TITLEBAR_H}" x2="{panel_w}" y2="{TITLEBAR_H}" stroke="{BORDER}" stroke-opacity="0.75"/>',
        f'<circle cx="16" cy="{TITLEBAR_H/2}" r="4.5" fill="#ff5f56"/>',
        f'<circle cx="30" cy="{TITLEBAR_H/2}" r="4.5" fill="#ffbd2e"/>',
        f'<circle cx="44" cy="{TITLEBAR_H/2}" r="4.5" fill="#27c93f"/>',
        f'<text x="{panel_w/2}" y="{TITLEBAR_H/2 + 4}" fill="{MUTED}" font-size="11" '
        f'font-family="ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace" '
        f'text-anchor="middle">portrait.sh &#183; truecolor</text>',
    ]

    # Portrait layer (clipped by smooth reveal animation)
    art_parts = [f'<g fill-opacity="{MOSAIC_OPACITY:.2f}">']
    for y in range(rows):
        ry = art_top + y * cell_h
        x = 0
        while x < COLS:
            if a_s[y, x] < 0.30:
                x += 1
                continue
            hx = rgb_hex(q_rgb[y, x])
            x0 = x
            x += 1
            while x < COLS and a_s[y, x] >= 0.30 and rgb_hex(q_rgb[y, x]) == hx:
                x += 1
            rx = PAD_X + x0 * cell_w
            rw = (x - x0) * cell_w + 0.30
            art_parts.append(
                f'<rect x="{rx:.1f}" y="{ry:.1f}" width="{rw:.1f}" height="{cell_h + 0.30:.1f}" fill="{hx}"/>'
            )
    art_parts.append("</g>")

    font_size = cell_h * 0.92
    art_parts.append(
        f'<g font-family="ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace" '
        f'font-size="{font_size:.1f}">'
    )
    for y in range(rows):
        fg_cols = [x for x in range(COLS) if a_s[y, x] >= 0.30]
        if not fg_cols:
            continue
        x_start, x_end = fg_cols[0], fg_cols[-1] + 1
        span_w = (x_end - x_start) * cell_w
        baseline = art_top + y * cell_h + cell_h * 0.77

        runs = []
        cur_hex, cur_chars = None, []
        for x in range(x_start, x_end):
            if a_s[y, x] < 0.30:
                ch = "\u00a0"
                hx = None
            else:
                l = float(lum[y, x])
                idx = int(min(1.0, max(0.0, l)) * (len(RAMP) - 1) + 0.5)
                ch = RAMP[idx]
                c = q_rgb[y, x].astype(np.float32)
                if LIFT_DARK > 0:
                    c = c + (255.0 - c) * LIFT_DARK * max(0.0, 1.0 - l * 1.7)
                c = np.clip(c * FG_BOOST, 0, 255)
                hx = rgb_hex(c)
            if hx == cur_hex:
                cur_chars.append(ch)
            else:
                if cur_chars:
                    runs.append((cur_hex, "".join(cur_chars)))
                cur_hex, cur_chars = hx, [ch]
        if cur_chars:
            runs.append((cur_hex, "".join(cur_chars)))

        tspans = "".join(
            html.escape(s) if hx is None else f'<tspan fill="{hx}">{html.escape(s)}</tspan>'
            for hx, s in runs
        )
        art_parts.append(
            f'<text xml:space="preserve" x="{PAD_X + x_start * cell_w:.1f}" y="{baseline:.1f}" '
            f'textLength="{span_w:.1f}" lengthAdjust="spacing">{tspans}</text>'
        )
    art_parts.append("</g>")

    if STATIC:
        parts.append("".join(art_parts))
    else:
        parts.append(f'<g class="anim-art" clip-path="url(#{id_prefix}-rev)">{"".join(art_parts)}</g>')
        # Crisp glowing scanline riding down the reveal once
        parts.append(
            f'<rect class="anim-scan" x="{PAD_X}" y="{art_top:.1f}" width="{art_w}" height="2" fill="url(#{id_prefix}-scan)" opacity="0">'
            f'<animate attributeName="y" from="{art_top:.1f}" to="{art_bot:.1f}" dur="{REVEAL_DUR:.2f}s" '
            f'fill="freeze" calcMode="spline" keySplines="0.25 0.1 0.25 1"/>'
            f'<set attributeName="opacity" to="1" begin="0s"/>'
            f'<animate attributeName="opacity" from="1" to="0" begin="{REVEAL_DUR - 0.18:.2f}s" dur="0.25s" fill="freeze"/>'
            f'</rect>'
        )

    # Bottom terminal status bar
    sy = panel_h - STATUS_H
    parts.append(f'<line x1="0" y1="{sy}" x2="{panel_w}" y2="{sy}" stroke="{BORDER}" stroke-opacity="0.75"/>')
    parts.append(
        f'<text x="14" y="{sy + 20}" font-size="11" '
        f'font-family="ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace">'
        f'<tspan fill="{ACCENT}">$</tspan><tspan fill="{MUTED}"> whoami </tspan>'
        f'<tspan fill="{INK}" font-weight="600">Jachin Samuel J</tspan></text>'
    )
    parts.append(
        f'<rect x="167" y="{sy + 10}" width="6" height="12" fill="{ACCENT}">'
        f'<animate attributeName="opacity" values="1;1;0;0" keyTimes="0;0.5;0.51;1" dur="1.1s" repeatCount="indefinite"/>'
        f'</rect>'
    )
    parts.append(
        f'<text x="{panel_w - 14}" y="{sy + 20}" font-size="9.5" fill="#4f678a" text-anchor="end" '
        f'font-family="ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace">'
        f'{COLS}&#215;{rows} RGB</text>'
    )

    return defs, "".join(parts)


def render_standalone():
    defs, body = build_panel_inner()
    svg = (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{PANEL_W}" height="{PANEL_H}" '
        f'viewBox="0 0 {PANEL_W} {PANEL_H}">'
        '<style>@media (prefers-reduced-motion: reduce){.anim-art{clip-path:none!important}.anim-scan{opacity:0!important;display:none!important}}</style>'
        f'<defs>{defs}</defs>{body}</svg>'
    )
    with open(OUT, "w", encoding="utf-8") as f:
        f.write(svg)
    print(f"wrote {OUT} ({len(svg) / 1024:.1f} KB)")


if __name__ == "__main__":
    render_standalone()
