# HCM VPN Management — Development Roadmap

<!-- hcm-navigation:start -->
<div align="center">

[Overview](../../README.md) · [Features](../../docs/features/README.md) · [Architecture](../../docs/architecture/README.md) · [Installation](../../docs/installation/README.md)

[Security](../../SECURITY.md) · [Backup](../../docs/backup/README.md) · [Compatibility](../../docs/compatibility/README.md) · **Roadmap**

</div>
<!-- hcm-navigation:end -->

---

[Back to README](../../README.md)

## Current implementation

| Phase | Development progress |
|---|---|
| A | Go architecture and Python data compatibility prototype |
| B | SQLite compatibility, scrypt authentication, optional TOTP, recovery codes, permissions, session revocation, encrypted archive validation and journaled restore recovery |
| C | Integer MMK wallet ledger, KBZPay approval, idempotent checkout and renewal, durable reservations and reconciliation |
| D | Panel management, encrypted credentials, inbound/client overview, monitoring and manual issuance; mocked session-cookie and Bearer API integration |
| E | Implementation checkpoint completed: Telegram workflows and editable message catalog |

Latest local development checkpoint: E+11, schema v24. The final local acceptance report records passing Linux focused regressions (three runs), full Go suite, encrypted historical/current archive restore and migration, targeted race detection, vet, formatting and diff checks. Independent source/security audit, complete race detection, power-loss durability, production performance and live Telegram/3X-UI interoperability remain pending. Private GitHub backup is pending; no source is published here.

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
- [x] E+08: safe automatic panel synchronization, disabled by default.
- [x] E+09: read-only transfer preview and manual review; remote transfer execution disabled.
- [x] E+10: server health and emergency stop.
- [x] E+11: Operations Center, controlled retry, evidence history, recovery notifications and compensation safety.
- [ ] Private backend checkpoint after E+11, before Phase F; no development source publication in this repository.
- [ ] Modular feature management before/alongside Phase F.
- [ ] F: Admin Web and Mini App, module settings.
- [ ] G: native and Docker Compose installers, AMD64/ARM64, backup/restore, disaster recovery, signed releases, updater and CLI.
- [ ] H: independent source/security audit, Linux restore, race detection, power-loss durability, resource benchmarks, live Telegram/3X-UI, fresh installation, update/rollback, domain change, uninstall/reinstall and final documentation.
- [ ] Proposed I: CI/CD, multi-architecture build verification, dependency/secret/image scanning, signed release engineering and disaster-recovery validation.

No production readiness claim until mandatory tests and Owner approval.
