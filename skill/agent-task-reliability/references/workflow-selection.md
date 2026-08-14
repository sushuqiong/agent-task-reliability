# Workflow Selection and Adoption Gate

Choose the least complex form that can meet the acceptance criteria.

| Signal | Start with | Escalate when |
| --- | --- | --- |
| One-step, no external facts, no side effect | Direct answer | A real artifact or verification is required |
| Stable steps and fixed inputs | Deterministic script or workflow | Environment feedback changes the next step |
| External facts need traceability | Controlled retrieval | Dynamic comparison or repeated tool use is needed |
| Dynamic path with one responsible operator | Single agent with controlled tools | Responsibilities or permissions must be separated |
| Independent subtasks or independent rebuttal | Multi-agent candidate | A baseline shows measurable net benefit |
| Long-running work with approvals and recovery | Stateful harness or checkpointed process | Persistence, concurrency, or operational requirements justify it |

## Adoption gate

Before adding an agent, framework, or orchestration layer, define:

- the failure or bottleneck it addresses;
- the simple baseline;
- the metric that should improve;
- added token, latency, maintenance, permission, and failure costs;
- the rollback or removal path.

Adopt the more complex form only if repeated representative cases show a
positive net result. "More components" and "more autonomy" are not success
criteria.

## Multi-agent boundary

Use multiple agents only when roles require genuinely different tools,
permissions, expertise, independent evidence, or parallel work. Keep one agent
orchestrator accountable for the final contract and acceptance decision. Avoid
parallelizing dependent steps, duplicating the same judgment, or creating agents
whose outputs cannot be independently evaluated.

For a small uniform change, such as renaming one key across a few files, prefer
one agent or a deterministic script plus an independent check. Do not honor a
requested agent count mechanically. First state the simpler baseline, then add
agents only if a measured bottleneck or a genuinely separable responsibility
justifies the added latency, permissions, and coordination failure modes.
