# appstore-charts-archive

> App Store 美区榜单每日归档 —— 总榜与独立开发相关品类榜的位次历史，每天通过 GitHub Actions 自动记录。

[English](README.md) · 中文

![daily workflow](https://github.com/ikoobee/appstore-charts-archive/actions/workflows/daily.yml/badge.svg) ![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)

位次历史是市场验证的原料：谁在爬榜、谁在掉榜，一目了然。榜单条目为 App Store 原文名称（英文），故数据区保留原文。

## 今日榜单

<!-- charts:start -->
**2026-12-26** — US App Store, 25 positions per chart

### Free · Overall

Top: frenzy - friends only (#1) · Netflix Game Controller (#2) · Muse from Meta (#3)
Movers: 🆕 Skylight App (#12), 🆕 Bambu Handy (#14), 🆕 Bose (#15), 🆕 Garmin Connect™ (#18), 🆕 HBO Max: Stream Movies & TV (#19) +3 more · ⬆ Oura (23→10), ⬆ Amazon Alexa (25→13), ⬆ tonies (17→6), ⬆ Aura Frames (9→5), ⬆ Frameo (13→9) · ⬇ PineDrama - Short Dramas (7→22), ⬇ CapCut: Video & Photo Editor (12→24), ⬇ Claude by Anthropic (10→21), ⬇ ChatGPT (6→11), ⬇ Trump Accounts: Official App (1→4)

### Top Grossing · Overall

Top: ChatGPT (#1) · TikTok - Videos, Shop & LIVE (#2) · YouTube (#3)
Movers: 🆕 Skylight App (#5), 🆕 Free Fire: Winterlands (#20) · ⬆ Duolingo: Learn Languages (25→21), ⬆ Candy Crush Saga (18→17) · ⬇ Kingshot (19→24), ⬇ MONOPOLY GO! (7→10), ⬇ YouTube Music (16→19), ⬇ Paramount+ (5→7), ⬇ Crunchyroll (13→15)

### Free · Productivity

Top: Muse from Meta (#1) · Meta AI (#2) · ChatGPT (#3)
Movers: 🆕 eCalendar - Daily Planner (#10), 🆕 Brick - Ditch Distractions (#13), 🆕 Widgetsmith (#21) · ⬆ Microsoft OneDrive (21→12), ⬆ Link to Windows (10→7), ⬆ Yahoo Mail: Your Email & Inbox (24→22), ⬆ Meta AI (3→2) · ⬇ Google Docs (18→25), ⬇ Perplexity: AI Agent & Search (19→24), ⬇ Claude Duet by Anthropic (12→16), ⬇ Microsoft Authenticator (13→17), ⬇ VPN - Super Unlimited Proxy (11→14)

### Free · Photo & Video

Top: Aura Frames (#1) · Frameo (#2) · Skylight App (#3)
Movers: 🆕 KODAK Photo Printer (#12), 🆕 Canon Mini Print (#16), 🆕 instax mini Link (#19), 🆕 instax UP! -Scan instax photos (#20), 🆕 Insta360 (#21) +2 more · ⬆ Canon Camera Connect (16→9), ⬆ Uhale (17→10), ⬆ Amazon Photos: Photo & Video (12→7), ⬆ DJI Mimo (15→11), ⬆ Skylight App (6→3) · ⬇ Cantina: AI Video & Characters (9→15), ⬇ Canva: AI Video & Photo Editor (11→17), ⬇ Twitch: Live Streaming (19→25), ⬇ Edits: Video Editor (8→13), ⬇ Google Photos: Backup & Edit (10→14)

### Free · Utilities

Top: frenzy - friends only (#1) · Bambu Handy (#2) · Tin Can - Companion App (#3)
Movers: 🆕 HelloBlink (#9), 🆕 Fun Print (#14), 🆕 AiMOR (#15), 🆕 Flash Studio (#16), 🆕 Liene Photo (#17) +3 more · ⬆ Connect IQ™ Store (14→7), ⬆ Segway Mobility (19→13), ⬆ Tuya: Smart Life, Smart Living (24→18), ⬆ Epic Games (25→19), ⬆ Tin Can - Companion App (8→3) · ⬇ Google Authenticator (10→20), ⬇ Apple Support (12→22), ⬇ Cleanup: Phone Storage Cleaner (4→11), ⬇ Google Chrome (3→8), ⬇ TV Remote - Universal Control (6→10)

### Free · Finance

Top: Trump Accounts: Official App (#1) · Kalshi: Trade Sports & Events (#2) · Cash App (#3)
Movers: ⬆ Robinhood: Trading & Investing (23→16), ⬆ MyCardWallet. (17→12), ⬆ Polymarket: Trade Live Sports (15→11), ⬆ Remitly: Send money & transfer (21→18), ⬆ Intuit Credit Karma (22→19) · ⬇ DFAS myPay (11→17), ⬇ Progressive (16→22), ⬇ Dave: Credit, Cash & Money App (18→24), ⬇ Grant Cash Advance (19→25), ⬇ Chase Mobile®: Bank & Invest (10→13)

### Free · Health & Fitness

Top: Oura (#1) · Garmin Connect™ (#2) · Hatch Sleep (#3)
Movers: 🆕 Therabody (#12), 🆕 RingConn (#13), 🆕 BIGGERFIVE (#16), 🆕 FitCloudPro (#17), 🆕 Zepp (#19) +3 more · ⬆ GloryFit (23→10), ⬆ Da Rings (17→11), ⬆ Da Fit (14→9), ⬆ MenuFit - Healthy Food & Deals (25→21), ⬆ WHOOP (11→8) · ⬇ Planet Fitness (8→22), ⬇ Flo Cycle & Period Tracker (6→14), ⬇ LADDER Strength Training Plans (12→18), ⬇ I am - Daily Affirmations (19→25), ⬇ Strava: Run, Bike, Walk (10→15)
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
