
import csv
from pathlib import Path
from openpyxl import Workbook
from openpyxl.styles import Font, Alignment, Border, Side
from openpyxl.chart import BarChart, Reference

print("=" * 80)
print("DAY 18 - QUALITY METRICS AND RELEASE QUALITY REPORTING")
print("=" * 80)

# Sample training data
planned = 200
executed = 190
passed = 175
failed = 15
pre_release = 36
post_release = 4
lines_of_code = 5000
flaky = 6

total_defects = pre_release + post_release

assert passed + failed == executed
assert executed <= planned
assert flaky <= executed

metrics = [
    ["Test Execution Rate", executed / planned * 100, "%", 95, ">="],
    ["Test Pass Rate", passed / executed * 100, "%", 95, ">="],
    ["Test Failure Rate", failed / executed * 100, "%", 5, "<="],
    ["Defect Density", total_defects / (lines_of_code / 1000),
     "Defects/KLOC", 5, "<="],
    ["Defect Leakage", post_release / total_defects * 100,
     "%", 5, "<="],
    ["Flaky Test Rate", flaky / executed * 100, "%", 2, "<="]
]

print("\nDATA SOURCE: SIMULATED TRAINING DATA")

print("\nINPUT TEST DATA")
print("-" * 80)
print(f"Planned Tests: {planned}")
print(f"Executed Tests: {executed}")
print(f"Passed Tests: {passed}")
print(f"Failed Tests: {failed}")
print(f"Pre-release Defects: {pre_release}")
print(f"Post-release Defects: {post_release}")
print(f"Total Defects: {total_defects}")
print(f"Lines of Code: {lines_of_code}")
print(f"Flaky Tests: {flaky}")

print("\nQUALITY METRICS")
print("-" * 80)

print(
    f"{'Metric':<25}"
    f"{'Actual':>10}"
    f"{'Target':>12}"
    f"{'Status':>12}"
)

results = []

for name, actual, unit, target, operator in metrics:

    if operator == ">=":
        status = "PASS" if actual >= target else "FAIL"
    else:
        status = "PASS" if actual <= target else "FAIL"

    results.append([
        name, actual, unit, target, operator, status
    ])

    print(
        f"{name:<25}"
        f"{actual:>10.2f}"
        f"{target:>12.2f}"
        f"{status:>12}"
    )

passed_metrics = sum(
    row[-1] == "PASS" for row in results
)

failed_metrics = len(results) - passed_metrics

print("\nMETRIC SUMMARY")
print("-" * 80)
print(f"Total Metrics: {len(results)}")
print(f"Passed Metrics: {passed_metrics}")
print(f"Failed Metrics: {failed_metrics}")

# Create output folder
reports = Path("reports")
reports.mkdir(exist_ok=True)

# Generate CSV
with open(
    reports / "quality_metrics.csv",
    "w",
    newline="",
    encoding="utf-8"
) as file:

    writer = csv.writer(file)

    writer.writerow([
        "Metric", "Actual", "Unit",
        "Target", "Operator", "Status"
    ])

    writer.writerows(results)

# Generate Excel workbook
wb = Workbook()

inputs = wb.active
inputs.title = "Input Data"

inputs.append(["Parameter", "Value"])

input_data = [
    ["Planned Tests", planned],
    ["Executed Tests", executed],
    ["Passed Tests", passed],
    ["Failed Tests", failed],
    ["Pre-release Defects", pre_release],
    ["Post-release Defects", post_release],
    ["Lines of Code", lines_of_code],
    ["Flaky Tests", flaky],
    ["Total Defects", "=B6+B7"],
    ["Data Source", "Simulated Training Data"]
]

for row in input_data:
    inputs.append(row)

# Metrics worksheet
ws = wb.create_sheet("Quality Metrics")

ws.append([
    "Metric", "Actual", "Unit",
    "Target", "Operator", "Status"
])

formulas = [
    "='Input Data'!B3/'Input Data'!B2*100",
    "='Input Data'!B4/'Input Data'!B3*100",
    "='Input Data'!B5/'Input Data'!B3*100",
    "='Input Data'!B10/('Input Data'!B8/1000)",
    "='Input Data'!B7/'Input Data'!B10*100",
    "='Input Data'!B9/'Input Data'!B3*100"
]

for index, result in enumerate(results, start=2):

    name, actual, unit, target, operator, status = result

    if operator == ">=":
        status_formula = f'=IF(B{index}>=D{index},"PASS","FAIL")'
    else:
        status_formula = f'=IF(B{index}<=D{index},"PASS","FAIL")'

    ws.append([
        name,
        formulas[index - 2],
        unit,
        target,
        operator,
        status_formula
    ])

    ws.cell(index, 2).number_format = "0.00"
    ws.cell(index, 4).number_format = "0.00"

# Summary worksheet
summary = wb.create_sheet("Summary")

summary.append(["Metric Summary", "Value"])
summary.append(["Total Metrics", "=COUNTA('Quality Metrics'!A2:A7)"])
summary.append(["Passed Metrics", '=COUNTIF(\'Quality Metrics\'!F2:F7,"PASS")'])
summary.append(["Failed Metrics", '=COUNTIF(\'Quality Metrics\'!F2:F7,"FAIL")'])
summary.append(["Data Source", "Simulated Training Data"])

# Percentage metrics chart data
chart_data = wb.create_sheet("Chart Data")
chart_data.append(["Metric", "Actual (%)", "Target (%)"])

for index, result in enumerate(results, start=2):
    if result[2] == "%":
        chart_data.append([
            result[0],
            f"='Quality Metrics'!B{index}",
            f"='Quality Metrics'!D{index}"
        ])

chart = BarChart()
chart.title = "Quality Metrics - Actual vs Target"
chart.y_axis.title = "Percentage"
chart.x_axis.title = "Metric"

data = Reference(
    chart_data,
    min_col=2,
    max_col=3,
    min_row=1,
    max_row=chart_data.max_row
)

categories = Reference(
    chart_data,
    min_col=1,
    min_row=2,
    max_row=chart_data.max_row
)

chart.add_data(data, titles_from_data=True)
chart.set_categories(categories)
chart.height = 12
chart.width = 25

summary.add_chart(chart, "A8")

# Format worksheets
thin = Side(style="thin", color="000000")

for sheet in wb.worksheets:

    sheet.freeze_panes = "A2"

    for row in sheet.iter_rows():
        for cell in row:

            cell.font = Font(
                name="Calibri",
                size=11,
                color="000000",
                bold=(cell.row == 1)
            )

            cell.alignment = Alignment(
                vertical="center"
            )

            cell.border = Border(
                bottom=thin
            )

    sheet.column_dimensions["A"].width = 32
    sheet.column_dimensions["B"].width = 30
    sheet.column_dimensions["C"].width = 18
    sheet.column_dimensions["D"].width = 15
    sheet.column_dimensions["E"].width = 15
    sheet.column_dimensions["F"].width = 15

wb.save(reports / "quality_metrics.xlsx")

print("\nGENERATED REPORTS")
print("-" * 80)
print("reports/quality_metrics.csv")
print("reports/quality_metrics.xlsx")

print("\nTask 5 completed successfully.")
