# appstore-charts-archive

> App Store 美区榜单每日归档 —— 总榜与独立开发相关品类榜的位次历史，每天通过 GitHub Actions 自动记录。

[English](README.md) · 中文

![daily workflow](https://github.com/ikoobee/appstore-charts-archive/actions/workflows/daily.yml/badge.svg) ![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)

位次历史是市场验证的原料：谁在爬榜、谁在掉榜，一目了然。榜单条目为 App Store 原文名称（英文），故数据区保留原文。

## 今日榜单

<!-- charts:start -->
**2026-12-20** — US App Store, 25 positions per chart

### Free · Overall

Top: frenzy - friends only (#1) · Muse from Meta (#2) · TikTok Pro - Events (#3)
Movers: 🆕 Untraced: Find the Suspect (#11), 🆕 ReelShort - Stream Drama & TV (#18), 🆕 Kalshi: Trade Sports & Events (#20), 🆕 Life360: Family Safety & GPS (#21), 🆕 Waymo (#23) · ⬆ PineDrama - Short Dramas (9→7), ⬆ CapCut: Video & Photo Editor (12→10), ⬆ DoorDash: Food, Grocery, More (16→14), ⬆ Netflix Game Controller (5→4), ⬆ Google Gemini (13→12) · ⬇ Capital One Shopping: Save Now (11→15), ⬇ Trump Accounts: Official App (10→13), ⬇ Google (15→17), ⬇ ChatGPT (4→5), ⬇ Shop: Track, Pay, Discover (7→8)

### Top Grossing · Overall

Top: ChatGPT (#1) · TikTok - Videos, Shop & LIVE (#2) · YouTube (#3)
Movers: 🆕 Pokémon GO (#23), 🆕 ReelShort - Stream Drama & TV (#24) · ⬆ Disney+ (19→11), ⬆ Roblox (8→6), ⬆ Tinder Dating App: Date & Chat (22→20) · ⬇ Instagram (6→8), ⬇ YouTube Music (15→17), ⬇ Royal Match (11→12), ⬇ Crunchyroll (12→13), ⬇ Gossip Harbor®: Merge & Story (13→14)

### Free · Productivity

Top: Muse from Meta (#1) · ChatGPT (#2) · Claude by Anthropic (#3)
Movers: 🆕 Perplexity: AI Agent & Search (#22) · ⬆ Smart Home Manager (22→18), ⬆ Grok Bot (13→10), ⬆ Meta AI (8→6), ⬆ Link to Windows (15→13), ⬆ Yahoo Mail: Your Email & Inbox (21→19) · ⬇ Latent: Focus Timelapse (19→23), ⬇ Google Calendar: Get Organized (20→24), ⬇ Google Docs (11→14), ⬇ Microsoft Authenticator (7→9), ⬇ Microsoft Word (18→20)

### Free · Photo & Video

Top: CapCut: Video & Photo Editor (#1) · Instagram (#2) · YouTube (#3)
Movers: 🆕 SCRL: Photo Collage Maker (#24) · ⬆ Framed - Take Aesthetic Photos (25→18), ⬆ FaceAlly: AI Baby & Age Editor (21→16), ⬆ Aura Frames (9→5), ⬆ Dazz Cam - Vintage Camera (19→15), ⬆ Frameo (12→9) · ⬇ KICK - Live Streaming (8→11), ⬇ YouTube Studio (16→19), ⬇ WayShot:Aesthetic Photo Editor (17→20), ⬇ Canva: AI Video & Photo Editor (6→8), ⬇ Twitch: Live Streaming (11→13)

### Free · Utilities

Top: frenzy - friends only (#1) · Google (#2) · Google Chrome (#3)
Movers: 🆕 Ornelyx: AI Home Design (#21), 🆕 Universal TV Remote Control・ (#22) · ⬆ Bambu Handy (15→11), ⬆ Govee Home (9→6), ⬆ Blink Home Monitor (17→15), ⬆ Sony | Sound Connect (21→19), ⬆ TV Remote Control · Universal (22→20) · ⬇ Microsoft Edge (7→13), ⬇ My Spectrum (20→23), ⬇ Google Authenticator (5→7), ⬇ DuckDuckGo, optional Duck.ai (23→24), ⬇ Xfinity (24→25)

### Free · Finance

Top: Trump Accounts: Official App (#1) · Kalshi: Trade Sports & Events (#2) · Capital One Mobile (#3)
Movers: ⬆ Taptap Send: Money Transfer (23→17), ⬆ Zip - Buy Now, Pay Later (22→18), ⬆ Polymarket: Trade Live Sports (16→13), ⬆ Grant Cash Advance (25→22), ⬆ MoneyLion: Cash Advance App (25→23) · ⬇ Fidelity Investments (18→24), ⬇ Blaire: Budget & Savings Goals (15→20), ⬇ DFAS myPay (2→5), ⬇ Progressive (12→15), ⬇ Brigit: Cash Advance & Credit (22→25)

### Free · Health & Fitness

Top: Oura (#1) · Flo Cycle & Period Tracker (#2) · Planet Fitness (#3)
Movers: 🆕 Hume Health (#21) · ⬆ Heartica: Heart Rate Monitor (24→17), ⬆ MenuFit - Healthy Food & Deals (11→5), ⬆ Hatch Sleep (22→16), ⬆ Yuka - Food & Cosmetic Scanner (14→11), ⬆ Cal AI - Calorie Tracker (15→12) · ⬇ Sweatcoin Walking Step Counter (13→24), ⬇ BitePal: Food Calorie Tracker (4→10), ⬇ Kaiser Permanente (12→18), ⬇ Scrambly: Earn Money Walking (10→14), ⬇ Aetna Health (6→9)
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
