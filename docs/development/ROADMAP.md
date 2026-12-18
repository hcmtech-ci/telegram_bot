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

Latest Owner-reported local checkpoint: F08, schema v27. F01–F08 have been accepted locally (8 of 10 Phase F checkpoints). F09 global UI refinement is in progress; F10 PWA and branding are planned. The F08 report records a passing full Go suite, vet, formatting, JS/Git checks, responsive browser checks across three appearance presets, authentication/isolation and renewal/financial safeguards. Independent security/accessibility review, complete race detection, Linux durability, resource/performance benchmarks, live Telegram/3X-UI interoperability, legal/compliance and disaster recovery remain pending. No private source is published here.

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
- [x] F01–F08: local Admin Web and Customer Mini App checkpoints (schema v27).
  - F05: compact customer-first financial record cards.
  - F06: persistent admin notification read state, reservation lifecycle history, operational audit/evidence.
  - F07: account/profile/security/settings, protected bot credential configuration, encrypted restore compatibility.
  - F08: customer Mini App, three appearance presets, integrated wallet, key cards, renewal consent controls.
- [ ] F09: global UI consistency, compact desktop/mobile layouts and accessibility refinement (in progress; Owner acceptance pending).
- [ ] F10: PWA, logo and branding.
- [ ] Modular feature management: verify scope and available integrations before claiming completion.
- [ ] G: native and Docker Compose installers, AMD64/ARM64, backup/restore, disaster recovery, signed releases, updater and CLI.
- [ ] H: independent source/security and accessibility audits, Linux restore, race detection, power-loss durability, resource benchmarks (1 vCPU/1 GB minimum target and 2 vCPU/4 GB recommended target, not validated), live Telegram/3X-UI, fresh installation, update/rollback, domain change, uninstall/reinstall, legal/compliance and final documentation.
- [ ] Proposed I: CI/CD, multi-architecture build verification, dependency/secret/image scanning, signed release engineering and disaster-recovery validation.

No production readiness claim until mandatory tests and Owner approval.
