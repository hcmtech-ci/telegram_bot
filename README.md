<p align="center"><img src="assets/branding/hcm-banner.svg" alt="HCM VPN Management — Manage smarter. Connect better." width="100%"></p>

<div align="center">

# HCM VPN Management

**Manage smarter. Connect better.**

Self-hosted Telegram VPN shop and 3X-UI management platform.

![Development](https://img.shields.io/badge/DEVELOPMENT-ACTIVE-0891b2?style=for-the-badge) ![Go](https://img.shields.io/badge/GO-BACKEND-00ADD8?style=for-the-badge&logo=go&logoColor=white) ![SQLite](https://img.shields.io/badge/SQLITE-DATA-2563eb?style=for-the-badge&logo=sqlite&logoColor=white)

![Linux](https://img.shields.io/badge/LINUX-TARGET-334155?style=flat-square&logo=linux) ![Docker](https://img.shields.io/badge/DOCKER-PLANNED-2496ED?style=flat-square&logo=docker&logoColor=white) ![Architecture](https://img.shields.io/badge/AMD64%20%2B%20ARM64-TARGET-6366f1?style=flat-square)

[Website](https://hcmtech-ci.github.io/telegram_bot/) · [Features](#platform-capabilities) · [Visual workflows](#visual-workflows) · [Installation](#installation-status) · [မြန်မာဘာသာ](README.mm.md) · [Releases](https://github.com/hcmtech-ci/telegram_bot/releases)

</div>

<!-- hcm-navigation:start -->
<div align="center">

**Overview** · [Features](docs/features/README.md) · [Architecture](docs/architecture/README.md) · [Installation](docs/installation/README.md)

[Security](SECURITY.md) · [Backup](docs/backup/README.md) · [Compatibility](docs/compatibility/README.md) · [Roadmap](docs/development/ROADMAP.md)

</div>
<!-- hcm-navigation:end -->

---

<!-- project-status:start -->
### Current project status

Completed checkpoints: A, B, C, D, E, E+

Current step: F09 — Global UI Consistency & Final Polish

Latest local checkpoint: `F08` · schema v27

Production validation: pending · 2026-12-18

<!-- project-status:end -->

> Development preview — no production release or verified installation command yet. Implementation is under active development; independent validation is pending.

## 01 · Development dashboard

| E+ checkpoints | Phase F checkpoints | Current step | Data schema | Production |
| :---: | :---: | :---: | :---: | :---: |
| **11 / 11** | **8 / 10** | **F09 in progress** | **v27** | **Pending** |

![Phase F checkpoints completed](https://img.shields.io/badge/PHASE%20F-8%2F10%20%E2%80%A2%2080%25-0e7490?style=for-the-badge)

`████████████████░░░░ 80%` — Phase F checkpoint count only, not total development effort.

The Owner-reported F08 local acceptance records a passing full Go suite, vet, formatting, JavaScript and Git checks, responsive Light/Dark browser checks, customer isolation, financial safeguards and renewal consent/revocation. F01–F08 are checkpointed locally; F09 UI refinement is underway, not accepted. F10 PWA and branding remain planned. Independent security/accessibility review, Linux durability, complete race detection, resource/performance tests, live integrations, legal/compliance and disaster recovery remain release gates.

## 02 · Overview

HCM VPN Management is a self-hosted VPN shop platform combining Telegram customer workflows, wallet-based checkout, per-key automatic renewal and centralized 3X-UI panel management.

Go backend · SQLite · Admin Web · Telegram Bot · Customer Mini App

## Platform capabilities

| 🌐 VPN management | 💳 Financial system | 💬 Telegram |
|---|---|---|
| Multiple 3X-UI panels | Integer MMK wallet | Customer bot |
| Server groups and capacity | KBZPay approval | Admin workflows |
| Group-aware allocation | Per-key auto renewal | Mini App (local implementation) |

| 🛡️ Security | 📦 Deployment (planned) | ⚡ Performance (planned) |
|---|---|---|
| Role-based access and optional 2FA | Native Linux and Docker Compose | Optional module controls |
| Encrypted backups and recovery | AMD64 and ARM64 targets | Lightweight / Standard / Advanced |
| Audit and transaction safety | Guarded updates and rollback | Custom profile and resource limits |

Automatic key deletion and recurring automatic purchase of new keys are excluded from scope. Remote transfer execution is disabled; read-only preview and manual review are available in the local backend.

E+08–E+11 add safe panel synchronization, health monitoring, Emergency Stop, and an Operations Center with controlled retry, review history and recovery notifications. Ambiguous remote outcomes remain protected from duplicate provisioning.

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
 M[Mini App (local implementation)] --> G
 G --> S[(SQLite)]
 G --> X[3X-UI Panels]
 S --> B[Encrypted Backup]
 classDef core fill:#0e7490,stroke:#67e8f9,color:#ffffff,stroke-width:2px
 classDef input fill:#1e3a8a,stroke:#93c5fd,color:#ffffff
 classDef decision fill:#4c1d95,stroke:#c4b5fd,color:#ffffff
 classDef good fill:#166534,stroke:#86efac,color:#ffffff
 classDef warn fill:#78350f,stroke:#fcd34d,color:#ffffff
 classDef bad fill:#7f1d1d,stroke:#fca5a5,color:#ffffff
 class T input
 class A decision
 class M input
 class G core
 class S good
 class X warn
 class B good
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
 classDef core fill:#0e7490,stroke:#67e8f9,color:#ffffff,stroke-width:2px
 classDef input fill:#1e3a8a,stroke:#93c5fd,color:#ffffff
 classDef decision fill:#4c1d95,stroke:#c4b5fd,color:#ffffff
 classDef good fill:#166534,stroke:#86efac,color:#ffffff
 classDef warn fill:#78350f,stroke:#fcd34d,color:#ffffff
 classDef bad fill:#7f1d1d,stroke:#fca5a5,color:#ffffff
 class A,B input
 class C decision
 class E,F core
 class G good
 class D,H bad
 class I warn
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
 classDef core fill:#0e7490,stroke:#67e8f9,color:#ffffff,stroke-width:2px
 classDef input fill:#1e3a8a,stroke:#93c5fd,color:#ffffff
 classDef decision fill:#4c1d95,stroke:#c4b5fd,color:#ffffff
 classDef good fill:#166534,stroke:#86efac,color:#ffffff
 classDef warn fill:#78350f,stroke:#fcd34d,color:#ffffff
 classDef bad fill:#7f1d1d,stroke:#fca5a5,color:#ffffff
 class A,B input
 class C,F decision
 class D,H good
 class E core
 class G bad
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
 classDef core fill:#0e7490,stroke:#67e8f9,color:#ffffff,stroke-width:2px
 classDef input fill:#1e3a8a,stroke:#93c5fd,color:#ffffff
 classDef decision fill:#4c1d95,stroke:#c4b5fd,color:#ffffff
 classDef good fill:#166534,stroke:#86efac,color:#ffffff
 classDef warn fill:#78350f,stroke:#fcd34d,color:#ffffff
 classDef bad fill:#7f1d1d,stroke:#fca5a5,color:#ffffff
 class A input
 class B,E decision
 class D,G core
 class H good
 class C,F,I warn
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
 classDef core fill:#0e7490,stroke:#67e8f9,color:#ffffff,stroke-width:2px
 classDef input fill:#1e3a8a,stroke:#93c5fd,color:#ffffff
 classDef decision fill:#4c1d95,stroke:#c4b5fd,color:#ffffff
 classDef good fill:#166534,stroke:#86efac,color:#ffffff
 classDef warn fill:#78350f,stroke:#fcd34d,color:#ffffff
 classDef bad fill:#7f1d1d,stroke:#fca5a5,color:#ffffff
 class A input
 class B core
 class C decision
 class D bad
 class E,F,G good
```

</details>

<details>
<summary><b>Panel synchronization — E+08</b></summary>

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
 classDef core fill:#0e7490,stroke:#67e8f9,color:#ffffff,stroke-width:2px
 classDef input fill:#1e3a8a,stroke:#93c5fd,color:#ffffff
 classDef decision fill:#4c1d95,stroke:#c4b5fd,color:#ffffff
 classDef good fill:#166534,stroke:#86efac,color:#ffffff
 classDef warn fill:#78350f,stroke:#fcd34d,color:#ffffff
 classDef bad fill:#7f1d1d,stroke:#fca5a5,color:#ffffff
 class A input
 class B,D,E core
 class C,F decision
 class G,I warn
 class H good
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
 classDef core fill:#0e7490,stroke:#67e8f9,color:#ffffff,stroke-width:2px
 classDef input fill:#1e3a8a,stroke:#93c5fd,color:#ffffff
 classDef decision fill:#4c1d95,stroke:#c4b5fd,color:#ffffff
 classDef good fill:#166534,stroke:#86efac,color:#ffffff
 classDef warn fill:#78350f,stroke:#fcd34d,color:#ffffff
 classDef bad fill:#7f1d1d,stroke:#fca5a5,color:#ffffff
 class A,B input
 class C core
 class D decision
 class E,G,H good
 class F warn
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
 classDef core fill:#0e7490,stroke:#67e8f9,color:#ffffff,stroke-width:2px
 classDef input fill:#1e3a8a,stroke:#93c5fd,color:#ffffff
 classDef decision fill:#4c1d95,stroke:#c4b5fd,color:#ffffff
 classDef good fill:#166534,stroke:#86efac,color:#ffffff
 classDef warn fill:#78350f,stroke:#fcd34d,color:#ffffff
 classDef bad fill:#7f1d1d,stroke:#fca5a5,color:#ffffff
 class A input
 class B decision
 class C,D input
 class E core
 class F,H good
 class G warn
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
 classDef core fill:#0e7490,stroke:#67e8f9,color:#ffffff,stroke-width:2px
 classDef input fill:#1e3a8a,stroke:#93c5fd,color:#ffffff
 classDef decision fill:#4c1d95,stroke:#c4b5fd,color:#ffffff
 classDef good fill:#166534,stroke:#86efac,color:#ffffff
 classDef warn fill:#78350f,stroke:#fcd34d,color:#ffffff
 classDef bad fill:#7f1d1d,stroke:#fca5a5,color:#ffffff
 class A,B core
 class C,D,E input
 class F decision
 class G good
 class H bad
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
 classDef core fill:#0e7490,stroke:#67e8f9,color:#ffffff,stroke-width:2px
 classDef input fill:#1e3a8a,stroke:#93c5fd,color:#ffffff
 classDef decision fill:#4c1d95,stroke:#c4b5fd,color:#ffffff
 classDef good fill:#166534,stroke:#86efac,color:#ffffff
 classDef warn fill:#78350f,stroke:#fcd34d,color:#ffffff
 classDef bad fill:#7f1d1d,stroke:#fca5a5,color:#ffffff
 class A,B,C core
 class D,E,F input
 class G decision
 class H good
 class I warn
```

</details>

<details>
<summary><b>Development roadmap</b></summary>

```mermaid
flowchart TD
 A[A-E and E+01-E+07 complete] --> B[E+08 Sync - complete]
 B --> C[E+09 Transfer preview]
 C --> D[E+10 Health]
 D --> E[E+11 Recovery]
 E --> F[Private backend checkpoint]
 F --> G[Modules and Phase F UI]
 G --> H[Phase G Docker and native installer]
 H --> I[Phase H validation]
 I --> J[Proposed Phase I release engineering]
 classDef done fill:#166534,color:#fff,stroke:#4ade80
 classDef current fill:#854d0e,color:#fff,stroke:#facc15
 class A,B,C,D,E done
 class F current
```

</details>

## Advanced visual reference

Conceptual diagrams only; database names and states below illustrate relationships rather than exact schema or API contracts.

<details>
<summary><b>Customer checkout sequence</b></summary>

```mermaid
sequenceDiagram
 participant C as Customer
 participant T as Telegram or Mini App
 participant H as HCM
 participant D as Wallet and reservations
 participant P as 3X-UI
 C->>T: Confirm plan and price
 T->>H: Submit purchase
 H->>D: Validate and reserve
 H->>P: Provision client
 alt Verified success
 P-->>H: Verified client
 H->>D: Settle order
 H-->>T: Deliver key
 else Uncertain result
 H->>D: Preserve reservation for review
 else Confirmed failure
 H->>D: Release and refund
 end
```

</details>


<details>
<summary><b>Order and renewal lifecycle</b></summary>

```mermaid
stateDiagram-v2
 [*] --> Requested
 Requested --> Validated
 Requested --> Declined
 Validated --> Reserved
 Reserved --> Executing
 Executing --> Completed: verified success
 Executing --> Recovery: ambiguous outcome
 Executing --> Refunded: confirmed failure
 Recovery --> Completed: verified success
 Recovery --> Refunded: confirmed safe failure
 Declined --> [*]
 Completed --> [*]
 Refunded --> [*]
```

</details>


<details>
<summary><b>Conceptual data relationships</b></summary>

```mermaid
erDiagram
 CUSTOMER ||--o{ ORDER : places
 CUSTOMER ||--o{ WALLET_ENTRY : owns
 CUSTOMER ||--o{ VPN_KEY : owns
 SERVER_GROUP ||--o{ PANEL : contains
 PANEL ||--o{ INBOUND : contains
 INBOUND ||--o{ VPN_KEY : hosts
 PLAN ||--o{ GROUP_OFFER : defines
 SERVER_GROUP ||--o{ GROUP_OFFER : offers
 VPN_KEY ||--o{ RENEWAL : receives
```

</details>


<details>
<summary><b>Feature map</b></summary>

```mermaid
flowchart LR
 H[HCM] --> V[VPN management]
 H --> F[Wallet and orders]
 H --> T[Telegram and Mini App]
 H --> S[Security and recovery]
 H --> D[Deployment - planned]
 V --> G[Groups and capacity]
 F --> R[Opt-in renewal]
 S --> B[Encrypted backup]
 D --> N[Native or Docker]
 classDef core fill:#0e7490,stroke:#67e8f9,color:#fff
 class H core
```

</details>


<details>
<summary><b>Milestone timeline</b></summary>

```mermaid
flowchart LR
 A[A-E complete] --> B[E+01-E+07 complete] --> C[E+08 complete]
 C --> D[E+09-E+11 complete]
 D --> E[F01-F08 local checkpoints]
 E --> F[F09 UI polish / F10 planned]
 F --> G[Installer and Docker]
 G --> H[Release validation]
 classDef done fill:#166534,color:#fff,stroke:#86efac
 classDef current fill:#78350f,color:#fff,stroke:#fcd34d
 class A,B,C,D,E done
 class F current
```

</details>

## Installation status

| Native Linux | Docker Compose |
|---|---|
| Planned systemd service and Bash installer | Planned container image and persistent volumes |
| Ubuntu / Debian targets | Compatible Docker hosts to be verified |
| AMD64 / ARM64 targets | AMD64 / ARM64 images targeted |
| [Native installation guide](docs/installation/README.md) | [Docker installation guide](docs/installation/README.md) |

> Both modes are planned for Phase G. No verified installation command or production release is available yet.

## Product gallery

Real Admin Web, Mini App, Telegram and CLI screenshots and demos will be added after their interfaces are validated using synthetic data. No mockup is presented as a working product.

## Release readiness

[Development roadmap](docs/development/ROADMAP.md) · [Compatibility](docs/compatibility/README.md) · [Security](docs/security/README.md)

Development source remains separate from this public documentation repository. F08 is the latest Owner-accepted local checkpoint; F09 is in progress. No production release has been authorized. Remote transfer execution remains disabled; only read-only preview and manual review are implemented.

---

<div align="center"><b>HCM TEAM</b><br>Software · Automation · Networking</div>
