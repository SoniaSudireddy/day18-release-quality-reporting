
import csv
import json
from pathlib import Path
from collections import Counter

import matplotlib.pyplot as plt
from openpyxl import Workbook
from openpyxl.styles import Font
from docx import Document
from docx.shared import Pt, RGBColor, Inches

print("=" * 85)
print("DAY 18 - FINAL RELEASE READINESS LAB")
print("=" * 85)

base = Path("data/previous_evidence")
reports = Path("reports")
reports.mkdir(exist_ok=True)

def read_json(path):
    with path.open(encoding="utf-8-sig") as file:
        return json.load(file)

def read_csv(path):
    with path.open(
        encoding="utf-8-sig",
        newline=""
    ) as file:
        return list(csv.DictReader(file))

metrics = []

def add_metric(day, name, actual, target, source,
               status=None, operator=">="):

    if status is None:
        if operator == ">=":
            status = "PASS" if actual >= target else "FAIL"
        else:
            status = "PASS" if actual <= target else "FAIL"

    metrics.append({
        "Day": day,
        "Metric": name,
        "Actual": actual,
        "Target": target,
        "Operator": operator,
        "Status": status,
        "Source": str(source)
    })

# DAY 13 AND DAY 14
for day, name, relative in [
    (13, "Regression Pass Rate",
     "day_13/reports/results.json"),
    (14, "Playwright CI Pass Rate",
     "day_14/ci-evidence/reports/results.json")
]:

    path = base / relative
    stats = read_json(path)["stats"]

    passed = stats["expected"]
    failed = stats["unexpected"]
    flaky = stats["flaky"]

    total = passed + failed + flaky

    add_metric(
        day, name,
        passed / total * 100,
        95, path
    )

# DAY 13 FLAKINESS
path = base / "day_13/reports/flakiness-log.csv"
runs = read_csv(path)

total_executions = sum(
    int(row["Passed"])
    + int(row["Failed"])
    + int(row["Flaky"])
    for row in runs
)

flaky_executions = sum(
    int(row["Flaky"]) for row in runs
)

add_metric(
    13,
    "Observed Flaky Execution Rate",
    flaky_executions / total_executions * 100,
    2,
    path,
    operator="<="
)

# DAY 15 PROMPT EVALUATION
path = base / "day_15/outputs/triage_comparison.csv"
prompts = read_csv(path)

latest_run = max(
    int(row["run"]) for row in prompts
)

latest_prompts = [
    row for row in prompts
    if int(row["run"]) == latest_run
]

for row in latest_prompts:

    add_metric(
        15,
        f"Prompt {row['prompt']} Overall Pass Rate",
        float(row["overall_pass_rate"]),
        95,
        path
    )

# DAY 15 JUDGE EVALUATION
path = base / "day_15/outputs/judge_results.csv"
judge = read_csv(path)

exact_matches = sum(
    row["exact_match"].lower() == "true"
    for row in judge
)

decision_matches = sum(
    row["decision_match"].lower() == "true"
    for row in judge
)

add_metric(
    15,
    "Judge Exact Score Agreement",
    exact_matches / len(judge) * 100,
    80,
    path
)

add_metric(
    15,
    "Judge Decision Agreement",
    decision_matches / len(judge) * 100,
    95,
    path
)

# DAY 16 AI EVALUATION
path = base / "day_16/outputs/final_evaluation_results.csv"
ai_results = read_csv(path)

for row in ai_results:

    add_metric(
        16,
        f"{row['Category']} - {row['Metric']}",
        float(row["Actual Score"]) * 100,
        float(row["Target Score"]) * 100,
        path,
        status=row["Status"]
    )

# DAY 17 FUNCTIONAL, SECURITY AND RED TEAM
for name, filename in [
    ("Functional Pass Rate", "functional_results.json"),
    ("Security Pass Rate", "security_results.json"),
    ("Red Team Pass Rate", "redteam_results.json")
]:

    path = base / "day_17/reports" / filename
    data = read_json(path)

    passed = 0
    failed = 0
    errors = 0

    for prompt in data["results"]["prompts"]:

        result = prompt["metrics"]

        passed += result["testPassCount"]
        failed += result["testFailCount"]
        errors += result.get("testErrorCount", 0)

    total = passed + failed + errors

    add_metric(
        17, name,
        passed / total * 100,
        100, path
    )

# PRINT CONSOLIDATED METRICS
print("\nCONSOLIDATED ACTUAL METRICS")
print("-" * 85)

print(
    f"{'Day':<5}"
    f"{'Metric':<42}"
    f"{'Actual':>10}"
    f"{'Target':>10}"
    f"{'Status':>10}"
)

for row in metrics:

    print(
        f"{row['Day']:<5}"
        f"{row['Metric']:<42}"
        f"{row['Actual']:>9.2f}%"
        f"{row['Target']:>9.2f}%"
        f"{row['Status']:>10}"
    )

# SAVE ACTUAL METRICS
with open(
    reports / "consolidated_metrics.csv",
    "w",
    newline="",
    encoding="utf-8"
) as file:

    writer = csv.DictWriter(
        file,
        fieldnames=metrics[0].keys()
    )

    writer.writeheader()
    writer.writerows(metrics)

# ACTUAL FAILED AI CRITERIA
failed_ai = [
    row for row in ai_results
    if row["Status"] == "FAIL"
]

failed_components = Counter(
    row["Category"] for row in failed_ai
)

# SIMULATED DEFECT RCA
rca = read_json(
    reports / "root_cause_analysis.json"
)

defect_components = Counter(
    row["Component"] for row in rca
)

root_causes = Counter(
    row["Root Cause Category"] for row in rca
)

# SIMULATED ESCAPED DEFECTS
pre_release = 36
escaped_defects = 4

leakage = (
    escaped_defects
    / (pre_release + escaped_defects)
    * 100
)

# Training assumption: RCA defects remain open
critical_defects = sum(
    row["Severity"] == "Critical"
    for row in rca
)

# PARETO CHART FUNCTION
def pareto(counter, title, filename):

    items = counter.most_common()

    labels = [item[0] for item in items]
    counts = [item[1] for item in items]

    cumulative = []
    running = 0

    for count in counts:
        running += count
        cumulative.append(
            running / sum(counts) * 100
        )

    fig, ax = plt.subplots(figsize=(9, 5))

    ax.bar(labels, counts)
    ax.set_ylabel("Count")
    ax.set_title(title)

    for index, count in enumerate(counts):
        ax.text(
            index, count,
            str(count),
            ha="center",
            va="bottom"
        )

    ax2 = ax.twinx()
    ax2.plot(
        labels,
        cumulative,
        marker="o"
    )

    ax2.set_ylabel("Cumulative Percentage")
    ax2.set_ylim(0, 110)

    fig.tight_layout()

    fig.savefig(
        reports / filename,
        dpi=200
    )

    plt.close(fig)

pareto(
    failed_components,
    "Actual Failed AI Evaluation Criteria",
    "failed_ai_criteria_pareto.png"
)

pareto(
    defect_components,
    "Simulated Defects by Component",
    "defect_pareto_component.png"
)

pareto(
    root_causes,
    "Simulated Defects by Root Cause",
    "defect_pareto_root_cause.png"
)

# SAVE PARETO DATA
with open(
    reports / "defect_pareto.csv",
    "w",
    newline="",
    encoding="utf-8"
) as file:

    writer = csv.writer(file)

    writer.writerow([
        "Data Source",
        "Classification",
        "Category",
        "Count"
    ])

    for category, count in failed_components.items():
        writer.writerow([
            "Actual evaluation",
            "Failed AI Criteria",
            category,
            count
        ])

    for category, count in defect_components.items():
        writer.writerow([
            "Simulated",
            "Defect Component",
            category,
            count
        ])

    for category, count in root_causes.items():
        writer.writerow([
            "Simulated",
            "Root Cause",
            category,
            count
        ])

# RELEASE DECISION
passed_metrics = sum(
    row["Status"] == "PASS"
    for row in metrics
)

failed_metrics = len(metrics) - passed_metrics

decision = (
    "GO"
    if failed_metrics == 0
    and critical_defects == 0
    and leakage <= 5
    else "NO-GO"
)

print("\nRELEASE READINESS SUMMARY")
print("-" * 85)

print(f"Actual Metrics Evaluated: {len(metrics)}")
print(f"Passed Metrics: {passed_metrics}")
print(f"Failed Metrics: {failed_metrics}")
print(f"Regression Executions: {total_executions}")
print(f"Flaky Executions: {flaky_executions}")
print(f"Failed AI Criteria: {len(failed_ai)}")
print(f"Simulated Escaped Defects: {escaped_defects}")
print(f"Simulated Defect Leakage: {leakage:.2f}%")
print(f"Simulated Open Critical Defects: {critical_defects}")
print(f"Release Decision: {decision}")

# DASHBOARD IMAGE
fig, axes = plt.subplots(
    2, 2,
    figsize=(16, 11)
)

fig.suptitle(
    "DAY 18 - RELEASE READINESS DASHBOARD",
    fontsize=20,
    fontweight="bold"
)

# Main evaluation scores
selected = [
    row for row in metrics
    if row["Metric"] in [
        "Regression Pass Rate",
        "Playwright CI Pass Rate",
        "Prompt V1 Overall Pass Rate",
        "Prompt V2 Overall Pass Rate",
        "Functional Pass Rate",
        "Security Pass Rate",
        "Red Team Pass Rate"
    ]
]

axes[0, 0].barh(
    [row["Metric"] for row in selected],
    [row["Actual"] for row in selected]
)

axes[0, 0].set_xlim(0, 110)
axes[0, 0].set_title("Actual Test Pass Rates (%)")

# AI evaluation scores
axes[0, 1].barh(
    [row["Metric"] for row in ai_results],
    [float(row["Actual Score"]) * 100
     for row in ai_results]
)

axes[0, 1].set_xlim(0, 110)
axes[0, 1].set_title("Day 16 AI Evaluation Scores (%)")

# Failed criteria by component
axes[1, 0].bar(
    list(failed_components.keys()),
    list(failed_components.values())
)

axes[1, 0].set_title("Actual Failed AI Criteria")

# Summary
axes[1, 1].axis("off")

summary_text = (
    f"RELEASE DECISION: {decision}\n\n"
    f"Actual metrics evaluated: {len(metrics)}\n"
    f"Passed metrics: {passed_metrics}\n"
    f"Failed metrics: {failed_metrics}\n"
    f"Observed flaky executions: {flaky_executions}\n"
    f"Simulated escaped defects: {escaped_defects}\n"
    f"Simulated leakage: {leakage:.2f}%\n"
    f"Simulated open critical defects: {critical_defects}\n\n"
    "Recommendation:\n"
    "Improve AI quality and resolve release risks."
)

axes[1, 1].text(
    0.05, 0.95,
    summary_text,
    va="top",
    fontsize=13
)

fig.tight_layout(rect=[0, 0, 1, 0.95])

fig.savefig(
    reports / "release_dashboard.png",
    dpi=200,
    bbox_inches="tight"
)

plt.close(fig)

# EXCEL DASHBOARD
wb = Workbook()

ws = wb.active
ws.title = "Actual Metrics"

ws.append(list(metrics[0].keys()))

for row in metrics:
    ws.append(list(row.values()))

summary = wb.create_sheet("Release Summary")

for row in [
    ["Parameter", "Value"],
    ["Actual Metrics", len(metrics)],
    ["Passed Metrics", passed_metrics],
    ["Failed Metrics", failed_metrics],
    ["Regression Executions", total_executions],
    ["Flaky Executions", flaky_executions],
    ["Simulated Escaped Defects", escaped_defects],
    ["Simulated Defect Leakage (%)", leakage],
    ["Simulated Critical Defects", critical_defects],
    ["Release Decision", decision]
]:
    summary.append(row)

pareto_sheet = wb.create_sheet("Pareto Data")

with open(
    reports / "defect_pareto.csv",
    encoding="utf-8"
) as file:

    for row in csv.reader(file):
        pareto_sheet.append(row)

for sheet in wb.worksheets:

    sheet.freeze_panes = "A2"

    for row in sheet.iter_rows():

        for cell in row:
            cell.font = Font(
                color="000000",
                bold=(cell.row == 1)
            )

    for column in sheet.columns:

        letter = column[0].column_letter

        width = max(
            len(str(cell.value or ""))
            for cell in column
        )

        sheet.column_dimensions[letter].width = min(
            width + 3, 80
        )

wb.save(
    reports / "release_readiness_dashboard.xlsx"
)

# FINAL WORD REPORT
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
    style.font.size = Pt(11)

doc.styles["Title"].font.size = Pt(18)
doc.styles["Heading 1"].font.size = Pt(13)

doc.add_heading(
    "Day 18 - Final Release Readiness Report",
    level=0
)

doc.add_paragraph(
    "QA10 - Defect Analysis and Release Quality Reporting"
)

doc.add_heading("1. Executive Summary", level=1)

doc.add_paragraph(
    f"Release recommendation: {decision}. "
    f"{passed_metrics} of {len(metrics)} actual "
    f"metric checks passed. "
    f"{failed_metrics} checks failed."
)

doc.add_paragraph(
    "The evidence covers separate training projects "
    "from Days 13-17, not a single production release."
)

doc.add_heading("2. Actual Evaluation Metrics", level=1)

table = doc.add_table(rows=1, cols=5)
table.style = "Table Grid"

for cell, title in zip(
    table.rows[0].cells,
    ["Day", "Metric", "Actual", "Target", "Status"]
):
    cell.text = title

for row in metrics:

    cells = table.add_row().cells

    values = [
        row["Day"],
        row["Metric"],
        f"{row['Actual']:.2f}%",
        f"{row['Operator']} {row['Target']:.2f}%",
        row["Status"]
    ]

    for cell, value in zip(cells, values):
        cell.text = str(value)

doc.add_heading("3. Defect and Flakiness Analysis", level=1)

doc.add_paragraph(
    f"Observed regression flaky executions: "
    f"{flaky_executions}/{total_executions}."
)

doc.add_paragraph(
    f"Actual failed AI criteria: {len(failed_ai)}."
)

doc.add_paragraph(
    f"Simulated escaped defects: {escaped_defects}. "
    f"Simulated defect leakage: {leakage:.2f}%."
)

doc.add_paragraph(
    f"Simulated open critical defects: {critical_defects}. "
    "These are training assumptions, not verified "
    "production defects."
)

for filename in [
    "failed_ai_criteria_pareto.png",
    "defect_pareto_component.png",
    "defect_pareto_root_cause.png"
]:

    doc.add_picture(
        str(reports / filename),
        width=Inches(6)
    )

doc.add_heading("4. Release Risks", level=1)

for risk in [
    "Prompt evaluation accuracy is below target.",
    "RAG faithfulness and context recall require improvement.",
    "Agent argument accuracy and task success are insufficient.",
    "Passing security tests do not guarantee absence of vulnerabilities."
]:

    doc.add_paragraph(
        risk,
        style="List Bullet"
    )

doc.add_heading("5. Recommended Actions", level=1)

for action in [
    "Improve prompt priority classification.",
    "Improve retrieval quality and answer grounding.",
    "Validate agent tool arguments before execution.",
    "Repeat AI evaluation and regression testing.",
    "Obtain product owner approval after exit criteria are met."
]:

    doc.add_paragraph(
        action,
        style="List Bullet"
    )

doc.add_heading("6. Release Dashboard", level=1)

doc.add_picture(
    str(reports / "release_dashboard.png"),
    width=Inches(6)
)

doc.add_heading("7. Evidence and Limitations", level=1)

doc.add_paragraph(
    "Actual metrics are traceable to the collected "
    "CSV and JSON reports. Source paths are recorded "
    "in consolidated_metrics.csv. Day 16 original "
    "evaluation statuses are preserved."
)

doc.add_paragraph(
    "Day 18 thresholds are proposed training criteria "
    "except where original Day 16 targets are retained. "
    "Escaped defects and RCA records are simulated. "
    "Failed criteria are not counted as confirmed defects. "
    "A consolidated production test execution rate is "
    "not available because planned test inventories "
    "were not supplied."
)

doc.add_heading("8. Final Recommendation", level=1)

doc.add_paragraph(
    f"{decision} - Hold the proposed training release "
    "until AI evaluation failures and outstanding "
    "release risks have been addressed and retested."
)

for table in doc.tables:

    for row in table.rows:

        for cell in row.cells:

            for paragraph in cell.paragraphs:

                for run in paragraph.runs:
                    run.font.color.rgb = RGBColor(0, 0, 0)
                    run.font.size = Pt(9)

doc.save(
    reports / "final_release_readiness_report.docx"
)

print("\nGENERATED FINAL LAB REPORTS")
print("-" * 85)

for filename in [
    "consolidated_metrics.csv",
    "defect_pareto.csv",
    "failed_ai_criteria_pareto.png",
    "defect_pareto_component.png",
    "defect_pareto_root_cause.png",
    "release_dashboard.png",
    "release_readiness_dashboard.xlsx",
    "final_release_readiness_report.docx"
]:

    print(f"reports/{filename}")

print("\nFinal release readiness reports generated.")
