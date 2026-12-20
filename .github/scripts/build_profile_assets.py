#!/usr/bin/env python3
"""Generate dual-theme (dark & light) SVG hero and clickable Bento project cards."""

from __future__ import annotations

import html
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ASSETS = ROOT / "assets"

SANS = "system-ui, -apple-system, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif"
MONO = "'JetBrains Mono', ui-monospace, SFMono-Regular, Menlo, Consolas, monospace"

THEMES = {
    "dark": {
        "surface": "#151417",
        "surface_alt": "#1d1b20",
        "console_bg": "#100f12",
        "border": "#2e2a30",
        "border_subtle": "#242126",
        "ink": "#efeae4",
        "ink_muted": "#a39a93",
        "ink_faint": "#6e6660",
        "accent": "#d4a373",
        "accent_soft": "#2a221d",
        "ok": "#6ea388",
        "ok_soft": "#192620",
        "warn": "#d4a373",
        "warn_soft": "#29211a",
        "chip_bg": "#211e24",
        "rust": "#dea584",
        "python": "#6fa8dc",
        "grid": "#efeae4",
        "grid_opacity": "0.035",
    },
    "light": {
        "surface": "#faf8f5",
        "surface_alt": "#f2eee9",
        "console_bg": "#f3efe9",
        "border": "#dcd4cb",
        "border_subtle": "#e7e0d8",
        "ink": "#1d1b1e",
        "ink_muted": "#5c544e",
        "ink_faint": "#8a8079",
        "accent": "#9c5a3c",
        "accent_soft": "#f1e4dc",
        "ok": "#23744d",
        "ok_soft": "#e1efe8",
        "warn": "#9c5a3c",
        "warn_soft": "#f2e5dc",
        "chip_bg": "#efeae3",
        "rust": "#b8542c",
        "python": "#2b6cb0",
        "grid": "#1d1b1e",
        "grid_opacity": "0.035",
    },
}


def esc(text: str) -> str:
    return html.escape(text, quote=True)


def build_hero(theme_name: str, t: dict[str, str]) -> str:
    tags = ["Rust", "Python", "Linux & Wayland", "Packet Inspection", "RFC Crypto", "AI Security"]
    tag_x = 48
    tag_elems: list[str] = []
    for label in tags:
        w = len(label) * 7.6 + 22
        tag_elems.append(
            f'<rect x="{tag_x:.1f}" y="220" width="{w:.1f}" height="26" rx="6" '
            f'fill="{t["chip_bg"]}" stroke="{t["border"]}" stroke-width="1"/>'
            f'<text x="{tag_x + w / 2:.1f}" y="237" fill="{t["ink_muted"]}" '
            f'font-family="{MONO}" font-size="11.5" text-anchor="middle">{esc(label)}</text>'
        )
        tag_x += w + 8

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="284" viewBox="0 0 1200 284" role="img" aria-labelledby="heroTitle heroDesc">
  <title id="heroTitle">Nika Chigladze (@SonataOfSin) — Cybersecurity Engineering Student</title>
  <desc id="heroDesc">Local-first Linux security tools, packet analyzers, and RFC-verified cryptography in Rust and Python.</desc>
  <defs>
    <pattern id="dotGrid" width="24" height="24" patternUnits="userSpaceOnUse">
      <circle cx="2" cy="2" r="1" fill="{t['grid']}" fill-opacity="{t['grid_opacity']}"/>
    </pattern>
    <linearGradient id="pulseLine" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="{t['accent']}" stop-opacity="0"/>
      <stop offset="50%" stop-color="{t['accent']}" stop-opacity="0.95"/>
      <stop offset="100%" stop-color="{t['ok']}" stop-opacity="0"/>
    </linearGradient>
    <style>
      @keyframes sweep {{
        0% {{ stroke-dashoffset: 440; }}
        100% {{ stroke-dashoffset: -440; }}
      }}
      @keyframes ledPulse {{
        0%, 100% {{ opacity: 1; }}
        50% {{ opacity: 0.38; }}
      }}
      @keyframes lineReveal {{
        from {{ opacity: 0; }}
        to {{ opacity: 1; }}
      }}
      .trace-sweep {{
        stroke-dasharray: 96 344;
        animation: sweep 6.5s linear infinite;
      }}
      .live-led {{
        animation: ledPulse 2.8s ease-in-out infinite;
      }}
      .t-row-1 {{ animation: lineReveal 0.45s ease-out 0.1s both; }}
      .t-row-2 {{ animation: lineReveal 0.45s ease-out 0.25s both; }}
      .t-row-3 {{ animation: lineReveal 0.45s ease-out 0.4s both; }}
      .t-row-4 {{ animation: lineReveal 0.45s ease-out 0.55s both; }}
      @media (prefers-reduced-motion: reduce) {{
        .trace-sweep, .live-led, .t-row-1, .t-row-2, .t-row-3, .t-row-4 {{
          animation: none !important;
        }}
      }}
    </style>
  </defs>

  <!-- Main card frame -->
  <rect x="0.75" y="0.75" width="1198.5" height="282.5" rx="16" fill="{t['surface']}" stroke="{t['border']}" stroke-width="1.5"/>
  <rect x="1.5" y="1.5" width="1197" height="281" rx="15" fill="url(#dotGrid)"/>

  <!-- Left accent bar -->
  <rect x="0.75" y="44" width="3.5" height="196" rx="1.75" fill="{t['accent']}"/>

  <!-- Status line -->
  <circle class="live-led" cx="55" cy="48" r="4" fill="{t['ok']}"/>
  <text x="68" y="52" fill="{t['ink_muted']}" font-family="{SANS}" font-size="13" font-weight="500">ClipGuard verified on Omarchy Plugins  ·  Tbilisi, Georgia</text>

  <!-- Identity -->
  <text x="48" y="102" fill="{t['ink']}" font-family="{SANS}" font-size="36" font-weight="700" letter-spacing="-0.6">Nika Chigladze</text>
  <text x="330" y="101" fill="{t['accent']}" font-family="{MONO}" font-size="16" font-weight="500">@SonataOfSin</text>

  <!-- Thesis -->
  <text x="48" y="146" fill="{t['ink']}" font-family="{SANS}" font-size="16.5" font-weight="400">Cybersecurity engineering student building local-first Linux tools,</text>
  <text x="48" y="172" fill="{t['ink_muted']}" font-family="{SANS}" font-size="16.5" font-weight="400">packet inspection engines, and RFC-verified crypto in Rust and Python.</text>

  <!-- Focus chips -->
  {''.join(tag_elems)}

  <!-- Right inspection console -->
  <g transform="translate(716, 30)">
    <rect x="0" y="0" width="444" height="224" rx="11" fill="{t['console_bg']}" stroke="{t['border']}" stroke-width="1.25"/>
    <!-- Console top bar -->
    <rect x="1" y="1" width="442" height="34" rx="10" fill="{t['surface_alt']}"/>
    <line x1="0" y1="35" x2="444" y2="35" stroke="{t['border']}" stroke-width="1"/>
    <circle cx="18" cy="18" r="3.5" fill="{t['ink_faint']}"/>
    <circle cx="30" cy="18" r="3.5" fill="{t['ink_faint']}"/>
    <circle cx="42" cy="18" r="3.5" fill="{t['ok']}"/>
    <text x="60" y="22" fill="{t['ink_muted']}" font-family="{MONO}" font-size="11.5">local-telemetry  ·  offline</text>
    <text x="426" y="22" fill="{t['ok']}" font-family="{MONO}" font-size="11" text-anchor="end">4 checks ok</text>

    <!-- Animated signal sweep along divider -->
    <line x1="8" y1="35" x2="436" y2="35" stroke="url(#pulseLine)" stroke-width="2" class="trace-sweep"/>

    <!-- Telemetry rows -->
    <g font-family="{MONO}" font-size="12">
      <g class="t-row-1" transform="translate(18, 66)">
        <text x="0" y="0" fill="{t['accent']}">wirewatch</text>
        <text x="88" y="0" fill="{t['ink_muted']}">UDP/53  H=4.57b/c</text>
        <rect x="304" y="-13" width="104" height="19" rx="4" fill="{t['ok_soft']}"/>
        <text x="356" y="0" fill="{t['ok']}" font-size="11" text-anchor="middle">DNS_TUNNEL</text>
      </g>

      <g class="t-row-2" transform="translate(18, 104)">
        <text x="0" y="0" fill="{t['accent']}">ferrite</text>
        <text x="88" y="0" fill="{t['ink_muted']}">RFC8439 41B-AAD</text>
        <rect x="304" y="-13" width="104" height="19" rx="4" fill="{t['ok_soft']}"/>
        <text x="356" y="0" fill="{t['ok']}" font-size="11" text-anchor="middle">TAG_VALID</text>
      </g>

      <g class="t-row-3" transform="translate(18, 142)">
        <text x="0" y="0" fill="{t['python']}">pcap-hunt</text>
        <text x="88" y="0" fill="{t['ink_muted']}">dt=29.8s CV=0.037</text>
        <rect x="304" y="-13" width="104" height="19" rx="4" fill="{t['ok_soft']}"/>
        <text x="356" y="0" fill="{t['ok']}" font-size="11" text-anchor="middle">C2_BEACON</text>
      </g>

      <g class="t-row-4" transform="translate(18, 180)">
        <text x="0" y="0" fill="{t['python']}">clipguard</text>
        <text x="88" y="0" fill="{t['ink_muted']}">Wayland ghp_..9a2f</text>
        <rect x="304" y="-13" width="104" height="19" rx="4" fill="{t['ok_soft']}"/>
        <text x="356" y="0" fill="{t['ok']}" font-size="11" text-anchor="middle">SCRUB_OK</text>
      </g>
    </g>

    <line x1="18" y1="198" x2="426" y2="198" stroke="{t['border_subtle']}" stroke-width="1"/>
    <text x="18" y="213" fill="{t['ink_faint']}" font-family="{MONO}" font-size="10.5">$ understand the signal · check the context · fix the cause</text>
  </g>
</svg>
"""


def build_project_card(
    t: dict[str, str],
    *,
    title: str,
    badge_text: str,
    badge_kind: str,  # "ok" or "warn"
    line1: str,
    line2: str,
    lang: str,  # "Rust" or "Python"
    stack: str,
    spec: str,
) -> str:
    lang_color = t["rust"] if lang == "Rust" else t["python"]
    b_fg = t["ok"] if badge_kind == "ok" else t["warn"]
    b_bg = t["ok_soft"] if badge_kind == "ok" else t["warn_soft"]
    badge_w = len(badge_text) * 7.0 + 30
    spec_w = len(spec) * 7.1 + 22
    spec_x = 560 - spec_w

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="584" height="174" viewBox="0 0 584 174" role="img" aria-label="{esc(title)} — {esc(line1)} {esc(line2)}">
  <rect x="0.75" y="0.75" width="582.5" height="172.5" rx="12" fill="{t['surface']}" stroke="{t['border']}" stroke-width="1.5"/>
  <rect x="0.75" y="26" width="3.5" height="122" rx="1.75" fill="{lang_color}"/>

  <!-- Header row -->
  <text x="24" y="38" fill="{t['ink']}" font-family="{SANS}" font-size="19.5" font-weight="700" letter-spacing="-0.2">{esc(title)}</text>

  <g transform="translate({560 - badge_w:.1f}, 19)">
    <rect x="0" y="0" width="{badge_w:.1f}" height="24" rx="12" fill="{b_bg}"/>
    <circle cx="13" cy="12" r="3" fill="{b_fg}"/>
    <text x="{19 + (badge_w - 24) / 2:.1f}" y="16" fill="{b_fg}" font-family="{MONO}" font-size="11" font-weight="500" text-anchor="middle">{esc(badge_text)}</text>
  </g>

  <!-- Description -->
  <text x="24" y="74" fill="{t['ink_muted']}" font-family="{SANS}" font-size="14">{esc(line1)}</text>
  <text x="24" y="96" fill="{t['ink_muted']}" font-family="{SANS}" font-size="14">{esc(line2)}</text>

  <!-- Divider -->
  <line x1="24" y1="122" x2="560" y2="122" stroke="{t['border_subtle']}" stroke-width="1"/>

  <!-- Footer metadata -->
  <circle cx="30" cy="146" r="4.5" fill="{lang_color}"/>
  <text x="42" y="150" fill="{t['ink']}" font-family="{MONO}" font-size="12" font-weight="600">{esc(lang)}</text>
  <text x="96" y="150" fill="{t['ink_muted']}" font-family="{MONO}" font-size="11.5">{esc(stack)}</text>

  <rect x="{spec_x:.1f}" y="134" width="{spec_w:.1f}" height="22" rx="5" fill="{t['chip_bg']}" stroke="{t['border']}" stroke-width="1"/>
  <text x="{spec_x + spec_w / 2:.1f}" y="149" fill="{t['ink_muted']}" font-family="{MONO}" font-size="11" text-anchor="middle">{esc(spec)}</text>
</svg>
"""


CARDS = {
    "clipguard": {
        "title": "ClipGuard",
        "badge_text": "Listed on Omarchy",
        "badge_kind": "ok",
        "line1": "Offline Wayland clipboard secret-leak guard with verified selection",
        "line2": "clears, history purging, and an encrypted RAM-keyed scratch vault.",
        "lang": "Python",
        "stack": "· QML · Wayland · wl-clipboard",
        "spec": "Omarchy 4 · MIT",
    },
    "omacleaner": {
        "title": "OmaCleaner",
        "badge_text": "In Review #18220",
        "badge_kind": "warn",
        "line1": "Linux storage analyzer and system maintenance tool with locked",
        "line2": "Cargo builds, critical-package shields, and Polkit privilege gates.",
        "lang": "Rust",
        "stack": "· GTK4 · Polkit · Quickshell",
        "spec": "Omarchy 4 · MIT",
    },
    "wirewatch-ids": {
        "title": "wirewatch-ids",
        "badge_text": "CI Passing",
        "badge_kind": "ok",
        "line1": "Zero-dependency packet inspection engine detecting high-entropy",
        "line2": "DNS tunneling, pointer loops, SYN floods, and cleartext credentials.",
        "lang": "Rust",
        "stack": "· zero-dep · safe slice parser",
        "spec": "RFC 1035 · PCAP",
    },
    "ferrite-vault": {
        "title": "ferrite-vault",
        "badge_text": "CI Passing",
        "badge_kind": "ok",
        "line1": "Authenticated file encryption vault binding a 41-byte AAD header",
        "line2": "with constant-time MAC checks and volatile stack key zeroization.",
        "lang": "Rust",
        "stack": "· zero-dep · ChaCha20-Poly1305",
        "spec": "RFC 8439 · PBKDF2",
    },
    "pcap-beacon-hunter": {
        "title": "pcap-beacon-hunter",
        "badge_text": "CI Passing",
        "badge_kind": "ok",
        "line1": "Binary libpcap decoder and stateful flow analyzer for SYN sweeps,",
        "line2": "Xmas/NULL stealth probes, ARP spoofing, and jittered C2 beacons.",
        "lang": "Python",
        "stack": "· stdlib · statistical flow CV",
        "spec": "libpcap · 802.1Q",
    },
    "jwt-oauth-auditor": {
        "title": "jwt-oauth-auditor",
        "badge_text": "CI Passing",
        "badge_kind": "ok",
        "line1": "Offline authentication auditor checking RS256-to-HS256 public-key",
        "line2": "HMAC confusion, jku/kid injection, weak secrets, and PKCE S256.",
        "lang": "Python",
        "stack": "· stdlib · constant-time HMAC",
        "spec": "RFC 8725 · PKCE",
    },
}


def main() -> None:
    ASSETS.mkdir(parents=True, exist_ok=True)
    for theme_name, palette in THEMES.items():
        (ASSETS / f"hero-{theme_name}.svg").write_text(
            build_hero(theme_name, palette),
            encoding="utf-8",
        )
        for slug, cfg in CARDS.items():
            (ASSETS / f"card-{slug}-{theme_name}.svg").write_text(
                build_project_card(palette, **cfg),
                encoding="utf-8",
            )
    # Keep root security-banner.svg synced to hero-dark.svg for backwards compatibility
    (ROOT / "security-banner.svg").write_text(
        (ASSETS / "hero-dark.svg").read_text(encoding="utf-8"),
        encoding="utf-8",
    )
    print(f"Generated {2 + len(CARDS) * 2} dual-theme SVGs in {ASSETS}")


if __name__ == "__main__":
    main()
