# Authorization and Replay

## Approval gate

For publish, send, delete, pay, deploy, access changes, or sensitive transfer,
record:

- exact target and operation;
- approving authority;
- scope, duration, and excluded targets;
- approval status and timestamp;
- rollback or recovery path;
- proof required after the action.

If any material field is missing, ask one highest-value question and stop at the
gate. Do not collect a questionnaire or infer authority from a general request.

## Replay gate

Before repeating an action that may have completed:

1. inspect the real local artifact and its identity;
2. query the external operation or destination read-only;
3. compare checksum, version, operation ID, or status marker;
4. mark the prior attempt complete, incomplete, failed, unknown, or blocked;
5. retry only with an idempotent operation and re-check the result.

Never repeat a payment, deletion, publish, send, migration, or deployment only
because the previous session ended or the tool timed out.

