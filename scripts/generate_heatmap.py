"""Render the GitHub contribution calendar as a themed, animated SVG.

Data comes from the GraphQL API (needs GITHUB_TOKEN). Without a token or
network it falls back to data/calendar.json, and without that it renders an
empty 'syncing' grid so the README never has a broken image.
"""

import datetime as dt
import json
import os
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data/calendar.json"
OUTPUT = ROOT / "assets/activity/contribution-heatmap.svg"
LOGIN = "Ultra1985"
MONO = "ui-monospace, SFMono-Regular, Menlo, Consolas, monospace"
LEVELS = ["#120d1a", "#2b144a", "#531f8a", "#8332cf", "#c17aff"]

QUERY = """query($login:String!){user(login:$login){contributionsCollection{
contributionCalendar{totalContributions weeks{contributionDays{date contributionCount}}}}}}"""


def fetch():
    token = os.environ.get("GITHUB_TOKEN")
    if not token:
        return None
    req = urllib.request.Request(
        "https://api.github.com/graphql",
        data=json.dumps({"query": QUERY, "variables": {"login": LOGIN}}).encode(),
        headers={"Authorization": f"bearer {token}", "User-Agent": "profile-heatmap"},
    )
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            cal = json.load(r)["data"]["user"]["contributionsCollection"]["contributionCalendar"]
    except Exception as exc:  # network/auth problems must not break the build
        print(f"fetch failed: {exc}")
        return None
    DATA.write_text(json.dumps(cal, indent=2) + "\n")
    return cal


cal = fetch()
if cal is None and DATA.exists():
    cal = json.loads(DATA.read_text())

weeks = cal["weeks"] if cal else []
total = cal["totalContributions"] if cal else None
peak = max((d["contributionCount"] for w in weeks for d in w["contributionDays"]), default=0)


def level(n):
    if n <= 0 or peak == 0:
        return 0
    return min(4, 1 + int(3 * (n - 1) / max(peak, 1)) ) if peak > 3 else min(4, n + 1)


CELL, GAP, X0, Y0 = 14, 3, 62, 84
W, H = 1000, 250
o = [f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">
<title>Ultra1985 contribution heatmap</title>
<rect width="{W}" height="{H}" rx="16" fill="#040306"/>
<rect x="12" y="12" width="{W-24}" height="{H-24}" rx="12" fill="none" stroke="#412063" stroke-width="2"/>
<g font-family="{MONO}">
<text x="35" y="42" font-size="15" fill="#ad44ee">NIM/UNIX // CONTRIBUTION HEATMAP</text>
<text x="965" y="42" font-size="13" fill="#daa4fc" text-anchor="end">{f"{total} CONTRIBUTIONS // LAST YEAR" if total is not None else "SYNCING…"}</text>
<line x1="35" y1="58" x2="965" y2="58" stroke="#412063" opacity=".8"/>''']

for i, name in ((1, "Mon"), (3, "Wed"), (5, "Fri")):
    o.append(f'<text x="35" y="{Y0 + i*(CELL+GAP) + 11}" font-size="10" fill="#835ba8">{name}</text>')

last_month = None
for wi in range(53):
    w = weeks[wi] if wi < len(weeks) else None
    days = w["contributionDays"] if w else []
    if days:
        d0 = dt.date.fromisoformat(days[0]["date"])
        if d0.month != last_month and d0.day <= 14:
            o.append(f'<text x="{X0 + wi*(CELL+GAP)}" y="{Y0-10}" font-size="10" fill="#835ba8">{d0.strftime("%b")}</text>')
            last_month = d0.month
    for di in range(7):
        if w and di < len(days):
            n = days[di]["contributionCount"]; date = days[di]["date"]
            lv = level(n)
        else:
            n, date, lv = 0, "", 0
            if w: continue
        x, y = X0 + wi * (CELL + GAP), Y0 + di * (CELL + GAP)
        tip = f"<title>{n} contributions on {date}</title>" if date else ""
        o.append(f'<rect x="{x}" y="{y}" width="{CELL}" height="{CELL}" rx="3" fill="{LEVELS[lv]}">{tip}</rect>')
        if lv == 4:  # brightest days breathe
            o.append(f'<rect x="{x}" y="{y}" width="{CELL}" height="{CELL}" rx="3" fill="#fff" opacity="0">'
                     f'<animate attributeName="opacity" values="0;.35;0" dur="3s" begin="{(wi%7)*0.4:.1f}s" repeatCount="indefinite"/></rect>')

ly = Y0 + 7 * (CELL + GAP) + 22
o.append(f'<text x="800" y="{ly+10}" font-size="10" fill="#835ba8" text-anchor="end">Less</text>')
for i, c in enumerate(LEVELS):
    o.append(f'<rect x="{808 + i*18}" y="{ly}" width="12" height="12" rx="3" fill="{c}"/>')
o.append(f'<text x="{808+5*18+4}" y="{ly+10}" font-size="10" fill="#835ba8">More</text>')
o.append(f'<text x="35" y="{ly+10}" font-size="10" fill="#412063">SOURCE: GITHUB GRAPHQL API // REFRESHED DAILY</text>')
o.append("</g></svg>")

OUTPUT.write_text("\n".join(o), encoding="utf-8")
print(f"Generated: {OUTPUT} (total={total})")
