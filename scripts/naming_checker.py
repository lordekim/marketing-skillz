#!/usr/bin/env python3
"""
naming_checker.py — Brand Name Linguistic Scorer, Phonetic Wildcard Generator,
Trademark / Common-Law Research Helper & Live Namespace Collision Checker.

Evaluates candidate brand names on:
  - Phonetic clarity ("Radio Test" 0-100), syllable cadence, spelling friction
  - Phonetic & visual wildcard equivalents (*coff*, *koff*) for trademark searches
  - Official Trademark & Common-Law research query packs (USPTO, EUIPO, TURKPATENT,
    WIPO, UK IPO, TMview, OpenCorporates, MERSIS, App Stores, Wayback Machine)
  - Live DNS/registry availability across TLDs (.com, .ai, .io, .dev, .co, .app, ccTLDs),
    GitHub, npm, and PyPI.

100% Python stdlib. Zero external dependencies.

Usage:
  python scripts/naming_checker.py Veloce Kestrel Stratix
  python scripts/naming_checker.py Coffee Kestrel --category "coffee roasters" --trademark-links
  python scripts/naming_checker.py Veloce Kestrel --offline --json
"""

from __future__ import annotations

import argparse
import json
import re
import socket
import sys
import urllib.error
import urllib.parse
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

PHONETIC_REGEX_SWAPS = [
    (r"c(?=[aouklrt])", "k"),
    (r"^k", "c"),
    (r"ck", "k"),
    (r"ph", "f"),
    (r"(?<!f)f(?!f)", "ph"),
    (r"qu", "kw"),
    (r"x", "ks"),
    (r"z", "s"),
    (r"(?<!s)s(?!s)", "z"),
    (r"y", "i"),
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


def generate_phonetic_wildcards(name: str) -> List[str]:
    """
    Generates wildcard (*...*) and phonetic sound-alike patterns for USPTO, EUIPO,
    TURKPATENT, WIPO, UK IPO, and TMview likelihood-of-confusion searches.
    """
    clean = re.sub(r"[^a-z]", "", name.lower())
    if not clean:
        return []

    stems: List[str] = [clean]
    # Collapsed double letters (e.g. coffee -> cofe)
    collapsed = re.sub(r"([a-z])\1+", r"\1", clean)
    if collapsed != clean and len(collapsed) >= 3:
        stems.append(collapsed)

    # Root stem truncation (first 4-5 chars) to catch suffix variations
    if len(clean) >= 5:
        root_len = 4 if len(clean) <= 6 else 5
        stems.append(clean[:root_len])

    variants: List[str] = []
    for base in list(stems):
        variants.append(base)
        for pattern, repl in PHONETIC_REGEX_SWAPS:
            if re.search(pattern, base):
                swapped = re.sub(pattern, repl, base, count=1)
                if len(swapped) >= 3 and swapped != base:
                    variants.append(swapped)

    seen = set()
    wildcards: List[str] = []
    for v in variants:
        pattern = f"*{v}*"
        if pattern not in seen:
            seen.add(pattern)
            wildcards.append(pattern)
    return wildcards[:8]


def build_trademark_research_pack(name: str, slug: str, category: str = "") -> Dict[str, Any]:
    clean_name = name.strip()
    q_exact = f'"{clean_name}" {category}'.strip() if category else f'"{clean_name}"'
    enc_name = urllib.parse.quote_plus(clean_name)
    enc_exact = urllib.parse.quote_plus(q_exact)

    return {
        "officialDatabases": {
            "uspto_tmsearch": "https://tmsearch.uspto.gov/",
            "uspto_tsdr": "https://tsdr.uspto.gov/",
            "uspto_bulk_data": "https://data.uspto.gov/",
            "euipo_esearch": "https://euipo.europa.eu/eSearch/",
            "turkpatent_marka": "https://www.turkpatent.gov.tr/marka-arastirma",
            "wipo_global_brand_db": "https://branddb.wipo.int/",
            "uk_ipo_search": "https://trademarks.ipo.gov.uk/ipo-tmtext",
            "tmview_70plus_offices": "https://www.tmdn.org/tmview/",
        },
        "commonLawAndEntities": {
            "exactMatchQuery": q_exact,
            "googleWeb": f"https://www.google.com/search?q={enc_exact}",
            "googlePlay": f"https://play.google.com/store/search?q={enc_name}&c=apps",
            "appleAppStoreQuery": f'site:apps.apple.com "{clean_name}"',
            "amazonMarketplace": f"https://www.amazon.com/s?k={enc_name}",
            "etsyMarketplace": f"https://www.etsy.com/search?q={enc_name}",
            "openCorporates": f"https://opencorporates.com/companies?q={enc_name}",
            "turkiyeMersis": "https://mersis.ticaret.gov.tr/",
            "waybackDeadMarkCheck": f"https://web.archive.org/web/*/{slug}.com",
        },
    }


def score_linguistics(name: str) -> Dict[str, Any]:
    slug = slugify_brand(name)
    length = len(slug)
    syllables = estimate_syllables(slug)
    score = 100
    notes: List[str] = []

    if length < 4:
        score -= 10
        notes.append("Very short (<4 chars): exact .com and Nice-class trademark likely scarce")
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
        "phoneticWildcards": generate_phonetic_wildcards(name),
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
        headers={"User-Agent": "marketing-skillz-naming-checker/1.1"},
    )
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            return "taken" if resp.status < 400 else f"http-{resp.status}"
    except urllib.error.HTTPError as exc:
        if exc.code == 404:
            return "available"
        if exc.code == 405:
            try:
                req_get = urllib.request.Request(
                    url, headers={"User-Agent": "marketing-skillz-naming-checker/1.1"}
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


def evaluate_candidate(name: str, tlds: List[str], offline: bool, category: str = "") -> Dict[str, Any]:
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
        "trademarkResearch": build_trademark_research_pack(name, slug, category),
    }


def main() -> int:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")

    parser = argparse.ArgumentParser(
        description="Score candidate brand names, generate phonetic trademark wildcards, and check digital namespaces."
    )
    parser.add_argument("names", nargs="+", help="Candidate brand names to evaluate")
    parser.add_argument(
        "--tlds",
        default=",".join(DEFAULT_TLDS),
        help="Comma-separated TLDs to test (default: com,ai,io,dev,co,app; add ccTLDs e.g. com.tr,co.uk,eu)",
    )
    parser.add_argument(
        "--category",
        default="",
        help="Optional product/industry category for common-law exact-match search queries",
    )
    parser.add_argument(
        "--trademark-links",
        action="store_true",
        help="Print full Official Trademark Database & Common-Law research URLs for each candidate",
    )
    parser.add_argument("--offline", action="store_true", help="Run linguistic & wildcard generation only (skip DNS/HTTP)")
    parser.add_argument("--json", action="store_true", help="Emit JSON output")
    args = parser.parse_args()

    tlds = [t.strip().lstrip(".") for t in args.tlds.split(",") if t.strip()]
    reports = [evaluate_candidate(name, tlds, args.offline, args.category) for name in args.names]
    reports.sort(key=lambda r: r["radioTestScore"], reverse=True)

    if args.json:
        print(json.dumps({"candidates": reports}, indent=2))
        return 0

    print("=== Brand Naming & Availability Scorecard ===")
    for item in reports:
        print(
            f"\n* {item['name']} (slug: {item['slug']}) — Radio Test: {item['radioTestScore']}/100 "
            f"[{item['length']} chars, ~{item['syllables']} syllables]"
        )
        for note in item["notes"]:
            print(f"    - {note}")
        if item["phoneticWildcards"]:
            print(f"    Phonetic / Wildcard Queries: {', '.join(item['phoneticWildcards'])}")
        if item["domains"]:
            dom_summary = ", ".join(f"{d}: {st}" for d, st in item["domains"].items())
            print(f"    Domains:    {dom_summary}")
        if item["registries"]:
            reg_summary = ", ".join(f"{k}: {v}" for k, v in item["registries"].items())
            print(f"    Registries: {reg_summary}")
        if args.trademark_links:
            tm = item["trademarkResearch"]
            cl = tm["commonLawAndEntities"]
            print(f"    Common-Law Exact Query: {cl['exactMatchQuery']}")
            print(
                "    Official Registries: USPTO (tmsearch.uspto.gov) | EUIPO (euipo.europa.eu/eSearch/) | "
                "TURKPATENT (turkpatent.gov.tr/marka-arastirma) | WIPO (branddb.wipo.int) | "
                "UK IPO (trademarks.ipo.gov.uk/ipo-tmtext) | TMview 70+ Offices (tmdn.org/tmview/)"
            )
            print(f"    OpenCorporates: {cl['openCorporates']} | MERSIS: {cl['turkiyeMersis']}")
            print(f"    Wayback Dead-Mark Check: {cl['waybackDeadMarkCheck']}")

    print(
        "\nClearance Reminder: Check Nice Classes (1-45) + phonetic wildcards across target registries "
        "(Live/Pending = active barrier back to filing date; Dead/Abandoned = still verify Wayback/Google for common-law trading)."
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
