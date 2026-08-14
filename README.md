# Agent Task Reliability

An open, platform-neutral Agent Skill for turning multi-step AI work into
bounded, evidence-aware, permission-safe, testable, and recoverable tasks.

## What it does

The skill helps an agent:

- turn a request into a seven-field task contract;
- ask only questions that change the execution path;
- keep one active goal and a minimal context packet;
- choose a direct answer, tool, workflow, single agent, or multi-agent design;
- control side effects and approval gates;
- distinguish empty results, missing results, failures, and access limits;
- verify real artifacts instead of trusting completion messages;
- checkpoint, retry safely, and recover after interruption;
- evaluate results, process, system cost, and risk.

## What it is not

This is an operating skill, not an autonomous administration policy, clinical
decision system, legal opinion, financial adviser, or scientific validation
protocol. Domain-specific review remains necessary.

## Install

The installable skill is in `skill/agent-task-reliability`. Copy that directory
into the user-level skills directory supported by the agent. For example:

```powershell
git clone https://github.com/sushuqiong/agent-task-reliability.git
Copy-Item .\agent-task-reliability\skill\agent-task-reliability `
  "$env:USERPROFILE\.codex\skills\agent-task-reliability" -Recurse
```

For another agent, use its documented user-level skills root. Do not overwrite a
native skill with the same name. The skill has no runtime dependency, API key,
MCP server, backend, telemetry, or network requirement.

## Progressive disclosure

`SKILL.md` contains the short operating procedure. Load only the relevant file
under `references/` for contracts, context, workflow choice, tools and evidence,
recovery, evaluation, or templates. The examples are behavioral patterns, not
mandatory scripts.

## Compatibility

The package uses the common `SKILL.md` directory format. Vendor-specific UI
metadata is limited to `agents/openai.yaml`; agents that do not use it can ignore
the file. The workflow is tool-neutral and maps approval, file, search, and
verification actions to the host agent's native capabilities.

## Origin and privacy

This repository is an original method synthesis based on a course manuscript
provided by the maintainer. The source manuscript, private knowledge bases,
personal task records, local paths, credentials, and internal configurations are
not included.

## License

Original documentation is released under [CC BY 4.0](LICENSE). Attribution is
required for redistribution and adaptation.
