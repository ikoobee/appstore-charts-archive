# appstore-charts-archive

> App Store 美区榜单每日归档 —— 总榜与独立开发相关品类榜的位次历史，每天通过 GitHub Actions 自动记录。

[English](README.md) · 中文

![daily workflow](https://github.com/ikoobee/appstore-charts-archive/actions/workflows/daily.yml/badge.svg) ![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)

位次历史是市场验证的原料：谁在爬榜、谁在掉榜，一目了然。榜单条目为 App Store 原文名称（英文），故数据区保留原文。

## 今日榜单

<!-- charts:start -->
**2026-12-25** — US App Store, 25 positions per chart

### Free · Overall

Top: Trump Accounts: Official App (#1) · frenzy - friends only (#2) · Muse from Meta (#3)
Movers: 🆕 Meta AI (#8), 🆕 Aura Frames (#9), 🆕 Santa Tracker - Track Santa (#11), 🆕 Frameo (#13), 🆕 NORAD Tracks Santa Claus (#15) +3 more · ⬆ VIZIO Remote (Official) (23→20), ⬆ Netflix Game Controller (5→4) · ⬇ Google (16→24), ⬇ Shop: Track, Pay, Discover (10→16), ⬇ Amazon Prime Video (15→21), ⬇ Vinted: Pre-loved marketplace (9→14), ⬇ BlinkDrama - HD Short Dramas (13→18)

### Top Grossing · Overall

Top: ChatGPT (#1) · TikTok - Videos, Shop & LIVE (#2) · YouTube (#3)
Movers: ⬆ Paramount+ (8→5), ⬆ YouTube Music (19→16), ⬆ Tinder Dating App: Date & Chat (24→22), ⬆ Roblox (5→4), ⬆ Gossip Harbor®: Merge & Story (12→11) · ⬇ MONOPOLY GO! (4→7), ⬇ Facebook (20→23), ⬇ Whiteout Survival (23→25), ⬇ Instagram (7→8), ⬇ Royal Match (11→12)

### Free · Productivity

Top: Muse from Meta (#1) · ChatGPT (#2) · Meta AI (#3)
Movers: 🆕 Microsoft OneDrive (#21) · ⬆ Link to Windows (14→10), ⬆ HP (20→16), ⬆ Meta AI (6→3), ⬆ Perplexity: AI Agent & Search (22→19), ⬆ TranslateAll: Live Translator (25→22) · ⬇ Microsoft Word (19→25), ⬇ Microsoft Authenticator (10→13), ⬇ Google Antigravity (7→9), ⬇ Google Docs (16→18), ⬇ Google Sheets (18→20)

### Free · Photo & Video

Top: Aura Frames (#1) · CapCut: Video & Photo Editor (#2) · Frameo (#3)
Movers: 🆕 Canon Camera Connect (#16), 🆕 Uhale (#17), 🆕 Catch Santa In My House! (#18), 🆕 ReelMe: AI Photo & Video (#20), 🆕 GlassCamera: Film Camera (#23) · ⬆ DJI Mimo (25→15), ⬆ FaceAlly: AI Baby & Age Editor (20→14), ⬆ Skylight App (11→6), ⬆ Frameo (5→3), ⬆ Shots: Photo & Video Generator (15→13) · ⬇ KICK - Live Streaming (14→24), ⬇ Twitch: Live Streaming (13→19), ⬇ Hypic - Photo Editor & AI Art (17→22), ⬇ Picsart AI Photo Editor, Video (18→21), ⬇ Dazz Cam - Vintage Camera (22→25)

### Free · Utilities

Top: frenzy - friends only (#1) · Google (#2) · Google Chrome (#3)
Movers: 🆕 Connect IQ™ Store (#14), 🆕 Google Family Link (#16), 🆕 Segway Mobility (#19), 🆕 Dice Roller! (#23), 🆕 Tuya: Smart Life, Smart Living (#24) · ⬆ Sony | Sound Connect (19→9), ⬆ Tin Can - Companion App (15→8), ⬆ Bambu Handy (11→5), ⬆ Wallux : Wallpapers & Widgets (21→15), ⬆ Govee Home (8→7) · ⬇ Google Authenticator (5→10), ⬇ Vita - Core Station (16→21), ⬇ Blink Home Monitor (17→22), ⬇ My Verizon (7→11), ⬇ Proton VPN: Fast & Secure (13→17)

### Free · Finance

Top: Trump Accounts: Official App (#1) · Kalshi: Trade Sports & Events (#2) · Cash App (#3)
Movers: 🆕 MyCardWallet. (#17), 🆕 Robinhood: Trading & Investing (#23) · ⬆ Polymarket: Trade Live Sports (21→15), ⬆ Fidelity Investments (16→13), ⬆ Remitly: Send money & transfer (24→21), ⬆ Cash App (5→3), ⬆ Venmo (8→6) · ⬇ DFAS myPay (6→11), ⬇ Wells Fargo Mobile® (17→22), ⬇ Dave: Credit, Cash & Money App (14→18), ⬇ MoneyLion: Cash Advance App (20→24), ⬇ Tilt: Cash Advance & Credit (21→25)

### Free · Health & Fitness

Top: Oura (#1) · Garmin Connect™ (#2) · Boxbollen / Footbollen (#3)
Movers: 🆕 Boxbollen / Footbollen (#3), 🆕 Google Health (Fitbit) (#5), 🆕 VeryFit (#7), 🆕 WHOOP (#11), 🆕 Da Fit (#14) +2 more · ⬆ Hume Health (19→9), ⬆ Hatch Sleep (12→4), ⬆ Garmin Connect™ (4→2) · ⬇ MenuFit - Healthy Food & Deals (11→25), ⬇ BitePal: Food Calorie Tracker (5→18), ⬇ Cal AI - Calorie Tracker (9→21), ⬇ AHEALTH: Get Healthy Get Paid (15→24), ⬇ Aetna Health (8→16)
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
