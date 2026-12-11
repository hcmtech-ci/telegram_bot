<p align="center"><img src="https://raw.githubusercontent.com/hcmtech-ci/telegram_bot/main/logo.png" alt="HCM Team Development" width="240"></p>

<div align="center">

# HCM VPN Management

**Manage smarter. Connect better.**

Self-hosted Telegram VPN shop and 3X-UI management platform.

![Status](https://img.shields.io/badge/status-development-orange?style=flat-square) ![Go](https://img.shields.io/badge/backend-Go-00ADD8?style=flat-square) ![SQLite](https://img.shields.io/badge/database-SQLite-003B57?style=flat-square) ![Linux](https://img.shields.io/badge/target-Linux-475569?style=flat-square)

[Website](https://hcmtech-ci.github.io/telegram_bot/) · [မြန်မာဘာသာ](README.mm.md) · [Releases](https://github.com/hcmtech-ci/telegram_bot/releases) · [Support](https://github.com/hcmtech-ci/telegram_bot/issues)

</div>

<!-- project-status:start -->
### Current project status

Completed checkpoints: A, B, C, D, E

Current step: E+01 — Server Groups

Checkpoint: `e18c54016d4caaa8a55f16cc6722b5945fd7754a` (local)

Production validation: pending · 2026-12-11

<!-- project-status:end -->

> Development preview — 2026-12-11. No production release or verified installation command yet. Implementation is under active development; independent validation is pending.

## Current implementation

| Phase | Development progress |
|---|---|
| A | Go architecture and Python data compatibility prototype |
| B | SQLite compatibility, scrypt authentication, optional TOTP, recovery codes, permissions, session revocation, encrypted archive validation and journaled restore recovery |
| C | Integer MMK wallet ledger, KBZPay approval, idempotent checkout and renewal, durable reservations and reconciliation |
| D | Panel management, encrypted credentials, inbound/client overview, monitoring and manual issuance; mocked session-cookie and Bearer API integration |
| E | Implementation checkpoint completed: Telegram workflows and editable message catalog |

Phase E checkpoint: `e18c54016d4caaa8a55f16cc6722b5945fd7754a` (local). Focused Go tests, vet, formatting and diff checks passed. Full Go tests remain blocked by Windows restore failures; Python tests were not run. Production validation remains pending.

## Architecture

```mermaid
flowchart TD
 T[Telegram Bot] --> G[Go Backend]
 A[Admin Web] --> G
 M[Customer Mini App - planned] --> G
 G --> S[(Shop SQLite DB)]
 G --> D[(Admin SQLite DB)]
 G --> X[3X-UI API]
 X --> P[VPN Panels]
 S --> B[Encrypted Backup]
 D --> B
```

Go backend and bot; SQLite WAL; planned embedded TypeScript/HTML/CSS frontend, Bash installer, Nginx and systemd. No production Python or Node runtime is intended.

## Planned release features

<details>
<summary>View details</summary>

- Trading-style dashboard, live graphs, modal forms, drawers, responsive Mini App, profile photos and light/dark/system themes.
- Customer profiles, global search, bulk actions, tags, CSV export, revenue reporting and notification center.
- Singapore and United States server groups, configurable priorities, fill-first overflow, drain mode, capacity warnings and inbound allocation control.
- Default 85 clients per panel and 8 per inbound; count actual clients, retained expired keys and pending reservations. No silent cross-country fallback. External panel changes require reconciliation and coordinated writers for strict limits.
- Group-specific plans and pricing, automatic wallet purchase, opt-in auto renewal, discount codes, VIP pricing, duplicate-proof warnings, scheduled broadcasts.
- Server synchronization, safe transfers, health monitoring, emergency stop and failed-operation recovery.
- Shop-managed date-expired keys retained for 10 days by default; verified deletion releases capacity, preserves history and excludes unresolved renewals. Quota exhaustion alone does not trigger deletion.

```mermaid
flowchart TD
 A[Choose group and plan] --> B[Validate wallet and reserve capacity]
 B --> C[Select eligible panel and inbound]
 C --> D[Create and verify client]
 D --> E{Outcome}
 E -->|Success| F[Settle and deliver key]
 E -->|Unknown| G[Hold and reconcile]
 E -->|Confirmed failure| H[Release and refund]
```

</details>

## Backup and restore

<details>
<summary>View details</summary>

Encrypted archive compatibility and journaled recovery have been exercised in development. Final scheduling target: every 15 minutes and daily at 06:30 Asia/Yangon; retain 3 quick and 7 daily backups, Owner-only Telegram delivery. Include application assets; remote 3X-UI databases require separate backups. Keep encryption keys securely outside the VPS.

```mermaid
flowchart TD
 A[Encrypted archive] --> B[Verify archive and schema]
 B --> C[Maintenance lock and recovery marker]
 C --> D[Stage shop and admin databases]
 D --> E[Activate and verify both]
 E --> F{Consistent?}
 F -->|Yes| G[Safe startup]
 F -->|No| H[Operator recovery - startup blocked]
```

</details>

## Installation and HCM CLI

| Resource | Minimum target | Recommended target |
|---|---:|---:|
| CPU | 1 vCPU | 2 vCPU |
| RAM | 1 GB | 2 GB |
| SSD | 10 GB | 20 GB |

Ubuntu/Debian and AMD64/ARM64 are target platforms. These are provisional sizing estimates, not validated requirements. Attachments and backup retention may require additional storage.

Planned one-click installer: signed prebuilt packages, dependency and compatibility checks, systemd, Nginx/HTTPS, DNS checks, safe firewall configuration, interactive bot token, Owner credentials, Telegram ID and domain. Fresh and encrypted restore modes. No verified install command yet.

| Planned command | Purpose |
|---|---|
| `hcm` | Management menu |
| `hcm start`, `hcm stop`, `hcm restart` | Service control |
| `hcm status`, `hcm logs` | Diagnostics |
| `hcm version`, `hcm update` | Version and update |
| `hcm backup`, `hcm restore` | Recovery |
| `hcm domain` | Domain and HTTPS |
| `hcm uninstall` | Safe removal |

Uninstall defaults to keeping data, with backup or explicitly confirmed local deletion options. Never delete remote VPN clients or unrelated services. Display a farewell and verified reinstall link after success.

## Releases and security

<details>
<summary>View details</summary>

This public repository is intended for documentation, installer and signed compiled releases only. Development source is intended to remain private; its visibility is not asserted here. Stable is the default; beta and specific versions are explicit choices. Owner-approved web/CLI updates, update notifications, version history, changelog, SHA-256 checksums, signatures and guarded rollback are planned.

```mermaid
flowchart TD
 A[Private build and tests] --> B[Sign release]
 B --> C[Public package]
 C --> D[Verify signature and checksum]
 D --> E[Backup and maintenance lock]
 E --> F[Install and migrate]
 F --> G{Healthy?}
 G -->|Yes| H[Resume]
 G -->|No| I[Compatible rollback or operator recovery]
```

Customer data should stay on the operator VPS apart from configured integrations. Never publish tokens, passwords, VPN links, encryption keys or customer data. Private security reporting and third-party license notices are planned; distribution terms await Owner approval.

</details>

## Customization and documentation

Planned editable settings: shop name/logo, Burmese templates, KBZPay account/QR, plans, quotas, validity, device limits, server groups, capacity, cleanup, notifications, permissions, profile photos and themes.

Real screenshots and GIF demos of dashboard, clients, modals, profiles, Mini App, Telegram bot, update and CLI will be added after validation with synthetic data. Installation, configuration, troubleshooting, security policy and changelog documentation will accompany the release.

## Compatibility and performance

| 3X-UI version | Authentication | Validation |
|---|---|---|
| v2.8.11 | Session cookie | Mock only |
| v3.12.0 | Bearer token | Mock only |

Live integration, Linux recovery, CPU/RAM usage, startup time and API latency remain release gates. No production performance claim is made.

## Roadmap and release gates

- [x] A–E: implementation checkpoints completed; production validation outstanding.
- [x] E: Telegram implementation checkpoint completed.
- [ ] E+: allocation, cleanup, automation, sync, transfer and recovery.
- [ ] F: Admin Web and Mini App.
- [ ] G: backup/restore, signed releases, updater, installer and CLI.
- [ ] H: Linux restore, race detection, power-loss durability, resource benchmarks, live Telegram/3X-UI, fresh installation, update/rollback, domain change, uninstall/reinstall and final documentation.

No production readiness claim until mandatory tests and Owner approval.

---

<div align="center"><b>HCM TEAM</b><br>Software · Automation · Networking</div>
