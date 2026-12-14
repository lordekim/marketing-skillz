#!/usr/bin/env python3
"""
concepts_organizer.py — Per-Idea Concept Directory Scaffolder, Linter & Auto-Organizer.

Enforces the strict 2-level concepts/ hierarchy so variations of one brand idea
never pile up flat at the root of concepts/ alongside other distinct ideas:

  concepts/
  ├── <idea-slug>/                            # One parent folder per distinct brand idea
  │   ├── variations/
  │   │   ├── <variation-a>/                  # Angle, mark, or palette variations of THIS idea
  │   │   └── <variation-b>/
  │   └── comparisons/                        # Comparison HTML, 2x PNG proof sheets & PDFs for THIS idea
  ├── <other-idea-slug>/                      # Separate parent folder for a different brand idea
  └── cross-idea-comparison.{html,png,pdf}    # ONLY cross-idea comparisons sit at concepts/ root

100% Python stdlib. Zero external dependencies.

Usage:
  python scripts/concepts_organizer.py concepts --strict
  python scripts/concepts_organizer.py concepts --fix
  python scripts/concepts_organizer.py --init coracore --variations arch,cobalt,prism
"""

from __future__ import annotations

import argparse
import json
import re
import shutil
import sys
from collections import defaultdict
from pathlib import Path
from typing import Any, Dict, List, Set, Tuple

CROSS_IDEA_PREFIXES = ("cross-idea", "ideas-comparison", "all-ideas", "shortlist-comparison")
TEXT_REWRITE_EXTENSIONS = {".md", ".mdx", ".html", ".htm", ".json", ".css"}


def slugify(raw: str) -> str:
    s = re.sub(r"[^a-z0-9-]+", "-", raw.strip().lower())
    return re.sub(r"-{2,}", "-", s).strip("-")


def scaffold_idea(root: Path, idea: str, variations: List[str]) -> Dict[str, Any]:
    idea_slug = slugify(idea)
    if not idea_slug:
        raise ValueError(f"Invalid idea slug: {idea!r}")

    idea_dir = root / idea_slug
    comp_dir = idea_dir / "comparisons"
    var_root = idea_dir / "variations"
    comp_dir.mkdir(parents=True, exist_ok=True)
    var_root.mkdir(parents=True, exist_ok=True)

    created_vars: List[str] = []
    for v in variations:
        v_slug = slugify(v)
        if not v_slug:
            continue
        # Strip redundant "<idea>-" prefix if caller passed "coracore-arch" instead of "arch"
        if v_slug.startswith(f"{idea_slug}-") and len(v_slug) > len(idea_slug) + 1:
            v_slug = v_slug[len(idea_slug) + 1 :]
        v_dir = var_root / v_slug
        (v_dir / "assets").mkdir(parents=True, exist_ok=True)
        (v_dir / "tokens").mkdir(parents=True, exist_ok=True)
        created_vars.append(str(v_dir))

    return {
        "idea": idea_slug,
        "ideaDir": str(idea_dir),
        "comparisonsDir": str(comp_dir),
        "variationsDir": str(var_root),
        "createdVariations": created_vars,
    }


def detect_pileups(root: Path) -> Dict[str, Any]:
    """
    Identifies:
      1. Flat variation directories `<idea>-<variation>/` at `concepts/` root where either:
         - `concepts/<idea>/` exists as a base idea directory, OR
         - 2 or more directories share the same `<idea>-*` prefix.
      2. Loose idea-specific files (`<idea>-*.html/png/pdf/mhtml/...`) at `concepts/` root
         that belong inside `concepts/<idea>/comparisons/`.
    """
    if not root.exists():
        return {"root": str(root), "exists": False, "dirMoves": [], "fileMoves": [], "clean": True}

    dirs = sorted([p for p in root.iterdir() if p.is_dir() and not p.name.startswith(".")])
    files = sorted([p for p in root.iterdir() if p.is_file() and not p.name.startswith(".")])
    dir_names: Set[str] = {d.name for d in dirs}

    # Count prefix frequencies for hyphenated directories (`prefix-rest`)
    prefix_groups: Dict[str, List[Path]] = defaultdict(list)
    for d in dirs:
        if "-" in d.name:
            prefix = d.name.split("-", 1)[0]
            if len(prefix) >= 3:
                prefix_groups[prefix].append(d)

    # Known base ideas = unhyphenated dirs + any prefix with >= 2 hyphenated siblings
    idea_roots: Set[str] = {d.name for d in dirs if "-" not in d.name}
    for prefix, members in prefix_groups.items():
        if prefix in dir_names or len(members) >= 2:
            idea_roots.add(prefix)

    dir_moves: List[Dict[str, str]] = []
    for d in dirs:
        if "-" not in d.name:
            continue
        # Match longest matching idea_root prefix (in case an idea slug itself has a hyphen)
        matched_idea = None
        for candidate in sorted(idea_roots, key=len, reverse=True):
            if d.name != candidate and d.name.startswith(f"{candidate}-"):
                matched_idea = candidate
                break
        if matched_idea:
            variation_slug = d.name[len(matched_idea) + 1 :]
            target = root / matched_idea / "variations" / variation_slug
            dir_moves.append(
                {
                    "idea": matched_idea,
                    "variation": variation_slug,
                    "source": str(d),
                    "target": str(target),
                    "oldRel": f"concepts/{d.name}",
                    "newRel": f"concepts/{matched_idea}/variations/{variation_slug}",
                }
            )

    file_moves: List[Dict[str, str]] = []
    for f in files:
        lower_name = f.name.lower()
        if any(lower_name.startswith(cp) for cp in CROSS_IDEA_PREFIXES):
            continue
        matched_idea = None
        for candidate in sorted(idea_roots, key=len, reverse=True):
            if lower_name.startswith(f"{candidate.lower()}-") or lower_name.startswith(f"{candidate.lower()}_"):
                matched_idea = candidate
                break
        if matched_idea:
            stripped_name = f.name[len(matched_idea) + 1 :]
            target = root / matched_idea / "comparisons" / stripped_name
            file_moves.append(
                {
                    "idea": matched_idea,
                    "source": str(f),
                    "target": str(target),
                }
            )

    return {
        "root": str(root),
        "exists": True,
        "ideasDetected": sorted(idea_roots),
        "dirMoves": dir_moves,
        "fileMoves": file_moves,
        "violationCount": len(dir_moves) + len(file_moves),
        "clean": len(dir_moves) == 0 and len(file_moves) == 0,
    }


def apply_organization(root: Path, plan: Dict[str, Any], dry_run: bool = False) -> Dict[str, Any]:
    replacements: List[Tuple[str, str]] = [
        (m["oldRel"], m["newRel"]) for m in plan["dirMoves"]
    ]
    affected_ideas: Set[str] = set()

    for m in plan["dirMoves"]:
        affected_ideas.add(m["idea"])
        src = Path(m["source"])
        dst = Path(m["target"])
        if not dry_run:
            dst.parent.mkdir(parents=True, exist_ok=True)
            if dst.exists():
                # Merge contents if destination variation folder already exists
                for item in src.iterdir():
                    shutil.move(str(item), str(dst / item.name))
                src.rmdir()
            else:
                shutil.move(str(src), str(dst))

    for m in plan["fileMoves"]:
        affected_ideas.add(m["idea"])
        src = Path(m["source"])
        dst = Path(m["target"])
        if not dry_run:
            dst.parent.mkdir(parents=True, exist_ok=True)
            shutil.move(str(src), str(dst))

    rewritten_files = 0
    if not dry_run and replacements:
        for idea in affected_ideas:
            idea_dir = root / idea
            if not idea_dir.exists():
                continue
            for path in idea_dir.rglob("*"):
                if path.is_file() and path.suffix.lower() in TEXT_REWRITE_EXTENSIONS:
                    text = path.read_text(encoding="utf-8", errors="replace")
                    updated = text
                    for old_rel, new_rel in replacements:
                        updated = updated.replace(old_rel, new_rel)
                    if updated != text:
                        path.write_text(updated, encoding="utf-8")
                        rewritten_files += 1

    return {
        **plan,
        "applied": not dry_run,
        "dryRun": dry_run,
        "rewrittenTextFiles": rewritten_files,
    }


def main() -> int:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")

    parser = argparse.ArgumentParser(
        description="Scaffold, audit, or auto-organize concepts/<idea-slug>/variations/<variation-slug>/ folders."
    )
    parser.add_argument("root", nargs="?", default="concepts", help="Path to concepts root directory (default: concepts)")
    parser.add_argument("--init", metavar="IDEA_SLUG", help="Scaffold concepts/<idea-slug>/{variations,comparisons}")
    parser.add_argument(
        "--variations",
        default="",
        help="Comma-separated variation slugs to scaffold under concepts/<idea-slug>/variations/",
    )
    parser.add_argument("--fix", action="store_true", help="Move flat <idea>-<variation> folders and loose sheets into concepts/<idea>/")
    parser.add_argument("--dry-run", action="store_true", help="Preview --fix moves without modifying disk")
    parser.add_argument("--strict", action="store_true", help="Exit with code 1 if flat variation pile-ups are detected")
    parser.add_argument("--json", action="store_true", help="Emit JSON output")
    args = parser.parse_args()

    root_path = Path(args.root)

    if args.init:
        var_list = [v.strip() for v in args.variations.split(",") if v.strip()]
        result = scaffold_idea(root_path, args.init, var_list)
        if args.json:
            print(json.dumps(result, indent=2))
        else:
            print(f"=== Scaffolded Idea Folder: {result['ideaDir']} ===")
            print(f"  Comparisons: {result['comparisonsDir']}")
            print(f"  Variations:  {result['variationsDir']}")
            for vdir in result["createdVariations"]:
                print(f"    -> {vdir}")
        return 0

    plan = detect_pileups(root_path)
    if args.fix or args.dry_run:
        report = apply_organization(root_path, plan, dry_run=args.dry_run)
        if args.json:
            print(json.dumps(report, indent=2))
        else:
            mode_label = "DRY-RUN PREVIEW" if args.dry_run else "ORGANIZED"
            print(f"=== Concepts Folder {mode_label}: {root_path} ===")
            if plan["clean"]:
                print("  [CLEAN] Every brand idea is already isolated in its own folder.")
            else:
                for m in plan["dirMoves"]:
                    print(f"  [DIR]  {m['source']} -> {m['target']}")
                for m in plan["fileMoves"]:
                    print(f"  [FILE] {m['source']} -> {m['target']}")
                if not args.dry_run:
                    print(
                        f"\nMoved {len(plan['dirMoves'])} variation folder(s) and "
                        f"{len(plan['fileMoves'])} comparison file(s); updated paths in {report['rewrittenTextFiles']} doc(s)."
                    )
        return 0

    if args.json:
        print(json.dumps(plan, indent=2))
    else:
        print(f"=== Concepts Folder Hierarchy Audit: {root_path} ===")
        if not plan.get("exists"):
            print("  [OK] No concepts/ directory present yet.")
        elif plan["clean"]:
            print(
                f"  [PASS] Clean per-idea structure ({len(plan.get('ideasDetected', []))} idea folder(s): "
                f"{', '.join(plan.get('ideasDetected', [])) or 'none'})."
            )
        else:
            print(f"  [FAIL] Detected {plan['violationCount']} flat variation/comparison item(s) piled up in {root_path}:")
            for m in plan["dirMoves"]:
                print(f"    - Flat variation dir:  {m['source']}  (should be {m['target']})")
            for m in plan["fileMoves"]:
                print(f"    - Loose idea file:     {m['source']}  (should be {m['target']})")
            print(f"\n  Run `python scripts/concepts_organizer.py {root_path} --fix` to group each idea into its own folder.")

    if args.strict and not plan["clean"]:
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
