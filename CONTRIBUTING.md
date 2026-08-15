# Contributing

Contributions should improve observable reliability without making simple tasks
heavier by default.

## Requirements

- Use original wording and cite public inspiration where appropriate.
- Do not copy third-party skill text, examples, diagrams, or private materials.
- Keep `SKILL.md` concise and move conditional detail into directly linked
  references.
- Add a recipe only when it names a distinct task shape, boundary, evidence
  requirement, recovery path, and receipt; do not add a chapter-like essay.
- Add or update a behavior case when changing a reliability rule.
- Preserve Lite mode for low-risk one-step work.
- Do not add credentials, personal information, local paths, telemetry, model
  lock-in, or mandatory network dependencies.
- Do not convert source manuscripts or third-party skills into public text.
- Run both local validation commands before opening a pull request.

```powershell
python scripts/validate_public_package.py
python -m unittest discover -s tests -v
```

Describe the behavior changed, the evidence used, and any remaining limitation.
