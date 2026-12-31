"""Generate the colourful, playful profile graphics (pure SVG, no JS).

hero.svg   animated pastel hero with a typing role line
stats.svg  four sticker-style stat cards from data/contributions.json
stack.svg  bouncing skill chips
wave.svg   footer wave
squiggle.svg  section divider
"""

import json
from pathlib import Path
from xml.sax.saxutils import escape

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "assets/playful"
OUT.mkdir(parents=True, exist_ok=True)
FONT = "'Trebuchet MS', 'Segoe UI', Helvetica, Arial, sans-serif"
MONO = "ui-monospace, SFMono-Regular, Menlo, Consolas, monospace"
INK, PINK, YEL, MINT, SKY, LAV = "#2b2350", "#ff5c8a", "#ffd166", "#5eead4", "#7dd3fc", "#c4b5fd"

# ---------------- hero ----------------
ROLES = ["AI / ML explorer", "Scientific ML tinkerer", "Open-source contributor", "Building NeuralPeriod"]
LOOP, SLOT = 12.0, 3.0
CH = 17.2  # px per char @ 28px mono
h = [f'''<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="380" viewBox="0 0 1000 380">
<title>Hi, I'm Rishikesh Kumar</title>
<defs>
<linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#ffe3ef"/><stop offset=".5" stop-color="#fff1d6"/><stop offset="1" stop-color="#d9f3ff"/></linearGradient>
<linearGradient id="t" x1="0" x2="1"><stop offset="0" stop-color="{PINK}"/><stop offset="1" stop-color="#8b5cf6"/></linearGradient>
</defs>
<rect width="1000" height="380" rx="24" fill="url(#bg)"/>
<circle cx="110" cy="80" r="70" fill="{PINK}" fill-opacity=".25"><animate attributeName="cy" values="80;110;80" dur="6s" repeatCount="indefinite"/></circle>
<circle cx="900" cy="300" r="90" fill="{SKY}" fill-opacity=".35"><animate attributeName="cy" values="300;270;300" dur="7s" repeatCount="indefinite"/></circle>
<circle cx="880" cy="70" r="46" fill="{YEL}" fill-opacity=".55"><animate attributeName="r" values="46;54;46" dur="4s" repeatCount="indefinite"/></circle>
<circle cx="70" cy="310" r="40" fill="{MINT}" fill-opacity=".45"><animate attributeName="cx" values="70;100;70" dur="5s" repeatCount="indefinite"/></circle>
<g fill="{YEL}" stroke="{INK}" stroke-width="3" stroke-linejoin="round"><path d="M905 150l9 19 21 3-15 15 4 21-19-10-19 10 4-21-15-15 21-3z"><animateTransform attributeName="transform" type="rotate" values="0 905 175;20 905 175;0 820 175" dur="4s" repeatCount="indefinite"/></path></g>
<path d="M150 330q20-30 40 0t40 0 40 0" fill="none" stroke="{PINK}" stroke-width="6" stroke-linecap="round"/>
<text x="500" y="125" text-anchor="middle" font-family="{FONT}" font-size="30" font-weight="700" fill="{INK}">Hey there, I'm</text>
<text x="500" y="205" text-anchor="middle" font-family="{FONT}" font-size="76" font-weight="800" fill="url(#t)">Rishikesh Kumar</text>
<rect x="250" y="240" width="500" height="64" rx="32" fill="#fff" stroke="{INK}" stroke-width="3"/>
<text x="285" y="284" font-family="{MONO}" font-size="28" font-weight="700" fill="{PINK}">&gt;</text>''']
for i, role in enumerate(ROLES):
    n, start, end = len(role), i * SLOT, (i + 1) * SLOT
    w = n * CH
    t0, t1, t2 = start / LOOP, (start + 1.2) / LOOP, (end - 0.2) / LOOP
    steps = max(n, 1)
    vals, keys = ["0"], [f"{max(t0 - 0.0001, 0):.4f}"] if i else ["0"]
    keys = ["0"]
    vals = ["0"]
    if i:
        keys.append(f"{t0:.5f}"); vals.append("0")
    for k in range(1, steps + 1):
        keys.append(f"{t0 + (t1 - t0) * k / steps:.5f}"); vals.append(f"{w * k / steps:.1f}")
    keys.append(f"{t2:.5f}"); vals.append(f"{w:.1f}")
    keys.append(f"{(end) / LOOP:.5f}"); vals.append("0")
    if end < LOOP:
        keys.append("1"); vals.append("0")
    h.append(f'<clipPath id="r{i}"><rect x="318" y="250" height="44" width="0"><animate attributeName="width" calcMode="discrete" values="{";".join(vals)}" keyTimes="{";".join(keys)}" dur="{LOOP}s" repeatCount="indefinite"/></rect></clipPath>')
    h.append(f'<text x="318" y="282" font-family="{MONO}" font-size="28" font-weight="700" fill="{INK}" clip-path="url(#r{i})" xml:space="preserve">{escape(role)}</text>')
h.append(f'<rect x="318" y="254" width="4" height="36" fill="{PINK}"><animate attributeName="opacity" values="1;0;1" dur="1s" repeatCount="indefinite"/></rect></svg>')
(OUT / "hero.svg").write_text("\n".join(h))

# ---------------- stats ----------------
d = json.loads((ROOT / "data/contributions.json").read_text())
cards = [("Repositories", d.get("public_repositories", 0), PINK, "#ffe3ef"),
         ("Merged PRs", d.get("external_merged_prs", 0), "#f59e0b", "#fff1d6"),
         ("Followers", d.get("followers", 0), "#14b8a6", "#d5f7f0"),
         ("Following", d.get("following", 0), "#6366f1", "#e4e6ff")]
s = ['<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="170" viewBox="0 0 1000 170"><title>GitHub stats</title>']
cw, gap = 215, 30
for i, (label, val, col, bg) in enumerate(cards):
    x = 25 + i * (cw + gap)
    s.append(f'<g><rect x="{x+5}" y="25" width="{cw}" height="120" rx="20" fill="{INK}"/>'
             f'<rect x="{x}" y="20" width="{cw}" height="120" rx="20" fill="{bg}" stroke="{INK}" stroke-width="3"/>'
             f'<text x="{x+24}" y="62" font-family="{FONT}" font-size="16" font-weight="700" fill="{INK}" fill-opacity=".7">{label}</text>'
             f'<text x="{x+24}" y="118" font-family="{FONT}" font-size="52" font-weight="800" fill="{col}">{val}</text>'
             f'<animateTransform attributeName="transform" type="translate" values="0 0;0 -5;0 0" dur="{3+i*.6:.1f}s" repeatCount="indefinite"/></g>')
s.append("</svg>")
(OUT / "stats.svg").write_text("\n".join(s))

# ---------------- stack ----------------
chips = [("Python", "#ffe08a"), ("PyTorch", "#ffb4c8"), ("NumPy", "#a5e3ff"), ("Matplotlib", "#d3c8ff"), ("Git", "#ffc9a3"), ("GitHub Actions", "#a8f0c6")]
k = ['<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="100" viewBox="0 0 1000 100"><title>Tech stack</title>']
ws = [len(n) * 12 + 44 for n, _ in chips]
x = (1000 - (sum(ws) + 18 * (len(chips) - 1))) / 2
for i, ((n, c), w) in enumerate(zip(chips, ws)):
    k.append(f'<g><rect x="{x+4:.0f}" y="34" width="{w}" height="44" rx="22" fill="{INK}"/><rect x="{x:.0f}" y="30" width="{w}" height="44" rx="22" fill="{c}" stroke="{INK}" stroke-width="3"/>'
             f'<text x="{x+w/2:.0f}" y="58" text-anchor="middle" font-family="{FONT}" font-size="16" font-weight="700" fill="{INK}">{n}</text>'
             f'<animateTransform attributeName="transform" type="translate" values="0 0;0 -6;0 0" dur="{2.4+i*.35:.2f}s" repeatCount="indefinite"/></g>')
    x += w + 18
k.append("</svg>")
(OUT / "stack.svg").write_text("\n".join(k))

# ---------------- wave + squiggle ----------------
(OUT / "wave.svg").write_text(f'''<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="150" viewBox="0 0 1000 150"><title>Thanks for stopping by</title>
<path fill="{SKY}" fill-opacity=".55"><animate attributeName="d" dur="6s" repeatCount="indefinite" values="M0 70C250 20 450 120 700 60S950 40 1000 70V150H0Z;M0 60C250 110 450 20 700 80S950 90 1000 60V150H0Z;M0 70C250 20 450 120 700 60S950 40 1000 70V150H0Z"/></path>
<path fill="{PINK}" fill-opacity=".5"><animate attributeName="d" dur="4.5s" repeatCount="indefinite" values="M0 95C200 65 420 125 650 90S900 75 1000 100V150H0Z;M0 90C200 125 420 65 650 100S900 115 1000 90V150H0Z;M0 95C200 65 420 125 650 90S900 75 1000 100V150H0Z"/></path>
<text x="500" y="132" text-anchor="middle" font-family="{FONT}" font-size="20" font-weight="700" fill="{INK}">Thanks for stopping by! Let's build something fun.</text></svg>''')
sq = "M20 14" + "".join(f"q15 -14 30 0t30 0" for _ in range(1)) 
path = "M20 14" + "q15-12 30 0t30 0" * 15
(OUT / "squiggle.svg").write_text(f'''<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="28" viewBox="0 0 1000 28"><path d="{path}" fill="none" stroke="{PINK}" stroke-width="4" stroke-linecap="round" stroke-dasharray="6 10"><animate attributeName="stroke-dashoffset" values="0;-32" dur="1.5s" repeatCount="indefinite"/></path></svg>''')
print("Generated playful assets")
