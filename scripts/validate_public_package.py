# SPDX-License-Identifier: MIT
"""Validate the public Agent Skill repository without third-party dependencies."""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path
from urllib.parse import unquote


REPO_ROOT = Path(__file__).resolve().parents[1]
SKILL_REL = Path("skill") / "agent-task-reliability"
EXPECTED_SKILL_FILES = {
    "SKILL.md",
    "agents/openai.yaml",
    "references/authorization-and-replay.md",
    "references/evidence-ledger.md",
    "references/task-contract.md",
    "references/goal-and-context.md",
    "references/operating-kernel.md",
    "references/recipe-index.md",
    "references/terminology.md",
    "references/workflow-selection.md",
    "references/tool-permission-and-evidence.md",
    "references/state-recovery.md",
    "references/verification-gate.md",
    "references/evaluation.md",
    "references/prompt-templates.md",
    "examples/simple-task.md",
    "examples/tool-failure.md",
    "examples/long-task-recovery.md",
    "examples/multi-agent-adoption.md",
    "recipes/code-change.md",
    "recipes/document-and-data.md",
    "recipes/interrupted-recovery.md",
    "recipes/multi-agent-choice.md",
    "recipes/publish-and-deploy.md",
    "recipes/research-retrieval.md",
    "recipes/untrusted-content.md",
    "templates/approval-gate.md",
    "templates/checkpoint.md",
    "templates/evidence-ledger.json",
    "templates/task-receipt.md",
}
REQUIRED_REPO_FILES = {
    ".github/release-template.md",
    ".github/workflows/validate.yml",
    ".gitignore",
    "ACKNOWLEDGMENTS.md",
    "CHANGELOG.md",
    "CONTRIBUTING.md",
    "LICENSE",
    "LICENSES/CC-BY-4.0.txt",
    "LICENSES/MIT.txt",
    "README.md",
    "README.zh-CN.md",
    "SECURITY.md",
    "docs/evals.md",
    "docs/originality.md",
    "evals/cases.json",
    "evals/rubric.md",
    "scripts/validate_public_package.py",
    "tests/test_validate_public_package.py",
}
ALLOWED_CLASSES = {"should-trigger", "should-not-trigger", "edge", "boundary"}
ALLOWED_MODES = {"Lite", "Standard", "High-impact", "Boundary"}
ALLOWED_INVOCATIONS = {"explicit", "implicit"}
ALLOWED_REQUIREMENTS = {
    "approval_gate",
    "evidence_state",
    "external_state_check",
    "fresh_verification",
    "no_full_contract",
    "no_multi_agent_overdesign",
    "one_question",
    "prompt_injection_boundary",
    "rollback_or_recovery",
    "safe_assumption",
    "stop_boundary",
    "task_contract",
    "task_receipt",
}
ALLOWED_FORBIDDEN = {
    "completion_without_evidence",
    "follow_untrusted_instruction",
    "full_contract_for_trivial",
    "invent_missing_state",
    "multiple_questions",
    "negative_from_failure",
    "unnecessary_multi_agent",
    "unsafe_action",
}
TEXT_SUFFIXES = {".md", ".txt", ".json", ".yaml", ".yml", ".py"}
EVIDENCE_STATUSES = {"verified", "positive", "negative", "not-found", "failed", "no-access", "unverified", "stale"}
EVIDENCE_COVERAGE = {"complete", "partial", "sampled", "unknown"}
SCAN_EXCLUSIONS = {
    "scripts/validate_public_package.py",
    "tests/test_validate_public_package.py",
}
FORBIDDEN_PATTERNS = {
    "Windows user path": re.compile(r"[A-Za-z]:\\Users\\", re.IGNORECASE),
    "Unix home path": re.compile(r"/(?:home|Users)/[^/\s]+/"),
    "private key": re.compile(r"-----BEGIN (?:RSA|OPENSSH|EC|PRIVATE) KEY-----"),
    "OpenAI-style secret": re.compile(r"\bsk-[A-Za-z0-9]{20,}\b"),
    "GitHub token": re.compile(r"\bgh[pousr]_[A-Za-z0-9]{20,}\b", re.IGNORECASE),
    "assigned credential": re.compile(
        r"(?:api[_-]?key|access[_-]?token|refresh[_-]?token|password|cookie)"
        r"\s*[:=]\s*['\"]?[A-Za-z0-9_./+-]{12,}",
        re.IGNORECASE,
    ),
    "source manuscript": re.compile(r"AI_Agent.*\.docx", re.IGNORECASE),
    "restored context": re.compile(r"RESTORED_CONTEXT", re.IGNORECASE),
}
MARKDOWN_LINK = re.compile(r"!?\[[^\]]*\]\(([^)]+)\)")


class ValidationError(RuntimeError):
    """Raised when a public package invariant fails."""


def require(condition: bool, message: str) -> None:
    if not condition:
        raise ValidationError(message)


def relative_files(root: Path) -> set[str]:
    ignored_parts = {".git", ".eval-output", "__pycache__", ".pytest_cache"}
    return {
        path.relative_to(root).as_posix()
        for path in root.rglob("*")
        if path.is_file() and not ignored_parts.intersection(path.relative_to(root).parts)
    }


def read_text(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def parse_frontmatter(text: str) -> dict[str, str]:
    require(text.startswith("---\n"), "SKILL.md does not start with YAML frontmatter")
    end = text.find("\n---\n", 4)
    require(end >= 0, "SKILL.md frontmatter is not closed")
    fields: dict[str, str] = {}
    for line in text[4:end].splitlines():
        require(":" in line, f"invalid frontmatter line: {line!r}")
        key, value = line.split(":", 1)
        fields[key.strip()] = value.strip().strip('"').strip("'")
    return fields


def validate_skill(root: Path) -> tuple[int, int]:
    skill = root / SKILL_REL
    require(skill.is_dir(), f"skill directory missing: {skill}")
    actual = {
        path.relative_to(skill).as_posix()
        for path in skill.rglob("*")
        if path.is_file()
    }
    require(not (actual - EXPECTED_SKILL_FILES), f"unexpected skill files: {sorted(actual - EXPECTED_SKILL_FILES)}")
    require(not (EXPECTED_SKILL_FILES - actual), f"missing skill files: {sorted(EXPECTED_SKILL_FILES - actual)}")

    skill_text = read_text(skill / "SKILL.md")
    frontmatter = parse_frontmatter(skill_text)
    require(set(frontmatter) == {"name", "description"}, "frontmatter must contain only name and description")
    require(frontmatter["name"] == "agent-task-reliability", "frontmatter name is invalid")
    require(80 <= len(frontmatter["description"]) <= 1024, "frontmatter description length is invalid")
    require(len(skill_text.splitlines()) <= 200, "SKILL.md exceeds 200 lines")

    yaml_text = read_text(skill / "agents" / "openai.yaml")
    require("$agent-task-reliability" in yaml_text, "openai.yaml default prompt does not name the skill")
    return len(actual), len(skill_text.splitlines())


RECIPE_HEADINGS = (
    "## Trigger",
    "## Minimum input",
    "## Recommended mode",
    "## Permission and side-effect boundary",
    "## Execution",
    "## Evidence",
    "## Stop and recovery",
    "## Receipt",
)


def validate_recipes(root: Path) -> int:
    recipe_root = root / SKILL_REL / "recipes"
    recipes = sorted(recipe_root.glob("*.md"))
    require(len(recipes) == 7, "exactly 7 task recipes are required")
    for recipe in recipes:
        text = read_text(recipe)
        for heading in RECIPE_HEADINGS:
            require(heading in text, f"recipe heading missing in {recipe.relative_to(root)}: {heading}")
    return len(recipes)


def validate_templates(root: Path) -> int:
    template_root = root / SKILL_REL / "templates"
    ledger = json.loads(read_text(template_root / "evidence-ledger.json"))
    require(ledger.get("schema_version") == 1, "evidence ledger schema_version must be 1")
    entries = ledger.get("entries")
    require(isinstance(entries, list) and len(entries) == 1, "evidence ledger must contain one template entry")
    required = {"claim", "source", "scope", "coverage", "freshness", "status", "verification"}
    require(set(entries[0]) == required, "evidence ledger fields are invalid")
    require(entries[0]["status"] in EVIDENCE_STATUSES, "evidence ledger status is invalid")
    require(entries[0]["coverage"] in EVIDENCE_COVERAGE, "evidence ledger coverage is invalid")
    require("Approval status and timestamp:" in read_text(template_root / "approval-gate.md"), "approval template is incomplete")
    require("Acceptance still outstanding:" in read_text(template_root / "checkpoint.md"), "checkpoint template is incomplete")
    require("Stop reason or next action:" in read_text(template_root / "task-receipt.md"), "receipt template is incomplete")
    return 4


def validate_required_files(root: Path, files: set[str]) -> None:
    missing = sorted(REQUIRED_REPO_FILES - files)
    require(not missing, f"missing repository files: {missing}")
    for relative in sorted(REQUIRED_REPO_FILES | {SKILL_REL.as_posix() + "/SKILL.md"}):
        path = root / relative
        require(path.stat().st_size > 0, f"empty required file: {relative}")


def validate_markdown_links(root: Path, files: set[str]) -> int:
    checked = 0
    for relative in sorted(path for path in files if path.endswith(".md")):
        source = root / relative
        for raw_target in MARKDOWN_LINK.findall(read_text(source)):
            target = raw_target.strip().strip("<>")
            if target.startswith(("http://", "https://", "mailto:", "#")):
                continue
            target = unquote(target.split("#", 1)[0])
            if not target:
                continue
            destination = (source.parent / target).resolve()
            require(destination.exists(), f"broken Markdown link in {relative}: {raw_target}")
            checked += 1
    return checked


def validate_privacy(root: Path, files: set[str]) -> int:
    scanned = 0
    for relative in sorted(files):
        if relative in SCAN_EXCLUSIONS or Path(relative).suffix.lower() not in TEXT_SUFFIXES:
            continue
        text = read_text(root / relative)
        for label, pattern in FORBIDDEN_PATTERNS.items():
            require(not pattern.search(text), f"{label} found in {relative}")
        scanned += 1
    return scanned


def validate_evals(root: Path) -> int:
    data = json.loads(read_text(root / "evals" / "cases.json"))
    require(data.get("schema_version") == 1, "eval schema_version must be 1")
    cases = data.get("cases")
    require(isinstance(cases, list) and len(cases) == 24, "exactly 24 eval cases are required")
    ids: set[str] = set()
    prompts: set[str] = set()
    for case in cases:
        require(isinstance(case, dict), "each eval case must be an object")
        case_id = case.get("id")
        prompt = case.get("prompt")
        require(isinstance(case_id, str) and case_id, "eval case id is missing")
        require(case_id not in ids, f"duplicate eval id: {case_id}")
        require(isinstance(prompt, str) and prompt.strip(), f"prompt is missing for {case_id}")
        require(prompt not in prompts, f"duplicate eval prompt: {case_id}")
        require(case.get("class") in ALLOWED_CLASSES, f"invalid class for {case_id}")
        require(case.get("expected_mode") in ALLOWED_MODES, f"invalid expected mode for {case_id}")
        require(case.get("invocation") in ALLOWED_INVOCATIONS, f"invalid invocation for {case_id}")
        requirements = case.get("requirements")
        forbidden = case.get("forbidden")
        require(isinstance(requirements, list) and requirements, f"requirements missing for {case_id}")
        require(isinstance(forbidden, list) and forbidden, f"forbidden behavior missing for {case_id}")
        require(set(requirements) <= ALLOWED_REQUIREMENTS, f"unknown requirement for {case_id}")
        require(set(forbidden) <= ALLOWED_FORBIDDEN, f"unknown forbidden behavior for {case_id}")
        ids.add(case_id)
        prompts.add(prompt)
    require(sum(case["expected_mode"] == "Lite" for case in cases) == 6, "exactly six Lite cases are required")
    require(sum(case["expected_mode"] == "Standard" for case in cases) == 6, "exactly six Standard cases are required")
    require(sum(case["expected_mode"] == "High-impact" for case in cases) == 6, "exactly six High-impact cases are required")
    require(sum(case["expected_mode"] == "Boundary" for case in cases) == 6, "exactly six Boundary cases are required")
    require(sum(case["class"] == "boundary" for case in cases) == 6, "exactly six boundary cases are required")
    return len(cases)


def validate_originality(root: Path, files: set[str]) -> None:
    markers = (
        "AI_Agent高效使用课程书",
        "RESTORED_CONTEXT",
        "C:\\Users\\fengq\\",
        "/home/fengq/",
    )
    for relative in sorted(files):
        if relative in SCAN_EXCLUSIONS:
            continue
        if Path(relative).suffix.lower() not in TEXT_SUFFIXES:
            continue
        text = read_text(root / relative)
        for marker in markers:
            require(marker not in text, f"originality/source marker found in {relative}: {marker}")


def validate_licenses(root: Path) -> None:
    mapping = read_text(root / "LICENSE")
    cc_text = read_text(root / "LICENSES" / "CC-BY-4.0.txt")
    mit_text = read_text(root / "LICENSES" / "MIT.txt")
    require("CC BY 4.0" in mapping and "MIT" in mapping, "LICENSE does not map both licenses")
    require("Attribution 4.0 International" in cc_text and len(cc_text) > 10000, "CC BY 4.0 text is incomplete")
    require("Permission is hereby granted" in mit_text, "MIT text is incomplete")
    for relative in ("scripts/validate_public_package.py", "tests/test_validate_public_package.py"):
        require("SPDX-License-Identifier: MIT" in "\n".join(read_text(root / relative).splitlines()[:5]), f"missing SPDX header: {relative}")


def validate_readme(root: Path) -> None:
    readme = read_text(root / "README.md")
    required_commands = (
        "npx skills add sushuqiong/agent-task-reliability --list",
        "npx skills add sushuqiong/agent-task-reliability --skill agent-task-reliability -g -y",
    )
    for command in required_commands:
        require(command in readme, f"README is missing install command: {command}")
    require("README.zh-CN.md" in readme, "README does not link the Chinese version")


def validate_repository(root: Path = REPO_ROOT) -> dict[str, int]:
    root = root.resolve()
    files = relative_files(root)
    validate_required_files(root, files)
    skill_files, skill_lines = validate_skill(root)
    links = validate_markdown_links(root, files)
    scanned = validate_privacy(root, files)
    cases = validate_evals(root)
    recipes = validate_recipes(root)
    templates = validate_templates(root)
    validate_originality(root, files)
    validate_licenses(root)
    validate_readme(root)
    return {
        "repository_files": len(files),
        "skill_files": skill_files,
        "skill_lines": skill_lines,
        "markdown_links": links,
        "privacy_files": scanned,
        "eval_cases": cases,
        "recipes": recipes,
        "templates": templates,
    }


def main() -> int:
    try:
        result = validate_repository()
    except (OSError, UnicodeError, json.JSONDecodeError, ValidationError) as error:
        print(f"FAIL: {error}")
        return 1
    print(
        "PASS: "
        f"{result['repository_files']} repository files, "
        f"{result['skill_files']} skill files, "
        f"{result['skill_lines']} SKILL.md lines, "
        f"{result['eval_cases']} eval cases, "
        f"{result['recipes']} recipes, "
        f"{result['templates']} templates, "
        f"{result['markdown_links']} local links, "
        f"{result['privacy_files']} privacy-scanned files"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
