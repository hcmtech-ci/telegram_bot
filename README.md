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

## Installation status

Native Linux and Docker Compose installation are planned. No verified installation command is available yet. Development source remains separate from this public documentation repository.

---

<div align="center"><b>HCM TEAM</b><br>Software · Automation · Networking</div>
