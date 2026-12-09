---
name: email-lifecycle
description: >-
  Designs and writes behavioral lifecycle email sequences: onboarding activation
  flows, trial-to-paid conversion drips, reverse-trial downgrade warnings,
  abandoned checkout recovery, product changelog broadcasts, and churn rescue /
  win-back campaigns. Enforces plain-text peer voice and anti-slop rules via
  scripts/copy_voice_linter.py. Use when asked to write email sequences, drip
  campaigns, onboarding emails, cold/warm outbound follow-ups, newsletters, or
  churn reduction flows.
user-invocable: true
argument-hint: "[sequence-type]"
metadata:
  version: "1.0.0"
  category: marketing
---

# Lifecycle Email & Behavioral Activation Engineering

Time-based "Day 1 / Day 3 / Day 7" email blasts fail because they yell *"Did you check out Feature #4?"* at a user who hasn't even completed Step 1 of setup—while nagging power users who already finished onboarding an hour ago.

**Rule #1 of `email-lifecycle`:** Trigger emails off **behavioral state transitions (what the user did vs. didn't do)**, give every email **one singular job and one CTA**, and write like a helpful human peer—not an HTML glossy catalog.

---

## Core Lifecycle Flows & Trigger Blueprints

### Flow 1: Onboarding -> "Aha Moment" Activation (Days 0–14)
First, define the **Single Activation Milestone** from `brand/brand-ssot.md` (e.g., *first webhook replayed*, *first brand board exported*, *first team member invited*). Every email exits the user from this drip the instant that event fires!

| Trigger / Timing | Audience Condition | Subject Line Angle | Single Job & CTA |
| :--- | :--- | :--- | :--- |
| **1. `t + 0 min` (Welcome & Quickstart)** | Signed up | Plain, lowercase, personal (`quickstart: your first [outcome] in 2 mins`) | Give the **single fastest action** (1 CLI command or deep-link to preloaded template). Zero 6-link welcome buffets. |
| **2. `t + 24h` (Setup Stall Rescue)** | Signed up, `activated == false` | Name the #1 setup friction (`stuck on [step 1]? try the sample dataset`) | Offer a 1-click sample project / sandbox so they experience value before connecting production credentials. |
| **3. `Event: Activated` (Momentum Lock)** | `activated == true` | Celebrate concrete result + unlock compounding lever | Show what their first run produced and introduce the **habit loop** (automation trigger, Slack alert, or teammate invite). |
| **4. `Day 5` (Proof & Status-Quo Contrast)** | Active or evaluating | Specific peer receipt (`how [Customer A] cut [metric] by [X]%`) | Short 120-word teardown of a real customer workflow matching their archetype. |
| **5. `Trial End - 72h` (Usage-Backed Upgrade)** | Trial / Reverse-Trial expiring | Personal usage recap (`your Pro workspace summary (3 days left)`) | Summarize **their actual metrics achieved** (or explain cleanly what moves to Free vs. stays on Pro) + 1-click upgrade or 7-day extension reply. |

### Flow 2: Friction Diagnosis & Churn Rescue (Cancel / Downgrade Flow)
- **In-App Cancel Survey (Mandatory 1-Click Routing Before Email):**
  - *"Too expensive right now"* $\to$ Offer immediate 50% pause/hibernate plan or downgrade tier in-app.
  - *"Missing feature X"* $\to$ Route to roadmap alert tag so you only email them the day Feature X actually ships!
  - *"Didn't have time to set up"* $\to$ Trigger a personal plain-text founder/concierge 15-min setup offer.
- **Win-Back Email (`Churn + 45 Days`):** Never write *"We miss you! Come back for 10% off!"* Only send a win-back anchored to **3 concrete product improvements shipped since the date they left**.

### Flow 3: E-Commerce / Checkout Abandonment (3-Touch High-Trust Sequence)
1. **`t + 1 hour` (Helpful Utility, Zero Discount):** Restore cart in 1 tap + answer shipping/sizing/compatibility FAQ (catches distracted mobile buyers without training discount-hunting).
2. **`t + 24 hours` (Objection & Social Proof):** Surface verified buyer outcome/review + explicit return/warranty risk reversal.
3. **`t + 72 hours` (Incentive or Bundle Close — Optional):** Time-bounded free shipping, bonus add-on, or first-order credit only for net-new customers.

---

## High-Deliverability & High-Reply Writing Rules

1. **Subject Lines (`3–7 words`, `< 42 chars` for mobile):**
   - Look like an internal colleague's subject line. Avoid Title Case Screaming, fake `Re:`, spam triggers (`FREE!!!`, `Act Now`), and emoji clutter.
   - Pair every subject line with deliberate **Preview Text (`40–80 chars`)** that advances the hook rather than repeating *"View this email in your browser..."*.
2. **One Email = One Primary Link / CTA:**
   - Multiple competing links tank click-through and split focus.
3. **Plain-Text / Minimal HTML Superiority (B2B, SaaS, Founder Notes):**
   - Plain-text styled emails (`max-width: 580px`, crisp system/body font, real `Reply-To` inbox monitored by humans) consistently beat heavy multi-column marketing templates on primary-inbox placement and reply rates.
4. **Deliverability Technical Guardrails Checklist:**
   - Always verify `SPF`, `DKIM`, `DMARC` (`p=quarantine` or `p=reject`), custom tracking domain alignment, and `List-Unsubscribe` one-click headers (`RFC 8058`) on a dedicated sending subdomain (e.g., `mail.yourdomain.com`) separate from critical transactional password-reset mail (`tx.yourdomain.com`).

---

## Deliverable Format & Linter Gate

For every email in a sequence, output:
- **Trigger Event & Exit Condition**
- **From Name** (e.g., `Aytekin from [Brand]` vs. `team@`)
- **Subject Line A + Subject Line B** (for A/B test) + **Preview Text**
- **Full Body Copy** (`80–180 words` max for lifecycle nudges) + **Single CTA URL/Deep-Link**

Run `python scripts/copy_voice_linter.py <drafted-emails-file> --ssot brand/brand-ssot.md --strict` before finalizing to guarantee zero robotic filler.
