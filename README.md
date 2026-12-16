# appstore-charts-archive

> Daily snapshots of the US App Store top charts — rank history for the overall, productivity, photo & video, utilities, finance and health charts, tracked automatically every day.

![daily workflow](https://github.com/ikoobee/appstore-charts-archive/actions/workflows/daily.yml/badge.svg) ![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)

**中文**：App Store 美区榜单每日归档——总榜 + 独立开发相关品类榜（生产力/影像/工具/财务/健康）+ 畅销总榜，每日自动记录位次。位次历史是市场验证的原料：谁在爬榜、谁在掉榜，一目了然。

## Today

<!-- charts:start -->
**2026-12-16** — US App Store, 25 positions per chart

### Free · Overall

Top: frenzy - friends only (#1) · Muse from Meta (#2) · TikTok Pro - Events (#3)
Movers: 🆕 frenzy - friends only (#1), 🆕 Muse from Meta (#2), 🆕 TikTok Pro - Events (#3), 🆕 ChatGPT (#4), 🆕 Trump Accounts: Official App (#5) +20 more

### Top Grossing · Overall

Top: ChatGPT (#1) · TikTok - Videos, Shop & LIVE (#2) · YouTube (#3)
Movers: 🆕 ChatGPT (#1), 🆕 TikTok - Videos, Shop & LIVE (#2), 🆕 YouTube (#3), 🆕 Snapchat (#4), 🆕 Instagram (#5) +20 more

### Free · Productivity

Top: Muse from Meta (#1) · ChatGPT (#2) · Claude by Anthropic (#3)
Movers: 🆕 Muse from Meta (#1), 🆕 ChatGPT (#2), 🆕 Claude by Anthropic (#3), 🆕 Google Gemini (#4), 🆕 Claude Duet by Anthropic (#5) +20 more

### Free · Photo & Video

Top: KICK - Live Streaming (#1) · CapCut: Video & Photo Editor (#2) · Instagram (#3)
Movers: 🆕 KICK - Live Streaming (#1), 🆕 CapCut: Video & Photo Editor (#2), 🆕 Instagram (#3), 🆕 YouTube (#4), 🆕 Edits: Video Editor (#5) +20 more

### Free · Utilities

Top: frenzy - friends only (#1) · Google (#2) · Google Chrome (#3)
Movers: 🆕 frenzy - friends only (#1), 🆕 Google (#2), 🆕 Google Chrome (#3), 🆕 Google Authenticator (#4), 🆕 Cleanup: Phone Storage Cleaner (#5) +20 more

### Free · Finance

Top: Trump Accounts: Official App (#1) · Capital One Mobile (#2) · Kalshi: Trade Sports & Events (#3)
Movers: 🆕 Trump Accounts: Official App (#1), 🆕 Capital One Mobile (#2), 🆕 Kalshi: Trade Sports & Events (#3), 🆕 PayPal - Pay, Send, Save (#4), 🆕 DFAS myPay (#5) +20 more

### Free · Health & Fitness

Top: BitePal: Food Calorie Tracker (#1) · Planet Fitness (#2) · Flo Cycle & Period Tracker (#3)
Movers: 🆕 BitePal: Food Calorie Tracker (#1), 🆕 Planet Fitness (#2), 🆕 Flo Cycle & Period Tracker (#3), 🆕 Oura (#4), 🆕 LADDER Strength Training Plans (#5) +20 more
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
