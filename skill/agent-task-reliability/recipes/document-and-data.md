# Recipe: Document and Data

## Trigger

Use for document conversion, spreadsheet work, structured-data transformation,
batch extraction, or report generation.

## Minimum input

Identify source files, output format, preservation rules, privacy boundaries,
and observable quality checks.

## Recommended mode

Standard for transformations; High-impact when files are public, sensitive,
regulated, or sent to an external destination.

## Permission and side-effect boundary

Keep source files unchanged unless explicitly authorized. Write outputs to a
bounded location, exclude hidden metadata and credentials, and avoid bulk
transmission by default.

## Execution

Inspect source structure, choose a deterministic transformation, create an
output, reopen it with an independent reader, and compare required content and
format properties.

## Evidence

Record file counts, required fields, parse results, visual or structural checks,
and privacy scan results. A generated file is not proof until reopened.

## Stop and recovery

Stop on unreadable or ambiguous source structure. Preserve the source hash,
output identity, and validation result before retrying.

## Receipt

Name source scope, actual outputs, preservation checks, privacy status, and any
unreadable or omitted content.

