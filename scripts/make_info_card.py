#!/usr/bin/env python3
"""
Build the upgraded Midnight Sapphire neofetch info card SVG (484 x 448).
Designed to sit seamlessly alongside the 360 x 448 true-color ASCII portrait.
"""
import html
import os

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "info-card.svg")
STATIC = bool(os.environ.get("STATIC"))

PANEL_W = 484
PANEL_H = 448
PAD_X = 24
TITLEBAR_H = 34
STATUS_H = 32

BG_TOP = "#0a1529"
BG_BOT = "#050b14"
BORDER = "#1b2f52"
MUTED = "#7c93b5"
DIM = "#4f678a"
INK = "#f1f5f9"
KEY = "#38bdf8"
SEC = "#60a5fa"
ACCENT = "#2563eb"


def esc(s):
    return html.escape(s)


def rise(inner, idx):
    if STATIC:
        return f"<g>{inner}</g>"
    delay = 0.08 + idx * 0.045
    return f'<g class="nf-row" style="animation-delay:{delay:.2f}s">{inner}</g>'


def build_panel_inner(panel_w=PANEL_W, panel_h=PANEL_H, id_prefix="nf"):
    defs = (
        f'<linearGradient id="{id_prefix}-bg" x1="0" y1="0" x2="0" y2="1">'
        f'<stop offset="0" stop-color="{BG_TOP}"/><stop offset="1" stop-color="{BG_BOT}"/></linearGradient>'
        f'<radialGradient id="{id_prefix}-glow" cx="85%" cy="15%" r="55%">'
        f'<stop offset="0%" stop-color="#1d4ed8" stop-opacity="0.18"/>'
        f'<stop offset="100%" stop-color="{BG_BOT}" stop-opacity="0"/></radialGradient>'
    )

    mono = 'font-family="ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace"'
    sans = 'font-family="ui-sans-serif, -apple-system, BlinkMacSystemFont, \'Segoe UI\', Roboto, sans-serif"'

    parts = [
        f'<rect width="{panel_w}" height="{panel_h}" rx="12" fill="url(#{id_prefix}-bg)"/>',
        f'<rect width="{panel_w}" height="{panel_h}" rx="12" fill="url(#{id_prefix}-glow)"/>',
        f'<rect x="0.5" y="0.5" width="{panel_w - 1}" height="{panel_h - 1}" rx="12" '
        f'fill="none" stroke="{BORDER}"/>',
        f'<line x1="0" y1="{TITLEBAR_H}" x2="{panel_w}" y2="{TITLEBAR_H}" stroke="{BORDER}" stroke-opacity="0.75"/>',
        f'<circle cx="18" cy="{TITLEBAR_H/2}" r="4.5" fill="#ff5f56"/>',
        f'<circle cx="32" cy="{TITLEBAR_H/2}" r="4.5" fill="#ffbd2e"/>',
        f'<circle cx="46" cy="{TITLEBAR_H/2}" r="4.5" fill="#27c93f"/>',
        f'<text x="{panel_w/2}" y="{TITLEBAR_H/2 + 4}" fill="{MUTED}" font-size="11" {mono} '
        f'text-anchor="middle">jachin@systems: ~ $ neofetch</text>',
    ]

    rows = [
        ("kv", "Role", "Software Engineer & AI Developer"),
        ("kv", "Focus", "Distributed Apps & Offline Local RAG"),
        ("kv", "Degree", "B.Tech CSE @ Karunya Institute"),
        ("kv", "Standing", "CGPA 8.93 / 10.0  (2025 - Present)"),
        ("kv", "Location", "India"),
    ]
    stack_rows = [
        ("kv", "Languages", "Python · TypeScript · JS · C++ · C · SQL"),
        ("kv", "Frontend", "React · Next.js · Tailwind · Framer"),
        ("kv", "Backend", "FastAPI · Flask · PostgreSQL · SQLite"),
        ("kv", "AI / ML", "Ollama · Local RAG · Scikit-Learn"),
    ]
    highlights = [
        ("FoodyBuddy", "Live campus ordering & Razorpay webhooks"),
        ("Ace CLI", "AI Git copilot published on PyPI"),
        ("RAG-Nexus", "Offline-first local retrieval engine"),
        ("MaternCare", "ML maternal risk telemetry dashboard"),
    ]

    y = TITLEBAR_H + 26
    idx = 0

    # Host header
    host = (
        f'<text x="{PAD_X}" y="{y}" font-size="14" font-weight="700" {mono}>'
        f'<tspan fill="{KEY}">jachin</tspan><tspan fill="{DIM}">@</tspan>'
        f'<tspan fill="#bae6fd">systems</tspan></text>'
        f'<line x1="{PAD_X}" y1="{y + 8}" x2="{panel_w - PAD_X}" y2="{y + 8}" '
        f'stroke="{BORDER}" stroke-opacity="0.85"/>'
        f'<text x="{panel_w - PAD_X}" y="{y}" font-size="10" fill="{DIM}" text-anchor="end" {mono}>'
        f'ACTIVE &#183; 2026</text>'
    )
    parts.append(rise(host, idx))
    idx += 1
    y += 26

    # Identity rows
    val_x = PAD_X + 94
    for _, k, v in rows:
        g = (
            f'<text x="{PAD_X}" y="{y}" font-size="11.2" font-weight="600" fill="{KEY}" {mono}>{esc(k)}</text>'
            f'<text x="{val_x}" y="{y}" font-size="11.8" fill="{INK}" {sans}>{esc(v)}</text>'
        )
        parts.append(rise(g, idx))
        idx += 1
        y += 19.5

    # Section: Stack
    y += 7
    sec_stack = (
        f'<text x="{PAD_X}" y="{y}" font-size="10" font-weight="700" letter-spacing="1.2" '
        f'fill="{SEC}" {mono}>STACK</text>'
        f'<line x1="{PAD_X + 48}" y1="{y - 3.5}" x2="{panel_w - PAD_X}" y2="{y - 3.5}" '
        f'stroke="{BORDER}" stroke-opacity="0.7"/>'
    )
    parts.append(rise(sec_stack, idx))
    idx += 1
    y += 19.5

    for _, k, v in stack_rows:
        g = (
            f'<text x="{PAD_X}" y="{y}" font-size="11.2" font-weight="600" fill="{KEY}" {mono}>{esc(k)}</text>'
            f'<text x="{val_x}" y="{y}" font-size="11.4" fill="#dce7f5" {sans}>{esc(v)}</text>'
        )
        parts.append(rise(g, idx))
        idx += 1
        y += 19.2

    # Section: Shipped
    y += 7
    sec_ship = (
        f'<text x="{PAD_X}" y="{y}" font-size="10" font-weight="700" letter-spacing="1.2" '
        f'fill="{SEC}" {mono}>SHIPPED</text>'
        f'<line x1="{PAD_X + 64}" y1="{y - 3.5}" x2="{panel_w - PAD_X}" y2="{y - 3.5}" '
        f'stroke="{BORDER}" stroke-opacity="0.7"/>'
    )
    parts.append(rise(sec_ship, idx))
    idx += 1
    y += 19.5

    for name, desc in highlights:
        g = (
            f'<circle cx="{PAD_X + 4}" cy="{y - 3.8}" r="2.5" fill="{KEY}"/>'
            f'<text x="{PAD_X + 15}" y="{y}" font-size="11.4" {sans}>'
            f'<tspan fill="{INK}" font-weight="600">{esc(name)}</tspan>'
            f'<tspan fill="{DIM}">  &#8212;  </tspan>'
            f'<tspan fill="#a8bcd6">{esc(desc)}</tspan></text>'
        )
        parts.append(rise(g, idx))
        idx += 1
        y += 19.5

    # Authentic neofetch color swatch palette bar near bottom (well clear of Shipped!)
    sw_y = panel_h - STATUS_H - 24
    swatches = ["#0f172a", "#1e3a8a", "#1d4ed8", "#2563eb", "#0284c7", "#38bdf8", "#7dd3fc", "#f1f5f9"]
    sw_g = "".join(
        f'<rect x="{PAD_X + i * 24}" y="{sw_y}" width="18" height="10" rx="2.5" fill="{col}" '
        f'stroke="#1e3a8a" stroke-opacity="0.35" stroke-width="0.6"/>'
        for i, col in enumerate(swatches)
    )
    sw_g += (
        f'<text x="{panel_w - PAD_X}" y="{sw_y + 8.5}" font-size="9.5" fill="{DIM}" text-anchor="end" {mono}>'
        f'MIDNIGHT SAPPHIRE THEME</text>'
    )
    parts.append(rise(sw_g, idx))

    # Bottom status bar matching portrait panel seamlessly
    sy = panel_h - STATUS_H
    parts.append(f'<line x1="0" y1="{sy}" x2="{panel_w}" y2="{sy}" stroke="{BORDER}" stroke-opacity="0.75"/>')
    parts.append(
        f'<circle cx="{PAD_X + 3}" cy="{sy + 16}" r="3" fill="#22c55e">'
        f'<animate attributeName="opacity" values="1;0.45;1" dur="2.4s" repeatCount="indefinite"/></circle>'
        f'<text x="{PAD_X + 13}" y="{sy + 20}" font-size="10.5" fill="{MUTED}" {mono}>'
        f'profile verified &#183; <tspan fill="{INK}">jachinsamuel</tspan></text>'
        f'<text x="{panel_w - PAD_X}" y="{sy + 20}" font-size="10" fill="{DIM}" text-anchor="end" {mono}>'
        f'shell: zsh</text>'
    )

    return defs, "".join(parts)


def render_standalone():
    defs, body = build_panel_inner()
    svg = (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{PANEL_W}" height="{PANEL_H}" '
        f'viewBox="0 0 {PANEL_W} {PANEL_H}">'
        '<style>'
        '@keyframes nfin{0%{opacity:0;transform:translateY(5px)}100%{opacity:1;transform:translateY(0)}}'
        '.nf-row{opacity:0;animation:nfin 0.36s cubic-bezier(.2,.8,.2,1) both}'
        '@media (prefers-reduced-motion: reduce){.nf-row{opacity:1!important;transform:none!important;animation:none!important}}'
        '</style>'
        f'<defs>{defs}</defs>{body}</svg>'
    )
    with open(OUT, "w", encoding="utf-8") as f:
        f.write(svg)
    print(f"wrote {OUT} ({len(svg) / 1024:.1f} KB)")


if __name__ == "__main__":
    render_standalone()
