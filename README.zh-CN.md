# appstore-charts-archive

> App Store 美区榜单每日归档 —— 总榜与独立开发相关品类榜的位次历史，每天通过 GitHub Actions 自动记录。

[English](README.md) · 中文

![daily workflow](https://github.com/ikoobee/appstore-charts-archive/actions/workflows/daily.yml/badge.svg) ![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)

位次历史是市场验证的原料：谁在爬榜、谁在掉榜，一目了然。榜单条目为 App Store 原文名称（英文），故数据区保留原文。

## 今日榜单

<!-- charts:start -->
**2026-12-24** — US App Store, 25 positions per chart

### Free · Overall

Top: Trump Accounts: Official App (#1) · frenzy - friends only (#2) · Muse from Meta (#3)
Movers: ⬆ Walmart: Shopping & Savings (15→12), ⬆ Target: Shop. Style. Save. (18→15), ⬆ WhatsApp (24→21), ⬆ Google Maps (24→22), ⬆ TikTok - Videos, Shop & LIVE (25→23) · ⬇ X (23→25), ⬇ ChatGPT (5→6), ⬇ BlinkDrama - HD Short Dramas (12→13), ⬇ Google Gemini (13→14), ⬇ Playout: Get Rewarded (16→17)

### Top Grossing · Overall

Top: ChatGPT (#1) · TikTok - Videos, Shop & LIVE (#2) · YouTube (#3)
Movers: ⬆ Roblox (6→5), ⬆ Crunchyroll (14→13), ⬆ CapCut: Video & Photo Editor (17→16), ⬆ Candy Crush Saga (18→17), ⬆ Gmail - Email by Google (22→21) · ⬇ Kingshot (16→18), ⬇ Whiteout Survival (21→23), ⬇ Snapchat (5→6), ⬇ Disney+ (13→14)

### Free · Productivity

Top: Muse from Meta (#1) · ChatGPT (#2) · Claude by Anthropic (#3)
Movers: 🆕 TranslateAll: Live Translator (#25) · ⬆ Meta AI (8→6), ⬆ Gmail - Email by Google (6→5), ⬆ Grok (9→8), ⬆ Grok Bot (10→9), ⬆ VPN - Super Unlimited Proxy (13→12) · ⬇ Microsoft Authenticator (7→10), ⬇ Google Antigravity (5→7), ⬇ Google Drive (12→13), ⬇ Microsoft Outlook (14→15), ⬇ Google Sheets (17→18)

### Free · Photo & Video

Top: CapCut: Video & Photo Editor (#1) · Aura Frames (#2) · Instagram (#3)
Movers: 🆕 Shots: Photo & Video Generator (#15), 🆕 Picta x CVS Photo (#23) · ⬆ Frameo (8→5), ⬆ FaceAlly: AI Baby & Age Editor (23→20), ⬆ Aura Frames (4→2), ⬆ Amazon Photos: Photo & Video (14→12) · ⬇ WayShot:Aesthetic Photo Editor (18→21), ⬇ Picsart AI Photo Editor, Video (16→18), ⬇ Canon PRINT (23→25), ⬇ Instagram (2→3), ⬇ YouTube (3→4)

### Free · Utilities

Top: frenzy - friends only (#1) · Google (#2) · Google Chrome (#3)
Movers: 🆕 Swipewipe: Photo Cleaner (#23) · ⬆ Wallux : Wallpapers & Widgets (25→21), ⬆ Vita - Core Station (19→16), ⬆ Bambu Handy (13→11), ⬆ Sony | Sound Connect (21→19), ⬆ TV Remote Control · Universal (24→22) · ⬇ Tin Can - Companion App (12→15), ⬇ SmartClean AI: Storage Cleaner (22→24), ⬇ Microsoft Edge (11→12), ⬇ Blink Home Monitor (16→17), ⬇ Universal TV Remote Control・ (24→25)

### Free · Finance

Top: Trump Accounts: Official App (#1) · Capital One Mobile (#2) · Kalshi: Trade Sports & Events (#3)
Movers: 🆕 EveryDollar: Budget Management (#19) · ⬆ Kalshi: Trade Sports & Events (4→3), ⬆ DFAS myPay (7→6), ⬆ Progressive (14→13), ⬆ Atlas - Rewards Credit Card (16→15), ⬆ Wells Fargo Mobile® (18→17) · ⬇ Brigit: Cash Advance & Credit (21→23), ⬇ Citi Mobile® (22→24), ⬇ Bank of America Mobile Banking (23→25), ⬇ PayPal - Pay, Send, Save (3→4), ⬇ OnePay – Mobile Banking (6→7)

### Free · Health & Fitness

Top: Oura (#1) · Planet Fitness (#2) · Flo Cycle & Period Tracker (#3)
Movers: ⬆ Hatch Sleep (23→12), ⬆ I am - Daily Affirmations (25→14), ⬆ Tolan: Your Friendly Guide (18→13), ⬆ Garmin Connect™ (8→4), ⬆ Motivation - Daily quotes (24→20) · ⬇ New EōS Fitness (13→22), ⬇ Crunch Fitness (15→24), ⬇ Kaiser Permanente (16→21), ⬇ Aetna Health (5→8), ⬇ AHEALTH: Get Healthy Get Paid (12→15)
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
