#!/usr/bin/env python3
"""korean-ste reading-mode checker — slot structure of one rewritten text, then lint.py (strict).

Usage:
  python3 check.py --format explanation|proposal|report [--terms FILE ...] DOC

Rules:
  SLOT   a template heading is missing, extra, out of order, or empty; content sits outside a slot
  LEVEL  a sentence is not 합쇼체
  (others) lint.py --profile strict

Exit code: 0 when clean, 1 when there are findings, 2 on usage error.
"""
import argparse
import importlib.util
import re
import subprocess
import sys
from pathlib import Path

FORMATS_DIR = Path(__file__).resolve().parent.parent / "formats"
LINT = Path(__file__).resolve().parent / "lint.py"
HEADING = re.compile(r"^## (.+?)\s*$")
FENCE = ("```", "~~~")


def main() -> int:
    parser = argparse.ArgumentParser(description="korean-ste reading-mode checker")
    parser.add_argument("--format", required=True, choices=sorted(it.stem for it in FORMATS_DIR.glob("*.md")))
    parser.add_argument("--terms", action="append", default=[], help="term map file (repeatable)")
    parser.add_argument("doc")
    args = parser.parse_args()

    lines = Path(args.doc).read_text(encoding="utf-8").splitlines()
    findings = check_slots(lines, expected_slots(args.format))
    findings += check_level(load_module(LINT), args.doc)
    findings += run_lint(LINT, args.terms, args.doc)

    for finding in sorted(findings, key=lambda it: int(re.match(r"L(\d+)", it).group(1))):
        print(finding)
    print(f"total {len(findings)}")
    return 1 if findings else 0


def expected_slots(name):
    """Headings inside the first ```markdown block of formats/<name>.md."""
    slots, in_template = [], False
    for line in (FORMATS_DIR / f"{name}.md").read_text(encoding="utf-8").splitlines():
        if line.startswith("```"):
            if in_template:
                break
            in_template = line.strip() == "```markdown"
            continue
        match = HEADING.match(line)
        if in_template and match:
            slots.append(match.group(1))
    return slots


def check_slots(lines, expected):
    findings, found, in_fence = [], [], False
    current = None  # [lineno, title, has_body]
    for lineno, line in enumerate(lines, start=1):
        if line.lstrip().startswith(FENCE):
            in_fence = not in_fence
        elif not in_fence and line.startswith("#"):
            match = HEADING.match(line)
            if not match:
                findings.append(f"L{lineno} [SLOT] 템플릿에 없는 제목 수준 | {line.strip()}")
                continue
            findings += empty_slot(current)
            current = [lineno, match.group(1), False]
            found.append(match.group(1))
            continue
        if not line.strip():
            continue
        if current is None:
            findings.append(f"L{lineno} [SLOT] 첫 칸 앞에 내용이 있음 | {line.strip()}")
        else:
            current[2] = True
    findings += empty_slot(current)
    if found != expected:
        findings.append(f"L0 [SLOT] 칸이 템플릿과 다름 — 기대: {' → '.join(expected)} / 실제: {' → '.join(found)}")
    return findings


def empty_slot(slot):
    if slot is None or slot[2]:
        return []
    return [f"L{slot[0]} [SLOT] '{slot[1]}' 칸이 비었음 — 원문에 없으면 '원문에 없음'"]


def check_level(lint, doc):
    findings = []
    for lineno, sentence in lint.split_sentences(lint.read_prose_lines(doc)):
        level = lint.speech_level(sentence)
        if level and level != "합쇼체":
            findings.append(f"L{lineno} [LEVEL] 합쇼체가 아님({level}) | {sentence}")
    return findings


def run_lint(lint_path, terms, doc):
    command = [sys.executable, str(lint_path), "--profile", "strict"]
    for term in terms:
        command += ["--terms", term]
    result = subprocess.run(command + [doc], capture_output=True, text=True)
    if result.returncode == 2:
        raise SystemExit(result.stderr.strip())
    return [it for it in result.stdout.splitlines() if not it.startswith("total ")]


def load_module(path):
    spec = importlib.util.spec_from_file_location("korean_ste_lint", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


if __name__ == "__main__":
    sys.exit(main())
