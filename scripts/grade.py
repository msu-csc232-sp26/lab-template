#!/usr/bin/env python3
import datetime
import json
import os
import xml.etree.ElementTree as ET

# -------------------------
# Load assignment config
# -------------------------
cfg = json.load(open("assignment.json"))
tasks = cfg["tasks"]  # ["task1", "task2", ...]
points_per_task = cfg["points_per_task"]
due = cfg["due_date"]

# Map task ? expected prefix (Task1., Task2., ...)
task_prefix = {
    t: t.capitalize() + "." for t in tasks
}


# -------------------------
# Parse testcases
# -------------------------
def parse_junit_cases(path):
    """
    Returns list of (test_name, passed_bool)
    """
    root = ET.parse(path).getroot()
    cases = []

    # root is <testsuite> in your case
    for tc in root.findall("testcase"):
        name = tc.attrib.get("name", "")  # e.g. "Task1.A"
        passed = tc.find("failure") is None
        cases.append((name, passed))

    return cases


# -------------------------
# Initialize results
# -------------------------
results = {t: {"passed": 0, "total": 0} for t in tasks}

xml_path = "build/tests.xml"
if os.path.exists(xml_path):
    cases = parse_junit_cases(xml_path)

    for test_name, passed in cases:
        for task, prefix in task_prefix.items():
            if test_name.startswith(prefix):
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
    due_dt = datetime.datetime.fromisoformat(due).replace(tzinfo=datetime.timezone.utc)
    commit_dt = (datetime.datetime.fromisoformat(commit_time.replace("Z", ""))
                 .replace(tzinfo=datetime.timezone.utc))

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

with open(summary_path, "a") as f:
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
    f.write(f"\nFinal Score ({total_points} - {penalty}):  {final_score}")
    f.write(f"\nFinal Grade: {final_score}/{max_points}\n")

print(f"{final_score}/{max_points}")
