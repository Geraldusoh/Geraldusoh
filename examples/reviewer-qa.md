# Reviewer QA — synthetic case study

This independent demonstration uses invented outputs, not client data.

## Task
Prompt: Explain why seasons occur in two sentences.

A: Seasons occur because Earth's axis is tilted. As Earth orbits the Sun, each hemisphere receives different angles and durations of sunlight.
B: Seasons occur because Earth is closer to the Sun in summer and farther away in winter.

## Rubric
Score each dimension 0 (fails), 1 (partial), or 2 (meets).
| Dimension | A | B |
|---|---:|---:|
| Factual accuracy | 2 | 0 |
| Instruction adherence (two sentences) | 2 | 1 |
| Clarity | 2 | 2 |
| Total | 6 | 3 |

Preference: A. B contains a major causal error; clarity does not compensate for factual inaccuracy.

## Reviewer audit
Synthetic initial annotation: B accuracy = 2.
Correction: 0. Evidence: axial tilt, not orbital distance, explains the seasonal cycle.
Severity: major, because the central explanation is incorrect.
Reference: https://spaceplace.nasa.gov/seasons/en/

## Calibration protocol
Freeze rubric version; independently score a gold set; compare disagreements; distinguish rubric ambiguity, evidence gaps and threshold inconsistency; adjudicate; re-test before resuming. Monitor agreement and investigate drift rather than automatically changing labels.
