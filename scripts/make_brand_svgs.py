#!/usr/bin/env python3
"""
Generate the complete Midnight Sapphire brand SVG suite for jachinsamuel's profile README:
  - assets/hero.svg               (860 x 206) Architectural animated hero banner
  - assets/btn-*.svg              (5 compact native pill buttons for action bars)
  - assets/sec-*.svg              (5 crisp 860 x 34 section eyebrow dividers)
  - assets/project-*.svg          (5 clickable 860 x 114 horizontal bento project cards)
  - assets/tech-stack.svg         (860 x 268) 2x2 bento skill matrix
  - assets/footer.svg             (860 x 68)  Minimalist animated footer

Strict constraints:
  - Zero emojis anywhere.
  - Zero phone numbers anywhere.
  - All facts strictly verified against repository records.
"""
import html
import os

HERE = os.path.dirname(os.path.abspath(__file__))
ASSETS = os.path.join(HERE, "..", "assets")
os.makedirs(ASSETS, exist_ok=True)

SANS = "ui-sans-serif, -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif"
MONO = "ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace"

BG_DEEP = "#050b14"
BG_CARD = "#081120"
BG_TOP = "#0b162b"
BORDER = "#1b2f52"
BORDER_BRIGHT = "#2563eb"
CYAN = "#38bdf8"
ICE = "#bae6fd"
BLUE = "#2563eb"
SKY = "#60a5fa"
INK = "#f1f5f9"
SLATE = "#94a3b8"
MUTED = "#64748b"


def esc(s):
    return html.escape(s)


def save(name, content):
    path = os.path.join(ASSETS, name)
    with open(path, "w", encoding="utf-8") as f:
        f.write(content)
    print(f"wrote {path} ({len(content) / 1024:.1f} KB)")


def approx_text_w(text, font_size, mono=False):
    # Optical character width estimation for balanced, tight pill padding
    if mono:
        return len(text) * font_size * 0.61
    total = 0.0
    for ch in text:
        if ch in "ilIjtf.,:;|!'`":
            total += 0.28
        elif ch in " -/":
            total += 0.30
        elif ch in "mwMW@":
            total += 0.86
        elif ch.isupper():
            total += 0.68
        elif ch in "r":
            total += 0.36
        else:
            total += 0.54
    return total * font_size


def make_hero():
    w, h = 860, 206
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">
  <defs>
    <linearGradient id="hb-bg" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#050b14"/>
      <stop offset="52%" stop-color="#091529"/>
      <stop offset="100%" stop-color="#050a14"/>
    </linearGradient>
    <radialGradient id="hb-glow-l" cx="18%" cy="32%" r="58%">
      <stop offset="0%" stop-color="#0284c7" stop-opacity="0.22"/>
      <stop offset="55%" stop-color="#1e3a8a" stop-opacity="0.06"/>
      <stop offset="100%" stop-color="#050b14" stop-opacity="0"/>
      <animate attributeName="cx" values="18%;26%;18%" dur="12s" repeatCount="indefinite"/>
    </radialGradient>
    <radialGradient id="hb-glow-r" cx="84%" cy="54%" r="44%">
      <stop offset="0%" stop-color="#2563eb" stop-opacity="0.20"/>
      <stop offset="60%" stop-color="#0f172a" stop-opacity="0"/>
      <animate attributeName="cy" values="54%;42%;54%" dur="14s" repeatCount="indefinite"/>
    </radialGradient>
    <linearGradient id="hb-name" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#ffffff"/>
      <stop offset="60%" stop-color="#e0f2fe"/>
      <stop offset="100%" stop-color="#7dd3fc"/>
    </linearGradient>
    <linearGradient id="hb-accent" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#38bdf8"/>
      <stop offset="48%" stop-color="#2563eb" stop-opacity="0.85"/>
      <stop offset="100%" stop-color="#1e3a8a" stop-opacity="0"/>
    </linearGradient>
    <linearGradient id="hb-top" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#38bdf8" stop-opacity="0"/>
      <stop offset="30%" stop-color="#38bdf8" stop-opacity="0.65"/>
      <stop offset="70%" stop-color="#2563eb" stop-opacity="0.45"/>
      <stop offset="100%" stop-color="#2563eb" stop-opacity="0"/>
    </linearGradient>
    <pattern id="hb-dots" width="26" height="26" patternUnits="userSpaceOnUse">
      <circle cx="1" cy="1" r="0.85" fill="#38bdf8" fill-opacity="0.16"/>
    </pattern>
    <filter id="hb-soft" x="-20%" y="-20%" width="140%" height="140%">
      <feGaussianBlur stdDeviation="2.2" result="b"/>
      <feComposite in="SourceGraphic" in2="b" operator="over"/>
    </filter>
  </defs>

  <rect width="{w}" height="{h}" rx="14" fill="url(#hb-bg)"/>
  <rect width="{w}" height="{h}" rx="14" fill="url(#hb-dots)"/>
  <rect width="{w}" height="{h}" rx="14" fill="url(#hb-glow-l)"/>
  <rect width="{w}" height="{h}" rx="14" fill="url(#hb-glow-r)"/>
  <rect x="0.5" y="0.5" width="{w-1}" height="{h-1}" rx="13.5" fill="none" stroke="{BORDER}"/>
  <line x1="80" y1="1" x2="780" y2="1" stroke="url(#hb-top)" stroke-width="1.2"/>

  <!-- Subtle architectural orbital geometry (right) -->
  <g transform="translate(736, 102)">
    <circle r="76" fill="none" stroke="#1e3a8a" stroke-width="0.9" stroke-opacity="0.40" stroke-dasharray="2,6"/>
    <circle r="58" fill="none" stroke="#0284c7" stroke-width="1" stroke-opacity="0.42" stroke-dasharray="22,12">
      <animateTransform attributeName="transform" type="rotate" from="0" to="360" dur="36s" repeatCount="indefinite"/>
    </circle>
    <circle r="40" fill="none" stroke="#38bdf8" stroke-width="1.1" stroke-opacity="0.55" stroke-dasharray="48,18,12,18">
      <animateTransform attributeName="transform" type="rotate" from="360" to="0" dur="22s" repeatCount="indefinite"/>
    </circle>
    <circle r="20" fill="#091529" stroke="#2563eb" stroke-width="0.9" stroke-opacity="0.55"/>
    <text x="0" y="4" fill="#7dd3fc" font-family="{MONO}" font-size="11" font-weight="700" text-anchor="middle">JS</text>
    <line x1="-86" y1="0" x2="-64" y2="0" stroke="#38bdf8" stroke-opacity="0.28" stroke-width="0.8"/>
    <line x1="64" y1="0" x2="86" y2="0" stroke="#38bdf8" stroke-opacity="0.28" stroke-width="0.8"/>
    <line x1="0" y1="-84" x2="0" y2="-64" stroke="#38bdf8" stroke-opacity="0.28" stroke-width="0.8"/>
    <line x1="0" y1="64" x2="0" y2="84" stroke="#38bdf8" stroke-opacity="0.28" stroke-width="0.8"/>
    <g>
      <animateTransform attributeName="transform" type="rotate" from="0" to="360" dur="10s" repeatCount="indefinite"/>
      <circle cx="58" cy="0" r="2.8" fill="#38bdf8" filter="url(#hb-soft)"/>
      <circle cx="58" cy="0" r="1.4" fill="#ffffff"/>
    </g>
    <g>
      <animateTransform attributeName="transform" type="rotate" from="180" to="-180" dur="15s" repeatCount="indefinite"/>
      <circle cx="40" cy="0" r="2" fill="#93c5fd"/>
    </g>
  </g>

  <!-- Subtle animated baseline signal -->
  <line x1="42" y1="184" x2="818" y2="184" stroke="#1b2f52" stroke-width="1" stroke-opacity="0.55"/>
  <line x1="42" y1="184" x2="818" y2="184" stroke="#38bdf8" stroke-width="1.5"
        stroke-dasharray="72,704" stroke-dashoffset="776" filter="url(#hb-soft)">
    <animate attributeName="stroke-dashoffset" from="776" to="-776" dur="5.5s" repeatCount="indefinite"/>
  </line>

  <!-- Status Eyebrow Pill -->
  <g transform="translate(42, 30)">
    <rect width="276" height="24" rx="12" fill="#0b172d" stroke="#1e3a8a" stroke-width="0.9"/>
    <circle cx="14" cy="12" r="3.2" fill="#22c55e">
      <animate attributeName="opacity" values="1;0.45;1" dur="2.2s" repeatCount="indefinite"/>
    </circle>
    <circle cx="14" cy="12" r="3.2" fill="none" stroke="#22c55e" stroke-width="0.8">
      <animate attributeName="r" values="3.2;7.5;3.2" dur="2.2s" repeatCount="indefinite"/>
      <animate attributeName="opacity" values="0.7;0;0.7" dur="2.2s" repeatCount="indefinite"/>
    </circle>
    <text x="27" y="15.5" fill="#cbd5e1" font-family="{MONO}" font-size="9.5" font-weight="600" letter-spacing="0.9">
      BUILDING AI SYSTEMS &amp; FULL-STACK APPS
    </text>
  </g>

  <!-- Monumental Wordmark -->
  <text x="42" y="102" fill="url(#hb-name)" font-family="{SANS}" font-size="44" font-weight="800" letter-spacing="1.8">
    JACHIN SAMUEL J
  </text>

  <!-- Crisp Subtitle -->
  <text x="44" y="131" fill="{SLATE}" font-family="{SANS}" font-size="14.5" font-weight="500" letter-spacing="0.3">
    Software Engineer <tspan fill="{CYAN}">&#183;</tspan> Applied AI &amp; Local RAG <tspan fill="{CYAN}">&#183;</tspan> Distributed Systems
  </text>

  <!-- Hairline Accent Rule -->
  <line x1="44" y1="147" x2="500" y2="147" stroke="url(#hb-accent)" stroke-width="2" stroke-linecap="round"/>

  <!-- Verified Metadata Line -->
  <text x="44" y="168" fill="{MUTED}" font-family="{MONO}" font-size="10.8" letter-spacing="0.2">
    <tspan fill="#e2e8f0">B.Tech CSE</tspan>
    <tspan fill="#2d4770">  |  </tspan>
    <tspan fill="{SKY}">Karunya Institute of Technology and Sciences</tspan>
    <tspan fill="#2d4770">  |  </tspan>
    <tspan fill="{CYAN}" font-weight="700">CGPA 8.93 / 10.0</tspan>
  </text>
</svg>'''
    save("hero.svg", svg)


def make_buttons():
    # Minimalist crisp inline icons (14x14 path strokes)
    icons = {
        "portfolio": '<path d="M12 2a10 10 0 1 0 10 10A10 10 0 0 0 12 2zm0 0c2.5 3 4 6.5 4 10s-1.5 7-4 10m0-20C9.5 5 8 8.5 8 12s1.5 7 4 10M2.6 9h18.8M2.6 15h18.8" fill="none" stroke="{ic}" stroke-width="1.8" stroke-linecap="round"/>',
        "linkedin": '<rect x="3" y="3" width="18" height="18" rx="3" fill="none" stroke="{ic}" stroke-width="1.8"/><path d="M8 10v6M8 7.5v.01M12 16v-6m0 2c0-1.4 1-2 2.2-2s1.8.8 1.8 2v4" fill="none" stroke="{ic}" stroke-width="1.8" stroke-linecap="round"/>',
        "github": '<path d="M9 19c-4.3 1.4-4.3-2.5-6-3m12 5v-3.5c0-1 .1-1.4-.5-2 2.8-.3 5.5-1.4 5.5-6a4.6 4.6 0 0 0-1.3-3.2 4.2 4.2 0 0 0-.1-3.2s-1.1-.3-3.5 1.3a12.3 12.3 0 0 0-6.2 0C6.5 2.8 5.4 3.1 5.4 3.1a4.2 4.2 0 0 0-.1 3.2A4.6 4.6 0 0 0 4 9.5c0 4.6 2.7 5.7 5.5 6-.6.6-.6 1.2-.5 2V21" fill="none" stroke="{ic}" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"/>',
        "email": '<rect x="2.5" y="4.5" width="19" height="15" rx="2.5" fill="none" stroke="{ic}" stroke-width="1.8"/><path d="m3 6.5 9 6.5 9-6.5" fill="none" stroke="{ic}" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/>',
        "resume": '<path d="M14 2.5H6.5A2 2 0 0 0 4.5 4.5v15a2 2 0 0 0 2 2h11a2 2 0 0 0 2-2V8z" fill="none" stroke="{ic}" stroke-width="1.8" stroke-linejoin="round"/><path d="M14 2.5V8h5.5M12 12v5m0 0-2.5-2.5M12 17l2.5-2.5" fill="none" stroke="{ic}" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/>',
    }
    specs = [
        ("portfolio", "Portfolio", 136, True),
        ("linkedin", "LinkedIn", 132, False),
        ("github", "GitHub", 122, False),
        ("email", "Email Me", 132, False),
        ("resume", "Resume PDF", 148, False),
    ]
    for key, label, bw, primary in specs:
        bh = 36
        if primary:
            bg = (
                f'<defs><linearGradient id="bg-{key}" x1="0" y1="0" x2="1" y2="1">'
                f'<stop offset="0%" stop-color="#2563eb"/><stop offset="100%" stop-color="#0284c7"/>'
                f'</linearGradient></defs>'
                f'<rect width="{bw}" height="{bh}" rx="9" fill="url(#bg-{key})"/>'
                f'<rect x="0.5" y="0.5" width="{bw-1}" height="{bh-1}" rx="8.5" fill="none" stroke="#7dd3fc" stroke-opacity="0.45"/>'
            )
            ic, tc = "#ffffff", "#ffffff"
        else:
            bg = (
                f'<rect width="{bw}" height="{bh}" rx="9" fill="#091529"/>'
                f'<rect x="0.5" y="0.5" width="{bw-1}" height="{bh-1}" rx="8.5" fill="none" stroke="{BORDER}"/>'
            )
            ic, tc = CYAN, INK
        icon_svg = icons[key].format(ic=ic)
        svg = (
            f'<svg xmlns="http://www.w3.org/2000/svg" width="{bw}" height="{bh}" viewBox="0 0 {bw} {bh}">'
            f'{bg}'
            f'<g transform="translate(16, 10) scale(0.68)">{icon_svg}</g>'
            f'<text x="38" y="22.5" fill="{tc}" font-family="{SANS}" font-size="12.5" font-weight="600" letter-spacing="0.2">{esc(label)}</text>'
            f'<path d="M {bw-20},14 L {bw-14},14 L {bw-14},20 M {bw-14},14 L {bw-21},21" '
            f'fill="none" stroke="{tc}" stroke-opacity="0.45" stroke-width="1.3" stroke-linecap="round" stroke-linejoin="round"/>'
            f'</svg>'
        )
        save(f"btn-{key}.svg", svg)


def make_section_headers():
    sections = [
        ("sec-overview.svg", "01", "PROFILE & HIGHLIGHTS", "VERIFIED"),
        ("sec-projects.svg", "02", "SELECTED ENGINEERING SYSTEMS", "5 SHIPPED"),
        ("sec-stack.svg", "03", "TECHNICAL STACK", "4 DOMAINS"),
        ("sec-activity.svg", "04", "OPEN SOURCE ACTIVITY", "AUTO-REFRESHED DAILY"),
        ("sec-connect.svg", "05", "CONNECT & INQUIRIES", "OPEN TO COLLABORATE"),
    ]
    w, h = 860, 34
    for fname, num, title, tag in sections:
        label_end = 50 + approx_text_w(title, 12, mono=True) + 28
        tag_w = approx_text_w(tag, 9.5, mono=True) + 18
        line_end = w - tag_w - 16
        svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">
  <defs>
    <linearGradient id="sl-{num}" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="#2563eb" stop-opacity="0.75"/>
      <stop offset="100%" stop-color="#1b2f52" stop-opacity="0.25"/>
    </linearGradient>
  </defs>
  <rect x="0" y="7" width="28" height="20" rx="5" fill="#0b1a36" stroke="#1e3a8a" stroke-width="0.9"/>
  <text x="14" y="20.5" fill="{CYAN}" font-family="{MONO}" font-size="10.5" font-weight="700" text-anchor="middle">{num}</text>
  <text x="39" y="21" fill="{INK}" font-family="{MONO}" font-size="12" font-weight="700" letter-spacing="1.4">{esc(title)}</text>
  <line x1="{label_end:.0f}" y1="17" x2="{line_end:.0f}" y2="17" stroke="url(#sl-{num})" stroke-width="1"/>
  <rect x="{w - tag_w:.0f}" y="8" width="{tag_w:.0f}" height="18" rx="9" fill="#081326" stroke="{BORDER}" stroke-width="0.8"/>
  <text x="{w - tag_w/2:.0f}" y="20" fill="{MUTED}" font-family="{MONO}" font-size="9" font-weight="600" letter-spacing="0.7" text-anchor="middle">{esc(tag)}</text>
</svg>'''
        save(fname, svg)


def motif_foodybuddy():
    return f'''<g transform="translate(0,0)">
  <rect x="0" y="0" width="166" height="74" rx="8" fill="#050c18" stroke="#162847"/>
  <line x1="26" y1="32" x2="140" y2="32" stroke="#1e3a8a" stroke-width="1.4" stroke-dasharray="3,3"/>
  <circle cx="30" cy="32" r="10" fill="#0c1d38" stroke="#38bdf8" stroke-width="1.2"/>
  <text x="30" y="35" fill="#e0f2fe" font-family="{MONO}" font-size="7.5" text-anchor="middle">ORD</text>
  <circle cx="83" cy="32" r="10" fill="#0c1d38" stroke="#2563eb" stroke-width="1.2"/>
  <text x="83" y="35" fill="#93c5fd" font-family="{MONO}" font-size="7.5" text-anchor="middle">PAY</text>
  <circle cx="136" cy="32" r="10" fill="#0c1d38" stroke="#22c55e" stroke-width="1.2"/>
  <text x="136" y="35" fill="#bbf7d0" font-family="{MONO}" font-size="7.5" text-anchor="middle">SMS</text>
  <circle cx="30" cy="32" r="3" fill="#38bdf8">
    <animate attributeName="cx" values="30;83;136;136" keyTimes="0;0.4;0.8;1" dur="3s" repeatCount="indefinite"/>
    <animate attributeName="opacity" values="0;1;1;0" keyTimes="0;0.1;0.85;1" dur="3s" repeatCount="indefinite"/>
  </circle>
  <text x="83" y="61" fill="{CYAN}" font-family="{MONO}" font-size="9.5" font-weight="600" text-anchor="middle">foodybuddy.shop &#8599;</text>
</g>'''


def motif_ace():
    return f'''<g transform="translate(0,0)">
  <rect x="0" y="0" width="166" height="74" rx="8" fill="#050c18" stroke="#162847"/>
  <circle cx="12" cy="12" r="2.2" fill="#ff5f56"/>
  <circle cx="20" cy="12" r="2.2" fill="#ffbd2e"/>
  <circle cx="28" cy="12" r="2.2" fill="#27c93f"/>
  <line x1="0" y1="21" x2="166" y2="21" stroke="#162847" stroke-width="0.8"/>
  <text x="11" y="36" fill="{CYAN}" font-family="{MONO}" font-size="9">$ <tspan fill="#e2e8f0">ace commit</tspan></text>
  <text x="11" y="49" fill="#60a5fa" font-family="{MONO}" font-size="8.5">&#8627; feat: add rag sync</text>
  <text x="83" y="65" fill="{CYAN}" font-family="{MONO}" font-size="9.5" font-weight="600" text-anchor="middle">PyPI: ace-cli &#8599;</text>
</g>'''


def motif_nexus():
    return f'''<g transform="translate(0,0)">
  <rect x="0" y="0" width="166" height="74" rx="8" fill="#050c18" stroke="#162847"/>
  <ellipse cx="83" cy="30" rx="58" ry="20" fill="none" stroke="#1e3a8a" stroke-dasharray="3,3" stroke-opacity="0.7"/>
  <line x1="40" y1="36" x2="83" y2="20" stroke="#38bdf8" stroke-opacity="0.5" stroke-width="1"/>
  <line x1="83" y1="20" x2="126" y2="38" stroke="#38bdf8" stroke-opacity="0.5" stroke-width="1"/>
  <line x1="40" y1="36" x2="126" y2="38" stroke="#2563eb" stroke-opacity="0.4" stroke-width="1"/>
  <line x1="60" y1="18" x2="83" y2="20" stroke="#60a5fa" stroke-opacity="0.5" stroke-width="1"/>
  <line x1="108" y1="20" x2="83" y2="20" stroke="#60a5fa" stroke-opacity="0.5" stroke-width="1"/>
  <circle cx="83" cy="20" r="4.5" fill="#38bdf8">
    <animate attributeName="r" values="4;5.5;4" dur="2.8s" repeatCount="indefinite"/>
  </circle>
  <circle cx="40" cy="36" r="3" fill="#60a5fa"/>
  <circle cx="126" cy="38" r="3" fill="#60a5fa"/>
  <circle cx="60" cy="18" r="2.2" fill="#93c5fd"/>
  <circle cx="108" cy="20" r="2.2" fill="#93c5fd"/>
  <text x="83" y="62" fill="{CYAN}" font-family="{MONO}" font-size="9.5" font-weight="600" text-anchor="middle">RAG-Nexus &#8599;</text>
</g>'''


def motif_materncare():
    return f'''<g transform="translate(0,0)">
  <rect x="0" y="0" width="166" height="74" rx="8" fill="#050c18" stroke="#162847"/>
  <line x1="14" y1="20" x2="152" y2="20" stroke="#162847" stroke-width="0.6"/>
  <line x1="14" y1="34" x2="152" y2="34" stroke="#162847" stroke-width="0.6"/>
  <line x1="14" y1="48" x2="152" y2="48" stroke="#162847" stroke-width="0.6"/>
  <polyline points="16,38 40,38 52,32 62,44 74,17 86,46 98,34 114,34 128,28 150,34"
            fill="none" stroke="#38bdf8" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/>
  <circle cx="74" cy="17" r="3" fill="#7dd3fc">
    <animate attributeName="opacity" values="1;0.35;1" dur="1.8s" repeatCount="indefinite"/>
  </circle>
  <text x="83" y="62" fill="{CYAN}" font-family="{MONO}" font-size="9.5" font-weight="600" text-anchor="middle">materncare &#8599;</text>
</g>'''


def motif_voicecalc():
    bars = [12, 22, 16, 30, 20, 34, 24, 18, 28, 14, 22, 12]
    bx = []
    for i, bh in enumerate(bars):
        x = 22 + i * 10.5
        y = 31 - bh / 2
        dur = 1.4 + (i % 4) * 0.25
        col = "#38bdf8" if i in (3, 5, 8) else "#2563eb"
        bx.append(
            f'<rect x="{x:.1f}" y="{y:.1f}" width="4.5" height="{bh}" rx="2.2" fill="{col}">'
            f'<animate attributeName="height" values="{bh};{max(8, bh-10)};{bh}" dur="{dur:.2f}s" repeatCount="indefinite"/>'
            f'<animate attributeName="y" values="{y:.1f};{31 - max(8, bh-10)/2:.1f};{y:.1f}" dur="{dur:.2f}s" repeatCount="indefinite"/>'
            f'</rect>'
        )
    return (
        f'<g transform="translate(0,0)">'
        f'<rect x="0" y="0" width="166" height="74" rx="8" fill="#050c18" stroke="#162847"/>'
        f'{"".join(bx)}'
        f'<text x="83" y="62" fill="{CYAN}" font-family="{MONO}" font-size="9.5" font-weight="600" text-anchor="middle">voicecalc &#8599;</text>'
        f'</g>'
    )


def make_projects():
    projects = [
        {
            "file": "project-foodybuddy.svg",
            "idx": "01",
            "name": "FoodyBuddy",
            "subtitle": "Campus Dining & Ordering Platform",
            "status": "LIVE",
            "status_col": "#22c55e",
            "accent": "#0284c7",
            "desc": "High-concurrency ordering with real-time tracking, Razorpay webhooks, Twilio SMS alerts & merchant analytics.",
            "stack": ["React", "Flask", "PostgreSQL", "Razorpay", "Twilio"],
            "motif": motif_foodybuddy(),
        },
        {
            "file": "project-ace.svg",
            "idx": "02",
            "name": "Ace CLI",
            "subtitle": "AI Git Copilot on PyPI",
            "status": "PYPI",
            "status_col": "#38bdf8",
            "accent": "#2563eb",
            "desc": "Turns plain-English intent into safe Git commands and contextual commit messages via an interactive TUI.",
            "stack": ["Python", "CLI / TUI", "Ollama", "PyPI"],
            "motif": motif_ace(),
        },
        {
            "file": "project-nexus.svg",
            "idx": "03",
            "name": "RAG-Nexus",
            "subtitle": "Offline-First Local RAG Engine",
            "status": "LOCAL AI",
            "status_col": "#60a5fa",
            "accent": "#1d4ed8",
            "desc": "Private document retrieval platform with local LLM streaming and vector search with zero cloud data egress.",
            "stack": ["Python", "FastAPI", "SQLite", "Ollama", "Vector Search"],
            "motif": motif_nexus(),
        },
        {
            "file": "project-materncare.svg",
            "idx": "04",
            "name": "MaternCare",
            "subtitle": "Clinical Decision Telemetry",
            "status": "LIVE",
            "status_col": "#22c55e",
            "accent": "#0ea5e9",
            "desc": "Supervised ML risk classification evaluating multi-parameter maternal vitals with interactive dashboards.",
            "stack": ["React", "Flask", "Scikit-Learn", "Recharts"],
            "motif": motif_materncare(),
        },
        {
            "file": "project-voicecalc.svg",
            "idx": "05",
            "name": "VoiceCalc",
            "subtitle": "Real-Time Speech-to-Math Engine",
            "status": "LIVE",
            "status_col": "#22c55e",
            "accent": "#38bdf8",
            "desc": "Translates continuous spoken math queries into parsed expressions with fast browser evaluation and speech.",
            "stack": ["Flask", "Web Speech API", "JavaScript", "CSS3"],
            "motif": motif_voicecalc(),
        },
    ]

    w, h = 860, 114
    for p in projects:
        # Tech chips layout
        cx = 24
        chips = []
        for s in p["stack"]:
            cw = approx_text_w(s, 10.5, mono=True) + 20
            chips.append(
                f'<rect x="{cx:.0f}" y="76" width="{cw:.0f}" height="21" rx="5.5" '
                f'fill="#0b1a33" stroke="#1e355e" stroke-width="0.9"/>'
                f'<text x="{cx + cw/2:.0f}" y="90" fill="#cbd5e1" font-family="{MONO}" '
                f'font-size="10.2" text-anchor="middle">{esc(s)}</text>'
            )
            cx += cw + 8

        # Status badge placed dynamically after subtitle with consistent optical spacing
        name_w = approx_text_w(p["name"], 18.5, mono=False) * 1.04
        sub_x = 60 + name_w + 14
        sub_w = approx_text_w(p["subtitle"], 12.5, mono=False) * 1.02
        badge_x = sub_x + sub_w + 16
        badge_w = approx_text_w(p["status"], 9, mono=True) + 26

        svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">
  <defs>
    <linearGradient id="pc-{p['idx']}" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#0b162a"/>
      <stop offset="100%" stop-color="#07101f"/>
    </linearGradient>
    <linearGradient id="pa-{p['idx']}" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="{p['accent']}"/>
      <stop offset="100%" stop-color="{p['accent']}" stop-opacity="0.15"/>
    </linearGradient>
  </defs>
  <rect width="{w}" height="{h}" rx="12" fill="url(#pc-{p['idx']})"/>
  <rect x="0.5" y="0.5" width="{w-1}" height="{h-1}" rx="11.5" fill="none" stroke="{BORDER}"/>
  <rect x="0" y="16" width="3" height="{h-32}" rx="1.5" fill="url(#pa-{p['idx']})"/>

  <!-- Index -->
  <text x="24" y="34" fill="{CYAN}" font-family="{MONO}" font-size="11.5" font-weight="700">{p['idx']}</text>
  <line x1="47" y1="20" x2="47" y2="37" stroke="#1e355e" stroke-width="1"/>

  <!-- Title & Subtitle -->
  <text x="60" y="35" fill="{INK}" font-family="{SANS}" font-size="18.5" font-weight="700" letter-spacing="0.2">{esc(p['name'])}</text>
  <text x="{sub_x:.0f}" y="34" fill="{MUTED}" font-family="{SANS}" font-size="12.5" font-weight="500">{esc(p['subtitle'])}</text>

  <!-- Status Pill -->
  <rect x="{badge_x:.0f}" y="20" width="{badge_w:.0f}" height="19" rx="9.5" fill="#061224" stroke="{p['status_col']}" stroke-opacity="0.55" stroke-width="0.9"/>
  <circle cx="{badge_x + 10:.0f}" cy="29.5" r="2.7" fill="{p['status_col']}"/>
  <text x="{badge_x + 18:.0f}" y="32.7" fill="{p['status_col']}" font-family="{MONO}" font-size="8.8" font-weight="700" letter-spacing="0.6">{esc(p['status'])}</text>

  <!-- One-line summary -->
  <text x="24" y="59" fill="#a8bcd6" font-family="{SANS}" font-size="12.3">{esc(p['desc'])}</text>

  <!-- Stack chips -->
  {"".join(chips)}

  <!-- Right-side mini visual motif -->
  <g transform="translate(674, 20)">
    {p['motif']}
  </g>
</svg>'''
        save(p["file"], svg)


def make_tech_stack():
    w, h = 860, 268
    cw, ch, gap = 422, 126, 16
    domains = [
        (0, 0, "01", "LANGUAGES", "#38bdf8", ["Python", "TypeScript", "JavaScript", "C++", "C", "SQL", "HTML5", "CSS3"]),
        (1, 0, "02", "FRONTEND & UI", "#60a5fa", ["React", "Next.js", "Tailwind CSS", "Framer Motion", "Recharts"]),
        (0, 1, "03", "BACKEND & APPLIED AI", "#0ea5e9", ["FastAPI", "Flask", "PostgreSQL", "SQLite", "Ollama", "Local RAG", "Scikit-Learn", "REST APIs"]),
        (1, 1, "04", "DEVOPS & INTEGRATIONS", "#7dd3fc", ["Docker", "Git", "GitHub Actions", "Vercel", "Razorpay", "Twilio", "PyPI"]),
    ]

    cards = []
    for col, row, num, title, dot_col, items in domains:
        ox = col * (cw + gap)
        oy = row * (ch + gap)
        # Flow chips across 2 clean rows inside card
        cx, cy = ox + 20, oy + 52
        chips = []
        max_x = ox + cw - 20
        for item in items:
            pw = approx_text_w(item, 11, mono=False) + 28
            if cx + pw > max_x:
                cx = ox + 20
                cy += 32
            chips.append(
                f'<rect x="{cx:.0f}" y="{cy}" width="{pw:.0f}" height="24" rx="6" '
                f'fill="#0c1b36" stroke="#1e355e" stroke-width="0.9"/>'
                f'<circle cx="{cx + 10:.0f}" cy="{cy + 12}" r="2.6" fill="{dot_col}"/>'
                f'<text x="{cx + 19:.0f}" y="{cy + 16}" fill="{INK}" font-family="{SANS}" '
                f'font-size="11" font-weight="500">{esc(item)}</text>'
            )
            cx += pw + 8

        cards.append(f'''
  <g>
    <rect x="{ox}" y="{oy}" width="{cw}" height="{ch}" rx="12" fill="url(#ts-card)"/>
    <rect x="{ox + 0.5}" y="{oy + 0.5}" width="{cw - 1}" height="{ch - 1}" rx="11.5" fill="none" stroke="{BORDER}"/>
    <line x1="{ox + 20}" y1="{oy + 1}" x2="{ox + 120}" y2="{oy + 1}" stroke="{dot_col}" stroke-width="1.5" stroke-opacity="0.75"/>
    <text x="{ox + 20}" y="{oy + 30}" font-family="{MONO}" font-size="10.5" font-weight="700" letter-spacing="1.2">
      <tspan fill="{dot_col}">{num}</tspan>
      <tspan fill="#3a5275"> // </tspan>
      <tspan fill="{INK}">{esc(title)}</tspan>
    </text>
    <text x="{ox + cw - 20}" y="{oy + 30}" fill="{MUTED}" font-family="{MONO}" font-size="9.5" text-anchor="end">{len(items)} tools</text>
    {"".join(chips)}
  </g>''')

    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">
  <defs>
    <linearGradient id="ts-card" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="#0b162b"/>
      <stop offset="100%" stop-color="#07101f"/>
    </linearGradient>
  </defs>
  {"".join(cards)}
</svg>'''
    save("tech-stack.svg", svg)


def make_footer():
    w, h = 860, 68
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">
  <defs>
    <linearGradient id="ft-bg" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#050b14"/>
      <stop offset="50%" stop-color="#091529"/>
      <stop offset="100%" stop-color="#050b14"/>
    </linearGradient>
    <filter id="ft-glow" x="-20%" y="-20%" width="140%" height="140%">
      <feGaussianBlur stdDeviation="1.8" result="b"/>
      <feComposite in="SourceGraphic" in2="b" operator="over"/>
    </filter>
  </defs>
  <rect width="{w}" height="{h}" rx="10" fill="url(#ft-bg)"/>
  <rect x="0.5" y="0.5" width="{w-1}" height="{h-1}" rx="9.5" fill="none" stroke="{BORDER}"/>
  <line x1="20" y1="1.5" x2="{w-20}" y2="1.5" stroke="#1b2f52" stroke-width="1" stroke-opacity="0.5"/>
  <line x1="20" y1="1.5" x2="{w-20}" y2="1.5" stroke="{CYAN}" stroke-width="1.5"
        stroke-dasharray="76,744" stroke-dashoffset="820" filter="url(#ft-glow)">
    <animate attributeName="stroke-dashoffset" from="820" to="-820" dur="5s" repeatCount="indefinite"/>
  </line>
  <circle cx="30" cy="34" r="3" fill="{CYAN}">
    <animate attributeName="opacity" values="1;0.4;1" dur="2s" repeatCount="indefinite"/>
  </circle>
  <text x="42" y="38" fill="{SLATE}" font-family="{MONO}" font-size="11.5">
    <tspan fill="{CYAN}">jachin@systems</tspan> ~ $ echo <tspan fill="{INK}">"build with clarity."</tspan>
  </text>
  <text x="{w-28}" y="38" fill="{MUTED}" font-family="{MONO}" font-size="10.5" text-anchor="end">
    2026 <tspan fill="#2d4770">&#183;</tspan> <tspan fill="#cbd5e1">Jachin Samuel J</tspan> <tspan fill="#2d4770">&#183;</tspan> <tspan fill="{CYAN}">India</tspan>
  </text>
</svg>'''
    save("footer.svg", svg)


if __name__ == "__main__":
    make_hero()
    make_buttons()
    make_section_headers()
    make_projects()
    make_tech_stack()
    make_footer()
