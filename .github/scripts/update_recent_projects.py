#!/usr/bin/env python3
"""Refresh the profile README's list of recently updated public repositories."""
import json
import re
import urllib.request
from datetime import datetime, timezone

USERNAME = "SonataOfSin"
README = "README.md"
START = "<!-- RECENT-PROJECTS:START -->"
END = "<!-- RECENT-PROJECTS:END -->"
LIMIT = 5

def clean_cell(value):
    value = re.sub(r"\s+", " ", value or "").strip()
    return value.replace("|", "\\|").replace(chr(96), "'")

def recent_projects():
    url = f"https://api.github.com/users/{USERNAME}/repos?type=owner&sort=updated&per_page=100"
    request = urllib.request.Request(url, headers={
        "Accept": "application/vnd.github+json",
        "X-GitHub-Api-Version": "2022-11-28",
        "User-Agent": "profile-readme-refresh",
    })
    with urllib.request.urlopen(request, timeout=20) as response:
        repos = json.load(response)
    eligible = [
        repo for repo in repos
        if not repo.get("fork")
        and not repo.get("archived")
        and repo.get("name", "").lower() != USERNAME.lower()
        and repo.get("html_url")
    ]
    eligible.sort(key=lambda repo: repo.get("updated_at", ""), reverse=True)
    lines = [
        "| Repository | Description | Updated |",
        "|---|---|---|",
    ]
    for repo in eligible[:LIMIT]:
        name = clean_cell(repo["name"])
        description = clean_cell(repo.get("description") or "No description yet.")
        updated = repo.get("updated_at", "")[:10] or "Unknown"
        lines.append(f"| [{name}]({repo['html_url']}) | {description} | {updated} |")
    if not eligible:
        lines.append("| No public projects found | | |")
    checked = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
    lines.extend(["", f"*Last refreshed: {checked}.*"])
    return "\n".join(lines)

def main():
    with open(README, encoding="utf-8") as source:
        original = source.read()
    if START not in original or END not in original:
        raise SystemExit("Could not find recent-project markers in README.md")
    before, remainder = original.split(START, 1)
    _, after = remainder.split(END, 1)
    updated = before + START + "\n" + recent_projects() + "\n" + END + after
    if updated != original:
        with open(README, "w", encoding="utf-8", newline="\n") as destination:
            destination.write(updated)
        print("Updated the recent projects section.")
    else:
        print("The recent projects section is already current.")

if __name__ == "__main__":
    main()
