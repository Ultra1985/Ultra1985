"""Generate the vibe-coding hero: neon gradient title + typing terminal (SMIL)."""

from pathlib import Path
from xml.sax.saxutils import escape

ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "assets/neural/vibe-hero.svg"
W, H = 1000, 430
MONO = "ui-monospace, SFMono-Regular, Menlo, Consolas, monospace"
LOOP = 16.0
CHAR = 10.9  # px per char at 18px monospace

LINES = [  # (text, color, start_s, seconds_to_type)
    ("$ vibe --mode scientific-ml --ship fast", "#e9d5ff", 0.6, 2.2),
    ("> prompt: teach a neural net to hear frequencies", "#f0abfc", 3.2, 3.0),
    ("  building NeuralPeriod ........ done", "#67e8f9", 6.6, 2.2),
    ("  harmonic layers · OOD tests · reproducible runs", "#a5b4fc", 9.0, 2.6),
    ("✓ shipped. next idea loading", "#86efac", 12.0, 1.8),
]

o = [f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">
<title>Rishikesh Kumar — vibe coding</title>
<defs>
  <linearGradient id="g" x1="0" x2="1"><stop offset="0" stop-color="#a78bfa"/><stop offset=".5" stop-color="#f0abfc"/><stop offset="1" stop-color="#67e8f9"/></linearGradient>
  <radialGradient id="o1"><stop offset="0" stop-color="#7c3aed" stop-opacity=".55"/><stop offset="1" stop-color="#7c3aed" stop-opacity="0"/></radialGradient>
  <radialGradient id="o2"><stop offset="0" stop-color="#ec4899" stop-opacity=".4"/><stop offset="1" stop-color="#ec4899" stop-opacity="0"/></radialGradient>
  <radialGradient id="o3"><stop offset="0" stop-color="#22d3ee" stop-opacity=".35"/><stop offset="1" stop-color="#22d3ee" stop-opacity="0"/></radialGradient>
</defs>
<rect width="{W}" height="{H}" rx="16" fill="#07050f"/>
<circle cx="180" cy="120" r="230" fill="url(#o1)"><animate attributeName="cx" values="180;260;180" dur="9s" repeatCount="indefinite"/></circle>
<circle cx="840" cy="90" r="210" fill="url(#o2)"><animate attributeName="cy" values="90;170;90" dur="11s" repeatCount="indefinite"/></circle>
<circle cx="560" cy="400" r="240" fill="url(#o3)"><animate attributeName="cx" values="560;430;560" dur="13s" repeatCount="indefinite"/></circle>
<text x="500" y="82" text-anchor="middle" font-family="Inter, Helvetica, Arial, sans-serif" font-size="52" font-weight="700" letter-spacing="2" fill="url(#g)">RISHIKESH KUMAR</text>
<text x="500" y="114" text-anchor="middle" font-family="{MONO}" font-size="15" letter-spacing="4" fill="#a5b4fc">VIBE CODING  ×  AI RESEARCH  ×  OPEN SOURCE</text>
<rect x="150" y="140" width="700" height="260" rx="14" fill="#0d0a1a" fill-opacity=".85" stroke="#a78bfa" stroke-opacity=".35"/>
<circle cx="176" cy="162" r="6" fill="#ff5f57"/><circle cx="198" cy="162" r="6" fill="#febc2e"/><circle cx="220" cy="162" r="6" fill="#28c840"/>
<text x="500" y="167" text-anchor="middle" font-family="{MONO}" font-size="12" fill="#6d5fa8">ultra1985 — zsh — vibe</text>
<line x1="150" y1="182" x2="850" y2="182" stroke="#a78bfa" stroke-opacity=".2"/>''']

y = 220
for i, (text, color, start, secs) in enumerate(LINES):
    n = len(text)
    width = n * CHAR
    steps = max(n, 1)
    t0, t1 = start / LOOP, (start + secs) / LOOP
    vals, keys = ["0"], ["0"]
    for k in range(1, steps + 1):
        vals.append(f"{width * k / steps:.1f}")
        keys.append(f"{t0 + (t1 - t0) * k / steps:.5f}")
    vals += [f"{width:.1f}", "0"]
    keys += ["0.99", "1"]
    o.append(f'<clipPath id="c{i}"><rect x="178" y="{y-20}" height="28" width="0">'
             f'<animate attributeName="width" calcMode="discrete" values="{";".join(vals)}" '
             f'keyTimes="{";".join(keys)}" dur="{LOOP}s" repeatCount="indefinite"/></rect></clipPath>')
    o.append(f'<text x="178" y="{y}" font-family="{MONO}" font-size="18" fill="{color}" '
             f'xml:space="preserve" clip-path="url(#c{i})">{escape(text)}</text>')
    y += 34

# cursor follows the typing head (discrete steps), then blinks
cx, cy, ck = ["178"], [str(220 - 20)], ["0"]
yy = 220
for text, _c, start, secs in LINES:
    n = len(text)
    for k in range(1, n + 1):
        cx.append(f"{178 + CHAR * k:.1f}"); cy.append(str(yy - 20))
        ck.append(f"{(start + secs * k / n) / LOOP:.5f}")
    yy += 34
cx += [cx[-1], "178"]; cy += [cy[-1], str(200)]; ck += ["0.99", "1"]
o.append(f'<rect width="10" height="20" fill="#f0abfc" x="178" y="200">'
         f'<animate attributeName="x" calcMode="discrete" values="{";".join(cx)}" keyTimes="{";".join(ck)}" dur="{LOOP}s" repeatCount="indefinite"/>'
         f'<animate attributeName="y" calcMode="discrete" values="{";".join(cy)}" keyTimes="{";".join(ck)}" dur="{LOOP}s" repeatCount="indefinite"/>'
         f'<animate attributeName="opacity" values="1;0;1" dur="1s" repeatCount="indefinite"/></rect>')
o.append("</svg>")
OUTPUT.write_text("\n".join(o), encoding="utf-8")
print("Generated", OUTPUT)
