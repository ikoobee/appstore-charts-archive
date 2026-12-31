# appstore-charts-archive

> App Store 美区榜单每日归档 —— 总榜与独立开发相关品类榜的位次历史，每天通过 GitHub Actions 自动记录。

[English](README.md) · 中文

![daily workflow](https://github.com/ikoobee/appstore-charts-archive/actions/workflows/daily.yml/badge.svg) ![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)

位次历史是市场验证的原料：谁在爬榜、谁在掉榜，一目了然。榜单条目为 App Store 原文名称（英文），故数据区保留原文。

## 今日榜单

<!-- charts:start -->
**2026-12-31** — US App Store, 25 positions per chart

### Free · Overall

Top: frenzy - friends only (#1) · Trump Accounts: Official App (#2) · Muse from Meta (#3)
Movers: ⬆ HBO Max: Stream Movies & TV (20→15), ⬆ Gmail - Email by Google (24→19), ⬆ TikTok - Videos, Shop & LIVE (23→20), ⬆ Trump Accounts: Official App (4→2), ⬆ MyTSA PreCheck ID (6→5) · ⬇ Shop: Track, Pay, Discover (19→22), ⬇ PineDrama - Short Dramas (9→11), ⬇ Threads (21→23), ⬇ Depop - Buy & Sell Clothes (23→25), ⬇ Muse from Meta (2→3)

### Top Grossing · Overall

Top: ChatGPT (#1) · TikTok - Videos, Shop & LIVE (#2) · YouTube (#3)
Movers: ⬆ Whiteout Survival (25→14), ⬆ Royal Match (12→10), ⬆ Kingshot (22→20), ⬆ MONOPOLY GO! (6→5) · ⬇ CapCut: Video & Photo Editor (18→22), ⬇ Peacock TV: Stream TV & Movies (10→12), ⬇ Crunchyroll (14→16), ⬇ Gmail - Email by Google (21→23), ⬇ Roblox (5→6)

### Free · Productivity

Top: Muse from Meta (#1) · ChatGPT (#2) · Claude by Anthropic (#3)
Movers: ⬆ Grok (9→7), ⬆ Microsoft Copilot (18→16), ⬆ Google Docs (21→19), ⬆ Google Drive (12→11), ⬆ Smart Home Manager (25→24) · ⬇ Grok Bot (7→9), ⬇ Google Antigravity (19→21), ⬇ Claude Duet by Anthropic (11→12), ⬇ HP (16→17), ⬇ Google Sheets (17→18)

### Free · Photo & Video

Top: CapCut: Video & Photo Editor (#1) · YouTube (#2) · Instagram (#3)
Movers: ⬆ SCRL: Photo Collage Maker (10→4), ⬆ YouTube (5→2), ⬆ KICK - Live Streaming (14→11), ⬆ Edits: Video Editor (7→5), ⬆ Snapchat (9→7) · ⬇ Aura Frames (2→6), ⬇ Frameo (4→8), ⬇ Skylight App (6→10), ⬇ Picsart AI Photo Editor, Video (18→20), ⬇ Cantina: AI Video & Characters (8→9)

### Free · Utilities

Top: frenzy - friends only (#1) · Google (#2) · Google Chrome (#3)
Movers: ⬆ Blink Home Monitor (22→18), ⬆ My Verizon (9→7), ⬆ Starlink (18→16), ⬆ Swipewipe: Photo Cleaner (21→19), ⬆ Universal TV Remote · (23→21) · ⬇ Tin Can - Companion App (20→22), ⬇ TV Remote - Universal Control (7→8), ⬇ Govee Home (8→9), ⬇ Proton VPN: Fast & Secure (12→13), ⬇ Sony | Sound Connect (16→17)

### Free · Finance

Top: Trump Accounts: Official App (#1) · Capital One Mobile (#2) · Kalshi: Trade Sports & Events (#3)
Movers: 🆕 Flex - Split Your Rent & Bills (#17) · ⬆ SoFi: Mobile Bank & Investing (16→13), ⬆ EveryDollar: Budget Management (25→22), ⬆ Venmo (8→6), ⬆ Chase Mobile®: Bank & Invest (9→7), ⬆ Cash App (5→4) · ⬇ DFAS myPay (4→12), ⬇ Citi Mobile® (17→19), ⬇ GEICO Mobile - Car Insurance (21→23), ⬇ Dave: Credit, Cash & Money App (23→25), ⬇ Rocket Money - Bills & Budgets (7→8)

### Free · Health & Fitness

Top: LADDER Strength Training Plans (#1) · Oura (#2) · BitePal: Food Calorie Tracker (#3)
Movers: ⬆ I am - Daily Affirmations (12→6), ⬆ AHEALTH: Get Healthy Get Paid (13→8), ⬆ Motivation - Daily quotes (23→18), ⬆ Heart Beat: Heart Rate Monitor (16→13), ⬆ Oura (3→2) · ⬇ WeWard - Walking Rewards App (16→24), ⬇ Hatch Sleep (6→10), ⬇ Aetna Health (10→14), ⬇ Garmin Connect™ (9→12), ⬇ Sweatmates: Partner Fitness (7→9)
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
