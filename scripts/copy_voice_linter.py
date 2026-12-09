#!/usr/bin/env python3
"""
copy_voice_linter.py — 25-Point Anti-AI Slop Marketing Copy & Brand Voice Linter.

Scans Markdown, MDX, HTML, JSX, TSX, or plain-text files for:
  1. Generic AI marketing slop & puffery ("unlock the power of", "seamlessly", "supercharge")
  2. Custom Brand Voice "Never Say" violations loaded from brand/brand-ssot.md
  3. High-friction / vague CTAs ("Submit", "Click here", "Learn more")
  4. Unbacked weasel claims ("industry-leading", "world-class", "blazingly fast" without metrics)

100% Python stdlib. Zero external dependencies.

Usage:
  python scripts/copy_voice_linter.py app/page.tsx
  python scripts/copy_voice_linter.py content/ --ssot brand/brand-ssot.md --strict
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

SUPPORTED_EXTENSIONS = {".md", ".mdx", ".html", ".htm", ".tsx", ".jsx", ".txt", ".astro", ".vue"}

AI_SLOP_PATTERNS: List[Tuple[str, str, str]] = [
    (r"\bunlock(?:ing)? the (?:full )?(?:power|potential) of\b", "AI-SLOP", "State the concrete capability unlocked instead."),
    (r"\bin today'?s fast-paced\b", "AI-SLOP", "Delete throat-clearing preamble; open directly with the buyer's problem."),
    (r"\bseamless(?:ly)?\b", "AI-SLOP", "Specify the exact mechanism (e.g., '1-click OAuth sync in 30 seconds')."),
    (r"\bsupercharg(?:e|ing|ed)\b", "AI-SLOP", "Replace hype verb with measured delta (e.g., 'cuts build time by 62%')."),
    (r"\brevolutioniz(?:e|ing|ed)\b", "AI-SLOP", "Show before-vs-after workflow steps instead of claiming a revolution."),
    (r"\bgame[- ]chang(?:er|ing)\b", "AI-SLOP", "Name the exact bottleneck removed."),
    (r"\bnext[- ]generation\b", "AI-SLOP", "Describe the architectural difference (e.g., 'Rust io_uring engine')."),
    (r"\bcutting[- ]edge\b", "AI-SLOP", "Cite the technical spec or benchmark instead."),
    (r"\ball[- ]in[- ]one (?:platform|solution)\b", "AI-SLOP", "Name the 2–3 tools it actually replaces."),
    (r"\belevat(?:e|ing) your\b", "AI-SLOP", "Use a concrete outcome verb (ship, audit, cut, automate)."),
    (r"\bempower(?:ing|s)? (?:your )?(?:teams?|businesses|users)\b", "AI-SLOP", "Say what the user can now do directly: 'Your engineers can deploy...'"),
    (r"\bdelve(?:s|d)? into\b", "AI-SLOP", "Replace LLM giveaway verb with 'examine', 'inspect', or 'break down'."),
    (r"\btestament to\b", "AI-SLOP", "Delete editorializing; let the metric stand on its own."),
    (r"\btapestry\b", "AI-SLOP", "Remove figurative LLM filler."),
    (r"\bsynerg(?:y|ies|istic)\b", "AI-SLOP", "Explain how the two parts actually interact."),
    (r"\bparadigm shift\b", "AI-SLOP", "Contrast the old rule vs. the new rule explicitly."),
    (r"\brobust and scalable\b", "AI-SLOP", "Cite real throughput, SLA uptime, or load capacity from brand-ssot.md."),
    (r"\bfrictionless(?:ly)?\b", "AI-SLOP", "State how many steps/clicks/minutes setup actually takes."),
    (r"\bholistic(?:ally)?\b", "AI-SLOP", "List the specific layers covered."),
    (r"\bleverag(?:e|ing)\b", "PUFFERY", "Prefer plain English: 'use'."),
    (r"\butiliz(?:e|ing)\b", "PUFFERY", "Prefer plain English: 'use'."),
    (r"\bworld[- ]class\b", "WEASEL", "Unverifiable superlative; replace with named proof receipt or ranking."),
    (r"\bindustry[- ]leading\b", "WEASEL", "Unverifiable claim unless paired with an audited third-party benchmark."),
    (r"\bblazing(?:ly)? fast\b", "WEASEL", "Replace with exact latency or throughput numbers (e.g., '4.2ms p99')."),
    (r"\beffortless(?:ly)?\b", "WEASEL", "Buyers distrust 'effortless'; quantify time saved instead."),
]

WEAK_CTA_RE = re.compile(
    r"(?:<button[^>]*>|<a[^>]*class=[^>]*btn[^>]*>|\[)\s*(submit|click here|learn more)\s*(?:</button>|</a>|\])",
    re.IGNORECASE,
)


def parse_ssot_banned_terms(ssot_path: Path) -> List[str]:
    if not ssot_path.exists():
        return []
    text = ssot_path.read_text(encoding="utf-8", errors="replace")
    in_banned = False
    banned: List[str] = []
    for raw_line in text.splitlines():
        line = raw_line.strip()
        if re.match(r"^#{2,4}\s+.*(?:Never Say|Banned Terms)", line, re.IGNORECASE):
            in_banned = True
            continue
        if in_banned and line.startswith("#"):
            break
        if in_banned and line.startswith(("-", "*")):
            term = line.lstrip("-* ").strip().strip("`\"'")
            if term and not term.startswith("{{") and len(term) >= 2:
                banned.append(term)
    return banned


def discover_default_ssot() -> Optional[Path]:
    for candidate in (Path("brand/brand-ssot.md"), Path("seo/kb/brand-ssot.md")):
        if candidate.exists():
            return candidate
    return None


def collect_files(target: Path) -> List[Path]:
    if target.is_file():
        return [target]
    files: List[Path] = []
    for path in sorted(target.rglob("*")):
        if any(part in {"node_modules", ".git", ".next", "dist", "build"} for part in path.parts):
            continue
        if path.is_file() and path.suffix.lower() in SUPPORTED_EXTENSIONS:
            files.append(path)
    return files


def lint_file(file_path: Path, custom_banned: List[str]) -> List[Dict[str, Any]]:
    findings: List[Dict[str, Any]] = []
    lines = file_path.read_text(encoding="utf-8", errors="replace").splitlines()

    custom_patterns = [
        (re.compile(rf"\b{re.escape(term)}\b", re.IGNORECASE), term)
        for term in custom_banned
    ]

    for idx, line in enumerate(lines, start=1):
        # Skip HTML/Markdown comments naming banned examples inside brand-ssot itself
        if line.strip().startswith(("<!--", "//")):
            continue

        for regex_str, category, fix in AI_SLOP_PATTERNS:
            for match in re.finditer(regex_str, line, re.IGNORECASE):
                findings.append(
                    {
                        "file": str(file_path),
                        "line": idx,
                        "category": category,
                        "match": match.group(0),
                        "fix": fix,
                    }
                )

        for cregex, term in custom_patterns:
            for match in cregex.finditer(line):
                # Avoid duplicate report if already caught by built-in AI-SLOP list
                if any(
                    f["line"] == idx and f["match"].lower() == match.group(0).lower()
                    for f in findings
                ):
                    continue
                findings.append(
                    {
                        "file": str(file_path),
                        "line": idx,
                        "category": "BRAND-LEXICON",
                        "match": match.group(0),
                        "fix": f"Violates brand 'Never Say' lexicon ({term!r}) in brand-ssot.md.",
                    }
                )

        for match in WEAK_CTA_RE.finditer(line):
            findings.append(
                {
                    "file": str(file_path),
                    "line": idx,
                    "category": "WEAK-CTA",
                    "match": match.group(1),
                    "fix": "Use a value-specific verb CTA (e.g., 'Start Free Sandbox', 'Run Live Audit').",
                }
            )

    return findings


def main() -> int:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")

    parser = argparse.ArgumentParser(
        description="Lint marketing copy for AI slop, weasel claims, weak CTAs, and brand-ssot lexicon violations."
    )
    parser.add_argument("target", help="File or directory to scan")
    parser.add_argument("--ssot", help="Optional path to brand/brand-ssot.md")
    parser.add_argument("--json", action="store_true", help="Emit JSON output")
    parser.add_argument("--strict", action="store_true", help="Exit with code 1 if any violations are found")
    args = parser.parse_args()

    target_path = Path(args.target)
    if not target_path.exists():
        print(f"Error: target not found: {target_path}", file=sys.stderr)
        return 2

    ssot_path = Path(args.ssot) if args.ssot else discover_default_ssot()
    custom_banned = parse_ssot_banned_terms(ssot_path) if ssot_path else []

    files = collect_files(target_path)
    all_findings: List[Dict[str, Any]] = []
    for fpath in files:
        all_findings.extend(lint_file(fpath, custom_banned))

    # Score: deduct 6 points per AI-SLOP/BRAND-LEXICON, 4 per WEAK-CTA/WEASEL, 2 per PUFFERY
    weights = {"AI-SLOP": 6, "BRAND-LEXICON": 6, "WEAK-CTA": 5, "WEASEL": 4, "PUFFERY": 2}
    penalty = sum(weights.get(f["category"], 4) for f in all_findings)
    score = max(0, 100 - penalty)

    report = {
        "target": str(target_path),
        "ssotLoaded": str(ssot_path) if ssot_path else None,
        "customBannedTermsLoaded": len(custom_banned),
        "filesScanned": len(files),
        "totalFindings": len(all_findings),
        "copyClarityScore": score,
        "findings": all_findings,
    }

    if args.json:
        print(json.dumps(report, indent=2))
    else:
        print(f"=== Copy & Brand Voice Audit (Score: {score}/100) ===")
        print(
            f"Scanned {len(files)} file(s) | SSOT: {report['ssotLoaded'] or 'none'} "
            f"({len(custom_banned)} custom banned terms)"
        )
        if not all_findings:
            print("  [PASS] Zero AI slop, weak CTAs, or brand-voice violations detected.")
        else:
            for item in all_findings:
                print(
                    f"  [{item['category']}] {item['file']}:{item['line']} -> {item['match']!r}\n"
                    f"      Fix: {item['fix']}"
                )

    if args.strict and all_findings:
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
