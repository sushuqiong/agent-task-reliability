# Goal Review and Context ROI

## Goal review

At task start, preserve the original purpose and organize it into a small set of
goals only when that improves execution. Use at most three goal labels:

```text
G1: primary outcome | acceptance | stop condition | dependencies | budget
G2: supporting outcome | acceptance | stop condition | dependencies | budget
G3: optional outcome | acceptance | stop condition | dependencies | budget
Active goal: one label only
```

Do not let the agent replace the user's research question, business decision,
publication target, or scope with an easier proxy. Surface a proposed change
before adopting it.

## Active-goal discipline

- Assemble context for the active goal only.
- Keep completed goals read-only unless a new dependency is discovered.
- Mark blocked, deferred, failed, and complete separately.
- Re-plan remaining work after a failure; do not silently widen authority.
- Stop optional goals when the primary acceptance criteria are met or the budget
  is exhausted.

## Context-ROI heuristic

Rank a context item by:

```text
context value = decision relevance * decision impact * freshness * verifiability
                - token cost - conflict risk - exposure risk
```

This is a prioritization heuristic, not a scientific metric. Prefer a small,
versioned context packet over an entire history or knowledge base. Record source
identity and revision when a claim depends on changing information.

## Context assembly

1. Start from the contract and active goal.
2. Load required constraints and authoritative evidence.
3. Add only context that can change a decision or prevent a known failure.
4. Compress repeated background while retaining dates, versions, assumptions,
   contradictions, and missing evidence.
5. Remove secrets, identifiers, irrelevant history, and speculative instructions.
6. Re-check that the packet still fits the task budget and does not conflict with
   higher-priority instructions.
