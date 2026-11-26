
import csv
import shutil
from pathlib import Path

print("=" * 80)
print("DAY 18 - COLLECT TEST EVIDENCE FROM DAYS 13-17")
print("=" * 80)

base = Path.cwd().parent
destination = Path("data") / "previous_evidence"
destination.mkdir(parents=True, exist_ok=True)

projects = {
    13: "Regression Testing",
    14: "Playwright Testing",
    15: "LLM Application Testing",
    16: "RAG and Agent Evaluation",
    17: "AI Security Testing"
}

extensions = {
    ".csv", ".json", ".xml",
    ".xlsx", ".txt", ".log"
}

evidence_folders = [
    "reports",
    "outputs",
    "results",
    "test-results",
    "playwright-report",
    "ci-evidence"
]

records = []

for day, project in projects.items():

    source = base / f"day_{day}"
    target = destination / f"day_{day}"
    target.mkdir(exist_ok=True)

    print(f"\nDAY {day} - {project}")
    print("-" * 80)

    if not source.exists():
        print("Project folder not found.")
        continue

    count = 0

    for folder_name in evidence_folders:

        folder = source / folder_name

        if not folder.exists():
            continue

        for file in sorted(folder.rglob("*")):

            if not file.is_file():
                continue

            if file.suffix.lower() not in extensions:
                continue

            relative = file.relative_to(source)
            output = target / relative

            output.parent.mkdir(
                parents=True,
                exist_ok=True
            )

            shutil.copy2(file, output)

            records.append({
                "Day": day,
                "Project": project,
                "Source File": str(file),
                "Collected File": str(output),
                "Size Bytes": file.stat().st_size
            })

            print(f"Collected: {relative}")
            count += 1

    print(f"Total Evidence Files: {count}")

reports = Path("reports")
reports.mkdir(exist_ok=True)

manifest = reports / "evidence_manifest.csv"

with manifest.open(
    "w",
    newline="",
    encoding="utf-8"
) as file:

    writer = csv.DictWriter(
        file,
        fieldnames=[
            "Day",
            "Project",
            "Source File",
            "Collected File",
            "Size Bytes"
        ]
    )

    writer.writeheader()
    writer.writerows(records)

print("\n" + "=" * 80)
print("EVIDENCE COLLECTION SUMMARY")
print("=" * 80)

for day in projects:

    count = sum(
        record["Day"] == day
        for record in records
    )

    status = "COLLECTED" if count else "MISSING"

    print(
        f"Day {day}: {count} files | {status}"
    )

print(f"\nTotal Evidence Files: {len(records)}")
print(f"Evidence Manifest: {manifest}")
print(f"Evidence Folder: {destination}")

print("\nEvidence collection completed.")
print("Review collected files before calculating metrics.")
