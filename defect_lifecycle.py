
import csv
from pathlib import Path

print("=" * 75)
print("DAY 18 - DEFECT LIFECYCLE AND STATUS MAPPING")
print("=" * 75)

defect_states = [
    ["New", "Defect identified", "Open"],
    ["Assigned", "Assigned to developer", "To Do"],
    ["Open", "Investigation in progress", "In Progress"],
    ["Fixed", "Developer corrected the defect", "Resolved"],
    ["Retest", "QA verifies the fix", "In Testing"],
    ["Reopened", "Defect still exists", "Reopened"],
    ["Closed", "Fix verified successfully", "Done"],
    ["Deferred", "Fix postponed", "Backlog"],
    ["Rejected", "Not a valid defect", "Rejected"]
]

print("\nDEFECT STATUS MAPPING")
print("-" * 75)

print(f"{'Defect Status':<15} {'Description':<38} {'Jira Status'}")
print("-" * 75)

for status, description, jira in defect_states:
    print(f"{status:<15} {description:<38} {jira}")

print("\nSAMPLE DEFECT LIFECYCLE")
print("-" * 75)

lifecycle = [
    "New",
    "Assigned",
    "Open",
    "Fixed",
    "Retest",
    "Reopened",
    "Open",
    "Fixed",
    "Retest",
    "Closed"
]

for step, status in enumerate(lifecycle, start=1):
    print(f"Step {step:02d}: {status}")

Path("reports").mkdir(exist_ok=True)

with open(
    "reports/defect_lifecycle.csv",
    "w",
    newline="",
    encoding="utf-8"
) as file:
    writer = csv.writer(file)

    writer.writerow([
        "Defect Status",
        "Description",
        "Jira Status"
    ])

    writer.writerows(defect_states)

print("\nReport saved: reports/defect_lifecycle.csv")
print("Task 2 completed successfully.")
