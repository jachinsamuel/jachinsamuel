#!/usr/bin/env python3
"""
Compose the unified side-by-side terminal workstation SVG (assets/whoami.svg):
  - Left pane (360 x 448):  True-color animated ASCII portrait of Jachin
  - Clean 16px transparent gap
  - Right pane (484 x 448): Upgraded Midnight Sapphire neofetch info card
  - Total: exactly 860 x 448 (GUARANTEED side-by-side on every screen & zero table borders!)

Also regenerates standalone jachin-ascii.svg and info-card.svg to keep them in sync.
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import make_ascii_svg
import make_info_card

OUT = os.path.join(HERE, "..", "assets", "whoami.svg")
GAP = 16
TOTAL_W = make_ascii_svg.PANEL_W + GAP + make_info_card.PANEL_W  # 360 + 16 + 484 = 860
TOTAL_H = make_ascii_svg.PANEL_H  # 448


def main():
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    ap_defs, ap_body = make_ascii_svg.build_panel_inner(id_prefix="wap")
    nf_defs, nf_body = make_info_card.build_panel_inner(id_prefix="wnf")
    right_x = make_ascii_svg.PANEL_W + GAP

    svg = (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{TOTAL_W}" height="{TOTAL_H}" '
        f'viewBox="0 0 {TOTAL_W} {TOTAL_H}">'
        '<style>'
        '@keyframes nfin{0%{opacity:0;transform:translateY(5px)}100%{opacity:1;transform:translateY(0)}}'
        '.nf-row{opacity:0;animation:nfin 0.36s cubic-bezier(.2,.8,.2,1) both}'
        '@media (prefers-reduced-motion: reduce){'
        '.anim-art{clip-path:none!important}'
        '.anim-scan{opacity:0!important;display:none!important}'
        '.nf-row{opacity:1!important;transform:none!important;animation:none!important}'
        '}'
        '</style>'
        f'<defs>{ap_defs}{nf_defs}</defs>'
        f'<g transform="translate(0,0)">{ap_body}</g>'
        f'<g transform="translate({right_x},0)">{nf_body}</g>'
        '</svg>'
    )
    with open(OUT, "w", encoding="utf-8") as f:
        f.write(svg)
    print(f"wrote {OUT} ({TOTAL_W}x{TOTAL_H}, {len(svg) / 1024:.1f} KB)")

    make_ascii_svg.render_standalone()
    make_info_card.render_standalone()


if __name__ == "__main__":
    main()
