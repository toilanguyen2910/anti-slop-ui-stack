# Anti-Slop Patterns, Checklists & Rubrics

Detailed reference for `anti-slop-ui-stack`. Load this file during pre-generation audits, redesigns, and final reviews.

## 1. 25-Pattern Slop Catalog (`design-anti-slop`)

### Visual (`V1–V9`)
| ID | Pattern | Fix |
|---|---|---|
| V1 | Purple/indigo default gradients | Choose a surface & accent grounded in the brand/category |
| V2 | Flat/missing typographic hierarchy | Distinct scale, weight, and pairing between display, body, and UI labels |
| V3 | Gradient-filled headline text | Solid high-contrast ink; let composition or imagery carry drama |
| V4 | Uniform `rounded-2xl` everywhere | Set a deliberate radius family (e.g., sharp `0–2px`, product `6–10px`, soft `12–16px`) |
| V5 | Unstyled rounded-square icon tiles above headings | Remove decorative tiles or integrate meaningful imagery/SVG |
| V6 | Ubiquitous heavy drop shadows | Flat solid surfaces, hairline borders, or subtle semi-transparent elevation |
| V7 | Decorative floating blur/glow blobs | Remove; use real photography, whitespace, or structural color fields |
| V8 | Glassmorphic/frosted panels everywhere | Use solid opaque surfaces unless overlaying live media with verified contrast |
| V9 | Generic 3D clay/blob illustrations | Real product screenshots, licensed photography, or purposeful diagrams |

### Structural (`S1–S9`)
| ID | Pattern | Fix |
|---|---|---|
| S1 | Canonical SaaS hero (badge → giant H1 → 2 pills → mock) | Open on the product's actual job, result, or dominant visual |
| S2 | Default 3-box feature grid | Derive layout from content weight and reading order |
| S3 | Unverified logo soup | Show only real, user-provided partners or omit |
| S4 | Fake testimonial carousel | Use real quotes with verifiable attribution or cut |
| S5 | Gratuitous bento grid | Use asymmetric/editorial or simple rows when bento adds no hierarchy |
| S6 | Uniform-everything section cadence | Vary pacing, background polarity, density, and media rhythm |
| S7 | Generic dashboard sidebar shell | Match navigation density to actual routes and tasks |
| S8 | Four-KPI-card filler row | Show only metrics that change the user's next action |
| S9 | Decorative charts with fake data | Every chart answers a real question with real or clearly labeled sample data |

### Conceptual (`C1–C7`)
| ID | Pattern | Fix |
|---|---|---|
| C1 | Aspirational-empty headlines ("Reimagine the future") | State concretely what it does, for whom, and what changes |
| C2 | Verb slop ("Unlock", "Elevate", "Empower", "Seamless") | Replace with plain concrete verbs and measurements |
| C3 | Generic filler sections | Cut any section the user wouldn't miss |
| C4 | Abstract demo visuals | Show real UI, real artifacts, or interactive output |
| C5 | No point of view | Commit to one clear product stance and aesthetic register |
| C6 | Fake specificity (invented stats, names, avatars) | Label sample data explicitly or ask for real material |
| C7 | Missing functional states | Design empty, loading, error, conflict, partial, and disabled states |

---

## 2. Expression Registers (`no-slop-design`)

| Register | Best For | Visual Feel | Failure Mode |
|---|---|---|---|
| **R1 Utility** | Dashboards, ops tools, docs | Dense, calm, no hero | Wall of indistinguishable rows |
| **R2 Composed** | B2B, services, most marketing | Poster clarity with one bold move | Generic template |
| **R3 Expressive** | Hospitality, fashion, culture, brand | Full-bleed art direction, big type, signature moment | Moodboard with a button |
| **R4 Experimental** | Festivals, launches, portfolios | Bespoke navigation, scroll/WebGL narrative | Demo nobody can use |

## 3. Nine-Axis Design Language (`no-slop-design`)

Record one value per axis before building so every choice is explicit:
`surface` (light/dark/mixed) · `chroma` (achromatic/low/mid/high) · `type` (grotesk/serif/mono/display/mixed) · `density` (compact/medium/airy) · `radius` (sharp/product/soft/pill) · `imagery` (product/photo/illustration/type-only) · `layout` (left/centered/split/editorial/dense) · `motion` (none/functional/expressive) · `controls` (solid/outline/ghost/minimal).

---

## 4. Steering Vocabulary (`impeccable`)

| Intent | Command | Action |
|---|---|---|
| Amplify timid UI | `bolder` | Increase contrast, scale, and focal commitment |
| Calm loud UI | `quieter` | Reduce visual noise, saturation, and competing accents |
| Strip clutter | `distill` | Remove redundant labels, wrappers, borders, and sections |
| Fix grayness | `colorize` | Introduce disciplined accent hierarchy |
| Fix fonts | `typeset` | Improve pairing, scale ratio, measure, line-height |
| Fix rhythm | `layout` | Align grid, spacing scale, whitespace balance |
| Add feedback | `animate` | Purposeful enter/exit/state motion (`ease-out`, GPU props) |
| Final pass | `polish` | Micro-alignment, borders, shadows, states |
| Edge cases | `harden` | Errors, i18n, overflow, long labels, empty states |
| Copy pass | `clarify` | Direct task-oriented headings and labels |
| Responsive | `adapt` | Reflow cleanly at `375 / 768 / 1024 / 1440px` |
| Speed | `optimize` | Reduce layout shift, bundle bloat, dropped frames |

---

## 5. Redesign Safety Checklist (`hallmark` + `no-slop-ui`)

When modifying an existing screen:
1. Inventory every existing **link, route, form field, button action, and event handler** before editing.
2. Decide scope explicitly: **full redesign** (keep content & wiring, change system & layout), **restyle** (keep layout), or **polish** (fix tells only).
3. Verify no inventory item went missing after editing.
4. Check worst-case data (`break-ui`): very long names, 1-letter names, long emails, huge counts (`999,999+`), empty lists, error states.

---

## 6. Motion & Mobile-Native Checklist (`emilkowalski/skills`)

- [ ] Does this element actually benefit from animating? If not, keep it static.
- [ ] Enter animations use `ease-out` (never `ease-in`); exits are crisp and faster than enters.
- [ ] Only `transform` and `opacity` (or `clip-path`) animate; no `transition: all`.
- [ ] Mid-animation interruptions do not jump, restart harshly, or swallow clicks.
- [ ] `prefers-reduced-motion: reduce` disables non-essential motion.
- [ ] Touch/mobile: `@media (hover: hover)` guards hover styles, `min-h-dvh` instead of `100vh`, inputs ≥16px font, `-webkit-tap-highlight-color: transparent`, safe-area padding respected.

---

## 7. Pre-Delivery UX & Accessibility Gate (`ui-ux-pro-max` + `no-slop-ui`)

- [ ] No emojis used as UI icons (use SVG: Lucide / Heroicons)
- [ ] `cursor-pointer` on all clickable elements
- [ ] Body text contrast ≥ 4.5:1 (large text ≥ 3:1)
- [ ] Visible keyboard focus rings on all interactive elements
- [ ] Text, chips, tabs, and badges reflow without clipping at `375px`, `768px`, `1024px`, `1440px`
- [ ] Clear primary task visible immediately without scrolling on desktop and phone
- [ ] Every action confirms result or surfaces actionable error state

---

## 8. 10 Source Repositories

1. `flohoeller/affectui` — Single-file React 19 components for AI agent UI & core primitives
2. `prathameshagrawal/design-anti-slop` — 3-layer 25-pattern catalog & pre-gen 4-question gate
3. `pbakaus/impeccable` — 24 steering/review commands, `PRODUCT.md`/`DESIGN.md`, deterministic slop rules
4. `nextlevelbuilder/ui-ux-pro-max-skill` — Industry reasoning engine & pre-delivery UX/a11y checklist
5. `Leonxlnx/taste-skill` — Copy-first landing page direction & browser verification
6. `LeoStehlik/no-slop-ui` — Dashboard/form/table rules & `PASS/REVISE/ESCALATE` review verdict
7. `anthropics/skills` — Agent Skills `SKILL.md` format & progressive disclosure standard
8. `agshinrajabov/no-slop-design` — 9-axis market language, 4 registers, 6-axis studio crit
9. `Nutlope/hallmark` — Material themes, tiered gates (Floor/Reflex/Finish), safe redesign checks
10. `emilkowalski/skills` — Motion craft, easing, mobile-native hygiene, `break-ui`, `learn-taste`
