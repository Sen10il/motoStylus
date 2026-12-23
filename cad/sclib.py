"""Helpers that write a SolidCraft command script.
Every size is a named parameter. Every sketch point is an expression in those parameters, so the sketches stay fully
defined and follow a parameter change. ev() works the same expressions out in Python, to place edge picks."""
import json, math, re

class Script:
    def __init__(s, override=None): s.c = []; s.p = {}; s.o = override or {}
    def cmd(s, name_, /, **params): s.c.append({"command": name_, "params": params}); return s
    # ---- parameters
    def param(s, name, expr, note="", fav=False):
        expr = s.o.get(name, expr); s.p[name] = s.ev(expr); d = {"name": name, "expression": expr}
        if fav: d["favorite"] = True          # favourites are listed first: the sizes to measure and change
        if note: d["comment"] = note
        s.cmd("parameters.add", **d)
    def ev(s, e):
        if isinstance(e, (int, float)): return float(e)
        t = re.sub(r'([\d.]+)\s*deg', r'(\1*DEG)', e); t = re.sub(r'([\d.]+)\s*mm', r'\1', t).replace('^', '**')
        return float(eval(t, {"__builtins__": {}, "sin": math.sin, "cos": math.cos, "sqrt": math.sqrt, "acos": math.acos, "asin": math.asin, "max": max, "min": min, "DEG": math.pi/180}, dict(s.p)))
    def pt(s, p): return [s.ev(p[0]), s.ev(p[1])]
    # ---- sketches
    def sketch(s, name, plane="XY", offset=None):
        d = {"plane": plane, "name": name}
        if offset is not None: d["offset"] = offset
        s.na = s.nl = s.nc = 0; s.cmd("sketch.create", **d)
    def arc(s, a, m, b): s.na += 1; s.cmd("sketch.arc.three_point", start=a, through=m, end=b); return f"a{s.na}"
    def line(s, a, b): s.nl += 1; s.cmd("sketch.line", points=[a, b]); return f"l{s.nl}"
    def circle(s, c, r):
        s.nc += 1
        s.cmd("sketch.draw.dimensioned", command="sketch.circle.center", params={"center": c, "radius": s.ev(r)}, dimensions={"radius": r})
    def end(s): s.cmd("sketch.solve"); s.cmd("sketch.finish")
    def dump(s, path): json.dump({"commands": s.c}, open(path, "w"), indent=0)
