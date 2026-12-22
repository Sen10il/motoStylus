#!/usr/bin/env python3
"""Export print files: each part lies on its print face at Z 0. export.py <version> [tests]; files land in /var/lib/motostylus-sc."""
import json, subprocess, sys
V = sys.argv[1]; J = {  # design: {file: (body, point on the face that goes on the print bed)}
  f"{V}.sc": {f"stylus_{V}": ("Stylus", [40, 0, -4.5]), f"holder_{V}": ("Holder", [15, -4, 7.6]), f"tab_{V}": ("Tab", [48.8, 0, 9.8]), f"stripe_{V}": ("Stripe", [69, -1.2, 4.5])},
  "nt.sc": {f"test_nose_A_{V}": ("Nose A", [12, 4.6, 0]), f"test_nose_B_{V}": ("Nose B", [12, 20.6, 0]), f"test_nose_C_{V}": ("Nose C", [12, 36.6, 0])},
  "rt1.sc": {f"test_ring_1dot_2.2mm_{V}": ("Stylus", [80, -4, -4.5])}, "rt2.sc": {f"test_ring_2dot_2.6mm_{V}": ("Stylus", [80, -4, -4.5])}, "rt3.sc": {f"test_ring_3dot_3.0mm_{V}": ("Stylus", [80, -4, -4.5])}}
J = {k: v for k, v in J.items() if (k == f"{V}.sc") != ("tests" in sys.argv)}
def run(src, c):
    r = subprocess.run(["./sc.sh", "run", "-", "--in", src, "--results", "--quiet"], input=json.dumps({"commands": c}), capture_output=True, text=True)
    if r.returncode: print("FAILED", src, r.stderr[-700:], r.stdout[-500:]); sys.exit(1)
    d = json.loads(r.stdout); return d.get("results", d) if isinstance(d, dict) else d
for src, parts in J.items():
    c = [{"command": "body.print_face", "params": {"body": b, "point": p}} for b, p in parts.values()] + [{"command": "body.print_faces", "params": {}}]
    for f, (b, _) in parts.items():
        for x in ("3mf", "stl"): c.append({"command": "file.export", "params": {"path": f"{f}.{x}", "bodies": [b], "lay_on_print_faces": True, "curved_faces": "chord", "flat_faces": "compact"}})
    for d in run(src, c):
        if isinstance(d, dict) and "path" in d: print(d["path"].split("/")[-1], d.get("triangles", ""), [w for w in d.get("warnings", []) if "lay" in w or "print" in w])
