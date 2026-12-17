# HCM VPN Management — Compatibility and Performance

<!-- hcm-navigation:start -->
<div align="center">

[Overview](../../README.md) · [Features](../../docs/features/README.md) · [Architecture](../../docs/architecture/README.md) · [Installation](../../docs/installation/README.md)

[Security](../../SECURITY.md) · [Backup](../../docs/backup/README.md) · **Compatibility** · [Roadmap](../../docs/development/ROADMAP.md)

</div>
<!-- hcm-navigation:end -->

---

[Back to README](../../README.md)

| 3X-UI version | Authentication | Validation |
|---|---|---|
| v2.8.11 | Session cookie | Mock only |
| v3.12.0 | Bearer token | Mock only |

Development Linux restore tests have passed through E+11. Complete race detection, power-loss testing, live integration, final deployment recovery, CPU/RAM usage, startup time and API latency remain release gates. No production performance claim is made.

## Deployment compatibility targets

| Platform | Native | Docker | Validation |
|---|---|---|---|
| Ubuntu / Debian Linux | Target | Target | Pending deployment tests |
| Other Linux distributions | Not established | Target where Docker is supported | Pending |
| Windows / macOS | Not established | Linux containers via compatible Docker environment | Pending |
| AMD64 | Target | Target | Development Linux tests passed; installer pending |
| ARM64 | Target | Target | Pending |
| IPv4 / IPv6 | Target | Target | Pending |

Docker compatibility depends on the host, CPU architecture, filesystem and networking. The 1 GB RAM target is not a verified minimum.
