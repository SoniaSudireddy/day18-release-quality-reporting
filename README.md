# Day 18 – Defect Analysis & Release Quality Reporting

## Module
QA10 – Defect Analysis & Release Quality Reporting

## Objectives

- Understand the defect lifecycle.
- Create high-quality defect reports.
- Perform root cause analysis using the 5 Whys technique.
- Calculate software quality metrics.
- Generate defect Pareto charts.
- Analyse release readiness using test evidence from Days 13–17.
- Provide an evidence-based GO/NO-GO recommendation.

## Tools Used

Python, uv, VS Code, pandas, openpyxl, matplotlib, python-docx and GitHub.

## Project Results

| Metric | Result |
|---|---:|
| Evidence files collected | 36 |
| Reports inspected | 9 |
| Actual metrics evaluated | 23 |
| Passed metrics | 12 |
| Failed metrics | 11 |
| Regression executions | 175 |
| Observed flaky executions | 0 |
| Failed AI evaluation criteria | 9 |
| Simulated escaped defects | 4 |
| Simulated defect leakage | 10% |
| Simulated open critical defects | 2 |
| Knowledge assessment | 80% |

## Release Recommendation

**NO-GO**

AI evaluation failures and outstanding release risks must be addressed before release approval.

## Generated Deliverables

- Defect lifecycle report
- High-quality defect report
- Root cause analysis report
- Quality metrics spreadsheet
- Test summary report
- Consolidated evaluation metrics
- Defect Pareto charts
- Release readiness dashboard
- Final release readiness Word report
- Product owner presentation

## Execution

Install dependencies:

`uv sync`

Run the individual Python scripts using `uv run python filename.py`.

The final release readiness script requires locally collected evidence from Days 13–17.

## Data and Limitations

Actual evaluation results are separated from simulated defect scenarios. Raw previous-project evidence is excluded from the repository for privacy and security.

## Assessment

Knowledge assessment: 8/10 (80%) – PASS.