# Verification Gate

Use this gate immediately before claiming that work is complete, fixed,
published, deployed, accessible, safe, or passing.

## Proof sequence

For each acceptance claim:

1. Name the observable result that would prove the claim.
2. Choose the command, inspection, request, or external view that tests it.
3. Run the full check against the current artifact or state.
4. Read the complete output, exit status, failure count, and relevant warnings.
5. Inspect the real artifact or external target when the claim concerns one.
6. Compare the observed result with the acceptance criterion.
7. Report success, partial success, failure, no access, or unverified status.

Fresh evidence must come after the latest material change. A previous passing
run does not verify the current state.

## Claim-to-proof map

| Claim | Useful proof | Not sufficient |
| --- | --- | --- |
| Tests pass | Full current test run with zero failures | A linter, an older run, or expected behavior |
| Bug fixed | Original reproduction plus a regression check | A code change or a successful build alone |
| File created | Reopen the file and validate required content | A write tool success message |
| Release published | Public release endpoint, correct tag, and expected assets | A local tag or push output alone |
| Service works | Health plus the requested user workflow | A running process or open port alone |
| Agent completed | Independent artifact and acceptance inspection | The agent's completion statement |
| Requirement met | Requirement-by-requirement evidence | A general test suite with unknown coverage |

## Partial and blocked results

- State exactly which checks passed and which did not run.
- Preserve warnings that can change interpretation.
- Do not convert a timeout, permission error, unavailable service, or incomplete
  search into a negative result.
- Stop before a high-impact retry when the previous action may already have
  completed; reconcile the external state first.

## Completion language

Use categorical language only when the evidence is categorical. Otherwise use
bounded language such as "verified for these cases", "not verified externally",
or "blocked before publication" and name the missing check.
