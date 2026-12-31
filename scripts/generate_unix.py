
"""Generate a retro UNIX scientific research console."""

import math
from pathlib import Path
from xml.sax.saxutils import escape

ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "assets/research/unix-console.svg"

WIDTH = 1000
HEIGHT = 780

RED = "#ad44ee"
BRIGHT = "#daa4fc"
DIM = "#835ba8"
BACKGROUND = "#040306"

parts = [
    f'<svg xmlns="http://www.w3.org/2000/svg" '
    f'width="{WIDTH}" height="{HEIGHT}" '
    f'viewBox="0 0 {WIDTH} {HEIGHT}">',
    """
    <title>Ultra1985 Retro UNIX Research Console</title>
    <desc>Decorative UNIX-inspired scientific computing terminal.</desc>

    <defs>
        <radialGradient id="screen">
            <stop offset="0%" stop-color="#130921"/>
            <stop offset="100%" stop-color="#040306"/>
        </radialGradient>

        <pattern id="scanlines"
                 width="4" height="4"
                 patternUnits="userSpaceOnUse">
            <path d="M0 0H4"
                  stroke="#000000"
                  stroke-width="1"
                  opacity="0.25"/>
        </pattern>

        <filter id="glow"
                x="-20%" y="-30%"
                width="140%" height="160%">
            <feGaussianBlur stdDeviation="1.6" result="blur"/>
            <feMerge>
                <feMergeNode in="blur"/>
                <feMergeNode in="SourceGraphic"/>
            </feMerge>
        </filter>
    </defs>

    <rect width="1000" height="780"
          rx="16" fill="url(#screen)"/>

    <rect x="12" y="12" width="976" height="756"
          rx="12" fill="none"
          stroke="#412063" stroke-width="2"/>

    <g font-family="monospace">
    """,
]


def text(x, y, value, size=16, color=RED, spacing=0):
    """Render escaped terminal text."""

    extra = f' letter-spacing="{spacing}"' if spacing else ""
    parts.append(
        f'<text x="{x}" y="{y}" '
        f'font-size="{size}" fill="{color}"{extra} '
        'xml:space="preserve">'
        f'{escape(value)}</text>'
    )


def divider(y):
    parts.append(
        f'<line x1="35" y1="{y}" '
        f'x2="965" y2="{y}" '
        'stroke="#412063" opacity="0.8"/>'
    )


# Terminal identification
text(35, 42, "NIM/UNIX SYSTEM V", 16)
text(820, 42, "TTY-01", 16, DIM)

divider(58)

# Mainframe identity
text(35, 105, "NEURAL INTELLIGENCE", 28, BRIGHT, spacing=10)
text(35, 139, "MAINFRAME", 25, spacing=14)

text(35, 170, "ULTRA1985 // COMPUTATIONAL RESEARCH", 14, DIM)

divider(190)

# UNIX-style identity
text(35, 220, "$ whoami", 17)

text(35, 250, "Rishikesh Kumar", 22, BRIGHT)
text(35, 275, "AI/ML Research Enthusiast", 15)
text(35, 298, "Open-Source Contributor", 15)

text(530, 220, "$ cat /research/domains", 17)

domains = [
    "01  Deep Learning & Neural Architectures",
    "02  Scientific Machine Learning",
    "03  Harmonic Neural Representations",
    "04  Optimization & Learning Dynamics",
    "05  Out-of-Distribution Generalization",
    "06  Agentic Intelligence Systems",
]

for index, domain in enumerate(domains):
    text(530, 245 + index * 17, domain, 13, BRIGHT)

divider(350)

# Scientific computation windows
text(35, 380, "$ ./spectral_analysis --demo", 16)
text(530, 380, "$ ./harmonic_engine --demo", 16)

# Compute a discrete Fourier spectrum
sample_count = 128

signal = [
    math.sin(2 * math.pi * 5 * n / sample_count)
    + 0.5 * math.sin(2 * math.pi * 13 * n / sample_count)
    for n in range(sample_count)
]

for k in range(1, 33):
    real = sum(
        value * math.cos(2 * math.pi * k * n / sample_count)
        for n, value in enumerate(signal)
    )

    imag = sum(
        value * math.sin(2 * math.pi * k * n / sample_count)
        for n, value in enumerate(signal)
    )

    amplitude = 2 * math.hypot(real, imag) / sample_count
    height = max(1, amplitude * 135)

    parts.append(
        f'<rect x="{35 + (k - 1) * 13}" '
        f'y="{550 - height:.2f}" '
        f'width="9" height="{height:.2f}" '
        f'fill="{RED}"/>'
    )

# Harmonic signal
points = []

for i in range(421):
    t = i / 420 * 4 * math.pi

    value = math.sin(t) + 0.5 * math.sin(3 * t)

    x = 530 + i
    y = 480 - value * 45

    points.append(f"{x},{y:.2f}")

for y in range(410, 551, 20):
    parts.append(
        f'<line x1="530" y1="{y}" '
        f'x2="950" y2="{y}" '
        'stroke="#412063" '
        'stroke-dasharray="2 4" opacity="0.5"/>'
    )

parts.append(
    f'<polyline points="{" ".join(points)}" '
    'fill="none" stroke="#ad44ee" '
    'stroke-width="2" filter="url(#glow)"/>'
)

text(35, 575, "DISCRETE FOURIER SPECTRUM", 12, DIM)
text(530, 575, "HARMONIC SIGNAL SYNTHESIS", 12, DIM)

divider(595)

# Research directory
text(35, 625, "$ ls /research/projects", 16)
text(35, 652, "drwxr-xr-x  NeuralPeriod", 16, BRIGHT)

text(530, 625, "$ echo $PHILOSOPHY", 16)
text(530, 652, "Beyond prediction.", 16, BRIGHT)
text(530, 675, "Towards understanding.", 16, BRIGHT)

divider(700)

# Terminal prompt and animated cursor
text(35, 730, "ultra1985@nim-unix:~$", 17)

parts.append("""
    <rect x="265" y="715" width="10" height="18"
          fill="#ad44ee">
        <animate attributeName="opacity"
                 values="1;1;0;0;1"
                 keyTimes="0;0.49;0.5;0.99;1"
                 dur="1.2s"
                 repeatCount="indefinite"/>
    </rect>
""")

text(35, 752, "CONCEPTUAL TERMINAL // MATHEMATICAL DEMONSTRATIONS", 11, DIM)

parts.extend([
    "</g>",
    '<rect width="1000" height="780" rx="16" '
    'fill="url(#scanlines)" pointer-events="none"/>',
    "</svg>",
])

OUTPUT.parent.mkdir(parents=True, exist_ok=True)

content = "\n".join(parts)
content = "\n".join(
    line.rstrip() for line in content.splitlines()
)

OUTPUT.write_text(content + "\n", encoding="utf-8")

print(f"Generated: {OUTPUT}")
