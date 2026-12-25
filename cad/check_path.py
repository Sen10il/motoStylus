#!/usr/bin/env python3
"""Slide the pen out of its holder and list the overlaps at each step. check_path.py <design.sc> [straight]
Without "straight" it follows the Karambit's curve."""
import json, math, os, subprocess, sys
straight = "straight" in sys.argv; steps = [0, 1, 2, 3, 4, 6, 8, 12, 18, 26, 36, 42, 48, 55, 62]; c = []; prev = 0
P = ["Stylus", "Core", "Tip (ref)", "Tip screw (ref)"]+([] if straight else ["Stripe"]); H = ["Holder"]+(["Clip screw (ref)", "Holder magnet (ref)", "Clip base", "Clip flap"] if straight else ["Tab"])
for s in steps:
    if s: c.append({"command": "solid.move", "params": {"bodies": P, "name": f"out {s}", **({"translate": [s-prev, 0, 0]} if straight else {"origin": [50, -150, 0], "axis": [0, 0, 1], "angle": f"{-math.degrees((s-prev)/150):.6f} deg"})}})
    prev = s; c.append({"command": "inspect.interference", "params": {"bodies": P, "against": H}})
r = subprocess.run(["./sc.sh", "run", "-", "--in", sys.argv[1], "--results", "--quiet"], input=json.dumps({"commands": c}), capture_output=True, text=True, env={**os.environ, "SC_MEM": "1000", "SC_SEC": "300"})
if r.returncode: sys.exit(r.stderr[-600:])
d = json.loads(r.stdout); d = d.get("results", d) if isinstance(d, dict) else d; k = 0
for x in d:
    if isinstance(x, dict) and "interferences" in x:
        print(f"pulled out {steps[k]:>2} mm: overlaps {x['count']}", [(i.get('a'), i.get('b'), round(i.get('volume_mm3', i.get('volume', 0)), 3)) for i in x["interferences"]], "unchecked" if x.get("unchecked") else ""); k += 1
