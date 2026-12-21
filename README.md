# appstore-charts-archive

> Daily snapshots of the US App Store top charts — rank history for the overall, productivity, photo & video, utilities, finance and health charts, tracked automatically every day.

![daily workflow](https://github.com/ikoobee/appstore-charts-archive/actions/workflows/daily.yml/badge.svg) ![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)

[中文文档](README.zh-CN.md) · English

## Today

<!-- charts:start -->
**2026-12-21** — US App Store, 25 positions per chart

### Free · Overall

Top: Muse from Meta (#1) · frenzy - friends only (#2) · TikTok Pro - Events (#3)
Movers: 🆕 Temu: Shop Like a Billionaire (#21), 🆕 VIZIO Remote (Official) (#23) · ⬆ Walmart: Shopping & Savings (16→13), ⬆ ReelShort - Stream Drama & TV (18→15), ⬆ Whatnot: Shop, Sell, Connect (22→19), ⬆ Threads (24→22), ⬆ Muse from Meta (2→1) · ⬇ Google Maps (19→24), ⬇ DoorDash: Food, Grocery, More (14→18), ⬇ frenzy - friends only (1→2), ⬇ Shop: Track, Pay, Discover (8→9), ⬇ CapCut: Video & Photo Editor (10→11)

### Top Grossing · Overall

Top: ChatGPT (#1) · TikTok - Videos, Shop & LIVE (#2) · YouTube (#3)
Movers: 🆕 Royal Kingdom (#25) · ⬆ Royal Match (12→10), ⬆ Roblox (6→5), ⬆ Peacock TV: Stream TV & Movies (9→8), ⬆ Gossip Harbor®: Merge & Story (14→13), ⬆ Candy Crush Saga (16→15) · ⬇ Snapchat (5→6), ⬇ Instagram (8→9), ⬇ Claude by Anthropic (10→11), ⬇ Disney+ (11→12), ⬇ Crunchyroll (13→14)

### Free · Productivity

Top: Muse from Meta (#1) · ChatGPT (#2) · Claude by Anthropic (#3)
Movers: ⬆ HP (21→18), ⬆ Perplexity: AI Agent & Search (22→19), ⬆ Google Calendar: Get Organized (24→21), ⬆ BePresent: Screen Time Control (25→22), ⬆ Grok (8→7) · ⬇ Smart Home Manager (18→25), ⬇ Microsoft Word (20→23), ⬇ Claude Duet by Anthropic (7→8), ⬇ Yahoo Mail: Your Email & Inbox (19→20), ⬇ Latent: Focus Timelapse (23→24)

### Free · Photo & Video

Top: CapCut: Video & Photo Editor (#1) · Instagram (#2) · YouTube (#3)
Movers: ⬆ Framed - Take Aesthetic Photos (18→15), ⬆ Frameo (9→7), ⬆ WayShot:Aesthetic Photo Editor (20→18), ⬆ SCRL: Photo Collage Maker (24→22), ⬆ Aura Frames (5→4) · ⬇ Dazz Cam - Vintage Camera (15→20), ⬇ Canva: AI Video & Photo Editor (8→10), ⬇ KICK - Live Streaming (11→13), ⬇ ism: Retro Camera & Vintage (22→24), ⬇ Snapchat (4→5)

### Free · Utilities

Top: frenzy - friends only (#1) · Google (#2) · Google Chrome (#3)
Movers: 🆕 Tin Can - Companion App (#17), 🆕 Wallux : Wallpapers & Widgets (#25) · ⬆ Blink Home Monitor (15→12), ⬆ Bambu Handy (11→9), ⬆ Universal TV Remote · (17→15), ⬆ Google Authenticator (7→6), ⬆ Apple Support (9→8) · ⬇ TV Remote Control · Universal (20→24), ⬇ Microsoft Edge (13→16), ⬇ My Verizon (8→10), ⬇ Epic Games (16→18), ⬇ Govee Home (6→7)

### Free · Finance

Top: Trump Accounts: Official App (#1) · Kalshi: Trade Sports & Events (#2) · Capital One Mobile (#3)
Movers: 🆕 Cleo AI: Cash Advance & Budget (#23), 🆕 Remitly: Send money & transfer (#24), 🆕 Klover - Instant Cash Advance (#25) · ⬆ Brigit: Cash Advance & Credit (25→14), ⬆ Grant Cash Advance (22→16), ⬆ MoneyLion: Cash Advance App (23→19), ⬆ Rocket Money - Bills & Budgets (12→9), ⬆ Dave: Credit, Cash & Money App (16→13) · ⬇ DFAS myPay (5→11), ⬇ Progressive (15→21), ⬇ Taptap Send: Money Transfer (17→22), ⬇ Atlas - Rewards Credit Card (14→17), ⬇ Chase Mobile®: Bank & Invest (10→12)

### Free · Health & Fitness

Top: Oura (#1) · Planet Fitness (#2) · Flo Cycle & Period Tracker (#3)
Movers: ⬆ Sweatcoin Walking Step Counter (24→16), ⬆ BitePal: Food Calorie Tracker (10→6), ⬆ Hatch Sleep (16→12), ⬆ Motivation - Daily quotes (25→22), ⬆ Cal AI - Calorie Tracker (12→10) · ⬇ Kaiser Permanente (18→25), ⬇ MenuFit - Healthy Food & Deals (5→9), ⬇ Yuka - Food & Cosmetic Scanner (11→15), ⬇ Heartica: Heart Rate Monitor (17→20), ⬇ Aetna Health (9→11)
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
