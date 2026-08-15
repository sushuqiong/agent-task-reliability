# Acknowledgments and Originality Boundary

This repository uses original wording and implementation. Public projects were
reviewed only to understand reusable engineering patterns such as progressive
disclosure, explicit verification gates, persistent recovery state, open skill
discovery, privacy scans, and repeatable tests.

Projects reviewed during the v0.2.0 and v0.3.0 design audits:

- [Anthropic Agent Skills](https://github.com/anthropics/skills): standard skill
  packaging and progressive disclosure.
- [obra/superpowers](https://github.com/obra/superpowers): testable workflows and
  explicit verification before completion.
- [planning-with-files](https://github.com/OthmanAdi/planning-with-files):
  cross-session recovery and cross-agent packaging.
- [Addy's Agent Skills](https://github.com/addyosmani/agent-skills): lifecycle
  organization and production-oriented quality gates.
- [Scientific Agent Skills](https://github.com/K-Dense-AI/scientific-agent-skills):
  specification, security, and CI validation patterns.
- [open skills CLI](https://github.com/vercel-labs/skills): portable discovery
  and installation across agent environments.

The maintainer's public repositories also informed the privacy, originality,
preflight, and release hygiene used here:

- [med-research-ai-navigator](https://github.com/sushuqiong/med-research-ai-navigator)
- [ai-knowledge-writing-skill](https://github.com/sushuqiong/ai-knowledge-writing-skill)
- [oncobulk-research-copilot](https://github.com/sushuqiong/oncobulk-research-copilot)
- [ai-product-teardown-studio](https://github.com/sushuqiong/ai-product-teardown-studio)

No source skill text, private configuration, benchmark result, image, or example
from these projects is bundled in this repository. The v0.3.0 kernel and recipes
use new wording, interfaces, and examples rather than reproducing the reviewed
projects or the maintainer's background materials.
