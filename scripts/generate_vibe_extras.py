"""Generate decorative vibe-coding assets: divider, flow, stack chips, footer wave."""

from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "assets/vibe"
OUT.mkdir(parents=True, exist_ok=True)
MONO = "ui-monospace, SFMono-Regular, Menlo, Consolas, monospace"
GRAD = '''<linearGradient id="g" x1="0" x2="1"><stop offset="0" stop-color="#a78bfa"/><stop offset=".5" stop-color="#f0abfc"/><stop offset="1" stop-color="#67e8f9"/></linearGradient>'''

# 1) divider -----------------------------------------------------------------
(OUT / "divider.svg").write_text(f'''<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="24" viewBox="0 0 1000 24">
<defs><linearGradient id="g" gradientUnits="userSpaceOnUse" x1="20" x2="980"><stop offset="0" stop-color="#a78bfa"/><stop offset=".5" stop-color="#f0abfc"/><stop offset="1" stop-color="#67e8f9"/></linearGradient>
<linearGradient id="s" gradientUnits="userSpaceOnUse" x1="-300" x2="0"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset=".5" stop-color="#fff" stop-opacity=".9"/><stop offset="1" stop-color="#fff" stop-opacity="0"/>
<animateTransform attributeName="gradientTransform" type="translate" from="0 0" to="1300 0" dur="4s" repeatCount="indefinite"/></linearGradient></defs>
<line x1="20" y1="12" x2="980" y2="12" stroke="url(#g)" stroke-opacity=".35" stroke-width="2" stroke-linecap="round"/>
<line x1="20" y1="12" x2="980" y2="12" stroke="url(#s)" stroke-width="2" stroke-linecap="round"/>
<g fill="#f0abfc"><circle cx="500" cy="12" r="3.5"><animate attributeName="r" values="3;5;3" dur="2s" repeatCount="indefinite"/></circle></g>
<circle cx="480" cy="12" r="2" fill="#a78bfa"/><circle cx="520" cy="12" r="2" fill="#67e8f9"/>
</svg>''')

# 2) flow --------------------------------------------------------------------
steps = [("IDEA", "#a78bfa"), ("PROMPT", "#f0abfc"), ("BUILD", "#67e8f9"), ("TEST", "#a5b4fc"), ("SHIP", "#86efac")]
parts = [f'<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="130" viewBox="0 0 1000 130"><title>Idea, prompt, build, test, ship, repeat</title><defs>{GRAD}</defs>']
w, gap, x = 140, 52, 46
centers = []
for i, (name, c) in enumerate(steps):
    parts.append(f'<rect x="{x}" y="35" width="{w}" height="56" rx="14" fill="#0d0a1a" stroke="{c}" stroke-opacity=".6"/>')
    parts.append(f'<rect x="{x}" y="35" width="{w}" height="56" rx="14" fill="{c}" fill-opacity="0">'
                 f'<animate attributeName="fill-opacity" values="0;.22;0;0" keyTimes="0;{(i*.18):.2f};{(i*.18+.18):.2f};1" dur="6s" repeatCount="indefinite"/></rect>')
    parts.append(f'<text x="{x+w/2}" y="69" text-anchor="middle" font-family="{MONO}" font-size="16" letter-spacing="3" fill="{c}">{name}</text>')
    centers.append(x + w)
    if i < len(steps) - 1:
        a, b = x + w + 6, x + w + gap - 6
        parts.append(f'<line x1="{a}" y1="63" x2="{b}" y2="63" stroke="{c}" stroke-opacity=".5" stroke-dasharray="2 4" stroke-linecap="round"/>')
        parts.append(f'<circle r="3" fill="{c}"><animateMotion dur="1.6s" begin="{i*.3}s" repeatCount="indefinite" path="M{a} 63 L{b} 63"/></circle>')
    x += w + gap
parts.append(f'<path d="M{x-gap-w/2} 100 C{x-gap-w/2} 125 {46+w/2} 125 {46+w/2} 100" fill="none" stroke="url(#g)" stroke-opacity=".5" stroke-dasharray="2 5" stroke-linecap="round"/>')
parts.append(f'<text x="500" y="124" text-anchor="middle" font-family="{MONO}" font-size="11" letter-spacing="4" fill="#6d5fa8">REPEAT</text></svg>')
(OUT / "flow.svg").write_text("\n".join(parts))

# 3) stack chips -------------------------------------------------------------
chips = [("Python", "#a78bfa"), ("PyTorch", "#f0abfc"), ("NumPy", "#67e8f9"), ("Matplotlib", "#a5b4fc"), ("Git", "#fdba74"), ("GitHub Actions", "#86efac")]
parts = ['<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="90" viewBox="0 0 1000 90"><title>Tech stack</title>']
widths = [len(n) * 11 + 46 for n, _ in chips]
x = (1000 - (sum(widths) + 16 * (len(chips) - 1))) / 2
for i, ((n, c), cw) in enumerate(zip(chips, widths)):
    parts.append(f'<g><rect x="{x:.0f}" y="25" width="{cw}" height="40" rx="20" fill="#0d0a1a" stroke="{c}" stroke-opacity=".6"/>'
                 f'<circle cx="{x+22:.0f}" cy="45" r="4" fill="{c}"><animate attributeName="opacity" values="1;.3;1" dur="{2+i*.4:.1f}s" repeatCount="indefinite"/></circle>'
                 f'<text x="{x+36:.0f}" y="50" font-family="{MONO}" font-size="14" fill="{c}">{n}</text>'
                 f'<animateTransform attributeName="transform" type="translate" values="0 0;0 -4;0 0" dur="{3+i*.5:.1f}s" repeatCount="indefinite"/></g>')
    x += cw + 16
parts.append("</svg>")
(OUT / "stack.svg").write_text("\n".join(parts))

# 4) footer wave -------------------------------------------------------------
(OUT / "wave.svg").write_text(f'''<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="140" viewBox="0 0 1000 140"><defs>{GRAD}</defs>
<path fill="url(#g)" fill-opacity=".25"><animate attributeName="d" dur="7s" repeatCount="indefinite" values="M0 70 C250 20 450 120 700 60 S950 40 1000 70 V140 H0Z;M0 60 C250 110 450 20 700 80 S950 90 1000 60 V140 H0Z;M0 70 C250 20 450 120 700 60 S950 40 1000 70 V140 H0Z"/></path>
<path fill="url(#g)" fill-opacity=".45"><animate attributeName="d" dur="5s" repeatCount="indefinite" values="M0 90 C200 60 420 120 650 85 S900 70 1000 95 V140 H0Z;M0 85 C200 120 420 60 650 95 S900 110 1000 85 V140 H0Z;M0 90 C200 60 420 120 650 85 S900 70 1000 95 V140 H0Z"/></path>
<text x="500" y="122" text-anchor="middle" font-family="{MONO}" font-size="13" letter-spacing="5" fill="#fff" fill-opacity=".85">KEEP VIBING · KEEP SHIPPING</text></svg>''')
print("Generated vibe extras")
