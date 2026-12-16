#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""daily.py — appstore-charts-archive daily rank snapshot + movers (pure stdlib)

Fetches the US App Store top charts (old iTunes RSS with genre filter — proven
stable for a decade; the new Apple Marketing Tools API is preferred for the
overall free chart when reachable), appends every app's rank to a monthly
JSONL archive, and renders today's movers into the README.

Charts tracked: overall free + free charts of indie-relevant categories
(productivity / photo & video / utilities / finance / health & fitness),
plus the overall top-grossing chart (the revenue signal).

失败降级链：每榜 3 次重试 → 单榜失败记录跳过（照常提交其余）→ 全败则不提交退出 →
看门狗：近 3 天无任何归档自动开 issue。

用法：
  python3 scripts/daily.py                # 抓取 + 归档 + 本地 commit（不 push）
  python3 scripts/daily.py --dry-run      # 抓取 + 打印渲染结果，不写不提交
  python3 scripts/daily.py --date 2026-12-14  # 指定日期（测试/补跑）
"""
import argparse
import json
import os
import subprocess
import sys
import time
import urllib.request
from datetime import datetime, timedelta, timezone
from pathlib import Path

# Windows 控制台默认 GBK，输出含非 ASCII 标题会炸；runner 是 UTF-8 无影响（幂等）
if sys.stdout.encoding and sys.stdout.encoding.lower() not in ("utf-8", "utf8"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")

BEIJING = timezone(timedelta(hours=8))
ROOT = Path(__file__).resolve().parent.parent
README = ROOT / "README.md"
README_ZH = ROOT / "README.zh-CN.md"
DATA_DIR = ROOT / "data"
STOREFRONT = "us"
LIMIT = 25
TOP3_SHOW = 3
MOVERS_SHOW = 5
MARK_START = "<!-- charts:start -->"
MARK_END = "<!-- charts:end -->"

# (slug, feed, genre) — feed: "free" → topfreeapplications, "grossing" → topgrossingapplications
CHARTS = [
    ("overall_free",       "free",     None),
    ("grossing_overall",   "grossing", None),
    ("free_productivity",  "free",     6007),
    ("free_photo_video",   "free",     6008),
    ("free_utilities",     "free",     6002),
    ("free_finance",       "free",     6015),
    ("free_health_fitness", "free",    6013),
]

GENRE_NAMES = {
    None: "",
    6002: "Utilities",
    6006: "Social Networking",
    6007: "Productivity",
    6008: "Photo & Video",
    6013: "Health & Fitness",
    6015: "Finance",
}


def http_json(url, timeout=30):
    req = urllib.request.Request(url, headers={"User-Agent": "appstore-charts-archive/1.0"})
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return json.load(resp)


def fetch_new_api():
    """新版 Apple Marketing Tools API（大陆网络可能拉不动，Actions 美国出口应通）。"""
    url = f"https://rss.applemarketingtools.com/api/v2/{STOREFRONT}/apps/top-free/{LIMIT}/apps.json"
    feed = http_json(url)["feed"]
    return [{"id": str(a["id"]), "name": a["name"], "artist": a.get("artistName", "")}
            for a in feed.get("results", [])]


def fetch_old_rss(feed, genre):
    kind = "topfreeapplications" if feed == "free" else "topgrossingapplications"
    url = f"https://itunes.apple.com/{STOREFRONT}/rss/{kind}/limit={LIMIT}/"
    if genre:
        url += f"genre={genre}/"
    url += "json"
    entries = http_json(url)["feed"].get("entry", [])
    if isinstance(entries, dict):
        entries = [entries]
    return [{"id": e["id"]["attributes"]["im:id"],
             "name": e["im:name"]["label"],
             "artist": e.get("im:artist", {}).get("label", "")}
            for e in entries]


def fetch_chart(slug, feed, genre):
    """overall free 优先新 API，其余走老 RSS；各自重试 3 次。"""
    fn = (lambda: fetch_new_api()) if (slug == "overall_free") else (lambda: fetch_old_rss(feed, genre))
    for attempt in range(1, 4):
        try:
            apps = fn()
            if apps:
                return apps
        except Exception as err:
            print(f"[warn] {slug} attempt {attempt} failed: {err}", file=sys.stderr)
            time.sleep(10 * attempt)
    if slug == "overall_free":   # 新 API 失败 → 老 RSS 兜底（无品类=总榜）
        for attempt in range(1, 4):
            try:
                return fetch_old_rss(feed, genre)
            except Exception as err:
                print(f"[warn] {slug} rss-fallback attempt {attempt} failed: {err}", file=sys.stderr)
                time.sleep(10 * attempt)
    return None


def archive_path(date_str):
    return DATA_DIR / f"{date_str[:7]}.jsonl"


def chart_title(slug, feed, genre):
    if slug == "overall_free":
        return "Free · Overall"
    if slug == "grossing_overall":
        return "Top Grossing · Overall"
    return f"Free · {GENRE_NAMES.get(genre, slug)}"


def prev_ranks(date_str, chart):
    """昨天（或更近历史）该榜的 app→rank 映射；扫当月与上月两个 JSONL。"""
    prev_day = (datetime.strptime(date_str, "%Y-%m-%d") - timedelta(days=1)).strftime("%Y-%m-%d")
    months = {date_str[:7], prev_day[:7]}
    ranks = {}
    for month in months:
        p = DATA_DIR / f"{month}.jsonl"
        if not p.exists():
            continue
        for raw in p.read_text(encoding="utf-8").splitlines():
            try:
                rec = json.loads(raw)
            except json.JSONDecodeError:
                continue
            if rec["chart"] == chart and rec["date"] <= prev_day:
                ranks[rec["id"]] = (rec["rank"], rec["name"])
    return ranks


def movers(today_apps, yesterday_ranks):
    new_entries, jumps, drops = [], [], []
    seen_yesterday = set(yesterday_ranks)
    for rank, app in enumerate(today_apps, 1):
        if app["id"] not in seen_yesterday:
            new_entries.append((rank, app["name"]))
        else:
            old_rank = yesterday_ranks[app["id"]][0]
            delta = old_rank - rank   # 正=上升
            if delta > 0:
                jumps.append((delta, app["name"], old_rank, rank))
            elif delta < 0:
                drops.append((delta, app["name"], old_rank, rank))
    jumps.sort(key=lambda x: -x[0])
    drops.sort(key=lambda x: -abs(x[0]))
    return new_entries, jumps, drops


def render(date_str, results):
    lines = [f"**{date_str}** — US App Store, {LIMIT} positions per chart"]
    failed = [s for s, f, g, apps in results if apps is None]
    if failed:
        lines.append(f"_⚠️ failed charts today: {', '.join(failed)}_")
    for slug, feed, genre in CHARTS:
        apps = next((a for s, f, g, a in results if (s, f, g) == (slug, feed, genre)), None)
        if apps is None:
            continue
        y = prev_ranks(date_str, slug)
        new_e, jumps, drops = movers(apps, y)
        lines.append(f"\n### {chart_title(slug, feed, genre)}\n")
        lines.append("Top: " + " · ".join(f"{a['name']} (#{i})" for i, a in
                                          list(enumerate(apps, 1))[:TOP3_SHOW]))
        bits = []
        if new_e:
            shown = ", ".join(f"🆕 {n} (#{r})" for r, n in new_e[:MOVERS_SHOW])
            bits.append(shown + (f" +{len(new_e)-MOVERS_SHOW} more" if len(new_e) > MOVERS_SHOW else ""))
        if jumps:
            shown = ", ".join(f"⬆ {n} ({o}→{r})" for d, n, o, r in jumps[:MOVERS_SHOW])
            bits.append(shown)
        if drops:
            shown = ", ".join(f"⬇ {n} ({o}→{r})" for d, n, o, r in drops[:MOVERS_SHOW])
            bits.append(shown)
        lines.append("Movers: " + (" · ".join(bits) if bits else "no rank changes vs yesterday"))
    return "\n".join(lines)


def has_entry(date_str):
    prev_month = (datetime.strptime(date_str, "%Y-%m-%d") - timedelta(days=1)).strftime("%Y-%m")
    for month in {date_str[:7], prev_month}:
        p = DATA_DIR / f"{month}.jsonl"
        if not p.exists():
            continue
        for raw in p.read_text(encoding="utf-8").splitlines():
            try:
                if json.loads(raw)["date"] == date_str:
                    return True
            except (json.JSONDecodeError, KeyError):
                continue
    return False


def splice(readme_text, digest):
    head = readme_text.split(MARK_START, 1)[0]
    tail = readme_text.split(MARK_END, 1)[1]
    return head + f"{MARK_START}\n{digest}\n{MARK_END}" + tail


def append_archive(date_str, results):
    p = archive_path(date_str)
    p.parent.mkdir(parents=True, exist_ok=True)
    with p.open("a", encoding="utf-8") as f:
        for slug, feed, genre, apps in results:
            if apps is None:
                continue
            for rank, app in enumerate(apps, 1):
                rec = {"date": date_str, "chart": slug, "rank": rank,
                       "id": app["id"], "name": app["name"], "artist": app["artist"]}
                f.write(json.dumps(rec, ensure_ascii=False, separators=(",", ":")) + "\n")


def watchdog(date_str):
    if has_entry(date_str) or has_entry(
            (datetime.strptime(date_str, "%Y-%m-%d") - timedelta(days=1)).strftime("%Y-%m-%d")):
        return
    two = (datetime.strptime(date_str, "%Y-%m-%d") - timedelta(days=2)).strftime("%Y-%m-%d")
    three = (datetime.strptime(date_str, "%Y-%m-%d") - timedelta(days=3)).strftime("%Y-%m-%d")
    if any(has_entry(d) for d in (two, three)):
        return
    repo = os.environ.get("GITHUB_REPOSITORY", "")
    token = os.environ.get("GH_TOKEN", "")
    if not (repo and token):
        print("[watchdog] No archive rows for 3 days, but no GH_TOKEN — skip issue", file=sys.stderr)
        return
    subprocess.run(
        ["gh", "issue", "create", "--repo", repo,
         "--title", f"[watchdog] No chart archive for 3 consecutive days (as of {date_str})",
         "--body", "Automated watchdog: no rows in data/*.jsonl for the last 3 days. "
                   "Check the Actions run logs and itunes.apple.com RSS reachability. "
                   "Auto-created by the failure path; close after triage."],
        check=False,
    )


def commit(date_str):
    changed = subprocess.run(["git", "status", "--porcelain"],
                             cwd=ROOT, capture_output=True, text=True, check=True).stdout.strip()
    if not changed:
        print("[skip] nothing to commit")
        return
    env = dict(os.environ)
    stamp = datetime.now(BEIJING).strftime("%Y-%m-%dT%H:%M:%S+08:00")
    env["GIT_AUTHOR_DATE"] = stamp
    env["GIT_COMMITTER_DATE"] = stamp
    subprocess.run(["git", "add", "README.md", "README.zh-CN.md", "data/"], cwd=ROOT, check=True)
    subprocess.run(["git", "commit", "-m", f"daily: appstore charts {date_str}"],
                   cwd=ROOT, check=True, env=env)
    print(f"[ok] committed: daily: appstore charts {date_str}（push 由 workflow/人工执行）")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--date", default=datetime.now(BEIJING).strftime("%Y-%m-%d"))
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args()

    if has_entry(args.date) and not args.dry_run:
        print(f"[skip] {args.date} already archived（幂等保护）")
        return

    results = []
    for slug, feed, genre in CHARTS:
        apps = fetch_chart(slug, feed, genre)
        results.append((slug, feed, genre, apps))
        print(f"[chart] {slug}: {'OK ' + str(len(apps)) if apps else 'FAILED'}")

    if not any(apps is not None for _, _, _, apps in results):
        watchdog(args.date)
        sys.exit("[FATAL] every chart failed, giving up today (watchdog triaged)")

    digest = render(args.date, results)

    if args.dry_run:
        print(digest[:3000])
        ok = sum(1 for _, _, _, a in results if a)
        print(f"\n[dry] {ok}/{len(CHARTS)} charts fetched")
        return

    append_archive(args.date, results)
    readme_text = README.read_text(encoding="utf-8")
    if MARK_START not in readme_text or MARK_END not in readme_text:
        sys.exit("[FATAL] README 缺少 charts 标记区")
    README.write_text(splice(readme_text, digest), encoding="utf-8")
    if README_ZH.exists():
        zh_text = README_ZH.read_text(encoding="utf-8")
        if MARK_START in zh_text and MARK_END in zh_text:
            README_ZH.write_text(splice(zh_text, digest), encoding="utf-8")
        else:
            print(f"[warn] {README_ZH.name} 缺少 charts 标记区，跳过该文件", file=sys.stderr)
    ok = sum(1 for _, _, _, a in results if a)
    print(f"[ok] archived {args.date}: {ok}/{len(CHARTS)} charts, READMEs updated")
    commit(args.date)


if __name__ == "__main__":
    main()
