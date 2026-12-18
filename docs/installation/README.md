# HCM VPN Management — Installation and CLI

<!-- hcm-navigation:start -->
<div align="center">

[Overview](../../README.md) · [Features](../../docs/features/README.md) · [Architecture](../../docs/architecture/README.md) · **Installation**

[Security](../../SECURITY.md) · [Backup](../../docs/backup/README.md) · [Compatibility](../../docs/compatibility/README.md) · [Roadmap](../../docs/development/ROADMAP.md)

</div>
<!-- hcm-navigation:end -->

---

[Back to README](../../README.md)

> Development preview. No verified installation command or production release yet.

| Resource | Minimum target | Recommended target |
|---|---:|---:|
| CPU | 1 vCPU | 2 vCPU |
| RAM | 1 GB | 4 GB |
| SSD | 10 GB | 100 GB |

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
