# appstore-charts-archive

> App Store 美区榜单每日归档 —— 总榜与独立开发相关品类榜的位次历史，每天通过 GitHub Actions 自动记录。

[English](README.md) · 中文

![daily workflow](https://github.com/ikoobee/appstore-charts-archive/actions/workflows/daily.yml/badge.svg) ![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)

位次历史是市场验证的原料：谁在爬榜、谁在掉榜，一目了然。榜单条目为 App Store 原文名称（英文），故数据区保留原文。

## 今日榜单

<!-- charts:start -->
**2026-12-28** — US App Store, 25 positions per chart

### Free · Overall

Top: frenzy - friends only (#1) · Muse from Meta (#2) · Netflix Game Controller (#3)
Movers: 🆕 NetShort - Popular Dramas & TV (#22), 🆕 DramaBox - Stream Drama Shorts (#23) · ⬆ CapCut: Video & Photo Editor (21→13), ⬆ BlinkDrama - HD Short Dramas (17→10), ⬆ Claude by Anthropic (14→9), ⬆ HBO Max: Stream Movies & TV (18→14), ⬆ Whatnot: Shop, Sell, Connect (22→18) · ⬇ Meta AI (13→25), ⬇ Aura Frames (6→11), ⬇ Skylight App (12→17), ⬇ Amazon Alexa (20→24), ⬇ Frameo (9→12)

### Top Grossing · Overall

Top: ChatGPT (#1) · TikTok - Videos, Shop & LIVE (#2) · YouTube (#3)
Movers: ⬆ Kingshot (24→19), ⬆ Whiteout Survival (25→21), ⬆ MONOPOLY GO! (7→6), ⬆ Snapchat (8→7), ⬆ Paramount+ (9→8) · ⬇ Skylight App (6→13), ⬇ YouTube Music (19→22), ⬇ CapCut: Video & Photo Editor (20→23), ⬇ Gmail - Email by Google (22→25), ⬇ HBO Max: Stream Movies & TV (16→17)

### Free · Productivity

Top: Muse from Meta (#1) · ChatGPT (#2) · Claude by Anthropic (#3)
Movers: 🆕 SocialLite-Block Reels&Shorts (#19) · ⬆ Microsoft Authenticator (17→14), ⬆ Google Sheets (25→22), ⬆ Claude Duet by Anthropic (12→10), ⬆ Google Drive (13→11), ⬆ HP (18→16) · ⬇ Microsoft OneDrive (15→21), ⬇ eCalendar - Daily Planner (10→15), ⬇ Meta AI (3→5), ⬇ Brick - Ditch Distractions (16→18), ⬇ Link to Windows (7→8)

### Free · Photo & Video

Top: Aura Frames (#1) · Frameo (#2) · CapCut: Video & Photo Editor (#3)
Movers: 🆕 Retake AI Face & Selfie Editor (#24) · ⬆ KICK - Live Streaming (18→7), ⬆ SCRL: Photo Collage Maker (23→15), ⬆ Twitch: Live Streaming (19→14), ⬆ YouTube Studio (22→17), ⬆ Shots: Photo & Video Generator (25→22) · ⬇ KODAK Photo Printer (15→21), ⬇ Canon Camera Connect (14→18), ⬇ WayShot:Aesthetic Photo Editor (21→25), ⬇ Amazon Photos: Photo & Video (8→11), ⬇ Uhale (13→16)

### Free · Utilities

Top: frenzy - friends only (#1) · Bambu Handy (#2) · Google (#3)
Movers: ⬆ Google Authenticator (17→11), ⬆ Blink Home Monitor (22→16), ⬆ Apple Support (15→10), ⬆ AT&T (25→20), ⬆ PinVela: GPS Location (18→14) · ⬇ HelloBlink (11→21), ⬇ Flash Studio (13→19), ⬇ Tin Can - Companion App (4→8), ⬇ Starlink (20→24), ⬇ Google Family Link (12→15)

### Free · Finance

Top: Trump Accounts: Official App (#1) · Kalshi: Trade Sports & Events (#2) · Capital One Mobile (#3)
Movers: 🆕 Instant Cash Advance: Meridian (#24), 🆕 TradingView: Track All Markets (#25) · ⬆ SoFi: Mobile Bank & Investing (22→17), ⬆ EveryDollar: Budget Management (18→15), ⬆ Grant Cash Advance (21→18), ⬆ Rocket Money - Bills & Budgets (8→6), ⬆ Fidelity Investments (14→12) · ⬇ Intuit Credit Karma (19→23), ⬇ Progressive (16→19), ⬇ Klarna: Smarter everyday money (7→9), ⬇ MyCardWallet. (12→14), ⬇ Cash App (3→4)

### Free · Health & Fitness

Top: Oura (#1) · Hatch Sleep (#2) · LADDER Strength Training Plans (#3)
Movers: 🆕 Sweatmates: Partner Fitness (#11), 🆕 BetterMe Well-Being Coach (#15), 🆕 AllTrails: Hike, Bike & Run (#24) · ⬆ BitePal: Food Calorie Tracker (13→5), ⬆ Aetna Health (25→19), ⬆ LADDER Strength Training Plans (8→3), ⬆ AHEALTH: Get Healthy Get Paid (21→16), ⬆ Cal AI - Calorie Tracker (22→17) · ⬇ WHOOP (12→25), ⬇ Boxbollen / Footbollen (5→13), ⬇ VeryFit (7→14), ⬇ Google Health (Fitbit) (6→10), ⬇ Garmin Connect™ (2→4)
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
