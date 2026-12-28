#!/usr/bin/env python3
"""Fetch Sajid's real GitHub numbers and patch the profile card generators.

Sources (all public; a GITHUB_TOKEN, when present, is used for higher rate limits):
- contributions calendar + total: github.com/users/<u>/contributions fragment
- commits (last year): github-readme-stats API card (same source the profile shows)
- languages + public repo count: GitHub REST API
Writes tools/numbers.json + tools/activity-data.json and patches the numbers in
build.py / build2.py / activity.py and in README.md alt/contact text. Demos are
auto-counted from the portfolio-demos README; gigs (4), platforms (7) and
JS chapters (46) stay manual in numbers.json -- edit them there when they change.
"""
import json, os, re, sys, urllib.request
from datetime import date, timedelta

USER = "sajidmahmud24k-ai"
TOOLS = os.path.dirname(os.path.abspath(__file__))
TOKEN = os.environ.get("GITHUB_TOKEN", "")

def fetch(url, accept=None):
    h = {"User-Agent": "sajid-profile-auto-update"}
    if accept: h["Accept"] = accept
    if TOKEN and "api.github.com" in url: h["Authorization"] = f"Bearer {TOKEN}"
    return urllib.request.urlopen(urllib.request.Request(url, headers=h), timeout=30).read().decode("utf-8", "replace")

LEVELS = {"NONE": 0, "FIRST_QUARTILE": 1, "SECOND_QUARTILE": 2, "THIRD_QUARTILE": 3, "FOURTH_QUARTILE": 4}

def get_calendar():
    # real per-day counts from GraphQL (token in the daily workflow); level scrape as fallback
    if TOKEN:
        try:
            q = {"query": "query($login:String!){user(login:$login){contributionsCollection{contributionCalendar{totalContributions weeks{contributionDays{date contributionCount contributionLevel}}}}}}", "variables": {"login": USER}}
            req = urllib.request.Request("https://api.github.com/graphql", data=json.dumps(q).encode(),
                headers={"Authorization": f"Bearer {TOKEN}", "Content-Type": "application/json", "User-Agent": "sajid-profile-auto-update"})
            data = json.loads(urllib.request.urlopen(req, timeout=30).read())
            cal = data["data"]["user"]["contributionsCollection"]["contributionCalendar"]
            days, levels = {}, {}
            for w in cal["weeks"]:
                for d in w["contributionDays"]:
                    days[d["date"]] = d["contributionCount"]
                    levels[d["date"]] = LEVELS.get(d["contributionLevel"], 0)
            if days:
                return days, levels, cal["totalContributions"]
        except Exception as e:
            print("graphql calendar failed, falling back:", e)
    html = fetch(f"https://github.com/users/{USER}/contributions")
    days = {}
    for d, lvl in re.findall(r'data-date="(\d{4}-\d{2}-\d{2})"[^>]*data-level="(\d)"', html):
        days[d] = int(lvl)
    if not days:
        for lvl, d in re.findall(r'data-level="(\d)"[^>]*data-date="(\d{4}-\d{2}-\d{2})"', html):
            days[d] = int(lvl)
    m = re.search(r"([\d,]+)\s+contributions", html)
    total = int(m.group(1).replace(",", "")) if m else None
    return days, days, total

def streaks(days):
    today = date.today()
    def lvl(d): return days.get(d.isoformat(), 0)
    cur, d = 0, today
    if lvl(d) == 0: d -= timedelta(days=1)
    while lvl(d) > 0:
        cur += 1; d -= timedelta(days=1)
    best, run = 0, 0
    for ds in sorted(days):
        run = run + 1 if days[ds] > 0 else 0
        best = max(best, run)
    return cur, best

def get_commits():
    # The readme-stats service can be down (503); that must not kill the
    # whole daily update -- the caller keeps the previous value instead.
    try:
        svg = fetch(f"https://github-readme-stats.vercel.app/api?username={USER}&show_icons=true")
    except Exception as e:
        print("WARNING: commits fetch failed, keeping previous value:", e)
        return None
    m = re.search(r"Total Commits\s*\(last year\)\s*:\s*([\d,]+)", svg)
    return int(m.group(1).replace(",", "")) if m else None

def get_social(repos):
    user = json.loads(fetch(f"https://api.github.com/users/{USER}", "application/vnd.github+json"))
    stars = sum(r.get("stargazers_count", 0) for r in repos)
    return user.get("followers", 0), user.get("following", 0), stars

def get_languages_and_repos():
    repos = json.loads(fetch(f"https://api.github.com/users/{USER}/repos?per_page=100&type=owner", "application/vnd.github+json"))
    tot = {}
    for r in repos:
        for k, v in json.loads(fetch(r["languages_url"], "application/vnd.github+json")).items():
            tot[k] = tot.get(k, 0) + v
    s = sum(tot.values())
    order = ["HTML", "JavaScript", "CSS", "Python"]
    raw = {k: tot.get(k, 0) / s * 100 for k in order}
    fl = {k: int(v) for k, v in raw.items()}
    rest = 100 - sum(fl.values())
    for k in sorted(order, key=lambda k: -(raw[k] - fl[k]))[:rest]:
        fl[k] += 1
    return fl, len(repos), repos

def patch(path, subs):
    s = open(path).read()
    for old, new in subs:
        if new.split("#")[0].strip() in s:
            continue  # already patched (idempotent reruns)
        if not re.search(old, s):
            print(f"WARNING: patch target not found in {path}: {old} (skipping)")
            continue
        s = re.sub(old, new, s, count=1)
    open(path, "w").write(s)

def count_demos(fallback):
    """Count live demos from the portfolio-demos README table (rows with a demo link)."""
    try:
        readme = fetch(f"https://raw.githubusercontent.com/{USER}/portfolio-demos/main/README.md")
        n = sum(1 for line in readme.splitlines() if line.strip().startswith("|") and "github.io" in line)
        return n if n > 0 else fallback
    except Exception as e:
        print("WARNING: demo count failed, keeping", fallback, e)
        return fallback

def main():
    days, levels, total = get_calendar()
    cur, best = streaks(days)
    commits = get_commits()
    _prev_path = os.path.join(TOOLS, "numbers.json")
    _prev = json.load(open(_prev_path)) if os.path.exists(_prev_path) else {}
    if commits is None:
        commits = _prev.get("commits")
    if total is None:
        total = _prev.get("contributions")
    langs, repos, repo_list = get_languages_and_repos()
    followers, following, stars = get_social(repo_list)
    today = date.today()
    nums_path = os.path.join(TOOLS, "numbers.json")
    nums = json.load(open(nums_path)) if os.path.exists(nums_path) else {}
    nums.update({
        "contributions": total, "commits": commits, "repos": repos,
        "current_streak": cur, "longest_streak": best,
        "languages": langs, "updated": today.isoformat(), "series_is_counts": bool(TOKEN),
        "followers": followers, "following": following, "stars": stars,
        "demos": count_demos(nums.get("demos", 142)), "gigs": nums.get("gigs", 4),
        "platforms": nums.get("platforms", 7), "js_chapters": nums.get("js_chapters", 46),
    })
    nums["series28"] = [days.get((today - timedelta(days=27 - i)).isoformat(), 0) for i in range(28)]
    json.dump(nums, open(nums_path, "w"), indent=1)
    print("numbers:", nums)

    # featured repositories for the repositories card (real API data)
    try:
        repo_list = json.loads(fetch(f"https://api.github.com/users/{USER}/repos?per_page=100&sort=pushed"))
        featured = []
        for want in ["portfolio-demos", "dola-fashion-website", "sajidmahmud24k-ai"]:
            for rp in repo_list:
                if rp.get("name") == want:
                    featured.append({
                        "name": rp["name"],
                        "description": rp.get("description") or "",
                        "language": rp.get("language") or "HTML",
                        "stars": rp.get("stargazers_count", 0),
                        "forks": rp.get("forks_count", 0),
                        "pushed": (rp.get("pushed_at") or "")[:10],
                    })
                    break
        if featured:
            json.dump(featured, open(os.path.join(TOOLS, "repos.json"), "w"), indent=1)
            print("repos:", featured)
    except Exception as e:
        print("repos fetch failed, keeping previous repos.json:", e)

    # activity-data.json in the original format: cells [x, y, level], x=2+week*16, y=2+day*16 (Sun..Sat)
    first = min(date.fromisoformat(d) for d in days)
    start_sun = first - timedelta(days=(first.weekday() + 1) % 7)
    cells, weekly = [], []
    d = start_sun
    while d <= today:
        week_sum = 0
        for di in range(7):
            dd = d + timedelta(days=di)
            lv = levels.get(dd.isoformat(), 0)
            cells.append([2 + ((dd - start_sun).days // 7) * 16, 2 + di * 16, lv])
            week_sum += lv
        weekly.append(week_sum)
        d += timedelta(days=7)
    json.dump({"weekly": weekly, "cells": cells, "start": start_sun.isoformat()}, open(os.path.join(TOOLS, "activity-data.json"), "w"))

    demos, gigs, plats, js = nums["demos"], nums["gigs"], nums["platforms"], nums["js_chapters"]
    h, j, c = langs["HTML"], langs["JavaScript"], langs["CSS"]
    patch(os.path.join(TOOLS, "build.py"), [
        (r'>\d+ live demos<', f'>{demos} live demos<'),
        (r'\d+ live practice demos published', f'{demos} live practice demos published'),
        (r'what I have built  ·  \d+ demos by type', f'what I have built  ·  {demos} demos by type'),
        (r'strip=\[\("[^"]*","DEMOS"\),\("[^"]*","CONTRIB"\),\("[^"]*","COMMITS"\),\("[^"]*","REPOS"\),\("[^"]*","FOLLOWERS"\),\("[^"]*","STARS"\)\]',
         f'strip=[("{demos}","DEMOS"),("{total}","CONTRIB"),("{commits}","COMMITS"),("{repos}","REPOS"),("{followers}","FOLLOWERS"),("{stars}","STARS")]'),
        (r'nums=\[\("[^"]*","live practice demos"\),\("[^"]*","public repos"\),\("[^"]*","Fiverr gigs live"\),\("[^"]*","freelance platforms"\),\("[^"]*","JS chapters learning"\)\]',
         f'nums=[("{demos}","live practice demos"),("{repos}","public repos"),("{gigs}","Fiverr gigs live"),("{plats}","freelance platforms"),("{js}","JS chapters learning")]'),
        (r'items=\[\("[^"]*","Live Demos","all open on your phone",\d+\),\("[^"]*","Public Repos","code you can read",\d+\),\s*\("[^"]*","Fiverr Gigs","fixes · landing · portfolio",\d+\),\("[^"]*","JS Chapters","learning, chapter by chapter",\d+\)\]',
         f'items=[("{demos}","Live Demos","all open on your phone",5),("{repos}","Public Repos","code you can read",3),\n           ("{gigs}","Fiverr Gigs","fixes · landing · portfolio",2),("{js}","JS Chapters","learning, chapter by chapter",4)]'),
    ])
    first_contrib = min(d for d in days if days[d] > 0)
    fc = date.fromisoformat(first_contrib)
    patch(os.path.join(TOOLS, "build2.py"), [
        (r'rows=\[\("[^"]*","total contributions"\),\("[^"]*","current streak"\),\("[^"]*","longest streak"\)\]',
         f'rows=[("{total}","total contributions"),("{cur}","current streak"),("{best}","longest streak")]'),
        (r'\("HTML","[^"]*%",300,205,94', f'("HTML","{h}%",300,205,94'),
        (r'\("JavaScript","[^"]*%",545,165,66', f'("JavaScript","{j}%",545,165,66'),
        (r'\("CSS","[^"]*%",690,255,48', f'("CSS","{c}%",690,255,48'),
    ])
    # streak date labels: first contribution + today
    s2 = open(os.path.join(TOOLS, "build2.py")).read()
    _labs = iter([fc.strftime("%b %-d"), today.strftime("%b %-d")])
    s2 = re.sub(r'(text-anchor="end" font-family="\{MONO\}" font-size="11\.5" fill="\{t\["muted"\]\}">)[A-Z][a-z]{2} \d+(</text>\')',
                lambda m: m.group(1) + next(_labs, today.strftime("%b %-d")) + m.group(2), s2)
    open(os.path.join(TOOLS, "build2.py"), "w").write(s2)

    patch(os.path.join(TOOLS, "build7.py"), [
        (r'DONUT=\[\("HTML","#E34F26",\d+\),\("JavaScript","#E8C51C",\d+\),\("CSS","#1572B6",\d+\),\("Python","#3572A5",\d+\)\]',
         f'DONUT=[("HTML","#E34F26",{h}),("JavaScript","#E8C51C",{j}),("CSS","#1572B6",{c}),("Python","#3572A5",{langs.get("Python",0)})]'),
    ])

    patch(os.path.join(TOOLS, "build3.py"), [
        (r'\("Demos","\d+ live practice demos"\)', f'("Demos","{demos} live practice demos")'),
    ])

    patch(os.path.join(TOOLS, "build7.py"), [
        (r'"\d+ live practice demos, every one of them open on your phone\."', f'"{demos} live practice demos, every one of them open on your phone."'),
        (r'\("\d+ live demos",540\)', f'("{demos} live demos",540)'),
    ])

    patch(os.path.join(TOOLS, "build8.py"), [
        (r'\("demos","LIVE DEMOS","\d+"', f'("demos","LIVE DEMOS","{demos}"'),
    ])

    # README.md: alt texts + contact bullet carry the same numbers
    patch(os.path.join(os.path.dirname(TOOLS), "README.md"), [
        (r'alt="\d+ live demos"', f'alt="{demos} live demos"'),
        (r'Dhaka, \d+ live demos"', f'Dhaka, {demos} live demos"'),
        (r'What I have built — \d+ demos by type', f'What I have built — {demos} demos by type'),
        (r'Milestones — \d+ demos, \d+ repos, \d+ gigs, \d+ JS chapters',
         f'Milestones — {demos} demos, {repos} repos, {gigs} gigs, {js} JS chapters'),
        (r'- \d+ live demos:', f'- {demos} live demos:'),
        (r'All \d+ live demos', f'All {demos} live demos'),
    ])

    # activity.py: last 28 days ending today
    labels = []
    for i in (0, 8, 15, 22, 27):
        dd = today - timedelta(days=27 - i)
        labels.append((i, dd.strftime("%b %-d")))
    patch(os.path.join(TOOLS, "activity.py"), [
        (r'labels=\[.*\]', f'labels={labels}'),
    ])
    print("patched generators for", today.isoformat())

if __name__ == "__main__":
    main()
