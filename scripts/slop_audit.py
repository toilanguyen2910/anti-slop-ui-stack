#!/usr/bin/env python3
"""Zero-dependency static UI scanner for mechanical Floor and Reflex AI-slop tells."""

from __future__ import annotations

import argparse
import json
import re
import sys
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Iterable

SCAN_EXTENSIONS = {".html", ".htm", ".tsx", ".jsx", ".vue", ".svelte", ".css", ".scss"}
SKIP_DIRS = {"node_modules", ".git", ".next", "dist", "build", "__pycache__", ".pytest_cache"}
VALID_REGISTERS = ("R1", "R2", "R3", "R4")


@dataclass(frozen=True)
class Finding:
    rule_id: str
    tier: str  # "FLOOR" | "REFLEX"
    file: str
    line: int
    message: str
    snippet: str


RE_DISABLE = re.compile(r"slop-disable\s+([A-Z0-9_,\s]+)")
RE_OUTLINE_REMOVED = re.compile(r"(?:\boutline-none\b|outline\s*:\s*(?:none|0)\b)")
RE_FOCUS_VISIBLE = re.compile(r"(?:focus-visible:|focus:ring-|:focus-visible)")
RE_TRANSITION_ALL = re.compile(r"(?:\btransition-all\b|transition\s*:\s*all\b)")
RE_PURPLE_TW = re.compile(
    r"\bfrom-(?:purple|indigo|violet)-\d+\b.*\bto-(?:purple|indigo|violet|pink|blue|fuchsia)-\d+\b"
)
RE_PURPLE_CSS = re.compile(
    r"linear-gradient\([^)]*(?:#6366f1|#8b5cf6|#a855f7|#4f46e5|#7c3aed)[^)]*\)",
    re.IGNORECASE,
)
RE_GRADIENT_TEXT = re.compile(
    r"(?:\bbg-clip-text\b.*\btext-transparent\b|\btext-transparent\b.*\bbg-clip-text\b)"
)
RE_LEGACY_FRAMER = re.compile(r"""from\s+["']framer-motion["']""")
RE_100VH = re.compile(r"(?:\b100vh\b|\bmin-h-screen\b|\bh-screen\b)")
RE_R1_GLASS = re.compile(
    r"""(?:from\s+["']liquid-glass-react["']|\bbackdrop-blur(?:-\w+)?\b|backdrop-filter\s*:\s*blur\()"""
)
RE_VERB_SLOP = re.compile(
    r"\b(?:unlock the power of|reimagine the future|elevate your workflow|supercharge your|seamless experience)\b",
    re.IGNORECASE,
)


def _disabled_rules(line: str) -> set[str]:
    match = RE_DISABLE.search(line)
    if not match:
        return set()
    return {token.strip() for token in match.group(1).split(",") if token.strip()}


def scan_text(text: str, file_label: str, register: str = "R2") -> list[Finding]:
    if register not in VALID_REGISTERS:
        raise ValueError(f"Unsupported register: {register}")

    findings: list[Finding] = []
    lines = text.splitlines()

    for idx, line in enumerate(lines, start=1):
        waived = _disabled_rules(line)
        snippet = line.strip()[:140]

        def add(rule_id: str, tier: str, message: str) -> None:
            if rule_id not in waived and "ALL" not in waived:
                findings.append(
                    Finding(
                        rule_id=rule_id,
                        tier=tier,
                        file=file_label,
                        line=idx,
                        message=message,
                        snippet=snippet,
                    )
                )

        if RE_OUTLINE_REMOVED.search(line) and not RE_FOCUS_VISIBLE.search(line):
            window = "\n".join(lines[max(0, idx - 2) : min(len(lines), idx + 3)])
            if not RE_FOCUS_VISIBLE.search(window):
                add(
                    "FLOOR_FOCUS_REMOVED",
                    "FLOOR",
                    "Focus outline removed without a visible focus-visible replacement.",
                )

        if RE_TRANSITION_ALL.search(line):
            add(
                "REFLEX_TRANSITION_ALL",
                "REFLEX",
                "Avoid 'transition: all' / 'transition-all'; animate explicit transform/opacity properties.",
            )

        if RE_PURPLE_TW.search(line) or RE_PURPLE_CSS.search(line):
            add(
                "REFLEX_PURPLE_GRADIENT",
                "REFLEX",
                "Default purple/indigo gradient detected (V1); ground palette in brand or category tokens.",
            )

        if RE_GRADIENT_TEXT.search(line):
            add(
                "REFLEX_GRADIENT_TEXT",
                "REFLEX",
                "Gradient-filled text detected (V3); prefer high-contrast solid ink.",
            )

        if RE_LEGACY_FRAMER.search(line):
            add(
                "REFLEX_LEGACY_FRAMER_MOTION",
                "REFLEX",
                "Legacy 'framer-motion' import; use 'motion/react' from the 'motion' package.",
            )

        if RE_100VH.search(line):
            add(
                "REFLEX_VIEWPORT_100VH",
                "REFLEX",
                "100vh / h-screen jumps on mobile browser bars; prefer 100dvh / min-h-dvh.",
            )

        if register == "R1" and RE_R1_GLASS.search(line):
            add(
                "REFLEX_R1_GLASS_BAN",
                "REFLEX",
                "Glassmorphism / liquid-glass is banned in R1 Utility dashboards and forms (V8).",
            )

        if RE_VERB_SLOP.search(line):
            add(
                "REFLEX_VERB_SLOP",
                "REFLEX",
                "Generic AI marketing filler copy detected (C1/C2); replace with concrete product specifics.",
            )

    return findings


def iter_target_files(targets: Iterable[Path]) -> Iterable[Path]:
    for target in targets:
        if target.is_file():
            if target.suffix.lower() in SCAN_EXTENSIONS:
                yield target
        elif target.is_dir():
            for path in sorted(target.rglob("*")):
                if any(part in SKIP_DIRS for part in path.parts):
                    continue
                if path.is_file() and path.suffix.lower() in SCAN_EXTENSIONS:
                    yield path


def evaluate(targets: list[Path], register: str = "R2", strict: bool = False) -> dict[str, object]:
    all_findings: list[Finding] = []
    scanned_files = 0

    for file_path in iter_target_files(targets):
        scanned_files += 1
        content = file_path.read_text(encoding="utf-8", errors="replace")
        all_findings.extend(scan_text(content, str(file_path), register=register))

    floor_count = sum(1 for f in all_findings if f.tier == "FLOOR")
    reflex_count = sum(1 for f in all_findings if f.tier == "REFLEX")

    if floor_count > 0 or reflex_count >= 2 or (strict and reflex_count > 0):
        verdict = "REVISE"
    else:
        verdict = "PASS"

    return {
        "verdict": verdict,
        "register": register,
        "scanned_files": scanned_files,
        "floor_violations": floor_count,
        "reflex_warnings": reflex_count,
        "findings": [asdict(f) for f in all_findings],
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Deterministic static scanner for mechanical Floor and Reflex UI slop tells."
    )
    parser.add_argument("targets", nargs="+", help="Files or directories to scan")
    parser.add_argument(
        "--register",
        choices=VALID_REGISTERS,
        default="R2",
        help="Expression register (R1 Utility, R2 Composed, R3 Expressive, R4 Experimental)",
    )
    parser.add_argument("--strict", action="store_true", help="Fail on any single REFLEX warning")
    parser.add_argument("--json", action="store_true", dest="as_json", help="Emit JSON output")
    args = parser.parse_args(argv)

    paths = [Path(t) for t in args.targets]
    missing = [str(p) for p in paths if not p.exists()]
    if missing:
        print(f"Error: target not found: {', '.join(missing)}", file=sys.stderr)
        return 1

    report = evaluate(paths, register=args.register, strict=args.strict)

    if args.as_json:
        print(json.dumps(report, indent=2, ensure_ascii=False))
    else:
        print(
            f"[{report['verdict']}] register={report['register']} "
            f"files={report['scanned_files']} floor={report['floor_violations']} "
            f"reflex={report['reflex_warnings']}"
        )
        for item in report["findings"]:  # type: ignore[union-attr]
            print(f"  - [{item['tier']}] {item['rule_id']} {item['file']}:{item['line']} -> {item['message']}")

    return 0 if report["verdict"] == "PASS" else 2


if __name__ == "__main__":
    raise SystemExit(main())
