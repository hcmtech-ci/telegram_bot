# HCM VPN Management — Security and Releases

[Back to README](../../README.md)

This public repository is intended for documentation, installer and signed compiled releases only. Development source is intended to remain private; its visibility is not asserted here. Stable is the default; beta and specific versions are explicit choices. Owner-approved web/CLI updates, update notifications, version history, changelog, SHA-256 checksums, signatures and guarded rollback are planned.

```mermaid
flowchart TD
 A[Private build and tests] --> B[Sign release]
 B --> C[Public package]
 C --> D[Verify signature and checksum]
 D --> E[Backup and maintenance lock]
 E --> F[Install and migrate]
 F --> G{Healthy?}
 G -->|Yes| H[Resume]
 G -->|No| I[Compatible rollback or operator recovery]
```

Customer data should stay on the operator VPS apart from configured integrations. Never publish tokens, passwords, VPN links, encryption keys or customer data. Private security reporting and third-party license notices are planned; distribution terms await Owner approval.
