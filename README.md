# appstore-charts-archive

> Daily snapshots of the US App Store top charts — rank history for the overall, productivity, photo & video, utilities, finance and health charts, tracked automatically every day.

![daily workflow](https://github.com/ikoobee/appstore-charts-archive/actions/workflows/daily.yml/badge.svg) ![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)

[中文文档](README.zh-CN.md) · English

## Today

<!-- charts:start -->
**2026-12-23** — US App Store, 25 positions per chart

### Free · Overall

Top: Trump Accounts: Official App (#1) · frenzy - friends only (#2) · Muse from Meta (#3)
Movers: 🆕 Target: Shop. Style. Save. (#18) · ⬆ BlinkDrama - HD Short Dramas (16→12), ⬆ Claude by Anthropic (10→8), ⬆ frenzy - friends only (3→2), ⬆ CapCut: Video & Photo Editor (12→11), ⬆ Playout: Get Rewarded (17→16) · ⬇ Untraced: Find the Suspect (14→22), ⬇ Google Antigravity (11→14), ⬇ Gmail - Email by Google (22→25), ⬇ Muse from Meta (2→3), ⬇ Vinted: Pre-loved marketplace (8→9)

### Top Grossing · Overall

Top: ChatGPT (#1) · TikTok - Videos, Shop & LIVE (#2) · YouTube (#3)
Movers: ⬆ MONOPOLY GO! (10→4), ⬆ CapCut: Video & Photo Editor (19→17), ⬆ Gossip Harbor®: Merge & Story (13→12), ⬆ HBO Max: Stream Movies & TV (16→15), ⬆ YouTube Music (20→19) · ⬇ Whiteout Survival (17→21), ⬇ Paramount+ (6→8), ⬇ Snapchat (4→5), ⬇ Roblox (5→6), ⬇ Peacock TV: Stream TV & Movies (8→9)

### Free · Productivity

Top: Muse from Meta (#1) · ChatGPT (#2) · Claude by Anthropic (#3)
Movers: 🆕 Dropbox: Cloud Storage Backup (#25) · ⬆ Perplexity: AI Agent & Search (23→21), ⬆ Smart Home Manager (24→22), ⬆ Google Gemini (5→4), ⬆ Grok Bot (11→10), ⬆ Microsoft Outlook (15→14) · ⬇ Google Calendar: Get Organized (21→23), ⬇ Yahoo Mail: Your Email & Inbox (22→24), ⬇ Google Antigravity (4→5), ⬇ Claude Duet by Anthropic (10→11), ⬇ Link to Windows (14→15)

### Free · Photo & Video

Top: CapCut: Video & Photo Editor (#1) · Instagram (#2) · YouTube (#3)
Movers: ⬆ Framed - Take Aesthetic Photos (24→20), ⬆ TikTok Studio (25→22), ⬆ Hypic - Photo Editor & AI Art (19→17), ⬆ Canva: AI Video & Photo Editor (10→9), ⬆ Twitch: Live Streaming (13→12) · ⬇ FaceAlly: AI Baby & Age Editor (17→23), ⬇ Lightroom Photo Editor & Video (22→25), ⬇ Google Photos: Backup & Edit (9→10), ⬇ KICK - Live Streaming (12→13), ⬇ Picsart AI Photo Editor, Video (15→16)

### Free · Utilities

Top: frenzy - friends only (#1) · Google (#2) · Google Chrome (#3)
Movers: 🆕 PDF Reader: Scanner & OCR Scan (#17) · ⬆ Tin Can - Companion App (16→12), ⬆ SmartClean AI: Storage Cleaner (25→22), ⬆ My Spectrum (22→20) · ⬇ Epic Games (20→25), ⬇ Sony | Sound Connect (19→21), ⬇ Brave Browser & Search Engine (21→23), ⬇ Universal TV Remote Control・ (22→24), ⬇ Bambu Handy (12→13)

### Free · Finance

Top: Trump Accounts: Official App (#1) · Capital One Mobile (#2) · PayPal - Pay, Send, Save (#3)
Movers: ⬆ DFAS myPay (12→7), ⬆ Wells Fargo Mobile® (22→18), ⬆ Fidelity Investments (18→15), ⬆ Capital One Mobile (3→2), ⬆ PayPal - Pay, Send, Save (4→3) · ⬇ Brigit: Cash Advance & Credit (15→21), ⬇ State Farm® (21→25), ⬇ Kalshi: Trade Sports & Events (2→4), ⬇ Venmo (7→8), ⬇ Klarna: Smarter everyday money (8→9)

### Free · Health & Fitness

Top: Planet Fitness (#1) · Oura (#2) · Flo Cycle & Period Tracker (#3)
Movers: 🆕 Surest (#19) · ⬆ New EōS Fitness (17→13), ⬆ Tolan: Your Friendly Guide (21→18), ⬆ Garmin Connect™ (10→8), ⬆ Kaiser Permanente (18→16), ⬆ BitePal: Food Calorie Tracker (5→4) · ⬇ Steppa - Step Challenges (15→24), ⬇ Sweatcoin Walking Step Counter (15→20), ⬇ AHEALTH: Get Healthy Get Paid (8→12), ⬇ Hatch Sleep (19→23), ⬇ MyFitnessPal: Calorie Counter (22→25)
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
