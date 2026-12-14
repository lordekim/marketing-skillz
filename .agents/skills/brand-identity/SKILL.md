---
name: brand-identity
description: >-
  Designs complete, mathematically verified visual brand identity systems from
  strategy to production code and print-ready brand books, with granular
  step-level subcommands (explore, palette, marks, print, spec, dark, export,
  wire). Presents 2-3 visual direction option cards or repairs user-supplied
  palettes and layered SVGs, enforces WCAG 2.2 AA/AAA contrast via
  scripts/brand_tokens_wcag.py, computes CMYK Coated/Uncoated/100% K/1-color
  flexo separations, isolates 1:1 compact square icons, runs a 5-gate design
  loop on Logo Anatomy & Word Presentation, and outputs BRAND-GUIDELINES.md,
  brand-board.html, offline MHTML, and visually verified landscape
  BRAND-IDENTITY.pdf with a static Dark Theme frame. Use when asked for brand
  identity, visual systems, color palette fixing, print-safe CMYK colors,
  typography, brand boards, design tokens, or logo concepts.
user-invocable: true
argument-hint: "[explore | palette | marks | print | spec | dark | export | wire] [target]"
metadata:
  version: "2.0.0"
  category: brand
---

# Brand Identity: Visual Architecture, Tokens & Print-Ready Brand Books

`brand-identity` builds an interconnected visual and technical system—logo geometry, WCAG-verified digital colors, print-safe CMYK separations, typography hierarchy, dark-mode specs, and production code tokens—from one strategic thesis.

Run `/brand-identity [target]` for the full end-to-end pipeline, or invoke any single step directly to iterate economically without regenerating unrelated artifacts.

---

## Step-Control Command Matrix

| Command | Scope | Primary Output |
| :--- | :--- | :--- |
| `/brand-identity [target]` | Full 2-phase pipeline *(default: Pause on options $\to$ build & visually audit full kit)* | Complete `brand/` identity kit + `BRAND-IDENTITY.pdf` |
| `/brand-identity explore` | Present 2–3 visual direction cards (isolating distinct ideas in `concepts/<idea-slug>/` and variations of an idea in `concepts/<idea-slug>/variations/<variation-slug>/`) | Side-by-side comparison PNG (`concepts/<idea-slug>/comparisons/`) + option cards / HTML |
| `/brand-identity palette [img\|hex]` | Repair user-supplied palettes (`Fix A`/`Fix B`), run WCAG 2.2 strict audit, compile multi-colorway SVG tests | `design-tokens.json`, `tokens/*`, palette comparison PDF |
| `/brand-identity marks [svg]` | Craft or layer-color `logo-lockup.svg` + isolate `1:1` compact square marks (`<= 64px`, wordmark stripped) | `logo-lockup.svg`, `icon-square-{light,dark,transparent}.svg` |
| `/brand-identity print` | Compute CMYK Coated (`< 285%` TAC), Uncoated/Kraft, `100% K` vs. Rich Black, Pantone refs & 1-color flexo SVGs | Print separation table + `*-print-*.svg`, `*-1color-ink.svg` |
| `/brand-identity spec` | Run the **5-Gate Design Loop** on Page 2 (`Logo Anatomy & Word Presentation`, web font rules, deployment matrix) | Verified Technical Spec page + synced `BRAND-GUIDELINES.md` |
| `/brand-identity dark` | Build or refine the static **Dark Theme preview frame** and verify dark-mode WCAG contrast pairs | Dark token stack + inverted navbar/card preview frame |
| `/brand-identity export` | Compile `brand-board.html`, clean-header landscape `BRAND-IDENTITY.pdf`, offline `.mhtml`, and run visual page audit | Visually verified `BRAND-IDENTITY.pdf` + `brand-board.mhtml` |
| `/brand-identity wire` | Wire `tokens.css`, Tailwind v3/v4 tokens, `<link rel="icon">`, and `<meta name="theme-color">` into app codebase | Production CSS/Tailwind & HTML wiring diff |

---

## Non-Negotiable Visual & Editorial Standards

1. **No Default AI Aesthetic:** Never fall back to `#6366F1` indigo-purple gradients or pure `#000000` black. Use intentional tinted neutrals (`#FAF9F6`, `#F4F2EC`, `#0D1014`, `#11170F`) with `60 / 30 / 10` surface/ink/accent discipline.
2. **Programmatic WCAG 2.2 Gate (`--strict`):** Every Light and Dark text/surface/button pair must pass `python scripts/brand_tokens_wcag.py brand/design-tokens.json --export-dir brand/tokens --strict` (`>= 7.0:1` AAA body prose, `>= 4.5:1` AA muted ink & button labels, `>= 3.0:1` large badges).
3. **Clean Editorial Typography:** Use open SIL OFL / Google Fonts with `tabular-nums` sans (`Space Grotesk` + `Plus Jakarta Sans`, etc.) for eyebrows, badges, HEX/CMYK tables, and captions. Reserve monospace strictly for actual code blocks or explicit developer/CLI brands. Never prefix eyebrows or headers with numbered slashes (`01 /`, `02 /`).
4. **Respect User Palettes & Layered SVGs:** When given user swatches or screenshots, preserve hue intent while mathematically repairing contrast/saturation (`Fix A`/`Fix B`). When given a semantic layered `mark.svg` (`#bigC`, `#Bean_L`, `#a`, etc.), color each layer purposefully—never flatten to `currentColor` or hallucinate geometry not present in the actual SVG path commands (`L` straight line vs. `C` curve).
5. **Clean Print/PDF Craft:** Strip or hide interactive web chrome (`Theme Mode`, `Open Portal`, `WCAG PASS` badges) in `@media print`, keep lifestyle/AI photography **opt-in**, eliminate half-empty pages or orphan table rows, and visually inspect **every rendered page** of `BRAND-IDENTITY.pdf` via `read_file`.
6. **Localized Tone Precision:** Keep technical specs neutral and concrete. If the user asks for a brief witty remark on one specific detail, confine it strictly to that single detail with zero tone bleed elsewhere.
7. **Multi-Option Comparison Image & Mark Iteration Loop:** Whenever asked for multiple directions, angles, or logo concepts, **always generate a high-resolution side-by-side comparison PNG image** (rendered at `2x` scale inside `concepts/<idea-slug>/comparisons/<batch>-comparison.png`, or `concepts/cross-idea-comparison.png` when comparing different brand names) displaying each option's enlarged mark, light/dark lockups, `48px`/`32px`/`16px` square icons, and 1-color stencil. Visually inspect the rendered PNG via `read_file` and run an iteration loop (`Draft -> Render PNG -> Visual Critique -> Refine -> Re-render`) before finalizing.
8. **Strict Per-Idea Folder Isolation (No Flat `concepts/` Pile-Ups):** Every distinct brand idea/name gets **one dedicated parent folder** (`concepts/<idea-slug>/`). Every visual variation, mark angle, or palette exploration of that same idea **must nest inside** `concepts/<idea-slug>/variations/<variation-slug>/`, and its comparison HTML/PNG/PDF sheets must live inside `concepts/<idea-slug>/comparisons/`. **Never** create flat `concepts/<idea>-<variation>/` sibling folders or dump loose `concepts/<idea>-*.png/.html` files at the root of `concepts/`. Scaffold with `python scripts/concepts_organizer.py --init <idea-slug> --variations <v1,v2,...>` and verify with `python scripts/concepts_organizer.py concepts --strict`.

---

## Step Execution Reference

### 1. Direction Exploration (`/brand-identity explore`)
Read `brand/brand-ssot.md` (or inspect codebase UI). Present **2–3 distinct Visual Direction Option Cards** before locking tokens (pause via `ask_question` when interactive):

| Attribute | Direction A *(Swiss Editorial)* | Direction B *(Industrial Dark Telemetry)* | Direction C *(Warm Tactile Craft)* |
| :--- | :--- | :--- | :--- |
| **Thesis** | Architectural authority, archival paper, `1px` hairlines | Dark-first cockpit clarity, high-luminance signals | Human warmth, editorial serif + crisp sans |
| **Canvas / Ink** | `#FAF9F6` / `#141619` | `#0B0E14` / `#F1F5F9` | `#F7F3EC` / `#1C1917` |
| **Primary / Accent** | `#0F4C81` / `#D95D39` | `#38BDF8` / `#F59E0B` | `#166534` / `#C2410C` |
| **Typography** | `Space Grotesk` + `Plus Jakarta Sans` (`tabular-nums`) | `Geist` + `Inter` + `Commit Mono` | `Fraunces` + `Instrument Sans` (`tabular-nums`) |
| **Mark Concept** | Constructivist monogram (`24x24` grid) | Precision reticle / waveform | Custom outer emblem + split symbol |

*(Isolate distinct brand ideas in `concepts/<idea-slug>/` and nest all variations/angles of the same idea under `concepts/<idea-slug>/variations/<variation-slug>/` rather than overwriting `brand/` or piling up flat folders in `concepts/`. Always render the `2x` side-by-side comparison PNG inside `concepts/<idea-slug>/comparisons/` and inspect it via `read_file` to iterate on mark quality before delivery.)*

### 2. Palette, Tokens & WCAG Compiler (`/brand-identity palette`)
- Copy `templates/design-tokens.json.template` to `brand/design-tokens.json` (or repair user-supplied palettes into calibrated `Fix A` / `Fix B` candidates tested directly on the user's SVG in a review PDF).
- Run `python scripts/brand_tokens_wcag.py brand/design-tokens.json --export-dir brand/tokens --strict` until `0 failures` and zero deuteranopia collisions. Exports `tokens.css`, `tailwind.tokens.css`, and `tailwind.tokens.js`.

### 3. Vector Lockups & Isolated `1:1` Square Marks (`/brand-identity marks`)
- `brand/assets/logo-lockup.svg` — Full horizontal lockup (`>= 140px` target, `110px` floor). Preserve and color semantic layer IDs when the user provides `mark.svg`.
- **Compact `1:1` Square Icons (`<= 64px`):** Drop horizontal wordmark text completely; center ONLY the emblem/monogram on a `48x48` optical grid (`~12%` margin): `icon-square-light.svg`, `icon-square-dark.svg`, and `icon-square-transparent.svg`. Test legibility at `48px`, `32px`, and `16px`.

### 4. Print-Safe CMYK, Uncoated & Flexo Separations (`/brand-identity print`)
Compute side-by-side press separations alongside screen sRGB:
- **CMYK Coated:** Capped `< 285%–300%` TAC with press-simulated HEX chips.
- **CMYK Uncoated / Kraft:** Compensated for dot gain and substrate absorption.
- **Black & Stock Rules:** `4C Rich Black` only for display `>= 18pt`; pure `100% K` (`0/0/0/100`) for `< 18pt` body text and fine wordmark vectors; `0%` ink for paper/parchment base stock.
- **Pantone Disclaimer:** Label spot codes explicitly as *visual reference equivalents—verify physical drawdowns against a Pantone Formula Guide before production*.
- **Print SVGs:** Export `logo-lockup-print-coated.svg` (`100% K` text), `icon-square-print-coated.svg`, `icon-square-print-uncoated.svg`, and `icon-square-1color-ink.svg` (single-plate flexo/stencil knockout).

### 5. Technical Spec & Guidelines (`/brand-identity spec`)
Populate `templates/BRAND-GUIDELINES.md.template` (unnumbered headings, WCAG ratios, Google Fonts vs. locked SVG rules, Web/Email/Print/Packaging deployment matrix, Print CMYK table, Dark Theme surface mapping) and author Page 2 of `brand-board.html`.

#### Mandatory Creative & Technical Design Loop: `Logo Anatomy & Word Presentation`
Do **not** ship `Logo Anatomy & Word Presentation` on Draft 1 if any detail is loose or generic. Loop (`Draft -> Inspect SVG & PDF -> Critique -> Refine -> Re-render`) until **all 5 gates pass**:

```text
LOOP until ALL 5 Gates Pass:
  1. Technical Geometry Truth   -> Inspect raw SVG layer IDs, viewBox, and actual path commands
                                   (straight L segments vs. C/Q curves, counters, spurs). Zero
                                   hallucinated shapes.
  2. Creative Presentation      -> Articulate *how* visual construction makes the wordmark globally
     & Global Parsability          parsable and memorable (color pivots, cadence breaks, custom
                                   framing)—no unrequested etymology backstory or generic fluff.
  3. Type vs. Custom Path Split -> Separate custom paths from real typefaces clearly and verify web
                                   licensing (e.g., Google Fonts embeddable on websites vs. locked
                                   SVG logo files protecting custom geometry/kerning).
  4. Register & Tone Precision  -> Crisp technical architecture prose (never marketing feature
                                   cards). Confine any requested wit strictly to its single target.
  5. Visual Render & Page Fit   -> Recompile BRAND-IDENTITY.pdf and inspect Page 2 via read_file.
                                   Confirm balanced visual rhythm, clean wrapping, zero overflow.
  IF any gate is weak -> Revise copy/layout & repeat loop.
```

### 6. Static Dark Theme Frame (`/brand-identity dark`)
Because interactive `[data-theme="dark"]` toggles do not work in static PDFs, build a dedicated Dark Theme preview frame (`#11170F` / dark canvas, elevated cards, subtle wells, dark-mode WCAG ratios, inverted navbar with inverted SVG lockup, dark square avatar, and a realistic dark-mode component card).

### 7. Board, PDF & Offline MHTML Export + Visual Audit (`/brand-identity export`)
Compile `brand/brand-board.html` (from `templates/brand-board.html.template`) into landscape A4 `BRAND-IDENTITY.pdf` (plus single-file `brand-board.mhtml` with embedded MIME parts when requested):
- **Page 1:** Primary & Inverted Lockups + Compact `1:1` Square Marks (`48px / 32px / 16px`).
- **Page 2:** Dedicated Technical Specification & Architecture (`Logo Anatomy & Word Presentation`, Typography Stack, Deployment Matrix).
- **Page 3:** Color System Swatches + Side-by-Side Symbol Production (`Screen`, `Coated`, `Uncoated`, `1-Color Stencil`).
- **Page 4:** Print Color Separations Table (all rows on one page).
- **Page 5:** Dedicated Static Dark Theme Frame.
- **Visual Audit Gate:** Run `copy_voice_linter.py --strict` (`100/100`) and inspect **every page** of `BRAND-IDENTITY.pdf` via `read_file` to confirm zero clipped cards, zero orphan rows, zero interactive header buttons in print, and balanced layout.

### 8. Optional Visuals & Codebase Wiring (`/brand-identity wire`)
- Wire `brand/tokens/tokens.css`, `tailwind.tokens.*`, `<link rel="icon">`, and `<meta name="theme-color">` into frontend frameworks (`Next.js`, `Vite`, `Astro`, `Remix`, `Nuxt`, `SvelteKit`).
- Offer Figma/Canva MCP sync if connected, and offer `image-generator` moodboards strictly as an opt-in supplement outside the core technical PDF.
