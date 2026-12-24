# appstore-charts-archive

> Daily snapshots of the US App Store top charts — rank history for the overall, productivity, photo & video, utilities, finance and health charts, tracked automatically every day.

![daily workflow](https://github.com/ikoobee/appstore-charts-archive/actions/workflows/daily.yml/badge.svg) ![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)

[中文文档](README.zh-CN.md) · English

## Today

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

> Rules: top 25 of each chart, via the [Apple iTunes RSS](https://itunes.apple.com/us/rss/topfreeapplications/limit=25/json) feeds (genre-filtered, decade-stable) with the [Apple Marketing Tools API](https://developer.apple.com/marketing-tools/app-store/) preferred for the overall free chart. Keyless — no API keys, no scraping of private endpoints.

## Why this exists

- **Rank history is the asset**: a single day's chart is trivia; six months of daily ranks tells you which apps are actually climbing (and which categories are shaking). One JSONL line per app per day, queryable with any JSON tool.
- **Movers, not just snapshots**: new entries to the top 25 and the biggest rank jumps show up in the README within a day.
- **The revenue signal**: the top-grossing chart is included — the closest public proxy to "who is actually making money" on the App Store.
- **Zero maintenance**: one pure-stdlib Python script, no dependencies, no API keys; a watchdog opens an issue automatically if the archive stops for 3 days.

## Charts tracked

| Chart | Why |
|---|---|
| Free · Overall | the whole-market pulse |
| Top Grossing · Overall | the money signal |
| Free · Productivity / Photo & Video / Utilities / Finance / Health & Fitness | the categories where indie tools actually live |

## Data format

- `data/YYYY-MM.jsonl` — one line per app per chart per day:
  `{"date": "2026-12-15", "chart": "free_productivity", "rank": 1, "id": "...", "name": "...", "artist": "..."}`

## License

MIT
