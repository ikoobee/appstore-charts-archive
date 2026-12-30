# appstore-charts-archive

> Daily snapshots of the US App Store top charts — rank history for the overall, productivity, photo & video, utilities, finance and health charts, tracked automatically every day.

![daily workflow](https://github.com/ikoobee/appstore-charts-archive/actions/workflows/daily.yml/badge.svg) ![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)

[中文文档](README.zh-CN.md) · English

## Today

<!-- charts:start -->
**2026-12-30** — US App Store, 25 positions per chart

### Free · Overall

Top: frenzy - friends only (#1) · Muse from Meta (#2) · TikTok Pro - Events (#3)
Movers: ⬆ MyTSA PreCheck ID (13→6), ⬆ Google (23→18), ⬆ Google Gemini (18→15), ⬆ DoorDash: Food, Grocery, More (20→17), ⬆ Shop: Track, Pay, Discover (21→19) · ⬇ Walmart: Shopping & Savings (12→25), ⬇ HBO Max: Stream Movies & TV (17→20), ⬇ Netflix Game Controller (6→7), ⬇ ChatGPT (7→8), ⬇ PineDrama - Short Dramas (8→9)

### Top Grossing · Overall

Top: ChatGPT (#1) · TikTok - Videos, Shop & LIVE (#2) · YouTube (#3)
Movers: ⬆ MONOPOLY GO! (11→6), ⬆ Facebook (22→19), ⬆ Gmail - Email by Google (24→21), ⬆ Crunchyroll (16→14), ⬆ Disney+ (18→16) · ⬇ Skylight App (15→24), ⬇ LinkedIn: Job Search & Career (21→25), ⬇ Kingshot (19→22), ⬇ Paramount+ (7→9), ⬇ Peacock TV: Stream TV & Movies (8→10)

### Free · Productivity

Top: Muse from Meta (#1) · ChatGPT (#2) · Claude by Anthropic (#3)
Movers: ⬆ SocialLite-Block Reels&Shorts (19→15), ⬆ Microsoft Word (25→23), ⬆ Microsoft Authenticator (9→8), ⬆ Microsoft Outlook (14→13), ⬆ Google Sheets (18→17) · ⬇ Microsoft Copilot (15→18), ⬇ Google Antigravity (17→19), ⬇ Smart Home Manager (23→25), ⬇ Grok (8→9), ⬇ VPN - Super Unlimited Proxy (13→14)

### Free · Photo & Video

Top: CapCut: Video & Photo Editor (#1) · Aura Frames (#2) · Instagram (#3)
Movers: ⬆ SCRL: Photo Collage Maker (14→10), ⬆ TikTok Studio (25→21), ⬆ Canon PRINT (25→22), ⬆ Instagram (5→3), ⬆ Canva: AI Video & Photo Editor (13→11) · ⬇ KICK - Live Streaming (10→14), ⬇ DJI Mimo (21→24), ⬇ Skylight App (4→6), ⬇ Amazon Photos: Photo & Video (11→13), ⬇ Frameo (3→4)

### Free · Utilities

Top: frenzy - friends only (#1) · Google (#2) · Google Chrome (#3)
Movers: 🆕 AR Ruler Measuring Tape：Metrix (#17) · ⬆ My Spectrum (23→14), ⬆ Clean Up Phone Storage: CleanX (22→19), ⬆ Google Authenticator (8→6), ⬆ Proton VPN: Fast & Secure (14→12), ⬆ Microsoft Edge (15→13) · ⬇ Tin Can - Companion App (13→20), ⬇ Connect IQ™ Store (18→24), ⬇ Sony | Sound Connect (12→16), ⬇ Blink Home Monitor (19→22), ⬇ Tuya: Smart Life, Smart Living (22→25)

### Free · Finance

Top: Trump Accounts: Official App (#1) · Capital One Mobile (#2) · Kalshi: Trade Sports & Events (#3)
Movers: 🆕 GEICO Mobile - Car Insurance (#21) · ⬆ Wells Fargo Mobile® (18→15), ⬆ Intuit Credit Karma (25→22), ⬆ Capital One Mobile (4→2), ⬆ State Farm® (21→19), ⬆ Cash App (6→5) · ⬇ EveryDollar: Budget Management (19→25), ⬇ Polymarket: Trade Live Sports (15→18), ⬇ DFAS myPay (2→4), ⬇ PayPal - Pay, Send, Save (5→6), ⬇ Klarna: Smarter everyday money (11→12)

### Free · Health & Fitness

Top: LADDER Strength Training Plans (#1) · BitePal: Food Calorie Tracker (#2) · Oura (#3)
Movers: 🆕 Heart Beat: Heart Rate Monitor (#16), 🆕 RISE: Sleep Tracker (#21) · ⬆ Sweatmates: Partner Fitness (9→7), ⬆ Aetna Health (12→10), ⬆ I am - Daily Affirmations (14→12), ⬆ AHEALTH: Get Healthy Get Paid (15→13), ⬆ BitePal: Food Calorie Tracker (3→2) · ⬇ Sweatcoin Walking Step Counter (18→25), ⬇ Hume Health (10→15), ⬇ Motivation - Daily quotes (20→23), ⬇ Hatch Sleep (4→6), ⬇ Garmin Connect™ (7→9)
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
