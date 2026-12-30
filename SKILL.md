---
name: anti-slop-ui-stack
description: Use when building, redesigning, reviewing, or auditing any web UI, landing page, dashboard, brand page, form, table, AI agent interface, or motion interaction so the output avoids generic AI slop and ships with intentional art direction, UX discipline, and verified craft.
---

# Anti-Slop UI Stack

One unified workflow distilled from the 10-repo **No More AI Slop** stack (`affectui`, `design-anti-slop`, `impeccable`, `ui-ux-pro-max-skill`, `taste-skill`, `no-slop-ui`, `anthropics/skills`, `no-slop-design`, `hallmark`, `emilkowalski/skills`) plus **15 open-source UI, Interaction & Data-Viz** libraries (see [references/interaction-libraries.md](references/interaction-libraries.md)).

**Core principle:** AI slop is a statistical default, not a visual style. Banning tokens (`no purple`, `no Inter`) just shifts the mean. Every visual, structural, and interactive decision must answer: **was this chosen for this product and user, or did it happen by default?**

## When to Use

- Building a new landing page, brand site, portfolio, dashboard, form, table, or AI agent UI
- Redesigning or polishing an existing interface that looks generic, templated, or "AI-generated"
- Auditing UI quality, responsive behavior, motion, worst-case data, or layout shift before shipping
- Do NOT use for pure backend work, CLI tools, or static non-UI documents

## Unified Workflow (6 Phases)

### 1. Gate & Intent (`design-anti-slop` + `no-slop-design` + `taste-skill`)

Before writing UI code, establish 4 specifics (ask briefly if missing and high-impact, otherwise derive from the repo/brief and state assumptions):

1. **Primary user job & surface type** — public persuasive page vs. working internal tool/dashboard vs. AI agent surface.
2. **Market & language** — write copy in the target market's actual language; anchor layout conventions in real category references, not Tailwind tutorial medians.
3. **Existing system / brand tokens** — adopt existing `DESIGN.md`, `PRODUCT.md`, tokens, fonts, and palette instead of overriding them.
4. **Expression register & memorable idea** — pick one register (`R1 Utility`, `R2 Composed`, `R3 Expressive`, `R4 Experimental`) and one sentence for the memorable move.

**Rule:** Write the opening headline / primary task statement **before** laying out the page. For brand/landing pages, keep copy specific and grounded — never invent metrics, testimonials, logos, or guarantees.

### 2. Direction, Material & System (`no-slop-design` + `hallmark` + `ui-ux-pro-max`)

- **9-Axis Language:** Explicitly choose `surface · chroma · type · density · radius · imagery · layout · motion · controls`. Depart from the category norm only where the brief pays for it.
- **Material over template:** Pick paper/surface polarity, type pairing, color tokens (OKLCH or disciplined semantic palette), spacing rhythm, and radius family *without* locking into a rigid section order.
- **Industry fit:** Match UI style, color mood, typography mood, and effects to the domain (e.g., calm solid surfaces for banking/clinics/ops; expressive photography/type for hospitality/culture).
- **Avoid over-corrections:** Text-only austere pages, gratuitous brutalism, mono-everywhere, or empty grey placeholder boxes are also slop if unmotivated.

### 3. Build by Surface Type (`taste-skill` + `no-slop-ui` + `affectui`)

| Surface | Rules |
|---|---|
| **Landing / Brand Page** | One bold move in the first viewport (desktop & phone). Build and inspect the **hero cold first** before the rest. End on the real conversion action. Keep prices with terms and controls beside the result they change. Include one signature interaction if persuasive. |
| **Dashboard / Form / Table** | Task-first, dense, scannable rows over bloated cards. Solid surfaces, subtle borders, restrained shadows, 6–10px button radius. **No** hero banner inside internal tools, **no** fake KPI card grids, **no** bounce/scale hover effects. |
| **AI Agent UI** | Render live states (tool calls, trace waterfalls, approvals, decision inboxes, thinking loaders, context maps) with collapsible detail, copy/retry actions, clear status/cost/duration, accessible live regions, container queries, and built-in dark mode. Prefer self-contained single-file components. |

### 4. Motion, Libraries & Mobile-Native Craft (`emilkowalski/skills` + 15 UI Libraries)

- **Animate only with purpose:** Enter uses `ease-out` (never `ease-in`). Keep transitions short, interruptible, GPU-composited (`transform`, `opacity`), and respect `prefers-reduced-motion`.
- **Pick proven primitives instead of hand-rolling:** Consult [references/interaction-libraries.md](references/interaction-libraries.md) to pick the right library for the task (`radix-ui` / `animate-ui` for accessible primitives, `cmdk` for `⌘K` menus, `motion/react` or `animejs` for animation, `number-flow` for rolling digits, `dnd-kit` / `react-dropzone` for drag & drop, `echarts` for charts, `bezier-easing` for custom curves, `affectui` for agent UI, `magicui`/`react-bits` for R3–R4 highlights, `liquid-glass-react` only over live media).
- **Subtle depth:** Prefer semi-transparent shadows/hairline borders over heavy solid borders or glows.
- **Mobile-native hygiene:** Guard hover with `@media (hover: hover)`, fix tap highlight flash, use `dvh`/`svh` over `100vh`, keep input font ≥16px on iOS to prevent zoom, handle `safe-area-inset-*`.

### 5. Three-Tier Gates & Deterministic Slop Audit (`hallmark` + `design-anti-slop` + `impeccable` + `no-slop-ui`)

Run deterministic static checks with `python scripts/slop_audit.py <target-path> --register <R1|R2|R3|R4>` and review against the **full catalog** in [references/patterns-and-rubrics.md](references/patterns-and-rubrics.md):

1. **Floor (Blocking — never ship):** WCAG contrast (≥4.5:1 body), visible keyboard focus, `prefers-reduced-motion`, zero clipped/overlapping text across phone/tablet/desktop (`375 / 768 / 1024 / 1440px`), zero invented facts, zero lost links/fields/handlers on redesigns.
2. **Reflex (Override only with written reason):** 25-pattern audit across Visual (`V1–V9`), Structural (`S1–S9`), and Conceptual (`C1–C7`).
3. **Finish (Craft polish):** Worst-case data stress test (long names, empty lists, huge counts), zero CLS/layout shift, SVG icons only (no emoji icons), `cursor-pointer` on clickable elements.

Use **Impeccable steering vocabulary** for targeted fixes instead of vague prompts:
`bolder` · `quieter` · `distill` · `colorize` · `typeset` · `layout` · `animate` · `delight` · `polish` · `harden` · `clarify` · `adapt` · `optimize` · `onboard`.

### 6. Score, Verdict & Persist (`no-slop-design` + `no-slop-ui` + `emilkowalski/skills`)

- **Dashboard / functional UI verdict:** `PASS` / `REVISE` (hard visual ban or ≥2 failed checks) / `ESCALATE` (a11y or product-constraint conflict), with concrete evidence.
- **Brand / persuasive page crit (6 axes, 1–5 each):** Idea · Memorability · Imagery & craft · Type & rhythm · Completeness · Interaction. **A+** = every axis ≥ 4 and total ≥ 26. If Idea < 4, rebuild the concept instead of polishing CSS.
- **Severity ranking for technical audit:** `P0` blocking → `P3` polish.
- **Learn taste:** When the user corrects a design choice, record the rule and its reason in `DESIGN.md` so future passes do not repeat it.

## Quick Red-Flags Check

Stop and revise if you see any of:
- Purple/indigo gradient, gradient headline text, glow blobs, frosted glass everywhere
- Pill badge + centered hero + 3-icon-card grid + fake logo soup + fake testimonial carousel
- Eyebrow label above every heading, tracked-uppercase micro-labels, vague verb slop ("Unlock the power of…")
- Four-KPI-card row or decorative chart that does not serve the user's decision
- Uniform `rounded-2xl` everywhere, nested cards inside cards, `transition: all`, removed focus rings
- Redesign that silently drops an existing link, form field, route, or event handler
