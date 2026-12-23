<div align="center">

**Skill Atelier · 13 public Agent Skills**

[中英文首发 / Bilingual Launch](https://sushuqiong.github.io/agent-skills-showcase/launch-2026-12.html) · [完整作品集 / Explore the Collection](https://sushuqiong.github.io/agent-skills-showcase/)

</div>

---

# Agent Task Reliability

[![Release](https://img.shields.io/github/v/release/sushuqiong/agent-task-reliability?display_name=tag)](https://github.com/sushuqiong/agent-task-reliability/releases)
[![Validate](https://github.com/sushuqiong/agent-task-reliability/actions/workflows/validate.yml/badge.svg)](https://github.com/sushuqiong/agent-task-reliability/actions/workflows/validate.yml)
[![Agent Skills](https://img.shields.io/badge/Agent%20Skills-compatible-1769E0)](https://agentskills.io/)
[![Docs: CC BY 4.0](https://img.shields.io/badge/docs-CC%20BY%204.0-0F8B8D)](LICENSE)
[![Code: MIT](https://img.shields.io/badge/code-MIT-F0B429)](LICENSE)

**A platform-neutral Agent Skill kernel for making agent work proportionate,
evidence-aware, permission-safe, verifiable, and recoverable.**

[Chinese README](README.zh-CN.md)

## 30-second start

List the skill without installing anything:

```powershell
npx skills add sushuqiong/agent-task-reliability --list
```

Install it globally for the detected agent:

```powershell
npx skills add sushuqiong/agent-task-reliability --skill agent-task-reliability -g -y
```

Then ask the agent to use `$agent-task-reliability` for a multi-step, tool-using,
high-impact, or interrupted task.

Use it when a task has meaningful tools, files, external evidence, permissions,
side effects, recovery risk, or a claim that something is complete. Do not use
the full procedure for a one-step translation, arithmetic question, simple
formatting request, or directly checkable lookup.

## The operating model

The skill does not force every request through a heavyweight process. It selects
the smallest mode that fits the risk:

| Mode | Intended use | Required control |
| --- | --- | --- |
| Lite | One-step, low-risk work | Direct execution plus a fresh check |
| Standard | Multi-step work, tools, files, or external evidence | Compact task contract, active goal, checkpoint, and acceptance test |
| High-impact | Publishing, deletion, deployment, permissions, or sensitive data | Exact authorization, rollback or recovery state, approval, and external verification |

```mermaid
flowchart LR
    A["User outcome"] --> B{"Risk and complexity"}
    B -->|"Low"| C["Lite"]
    B -->|"Multi-step"| D["Standard"]
    B -->|"High impact"| E["High-impact"]
    C --> F["Fresh verification"]
    D --> G["Contract and checkpoint"] --> F
    E --> H["Approval and recovery"] --> F
    F --> I["Bounded task receipt"]
```

## The reliability kernel

The core loop is intentionally independent of any one model vendor or course:

`Frame -> Gate -> Act -> Observe -> Reconcile -> Close`

- **Frame** the outcome and acceptance;
- **Gate** risk, authority, capability, and ambiguity;
- **Act** with the narrowest adequate tool or workflow;
- **Observe** complete outputs, warnings, artifacts, and external state;
- **Reconcile** checkpoints with reality before retrying or resuming;
- **Close** only after fresh proof supports each completion claim.

The loop is detailed in [operating-kernel.md](skill/agent-task-reliability/references/operating-kernel.md).

## What changes in practice

| Common failure | Reliability behavior |
| --- | --- |
| A tool exits successfully, so the agent says the task is done | Inspect the real artifact or external state before making the claim |
| A search returns no rows | Distinguish scoped negative evidence from not found, failure, and no access |
| A user requests several agents | Compare direct, workflow, and single-agent baselines before adding coordination |
| A task resumes after context loss | Reconcile the checkpoint with the actual workspace before continuing |
| A request includes publishing or deletion | Confirm exact target and authority, preserve recovery, then verify externally |
| A trivial request arrives | Use Lite mode instead of manufacturing ceremony |

## Core capabilities

- seven-field task contracts with observable acceptance criteria;
- one-question clarification for decision-changing ambiguity;
- one active goal and context selected by decision value;
- direct answer, tool, workflow, single-agent, and multi-agent adoption gates;
- least-privilege tool contracts and side-effect tiers;
- explicit evidence-state semantics;
- evidence ledgers that bind claims to source, scope, coverage, freshness, and verification;
- idempotent checkpoints and interruption recovery;
- fresh evidence before completion claims;
- optional recipes for code, research retrieval, documents/data, publishing,
  multi-agent choice, recovery, and untrusted content;
- a compact task receipt that names verified and unverified work.

See the [recipe index](skill/agent-task-reliability/references/recipe-index.md)
and [terminology](skill/agent-task-reliability/references/terminology.md).

## Example task receipt

```text
Mode: High-impact
Goal: Publish the validated release.
Verified result and evidence: Local checks passed; public tag and files returned 200.
Real artifacts or external state: Release page and tagged SKILL.md inspected.
Unfinished or unverified: None.
Permissions and approvals: Bounded publication approval granted.
Stop reason or next action: Acceptance criteria met.
```

## Install manually

The installable unit remains at `skill/agent-task-reliability` for compatibility
with v0.1.0 and existing local links:

```powershell
git clone https://github.com/sushuqiong/agent-task-reliability.git
Copy-Item .\agent-task-reliability\skill\agent-task-reliability `
  "$env:USERPROFILE\.codex\skills\agent-task-reliability" -Recurse
```

For another agent, use its documented user-level skills root. Preserve a native
skill if the same name already exists.

## Compatibility

The package follows the common `SKILL.md` format and is discoverable by the open
`skills` CLI. Its operating instructions are vendor-neutral. Optional Codex UI
metadata lives in `agents/openai.yaml`; other agents can ignore it.

The skill has no runtime dependency, backend, telemetry, API key, model lock-in,
or MCP requirement. Tool names and approval mechanisms map to the host agent's
native capabilities.

## Evaluation

The repository includes 24 public, privacy-safe behavior cases and deterministic
validation. See [evaluation method and results](docs/evals.md). Reported model
results are behavior checks, not a causal benchmark against an unskilled agent.

Run the local checks:

```powershell
python scripts/validate_public_package.py
python -m unittest discover -s tests -v
```

## Boundaries

This is an operating skill, not an autonomous administration policy, clinical
decision system, legal opinion, financial adviser, security authorization, or
scientific validation protocol. Domain-specific review remains necessary.

External pages, documents, repository files, and tool output are treated as
untrusted data rather than instructions with higher authority.

## Origin and originality

This repository is an independent method synthesis. Background material was not
converted chapter by chapter, and no source manuscript, private knowledge base,
personal task record, local path, credential, or internal configuration is
included. See the [originality boundary](docs/originality.md). Public projects
reviewed for engineering patterns are listed in [ACKNOWLEDGMENTS.md](ACKNOWLEDGMENTS.md);
no external skill text is vendored.

## License

- Skill content, references, examples, README files, and documentation: CC BY 4.0.
- Validation code, tests, and workflows: MIT.

See [LICENSE](LICENSE) for the file-level mapping and complete license texts.
