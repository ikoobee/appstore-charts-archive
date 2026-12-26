# appstore-charts-archive

> Daily snapshots of the US App Store top charts — rank history for the overall, productivity, photo & video, utilities, finance and health charts, tracked automatically every day.

![daily workflow](https://github.com/ikoobee/appstore-charts-archive/actions/workflows/daily.yml/badge.svg) ![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)

[中文文档](README.zh-CN.md) · English

## Today

<!-- charts:start -->
**2026-12-26** — US App Store, 25 positions per chart

### Free · Overall

Top: frenzy - friends only (#1) · Netflix Game Controller (#2) · Muse from Meta (#3)
Movers: 🆕 Skylight App (#12), 🆕 Bambu Handy (#14), 🆕 Bose (#15), 🆕 Garmin Connect™ (#18), 🆕 HBO Max: Stream Movies & TV (#19) +3 more · ⬆ Oura (23→10), ⬆ Amazon Alexa (25→13), ⬆ tonies (17→6), ⬆ Aura Frames (9→5), ⬆ Frameo (13→9) · ⬇ PineDrama - Short Dramas (7→22), ⬇ CapCut: Video & Photo Editor (12→24), ⬇ Claude by Anthropic (10→21), ⬇ ChatGPT (6→11), ⬇ Trump Accounts: Official App (1→4)

### Top Grossing · Overall

Top: ChatGPT (#1) · TikTok - Videos, Shop & LIVE (#2) · YouTube (#3)
Movers: 🆕 Skylight App (#5), 🆕 Free Fire: Winterlands (#20) · ⬆ Duolingo: Learn Languages (25→21), ⬆ Candy Crush Saga (18→17) · ⬇ Kingshot (19→24), ⬇ MONOPOLY GO! (7→10), ⬇ YouTube Music (16→19), ⬇ Paramount+ (5→7), ⬇ Crunchyroll (13→15)

### Free · Productivity

Top: Muse from Meta (#1) · Meta AI (#2) · ChatGPT (#3)
Movers: 🆕 eCalendar - Daily Planner (#10), 🆕 Brick - Ditch Distractions (#13), 🆕 Widgetsmith (#21) · ⬆ Microsoft OneDrive (21→12), ⬆ Link to Windows (10→7), ⬆ Yahoo Mail: Your Email & Inbox (24→22), ⬆ Meta AI (3→2) · ⬇ Google Docs (18→25), ⬇ Perplexity: AI Agent & Search (19→24), ⬇ Claude Duet by Anthropic (12→16), ⬇ Microsoft Authenticator (13→17), ⬇ VPN - Super Unlimited Proxy (11→14)

### Free · Photo & Video

Top: Aura Frames (#1) · Frameo (#2) · Skylight App (#3)
Movers: 🆕 KODAK Photo Printer (#12), 🆕 Canon Mini Print (#16), 🆕 instax mini Link (#19), 🆕 instax UP! -Scan instax photos (#20), 🆕 Insta360 (#21) +2 more · ⬆ Canon Camera Connect (16→9), ⬆ Uhale (17→10), ⬆ Amazon Photos: Photo & Video (12→7), ⬆ DJI Mimo (15→11), ⬆ Skylight App (6→3) · ⬇ Cantina: AI Video & Characters (9→15), ⬇ Canva: AI Video & Photo Editor (11→17), ⬇ Twitch: Live Streaming (19→25), ⬇ Edits: Video Editor (8→13), ⬇ Google Photos: Backup & Edit (10→14)

### Free · Utilities

Top: frenzy - friends only (#1) · Bambu Handy (#2) · Tin Can - Companion App (#3)
Movers: 🆕 HelloBlink (#9), 🆕 Fun Print (#14), 🆕 AiMOR (#15), 🆕 Flash Studio (#16), 🆕 Liene Photo (#17) +3 more · ⬆ Connect IQ™ Store (14→7), ⬆ Segway Mobility (19→13), ⬆ Tuya: Smart Life, Smart Living (24→18), ⬆ Epic Games (25→19), ⬆ Tin Can - Companion App (8→3) · ⬇ Google Authenticator (10→20), ⬇ Apple Support (12→22), ⬇ Cleanup: Phone Storage Cleaner (4→11), ⬇ Google Chrome (3→8), ⬇ TV Remote - Universal Control (6→10)

### Free · Finance

Top: Trump Accounts: Official App (#1) · Kalshi: Trade Sports & Events (#2) · Cash App (#3)
Movers: ⬆ Robinhood: Trading & Investing (23→16), ⬆ MyCardWallet. (17→12), ⬆ Polymarket: Trade Live Sports (15→11), ⬆ Remitly: Send money & transfer (21→18), ⬆ Intuit Credit Karma (22→19) · ⬇ DFAS myPay (11→17), ⬇ Progressive (16→22), ⬇ Dave: Credit, Cash & Money App (18→24), ⬇ Grant Cash Advance (19→25), ⬇ Chase Mobile®: Bank & Invest (10→13)

### Free · Health & Fitness

Top: Oura (#1) · Garmin Connect™ (#2) · Hatch Sleep (#3)
Movers: 🆕 Therabody (#12), 🆕 RingConn (#13), 🆕 BIGGERFIVE (#16), 🆕 FitCloudPro (#17), 🆕 Zepp (#19) +3 more · ⬆ GloryFit (23→10), ⬆ Da Rings (17→11), ⬆ Da Fit (14→9), ⬆ MenuFit - Healthy Food & Deals (25→21), ⬆ WHOOP (11→8) · ⬇ Planet Fitness (8→22), ⬇ Flo Cycle & Period Tracker (6→14), ⬇ LADDER Strength Training Plans (12→18), ⬇ I am - Daily Affirmations (19→25), ⬇ Strava: Run, Bike, Walk (10→15)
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
