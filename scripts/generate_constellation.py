
"""Generate a GitHub repository constellation using public API data."""

import json
import math
import os
from collections import defaultdict
from pathlib import Path
from urllib.parse import urlencode
from urllib.request import Request, urlopen
from xml.sax.saxutils import escape

ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "assets/activity/repository-constellation.svg"

USERNAME = "Ultra1985"
WIDTH = 1000
HEIGHT = 780
CX, CY = 500, 365

TOKEN = os.environ.get("GITHUB_TOKEN")

PALETTE = [
    "#ef4444",
    "#f87171",
    "#fca5a5",
    "#b91c1c",
    "#fb7185",
    "#e5e7eb",
]


def fetch_repositories():
    """Fetch all public repositories owned by the user."""

    repositories = []
    page = 1

    headers = {
        "Accept": "application/vnd.github+json",
        "User-Agent": "Ultra1985-Constellation",
        "X-GitHub-Api-Version": "2022-11-28",
    }

    if TOKEN:
        headers["Authorization"] = f"Bearer {TOKEN}"

    while True:
        params = urlencode({
            "per_page": 100,
            "page": page,
            "type": "owner",
        })

        url = (
            f"https://api.github.com/users/"
            f"{USERNAME}/repos?{params}"
        )

        request = Request(url, headers=headers)

        with urlopen(request, timeout=30) as response:
            batch = json.load(response)

        repositories.extend(
            repo for repo in batch
            if not repo["private"]
        )

        if len(batch) < 100:
            break

        page += 1

    return repositories


repositories = fetch_repositories()

repositories.sort(
    key=lambda repo: (
        repo["language"] or "Other",
        repo["name"].lower(),
    )
)

groups = defaultdict(list)

for repo in repositories:
    groups[repo["language"] or "Other"].append(repo)

languages = sorted(groups)

colors = {
    language: PALETTE[index % len(PALETTE)]
    for index, language in enumerate(languages)
}

parts = [
    f'<svg xmlns="http://www.w3.org/2000/svg" '
    f'width="{WIDTH}" height="{HEIGHT}" '
    f'viewBox="0 0 {WIDTH} {HEIGHT}">',
    "<title>Ultra1985 Repository Constellation</title>",
    "<desc>Public GitHub repositories grouped by language.</desc>",
    """
    <defs>
        <radialGradient id="background">
            <stop offset="0%" stop-color="#260b12"/>
            <stop offset="100%" stop-color="#080305"/>
        </radialGradient>

        <filter id="glow"
                x="-100%" y="-100%"
                width="300%" height="300%">
            <feGaussianBlur stdDeviation="2.5"
                            result="blur"/>
            <feMerge>
                <feMergeNode in="blur"/>
                <feMergeNode in="SourceGraphic"/>
            </feMerge>
        </filter>

        <pattern id="grid"
                 width="25" height="25"
                 patternUnits="userSpaceOnUse">
            <path d="M25 0H0V25"
                  fill="none"
                  stroke="#ef4444"
                  opacity="0.08"/>
        </pattern>
    </defs>

    <rect width="1000" height="780"
          rx="14" fill="url(#background)"/>

    <rect width="1000" height="780"
          rx="14" fill="url(#grid)"/>

    <rect x="12" y="12" width="976" height="756"
          rx="8" fill="none" stroke="#63212a"/>

    <g font-family="monospace">
    """,
]


def text(x, y, value, size=14, color="#fca5a5",
         anchor="start"):
    parts.append(
        f'<text x="{x}" y="{y}" '
        f'font-size="{size}" fill="{color}" '
        f'text-anchor="{anchor}">'
        f'{escape(str(value))}</text>'
    )


text(
    35, 42,
    "NIM/UNIX // REPOSITORY CONSTELLATION",
    18, "#ef4444",
)

text(965, 42, "SYS_02", 14, "#b77980", "end")

# Orbital reference rings.
for radius in (80, 150, 220, 270):
    parts.append(
        f'<circle cx="{CX}" cy="{CY}" '
        f'r="{radius}" fill="none" '
        'stroke="#ef4444" opacity="0.16" '
        'stroke-dasharray="3 7"/>'
    )

# Position repositories around the central core.
positions = []
count = len(repositories)

for index, repo in enumerate(repositories):
    angle = (
        2 * math.pi * index / max(count, 1)
        - math.pi / 2
    )

    radius = 245

    x = CX + math.cos(angle) * radius
    y = CY + math.sin(angle) * radius

    language = repo["language"] or "Other"

    positions.append({
        "repo": repo,
        "x": x,
        "y": y,
        "angle": angle,
        "color": colors[language],
    })

# Connections to the central profile node.
for node in positions:
    x, y = node["x"], node["y"]
    color = node["color"]

    parts.append(
        f'<line x1="{CX}" y1="{CY}" '
        f'x2="{x:.2f}" y2="{y:.2f}" '
        f'stroke="{color}" opacity="0.25"/>'
    )

# Connect adjacent repositories of the same language.
for first, second in zip(positions, positions[1:]):
    first_language = first["repo"]["language"]
    second_language = second["repo"]["language"]

    if first_language == second_language:
        parts.append(
            f'<line x1="{first["x"]:.2f}" '
            f'y1="{first["y"]:.2f}" '
            f'x2="{second["x"]:.2f}" '
            f'y2="{second["y"]:.2f}" '
            f'stroke="{first["color"]}" '
            'opacity="0.35"/>'
        )

# Render repository nodes.
for index, node in enumerate(positions):
    repo = node["repo"]
    x, y = node["x"], node["y"]
    color = node["color"]

    stars = repo["stargazers_count"]
    radius = min(15, 5 + math.sqrt(stars) * 2)

    name = repo["name"]

    description = (
        f"{name} | "
        f"{repo['language'] or 'Other'} | "
        f"{stars} stars"
    )

    parts.append(
        f'<circle cx="{x:.2f}" cy="{y:.2f}" '
        f'r="{radius:.2f}" fill="{color}" '
        'filter="url(#glow)">'
        f'<title>{escape(description)}</title>'
        '<animate attributeName="opacity" '
        'values="0.5;1;0.5" '
        f'dur="{3 + index % 4}s" '
        'repeatCount="indefinite"/>'
        '</circle>'
    )

    # Keep the diagram readable for larger accounts.
    if count <= 30 or name.lower() == "neuralperiod":
        label = name if len(name) <= 22 else name[:19] + "..."

        angle = node["angle"]

        label_x = x + math.cos(angle) * 16
        label_y = y + math.sin(angle) * 16 + 4

        anchor = (
            "start" if math.cos(angle) >= 0
            else "end"
        )

        text(
            label_x, label_y,
            label, 11, color, anchor,
        )

# Central profile core.
parts.append(
    f'<circle cx="{CX}" cy="{CY}" r="52" '
    'fill="#21090e" stroke="#ef4444" '
    'stroke-width="1.5" filter="url(#glow)"/>'
)

text(CX, CY - 5, USERNAME, 16, "#fca5a5", "middle")
text(CX, CY + 17, "NEURAL CORE", 10, "#ef4444", "middle")

# Footer.
parts.append(
    '<line x1="35" y1="650" x2="965" y2="650" '
    'stroke="#63212a"/>'
)

text(
    35, 678,
    f"REPOSITORIES: {count}  //  LANGUAGES: {len(languages)}",
    14, "#ef4444",
)

text(
    35, 702,
    "NODE SIZE: STARS | GROUPING: PRIMARY LANGUAGE",
    12, "#b77980",
)

text(
    35, 725,
    "SOURCE: GITHUB REST API // PUBLIC REPOSITORIES",
    12, "#b77980",
)

text(
    35, 750,
    "ultra1985@constellation:~$",
    14, "#ef4444",
)

parts.extend(["</g>", "</svg>"])

OUTPUT.parent.mkdir(parents=True, exist_ok=True)

content = "\n".join(parts)
content = "\n".join(
    line.rstrip() for line in content.splitlines()
)

OUTPUT.write_text(content + "\n", encoding="utf-8")

print(f"Repositories discovered: {count}")
print(f"Languages discovered: {len(languages)}")
print(f"Generated: {OUTPUT}")
