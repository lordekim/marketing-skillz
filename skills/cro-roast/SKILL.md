---
name: cro-roast
description: >-
  Executes a brutal, revenue-first Conversion Rate Optimization (CRO) teardown
  of a landing page, pricing page, signup flow, or checkout—local codebase or
  live URL. Triages conversion leaks into FATAL, REVENUE, COMPOUNDING, and FLUFF
  tiers using scripts/cro_auditor.py, scripts/copy_voice_linter.py, and live
  browser 390px/1440px viewport checks, ending in immediate code/copy PR fixes.
  Use when asked to "roast my landing page", audit conversion rates, fix high
  bounce rates, optimize signup/checkout funnels, or run a CRO review.
user-invocable: true
argument-hint: "[target-url-or-file-path]"
metadata:
  version: "1.0.0"
  category: marketing
---

# CRO Roast: Revenue-First Conversion Teardown That Ends in a Merged PR

Most CRO audits waste weeks debating whether a CTA button should be emerald green or cobalt blue while visitors bounce in 3 seconds because nobody can tell what the product actually does, mobile horizontal overflow hides the signup button, and the demo form demands 9 mandatory fields including "Annual Company Revenue" and "Phone Number."

**A CRO Roast kills revenue leaks in strict dollar order—and ships the code/copy diff immediately.**

---

## The Prime Directive: Fatal First, Fluff Never

```text
Conversion Leak Detected
├── Tier 1 — FATAL: Completely prevents comprehension or blocks signup/checkout completion
│   └── ACTION: Fix immediately in this PR. Zero cosmetic tweaks until fatal leaks are dead.
├── Tier 2 — REVENUE: Visitors understand the page, but high friction or zero proof kills action
│   └── ACTION: Ship copy/form/layout diff in this PR (or top of this week's sprint).
├── Tier 3 — COMPOUNDING: Funnel instrumentation, A/B test hypotheses, progressive profiling
│   └── ACTION: Prioritized experimentation backlog with ICE/PIE scores and sample-size math.
└── Tier 4 — FLUFF: Micro-animations, button border-radius debates, footer link ordering
    └── ACTION: Quarantine at the bottom. Never touch fluff while Tier 1–2 leaks exist.
```

---

## The 7 Fatal & High-Revenue Conversion Checks

### 1. The 5-Second Blindfold Test Failure (`FATAL` / `REVENUE`)
- **The Crime:** Hero H1 is a philosophical slogan (*"Reimagining Digital Synergy"*) or an AI-slop soup. A stranger looking only at the `1440x900` desktop or `390x844` mobile above-the-fold viewport cannot state (a) what category the product is in, (b) who uses it, or (c) what concrete outcome it produces.
- **The Fix:** Rewrite H1 + Subheadline using verified mechanisms and receipts from `brand/brand-ssot.md`.

### 2. Hidden, Broken, or High-Anxiety Primary CTA (`FATAL`)
- **The Crime:** Primary CTA sits below the fold on `390px` mobile viewports, throws a console/404 error, uses vague labels (*"Submit"*, *"Learn More"*), or forces *"Book a 45-Min Sales Call"* for a $29/mo self-serve tool without any product screenshot or interactive preview.
- **The Fix:** Surface one unmistakable outcome-verb CTA above the fold with friction-killer microcopy (*"No credit card · 2-min setup"*).

### 3. The Interrogation Form Wall (`REVENUE`)
- **The Crime:** Asking for First Name, Last Name, Work Email, Phone Number, Company Name, Job Title, Team Size, and "How did you hear about us?" before delivering a single ounce of product value.
- **The Fix:** Strip signup/lead capture to **1–2 inputs** (Google/GitHub OAuth or Work Email), enrich company data asynchronously from domain, and move qualification to post-signup onboarding.

### 4. Zero Verifiable Proof Near Decision Points (`REVENUE`)
- **The Crime:** Asking buyers to trust claims of speed, ROI, or security with zero numbers, zero real product screenshots, zero named humans, and fake-looking stock avatars.
- **The Fix:** Place concrete benchmarks, architecture receipts, and named customer outcomes adjacent to the Hero CTA and Pricing cards.

### 5. Navigation & Competing CTA Attention Bleed (`COMPOUNDING`)
- **The Crime:** Paid-ad landing pages or high-intent homepages stuffed with 11 top-nav links, 3 competing hero buttons of equal visual weight, a floating chatbot covering the mobile CTA, and an instant newsletter popup at `t = 2s`.
- **The Fix:** Enforce strict visual hierarchy (1 solid primary CTA + at most 1 quiet outline secondary action; `<= 5` top-nav items, or stripped header on paid landing pages).

### 6. Pricing Black Box & Surprise Friction (`REVENUE`)
- **The Crime:** Hiding all pricing behind *"Contact Us"* when competitors publish transparent self-serve tiers, or ambushing buyers with hidden mandatory onboarding fees at checkout.
- **The Fix:** Show transparent anchor pricing (even Enterprise `"Starting at $X/mo"` ranges) paired with clear tier differentiation (delegate deep restructuring to `pricing-strategy`).

### 7. Mobile Viewport & Speed Self-Owns (`FATAL`)
- **The Crime:** Uncompressed 8MB hero video stalling LCP, horizontal scroll overflow on `390px` iPhone screens, tap targets `< 44x44px`, or dark-mode text with `2.1:1` unreadable contrast.
- **The Fix:** Responsive container constraints, `44px` minimum touch height, and WCAG-verified tokens via `brand_tokens_wcag.py`.

---

## Execution Procedure

1. **Run Automated Static & Copy Diagnostics First:**
   ```bash
   python scripts/cro_auditor.py <target-url-or-file>
   python scripts/copy_voice_linter.py <target-file> --ssot brand/brand-ssot.md
   ```
2. **Progressive Live Viewport & Analytics Inspection (When Available):**
   - If the target is a live URL or running dev server and a `browser` subagent is available, inspect the rendered above-the-fold state at both **`390x844` (Mobile)** and **`1440x900` (Desktop)**, verifying CTA visibility, form friction, and console errors.
   - If analytics MCPs (GA4, PostHog, Adspirer) are connected, pull real landing-page bounce rate and step-by-step funnel drop-off before prioritizing hypotheses.
3. **Deliver the Blunt Verdict & Ship the Code Diff:**
   Output the teardown in this exact structure—and if operating inside a codebase, apply or provide exact drop-in component diffs for all Tier 1–2 issues:

```markdown
# 🔥 The CRO Roast: [Target Page / URL] (CRO Score: [X]/100)

> **The Blunt Verdict:** [One unvarnished sentence naming why visitors are bouncing without converting.]

## Tier 1: FATAL CONVERSION BLOCKERS (Fixed in This PR)
- [ ] **[Issue Name]** — *Why it kills signups/revenue:* [Mechanism]
  - **Code / Copy Diff:**
    ```diff
    - <h1>Unlock the Future of Seamless Workflows</h1>
    + <h1>Ship preview Postgres branches for every pull request in 1.2 seconds</h1>
    ```

## Tier 2: HIGH-REVENUE LEAKS (Fix This Week)
- [ ] **[Form / Proof / CTA Leak]** | Expected Conversion Lift: High | Effort: [X] mins

## Tier 3: COMPOUNDING A/B HYPOTHESES
- **Hypothesis:** Changing `[Variable]` from `[Control]` to `[Variant]` for `[Segment]` will increase `[Primary Conversion Metric]` because `[JTBD / Anxiety Mechanism]`.

## Tier 4: FLUFF (Ignore Until Tiers 1–2 Ship)
- [Minor cosmetic notes]
```
