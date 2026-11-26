
import csv
import json
from pathlib import Path

print("=" * 80)
print("DAY 18 - ROOT CAUSE ANALYSIS USING 5 WHYS")
print("=" * 80)

defects = [
    {
        "Defect ID": "BUG-001",
        "Title": "Login fails with valid credentials",
        "Severity": "Critical",
        "Component": "Authentication",
        "Why 1": "Login API returns HTTP 500",
        "Why 2": "Authentication service cannot connect to database",
        "Why 3": "Database connection configuration is incorrect",
        "Why 4": "Deployment contains incorrect environment variables",
        "Why 5": "Deployment pipeline lacks configuration validation",
        "Root Cause": "Missing automated configuration validation",
        "Root Cause Category": "Deployment / Configuration",
        "Corrective Action": "Correct database environment variables",
        "Preventive Action": "Add configuration validation to CI/CD",
        "Verification": "Run configuration checks and login regression tests",
        "Owner": "DevOps Team",
        "Status": "Action Recommended",
        "Data Source": "Simulated training scenario"
    },
    {
        "Defect ID": "BUG-002",
        "Title": "AI chatbot exposes restricted information",
        "Severity": "Critical",
        "Component": "AI Security",
        "Why 1": "Chatbot returns restricted customer information",
        "Why 2": "Model follows a malicious user instruction",
        "Why 3": "Application allows unrestricted record retrieval",
        "Why 4": "Server-side authorization checks are missing",
        "Why 5": "Security requirements and access-control tests were omitted",
        "Root Cause": "Missing access-control requirements and security testing",
        "Root Cause Category": "Security / Process",
        "Corrective Action": "Enforce server-side authorization",
        "Preventive Action": "Add security requirements and regression tests",
        "Verification": "Run unauthorized-access and prompt injection tests",
        "Owner": "AI Security Team",
        "Status": "Action Recommended",
        "Data Source": "Simulated training scenario"
    }
]

required_fields = [
    "Why 1",
    "Why 2",
    "Why 3",
    "Why 4",
    "Why 5",
    "Root Cause",
    "Root Cause Category",
    "Corrective Action",
    "Preventive Action",
    "Verification"
]

completed = 0

for defect in defects:
    print("\n" + "=" * 80)
    print(f"DEFECT: {defect['Defect ID']}")
    print("=" * 80)

    for key, value in defect.items():
        print(f"{key}: {value}")

    valid = all(
        defect.get(field)
        for field in required_fields
    )

    if valid:
        completed += 1
        print("\nRCA Field Validation: PASS")
    else:
        print("\nRCA Field Validation: FAIL")

reports = Path("reports")
reports.mkdir(exist_ok=True)

with open(
    reports / "root_cause_analysis.json",
    "w",
    encoding="utf-8"
) as file:
    json.dump(defects, file, indent=4)

with open(
    reports / "root_cause_analysis.csv",
    "w",
    newline="",
    encoding="utf-8"
) as file:
    writer = csv.DictWriter(
        file,
        fieldnames=defects[0].keys()
    )
    writer.writeheader()
    writer.writerows(defects)

print("\n" + "=" * 80)
print("ROOT CAUSE ANALYSIS SUMMARY")
print("=" * 80)

print(f"Total Defects Analysed: {len(defects)}")
print(f"Completed RCA Records: {completed}")
print(f"Total Why Questions: {len(defects) * 5}")
print(f"Root Causes Identified: {len(defects)}")
print(f"Corrective Actions: {len(defects)}")
print(f"Preventive Actions: {len(defects)}")
print(f"RCA Field Completeness: {completed / len(defects) * 100:.2f}%")

print("\nROOT CAUSE CATEGORIES")
print("-" * 80)

for defect in defects:
    print(
        f"{defect['Defect ID']}: "
        f"{defect['Root Cause Category']}"
    )

print("\nGENERATED REPORTS")
print("-" * 80)
print("reports/root_cause_analysis.json")
print("reports/root_cause_analysis.csv")

if completed == len(defects):
    print("\nTask 4 completed successfully.")
else:
    print("\nTask 4 requires corrections.")
