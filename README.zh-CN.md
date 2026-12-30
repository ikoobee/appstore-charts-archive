# appstore-charts-archive

> App Store 美区榜单每日归档 —— 总榜与独立开发相关品类榜的位次历史，每天通过 GitHub Actions 自动记录。

[English](README.md) · 中文

![daily workflow](https://github.com/ikoobee/appstore-charts-archive/actions/workflows/daily.yml/badge.svg) ![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)

位次历史是市场验证的原料：谁在爬榜、谁在掉榜，一目了然。榜单条目为 App Store 原文名称（英文），故数据区保留原文。

## 今日榜单

<!-- charts:start -->
**2026-12-30** — US App Store, 25 positions per chart

### Free · Overall

Top: frenzy - friends only (#1) · Muse from Meta (#2) · TikTok Pro - Events (#3)
Movers: ⬆ MyTSA PreCheck ID (13→6), ⬆ Google (23→18), ⬆ Google Gemini (18→15), ⬆ DoorDash: Food, Grocery, More (20→17), ⬆ Shop: Track, Pay, Discover (21→19) · ⬇ Walmart: Shopping & Savings (12→25), ⬇ HBO Max: Stream Movies & TV (17→20), ⬇ Netflix Game Controller (6→7), ⬇ ChatGPT (7→8), ⬇ PineDrama - Short Dramas (8→9)

### Top Grossing · Overall

Top: ChatGPT (#1) · TikTok - Videos, Shop & LIVE (#2) · YouTube (#3)
Movers: ⬆ MONOPOLY GO! (11→6), ⬆ Facebook (22→19), ⬆ Gmail - Email by Google (24→21), ⬆ Crunchyroll (16→14), ⬆ Disney+ (18→16) · ⬇ Skylight App (15→24), ⬇ LinkedIn: Job Search & Career (21→25), ⬇ Kingshot (19→22), ⬇ Paramount+ (7→9), ⬇ Peacock TV: Stream TV & Movies (8→10)

### Free · Productivity

Top: Muse from Meta (#1) · ChatGPT (#2) · Claude by Anthropic (#3)
Movers: ⬆ SocialLite-Block Reels&Shorts (19→15), ⬆ Microsoft Word (25→23), ⬆ Microsoft Authenticator (9→8), ⬆ Microsoft Outlook (14→13), ⬆ Google Sheets (18→17) · ⬇ Microsoft Copilot (15→18), ⬇ Google Antigravity (17→19), ⬇ Smart Home Manager (23→25), ⬇ Grok (8→9), ⬇ VPN - Super Unlimited Proxy (13→14)

### Free · Photo & Video

Top: CapCut: Video & Photo Editor (#1) · Aura Frames (#2) · Instagram (#3)
Movers: ⬆ SCRL: Photo Collage Maker (14→10), ⬆ TikTok Studio (25→21), ⬆ Canon PRINT (25→22), ⬆ Instagram (5→3), ⬆ Canva: AI Video & Photo Editor (13→11) · ⬇ KICK - Live Streaming (10→14), ⬇ DJI Mimo (21→24), ⬇ Skylight App (4→6), ⬇ Amazon Photos: Photo & Video (11→13), ⬇ Frameo (3→4)

### Free · Utilities

Top: frenzy - friends only (#1) · Google (#2) · Google Chrome (#3)
Movers: 🆕 AR Ruler Measuring Tape：Metrix (#17) · ⬆ My Spectrum (23→14), ⬆ Clean Up Phone Storage: CleanX (22→19), ⬆ Google Authenticator (8→6), ⬆ Proton VPN: Fast & Secure (14→12), ⬆ Microsoft Edge (15→13) · ⬇ Tin Can - Companion App (13→20), ⬇ Connect IQ™ Store (18→24), ⬇ Sony | Sound Connect (12→16), ⬇ Blink Home Monitor (19→22), ⬇ Tuya: Smart Life, Smart Living (22→25)

### Free · Finance

Top: Trump Accounts: Official App (#1) · Capital One Mobile (#2) · Kalshi: Trade Sports & Events (#3)
Movers: 🆕 GEICO Mobile - Car Insurance (#21) · ⬆ Wells Fargo Mobile® (18→15), ⬆ Intuit Credit Karma (25→22), ⬆ Capital One Mobile (4→2), ⬆ State Farm® (21→19), ⬆ Cash App (6→5) · ⬇ EveryDollar: Budget Management (19→25), ⬇ Polymarket: Trade Live Sports (15→18), ⬇ DFAS myPay (2→4), ⬇ PayPal - Pay, Send, Save (5→6), ⬇ Klarna: Smarter everyday money (11→12)

### Free · Health & Fitness

Top: LADDER Strength Training Plans (#1) · BitePal: Food Calorie Tracker (#2) · Oura (#3)
Movers: 🆕 Heart Beat: Heart Rate Monitor (#16), 🆕 RISE: Sleep Tracker (#21) · ⬆ Sweatmates: Partner Fitness (9→7), ⬆ Aetna Health (12→10), ⬆ I am - Daily Affirmations (14→12), ⬆ AHEALTH: Get Healthy Get Paid (15→13), ⬆ BitePal: Food Calorie Tracker (3→2) · ⬇ Sweatcoin Walking Step Counter (18→25), ⬇ Hume Health (10→15), ⬇ Motivation - Daily quotes (20→23), ⬇ Hatch Sleep (4→6), ⬇ Garmin Connect™ (7→9)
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
