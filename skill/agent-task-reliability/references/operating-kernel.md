# Operating Kernel

The kernel is a bounded control loop. It is deliberately smaller than a project
management framework and stronger than a tool checklist.

## Frame

Capture only facts that can change the route or acceptance:

- outcome and deliverable;
- audience and use;
- available inputs and authoritative evidence;
- scope, exclusions, privacy, and budget;
- observable acceptance checks;
- decisions reserved for the user.

For Lite work, one sentence can be enough. For Standard and High-impact work,
use the compact contract in `task-contract.md`.

## Gate

Classify risk before opening tools. Check target, authority, capability,
ambiguity, side effect, recovery, and evidence availability. The gate may choose
to proceed, ask one question, use a safe assumption, require approval, or stop.

The absence of a tool is not permission to invent a result. The presence of a
tool is not permission to use it.

## Act and Observe

Act on the smallest target that can satisfy the frame. Capture the full result:
exit status, warnings, changed artifacts, returned records, and external state.
Do not summarize away errors before classifying them.

## Reconcile

Before resuming or retrying, compare the checkpoint with the actual workspace,
artifact identity, and remote status. Mark each stage complete, incomplete,
failed, unknown, or blocked. Retry only an idempotent or explicitly authorized
operation.

## Close

Map every completion claim to an observable proof. Read the complete proof and
inspect the actual artifact or external destination. Report partial, blocked,
unverified, or no-access states when the evidence ceiling is reached.

Use the templates in `templates/` for repeatable receipts, evidence, approvals,
and checkpoints. They are formats, not runtime dependencies.

