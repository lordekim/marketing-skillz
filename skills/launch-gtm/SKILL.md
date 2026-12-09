---
name: launch-gtm
description: >-
  Plans and executes high-velocity Go-to-Market (GTM) launches across Product
  Hunt, Hacker News (Show HN), X/LinkedIn founder launch weeks, viral waitlists,
  and Tier 1/2/3 product release cadences. Produces day-by-day runbooks, channel-
  native launch copy, asset specs, and post-launch momentum loops grounded in
  brand/brand-ssot.md. Use when launching a new product, planning a Launch Week,
  drafting a Show HN or Product Hunt launch, or designing a waitlist/beta ramp.
user-invocable: true
argument-hint: "[product-or-feature-launch]"
metadata:
  version: "1.0.0"
  category: marketing
---

# Go-to-Market (GTM) & Launch Engineering

A launch is not a single Tuesday tweet—it is an **orchestrated narrative spike** designed to turn passive spectators into activated users within a 72-hour window. One-off announcements evaporate; **tiered launch cadences and Launch Weeks** compound distribution every quarter.

---

## Step 1: Classify the Launch Tier (Match Effort to Impact)

Never burn Tier-1 audience goodwill on a minor settings toggle, and never quietly merge a game-changing capability without a GTM arc:

| Launch Tier | Definition | Channels Activated | Preparation Window |
| :--- | :--- | :--- | :--- |
| **Tier 1 (Flagship / 0-to-1 / Launch Week)** | New product, major category wedge, pricing overhaul, or 5-Day Launch Week | Homepage takeover, Product Hunt / Show HN, Founder X/LinkedIn demo video, full customer email, partner co-marketing, press/podcasts | 2–4 weeks |
| **Tier 2 (Core Capability / Integration)** | Unlocks a new ICP use case or kills a top sales objection | Dedicated feature page, segmented email to matching users, 60-sec screen-recorded demo thread, changelog + community post | 5–7 days |
| **Tier 3 (Velocity Polish / Papercuts)** | UX speedups, bug fixes, minor QoL requests | Weekly/monthly Changelog roundup, in-app toast, personal DM reply to every user who requested it | Same day |

---

## Step 2: Channel-Native Playbooks (Zero Cross-Posted Corporate PR)

Each technical and buyer community ruthlessly punishes tone-deaf marketing speak. Adapt the exact same `brand/brand-ssot.md` facts to each venue's native physics:

### A. Hacker News (`Show HN`) Playbook
- **Title Format:** `Show HN: [Brand] – [Plain-English literal description of what it does in <= 70 chars]`
  - *Good:* `Show HN: Kestrel – Zero-egress edge config sync in Rust using io_uring`
  - *Fatal:* `Show HN: Kestrel – Supercharge Your Next-Gen Cloud Config Workflows 🚀`
- **Landing Page Readiness Requirement:** Zero login wall before trying/seeing the tool! Include an instant live sandbox, interactive playground, or architecture diagram + public benchmarks on click #1.
- **Founder Top Comment (`150–250 words`):**
  1. Exact technical frustration that forced you to build it.
  2. Architectural trade-offs you chose (and **what it does NOT do well yet**—candor wins HN).
  3. How to test it locally or in the browser in 30 seconds + explicit ask for brutal feedback.

### B. Product Hunt Launch Runbook
- **Timing:** `12:01 AM PT` launch so full global 24-hour voting window accumulates evenly.
- **Asset Checklist:**
  - **Tagline (`<= 60 chars`):** Concrete outcome + ICP (no buzzwords).
  - **Gallery Carousel (`1270x760`, 5–6 slides):** Slide 1 = 5-second outcome + real UI; Slide 2 = Before vs. After old status quo; Slides 3–4 = Core mechanisms with proof; Slide 5 = Pricing / PH-exclusive extended trial.
  - **60–90s Founder Loom/Demo Video:** Open at `0:00` inside the actual product solving the problem—zero 12-second animated logo intros!
  - **Maker First Comment:** Story, verifiable receipts, transparent roadmap, and direct offer tailored for early adopters.
- **Compliance Rule:** Share direct feedback links and rally genuine users/community to join the discussion; never buy votes or use engagement pods (triggers algorithmic demotion).

### C. Founder-Led X & LinkedIn Launch Video + Thread
- **The 45–75 Second Native Demo Video Rule:** Silent-autoplay friendly (clean captions, tight zoom on the exact "aha" action in the first 3 seconds, human voiceover or crisp kinetic cuts).
- **Post Structure:**
  - *Line 1 (Hook):* Concrete pain + hard number (`"We spent 140 hours debugging broken staging webhooks—so we built a local replay engine in 4.2ms."`).
  - *Body:* 60-sec native video showing the mechanism end-to-end.
  - *Reply #1:* Link to interactive demo / repo + migration offer.

### D. Viral Waitlist & Beta Ramp (Pre-Launch Only)
Never run a dead email-collection black hole:
1. **Immediate Post-Signup Utility:** Deliver an instant diagnostic tool, benchmark report, or interactive sandbox right on the thank-you screen.
2. **2-Question Qualification Micro-Survey:** Ask *Current Stack/Tool* + *Urgency* *after* the email is already captured—auto-fast-tracking best-fit design partners into personal founder onboarding calls.
3. **Double-Sided Milestone Referrals:** Unlock concrete product utility (e.g., priority queue jump, permanent bonus quota, founder teardown) rather than generic swag sweepstakes.

---

## Step 3: T-14 to T+7 Launch Runbook Output

Generate a concrete, owner-ready launch schedule covering:
- **Pre-Flight (`T-14` to `T-2`):** Landing page `cro-roast` passed (`>= 85/100`), analytics/UTM instrumentation verified, demo video recorded, 20 warm champions briefed personally, support/autoscaling load-tested.
- **Launch Day (`T-0` Hour-by-Hour):** Sequence across channels, founder comment response SLA (`< 15 mins` on every question), live objection tracking into `brand/brand-ssot.md`.
- **Compounding Tail (`T+1` to `T+7`):** "What We Learned / Metrics Breakdown" transparent recap post, retargeting activated trial signups via `email-lifecycle`, and turning top comparison questions into permanent pages via [lordekim/SEO](https://github.com/lordekim/SEO).

Run `python scripts/copy_voice_linter.py` on all drafted launch posts, Show HN comments, and emails before finalizing.
