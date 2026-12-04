"""Update only the marked GitHub status section, without a timestamp."""
import json
import os
import re
from pathlib import Path
from urllib.request import Request, urlopen

ROOT = Path(__file__).resolve().parents[1]
MARKERS = r"(<!-- repo-status:start -->\n).*?(\n<!-- repo-status:end -->)"


def api(path):
    repository = os.environ["GITHUB_REPOSITORY"]
    request = Request(
        f"https://api.github.com/repos/{repository}{path}",
        headers={
            "Accept": "application/vnd.github+json",
            "Authorization": f"Bearer {os.environ['GH_TOKEN']}",
            "X-GitHub-Api-Version": "2022-11-28",
        },
    )
    with urlopen(request, timeout=20) as response:
        return json.load(response)


def main():
    repo = api("")
    runs = api("/actions/workflows/ci.yml/runs?branch=main&status=completed&per_page=1")
    deployments = api("/deployments?environment=github-pages&per_page=1")
    ci = runs["workflow_runs"][0]["conclusion"] if runs["workflow_runs"] else "no completed run"
    pages = "no deployment recorded"
    if deployments:
        statuses = api(f"/deployments/{deployments[0]['id']}/statuses?per_page=1")
        pages = statuses[0]["state"] if statuses else "status unavailable"
    count = sum(1 for path in (ROOT / "docs").rglob("*.md") if path.is_file())
    block = "\n".join([
        "| GitHub metric | Latest recorded value |",
        "| --- | --- |",
        f"| Stars | {repo['stargazers_count']} |",
        f"| Forks | {repo['forks_count']} |",
        f"| Technical guides and index | {count} |",
        f"| Latest completed main CI run | {ci} |",
        f"| Latest Pages deployment status | {pages} |",
    ])
    readme = ROOT / "README.md"
    original = readme.read_text(encoding="utf-8")
    if original.count("<!-- repo-status:start -->") != 1 or original.count("<!-- repo-status:end -->") != 1:
        raise ValueError("Expected exactly one pair of README status markers")
    updated, count = re.subn(MARKERS, lambda match: match[1] + block + match[2], original, flags=re.S)
    if count != 1:
        raise ValueError("README status markers are out of order")
    if original != updated:
        readme.write_text(updated, encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
