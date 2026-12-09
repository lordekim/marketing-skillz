#!/usr/bin/env python3
"""
cro_auditor.py — Revenue-First Landing Page & Conversion Rate Optimization (CRO) Auditor.

Audits a local HTML/JSX/TSX/Astro file or live HTTPS URL across the 4-tier triage matrix:
  FATAL -> REVENUE -> COMPOUNDING -> FLUFF

Checks:
  - Above-the-fold H1 presence, word-count clarity, and specificity
  - Primary CTA presence, action-oriented copy, and competing navigation clutter
  - Form field friction (>4 inputs in signup/lead forms kills conversion)
  - Quantified social proof, benchmarks, and risk-reversal signals (free trial, guarantee, SOC2)
  - Mobile viewport meta tag readiness (for full HTML documents)

100% Python stdlib. Zero external dependencies.

Usage:
  python scripts/cro_auditor.py https://example.com
  python scripts/cro_auditor.py app/page.tsx --json
"""

from __future__ import annotations

import argparse
import json
import re
import sys
import urllib.request
from pathlib import Path
from typing import Any, Dict, List, Tuple

TAG_STRIP_RE = re.compile(r"<[^>]+>")
H1_RE = re.compile(r"<h1\b[^>]*>(.*?)</h1>", re.IGNORECASE | re.DOTALL)
FORM_RE = re.compile(r"<form\b[^>]*>(.*?)</form>", re.IGNORECASE | re.DOTALL)
INPUT_RE = re.compile(
    r"<(?:input\b(?![^>]*type=['\"](?:hidden|submit|button|reset)['\"])|select\b|textarea\b)",
    re.IGNORECASE,
)
CTA_CANDIDATE_RE = re.compile(
    r"<(?:button|a)\b[^>]*>(.*?)</(?:button|a)>", re.IGNORECASE | re.DOTALL
)
NAV_RE = re.compile(r"<nav\b[^>]*>(.*?)</nav>", re.IGNORECASE | re.DOTALL)
LINK_RE = re.compile(r"<a\b[^>]*>", re.IGNORECASE)
VIEWPORT_RE = re.compile(r"<meta\b[^>]*name=['\"]viewport['\"]", re.IGNORECASE)

QUANTIFIED_PROOF_RE = re.compile(
    r"(?:\b\d+(?:\.\d+)?%|\$\d+|\b\d+(?:,\d{3})+|\b\d+(?:\.\d+)?x\b|\b\d+\s*(?:ms|mins?|minutes?|hours?|days?)\b)",
    re.IGNORECASE,
)
RISK_REVERSAL_RE = re.compile(
    r"(?:no credit card|cancel anytime|free trial|start free|money[- ]back|guarantee|soc\s*2|gdpr|hipaa)",
    re.IGNORECASE,
)
ACTION_CTA_VERBS_RE = re.compile(
    r"\b(?:start|get|try|book|launch|deploy|create|run|download|claim|join|schedule|build)\b",
    re.IGNORECASE,
)
FRICTION_CTA_RE = re.compile(r"^\s*(?:submit|send|click here|learn more)\s*$", re.IGNORECASE)


def clean_inner_text(fragment: str) -> str:
    # Strip JSX expressions braces Noise only lightly while preserving readable words
    no_tags = TAG_STRIP_RE.sub(" ", fragment)
    return re.sub(r"\s+", " ", no_tags).strip()


def load_source(target: str) -> Tuple[str, bool]:
    if target.startswith(("http://", "https://")):
        req = urllib.request.Request(
            target,
            headers={"User-Agent": "marketing-skillz-cro-auditor/1.0"},
        )
        with urllib.request.urlopen(req, timeout=10) as resp:
            raw = resp.read().decode("utf-8", errors="replace")
        return raw, True

    path = Path(target)
    if not path.exists():
        raise FileNotFoundError(f"Target file not found: {target}")
    raw = path.read_text(encoding="utf-8", errors="replace")
    is_full_html = "<html" in raw.lower() or "<!doctype html" in raw.lower()
    return raw, is_full_html


def audit_markup(content: str, is_full_html: bool) -> Dict[str, Any]:
    issues: List[Dict[str, str]] = []

    # 1. Viewport check (full HTML only)
    if is_full_html and not VIEWPORT_RE.search(content):
        issues.append(
            {
                "tier": "FATAL",
                "check": "Mobile Viewport Missing",
                "detail": "Missing <meta name='viewport' content='width=device-width, initial-scale=1'> breaks mobile conversion.",
                "fix": "Add responsive viewport meta tag inside <head>.",
            }
        )

    # 2. H1 Hero Value Proposition
    h1_matches = [clean_inner_text(m) for m in H1_RE.findall(content)]
    h1_matches = [h for h in h1_matches if h]
    if not h1_matches:
        issues.append(
            {
                "tier": "FATAL",
                "check": "Missing Hero H1",
                "detail": "Zero <h1> value proposition found. Visitors fail the 5-second clarity test.",
                "fix": "Add one explicit <h1> naming the target outcome/mechanism in 6–12 concrete words.",
            }
        )
    else:
        if len(h1_matches) > 1:
            issues.append(
                {
                    "tier": "COMPOUNDING",
                    "check": "Multiple Competing H1s",
                    "detail": f"Found {len(h1_matches)} <h1> elements diluting visual hierarchy.",
                    "fix": "Keep one primary hero <h1> and demote secondary section titles to <h2>.",
                }
            )
        primary_h1 = h1_matches[0]
        words = primary_h1.split()
        if len(words) < 3:
            issues.append(
                {
                    "tier": "REVENUE",
                    "check": "Vague Micro-Headline",
                    "detail": f"Hero H1 ({primary_h1!r}) has only {len(words)} word(s) — likely fails 5-second specificity.",
                    "fix": "Expand H1 to state WHO it is for or WHAT concrete outcome/mechanism it delivers.",
                }
            )
        elif len(words) > 16:
            issues.append(
                {
                    "tier": "REVENUE",
                    "check": "Bloated Hero H1",
                    "detail": f"Hero H1 is {len(words)} words long; mobile scanners bounce past dense walls of headline text.",
                    "fix": "Tighten H1 to <= 12 words and move supporting mechanism details into the subheadline.",
                }
            )

    # 3. CTA Presence & Strength
    ctas = [clean_inner_text(m) for m in CTA_CANDIDATE_RE.findall(content)]
    ctas = [c for c in ctas if 1 <= len(c) <= 60]
    strong_ctas = [c for c in ctas if ACTION_CTA_VERBS_RE.search(c)]
    weak_ctas = [c for c in ctas if FRICTION_CTA_RE.match(c)]

    if not ctas:
        issues.append(
            {
                "tier": "FATAL",
                "check": "Zero Interactive CTA Detected",
                "detail": "No <button> or actionable CTA link found on the page.",
                "fix": "Add an unmistakable primary CTA above the fold paired with friction-reducer microcopy.",
            }
        )
    elif not strong_ctas:
        issues.append(
            {
                "tier": "REVENUE",
                "check": "No Value-Driven Action Verb in CTAs",
                "detail": f"Found interactive elements ({ctas[:3]}), but none open with a clear outcome verb (Start, Get, Try, Book, Run).",
                "fix": "Rewrite primary CTA to 'Verb + Immediate Value' (e.g., 'Start Free Sandbox').",
            }
        )

    if weak_ctas:
        issues.append(
            {
                "tier": "REVENUE",
                "check": "High-Friction Generic CTA Copy",
                "detail": f"Generic CTA label(s) detected: {weak_ctas[:3]}. 'Submit' and 'Learn More' depress click-through.",
                "fix": "Replace generic labels with outcome-specific micro-commitments.",
            }
        )

    # 4. Form Friction Audit
    forms = FORM_RE.findall(content)
    form_input_counts: List[int] = []
    for form_html in forms:
        cnt = len(INPUT_RE.findall(form_html))
        form_input_counts.append(cnt)
        if cnt > 4:
            issues.append(
                {
                    "tier": "REVENUE",
                    "check": "High Form Field Friction",
                    "detail": f"Form contains {cnt} visible fields. Each field past 3–4 typically drops conversion by 10–25%.",
                    "fix": "Cut initial capture to work email (or OAuth + 2 fields) and enrich/progressive-profile post-signup.",
                }
            )

    # 5. Header / Nav Attention Leaks
    nav_blocks = NAV_RE.findall(content)
    if nav_blocks:
        top_nav_links = len(LINK_RE.findall(nav_blocks[0]))
        if top_nav_links > 7:
            issues.append(
                {
                    "tier": "COMPOUNDING",
                    "check": "Navigation Attention Dilution",
                    "detail": f"Primary <nav> contains {top_nav_links} links (>7), leaking high-intent landing page visitors.",
                    "fix": "Consolidate header navigation to <= 5 high-intent items + 1 primary CTA (or strip nav on paid-ad landing pages).",
                }
            )

    # 6. Quantified Proof & Risk Reversal
    visible_text = clean_inner_text(content)
    proof_hits = QUANTIFIED_PROOF_RE.findall(visible_text)
    risk_hits = RISK_REVERSAL_RE.findall(visible_text)

    if len(proof_hits) < 2:
        issues.append(
            {
                "tier": "REVENUE",
                "check": "Missing Quantified Proof Receipts",
                "detail": "Fewer than 2 concrete numeric metrics (%, $, latency, time saved, customer counts) found in copy.",
                "fix": "Inject verified benchmarks and named customer outcomes from brand/brand-ssot.md.",
            }
        )

    if not risk_hits:
        issues.append(
            {
                "tier": "COMPOUNDING",
                "check": "Missing Risk-Reversal Microcopy",
                "detail": "No explicit risk reducer ('No credit card', 'Cancel anytime', 'Free trial', 'SOC2', 'Guarantee') detected near CTAs.",
                "fix": "Add a 1-line friction killer directly below the primary CTA button.",
            }
        )

    tier_weights = {"FATAL": 30, "REVENUE": 14, "COMPOUNDING": 7, "FLUFF": 2}
    tier_order = {"FATAL": 0, "REVENUE": 1, "COMPOUNDING": 2, "FLUFF": 3}
    issues.sort(key=lambda x: tier_order.get(x["tier"], 9))
    score = max(0, 100 - sum(tier_weights.get(i["tier"], 5) for i in issues))

    return {
        "croScore": score,
        "heroH1": h1_matches[0] if h1_matches else None,
        "ctaCount": len(ctas),
        "strongCtas": strong_ctas[:5],
        "formsDetected": len(forms),
        "formFieldCounts": form_input_counts,
        "quantifiedProofSamples": proof_hits[:6],
        "riskReversalSignals": list(dict.fromkeys(h.lower() for h in risk_hits)),
        "issues": issues,
    }


def main() -> int:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")

    parser = argparse.ArgumentParser(
        description="Audit a landing page file or live URL for fatal and revenue-leaking CRO issues."
    )
    parser.add_argument("target", help="Local HTML/JSX/TSX file path or live https:// URL")
    parser.add_argument("--json", action="store_true", help="Emit JSON output")
    parser.add_argument("--strict", action="store_true", help="Exit with code 1 if FATAL or REVENUE issues exist")
    args = parser.parse_args()

    try:
        content, is_full_html = load_source(args.target)
    except Exception as exc:
        print(f"Error loading {args.target}: {exc}", file=sys.stderr)
        return 2

    report = audit_markup(content, is_full_html)
    report["target"] = args.target

    if args.json:
        print(json.dumps(report, indent=2))
    else:
        print(f"=== CRO Revenue Audit: {args.target} (Score: {report['croScore']}/100) ===")
        print(f"Hero H1: {report['heroH1'] or '[MISSING]'}")
        print(
            f"CTAs: {report['ctaCount']} total ({len(report['strongCtas'])} strong) | "
            f"Forms: {report['formsDetected']} (fields: {report['formFieldCounts']}) | "
            f"Proof metrics: {len(report['quantifiedProofSamples'])}"
        )
        if not report["issues"]:
            print("  [PASS] Zero conversion blockers or major revenue leaks detected.")
        else:
            print("\nPrioritized Triage:")
            for item in report["issues"]:
                print(
                    f"  [{item['tier']}] {item['check']}: {item['detail']}\n"
                    f"      Fix: {item['fix']}"
                )

    has_severe = any(i["tier"] in ("FATAL", "REVENUE") for i in report["issues"])
    if args.strict and has_severe:
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
