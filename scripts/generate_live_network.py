"""Generate a live-looking neural network (pure SVG + SMIL, no JS).

Signals travel along every connection, neurons pulse as a forward pass sweeps
through the layers, and the HUD counters (epoch / loss / accuracy) tick once
per second on a 60 s loop. It is a visual simulation, not real training data.
"""

import math
import random
from pathlib import Path
from xml.sax.saxutils import escape

ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "assets/neural/live-network.svg"

W, H = 1000, 520
LAYERS = [5, 8, 8, 5, 3]
X0, X1 = 130, 870
TOP, BOT = 110, 400
PASS = 5.0  # seconds per forward pass
RED, SOFT = "#ef4444", "#fca5a5"
MONO = "ui-monospace, SFMono-Regular, Menlo, Consolas, monospace"

random.seed(1985)

# node coordinates
nodes = []
for li, n in enumerate(LAYERS):
    x = X0 + li * (X1 - X0) / (len(LAYERS) - 1)
    ys = [TOP + (BOT - TOP) * (j + 0.5) / n for j in range(n)]
    nodes.append([(x, y) for y in ys])

o = [f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">
<title>Ultra1985 — Live neural network</title>
<desc>Animated neural network; counters update every second.</desc>
<defs>
  <radialGradient id="bg" cx="50%" cy="50%" r="70%">
    <stop offset="0" stop-color="#21090e"/><stop offset="1" stop-color="#050203"/>
  </radialGradient>
  <filter id="glow" x="-100%" y="-100%" width="300%" height="300%">
    <feGaussianBlur stdDeviation="3" result="b"/>
    <feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge>
  </filter>
</defs>
<rect width="{W}" height="{H}" rx="16" fill="url(#bg)"/>
<rect x="12" y="12" width="{W-24}" height="{H-24}" rx="12" fill="none" stroke="#63212a" stroke-width="2"/>
<g font-family="{MONO}">
<text x="35" y="42" font-size="15" fill="{RED}">NIM/UNIX // LIVE NEURAL NETWORK</text>
<text x="965" y="42" font-size="13" fill="#a85c64" text-anchor="end">SIM_01</text>
<line x1="35" y1="58" x2="965" y2="58" stroke="#63212a" opacity=".8"/>
</g>''']

# connections
o.append(f'<g stroke="{RED}" stroke-opacity="0.16" stroke-width="1">')
edges = []
for li in range(len(LAYERS) - 1):
    for a in nodes[li]:
        for b in nodes[li + 1]:
            edges.append((li, a, b))
            o.append(f'<line x1="{a[0]:.1f}" y1="{a[1]:.1f}" x2="{b[0]:.1f}" y2="{b[1]:.1f}"/>')
o.append("</g>")

# travelling signals (subset of edges, staggered along the pass)
o.append(f'<g fill="{SOFT}" filter="url(#glow)">')
for li, a, b in edges:
    if random.random() > 0.38:
        continue
    d = f"M{a[0]:.1f} {a[1]:.1f} L{b[0]:.1f} {b[1]:.1f}"
    dur = random.uniform(1.6, 3.2)
    begin = -random.uniform(0, dur)
    o.append(
        f'<circle r="2.2"><animateMotion dur="{dur:.2f}s" begin="{begin:.2f}s" '
        f'repeatCount="indefinite" path="{d}"/>'
        f'<animate attributeName="opacity" values="0;1;1;0" keyTimes="0;.15;.85;1" '
        f'dur="{dur:.2f}s" begin="{begin:.2f}s" repeatCount="indefinite"/></circle>'
    )
o.append("</g>")

# neurons: idle shimmer + forward-pass flash per layer
for li, layer in enumerate(nodes):
    delay = li * (PASS / (len(LAYERS) + 1))
    for (x, y) in layer:
        shim = random.uniform(2.0, 4.5)
        o.append(
            f'<circle cx="{x:.1f}" cy="{y:.1f}" r="9" fill="#1a0a0d" stroke="{RED}" stroke-opacity=".7"/>'
            f'<circle cx="{x:.1f}" cy="{y:.1f}" r="4.5" fill="{RED}" filter="url(#glow)">'
            f'<animate attributeName="opacity" values=".35;.7;.35" dur="{shim:.2f}s" '
            f'begin="{-random.uniform(0, shim):.2f}s" repeatCount="indefinite"/></circle>'
            f'<circle cx="{x:.1f}" cy="{y:.1f}" r="4.5" fill="#fff" opacity="0">'
            f'<animate attributeName="opacity" values="0;0;1;0;0" '
            f'keyTimes="0;{delay/PASS:.3f};{(delay+0.35)/PASS:.3f};{(delay+0.9)/PASS:.3f};1" '
            f'dur="{PASS}s" repeatCount="indefinite"/>'
            f'<animate attributeName="r" values="4.5;4.5;8;4.5;4.5" '
            f'keyTimes="0;{delay/PASS:.3f};{(delay+0.35)/PASS:.3f};{(delay+0.9)/PASS:.3f};1" '
            f'dur="{PASS}s" repeatCount="indefinite"/></circle>'
        )

# layer labels
names = ["INPUT", "HIDDEN 1", "HIDDEN 2", "HIDDEN 3", "OUTPUT"]
o.append(f'<g font-family="{MONO}" font-size="11" fill="#a85c64" text-anchor="middle">')
for li, layer in enumerate(nodes):
    o.append(f'<text x="{layer[0][0]:.0f}" y="{BOT+34}">{names[li]}</text>')
o.append("</g>")

# --- per-second HUD ---------------------------------------------------------
LOOP = 60

def ticker(x, y, label, fn, size=20, color=SOFT):
    o.append(f'<text x="{x}" y="{y-24}" font-family="{MONO}" font-size="10" fill="#a85c64" letter-spacing="2">{label}</text>')
    for k in range(LOOP):
        a, b = k / LOOP, (k + 1) / LOOP
        kt = f"0;{a:.5f};{b:.5f};1" if k < LOOP - 1 else f"0;{a:.5f};1;1"
        vals = "0;1;0;0" if k < LOOP - 1 else "0;1;1;1"
        if k == 0:
            kt, vals = f"0;{b:.5f};1", "1;0;0"
        o.append(
            f'<text x="{x}" y="{y}" font-family="{MONO}" font-size="{size}" fill="{color}" opacity="0">'
            f'{escape(fn(k))}'
            f'<animate attributeName="opacity" calcMode="discrete" values="{vals}" keyTimes="{kt}" '
            f'dur="{LOOP}s" repeatCount="indefinite"/></text>'
        )

loss = lambda k: 0.04 + 1.1 * math.exp(-k / 11) + 0.012 * math.sin(k * 1.7)
acc = lambda k: 99.2 - 61 * math.exp(-k / 13) + 0.25 * math.sin(k * 1.3)

ticker(60, 490, "EPOCH", lambda k: f"{k+1:03d}/060")
ticker(300, 490, "LOSS", lambda k: f"{loss(k):.4f}")
ticker(500, 490, "ACCURACY", lambda k: f"{acc(k):.2f}%")
ticker(740, 490, "T+", lambda k: f"{k:02d}s")

# seconds progress bar
o.append(f'<rect x="35" y="505" width="930" height="2" fill="#2a0d13"/>'
         f'<rect x="35" y="505" width="0" height="2" fill="{RED}">'
         f'<animate attributeName="width" values="0;930" dur="{LOOP}s" repeatCount="indefinite"/></rect>')
o.append(f'<text x="965" y="490" font-family="{MONO}" font-size="10" fill="#63212a" text-anchor="end">SIMULATED // 60s LOOP</text>')
o.append("</svg>")

OUTPUT.write_text("\n".join(o), encoding="utf-8")
print(f"Generated: {OUTPUT} ({OUTPUT.stat().st_size} bytes)")
