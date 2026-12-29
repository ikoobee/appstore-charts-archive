# appstore-charts-archive

> App Store 美区榜单每日归档 —— 总榜与独立开发相关品类榜的位次历史，每天通过 GitHub Actions 自动记录。

[English](README.md) · 中文

![daily workflow](https://github.com/ikoobee/appstore-charts-archive/actions/workflows/daily.yml/badge.svg) ![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)

位次历史是市场验证的原料：谁在爬榜、谁在掉榜，一目了然。榜单条目为 App Store 原文名称（英文），故数据区保留原文。

## 今日榜单

<!-- charts:start -->
**2026-12-29** — US App Store, 25 positions per chart

### Free · Overall

Top: frenzy - friends only (#1) · Muse from Meta (#2) · TikTok Pro - Events (#3)
Movers: 🆕 MyTSA PreCheck ID (#13), 🆕 Depop - Buy & Sell Clothes (#25) · ⬆ NetShort - Popular Dramas & TV (22→16), ⬆ Whatnot: Shop, Sell, Connect (18→14), ⬆ Playout: Get Rewarded (15→12), ⬆ Google Gemini (21→18), ⬆ TikTok Pro - Events (5→3) · ⬇ Frameo (12→24), ⬇ VIZIO Remote (Official) (16→22), ⬇ DFAS myPay (14→19), ⬇ Shop: Track, Pay, Discover (16→21), ⬇ Aura Frames (11→15)

### Top Grossing · Overall

Top: ChatGPT (#1) · TikTok - Videos, Shop & LIVE (#2) · YouTube (#3)
Movers: ⬆ CapCut: Video & Photo Editor (23→20), ⬆ Facebook (25→22), ⬆ Instagram (11→9), ⬆ Claude by Anthropic (12→10), ⬆ Duolingo: Learn Languages (5→4) · ⬇ MONOPOLY GO! (6→11), ⬇ Whiteout Survival (21→25), ⬇ Tinder Dating App: Date & Chat (20→23), ⬇ Gossip Harbor®: Merge & Story (10→12), ⬇ Skylight App (13→15)

### Free · Productivity

Top: Muse from Meta (#1) · ChatGPT (#2) · Claude by Anthropic (#3)
Movers: ⬆ Microsoft Authenticator (14→9), ⬆ Microsoft Copilot (20→15), ⬆ Google Sheets (22→18), ⬆ Google Calendar: Get Organized (24→20), ⬆ Google Docs (25→21) · ⬇ Brick - Ditch Distractions (18→24), ⬇ Google Antigravity (13→17), ⬇ Microsoft OneDrive (21→25), ⬇ Link to Windows (8→10), ⬇ Perplexity: AI Agent & Search (20→22)

### Free · Photo & Video

Top: CapCut: Video & Photo Editor (#1) · Aura Frames (#2) · Frameo (#3)
Movers: ⬆ Picsart AI Photo Editor, Video (24→18), ⬆ WayShot:Aesthetic Photo Editor (25→19), ⬆ Shots: Photo & Video Generator (22→17), ⬆ Hypic - Photo Editor & AI Art (23→20), ⬆ CapCut: Video & Photo Editor (3→1) · ⬇ Uhale (16→22), ⬇ Canon Camera Connect (18→24), ⬇ KICK - Live Streaming (7→10), ⬇ TikTok Studio (22→25), ⬇ DJI Mimo (19→21)

### Free · Utilities

Top: frenzy - friends only (#1) · Google (#2) · Google Chrome (#3)
Movers: 🆕 Clean Up Phone Storage: CleanX (#22) · ⬆ AT&T (20→11), ⬆ Xfinity (25→16), ⬆ My Verizon (13→9), ⬆ Proton VPN: Fast & Secure (18→14), ⬆ Starlink (24→20) · ⬇ Google Family Link (15→25), ⬇ Connect IQ™ Store (12→18), ⬇ Tin Can - Companion App (8→13), ⬇ Universal TV Remote · (20→24), ⬇ Sony | Sound Connect (9→12)

### Free · Finance

Top: Trump Accounts: Official App (#1) · DFAS myPay (#2) · Kalshi: Trade Sports & Events (#3)
Movers: ⬆ DFAS myPay (17→2), ⬆ Wells Fargo Mobile® (25→18), ⬆ Progressive (19→14), ⬆ Bank of America Mobile Banking (25→20), ⬆ Citi Mobile® (21→17) · ⬇ MyCardWallet. (14→22), ⬇ Grant Cash Advance (18→24), ⬇ EveryDollar: Budget Management (15→19), ⬇ Cash App (4→6), ⬇ OnePay – Mobile Banking (8→10)

### Free · Health & Fitness

Top: LADDER Strength Training Plans (#1) · Oura (#2) · BitePal: Food Calorie Tracker (#3)
Movers: ⬆ Aetna Health (19→12), ⬆ ClassPass: Fitness & Wellness (21→16), ⬆ Tolan: Your Friendly Guide (23→18), ⬆ Crunch Fitness (24→19), ⬆ Cal AI - Calorie Tracker (17→13) · ⬇ Google Health (Fitbit) (10→17), ⬇ BetterMe Well-Being Coach (15→22), ⬇ Hume Health (6→10), ⬇ Garmin Connect™ (4→7), ⬇ Hevy - Workout Tracker Gym Log (22→25)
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
