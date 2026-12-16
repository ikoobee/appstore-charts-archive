# appstore-charts-archive

> App Store 美区榜单每日归档 —— 总榜与独立开发相关品类榜的位次历史，每天通过 GitHub Actions 自动记录。

[English](README.md) · 中文

![daily workflow](https://github.com/ikoobee/appstore-charts-archive/actions/workflows/daily.yml/badge.svg) ![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)

位次历史是市场验证的原料：谁在爬榜、谁在掉榜，一目了然。榜单条目为 App Store 原文名称（英文），故数据区保留原文。

## 今日榜单

<!-- charts:start -->
**2026-12-16** — US App Store, 25 positions per chart

### Free · Overall

Top: frenzy - friends only (#1) · Muse from Meta (#2) · Trump Accounts: Official App (#3)
Movers: 🆕 frenzy - friends only (#1), 🆕 Muse from Meta (#2), 🆕 Trump Accounts: Official App (#3), 🆕 TikTok Pro - Events (#4), 🆕 ChatGPT (#5) +20 more

### Top Grossing · Overall

Top: ChatGPT (#1) · YouTube (#2) · TikTok - Videos, Shop & LIVE (#3)
Movers: 🆕 ChatGPT (#1), 🆕 YouTube (#2), 🆕 TikTok - Videos, Shop & LIVE (#3), 🆕 Paramount+ (#4), 🆕 Snapchat (#5) +20 more

### Free · Productivity

Top: Muse from Meta (#1) · ChatGPT (#2) · Claude by Anthropic (#3)
Movers: 🆕 Muse from Meta (#1), 🆕 ChatGPT (#2), 🆕 Claude by Anthropic (#3), 🆕 Google Gemini (#4), 🆕 Claude Duet by Anthropic (#5) +20 more

### Free · Photo & Video

Top: KICK - Live Streaming (#1) · CapCut: Video & Photo Editor (#2) · Instagram (#3)
Movers: 🆕 KICK - Live Streaming (#1), 🆕 CapCut: Video & Photo Editor (#2), 🆕 Instagram (#3), 🆕 YouTube (#4), 🆕 Snapchat (#5) +20 more

### Free · Utilities

Top: frenzy - friends only (#1) · Google (#2) · Google Chrome (#3)
Movers: 🆕 frenzy - friends only (#1), 🆕 Google (#2), 🆕 Google Chrome (#3), 🆕 Cleanup: Phone Storage Cleaner (#4), 🆕 Google Authenticator (#5) +20 more

### Free · Finance

Top: Trump Accounts: Official App (#1) · Kalshi: Trade Sports & Events (#2) · Capital One Mobile (#3)
Movers: 🆕 Trump Accounts: Official App (#1), 🆕 Kalshi: Trade Sports & Events (#2), 🆕 Capital One Mobile (#3), 🆕 PayPal - Pay, Send, Save (#4), 🆕 OnePay – Mobile Banking (#5) +20 more

### Free · Health & Fitness

Top: BitePal: Food Calorie Tracker (#1) · Planet Fitness (#2) · Flo Cycle & Period Tracker (#3)
Movers: 🆕 BitePal: Food Calorie Tracker (#1), 🆕 Planet Fitness (#2), 🆕 Flo Cycle & Period Tracker (#3), 🆕 Oura (#4), 🆕 LADDER Strength Training Plans (#5) +20 more
<!-- charts:end -->

> 规则：每榜 Top 25，经 [Apple iTunes RSS](https://itunes.apple.com/us/rss/topfreeapplications/limit=25/json)（带品类过滤，十年稳定）抓取，总榜优先走 [Apple Marketing Tools API](https://developer.apple.com/marketing-tools/app-store/)。免凭证——无需 API key，不碰私有端点。

## 为什么存在

- **位次历史是资产**：单日榜单只是谈资，六个月的每日位次才能看出谁在真爬榜、哪个品类在洗牌。每 app 每天一行 JSONL，任何 JSON 工具都能查。
- **看变动不只是快照**：新进 Top 25 与最大位次跳动，一天内出现在 README。
- **收入信号**：含畅销总榜——公开数据里最接近「谁真在赚钱」的信号。
- **零维护**：一个纯标准库脚本，零依赖零密钥；归档连续 3 天中断自动开 issue。

## 追踪的榜单

| 榜单 | 理由 |
|---|---|
| Free · Overall（免费总榜） | 全市场脉搏 |
| Top Grossing · Overall（畅销总榜） | 收入信号 |
| Free · 生产力 / 影像 / 工具 / 财务 / 健康 | 独立开发工具真正存活的品类 |

## 数据格式

- `data/YYYY-MM.jsonl` —— 每 app 每榜每天一行：
  `{"date": "2026-12-16", "chart": "free_productivity", "rank": 1, "id": "...", "name": "...", "artist": "..."}`

## License

MIT
