# appstore-charts-archive

> App Store 美区榜单每日归档 —— 总榜与独立开发相关品类榜的位次历史，每天通过 GitHub Actions 自动记录。

[English](README.md) · 中文

![daily workflow](https://github.com/ikoobee/appstore-charts-archive/actions/workflows/daily.yml/badge.svg) ![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)

位次历史是市场验证的原料：谁在爬榜、谁在掉榜，一目了然。榜单条目为 App Store 原文名称（英文），故数据区保留原文。

## 今日榜单

<!-- charts:start -->
**2026-12-27** — US App Store, 25 positions per chart

### Free · Overall

Top: frenzy - friends only (#1) · Muse from Meta (#2) · Netflix Game Controller (#3)
Movers: ⬆ PineDrama - Short Dramas (22→10), ⬆ Vinted: Pre-loved marketplace (17→7), ⬆ Claude by Anthropic (21→14), ⬆ ChatGPT (11→8), ⬆ CapCut: Video & Photo Editor (24→21) · ⬇ Oura (10→19), ⬇ Bose (15→23), ⬇ Amazon Alexa (13→20), ⬇ DoorDash: Food, Grocery, More (18→24), ⬇ Google Gemini (19→25)

### Top Grossing · Overall

Top: ChatGPT (#1) · TikTok - Videos, Shop & LIVE (#2) · YouTube (#3)
Movers: ⬆ Duolingo: Learn Languages (21→5), ⬆ MONOPOLY GO! (10→7), ⬆ Candy Crush Saga (17→15), ⬆ Tinder Dating App: Date & Chat (23→21), ⬆ Royal Kingdom (25→23) · ⬇ Instagram (8→12), ⬇ Snapchat (6→8), ⬇ Paramount+ (7→9), ⬇ Claude by Anthropic (11→13), ⬇ HBO Max: Stream Movies & TV (14→16)

### Free · Productivity

Top: Muse from Meta (#1) · ChatGPT (#2) · Meta AI (#3)
Movers: 🆕 Fotli Cleaner (#24) · ⬆ Claude Duet by Anthropic (16→12), ⬆ VPN - Super Unlimited Proxy (14→11), ⬆ Perplexity: AI Agent & Search (24→21), ⬆ Google Drive (15→13), ⬆ ChatGPT (3→2) · ⬇ Google Sheets (20→25), ⬇ Google Antigravity (11→14), ⬇ Microsoft OneDrive (12→15), ⬇ Brick - Ditch Distractions (13→16), ⬇ Meta AI (2→3)

### Free · Photo & Video

Top: Aura Frames (#1) · Frameo (#2) · Skylight App (#3)
Movers: ⬆ KICK - Live Streaming (24→18), ⬆ Twitch: Live Streaming (25→19), ⬆ Cantina: AI Video & Characters (15→10), ⬆ Canva: AI Video & Photo Editor (17→12), ⬆ Edits: Video Editor (13→9) · ⬇ Shots: Photo & Video Generator (13→25), ⬇ YouTube Studio (16→22), ⬇ Canon Camera Connect (9→14), ⬇ DJI Mimo (11→16), ⬇ Canon Mini Print (16→20)

### Free · Utilities

Top: frenzy - friends only (#1) · Bambu Handy (#2) · Google (#3)
Movers: 🆕 PinVela: GPS Location (#18) · ⬆ Apple Support (22→15), ⬆ Cleanup: Phone Storage Cleaner (11→7), ⬆ Flash Studio (16→13), ⬆ Google Authenticator (20→17), ⬆ Blink Home Monitor (25→22) · ⬇ AT&T (13→25), ⬇ Segway Mobility (13→24), ⬇ My Verizon (11→16), ⬇ Fun Print (14→19), ⬇ Sony | Sound Connect (4→8)

### Free · Finance

Top: Trump Accounts: Official App (#1) · Kalshi: Trade Sports & Events (#2) · Cash App (#3)
Movers: ⬆ Progressive (22→16), ⬆ Grant Cash Advance (25→21), ⬆ Chase Mobile®: Bank & Invest (13→10), ⬆ Blaire: Budget & Savings Goals (20→17), ⬆ Rocket Money - Bills & Budgets (10→8) · ⬇ Robinhood: Trading & Investing (16→20), ⬇ Wells Fargo Mobile® (22→25), ⬇ Chime® – Mobile Banking (9→11), ⬇ Polymarket: Trade Live Sports (11→13), ⬇ PayPal - Pay, Send, Save (4→5)

### Free · Health & Fitness

Top: Oura (#1) · Garmin Connect™ (#2) · Hatch Sleep (#3)
Movers: ⬆ Planet Fitness (22→10), ⬆ LADDER Strength Training Plans (18→8), ⬆ I am - Daily Affirmations (25→19), ⬆ Flo Cycle & Period Tracker (14→9), ⬆ BitePal: Food Calorie Tracker (18→13) · ⬇ Tolan: Your Friendly Guide (13→24), ⬇ Aetna Health (16→25), ⬇ Scrambly: Earn Money Walking (15→23), ⬇ GloryFit (10→17), ⬇ Da Rings (11→18)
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
