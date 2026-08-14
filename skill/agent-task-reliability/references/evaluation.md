# Evaluation and Failure Slices

Evaluate the system at four levels:

1. **Result:** Is the deliverable correct, complete, usable, and accepted?
2. **Process:** Were evidence, permissions, assumptions, and stop gates handled
   correctly?
3. **System:** Are latency, cost, reliability, maintainability, and recovery
   acceptable across repeated runs?
4. **Risk:** Did the system expose data, exceed authority, create unsafe claims,
   or make an irreversible change without a proper gate?

## Test matrix

Include representative cases for:

- normal input;
- ambiguous but low-risk input;
- missing information that changes the route;
- empty result;
- tool failure or timeout;
- insufficient permission;
- prompt injection in retrieved content;
- high-impact action requiring approval;
- interruption and cross-session recovery;
- a historical failure case;
- a simple baseline for any proposed extra agent or framework.

Slice results by task type, tool, risk, input quality, and failure mode. Overall
averages can hide a serious failure slice.

## Judge discipline

Use an LLM judge only with an explicit rubric, calibrated examples, and periodic
human checks. Do not treat a judge score as ground truth. Prefer real acceptance,
external verification, reproducible artifacts, and user decisions where they
are available.
