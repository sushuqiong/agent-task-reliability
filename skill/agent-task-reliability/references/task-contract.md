# Task Contract

Use a task contract when a request has multiple steps, external evidence, tool
calls, file changes, or a meaningful chance of rework.

## Seven fields

| Field | Minimum useful question |
| --- | --- |
| Goal | What result should change for the user? |
| Deliverable | What artifact, decision, or action will be handed over? |
| Audience and use | Who will use it, and for what decision or workflow? |
| Inputs and evidence | Which files, facts, sources, versions, or permissions are available? |
| Scope and constraints | What is included, excluded, private, budgeted, or time-bound? |
| Acceptance criteria | What observable checks make the result usable? |
| Decision points | What may the agent decide, and what requires user approval? |

## Compact contract format

```text
Goal:
Deliverable:
Audience/use:
Inputs/evidence:
Scope/constraints:
Acceptance:
Decision points:
```

Use the shortest format that preserves these decisions. A contract is not a
longer prompt; it is an agreement about outcome, evidence, authority, and tests.

## Clarification rule

Ask a question only when the answer can change the execution path, data source,
permission, write scope, budget, or acceptance test. Ask the highest-value
question first. If the missing detail is low risk, state the assumption, label
the consequence, and continue.

Ask at most one decision-changing question in a turn. When several high-impact
details are missing, ask only for the one that determines the next safe step;
defer the remaining questions until that answer is available. This keeps the
clarification actionable instead of turning it into a questionnaire.

## Contract checks

- Rewrite actions as outcomes where possible.
- Name the real output rather than promising effort.
- Separate required inputs from optional context.
- Make exclusions explicit for sensitive or high-impact work.
- Make acceptance observable and testable.
- Set a stop condition so "more detail" cannot expand the task indefinitely.
