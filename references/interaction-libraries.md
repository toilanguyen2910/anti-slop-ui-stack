# Interaction, UI & Data-Viz Libraries Reference

Curated from 15 open-source UI, interaction, animation, and data-viz libraries. Always gate decorative effects by **Expression Register** (`R1 Utility` → `R4 Experimental`) so libraries raise craft instead of creating slop.

## Selection Matrix

| Need | Library | Install / Registry | Allowed Registers |
|---|---|---|---|
| **AI Agent UI & self-contained React 19 primitives** | `affectui` (`flohoeller/affectui`) | `npx shadcn@latest add @affectui/<name>` | R1–R4 |
| **Headless accessible primitives (Dialog, Popover, Tabs, Menu)** | `radix-ui/primitives` | `npm i radix-ui` (or `@radix-ui/react-*`) | R1–R4 |
| **Drop-in animated shadcn/Radix/Base UI primitives** | `animate-ui` (`imskyleen/animate-ui`) | `npx @animate-ui/cli@latest animate all` | R1–R3 |
| **Fast composable `⌘K` command palette** | `cmdk` (`pacocoursey/cmdk`) | `npm i cmdk` | R1–R3 |
| **Rolling numbers, prices, counters (tabular alignment)** | `number-flow` (`barvian/number-flow`) | `npm i @number-flow/react` (or Vue/Svelte/JS) | R1–R4 |
| **Springs, layout shifts (`layout`), gestures, timelines** | `motion` (`motiondivision/motion`) | `npm i motion` (import `motion/react`) | R1–R4 |
| **Creative JS/SVG/stagger/timeline animation engine** | `anime` (`juliangarnier/anime`) | `npm i animejs` | R2–R4 |
| **Accessible drag & drop / sortable lists & grids** | `dnd-kit` (`clauderic/dnd-kit`) | `npm i @dnd-kit/react` (or `@dnd-kit/dom`, `/vue`, `/svelte`) | R1–R3 |
| **HTML5 file upload drag-and-drop zone** | `react-dropzone` (`react-dropzone/react-dropzone`) | `npm i react-dropzone` | R1–R3 |
| **Interactive charts & large-scale data visualization** | `echarts` (`apache/echarts`) | `npm i echarts` | R1–R3 |
| **Animated sun/moon dark mode toggle button** | `react-toggle-dark-mode` (`JoseRFelix/react-toggle-dark-mode`) | `npm i react-toggle-dark-mode` | R1–R3 |
| **Custom cubic-bezier JS easing curves** | `bezier-easing` (`gre/bezier-easing`) | `npm i bezier-easing` | R1–R4 |
| **Copy buttons, progress bars, micro-interactions** | `magicui` (`magicuidesign/magicui`) | `magicui.design/docs` / MCP | R2–R4 (restraint on R1) |
| **Text animations & subtle animated backgrounds** | `react-bits` (`DavidHDev/react-bits`) | `npx shadcn@latest add @react-bits/<Name>-TS-TW` | R3–R4 (hero/focal only) |
| **Apple-style refractive glass over live media** | `liquid-glass-react` (`rdev/liquid-glass-react`) | `npm i liquid-glass-react` | R3–R4 only (never R1 cards) |

## Core Usage & Caveats

### 1. `motion` (formerly Framer Motion)
- Always import from `motion/react` (React), `motion` (vanilla JS), or `motion-v` (Vue) — do not use legacy `framer-motion` imports in new projects.
- Use `layout` prop for smooth reflows instead of hard jumps, and spring physics for interruptible gestures.
- Keep animations GPU-composited (`transform`, `opacity`) and wrap apps in `<MotionConfig reducedMotion="user">`.

### 2. `animate-ui`
- Drop-in replacement for Radix UI / Base UI / React Aria primitives used by shadcn/ui.
- Swap `import { Accordion } from 'radix-ui'` → `import { Accordion } from '@animate-ui/react/primitives/radix-ui'`, or run `npx @animate-ui/cli@latest animate all`.
- **License note:** `MIT + Commons Clause` (free for apps/products; do not resell the component library itself).

### 3. `affectui`
- One `.tsx` file per component with built-in styles (no Tailwind required), dark mode via `.dark` or `[data-theme="dark"]`, container queries, and `prefers-reduced-motion`.
- Register once in `components.json`: `"registries": { "@affectui": "https://www.affectui.com/r/{name}.json" }`.
- Also exposes MCP server `https://www.affectui.com/api/mcp` and `https://www.affectui.com/llms.txt`.

### 4. `number-flow`
- Use whenever numbers update live (pricing toggles, balances, KPIs, counters, trace costs). Digits roll smoothly while currency/unit symbols stay aligned.
- Respects tabular alignment so surrounding layout does not jitter during updates.

### 5. `dnd-kit`
- Layered architecture: `@dnd-kit/abstract` → `@dnd-kit/dom` → thin framework adapters (`@dnd-kit/react`, `@dnd-kit/vue`, `@dnd-kit/svelte`, `@dnd-kit/solid`).
- Supports pointer, mouse, touch, and keyboard sensors with ARIA live regions built in.

### 6. `bezier-easing`
```ts
import BezierEasing from "bezier-easing";
const easeOutQuart = BezierEasing(0.25, 1, 0.5, 1); // 0.0..1.0 input, clamped
```
- Use for custom JS-driven curves matching CSS `cubic-bezier(x1, y1, x2, y2)`. Prefer fast-out / gentle-settle curves (`ease-out`) for entrances.

### 7. `liquid-glass-react`
```tsx
import LiquidGlass from "liquid-glass-react";

<LiquidGlass displacementScale={64} blurAmount={0.1} saturation={130} aberrationIntensity={2} elasticity={0.35} cornerRadius={100} padding="8px 16px">
  <span>Action</span>
</LiquidGlass>
```
- **Browser caveat:** Safari and Firefox only partially support the SVG displacement refraction effect — always test fallback contrast so text stays ≥4.5:1 without displacement.
- **Anti-slop rule:** Never wrap dashboard cards or dense text panels in liquid glass (`V8`). Reserve it for single floating controls or hero moments over rich imagery/media.

### 8. `react-bits`
- 220+ components across Text Animations, Animations, Components, Micro, and Backgrounds in 4 flavors: `JS/TS` × `CSS/TW`.
- Register `@react-bits`: `"https://reactbits.dev/r/{name}.json"` in `components.json`.
- **Anti-slop rule:** Use at most one focal text/background effect per viewport; avoid stacking animated backgrounds behind dense reading copy.
- **License note:** `MIT + Commons Clause`.

### 9. `magicui`
- Copy-paste animated components & micro-interactions (copy buttons, progress bars, marquees, bento).
- **Anti-slop rule:** Skip gratuitous marquees, glowing borders, and purple shimmer buttons on utility/dashboard UI (`R1`). Pick functional micro-feedback (copy confirmation, progress, state transitions).

### 10. `radix-ui/primitives` & `cmdk`
- Use `radix-ui` (`MIT`) for accessible, keyboard-navigable headless overlays/menus/tabs/dialogs without hand-rolling focus traps or ARIA.
- Use `cmdk` (`MIT`) for fast, filterable `⌘K` command palettes in apps, dashboards, and docs. Keep groups clear and show keyboard shortcuts (`<kbd>`).

### 11. `react-dropzone`
- Lightweight HTML5 file drag-and-drop hook (`useDropzone`) with file-type/size validation and accessible keyboard/click fallback. Always render distinct idle, drag-active, rejected, uploading, and error states (`C7`).

### 12. `apache/echarts`
- Use for serious interactive dashboards, dense time-series, heatmaps, and multi-axis charts (`Apache-2.0`). Avoid decorative charts with fake data (`S9`) — every chart must answer a concrete decision.

### 13. `anime` (`animejs`)
- Powerful vanilla JS animation engine (`MIT`) for SVG morphs, path drawing, stagger grids, and complex timelines where `motion/react` is unnecessary or framework-agnostic code is preferred.

### 14. `react-toggle-dark-mode`
- Tiny animated sun/moon SVG theme toggle (`MIT`). Note: for complex design systems with zero extra deps, a clean CSS-transitioned SVG toggle is equally valid.

## Decision Rule

Before adding any animation library to a project:
1. Check if the project already has `motion` or CSS transitions that cover the need.
2. Pick the smallest library that solves the specific interaction (e.g., `number-flow` for rolling digits, `dnd-kit` for sorting).
3. Fine-tune timing & easing (`ease-out` enter, fast crisp exit, interruptible springs).
4. Verify with `prefers-reduced-motion: reduce` and check mobile performance.
