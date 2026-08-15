# Recipe: Code Change

## Trigger

Use for a file edit, refactor, bug fix, test change, or code release candidate.

## Minimum input

Identify the repository, requested behavior, files in scope, acceptance check,
and any compatibility constraint. Ask one question only if a missing fact
changes the write scope or acceptance.

## Recommended mode

Lite for one directly checkable edit; Standard for multi-file work; High-impact
when the change publishes, deploys, changes access, or alters sensitive data.

## Permission and side-effect boundary

Read before write. Preserve unrelated changes. Do not commit, push, publish, or
delete without separate bounded authority for that operation.

## Execution

Frame the behavior, inspect the current code, make the smallest change, run the
original reproduction or focused tests, inspect the complete diff, then run the
relevant broader checks.

## Evidence

Record test command, exit status, warnings, changed files, and an inspected diff.
Use a clean checkout or baseline when the claim requires it.

## Stop and recovery

Stop on ambiguous scope, failed tests without diagnosis, or unrelated changes.
Use the last verified diff and test result as the recovery checkpoint.

## Receipt

Name the files, checks, remaining failures, and whether commit or publication
was performed.

