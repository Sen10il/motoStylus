#!/usr/bin/env python3
"""Moto stylus, concept C (karambit) with the compliant open ring. Writes a SolidCraft command script.

Usage: python3 gen_stylus.py [stylus|holder|all] out.json
Axes: +X runs from the tip to the ring, +Y is across the pen, +Z points away from the bike.
The shank follows a circle of radius Rc centred on (X0, -Rc). "Station" s is the distance along that circle.
"""
import math, os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from sclib import Script

def params(S):
    P = S.param
    # measured by Scotty 2026-12-22
    P("TipID", "3.6 mm", "Silicone tip bore. MEASURED by Scotty")
    P("TipIn", "5 mm", "Tip length held inside the pen. MEASURED by Scotty")
    P("TipOD", "6 mm", "Silicone tip outside diameter. ASSUMED: measure and change")
    # shank
    P("X0", "50 mm", "Where the shank curve is level"); P("Rc", "150 mm", "Shank curve radius")
    P("W", "5.6 mm", "Half width of the shank at X0"); P("Tap", "3.7 mm", "Taper: sideways shift of the two edge arcs")
    P("PenT", "9 mm", "Pen thickness"); P("sN", "8 mm", "Station of the nose face"); P("BlendU", "14 mm", "Blend radius, thumb side"); P("BlendL", "10 mm", "Blend radius, ring side")
    P("RU", "sqrt((Rc+W)^2+Tap^2)", "Upper edge arc"); P("RL", "sqrt((Rc-W)^2+Tap^2)", "Lower edge arc")
    # ring
    P("RingR", "14 mm", "Ring bore radius. ASSUMED: from a 24 mm gloved finger"); P("RingT", "5 mm", "Ring thickness")
    P("sO", "103.9 mm", "Station of the ring centre"); P("tO", "-5 mm", "Ring centre offset")
    P("GapA", "35 deg", "Ring gap: start angle"); P("GapB", "105 deg", "Ring gap: end angle")
    P("FlexT", "2.6 mm", "Thickness of the flex section. SETS THE RELEASE LOAD"); P("FlexA", "-131 deg", "Flex section: root end"); P("FlexB", "-63 deg", "Flex section: arm end")
    P("FlexR", "4 mm", "Rounds at both ends of the flex section")
    P("EdgeC", "0.9 mm", "Edge facet, across the pen"); P("EdgeZ", "2.2 mm", "Edge facet, down the side")
    # tip lock
    P("PocketD", "TipOD", "Tip pocket. A bare: TipOD. B thread-wrapped: TipOD+0.7. C metal tube: TipOD+1.0"); P("StudD", "3.5 mm", "Hole that an M4 stud cuts its own thread in"); P("StudL", "18 mm", "Depth of the stud hole from the nose")
    # catch
    P("sG", "44 mm", "Station of the catch groove"); P("GrR", "2.7 mm", "Catch groove radius"); P("GrD", "0.9 mm", "Catch groove depth")
    P("RO", "Rc+tO"); P("OX", f"X0+RO*sin({A('sO')})", "Ring centre X"); P("OY", f"-Rc+RO*cos({A('sO')})", "Ring centre Y"); P("Rot", f"-1*({A('sO')})", "Ring frame angle")

def A(s): return f"({s}-X0)/Rc*57.29578 deg"
def edge(R, sign, s):      # point on a shank edge arc (radius parameter R) at station s
    a = A(s); r = f"({sign}Tap*sin({a})+sqrt({R}^2-(Tap*cos({a}))^2))"
    return (f"X0+{r}*sin({a})", f"-Rc+{r}*cos({a})")
U = lambda s: edge("RU", "", s); L = lambda s: edge("RL", "-1*", s)
def mid(s, t): return (f"X0+(Rc+{t})*sin({A(s)})", f"-Rc+(Rc+{t})*cos({A(s)})")
def ring(r, a): return (f"OX+({r})*cos(Rot+{a})", f"OY+({r})*sin(Rot+{a})")

def blend(S, n, C, dC, R, rb, side):
    """Circle of radius rb tangent to the ring's outside and to a shank edge arc (centre C, blend centre dC from it).
    Adds the parameters {n}X, {n}Y (centre) and returns its start on the shank, middle and end on the ring."""
    P = S.param; ro = "(RingR+RingT)"; cx, cy = C
    P(f"{n}d", f"sqrt((OX-({cx}))^2+(OY-({cy}))^2)"); P(f"{n}a", f"(({dC})^2-({ro}+{rb})^2+{n}d^2)/(2*{n}d)"); P(f"{n}h", f"sqrt(({dC})^2-{n}a^2)")
    P(f"{n}X", f"{cx}+({n}a*(OX-({cx}))-({side}1*{n}h)*(OY-({cy})))/{n}d", "Blend centre X"); P(f"{n}Y", f"{cy}+({n}a*(OY-({cy}))+({side}1*{n}h)*(OX-({cx})))/{n}d", "Blend centre Y")
    P(f"{n}sx", f"{cx}+({n}X-({cx}))*{R}/({dC})"); P(f"{n}sy", f"{cy}+({n}Y-({cy}))*{R}/({dC})")
    P(f"{n}rx", f"OX+({n}X-OX)*{ro}/({ro}+{rb})"); P(f"{n}ry", f"OY+({n}Y-OY)*{ro}/({ro}+{rb})")
    P(f"{n}mx", f"({n}sx+{n}rx)/2-{n}X"); P(f"{n}my", f"({n}sy+{n}ry)/2-{n}Y"); P(f"{n}ml", f"sqrt({n}mx^2+{n}my^2)")
    return (f"{n}sx", f"{n}sy"), (f"{n}X+{n}mx*{rb}/{n}ml", f"{n}Y+{n}my*{rb}/{n}ml"), (f"{n}rx", f"{n}ry")

def arcmid(S, n, c, r, a, b):
    """Middle of the short arc of radius r about c between points a and b (adds the parameters {n}x, {n}y, {n}l)."""
    S.param(f"{n}x", f"(({a[0]})+({b[0]}))/2-({c[0]})"); S.param(f"{n}y", f"(({a[1]})+({b[1]}))/2-({c[1]})"); S.param(f"{n}l", f"sqrt({n}x^2+{n}y^2)")
    return (f"{c[0]}+{n}x*({r})/{n}l", f"{c[1]}+{n}y*({r})/{n}l")

def step(S, n, a, sg):
    """S-curve from the ring's outside down to the flex section at angle a. sg: which way the full ring lies."""
    P = S.param; ro, rf = "(RingR+RingT)", "(RingR+FlexT)"
    if "FlexS" not in S.p: P("FlexS", f"acos((({rf}+FlexR)^2+({ro}-FlexR)^2-(2*FlexR)^2)/(2*({rf}+FlexR)*({ro}-FlexR)))", "Angle taken by each S-curve")
    b = f"({a}{sg}FlexS)"; ci = ring(f"{rf}+FlexR", a); co = ring(f"{ro}-FlexR", b)
    P(f"{n}cx", ci[0]); P(f"{n}cy", ci[1]); P(f"{n}ox", co[0]); P(f"{n}oy", co[1]); ci, co = (f"{n}cx", f"{n}cy"), (f"{n}ox", f"{n}oy")
    on, fl = ring(ro, b), ring(rf, a); j = (f"({ci[0]}+{co[0]})/2", f"({ci[1]}+{co[1]})/2")
    return on, arcmid(S, n+"p", co, "FlexR", on, j), j, arcmid(S, n+"q", ci, "FlexR", j, fl), fl

def outline(S, name):
    """The whole pen outline as one tangent profile: shank, blends, open ring."""
    up = blend(S, "BU", ("X0+Tap", "-1*Rc"), "RU+BlendU", "RU", "BlendU", "+"); lo = blend(S, "BL", ("X0-Tap", "-1*Rc"), "RL-BlendL", "RL", "BlendL", "+")
    ro, ri, rm = "RingR+RingT", "RingR", "RingR+RingT/2"
    S.param("ARmx", f"(BUrx+({ring(ro, 'GapB')[0]}))/2-OX"); S.param("ARmy", f"(BUry+({ring(ro, 'GapB')[1]}))/2-OY"); S.param("ARl", "sqrt(ARmx^2+ARmy^2)")
    fb, fa = step(S, "FB", "FlexB", "+"), step(S, "FA", "FlexA", "-")
    al = arcmid(S, "AL", ("OX", "OY"), ro, fa[0], lo[2])
    S.sketch(name)
    a1 = S.arc(U("sN"), U("(sN+70 mm)/2"), up[0]); a2 = S.arc(f"{a1}.end", up[1], up[2])
    a3 = S.arc(f"{a2}.end", ("OX+ARmx*(RingR+RingT)/ARl", "OY+ARmy*(RingR+RingT)/ARl"), ring(ro, "GapB"))
    a4 = S.arc(f"{a3}.end", tipend("GapB", -1), ring(ri, "GapB")); a5 = S.arc(f"{a4}.end", ring(ri, "(GapB+GapA+360 deg)/2"), ring(ri, "GapA"))
    a6 = S.arc(f"{a5}.end", tipend("GapA", 1), ring(ro, "GapA"))
    q = f"{a6}.end"
    for m, e in ((ring(ro, "(GapA+FlexB+FlexS)/2"), fb[0]), (fb[1], fb[2]), (fb[3], fb[4]), (ring("RingR+FlexT", "(FlexA+FlexB)/2"), fa[4]), (fa[3], fa[2]), (fa[1], fa[0])): q = S.arc(q, m, e)+".end"
    a7 = S.arc(q, al, lo[2])
    a8 = S.arc(f"{a7}.end", lo[1], lo[0]); a9 = S.arc(f"{a8}.end", L("(sN+70 mm)/2"), L("sN")); S.line(f"{a9}.end", f"{a1}.start"); S.end()

def stylus(S):
    ev = S.ev; h = ev("PenT")/2; top = lambda p, z=h: [*S.pt(p), z]
    outline(S, "Stylus outline")
    S.cmd("solid.extrude", sketch="Stylus outline", distance="PenT", direction="symmetric", name="Body", body_name="Stylus")
    S.cmd("solid.fillet", edges=[top(U("sN"), 0), top(L("sN"), 0)], radius="1.5 mm", name="Nose corners")
    # one facet all the way round, front and back: 0.9 mm across, 2.2 mm down the side (steeper than 45 degrees, so it prints clean)
    S.cmd("solid.chamfer", edges=[top(U("30"))], distance="EdgeC", distance2="EdgeZ", name="Front facet")
    S.cmd("solid.chamfer", edges=[top(U("30"), -h)], distance="EdgeC", distance2="EdgeZ", flip=True, name="Back facet")
    return S

def tipend(g, sg):         # outermost point of a rounded ring end
    k = f"(Rot+{g})"; d = "RingT/2"; r = "(RingR+RingT/2)"
    s1, s2 = ("+", "-") if sg < 0 else ("-", "+")
    return (f"OX+{r}*cos{k}{s1}{d}*sin{k}", f"OY+{r}*sin{k}{s2}{d}*cos{k}")

if __name__ == "__main__":
    S = Script(); params(S); stylus(S); S.dump(sys.argv[2])
