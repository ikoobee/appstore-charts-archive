# appstore-charts-archive

> App Store 美区榜单每日归档 —— 总榜与独立开发相关品类榜的位次历史，每天通过 GitHub Actions 自动记录。

[English](README.md) · 中文

![daily workflow](https://github.com/ikoobee/appstore-charts-archive/actions/workflows/daily.yml/badge.svg) ![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)

位次历史是市场验证的原料：谁在爬榜、谁在掉榜，一目了然。榜单条目为 App Store 原文名称（英文），故数据区保留原文。

## 今日榜单

<!-- charts:start -->
**2026-12-21** — US App Store, 25 positions per chart

### Free · Overall

Top: Muse from Meta (#1) · frenzy - friends only (#2) · TikTok Pro - Events (#3)
Movers: 🆕 Temu: Shop Like a Billionaire (#21), 🆕 VIZIO Remote (Official) (#23) · ⬆ Walmart: Shopping & Savings (16→13), ⬆ ReelShort - Stream Drama & TV (18→15), ⬆ Whatnot: Shop, Sell, Connect (22→19), ⬆ Threads (24→22), ⬆ Muse from Meta (2→1) · ⬇ Google Maps (19→24), ⬇ DoorDash: Food, Grocery, More (14→18), ⬇ frenzy - friends only (1→2), ⬇ Shop: Track, Pay, Discover (8→9), ⬇ CapCut: Video & Photo Editor (10→11)

### Top Grossing · Overall

Top: ChatGPT (#1) · TikTok - Videos, Shop & LIVE (#2) · YouTube (#3)
Movers: 🆕 Royal Kingdom (#25) · ⬆ Royal Match (12→10), ⬆ Roblox (6→5), ⬆ Peacock TV: Stream TV & Movies (9→8), ⬆ Gossip Harbor®: Merge & Story (14→13), ⬆ Candy Crush Saga (16→15) · ⬇ Snapchat (5→6), ⬇ Instagram (8→9), ⬇ Claude by Anthropic (10→11), ⬇ Disney+ (11→12), ⬇ Crunchyroll (13→14)

### Free · Productivity

Top: Muse from Meta (#1) · ChatGPT (#2) · Claude by Anthropic (#3)
Movers: ⬆ HP (21→18), ⬆ Perplexity: AI Agent & Search (22→19), ⬆ Google Calendar: Get Organized (24→21), ⬆ BePresent: Screen Time Control (25→22), ⬆ Grok (8→7) · ⬇ Smart Home Manager (18→25), ⬇ Microsoft Word (20→23), ⬇ Claude Duet by Anthropic (7→8), ⬇ Yahoo Mail: Your Email & Inbox (19→20), ⬇ Latent: Focus Timelapse (23→24)

### Free · Photo & Video

Top: CapCut: Video & Photo Editor (#1) · Instagram (#2) · YouTube (#3)
Movers: ⬆ Framed - Take Aesthetic Photos (18→15), ⬆ Frameo (9→7), ⬆ WayShot:Aesthetic Photo Editor (20→18), ⬆ SCRL: Photo Collage Maker (24→22), ⬆ Aura Frames (5→4) · ⬇ Dazz Cam - Vintage Camera (15→20), ⬇ Canva: AI Video & Photo Editor (8→10), ⬇ KICK - Live Streaming (11→13), ⬇ ism: Retro Camera & Vintage (22→24), ⬇ Snapchat (4→5)

### Free · Utilities

Top: frenzy - friends only (#1) · Google (#2) · Google Chrome (#3)
Movers: 🆕 Tin Can - Companion App (#17), 🆕 Wallux : Wallpapers & Widgets (#25) · ⬆ Blink Home Monitor (15→12), ⬆ Bambu Handy (11→9), ⬆ Universal TV Remote · (17→15), ⬆ Google Authenticator (7→6), ⬆ Apple Support (9→8) · ⬇ TV Remote Control · Universal (20→24), ⬇ Microsoft Edge (13→16), ⬇ My Verizon (8→10), ⬇ Epic Games (16→18), ⬇ Govee Home (6→7)

### Free · Finance

Top: Trump Accounts: Official App (#1) · Kalshi: Trade Sports & Events (#2) · Capital One Mobile (#3)
Movers: 🆕 Cleo AI: Cash Advance & Budget (#23), 🆕 Remitly: Send money & transfer (#24), 🆕 Klover - Instant Cash Advance (#25) · ⬆ Brigit: Cash Advance & Credit (25→14), ⬆ Grant Cash Advance (22→16), ⬆ MoneyLion: Cash Advance App (23→19), ⬆ Rocket Money - Bills & Budgets (12→9), ⬆ Dave: Credit, Cash & Money App (16→13) · ⬇ DFAS myPay (5→11), ⬇ Progressive (15→21), ⬇ Taptap Send: Money Transfer (17→22), ⬇ Atlas - Rewards Credit Card (14→17), ⬇ Chase Mobile®: Bank & Invest (10→12)

### Free · Health & Fitness

Top: Oura (#1) · Planet Fitness (#2) · Flo Cycle & Period Tracker (#3)
Movers: ⬆ Sweatcoin Walking Step Counter (24→16), ⬆ BitePal: Food Calorie Tracker (10→6), ⬆ Hatch Sleep (16→12), ⬆ Motivation - Daily quotes (25→22), ⬆ Cal AI - Calorie Tracker (12→10) · ⬇ Kaiser Permanente (18→25), ⬇ MenuFit - Healthy Food & Deals (5→9), ⬇ Yuka - Food & Cosmetic Scanner (11→15), ⬇ Heartica: Heart Rate Monitor (17→20), ⬇ Aetna Health (9→11)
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
