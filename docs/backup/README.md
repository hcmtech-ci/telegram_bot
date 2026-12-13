# HCM VPN Management — Backup and Restore

<!-- hcm-navigation:start -->
<div align="center">

[Overview](../../README.md) · [Features](../../docs/features/README.md) · [Architecture](../../docs/architecture/README.md) · [Installation](../../docs/installation/README.md)

[Security](../../SECURITY.md) · **Backup** · [Compatibility](../../docs/compatibility/README.md) · [Roadmap](../../docs/development/ROADMAP.md)

</div>
<!-- hcm-navigation:end -->

---

[Back to README](../../README.md)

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
