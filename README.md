# appstore-charts-archive

> Daily snapshots of the US App Store top charts — rank history for the overall, productivity, photo & video, utilities, finance and health charts, tracked automatically every day.

![daily workflow](https://github.com/ikoobee/appstore-charts-archive/actions/workflows/daily.yml/badge.svg) ![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)

[中文文档](README.zh-CN.md) · English

## Today

<!-- charts:start -->
**2026-12-31** — US App Store, 25 positions per chart

### Free · Overall

Top: frenzy - friends only (#1) · Trump Accounts: Official App (#2) · Muse from Meta (#3)
Movers: ⬆ HBO Max: Stream Movies & TV (20→15), ⬆ Gmail - Email by Google (24→19), ⬆ TikTok - Videos, Shop & LIVE (23→20), ⬆ Trump Accounts: Official App (4→2), ⬆ MyTSA PreCheck ID (6→5) · ⬇ Shop: Track, Pay, Discover (19→22), ⬇ PineDrama - Short Dramas (9→11), ⬇ Threads (21→23), ⬇ Depop - Buy & Sell Clothes (23→25), ⬇ Muse from Meta (2→3)

### Top Grossing · Overall

Top: ChatGPT (#1) · TikTok - Videos, Shop & LIVE (#2) · YouTube (#3)
Movers: ⬆ Whiteout Survival (25→14), ⬆ Royal Match (12→10), ⬆ Kingshot (22→20), ⬆ MONOPOLY GO! (6→5) · ⬇ CapCut: Video & Photo Editor (18→22), ⬇ Peacock TV: Stream TV & Movies (10→12), ⬇ Crunchyroll (14→16), ⬇ Gmail - Email by Google (21→23), ⬇ Roblox (5→6)

### Free · Productivity

Top: Muse from Meta (#1) · ChatGPT (#2) · Claude by Anthropic (#3)
Movers: ⬆ Grok (9→7), ⬆ Microsoft Copilot (18→16), ⬆ Google Docs (21→19), ⬆ Google Drive (12→11), ⬆ Smart Home Manager (25→24) · ⬇ Grok Bot (7→9), ⬇ Google Antigravity (19→21), ⬇ Claude Duet by Anthropic (11→12), ⬇ HP (16→17), ⬇ Google Sheets (17→18)

### Free · Photo & Video

Top: CapCut: Video & Photo Editor (#1) · YouTube (#2) · Instagram (#3)
Movers: ⬆ SCRL: Photo Collage Maker (10→4), ⬆ YouTube (5→2), ⬆ KICK - Live Streaming (14→11), ⬆ Edits: Video Editor (7→5), ⬆ Snapchat (9→7) · ⬇ Aura Frames (2→6), ⬇ Frameo (4→8), ⬇ Skylight App (6→10), ⬇ Picsart AI Photo Editor, Video (18→20), ⬇ Cantina: AI Video & Characters (8→9)

### Free · Utilities

Top: frenzy - friends only (#1) · Google (#2) · Google Chrome (#3)
Movers: ⬆ Blink Home Monitor (22→18), ⬆ My Verizon (9→7), ⬆ Starlink (18→16), ⬆ Swipewipe: Photo Cleaner (21→19), ⬆ Universal TV Remote · (23→21) · ⬇ Tin Can - Companion App (20→22), ⬇ TV Remote - Universal Control (7→8), ⬇ Govee Home (8→9), ⬇ Proton VPN: Fast & Secure (12→13), ⬇ Sony | Sound Connect (16→17)

### Free · Finance

Top: Trump Accounts: Official App (#1) · Capital One Mobile (#2) · Kalshi: Trade Sports & Events (#3)
Movers: 🆕 Flex - Split Your Rent & Bills (#17) · ⬆ SoFi: Mobile Bank & Investing (16→13), ⬆ EveryDollar: Budget Management (25→22), ⬆ Venmo (8→6), ⬆ Chase Mobile®: Bank & Invest (9→7), ⬆ Cash App (5→4) · ⬇ DFAS myPay (4→12), ⬇ Citi Mobile® (17→19), ⬇ GEICO Mobile - Car Insurance (21→23), ⬇ Dave: Credit, Cash & Money App (23→25), ⬇ Rocket Money - Bills & Budgets (7→8)

### Free · Health & Fitness

Top: LADDER Strength Training Plans (#1) · Oura (#2) · BitePal: Food Calorie Tracker (#3)
Movers: ⬆ I am - Daily Affirmations (12→6), ⬆ AHEALTH: Get Healthy Get Paid (13→8), ⬆ Motivation - Daily quotes (23→18), ⬆ Heart Beat: Heart Rate Monitor (16→13), ⬆ Oura (3→2) · ⬇ WeWard - Walking Rewards App (16→24), ⬇ Hatch Sleep (6→10), ⬇ Aetna Health (10→14), ⬇ Garmin Connect™ (9→12), ⬇ Sweatmates: Partner Fitness (7→9)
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
