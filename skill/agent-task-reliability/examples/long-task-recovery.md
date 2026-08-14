# Example: Long Task Recovery

## Request

"Prepare a release, run the checks, publish it, and continue after a restart if
needed."

## Reliable handling

- Separate preparation, validation, approval, publication, and post-release
  verification.
- Store a checkpoint containing the active goal, commit or artifact identity,
  checks, approval, and next action.
- Before retrying after a restart, inspect the repository and release status.
- Do not publish again if the original release already exists; reconcile it.
- Report a live release only after opening the public target and checking the
  expected files.
