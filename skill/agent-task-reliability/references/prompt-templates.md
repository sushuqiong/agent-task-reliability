# Prompt Templates

These are starting forms. Adapt them to the task instead of filling every field
mechanically.

## Quick contract

```text
Goal: [result to change]
Deliverable: [artifact, decision, or action]
Audience/use: [who will use it and why]
Inputs/evidence: [files, sources, versions, permissions]
Scope/constraints: [included, excluded, private, budget]
Acceptance: [observable checks]
Decision points: [agent may decide / user must approve]
```

## Long task

```text
Primary goal: [G1]
Supporting goals: [G2/G3, if needed]
Active goal: [one goal]
Checkpoint after: [stage]
Required artifact: [path or external target]
Stop when: [acceptance or blocker]
Recovery source: [checkpoint, manifest, log, or artifact]
```

## Tool failure

```text
The tool returned: [exact status]
Observed evidence: [what was inspected]
State classification: positive / negative / not found / failed / no access
Safe next step: [retry, alternate read-only query, ask, or stop]
Side effect risk: [none / reversible / high-impact]
```

## Adoption comparison

```text
Problem observed: [specific failure or bottleneck]
Baseline: [direct answer, script, workflow, or single agent]
Candidate: [new agent, framework, or orchestration]
Expected metric: [quality, time, cost, reliability, or risk]
Added costs: [tokens, latency, maintenance, permissions]
Test cases: [representative cases]
Decision: adopt / defer / reject
```

## Task receipt

```text
Mode: Lite / Standard / High-impact
Goal: [outcome]
Verified result and evidence: [fresh checks and observed result]
Real artifacts or external state: [what was reopened or inspected]
Unfinished or unverified: [bounded gaps]
Permissions and approvals: [used, granted, or still required]
Stop reason or next action: [why work stopped]
```
