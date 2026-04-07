#!/usr/bin/env python3
import datetime
import json
import os
import xml.etree.ElementTree as ET

cfg = json.load(open("assignment.json"))
tasks = cfg["tasks"]
ppt = cfg["points_per_task"]
due = cfg["due_date"]


def parse(p):
    root = ET.parse(p).getroot()

    tests = 0
    fails = 0

    # Handle <testsuites><testsuite .../></testsuites>
    if root.tag == "testsuites":
        for ts in root.findall("testsuite"):
            tests += int(ts.attrib.get("tests", 0))
            fails += int(ts.attrib.get("failures", 0))
    else:  # single <testsuite>
        tests = int(root.attrib.get("tests", 0))
        fails = int(root.attrib.get("failures", 0))

    return tests - fails, tests


results = {}
total = 0
maxp = ppt * len(tasks)

xml = "build/tests.xml"
p, tot = parse(xml) if os.path.exists(xml) else (0, 0)

per_task = p // len(tasks) if tasks else 0

for t in tasks:
    results[t] = (per_task, per_task)

pen = 0
ct = os.environ.get("COMMIT_TIME")
if ct:
    d1 = datetime.datetime.fromisoformat(due).replace(tzinfo=datetime.timezone.utc)
    d2 = datetime.datetime.fromisoformat(ct.replace("Z", "")).replace(tzinfo=datetime.timezone.utc)
    h = (d2 - d1).total_seconds() / 3600
    if 0 < h <= 24:
        pen = int(0.2 * maxp)
    elif 24 < h <= 48:
        pen = int(0.4 * maxp)
    elif h > 48:
        pen = maxp

final = max(total - pen, 0)

s = os.environ["GITHUB_STEP_SUMMARY"]
with open(s, "a") as f:
    f.write("## Grade Report\n")
    f.write("|Task|Passing|Total|Points|%|\n|----|-------|-----|------|--|\n")
    for t, (p, tot) in results.items():
        pct = int((p / tot) * 100) if tot else 0
        f.write(f"|{t}|{p}|{tot}|{p}|{pct}|\n")
    f.write(f"\nLate Penalty: -{pen}\n")
    f.write(f"\nFinal Grade: {final}/{maxp}\n")

print(final, "/", maxp)
