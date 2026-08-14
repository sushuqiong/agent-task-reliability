"""Validate the public Agent Skill package without third-party dependencies."""

from __future__ import annotations

import re
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "skill" / "agent-task-reliability"
EXPECTED_FILES = {
    "SKILL.md",
    "agents/openai.yaml",
    "references/task-contract.md",
    "references/goal-and-context.md",
    "references/workflow-selection.md",
    "references/tool-permission-and-evidence.md",
    "references/state-recovery.md",
    "references/evaluation.md",
    "references/prompt-templates.md",
    "examples/simple-task.md",
    "examples/tool-failure.md",
    "examples/long-task-recovery.md",
    "examples/multi-agent-adoption.md",
}

FORBIDDEN_PATTERNS = (
    r"[A-Za-z]:\\Users\\",
    r"(?:/home/|/Users/)",
    r"(?i)(?:api[_-]?key|access[_-]?token|refresh[_-]?token)\s*[:=]",
    r"(?i)(?:password|cookie|session)\s*[:=]",
    r"-----BEGIN (?:RSA|OPENSSH|EC|PRIVATE) KEY-----",
    r"(?i)\b(?:sk|gh[pousr])_[A-Za-z0-9]{20,}\b",
    r"(?i)\b(?:mcp__|functions\.)",
)


def fail(message: str) -> None:
    print(f"FAIL: {message}")
    raise SystemExit(1)


if not SKILL.is_dir():
    fail(f"skill directory missing: {SKILL}")

actual_files = {
    path.relative_to(SKILL).as_posix()
    for path in SKILL.rglob("*")
    if path.is_file()
}
unexpected = sorted(actual_files - EXPECTED_FILES)
missing = sorted(EXPECTED_FILES - actual_files)
if unexpected:
    fail(f"unexpected skill files: {unexpected}")
if missing:
    fail(f"missing skill files: {missing}")

skill_text = (SKILL / "SKILL.md").read_text(encoding="utf-8")
if not skill_text.startswith("---\n"):
    fail("SKILL.md does not start with YAML frontmatter")
frontmatter_end = skill_text.find("\n---\n", 4)
if frontmatter_end < 0:
    fail("SKILL.md frontmatter is not closed")
frontmatter = skill_text[4:frontmatter_end]
if not re.search(r"(?m)^name:\s*agent-task-reliability\s*$", frontmatter):
    fail("frontmatter name is invalid")
if not re.search(r"(?m)^description:\s*\S", frontmatter):
    fail("frontmatter description is missing")
if len(skill_text.splitlines()) > 500:
    fail("SKILL.md exceeds 500 lines")

for relative in sorted(actual_files):
    text = (SKILL / relative).read_text(encoding="utf-8")
    for pattern in FORBIDDEN_PATTERNS:
        if re.search(pattern, text):
            fail(f"privacy or vendor-specific pattern {pattern!r} found in {relative}")

for reference in re.findall(r"\]\((references/[^)]+)\)", skill_text):
    if not (SKILL / reference).is_file():
        fail(f"broken reference: {reference}")

yaml_text = (SKILL / "agents" / "openai.yaml").read_text(encoding="utf-8")
if "$agent-task-reliability" not in yaml_text:
    fail("openai.yaml default_prompt does not name the skill")

print(f"PASS: {len(actual_files)} skill files, {len(skill_text.splitlines())} SKILL.md lines")
