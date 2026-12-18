# HCM VPN Management — Architecture

<!-- hcm-navigation:start -->
<div align="center">

[Overview](../../README.md) · [Features](../../docs/features/README.md) · **Architecture** · [Installation](../../docs/installation/README.md)

[Security](../../SECURITY.md) · [Backup](../../docs/backup/README.md) · [Compatibility](../../docs/compatibility/README.md) · [Roadmap](../../docs/development/ROADMAP.md)

</div>
<!-- hcm-navigation:end -->

---

[Back to README](../../README.md)

```mermaid
flowchart TD
 T[Telegram Bot] --> G[Go Backend]
 A[Admin Web] --> G
 M[Customer Mini App (local implementation)] --> G
 G --> S[(Shop SQLite DB)]
 G --> D[(Admin SQLite DB)]
 G --> X[3X-UI API]
 X --> P[VPN Panels]
 S --> B[Encrypted Backup]
 D --> B
```

Go backend and bot; SQLite WAL; planned embedded TypeScript/HTML/CSS frontend, Bash installer, Nginx and systemd. No production Python or Node runtime is intended.
