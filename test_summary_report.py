
import csv
import json
from pathlib import Path
from docx import Document
from docx.shared import Pt, RGBColor

print("=" * 80)
print("DAY 18 - TEST SUMMARY AND RELEASE READINESS REPORT")
print("=" * 80)

reports = Path("reports")

# Read metrics generated in Task 5
with open(
    reports / "quality_metrics.csv",
    encoding="utf-8"
) as file:
    metrics = list(csv.DictReader(file))

# Read simulated defects from Task 4
with open(
    reports / "root_cause_analysis.json",
    encoding="utf-8"
) as file:
    defects = json.load(file)

# Training assumption: both defects remain unresolved
open_critical = sum(
    defect["Severity"] == "Critical"
    for defect in defects
)

passed_metrics = sum(
    metric["Status"] == "PASS"
    for metric in metrics
)

failed_metrics = len(metrics) - passed_metrics

decision = (
    "GO"
    if failed_metrics == 0 and open_critical == 0
    else "NO-GO"
)

print("\nDATA SOURCE: SIMULATED TRAINING SCENARIO")

print("\nRELEASE QUALITY METRICS")
print("-" * 80)

for metric in metrics:
    print(
        f"{metric['Metric']:<25}"
        f"{float(metric['Actual']):>10.2f}"
        f"{metric['Status']:>12}"
    )

print("\nOPEN DEFECTS")
print("-" * 80)

for defect in defects:
    print(f"Defect ID: {defect['Defect ID']}")
    print(f"Title: {defect['Title']}")
    print(f"Severity: {defect['Severity']}")
    print("Status: Open (training assumption)")
    print(f"Owner: {defect['Owner']}")
    print()

risks = [
    "Authentication failure prevents users from logging in.",
    "Restricted information may be exposed by the AI chatbot.",
    "Test pass rate is below the release target.",
    "Defect leakage exceeds the acceptable threshold.",
    "Flaky tests reduce confidence in regression results."
]

actions = [
    "Resolve both critical defects.",
    "Validate deployment configuration.",
    "Enforce server-side authorization.",
    "Execute functional and security regression tests.",
    "Investigate flaky tests and recalculate quality metrics."
]

print("RELEASE RISKS")
print("-" * 80)

for index, risk in enumerate(risks, start=1):
    print(f"{index}. {risk}")

print("\nRECOMMENDED ACTIONS")
print("-" * 80)

for index, action in enumerate(actions, start=1):
    print(f"{index}. {action}")

print("\nRELEASE READINESS SUMMARY")
print("-" * 80)

print(f"Total Quality Metrics: {len(metrics)}")
print(f"Passed Metrics: {passed_metrics}")
print(f"Failed Metrics: {failed_metrics}")
print(f"Open Critical Defects: {open_critical}")
print(f"Release Decision: {decision}")

reason = (
    "All release criteria satisfied."
    if decision == "GO"
    else "Release criteria not satisfied. "
         "Resolve outstanding risks and retest before release."
)

print(f"Decision Reason: {reason}")

# Generate JSON report
summary = {
    "data_source": "Simulated training scenario",
    "total_metrics": len(metrics),
    "passed_metrics": passed_metrics,
    "failed_metrics": failed_metrics,
    "open_critical_defects": open_critical,
    "defect_status_assumption": "Both RCA defects remain open",
    "release_decision": decision,
    "decision_reason": reason,
    "metrics": metrics,
    "risks": risks,
    "recommended_actions": actions
}

with open(
    reports / "test_summary_report.json",
    "w",
    encoding="utf-8"
) as file:
    json.dump(summary, file, indent=4)

# Generate Word report
doc = Document()

for style_name in [
    "Normal",
    "Title",
    "Heading 1",
    "Heading 2",
    "List Bullet"
]:
    style = doc.styles[style_name]
    style.font.name = "Calibri"
    style.font.color.rgb = RGBColor(0, 0, 0)
    style.font.size = Pt(10)

doc.styles["Title"].font.size = Pt(16)
doc.styles["Heading 1"].font.size = Pt(12)

doc.add_heading(
    "Day 18 - Test Summary Report",
    level=0
)

doc.add_paragraph(
    "Module: QA10 - Defect Analysis and Release Quality Reporting"
)

doc.add_paragraph(
    "Data source: Simulated training scenario. "
    "Both RCA defects are assumed to remain open."
)

doc.add_heading("1. Quality Metrics", level=1)

table = doc.add_table(rows=1, cols=4)
table.style = "Table Grid"

headers = ["Metric", "Actual", "Target", "Status"]

for cell, header in zip(table.rows[0].cells, headers):
    cell.text = header

for metric in metrics:
    cells = table.add_row().cells

    cells[0].text = metric["Metric"]
    cells[1].text = (
        f"{float(metric['Actual']):.2f} "
        f"{metric['Unit']}"
    )
    cells[2].text = (
        f"{metric['Operator']} {metric['Target']}"
    )
    cells[3].text = metric["Status"]

doc.add_heading("2. Open Critical Defects", level=1)

for defect in defects:
    doc.add_paragraph(
        f"{defect['Defect ID']} - {defect['Title']}",
        style="List Bullet"
    )

doc.add_heading("3. Release Risks", level=1)

for risk in risks:
    doc.add_paragraph(risk, style="List Bullet")

doc.add_heading("4. Recommended Actions", level=1)

for action in actions:
    doc.add_paragraph(action, style="List Bullet")

doc.add_heading("5. Release Recommendation", level=1)

doc.add_paragraph(
    f"Release Decision: {decision}"
).runs[0].bold = True

doc.add_paragraph(reason)

# Keep all table text black
for table in doc.tables:
    for row in table.rows:
        for cell in row.cells:
            for paragraph in cell.paragraphs:
                for run in paragraph.runs:
                    run.font.color.rgb = RGBColor(0, 0, 0)
                    run.font.size = Pt(9)

doc.save(reports / "test_summary_report.docx")

print("\nGENERATED REPORTS")
print("-" * 80)
print("reports/test_summary_report.json")
print("reports/test_summary_report.docx")

print("\nTask 6 completed successfully.")
