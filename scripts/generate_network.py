
"""Generate the Ultra1985 animated cognitive network banner."""

import math
import random
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "assets/neural/cognitive-network.svg"

WIDTH = 1000
HEIGHT = 460
CX, CY = 500, 180
NODE_COUNT = 140

rng = random.Random(1985)

nodes = []

for i in range(NODE_COUNT):
    angle = i * 2.399963
    radius = math.sqrt(i) * 15

    x = CX + math.cos(angle) * radius * 1.9
    y = CY + math.sin(angle) * radius * 0.8

    nodes.append((x, y))

parts = [
    f'<svg xmlns="http://www.w3.org/2000/svg" '
    f'width="{WIDTH}" height="{HEIGHT}" '
    f'viewBox="0 0 {WIDTH} {HEIGHT}">',
    """
    <title>Ultra1985 Neural Intelligence</title>
    <desc>Animated conceptual cognitive network and research banner.</desc>

    <defs>
        <radialGradient id="background">
            <stop offset="0%" stop-color="#260b12"/>
            <stop offset="100%" stop-color="#08090b"/>
        </radialGradient>

        <filter id="glow" x="-100%" y="-100%"
                width="300%" height="300%">
            <feGaussianBlur stdDeviation="3" result="blur"/>
            <feMerge>
                <feMergeNode in="blur"/>
                <feMergeNode in="SourceGraphic"/>
            </feMerge>
        </filter>

        <pattern id="grid" width="30" height="30"
                 patternUnits="userSpaceOnUse">
            <path d="M30 0H0V30"
                  fill="none"
                  stroke="#ef4444"
                  stroke-width="0.5"
                  opacity="0.10"/>
        </pattern>
    </defs>

    <rect width="1000" height="460"
          rx="12" fill="url(#background)"/>

    <rect width="1000" height="460"
          rx="12" fill="url(#grid)"/>

    <rect x="12" y="12" width="976" height="436"
          rx="8" fill="none"
          stroke="#ef4444" opacity="0.25"/>
    """,
]

# Computational rings
for radius in (45, 85, 125, 155):
    parts.append(
        f'<circle cx="{CX}" cy="{CY}" r="{radius}" '
        'fill="none" stroke="#ef4444" '
        'stroke-dasharray="4 8" opacity="0.18"/>'
    )

# Neural connections
for i, (x1, y1) in enumerate(nodes):
    for offset in (7, 13):
        x2, y2 = nodes[(i + offset) % NODE_COUNT]

        parts.append(
            f'<line x1="{x1:.2f}" y1="{y1:.2f}" '
            f'x2="{x2:.2f}" y2="{y2:.2f}" '
            'stroke="#ef4444" stroke-width="0.8" '
            'opacity="0.18"/>'
        )

# Animated neural nodes
for i, (x, y) in enumerate(nodes):
    radius = rng.uniform(1.2, 3.0)
    duration = rng.uniform(2, 5)
    color = "#ffffff" if i % 11 == 0 else "#ef4444"

    parts.append(
        f'<circle cx="{x:.2f}" cy="{y:.2f}" '
        f'r="{radius:.2f}" fill="{color}" '
        'filter="url(#glow)">'
        '<animate attributeName="opacity" '
        'values="0.3;1;0.3" '
        f'dur="{duration:.2f}s" '
        'repeatCount="indefinite"/>'
        '</circle>'
    )

# Moving neural signals
for i in range(24):
    start = nodes[(i * 5) % NODE_COUNT]
    end = nodes[(i * 5 + 13) % NODE_COUNT]

    parts.append(
        '<circle r="2.5" fill="#fca5a5" '
        'filter="url(#glow)">'
        '<animateMotion '
        f'path="M{start[0]:.2f},{start[1]:.2f} '
        f'L{end[0]:.2f},{end[1]:.2f}" '
        f'dur="{rng.uniform(2, 5):.2f}s" '
        'repeatCount="indefinite"/>'
        '</circle>'
    )

# Central cognitive core and typography
parts.append("""
    <circle cx="500" cy="180" r="35"
            fill="#200a10"
            stroke="#ef4444"
            stroke-width="1.5"
            filter="url(#glow)"/>

    <g font-family="monospace" text-anchor="middle">
        <text x="500" y="177"
              font-size="12" fill="#fca5a5">
            NEURAL
        </text>

        <text x="500" y="193"
              font-size="12" fill="#ef4444">
            CORE
        </text>

        <text x="500" y="350"
              font-size="38" font-weight="bold"
              letter-spacing="5" fill="#fafafa">
            RISHIKESH KUMAR
        </text>

        <text x="500" y="384"
              font-size="17" letter-spacing="3"
              fill="#ef4444">
            ARTIFICIAL INTELLIGENCE &amp; MACHINE LEARNING
        </text>

        <text x="500" y="416"
              font-size="12" letter-spacing="2"
              fill="#a1a1aa">
            NEURAL COMPUTATION / SCIENTIFIC ML / OPEN SOURCE
        </text>
    </g>

    <g font-family="monospace"
       font-size="11" fill="#a1a1aa">
        <text x="30" y="38">
            ULTRA1985 // NEURAL INTELLIGENCE
        </text>

        <text x="970" y="38" text-anchor="end">
            COGNITIVE ARCHITECTURE
        </text>

        <text x="30" y="315">
            FIG.01 // NEURAL TOPOLOGY
        </text>

        <text x="970" y="315" text-anchor="end">
            CONCEPTUAL VISUALIZATION
        </text>
    </g>

</svg>
""")

OUTPUT.parent.mkdir(parents=True, exist_ok=True)
svg_content = "\n".join(parts)
svg_content = "\n".join(
    line.rstrip() for line in svg_content.splitlines()
)

OUTPUT.write_text(svg_content + "\n", encoding="utf-8")

print(f"Generated: {OUTPUT}")
