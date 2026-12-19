# appstore-charts-archive

> App Store 美区榜单每日归档 —— 总榜与独立开发相关品类榜的位次历史，每天通过 GitHub Actions 自动记录。

[English](README.md) · 中文

![daily workflow](https://github.com/ikoobee/appstore-charts-archive/actions/workflows/daily.yml/badge.svg) ![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)

位次历史是市场验证的原料：谁在爬榜、谁在掉榜，一目了然。榜单条目为 App Store 原文名称（英文），故数据区保留原文。

## 今日榜单

<!-- charts:start -->
**2026-12-19** — US App Store, 25 positions per chart

### Free · Overall

Top: frenzy - friends only (#1) · Muse from Meta (#2) · TikTok Pro - Events (#3)
Movers: 🆕 Capital One Shopping: Save Now (#11), 🆕 DoorDash: Food, Grocery, More (#16), 🆕 Google Maps (#20), 🆕 Whee - TikTok Chat (#24) · ⬆ DFAS myPay (25→14), ⬆ Netflix Game Controller (13→5), ⬆ Vinted: Pre-loved marketplace (7→6), ⬆ Shop: Track, Pay, Discover (8→7), ⬆ WhatsApp (20→19) · ⬇ Trump Accounts: Official App (5→10), ⬇ BlinkDrama - HD Short Dramas (14→18), ⬇ Whatnot: Shop, Sell, Connect (17→21), ⬇ Gmail - Email by Google (18→22), ⬇ Threads (19→23)

### Top Grossing · Overall

Top: ChatGPT (#1) · TikTok - Videos, Shop & LIVE (#2) · YouTube (#3)
Movers: ⬆ MONOPOLY GO! (9→4), ⬆ Roblox (12→8), ⬆ Tinder Dating App: Date & Chat (25→22), ⬆ Candy Crush Saga (18→16), ⬆ Disney+ (21→19) · ⬇ Claude by Anthropic (7→10), ⬇ Gossip Harbor®: Merge & Story (11→13), ⬇ Snapchat (4→5), ⬇ Instagram (5→6), ⬇ Paramount+ (6→7)

### Free · Productivity

Top: Muse from Meta (#1) · ChatGPT (#2) · Claude by Anthropic (#3)
Movers: 🆕 Smart Home Manager (#22) · ⬆ VPN - Super Unlimited Proxy (15→12), ⬆ Yahoo Mail: Your Email & Inbox (24→21), ⬆ Link to Windows (17→15), ⬆ Microsoft Copilot (19→17), ⬆ Google Calendar: Get Organized (22→20) · ⬇ Latent: Focus Timelapse (13→19), ⬇ Google Slides (21→24), ⬇ Microsoft Authenticator (6→7), ⬇ Grok (8→9), ⬇ Google Docs (10→11)

### Free · Photo & Video

Top: CapCut: Video & Photo Editor (#1) · Instagram (#2) · YouTube (#3)
Movers: 🆕 Dazz Cam - Vintage Camera (#19), 🆕 FaceAlly: AI Baby & Age Editor (#21) · ⬆ Skylight App (17→14), ⬆ Google Photos: Backup & Edit (9→7), ⬆ Edits: Video Editor (6→5), ⬆ Canva: AI Video & Photo Editor (7→6), ⬆ Aura Frames (10→9) · ⬇ TikTok Studio (19→23), ⬇ Canon PRINT (21→25), ⬇ KICK - Live Streaming (5→8), ⬇ Cantina: AI Video & Characters (8→10), ⬇ YouTube Studio (14→16)

### Free · Utilities

Top: frenzy - friends only (#1) · Google (#2) · Google Chrome (#3)
Movers: ⬆ My Verizon (11→8), ⬆ Govee Home (12→9), ⬆ TV Remote - Universal Control (8→6), ⬆ Bambu Handy (17→15), ⬆ Universal TV Remote · (20→18) · ⬇ Exo VPN - Fast & Secure (6→12), ⬇ Xfinity (19→24), ⬇ Blink Home Monitor (15→17), ⬇ My Spectrum (18→20), ⬇ Google Authenticator (4→5)

### Free · Finance

Top: Trump Accounts: Official App (#1) · DFAS myPay (#2) · Kalshi: Trade Sports & Events (#3)
Movers: 🆕 Blaire: Budget & Savings Goals (#15), 🆕 Taptap Send: Money Transfer (#23) · ⬆ State Farm® (23→21), ⬆ Zip - Buy Now, Pay Later (24→22), ⬆ Cash App (6→5), ⬆ Bank of America Mobile Banking (25→24) · ⬇ MoneyLion: Cash Advance App (21→25), ⬇ Tilt: Cash Advance & Credit (18→20), ⬇ PayPal - Pay, Send, Save (5→6), ⬇ Polymarket: Trade Live Sports (15→16), ⬇ Dave: Credit, Cash & Money App (16→17)

### Free · Health & Fitness

Top: Oura (#1) · Planet Fitness (#2) · Flo Cycle & Period Tracker (#3)
Movers: 🆕 Heartica: Heart Rate Monitor (#24) · ⬆ MenuFit - Healthy Food & Deals (18→11), ⬆ Garmin Connect™ (13→9), ⬆ Sweatcoin Walking Step Counter (16→13), ⬆ Tolan: Your Friendly Guide (21→18), ⬆ Hatch Sleep (25→22) · ⬇ Crunch Fitness (11→17), ⬇ BitePal: Food Calorie Tracker (1→4), ⬇ Cal AI - Calorie Tracker (12→15), ⬇ Kaiser Permanente (10→12), ⬇ New EōS Fitness (17→19)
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
