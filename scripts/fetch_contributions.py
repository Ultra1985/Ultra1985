
"""Retrieve public GitHub contribution statistics."""

import json
import os
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import urlencode
from urllib.request import Request, urlopen

ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "data/contributions.json"

USERNAME = "Ultra1985"
API = "https://api.github.com"

TOKEN = os.environ.get("GITHUB_TOKEN")


def github_get(endpoint, params=None):
    """Retrieve JSON from the GitHub REST API."""

    url = f"{API}/{endpoint.lstrip('/')}"

    if params:
        url += "?" + urlencode(params)

    headers = {
        "Accept": "application/vnd.github+json",
        "User-Agent": "Ultra1985-Profile",
        "X-GitHub-Api-Version": "2022-11-28",
    }

    if TOKEN:
        headers["Authorization"] = f"Bearer {TOKEN}"

    request = Request(url, headers=headers)

    with urlopen(request, timeout=30) as response:
        return json.load(response)


def fetch_external_contributions():
    """Find publicly searchable external merged PRs."""

    query = (
        f"author:{USERNAME} "
        f"is:pr is:merged is:public -user:{USERNAME}"
    )

    contributions = []
    total_count = 0

    for page in range(1, 11):
        result = github_get(
            "search/issues",
            {
                "q": query,
                "sort": "updated",
                "order": "desc",
                "per_page": 100,
                "page": page,
            },
        )

        if result.get("incomplete_results"):
            raise RuntimeError("GitHub returned incomplete search results")

        total_count = result["total_count"]

        items = result["items"]

        for item in items:
            repository = item["repository_url"].split("/repos/")[-1]

            contributions.append({
                "repository": repository,
                "number": item["number"],
                "title": item["title"],
                "url": item["html_url"],
                "status": "MERGED",
                "updated_at": item["updated_at"],
            })

        if len(items) < 100 or len(contributions) >= total_count:
            break

    return total_count, contributions


def main():
    profile = github_get(f"users/{USERNAME}")

    total_prs, contributions = fetch_external_contributions()

    repositories = sorted({
        item["repository"] for item in contributions
    })

    data = {
        "username": USERNAME,
        "name": profile.get("name") or USERNAME,
        "public_repositories": profile["public_repos"],
        "followers": profile["followers"],
        "following": profile["following"],
        "external_merged_prs": total_prs,
        "external_repositories": len(repositories),
        "search_truncated": total_prs > len(contributions),
        "repositories": repositories,
        "recent_contributions": contributions[:10],
        "updated_at": datetime.now(timezone.utc).isoformat(),
    }

    OUTPUT.parent.mkdir(parents=True, exist_ok=True)

    OUTPUT.write_text(
        json.dumps(data, indent=2, ensure_ascii=False) + "\n",
        encoding="utf-8",
    )

    print("GitHub intelligence initialized")
    print(f"Operator: {USERNAME}")
    print(f"Public repositories: {data['public_repositories']}")
    print(f"External merged PRs: {total_prs}")
    print(f"External repositories found: {len(repositories)}")
    print(f"Followers: {data['followers']}")
    print(f"Generated: {OUTPUT}")


if __name__ == "__main__":
    main()
