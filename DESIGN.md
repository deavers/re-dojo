# RE:DOJO Design Direction (Kurogane Dojo)

## Design Contract
- **Audience:** Offline reverse engineering learners, CTF players, and game-engine researchers.
- **Primary task:** Track progression across 29 tiers (`F-` to `SSS++`), search and check off Top 200 offline targets, and grade `.CT`/C++/Python artifacts on a deterministic 5-axis rubric.
- **Category default vs opposite vs RE:DOJO:** The default is a neon-green hacker dashboard with glowing bento tiles; the predictable opposite is a sterile white CRUD table. RE:DOJO instead pairs a calm, high-contrast disassembler workbench with a tactile rounded hanko rank stamp (`TIER`) and 5 curated low-glare themes.
- **Design Read:** Reading this as: Operate-mode reverse engineering training tracker and artifact evaluation workbench for offline RE learners, in a Kurogane Dojo visual language (softened 12px/8px/6px geometry, architectural 1px hairlines, and 5 curated themes with one locked accent per theme), dial `ENERGY 2 / RHYTHM 2 / MOTION 1`.

## Dial Settings
- **ENERGY 2 (Balanced):** Distinct martial-engineering identity anchored by the hanko rank seal and crisp ink contrast, without neon, glow halos, or decorative chrome.
- **RHYTHM 2 (Consistent with deliberate breaks):** Compact flat top bar, asymmetric 2-column progression band, single-row workspace tabs, and focused task surfaces below.
- **MOTION 1 (State feedback only):** 120-200ms transitions for hover, active states, progress bar updates, and dialog open/close. Full `prefers-reduced-motion: reduce` support.

## Curated Theme System (All WCAG AA Verified via `antislop-human/contrast-check.py`)
Each theme locks a single neutral grey family, one primary brand accent, and one semantic cleared green, plus `system` auto-switching (`sumi` in dark OS, `washi` in light OS):

1. **Sumi Dark (`sumi`, default dark):** Canvas `#111110`, surface `#1a1917`, inset `#0e0e0d`, border `#312e29`, strong border `#70695e`, ink `#f3efe8`, body `#d4cec3`, muted `#a19a8e`, vermilion accent `#e5634d` (filled CTA `#c53922` / `#ffffff`), cleared `#4ec08a`.
2. **Washi Light (`washi`, default light):** Canvas `#f4f0e8`, surface `#fcfaf5`, inset `#eae4d8`, border `#d2cab9`, strong border `#7d7567`, ink `#161512`, body `#2f2c27`, muted `#5c564c`, vermilion accent `#b8321d` (filled CTA `#b8321d` / `#ffffff`), cleared `#1a6f47`.
3. **Kuro OLED (`oled`):** Canvas `#060606`, surface `#111110`, inset `#090908`, border `#272521`, strong border `#666057`, ink `#f5f2ec`, body `#d8d3ca`, muted `#9f998e`, ember vermilion `#ec6d56` (filled CTA `#c43821` / `#ffffff`), cleared `#52c990`.
4. **Disassembler Slate (`slate`):** Canvas `#11151b`, surface `#191f27`, inset `#0d1116`, border `#2c3542`, strong border `#606c7c`, ink `#eef2f7`, body `#cbd3de`, muted `#97a3b4`, copper amber `#e5a043` (filled CTA `#e5a043` / `#11151b`), cleared `#4ec08a`.
5. **Warm Sepia (`sepia`):** Canvas `#181512`, surface `#221e19`, inset `#13100d`, border `#38322a`, strong border `#786e61`, ink `#efe7da`, body `#cfc5b5`, muted `#a59b8c`, terracotta ochre `#e39b47` (filled CTA `#e39b47` / `#181512`), cleared `#6dc48c`.

## Shape Lock & Typography
- **Radius scale (strict):** `6px` (`--radius-sm`), `8px` (`--radius-md`), `12px` (`--radius-lg`), `999px` (progress track only).
- **Fonts:** `Plus Jakarta Sans` (UI & headings, offline-safe system sans fallback) and `IBM Plex Mono` (tiers, offsets, opcodes, tabular metrics, system mono fallback).
- **Hygiene:** 0 decorative emojis in UI chrome, 0 em dashes, 0 decorative code banner comments, 0 inert controls, explicit empty/error states on all data views.
