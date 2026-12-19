# appstore-charts-archive

> Daily snapshots of the US App Store top charts — rank history for the overall, productivity, photo & video, utilities, finance and health charts, tracked automatically every day.

![daily workflow](https://github.com/ikoobee/appstore-charts-archive/actions/workflows/daily.yml/badge.svg) ![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)

[中文文档](README.zh-CN.md) · English

## Today

<!-- charts:start -->
**2026-12-19** — US App Store, 25 positions per chart

### Free · Overall

Top: frenzy - friends only (#1) · Muse from Meta (#2) · TikTok Pro - Events (#3)
Movers: 🆕 Capital One Shopping: Save Now (#11), 🆕 DoorDash: Food, Grocery, More (#16), 🆕 Google Maps (#20), 🆕 Whee - TikTok Chat (#24) · ⬆ DFAS myPay (25→14), ⬆ Netflix Game Controller (13→5), ⬆ Vinted: Pre-loved marketplace (7→6), ⬆ Shop: Track, Pay, Discover (8→7), ⬆ WhatsApp (20→19) · ⬇ Trump Accounts: Official App (5→10), ⬇ BlinkDrama - HD Short Dramas (14→18), ⬇ Whatnot: Shop, Sell, Connect (17→21), ⬇ Gmail - Email by Google (18→22), ⬇ Threads (19→23)

### Top Grossing · Overall

Top: ChatGPT (#1) · TikTok - Videos, Shop & LIVE (#2) · YouTube (#3)
Movers: ⬆ MONOPOLY GO! (9→4), ⬆ Roblox (12→8), ⬆ Tinder Dating App: Date & Chat (25→22), ⬆ Candy Crush Saga (18→16), ⬆ Disney+ (21→19) · ⬇ Claude by Anthropic (7→10), ⬇ Gossip Harbor®: Merge & Story (11→13), ⬇ Snapchat (4→5), ⬇ Instagram (5→6), ⬇ Paramount+ (6→7)

### Free · Productivity

Top: Muse from Meta (#1) · ChatGPT (#2) · Claude by Anthropic (#3)
Movers: 🆕 Smart Home Manager (#22) · ⬆ VPN - Super Unlimited Proxy (15→12), ⬆ Yahoo Mail: Your Email & Inbox (24→21), ⬆ Link to Windows (17→15), ⬆ Microsoft Copilot (19→17), ⬆ Google Calendar: Get Organized (22→20) · ⬇ Latent: Focus Timelapse (13→19), ⬇ Google Slides (21→24), ⬇ Microsoft Authenticator (6→7), ⬇ Grok (8→9), ⬇ Google Docs (10→11)

### Free · Photo & Video

Top: CapCut: Video & Photo Editor (#1) · Instagram (#2) · YouTube (#3)
Movers: 🆕 Dazz Cam - Vintage Camera (#19), 🆕 FaceAlly: AI Baby & Age Editor (#21) · ⬆ Skylight App (17→14), ⬆ Google Photos: Backup & Edit (9→7), ⬆ Edits: Video Editor (6→5), ⬆ Canva: AI Video & Photo Editor (7→6), ⬆ Aura Frames (10→9) · ⬇ TikTok Studio (19→23), ⬇ Canon PRINT (21→25), ⬇ KICK - Live Streaming (5→8), ⬇ Cantina: AI Video & Characters (8→10), ⬇ YouTube Studio (14→16)

### Free · Utilities

Top: frenzy - friends only (#1) · Google (#2) · Google Chrome (#3)
Movers: ⬆ My Verizon (11→8), ⬆ Govee Home (12→9), ⬆ TV Remote - Universal Control (8→6), ⬆ Bambu Handy (17→15), ⬆ Universal TV Remote · (20→18) · ⬇ Exo VPN - Fast & Secure (6→12), ⬇ Xfinity (19→24), ⬇ Blink Home Monitor (15→17), ⬇ My Spectrum (18→20), ⬇ Google Authenticator (4→5)

### Free · Finance

Top: Trump Accounts: Official App (#1) · DFAS myPay (#2) · Kalshi: Trade Sports & Events (#3)
Movers: 🆕 Blaire: Budget & Savings Goals (#15), 🆕 Taptap Send: Money Transfer (#23) · ⬆ State Farm® (23→21), ⬆ Zip - Buy Now, Pay Later (24→22), ⬆ Cash App (6→5), ⬆ Bank of America Mobile Banking (25→24) · ⬇ MoneyLion: Cash Advance App (21→25), ⬇ Tilt: Cash Advance & Credit (18→20), ⬇ PayPal - Pay, Send, Save (5→6), ⬇ Polymarket: Trade Live Sports (15→16), ⬇ Dave: Credit, Cash & Money App (16→17)

### Free · Health & Fitness

Top: Oura (#1) · Planet Fitness (#2) · Flo Cycle & Period Tracker (#3)
Movers: 🆕 Heartica: Heart Rate Monitor (#24) · ⬆ MenuFit - Healthy Food & Deals (18→11), ⬆ Garmin Connect™ (13→9), ⬆ Sweatcoin Walking Step Counter (16→13), ⬆ Tolan: Your Friendly Guide (21→18), ⬆ Hatch Sleep (25→22) · ⬇ Crunch Fitness (11→17), ⬇ BitePal: Food Calorie Tracker (1→4), ⬇ Cal AI - Calorie Tracker (12→15), ⬇ Kaiser Permanente (10→12), ⬇ New EōS Fitness (17→19)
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
