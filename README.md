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

Completed checkpoints: A–E, E+01–E+07

Current step: E+08 — Safe Automatic Panel Synchronization (in progress)

Latest completed checkpoint: E+07 — Automatic Renewal & Customer Financial Protection (local; schema v20)

Production validation: pending · 2026-12-13

<!-- project-status:end -->

> Development preview — 2026-12-13. No production release or verified installation command yet. Implementation is under active development; independent validation is pending.

## Current implementation

| Phase | Development progress |
|---|---|
| A | Go architecture and Python data compatibility prototype |
| B | SQLite compatibility, scrypt authentication, optional TOTP, recovery codes, permissions, session revocation, encrypted archive validation and journaled restore recovery |
| C | Integer MMK wallet ledger, KBZPay approval, idempotent checkout and renewal, durable reservations and reconciliation |
| D | Panel management, encrypted credentials, inbound/client overview, monitoring and manual issuance; mocked session-cookie and Bearer API integration |
| E | Implementation checkpoint completed: Telegram workflows and editable message catalog |

Latest local development checkpoint: E+07. Reported Linux verification includes focused regressions (three runs), full Go suite, encrypted historical/current archive restore and recovery, vet, formatting and diff checks. Independent source/security audit, race detection, power-loss durability, performance and live Telegram/3X-UI interoperability remain pending. Development source has not been published here.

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
- Group-specific plans and pricing, customer-initiated wallet checkout with automatic provisioning, opt-in per-key auto renewal, discount codes, VIP pricing, duplicate-proof warnings and scheduled broadcasts. Recurring automatic purchases of new keys are excluded.
- Server synchronization, safe transfers, health monitoring, emergency stop and failed-operation recovery.
- Expired-key detection, configurable retention tracking (10 days by default), expiry reminders and manual review with audit history. Automatic key deletion is excluded; missing or ambiguous remote evidence must not release capacity.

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

Native Linux installation (Ubuntu/Debian target) and Docker Compose installation are planned, with AMD64/ARM64 support, persistent storage, health checks, restart policies, resource limits, IPv4/IPv6 compatibility and guarded backup/update/rollback for both modes. Docker host and architecture compatibility must be tested. These are provisional sizing estimates, not validated requirements. Attachments and backup retention may require additional storage.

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

Planned editable settings: shop name/logo, Burmese templates, KBZPay account/QR, plans, quotas, validity, device limits, server groups, capacity, expired-key review, notifications, permissions, profile photos and themes.

Planned modular feature controls: Owner-managed ON/OFF settings for optional background services, with Lightweight, Standard, Advanced and Custom profiles. Disabled modules should stop unnecessary workers and polling while preserving history and safe operation recovery. Authentication, financial integrity and mandatory safety checks remain enabled. Resource savings and the 1 GB RAM target require benchmarks.

Real screenshots and GIF demos of dashboard, clients, modals, profiles, Mini App, Telegram bot, update and CLI will be added after validation with synthetic data. Installation, configuration, troubleshooting, security policy and changelog documentation will accompany the release.

## Compatibility and performance

| 3X-UI version | Authentication | Validation |
|---|---|---|
| v2.8.11 | Session cookie | Mock only |
| v3.12.0 | Bearer token | Mock only |

Development Linux restore tests have passed through E+07. Live integration, final deployment recovery, CPU/RAM usage, startup time and API latency remain release gates. No production performance claim is made.

## Roadmap and release gates

- [x] A–E: implementation checkpoints completed; production validation outstanding.
- [x] E: Telegram implementation checkpoint completed.
- [x] E+01: configurable server groups.
- [x] E+02: panel/inbound capacity and durable reservations.
- [x] E+03: group-aware automatic allocation and safe checkout.
- [x] E+04: allocation controls, drain/maintenance and capacity alerts.
- [x] E+05: expired-key detection, reminders and manual review; automatic deletion excluded.
- [x] E+06: group-specific plans/pricing, immutable financial snapshots and Linux restore verification.
- [x] E+07: opt-in per-key automatic renewal and financial protection; recurring automatic purchases excluded.
- [ ] E+08: safe automatic panel synchronization (in progress).
- [ ] E+09: server transfer.
- [ ] E+10: server health and emergency stop.
- [ ] E+11: failed operations and recovery.
- [ ] Private backend checkpoint after E+11, before Phase F; no development source publication in this repository.
- [ ] Modular feature management before/alongside Phase F.
- [ ] F: Admin Web and Mini App, module settings.
- [ ] G: native and Docker Compose installers, AMD64/ARM64, backup/restore, disaster recovery, signed releases, updater and CLI.
- [ ] H: independent source/security audit, Linux restore, race detection, power-loss durability, resource benchmarks, live Telegram/3X-UI, fresh installation, update/rollback, domain change, uninstall/reinstall and final documentation.
- [ ] Proposed I: CI/CD, multi-architecture build verification, dependency/secret/image scanning, signed release engineering and disaster-recovery validation.

No production readiness claim until mandatory tests and Owner approval.

---

<div align="center"><b>HCM TEAM</b><br>Software · Automation · Networking</div>
