<div align="center">

<img src="security-banner.svg" alt="SonataOfSin — Defensive Security, Linux, Applied Cryptography" width="100%" />

<br /><br />

<a href="https://omarchyplugins.com/plugin.html?id=io.github.sonataofsin.clipguard"><img src="https://img.shields.io/badge/Omarchy%20Plugins-ClipGuard%20Verified-6ea388?style=flat-square" alt="ClipGuard verified on Omarchy Plugins" /></a>
<a href="https://sonataofsin.github.io/Portfolio/"><img src="https://img.shields.io/badge/Portfolio-sonataofsin.github.io-393332?style=flat-square" alt="Portfolio website" /></a>
<img src="https://img.shields.io/badge/Python-454145?style=flat-square&logo=python&logoColor=F0ECE7" alt="Python" />
<img src="https://img.shields.io/badge/Rust-454145?style=flat-square&logo=rust&logoColor=F0ECE7" alt="Rust" />
<img src="https://img.shields.io/badge/Linux-454145?style=flat-square&logo=linux&logoColor=F0ECE7" alt="Linux" />
<img src="https://img.shields.io/badge/Focus-Defensive%20Security-766761?style=flat-square" alt="Defensive security" />

<br /><br />

<img src="assets/focus-cards.svg" alt="Snapshot: ClipGuard published, 13 security repositories, Python and Rust local-first stack" width="100%" />

</div>

<br />

I study cybersecurity by building small, local-first tools in **Python** and **Rust** with minimal dependencies, strict tests, and clear threat models. Most of my work focuses on Linux desktop security, offline packet analysis, applied cryptography, and AI application red teaming.

---

## Flagship tools

| Project | Stack | Status | What it does |
|---|---|---|---|
| [**ClipGuard**](https://github.com/SonataOfSin/omarchy-clipguard) | Python · QML | [**Listed & Verified**](https://omarchyplugins.com/plugin.html?id=io.github.sonataofsin.clipguard) | Watches Wayland clipboard locally for leaked secrets, verifies targeted selection clears, purges history, and keeps an encrypted RAM-keyed scratch vault. |
| [**OmaCleaner**](https://github.com/SonataOfSin/omacleaner) | Rust · GTK4 | [In Review #18220](https://github.com/omacom/omarchy-plugin-marketplace/issues/18220) | Linux maintenance utility with storage analysis, safe cleanup workflows, locked dependency builds, and defensive checks for Omarchy 4. |
| [**Cyber Projects**](https://github.com/SonataOfSin/cyber_projects) | Python | MIT · CI | Seven standalone CLI tools covering file integrity, log review, secret scanning, file permissions, HTTP headers, password signals, and URL triage. |

> Install ClipGuard on Omarchy 4:
> ```sh
> omarchy plugin add https://github.com/SonataOfSin/omarchy-clipguard.git --enable
> ```

---

## Network & AppSec engineering

Zero-bloat tools written to practice wire-level protocol parsing, anomaly detection, and authenticated encryption from RFC specifications.

| Project | Stack | CI | Focus |
|---|---|---|---|
| [**wirewatch-ids**](https://github.com/SonataOfSin/wirewatch-ids) | Rust | ![CI](https://github.com/SonataOfSin/wirewatch-ids/actions/workflows/ci.yml/badge.svg) | Bounds-checked PCAP and RFC 1035 DNS decoder flagging high-entropy DNS tunneling, SYN floods, and cleartext credentials. |
| [**ferrite-vault**](https://github.com/SonataOfSin/ferrite-vault) | Rust | ![CI](https://github.com/SonataOfSin/ferrite-vault/actions/workflows/ci.yml/badge.svg) | Authenticated file vault implementing RFC 8439 ChaCha20-Poly1305 AEAD, PBKDF2-HMAC-SHA256, header AAD binding, and key zeroization. |
| [**pcap-beacon-hunter**](https://github.com/SonataOfSin/pcap-beacon-hunter) | Python | ![CI](https://github.com/SonataOfSin/pcap-beacon-hunter/actions/workflows/ci.yml/badge.svg) | Binary libpcap reader and stateful detector for TCP SYN sweeps, stealth flag probes, ARP spoofing, and jittered C2 beaconing. |
| [**jwt-oauth-auditor**](https://github.com/SonataOfSin/jwt-oauth-auditor) | Python | ![CI](https://github.com/SonataOfSin/jwt-oauth-auditor/actions/workflows/ci.yml/badge.svg) | Offline RFC 8725 JWT and RFC 7636 OAuth 2.0 PKCE auditor checking key confusion, `jku`/`kid` injection vectors, and flow downgrades. |

---

## AI security labs

Offline lessons demonstrating how AI applications fail and how basic software controls reduce risk.

| Lab | Concept |
|---|---|
| [**ai-prompt-injection-playground**](https://github.com/SonataOfSin/ai-prompt-injection-playground) | Treating retrieved text as untrusted data across trust boundaries. |
| [**ai-red-team-mini-harness**](https://github.com/SonataOfSin/ai-red-team-mini-harness) | YAML-driven repeatable security checks against a mock AI adapter. |
| [**agent-permission-sandbox**](https://github.com/SonataOfSin/agent-permission-sandbox) | Allowlists and explicit approval gates for simulated agent tool calls. |
| [**rag-poisoning-lab**](https://github.com/SonataOfSin/rag-poisoning-lab) | Document trust labels and provenance filtering in retrieval pipelines. |
| [**llm-output-safety-checker**](https://github.com/SonataOfSin/llm-output-safety-checker) | Flagging unsafe output patterns and enforcing HTML escaping. |
| [**synthetic-data-leak-detector**](https://github.com/SonataOfSin/synthetic-data-leak-detector) | Catching planted canary values in local model output text. |

---

## Toolkit

| Area | Technologies |
|---|---|
| **Languages** | `Python` · `Rust` · `QML` · `TypeScript` · `Bash` |
| **Security** | `PCAP / IDS` · `ChaCha20-Poly1305` · `JWT / OAuth 2.0` · `Secret Scanning` · `AI Red Teaming` |
| **Systems & Tooling** | `Linux` · `Wayland` · `Hyprland` · `GTK4` · `FastAPI` · `GitHub Actions` · `Git` |

---

## Recently updated

Refreshed weekly by GitHub Actions (Wednesdays 10:00 Tbilisi time).

<!-- RECENT-PROJECTS:START -->
| Repository | Description | Updated |
|---|---|---|
| [omacleaner](https://github.com/SonataOfSin/omacleaner) | Linux maintenance utility with storage analysis, safe cleanup, and defensive checks for Omarchy 4 | 2026-12-20 |
| [omarchy-clipguard](https://github.com/SonataOfSin/omarchy-clipguard) | Offline Wayland clipboard secret-leak guard, verified auto-scrub countdown bar widget, and ephemeral runtime vault for Omarchy 4 | 2026-12-20 |
| [ferrite-vault](https://github.com/SonataOfSin/ferrite-vault) | Authenticated file encryption vault in Rust implementing RFC 8439 ChaCha20-Poly1305 AEAD and PBKDF2-HMAC-SHA256 | 2026-12-18 |
| [jwt-oauth-auditor](https://github.com/SonataOfSin/jwt-oauth-auditor) | Offline JWT and OAuth 2.0 security auditor for algorithm confusion, claim validation gaps, and PKCE flow checks | 2026-12-18 |
| [wirewatch-ids](https://github.com/SonataOfSin/wirewatch-ids) | Zero-dependency Rust packet inspection and DNS tunneling detection engine for offline PCAP captures | 2026-12-18 |

*Last refreshed: 2026-12-20 12:39 UTC.*
<!-- RECENT-PROJECTS:END -->

---

<div align="center">

[Portfolio](https://sonataofsin.github.io/Portfolio/) · [ClipGuard on Omarchy Plugins](https://omarchyplugins.com/plugin.html?id=io.github.sonataofsin.clipguard) · [GitHub Repositories](https://github.com/SonataOfSin?tab=repositories)

<br />

*Understand the signal. Check the context. Fix the cause.*

</div>
