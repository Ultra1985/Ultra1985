
"""Generate a rotating ASCII neural intelligence visualization."""

import math
from pathlib import Path
from xml.sax.saxutils import escape

ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "assets/neural/ascii-intelligence.svg"

WIDTH = 1000
HEIGHT = 620

COLS = 76
ROWS = 32
FRAMES = 48
DURATION = 12

CHARACTERS = ".,:;+=*#%@"

points = []

# Generate procedural brain-inspired hemispheres.
for side in (-1, 1):
    for i in range(1800):
        y = 1 - 2 * (i + 0.5) / 1800
        radius = math.sqrt(1 - y * y)
        angle = i * 2.399963

        fold = (
            1
            + 0.09
            * math.sin(angle * 9)
            * math.cos(y * 13)
        )

        x = (
            side * 0.49
            + radius * math.cos(angle) * 0.46 * fold
        )

        z = radius * math.sin(angle) * 0.65 * fold

        points.append((x, y * 0.76, z))


def render_frame(angle):
    """Project the 3D structure into an ASCII character grid."""

    grid = [
        [" "] * COLS
        for _ in range(ROWS)
    ]

    depth = [
        [-math.inf] * COLS
        for _ in range(ROWS)
    ]

    cos_angle = math.cos(angle)
    sin_angle = math.sin(angle)

    for x, y, z in points:
        rotated_x = x * cos_angle + z * sin_angle
        rotated_z = -x * sin_angle + z * cos_angle

        perspective = 3 / (3 - rotated_z)

        col = round(
            COLS / 2 + rotated_x * 30 * perspective
        )

        row = round(
            ROWS / 2 + y * 16 * perspective
        )

        if not (0 <= col < COLS and 0 <= row < ROWS):
            continue

        if rotated_z <= depth[row][col]:
            continue

        depth[row][col] = rotated_z

        brightness = int(
            (rotated_z + 1) * 4.8
        )

        brightness = max(
            0,
            min(len(CHARACTERS) - 1, brightness),
        )

        grid[row][col] = CHARACTERS[brightness]

    return ["".join(row) for row in grid]


parts = [
    f'<svg xmlns="http://www.w3.org/2000/svg" '
    f'width="{WIDTH}" height="{HEIGHT}" '
    f'viewBox="0 0 {WIDTH} {HEIGHT}">',
    "<title>Ultra1985 ASCII Intelligence</title>",
    "<desc>Procedural rotating ASCII brain-inspired geometry.</desc>",
    """
    <defs>
        <radialGradient id="screen">
            <stop offset="0%" stop-color="#260b12"/>
            <stop offset="100%" stop-color="#070304"/>
        </radialGradient>

        <pattern id="scanlines"
                 width="4" height="4"
                 patternUnits="userSpaceOnUse">
            <path d="M0 0H4"
                  stroke="#000000"
                  stroke-width="1"
                  opacity="0.22"/>
        </pattern>

        <filter id="glow"
                x="-10%" y="-10%"
                width="120%" height="120%">
            <feGaussianBlur stdDeviation="1.2"
                            result="blur"/>
            <feMerge>
                <feMergeNode in="blur"/>
                <feMergeNode in="SourceGraphic"/>
            </feMerge>
        </filter>
    </defs>

    <rect width="1000" height="620"
          rx="14" fill="url(#screen)"/>

    <rect x="12" y="12" width="976" height="596"
          rx="8" fill="none" stroke="#63212a"/>

    <g font-family="monospace">
        <text x="35" y="42"
              font-size="18" fill="#ef4444">
            NIM/UNIX // ASCII INTELLIGENCE
        </text>

        <text x="965" y="42"
              text-anchor="end"
              font-size="14" fill="#b77980">
            TTY-04
        </text>

        <line x1="35" y1="60" x2="965" y2="60"
              stroke="#63212a"/>

        <text x="35" y="87"
              font-size="16" fill="#fca5a5">
            $ ./neural_ascii --rotate
        </text>
    </g>
    """,
]

# Generate the animation frames.
for index in range(FRAMES):
    angle = 2 * math.pi * index / FRAMES
    frame = render_frame(angle)

    opacity_values = ";".join(
        "1" if i == index else "0"
        for i in range(FRAMES + 1)
    )

    # The final animation value matches the first frame.
    if index == 0:
        opacity_values = opacity_values[:-1] + "1"

    key_times = ";".join(
        f"{i / FRAMES:.8f}"
        for i in range(FRAMES + 1)
    )

    initial_opacity = 1 if index == 0 else 0

    parts.append(
        f'<g opacity="{initial_opacity}" '
        'font-family="monospace" '
        'font-size="14" fill="#f87171" '
        'xml:space="preserve">'
    )

    parts.append(
        '<animate attributeName="opacity" '
        f'values="{opacity_values}" '
        f'keyTimes="{key_times}" '
        'calcMode="discrete" '
        f'dur="{DURATION}s" '
        'repeatCount="indefinite"/>'
    )

    for row_index, row in enumerate(frame):
        y = 112 + row_index * 12

        parts.append(
            f'<text x="180" y="{y}">'
            f'{escape(row)}</text>'
        )

    parts.append("</g>")


# Terminal metadata and footer.
parts.append("""
    <line x1="35" y1="500" x2="965" y2="500"
          stroke="#63212a"/>

    <g font-family="monospace" font-size="13">
        <text x="35" y="525" fill="#ef4444">
            ENGINE : ASCII RASTERIZER
        </text>

        <text x="35" y="547" fill="#fca5a5">
            MODE   : PROCEDURAL 3D PROJECTION
        </text>

        <text x="530" y="525" fill="#ef4444">
            SHADER : DEPTH-BASED LUMINANCE
        </text>

        <text x="530" y="547" fill="#fca5a5">
            OPERATOR : ULTRA1985
        </text>

        <text x="35" y="580"
              font-size="16" fill="#ef4444">
            ultra1985@nim-unix:~$
        </text>
    </g>

    <rect x="250" y="566"
          width="10" height="17" fill="#ef4444">
        <animate attributeName="opacity"
                 values="1;1;0;0;1"
                 keyTimes="0;0.49;0.5;0.99;1"
                 dur="1.2s"
                 repeatCount="indefinite"/>
    </rect>

    <rect width="1000" height="620"
          rx="14" fill="url(#scanlines)"
          pointer-events="none"/>

</svg>
""")

OUTPUT.parent.mkdir(parents=True, exist_ok=True)

content = "\n".join(parts)

content = "\n".join(
    line.rstrip() for line in content.splitlines()
)

OUTPUT.write_text(content + "\n", encoding="utf-8")

print(f"Generated: {OUTPUT}")
print(f"Animation frames: {FRAMES}")
print(f"ASCII resolution: {COLS} x {ROWS}")
print(f"Animation duration: {DURATION}s")
print(f"File size: {OUTPUT.stat().st_size / 1024:.1f} KB")
