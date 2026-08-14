# Example: Tool Failure

## Request

"Search the repository for the migration record and summarize its status."

## Reliable handling

1. Define the repository and search scope.
2. If the search returns zero matches, classify the result as "not found" unless
   the complete scope and index are known.
3. If the command times out or the repository cannot be read, classify it as
   "failed" or "no access" rather than "not found".
4. Report the exact coverage and offer one safe next step.
5. Do not claim that no migration exists from an incomplete search.
