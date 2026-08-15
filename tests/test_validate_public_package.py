# SPDX-License-Identifier: MIT
"""Failure-injection tests for the public package validator."""

from __future__ import annotations

import importlib.util
import shutil
import tempfile
import unittest
from pathlib import Path


REPO_ROOT = Path(__file__).resolve().parents[1]
VALIDATOR_PATH = REPO_ROOT / "scripts" / "validate_public_package.py"
SPEC = importlib.util.spec_from_file_location("validate_public_package", VALIDATOR_PATH)
assert SPEC and SPEC.loader
VALIDATOR = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(VALIDATOR)


class ValidatorTests(unittest.TestCase):
    def setUp(self) -> None:
        self.tempdir = tempfile.TemporaryDirectory()
        self.copy = Path(self.tempdir.name) / "repo"
        shutil.copytree(
            REPO_ROOT,
            self.copy,
            ignore=shutil.ignore_patterns(".git", ".eval-output", "__pycache__", ".pytest_cache"),
        )

    def tearDown(self) -> None:
        self.tempdir.cleanup()

    def test_valid_repository_passes(self) -> None:
        result = VALIDATOR.validate_repository(self.copy)
        self.assertEqual(result["eval_cases"], 24)
        self.assertEqual(result["recipes"], 7)
        self.assertEqual(result["templates"], 4)
        self.assertGreaterEqual(result["skill_files"], 30)

    def test_missing_required_file_fails(self) -> None:
        (self.copy / "skill" / "agent-task-reliability" / "references" / "verification-gate.md").unlink()
        with self.assertRaisesRegex(VALIDATOR.ValidationError, "missing skill files"):
            VALIDATOR.validate_repository(self.copy)

    def test_invalid_frontmatter_fails(self) -> None:
        skill = self.copy / "skill" / "agent-task-reliability" / "SKILL.md"
        text = skill.read_text(encoding="utf-8").replace(
            "name: agent-task-reliability", "name: Invalid Name", 1
        )
        skill.write_text(text, encoding="utf-8")
        with self.assertRaisesRegex(VALIDATOR.ValidationError, "frontmatter name"):
            VALIDATOR.validate_repository(self.copy)

    def test_broken_markdown_link_fails(self) -> None:
        readme = self.copy / "README.md"
        readme.write_text(
            readme.read_text(encoding="utf-8") + "\n[Broken](missing-document.md)\n",
            encoding="utf-8",
        )
        with self.assertRaisesRegex(VALIDATOR.ValidationError, "broken Markdown link"):
            VALIDATOR.validate_repository(self.copy)

    def test_sensitive_local_path_fails(self) -> None:
        readme = self.copy / "README.md"
        fake_path = "C:" + "\\" + "Users" + "\\" + "private-user" + "\\" + "secret.txt"
        readme.write_text(
            readme.read_text(encoding="utf-8") + f"\nPrivate artifact: {fake_path}\n",
            encoding="utf-8",
        )
        with self.assertRaisesRegex(VALIDATOR.ValidationError, "Windows user path"):
            VALIDATOR.validate_repository(self.copy)

    def test_invalid_evidence_status_fails(self) -> None:
        ledger = self.copy / "skill" / "agent-task-reliability" / "templates" / "evidence-ledger.json"
        text = ledger.read_text(encoding="utf-8").replace('"status": "verified"', '"status": "invented"', 1)
        ledger.write_text(text, encoding="utf-8")
        with self.assertRaisesRegex(VALIDATOR.ValidationError, "evidence ledger status"):
            VALIDATOR.validate_repository(self.copy)

    def test_recipe_heading_failure(self) -> None:
        recipe = self.copy / "skill" / "agent-task-reliability" / "recipes" / "code-change.md"
        recipe.write_text(recipe.read_text(encoding="utf-8").replace("## Evidence", "## Notes", 1), encoding="utf-8")
        with self.assertRaisesRegex(VALIDATOR.ValidationError, "recipe heading missing"):
            VALIDATOR.validate_repository(self.copy)

    def test_originality_marker_fails(self) -> None:
        readme = self.copy / "README.md"
        readme.write_text(readme.read_text(encoding="utf-8") + "\nAI_Agent高效使用课程书\n", encoding="utf-8")
        with self.assertRaisesRegex(VALIDATOR.ValidationError, "originality/source marker"):
            VALIDATOR.validate_repository(self.copy)


if __name__ == "__main__":
    unittest.main()
