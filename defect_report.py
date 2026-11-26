
import json
from pathlib import Path

print("=" * 75)
print("DAY 18 - HIGH QUALITY DEFECT REPORT")
print("=" * 75)

defect = {
    "Defect ID": "BUG-001",
    "Original Description": "Login broken",
    "Title": "Login fails with valid credentials",
    "Component": "Authentication",
    "Environment": "Windows, Chrome, QA Environment",
    "Severity": "Critical",
    "Priority": "P1 - High",
    "Status": "New",
    "Preconditions": "Registered active user account",
    "Steps to Reproduce": [
        "Open the application login page",
        "Enter a valid username",
        "Enter a valid password",
        "Click the Login button",
        "Observe the application response"
    ],
    "Expected Result": (
        "User successfully logs in and sees the dashboard"
    ),
    "Actual Result": (
        "Application returns HTTP 500 Internal Server Error"
    ),
    "Reproducibility": "3/3 attempts (simulated)",
    "Business Impact": (
        "Users cannot access the application"
    ),
    "Evidence": "Simulated scenario - actual evidence pending",
    "Data Source": "Sample training defect"
}

print("\nDETAILED DEFECT REPORT")
print("-" * 75)

for key, value in defect.items():
    if isinstance(value, list):
        print(f"\n{key}:")
        for index, step in enumerate(value, start=1):
            print(f"  {index}. {step}")
    else:
        print(f"{key}: {value}")

required_fields = [
    "Defect ID",
    "Title",
    "Component",
    "Environment",
    "Severity",
    "Priority",
    "Steps to Reproduce",
    "Expected Result",
    "Actual Result",
    "Evidence"
]

print("\nDEFECT REPORT VALIDATION")
print("-" * 75)

passed = 0

for field in required_fields:
    if defect.get(field):
        print(f"{field:<30} PASS")
        passed += 1
    else:
        print(f"{field:<30} FAIL")

total = len(required_fields)
score = passed / total * 100

print(f"\nRequired Fields: {total}")
print(f"Completed Fields: {passed}")
print(f"Field Completeness: {score:.2f}%")

Path("reports").mkdir(exist_ok=True)

with open(
    "reports/defect_report.json",
    "w",
    encoding="utf-8"
) as file:
    json.dump(defect, file, indent=4)

with open(
    "reports/defect_report.txt",
    "w",
    encoding="utf-8"
) as file:
    file.write("DAY 18 - DEFECT REPORT\n")
    file.write("=" * 60 + "\n")

    for key, value in defect.items():
        if isinstance(value, list):
            file.write(f"\n{key}:\n")
            for index, step in enumerate(value, start=1):
                file.write(f"{index}. {step}\n")
        else:
            file.write(f"{key}: {value}\n")

print("\nGENERATED REPORTS")
print("-" * 75)
print("reports/defect_report.json")
print("reports/defect_report.txt")

if passed == total:
    print("\nTask 3 completed successfully.")
else:
    print("\nTask 3 requires corrections.")
