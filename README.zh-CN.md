# appstore-charts-archive

> App Store 美区榜单每日归档 —— 总榜与独立开发相关品类榜的位次历史，每天通过 GitHub Actions 自动记录。

[English](README.md) · 中文

![daily workflow](https://github.com/ikoobee/appstore-charts-archive/actions/workflows/daily.yml/badge.svg) ![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)

位次历史是市场验证的原料：谁在爬榜、谁在掉榜，一目了然。榜单条目为 App Store 原文名称（英文），故数据区保留原文。

## 今日榜单

<!-- charts:start -->
**2026-12-17** — US App Store, 25 positions per chart

### Free · Overall

Top: frenzy - friends only (#1) · Muse from Meta (#2) · TikTok Pro - Events (#3)
Movers: 🆕 DFAS myPay (#11), 🆕 Microsoft Authenticator (#23), 🆕 Amazon Shopping (#25) · ⬆ Walmart: Shopping & Savings (25→16), ⬆ Whatnot: Shop, Sell, Connect (20→17), ⬆ Shop: Track, Pay, Discover (10→8), ⬆ Google Gemini (11→10), ⬆ Netflix Game Controller (16→15) · ⬇ KICK - Live Streaming (12→18), ⬇ BlinkDrama - HD Short Dramas (8→12), ⬇ Google Chrome (15→19), ⬇ Gmail - Email by Google (19→21), ⬇ TikTok - Videos, Shop & LIVE (22→24)

### Top Grossing · Overall

Top: ChatGPT (#1) · TikTok - Videos, Shop & LIVE (#2) · YouTube (#3)
Movers: ⬆ HBO Max: Stream Movies & TV (18→14), ⬆ Gossip Harbor®: Merge & Story (12→9), ⬆ CapCut: Video & Photo Editor (19→17), ⬆ Candy Crush Saga (20→18), ⬆ Duolingo: Learn Languages (24→22) · ⬇ LinkedIn: Job Search & Career (15→20), ⬇ Pandora: Music & Podcasts (21→24), ⬇ Royal Match (9→11), ⬇ Roblox (10→12), ⬇ Gmail - Email by Google (17→19)

### Free · Productivity

Top: Muse from Meta (#1) · ChatGPT (#2) · Claude by Anthropic (#3)
Movers: 🆕 Hermes Agent by Nous Research (#20) · ⬆ Microsoft Outlook (15→13), ⬆ Gmail - Email by Google (6→5), ⬆ Microsoft Authenticator (7→6), ⬆ Grok (10→9), ⬆ Google Drive (11→10) · ⬇ Claude Duet by Anthropic (5→7), ⬇ Latent: Focus Timelapse (9→11), ⬇ VPN - Super Unlimited Proxy (13→15), ⬇ Link to Windows (18→19), ⬇ Google Slides (20→21)

### Free · Photo & Video

Top: CapCut: Video & Photo Editor (#1) · KICK - Live Streaming (#2) · Instagram (#3)
Movers: 🆕 DJI Mimo (#25) · ⬆ Frameo (17→13), ⬆ Skylight App (22→18), ⬆ CapCut: Video & Photo Editor (2→1), ⬆ Amazon Photos: Photo & Video (13→12), ⬆ Vimeo (18→17) · ⬇ Pixieset – Client Gallery (16→21), ⬇ WayShot:Aesthetic Photo Editor (12→15), ⬇ ism: Retro Camera & Vintage (20→23), ⬇ KICK - Live Streaming (1→2), ⬇ Picsart AI Photo Editor, Video (15→16)

### Free · Utilities

Top: frenzy - friends only (#1) · Google (#2) · Google Chrome (#3)
Movers: 🆕 Exo VPN - Fast & Secure (#8), 🆕 Tailscale (#25) · ⬆ AT&T (11→9), ⬆ SmartClean AI: Storage Cleaner (24→22), ⬆ Microsoft Edge (7→6) · ⬇ Brave Browser & Search Engine (20→23), ⬇ Apple Support (8→10), ⬇ Govee Home (9→11), ⬇ My Verizon (10→12), ⬇ Blink Home Monitor (15→17)

### Free · Finance

Top: Trump Accounts: Official App (#1) · DFAS myPay (#2) · Capital One Mobile (#3)
Movers: 🆕 Tilt: Cash Advance & Credit (#17), 🆕 Brigit: Cash Advance & Credit (#19), 🆕 MoneyLion: Cash Advance App (#20), 🆕 Zip - Buy Now, Pay Later (#25) · ⬆ Dave: Credit, Cash & Money App (21→14), ⬆ DFAS myPay (5→2), ⬆ Cash App (7→6), ⬆ Klarna: Smarter everyday money (9→8) · ⬇ Bank of America Mobile Banking (17→22), ⬇ SoFi: Mobile Bank & Investing (19→24), ⬇ State Farm® (18→21), ⬇ Citi Mobile® (16→18), ⬇ Capital One Mobile (2→3)

### Free · Health & Fitness

Top: BitePal: Food Calorie Tracker (#1) · Planet Fitness (#2) · Oura (#3)
Movers: 🆕 Motivation - Daily quotes (#23), 🆕 Finch: Self-Care Pet (#24), 🆕 myCigna (#25) · ⬆ Garmin Connect™ (20→15), ⬆ Yuka - Food & Cosmetic Scanner (19→16), ⬆ Aetna Health (9→7), ⬆ ClassPass: Fitness & Wellness (23→21), ⬆ Hevy - Workout Tracker Gym Log (24→22) · ⬇ Flo Cycle & Period Tracker (3→4), ⬇ LADDER Strength Training Plans (5→6), ⬇ AHEALTH: Get Healthy Get Paid (7→8), ⬇ Cal AI - Calorie Tracker (8→9), ⬇ Sweatcoin Walking Step Counter (10→11)
<!-- charts:end -->

> 规则：每榜 Top 25，经 [Apple iTunes RSS](https://itunes.apple.com/us/rss/topfreeapplications/limit=25/json)（带品类过滤，十年稳定）抓取，总榜优先走 [Apple Marketing Tools API](https://developer.apple.com/marketing-tools/app-store/)。免凭证——无需 API key，不碰私有端点。

## 为什么存在

- **位次历史是资产**：单日榜单只是谈资，六个月的每日位次才能看出谁在真爬榜、哪个品类在洗牌。每 app 每天一行 JSONL，任何 JSON 工具都能查。
- **看变动不只是快照**：新进 Top 25 与最大位次跳动，一天内出现在 README。
- **收入信号**：含畅销总榜——公开数据里最接近「谁真在赚钱」的信号。
- **零维护**：一个纯标准库脚本，零依赖零密钥；归档连续 3 天中断自动开 issue。

## 追踪的榜单

| 榜单 | 理由 |
|---|---|
| Free · Overall（免费总榜） | 全市场脉搏 |
| Top Grossing · Overall（畅销总榜） | 收入信号 |
| Free · 生产力 / 影像 / 工具 / 财务 / 健康 | 独立开发工具真正存活的品类 |

## 数据格式

- `data/YYYY-MM.jsonl` —— 每 app 每榜每天一行：
  `{"date": "2026-12-16", "chart": "free_productivity", "rank": 1, "id": "...", "name": "...", "artist": "..."}`

## License

MIT
