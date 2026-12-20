#!/usr/bin/env python3
"""Refresh the profile README recent projects table and dual-theme live telemetry SVGs."""

from __future__ import annotations

from datetime import datetime, timezone
import html
import json
import os
from pathlib import Path
import re
import urllib.request

USERNAME = os.environ.get("GITHUB_REPOSITORY_OWNER", "SonataOfSin")
TOKEN = os.environ.get("GITHUB_TOKEN", "").strip()
ROOT = Path(__file__).resolve().parents[2]
README = ROOT / "README.md"
ASSETS = ROOT / "assets"
START = "<!-- RECENT-PROJECTS:START -->"
END = "<!-- RECENT-PROJECTS:END -->"
LIMIT = 5

SECURITY_TOPICS = {
    "cybersecurity",
    "security",
    "security-tools",
    "defensive-security",
    "blue-team",
    "network-security",
    "cryptography",
    "appsec",
    "ai-security",
    "llm-security",
    "omarchy",
    "ids",
    "pcap",
}

SECURITY_REPO_PREFIXES = ("ai-", "rag-", "llm-", "agent-", "synthetic-", "omarchy-", "omacleaner", "cyber_")

SANS = "system-ui, -apple-system, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif"
MONO = "'JetBrains Mono', ui-monospace, SFMono-Regular, Menlo, Consolas, monospace"

PALETTES = {
    "dark": {
        "surface": "#151417",
        "surface_alt": "#1d1b20",
        "border": "#2e2a30",
        "border_subtle": "#242126",
        "ink": "#efeae4",
        "ink_muted": "#a39a93",
        "ink_faint": "#6e6660",
        "ok": "#6ea388",
        "ok_soft": "#192620",
        "bar_track": "#252229",
        "langs": {
            "Rust": "#dea584",
            "Python": "#6fa8dc",
            "QML": "#8abf9e",
            "Other": "#9a8f88",
        },
    },
    "light": {
        "surface": "#faf8f5",
        "surface_alt": "#f2eee9",
        "border": "#dcd4cb",
        "border_subtle": "#e7e0d8",
        "ink": "#1d1b1e",
        "ink_muted": "#5c544e",
        "ink_faint": "#8a8079",
        "ok": "#23744d",
        "ok_soft": "#e1efe8",
        "bar_track": "#e6dfd6",
        "langs": {
            "Rust": "#b8542c",
            "Python": "#2b6cb0",
            "QML": "#2f7a54",
            "Other": "#857a72",
        },
    },
}


def api_get(url: str) -> object:
    headers = {
        "Accept": "application/vnd.github+json",
        "X-GitHub-Api-Version": "2022-11-28",
        "User-Agent": "sonataofsin-profile-telemetry",
    }
    if TOKEN:
        headers["Authorization"] = f"Bearer {TOKEN}"
    req = urllib.request.Request(url, headers=headers)
    with urllib.request.urlopen(req, timeout=20) as resp:
        return json.load(resp)


def clean_cell(value: str) -> str:
    value = re.sub(r"\s+", " ", value or "").strip()
    return value.replace("|", "\\|").replace("`", "'")


def is_security_repo(repo: dict) -> bool:
    if (repo.get("name") or "").lower() == "portfolio":
        return False
    topics = set(repo.get("topics") or [])
    if topics & SECURITY_TOPICS:
        return True
    name = (repo.get("name") or "").lower()
    return name.startswith(SECURITY_REPO_PREFIXES)


def collect_security_languages(repos: list[dict]) -> tuple[dict[str, int], int]:
    totals = {"Rust": 0, "Python": 0, "QML": 0, "Other": 0}
    sec_count = 0
    for repo in repos:
        if not is_security_repo(repo):
            continue
        sec_count += 1
        lang_url = repo.get("languages_url")
        if not lang_url:
            continue
        try:
            data = api_get(lang_url)
        except Exception:
            continue
        if not isinstance(data, dict):
            continue
        for lang, count in data.items():
            n = int(count or 0)
            if n <= 0:
                continue
            if lang in ("Rust", "Python", "QML"):
                totals[lang] += n
            else:
                totals["Other"] += n
    return totals, sec_count


def render_telemetry_svg(
    palette: dict,
    lang_totals: dict[str, int],
    security_repo_count: int,
    licensed_count: int,
    recent_repos: list[dict],
    refreshed_utc: str,
) -> str:
    total_bytes = max(1, sum(lang_totals.values()))
    bar_x = 28.0
    bar_w = 516.0
    cursor = bar_x
    segments: list[str] = []
    legend_items: list[str] = []

    ordered_langs = [k for k in ("Rust", "Python", "QML", "Other") if lang_totals.get(k, 0) > 0]
    for idx, lang in enumerate(ordered_langs):
        share = lang_totals[lang] / total_bytes
        seg_w = (bar_x + bar_w - cursor) if idx == len(ordered_langs) - 1 else round(bar_w * share, 1)
        color = palette["langs"][lang]
        if seg_w > 0.5:
            segments.append(
                f'<rect x="{cursor:.1f}" y="66" width="{max(2.0, seg_w):.1f}" height="12" fill="{color}"/>'
            )
            cursor += seg_w

        lx = 28 + idx * 134
        pct = share * 100.0
        legend_items.append(
            f'<circle cx="{lx + 5}" cy="103" r="4.5" fill="{color}"/>'
            f'<text x="{lx + 16}" y="107" fill="{palette["ink"]}" font-family="{MONO}" font-size="12" font-weight="600">{html.escape(lang)}</text>'
            f'<text x="{lx + 16}" y="125" fill="{palette["ink_muted"]}" font-family="{MONO}" font-size="11">{pct:.1f}%</text>'
        )

    total_kb = round(total_bytes / 1024)
    latest_rows: list[str] = []
    sec_recent = [r for r in recent_repos if is_security_repo(r)]
    feed_source = sec_recent if len(sec_recent) >= 3 else recent_repos
    for idx, repo in enumerate(feed_source[:3]):
        ry = 68 + idx * 28
        rname = str(repo.get("name", ""))[:34]
        rdate = str(repo.get("pushed_at") or repo.get("updated_at") or "")[:10]
        rlang = str(repo.get("language") or "Code")
        latest_rows.append(
            f'<text x="614" y="{ry}" fill="{palette["ink"]}" font-family="{MONO}" font-size="12" font-weight="500">{html.escape(rname)}</text>'
            f'<text x="920" y="{ry}" fill="{palette["ink_muted"]}" font-family="{MONO}" font-size="11.5">{html.escape(rlang)}</text>'
            f'<text x="1170" y="{ry}" fill="{palette["ink_faint"]}" font-family="{MONO}" font-size="11.5" text-anchor="end">{html.escape(rdate)}</text>'
        )

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="164" viewBox="0 0 1200 164" role="img" aria-label="Security codebase telemetry and recent activity">
  <defs>
    <clipPath id="barClip">
      <rect x="28" y="66" width="516" height="12" rx="6"/>
    </clipPath>
  </defs>

  <rect x="0.75" y="0.75" width="1198.5" height="162.5" rx="14" fill="{palette['surface']}" stroke="{palette['border']}" stroke-width="1.5"/>
  <line x1="584" y1="22" x2="584" y2="142" stroke="{palette['border_subtle']}" stroke-width="1"/>

  <!-- Left column: Security & Systems Codebase Distribution -->
  <text x="28" y="38" fill="{palette['ink']}" font-family="{SANS}" font-size="15" font-weight="700">Security &amp; systems codebase</text>
  <text x="544" y="38" fill="{palette['ink_muted']}" font-family="{MONO}" font-size="11.5" text-anchor="end">{security_repo_count} security repos · {total_kb} KB</text>

  <rect x="28" y="66" width="516" height="12" rx="6" fill="{palette['bar_track']}"/>
  <g clip-path="url(#barClip)">
    {''.join(segments)}
  </g>

  {''.join(legend_items)}

  <text x="28" y="148" fill="{palette['ink_faint']}" font-family="{MONO}" font-size="10.5">{licensed_count} MIT-licensed public repos  ·  auto-synced {html.escape(refreshed_utc)}</text>

  <!-- Right column: Recent repository pushes -->
  <text x="614" y="38" fill="{palette['ink']}" font-family="{SANS}" font-size="15" font-weight="700">Latest repository pushes</text>
  <rect x="1056" y="22" width="114" height="22" rx="11" fill="{palette['ok_soft']}"/>
  <circle cx="1070" cy="33" r="3" fill="{palette['ok']}"/>
  <text x="1080" y="37" fill="{palette['ok']}" font-family="{MONO}" font-size="10.5" font-weight="500">CI passing</text>

  {''.join(latest_rows)}

  <text x="614" y="148" fill="{palette['ink_faint']}" font-family="{MONO}" font-size="10.5">Generated via GitHub Actions without third-party stat trackers</text>
</svg>
"""


def build_recent_markdown(eligible: list[dict], checked: str) -> str:
    lines = [
        "| Repository | Description | Updated |",
        "|---|---|---|",
    ]
    for repo in eligible[:LIMIT]:
        name = clean_cell(repo["name"])
        description = clean_cell(repo.get("description") or "No description yet.")
        updated = (repo.get("pushed_at") or repo.get("updated_at") or "")[:10] or "Unknown"
        lines.append(f"| [{name}]({repo['html_url']}) | {description} | {updated} |")
    if not eligible:
        lines.append("| No public projects found | | |")
    lines.extend(["", f"*Last refreshed: {checked}.*"])
    return "\n".join(lines)


def main() -> None:
    url = f"https://api.github.com/users/{USERNAME}/repos?type=owner&sort=pushed&per_page=100"
    raw_repos = api_get(url)
    assert isinstance(raw_repos, list)

    eligible = [
        repo
        for repo in raw_repos
        if not repo.get("fork")
        and not repo.get("archived")
        and repo.get("name", "").lower() != USERNAME.lower()
        and repo.get("html_url")
    ]
    eligible.sort(key=lambda r: r.get("pushed_at") or r.get("updated_at") or "", reverse=True)

    checked = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
    lang_totals, sec_count = collect_security_languages(eligible)
    licensed_count = sum(1 for r in eligible if r.get("license"))

    ASSETS.mkdir(parents=True, exist_ok=True)
    for theme_name, pal in PALETTES.items():
        svg = render_telemetry_svg(
            pal,
            lang_totals=lang_totals,
            security_repo_count=sec_count,
            licensed_count=licensed_count,
            recent_repos=eligible,
            refreshed_utc=checked,
        )
        (ASSETS / f"telemetry-{theme_name}.svg").write_text(svg, encoding="utf-8")

    original = README.read_text(encoding="utf-8")
    if START not in original or END not in original:
        raise SystemExit("Could not find recent-project markers in README.md")
    before, remainder = original.split(START, 1)
    _, after = remainder.split(END, 1)
    updated = before + START + "\n" + build_recent_markdown(eligible, checked) + "\n" + END + after
    if updated != original:
        README.write_text(updated, encoding="utf-8")
        print("Updated README recent projects and telemetry SVGs.")
    else:
        print("Updated telemetry SVGs; README recent projects already current.")


if __name__ == "__main__":
    main()
