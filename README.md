<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/hero-dark.svg" />
    <img src="assets/hero-light.svg" alt="Nika Chigladze (@SonataOfSin) — Cybersecurity engineering student building local-first Linux tools, packet inspection engines, and RFC-verified crypto in Rust and Python" width="100%" />
  </picture>
</div>

<p align="center">
  <a href="https://omarchyplugins.com/plugin.html?id=io.github.sonataofsin.clipguard"><img src="https://img.shields.io/badge/Omarchy%20Plugins-ClipGuard%20Verified-23744d?style=flat-square" alt="ClipGuard verified on Omarchy Plugins" /></a>&nbsp;
  <a href="https://sonataofsin.github.io/Portfolio/"><img src="https://img.shields.io/badge/Portfolio-sonataofsin.github.io-393332?style=flat-square" alt="Portfolio website" /></a>&nbsp;
  <a href="https://github.com/SonataOfSin?tab=repositories"><img src="https://img.shields.io/badge/Repositories-Public%20Work-454145?style=flat-square" alt="Public repositories" /></a>
</p>

## Linux desktop security

Desktop tools built for Wayland and Omarchy 4 with unprivileged runtime boundaries, explicit user consent, and automated test suites.

<p align="center">
  <a href="https://github.com/SonataOfSin/omarchy-clipguard"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/card-clipguard-dark.svg" /><img src="assets/card-clipguard-light.svg" width="49%" alt="ClipGuard — Offline Wayland clipboard secret-leak guard" /></picture></a>&nbsp;
  <a href="https://github.com/SonataOfSin/omacleaner"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/card-omacleaner-dark.svg" /><img src="assets/card-omacleaner-light.svg" width="49%" alt="OmaCleaner — Linux storage analyzer and system maintenance utility" /></picture></a>
</p>

```sh
# Install ClipGuard on Omarchy 4 (listed & verified on omarchyplugins.com)
omarchy plugin add https://github.com/SonataOfSin/omarchy-clipguard.git --enable
```

## Network & AppSec engineering

Zero-dependency implementations written from wire-format and IETF specifications to study protocol parsing, statistical detection, and authenticated encryption.

<p align="center">
  <a href="https://github.com/SonataOfSin/wirewatch-ids"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/card-wirewatch-ids-dark.svg" /><img src="assets/card-wirewatch-ids-light.svg" width="49%" alt="wirewatch-ids — Rust packet inspection and DNS tunneling engine" /></picture></a>&nbsp;
  <a href="https://github.com/SonataOfSin/ferrite-vault"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/card-ferrite-vault-dark.svg" /><img src="assets/card-ferrite-vault-light.svg" width="49%" alt="ferrite-vault — Rust RFC 8439 ChaCha20-Poly1305 AEAD file vault" /></picture></a>
</p>
<p align="center">
  <a href="https://github.com/SonataOfSin/pcap-beacon-hunter"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/card-pcap-beacon-hunter-dark.svg" /><img src="assets/card-pcap-beacon-hunter-light.svg" width="49%" alt="pcap-beacon-hunter — Python binary PCAP and C2 beacon detector" /></picture></a>&nbsp;
  <a href="https://github.com/SonataOfSin/jwt-oauth-auditor"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/card-jwt-oauth-auditor-dark.svg" /><img src="assets/card-jwt-oauth-auditor-light.svg" width="49%" alt="jwt-oauth-auditor — Offline RFC 8725 JWT and PKCE S256 auditor" /></picture></a>
</p>

## Codebase telemetry

Self-hosted language breakdown and security push feed refreshed weekly via GitHub Actions.

<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/telemetry-dark.svg" />
    <img src="assets/telemetry-light.svg" alt="Security codebase language distribution and latest repository pushes" width="100%" />
  </picture>
</div>

## Labs & starter toolkits

- [**cyber_projects**](https://github.com/SonataOfSin/cyber_projects) — Seven standalone Python CLI utilities for SHA-256 file integrity baselines, auth log review, secret scanning, Unix permission checks, HTTP security headers, password entropy signals, and URL triage.
- **Offline AI security labs** — Six focused Python repositories exploring trust boundaries, retrieval provenance, tool sandboxing, and unsafe output rendering without external API keys.

<details>
<summary><strong>Browse all 6 AI security labs</strong></summary>

| Lab | Security concept |
|---|---|
| [ai-prompt-injection-playground](https://github.com/SonataOfSin/ai-prompt-injection-playground) | Separating system instructions from untrusted retrieved text. |
| [ai-red-team-mini-harness](https://github.com/SonataOfSin/ai-red-team-mini-harness) | Repeatable YAML evaluation suites against a local mock model adapter. |
| [agent-permission-sandbox](https://github.com/SonataOfSin/agent-permission-sandbox) | Allowlists and explicit approval checks around simulated agent tool calls. |
| [rag-poisoning-lab](https://github.com/SonataOfSin/rag-poisoning-lab) | Source provenance labels and trust-filtered context assembly in RAG. |
| [llm-output-safety-checker](https://github.com/SonataOfSin/llm-output-safety-checker) | Catching risky execution patterns and escaping untrusted HTML output. |
| [synthetic-data-leak-detector](https://github.com/SonataOfSin/synthetic-data-leak-detector) | Planting and detecting synthetic canary strings in model responses. |

</details>

<details>
<summary><strong>Recently updated public repositories</strong> (auto-refreshed Wednesdays 10:00 Tbilisi time)</summary>

<!-- RECENT-PROJECTS:START -->
| Repository | Description | Updated |
|---|---|---|
| [jwt-oauth-auditor](https://github.com/SonataOfSin/jwt-oauth-auditor) | Offline JWT and OAuth 2.0 security auditor for algorithm confusion, claim validation gaps, and PKCE flow checks | 2026-12-20 |
| [pcap-beacon-hunter](https://github.com/SonataOfSin/pcap-beacon-hunter) | Binary PCAP parser and network anomaly detector for port scans, ARP spoofing, and periodic C2 beaconing | 2026-12-20 |
| [ferrite-vault](https://github.com/SonataOfSin/ferrite-vault) | Authenticated file encryption vault in Rust implementing RFC 8439 ChaCha20-Poly1305 AEAD and PBKDF2-HMAC-SHA256 | 2026-12-20 |
| [wirewatch-ids](https://github.com/SonataOfSin/wirewatch-ids) | Zero-dependency Rust packet inspection and DNS tunneling detection engine for offline PCAP captures | 2026-12-20 |
| [recipe-assistant](https://github.com/SonataOfSin/recipe-assistant) | Python recipe assistant backend with Docker packaging and CI pipeline | 2026-12-20 |

*Last refreshed: 2026-12-20 12:52 UTC.*
<!-- RECENT-PROJECTS:END -->

</details>

---

<p align="center">
  <a href="https://sonataofsin.github.io/Portfolio/">Portfolio</a> &nbsp;·&nbsp;
  <a href="https://omarchyplugins.com/plugin.html?id=io.github.sonataofsin.clipguard">ClipGuard on Omarchy Plugins</a> &nbsp;·&nbsp;
  <a href="https://github.com/SonataOfSin?tab=repositories">All Repositories</a>
  <br />
  <sub><em>Understand the signal. Check the context. Fix the cause.</em></sub>
</p>
