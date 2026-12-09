#!/usr/bin/env python3
"""
naming_checker.py — Brand Name Linguistic Scorer & Live Namespace Collision Checker.

Evaluates candidate brand names on phonetic clarity ("Radio Test"), length,
syllable cadence, spelling ambiguity, and checks DNS/registry availability across
key TLDs (.com, .ai, .io, .dev, .co, .app), GitHub, npm, and PyPI.

100% Python stdlib. Zero external dependencies.

Usage:
  python scripts/naming_checker.py Veloce Kestrel Stratix
  python scripts/naming_checker.py Veloce Kestrel --offline --json
"""

from __future__ import annotations

import argparse
import json
import re
import socket
import sys
import urllib.error
import urllib.request
from typing import Any, Dict, List

DEFAULT_TLDS = ["com", "ai", "io", "dev", "co", "app"]
VOWEL_GROUPS_RE = re.compile(r"[aeiouy]+", re.IGNORECASE)
AMBIGUOUS_PATTERNS = [
    (r"ph", "Contains 'ph' (often misheard as 'f' on podcasts/calls)"),
    (r"([a-z])\1\1", "Triple repeated letter"),
    (r"[0-9]", "Digits create spoken ambiguity ('4' vs 'for')"),
    (r"-", "Hyphens degrade word-of-mouth and direct type-in traffic"),
    (r"(?:xz|zx|kq|qk|vw|wv)", "Awkward consonant cluster"),
    (r"(?:ly|ify|io|ai)$", "Common startup suffix — harder trademark differentiation"),
]


def slugify_brand(name: str) -> str:
    return re.sub(r"[^a-z0-9-]", "", name.strip().lower())


def estimate_syllables(word: str) -> int:
    clean = re.sub(r"[^a-z]", "", word.lower())
    if not clean:
        return 0
    groups = VOWEL_GROUPS_RE.findall(clean)
    count = len(groups)
    if clean.endswith("e") and not clean.endswith("le") and count > 1:
        count -= 1
    return max(1, count)


def score_linguistics(name: str) -> Dict[str, Any]:
    slug = slugify_brand(name)
    length = len(slug)
    syllables = estimate_syllables(slug)
    score = 100
    notes: List[str] = []

    if length < 4:
        score -= 10
        notes.append("Very short (<4 chars): exact .com and trademark likely scarce")
    elif 4 <= length <= 8:
        notes.append("Ideal character length (4–8 chars)")
    elif 9 <= length <= 11:
        score -= 8
        notes.append("Moderate length (9–11 chars)")
    else:
        score -= 22
        notes.append("Long (>11 chars): higher typo and mobile wrapping risk")

    if syllables <= 2:
        notes.append(f"Punchy {syllables}-syllable cadence")
    elif syllables == 3:
        score -= 5
    else:
        score -= 16
        notes.append(f"Heavy syllable load ({syllables} syllables)")

    for pattern, warning in AMBIGUOUS_PATTERNS:
        if re.search(pattern, name.strip(), re.IGNORECASE):
            score -= 12
            notes.append(warning)

    return {
        "name": name,
        "slug": slug,
        "length": length,
        "syllables": syllables,
        "radioTestScore": max(0, min(100, score)),
        "notes": notes,
    }


def check_domain_dns(domain: str, timeout: float = 2.0) -> str:
    """
    Uses DNS lookup as a fast zero-dependency signal.
    - 'resolves (taken)' means active DNS records exist.
    - 'no-dns (check-whois)' means no A/AAAA record resolved (candidate for WHOIS registration check).
    """
    old_timeout = socket.getdefaulttimeout()
    socket.setdefaulttimeout(timeout)
    try:
        socket.getaddrinfo(domain, None)
        return "resolves (taken)"
    except socket.gaierror:
        return "no-dns (check-whois)"
    except Exception:
        return "timeout"
    finally:
        socket.setdefaulttimeout(old_timeout)


def check_http_status(url: str, timeout: float = 3.0) -> str:
    req = urllib.request.Request(
        url,
        method="HEAD",
        headers={"User-Agent": "marketing-skillz-naming-checker/1.0"},
    )
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            return "taken" if resp.status < 400 else f"http-{resp.status}"
    except urllib.error.HTTPError as exc:
        if exc.code == 404:
            return "available"
        if exc.code == 405:
            # Retry with GET if HEAD not allowed
            try:
                req_get = urllib.request.Request(
                    url, headers={"User-Agent": "marketing-skillz-naming-checker/1.0"}
                )
                with urllib.request.urlopen(req_get, timeout=timeout) as resp2:
                    return "taken" if resp2.status < 400 else f"http-{resp2.status}"
            except urllib.error.HTTPError as exc2:
                return "available" if exc2.code == 404 else f"http-{exc2.code}"
            except Exception:
                return "unknown"
        return f"http-{exc.code}"
    except Exception:
        return "unknown"


def evaluate_candidate(name: str, tlds: List[str], offline: bool) -> Dict[str, Any]:
    ling = score_linguistics(name)
    slug = ling["slug"]
    domains: Dict[str, str] = {}
    registries: Dict[str, str] = {}

    if not offline and slug:
        for tld in tlds:
            domains[f"{slug}.{tld}"] = check_domain_dns(f"{slug}.{tld}")
        registries["github"] = check_http_status(f"https://github.com/{slug}")
        registries["npm"] = check_http_status(f"https://registry.npmjs.org/{slug}")
        registries["pypi"] = check_http_status(f"https://pypi.org/pypi/{slug}/json")

    return {
        **ling,
        "domains": domains,
        "registries": registries,
    }


def main() -> int:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")

    parser = argparse.ArgumentParser(
        description="Score candidate brand names on linguistic clarity and check domain/handle namespaces."
    )
    parser.add_argument("names", nargs="+", help="Candidate brand names to evaluate")
    parser.add_argument(
        "--tlds",
        default=",".join(DEFAULT_TLDS),
        help="Comma-separated TLDs to test (default: com,ai,io,dev,co,app)",
    )
    parser.add_argument("--offline", action="store_true", help="Run linguistic scoring only (skip DNS/HTTP checks)")
    parser.add_argument("--json", action="store_true", help="Emit JSON output")
    args = parser.parse_args()

    tlds = [t.strip().lstrip(".") for t in args.tlds.split(",") if t.strip()]
    reports = [evaluate_candidate(name, tlds, args.offline) for name in args.names]
    reports.sort(key=lambda r: r["radioTestScore"], reverse=True)

    if args.json:
        print(json.dumps({"candidates": reports}, indent=2))
        return 0

    print("=== Brand Naming Scorecard ===")
    for item in reports:
        print(
            f"\n* {item['name']} (slug: {item['slug']}) — Radio Test: {item['radioTestScore']}/100 "
            f"[{item['length']} chars, ~{item['syllables']} syllables]"
        )
        for note in item["notes"]:
            print(f"    - {note}")
        if item["domains"]:
            dom_summary = ", ".join(f"{d}: {st}" for d, st in item["domains"].items())
            print(f"    Domains:    {dom_summary}")
        if item["registries"]:
            reg_summary = ", ".join(f"{k}: {v}" for k, v in item["registries"].items())
            print(f"    Registries: {reg_summary}")
    if not args.offline:
        print("\nNote: 'no-dns (check-whois)' indicates no active DNS record; confirm registration availability via WHOIS/registrar and USPTO/EUIPO trademark search.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
