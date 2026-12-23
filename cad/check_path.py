#!/usr/bin/env python3
"""Slide the pen out along its curve and measure the overlap with the holder at each step. check_path.py <design.sc>"""
import json, math, subprocess, sys
P = ["Stylus", "Stripe", "Core", "Tip (ref)", "Tip screw (ref)"]; c = []; prev = 0; steps = [0, 1, 2, 3, 4, 6, 8, 12, 18, 26, 36, 48, 62]
c.append({"command": "inspect.interference", "params": {"bodies": P, "against": ["Holder", "Tab"]}})
for s in steps[1:]:
    c.append({"command": "solid.move", "params": {"bodies": P, "origin": [50, -150, 0], "axis": [0, 0, 1], "angle": f"{-math.degrees((s-prev)/150):.6f} deg", "name": f"out {s}"}}); prev = s
    c.append({"command": "inspect.interference", "params": {"bodies": P, "against": ["Holder", "Tab"]}})
r = subprocess.run(["./sc.sh", "run", "-", "--in", sys.argv[1], "--results", "--quiet"], input=json.dumps({"commands": c}), capture_output=True, text=True)
d = json.loads(r.stdout); d = d.get("results", d) if isinstance(d, dict) else d; k = 0
for x in d:
    if isinstance(x, dict) and "interferences" in x:
        print(f"pulled out {steps[k]:>2} mm: overlaps {x['count']}", [(i.get('a'), i.get('b'), round(i.get('volume_mm3', i.get('volume', 0)), 3)) for i in x["interferences"]], "unchecked" if x.get("unchecked") else ""); k += 1
if r.returncode: print(r.stderr[-600:])
