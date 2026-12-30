# Anti-Slop UI Stack

A unified frontend design, library-selection, motion-craft, and deterministic UI-audit skill for AI coding agents — distilled from **24 open-source repositories** (10 anti-slop methodology/review skills + 15 UI, animation, and data-viz libraries) into **one progressive-disclosure skill** so you don't burn your agent's context budget loading a dozen overlapping UI skills.

> **Core question:** *Was this visual, structural, or interactive decision chosen for this product and user — or did the model sample the statistical mean?*

---

## Why One Unified Skill?

Installing 10+ separate design skills causes two failures in coding harnesses:
1. **Context budget exhaustion** — large skill catalogs push other domain skills out of discovery.
2. **Contradictory advice** — flashy component libraries (`liquid-glass-react`, `react-bits`, `magicui`) directly conflict with strict utility/dashboard rules (`no-slop-ui`, `design-anti-slop`) unless gated by **Expression Register (`R1` → `R4`)**.

`anti-slop-ui-stack` resolves both: a lean 6-phase workflow in [`SKILL.md`](SKILL.md), progressive-disclosure catalogs in [`references/`](references/), and a zero-dependency Python 3.11+ static scanner in [`scripts/slop_audit.py`](scripts/slop_audit.py).

---

## Installation

### Antigravity / Codex / Gemini CLI / Windsurf / Universal (`skills` CLI)

```bash
npx skills add toilanguyen2910/anti-slop-ui-stack --global --agent '*'
```

*(Omit `--global` to install into the current project's `.agents/skills/`.)*

### Claude Code

```text
/plugin marketplace add toilanguyen2910/anti-slop-ui-stack
/plugin install anti-slop-ui-stack@anti-slop-ui-stack
```

### Cursor / pi

Cursor reads `.cursor-plugin/plugin.json` directly. For `pi`:

```bash
pi install git:github.com/toilanguyen2910/anti-slop-ui-stack
```

---

## Deterministic Static Scanner (`scripts/slop_audit.py`)

Uses Python 3.11+ standard library only (zero external packages). Scans `.html`, `.tsx`, `.jsx`, `.vue`, `.svelte`, `.css`, and `.scss` files for mechanical **Floor** and **Reflex** tells:

```bash
python scripts/slop_audit.py src/ --register R1
python scripts/slop_audit.py app/page.tsx --register R3 --json
```

| Rule ID | Tier | What It Catches |
|---|---|---|
| `FLOOR_FOCUS_REMOVED` | `FLOOR` | `outline: none` / `outline-none` without `focus-visible` replacement |
| `REFLEX_R1_GLASS_BAN` | `REFLEX` | `liquid-glass-react` or `backdrop-blur` inside `R1` dashboards/tools (`V8`) |
| `REFLEX_PURPLE_GRADIENT` | `REFLEX` | Default purple/indigo/violet gradients (`V1`) |
| `REFLEX_GRADIENT_TEXT` | `REFLEX` | `bg-clip-text text-transparent` gradient headlines (`V3`) |
| `REFLEX_TRANSITION_ALL` | `REFLEX` | `transition: all` / `transition-all` (non-composited animation) |
| `REFLEX_LEGACY_FRAMER_MOTION` | `REFLEX` | Legacy `framer-motion` import instead of `motion/react` |
| `REFLEX_VIEWPORT_100VH` | `REFLEX` | `100vh` / `h-screen` / `min-h-screen` instead of `dvh` (`100dvh` / `min-h-dvh`) |
| `REFLEX_VERB_SLOP` | `REFLEX` | Generic AI copy (*"Unlock the power of"*, *"Reimagine the future"*, etc.) (`C1/C2`) |

Suppress an intentional exception inline with `slop-disable <RULE_ID>` on the same line (e.g., `/* slop-disable REFLEX_R1_GLASS_BAN: modal backdrop */`).

Exit codes:
- `0` — `PASS` (`0` Floor violations and `< 2` Reflex warnings)
- `2` — `REVISE` (`>= 1` Floor violation or `>= 2` Reflex warnings, or `--strict` with any Reflex warning)

---

## Register-Gated Architecture

| Register | Target Surface | Allowed Decoration & Libraries |
|---|---|---|
| **R1 Utility** | Dashboards, internal tools, forms, tables, docs | Dense rows, solid surfaces, `radix-ui`, `cmdk`, `echarts`, `dnd-kit`, `react-dropzone`, `number-flow`, `affectui`. **Bans** heroes, fake KPI grids, glassmorphism, decorative animations. |
| **R2 Composed** | B2B SaaS, services, product marketing | One bold first-viewport move, real product artifacts, `motion/react`, `animate-ui`, `bezier-easing`, restrained `magicui` micro-feedback. |
| **R3 Expressive** | Hospitality, brand sites, culture, fashion | Full-bleed art direction, editorial typography, signature interaction, `animejs`, focal `react-bits`, `liquid-glass-react` over live media only. |
| **R4 Experimental** | Launches, festivals, creative portfolios | Bespoke scroll/WebGL choreography while keeping Floor accessibility gates intact. |

---

## Distilled From 24 Open-Source Repositories

### 1. Anti-Slop Methodology, Taxonomies & Review (10)
1. [`flohoeller/affectui`](https://github.com/flohoeller/affectui) — Self-contained React 19 components for AI agent UI & primitives
2. [`prathameshagrawal/design-anti-slop`](https://github.com/prathameshagrawal/design-anti-slop) — 25-pattern Visual / Structural / Conceptual taxonomy & pre-gen specificity gate
3. [`pbakaus/impeccable`](https://github.com/pbakaus/impeccable) — 24 steering/review commands, `PRODUCT.md`/`DESIGN.md`, P0–P3 audit framing
4. [`nextlevelbuilder/ui-ux-pro-max-skill`](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) — Industry-matched design reasoning & pre-delivery UX/a11y checklist
5. [`Leonxlnx/taste-skill`](https://github.com/Leonxlnx/taste-skill) — Copy-first landing page direction & multi-viewport verification
6. [`LeoStehlik/no-slop-ui`](https://github.com/LeoStehlik/no-slop-ui) — Task-first dashboard/form/table rules & `PASS / REVISE / ESCALATE` rubric
7. [`anthropics/skills`](https://github.com/anthropics/skills) — Agent Skills `SKILL.md` & progressive disclosure standard
8. [`agshinrajabov/no-slop-design`](https://github.com/agshinrajabov/no-slop-design) — 9-axis market language, 4 expression registers, 6-axis studio crit
9. [`Nutlope/hallmark`](https://github.com/Nutlope/hallmark) — Material themes, tiered gates (Floor / Reflex / Finish), safe redesign inventory
10. [`emilkowalski/skills`](https://github.com/emilkowalski/skills) — Motion craft, `ease-out` rules, mobile-native hygiene, `break-ui`, `learn-taste`

### 2. UI, Interaction, Animation & Data-Viz Libraries (15 — including `affectui`)
11. [`barvian/number-flow`](https://github.com/barvian/number-flow) — Tabular rolling number transitions
12. [`magicuidesign/magicui`](https://github.com/magicuidesign/magicui) — Micro-interactions & copy-paste animated blocks
13. [`rdev/liquid-glass-react`](https://github.com/rdev/liquid-glass-react) — Refractive Apple-style glass (R3–R4 over live media; check Safari/Firefox fallback)
14. [`clauderic/dnd-kit`](https://github.com/clauderic/dnd-kit) — Accessible drag-and-drop & sortable toolkit
15. [`gre/bezier-easing`](https://github.com/gre/bezier-easing) — Precision `cubic-bezier` JS timing curves
16. [`motiondivision/motion`](https://github.com/motiondivision/motion) — Modern `motion/react` hybrid spring & layout engine
17. [`DavidHDev/react-bits`](https://github.com/DavidHDev/react-bits) — Text & background effects (*MIT + Commons Clause*)
18. [`imskyleen/animate-ui`](https://github.com/imskyleen/animate-ui) — Drop-in animated Radix/Base UI primitives (*MIT + Commons Clause*)
19. [`radix-ui/primitives`](https://github.com/radix-ui/primitives) — Headless accessible UI primitives
20. [`pacocoursey/cmdk`](https://github.com/pacocoursey/cmdk) — Fast composable `⌘K` command menu
21. [`react-dropzone/react-dropzone`](https://github.com/react-dropzone/react-dropzone) — Accessible HTML5 file dropzone
22. [`apache/echarts`](https://github.com/apache/echarts) — High-density interactive data visualization (*Apache-2.0*)
23. [`juliangarnier/anime`](https://github.com/juliangarnier/anime) — Vanilla JS/SVG/stagger timeline animation engine
24. [`JoseRFelix/react-toggle-dark-mode`](https://github.com/JoseRFelix/react-toggle-dark-mode) — Animated sun/moon dark mode toggle

---

## Running Tests

```bash
pytest
```

## License

MIT — see [`LICENSE`](LICENSE) and third-party attributions in [`NOTICE`](NOTICE).
