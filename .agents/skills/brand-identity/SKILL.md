---
name: brand-identity
description: >-
  Designs complete, mathematically verified visual brand identity systems from
  strategy to production code. Presents 2-3 distinct visual direction option
  cards first, then builds W3C design-tokens.json, verifies WCAG 2.2 AA/AAA
  contrast and color-blindness safety via scripts/brand_tokens_wcag.py, exports
  CSS custom properties and Tailwind v3/v4 tokens, crafts geometric SVG wordmarks
  and 16px favicons, compiles brand/BRAND-GUIDELINES.md and interactive
  brand/brand-board.html, and generates art-directed visuals via image-generator.
  Use when asked for brand identity, visual design system, color palette,
  typography, brand guidelines, brand board, design tokens, or logo concepts.
user-invocable: true
argument-hint: "[brand-name-or-repo-path]"
metadata:
  version: "1.0.0"
  category: brand
---

# Brand Identity: Unified Visual System, Design Tokens & Interactive Brand Board

A real brand identity is an **interconnected visual and technical architecture**—never a random hex palette slapped onto Inter and purple-blue SaaS gradients. `brand-identity` builds logo geometry, color physics, typography hierarchy, spatial rhythm, and production CSS/Tailwind tokens simultaneously from one strategic thesis.

---

## Non-Negotiable Visual Craft Standards

1. **Ban Default AI SaaS Aesthetic:** Never default to `#6366F1` indigo-purple gradients on pure `#000000` black with generic glowing blobs unless the user explicitly demands it. Use intentional tinted neutrals (warm stone `#FAF9F6`, cool slate `#0D1014`, archival paper, deep obsidian) and purposeful focal accents.
2. **60 / 30 / 10 Color Discipline:** 60% breathable canvas/surface neutrals, 30% structural ink & hairline borders, 10% high-signal brand primary/accent reserved for interactive focal points.
3. **100% WCAG 2.2 Programmatic Verification:** Never guess contrast ratios. Every text/surface and button label pair in both Light and Dark themes must pass `scripts/brand_tokens_wcag.py --strict` (`>= 7.0:1` AAA for primary body prose, `>= 4.5:1` AA for muted text and button labels, `>= 3.0:1` for large text/badges).
4. **Open-Source / Production-Safe Typography:** Default to battle-tested, permissively licensed (SIL OFL) Google/variable font pairings with intentional personality and clean system fallbacks—and always include a monospace face for metrics, code, or tabular pricing (`tabular-nums`).

---

## Two-Phase Execution Workflow

### Phase 1: Propose 2–3 Distinct Visual Direction Option Cards (Mandatory Pause)

Read `brand/brand-ssot.md` (or inspect the existing codebase UI). **Before writing final guideline files**, present **2–3 genuinely distinct Visual Identity Option Cards** side-by-side so the user makes an informed art-direction choice:

| Attribute | Direction A *(e.g., Swiss Editorial Precision)* | Direction B *(e.g., Industrial Dark Telemetry)* | Direction C *(e.g., Warm Tactile Craft)* |
| :--- | :--- | :--- | :--- |
| **Design Thesis** | Architectural authority, warm paper canvas, razor-sharp hairlines | Dark-first cockpit clarity, high-luminance signal accents | Approachable human warmth, editorial serif + crisp sans |
| **Canvas / Ink HEX** | `#FAF9F6` / `#141619` | `#0B0E14` / `#F1F5F9` | `#F7F3EC` / `#1C1917` |
| **Primary / Accent** | `#0F4C81` / `#D95D39` | `#38BDF8` / `#F59E0B` | `#166534` / `#C2410C` |
| **Display + Body + Mono** | `Space Grotesk` + `Plus Jakarta Sans` + `JetBrains Mono` | `Geist` + `Inter` + `Commit Mono` | `Fraunces` + `Instrument Sans` + `IBM Plex Mono` |
| **Corner & Border Feel** | Crisp `6px`–`10px`, `1px` hairlines | Tight `4px`–`6px`, technical grid | Soft `12px`–`16px`, tactile surfaces |
| **Geometric Mark Concept** | Constructivist monogram on `24x24` grid | Precision reticle / signal waveform | Organic continuous-stroke emblem |

*(Use `ask_question` when interactive to let the user pick Direction A, B, or C—or blend elements.)*

---

### Phase 2: Build, Verify & Export the Complete Brand Identity Kit

Once a direction is selected, execute all 6 deliverables in order:

#### 1. Author `brand/design-tokens.json` & Run WCAG 2.2 Compiler
Copy `templates/design-tokens.json.template` to `brand/design-tokens.json`, populate every token for both `light` and `dark` modes plus `semantic` states, and run:

```bash
python scripts/brand_tokens_wcag.py brand/design-tokens.json --export-dir brand/tokens --strict
```

- If **any** pair fails (`FAIL`) or triggers a deuteranopia collision warning, adjust lightness/chroma and re-run until `0 failures` are reported.
- This automatically compiles:
  - `brand/tokens/tokens.css` (`:root` + `[data-theme="dark"]` CSS variables)
  - `brand/tokens/tailwind.tokens.css` (Tailwind v4 `@theme`)
  - `brand/tokens/tailwind.tokens.js` (Tailwind v3 `theme.extend`)

#### 2. Craft Clean Geometric SVG Marks (`brand/assets/`)
Create two crisp, hand-authored vector SVGs built on a clean integer coordinate grid (`viewBox="0 0 28 28"` or `0 0 32 32`, max 4–6 geometric primitives—never messy hallucinated bezier spaghetti):
- `brand/assets/mark.svg` — Standalone app icon / favicon mark. **16px Test:** Must remain instantly recognizable at `16x16px` with strokes `>= 2px` and zero micro-text.
- `brand/assets/logo-lockup.svg` — Horizontal mark + clean geometric wordmark lockup using `currentColor` for effortless light/dark adaptation.

#### 3. Compile `brand/BRAND-GUIDELINES.md`
Populate `templates/BRAND-GUIDELINES.md.template` with the verified HEX/OKLCH palette, exact contrast ratios from Step 1, font pairings & modular type scale, clearspace rules, and AI art-direction prompt guardrails.

#### 4. Build Interactive `brand/brand-board.html`
Populate `templates/brand-board.html.template` with the brand's exact CSS variables, Google Fonts `<link>`, inline SVG lockups on light/dark/brand stages, click-to-copy swatches with real WCAG ratios, live hero specimen pulled from `brand/brand-ssot.md`, and "We Say / Never Say" voice cards.

#### 5. Progressive Agentic Visuals & Live Preview (When Available)
- **AI Moodboard & Asset Generation:** If an image generation tool or `image-generator` subagent is available (e.g., in Antigravity), offer or invoke it using the brand's Master Art-Direction Prompt from Section 6 of `BRAND-GUIDELINES.md` to generate:
  - `brand/assets/moodboard.png` (editorial texture, lighting, and material world)
  - `brand/assets/og-social-card.png` (`1200x630` OpenGraph visual background)
- **Design MCPs:** If Figma or Canva MCP tools are connected in the workspace, offer to push or sync the brand palette and assets directly.

#### 6. Codebase Wiring (When Operating Inside an App Repo)
If a frontend codebase exists (`Next.js`, `Vite`, `Astro`, `Remix`, `Nuxt`, `SvelteKit`):
- Offer (or apply when requested) wiring `brand/tokens/tokens.css` and `tailwind.tokens.*` into `app/globals.css` / `tailwind.config.*`, updating `<link rel="icon" href="/icon.svg">` with `mark.svg`, and aligning `<meta name="theme-color">`.
