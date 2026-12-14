
"""Generate a retro UNIX GitHub contribution monitor."""

import json
from pathlib import Path
from xml.sax.saxutils import escape

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data/contributions.json"
OUTPUT = ROOT / "assets/activity/github-telemetry.svg"

RED = "#ef4444"
BRIGHT = "#fca5a5"
DIM = "#b77980"
GREEN = "#4ade80"
BORDER = "#63212a"

if not DATA.exists():
    raise SystemExit(
        "Missing contribution data. "
        "Run scripts/fetch_contributions.py first."
    )

data = json.loads(DATA.read_text(encoding="utf-8"))

contributions = data["recent_contributions"][:8]

WIDTH = 1000
HEIGHT = 490 + len(contributions) * 55

parts = [
    f'<svg xmlns="http://www.w3.org/2000/svg" '
    f'width="{WIDTH}" height="{HEIGHT}" '
    f'viewBox="0 0 {WIDTH} {HEIGHT}">',
    "<title>Ultra1985 GitHub Intelligence</title>",
    "<desc>Public GitHub contribution telemetry.</desc>",
    """
    <defs>
        <radialGradient id="screen">
            <stop offset="0%" stop-color="#21090e"/>
            <stop offset="100%" stop-color="#070304"/>
        </radialGradient>

        <pattern id="scanlines"
                 width="4" height="4"
                 patternUnits="userSpaceOnUse">
            <path d="M0 0H4"
                  stroke="#000000"
                  stroke-width="1"
                  opacity="0.25"/>
        </pattern>

        <filter id="glow">
            <feGaussianBlur stdDeviation="1.2" result="blur"/>
            <feMerge>
                <feMergeNode in="blur"/>
                <feMergeNode in="SourceGraphic"/>
            </feMerge>
        </filter>
    </defs>
    """,
    f'<rect width="{WIDTH}" height="{HEIGHT}" '
    'rx="14" fill="url(#screen)"/>',
    f'<rect x="12" y="12" width="976" '
    f'height="{HEIGHT - 24}" rx="8" '
    f'fill="none" stroke="{BORDER}"/>',
    '<g font-family="monospace">',
]


def text(x, y, value, size=16, color=RED):
    parts.append(
        f'<text x="{x}" y="{y}" '
        f'font-size="{size}" fill="{color}">'
        f'{escape(str(value))}</text>'
    )


def divider(y):
    parts.append(
        f'<line x1="35" y1="{y}" '
        f'x2="965" y2="{y}" '
        f'stroke="{BORDER}"/>'
    )


def metric(x, y, label, value):
    parts.append(
        f'<rect x="{x}" y="{y}" '
        'width="450" height="90" rx="4" '
        f'fill="#19090d" stroke="{BORDER}"/>'
    )

    text(x + 15, y + 25, label, 13, DIM)
    text(x + 15, y + 66, value, 32, BRIGHT)


def shorten(value, limit):
    if len(value) <= limit:
        return value

    return value[:limit - 3] + "..."


# Terminal header
text(35, 42, "NIM/UNIX // GITHUB INTELLIGENCE", 18)
text(850, 42, "TTY-02", 15, DIM)

divider(60)

text(35, 90, "$ git-intel --summary", 17)

# Public contribution metrics
metric(
    35, 110,
    "PUBLIC REPOSITORIES",
    data["public_repositories"],
)

metric(
    515, 110,
    "EXTERNAL MERGED PRs",
    data["external_merged_prs"],
)

repository_label = (
    "EXTERNAL REPOSITORIES (PARTIAL)"
    if data.get("search_truncated")
    else "EXTERNAL REPOSITORIES"
)

metric(
    35, 215,
    repository_label,
    data["external_repositories"],
)

metric(
    515, 215,
    "FOLLOWERS",
    data["followers"],
)

divider(325)

# Recent external contributions
text(35, 355, "$ git log --external --merged", 17)

y = 390

if not contributions:
    text(35, y, "No public external merged PRs found.", 14, DIM)

for item in contributions:
    repository = shorten(item["repository"], 55)
    number = item["number"]

    text(35, y, f"{repository} #{number}", 16, BRIGHT)
    text(850, y, "[MERGED]", 14, GREEN)

    title = shorten(item["title"], 100)

    text(35, y + 23, title, 13, DIM)

    y += 55

divider(y + 5)

# System metadata
text(35, y + 30, "SOURCE: GitHub REST API", 13, DIM)

updated = data["updated_at"][:19].replace("T", " ")

text(
    35,
    y + 50,
    f"LAST FETCH: {updated} UTC",
    13,
    DIM,
)

# Terminal prompt
text(35, y + 78, "ultra1985@nim-unix:~$", 16)

parts.append(
    f'<rect x="250" y="{y + 64}" '
    'width="10" height="17" fill="#ef4444">'
    '<animate attributeName="opacity" '
    'values="1;1;0;0;1" '
    'keyTimes="0;0.49;0.5;0.99;1" '
    'dur="1.2s" repeatCount="indefinite"/>'
    '</rect>'
)

parts.extend([
    "</g>",
    f'<rect width="{WIDTH}" height="{HEIGHT}" '
    'rx="14" fill="url(#scanlines)" '
    'pointer-events="none"/>',
    "</svg>",
])

OUTPUT.parent.mkdir(parents=True, exist_ok=True)

content = "\n".join(parts)
content = "\n".join(
    line.rstrip() for line in content.splitlines()
)

OUTPUT.write_text(content + "\n", encoding="utf-8")

print(f"Generated: {OUTPUT}")
