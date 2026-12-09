#!/usr/bin/env python3
"""
brand_tokens_wcag.py — WCAG 2.2 Contrast Verifier, Color-Blindness Risk Auditor,
and Design Token Compiler (CSS Custom Properties + Tailwind v3/v4).

100% Python stdlib. Zero external dependencies.

Usage:
  python scripts/brand_tokens_wcag.py brand/design-tokens.json
  python scripts/brand_tokens_wcag.py brand/design-tokens.json --export-dir brand/tokens --strict
"""

from __future__ import annotations

import argparse
import json
import math
import re
import sys
from pathlib import Path
from typing import Any, Dict, List, Tuple

HEX_RE = re.compile(r"^#?([0-9a-fA-F]{3}|[0-9a-fA-F]{6})$")


def parse_hex(hex_str: str) -> Tuple[int, int, int]:
    match = HEX_RE.match(hex_str.strip())
    if not match:
        raise ValueError(f"Unsupported or invalid HEX color: {hex_str!r}")
    raw = match.group(1)
    if len(raw) == 3:
        raw = "".join(ch * 2 for ch in raw)
    return int(raw[0:2], 16), int(raw[2:4], 16), int(raw[4:6], 16)


def srgb_channel_to_linear(channel_255: int) -> float:
    c = channel_255 / 255.0
    return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4


def relative_luminance(rgb: Tuple[int, int, int]) -> float:
    r, g, b = (srgb_channel_to_linear(v) for v in rgb)
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def contrast_ratio(hex_a: str, hex_b: str) -> float:
    lum_a = relative_luminance(parse_hex(hex_a))
    lum_b = relative_luminance(parse_hex(hex_b))
    lighter, darker = max(lum_a, lum_b), min(lum_a, lum_b)
    return (lighter + 0.05) / (darker + 0.05)


def simulate_deuteranopia(rgb: Tuple[int, int, int]) -> Tuple[float, float, float]:
    """Approximate Brettel/Viénot deuteranopia (red-green deficiency) matrix in sRGB."""
    r, g, b = rgb
    sim_r = 0.625 * r + 0.375 * g
    sim_g = 0.700 * r + 0.300 * g
    sim_b = 0.300 * g + 0.700 * b
    return sim_r, sim_g, sim_b


def euclidean_distance(a: Tuple[float, float, float], b: Tuple[float, float, float]) -> float:
    return math.sqrt(sum((x - y) ** 2 for x, y in zip(a, b)))


def resolve_token(data: Dict[str, Any], dotted_path: str) -> str:
    node: Any = data
    for part in dotted_path.split("."):
        if not isinstance(node, dict) or part not in node:
            raise KeyError(f"Token path not found: {dotted_path}")
        node = node[part]
    if isinstance(node, dict) and "$value" in node:
        return str(node["$value"])
    if isinstance(node, str):
        return node
    raise ValueError(f"Token at {dotted_path} has no $value")


def flatten_tokens(node: Dict[str, Any], prefix: str = "") -> Dict[str, Dict[str, Any]]:
    out: Dict[str, Dict[str, Any]] = {}
    for key, val in node.items():
        if key.startswith("$") or key in ("meta", "wcagPairs"):
            continue
        path = f"{prefix}.{key}" if prefix else key
        if isinstance(val, dict):
            if "$value" in val:
                out[path] = val
            else:
                out.update(flatten_tokens(val, path))
    return out


def camel_to_kebab(name: str) -> str:
    return re.sub(r"([a-z0-9])([A-Z])", r"\1-\2", name).lower()


def audit_tokens(data: Dict[str, Any]) -> Dict[str, Any]:
    pairs = data.get("wcagPairs", [])
    results: List[Dict[str, Any]] = []
    failures = 0

    for pair in pairs:
        fg_path = pair["fg"]
        bg_path = pair["bg"]
        min_ratio = float(pair.get("minRatio", 4.5))
        fg_hex = resolve_token(data, fg_path)
        bg_hex = resolve_token(data, bg_path)
        ratio = round(contrast_ratio(fg_hex, bg_hex), 2)
        passed = ratio >= min_ratio
        if not passed:
            failures += 1
        grade = "AAA" if ratio >= 7.0 else ("AA" if ratio >= 4.5 else ("AA-Large" if ratio >= 3.0 else "FAIL"))
        results.append(
            {
                "name": pair.get("name", f"{fg_path} on {bg_path}"),
                "fg": fg_path,
                "fgHex": fg_hex,
                "bg": bg_path,
                "bgHex": bg_hex,
                "ratio": ratio,
                "minRatio": min_ratio,
                "grade": grade,
                "passed": passed,
            }
        )

    cb_warnings: List[str] = []
    semantic_checks = [
        ("color.semantic.success", "color.semantic.danger", "Success vs Danger"),
        ("color.brand.primary", "color.semantic.danger", "Brand Primary vs Danger"),
    ]
    for path_a, path_b, label in semantic_checks:
        try:
            rgb_a = parse_hex(resolve_token(data, path_a))
            rgb_b = parse_hex(resolve_token(data, path_b))
            sim_dist = euclidean_distance(simulate_deuteranopia(rgb_a), simulate_deuteranopia(rgb_b))
            if sim_dist < 42.0:
                cb_warnings.append(
                    f"{label} may be indistinguishable under deuteranopia (simulated delta={sim_dist:.1f} < 42.0). Pair color with icons/labels."
                )
        except (KeyError, ValueError):
            continue

    return {
        "brandName": data.get("meta", {}).get("brandName", "Unknown"),
        "totalChecks": len(results),
        "failures": failures,
        "passed": failures == 0,
        "results": results,
        "colorBlindnessWarnings": cb_warnings,
    }


def export_artifacts(data: Dict[str, Any], export_dir: Path) -> List[str]:
    export_dir.mkdir(parents=True, exist_ok=True)
    flat = flatten_tokens(data)

    root_vars: List[str] = []
    dark_vars: List[str] = []
    tw_colors: Dict[str, str] = {}

    for dotted, meta in flat.items():
        val = str(meta["$value"])
        parts = [camel_to_kebab(p) for p in dotted.split(".")]

        if parts[:2] == ["color", "dark"]:
            var_name = f"--color-{'-'.join(parts[2:])}"
            dark_vars.append(f"  {var_name}: {val};")
        elif parts[:2] == ["color", "light"]:
            var_name = f"--color-{'-'.join(parts[2:])}"
            root_vars.append(f"  {var_name}: {val};")
            tw_colors["-".join(parts[2:])] = f"var({var_name})"
        elif parts[0] == "color":
            var_name = f"--{'-'.join(parts)}"
            root_vars.append(f"  {var_name}: {val};")
            tw_colors["-".join(parts[1:])] = f"var({var_name})"
        else:
            var_name = f"--{'-'.join(parts)}"
            root_vars.append(f"  {var_name}: {val};")

    # Map dark overrides cleanly when dark.primary / dark.on-primary exist
    for idx, line in enumerate(dark_vars):
        if line.strip().startswith("--color-primary:"):
            dark_vars[idx] = line.replace("--color-primary:", "--color-brand-primary:")
        elif line.strip().startswith("--color-on-primary:"):
            dark_vars[idx] = line.replace("--color-on-primary:", "--color-brand-on-primary:")

    css_path = export_dir / "tokens.css"
    css_lines = [
        "/* Auto-generated by scripts/brand_tokens_wcag.py — Do not edit manually */",
        ":root {",
        *root_vars,
        "}",
        "",
        '[data-theme="dark"], .dark {',
        *dark_vars,
        "}",
        "",
    ]
    css_path.write_text("\n".join(css_lines), encoding="utf-8")

    tw4_path = export_dir / "tailwind.tokens.css"
    tw4_lines = [
        "/* Tailwind CSS v4 @theme tokens — import alongside tokens.css */",
        "@theme {",
    ]
    for name, ref in tw_colors.items():
        tw4_lines.append(f"  --color-{name}: {ref};")
    tw4_lines.extend(["}", ""])
    tw4_path.write_text("\n".join(tw4_lines), encoding="utf-8")

    tw3_path = export_dir / "tailwind.tokens.js"
    tw3_payload = {
        "colors": tw_colors,
        "fontFamily": {
            "display": ["var(--typography-font-family-display)"],
            "body": ["var(--typography-font-family-body)"],
            "mono": ["var(--typography-font-family-mono)"],
        },
        "borderRadius": {
            "sm": "var(--radius-sm)",
            "md": "var(--radius-md)",
            "lg": "var(--radius-lg)",
            "pill": "var(--radius-pill)",
        },
    }
    tw3_content = (
        "// Tailwind CSS v3 theme.extend tokens — auto-generated by brand_tokens_wcag.py\n"
        f"module.exports = {json.dumps(tw3_payload, indent=2)};\n"
    )
    tw3_path.write_text(tw3_content, encoding="utf-8")

    return [str(css_path), str(tw4_path), str(tw3_path)]


def main() -> int:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")

    parser = argparse.ArgumentParser(
        description="Verify WCAG 2.2 contrast ratios and compile W3C design tokens to CSS & Tailwind."
    )
    parser.add_argument("tokens_file", help="Path to W3C design-tokens.json")
    parser.add_argument("--export-dir", help="Directory to output tokens.css, tailwind.tokens.css, and tailwind.tokens.js")
    parser.add_argument("--json", action="store_true", help="Emit machine-readable JSON output")
    parser.add_argument("--strict", action="store_true", help="Exit with code 1 if any WCAG check fails")
    args = parser.parse_args()

    tokens_path = Path(args.tokens_file)
    if not tokens_path.exists():
        print(f"Error: file not found: {tokens_path}", file=sys.stderr)
        return 2

    data = json.loads(tokens_path.read_text(encoding="utf-8"))
    report = audit_tokens(data)

    exported: List[str] = []
    if args.export_dir:
        exported = export_artifacts(data, Path(args.export_dir))
        report["exportedFiles"] = exported

    if args.json:
        print(json.dumps(report, indent=2))
    else:
        print(f"=== Brand Token & WCAG 2.2 Audit: {report['brandName']} ===")
        for item in report["results"]:
            status = "PASS" if item["passed"] else "FAIL"
            print(
                f"  [{status:<4}] {item['name']:<34} {item['fgHex']} on {item['bgHex']} "
                f"-> {item['ratio']:>5.2f}:1 (min {item['minRatio']:.1f}:1, {item['grade']})"
            )
        if report["colorBlindnessWarnings"]:
            print("\nColor-Blindness Warnings:")
            for warn in report["colorBlindnessWarnings"]:
                print(f"  [WARN] {warn}")
        print(
            f"\nSummary: {report['totalChecks'] - report['failures']}/{report['totalChecks']} pairs passed."
        )
        if exported:
            print("Exported artifacts:")
            for fpath in exported:
                print(f"  -> {fpath}")

    if args.strict and not report["passed"]:
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
