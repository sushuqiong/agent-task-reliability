# Recipe: Interrupted Recovery

## Trigger

Use when a task resumes after context loss, timeout, crash, handoff, or an
uncertain prior action.

## Minimum input

Find the checkpoint, active goal, real workspace, artifact identity, and remote
operation status. Chat memory alone is insufficient.

## Recommended mode

Standard for reversible work; High-impact for publish, send, delete, payment,
deployment, migration, or access changes.

## Permission and side-effect boundary

Read and reconcile before mutating. Do not repeat an operation that may have
completed without external proof.

## Execution

Reopen the workspace and target, inspect artifacts and status, reconcile each
checkpoint stage, resume from the first unverified step, and update the state.

## Evidence

Record complete, incomplete, failed, unknown, and blocked stages separately.
Use stable IDs, hashes, versions, or status markers where available.

## Stop and recovery

Stop when the real state cannot be verified or the retry is not idempotent.
Escalate with a bounded question or use the rollback path.

## Receipt

Name the recovered state, checked artifacts, resumed step, unverified boundary,
and next action.

