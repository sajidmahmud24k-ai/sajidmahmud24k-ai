# START HERE — কোন repo-তে কী আছে / What is where

সহজ গাইড: Sajid-এর GitHub-এর প্রতিটা repo কী, কোন website, কোথায় কী file আছে।
A simple guide to every repository here: what it is, its live website, and where its files live.

Profile: https://github.com/sajidmahmud24k-ai

## সব repo এক নজরে / All repositories

| Repo | কী এটা / What it is | Live website |
| --- | --- | --- |
| `sajidmahmud24k-ai` | Profile page-এর repo। README-তে animated card, badge আর featured work। এটা কোনো website না, GitHub profile-এর সাজানো পেজ। | https://github.com/sajidmahmud24k-ai |
| `portfolio-demos` | 146টা ছোট practice demo একসাথে — landing page, portfolio, calculator, UI fix। প্রতিটা demo একটা করে folder। | https://sajidmahmud24k-ai.github.io/portfolio-demos/ |
| `dola-fashion-website` | Dola Fashion-এর landing page (demo version)। পর্দা খোলার intro video, collection, 6 steps, outlet আর map আছে। | https://sajidmahmud24k-ai.github.io/dola-fashion-website/ |
| `neonforge-game-portfolio` | EMBERFALL — কাল্পনিক game-এর cinematic announcement website। Practice/portfolio piece। | https://sajidmahmud24k-ai.github.io/neonforge-game-portfolio/ |
| `lumen-pictures-portfolio` | LUMEN PICTURES — কাল্পনিক film studio-র animated portfolio। Practice demo। | https://sajidmahmud24k-ai.github.io/lumen-pictures-portfolio/ |
| `24-frames-cinema-atlas` | 24 FRAMES — বিশ্ব সিনেমার ইতিহাসের animated atlas (1878–2026)। Practice/portfolio piece। | https://sajidmahmud24k-ai.github.io/24-frames-cinema-atlas/ |
| `modhumotitriptirdhakur` | Food shop-এর multi-page website concept। Practice concept — আসল দোকান না, client work না। | https://sajidmahmud24k-ai.github.io/modhumotitriptirdhakur/ |
| `proteinhub` | Fresh food / protein shop-এর multi-page website concept। Practice concept — আসল দোকান না, client work না। | https://sajidmahmud24k-ai.github.io/proteinhub/ |

## Archived repo মানে কী / Archived repositories

Archived মানে repo-টা বন্ধ করে রাখা — দেখা যায়, কিন্তু বদলানো যায় না। Delete করা হয়নি, পুরনো copy হিসেবে রাখা।

- `dola-fashion` — Dola-র আগের পুরনো copy। আসলটা হলো `dola-fashion-website`।
- `proteinhy` — খালি placeholder ছিল। আসলটা হলো `proteinhub`।

এই দুটোতে কাজ করার দরকার নেই।

## Branch মানে কী / Branches

Branch হলো একই repo-র আলাদা copy-র লাইন। সহজ নিয়ম: **`main` branch-ই আসল** — live website আসে `main` থেকে।

- প্রায় সব repo-তে live কাজ হয় `main` branch-এ।
- `sajidmahmud24k-ai` (profile repo)-তে আরেকটা branch আছে: `output` — এখানে contribution snake animation-এর ছবি থাকে, নিজে নিজে update হয়। হাত দেওয়ার দরকার নেই।
- `dola-fashion-website`-এ আরেকটা branch আছে: `backup-old-v4-2026-12-27` — পুরনো v4 version-এর backup copy। Live site এখান থেকে আসে না।

## File খোঁজার নিয়ম / How to find files

1. প্রতিটা repo-র প্রথম পেজেই `README.md` থাকে — ওখানে লেখা থাকে এটা কোন website, live link, আর কোন folder-এ কী আছে। আগে README পড়ো।
2. Website-এর মূল file সাধারণত `index.html`। ছবি/video থাকে `assets/` folder-এ।
3. `portfolio-demos`-এ folder-এর নামই live URL-এর শেষ অংশ। যেমন `electronics/` folder = `https://sajidmahmud24k-ai.github.io/portfolio-demos/electronics/`। তাই folder-এর নাম বদলালে link ভেঙে যাবে — নাম বদলিও না।
4. Profile repo (`sajidmahmud24k-ai`)-র ভেতরে:
   - `README.md` — profile পেজটা নিজে।
   - `assets/` — profile-এর animated SVG card আর badge ছবি।
   - `tools/` — card বানানোর Python script (`build.py` থেকে `build10.py` সবগুলোই প্রতিদিনের auto-update-এ লাগে)।
   - `variants/` — ব্যবহার না করা পুরনো design option, live profile-এ দেখা যায় না।
   - `.github/workflows/` — নিজে নিজে চলা কাজ: প্রতিদিন সকালে profile-এর সংখ্যা update, আর snake animation।
   - `START-HERE.md` — এই গাইডটাই।
5. কোনো file বুঝতে না পারলে delete কোরো না — আগে README দেখো, তারপর জিজ্ঞেস করো।

## Practice demo মানে কী / Practice demos

যেখানে "practice concept" লেখা, সেটা শেখার জন্য বানানো demo — আসল client-এর কাজ না, আসল দোকান/কোম্পানিও না। দাম, review, order — এগুলো demo-র সাজানো অংশ।
