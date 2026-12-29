# appstore-charts-archive

> Daily snapshots of the US App Store top charts — rank history for the overall, productivity, photo & video, utilities, finance and health charts, tracked automatically every day.

![daily workflow](https://github.com/ikoobee/appstore-charts-archive/actions/workflows/daily.yml/badge.svg) ![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)

[中文文档](README.zh-CN.md) · English

## Today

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
