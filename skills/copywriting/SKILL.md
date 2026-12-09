---
name: copywriting
description: >-
  Writes and rewrites high-converting, zero-slop marketing copy for homepages,
  landing pages, feature pages, product launches, microcopy, and sales assets.
  Pulls verified facts and customer verbatims from brand/brand-ssot.md, applies
  awareness-matched copy frameworks (Mechanism+Receipt, PAS, BAB, JTBD Switch),
  wires copy directly into codebase components or Markdown wireframes, and
  enforces 100/100 voice compliance via scripts/copy_voice_linter.py. Use when
  asked to write landing page copy, rewrite headlines, improve website messaging,
  draft feature pages, or remove AI slop from marketing text.
user-invocable: true
argument-hint: "[page-type-or-file-path]"
metadata:
  version: "1.0.0"
  category: marketing
---

# Conversion Copywriting: Mechanism, Verbatims & Zero AI Slop

AI-generated marketing copy fails because it strings together high-entropy corporate abstractions (*"Supercharge your workflow with our seamless, next-generation platform"*). Buyers glaze over it in 400 milliseconds.

**High-converting copy reads like a sharp founder explaining to a busy peer:**
1. Exact problem you have right now.
2. Concrete mechanism we built to kill it.
3. Hard proof receipt showing it works.
4. Zero-friction way to test it in 2 minutes.

---

## Pre-Flight Context Check (Mandatory)

1. Read `brand/brand-ssot.md` (and `brand/messaging-matrix.md` + `brand/BRAND-GUIDELINES.md` if present).
2. If operating inside a codebase, inspect the actual route/component (`app/page.tsx`, `src/pages/index.astro`, `index.html`) so copy fits real component slots, character rhythms, and responsive line breaks.
3. Identify the **Target Reader's Awareness Stage**:
   - **Cold / Problem-Aware** $\to$ Lead with the painful status-quo symptom (*PAS: Problem $\to$ Cost of Inaction $\to$ Mechanism*).
   - **Solution-Aware** $\to$ Lead with the concrete outcome + architectural difference (*Before $\to$ After $\to$ Bridge*).
   - **Product-Aware / Skeptical** $\to$ Lead with hard benchmarks, interactive proof, migration speed, and risk reversal.

---

## High-Converting Landing Page Blueprint (7 Blocks)

### Block 1: The 5-Second Above-the-Fold Hero
A stranger must answer three questions within 5 seconds without scrolling: **What is this? Who is it for? Why should I believe it beats what I do today?**

- **Eyebrow Badge (`3–6 words`):** Category noun or concrete release proof (*"Open-Source Postgres Branching"* — never *"Welcome to the Future"*).
- **H1 Headline (`6–12 words`):** Pick one proven formula:
  - *Outcome + Without Hated Tax:* `"Ship preview databases for every PR without copying production data."`
  - *Mechanism + Quantified Speed:* `"Sub-5ms edge feature flags backed by local WebAssembly."`
  - *Direct Status-Quo Kill:* `"Stop debugging production webhooks in shared Ngrok tunnels."`
- **Subheadline (`18–28 words`):** Spell out `[How the mechanism works]` + `[Who uses it]` + `[Quantified result]`.
- **Primary CTA + Friction-Killer Microcopy:**
  - Button: `Verb + Immediate Value` (*"Deploy Free Sandbox"*, *"Roast My Landing Page"* — never *"Submit"* or *"Get Started"* alone).
  - Microcopy below button: *"No credit card · Live in 45 seconds · CLI or GitHub OAuth"*.
- **Hero Visual / Proof Artifact:** Real product UI state, live interactive snippet, or before/after diff—never an abstract stock illustration.

### Block 2: Specific Social Proof Strip
- Replace vague *"Trusted by innovative teams"* with concrete specificity: `"Runs 14.2M daily syncs for engineering teams at [Logos]"` or `"4.9/5 across 310 verified reviews"` or named practitioner quotes citing a before/after metric.

### Block 3: The Cost of the Old Way (Problem Contrast)
- Show a crisp **"Without [Brand] vs. With [Brand]"** side-by-side comparison contrasting concrete steps/hours/dollars (e.g., *7 manual steps & 4 hours vs. 1 git push & 12 seconds*).

### Block 4: Three Mechanism-Backed Value Pillars
Never list 12 shallow feature bullets. Group around 3 outcomes, each containing:
1. **Outcome Headline** (what changes for the buyer's revenue, speed, or risk)
2. **Concrete Mechanism** (the specific technical or operational reason *why* it's true)
3. **Proof Receipt** (metric, benchmark, code snippet, or named customer quote from `brand-ssot.md`)

### Block 5: "Show, Don't Tell" Interactive / Technical Proof
- For DevTools/SaaS: 8-line copy-pasteable code block, real benchmark table, or interactive toggle.
- For Agencies/Services/E-Com: Tear-down case study, ingredient/material breakdown, or guaranteed deliverables timeline.

### Block 6: Objection-Crushing FAQ
Turn the top 4 sales blockers from `brand/brand-ssot.md` (Section 6) into blunt Q&As:
- Migration effort & lock-in / data export
- Security, compliance, and privacy boundaries
- Pricing predictability (what happens if usage spikes?)
- Honest comparison vs. DIY or main incumbent

### Block 7: High-Intent Closing CTA
Repeat the core value delta in one fresh angle with the primary CTA and explicit risk reversal.

---

## Mandatory Anti-Slop & Voice Verification Gate

After drafting or editing any copy file, **always** run the bundled linter before handing results back to the user:

```bash
python scripts/copy_voice_linter.py <target-file-or-dir> --ssot brand/brand-ssot.md --strict
```

- Rewrite every flagged line (`AI-SLOP`, `BRAND-LEXICON`, `WEASEL`, `WEAK-CTA`, `PUFFERY`).
- Re-run until `Copy Clarity Score: 100/100` with `0` findings.
- Also run `python scripts/cro_auditor.py <target-file>` when editing HTML/JSX/TSX landing pages to confirm H1 word count, CTA verbs, and proof density pass.
