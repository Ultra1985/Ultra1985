#!/usr/bin/env python3
"""Builds the contribution-garden SVG from the GitHub GraphQL API (stdlib only)."""
import json, os, sys, urllib.request
from datetime import datetime, timezone

USER = os.environ.get("GH_USER") or os.environ.get("GITHUB_REPOSITORY_OWNER")
TOKEN = os.environ.get("GH_TOKEN")
OUT = os.environ.get("OUT_PATH", "assets/playful/garden.svg")
MOCK = os.environ.get("MOCK_DATA")  # path to a json file, for local testing only

QUERY = """
query($login:String!){ user(login:$login){
  contributionsCollection{ contributionCalendar{ totalContributions
    weeks{ contributionDays{ date contributionCount weekday } } } } } }
"""

def fetch():
    if MOCK:
        return json.load(open(MOCK))
    if not (USER and TOKEN):
        sys.exit("GH_USER and GH_TOKEN are required")
    req = urllib.request.Request(
        "https://api.github.com/graphql",
        data=json.dumps({"query": QUERY, "variables": {"login": USER}}).encode(),
        headers={"Authorization": f"bearer {TOKEN}", "Content-Type": "application/json",
                 "User-Agent": "garden-generator"})
    with urllib.request.urlopen(req, timeout=30) as r:
        data = json.load(r)
    if "errors" in data or not data.get("data", {}).get("user"):
        sys.exit(f"GitHub API error: {data.get('errors')}")  # fail loudly, keep old SVG
    return data

def level(n, mx):
    if n == 0: return 0
    q = n / mx
    return 1 if q <= .25 else 2 if q <= .5 else 3 if q <= .75 else 4

COLORS = ["#f1ebf5", "#c6efd0", "#8ddba3", "#4fc27a", "#27a05a"]

def build(data):
    cal = data["data"]["user"]["contributionsCollection"]["contributionCalendar"]
    weeks, total = cal["weeks"], cal["totalContributions"]
    mx = max((d["contributionCount"] for w in weeks for d in w["contributionDays"]), default=1) or 1
    cell, gap, x0, y0 = 11, 3, 70, 90
    width = x0 + len(weeks) * (cell + gap) + 30
    height = y0 + 7 * (cell + gap) + 60
    now = datetime.now(timezone.utc).strftime("%d %b %Y %H:%M UTC")
    p = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}">',
         f'<rect x="2" y="2" width="{width-4}" height="{height-4}" rx="18" fill="#fff8fc" stroke="#f3a6c0" stroke-width="2"/>',
         '<g font-family="ui-monospace,Menlo,monospace">',
         '<text x="30" y="44" font-size="15" fill="#e8507f" letter-spacing="1">MY CONTRIBUTION GARDEN</text>',
         f'<text x="{width-30}" y="44" font-size="12" fill="#333" text-anchor="end">{total} CONTRIBUTIONS · UPDATED {now.upper()}</text>',
         f'<line x1="30" x2="{width-30}" y1="58" y2="58" stroke="#f3c6d6"/>']
    for i, lab in ((1, "Mon"), (3, "Wed"), (5, "Fri")):
        p.append(f'<text x="30" y="{y0 + i*(cell+gap) + 9}" font-size="10" fill="#8a7f95">{lab}</text>')
    for wi, w in enumerate(weeks):
        for d in w["contributionDays"]:
            n = d["contributionCount"]
            x = x0 + wi * (cell + gap); y = y0 + d["weekday"] * (cell + gap)
            p.append(f'<rect x="{x}" y="{y}" width="{cell}" height="{cell}" rx="3" fill="{COLORS[level(n, mx)]}"><title>{d["date"]}: {n}</title></rect>')
    ly = height - 22
    p.append(f'<text x="30" y="{ly}" font-size="9" fill="#a99fc0">GROWN FROM THE GITHUB API · REFRESHED AUTOMATICALLY</text>')
    lx = width - 30 - 5 * 14 - 70
    p.append(f'<text x="{lx}" y="{ly}" font-size="10" fill="#8a7f95">Less</text>')
    for i, c in enumerate(COLORS):
        p.append(f'<rect x="{lx+34+i*14}" y="{ly-9}" width="10" height="10" rx="2" fill="{c}"/>')
    p.append(f'<text x="{lx+34+5*14+2}" y="{ly}" font-size="10" fill="#8a7f95">More</text>')
    p.append('</g></svg>')
    return "\n".join(p)

if __name__ == "__main__":
    svg = build(fetch())
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    open(OUT, "w").write(svg)
    print(f"wrote {OUT} ({len(svg)} bytes)")
