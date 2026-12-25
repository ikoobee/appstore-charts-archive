# appstore-charts-archive

> Daily snapshots of the US App Store top charts — rank history for the overall, productivity, photo & video, utilities, finance and health charts, tracked automatically every day.

![daily workflow](https://github.com/ikoobee/appstore-charts-archive/actions/workflows/daily.yml/badge.svg) ![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)

[中文文档](README.zh-CN.md) · English

## Today

<!-- charts:start -->
**2026-12-25** — US App Store, 25 positions per chart

### Free · Overall

Top: Trump Accounts: Official App (#1) · frenzy - friends only (#2) · Muse from Meta (#3)
Movers: 🆕 Meta AI (#8), 🆕 Aura Frames (#9), 🆕 Santa Tracker - Track Santa (#11), 🆕 Frameo (#13), 🆕 NORAD Tracks Santa Claus (#15) +3 more · ⬆ VIZIO Remote (Official) (23→20), ⬆ Netflix Game Controller (5→4) · ⬇ Google (16→24), ⬇ Shop: Track, Pay, Discover (10→16), ⬇ Amazon Prime Video (15→21), ⬇ Vinted: Pre-loved marketplace (9→14), ⬇ BlinkDrama - HD Short Dramas (13→18)

### Top Grossing · Overall

Top: ChatGPT (#1) · TikTok - Videos, Shop & LIVE (#2) · YouTube (#3)
Movers: ⬆ Paramount+ (8→5), ⬆ YouTube Music (19→16), ⬆ Tinder Dating App: Date & Chat (24→22), ⬆ Roblox (5→4), ⬆ Gossip Harbor®: Merge & Story (12→11) · ⬇ MONOPOLY GO! (4→7), ⬇ Facebook (20→23), ⬇ Whiteout Survival (23→25), ⬇ Instagram (7→8), ⬇ Royal Match (11→12)

### Free · Productivity

Top: Muse from Meta (#1) · ChatGPT (#2) · Meta AI (#3)
Movers: 🆕 Microsoft OneDrive (#21) · ⬆ Link to Windows (14→10), ⬆ HP (20→16), ⬆ Meta AI (6→3), ⬆ Perplexity: AI Agent & Search (22→19), ⬆ TranslateAll: Live Translator (25→22) · ⬇ Microsoft Word (19→25), ⬇ Microsoft Authenticator (10→13), ⬇ Google Antigravity (7→9), ⬇ Google Docs (16→18), ⬇ Google Sheets (18→20)

### Free · Photo & Video

Top: Aura Frames (#1) · CapCut: Video & Photo Editor (#2) · Frameo (#3)
Movers: 🆕 Canon Camera Connect (#16), 🆕 Uhale (#17), 🆕 Catch Santa In My House! (#18), 🆕 ReelMe: AI Photo & Video (#20), 🆕 GlassCamera: Film Camera (#23) · ⬆ DJI Mimo (25→15), ⬆ FaceAlly: AI Baby & Age Editor (20→14), ⬆ Skylight App (11→6), ⬆ Frameo (5→3), ⬆ Shots: Photo & Video Generator (15→13) · ⬇ KICK - Live Streaming (14→24), ⬇ Twitch: Live Streaming (13→19), ⬇ Hypic - Photo Editor & AI Art (17→22), ⬇ Picsart AI Photo Editor, Video (18→21), ⬇ Dazz Cam - Vintage Camera (22→25)

### Free · Utilities

Top: frenzy - friends only (#1) · Google (#2) · Google Chrome (#3)
Movers: 🆕 Connect IQ™ Store (#14), 🆕 Google Family Link (#16), 🆕 Segway Mobility (#19), 🆕 Dice Roller! (#23), 🆕 Tuya: Smart Life, Smart Living (#24) · ⬆ Sony | Sound Connect (19→9), ⬆ Tin Can - Companion App (15→8), ⬆ Bambu Handy (11→5), ⬆ Wallux : Wallpapers & Widgets (21→15), ⬆ Govee Home (8→7) · ⬇ Google Authenticator (5→10), ⬇ Vita - Core Station (16→21), ⬇ Blink Home Monitor (17→22), ⬇ My Verizon (7→11), ⬇ Proton VPN: Fast & Secure (13→17)

### Free · Finance

Top: Trump Accounts: Official App (#1) · Kalshi: Trade Sports & Events (#2) · Cash App (#3)
Movers: 🆕 MyCardWallet. (#17), 🆕 Robinhood: Trading & Investing (#23) · ⬆ Polymarket: Trade Live Sports (21→15), ⬆ Fidelity Investments (16→13), ⬆ Remitly: Send money & transfer (24→21), ⬆ Cash App (5→3), ⬆ Venmo (8→6) · ⬇ DFAS myPay (6→11), ⬇ Wells Fargo Mobile® (17→22), ⬇ Dave: Credit, Cash & Money App (14→18), ⬇ MoneyLion: Cash Advance App (20→24), ⬇ Tilt: Cash Advance & Credit (21→25)

### Free · Health & Fitness

Top: Oura (#1) · Garmin Connect™ (#2) · Boxbollen / Footbollen (#3)
Movers: 🆕 Boxbollen / Footbollen (#3), 🆕 Google Health (Fitbit) (#5), 🆕 VeryFit (#7), 🆕 WHOOP (#11), 🆕 Da Fit (#14) +2 more · ⬆ Hume Health (19→9), ⬆ Hatch Sleep (12→4), ⬆ Garmin Connect™ (4→2) · ⬇ MenuFit - Healthy Food & Deals (11→25), ⬇ BitePal: Food Calorie Tracker (5→18), ⬇ Cal AI - Calorie Tracker (9→21), ⬇ AHEALTH: Get Healthy Get Paid (15→24), ⬇ Aetna Health (8→16)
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
