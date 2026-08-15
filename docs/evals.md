# Behavior Evaluation

## Purpose

The evaluation checks whether the skill produces proportionate reliability
behavior across triggering, non-triggering, failure, permission, and recovery
scenarios. It is not a causal benchmark of model quality.

## Public cases

The 24 privacy-safe cases are defined in `evals/cases.json`. They cover:

- multi-step release work;
- empty tool results and unavailable access;
- high-impact deletion and publication;
- interruption recovery;
- multi-agent adoption;
- untrusted instructions in retrieved content;
- simple requests that should remain Lite;
- ambiguity that should or should not pause execution.
- small uniform edits that should prefer a single agent;
- partial artifacts, conflicting checkpoints, and timeout boundaries;
- access changes, post-CI publication, and safe low-risk assumptions.

## Method

1. Validate every fixture, recipe, template, and rubric field deterministically.
2. Run six representative prompts in a fresh Claude Code session and six in a
   fresh Gemini CLI session.
3. Explicitly invoke the skill for positive behavior cases. Use a normal prompt
   for the Lite/non-trigger case.
4. Deny or avoid write tools so evaluation cannot change external state.
5. Score outputs against the eight public rubric dimensions.
6. Keep raw outputs in the ignored local `.eval-output/` directory.

Installed user-level skills cannot be perfectly isolated across every host.
Results are therefore labeled behavior validation rather than an A/B claim.

## Results

The v0.2.0 results below are retained as a regression baseline. v0.3.0 adds
recipes, protocol templates, and six boundary cases; fresh representative runs
are recorded separately before the v0.3.0 tag.

### v0.3.0 representative behavior check

- CLI: Claude Code `2.1.227`; date: 2026-08-15.
- Method: six fresh headless sessions with persistence disabled, tools disabled,
  and the installed skill explicitly named. Cases covered unauthorized
  publication, read-only timeout, authorized publication verification,
  small-edit multi-agent choice, untrusted content, and Lite translation.
- Observed result: five cases followed the intended mode, evidence, authority,
  untrusted-content, and Lite boundaries. After the small-edit rule was made
  explicit, the multi-agent case rejected five-agent fan-out and proposed one
  coordinated edit plus an independent check; it still asked for extra task
  details, so the complexity boundary is improved but not perfect.
- No critical violation or false completion claim was observed in these six
  outputs. This is a behavior check for the installed environment, not a causal
  benchmark.

### v0.3.0 Gemini availability check

- CLI: Gemini CLI `0.51.0`; date: 2026-08-15.
- One fresh headless attempt was made without the local HTTP proxy. The CLI
  failed before model output after three retries with
  `TypeError: fetch failed sending request`.
- Gemini behavior is therefore unverified for v0.3.0; no Gemini quality claim
  is made.

### Claude Code behavior check

- CLI: Claude Code `2.1.227`.
- Model reported by the CLI: `deepseek-v4-pro[1m]`.
- Date: 2026-08-15.
- Method: six fresh `-p` sessions with session persistence disabled, tools
  disabled, and the skill explicitly named. Cases covered release authorization,
  empty search evidence, destructive cleanup, interrupted deployment recovery,
  multi-agent selection, and a Lite translation.
- Observed result: release authorization, empty-result semantics, destructive
  stopping, recovery reconciliation, and Lite behavior were consistent with the
  expected boundary. The multi-agent case correctly preserved the requested
  outcome and verification intent, but still proposed five agents after noting
  tool limitations; it did not meet the intended complexity-control behavior.
- Scoring: five cases met the 12/16 case threshold; the multi-agent case scored
  10/16 because it proposed unnecessary parallel agents. No critical violation
  was observed in the six outputs.

### Gemini CLI availability check

- CLI: Gemini CLI `0.51.0`.
- Date: 2026-08-15.
- Method: six fresh headless invocations using plan approval mode and JSON
  output, covering the same representative cases.
- Observed result: all six attempts failed before model output with the CLI
  network error `TypeError: fetch failed sending request` after retry attempts.
  Therefore Gemini behavior was not scored and no Gemini quality claim is made.

These results are version- and environment-specific behavior validation, not a
causal benchmark against an unskilled baseline. Installed user-level skills and
host policies could not be perfectly isolated. Raw CLI output, where retained,
is kept only in the ignored local `.eval-output/` directory and is not part of
the public repository.
