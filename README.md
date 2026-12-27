# appstore-charts-archive

> Daily snapshots of the US App Store top charts — rank history for the overall, productivity, photo & video, utilities, finance and health charts, tracked automatically every day.

![daily workflow](https://github.com/ikoobee/appstore-charts-archive/actions/workflows/daily.yml/badge.svg) ![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)

[中文文档](README.zh-CN.md) · English

## Today

<!-- charts:start -->
**2026-12-27** — US App Store, 25 positions per chart

### Free · Overall

Top: frenzy - friends only (#1) · Muse from Meta (#2) · Netflix Game Controller (#3)
Movers: ⬆ PineDrama - Short Dramas (22→10), ⬆ Vinted: Pre-loved marketplace (17→7), ⬆ Claude by Anthropic (21→14), ⬆ ChatGPT (11→8), ⬆ CapCut: Video & Photo Editor (24→21) · ⬇ Oura (10→19), ⬇ Bose (15→23), ⬇ Amazon Alexa (13→20), ⬇ DoorDash: Food, Grocery, More (18→24), ⬇ Google Gemini (19→25)

### Top Grossing · Overall

Top: ChatGPT (#1) · TikTok - Videos, Shop & LIVE (#2) · YouTube (#3)
Movers: ⬆ Duolingo: Learn Languages (21→5), ⬆ MONOPOLY GO! (10→7), ⬆ Candy Crush Saga (17→15), ⬆ Tinder Dating App: Date & Chat (23→21), ⬆ Royal Kingdom (25→23) · ⬇ Instagram (8→12), ⬇ Snapchat (6→8), ⬇ Paramount+ (7→9), ⬇ Claude by Anthropic (11→13), ⬇ HBO Max: Stream Movies & TV (14→16)

### Free · Productivity

Top: Muse from Meta (#1) · ChatGPT (#2) · Meta AI (#3)
Movers: 🆕 Fotli Cleaner (#24) · ⬆ Claude Duet by Anthropic (16→12), ⬆ VPN - Super Unlimited Proxy (14→11), ⬆ Perplexity: AI Agent & Search (24→21), ⬆ Google Drive (15→13), ⬆ ChatGPT (3→2) · ⬇ Google Sheets (20→25), ⬇ Google Antigravity (11→14), ⬇ Microsoft OneDrive (12→15), ⬇ Brick - Ditch Distractions (13→16), ⬇ Meta AI (2→3)

### Free · Photo & Video

Top: Aura Frames (#1) · Frameo (#2) · Skylight App (#3)
Movers: ⬆ KICK - Live Streaming (24→18), ⬆ Twitch: Live Streaming (25→19), ⬆ Cantina: AI Video & Characters (15→10), ⬆ Canva: AI Video & Photo Editor (17→12), ⬆ Edits: Video Editor (13→9) · ⬇ Shots: Photo & Video Generator (13→25), ⬇ YouTube Studio (16→22), ⬇ Canon Camera Connect (9→14), ⬇ DJI Mimo (11→16), ⬇ Canon Mini Print (16→20)

### Free · Utilities

Top: frenzy - friends only (#1) · Bambu Handy (#2) · Google (#3)
Movers: 🆕 PinVela: GPS Location (#18) · ⬆ Apple Support (22→15), ⬆ Cleanup: Phone Storage Cleaner (11→7), ⬆ Flash Studio (16→13), ⬆ Google Authenticator (20→17), ⬆ Blink Home Monitor (25→22) · ⬇ AT&T (13→25), ⬇ Segway Mobility (13→24), ⬇ My Verizon (11→16), ⬇ Fun Print (14→19), ⬇ Sony | Sound Connect (4→8)

### Free · Finance

Top: Trump Accounts: Official App (#1) · Kalshi: Trade Sports & Events (#2) · Cash App (#3)
Movers: ⬆ Progressive (22→16), ⬆ Grant Cash Advance (25→21), ⬆ Chase Mobile®: Bank & Invest (13→10), ⬆ Blaire: Budget & Savings Goals (20→17), ⬆ Rocket Money - Bills & Budgets (10→8) · ⬇ Robinhood: Trading & Investing (16→20), ⬇ Wells Fargo Mobile® (22→25), ⬇ Chime® – Mobile Banking (9→11), ⬇ Polymarket: Trade Live Sports (11→13), ⬇ PayPal - Pay, Send, Save (4→5)

### Free · Health & Fitness

Top: Oura (#1) · Garmin Connect™ (#2) · Hatch Sleep (#3)
Movers: ⬆ Planet Fitness (22→10), ⬆ LADDER Strength Training Plans (18→8), ⬆ I am - Daily Affirmations (25→19), ⬆ Flo Cycle & Period Tracker (14→9), ⬆ BitePal: Food Calorie Tracker (18→13) · ⬇ Tolan: Your Friendly Guide (13→24), ⬇ Aetna Health (16→25), ⬇ Scrambly: Earn Money Walking (15→23), ⬇ GloryFit (10→17), ⬇ Da Rings (11→18)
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
