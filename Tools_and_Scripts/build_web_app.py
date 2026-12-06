#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Builds docs/index.html using the Kurogane Dojo design system (DESIGN.md)."""

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
top200 = json.loads((ROOT / "data" / "top200_popular_games.json").read_text(encoding="utf-8"))
top200_json_str = json.dumps(top200, ensure_ascii=False)

dojo_ct = (ROOT / "Game_Hacking" / "Dojo_Labs_Reference.CT").read_text(encoding="utf-8")
pvz_ct = (ROOT / "Game_Hacking" / "PvZ.CT").read_text(encoding="utf-8")
ut99_ct = (ROOT / "Game_Hacking" / "UnrealTournament_UT99.CT").read_text(encoding="utf-8")
isaac_ct = (ROOT / "Game_Hacking" / "isaac-ng.CT").read_text(encoding="utf-8")
sor_ct = (ROOT / "Game_Hacking" / "StreetsOfRogue_v98.CT").read_text(encoding="utf-8")
dll_cpp = (ROOT / "Tools_and_Scripts" / "03_Internal_DLL_Skeleton" / "dllmain_internal_hook.cpp").read_text(encoding="utf-8")
z3_py = (ROOT / "Tools_and_Scripts" / "04_Python_RE_Toolkit" / "crackme_solvers_and_z3_lab.py").read_text(encoding="utf-8")

sample_artifacts = {
    "Dojo_Labs_Reference.CT": dojo_ct,
    "PvZ.CT": pvz_ct,
    "UnrealTournament_UT99.CT": ut99_ct,
    "isaac-ng.CT": isaac_ct,
    "StreetsOfRogue_v98.CT": sor_ct,
    "dllmain_internal_hook.cpp": dll_cpp,
    "crackme_solvers_and_z3_lab.py": z3_py,
}
samples_json_str = json.dumps(sample_artifacts, ensure_ascii=False)

html = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <meta name="description" content="RE:DOJO: Reverse engineering and offline game hacking RPG progression workbench (Tier F- to SSS++), Top 200 targets, and 5-axis artifact grader." />
  <meta name="color-scheme" content="light dark" />
  <script>
    (function () {{
      try {{
        var saved = localStorage.getItem("re_dojo_theme");
        var valid = ["sumi", "washi", "oled", "slate", "sepia"];
        if (valid.indexOf(saved) !== -1) {{
          document.documentElement.setAttribute("data-theme", saved);
          document.querySelector('meta[name="color-scheme"]').content = saved === "washi" ? "light" : "dark";
        }}
      }} catch (e) {{}}
    }})();
  </script>
  <title>RE:DOJO | Reverse Engineering &amp; Offline Game Hacking RPG</title>
  <link rel="icon" href="data:image/svg+xml,<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'><rect x='4' y='4' width='56' height='56' rx='12' fill='%23111110' stroke='%23e25840' stroke-width='4'/><text x='32' y='42' text-anchor='middle' fill='%23f3efe8' font-family='monospace' font-weight='700' font-size='26'>RE</text></svg>" />
  <link rel="preconnect" href="https://fonts.googleapis.com" />
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
  <link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=IBM+Plex+Mono:wght@400;500;600;700&family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap" />
  <style>
    /* Theme tokens: Washi Light default, with Sumi Dark, Kuro OLED, Disassembler Slate, and Warm Sepia overrides. */
    :root {{
      color-scheme: light dark;
      --bg: #f4f0e8;
      --surface: #fcfaf5;
      --surface-inset: #eae4d8;
      --surface-hover: #efe9dd;
      --border: #d2cab9;
      --border-strong: #7d7567;
      --ink: #161512;
      --ink-body: #2f2c27;
      --ink-muted: #5c564c;
      --accent: #b8321d;
      --accent-fill: #b8321d;
      --accent-ink: #ffffff;
      --accent-soft: rgba(184, 50, 29, 0.10);
      --accent-border: rgba(184, 50, 29, 0.36);
      --ok: #1a6f47;
      --ok-soft: rgba(26, 111, 71, 0.10);
      --ok-border: rgba(26, 111, 71, 0.36);
      --err: #a82419;
      --err-soft: rgba(168, 36, 25, 0.10);
      --shadow-overlay: 0 20px 48px rgba(17, 17, 16, 0.22);
      --radius-lg: 12px;
      --radius-md: 8px;
      --radius-sm: 6px;
      --font-sans: 'Plus Jakarta Sans', 'Segoe UI', system-ui, -apple-system, sans-serif;
      --font-mono: 'IBM Plex Mono', 'Cascadia Mono', 'Consolas', monospace;
    }}

    @media (prefers-color-scheme: dark) {{
      :root:not([data-theme]) {{
        --bg: #111110;
        --surface: #1a1917;
        --surface-inset: #0e0e0d;
        --surface-hover: #24221f;
        --border: #312e29;
        --border-strong: #70695e;
        --ink: #f3efe8;
        --ink-body: #d4cec3;
        --ink-muted: #a19a8e;
        --accent: #e5634d;
        --accent-fill: #c53922;
        --accent-ink: #ffffff;
        --accent-soft: rgba(229, 99, 77, 0.14);
        --accent-border: rgba(229, 99, 77, 0.42);
        --ok: #4ec08a;
        --ok-soft: rgba(78, 192, 138, 0.13);
        --ok-border: rgba(78, 192, 138, 0.38);
        --err: #ef7462;
        --err-soft: rgba(239, 116, 98, 0.14);
        --shadow-overlay: 0 24px 64px rgba(0, 0, 0, 0.65);
      }}
    }}

    :root[data-theme="sumi"] {{
      color-scheme: dark;
      --bg: #111110;
      --surface: #1a1917;
      --surface-inset: #0e0e0d;
      --surface-hover: #24221f;
      --border: #312e29;
      --border-strong: #70695e;
      --ink: #f3efe8;
      --ink-body: #d4cec3;
      --ink-muted: #a19a8e;
      --accent: #e5634d;
      --accent-fill: #c53922;
      --accent-ink: #ffffff;
      --accent-soft: rgba(229, 99, 77, 0.14);
      --accent-border: rgba(229, 99, 77, 0.42);
      --ok: #4ec08a;
      --ok-soft: rgba(78, 192, 138, 0.13);
      --ok-border: rgba(78, 192, 138, 0.38);
      --err: #ef7462;
      --err-soft: rgba(239, 116, 98, 0.14);
      --shadow-overlay: 0 24px 64px rgba(0, 0, 0, 0.65);
    }}

    :root[data-theme="washi"] {{
      color-scheme: light;
    }}

    :root[data-theme="oled"] {{
      color-scheme: dark;
      --bg: #060606;
      --surface: #111110;
      --surface-inset: #090908;
      --surface-hover: #1c1b19;
      --border: #272521;
      --border-strong: #666057;
      --ink: #f5f2ec;
      --ink-body: #d8d3ca;
      --ink-muted: #9f998e;
      --accent: #ec6d56;
      --accent-fill: #c43821;
      --accent-ink: #ffffff;
      --accent-soft: rgba(236, 109, 86, 0.15);
      --accent-border: rgba(236, 109, 86, 0.44);
      --ok: #52c990;
      --ok-soft: rgba(82, 201, 144, 0.13);
      --ok-border: rgba(82, 201, 144, 0.40);
      --err: #f27a68;
      --err-soft: rgba(242, 122, 104, 0.15);
      --shadow-overlay: 0 24px 64px rgba(0, 0, 0, 0.85);
    }}

    :root[data-theme="slate"] {{
      color-scheme: dark;
      --bg: #11151b;
      --surface: #191f27;
      --surface-inset: #0d1116;
      --surface-hover: #222a35;
      --border: #2c3542;
      --border-strong: #606c7c;
      --ink: #eef2f7;
      --ink-body: #cbd3de;
      --ink-muted: #97a3b4;
      --accent: #e5a043;
      --accent-fill: #e5a043;
      --accent-ink: #11151b;
      --accent-soft: rgba(229, 160, 67, 0.14);
      --accent-border: rgba(229, 160, 67, 0.42);
      --ok: #4ec08a;
      --ok-soft: rgba(78, 192, 138, 0.13);
      --ok-border: rgba(78, 192, 138, 0.38);
      --err: #f07b6b;
      --err-soft: rgba(240, 123, 107, 0.14);
      --shadow-overlay: 0 24px 64px rgba(5, 8, 12, 0.72);
    }}

    :root[data-theme="sepia"] {{
      color-scheme: dark;
      --bg: #181512;
      --surface: #221e19;
      --surface-inset: #13100d;
      --surface-hover: #2c2720;
      --border: #38322a;
      --border-strong: #786e61;
      --ink: #efe7da;
      --ink-body: #cfc5b5;
      --ink-muted: #a59b8c;
      --accent: #e39b47;
      --accent-fill: #e39b47;
      --accent-ink: #181512;
      --accent-soft: rgba(227, 155, 71, 0.14);
      --accent-border: rgba(227, 155, 71, 0.42);
      --ok: #6dc48c;
      --ok-soft: rgba(109, 196, 140, 0.13);
      --ok-border: rgba(109, 196, 140, 0.38);
      --err: #ee7c68;
      --err-soft: rgba(238, 124, 104, 0.14);
      --shadow-overlay: 0 24px 64px rgba(10, 8, 6, 0.70);
    }}

    /* Base layout and browser surface theming. */
    *, *::before, *::after {{ box-sizing: border-box; margin: 0; padding: 0; }}
    html {{
      font-size: 16px;
      scroll-behavior: smooth;
      scrollbar-color: var(--border-strong) var(--bg);
      scrollbar-width: thin;
    }}
    body {{
      font-family: var(--font-sans);
      background-color: var(--bg);
      color: var(--ink-body);
      min-height: 100vh;
      line-height: 1.55;
      caret-color: var(--accent);
      accent-color: var(--accent-fill);
      -webkit-font-smoothing: antialiased;
    }}
    ::selection {{
      background: var(--accent-soft);
      color: var(--ink);
    }}

    /* Accessibility & Pointer Semantics */
    [hidden] {{ display: none !important; }}
    a[href], button:not(:disabled), summary, select:not(:disabled),
    label[for], label:has(input[type="checkbox"]), input[type="checkbox"]:not(:disabled),
    [role="tab"], [role="button"] {{
      cursor: pointer;
    }}
    button:disabled, input:disabled, select:disabled {{
      cursor: not-allowed;
      opacity: 0.55;
    }}
    :focus-visible {{
      outline: 2px solid var(--accent);
      outline-offset: 2px;
    }}
    .sr-only {{
      position: absolute;
      width: 1px;
      height: 1px;
      padding: 0;
      margin: -1px;
      overflow: hidden;
      clip: rect(0, 0, 0, 0);
      white-space: nowrap;
      border: 0;
    }}
    .skip-link {{
      position: absolute;
      top: -120px;
      left: 16px;
      z-index: 9999;
      background: var(--accent-fill);
      color: var(--accent-ink);
      padding: 10px 16px;
      border-radius: var(--radius-md);
      font-weight: 600;
      text-decoration: none;
    }}
    .skip-link:focus {{ top: 12px; }}

    .num {{ font-variant-numeric: tabular-nums; }}
    .mono {{ font-family: var(--font-mono); font-variant-numeric: tabular-nums; }}

    .shell {{
      max-width: 1240px;
      margin: 0 auto;
      padding: 0 20px 64px;
    }}

    /* Top navigation bar. */
    .topbar {{
      border-bottom: 1px solid var(--border);
      background: var(--surface);
      margin-bottom: 24px;
    }}
    .topbar-inner {{
      max-width: 1240px;
      margin: 0 auto;
      padding: 14px 20px;
      display: flex;
      flex-wrap: wrap;
      align-items: center;
      justify-content: space-between;
      gap: 12px;
    }}
    .brand {{
      display: flex;
      align-items: center;
      gap: 12px;
      min-width: 0;
    }}
    .brand-seal {{
      font-family: var(--font-mono);
      font-size: 0.78rem;
      font-weight: 700;
      letter-spacing: 0.04em;
      color: var(--accent);
      border: 1.5px solid var(--accent);
      background: var(--accent-soft);
      padding: 4px 9px;
      border-radius: var(--radius-sm);
      white-space: nowrap;
    }}
    .brand-text h1 {{
      font-size: 1.05rem;
      font-weight: 700;
      color: var(--ink);
      letter-spacing: -0.02em;
      line-height: 1.25;
    }}
    .brand-sub {{
      font-size: 0.78rem;
      color: var(--ink-muted);
      display: block;
    }}
    .topbar-actions {{
      display: flex;
      align-items: center;
      gap: 8px;
      flex-wrap: wrap;
    }}
    .save-indicator {{
      font-size: 0.78rem;
      color: var(--ink-muted);
      font-family: var(--font-mono);
      padding-right: 6px;
    }}
    .icon-btn {{
      display: inline-flex;
      align-items: center;
      gap: 8px;
      min-height: 40px;
      padding: 0 12px;
      border-radius: var(--radius-md);
      border: 1px solid var(--border-strong);
      background: var(--surface-inset);
      color: var(--ink);
      font-family: inherit;
      font-size: 0.82rem;
      font-weight: 600;
      transition: background-color 150ms ease, border-color 150ms ease;
    }}
    .icon-btn:hover {{
      background: var(--surface-hover);
      border-color: var(--accent);
    }}
    .icon-btn:active {{
      transform: translateY(1px);
    }}
    .icon-btn kbd {{
      font-family: var(--font-mono);
      font-size: 0.72rem;
      font-weight: 500;
      padding: 2px 6px;
      border-radius: var(--radius-sm);
      background: var(--surface);
      border: 1px solid var(--border);
      color: var(--ink-muted);
    }}
    .icon-svg {{
      width: 16px;
      height: 16px;
      flex-shrink: 0;
      stroke: currentColor;
      fill: none;
      stroke-width: 1.75;
      stroke-linecap: round;
      stroke-linejoin: round;
    }}
    .theme-select {{
      height: 40px;
      padding: 8px 12px;
      line-height: 1.25;
      border-radius: var(--radius-md);
      border: 1px solid var(--border-strong);
      background: var(--surface-inset);
      color: var(--ink);
      font-family: inherit;
      font-size: 0.82rem;
      font-weight: 600;
      transition: background-color 150ms ease, border-color 150ms ease;
    }}
    .theme-select:hover {{
      background: var(--surface-hover);
      border-color: var(--accent);
    }}
    .theme-cards {{
      display: grid;
      grid-template-columns: repeat(auto-fit, minmax(150px, 1fr));
      gap: 8px;
      margin-top: 12px;
    }}
    .theme-card-btn {{
      display: flex;
      align-items: center;
      gap: 10px;
      min-height: 44px;
      padding: 8px 12px;
      border-radius: var(--radius-md);
      border: 1px solid var(--border-strong);
      background: var(--surface);
      color: var(--ink);
      font-family: inherit;
      font-size: 0.82rem;
      font-weight: 600;
      text-align: left;
      transition: border-color 150ms ease, background-color 150ms ease;
    }}
    .theme-card-btn:hover {{
      border-color: var(--accent);
      background: var(--surface-hover);
    }}
    .theme-card-btn[aria-pressed="true"] {{
      border-color: var(--accent);
      background: var(--accent-soft);
      color: var(--ink);
    }}
    .theme-swatch {{
      width: 22px;
      height: 22px;
      flex-shrink: 0;
      border-radius: var(--radius-sm);
      border: 1px solid var(--border-strong);
      display: inline-flex;
      overflow: hidden;
    }}
    .theme-swatch > span {{
      width: 50%;
      height: 100%;
      display: block;
    }}

    /* Asymmetric 2-column progression surface. */
    .progression-panel {{
      background: var(--surface);
      border: 1px solid var(--border);
      border-radius: var(--radius-lg);
      display: grid;
      grid-template-columns: 1.35fr 1fr;
      margin-bottom: 24px;
    }}
    .prog-main {{
      padding: 22px 24px;
      display: flex;
      flex-direction: column;
      justify-content: space-between;
      gap: 18px;
      border-right: 1px solid var(--border);
    }}
    .prog-identity {{
      display: flex;
      align-items: flex-start;
      gap: 16px;
      flex-wrap: wrap;
    }}
    /* Hanko Rank Stamp: Kurogane Dojo Identity Motif */
    .hanko-stamp {{
      width: 68px;
      height: 68px;
      flex-shrink: 0;
      border-radius: var(--radius-md);
      border: 2px solid var(--accent);
      box-shadow: inset 0 0 0 3px var(--surface), inset 0 0 0 4px var(--accent-border);
      background: var(--accent-soft);
      display: flex;
      flex-direction: column;
      align-items: center;
      justify-content: center;
      font-family: var(--font-mono);
    }}
    .hanko-label {{
      font-size: 0.62rem;
      font-weight: 600;
      letter-spacing: 0.08em;
      color: var(--accent);
      text-transform: uppercase;
      line-height: 1;
    }}
    .hanko-code {{
      font-size: 1.35rem;
      font-weight: 700;
      color: var(--ink);
      line-height: 1.2;
      margin-top: 2px;
    }}
    .hanko-code.is-wide {{
      font-size: 0.96rem;
      letter-spacing: -0.03em;
    }}
    .handle-block {{
      flex: 1;
      min-width: 200px;
    }}
    .handle-label {{
      display: block;
      font-size: 0.74rem;
      font-weight: 600;
      color: var(--ink-muted);
      margin-bottom: 4px;
    }}
    .handle-input {{
      width: 100%;
      max-width: 260px;
      min-height: 38px;
      padding: 6px 10px;
      border-radius: var(--radius-md);
      border: 1px solid var(--border-strong);
      background: var(--surface-inset);
      color: var(--ink);
      font-family: inherit;
      font-size: 1rem;
      font-weight: 700;
      transition: border-color 150ms ease;
    }}
    .handle-input:focus {{ border-color: var(--accent); }}
    .rank-title {{
      margin-top: 6px;
      font-size: 0.88rem;
      font-weight: 600;
      color: var(--ink);
    }}
    .rank-title span {{ color: var(--accent); }}

    .meter-block {{
      display: flex;
      flex-direction: column;
      gap: 8px;
    }}
    .meter-meta {{
      display: flex;
      justify-content: space-between;
      align-items: baseline;
      flex-wrap: wrap;
      gap: 8px;
      font-size: 0.84rem;
      color: var(--ink-muted);
    }}
    .meter-meta strong {{
      color: var(--ink);
      font-family: var(--font-mono);
      font-weight: 600;
    }}
    .meter-exp {{ color: var(--accent) !important; }}
    .progress-track {{
      width: 100%;
      height: 8px;
      border-radius: 999px;
      background: var(--surface-inset);
      border: 1px solid var(--border);
      overflow: hidden;
    }}
    .progress-fill {{
      height: 100%;
      width: 0%;
      background: var(--accent-fill);
      border-radius: 999px;
      transition: width 220ms ease;
    }}
    .trial-row {{
      display: flex;
      justify-content: space-between;
      align-items: center;
      flex-wrap: wrap;
      gap: 8px;
      font-size: 0.82rem;
      color: var(--ink-muted);
    }}
    .trial-pips {{
      display: inline-flex;
      align-items: center;
      gap: 6px;
      font-family: var(--font-mono);
      font-weight: 600;
      color: var(--ink);
    }}
    .pip {{
      width: 16px;
      height: 6px;
      border-radius: var(--radius-sm);
      background: var(--surface-inset);
      border: 1px solid var(--border-strong);
    }}
    .pip.filled {{
      background: var(--ok);
      border-color: var(--ok);
    }}

    .stat-strip {{
      display: grid;
      grid-template-columns: repeat(3, 1fr);
      border-top: 1px solid var(--border);
      padding-top: 14px;
      gap: 12px;
    }}
    .stat-cell {{
      display: flex;
      flex-direction: column;
      gap: 2px;
    }}
    .stat-cell + .stat-cell {{
      border-left: 1px solid var(--border);
      padding-left: 14px;
    }}
    .stat-val {{
      font-family: var(--font-mono);
      font-size: 1.02rem;
      font-weight: 700;
      color: var(--ink);
      font-variant-numeric: tabular-nums;
    }}
    .stat-lbl {{
      font-size: 0.76rem;
      color: var(--ink-muted);
    }}

    .prog-side {{
      padding: 20px 22px;
      display: flex;
      flex-direction: column;
      gap: 14px;
      background: var(--surface);
    }}
    .side-head {{
      display: flex;
      justify-content: space-between;
      align-items: center;
      gap: 8px;
    }}
    .side-title {{
      font-size: 0.82rem;
      font-weight: 700;
      color: var(--ink);
      letter-spacing: -0.01em;
    }}
    .side-switch {{
      display: inline-flex;
      background: var(--surface-inset);
      border: 1px solid var(--border);
      border-radius: var(--radius-md);
      padding: 2px;
      gap: 2px;
    }}
    .side-switch button {{
      border: none;
      background: transparent;
      color: var(--ink-muted);
      font-family: inherit;
      font-size: 0.76rem;
      font-weight: 600;
      padding: 5px 10px;
      border-radius: var(--radius-sm);
      min-height: 30px;
      white-space: nowrap;
      transition: background-color 150ms ease, color 150ms ease;
    }}
    .side-switch button[aria-pressed="true"] {{
      background: var(--surface);
      color: var(--ink);
      box-shadow: 0 1px 2px rgba(0, 0, 0, 0.08);
    }}
    .skill-list {{
      list-style: none;
      display: grid;
      grid-template-columns: 1fr 1fr;
      gap: 6px;
    }}
    .skill-item {{
      display: flex;
      align-items: center;
      gap: 7px;
      font-size: 0.78rem;
      color: var(--ink-muted);
      padding: 6px 8px;
      border-radius: var(--radius-sm);
      border: 1px solid var(--border);
      background: var(--surface-inset);
    }}
    .skill-item.unlocked,
    .skill-item.unlocked span {{
      color: var(--ink);
    }}
    .skill-item.unlocked {{
      border-color: var(--ok-border);
      background: var(--ok-soft);
      font-weight: 500;
    }}
    .skill-dot {{
      width: 14px;
      height: 14px;
      flex-shrink: 0;
      color: var(--ink-muted);
    }}
    .skill-item.unlocked .skill-dot {{ color: var(--ok); }}

    .radar-box {{
      display: flex;
      align-items: center;
      justify-content: center;
      padding: 4px 0;
    }}
    .radar-box[hidden], .skill-list[hidden] {{ display: none; }}

    /* Single-row scrollable workspace tabs with border indicator for Forced Colors Mode. */
    .tabs-nav {{
      border-bottom: 1px solid var(--border);
      margin-bottom: 20px;
    }}
    .tabs-list {{
      display: flex;
      gap: 4px;
      padding: 3px 2px 0;
      overflow-x: auto;
      white-space: nowrap;
      scrollbar-width: none;
      -webkit-overflow-scrolling: touch;
      scroll-snap-type: inline proximity;
    }}
    .tabs-list::-webkit-scrollbar {{ display: none; }}
    .tab-btn {{
      position: relative;
      flex: none;
      scroll-snap-align: start;
      background: transparent;
      border: none;
      color: var(--ink-muted);
      font-family: inherit;
      font-size: 0.88rem;
      font-weight: 600;
      min-height: 44px;
      padding: 10px 14px;
      border-radius: var(--radius-md) var(--radius-md) 0 0;
      transition: color 150ms ease, background-color 150ms ease;
    }}
    .tab-btn:hover {{
      color: var(--ink);
      background: var(--surface-hover);
    }}
    .tab-btn[aria-selected="true"] {{
      color: var(--ink);
    }}
    .tab-btn[aria-selected="true"]::after {{
      content: "";
      position: absolute;
      inset: auto 8px 0 8px;
      border-block-end: 2.5px solid var(--accent);
    }}

    .tab-panel[hidden] {{ display: none; }}
    .panel-inner {{ display: block; }}

    /* Filter toolbars, engine chips, and tier cards. */
    .toolbar {{
      display: flex;
      flex-wrap: wrap;
      gap: 10px;
      align-items: center;
      background: var(--surface);
      border: 1px solid var(--border);
      border-radius: var(--radius-lg);
      padding: 12px 14px;
      margin-bottom: 16px;
    }}
    .field-input, .field-select {{
      min-height: 42px;
      padding: 8px 12px;
      border-radius: var(--radius-md);
      border: 1px solid var(--border-strong);
      background: var(--surface-inset);
      color: var(--ink);
      font-family: inherit;
      font-size: 0.88rem;
      transition: border-color 150ms ease;
    }}
    .field-input:focus, .field-select:focus {{ border-color: var(--accent); }}
    .toolbar .field-input {{ flex: 1 1 240px; min-width: 0; }}
    .toolbar .field-select {{ flex: 0 1 auto; max-width: 100%; }}
    .result-count {{
      font-family: var(--font-mono);
      font-size: 0.78rem;
      color: var(--ink-muted);
      margin-left: auto;
      white-space: nowrap;
    }}

    .chip-row {{
      display: flex;
      flex-wrap: wrap;
      gap: 6px;
      margin-bottom: 14px;
      align-items: center;
    }}
    .chip-label {{
      font-size: 0.78rem;
      color: var(--ink-muted);
      font-weight: 600;
      margin-right: 4px;
    }}
    .chip-btn {{
      min-height: 36px;
      padding: 6px 11px;
      border-radius: var(--radius-md);
      border: 1px solid var(--border-strong);
      background: var(--surface-inset);
      color: var(--ink-body);
      font-family: inherit;
      font-size: 0.8rem;
      font-weight: 600;
      transition: background-color 150ms ease, border-color 150ms ease, color 150ms ease;
    }}
    .chip-btn:hover {{ border-color: var(--accent); color: var(--ink); }}
    .chip-btn[aria-pressed="true"] {{
      background: var(--accent-soft);
      border-color: var(--accent);
      color: var(--accent);
    }}

    /* Tier Cards */
    .tier-card {{
      background: var(--surface);
      border: 1px solid var(--border);
      border-radius: var(--radius-lg);
      margin-bottom: 14px;
      overflow: hidden;
    }}
    .tier-card.deferred-tier {{
      content-visibility: auto;
      contain-intrinsic-size: auto none auto 220px;
    }}
    .tier-card.cleared {{
      border-color: var(--ok-border);
    }}
    .tier-header {{
      display: flex;
      flex-wrap: wrap;
      justify-content: space-between;
      align-items: center;
      gap: 10px;
      padding: 14px 18px;
      border-bottom: 1px solid var(--border);
      background: var(--surface);
    }}
    .tier-title-group {{
      display: flex;
      flex-wrap: wrap;
      align-items: center;
      gap: 10px;
    }}
    .tier-code {{
      font-family: var(--font-mono);
      font-size: 0.82rem;
      font-weight: 700;
      padding: 3px 9px;
      border-radius: var(--radius-sm);
      background: var(--surface-inset);
      border: 1px solid var(--border-strong);
      color: var(--ink);
    }}
    .tier-card.cleared .tier-code {{
      background: var(--ok-soft);
      border-color: var(--ok-border);
      color: var(--ok);
    }}
    .tier-name {{
      font-size: 0.96rem;
      font-weight: 700;
      color: var(--ink);
    }}
    .tier-meta {{
      font-size: 0.8rem;
      color: var(--ink-muted);
      font-family: var(--font-mono);
    }}
    .tier-status {{
      display: inline-flex;
      align-items: center;
      gap: 6px;
      font-family: var(--font-mono);
      font-size: 0.78rem;
      font-weight: 600;
      padding: 4px 10px;
      border-radius: var(--radius-sm);
      background: var(--surface-inset);
      border: 1px solid var(--border);
      color: var(--ink-muted);
    }}
    .tier-status.is-cleared {{
      background: var(--ok-soft);
      border-color: var(--ok-border);
      color: var(--ok);
    }}

    .quest-list {{ list-style: none; }}
    .quest-li + .quest-li {{ border-top: 1px solid var(--border); }}
    .quest-row {{
      display: flex;
      align-items: flex-start;
      gap: 12px;
      min-height: 46px;
      padding: 11px 18px;
      background: transparent;
      transition: background-color 140ms ease;
    }}
    .quest-row:hover {{ background: var(--surface-hover); }}
    .quest-row.done {{ background: var(--ok-soft); }}
    .quest-row input[type="checkbox"] {{
      width: 18px;
      height: 18px;
      margin-top: 2px;
      flex-shrink: 0;
    }}
    .q-cat {{
      font-family: var(--font-mono);
      font-size: 0.72rem;
      font-weight: 600;
      padding: 2px 7px;
      border-radius: var(--radius-sm);
      border: 1px solid var(--border-strong);
      background: var(--surface-inset);
      color: var(--ink-muted);
      white-space: nowrap;
      flex-shrink: 0;
      margin-top: 1px;
    }}
    .q-cat.cat-dojo {{
      border-color: var(--accent-border);
      background: var(--accent-soft);
      color: var(--accent);
    }}
    .q-text {{
      flex: 1;
      font-size: 0.89rem;
      color: var(--ink);
      min-width: 0;
    }}
    .quest-row.done .q-text {{
      color: var(--ink-body);
    }}

    /* Shared panel cards, buttons, and empty/error states. */
    .surface-card {{
      background: var(--surface);
      border: 1px solid var(--border);
      border-radius: var(--radius-lg);
      padding: 22px 24px;
      margin-bottom: 18px;
    }}
    .surface-card h2 {{
      font-size: 1.15rem;
      font-weight: 700;
      color: var(--ink);
      letter-spacing: -0.02em;
      margin-bottom: 6px;
    }}
    .surface-card h3 {{
      font-size: 0.96rem;
      font-weight: 700;
      color: var(--ink);
      margin: 22px 0 10px;
    }}
    .prose {{
      max-width: 68ch;
      font-size: 0.9rem;
      color: var(--ink-muted);
      margin-bottom: 16px;
    }}
    .btn {{
      display: inline-flex;
      align-items: center;
      justify-content: center;
      gap: 7px;
      min-height: 42px;
      padding: 8px 16px;
      border-radius: var(--radius-md);
      font-family: inherit;
      font-size: 0.85rem;
      font-weight: 600;
      border: 1px solid transparent;
      transition: background-color 150ms ease, border-color 150ms ease, filter 150ms ease;
    }}
    .btn:active:not(:disabled) {{ transform: translateY(1px); }}
    .btn-primary {{
      background: var(--accent-fill);
      color: var(--accent-ink);
      border-color: var(--accent-fill);
    }}
    .btn-primary:hover:not(:disabled) {{ filter: brightness(1.08); }}
    .btn-secondary {{
      background: var(--surface-inset);
      color: var(--ink);
      border-color: var(--border-strong);
    }}
    .btn-secondary:hover:not(:disabled) {{
      background: var(--surface-hover);
      border-color: var(--accent);
    }}
    .btn-sm {{
      min-height: 36px;
      padding: 6px 12px;
      font-size: 0.8rem;
    }}

    .empty-state {{
      background: var(--surface);
      border: 1px dashed var(--border-strong);
      border-radius: var(--radius-lg);
      padding: 32px 20px;
      text-align: center;
      display: flex;
      flex-direction: column;
      align-items: center;
      gap: 10px;
    }}
    .empty-state h3 {{
      margin: 0;
      font-size: 0.98rem;
      color: var(--ink);
    }}
    .empty-state p {{
      font-size: 0.86rem;
      color: var(--ink-muted);
      max-width: 48ch;
    }}
    .inline-alert {{
      display: flex;
      align-items: flex-start;
      gap: 10px;
      padding: 12px 14px;
      border-radius: var(--radius-md);
      border: 1px solid var(--err);
      background: var(--err-soft);
      color: var(--ink);
      font-size: 0.86rem;
      margin-top: 12px;
    }}
    .inline-alert[hidden] {{ display: none; }}

    /* Responsive container-query tables with sticky headers. */
    .table-wrapper {{
      container-type: inline-size;
      overflow: auto;
      max-inline-size: 100%;
      max-block-size: min(640px, 72vh);
      border: 1px solid var(--border);
      border-radius: var(--radius-lg);
      background: var(--surface-inset);
    }}
    .table-wrapper table {{
      width: 100%;
      border-collapse: separate;
      border-spacing: 0;
      font-size: 0.86rem;
    }}
    .table-wrapper th, .table-wrapper td {{
      padding: 10px 12px;
      border-bottom: 1px solid var(--border);
      text-align: start;
      vertical-align: top;
    }}
    .table-wrapper thead {{
      position: sticky;
      inset-block-start: 0;
      z-index: 2;
    }}
    .table-wrapper thead th {{
      background: var(--surface);
      color: var(--ink);
      font-weight: 700;
      font-size: 0.8rem;
      border-bottom: 1px solid var(--border-strong);
      white-space: nowrap;
    }}
    .table-wrapper tbody th {{
      font-weight: 600;
      color: var(--ink);
      background: transparent;
    }}
    .table-wrapper tbody tr {{
      background: var(--surface);
      transition: background-color 120ms ease;
    }}
    .table-wrapper tbody tr:hover {{ background: var(--surface-hover); }}
    .table-wrapper tbody tr.row-done {{ background: var(--ok-soft); }}
    .table-wrapper tbody tr:last-child td,
    .table-wrapper tbody tr:last-child th {{ border-bottom: none; }}

    @container (width < 640px) {{
      .table-wrapper thead {{ display: none; }}
      .table-wrapper table, .table-wrapper tbody {{ display: block; }}
      .table-wrapper tr {{
        display: grid;
        gap: 4px;
        padding: 12px 14px;
        border-bottom: 1px solid var(--border);
      }}
      .table-wrapper td, .table-wrapper tbody th {{
        display: block;
        padding: 2px 0;
        border: none;
      }}
      .table-wrapper td::before {{
        font-family: var(--font-mono);
        font-size: 0.74rem;
        font-weight: 600;
        color: var(--ink-muted);
      }}
      .top200-wrapper td:nth-child(1)::before {{ content: "Done: "; }}
      .top200-wrapper td:nth-child(2)::before {{ content: "Rank: "; }}
      .top200-wrapper td:nth-child(4)::before {{ content: "Engine: "; }}
      .top200-wrapper td:nth-child(5)::before {{ content: "Tier: "; }}
      .top200-wrapper td:nth-child(6)::before {{ content: "Difficulty: "; }}
      .top200-wrapper td:nth-child(7)::before {{ content: "Targets: "; }}
    }}

    /* Artifact grader and 5-axis rubric calculator layouts. */
    .drop-zone {{
      border: 1.5px dashed var(--border-strong);
      border-radius: var(--radius-lg);
      padding: 14px 16px;
      margin-bottom: 16px;
      background: var(--surface-inset);
      display: flex;
      flex-direction: column;
      gap: 12px;
      transition: border-color 150ms ease, background-color 150ms ease;
    }}
    .drop-zone.dragover {{
      border-color: var(--accent);
      background: var(--accent-soft);
    }}
    .drop-row {{
      display: flex;
      flex-wrap: wrap;
      align-items: center;
      justify-content: space-between;
      gap: 10px;
    }}
    .sample-row {{
      display: flex;
      flex-wrap: wrap;
      gap: 6px;
      align-items: center;
    }}
    .grader-grid {{
      display: grid;
      grid-template-columns: 1fr 1.1fr;
      gap: 16px;
      align-items: start;
    }}
    .code-area {{
      width: 100%;
      min-height: 280px;
      padding: 12px 14px;
      border-radius: var(--radius-md);
      border: 1px solid var(--border-strong);
      background: var(--surface-inset);
      color: var(--ink);
      font-family: var(--font-mono);
      font-size: 0.8rem;
      line-height: 1.55;
      resize: vertical;
    }}
    .code-area:focus {{ border-color: var(--accent); }}
    .eval-box {{
      background: var(--surface-inset);
      border: 1px solid var(--border);
      border-radius: var(--radius-lg);
      padding: 18px;
    }}
    .eval-head {{
      display: flex;
      justify-content: space-between;
      align-items: flex-start;
      flex-wrap: wrap;
      gap: 12px;
      padding-bottom: 14px;
      margin-bottom: 14px;
      border-bottom: 1px solid var(--border);
    }}
    .eval-kicker {{
      font-family: var(--font-mono);
      font-size: 0.72rem;
      color: var(--ink-muted);
      text-transform: uppercase;
      letter-spacing: 0.05em;
    }}
    .eval-tier {{
      font-size: 1.15rem;
      font-weight: 700;
      color: var(--ink);
      margin-top: 2px;
    }}
    .eval-score {{
      font-family: var(--font-mono);
      font-size: 1.25rem;
      font-weight: 700;
      color: var(--accent);
    }}
    .axis-row {{
      padding: 9px 0;
      border-bottom: 1px solid var(--border);
      display: grid;
      gap: 5px;
    }}
    .axis-row:last-child {{ border-bottom: none; }}
    .axis-top {{
      display: flex;
      justify-content: space-between;
      gap: 8px;
      font-size: 0.82rem;
    }}
    .axis-top strong {{ color: var(--ink); font-weight: 600; }}
    .axis-val {{ font-family: var(--font-mono); font-weight: 600; color: var(--accent); }}
    .axis-bar {{
      height: 5px;
      border-radius: 999px;
      background: var(--surface);
      overflow: hidden;
    }}
    .axis-bar > span {{
      display: block;
      height: 100%;
      background: var(--accent-fill);
      border-radius: 999px;
    }}
    .axis-desc {{
      font-size: 0.78rem;
      color: var(--ink-muted);
    }}
    .metrics-line {{
      margin-top: 12px;
      padding-top: 12px;
      border-top: 1px solid var(--border);
      font-family: var(--font-mono);
      font-size: 0.78rem;
      color: var(--ink-muted);
      line-height: 1.5;
    }}

    .form-grid {{
      display: grid;
      grid-template-columns: repeat(2, minmax(0, 1fr));
      gap: 14px;
    }}
    .form-group {{ display: flex; flex-direction: column; gap: 5px; }}
    .form-group label {{
      font-size: 0.82rem;
      font-weight: 600;
      color: var(--ink);
    }}
    .form-group input, .form-group select {{
      width: 100%;
    }}
    .rubric-bar {{
      margin-top: 18px;
      padding: 14px 16px;
      border-radius: var(--radius-md);
      border: 1px solid var(--border);
      background: var(--surface-inset);
      display: flex;
      flex-wrap: wrap;
      align-items: center;
      justify-content: space-between;
      gap: 12px;
    }}
    .rubric-result {{
      font-family: var(--font-mono);
      font-size: 0.94rem;
      font-weight: 700;
      color: var(--ink);
    }}
    .rubric-result span {{ color: var(--accent); }}

    .code-wrap {{
      position: relative;
      margin-top: 14px;
    }}
    pre {{
      background: var(--surface-inset);
      border: 1px solid var(--border);
      border-radius: var(--radius-md);
      padding: 14px 16px;
      overflow-x: auto;
      font-family: var(--font-mono);
      font-size: 0.8rem;
      color: var(--ink);
      line-height: 1.55;
    }}
    code {{
      font-family: var(--font-mono);
      font-size: 0.82em;
      background: var(--surface-inset);
      border: 1px solid var(--border);
      padding: 1px 5px;
      border-radius: var(--radius-sm);
      color: var(--ink);
    }}
    pre code {{
      background: transparent;
      border: none;
      padding: 0;
      font-size: inherit;
    }}

    .sync-grid {{
      display: grid;
      grid-template-columns: repeat(2, minmax(0, 1fr));
      gap: 14px;
      margin-bottom: 18px;
    }}
    .sync-box {{
      background: var(--surface-inset);
      border: 1px solid var(--border);
      border-radius: var(--radius-md);
      padding: 16px;
    }}
    .sync-box h3 {{
      margin: 0 0 6px;
      font-size: 0.92rem;
    }}
    .sync-box p {{
      font-size: 0.86rem;
      color: var(--ink-muted);
    }}
    .theme-segment {{
      display: inline-flex;
      flex-wrap: wrap;
      gap: 6px;
      margin-top: 10px;
    }}

    /* Floating overlays (only surfaces using drop shadow). */
    dialog.cmd-dialog {{
      margin: auto;
      width: min(620px, calc(100vw - 24px));
      background: var(--surface);
      color: var(--ink);
      border: 1px solid var(--border-strong);
      border-radius: var(--radius-lg);
      box-shadow: var(--shadow-overlay);
      padding: 0;
      overflow: hidden;
    }}
    dialog.cmd-dialog::backdrop {{
      background: rgba(10, 10, 9, 0.62);
      backdrop-filter: blur(4px);
    }}
    .cmd-head {{
      display: flex;
      align-items: center;
      gap: 10px;
      padding: 12px 14px;
      border-bottom: 1px solid var(--border);
      background: var(--surface-inset);
    }}
    .cmd-head input {{
      flex: 1;
      min-width: 0;
      border: none;
      background: transparent;
      color: var(--ink);
      font-family: inherit;
      font-size: 0.95rem;
      min-height: 36px;
    }}
    .cmd-head input:focus {{ outline: none; }}
    .cmd-list {{
      list-style: none;
      max-height: 360px;
      overflow-y: auto;
      padding: 8px;
    }}
    .cmd-item button {{
      width: 100%;
      display: flex;
      justify-content: space-between;
      align-items: center;
      gap: 12px;
      text-align: left;
      min-height: 44px;
      padding: 8px 12px;
      border: none;
      border-radius: var(--radius-md);
      background: transparent;
      color: var(--ink);
      font-family: inherit;
      font-size: 0.86rem;
    }}
    .cmd-item button:hover,
    .cmd-item button:focus-visible,
    .cmd-item button[aria-selected="true"] {{
      background: var(--accent-soft);
      color: var(--ink);
    }}
    .cmd-sub {{
      font-family: var(--font-mono);
      font-size: 0.74rem;
      color: var(--ink-muted);
      white-space: nowrap;
    }}
    .cmd-empty {{
      padding: 24px 16px;
      text-align: center;
      color: var(--ink-muted);
      font-size: 0.86rem;
    }}

    .toast-region {{
      position: fixed;
      bottom: 20px;
      right: 20px;
      z-index: 9000;
      display: flex;
      flex-direction: column;
      gap: 8px;
      pointer-events: none;
      max-width: calc(100vw - 32px);
    }}
    .toast-msg {{
      background: var(--surface);
      color: var(--ink);
      border: 1px solid var(--border-strong);
      border-radius: var(--radius-md);
      padding: 10px 14px;
      box-shadow: var(--shadow-overlay);
      font-size: 0.84rem;
      font-weight: 500;
      pointer-events: auto;
    }}

    /* Footer */
    .site-footer {{
      margin-top: 40px;
      padding-top: 20px;
      border-top: 1px solid var(--border);
      display: flex;
      flex-wrap: wrap;
      justify-content: space-between;
      align-items: center;
      gap: 12px;
      font-size: 0.82rem;
      color: var(--ink-muted);
    }}
    .footer-links {{
      display: flex;
      flex-wrap: wrap;
      gap: 16px;
    }}
    .footer-links a {{
      color: var(--ink-body);
      text-decoration: underline;
      text-underline-offset: 3px;
    }}
    .footer-links a:hover {{ color: var(--accent); }}

    /* Responsive reflow across desktop, tablet, and phone widths. */
    @media (max-width: 980px) {{
      .progression-panel {{ grid-template-columns: 1fr; }}
      .prog-main {{ border-right: none; border-bottom: 1px solid var(--border); }}
      .grader-grid {{ grid-template-columns: 1fr; }}
    }}
    @media (max-width: 640px) {{
      .shell {{ padding: 0 12px 48px; }}
      .topbar-inner {{ padding: 12px; }}
      .save-indicator {{ display: none; }}
      .prog-main, .prog-side, .surface-card {{ padding: 16px; }}
      .skill-list {{ grid-template-columns: 1fr; }}
      .form-grid, .sync-grid {{ grid-template-columns: 1fr; }}
      .stat-strip {{ grid-template-columns: repeat(3, 1fr); gap: 8px; }}
      .stat-cell + .stat-cell {{ padding-left: 8px; }}
      .quest-row {{ padding: 12px 14px; }}
      .tier-header {{ padding: 12px 14px; }}
      .btn, .icon-btn, .chip-btn, .field-input, .field-select {{ min-height: 44px; }}
      .theme-select {{ height: 44px; }}
    }}

    @media (prefers-reduced-motion: reduce) {{
      *, *::before, *::after {{
        transition-duration: 0.01ms !important;
        animation-duration: 0.01ms !important;
        scroll-behavior: auto !important;
      }}
    }}
    @media (forced-colors: active) {{
      .tab-btn[aria-selected="true"]::after {{ border-block-end-color: Highlight; }}
      .hanko-stamp {{ border-color: Highlight; }}
      .progress-fill {{ background: Highlight; }}
    }}
  </style>
</head>
<body>
  <a href="#mainContent" class="skip-link">Skip to main content</a>

  <header class="topbar" role="banner">
    <div class="topbar-inner">
      <div class="brand">
        <span class="brand-seal">RE:DOJO</span>
        <div class="brand-text">
          <h1>Reverse Engineering &amp; Offline Game Hacking RPG</h1>
          <span class="brand-sub">29 Tiers (F- to SSS++), 18 C++20 Labs, Top 200 Targets &amp; 5-Axis Grader</span>
        </div>
      </div>
      <div class="topbar-actions">
        <span class="save-indicator" id="saveStatusPill" role="status" aria-live="polite">Saved locally</span>
        <button type="button" class="icon-btn" onclick="openCmdPalette()" aria-label="Open quick jump command palette">
          <svg class="icon-svg" viewBox="0 0 24 24" aria-hidden="true"><circle cx="11" cy="11" r="7"/><line x1="20" y1="20" x2="16.2" y2="16.2"/></svg>
          <span>Quick jump</span>
          <kbd>Ctrl+K</kbd>
        </button>
        <label for="themePicker" class="sr-only">Color theme</label>
        <select id="themePicker" class="theme-select" aria-label="Color theme" onchange="setExplicitTheme(this.value)">
          <option value="system">Theme: System</option>
          <option value="sumi">Sumi Dark</option>
          <option value="washi">Washi Light</option>
          <option value="oled">Kuro OLED</option>
          <option value="slate">Disassembler Slate</option>
          <option value="sepia">Warm Sepia</option>
        </select>
      </div>
    </div>
  </header>

  <div class="shell">
    <main id="mainContent">
      <!-- PROGRESSION OVERVIEW BAND -->
      <section class="progression-panel" aria-label="Adventurer progression overview">
        <div class="prog-main">
          <div class="prog-identity">
            <div class="hanko-stamp" aria-live="polite">
              <span class="hanko-label">Tier</span>
              <span class="hanko-code num" id="uiRankOrb">F-</span>
            </div>
            <div class="handle-block">
              <label for="uiPlayerName" class="handle-label">Adventurer handle (saved in this browser)</label>
              <input type="text" id="uiPlayerName" class="handle-input" value="New Challenger" autocomplete="off" />
              <div class="rank-title" id="uiClassTitle">Tier F-: <span>Unranked Novice</span></div>
            </div>
          </div>

          <div class="meter-block">
            <div class="meter-meta">
              <span>Campaign progress (<strong id="uiTiersCleared">0 / 29</strong> tiers cleared)</span>
              <span><strong class="meter-exp" id="uiTotalExp">0 EXP</strong> (<span class="num" id="uiQuestsDone">0</span> quests)</span>
            </div>
            <div class="progress-track" role="progressbar" aria-label="Campaign tier completion" aria-valuemin="0" aria-valuemax="100" aria-valuenow="0" id="uiProgressTrack">
              <div class="progress-fill" id="uiCampaignBar"></div>
            </div>
            <div class="trial-row">
              <span id="uiTrialLabel">Tier F- trial (3 same-tier or 1 higher-tier breakthrough):</span>
              <span class="trial-pips" id="uiTpStatusWrap">
                <span class="pip" id="pip1" aria-hidden="true"></span>
                <span class="pip" id="pip2" aria-hidden="true"></span>
                <span class="pip" id="pip3" aria-hidden="true"></span>
                <span id="uiTpStatus">0 / 3 TP</span>
              </span>
            </div>
          </div>

          <div class="stat-strip">
            <div class="stat-cell">
              <span class="stat-val" id="teleDojoDone">0 / 18</span>
              <span class="stat-lbl">Dojo Labs &amp; Crackmes</span>
            </div>
            <div class="stat-cell">
              <span class="stat-val" id="teleTop200Done">0 / 200</span>
              <span class="stat-lbl">Top 200 Targets</span>
            </div>
            <div class="stat-cell">
              <span class="stat-val" id="teleNextRank">F</span>
              <span class="stat-lbl">Next Breakthrough</span>
            </div>
          </div>
        </div>

        <div class="prog-side">
          <div class="side-head">
            <span class="side-title" id="sidePanelTitle">8-Stage Mastery Matrix</span>
            <div class="side-switch" role="group" aria-label="Progression view mode">
              <button type="button" id="btnViewStages" aria-pressed="true" onclick="setSideView('stages')">Stages</button>
              <button type="button" id="btnViewRadar" aria-pressed="false" onclick="setSideView('radar')">Radar</button>
            </div>
          </div>
          <ul class="skill-list" id="uiSkillGrid"></ul>
          <div class="radar-box" id="radarViewBox" hidden>
            <svg id="skillRadarSvg" viewBox="0 0 260 210" width="260" height="210" role="img" aria-label="5-axis capability radar across Architecture, Pointers, Hooks, Obfuscation, and Privilege Boundary">
              <polygon points="130,28 214,84 182,174 78,174 46,84" fill="none" stroke="var(--border-strong)" stroke-width="1" />
              <polygon points="130,60 183,95 162,152 98,152 77,95" fill="none" stroke="var(--border)" stroke-width="1" stroke-dasharray="3,3" />
              <line x1="130" y1="108" x2="130" y2="28" stroke="var(--border)" />
              <line x1="130" y1="108" x2="214" y2="84" stroke="var(--border)" />
              <line x1="130" y1="108" x2="182" y2="174" stroke="var(--border)" />
              <line x1="130" y1="108" x2="78" y2="174" stroke="var(--border)" />
              <line x1="130" y1="108" x2="46" y2="84" stroke="var(--border)" />
              <polygon id="radarDataPoly" points="130,86 152,102 143,128 117,128 108,102" fill="var(--accent-soft)" stroke="var(--accent)" stroke-width="2" />
              <text x="130" y="16" text-anchor="middle" fill="var(--ink-muted)" font-size="11" font-family="var(--font-mono)">ARCH</text>
              <text x="220" y="88" text-anchor="start" fill="var(--ink-muted)" font-size="11" font-family="var(--font-mono)">PTR</text>
              <text x="188" y="194" text-anchor="middle" fill="var(--ink-muted)" font-size="11" font-family="var(--font-mono)">HOOKS</text>
              <text x="72" y="194" text-anchor="middle" fill="var(--ink-muted)" font-size="11" font-family="var(--font-mono)">OBFUS</text>
              <text x="40" y="88" text-anchor="end" fill="var(--ink-muted)" font-size="11" font-family="var(--font-mono)">RING0</text>
            </svg>
          </div>
        </div>
      </section>

      <!-- PRIMARY WORKSPACE TABS -->
      <nav class="tabs-nav" aria-label="Workspace sections">
        <div class="tabs-list" role="tablist" id="mainTablist">
          <button type="button" role="tab" id="tabbtn-quests" aria-selected="true" class="tab-btn" data-tab="quests">Campaign Quests</button>
          <button type="button" role="tab" id="tabbtn-top200" aria-selected="false" tabindex="-1" class="tab-btn" data-tab="top200">Top 200 Games</button>
          <button type="button" role="tab" id="tabbtn-autograde" aria-selected="false" tabindex="-1" class="tab-btn" data-tab="autograde">Artifact Grader</button>
          <button type="button" role="tab" id="tabbtn-cheatsheet" aria-selected="false" tabindex="-1" class="tab-btn" data-tab="cheatsheet">RE Cheat Sheet</button>
          <button type="button" role="tab" id="tabbtn-adder" aria-selected="false" tabindex="-1" class="tab-btn" data-tab="adder">5-Axis Calculator</button>
          <button type="button" role="tab" id="tabbtn-scoreboard" aria-selected="false" tabindex="-1" class="tab-btn" data-tab="scoreboard">Hall of Fame</button>
          <button type="button" role="tab" id="tabbtn-sync" aria-selected="false" tabindex="-1" class="tab-btn" data-tab="sync">Save &amp; Sync</button>
        </div>
      </nav>

      <!-- TAB 1: CAMPAIGN QUESTS -->
      <section id="tab-quests" role="tabpanel" aria-labelledby="tabbtn-quests" class="tab-panel">
        <div class="panel-inner">
          <h2 id="heading-quests" class="sr-only" tabindex="-1">29-Tier Campaign Quests</h2>
          <div class="toolbar">
            <label for="searchBox" class="sr-only">Search campaign quests</label>
            <input type="search" id="searchBox" class="field-input" placeholder="Search labs, crackmes, games, or engines..." oninput="renderTiers()" />
            <label for="catFilter" class="sr-only">Filter by quest category</label>
            <select id="catFilter" class="field-select" onchange="renderTiers()">
              <option value="ALL">All categories</option>
              <option value="DOJO">Dojo Labs &amp; Crackmes (18)</option>
              <option value="GAME">Offline Games</option>
              <option value="SOFT">Software &amp; Binary Auditing</option>
              <option value="TOOL">Toolcraft &amp; Scripting</option>
            </select>
            <label for="statusFilter" class="sr-only">Filter by tier status</label>
            <select id="statusFilter" class="field-select" onchange="renderTiers()">
              <option value="ALL">All 29 tiers</option>
              <option value="LOCKED">Incomplete tiers</option>
              <option value="CLEARED">Cleared tiers</option>
            </select>
            <span class="result-count" id="questFilterCount" aria-live="polite"></span>
          </div>
          <div id="tiersContainer"></div>
        </div>
      </section>

      <!-- TAB 2: TOP 200 GAMES -->
      <section id="tab-top200" role="tabpanel" aria-labelledby="tabbtn-top200" class="tab-panel" hidden>
        <div class="panel-inner">
          <div class="surface-card">
            <h2 id="heading-top200" tabindex="-1">Top 200 Offline Games for Reverse Engineering (#001 to #200)</h2>
            <p class="prose">
              Mark any game once you have reversed its structures or written a table. Each entry awards EXP for its tier and counts toward your 3 TP rank-up trial.
            </p>
            <div class="toolbar" style="margin-bottom: 12px; background: var(--surface-inset);">
              <label for="top200Search" class="sr-only">Filter Top 200 games</label>
              <input type="search" id="top200Search" class="field-input" style="background: var(--surface);" placeholder="Filter by title, engine (Unity, Unreal, Source, IL2CPP), or struct..." oninput="renderTop200()" />
              <label for="top200TierFilter" class="sr-only">Filter by tier bracket</label>
              <select id="top200TierFilter" class="field-select" style="background: var(--surface);" onchange="renderTop200()">
                <option value="ALL">All brackets (F+ to SSS+)</option>
                <option value="NOVICE">Novice: F+ to E+ (0.5 - 2.4)</option>
                <option value="FRONTIER">32-Bit Frontier: D- to D+ (2.5 - 3.6)</option>
                <option value="MANAGED">Managed / Mono: C- to C+ (3.7 - 4.9)</option>
                <option value="AAA">AAA Engines: B- to B+ (5.0 - 6.1)</option>
                <option value="MODERN">UE4/5 &amp; IL2CPP: A- to A+ (6.2 - 7.3)</option>
                <option value="ELITE">Elite &amp; Symbolic: S- to SSS+ (7.4 - 9.8)</option>
              </select>
              <span class="result-count" id="top200Count" aria-live="polite"></span>
            </div>

            <div class="chip-row" role="group" aria-label="Engine filter shortcuts">
              <span class="chip-label">Engine:</span>
              <button type="button" class="chip-btn" aria-pressed="true" onclick="setEngineChip('', this)">All (200)</button>
              <button type="button" class="chip-btn" aria-pressed="false" onclick="setEngineChip('Unity', this)">Unity / Mono</button>
              <button type="button" class="chip-btn" aria-pressed="false" onclick="setEngineChip('IL2CPP', this)">IL2CPP</button>
              <button type="button" class="chip-btn" aria-pressed="false" onclick="setEngineChip('Unreal', this)">Unreal</button>
              <button type="button" class="chip-btn" aria-pressed="false" onclick="setEngineChip('Source', this)">Source</button>
              <button type="button" class="chip-btn" aria-pressed="false" onclick="setEngineChip('Creation', this)">Creation</button>
              <button type="button" class="chip-btn" aria-pressed="false" onclick="setEngineChip('REDengine', this)">REDengine</button>
              <button type="button" class="chip-btn" aria-pressed="false" onclick="setEngineChip('FromSoftware', this)">FromSoftware</button>
              <button type="button" class="chip-btn" aria-pressed="false" onclick="setEngineChip('GameMaker', this)">GameMaker</button>
            </div>

            <div id="top200TableRegion" tabindex="0" role="region" aria-labelledby="heading-top200" class="table-wrapper top200-wrapper">
              <table>
                <thead>
                  <tr>
                    <th scope="col" style="width: 56px;">Done</th>
                    <th scope="col" style="width: 64px;">#</th>
                    <th scope="col" style="width: 210px;">Game Title</th>
                    <th scope="col" style="width: 190px;">Engine &amp; Arch</th>
                    <th scope="col" style="width: 72px;">Tier</th>
                    <th scope="col" style="width: 88px;">Difficulty</th>
                    <th scope="col">What to Search &amp; Reverse</th>
                  </tr>
                </thead>
                <tbody id="top200Body"></tbody>
              </table>
            </div>
            <div id="top200Empty" class="empty-state" hidden>
              <h3>No matching games</h3>
              <p>No entry in the Top 200 matches your current search query, bracket, or engine chip.</p>
              <button type="button" class="btn btn-secondary" onclick="resetTop200Filters()">Reset game filters</button>
            </div>
          </div>
        </div>
      </section>

      <!-- TAB 3: ARTIFACT GRADER -->
      <section id="tab-autograde" role="tabpanel" aria-labelledby="tabbtn-autograde" class="tab-panel" hidden>
        <div class="panel-inner">
          <div class="surface-card">
            <h2 id="heading-autograde" tabindex="-1">Automated 5-Axis Artifact Grader</h2>
            <p class="prose">
              Drop or upload a Cheat Engine table (<code>.CT</code>, <code>.CEA</code>), C++ trainer/DLL, C# mod, or Python solver. The static analyzer inspects pointer chains, struct offsets, assembly hooks, Win32/VMT patterns, and Z3 usage to assign a deterministic score (0.5 to 10.0) and tier.
            </p>

            <div class="drop-zone" id="artifactDropzone">
              <div class="drop-row">
                <div style="display:flex; align-items:center; gap:10px; flex-wrap:wrap;">
                  <label class="btn btn-primary btn-sm">
                    Upload or drop file
                    <input type="file" id="artifactFileInput" accept=".ct,.cea,.asm,.cpp,.c,.hpp,.h,.cs,.py,.txt" class="sr-only" onchange="handleArtifactUpload(this)" />
                  </label>
                  <span style="font-size:0.82rem; color:var(--ink-muted);">Accepted: .CT, .CEA, .cpp, .hpp, .cs, .py</span>
                </div>
                <button type="button" class="btn btn-secondary btn-sm" onclick="clearArtifactEditor()">Clear editor</button>
              </div>
              <div class="sample-row">
                <span class="chip-label">Verified repo samples:</span>
                <button type="button" class="btn btn-secondary btn-sm" onclick="loadSampleArtifact('Dojo_Labs_Reference.CT')">Dojo_Labs.CT</button>
                <button type="button" class="btn btn-secondary btn-sm" onclick="loadSampleArtifact('PvZ.CT')">PvZ.CT (E+)</button>
                <button type="button" class="btn btn-secondary btn-sm" onclick="loadSampleArtifact('UnrealTournament_UT99.CT')">UT99.CT (D)</button>
                <button type="button" class="btn btn-secondary btn-sm" onclick="loadSampleArtifact('isaac-ng.CT')">isaac-ng.CT (C-)</button>
                <button type="button" class="btn btn-secondary btn-sm" onclick="loadSampleArtifact('StreetsOfRogue_v98.CT')">StreetsOfRogue.CT (C)</button>
                <button type="button" class="btn btn-secondary btn-sm" onclick="loadSampleArtifact('dllmain_internal_hook.cpp')">Internal DLL (B+)</button>
                <button type="button" class="btn btn-secondary btn-sm" onclick="loadSampleArtifact('crackme_solvers_and_z3_lab.py')">Z3 &amp; VM Solver (A)</button>
              </div>
            </div>

            <div class="grader-grid">
              <div>
                <label for="artifactCodeBox" style="display:block; font-size:0.82rem; font-weight:600; color:var(--ink); margin-bottom:6px;">
                  Source / XML content (<span id="gradedFileName" class="mono" style="color:var(--accent);">PvZ.CT</span>)
                </label>
                <textarea id="artifactCodeBox" class="code-area" oninput="runAutoGrader()" placeholder="Paste Cheat Engine XML (.CT), Auto Assembler, C++ trainer, or Python solver source here..."></textarea>
              </div>

              <div class="eval-box">
                <div id="gradeEmptyState" class="empty-state" style="border:none; padding:24px 8px;" hidden>
                  <h3>Waiting for artifact input</h3>
                  <p>Paste source code or select one of the verified repository samples above to compute its 5-axis technical score.</p>
                  <button type="button" class="btn btn-secondary btn-sm" onclick="loadSampleArtifact('PvZ.CT')">Load PvZ.CT example</button>
                </div>

                <div id="gradeResultPanel">
                  <div class="eval-head">
                    <div>
                      <div class="eval-kicker">Computed classification</div>
                      <div class="eval-tier" id="gradeTierHeadline">Tier E+ (Codecave Weaver)</div>
                    </div>
                    <div style="text-align:right;">
                      <div class="eval-kicker">Rubric score</div>
                      <div class="eval-score num" id="gradeScoreHeadline">2.1 / 10.0</div>
                    </div>
                  </div>
                  <div id="gradeAxesBreakdown"></div>
                  <div id="gradeMetricsBox" class="metrics-line"></div>
                  <div style="margin-top:16px; display:flex; justify-content:flex-end;">
                    <button type="button" class="btn btn-primary" id="claimArtifactBtn" onclick="addGradedArtifactAsQuest()">Claim artifact to my progress</button>
                  </div>
                </div>
              </div>
            </div>
          </div>
        </div>
      </section>

      <!-- TAB 4: RE CHEAT SHEET -->
      <section id="tab-cheatsheet" role="tabpanel" aria-labelledby="tabbtn-cheatsheet" class="tab-panel" hidden>
        <div class="panel-inner">
          <div class="surface-card">
            <h2 id="heading-cheatsheet" tabindex="-1">Reverse Engineering &amp; Assembly Quick Reference</h2>
            <p class="prose">
              Reference tables for x86/x64 calling conventions, common hex byte patches, and memory landmarks across major game engines.
            </p>

            <h3 id="table-abi-heading">x86 and x64 Calling Conventions</h3>
            <div tabindex="0" role="region" aria-labelledby="table-abi-heading" class="table-wrapper" style="margin-bottom: 20px;">
              <table>
                <thead>
                  <tr>
                    <th scope="col">Convention</th>
                    <th scope="col">Architecture</th>
                    <th scope="col">Integer / Pointer Args</th>
                    <th scope="col">Float / Vector Args</th>
                    <th scope="col">Return</th>
                    <th scope="col">Stack Cleanup &amp; Notes</th>
                  </tr>
                </thead>
                <tbody>
                  <tr>
                    <th scope="row"><code>__cdecl</code></th>
                    <td>x86 (32-bit)</td>
                    <td>Stack <code>[esp+4]</code>, <code>[esp+8]</code>...</td>
                    <td>Stack</td>
                    <td><code>EAX</code> / <code>ST(0)</code></td>
                    <td>Caller cleans stack (<code>add esp, X</code>). Standard C default.</td>
                  </tr>
                  <tr>
                    <th scope="row"><code>__stdcall</code></th>
                    <td>x86 (32-bit)</td>
                    <td>Stack <code>[esp+4]</code>, <code>[esp+8]</code>...</td>
                    <td>Stack</td>
                    <td><code>EAX</code></td>
                    <td>Callee cleans stack (<code>ret 0x0C</code>). Standard Win32 API.</td>
                  </tr>
                  <tr>
                    <th scope="row"><code>__thiscall</code></th>
                    <td>x86 (32-bit MSVC)</td>
                    <td><code>ECX</code> = <code>this</code> ptr; rest on Stack</td>
                    <td>Stack</td>
                    <td><code>EAX</code></td>
                    <td>Callee cleans stack. Default for 32-bit C++ member functions.</td>
                  </tr>
                  <tr>
                    <th scope="row">Microsoft x64 ABI</th>
                    <td>x64 (Windows)</td>
                    <td><code>RCX</code>, <code>RDX</code>, <code>R8</code>, <code>R9</code> (<code>RCX</code> = <code>this</code>)</td>
                    <td><code>XMM0</code> to <code>XMM3</code></td>
                    <td><code>RAX</code> / <code>XMM0</code></td>
                    <td>Caller reserves 32-byte shadow space on stack before <code>call</code>.</td>
                  </tr>
                  <tr>
                    <th scope="row">System V AMD64</th>
                    <td>x64 (Linux / macOS)</td>
                    <td><code>RDI</code>, <code>RSI</code>, <code>RDX</code>, <code>RCX</code>, <code>R8</code>, <code>R9</code></td>
                    <td><code>XMM0</code> to <code>XMM7</code></td>
                    <td><code>RAX</code> / <code>XMM0</code></td>
                    <td>128-byte red zone below <code>RSP</code>; no shadow space required.</td>
                  </tr>
                </tbody>
              </table>
            </div>

            <h3 id="table-opcode-heading">Essential Opcode Byte Patches</h3>
            <div tabindex="0" role="region" aria-labelledby="table-opcode-heading" class="table-wrapper" style="margin-bottom: 20px;">
              <table>
                <thead>
                  <tr>
                    <th scope="col">Patch Goal</th>
                    <th scope="col">Assembly</th>
                    <th scope="col">Hex Bytes</th>
                    <th scope="col">Typical Use Case</th>
                  </tr>
                </thead>
                <tbody>
                  <tr>
                    <th scope="row">No Operation (NOP)</th>
                    <td><code>nop</code> / 2-byte <code>66 90</code></td>
                    <td><code>90</code></td>
                    <td>Erase ammo/stamina subtraction or unwanted call.</td>
                  </tr>
                  <tr>
                    <th scope="row">Unconditional Short Jump</th>
                    <td><code>jmp short +offset</code></td>
                    <td><code>EB &lt;rel8&gt;</code></td>
                    <td>Replace conditional <code>74</code> (<code>je</code>) or <code>75</code> (<code>jne</code>) with always-jump.</td>
                  </tr>
                  <tr>
                    <th scope="row">Unconditional Near Jump</th>
                    <td><code>jmp near +offset</code></td>
                    <td><code>E9 &lt;rel32&gt;</code></td>
                    <td>5-byte relative detour used by Cheat Engine codecaves and MinHook.</td>
                  </tr>
                  <tr>
                    <th scope="row">Invert Conditional Near Jump</th>
                    <td><code>je</code> / <code>jne</code></td>
                    <td><code>0F 84</code> / <code>0F 85</code></td>
                    <td>Flip license or damage check condition (6-byte instruction).</td>
                  </tr>
                  <tr>
                    <th scope="row">Force Return False (0)</th>
                    <td><code>xor eax, eax; ret</code></td>
                    <td><code>31 C0 C3</code></td>
                    <td>Return 0 at function prologue (e.g., <code>IsDebuggerPresent</code>).</td>
                  </tr>
                  <tr>
                    <th scope="row">Force Return True (1)</th>
                    <td><code>mov al, 1; ret</code></td>
                    <td><code>B0 01 C3</code></td>
                    <td>Return 1 at validation prologue (e.g., <code>CheckKey</code>).</td>
                  </tr>
                  <tr>
                    <th scope="row">64-Bit Absolute 14-Byte Jump</th>
                    <td><code>jmp qword ptr [rip+0]; dq addr</code></td>
                    <td><code>FF 25 00 00 00 00 &lt;addr64&gt;</code></td>
                    <td>Full 64-bit trampoline when codecave is more than 2 GB away.</td>
                  </tr>
                </tbody>
              </table>
            </div>

            <h3 id="table-engine-heading">Game Engine Memory Landmarks</h3>
            <div tabindex="0" role="region" aria-labelledby="table-engine-heading" class="table-wrapper">
              <table>
                <thead>
                  <tr>
                    <th scope="col">Game Engine</th>
                    <th scope="col">Signature Files</th>
                    <th scope="col">Primary Tooling</th>
                    <th scope="col">Key Globals &amp; Entry Points</th>
                  </tr>
                </thead>
                <tbody>
                  <tr>
                    <th scope="row">Unity (Mono JIT)</th>
                    <td><code>MonoBleedingEdge\\</code>, <code>Assembly-CSharp.dll</code></td>
                    <td>dnSpyEx, ILSpy, CE Mono Dissector, BepInEx + Harmony</td>
                    <td>Decompile C# directly in dnSpyEx; activate Mono features in Cheat Engine.</td>
                  </tr>
                  <tr>
                    <th scope="row">Unity (IL2CPP AOT)</th>
                    <td><code>GameAssembly.dll</code>, <code>global-metadata.dat</code></td>
                    <td>Il2CppDumper, Cpp2IL, Ghidra, MinHook</td>
                    <td>Generate <code>script.json</code> and dummy DLLs; hook native methods via RVA.</td>
                  </tr>
                  <tr>
                    <th scope="row">Unreal Engine 4 &amp; 5</th>
                    <td><code>&lt;Game&gt;-Win64-Shipping.exe</code>, <code>.pak</code> / <code>.utoc</code></td>
                    <td>Dumper-7, UESDK, FModel, ReClass.NET</td>
                    <td>Locate <code>GWorld</code>, <code>GObjects</code>, <code>GNames</code> (<code>FNamePool</code>), and <code>ProcessEvent</code> VMT.</td>
                  </tr>
                  <tr>
                    <th scope="row">Source Engine</th>
                    <td><code>client.dll</code>, <code>engine.dll</code>, <code>tier0.dll</code></td>
                    <td>Source SDK, Netvar Dumper, ReClass.NET</td>
                    <td>Call <code>CreateInterface</code>, walk <code>GetAllClasses()</code> for Netvars, hook <code>CreateMove</code>.</td>
                  </tr>
                  <tr>
                    <th scope="row">Creation Engine</th>
                    <td><code>SkyrimSE.exe</code>, <code>Fallout4.exe</code>, <code>.esm</code></td>
                    <td>xEdit, SKSE64 / CommonLibSSE, Ghidra</td>
                    <td><code>PlayerCharacter</code> singleton, <code>ActorValueOwner</code> VMT, RTTI descriptors.</td>
                  </tr>
                  <tr>
                    <th scope="row">GameMaker Studio</th>
                    <td><code>data.win</code>, <code>audiogroup*.dat</code></td>
                    <td>UndertaleModTool, Cheat Engine</td>
                    <td>Decompile GML scripts from <code>data.win</code>; scan 8-byte <code>Double</code> values in RAM.</td>
                  </tr>
                </tbody>
              </table>
            </div>
          </div>
        </div>
      </section>

      <!-- TAB 5: 5-AXIS CALCULATOR -->
      <section id="tab-adder" role="tabpanel" aria-labelledby="tabbtn-adder" class="tab-panel" hidden>
        <div class="panel-inner">
          <div class="surface-card">
            <h2 id="heading-adder" tabindex="-1">5-Axis Anti-Inflation Target Calculator</h2>
            <p class="prose">
              Score any custom offline game or desktop binary across five objective architectural axes so tiers stay consistent across the repository.
            </p>
            <div class="form-grid">
              <div class="form-group">
                <label for="addTitle">Target title (game or program)</label>
                <input type="text" id="addTitle" class="field-input" placeholder="e.g., Celeste, 7-Zip, Factorio" />
              </div>
              <div class="form-group">
                <label for="addCat">Category</label>
                <select id="addCat" class="field-select">
                  <option value="GAME">Offline Game</option>
                  <option value="SOFT">Desktop Software / File Format</option>
                  <option value="DOJO">Custom Crackme / CTF</option>
                </select>
              </div>
              <div class="form-group">
                <label for="axArch">Axis 1: Architecture &amp; Symbols (0.2 to 2.0)</label>
                <select id="axArch" class="field-select" onchange="updateRubricPreview()">
                  <option value="0.2">+0.2: Open source, plaintext config, or full PDB symbols</option>
                  <option value="0.5">+0.5: Standard Win32/x64 or .NET with symbols</option>
                  <option value="0.9" selected>+0.9: Unity Mono, XNA, GameMaker, or Lua VM</option>
                  <option value="1.4">+1.4: Stripped native x86/x64 C++ binary</option>
                  <option value="1.7">+1.7: Unity IL2CPP, embedded LuaJIT, or JNI</option>
                  <option value="2.0">+2.0: Console emulator (Big-Endian PowerPC / ARM64)</option>
                </select>
              </div>
              <div class="form-group">
                <label for="axMem">Axis 2: Memory &amp; Pointer Indirection (0.1 to 2.0)</label>
                <select id="axMem" class="field-select" onchange="updateRubricPreview()">
                  <option value="0.1">+0.1: Static globals or fixed 2D array</option>
                  <option value="0.4" selected>+0.4: 1-to-3 level heap pointer chain</option>
                  <option value="0.8">+0.8: Dynamic linked lists or scene node trees</option>
                  <option value="1.2">+1.2: Deep C++ VMTs, UE GWorld, or Source Netvars</option>
                  <option value="1.7">+1.7: Data-oriented SoA slabs, ECS, or 64-bit coords</option>
                  <option value="2.0">+2.0: XOR/encrypted runtime RAM or VM stack</option>
                </select>
              </div>
              <div class="form-group">
                <label for="axEng">Axis 3: Code &amp; Hook Complexity (0.1 to 2.0)</label>
                <select id="axEng" class="field-select" onchange="updateRubricPreview()">
                  <option value="0.1">+0.1: Basic scalar freeze or NOP patch</option>
                  <option value="0.5" selected>+0.5: Codecave injection, 2D physics, or keygen math</option>
                  <option value="0.8">+0.8: Shared-code disambiguation filter (Player vs Enemy)</option>
                  <option value="1.2">+1.2: 3D vectors, Euler angles, and 4x4 WorldToScreen</option>
                  <option value="1.6">+1.6: Internal C++ DLL, MinHook, and ImGui overlay</option>
                  <option value="2.0">+2.0: Matching decompilation or LLVM IR binary lifter</option>
                </select>
              </div>
              <div class="form-group">
                <label for="axProt">Axis 4: Protection &amp; Obfuscation (0.0 to 2.5)</label>
                <select id="axProt" class="field-select" onchange="updateRubricPreview()">
                  <option value="0.0" selected>+0.0: Unprotected offline binary</option>
                  <option value="0.5">+0.5: Basic anti-debug (IsDebuggerPresent / PEB)</option>
                  <option value="1.2">+1.2: Executable packer (UPX) or .text CRC32 guard</option>
                  <option value="1.8">+1.8: Custom stack VM, O-LLVM flattening, or MBA</option>
                  <option value="2.5">+2.5: Commercial virtualizer (VMProtect / Themida)</option>
                </select>
              </div>
              <div class="form-group">
                <label for="axPriv">Axis 5: Privilege Boundary (0.0 to 1.5)</label>
                <select id="axPriv" class="field-select" onchange="updateRubricPreview()">
                  <option value="0.0" selected>+0.0: User-mode process (Ring-3)</option>
                  <option value="0.7">+0.7: Encrypted network protocol emulation (Blowfish / RSA)</option>
                  <option value="1.5">+1.5: Ring-0 kernel driver, KVM hypervisor VMI, or silicon</option>
                </select>
              </div>
              <div class="form-group">
                <label for="addQuest">Quest objective description</label>
                <input type="text" id="addQuest" class="field-input" placeholder="e.g., Reverse Player struct, hook stamina, build AOB script" />
              </div>
            </div>

            <div class="rubric-bar">
              <div class="rubric-result" id="rubricPreview">Score: <span>1.8 / 10.0</span> | Assigned: <span>Tier E</span></div>
              <div style="display:flex; gap:8px; flex-wrap:wrap;">
                <button type="button" class="btn btn-primary" onclick="addCustomTargetToLog()">Add target &amp; generate JSON</button>
                <button type="button" class="btn btn-secondary" onclick="copyTextById('jsonOutput', 'Copied target JSON')">Copy JSON</button>
              </div>
            </div>

            <div class="code-wrap">
              <pre><code id="jsonOutput">// Generated JSON entry for data/custom_targets.json will appear here.</code></pre>
            </div>
          </div>
        </div>
      </section>

      <!-- TAB 6: HALL OF FAME -->
      <section id="tab-scoreboard" role="tabpanel" aria-labelledby="tabbtn-scoreboard" class="tab-panel" hidden>
        <div class="panel-inner">
          <div class="surface-card">
            <h2 id="heading-scoreboard" tabindex="-1">Artifact-Verified Hall of Fame</h2>
            <p class="prose">
              Your local session stays private in your browser. Entries on the repository Hall of Fame require verifiable proof artifacts (<code>.CT</code> tables, solver scripts, or writeups) scored by the 5-Axis Rubric.
            </p>
            <div tabindex="0" role="region" aria-labelledby="heading-scoreboard" class="table-wrapper">
              <table>
                <thead>
                  <tr>
                    <th scope="col">Rank</th>
                    <th scope="col">Adventurer</th>
                    <th scope="col">Class</th>
                    <th scope="col">Tier</th>
                    <th scope="col">EXP</th>
                    <th scope="col">Proof Artifacts</th>
                  </tr>
                </thead>
                <tbody id="scoreboardBody"></tbody>
              </table>
            </div>
          </div>
        </div>
      </section>

      <!-- TAB 7: SAVE & SYNC -->
      <section id="tab-sync" role="tabpanel" aria-labelledby="tabbtn-sync" class="tab-panel" hidden>
        <div class="panel-inner">
          <div class="surface-card">
            <h2 id="heading-sync" tabindex="-1">Local Save, Appearance &amp; README Sync</h2>
            <div class="sync-grid">
              <div class="sync-box">
                <h3>1. Browser Storage</h3>
                <p>
                  Every quest toggle, handle edit, and custom target writes immediately to <code>localStorage</code>. Nothing leaves your machine.
                </p>
                <div class="theme-cards" role="group" aria-label="Choose color theme">
                  <button type="button" class="theme-card-btn" data-theme-choice="system" aria-pressed="true" onclick="setExplicitTheme('system')">
                    <span class="theme-swatch" aria-hidden="true"><span style="background:#111110;"></span><span style="background:#f4f0e8;"></span></span>
                    <span>System Auto</span>
                  </button>
                  <button type="button" class="theme-card-btn" data-theme-choice="sumi" aria-pressed="false" onclick="setExplicitTheme('sumi')">
                    <span class="theme-swatch" aria-hidden="true"><span style="background:#1a1917;"></span><span style="background:#e5634d;"></span></span>
                    <span>Sumi Dark</span>
                  </button>
                  <button type="button" class="theme-card-btn" data-theme-choice="washi" aria-pressed="false" onclick="setExplicitTheme('washi')">
                    <span class="theme-swatch" aria-hidden="true"><span style="background:#f4f0e8;"></span><span style="background:#b8321d;"></span></span>
                    <span>Washi Light</span>
                  </button>
                  <button type="button" class="theme-card-btn" data-theme-choice="oled" aria-pressed="false" onclick="setExplicitTheme('oled')">
                    <span class="theme-swatch" aria-hidden="true"><span style="background:#060606;"></span><span style="background:#ec6d56;"></span></span>
                    <span>Kuro OLED</span>
                  </button>
                  <button type="button" class="theme-card-btn" data-theme-choice="slate" aria-pressed="false" onclick="setExplicitTheme('slate')">
                    <span class="theme-swatch" aria-hidden="true"><span style="background:#191f27;"></span><span style="background:#e5a043;"></span></span>
                    <span>Disassembler Slate</span>
                  </button>
                  <button type="button" class="theme-card-btn" data-theme-choice="sepia" aria-pressed="false" onclick="setExplicitTheme('sepia')">
                    <span class="theme-swatch" aria-hidden="true"><span style="background:#221e19;"></span><span style="background:#e39b47;"></span></span>
                    <span>Warm Sepia</span>
                  </button>
                </div>
              </div>
              <div class="sync-box">
                <h3>2. Sync with README.md</h3>
                <p>
                  Export <code>player_progress.json</code> into <code>data/</code> and run <code>rpg_manager.py --from-json</code> to synchronize your GitHub README card and checkboxes.
                </p>
              </div>
            </div>

            <div style="display:flex; gap:10px; flex-wrap:wrap;">
              <button type="button" class="btn btn-primary" onclick="exportProgressJson()">Export player_progress.json</button>
              <label class="btn btn-secondary">
                Import player_progress.json
                <input type="file" id="importJsonInput" accept=".json" class="sr-only" onchange="importProgressJson(this)" />
              </label>
              <button type="button" class="btn btn-secondary" onclick="applyDeaversPreset()">Load author preset (deavers, Tier C)</button>
              <button type="button" class="btn btn-secondary" onclick="resetProfile()">Reset to Tier F- (0 EXP)</button>
            </div>

            <div id="syncErrorAlert" class="inline-alert" role="alert" hidden>
              <span id="syncErrorText"></span>
            </div>

            <div class="code-wrap">
              <div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:6px;">
                <span style="font-size:0.8rem; font-weight:600; color:var(--ink-muted);">CLI sync commands</span>
                <button type="button" class="btn btn-secondary btn-sm" onclick="copyTextById('cliCommandsPre', 'Copied CLI commands')">Copy commands</button>
              </div>
              <pre><code id="cliCommandsPre"># 1. Recalculate the RPG card in README.md after toggling [x] boxes:
.\\update_progress.bat --name "YourHandle"

# 2. Grade any .CT table, C++ trainer, DLL, or Python solver from CLI:
python Tools_and_Scripts/auto_artifact_grader.py Game_Hacking/PvZ.CT
python Tools_and_Scripts/rpg_manager.py --analyze Game_Hacking

# 3. Sync exported data/player_progress.json from browser into README.md:
python Tools_and_Scripts/rpg_manager.py --from-json</code></pre>
            </div>
          </div>
        </div>
      </section>
    </main>

    <footer class="site-footer" role="contentinfo">
      <span>RE:DOJO: Strictly offline educational reverse engineering workbench.</span>
      <div class="footer-links">
        <a href="https://github.com/deavers/re-dojo" target="_blank" rel="noopener noreferrer">GitHub Repository</a>
        <a href="https://github.com/deavers/re-dojo/blob/main/SECURITY.md" target="_blank" rel="noopener noreferrer">Security &amp; Safe Harbor</a>
        <a href="https://github.com/deavers/re-dojo/tree/main/Course_Solutions" target="_blank" rel="noopener noreferrer">C++20 Dojo Labs</a>
        <a href="https://github.com/deavers/re-dojo/tree/main/Crackmes_and_CTF" target="_blank" rel="noopener noreferrer">Crackmes &amp; CTF</a>
      </div>
    </footer>
  </div>

  <!-- QUICK JUMP COMMAND PALETTE (<dialog closedby="any"> + Safari fallback) -->
  <dialog id="cmdDialog" class="cmd-dialog" closedby="any" aria-labelledby="cmdDialogTitle">
    <h2 id="cmdDialogTitle" class="sr-only">Quick jump command palette</h2>
    <div class="cmd-head">
      <svg class="icon-svg" viewBox="0 0 24 24" aria-hidden="true"><circle cx="11" cy="11" r="7"/><line x1="20" y1="20" x2="16.2" y2="16.2"/></svg>
      <label for="cmdSearchInput" class="sr-only">Search tabs, games, labs, or presets</label>
      <input type="text" id="cmdSearchInput" placeholder="Jump to any tab, Top 200 game, lab, or preset..." oninput="renderCmdResults()" autocomplete="off" />
      <button type="button" class="btn btn-secondary btn-sm" onclick="closeCmdPalette()" aria-label="Close quick jump">Close</button>
    </div>
    <ul id="cmdResultsList" class="cmd-list"></ul>
  </dialog>

  <div id="toastRegion" class="toast-region" aria-live="polite"></div>

  <script>
    const TOP200_GAMES = {top200_json_str};
    const SAMPLE_ARTIFACTS = {samples_json_str};

    const TIER_META = [
      {{ code: "F-",    diff: 0.2,  lo: 0.0, hi: 0.4,  title: "Unranked Novice",           exp: 100,  act: "Act I: Novice Grounds" }},
      {{ code: "F",     diff: 0.5,  lo: 0.5, hi: 0.6,  title: "White-Box Initiate",        exp: 120,  act: "Act I: Novice Grounds" }},
      {{ code: "F+",    diff: 0.8,  lo: 0.7, hi: 0.9,  title: "Script Tinkerer",           exp: 150,  act: "Act I: Novice Grounds" }},
      {{ code: "E--",   diff: 1.1,  lo: 1.0, hi: 1.2,  title: "Memory Scanner",            exp: 180,  act: "Act I: Novice Grounds" }},
      {{ code: "E-",    diff: 1.5,  lo: 1.3, hi: 1.6,  title: "Pointer Seeker",            exp: 220,  act: "Act II: 32-Bit Frontier" }},
      {{ code: "E",     diff: 1.8,  lo: 1.7, hi: 2.0,  title: "Assembly Apprentice",       exp: 260,  act: "Act II: 32-Bit Frontier" }},
      {{ code: "E+",    diff: 2.2,  lo: 2.1, hi: 2.4,  title: "Codecave Weaver",           exp: 300,  act: "Act II: 32-Bit Frontier" }},
      {{ code: "D-",    diff: 2.6,  lo: 2.5, hi: 2.8,  title: "Pointer Alchemist",         exp: 350,  act: "Act II: 32-Bit Frontier" }},
      {{ code: "D",     diff: 3.0,  lo: 2.9, hi: 3.2,  title: "Entity Filter Tactician",   exp: 400,  act: "Act II: 32-Bit Frontier" }},
      {{ code: "D+",    diff: 3.4,  lo: 3.3, hi: 3.6,  title: "Stealth & Logic Hacker",    exp: 450,  act: "Act II: 32-Bit Frontier" }},
      {{ code: "C-",    diff: 3.8,  lo: 3.7, hi: 4.0,  title: "Struct & Bitmask Scholar",  exp: 520,  act: "Act III: Managed Realms" }},
      {{ code: "C",     diff: 4.2,  lo: 4.1, hi: 4.5,  title: "Adventurer (Managed JIT)",  exp: 600,  act: "Act III: Managed Realms" }},
      {{ code: "C+",    diff: 4.7,  lo: 4.6, hi: 4.9,  title: "Harmony & Runtime Modder",  exp: 680,  act: "Act III: Managed Realms" }},
      {{ code: "B-",    diff: 5.1,  lo: 5.0, hi: 5.3,  title: "VMT & RTTI Investigator",   exp: 770,  act: "Act IV: AAA Architecture" }},
      {{ code: "B",     diff: 5.5,  lo: 5.4, hi: 5.7,  title: "Netvar & 3D Math Engineer", exp: 860,  act: "Act IV: AAA Architecture" }},
      {{ code: "B+",    diff: 5.9,  lo: 5.8, hi: 6.1,  title: "Internal DLL Specialist",   exp: 960,  act: "Act IV: AAA Architecture" }},
      {{ code: "A-",    diff: 6.3,  lo: 6.2, hi: 6.5,  title: "UE4/5 SDK Architect",       exp: 1100, act: "Act V: Modern Reflection" }},
      {{ code: "A",     diff: 6.7,  lo: 6.6, hi: 6.9,  title: "IL2CPP & VM Reverser",      exp: 1250, act: "Act V: Modern Reflection" }},
      {{ code: "A+",    diff: 7.1,  lo: 7.0, hi: 7.3,  title: "LuaJIT & ECS Hacker",       exp: 1400, act: "Act V: Modern Reflection" }},
      {{ code: "S-",    diff: 7.5,  lo: 7.4, hi: 7.6,  title: "Custom Engine Conqueror",   exp: 1600, act: "Act VI: DOD & Emulation" }},
      {{ code: "S",     diff: 7.8,  lo: 7.7, hi: 7.9,  title: "DOD & MBA De-Obfuscator",   exp: 1800, act: "Act VI: DOD & Emulation" }},
      {{ code: "S+",    diff: 8.1,  lo: 8.0, hi: 8.2,  title: "Cross-ISA Emulator Master", exp: 2000, act: "Act VI: DOD & Emulation" }},
      {{ code: "SS-",   diff: 8.4,  lo: 8.3, hi: 8.5,  title: "JVM JNI & Protocol Cryptor",exp: 2250, act: "Act VI: DOD & Emulation" }},
      {{ code: "SS",    diff: 8.7,  lo: 8.6, hi: 8.8,  title: "Packer & OEP Unpacker",     exp: 2500, act: "Act VI: DOD & Emulation" }},
      {{ code: "SS+",   diff: 9.0,  lo: 8.9, hi: 9.1,  title: "VMProtect & Arxan Auditor", exp: 2800, act: "Act VI: DOD & Emulation" }},
      {{ code: "SSS-",  diff: 9.3,  lo: 9.2, hi: 9.4,  title: "Symbolic Z3 / angr Savant", exp: 3200, act: "Act VII: Pantheon of Silicon" }},
      {{ code: "SSS",   diff: 9.6,  lo: 9.5, hi: 9.7,  title: "Ring-0 & VMI Hypervisor",   exp: 3600, act: "Act VII: Pantheon of Silicon" }},
      {{ code: "SSS+",  diff: 9.8,  lo: 9.8, hi: 9.9,  title: "Matching Decomp Titan",     exp: 4200, act: "Act VII: Pantheon of Silicon" }},
      {{ code: "SSS++", diff: 10.0, lo: 10.0,hi: 10.0, title: "Demigod of Silicon",        exp: 5000, act: "Act VII: Pantheon of Silicon" }}
    ];

    const DEFAULT_QUESTS = [
      {{ id: "q_f_1", tier: "F-", cat: "DOJO", kw: "lab01_static_scalars", text: "[In-Repo Lab 01 Bronze] Run lab01_static_scalars.exe in Apprentice Mode & freeze HP/Arrows", deavers: true }},
      {{ id: "q_f_2", tier: "F-", cat: "DOJO", kw: "Slime King in Hardcore", text: "[In-Repo Lab 01 Gold] Beat Slime King in Hardcore Blind Mode by scanning Gold (50 -> 999,999)", deavers: true }},
      {{ id: "q_f_3", tier: "F-", cat: "GAME", kw: "Bulánci-Kitty", text: "Bulánci-Kitty / Bonanza-Clone (Own C/C++17 SDL2): Inspect own player structs in Cheat Engine", deavers: true }},
      {{ id: "q_f_4", tier: "F-", cat: "SOFT", kw: "System Informer", text: "Windows Calculator / CLI Process: Inspect .text, .rdata, .data & Heap regions in System Informer", deavers: false }},
      {{ id: "q_f0_1", tier: "F", cat: "DOJO", kw: "lab02_floats_and_bitmasks", text: "[In-Repo Lab 02 Bronze] Scan Float Mana Pool using Decreased Value after casting Arcane Bolt", deavers: true }},
      {{ id: "q_f0_2", tier: "F", cat: "DOJO", kw: "DIVINE_BLESSING", text: "[In-Repo Lab 02 Gold] Clear Poison/Curse bits & set 0x80 DIVINE_BLESSING bitmask to open Sanctuary", deavers: true }},
      {{ id: "q_f0_3", tier: "F", cat: "TOOL", kw: "IEEE-754", text: "Write a Python struct.pack('<f', val) converter to inspect IEEE-754 float hex representations", deavers: false }},
      {{ id: "q_fp_1", tier: "F+", cat: "DOJO", kw: "crackme01_apprentice_gate", text: "[In-Repo Crackme 01 Bronze] Extract Stage 1 .rdata passcode in x64dbg / Ghidra", deavers: true }},
      {{ id: "q_fp_2", tier: "F+", cat: "DOJO", kw: "STACK_ALCHEMY", text: "[In-Repo Crackme 01 Gold] Recover Stage 2 runtime Stack String ('STACK_ALCHEMY') without patching", deavers: true }},
      {{ id: "q_fp_3", tier: "F+", cat: "GAME", kw: "Clicker Heroes", text: "Banana / Clicker Heroes / Zup! S: Scan Double counters, boolean win flags & Speedhack timers", deavers: false }},
      {{ id: "q_fp_4", tier: "F+", cat: "GAME", kw: "SEGA Mega Drive", text: "SEGA Mega Drive Classics (Bonanza Bros / Golden Axe): Lock lives inside 64KB 68000 RAM bank", deavers: false }},
      {{ id: "q_emm_1", tier: "E--", cat: "DOJO", kw: "Tutorial-x86_64.exe", text: "Cheat Engine Built-in Tutorial (Tutorial-x86_64.exe): Complete Steps 1 through 9", deavers: true }},
      {{ id: "q_emm_2", tier: "E--", cat: "GAME", kw: "PwnAdventure", text: "Squally / PwnAdventure 3: Solve live x86 assembly puzzles & UE3 GameLogic.dll speed patches", deavers: false }},
      {{ id: "q_emm_3", tier: "E--", cat: "SOFT", kw: "Microcorruption", text: "Microcorruption Embedded CTF: Solve Tutorial, New Orleans, Sydney & Hanoi MSP430 locks", deavers: false }},
      {{ id: "q_em_1", tier: "E-", cat: "DOJO", kw: "lab03_2d_grid_maze", text: "[In-Repo Lab 03] Locate the 36-byte board[6][6] in Hex View & collect all 3 Relics (0x77) avoiding Traps (0x8F)", deavers: true }},
      {{ id: "q_em_2", tier: "E-", cat: "GAME", kw: "winmine.exe", text: "Windows Minesweeper (winmine.exe) & 3D Pinball Space Cadet: Reveal static 2D mine grid & lock balls", deavers: false }},
      {{ id: "q_em_3", tier: "E-", cat: "SOFT", kw: "Scintilla.dll", text: "Notepad++ / HxD (Scintilla.dll): Locate active text buffer in RAM & trace Win32 SendMessageW IDs", deavers: false }},
      {{ id: "q_e_1", tier: "E", cat: "DOJO", kw: "lab04_multilevel_pointers", text: "[In-Repo Lab 04] Build a 3-level pointer chain from g_WorldManager that survives 5 Heap floor reallocations", deavers: true }},
      {{ id: "q_e_2", tier: "E", cat: "DOJO", kw: "crackme02_serial_math", text: "[In-Repo Crackme 02] Reverse ValidateSerialKey() in Ghidra & write a Python Keygen for AAAA-BBBB-CCCC", deavers: true }},
      {{ id: "q_e_3", tier: "E", cat: "TOOL", kw: "external_memory_trainer", text: "[Tool 01] Compile & run external_memory_trainer.exe (OpenProcess + RPM/WPM + ResolvePointerChain)", deavers: false }},
      {{ id: "q_e_4", tier: "E", cat: "GAME", kw: "AssaultCube", text: "Aim Hero & AssaultCube: Locate LocalPlayer, EntityList, 3D target coords (X,Y,Z) & ViewAngles", deavers: false }},
      {{ id: "q_ep_1", tier: "E+", cat: "DOJO", kw: "lab05_code_injection", text: "[In-Repo Lab 05] NOP ConsumeStamina() subtraction & inject Auto Assembler code cave into GainExperience()", deavers: true }},
      {{ id: "q_ep_2", tier: "E+", cat: "GAME", kw: "PvZ.CT", text: "Plants vs. Zombies GOTY (PvZ.CT): AOB Infinite Sun, Instant Recharge, Immortal Plants & Lua Speedhack", deavers: true }},
      {{ id: "q_ep_3", tier: "E+", cat: "GAME", kw: "Castle Crashers", text: "Castle Crashers & Deponia: Character XP/Stat structs, juggle physics & Visionaire 2D inventory arrays", deavers: false }},
      {{ id: "q_ep_4", tier: "E+", cat: "TOOL", kw: "pe_and_aob_scanner", text: "[Tool 04-A] Scan binaries for wildcard AOB signatures & section entropy with pe_and_aob_scanner.py", deavers: false }},
      {{ id: "q_dm_1", tier: "D-", cat: "GAME", kw: "DOOM + DOOM II", text: "DOOM + DOOM II (id Tech 1 / KEX): Fixed-point (16.16) physics, mobj_t actor structs & god-mode bitflags", deavers: false }},
      {{ id: "q_dm_2", tier: "D-", cat: "GAME", kw: "Duke Nukem 3D", text: "POSTAL (Classic/Redux) & Duke Nukem 3D: Isometric coordinate vectors & Build Engine sector arrays", deavers: false }},
      {{ id: "q_dm_3", tier: "D-", cat: "SOFT", kw: "7-Zip", text: "7-Zip (7z.exe / 7za.dll): Reverse 32-byte .7z signature header, CRC32 check & LZMA2 stream structs", deavers: false }},
      {{ id: "q_d_1", tier: "D", cat: "DOJO", kw: "lab06_shared_code_filter", text: "[In-Repo Lab 06] Write a shared-code factionId ([rcx+08]) filter in ApplySharedDamage for God Mode + 1-Hit Kill", deavers: true }},
      {{ id: "q_d_2", tier: "D", cat: "DOJO", kw: "crackme03_xor_rol", text: "[In-Repo Crackme 03] Invert the ROL8 + position-XOR loop in Python to decrypt the 20-char rune", deavers: true }},
      {{ id: "q_d_3", tier: "D", cat: "GAME", kw: "UnrealTournament_UT99.CT", text: "Unreal Tournament 99 (UnrealTournament_UT99.CT): UObject/APawn hierarchy & smart shared damage filter", deavers: true }},
      {{ id: "q_d_4", tier: "D", cat: "GAME", kw: "Half-Life 1", text: "Half-Life 1 / CS 1.6 / POSTAL 2: GoldSrc cl_entity_s array, recoil punch angles & UE2 UPawn linked lists", deavers: false }},
      {{ id: "q_d_5", tier: "D", cat: "SOFT", kw: "WinRAR", text: "WinRAR (rar.exe): Audit RAR5 magic header parser & Win32 DialogBoxParamW trial evaluation flow", deavers: false }},
      {{ id: "q_dp_1", tier: "D+", cat: "GAME", kw: "Chaos Theory", text: "Splinter Cell: Chaos Theory & Far Cry 1: Lock stealth light/acoustic floats & CryEngine 1 stamina", deavers: false }},
      {{ id: "q_dp_2", tier: "D+", cat: "GAME", kw: "SPORE", text: "SPORE / SimCity 4 / LEGO Star Wars & Batman: Bypass creature complexity limit & 64-bit stud counters", deavers: false }},
      {{ id: "q_dp_3", tier: "D+", cat: "SOFT", kw: "IOLI Crackme", text: "IOLI Crackme Suite (0x00 to 0x09): Solve all 10 academic x86 crackmes in Ghidra/IDA", deavers: false }},
      {{ id: "q_cm_1", tier: "C-", cat: "DOJO", kw: "lab07_rtti_and_vmt", text: "[In-Repo Lab 07] Map AdventurerAccount in ReClass.NET & swap vptr (+0x00) to GrandmasterAccount VMT", deavers: true }},
      {{ id: "q_cm_2", tier: "C-", cat: "GAME", kw: "isaac-ng.CT", text: "The Binding of Isaac: Repentance (isaac-ng.CT): Entity_Player struct, heart bitmasks & stat lock", deavers: true }},
      {{ id: "q_cm_3", tier: "C-", cat: "GAME", kw: "Geometry Dash", text: "Geometry Dash / Barony / Chasm / UBERMOSH: Cocos2d-x PlayLayer::destroyPlayer noclip & voxel stats", deavers: false }},
      {{ id: "q_cm_4", tier: "C-", cat: "SOFT", kw: "Bomb Lab", text: "CMU CS:APP Binary Bomb Lab (bomb): Defuse all 6 x86_64 assembly phases in GDB/Ghidra", deavers: false }},
      {{ id: "q_c_1", tier: "C", cat: "DOJO", kw: "crackme04_binary_license", text: "[In-Repo Crackme 04] Reverse 24-byte BinaryLicenseHeader struct & forge license.dat with struct.pack", deavers: true }},
      {{ id: "q_c_2", tier: "C", cat: "GAME", kw: "StreetsOfRogue_v98.CT", text: "Streets of Rogue v98 (StreetsOfRogue_v98.CT): Unity Mono Dissector, Agent/Stat classes & EXP hooks", deavers: true }},
      {{ id: "q_c_3", tier: "C", cat: "GAME", kw: "Punch Club", text: "Punch Club 1&2 / Graveyard Keeper / Enter the Gungeon: Decompile Assembly-CSharp.dll in dnSpyEx", deavers: false }},
      {{ id: "q_c_4", tier: "C", cat: "GAME", kw: "Stardew Valley", text: "Stardew Valley & Terraria: JIT signature scanning for Terraria.Player::Update & wing flight time", deavers: false }},
      {{ id: "q_cp_1", tier: "C+", cat: "GAME", kw: "Lethal Company", text: "Lethal Company & Unturned: Write custom BepInEx + Harmony C# runtime hooks (PlayerControllerB)", deavers: false }},
      {{ id: "q_cp_2", tier: "C+", cat: "GAME", kw: "Subnautica", text: "Subnautica: Below Zero / RimWorld / ULTRAKILL: LiveMixin health, OxygenManager & Harmony prefixes", deavers: false }},
      {{ id: "q_cp_3", tier: "C+", cat: "SOFT", kw: "KeePass", text: "KeePass 2.x (KDBX v4 Vault): Audit KDBX 4.0 binary header, Argon2d params & ProtectedBinary XOR RAM", deavers: false }},
      {{ id: "q_bm_1", tier: "B-", cat: "DOJO", kw: "lab08_3d_aim_and_w2s", text: "[In-Repo Lab 08] Compute 3D Camera Pitch/Yaw Euler angles & 4x4 ViewMatrix W2S to hit all 3 Phantom Drones", deavers: false }},
      {{ id: "q_bm_2", tier: "B-", cat: "GAME", kw: "Skyrim Special Edition", text: "Skyrim Special Edition & Mount & Blade: Warband: PlayerCharacter singleton, ActorValueOwner VMT & SKSE", deavers: false }},
      {{ id: "q_bm_3", tier: "B-", cat: "SOFT", kw: "sqlite3.dll", text: "SQLite3 Engine (sqlite3.dll): Reverse 100-byte DB header, B-Tree pages & sqlite3VdbeExec bytecode VM", deavers: false }},
      {{ id: "q_b_1", tier: "B", cat: "DOJO", kw: "crackme05_antidebug_crc", text: "[In-Repo Crackme 05] Bypass IsDebuggerPresent, PEB & 0xCC INT3 scanner using Hardware Breakpoints (DR0-DR3)", deavers: false }},
      {{ id: "q_b_2", tier: "B", cat: "GAME", kw: "Garry's Mod", text: "CS: Source / Garry's Mod / Half-Life 2: Dump Source Netvars, hook CreateMove VMT & extract [3][4] bones", deavers: false }},
      {{ id: "q_b_3", tier: "B", cat: "GAME", kw: "Spec Ops: The Line", text: "Spec Ops: The Line / A Story About My Uncle / Injustice: UE3 GObjects & GNames scanning", deavers: false }},
      {{ id: "q_b_4", tier: "B", cat: "SOFT", kw: "PuTTY", text: "PuTTY & WinSCP (SSH Client): Locate in-memory SSH session keys & hook cleartext send/recv buffers", deavers: false }},
      {{ id: "q_bp_1", tier: "B+", cat: "DOJO", kw: "lab09_internal_hook", text: "[In-Repo Lab 09] Inject internal_hook_lab09.dll to invoke Engine_SpawnMythicChest(0x1337BEEF) internally", deavers: false }},
      {{ id: "q_bp_2", tier: "B+", cat: "GAME", kw: "Euro Truck Simulator 2", text: "Euro Truck Simulator 2 & Assetto Corsa: SCS Telemetry shared memory, speed limiter & physics structs", deavers: false }},
      {{ id: "q_bp_3", tier: "B+", cat: "GAME", kw: "Grand Theft Auto V", text: "GTA V Legacy (Story Mode) & HITMAN 2: RAGE WorldPtr/ReplayInterface & Glacier 2 ZActor RTTI", deavers: false }},
      {{ id: "q_bp_4", tier: "B+", cat: "SOFT", kw: "libavcodec", text: "VLC Media Player & FFmpeg (libavcodec): Audit MP4/MKV moov/trak box demuxers & SIMD decode loops", deavers: false }},
      {{ id: "q_am_1", tier: "A-", cat: "GAME", kw: "KovaaK", text: "KovaaK's & Escape the Backrooms: Dump UE4 SDK with Dumper-7, traverse GWorld->Actors & hook ProcessEvent", deavers: false }},
      {{ id: "q_am_2", tier: "A-", cat: "GAME", kw: "Palworld", text: "Palworld & Manor Lords & PEAK: UE5 FNamePool decryption, Pal capture formulas & regional wealth", deavers: false }},
      {{ id: "q_am_3", tier: "A-", cat: "SOFT", kw: "NtQuerySystemInformation", text: "Sysinternals Procmon / System Informer: Audit undocumented ntdll.dll (NtQuerySystemInformation) calls", deavers: false }},
      {{ id: "q_a_1", tier: "A", cat: "DOJO", kw: "crackme06_custom_vm", text: "[In-Repo Crackme 06] Disassemble g_BytecodeProgram[] in our 12-opcode Custom Stack VM to recover 'VM_KING!'", deavers: false }},
      {{ id: "q_a_2", tier: "A", cat: "GAME", kw: "Aimlabs", text: "Aimlabs & Slime Rancher 2: Run Il2CppDumper on GameAssembly.dll & hook stripped native methods with MinHook", deavers: false }},
      {{ id: "q_a_3", tier: "A", cat: "SOFT", kw: "libwireshark", text: "Wireshark (libwireshark.dll): Reverse dissector tables & write a custom game protocol dissector", deavers: false }},
      {{ id: "q_ap_1", tier: "A+", cat: "DOJO", kw: "lab10_integrity_boss", text: "[In-Repo Lab 10 BOSS] Defeat Archon of Silicon without tripping .text CRC32 Guard (VMT hook or XOR math)", deavers: false }},
      {{ id: "q_ap_2", tier: "A+", cat: "GAME", kw: "PAYDAY 2", text: "PAYDAY 2 & Don't Starve Together: Hook LuaJIT / lua_State* bridges (SuperBLT / ThePlayer structs)", deavers: false }},
      {{ id: "q_ap_3", tier: "A+", cat: "GAME", kw: "Civilization VI", text: "Civilization VI / SAO: Hollow Realization / Dragon Age: Inquisition: Frostbite 3 TypeInfo & Fog of War", deavers: false }},
      {{ id: "q_ap_4", tier: "A+", cat: "SOFT", kw: "UPX", text: "UPX Manual Unpacking Lab: Trace tail-jump to OEP in x64dbg, dump process & rebuild IAT with Scylla", deavers: false }},
      {{ id: "q_sm_1", tier: "S-", cat: "GAME", kw: "Elden Ring", text: "Dark Souls III / Sekiro / Elden Ring (Offline): WorldChrMan, CSChrIns, i-frame flags & Param tables", deavers: false }},
      {{ id: "q_sm_2", tier: "S-", cat: "GAME", kw: "Armored Core VI", text: "Armored Core VI & Monster Hunter: World: Dantelion ACS stagger gauges & MT Framework part thresholds", deavers: false }},
      {{ id: "q_sm_3", tier: "S-", cat: "SOFT", kw: "Blender", text: "Blender (.blend SDNA) & Godot Engine (ClassDB): Reverse serialized C struct DNA blocks & reflection", deavers: false }},
      {{ id: "q_s_1", tier: "S", cat: "DOJO", kw: "crackme07_ollvm_mba", text: "[In-Repo Crackme 07] Simplify Mixed Boolean-Arithmetic (MBA) & deflatten the O-LLVM state machine", deavers: false }},
      {{ id: "q_s_2", tier: "S", cat: "GAME", kw: "Factorio", text: "Factorio / Noita / Teardown / Dwarf Fortress: Custom SoA slab allocators & cellular automata pixel grids", deavers: false }},
      {{ id: "q_s_3", tier: "S", cat: "SOFT", kw: "PyInstaller", text: "PyInstaller & Electron V8 Snapshots: Extract CArchive .pyc code objects & repair magic headers", deavers: false }},
      {{ id: "q_sp_1", tier: "S+", cat: "GAME", kw: "Breath of the Wild", text: "Zelda: BOTW (Cemu PowerPC Big-Endian) & TOTK (Ryujinx ARM64): Cross-arch memory & instruction patching", deavers: false }},
      {{ id: "q_sp_2", tier: "S+", cat: "GAME", kw: "Bloodborne", text: "Bloodborne (shadPS4) & Persona 5 (RPCS3 Cell SPU): System V AMD64 .sprx modules & 0x300000000 RAM", deavers: false }},
      {{ id: "q_sp_3", tier: "S+", cat: "SOFT", kw: "QEMU", text: "QEMU / Unicorn Engine (TCG JIT): Trace how guest ARM64/MIPS blocks translate to host x86_64 code", deavers: false }},
      {{ id: "q_ssm_1", tier: "SS-", cat: "GAME", kw: "Lineage 2", text: "Lineage 2 Chronicle 2 (L2.exe & Study Server): Blowfish/RSA packet crypto & opcode reconstruction", deavers: false }},
      {{ id: "q_ssm_2", tier: "SS-", cat: "GAME", kw: "osu!", text: "osu! (Offline Framework) & Minecraft Java (JNI/JVMTI): .osr LZMA replay parser & C++ JVM attachment", deavers: false }},
      {{ id: "q_ssm_3", tier: "SS-", cat: "SOFT", kw: "OpenSSL", text: "OpenSSL (libcrypto) & libsodium: Identify AES-NI, SHA-256 constants & ChaCha20 quarter-rounds in stripped bins", deavers: false }},
      {{ id: "q_ss_1", tier: "SS", cat: "TOOL", kw: "ChaCha20 Packer", text: "Custom ELF64/PE64 ChaCha20 Packer & Reflective Loader: Trace memfd_create/VirtualAlloc & auto-unpack", deavers: false }},
      {{ id: "q_ss_2", tier: "SS", cat: "GAME", kw: "No Man's Sky", text: "No Man's Sky & Vintage SecuROM/SafeDisc Binaries: Procedural voxel seeds, OEP recovery & IAT fixing", deavers: false }},
      {{ id: "q_ss_3", tier: "SS", cat: "SOFT", kw: "FLARE-On", text: "Mandiant FLARE-On CTF Challenges (Stages 1 to 5): Multi-layered PE, custom encoding & shellcode analysis", deavers: false }},
      {{ id: "q_ssp_1", tier: "SS+", cat: "GAME", kw: "Red Dead Redemption 2", text: "Red Dead Redemption 2 (Offline Checksum Study): Analyze Arxan .text integrity threads & stealth VMT hooks", deavers: false }},
      {{ id: "q_ssp_2", tier: "SS+", cat: "DOJO", kw: "VMProtect", text: "VMProtect v2/v3 & Themida CrackMes: Trace VM_Enter, log VIP handler dispatches & recover stolen OEP bytes", deavers: false }},
      {{ id: "q_ssp_3", tier: "SS+", cat: "TOOL", kw: "Frida", text: "Write a Dynamic Binary Instrumentation (Frida / Pin) tracer to log virtualized API exits", deavers: false }},
      {{ id: "q_sssm_1", tier: "SSS-", cat: "DOJO", kw: "crackme08_z3_symbolic", text: "[In-Repo Crackme 08 BOSS] Solve the 10 coupled algebraic/XOR equations using Python Z3 SMT Solver ('Z3_MAGE!')", deavers: false }},
      {{ id: "q_sssm_2", tier: "SSS-", cat: "TOOL", kw: "Miasm", text: "Write an automated O-LLVM Control-Flow Deflattener & MBA Simplifier using Miasm / Triton / Z3", deavers: false }},
      {{ id: "q_sssm_3", tier: "SSS-", cat: "SOFT", kw: "angr", text: "Automated CrackMe & Bomb-Lab Solver with angr & AFL++: Symbolic bitvectors (claripy.BVS) & path pruning", deavers: false }},
      {{ id: "q_sss_1", tier: "SSS", cat: "SOFT", kw: "QEMU/KVM", text: "QEMU/KVM Virtual Machine Memory Introspection (Linux Host -> Guest): Walk x64 CR3->PML4 page tables", deavers: false }},
      {{ id: "q_sss_2", tier: "SSS", cat: "TOOL", kw: "MmCopyVirtualMemory", text: "Custom Windows Kernel Driver (Ring-0 WDK): Implement IOCTL, MmCopyVirtualMemory & EPROCESS walking", deavers: false }},
      {{ id: "q_sss_3", tier: "SSS", cat: "TOOL", kw: "EPT Shadow", text: "Custom Tiny Hypervisor (Intel VT-x / AMD-V EPT Shadow Page Hooking): Split Execute-Only vs Read views", deavers: false }},
      {{ id: "q_sssp_1", tier: "SSS+", cat: "SOFT", kw: "decomp.me", text: "Matching Decompilation (decomp.me / DevilutionX / SM64): Achieve a 100% byte-for-byte identical C++ match", deavers: false }},
      {{ id: "q_sssp_2", tier: "SSS+", cat: "GAME", kw: "Star Citizen", text: "OpenMW / OpenRCT2 / Star Citizen (64-bit Planetary Coords): Reimplement proprietary formats & physics", deavers: false }},
      {{ id: "q_sssp_3", tier: "SSS+", cat: "TOOL", kw: "SLEIGH", text: "Ghidra Custom SLEIGH Processor Module: Author a .slaspec specification for an undocumented CPU/VM", deavers: false }},
      {{ id: "q_ssspp_1", tier: "SSS++", cat: "TOOL", kw: "Remill", text: "Automated Binary Lifter (x86_64 / VM Bytecode -> LLVM IR): Strip obfuscation with LLVM opt -O3 passes", deavers: false }},
      {{ id: "q_ssspp_2", tier: "SSS++", cat: "SOFT", kw: "Glitching", text: "Silicon/Firmware Glitching & BootROM RE (ESP32-S3 / ARM Cortex-M): SPI/JTAG dump & fault injection", deavers: false }},
      {{ id: "q_ssspp_3", tier: "SSS++", cat: "GAME", kw: "Lindbergh", text: "Arcade Crypto Dongle Emulation & GPU Shader Decompiler (d3d11.dll proxy / HLSL DXBC/SPIR-V)", deavers: false }}
    ];

    const STORAGE_KEY = "re_rpg_journey_state_v2";
    const THEME_KEY = "re_dojo_theme";
    const VALID_THEMES = ["sumi", "washi", "oled", "slate", "sepia"];
    const THEME_LABELS = {{
      system: "System Auto",
      sumi: "Sumi Dark",
      washi: "Washi Light",
      oled: "Kuro OLED",
      slate: "Disassembler Slate",
      sepia: "Warm Sepia"
    }};
    let state = {{
      playerName: "New Challenger",
      checked: {{}},
      customQuests: []
    }};
    let lastGradedResult = null;
    let activeEngineChip = "";

    // Sync active theme across document attribute, color-scheme meta, topbar select, and Sync cards.
    function getStoredTheme() {{
      try {{
        const v = localStorage.getItem(THEME_KEY);
        return VALID_THEMES.includes(v) ? v : "system";
      }} catch (e) {{
        return "system";
      }}
    }}
    function applyThemeUI() {{
      const active = getStoredTheme();
      const meta = document.querySelector('meta[name="color-scheme"]');
      if (active === "system") {{
        document.documentElement.removeAttribute("data-theme");
        if (meta) meta.content = "light dark";
      }} else {{
        document.documentElement.setAttribute("data-theme", active);
        if (meta) meta.content = active === "washi" ? "light" : "dark";
      }}

      const picker = document.getElementById("themePicker");
      if (picker) picker.value = active;

      document.querySelectorAll("[data-theme-choice]").forEach(btn => {{
        btn.setAttribute("aria-pressed", String(btn.dataset.themeChoice === active));
      }});
      // Force full repaint when switching between light and dark color schemes in Chromium.
      void document.documentElement.offsetHeight;
    }}
    function setExplicitTheme(mode, silent = false) {{
      const next = VALID_THEMES.includes(mode) ? mode : "system";
      try {{
        if (next === "system") localStorage.removeItem(THEME_KEY);
        else localStorage.setItem(THEME_KEY, next);
      }} catch (e) {{}}
      applyThemeUI();
      if (!silent) showToast("Theme: " + (THEME_LABELS[next] || next));
    }}
    window.matchMedia("(prefers-color-scheme: dark)").addEventListener("change", applyThemeUI);
    window.addEventListener("storage", e => {{
      if (e.key === THEME_KEY) applyThemeUI();
    }});

    // Toggle between 8-stage mastery list and 5-axis SVG radar.
    function setSideView(mode) {{
      const stagesEl = document.getElementById("uiSkillGrid");
      const radarEl = document.getElementById("radarViewBox");
      const btnStages = document.getElementById("btnViewStages");
      const btnRadar = document.getElementById("btnViewRadar");
      const titleEl = document.getElementById("sidePanelTitle");
      const isRadar = mode === "radar";
      stagesEl.hidden = isRadar;
      radarEl.hidden = !isRadar;
      btnStages.setAttribute("aria-pressed", String(!isRadar));
      btnRadar.setAttribute("aria-pressed", String(isRadar));
      titleEl.textContent = isRadar ? "5-Axis Capability Radar" : "8-Stage Mastery Matrix";
    }}

    // Local browser persistence.
    function loadState() {{
      try {{
        const raw = localStorage.getItem(STORAGE_KEY) || localStorage.getItem("re_rpg_journey_state_v1");
        if (raw) {{
          const parsed = JSON.parse(raw);
          state.playerName = parsed.playerName || "New Challenger";
          state.checked = parsed.checked && typeof parsed.checked === "object" ? parsed.checked : {{}};
          state.customQuests = Array.isArray(parsed.customQuests) ? parsed.customQuests : [];
        }}
      }} catch (e) {{}}
      document.getElementById("uiPlayerName").value = state.playerName;
    }}

    function saveState() {{
      state.playerName = document.getElementById("uiPlayerName").value.trim() || "New Challenger";
      try {{
        localStorage.setItem(STORAGE_KEY, JSON.stringify(state));
        const pill = document.getElementById("saveStatusPill");
        if (pill) pill.textContent = "Saved " + new Date().toLocaleTimeString([], {{ hour: "2-digit", minute: "2-digit" }});
      }} catch (e) {{}}
      recalcAndRender();
    }}

    document.getElementById("uiPlayerName").addEventListener("input", saveState);

    function escapeHtml(str) {{
      return String(str)
        .replace(/&/g, "&amp;")
        .replace(/</g, "&lt;")
        .replace(/>/g, "&gt;")
        .replace(/"/g, "&quot;");
    }}

    function showToast(msg) {{
      const region = document.getElementById("toastRegion");
      if (!region) return;
      const el = document.createElement("div");
      el.className = "toast-msg";
      el.textContent = msg;
      region.appendChild(el);
      setTimeout(() => el.remove(), 3000);
    }}

    function copyTextById(id, okMsg) {{
      const el = document.getElementById(id);
      if (!el) return;
      const txt = el.textContent || "";
      if (navigator.clipboard && navigator.clipboard.writeText) {{
        navigator.clipboard.writeText(txt).then(() => showToast(okMsg)).catch(() => showToast("Copy failed: select text manually"));
      }} else {{
        showToast("Clipboard unavailable in this context");
      }}
    }}

    // Progression and tier breakthrough math (3 same-tier or 1 higher-tier clears tier).
    function getAllQuests() {{
      const top200Quests = TOP200_GAMES.map(g => ({{
        id: "top200_" + g.rank,
        tier: g.tier,
        cat: "GAME",
        kw: g.title.split(" ")[0],
        text: `[Top #${{g.rank}}] ${{g.title}} (${{g.engine}}): ${{g.what_to_find}}`,
        isTop200: true
      }}));
      return DEFAULT_QUESTS.concat(state.customQuests || []).concat(top200Quests);
    }}

    function scoreToTierObj(score) {{
      const s = Math.max(0.5, Math.min(10.0, Math.round(score * 10) / 10));
      for (const t of TIER_META) {{
        if (s >= t.lo - 0.01 && s <= t.hi + 0.01) return t;
      }}
      return TIER_META[TIER_META.length - 1];
    }}

    function calculateProgression() {{
      const quests = getAllQuests();
      const counts = {{}};
      TIER_META.forEach(t => counts[t.code] = {{ checked: 0, total: 0, tp: 0, cleared: false }});

      let totalChecked = 0;
      let totalExp = 0;
      let dojoDone = 0;
      let top200Done = 0;

      quests.forEach(q => {{
        if (!counts[q.tier]) return;
        counts[q.tier].total++;
        if (state.checked[q.id]) {{
          counts[q.tier].checked++;
          totalChecked++;
          if (q.cat === "DOJO") dojoDone++;
          if (String(q.id).startsWith("top200_")) top200Done++;
          const meta = TIER_META.find(m => m.code === q.tier);
          if (meta) totalExp += meta.exp;
        }}
      }});

      const clearedIndices = [];
      TIER_META.forEach((t, i) => {{
        const samePts = counts[t.code].checked;
        let higherPts = 0;
        for (let j = i + 1; j < TIER_META.length; j++) {{
          higherPts += counts[TIER_META[j].code].checked * 3;
        }}
        counts[t.code].tp = samePts + higherPts;
        if (counts[t.code].tp >= 3) {{
          counts[t.code].cleared = true;
          clearedIndices.push(i);
        }}
      }});

      let curIdx = 0;
      if (clearedIndices.length > 0) {{
        const highestCleared = Math.max(...clearedIndices);
        curIdx = Math.min(TIER_META.length - 1, highestCleared + 1);
      }}

      return {{
        counts,
        totalChecked,
        dojoDone,
        top200Done,
        totalQuests: DEFAULT_QUESTS.length + (state.customQuests || []).length,
        totalExp,
        clearedCount: clearedIndices.length,
        curIdx,
        curTier: TIER_META[curIdx]
      }};
    }}

    function renderCharacterSheet(prog) {{
      const orbEl = document.getElementById("uiRankOrb");
      orbEl.textContent = prog.curTier.code;
      orbEl.classList.toggle("is-wide", prog.curTier.code.length >= 4);
      document.getElementById("uiClassTitle").innerHTML =
        `Tier ${{escapeHtml(prog.curTier.code)}}: <span>${{escapeHtml(prog.curTier.title)}}</span>`;
      document.getElementById("uiTiersCleared").textContent =
        `${{prog.clearedCount}} / ${{TIER_META.length}}`;
      document.getElementById("uiTotalExp").textContent =
        `${{prog.totalExp.toLocaleString("en-US")}} EXP`;
      document.getElementById("uiQuestsDone").textContent = String(prog.totalChecked);

      const pct = Math.round((prog.clearedCount / TIER_META.length) * 100);
      document.getElementById("uiCampaignBar").style.width = `${{pct}}%`;
      document.getElementById("uiProgressTrack").setAttribute("aria-valuenow", String(pct));

      const curTp = Math.min(3, prog.counts[prog.curTier.code].tp);
      document.getElementById("uiTrialLabel").textContent =
        `Tier ${{prog.curTier.code}} trial (3 same-tier or 1 higher-tier breakthrough):`;
      document.getElementById("uiTpStatus").textContent = `${{curTp}} / 3 TP`;
      [1, 2, 3].forEach(n => {{
        const pip = document.getElementById("pip" + n);
        if (pip) pip.classList.toggle("filled", curTp >= n);
      }});

      const nextTierObj = TIER_META[Math.min(TIER_META.length - 1, prog.curIdx + 1)];
      document.getElementById("teleDojoDone").textContent = `${{prog.dojoDone}} / 18`;
      document.getElementById("teleTop200Done").textContent = `${{prog.top200Done}} / 200`;
      document.getElementById("teleNextRank").textContent =
        prog.curIdx >= TIER_META.length - 1 ? "MAX" : nextTierObj.code;

      const poly = document.getElementById("radarDataPoly");
      if (poly) {{
        const ratio = Math.max(0.2, Math.min(1.0, (prog.curIdx + 2) / TIER_META.length));
        const rArch = Math.min(1.0, ratio * 1.15);
        const rPtr  = Math.min(1.0, ratio * 1.10);
        const rHook = Math.min(1.0, ratio * 1.05);
        const rObf  = Math.min(1.0, Math.max(0.18, ratio * 0.85));
        const rRing = Math.min(1.0, Math.max(0.18, ratio * 0.75));
        const p1 = `130,${{(108 - 80 * rArch).toFixed(1)}}`;
        const p2 = `${{(130 + 84 * rPtr).toFixed(1)}},${{(108 - 24 * rPtr).toFixed(1)}}`;
        const p3 = `${{(130 + 52 * rHook).toFixed(1)}},${{(108 + 66 * rHook).toFixed(1)}}`;
        const p4 = `${{(130 - 52 * rObf).toFixed(1)}},${{(108 + 66 * rObf).toFixed(1)}}`;
        const p5 = `${{(130 - 84 * rRing).toFixed(1)}},${{(108 - 24 * rRing).toFixed(1)}}`;
        poly.setAttribute("points", `${{p1}} ${{p2}} ${{p3}} ${{p4}} ${{p5}}`);
      }}

      const skills = [
        {{ name: "1. Memory & Bitmasks", ok: prog.totalChecked >= 1 }},
        {{ name: "2. Pointers & AutoAsm", ok: prog.curIdx >= 5 }},
        {{ name: "3. Shared Code Filters", ok: prog.curIdx >= 8 }},
        {{ name: "4. Unity Mono & .NET", ok: prog.curIdx >= 11 }},
        {{ name: "5. C++ VMT & DLL Hooks", ok: prog.curIdx >= 14 }},
        {{ name: "6. UE4/5 SDK & 3D W2S", ok: prog.curIdx >= 16 }},
        {{ name: "7. IL2CPP & Custom VMs", ok: prog.curIdx >= 18 }},
        {{ name: "8. Z3, O-LLVM & VMI", ok: prog.curIdx >= 25 }}
      ];
      const checkSvg = '<svg class="skill-dot" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" aria-hidden="true"><polyline points="20 6 9 17 4 12"/></svg>';
      const lockSvg = '<svg class="skill-dot" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true"><circle cx="12" cy="12" r="5"/></svg>';
      document.getElementById("uiSkillGrid").innerHTML = skills.map(s =>
        `<li class="skill-item ${{s.ok ? 'unlocked' : ''}}">${{s.ok ? checkSvg : lockSvg}}<span>${{s.name}}</span></li>`
      ).join("");
    }}

    // Campaign quest list rendering and filter reset.
    function resetQuestFilters() {{
      document.getElementById("searchBox").value = "";
      document.getElementById("catFilter").value = "ALL";
      document.getElementById("statusFilter").value = "ALL";
      renderTiers();
    }}

    function renderTiers() {{
      const prog = calculateProgression();
      renderCharacterSheet(prog);

      const query = document.getElementById("searchBox").value.toLowerCase().trim();
      const catF = document.getElementById("catFilter").value;
      const statF = document.getElementById("statusFilter").value;
      const quests = DEFAULT_QUESTS.concat(state.customQuests || []);

      const container = document.getElementById("tiersContainer");
      container.innerHTML = "";

      let renderedTiers = 0;
      let renderedQuests = 0;
      const clearedCheck = '<svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" aria-hidden="true"><polyline points="20 6 9 17 4 12"/></svg>';

      TIER_META.forEach(t => {{
        const c = prog.counts[t.code];
        if (statF === "LOCKED" && c.cleared) return;
        if (statF === "CLEARED" && !c.cleared) return;

        const tierQuests = quests.filter(q => {{
          if (q.tier !== t.code) return false;
          if (catF !== "ALL" && q.cat !== catF) return false;
          if (query && !q.text.toLowerCase().includes(query) && !t.title.toLowerCase().includes(query) && !t.code.toLowerCase().includes(query)) return false;
          return true;
        }});
        if (tierQuests.length === 0) return;

        const tpDisplay = Math.min(3, c.tp);
        const card = document.createElement("article");
        const deferClass = renderedTiers >= 3 ? "deferred-tier" : "";
        renderedTiers++;
        renderedQuests += tierQuests.length;
        card.className = `tier-card ${{c.cleared ? 'cleared' : ''}} ${{deferClass}}`.trim();

        card.innerHTML = `
          <div class="tier-header">
            <div class="tier-title-group">
              <span class="tier-code">Tier ${{escapeHtml(t.code)}}</span>
              <span class="tier-name">${{escapeHtml(t.title)}}</span>
              <span class="tier-meta">${{escapeHtml(t.act)}} | Diff ${{t.diff.toFixed(1)}}/10 | +${{t.exp}} EXP</span>
            </div>
            <span class="tier-status ${{c.cleared ? 'is-cleared' : ''}}">
              ${{c.cleared ? `${{clearedCheck}} Cleared` : `${{tpDisplay}} / 3 TP`}}
            </span>
          </div>
          <ul class="quest-list">
            ${{tierQuests.map(q => {{
              const isDone = !!state.checked[q.id];
              const catLabel = q.cat === "DOJO" ? "DOJO" : q.cat === "GAME" ? "GAME" : q.cat === "SOFT" ? "SOFT" : "TOOL";
              const catCls = q.cat === "DOJO" ? "cat-dojo" : "";
              return `
                <li class="quest-li">
                  <label class="quest-row ${{isDone ? 'done' : ''}}">
                    <input type="checkbox" ${{isDone ? 'checked' : ''}} onchange="toggleQuest('${{q.id}}')" />
                    <span class="q-cat ${{catCls}}">${{catLabel}}</span>
                    <span class="q-text">${{escapeHtml(q.text)}}</span>
                  </label>
                </li>
              `;
            }}).join("")}}
          </ul>
        `;
        container.appendChild(card);
      }});

      document.getElementById("questFilterCount").textContent =
        `${{renderedQuests}} quests in ${{renderedTiers}} tiers`;

      if (renderedTiers === 0) {{
        container.innerHTML = `
          <div class="empty-state">
            <h3>No campaign quests match</h3>
            <p>Adjust your search text, category filter, or tier status to see matching quests.</p>
            <button type="button" class="btn btn-secondary" onclick="resetQuestFilters()">Reset filters</button>
          </div>
        `;
      }}

      renderTop200();
      renderScoreboard(prog);
    }}

    function toggleQuest(id) {{
      state.checked[id] = !state.checked[id];
      if (!state.checked[id]) delete state.checked[id];
      saveState();
    }}

    // Top 200 offline games table and engine chips.
    function setEngineChip(engineKeyword, btn) {{
      activeEngineChip = engineKeyword.toLowerCase();
      document.querySelectorAll(".chip-btn").forEach(b => b.setAttribute("aria-pressed", "false"));
      if (btn) btn.setAttribute("aria-pressed", "true");
      renderTop200();
    }}

    function resetTop200Filters() {{
      document.getElementById("top200Search").value = "";
      document.getElementById("top200TierFilter").value = "ALL";
      activeEngineChip = "";
      const chips = document.querySelectorAll(".chip-btn");
      chips.forEach((b, idx) => b.setAttribute("aria-pressed", String(idx === 0)));
      renderTop200();
    }}

    function renderTop200() {{
      const q = (document.getElementById("top200Search").value || "").toLowerCase().trim();
      const tf = document.getElementById("top200TierFilter").value;
      const tbody = document.getElementById("top200Body");
      const tableRegion = document.getElementById("top200TableRegion");
      const emptyBox = document.getElementById("top200Empty");
      if (!tbody) return;

      const groupMap = {{
        NOVICE: ["F+", "E--", "E-", "E", "E+"],
        FRONTIER: ["D-", "D", "D+"],
        MANAGED: ["C-", "C", "C+"],
        AAA: ["B-", "B", "B+"],
        MODERN: ["A-", "A", "A+"],
        ELITE: ["S-", "S", "S+", "SS-", "SS", "SS+", "SSS-", "SSS", "SSS+", "SSS++"]
      }};

      const filtered = TOP200_GAMES.filter(g => {{
        if (tf !== "ALL" && groupMap[tf] && !groupMap[tf].includes(g.tier)) return false;
        if (activeEngineChip && !g.engine.toLowerCase().includes(activeEngineChip) && !g.what_to_find.toLowerCase().includes(activeEngineChip)) return false;
        if (q && !(g.title.toLowerCase().includes(q) || g.engine.toLowerCase().includes(q) || g.what_to_find.toLowerCase().includes(q) || g.tier.toLowerCase() === q)) return false;
        return true;
      }});

      document.getElementById("top200Count").textContent = `Showing ${{filtered.length}} of ${{TOP200_GAMES.length}}`;

      if (filtered.length === 0) {{
        tableRegion.hidden = true;
        emptyBox.hidden = false;
        tbody.innerHTML = "";
        return;
      }}
      tableRegion.hidden = false;
      emptyBox.hidden = true;

      tbody.innerHTML = filtered.map(g => {{
        const qid = "top200_" + g.rank;
        const done = !!state.checked[qid];
        const cleanTitle = g.title.replace(/⭐|✅/g, "").trim();
        return `
          <tr class="${{done ? 'row-done' : ''}}">
            <td><input type="checkbox" aria-label="Mark ${{escapeHtml(cleanTitle)}} completed" ${{done ? 'checked' : ''}} onchange="toggleQuest('${{qid}}')" /></td>
            <td class="mono">#${{escapeHtml(g.rank)}}</td>
            <th scope="row">${{escapeHtml(cleanTitle)}}</th>
            <td style="color:var(--ink-muted);">${{escapeHtml(g.engine)}}</td>
            <td><span class="tier-code">${{escapeHtml(g.tier)}}</span></td>
            <td class="mono" style="color:var(--accent); font-weight:600;">${{escapeHtml(g.diff)}}</td>
            <td>${{escapeHtml(g.what_to_find)}}</td>
          </tr>
        `;
      }}).join("");
    }}

    // 5-axis target calculator and JSON generator.
    function updateRubricPreview() {{
      const a1 = parseFloat(document.getElementById("axArch").value);
      const a2 = parseFloat(document.getElementById("axMem").value);
      const a3 = parseFloat(document.getElementById("axEng").value);
      const a4 = parseFloat(document.getElementById("axProt").value);
      const a5 = parseFloat(document.getElementById("axPriv").value);
      const total = Math.min(10.0, Math.max(0.5, +(a1 + a2 + a3 + a4 + a5).toFixed(1)));
      const tObj = scoreToTierObj(total);
      document.getElementById("rubricPreview").innerHTML =
        `Score: <span>${{total.toFixed(1)}} / 10.0</span> | Assigned: <span>Tier ${{escapeHtml(tObj.code)}} (${{escapeHtml(tObj.title)}})</span>`;
      return {{
        total,
        tier: tObj.code,
        rubric: {{
          arch_symbols: a1,
          memory_indirection: a2,
          engine_complexity: a3,
          binary_protection: a4,
          privilege_boundary: a5
        }}
      }};
    }}

    function addCustomTargetToLog() {{
      const title = document.getElementById("addTitle").value.trim() || "Custom RE Target";
      const cat = document.getElementById("addCat").value;
      const quest = document.getElementById("addQuest").value.trim() || "Reverse structures, memory pointers, and control flow";
      const {{ total, tier, rubric }} = updateRubricPreview();

      const newQ = {{
        id: "cust_" + Date.now(),
        tier: tier,
        cat: cat,
        kw: title,
        text: `[Custom ${{total.toFixed(1)}}/10] ${{title}}: ${{quest}}`
      }};
      state.customQuests.push(newQ);
      state.checked[newQ.id] = true;
      saveState();

      const jsonSnippet = {{
        id: newQ.id,
        title: title,
        category: cat === "GAME" ? "Game" : cat === "DOJO" ? "Crackme" : "Software",
        computed_tier: tier,
        computed_score: total,
        rubric: rubric,
        quest: quest,
        completed: true
      }};
      document.getElementById("jsonOutput").textContent = JSON.stringify(jsonSnippet, null, 2);
      showToast(`Added ${{title}} (Tier ${{tier}}) to your quest log`);
    }}

    // Static regex/AST evaluator for .CT XML, C++ trainers/DLLs, and Python solvers.
    function gradeArtifactText(text, filename) {{
      const lowerName = (filename || "").toLowerCase();
      const isCT = lowerName.endsWith(".ct") || lowerName.endsWith(".cea") || text.includes("<CheatTable") || text.includes("[ENABLE]");
      const ev = {{ a1: [], a2: [], a3: [], a4: [], a5: [] }};
      let a1 = 0.4, a2 = 0.2, a3 = 0.2, a4 = 0.0, a5 = 0.0;
      let metricsText = "";

      if (isCT) {{
        const activeText = text.replace(/\\{{[\\s\\S]*?\\}}/g, "");
        const lowAll = text.toLowerCase();

        const offsetBlocks = text.match(/<Offsets>[\\s\\S]*?<\\/Offsets>/gi) || [];
        let maxPtrDepth = 0;
        offsetBlocks.forEach(blk => {{
          const offs = blk.match(/<Offset>/gi) || [];
          if (offs.length > maxPtrDepth) maxPtrDepth = offs.length;
        }});

        const dispMatches = [...activeText.matchAll(/\\[(?:e?[a-z]{{2,3}}|r[a-z0-9]{{1,2}})\\+([0-9a-fA-F]{{2,8}})\\]/g)];
        const allDispMatches = [...text.matchAll(/\\[(?:e?[a-z]{{2,3}}|r[a-z0-9]{{1,2}})\\+([0-9a-fA-F]{{2,8}})\\]/g)];
        const maxDisp = dispMatches.reduce((m, x) => Math.max(m, parseInt(x[1], 16)), 0);
        const maxContextDisp = allDispMatches.reduce((m, x) => Math.max(m, parseInt(x[1], 16)), 0);

        const aobCount = (activeText.match(/\\baobscan(?:module|region)?\\b/gi) || []).length;
        const allocCount = (activeText.match(/\\balloc\\s*\\(/gi) || []).length;
        const luaCount = (text.match(/\\{{\\$lua\\}}|<LuaScript>/gi) || []).length;
        const nearAlloc64 = (activeText.match(/alloc\\s*\\(\\s*\\w+\\s*,\\s*\\$?[0-9a-fA-F]+\\s*,\\s*\\w+\\s*\\)/gi) || []).length;
        const cmpBranches = (activeText.match(/\\b(cmp|test)\\b[\\s\\S]*?\\b(je|jne|jz|jnz|jg|jl|ja|jb|jle|jge|jbe|jnl)\\b/gi) || []).length;

        if (/big endian|cemu|rpcs3|ryujinx|arm64|powerpc/i.test(lowAll)) {{
          a1 = 2.0; ev.a1.push("Cross-ISA emulator or big-endian target (2.0)");
        }} else if (/gameassembly\\.dll|il2cpp|global-metadata/i.test(lowAll)) {{
          a1 = 1.7; ev.a1.push("Unity IL2CPP native assembly (1.7)");
        }} else if (/gobjects|gnames|uworld|fnamepool|processevent/i.test(lowAll)) {{
          a1 = 1.5; ev.a1.push("Unreal Engine 4/5 reflection (1.5)");
        }} else if (/unityplayer\\.dll|mono_|launchmonodatacollector/i.test(lowAll) || (/\\b(rax|rcx|rdx|r8|r9|r11|movsxd)\\b/i.test(text) && /call\\s+r1[0-5]/i.test(text))) {{
          a1 = 1.15; ev.a1.push("64-bit Unity / Managed JIT runtime (1.15)");
        }} else if (/\\b(rax|rcx|rdx|r8|r9|r11|movsxd|qword ptr)\\b/i.test(text)) {{
          a1 = 1.0; ev.a1.push("Native x86_64 architecture (1.0)");
        }} else if (/isaac-ng\\.exe/i.test(lowAll)) {{
          a1 = 0.95; ev.a1.push("Custom C++20 game engine (isaac-ng.exe) (0.95)");
        }} else if (/engine\\.dll|core\\.dll|render\\.dll/i.test(lowAll)) {{
          a1 = 0.75; ev.a1.push("Multi-module C++ engine (Engine.dll / Core.dll) (0.75)");
        }} else if (/popcapgame1\\.exe|plantsvszombies/i.test(lowAll)) {{
          a1 = 0.55; ev.a1.push("32-bit C++ framework (popcapgame1.exe x86) (0.55)");
        }} else {{
          a1 = 0.4; ev.a1.push("Standard 32-bit x86 target (0.4)");
        }}

        if (maxPtrDepth >= 5) {{
          a2 = 1.05; ev.a2.push(`Deep ${{maxPtrDepth}}-level pointer chains (${{offsetBlocks.length}} chains) (1.05)`);
        }} else if (maxPtrDepth >= 3) {{
          a2 = 0.80; ev.a2.push(`Multi-level ${{maxPtrDepth}}-deep pointer chains (0.80)`);
        }} else if (maxContextDisp >= 0x10000 && maxDisp >= 0x1000) {{
          a2 = 1.00; ev.a2.push(`Large C++ class offsets (active +0x${{maxDisp.toString(16).toUpperCase()}}, context +0x${{maxContextDisp.toString(16).toUpperCase()}}) (1.00)`);
        }} else if (maxDisp >= 0x1000) {{
          a2 = 0.65; ev.a2.push(`C++ class member offsets up to +0x${{maxDisp.toString(16).toUpperCase()}} (0.65)`);
        }} else if (maxPtrDepth >= 1 || maxDisp > 0) {{
          a2 = 0.45; ev.a2.push(`Struct displacement addressing (+0x${{maxDisp.toString(16).toUpperCase()}}) (0.45)`);
        }} else {{
          a2 = 0.20; ev.a2.push("Direct or static addressing (0.20)");
        }}
        if (/mov\\s+\\w+,\\s*\\[[^\\]]+\\][\\s\\S]*?test\\s+\\w+,\\s*\\w+[\\s\\S]*?jz/i.test(activeText)) {{
          a2 = +(Math.min(2.0, a2 + 0.20)).toFixed(2);
          ev.a2.push("Manual NULL-checked pointer walk in assembly (+0.20)");
        }}

        if (allocCount >= 1) {{
          a3 = 0.65; ev.a3.push(`Auto Assembler codecaves (${{allocCount}} allocs, ${{aobCount}} AOB scans) (0.65)`);
        }}
        if (aobCount >= 5) {{
          a3 += 0.25; ev.a3.push(`Multi-feature AOB suite (${{aobCount}} injections) (+0.25)`);
        }}
        if (aobCount >= 8) {{
          a3 += 0.45; ev.a3.push("8+ AOB scripts spanning multiple subsystems (+0.45)");
        }}
        if (/check_enemy|enemy_hit|god\\s*mode|one[\\s-]*shot/i.test(activeText) || cmpBranches >= 3) {{
          a3 += 0.30; ev.a3.push("Shared-code entity filter (Player vs Enemy) (+0.30)");
        }}
        if (luaCount >= 1) {{
          a3 += 0.20; ev.a3.push(`Embedded Lua automation (${{luaCount}} blocks) (+0.20)`);
        }}
        if (nearAlloc64 >= 1) {{
          a3 += 0.35; ev.a3.push(`64-bit RIP-relative near codecaves (${{nearAlloc64}} hooks) (+0.35)`);
        }}
        if (/Float|Double|movss|addss|subss|mulss|xmm/i.test(text)) {{
          a3 += 0.15; ev.a3.push("Floating-point / SSE manipulation (+0.15)");
        }}
        if (ev.a3.length === 0) ev.a3.push("Basic scalar or static value patch (0.20)");
        a3 = +(Math.min(2.0, a3)).toFixed(2);

        if (/vmprotect|themida|arxan|vmp0/i.test(lowAll)) {{
          a4 = 2.0; ev.a4.push("Commercial virtualizer or integrity guard target (2.0)");
        }} else if (aobCount > 0 && nearAlloc64 > 0 && /aobscan\\(/i.test(activeText)) {{
          a4 = 0.55; ev.a4.push("Moduleless dynamic CLR/Mono JIT heap AOB scanning (0.55)");
        }} else if (/\\b(rol|ror|shl|shr|cmov\\w+)\\b/i.test(text)) {{
          a4 = 0.35; ev.a4.push("Bitwise or conditional-move state logic (0.35)");
        }} else {{
          a4 = 0.0; ev.a4.push("Unobfuscated target binary (0.0)");
        }}

        a5 = 0.0; ev.a5.push("Ring-3 user-mode Cheat Engine table (0.0)");
        metricsText = `CT Metrics: AOB = ${{aobCount}} | Allocs = ${{allocCount}} | Pointer chains = ${{offsetBlocks.length}} (max depth ${{maxPtrDepth}}) | Max offset = +0x${{maxDisp.toString(16).toUpperCase()}} | Lua = ${{luaCount}}`;
      }} else {{
        const clean = text.replace(/\\/\\*[\\s\\S]*?\\*\\/|\"\"\"[\\s\\S]*?\"\"\"/g, "").replace(/\\/\\/[^\\n]*|#[^\\n]*/g, "").toLowerCase();

        if (/remill|mcsema|sleigh|llvm::|irbuilder/.test(clean)) {{ a1 = 2.0; ev.a1.push("Compiler IR / LLVM / SLEIGH lifter (2.0)"); }}
        else if (/jni_getcreatedjavavms|jvmti|cemu|arm64/.test(clean)) {{ a1 = 1.8; ev.a1.push("Cross-ISA / JVM Native Interface (1.8)"); }}
        else if (/il2cpp|gameassembly\\.dll|lua_state/.test(clean)) {{ a1 = 1.6; ev.a1.push("IL2CPP / embedded Lua VM internals (1.6)"); }}
        else if (/dllmain|virtualprotect|vtable|worldtoscreen|calceulerangles|getprocaddress/.test(clean)) {{ a1 = 1.35; ev.a1.push("Native x64 C++ engine ABI / VMT / 3D math (1.35)"); }}
        else if (/harmonypatch|bepinex|dnspy/.test(clean)) {{ a1 = 1.0; ev.a1.push("Managed .NET / Harmony runtime patching (1.0)"); }}
        else if (/openprocess|readprocessmemory|writeprocessmemory|e_lfanew|inspect_pe/.test(clean)) {{ a1 = 0.80; ev.a1.push("Win32 process & PE header APIs (0.80)"); }}
        else {{ a1 = 0.50; ev.a1.push("Standard user-mode binary or script (0.50)"); }}

        if (/\\b(cr3|pml4|mmcopyvirtualmemory|eprocess)\\b/.test(clean)) {{ a2 = 2.0; ev.a2.push("x64 CR3 page table / kernel memory walk (2.0)"); }}
        else if (/vtable|vmt|virtualprotect|getprocaddress|fnspawn/.test(clean)) {{ a2 = 1.5; ev.a2.push("In-process function pointer / VMT resolution (1.5)"); }}
        else if (/viewmatrix|worldtoscreen|clipw|ndcx/.test(clean)) {{ a2 = 1.45; ev.a2.push("4x4 view-projection matrix & clip-space vectors (1.45)"); }}
        else if (/resolvepointerchain|offsets|e_lfanew/.test(clean)) {{ a2 = 0.90; ev.a2.push("Multi-level dynamic pointer chain / PE walk (0.90)"); }}
        else {{ a2 = 0.40; ev.a2.push("Direct buffer or struct parsing (0.40)"); }}

        if (/z3|solver\\s*\\(\\)|bitvec|angr|claripy|disassemble_crackme06_vm/.test(clean)) {{ a3 = 2.0; ev.a3.push("SMT theorem proving (Z3) & custom VM disassembler (2.0)"); }}
        else if (/trampoline|minhook|mh_createhook|internalworkerthread/.test(clean)) {{ a3 = 1.85; ev.a3.push("Internal DLL worker thread & native hook (1.85)"); }}
        else if (/worldtoscreen|calceulerangles|atan2/.test(clean)) {{ a3 = 1.75; ev.a3.push("3D linear algebra, perspective divide & aim trig (1.75)"); }}
        else if (/aob|shannon_entropy|math\\.log2/.test(clean)) {{ a3 = 1.40; ev.a3.push("Wildcard AOB scanner & Shannon entropy analyzer (1.40)"); }}
        else if (/readprocessmemory|writeprocessmemory/.test(clean)) {{ a3 = 0.85; ev.a3.push("External Win32 RPM/WPM trainer loop (0.85)"); }}
        else {{ a3 = 0.50; ev.a3.push("Standard control flow logic (0.50)"); }}

        if (/disassemble_crackme06_vm|z3|bitvec|claripy/.test(clean)) {{ a4 = 2.5; ev.a4.push("Custom stack VM bytecode & Z3 symbolic solving (2.5)"); }}
        else if (/isdebuggerpresent|ntqueryinformationprocess|rdtsc|shannon_entropy/.test(clean)) {{ a4 = 1.1; ev.a4.push("Anti-debugging, packer entropy, or hash checks (1.1)"); }}
        else if (/rol8|ror8/.test(clean)) {{ a4 = 0.5; ev.a4.push("Bitwise XOR / ROL / ROR cipher inversion (0.5)"); }}
        else {{ a4 = 0.0; ev.a4.push("Unobfuscated target (0.0)"); }}

        if (/iocreatedevice|mmcopyvirtualmemory|memflow/.test(clean)) {{ a5 = 1.5; ev.a5.push("Ring-0 kernel / KVM VMI boundary (1.5)"); }}
        else if (/disassemble_crackme06_vm/.test(clean)) {{ a5 = 1.4; ev.a5.push("Multi-stage CTF & symbolic solver workbench (1.4)"); }}
        else if (/dllmain|dll_process_attach/.test(clean)) {{ a5 = 1.2; ev.a5.push("In-process injected native DLL (DLL_PROCESS_ATTACH) (1.2)"); }}
        else if (/openprocess/.test(clean)) {{ a5 = 0.3; ev.a5.push("Cross-process Win32 handle (OpenProcess) (0.3)"); }}
        else {{ a5 = 0.0; ev.a5.push("Standard Ring-3 utility (0.0)"); }}

        metricsText = `Source Metrics: ${{text.split("\\n").length}} lines | File: ${{filename}}`;
      }}

      const total = +(Math.min(10.0, Math.max(0.5, a1 + a2 + a3 + a4 + a5))).toFixed(1);
      const tObj = scoreToTierObj(total);
      return {{ filename, total, tier: tObj.code, tierTitle: tObj.title, a1, a2, a3, a4, a5, ev, metricsText }};
    }}

    function clearArtifactEditor() {{
      document.getElementById("gradedFileName").textContent = "unsaved_artifact.txt";
      document.getElementById("artifactCodeBox").value = "";
      runAutoGrader();
    }}

    function loadSampleArtifact(name, silent = false) {{
      document.getElementById("gradedFileName").textContent = name;
      document.getElementById("artifactCodeBox").value = SAMPLE_ARTIFACTS[name] || "";
      runAutoGrader();
      if (!silent) showToast(`Loaded ${{name}}`);
    }}

    function handleArtifactUpload(input) {{
      const file = input.files && input.files[0];
      if (!file) return;
      const reader = new FileReader();
      reader.onload = function(e) {{
        document.getElementById("gradedFileName").textContent = file.name;
        document.getElementById("artifactCodeBox").value = e.target.result;
        runAutoGrader();
        showToast(`Analyzed ${{file.name}}`);
      }};
      reader.readAsText(file);
    }}

    (function initDropzone() {{
      const dz = document.getElementById("artifactDropzone");
      if (!dz) return;
      dz.addEventListener("dragover", e => {{ e.preventDefault(); dz.classList.add("dragover"); }});
      dz.addEventListener("dragleave", () => dz.classList.remove("dragover"));
      dz.addEventListener("drop", e => {{
        e.preventDefault();
        dz.classList.remove("dragover");
        const file = e.dataTransfer && e.dataTransfer.files && e.dataTransfer.files[0];
        if (!file) return;
        const reader = new FileReader();
        reader.onload = function(ev) {{
          document.getElementById("gradedFileName").textContent = file.name;
          document.getElementById("artifactCodeBox").value = ev.target.result;
          runAutoGrader();
          showToast(`Analyzed dropped file: ${{file.name}}`);
        }};
        reader.readAsText(file);
      }});
    }})();

    function runAutoGrader() {{
      const fname = document.getElementById("gradedFileName").textContent || "artifact.CT";
      const code = document.getElementById("artifactCodeBox").value || "";
      const emptyEl = document.getElementById("gradeEmptyState");
      const resPanel = document.getElementById("gradeResultPanel");
      const claimBtn = document.getElementById("claimArtifactBtn");

      if (!code.trim()) {{
        lastGradedResult = null;
        emptyEl.hidden = false;
        resPanel.hidden = true;
        claimBtn.disabled = true;
        return;
      }}

      emptyEl.hidden = true;
      resPanel.hidden = false;
      claimBtn.disabled = false;

      const res = gradeArtifactText(code, fname);
      lastGradedResult = res;

      document.getElementById("gradeTierHeadline").textContent = `Tier ${{res.tier}} (${{res.tierTitle}})`;
      document.getElementById("gradeScoreHeadline").textContent = `${{res.total.toFixed(1)}} / 10.0`;
      document.getElementById("gradeMetricsBox").textContent = res.metricsText;

      const rows = [
        {{ name: "Axis 1: Architecture & Runtime", val: res.a1, max: 2.0, desc: res.ev.a1.join("; ") }},
        {{ name: "Axis 2: Memory Indirection", val: res.a2, max: 2.0, desc: res.ev.a2.join("; ") }},
        {{ name: "Axis 3: Code & Hook Logic", val: res.a3, max: 2.0, desc: res.ev.a3.join("; ") }},
        {{ name: "Axis 4: Protection & Obfuscation", val: res.a4, max: 2.5, desc: res.ev.a4.join("; ") }},
        {{ name: "Axis 5: Privilege Boundary", val: res.a5, max: 1.5, desc: res.ev.a5.join("; ") }}
      ];
      document.getElementById("gradeAxesBreakdown").innerHTML = rows.map(r => {{
        const pct = Math.min(100, Math.round((r.val / r.max) * 100));
        return `
          <div class="axis-row">
            <div class="axis-top">
              <strong>${{r.name}}</strong>
              <span class="axis-val">+${{r.val.toFixed(2)}} / ${{r.max.toFixed(1)}}</span>
            </div>
            <div class="axis-bar" aria-hidden="true"><span style="width:${{pct}}%;"></span></div>
            <div class="axis-desc">${{escapeHtml(r.desc)}}</div>
          </div>
        `;
      }}).join("");
    }}

    function addGradedArtifactAsQuest() {{
      if (!lastGradedResult) return;
      const newQ = {{
        id: "graded_" + Date.now(),
        tier: lastGradedResult.tier,
        cat: "TOOL",
        kw: lastGradedResult.filename,
        text: `[Auto-Graded ${{lastGradedResult.total.toFixed(1)}}/10] ${{lastGradedResult.filename}}: Verified ${{lastGradedResult.tierTitle}} Artifact`
      }};
      state.customQuests.push(newQ);
      state.checked[newQ.id] = true;
      saveState();
      showToast(`Claimed ${{lastGradedResult.filename}} (Tier ${{lastGradedResult.tier}})`);
    }}

    // Hall of Fame scoreboard and JSON import/export.
    function renderScoreboard(prog) {{
      const tbody = document.getElementById("scoreboardBody");
      const userName = state.playerName || "New Challenger";
      tbody.innerHTML = `
        <tr>
          <td class="mono">#1</td>
          <th scope="row">deavers <span style="color:var(--accent); font-size:0.78rem; font-weight:500;">(Author, verified)</span></th>
          <td>Adventurer (Managed JIT)</td>
          <td><span class="tier-code">Tier C</span></td>
          <td class="mono" style="font-weight:600;">6,850 EXP</td>
          <td><code>PvZ.CT</code> (E+), <code>UnrealTournament_UT99.CT</code> (D), <code>isaac-ng.CT</code> (C-), <code>StreetsOfRogue_v98.CT</code> (C)</td>
        </tr>
        <tr style="background: var(--accent-soft);">
          <td class="mono">YOU</td>
          <th scope="row">${{escapeHtml(userName)}} <span style="color:var(--ink-muted); font-size:0.78rem; font-weight:500;">(Local session)</span></th>
          <td>${{escapeHtml(prog.curTier.title)}}</td>
          <td><span class="tier-code">Tier ${{escapeHtml(prog.curTier.code)}}</span></td>
          <td class="mono" style="font-weight:600; color:var(--accent);">${{prog.totalExp.toLocaleString("en-US")}} EXP</td>
          <td>${{prog.totalChecked}} quests checked locally</td>
        </tr>
      `;
    }}

    function exportProgressJson() {{
      const prog = calculateProgression();
      const allQ = getAllQuests();
      const completedKeywords = allQ.filter(q => state.checked[q.id] && q.kw).map(q => q.kw);
      const payload = {{
        player_name: state.playerName,
        rank_label: `Tier ${{prog.curTier.code}} (${{prog.curTier.title}})`,
        current_tier: prog.curTier.code,
        total_exp: prog.totalExp,
        quests_completed: prog.totalChecked,
        completed_keywords: completedKeywords,
        browser_state: state
      }};
      const blob = new Blob([JSON.stringify(payload, null, 2)], {{ type: "application/json" }});
      const a = document.createElement("a");
      a.href = URL.createObjectURL(blob);
      a.download = "player_progress.json";
      a.click();
      showToast("Exported player_progress.json");
    }}

    function importProgressJson(input) {{
      const file = input.files && input.files[0];
      const errBox = document.getElementById("syncErrorAlert");
      const errText = document.getElementById("syncErrorText");
      if (!file) return;
      errBox.hidden = true;

      const reader = new FileReader();
      reader.onload = function(e) {{
        try {{
          const data = JSON.parse(e.target.result);
          if (!data || typeof data !== "object") throw new Error("JSON root must be an object.");
          if (data.browser_state && typeof data.browser_state === "object") {{
            state = Object.assign(state, data.browser_state);
          }} else if (data.player_name) {{
            state.playerName = String(data.player_name);
          }} else {{
            throw new Error("Missing browser_state or player_name field.");
          }}
          document.getElementById("uiPlayerName").value = state.playerName;
          saveState();
          showToast("Imported profile from " + file.name);
        }} catch (err) {{
          errText.textContent = "Could not import " + file.name + ": " + err.message + " Select a valid player_progress.json exported from RE:DOJO.";
          errBox.hidden = false;
          showToast("Import failed: invalid JSON");
        }}
        input.value = "";
      }};
      reader.readAsText(file);
    }}

    function applyDeaversPreset() {{
      state.playerName = "deavers";
      state.checked = {{}};
      DEFAULT_QUESTS.forEach(q => {{ if (q.deavers) state.checked[q.id] = true; }});
      document.getElementById("uiPlayerName").value = "deavers";
      saveState();
      const prog = calculateProgression();
      showToast(`Loaded deavers preset (Tier ${{prog.curTier.code}}, ${{prog.totalExp.toLocaleString("en-US")}} EXP)`);
    }}

    function resetProfile() {{
      state.playerName = "New Challenger";
      state.checked = {{}};
      state.customQuests = [];
      document.getElementById("uiPlayerName").value = "New Challenger";
      saveState();
      showToast("Reset profile to Tier F- (0 EXP)");
    }}

    function recalcAndRender() {{
      renderTiers();
    }}

    // Roving-tabindex keyboard tablist.
    const tabButtons = Array.from(document.querySelectorAll('#mainTablist [role="tab"]'));

    function switchTab(name, focusHeading = false) {{
      document.querySelectorAll(".tab-panel").forEach(p => {{
        p.hidden = p.id !== "tab-" + name;
      }});
      tabButtons.forEach(b => {{
        const selected = b.dataset.tab === name;
        b.setAttribute("aria-selected", String(selected));
        b.tabIndex = selected ? 0 : -1;
        if (selected && b.scrollIntoView) {{
          b.scrollIntoView({{ block: "nearest", inline: "nearest" }});
        }}
      }});
      if (focusHeading) {{
        const heading = document.getElementById("heading-" + name);
        if (heading) heading.focus({{ preventScroll: true }});
      }}
    }}

    tabButtons.forEach((btn, idx) => {{
      btn.addEventListener("click", () => switchTab(btn.dataset.tab, false));
      btn.addEventListener("keydown", e => {{
        let next = null;
        if (e.key === "ArrowRight") next = (idx + 1) % tabButtons.length;
        else if (e.key === "ArrowLeft") next = (idx - 1 + tabButtons.length) % tabButtons.length;
        else if (e.key === "Home") next = 0;
        else if (e.key === "End") next = tabButtons.length - 1;
        if (next !== null) {{
          e.preventDefault();
          tabButtons[next].focus();
          switchTab(tabButtons[next].dataset.tab, false);
        }}
      }});
    }});

    // Command palette dialog with Safari backdrop-dismiss fallback.
    const cmdDialog = document.getElementById("cmdDialog");
    if (cmdDialog && !("closedBy" in HTMLDialogElement.prototype)) {{
      cmdDialog.addEventListener("click", event => {{
        if (event.target !== cmdDialog) return;
        const rect = cmdDialog.getBoundingClientRect();
        const inside = rect.top <= event.clientY && event.clientY <= rect.bottom &&
                       rect.left <= event.clientX && event.clientX <= rect.right;
        if (!inside) cmdDialog.close();
      }});
    }}

    function openCmdPalette() {{
      if (!cmdDialog) return;
      if (!cmdDialog.open) cmdDialog.showModal();
      const inp = document.getElementById("cmdSearchInput");
      inp.value = "";
      renderCmdResults();
      inp.focus();
    }}

    function closeCmdPalette() {{
      if (cmdDialog && cmdDialog.open) cmdDialog.close();
    }}

    function renderCmdResults() {{
      const q = (document.getElementById("cmdSearchInput").value || "").toLowerCase().trim();
      const list = document.getElementById("cmdResultsList");
      if (!list) return;

      const actions = [
        {{ label: "Campaign Quests (29 Tiers)", sub: "Tab", act: () => switchTab("quests", true) }},
        {{ label: "Top 200 Offline Games", sub: "Tab", act: () => switchTab("top200", true) }},
        {{ label: "Automated Artifact Grader", sub: "Tab", act: () => switchTab("autograde", true) }},
        {{ label: "RE & Assembly Cheat Sheet", sub: "Tab", act: () => switchTab("cheatsheet", true) }},
        {{ label: "5-Axis Target Calculator", sub: "Tab", act: () => switchTab("adder", true) }},
        {{ label: "Hall of Fame", sub: "Tab", act: () => switchTab("scoreboard", true) }},
        {{ label: "Save & README Sync", sub: "Tab", act: () => switchTab("sync", true) }},
        {{ label: "Load Author Preset (deavers, Tier C)", sub: "Preset", act: () => applyDeaversPreset() }},
        {{ label: "Reset Profile to Tier F-", sub: "Preset", act: () => resetProfile() }},
        {{ label: "Switch Theme: Sumi Dark", sub: "Theme", act: () => setExplicitTheme("sumi") }},
        {{ label: "Switch Theme: Washi Light", sub: "Theme", act: () => setExplicitTheme("washi") }},
        {{ label: "Switch Theme: Kuro OLED", sub: "Theme", act: () => setExplicitTheme("oled") }},
        {{ label: "Switch Theme: Disassembler Slate", sub: "Theme", act: () => setExplicitTheme("slate") }},
        {{ label: "Switch Theme: Warm Sepia", sub: "Theme", act: () => setExplicitTheme("sepia") }}
      ];

      TOP200_GAMES.forEach(g => {{
        const title = g.title.replace(/⭐|✅/g, "").trim();
        actions.push({{
          label: `#${{g.rank}} ${{title}} (${{g.engine}})`,
          sub: `Tier ${{g.tier}} | ${{g.diff}}`,
          act: () => {{
            switchTab("top200", true);
            const sb = document.getElementById("top200Search");
            if (sb) {{ sb.value = title; renderTop200(); }}
          }}
        }});
      }});

      const matches = actions.filter(a => !q || a.label.toLowerCase().includes(q) || a.sub.toLowerCase().includes(q)).slice(0, 12);
      if (matches.length === 0) {{
        list.innerHTML = '<li class="cmd-empty">No matching tabs, presets, or games. Try another keyword.</li>';
        return;
      }}

      list.innerHTML = matches.map((m, idx) => `
        <li class="cmd-item">
          <button type="button" data-cmd-idx="${{idx}}">
            <span>${{escapeHtml(m.label)}}</span>
            <span class="cmd-sub">${{escapeHtml(m.sub)}}</span>
          </button>
        </li>
      `).join("");

      list.querySelectorAll("button[data-cmd-idx]").forEach(btn => {{
        const idx = Number(btn.getAttribute("data-cmd-idx"));
        btn.addEventListener("click", () => {{
          closeCmdPalette();
          matches[idx].act();
        }});
      }});
    }}

    if (cmdDialog) {{
      cmdDialog.addEventListener("keydown", e => {{
        if (e.key === "Escape") {{
          e.preventDefault();
          closeCmdPalette();
        }}
      }});
    }}

    document.addEventListener("keydown", e => {{
      if ((e.ctrlKey || e.metaKey) && e.key.toLowerCase() === "k") {{
        e.preventDefault();
        openCmdPalette();
      }}
    }});

    applyThemeUI();
    loadState();
    updateRubricPreview();
    loadSampleArtifact("PvZ.CT", true);
    recalcAndRender();
  </script>
</body>
</html>
"""

(ROOT / "docs" / "index.html").write_text(html, encoding="utf-8")
print(f"[+] Built Kurogane Dojo docs/index.html ({len(html):,} bytes)")
