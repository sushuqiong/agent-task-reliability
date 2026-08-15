# State, Checkpoints, and Recovery

## Checkpoint contents

Write a checkpoint after each meaningful stage of a long or side-effectful task:

```text
Task and active goal:
Contract version:
Completed and verified:
Real artifacts and locations:
Decisions and assumptions:
Conflicts and failures:
Permissions and approvals:
Known limitations:
Next action:
Acceptance still outstanding:
```

Record facts that another agent can verify. Do not use a conversational summary
as the only source of state.

## Idempotency

Before retrying, determine whether the prior action completed. Prefer stable
operation IDs, content hashes, temporary targets, upserts, and read-before-write
checks. Do not blindly repeat a publish, send, delete, payment, or migration
operation.

## Recovery protocol

1. Reopen the workspace, service, or external target.
2. Inspect the real artifacts and operation status.
3. Reconcile the checkpoint with observed state.
4. Mark each step complete, incomplete, failed, unknown, stale, or blocked.
5. Rebuild context for the active goal only.
6. Resume from the first unverified step, or roll back if the contract requires
   a clean state.
7. Re-run acceptance checks and update the checkpoint.

If the real state cannot be verified, stop at the boundary and report the
uncertainty rather than claiming completion.
