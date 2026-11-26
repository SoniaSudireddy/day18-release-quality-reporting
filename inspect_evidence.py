
import csv
import json
from pathlib import Path

print("=" * 85)
print("DAY 18 - ACTUAL TEST EVIDENCE INSPECTION")
print("=" * 85)

base = Path("data/previous_evidence")

selected_files = {
    "DAY 13 - REGRESSION RESULTS":
        "day_13/reports/results.json",

    "DAY 13 - FLAKINESS LOG":
        "day_13/reports/flakiness-log.csv",

    "DAY 14 - PLAYWRIGHT CI RESULTS":
        "day_14/ci-evidence/reports/results.json",

    "DAY 15 - PROMPT COMPARISON":
        "day_15/outputs/triage_comparison.csv",

    "DAY 15 - LLM JUDGE RESULTS":
        "day_15/outputs/judge_results.csv",

    "DAY 16 - FINAL AI EVALUATION":
        "day_16/outputs/final_evaluation_results.csv",

    "DAY 17 - FUNCTIONAL RESULTS":
        "day_17/reports/functional_results.json",

    "DAY 17 - SECURITY RESULTS":
        "day_17/reports/security_results.json",

    "DAY 17 - RED TEAM RESULTS":
        "day_17/reports/redteam_results.json"
}

output = []

def display(message):
    print(message)
    output.append(str(message))

def inspect_json(path):

    with path.open(
        encoding="utf-8-sig"
    ) as file:
        data = json.load(file)

    if isinstance(data, dict):

        display(f"Available Keys: {list(data.keys())}")

        if "stats" in data:
            display("\nTEST STATISTICS:")
            display(
                json.dumps(data["stats"], indent=2)
            )

        elif "summary" in data:
            display("\nRESULT SUMMARY:")
            display(
                json.dumps(data["summary"], indent=2)
            )

        else:
            display(
                json.dumps(data, indent=2)[:6000]
            )

    elif isinstance(data, list):

        display(f"Total Records: {len(data)}")

        for record in data[:5]:
            display(
                json.dumps(record, indent=2)
            )

    else:
        display(data)

def inspect_csv(path):

    with path.open(
        encoding="utf-8-sig",
        newline=""
    ) as file:

        reader = csv.DictReader(file)
        rows = list(reader)

        display(f"Columns: {reader.fieldnames}")
        display(f"Total Records: {len(rows)}")

        display("\nSAMPLE RECORDS:")

        for row in rows[:20]:
            display(
                json.dumps(row, ensure_ascii=False)
            )

        status_columns = [
            column
            for column in (reader.fieldnames or [])
            if column.lower().strip() in [
                "status",
                "result",
                "pass",
                "passed",
                "outcome"
            ]
        ]

        for column in status_columns:

            counts = {}

            for row in rows:

                value = str(
                    row.get(column, "")
                ).strip()

                counts[value] = counts.get(value, 0) + 1

            display(f"\n{column} Distribution:")
            display(json.dumps(counts, indent=2))

success = 0

for title, relative_path in selected_files.items():

    display("\n" + "=" * 85)
    display(title)
    display("=" * 85)

    path = base / relative_path

    display(f"Source: {path}")

    if not path.exists():
        display("Status: FILE NOT FOUND")
        continue

    try:

        if path.suffix == ".json":
            inspect_json(path)

        elif path.suffix == ".csv":
            inspect_csv(path)

        success += 1

        display("\nInspection Status: SUCCESS")

    except Exception as error:
        display(f"Inspection Error: {error}")

display("\n" + "=" * 85)
display("EVIDENCE INSPECTION SUMMARY")
display("=" * 85)

display(f"Selected Reports: {len(selected_files)}")
display(f"Successfully Inspected: {success}")
display(f"Missing or Failed: {len(selected_files) - success}")

reports = Path("reports")
reports.mkdir(exist_ok=True)

report_path = reports / "evidence_inspection.txt"

report_path.write_text(
    "\n".join(output),
    encoding="utf-8"
)

print(f"\nReport Saved: {report_path}")
print("Evidence inspection completed.")
