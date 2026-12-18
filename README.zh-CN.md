# appstore-charts-archive

> App Store 美区榜单每日归档 —— 总榜与独立开发相关品类榜的位次历史，每天通过 GitHub Actions 自动记录。

[English](README.md) · 中文

![daily workflow](https://github.com/ikoobee/appstore-charts-archive/actions/workflows/daily.yml/badge.svg) ![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)

位次历史是市场验证的原料：谁在爬榜、谁在掉榜，一目了然。榜单条目为 App Store 原文名称（英文），故数据区保留原文。

## 今日榜单

<!-- charts:start -->
**2026-12-18** — US App Store, 25 positions per chart

### Free · Overall

Top: frenzy - friends only (#1) · Muse from Meta (#2) · TikTok Pro - Events (#3)
Movers: 🆕 Amazon Prime Video (#15) · ⬆ Gmail - Email by Google (21→18), ⬆ CapCut: Video & Photo Editor (13→11), ⬆ Google (14→12), ⬆ Netflix Game Controller (15→13), ⬆ WhatsApp (22→20) · ⬇ DFAS myPay (11→25), ⬇ Google Chrome (19→22), ⬇ BlinkDrama - HD Short Dramas (12→14)

### Top Grossing · Overall

Top: ChatGPT (#1) · TikTok - Videos, Shop & LIVE (#2) · YouTube (#3)
Movers: 🆕 Amazon Prime Video (#22) · ⬆ Paramount+ (7→6), ⬆ MONOPOLY GO! (10→9), ⬆ Royal Match (11→10), ⬆ CapCut: Video & Photo Editor (17→16), ⬆ LinkedIn: Job Search & Career (20→19) · ⬇ Gossip Harbor®: Merge & Story (9→11), ⬇ Duolingo: Learn Languages (22→24), ⬇ Claude by Anthropic (6→7), ⬇ Facebook (16→17), ⬇ Gmail - Email by Google (19→20)

### Free · Productivity

Top: Muse from Meta (#1) · ChatGPT (#2) · Claude by Anthropic (#3)
Movers: 🆕 TeraBox: 1TB Cloud & AI Space (#25) · ⬆ Meta AI (12→9), ⬆ Grok Bot (14→12), ⬆ Link to Windows (19→17), ⬆ Grok (9→8) · ⬇ Google Docs (8→10), ⬇ Latent: Focus Timelapse (11→13), ⬇ Google Drive (10→11), ⬇ Microsoft Outlook (13→14), ⬇ Microsoft Word (17→18)

### Free · Photo & Video

Top: CapCut: Video & Photo Editor (#1) · Instagram (#2) · YouTube (#3)
Movers: 🆕 VSCO: Photo & Video Editor (#22) · ⬆ Snapchat (6→4), ⬆ Hypic - Photo Editor & AI Art (22→20), ⬆ Instagram (3→2), ⬆ YouTube (4→3), ⬆ Picsart AI Photo Editor, Video (16→15) · ⬇ KICK - Live Streaming (2→5), ⬇ Edits: Video Editor (5→6), ⬇ WayShot:Aesthetic Photo Editor (15→16), ⬇ Vimeo (17→18), ⬇ Canon PRINT (20→21)

### Free · Utilities

Top: frenzy - friends only (#1) · Google (#2) · Google Chrome (#3)
Movers: 🆕 Epic Games (#16), 🆕 Sony | Sound Connect (#23) · ⬆ Exo VPN - Fast & Secure (8→6), ⬆ Blink Home Monitor (17→15), ⬆ Brave Browser & Search Engine (23→21), ⬆ Apple Support (10→9), ⬆ My Verizon (12→11) · ⬇ Xfinity (15→19), ⬇ Firefox Fast & Private Browser (20→24), ⬇ My Spectrum (16→18), ⬇ Microsoft Edge (6→7), ⬇ TV Remote - Universal Control (7→8)

### Free · Finance

Top: Trump Accounts: Official App (#1) · DFAS myPay (#2) · Kalshi: Trade Sports & Events (#3)
Movers: ⬆ Atlas - Rewards Credit Card (23→14), ⬆ Polymarket: Trade Live Sports (20→15), ⬆ Kalshi: Trade Sports & Events (4→3), ⬆ Progressive (13→12), ⬆ Zip - Buy Now, Pay Later (25→24) · ⬇ Wells Fargo Mobile® (16→19), ⬇ Brigit: Cash Advance & Credit (19→22), ⬇ Bank of America Mobile Banking (22→25), ⬇ Dave: Credit, Cash & Money App (14→16), ⬇ Fidelity Investments (15→17)

### Free · Health & Fitness

Top: BitePal: Food Calorie Tracker (#1) · Planet Fitness (#2) · Oura (#3)
Movers: 🆕 Kaiser Permanente (#10), 🆕 Tolan: Your Friendly Guide (#21) · ⬆ Garmin Connect™ (15→13), ⬆ Yuka - Food & Cosmetic Scanner (16→14), ⬆ Scrambly: Earn Money Walking (10→9), ⬆ Crunch Fitness (12→11), ⬆ ClassPass: Fitness & Wellness (21→20) · ⬇ Sweatcoin Walking Step Counter (11→16), ⬇ MenuFit - Healthy Food & Deals (14→18), ⬇ Rula: Patient App (20→24), ⬇ Cal AI - Calorie Tracker (9→12), ⬇ Cronometer: Calorie Counter (19→22)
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
