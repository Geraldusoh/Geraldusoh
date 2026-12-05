# Presentation and spreadsheet QA

Independent synthetic review exercise.

| Artifact | Acceptance criterion | Example defect | Severity |
|---|---|---|---|
| Slide deck | Chart agrees with source table | 42 shown instead of 24 | Major |
| Slide deck | Text fits slide | Footer overlaps body | Minor if readable; major otherwise |
| Spreadsheet | Totals include every intended row | SUM excludes final row | Major |
| Spreadsheet | Inputs distinguishable from formulas | Formula overwritten with constant | Major |

## Review protocol
Check brief and source data, inspect formulas and visual layout, reconcile totals, record cell or slide evidence, classify severity, request correction and retest against original criteria. Do not claim a pass until all mandatory criteria are met.

## Example spreadsheet reconciliation
Inputs: 120, 80, 50. Expected total: 250. A formula summing only the first two rows returns 200, a discrepancy of 50. Correct the range and verify the recalculated total.
