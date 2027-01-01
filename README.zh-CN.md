# appstore-charts-archive

> App Store 美区榜单每日归档 —— 总榜与独立开发相关品类榜的位次历史，每天通过 GitHub Actions 自动记录。

[English](README.md) · 中文

![daily workflow](https://github.com/ikoobee/appstore-charts-archive/actions/workflows/daily.yml/badge.svg) ![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)

位次历史是市场验证的原料：谁在爬榜、谁在掉榜，一目了然。榜单条目为 App Store 原文名称（英文），故数据区保留原文。

## 今日榜单

<!-- charts:start -->
**2027-01-01** — US App Store, 25 positions per chart

### Free · Overall

Top: Netflix Game Controller (#1) · Trump Accounts: Official App (#2) · frenzy - friends only (#3)
Movers: 🆕 SCRL: Photo Collage Maker (#7), 🆕 Edits: Video Editor (#14), 🆕 Uber - Rides, Eats, Hotels (#16), 🆕 Lyft (#19), 🆕 Tesla Robotaxi (#22) · ⬆ Netflix Game Controller (8→1), ⬆ CapCut: Video & Photo Editor (12→8), ⬆ Amazon Prime Video (21→20) · ⬇ Google Gemini (16→21), ⬇ Google (18→23), ⬇ TikTok - Videos, Shop & LIVE (20→24), ⬇ Vinted: Pre-loved marketplace (6→9), ⬇ ChatGPT (7→10)

### Top Grossing · Overall

Top: TikTok - Videos, Shop & LIVE (#1) · ChatGPT (#2) · YouTube (#3)
Movers: ⬆ Kingshot (20→12), ⬆ Tinder Dating App: Date & Chat (24→19), ⬆ Royal Match (10→8), ⬆ TikTok - Videos, Shop & LIVE (2→1), ⬆ MONOPOLY GO! (5→4) · ⬇ Facebook (19→23), ⬇ Duolingo: Learn Languages (4→6), ⬇ Peacock TV: Stream TV & Movies (12→14), ⬇ Gossip Harbor®: Merge & Story (13→15), ⬇ HBO Max: Stream Movies & TV (18→20)

### Free · Productivity

Top: Muse from Meta (#1) · ChatGPT (#2) · Claude by Anthropic (#3)
Movers: 🆕 Pixa - Year in Pixels (#23) · ⬆ Google Antigravity (21→19), ⬆ Grok Bot (9→8), ⬆ VPN - Super Unlimited Proxy (14→13), ⬆ SocialLite-Block Reels&Shorts (15→14), ⬆ HP (17→16) · ⬇ Microsoft Outlook (13→15), ⬇ Google Calendar: Get Organized (20→22), ⬇ Microsoft Authenticator (8→9), ⬇ Microsoft Copilot (16→17), ⬇ Google Docs (19→20)

### Free · Photo & Video

Top: SCRL: Photo Collage Maker (#1) · CapCut: Video & Photo Editor (#2) · Edits: Video Editor (#3)
Movers: 🆕 Reels Maker for Instagram BEAT (#24) · ⬆ ReelMe: AI Photo & Video (22→11), ⬆ FaceAlly: AI Baby & Age Editor (20→14), ⬆ Dazz Cam - Vintage Camera (25→20), ⬆ SCRL: Photo Collage Maker (4→1), ⬆ Edits: Video Editor (5→3) · ⬇ KICK - Live Streaming (11→17), ⬇ YouTube Studio (16→21), ⬇ WayShot:Aesthetic Photo Editor (18→22), ⬇ YouTube (2→5), ⬇ Picsart AI Photo Editor, Video (20→23)

### Free · Utilities

Top: frenzy - friends only (#1) · Google (#2) · Google Chrome (#3)
Movers: 🆕 Wordbox: Text,Voice&Translate (#17), 🆕 Simple Phone: Minimal Launcher (#22), 🆕 RingTune Studio: Maker&Editor (#25) · ⬆ TV Remote Control · Universal (24→20), ⬆ TV Remote - Universal Control (8→5), ⬆ Proton VPN: Fast & Secure (13→10), ⬆ Starlink (16→13), ⬆ Universal TV Remote · (21→19) · ⬇ Sony | Sound Connect (17→23), ⬇ Blink Home Monitor (18→24), ⬇ Microsoft Edge (12→15), ⬇ Xfinity (15→18), ⬇ Google Authenticator (6→8)

### Free · Finance

Top: Trump Accounts: Official App (#1) · Kalshi: Trade Sports & Events (#2) · Capital One Mobile (#3)
Movers: ⬆ Flex - Split Your Rent & Bills (17→14), ⬆ Progressive (14→12), ⬆ Fidelity Investments (15→13), ⬆ Polymarket: Trade Live Sports (18→16), ⬆ Grant Cash Advance (24→22) · ⬇ DFAS myPay (12→18), ⬇ SoFi: Mobile Bank & Investing (13→15), ⬇ GEICO Mobile - Car Insurance (23→25), ⬇ Capital One Mobile (2→3), ⬇ Wells Fargo Mobile® (16→17)

### Free · Health & Fitness

Top: LADDER Strength Training Plans (#1) · Oura (#2) · Planet Fitness (#3)
Movers: ⬆ Motivation - Daily quotes (18→13), ⬆ MenuFit - Healthy Food & Deals (11→8), ⬆ I am - Daily Affirmations (6→4), ⬆ Garmin Connect™ (12→10), ⬆ Aetna Health (14→12) · ⬇ Hatch Sleep (10→17), ⬇ ClassPass: Fitness & Wellness (17→22), ⬇ AHEALTH: Get Healthy Get Paid (8→11), ⬇ MyFitnessPal: Calorie Counter (22→25), ⬇ BitePal: Food Calorie Tracker (3→5)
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
