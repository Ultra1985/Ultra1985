
"""Generate an animated 3D brain-inspired neural visualization."""

import math
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "assets/neural/cognitive-brain.svg"

WIDTH = 1000
HEIGHT = 540
FRAMES = 48
DURATION = 14

points = []

# Generate two procedural hemispheres.
for side in (-1, 1):
    for i in range(180):
        y = 1 - 2 * (i + 0.5) / 180
        radius = math.sqrt(1 - y * y)
        angle = i * 2.399963

        fold = (
            1
            + 0.07
            * math.sin(angle * 9)
            * math.cos(y * 13)
        )

        x = (
            side * 0.49
            + radius * math.cos(angle) * 0.46 * fold
        )

        z = radius * math.sin(angle) * 0.65 * fold

        points.append((x, y * 0.76, z))


def project(point, angle):
    """Rotate and project a 3D point into screen coordinates."""

    x, y, z = point

    rotated_x = x * math.cos(angle) + z * math.sin(angle)
    rotated_z = -x * math.sin(angle) + z * math.cos(angle)

    perspective = 3 / (3 - rotated_z)

    return (
        500 + rotated_x * 195 * perspective,
        260 + y * 195 * perspective,
    )


# Build nearby neural connections.
edges = []

for i, point in enumerate(points):
    nearby = []

    for j in range(i + 1, len(points)):
        distance = sum(
            (a - b) ** 2
            for a, b in zip(point, points[j])
        )

        if distance < 0.085:
            nearby.append((distance, j))

    nearby.sort()

    for _, j in nearby[:3]:
        edges.append((i, j))


parts = [
    f'<svg xmlns="http://www.w3.org/2000/svg" '
    f'width="{WIDTH}" height="{HEIGHT}" '
    f'viewBox="0 0 {WIDTH} {HEIGHT}">',
    "<title>Ultra1985 Cognitive Brain</title>",
    "<desc>Procedural animated brain-inspired topology.</desc>",
    """
    <defs>
        <radialGradient id="background">
            <stop offset="0%" stop-color="#260b12"/>
            <stop offset="100%" stop-color="#080305"/>
        </radialGradient>

        <pattern id="grid"
                 width="25" height="25"
                 patternUnits="userSpaceOnUse">
            <path d="M25 0H0V25"
                  fill="none"
                  stroke="#ef4444"
                  opacity="0.08"/>
        </pattern>
    </defs>

    <rect width="1000" height="540"
          rx="12" fill="url(#background)"/>

    <rect width="1000" height="540"
          rx="12" fill="url(#grid)"/>

    <rect x="12" y="12" width="976" height="516"
          rx="8" fill="none" stroke="#63212a"/>

    <g font-family="monospace">
        <text x="35" y="42"
              font-size="16" fill="#ef4444">
            NIM/UNIX // COGNITIVE ENGINE
        </text>

        <text x="965" y="42" text-anchor="end"
              font-size="13" fill="#b77980">
            CORE_01
        </text>
    </g>
    """,
]

# Precompute a complete rotation.
frames = [
    [
        project(point, 2 * math.pi * frame / FRAMES)
        for point in points
    ]
    for frame in range(FRAMES + 1)
]

# Animate the neural connections.
for i, j in edges:
    paths = []

    for frame in frames:
        x1, y1 = frame[i]
        x2, y2 = frame[j]

        paths.append(
            f"M{x1:.1f},{y1:.1f} L{x2:.1f},{y2:.1f}"
        )

    values = ";".join(paths)

    parts.append(
        f'<path d="{paths[0]}" '
        'stroke="#ef4444" stroke-width="0.7" '
        'opacity="0.35" fill="none">'
        f'<animate attributeName="d" values="{values}" '
        f'dur="{DURATION}s" repeatCount="indefinite"/>'
        '</path>'
    )

# Animate the neural nodes.
for i in range(len(points)):
    xs = ";".join(f"{frame[i][0]:.1f}" for frame in frames)
    ys = ";".join(f"{frame[i][1]:.1f}" for frame in frames)

    x, y = frames[0][i]

    color = "#fecaca" if i % 17 == 0 else "#ef4444"
    radius = 2.8 if i % 17 == 0 else 1.5

    parts.append(
        f'<circle cx="{x:.1f}" cy="{y:.1f}" '
        f'r="{radius}" fill="{color}">'
        f'<animate attributeName="cx" values="{xs}" '
        f'dur="{DURATION}s" repeatCount="indefinite"/>'
        f'<animate attributeName="cy" values="{ys}" '
        f'dur="{DURATION}s" repeatCount="indefinite"/>'
        '</circle>'
    )

parts.append("""
    <line x1="35" y1="455" x2="965" y2="455"
          stroke="#63212a"/>

    <g font-family="monospace">
        <text x="35" y="482"
              font-size="14" fill="#ef4444">
            RENDERER: PROCEDURAL 3D PROJECTION
        </text>

        <text x="35" y="505"
              font-size="12" fill="#b77980">
            CONCEPTUAL TOPOLOGY // ULTRA1985
        </text>

        <text x="965" y="505" text-anchor="end"
              font-size="12" fill="#fca5a5">
            COGNITIVE INTELLIGENCE
        </text>
    </g>

</svg>
""")

OUTPUT.parent.mkdir(parents=True, exist_ok=True)

content = "\n".join(parts)
content = "\n".join(
    line.rstrip() for line in content.splitlines()
)

OUTPUT.write_text(content + "\n", encoding="utf-8")

print(f"Generated: {OUTPUT}")

