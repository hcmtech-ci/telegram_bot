<p align="center"><img src="https://raw.githubusercontent.com/hcmtech-ci/telegram_bot/main/logo.png" alt="HCM Team Development" width="240"></p>

<div align="center">

# HCM VPN Management

**Manage smarter. Connect better.**

ကိုယ်ပိုင် VPS အတွက် Telegram VPN Shop နှင့် 3X-UI စီမံခန့်ခွဲမှုစနစ်။

![Status](https://img.shields.io/badge/status-development-orange?style=flat-square) ![Go](https://img.shields.io/badge/backend-Go-00ADD8?style=flat-square) ![SQLite](https://img.shields.io/badge/database-SQLite-003B57?style=flat-square) ![Linux](https://img.shields.io/badge/target-Linux-475569?style=flat-square)

[Website](https://hcmtech-ci.github.io/telegram_bot/) · [English](README.md) · [Releases](https://github.com/hcmtech-ci/telegram_bot/releases) · [Support](https://github.com/hcmtech-ci/telegram_bot/issues)

</div>

<!-- project-status:start -->
### လက်ရှိ Project အခြေအနေ

ပြီးစီးသော Checkpoints: A, B, C, D, E

လက်ရှိအဆင့်: E+01 — Server Groups

Checkpoint: `e18c54016d4caaa8a55f16cc6722b5945fd7754a` (local)

Production validation: pending · 2026-12-11

<!-- project-status:end -->

> 2026-12-11 Development Draft ဖြစ်သည်။ လက်ရှိ Development အခြေအနေကို ဖော်ပြထားပြီး သီးခြား Security Audit မလုပ်ရသေးပါ။ Production Release မထုတ်ရသေးပါ။

## လက်ရှိတိုးတက်မှု

| Phase | Development တိုးတက်မှု |
|---|---|
| A | Go Architecture နှင့် Python Data Compatibility |
| B | SQLite၊ Password Authentication၊ Optional 2FA၊ Recovery Codes၊ Permissions၊ Session Revocation၊ Encrypted Restore Recovery |
| C | MMK Wallet Ledger၊ KBZPay Approval၊ Checkout၊ Renewal၊ Duplicate Protection နှင့် Transaction Recovery |
| D | Panel Management၊ Encrypted Credentials၊ Inbound/Client Overview၊ Monitoring၊ Manual Key Issuance နှင့် Mock API Tests |
| E | Telegram Bot နှင့် Message Catalog Implementation Checkpoint ပြီးစီး |

Phase E Local Checkpoint: `e18c54016d4caaa8a55f16cc6722b5945fd7754a`။ Focused Go Tests၊ vet၊ format နှင့် diff checks အောင်မြင်သည်။ Windows Restore Tests ကြောင့် Full Go Tests မအောင်မြင်သေးပါ။ Python Tests မလုပ်ရသေးပါ။ Production Validation ကျန်ရှိသည်။

## နည်းပညာနှင့် Architecture

Go Backend/Bot၊ SQLite WAL၊ 3X-UI API အသုံးပြုသည်။ TypeScript/HTML/CSS Frontend၊ Bash Installer၊ Nginx နှင့် systemd တို့ကို နောက်ဆုံး Release အတွက် ရည်ရွယ်ထားသည်။

```mermaid
flowchart TD
 T[Telegram Bot] --> G[Go Backend]
 A[Admin Web] --> G
 M[Mini App - planned] --> G
 G --> S[(Shop DB)]
 G --> D[(Admin DB)]
 G --> X[3X-UI API]
 S --> B[Encrypted Backup]
 D --> B
```

## နောက်ထပ်ထည့်မည့် Features

<details>
<summary>အသေးစိတ်ကြည့်ရန်</summary>

- Trading Style Graphs၊ Modal Popup၊ Side Drawer၊ Profile Photo၊ Light/Dark/System Theme နှင့် Mini App။
- Singapore/United States Server Groups၊ Fill First၊ Panel 85 Clients၊ Inbound 8 Clients Default၊ Drain Mode နှင့် Capacity Warning။ Pending Reservation နှင့် Expired Retained Keys များပါ ထည့်တွက်မည်။ အခြားနိုင်ငံသို့ အလိုအလျောက် မပြောင်းရ။
- Auto Purchase၊ Opt-in Auto Renewal၊ Group Pricing၊ Discount၊ VIP၊ Global Search၊ Bulk Actions၊ CSV Export၊ Notes/Tags၊ Revenue Report။
- Auto Sync၊ Server Transfer၊ Health Monitoring၊ Emergency Stop၊ Failed Operations Recovery နှင့် Notification Center။
- Shop-managed Date-expired Key ကို Default 10 ရက် ထိန်းထားပြီး အတည်ပြုဖျက်သိမ်းမှ Capacity ပြန်လွတ်မည်။ Wallet/History မဖျက်ရ။ Renewal မပြီးသေးသော Key မဖျက်ရ။ GB ကုန်ခြင်းတစ်ခုတည်းကြောင့် မဖျက်ရ။

</details>

## Backup / Restore

<details>
<summary>အသေးစိတ်ကြည့်ရန်</summary>

Encrypted Backup နှင့် Journaled Recovery ကို Development တွင် စမ်းသပ်ထားသည်။ နောက်ဆုံး Schedule သည် 15 မိနစ်တိုင်းနှင့် နေ့စဉ် 06:30 Asia/Yangon၊ Quick 3 ခု၊ Daily 7 ခု၊ Owner Telegram DM ဖြစ်ရန် ရည်ရွယ်သည်။ Remote 3X-UI DB ကို သီးခြား Backup ယူရမည်။

```mermaid
flowchart TD
 A[Encrypted Backup] --> B[Verify Archive]
 B --> C[Maintenance Lock and Marker]
 C --> D[Stage Shop and Admin DB]
 D --> E[Verify Both]
 E --> F{Consistent?}
 F -->|Yes| G[Safe Startup]
 F -->|No| H[Operator Recovery]
```

</details>

## Installer နှင့် CLI

| Resource | Minimum target | Recommended target |
|---|---:|---:|
| CPU | 1 vCPU | 2 vCPU |
| RAM | 1 GB | 2 GB |
| SSD | 10 GB | 20 GB |

Ubuntu/Debian နှင့် AMD64/ARM64 ကို ရည်ရွယ်ထားသည်။ အထက်ပါ Specs များသည် အကြိုခန့်မှန်းချက်သာဖြစ်ပြီး Phase H စမ်းသပ်မှုအပြီး အတည်ပြုမည်။ Backup နှင့် Attachment များအတွက် Storage ပိုလိုနိုင်သည်။ Signed Package၊ Fresh/Restore Install၊ DNS/HTTPS၊ systemd၊ Nginx နှင့် Interactive Setup ထည့်မည်။ Install Command အစစ် မထုတ်ရသေးပါ။

| Planned Command | အသုံးပြုပုံ |
|---|---|
| `hcm` | Management Menu |
| `hcm start`, `hcm stop`, `hcm restart` | Service Control |
| `hcm status`, `hcm logs` | Diagnostics |
| `hcm version`, `hcm update` | Version/Update |
| `hcm backup`, `hcm restore` | Recovery |
| `hcm domain` | Domain/HTTPS |
| `hcm uninstall` | Software ဖယ်ရှားရန် |

Uninstall တွင် Data သိမ်းထားခြင်းကို Default ထားမည်။ Backup ယူပြီး ဖယ်ရှားခြင်း၊ အတည်ပြုပြီး Local Data ဖျက်ခြင်း ရွေးနိုင်မည်။ Remote VPN Clients မဖျက်ရ။ နှုတ်ဆက်စာနှင့် Reinstall Link ပြမည်။

## Release နှင့် Security

<details>
<summary>အသေးစိတ်ကြည့်ရန်</summary>

Public Repository တွင် Installer၊ Documentation နှင့် Signed Compiled Packages သာ ဖြန့်ဝေရန် ရည်ရွယ်သည်။ Source Code ကို Private ထားရန် စီစဉ်ထားပြီး လက်ရှိ Visibility ကို အတည်မပြုထားပါ။ Stable/Beta၊ Version History၊ Changelog၊ SHA-256၊ Digital Signature၊ Owner-approved Web/CLI Update၊ Backup နှင့် Rollback ထည့်မည်။ Token၊ Password၊ VPN Key၊ Encryption Key နှင့် Customer Data များကို Public မတင်ရ။ License ကို Owner အတည်ပြုရန်ကျန်သည်။

</details>

## Customization နှင့် Screenshots

Shop Name/Logo၊ Burmese Templates၊ KBZPay Account/QR၊ Plans၊ GB၊ Days၊ Price၊ Device Limit၊ Server Groups၊ Capacity၊ Cleanup၊ Notifications၊ Permissions၊ Profile Photo နှင့် Theme များ ပြင်နိုင်ရန် ရည်ရွယ်သည်။ Dashboard၊ Modal၊ Mini App၊ Bot၊ Update နှင့် CLI တို့၏ Screenshot/GIF အစစ်များကို UI စမ်းသပ်ပြီးမှ ထည့်မည်။

## Compatibility နှင့် Performance

| 3X-UI version | API | Validation |
|---|---|---|
| v2.8.11 | Session cookie | Mock only |
| v3.12.0 | Bearer token | Mock only |

Live integration၊ Linux restore၊ RAM/CPU၊ startup time နှင့် API latency စမ်းသပ်ရန်ကျန်သည်။ Customer data ကို operator VPS တွင် ထိန်းသိမ်းရန် ရည်ရွယ်ပြီး Telegram နှင့် panel integrations များသို့ လိုအပ်သည့် data ပေးပို့ရမည်။

## Roadmap

- [x] Phase A–D — Implementation Checkpoints ပြီးထားသည်။
- [x] Phase E — Telegram Implementation Checkpoint ပြီးစီး။
- [ ] Phase E+ — Auto Allocation၊ Cleanup၊ Automation၊ Sync၊ Transfer။
- [ ] Phase F — Admin Web နှင့် Mini App။
- [ ] Phase G — Backup/Restore၊ Signed Update၊ Installer၊ CLI။
- [ ] Phase H — Linux Restore၊ Race Detection၊ Power-loss Durability၊ Performance၊ Live Telegram/3X-UI၊ Fresh Install၊ Update/Rollback၊ Domain Change၊ Uninstall/Reinstall နှင့် Final Documentation။

Mandatory Tests အောင်မြင်ပြီး Owner အတည်ပြုမှ Production Release ထုတ်မည်။

---

<div align="center"><b>HCM TEAM</b><br>Software · Automation · Networking</div>
