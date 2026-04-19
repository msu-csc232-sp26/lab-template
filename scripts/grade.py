#!/usr/bin/env python3
import datetime
import json
import os
import xml.etree.ElementTree as ET

# -------------------------
# Load assignment config
# -------------------------
cfg = json.load(open("assignment.json"))
tasks = cfg["tasks"]
points_per_task = cfg["points_per_task"]
due = cfg["due_date"]

# Expected task tokens (Task1, Task2, ...)
task_tokens = {t: t.capitalize() for t in tasks}


# -------------------------
# Parse testcases
# -------------------------
def parse_junit_cases(path):
    """
    Returns list of (task_token, passed_bool)
    """
    root = ET.parse(path).getroot()
    cases = []

    for tc in root.findall("testcase"):
        full_name = tc.attrib.get("name", "")
        passed = tc.find("failure") is None

        # GoogleTest naming patterns:
        # - Task1.Foo
        # - Task1/Foo.Bar/0
        # - Task1/TypedTest.Foo/TypeParam
        task_token = extract_task_token(full_name)
        if task_token:
            cases.append((task_token, passed))

    return cases


def extract_task_token(test_name):
    """
    Extracts TaskX from a GoogleTest test name.
    """
    if not test_name:
        return None

    # Split on '/' first (parameterized tests)
    first_segment = test_name.split("/", 1)[0]

    # Handle Task1.Foo and Task1/Foo
    token = first_segment.split(".", 1)[0]

    return token


# -------------------------
# Initialize results
# -------------------------
results = {t: {"passed": 0, "total": 0} for t in tasks}

xml_path = "build/tests.xml"
if os.path.exists(xml_path):
    cases = parse_junit_cases(xml_path)

    for task_token, passed in cases:
        for task, expected in task_tokens.items():
            if task_token == expected:
                results[task]["total"] += 1
                if passed:
                    results[task]["passed"] += 1
                break

# -------------------------
# Compute per-task points
# -------------------------
total_points = 0
max_points = points_per_task * len(tasks)

for task in tasks:
    p = results[task]["passed"]
    t = results[task]["total"]

    if t == 0:
        points = 0
    else:
        points = round((p / t) * points_per_task)

    results[task]["points"] = points
    total_points += points

# -------------------------
# Late penalty
# -------------------------
penalty = 0
commit_time = os.environ.get("COMMIT_TIME")

if commit_time:
    due_dt = datetime.datetime.fromisoformat(due).replace(
        tzinfo=datetime.timezone.utc
    )
    commit_dt = datetime.datetime.fromisoformat(
        commit_time.replace("Z", "")
    ).replace(tzinfo=datetime.timezone.utc)

    hours_late = (commit_dt - due_dt).total_seconds() / 3600

    if 0 < hours_late <= 24:
        penalty = int(0.2 * max_points)
    elif 24 < hours_late <= 48:
        penalty = int(0.4 * max_points)
    elif hours_late > 48:
        penalty = max_points

final_score = max(total_points - penalty, 0)

# -------------------------
# GitHub Actions summary
# -------------------------
summary_path = os.environ["GITHUB_STEP_SUMMARY"]

with open(summary_path, "w") as f:
    f.write("## Grade Report\n")
    f.write("| Task | Passing | Total | Points | % |\n")
    f.write("|------|---------|-------|--------|---|\n")

    for task in tasks:
        p = results[task]["passed"]
        t = results[task]["total"]
        pts = results[task]["points"]
        pct = int((p / t) * 100) if t else 0
        f.write(f"| {task} | {p} | {t} | {pts} | {pct} |\n")

    f.write(f"\nLate Penalty: {penalty}\n")
    f.write(f"\nFinal Score ({total_points} - {penalty}): {final_score}\n")
    f.write(f"\nFinal Grade: {final_score}/{max_points}\n")

print(f"{final_score}/{max_points}")
