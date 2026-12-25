#!/usr/bin/env python3
"""Export the print files, each part lying on the face it prints on. Files land in /var/lib/motostylus-sc.
Usage: export.py pilen|karambit VERSION [file.sc ...]     (needs the .sc files listed here, made by build.sh)"""
import json, re, subprocess, sys, zipfile
what, V = sys.argv[1], sys.argv[2]

def spread(path, copies=(1,)*99):
    """Put the parts of a 3MF next to each other, 14 mm apart. SolidCraft lays them all on the same spot. copies = how many of each."""
    z = zipfile.ZipFile(path); F = [(i, z.read(i)) for i in z.infolist()]; z.close(); k, c = iter(range(99)), iter(copies)
    with zipfile.ZipFile(path, "w", zipfile.ZIP_DEFLATED) as o:
        for i, b in F:
            if i.filename.endswith(".model"): b = re.sub(r'<item objectid="(\d+)"/>', lambda m: "".join(f'<item objectid="{m[1]}" transform="1 0 0 0 1 0 0 0 1 0 {14*next(k)} 0"/>' for _ in range(next(c))), b.decode()).encode()
            o.writestr(i, b)

J = {"pilen": {   # design file: {output name: (body, a point on the face that goes on the bed)}
       "pn.sc": {"stylus_N": ("Stylus", [34, 0, 0]), "core": ("Core", [16.5, -1.467, 4.8]), "holder": ("Holder", [4, 0, -4.35]), "strip": ("Strip right", [26.75, -11.498, 4.8]), "fork_adapter": ("Adapter", [56.35, 0, -8.35]),
         "clip_base": ("Clip base", [15.228, 13.817, 11.497]), "clip_flap": ("Clip flap", [22.712, 21.357, -0.741])},
       "pk.sc": {"stylus_K": ("Stylus", [34, 0, 0])}, "rtn.sc": {"test_ring_N": ("Stylus", [80, 0, 0])}, "rtk.sc": {"test_ring_K": ("Stylus", [80, 0, 0])},
       "tt.sc": {"test_nose": ("Stylus", [18, 0, 0]), "test_core_1dot": ("Core 1", [16.5, -15.414, 4.8]), "test_core_2dot": ("Core 2", [16.5, -24.414, 4.8]), "test_core_3dot": ("Core 3", [16.5, -33.414, 4.8]),
         **{f"test_top_strip_{i}dot": (f"Top strip {i}", [30.7, 8+6*i, 9.6]) for i in (1, 2, 3)}, **{f"test_side_strip_{i}dot": (f"Strip side {i}", [30.19, -7.16, 12.8+6*i]) for i in (1, 2, 3)}}},
     "karambit": {
       "kv4.sc": {"stylus": ("Stylus", [35, -0.8, -4.8]), "core": ("Core", [17.106, -4.852, 0]), "holder": ("Holder", [5, -7, 7.9]), "fork_adapter": ("Adapter", [59, -0.27, -13.1]), "tab": ("Tab", [48.8, 0, 10.1]), "stripe": ("Stripe", [68, -1.1, 4.8])},
       "rt1.sc": {"test_ring_1dot_2.5mm": ("Stylus", [79, -4, -4.8])}, "rt2.sc": {"test_ring_2dot_2.7mm": ("Stylus", [79, -4, -4.8])}, "rt3.sc": {"test_ring_3dot_2.9mm": ("Stylus", [79, -4, -4.8])}}}[what]
for src, parts in J.items():
    if sys.argv[3:] and src not in sys.argv[3:]: continue
    c = [{"command": "body.print_face", "params": {"body": b, "point": p}} for b, p in parts.values()]
    for f, (b, _) in parts.items():
        for x in ("3mf", "stl"): c.append({"command": "file.export", "params": {"path": f"{what}_{f}_{V}.{x}", "bodies": [b], "lay_on_print_faces": True, "curved_faces": "chord", "flat_faces": "compact"}})
    if len(parts) > 3 and src == "tt.sc": c.append({"command": "file.export", "params": {"path": f"{what}_tip_test_{V}.3mf", "bodies": [b for b, _ in parts.values()], "lay_on_print_faces": True, "curved_faces": "chord", "flat_faces": "compact"}})      # all four in one job
    if src == "pn.sc": c.append({"command": "file.export", "params": {"path": f"{what}_orange_parts_{V}.3mf", "bodies": ["Core", "Strip right"], "lay_on_print_faces": True, "curved_faces": "chord", "flat_faces": "compact"}})      # three cores and two strips in one job
    r = subprocess.run(["./sc.sh", "run", "-", "--in", src, "--results", "--quiet"], input=json.dumps({"commands": c}), capture_output=True, text=True)
    if src == "tt.sc" and not r.returncode: spread(f"/var/lib/private/motostylus-sc/{what}_tip_test_{V}.3mf")
    if src == "pn.sc" and not r.returncode: spread(f"/var/lib/private/motostylus-sc/{what}_orange_parts_{V}.3mf", (3, 2))
    print(src, "ok" if not r.returncode else "FAILED "+r.stderr[-500:])
