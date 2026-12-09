---
name: pricing-strategy
description: >-
  Architects SaaS, DevTool, E-Commerce, and service pricing, packaging, value
  metrics, Good-Better-Best tier structures, freemium vs. free-trial vs.
  reverse-trial mechanics, Van Westendorp willingness-to-pay research, and
  high-converting pricing pages. Updates verified pricing in brand/brand-ssot.md.
  Use when asked to set or raise prices, design pricing tiers, choose a value
  metric, choose freemium vs. trial, or build/optimize a pricing page.
user-invocable: true
argument-hint: "[product-or-pricing-page-path]"
metadata:
  version: "1.0.0"
  category: marketing
---

# Pricing, Packaging & Monetization Architecture

Pricing is the highest-leverage growth lever in any business: a **1% improvement in monetization yields 3–4x the profit impact of a 1% acquisition lift**, yet most founders copy a competitor's 3-column grid in 20 minutes and leave 40% of net dollar retention on the table.

---

## Step-by-Step Monetization Workflow

### Step 1: Select the Right Value Metric (Before Picking Dollar Numbers)
A **Value Metric** is *what you charge per* (seats, active contacts, compute seconds, synced events, % of recovered revenue). Test every candidate metric against 3 criteria:

1. **Aligns With Customer Value:** When the customer gets 10x more value/revenue from your product, does this metric naturally grow? *(Charging per-seat for an AI automation tool that reduces headcount punishes your best customers!)*
2. **Easy to Predict Before Buying:** Can an economic buyer estimate next month's invoice in 15 seconds without a spreadsheet? *(If usage is spiky, include soft caps, rollover buffers, or committed-spend tiers so buyers don't fear surprise bills.)*
3. **Low Friction to Adopt Internally:** Charging per viewer/collaborator kills viral internal spread; make **read-only / viewer seats free** and monetize active creators, environments, or production throughput.

### Step 2: Choose the Entry Motion (Freemium vs. Free Trial vs. Reverse Trial)

| Motion | Best When... | Fatal Trap to Avoid |
| :--- | :--- | :--- |
| **Freemium** | Low marginal COGS per free user + strong viral loop ("Powered by X" badge, shared links, OSS/DevTool bottom-up adoption) | Giving away 95% of the value on Free so nobody upgrades until 500 employees |
| **14-Day Time-Boxed Trial (No CC)** | Fast Time-to-First-Value (`< 15 mins`), clear workflow habit formed inside 2 weeks | Starting the clock before setup finishes, or locking key activation features behind a paywall |
| **Reverse Trial** *(Recommended for B2B SaaS)* | Every new signup starts on **14 days of full Pro**, then gracefully downgrades to limited Free (keeping their data) instead of a hard lockout | Failing to highlight which Pro features they actually used on Day 10 before downgrade |
| **Paid Pilot / Guided Demo** | High-ACV enterprise (`> $15k/yr`), heavy data migration, or high inference/infra COGS per run | Offering "free trials" where prospects stall without implementation onboarding |

### Step 3: Good – Better – Best Packaging Architecture (3–4 Tiers Max)
Never gate **table-stakes usability**; gate **scale, governance, and multi-team coordination**:

- **Tier 1 — Starter / Entry (Land):** Removes all adoption friction for solo builders or single-team proofs of concept.
- **Tier 2 — Pro / Growth (Highlighted Center Anchor — 70% of Self-Serve Conversions):** Built around the core ICP's full production workflow. Visually badged with **who it fits** (*"Most Popular for 5–50 Person Teams"*).
- **Tier 3 — Business / Enterprise (Expand & Risk Governance):** Monetizes what large buyers gladly pay 3–5x for: **SSO/SAML, SCIM, RBAC, audit logs, SOC2/HIPAA BAA, dedicated Slack/SLA, data residency, custom limits**—keeping those enterprise taxes off Pro!

### Step 4: Willingness-to-Pay (WTP) & Price Increase Guardrails
- **Van Westendorp 4-Question Survey** (for customer interviews):
  1. At what price would this feel *so cheap* you'd question its quality/reliability?
  2. At what price is it a *great bargain*?
  3. At what price does it start feeling *expensive, though still worth considering*?
  4. At what price is it *too expensive* to consider?
- **Annual Billing Incentive:** Frame as **"2 Months Free"** (psychological concrete gain) rather than *"16.7% discount"* (abstract percentage), and default the toggle thoughtfully based on ICP cash-flow norms.
- **Grandfathering Rule for Price Increases:** Reward early loyalists with 6–12 months of legacy pricing lock (or lifetime lock on legacy limits) while applying new pricing immediately to net-new signups.

---

## High-Converting Pricing Page Blueprint

When building or auditing `/pricing` (in code or wireframe):
1. **1-Line Persona Descriptor Under Every Tier Name:** Buyers shouldn't decode 35 rows to guess their column (*"Pro — For shipping teams running production workloads"*).
2. **Max 6–8 Differentiating Bullets Inside Tier Cards:** Move the 40-row exhaustive matrix into a collapsible comparison table below the fold.
3. **Tabular Numerals (`font-variant-numeric: tabular-nums`):** Ensure monthly/annual toggle swaps never cause layout shift.
4. **Transparent Enterprise Floor:** Write `"Starting at $990/mo"` instead of an opaque `"Contact Sales"` black box whenever possible.
5. **Pricing-Specific FAQ Right Below Tiers:** Answer *exact* billing anxieties: *"What happens if I exceed my monthly quota?"*, *"Can I cancel in 1 click?"*, *"Do read-only teammates count as paid seats?"*.

---

## Verification & Sync
1. Write finalized pricing tiers, value metrics, and risk-reversal policies into **Section 3 of `brand/brand-ssot.md`** (and sync `seo/kb/brand-ssot.md` if present so Schema.org `Offer` markup never drifts!).
2. Run `python scripts/cro_auditor.py <pricing-page>` and `python scripts/copy_voice_linter.py <pricing-page>` if modifying pricing page markup.
