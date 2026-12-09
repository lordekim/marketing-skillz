---
name: paid-and-social
description: >-
  Architects paid acquisition creative testing matrices (Meta, Google Search,
  LinkedIn, X, YouTube/TikTok) with CAC/LTV unit-economics guardrails AND
  founder-led organic social distribution & content repurposing systems. Pulls
  proof receipts and voice rules from brand/brand-ssot.md and integrates with
  analytics/design MCPs when connected. Use when asked to plan paid ads, write
  ad copy/hooks, test ad creatives, calculate ROAS/CAC budgets, grow organic
  X/LinkedIn/Reddit presence, or repurpose content across channels.
user-invocable: true
argument-hint: "[paid | social | both] [channel-or-campaign]"
metadata:
  version: "1.0.0"
  category: marketing
---

# Paid Acquisition Creative Systems & Organic Social Distribution

Modern ad platforms (Meta Advantage+, Google PMax, TikTok) commoditized audience micro-targeting—**today, creative angle IS the targeting**. Meanwhile, organic social algorithms ruthlessly bury corporate brand-page link drops while rewarding founder-led proof, teardowns, and native artifacts.

---

## Part 1: Paid Acquisition & Creative Testing Engine

### Step 1: Unit-Economics Sanity Gate (Before Spending $1)
Calculate hard guardrails from `brand/brand-ssot.md` pricing before launching paid traffic:
- **Target Max CAC:**
  - *Self-Serve SaaS:* `CAC <= (3 to 6 months of Gross-Margin-Adjusted MRR)`
  - *E-Commerce / DTC:* First-order `Contribution Margin >= $0` (or `60-day LTV : CAC >= 3:1`)
- **Landing Page Pre-Check:** Never send paid clicks to a generic homepage with 9 navigation links. Route to a message-matched landing page audited via `cro-roast` (`Score >= 85/100`).

### Step 2: Match Channel Physics to Buyer Intent

| Channel | Intent Mode | Winning Offer & Landing Destination | Fatal Budget Burner |
| :--- | :--- | :--- | :--- |
| **Google / Bing Search** | High-Intent Demand Capture | Exact-match bottom-of-funnel (`[category] software`, `[competitor] alternative`) $\to$ dedicated comparison or sandbox page | Broad-match informational keywords without aggressive negative-keyword lists |
| **Meta (IG / FB) & TikTok** | Demand Generation (Thumb-Stop) | Visual before/after mechanism, 30s founder screen/face teardown, interactive calculator, or low-friction DTC offer | Enterprise whitepaper gated behind an 8-field form |
| **LinkedIn Ads** | Account / Role Precision (High CPM) | Ungated Carousel/Document ads (Thought Leader Ads from founder profile!) + retargeting engaged accounts | Cold Traffic "Book a Demo" single-image banner from a 12-follower company logo |
| **X / Reddit Ads** | Technical & Cultural Skepticism | Plain-text technical benchmark diff, open-source repo, or blunt status-quo teardown | Glossy corporate stock-photo creatives (instant scroll/downvote) |

### Step 3: The `3 Angles x 3 Hooks` Creative Testing Matrix
Never test 9 tiny adjective tweaks of the same ad. Build a structured **9-Variant Creative Matrix** crossing **3 Distinct Strategic Angles** against **3 Visual/Opening Formats**:

- **3 Core Angles (from `brand/messaging-matrix.md`):**
  1. *The Hidden Tax Angle:* Quantify the painful hours/dollars lost to the status quo.
  2. *The Mechanism / Speed Demo Angle:* Show the product doing the "impossible" step in 12 seconds.
  3. *The Receipt / Competitor Switch Angle:* Named customer outcome or honest TCO comparison vs. Incumbent X.
- **3 Hook / Visual Formats:**
  1. *Static High-Contrast Comparison Card:* "Old Way (7 steps) vs. [Brand] (1 step)"—designed using `brand/design-tokens.json` (and optionally rendered via `image-generator` or Canva/Figma MCP).
  2. *30–45s Lo-Fi Founder Screen + Face Loom:* First 3 seconds show the broken error/pain on screen.
  3. *Proof Callout / UI Artifact:* Annotated real product screenshot with verified benchmark badge.

### Step 4: Attribution & Live Analytics MCP Hook
- Enforce clean deterministic `utm_source`, `utm_medium`, `utm_campaign`, and `utm_content=<angle>_<format>_v1` naming conventions PLUS a single self-reported `"How did you first hear about us?"` post-signup field (catches dark social & podcast/AI-search word-of-mouth that click attribution misses).
- If **Adspirer Marketing Analytics**, **GA4**, or **Semrush** MCP tools are connected, query live CPA/ROAS/CTR winners before generating the next creative iteration batch (kill losers after `2x–3x Target CPA` spend with zero conversions; scale winning angles horizontally into new formats).

---

## Part 2: Founder-Led Organic Social & Distribution Engine

### The "1 Pillar -> 6 Native Artifacts" Repurposing System
Never paste "New blog post is live! Link in bio" across platforms. Extract **one high-information-gain insight or shipped feature** and re-encode it natively:

1. **X (Twitter) Build-in-Public / Technical Thread:**
   - *Hook:* Hard number, counter-intuitive benchmark, or real production diff—zero external link in Post #1 (place URL in final reply to protect feed reach).
2. **LinkedIn Founder Post (Practitioner Story):**
   - Open with a concrete 2-line tension moment (`"A prospect turned down our $18k plan on Tuesday. Their reason fixed our entire onboarding."`), walk through the 3 operational takeaways with whitespace, and attach a native 4-slide architecture/framework PDF or crisp UI video.
3. **Short-Form Video (`30–60s` Reels / Shorts / X Video):**
   - `0:00–0:03` Visual pattern interrupt + spoken claim $\to$ `0:03–0:45` Live screen proof $\to$ `0:45–0:55` Single takeaway.
4. **Reddit / Hacker News / Niche Slack & Discord Communities:**
   - **95% Value, 5% Pitch Rule:** Post the complete standalone benchmark, open-source script, or diagnostic checklist inside the post body so readers get 100% of the value without clicking away—mentioning your product transparently in one closing line.

---

## Quality Gate
Run `python scripts/copy_voice_linter.py <ad-or-social-drafts> --ssot brand/brand-ssot.md --strict` across every ad variation and social post to strip out AI clichés before launch.
