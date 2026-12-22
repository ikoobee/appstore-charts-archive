# appstore-charts-archive

> App Store 美区榜单每日归档 —— 总榜与独立开发相关品类榜的位次历史，每天通过 GitHub Actions 自动记录。

[English](README.md) · 中文

![daily workflow](https://github.com/ikoobee/appstore-charts-archive/actions/workflows/daily.yml/badge.svg) ![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)

位次历史是市场验证的原料：谁在爬榜、谁在掉榜，一目了然。榜单条目为 App Store 原文名称（英文），故数据区保留原文。

## 今日榜单

<!-- charts:start -->
**2026-12-22** — US App Store, 25 positions per chart

### Free · Overall

Top: Trump Accounts: Official App (#1) · Muse from Meta (#2) · frenzy - friends only (#3)
Movers: 🆕 Google Antigravity (#11), 🆕 Playout: Get Rewarded (#17) · ⬆ Trump Accounts: Official App (14→1), ⬆ BlinkDrama - HD Short Dramas (17→16), ⬆ Threads (22→21) · ⬇ ReelShort - Stream Drama & TV (15→25), ⬇ Capital One Shopping: Save Now (15→24), ⬇ Untraced: Find the Suspect (10→14), ⬇ X (18→22), ⬇ WhatsApp (19→23)

### Top Grossing · Overall

Top: ChatGPT (#1) · TikTok - Videos, Shop & LIVE (#2) · YouTube (#3)
Movers: 🆕 Kingshot (#15), 🆕 Whiteout Survival (#17) · ⬆ Snapchat (6→4), ⬆ Instagram (9→7), ⬆ Claude by Anthropic (11→9), ⬆ Paramount+ (7→6) · ⬇ MONOPOLY GO! (4→10), ⬇ Tinder Dating App: Date & Chat (19→24), ⬇ Candy Crush Saga (15→18), ⬇ YouTube Music (17→20), ⬇ LinkedIn: Job Search & Career (21→23)

### Free · Productivity

Top: Muse from Meta (#1) · ChatGPT (#2) · Claude by Anthropic (#3)
Movers: 🆕 Google Antigravity (#4) · ⬆ Microsoft Word (23→19), ⬆ Microsoft Authenticator (9→7), ⬆ Smart Home Manager (25→24) · ⬇ Perplexity: AI Agent & Search (19→23), ⬇ BePresent: Screen Time Control (22→25), ⬇ Meta AI (6→8), ⬇ Grok (7→9), ⬇ Claude Duet by Anthropic (8→10)

### Free · Photo & Video

Top: CapCut: Video & Photo Editor (#1) · Instagram (#2) · YouTube (#3)
Movers: ⬆ YouTube Studio (19→16), ⬆ Cantina: AI Video & Characters (9→7), ⬆ Picsart AI Photo Editor, Video (17→15), ⬆ Hypic - Photo Editor & AI Art (21→19), ⬆ SCRL: Photo Collage Maker (22→20) · ⬇ Framed - Take Aesthetic Photos (15→24), ⬇ Frameo (7→8), ⬇ Google Photos: Backup & Edit (8→9), ⬇ Twitch: Live Streaming (12→13), ⬇ FaceAlly: AI Baby & Age Editor (16→17)

### Free · Utilities

Top: frenzy - friends only (#1) · Google (#2) · Google Chrome (#3)
Movers: 🆕 Vita - Core Station (#18) · ⬆ Microsoft Edge (16→11), ⬆ My Verizon (10→7), ⬆ Google Authenticator (6→5), ⬆ AT&T (11→10), ⬆ Tin Can - Companion App (17→16) · ⬇ Bambu Handy (9→12), ⬇ Blink Home Monitor (12→15), ⬇ Universal TV Remote · (15→17), ⬇ Epic Games (18→20), ⬇ Brave Browser & Search Engine (19→21)

### Free · Finance

Top: Trump Accounts: Official App (#1) · Kalshi: Trade Sports & Events (#2) · Capital One Mobile (#3)
Movers: ⬆ Progressive (21→14), ⬆ Fidelity Investments (24→18), ⬆ Chase Mobile®: Bank & Invest (12→9), ⬆ PayPal - Pay, Send, Save (6→4), ⬆ Venmo (8→7) · ⬇ Polymarket: Trade Live Sports (15→21), ⬇ Citi Mobile® (20→23), ⬇ Rocket Money - Bills & Budgets (9→11), ⬇ Tilt: Cash Advance & Credit (18→20), ⬇ Cash App (4→5)

### Free · Health & Fitness

Top: Planet Fitness (#1) · Oura (#2) · Flo Cycle & Period Tracker (#3)
Movers: 🆕 I am - Daily Affirmations (#25) · ⬆ Kaiser Permanente (25→18), ⬆ Crunch Fitness (19→13), ⬆ Aetna Health (11→6), ⬆ New EōS Fitness (22→17), ⬆ Scrambly: Earn Money Walking (14→12) · ⬇ Hatch Sleep (12→19), ⬇ Tolan: Your Friendly Guide (17→21), ⬇ LADDER Strength Training Plans (5→7), ⬇ Garmin Connect™ (8→10), ⬇ ClassPass: Fitness & Wellness (18→20)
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
