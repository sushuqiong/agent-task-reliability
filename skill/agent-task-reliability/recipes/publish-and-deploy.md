# Recipe: Publish and Deploy

## Trigger

Use for commits to a public repository, package release, deployment, public
site update, external synchronization, or any action that changes remote state.

## Minimum input

Confirm exact artifact, destination, version, authority, approval boundary,
rollback path, and external acceptance check.

## Recommended mode

High-impact.

## Permission and side-effect boundary

Local validation does not authorize publication. Do not expose credentials,
private paths, ignored files, or unreviewed changes.

## Execution

Freeze and fingerprint the candidate, run local checks, obtain bounded approval,
perform the official publish action, then inspect the public endpoint, tag,
artifact, or service state independently.

## Evidence

Require approval record, publish job result, public retrieval, expected version,
and content or checksum match. Record warnings and unavailable checks.

## Stop and recovery

Stop before publish when approval or target is missing. After timeout, reconcile
the remote state before repeating the action. Use the documented rollback path.

## Receipt

Distinguish local candidate, pushed, published, publicly retrievable, and
verified states. Never collapse them into "done."
