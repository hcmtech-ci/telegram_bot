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

## Overview

HCM VPN Management is a self-hosted VPN shop platform combining Telegram customer workflows, wallet-based checkout, per-key automatic renewal and centralized 3X-UI panel management.

Go backend · SQLite · Admin Web · Telegram Bot · Customer Mini App

## Documentation

| Topic | Description |
|---|---|
| [Features](docs/features/README.md) | VPN management, customer workflows, customization and optional modules |
| [Architecture](docs/architecture/README.md) | Backend, databases and panel integration |
| [Installation & CLI](docs/installation/README.md) | Planned native and Docker installation, AMD64/ARM64 and management commands |
| [Backup & Restore](docs/backup/README.md) | Encrypted archives, retention and recovery |
| [Security & Releases](docs/security/README.md) | Security, signed updates and rollback |
| [Compatibility & Performance](docs/compatibility/README.md) | Supported-version validation and performance targets |
| [Development Roadmap](docs/development/ROADMAP.md) | Completed checkpoints, planned phases and release gates |
| [FAQ](docs/support/FAQ.md) | Common questions |
| [Privacy](docs/security/PRIVACY.md) | Data handling and privacy |
| [Changelog](docs/development/CHANGELOG.md) | Public release history |

<details>
<summary>System architecture</summary>

```mermaid
flowchart TD
 T[Telegram Bot] --> G[Go Backend]
 A[Admin Web] --> G
 M[Mini App - planned] --> G
 G --> S[(SQLite)]
 G --> X[3X-UI Panels]
 S --> B[Encrypted Backup]
```

</details>

## Visual workflows

Expand each diagram to explore the system. Diagrams describe development workflows and planned deployment designs; they are not production validation or screenshots.

<details>
<summary><b>Customer purchase — E+06</b></summary>

```mermaid
flowchart TD
 A[Choose server group] --> B[Select plan and confirm price]
 B --> C{Wallet and capacity valid?}
 C -->|No| D[Show reason - no charge]
 C -->|Yes| E[Reserve funds and capacity]
 E --> F[Provision and verify]
 F -->|Confirmed success| G[Settle and deliver key]
 F -->|Confirmed failure| H[Release and refund]
 F -->|Uncertain| I[Hold for reconciliation]
```

</details>


<details>
<summary><b>Server allocation — E+03 / E+04</b></summary>

```mermaid
flowchart TD
 A[Selected server group] --> B[Check priority panel]
 B --> C{Eligible inbound and capacity?}
 C -->|Yes| D[Reserve slot]
 C -->|No| E[Next panel in same group]
 E --> F{Eligible slot?}
 F -->|Yes| D
 F -->|No| G[Capacity unavailable]
 D --> H[Provision through 3X-UI]
```

</details>


<details>
<summary><b>Automatic renewal — E+07</b></summary>

```mermaid
flowchart TD
 A[Existing key] --> B{Customer opted in?}
 B -->|No| C[No automatic charge]
 B -->|Yes| D[Verify expiry or quota trigger]
 D --> E{Consent, price and balance valid?}
 E -->|No| F[Pause or notify]
 E -->|Yes| G[Renew existing key]
 G -->|Confirmed success| H[Record settlement and notify]
 G -->|Uncertain| I[Hold and reconcile]
```

</details>


<details>
<summary><b>Payment and wallet</b></summary>

```mermaid
flowchart TD
 A[Customer submits KBZPay proof] --> B[Authorized admin review]
 B --> C{Approved?}
 C -->|No| D[Decline with history]
 C -->|Yes| E[Idempotent wallet credit]
 E --> F[(MMK wallet ledger)]
 F --> G[Customer confirmed checkout or renewal]
```

</details>


<details>
<summary><b>Panel synchronization — E+08 in progress</b></summary>

```mermaid
flowchart TD
 A[Scheduled or manual sync] --> B[Read remote panel snapshot]
 B --> C{Evidence complete and fresh?}
 C -->|Yes| D[Update observed state]
 D --> E[Compare identity and capacity]
 E --> F{Conflict detected?}
 F -->|Yes| G[Record review item]
 F -->|No| H[Publish fresh observation]
 C -->|No| I[Mark stale and retry safely]
```

</details>


<details>
<summary><b>Module controls — planned</b></summary>

```mermaid
flowchart TD
 A[Owner chooses profile] --> B[Lightweight / Standard / Advanced / Custom]
 B --> C[Optional feature settings]
 C --> D{Module enabled?}
 D -->|Yes| E[Start bounded workers]
 D -->|No| F[Stop optional jobs safely]
 A --> G[Mandatory security and financial safety]
 G --> H[Always enabled]
```

</details>


<details>
<summary><b>Native and Docker deployment — planned</b></summary>

```mermaid
flowchart TD
 A[Verified release package] --> B{Installation mode}
 B -->|Native| C[Linux service - systemd]
 B -->|Docker| D[Docker Compose container]
 C --> E[HCM Go service]
 D --> E
 E --> F[(Persistent local data)]
 E --> G[HTTPS and health checks]
 F --> H[Encrypted backup]
```

</details>


<details>
<summary><b>Backup and recovery</b></summary>

```mermaid
flowchart TD
 A[(Shop and admin databases)] --> B[Consistent encrypted archive]
 B --> C[Owner-only backup delivery - target]
 C --> D[Verify archive and schema]
 D --> E[Maintenance lock and staged restore]
 E --> F{Both databases consistent?}
 F -->|Yes| G[Safe startup]
 F -->|No| H[Block startup and recover]
```

</details>


<details>
<summary><b>Security and release — planned</b></summary>

```mermaid
flowchart TD
 A[Private source] --> B[Build and test]
 B --> C[Sign package and checksum]
 C --> D[Public verified package]
 D --> E[Verify before install]
 E --> F[Backup and migrate]
 F --> G{Health checks pass?}
 G -->|Yes| H[Resume service]
 G -->|No| I[Guarded rollback or recovery]
```

</details>


<details>
<summary><b>Development roadmap</b></summary>

```mermaid
flowchart TD
 A[A-E and E+01-E+07 complete] --> B[E+08 Sync - in progress]
 B --> C[E+09 Transfer]
 C --> D[E+10 Health]
 D --> E[E+11 Recovery]
 E --> F[Private backend checkpoint]
 F --> G[Modules and Phase F UI]
 G --> H[Phase G Docker and native installer]
 H --> I[Phase H validation]
 I --> J[Proposed Phase I release engineering]
 classDef done fill:#166534,color:#fff,stroke:#4ade80
 classDef current fill:#854d0e,color:#fff,stroke:#facc15
 class A done
 class B current
```

</details>

## Installation status

Native Linux and Docker Compose installation are planned. No verified installation command is available yet. Development source remains separate from this public documentation repository.

---

<div align="center"><b>HCM TEAM</b><br>Software · Automation · Networking</div>
