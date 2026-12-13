# HCM VPN Management — Architecture

[Back to README](../../README.md)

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
