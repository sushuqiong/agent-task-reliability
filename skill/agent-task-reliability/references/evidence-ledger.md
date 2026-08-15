# Evidence Ledger

Use an evidence ledger when a task has several claims, sources, tools, or
external states. Each claim gets its own row; do not let one successful command
stand in for unrelated claims.

## Required fields

| Field | Meaning |
| --- | --- |
| claim | Exact statement the agent may eventually make |
| source | Artifact, command, endpoint, or human authority |
| scope | What the source actually covered |
| coverage | Complete, partial, sampled, or unknown |
| freshness | When the evidence was observed |
| status | `verified`, `positive`, `negative`, `not-found`, `failed`, `no-access`, `unverified`, or `stale` |
| verification | Check used and result inspected |

## Rules

- A failed query is `failed`, not `negative`.
- A successful search over incomplete coverage is `not-found` or partial, not
  proof of absence.
- A remote result is not verified until the returned artifact or state is read.
- A model judgment may guide a check but is not evidence of the checked claim.
- Keep sensitive inputs out of the ledger; record a redacted identifier or
  access boundary instead.

Start from `templates/evidence-ledger.json` when a machine-readable shape is
useful, otherwise use a compact table.

