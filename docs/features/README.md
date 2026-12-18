# HCM VPN Management — Features

<!-- hcm-navigation:start -->
<div align="center">

[Overview](../../README.md) · **Features** · [Architecture](../../docs/architecture/README.md) · [Installation](../../docs/installation/README.md)

[Security](../../SECURITY.md) · [Backup](../../docs/backup/README.md) · [Compatibility](../../docs/compatibility/README.md) · [Roadmap](../../docs/development/ROADMAP.md)

</div>
<!-- hcm-navigation:end -->

---

[Back to README](../../README.md)

## Local backend capabilities and planned release features

E+01–E+11 and F01–F08 local checkpoints are complete according to the Owner's acceptance reports. F09 final UI consistency is in progress; F10 PWA/branding, deployment and production validation remain pending.

- Trading-style dashboard, live graphs, modal forms, drawers, responsive Mini App, profile photos and light/dark/system themes.
- Customer profiles, global search, bulk actions, tags, CSV export, revenue reporting and notification center.
- Singapore and United States server groups, configurable priorities, fill-first overflow, drain mode, capacity warnings and inbound allocation control.
- Default 85 clients per panel and 8 per inbound; count actual clients, retained expired keys and pending reservations. No silent cross-country fallback. External panel changes require reconciliation and coordinated writers for strict limits.
- Group-specific plans and pricing, customer-initiated wallet checkout with automatic provisioning, opt-in per-key auto renewal, discount codes, VIP pricing, duplicate-proof warnings and scheduled broadcasts. Recurring automatic purchases of new keys are excluded.
- Server synchronization (disabled by default), read-only transfer preview/manual review, health monitoring, emergency stop and Operations Center with controlled recovery. Remote transfer execution remains disabled.
- Expired-key detection, configurable retention tracking (10 days by default), expiry reminders and manual review with audit history. Automatic key deletion is excluded; missing or ambiguous remote evidence must not release capacity.

```mermaid
flowchart TD
 A[Choose group and plan] --> B[Validate wallet and reserve capacity]
 B --> C[Select eligible panel and inbound]
 C --> D[Create and verify client]
 D --> E{Outcome}
 E -->|Success| F[Settle and deliver key]
 E -->|Unknown| G[Hold and reconcile]
 E -->|Confirmed failure| H[Release and refund]
```

## Customization and documentation

Planned editable settings: shop name/logo, Burmese templates, KBZPay account/QR, plans, quotas, validity, device limits, server groups, capacity, expired-key review, notifications, permissions, profile photos and themes.

Planned modular feature controls: Owner-managed ON/OFF settings for optional background services, with Lightweight, Standard, Advanced and Custom profiles. Disabled modules should stop unnecessary workers and polling while preserving history and safe operation recovery. Authentication, financial integrity and mandatory safety checks remain enabled. Resource savings and the 1 GB RAM target require benchmarks.

Real screenshots and GIF demos of dashboard, clients, modals, profiles, Mini App, Telegram bot, update and CLI will be added after validation with synthetic data. Installation, configuration, troubleshooting, security policy and changelog documentation will accompany the release.
