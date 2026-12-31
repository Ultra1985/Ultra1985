"""Generate an animated 'gateway flow' hero banner (pure SVG, no JS).

GitHub READMEs cannot run JavaScript, iframes or React, so the Nexus
Gateway look (dotted bezier flows converging on a minimal card, with
particles travelling along them) is rebuilt with SVG + SMIL animation.
"""

import random
from pathlib import Path
from xml.sax.saxutils import escape

ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "assets/neural/gateway-flow.svg"

W, H = 1000, 540
CX, CY = W / 2, H / 2
PATHS = 44

random.seed(1985)  # deterministic output -> clean diffs

FONT = "Inter, 'Helvetica Neue', Arial, sans-serif"
MONO = "ui-monospace, SFMono-Regular, Menlo, Consolas, monospace"

out = [f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">
<title>Ultra1985 — Gateway Flow</title>
<desc>Animated dotted data flows converging on a profile card.</desc>
<defs>
  <radialGradient id="glow" cx="50%" cy="50%" r="55%">
    <stop offset="0%" stop-color="#190c2a" stop-opacity="0.9"/>
    <stop offset="100%" stop-color="#000" stop-opacity="0"/>
  </radialGradient>
  <pattern id="dither" width="2" height="2" patternUnits="userSpaceOnUse">
    <rect width="1" height="1" fill="#fff"/><rect x="1" y="1" width="1" height="1" fill="#fff"/>
  </pattern>
  <linearGradient id="sweep" gradientUnits="userSpaceOnUse" x1="-340" y1="0" x2="0" y2="0">
    <stop offset="0" stop-color="#fff" stop-opacity="0"/>
    <stop offset="0.5" stop-color="#fff" stop-opacity="0.55"/>
    <stop offset="1" stop-color="#fff" stop-opacity="0"/>
    <animateTransform attributeName="gradientTransform" type="translate"
      from="0 0" to="680 0" dur="5s" repeatCount="indefinite"/>
  </linearGradient>
</defs>
<rect width="{W}" height="{H}" rx="16" fill="#000"/>
<rect width="{W}" height="{H}" rx="16" fill="url(#glow)"/>
<g fill="none" stroke="#fff" stroke-opacity="0.32" stroke-width="1.2" stroke-dasharray="1 4" stroke-linecap="round">''']

particles = []
for i in range(PATHS):
    left = i % 2 == 0
    y0 = (i / PATHS) * H * 1.4 - H * 0.2
    x0 = 0 if left else W
    p1x = CX * 0.5 if left else W - CX * 0.5
    p2x = CX * 0.8 if left else W - CX * 0.8
    d = f"M{x0:.0f} {y0:.1f} C{p1x:.1f} {y0:.1f} {p2x:.1f} {CY:.0f} {CX:.0f} {CY:.0f}"
    out.append(f'<path d="{d}"/>')
    dur = random.uniform(5.0, 9.0)
    begin = -random.uniform(0, dur)
    particles.append((d, dur, begin))
out.append("</g>")

out.append('<g fill="#fff" fill-opacity="0.75">')
for d, dur, begin in particles:
    out.append(
        f'<rect x="-1.5" y="-1.5" width="3" height="3">'
        f'<animateMotion dur="{dur:.1f}s" begin="{begin:.1f}s" '
        f'repeatCount="indefinite" path="{d}"/></rect>'
    )
out.append("</g>")

# --- card -----------------------------------------------------------------
cw, ch = 360, 400
cx0, cy0 = CX - cw / 2, CY - ch / 2
out.append(f'''<g transform="translate({cx0:.0f} {cy0:.0f})">
  <rect width="{cw}" height="{ch}" rx="18" fill="#000" fill-opacity="0.96"/>
  <rect x="0.5" y="0.5" width="{cw-1}" height="{ch-1}" rx="18" fill="none" stroke="#fff" stroke-opacity="0.07"/>
  <rect x="0.5" y="0.5" width="{cw-1}" height="{ch-1}" rx="18" fill="none" stroke="url(#sweep)" stroke-width="1"/>
''')

def t(x, y, s, size, fill="#cbd5e1", weight=200, ls=0, anchor="middle", family=FONT, op=1):
    out.append(
        f'<text x="{x}" y="{y}" font-family="{family}" font-size="{size}" '
        f'font-weight="{weight}" letter-spacing="{ls}" text-anchor="{anchor}" '
        f'fill="{fill}" fill-opacity="{op}">{escape(s)}</text>'
    )

# icon tile (cpu glyph)
out.append('''  <g transform="translate(156 30)">
    <rect width="48" height="48" rx="12" fill="#000" fill-opacity="0.5" stroke="#334155" stroke-opacity="0.6"/>
    <g fill="none" stroke="#e2e8f0" stroke-width="1.4" stroke-linecap="round">
      <rect x="15" y="15" width="18" height="18" rx="3"/>
      <rect x="20" y="20" width="8" height="8" rx="1.5"/>
      <path d="M20 10v5M28 10v5M20 33v5M28 33v5M10 20h5M10 28h5M33 20h5M33 28h5"/>
    </g>
  </g>''')

t(180, 118, "RISHIKESH KUMAR", 26, "#fff", 100, 3)
t(180, 142, "Artificial Intelligence & Machine Learning", 11.5, "#64748b", 200, 0.3)
t(180, 160, "Neural networks · Scientific ML · Open source", 11.5, "#64748b", 200, 0.3)

def field(y, label, value):
    t(24, y, label, 9.5, "#94a3b8", 300, 2.2, "start")
    out.append(
        f'<rect x="24" y="{y+8}" width="{cw-48}" height="34" rx="8" fill="#000" '
        f'fill-opacity="0.8" stroke="#1e293b" stroke-opacity="0.9"/>'
    )
    t(36, y + 30, value, 12, "#e2e8f0", 200, 0.2, "start")

field(196, "FOCUS", "Harmonic neural representations")
field(258, "ACTIVE RESEARCH", "NeuralPeriod")

# status line
out.append(f'<circle cx="26" cy="326" r="3" fill="#ad44ee"><animate attributeName="opacity" values="1;0.25;1" dur="2.4s" repeatCount="indefinite"/></circle>')
t(36, 330, "RESEARCH IN PROGRESS", 9.5, "#94a3b8", 300, 2, "start")

# button
out.append(f'''<g transform="translate(24 344)">
    <rect width="{cw-48}" height="38" rx="8" fill="#0a0a0a" stroke="#fff" stroke-opacity="0.1"/>
    <rect width="{cw-48}" height="38" rx="8" fill="none" stroke="url(#sweep)" stroke-opacity="0.9"/>
  </g>''')
t(180, 368, "VIEW NEURALPERIOD", 11, "#fff", 300, 3)
out.append("</g>")

# footer caption under the card is inside canvas margin
t(CX, H - 14, "ultra1985@neural-core:~$  initialize uplink", 10.5, "#475569", 300, 1.5, "middle", MONO)

# dither overlay (top layer, very subtle like the reference)
out.append(f'<rect width="{W}" height="{H}" rx="16" fill="url(#dither)" opacity="0.06" pointer-events="none"/>')
out.append("</svg>")

OUTPUT.parent.mkdir(parents=True, exist_ok=True)
OUTPUT.write_text("\n".join(out), encoding="utf-8")
print(f"Generated: {OUTPUT}")
