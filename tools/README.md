# tools/ — profile card generators

These scripts draw the animated SVG cards shown on the profile
(`../README.md`). The cards themselves live in `../assets/`.

## How it runs

- **Daily, automatically:** `.github/workflows/update-profile.yml` runs
  `python3 tools/build_all.py` every day at 06:30 Dhaka time and commits
  only if a number changed.
- **By hand:** run `python3 tools/build_all.py` from the repo root.
  It fetches fresh numbers first, then runs every generator in order.

**Every `build*.py` here is still used** — `build_all.py` runs all of
them. None of them is an old leftover, so none should be deleted or
moved without also editing `build_all.py`.

## The scripts, in run order

| File | What it makes |
|---|---|
| `fetch_numbers.py` | Fetches real GitHub numbers; writes `numbers.json`, `activity-data.json`, `repos.json` |
| `build.py` | Main cards: hero portrait, about, stack, stats, projects (dark + light) |
| `build2.py` | Streak squares, language bubbles, socials, marquee |
| `build3.py` | HUD / terminal-style card |
| `build4.py` | "Work with me" card: price tiers + 4-step process |
| `build5.py` | Film strip of scrolling demo screenshots (uses `thumbs/`) |
| `build6.py` | Availability / call-to-action card |
| `build7.py` | About-me paragraph, language donut, certificate card, year heatmap |
| `build8.py` | Hire-me badges (Fiverr, Upwork, LinkedIn, Contra, …) |
| `build9.py` | Live-coding card (code types itself, preview builds beside it) |
| `build10.py` | Repositories card (featured repos, data from `repos.json`) |
| `activity.py` | Contribution activity card (data from `activity-data.json`) |
| `build_all.py` | Runs all of the above in order — the one command to use |

## The data files (inputs, not code)

| File | What it is |
|---|---|
| `numbers.json` | Latest fetched numbers (followers, demos, views…) — rewritten daily |
| `activity-data.json` | Contribution calendar cells — rewritten daily |
| `repos.json` | Featured-repo data — rewritten daily |
| `grid.json` | Precomputed pixel grid for the hero portrait |
| `halftone.json` | Halftone dot data for the portrait effect |
| `fonts.json` | Font data embedded into the SVG cards |
| `photo-b64.txt`, `photo-full-b64.txt`, `avatar-small-b64.txt` | Sajid's photo/avatar as base64 text, embedded into cards |
| `thumbs/*.b64` | Demo screenshots as base64 text, used by `build5.py` film strip |

Rule of thumb: `.py` = generator (edit with care), `.json` / `.txt` /
`.b64` = data the generators read. The daily workflow rewrites the
three "rewritten daily" JSON files, so hand edits to those will be
overwritten.
