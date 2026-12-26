# assets/ — profile cards (generated, do not hand-edit)

Every SVG here is drawn by a script in `../tools/` (see
`../tools/README.md`). To change a card, edit its generator and run
`python3 tools/build_all.py` — hand edits to these SVGs are
overwritten by the daily auto-update.

## Dark / light pairs

Almost every card exists twice:

- `name.svg` — dark-theme version
- `name-light.svg` — light-theme version

`../README.md` uses `<picture>` tags so GitHub shows the right one for
the visitor's theme. Both files of a pair are used; neither is a
duplicate.

Cards on the profile: `hero`, `about`, `aboutme`, `stack`, `stats`,
`streak`, `activity`, `heatmap`, `donut`, `hud`, `livecode`, `film`,
`work`, `cta`, `certified`, `milestones`, `projects`, `repos`,
`socials`, `footer`, and the hire-me badges `badge-demos`,
`badge-email`, `badge-fiverr`, `badge-freelancer`,
`badge-peopleperhour`, `badge-upwork`, `badge-contra`,
`badge-linkedin` (each with its `-light` pair).

## Not currently shown on the profile

- `banner.svg`, `hero-gold.svg`, `stack-gold.svg` — earlier gold-style
  card versions. Kept as design options; the profile README does not
  reference them. Safe to keep here; deleting them changes nothing
  visible, but they are the only copy of that style.

The 12 unused stats-card style options live separately in
`../variants/` (see `../variants/VARIANTS.md`).
