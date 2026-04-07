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
    t = ET.parse(p).getroot()
    tests = int(t.attrib.get("tests", 0))
    fails = int(t.attrib.get("failures", 0))
    return tests - fails, tests


results = {}
total = 0
maxp = ppt * len(tasks)

for t in tasks:
    f = f"build/{t}.xml"
    if os.path.exists(f):
        p, tot = parse(f)
    else:
        p, tot = 0, 0
    results[t] = (p, tot)
    total += p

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
