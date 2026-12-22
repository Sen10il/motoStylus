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

TIP_OUT = 8.5   # mm of tip that shows in front of the nose. ASSUMED until a tip is measured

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
    # thumb grip and stripe
    P("sT", "59 mm", "Station of the first thumb scallop"); P("GripP", "4 mm", "Scallop pitch"); P("GripR", "2.2 mm", "Scallop radius"); P("GripD", "0.7 mm", "Scallop depth")
    P("StrA", "60 mm", "Stripe start"); P("StrB", "78 mm", "Stripe end"); P("StrW", "2.4 mm", "Stripe width"); P("StrD", "1.2 mm", "Stripe depth")
    P("RO", "Rc+tO"); P("OX", f"X0+RO*sin({A('sO')})", "Ring centre X"); P("OY", f"-Rc+RO*cos({A('sO')})", "Ring centre Y"); P("Rot", f"-1*({A('sO')})", "Ring frame angle")

def holder_params(S):
    P = S.param
    P("Fit", "0.3 mm", "Side gap between pen and holder"); P("FitZ", "0.3 mm", "Gap above and below the pen"); P("Wall", "3.6 mm", "Side wall"); P("Floor", "3 mm", "Floor over the tape")
    P("LeafT", "2.8 mm", "Catch leaf thickness = front wall. SETS THE HOLDING FORCE"); P("LeafW", "6.6 mm", "Catch leaf width"); P("SlotW", "1.2 mm", "Slot beside the leaf"); P("sL", "21 mm", "Station of the leaf root")
    P("sH0", "-4.5 mm", "Holder bottom end"); P("sH1", "56 mm", "Holder mouth"); P("FlOut", "3.5 mm", "Base flange overhang"); P("FlT", "1.6 mm", "Base flange edge")
    P("Facet", "3 mm", "Front facet of the sheath"); P("sF", "46 mm", "Funnel starts here"); P("FunW", "9.4 mm", "Funnel half width at its outer end"); P("FunU", "6.4 mm", "Funnel height toward the leaf"); P("FunD", "6.7 mm", "Funnel depth toward the tape")
    P("MouthR", "0.9 mm", "Round on the mouth and the leaf end")
    P("Bump", "1.05 mm", "Bump depth below the front of the pen"); P("BumpR", "2.6 mm", "Bump radius"); P("sTab", "48.8 mm", "Station of the thumb tab"); P("Seat", "0.2 mm", "Bump sits this far toward the tip, so it pushes the pen home")
    P("Zc", "PenT/2+FitZ"); P("Zb", "0-Zc-Floor", "Tape face"); P("Zt", "Zc+LeafT", "Front face")

def shell_outline(S, name, d, s0, s1, offset):
    """Closed outline that follows the pen's edges at a distance d, from station s0 to s1."""
    m = f"(({s0})+({s1}))/2"; S.sketch(name, offset=offset)
    a = S.arc(edge(f"(RU+{d})", "", s0), edge(f"(RU+{d})", "", m), edge(f"(RU+{d})", "", s1)); b = S.arc(edge(f"(RL-{d})", "-1*", s0), edge(f"(RL-{d})", "-1*", m), edge(f"(RL-{d})", "-1*", s1))
    S.line(f"{a}.end", f"{b}.end"); S.line(f"{b}.start", f"{a}.start"); S.end()

def holder(S, bump=True):
    ev = S.ev; H = ["Holder"]; zb, zt, zc = ev("Zb"), ev("Zt"), ev("Zc"); m1 = ev("sH1")
    up = lambda d, s, z: [*S.pt(edge(f"(RU+{d})", "", s)), z]; lo = lambda d, s, z: [*S.pt(edge(f"(RL-{d})", "-1*", s)), z]
    fx = lambda s, t, z: [*S.pt(mid(str(s), f"({t})")), z]     # a point at station s, t across, height z
    fil = lambda name, e, rad, **k: S.cmd("solid.fillet", edges=e, radius=rad, body="Holder", name=name, **k)
    d = "(Fit+Wall)"; f = "(Fit+Wall+FlOut)"; s0, s1 = "(sH0-3 mm)", "(sH1+3 mm)"; w = ev("W+Fit+Wall"); hw = lambda s, dd=d: math.dist(S.pt(edge(f"(RU+{dd})", "", str(s))), S.pt(mid(str(s), "0 mm")))
    # the front facet runs past the mouth and is then cut square, so the leaf keeps its thickness to the end
    shell_outline(S, "Sheath outline", d, "sH0", "(sH1+7 mm)", "Zb"); S.cmd("solid.extrude", sketch="Sheath outline", distance="Zt-Zb", operation="new", name="Sheath", body_name="Holder")
    fil("Sheath bottom corners", [up(d, "sH0", 0), lo(d, "sH0", 0)], "4.2 mm")
    S.cmd("solid.chamfer", edges=[up(d, "25", zt)], distance="Facet", body="Holder", name="Sheath front facet")
    F = ev("Facet"); fil("Facet softening", [up(d, "25", zt-F)], "2 mm")
    shell_outline(S, "Mouth trim", "(Fit+Wall+2 mm)", "sH1", "(sH1+12 mm)", "Zb-1 mm"); S.cmd("solid.extrude", sketch="Mouth trim", distance="Zt-Zb+2 mm", operation="cut", targets=H, name="Mouth trim cut")
    fil("Mouth rounds", [fx(m1, 0, zt)], "MouthR")
    # base: the 45 degree skirt runs up into the wall
    shell_outline(S, "Base outline", f, s0, s1, "Zb"); S.cmd("solid.extrude", sketch="Base outline", distance="FlT+FlOut+1 mm", operation="new", name="Base", body_name="BaseTmp")
    S.cmd("solid.fillet", edges=[up(f, s0, zb+1), lo(f, s0, zb+1), up(f, s1, zb+1), lo(f, s1, zb+1)], radius="7 mm", body="BaseTmp", name="Base corners")
    S.cmd("solid.chamfer", edges=[up(f, "25", zb+ev("FlT+FlOut+1 mm"))], distance="FlOut+1 mm", body="BaseTmp", name="Base skirt")
    S.cmd("solid.fillet", edges=[up(f, "25", zb+ev("FlT"))], radius="1.5 mm", body="BaseTmp", name="Skirt edge round")
    S.cmd("solid.fillet", edges=[up(f, "25", zb)], radius="0.5 mm", body="BaseTmp", name="Tape face edge round")
    S.cmd("solid.combine", target="Holder", tools=["BaseTmp"], operation="join", name="Join base")
    fil("Base blend", [up(d, "25", zb+ev("FlT+FlOut"))], "2 mm")
    # the pen slides in from the mouth and its nose stops on a ledge; the tip hangs free in a smaller chamber that drains at the bottom
    shell_outline(S, "Pen channel", "Fit", "(sN-0.2 mm)", "(sH1+8 mm)", "0-Zc"); S.cmd("solid.extrude", sketch="Pen channel", distance="2*Zc", operation="cut", targets=H, name="Pen channel cut")
    shell_outline(S, "Tip chamber", "(0-0.9 mm)", "(sH0-8 mm)", "(sN+1 mm)", "0-3.5 mm"); S.cmd("solid.extrude", sketch="Tip chamber", distance="7 mm", operation="cut", targets=H, name="Tip chamber cut")
    # funnel: a loft from just inside the channel to a wide opening past the base, so the pen can be stabbed in without aiming
    def section(name, s, side, zu, zd, c):
        a = A(s); o = mid(s, "0 mm"); n_ = ev(a); S.sketch(name, plane={"origin": [o[0], o[1], "0 mm"], "x_dir": [math.sin(n_), math.cos(n_), 0], "y_dir": [0, 0, 1]})
        k = [[f"0-({side})", f"0-({zd})"], [side, f"0-({zd})"], [side, f"{zu}-{c}"], [f"{side}-{c}", zu], [f"0-({side}-{c})", zu], [f"0-({side})", f"{zu}-{c}"]]
        for q in range(6): S.line(k[q] if q == 0 else f"l{q}.end", k[q+1] if q < 5 else "l1.start")
        S.end()
    section("Funnel inner", "sF", "(W+Fit-0.25 mm)", "(Zc-0.1 mm)", "(Zc-0.1 mm)", "(0.6 mm+0*W)"); section("Funnel outer", "(sH1+4 mm)", "FunW", "FunU", "FunD", "(3 mm+0*W)")
    S.cmd("solid.loft", sections=[{"sketch": "Funnel inner"}, {"sketch": "Funnel outer"}], operation="cut", targets=H, name="Funnel")
    # spring leaf: two slots through the front wall, open at the mouth
    S.sketch("Leaf slots", offset="Zc-1 mm"); a, b, m = "sL", "(sH1+8 mm)", "(sL+sH1+8 mm)/2"
    for g in ("", "0-"):
        i, o, c = f"({g}LeafW/2)", f"({g}(LeafW/2+SlotW))", f"({g}(LeafW/2+SlotW/2))"
        x = S.arc(mid(a, i), mid(m, i), mid(b, i)); y = S.arc(mid(a, o), mid(m, o), mid(b, o)); S.arc(f"{x}.start", mid(f"({a}-SlotW/2)", c), f"{y}.start"); S.line(f"{x}.end", f"{y}.end")
    S.end(); S.cmd("solid.extrude", sketch="Leaf slots", distance="LeafT+3 mm", operation="cut", targets=H, name="Leaf slots cut")
    S.cmd("solid.chamfer", edges=[fx(40, "LeafW/2", zt), fx(40, "LeafW/2+SlotW", zt), fx(40, "0-LeafW/2", zt), fx(40, "0-(LeafW/2+SlotW)", zt)], distance="0.4 mm", body="Holder", name="Leaf slot edges")
    # bump under the leaf
    g = ev(A("sG-Seat")); c = mid("(sG-Seat)", "0 mm"); zt0 = "(PenT/2-Bump)"; k = "sqrt(BumpR^2-(BumpR-(Zc+0.5 mm-(PenT/2-Bump)))^2)"
    if bump: S.sketch("Catch bump", plane={"origin": [c[0], c[1], "0 mm"], "x_dir": [math.cos(g), -math.sin(g), 0], "y_dir": [0, 0, 1]})
    if bump: q = S.arc([f"0-{k}", "Zc+0.5 mm"], ["0*Zc", zt0], [k, "Zc+0.5 mm"]); S.line(f"{q}.end", f"{q}.start"); S.end()
    if bump: S.cmd("solid.extrude", sketch="Catch bump", distance="LeafW-0.8 mm", direction="symmetric", operation="join", targets=H, name="Catch bump body")
    # ---- last sharp edges
    k56 = (m1-ev("sF"))/(m1+4-ev("sF")); k59 = (m1+3-ev("sF"))/(m1+4-ev("sF")); lin = lambda a, b, k: a+(b-a)*k
    zu = lin(zc-0.1, ev("FunU"), k56); fw = lin(ev("W+Fit-0.25 mm"), ev("FunW"), k56); zd = -lin(zc-0.1, ev("FunD"), k59); lw, sw = ev("LeafW/2"), ev("LeafW/2+SlotW")
    fil("Leaf end underside", [fx(m1, 0, zu)], "0.4 mm", tangent_chain=False)
    fil("Funnel side edges", [fx(m1, fw, -1), fx(m1, -fw, -1)], "0.3 mm", tangent_chain=False)
    fil("Funnel floor edge", [fx(m1+3, 0, zd)], "0.3 mm")
    section("Drain inner", "(sH0+0.8 mm)", "(3.3 mm+0*W)", "(3.4 mm+0*W)", "(3.4 mm+0*W)", "(0.5 mm+0*W)"); section("Drain outer", "(sH0-1 mm)", "(5.1 mm+0*W)", "(5.2 mm+0*W)", "(5.2 mm+0*W)", "(0.5 mm+0*W)")
    S.cmd("solid.loft", sections=[{"sketch": "Drain inner"}, {"sketch": "Drain outer"}], operation="cut", targets=H, name="Drain flare")
    # socket for the thumb tab
    c = mid("sTab", "0 mm"); S.cmd("solid.hole", position=[c[0], c[1], "Zt"], direction=[0, 0, -1], diameter="3.2 mm", depth="2.3 mm", name="Tab socket")

def tab(S):
    ev = S.ev; g = ev(A("sTab")); c = mid("sTab", "0 mm"); zt = ev("Zt"); n = S.pt(c); X = [math.cos(g), -math.sin(g)]; Y = [math.sin(g), math.cos(g)]
    at = lambda x, y, z: [n[0]+x*X[0]+y*Y[0], n[1]+x*X[1]+y*Y[1], z]
    S.sketch("Tab outline", plane={"origin": [c[0], c[1], "Zt"], "x_dir": [*X, 0], "y_dir": [*Y, 0]})
    S.cmd("sketch.draw.dimensioned", command="sketch.rectangle.center", params={"center": [0, 0], "corner": [3, 3]}, dimensions={"width": "6 mm", "height": "6 mm"}); S.end()
    S.cmd("solid.extrude", sketch="Tab outline", distance="2.2 mm", operation="new", name="Tab", body_name="Tab")
    S.cmd("solid.fillet", edges=[at(x, y, zt+1) for x in (-3, 3) for y in (-3, 3)], radius="1.6 mm", body="Tab", name="Tab corners")
    S.cmd("solid.fillet", edges=[at(3, 0, zt+2.2)], radius="0.8 mm", body="Tab", name="Tab top round")
    S.cmd("solid.cylinder", base=[c[0], c[1], "Zt-2 mm"], diameter="3 mm", height="3 mm", operation="join", targets=["Tab"], name="Tab peg")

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
    a1 = S.arc(U("sN-2 mm"), U("(sN+70 mm)/2"), up[0]); a2 = S.arc(f"{a1}.end", up[1], up[2])
    a3 = S.arc(f"{a2}.end", ("OX+ARmx*(RingR+RingT)/ARl", "OY+ARmy*(RingR+RingT)/ARl"), ring(ro, "GapB"))
    a4 = S.arc(f"{a3}.end", tipend("GapB", -1), ring(ri, "GapB")); a5 = S.arc(f"{a4}.end", ring(ri, "(GapB+GapA+360 deg)/2"), ring(ri, "GapA"))
    a6 = S.arc(f"{a5}.end", tipend("GapA", 1), ring(ro, "GapA"))
    q = f"{a6}.end"
    for m, e in ((ring(ro, "(GapA+FlexB+FlexS)/2"), fb[0]), (fb[1], fb[2]), (fb[3], fb[4]), (ring("RingR+FlexT", "(FlexA+FlexB)/2"), fa[4]), (fa[3], fa[2]), (fa[1], fa[0])): q = S.arc(q, m, e)+".end"
    a7 = S.arc(q, al, lo[2])
    a8 = S.arc(f"{a7}.end", lo[1], lo[0]); a9 = S.arc(f"{a8}.end", L("(sN+70 mm)/2"), L("sN-2 mm")); S.line(f"{a9}.end", f"{a1}.start"); S.end()

def stylus(S, plain=False):
    ev = S.ev; h = ev("PenT")/2; top = lambda p, z=h: [*S.pt(p), z]
    outline(S, "Stylus outline")
    S.cmd("solid.extrude", sketch="Stylus outline", distance="PenT", direction="symmetric", name="Body", body_name="Stylus")
    # one facet all the way round, front and back: 0.9 mm across, 2.2 mm down the side (steeper than 45 degrees, so it prints clean)
    S.cmd("solid.chamfer", edges=[top(U("30"))], distance="EdgeC", distance2="EdgeZ", name="Front facet")
    S.cmd("solid.chamfer", edges=[top(U("30"), -h)], distance="EdgeC", distance2="EdgeZ", flip=True, name="Back facet")
    # cut the nose square, so the facets do not eat into the face round the tip pocket, then round it
    shell_outline(S, "Nose trim", "2 mm", "(sN-6 mm)", "sN", "0-PenT/2-1 mm"); S.cmd("solid.extrude", sketch="Nose trim", distance="PenT+2 mm", operation="cut", targets=["Stylus"], name="Nose trim cut")
    if plain: return S
    # ---- tip lock: a counterbored hole from the nose. An M4 stud cuts its thread in the narrow part; the tip's skirt sits in the pocket
    a = ev(A("sN")); ax = [math.cos(a), -math.sin(a), 0]; n = S.pt(mid("sN", "0 mm"))
    S.cmd("solid.hole", position=[f"{mid('sN','0 mm')[0]}", f"{mid('sN','0 mm')[1]}", "0 mm"], direction=ax, diameter="StudD", depth="StudL", type="counterbore", cb_diameter="PocketD", cb_depth="TipIn", name="Tip lock")
    S.cmd("solid.fillet", edges=[top(mid("sN", "0 mm")), top(mid("sN", "0 mm"), -h), top(U("sN"), 0), top(L("sN"), 0)]+nose_facets(S), radius="0.7 mm", tangent_chain=False, name="Nose rounds")
    S.cmd("solid.chamfer", edges=[[n[0]+ax[1]*ev("PocketD")/2, n[1]-ax[0]*ev("PocketD")/2, 0]], distance="0.25 mm", name="Pocket rim")
    # a small hole from the back into the end of the stud hole, so copper tape or a wire can touch the metal stud
    q = "sN+StudL-2.5 mm"
    S.cmd("solid.hole", position=[f"{mid('sN','0 mm')[0]}+(StudL-2.5 mm)*{ax[0]:.6f}", f"{mid('sN','0 mm')[1]}+(StudL-2.5 mm)*{ax[1]:.6f}", "-PenT/2"], direction=[0, 0, 1], diameter="2.2 mm", depth="PenT/2", name="Contact hole")
    # ---- catch groove across the front
    g = ev(A("sG")); c = mid("sG", "0 mm")
    S.sketch("Catch groove", plane={"origin": [c[0], c[1], "0 mm"], "x_dir": [math.cos(g), -math.sin(g), 0], "y_dir": [0, 0, 1]})
    S.circle(["0*GrR", "PenT/2-GrD+GrR"], "GrR"); S.end()
    S.cmd("solid.extrude", sketch="Catch groove", distance="20 mm", direction="symmetric", operation="cut", targets=["Stylus"], name="Catch groove cut")
    w = math.sqrt(ev("GrR")**2-(ev("GrR")-ev("GrD"))**2)
    S.cmd("solid.fillet", edges=[[c0+k*w*v for c0, v in zip([*S.pt(c), h], [math.cos(g), -math.sin(g), 0])] for k in (-1, 1)], radius="0.5 mm", tangent_chain=False, name="Catch groove rounds")
    # ---- thumb grip: five shallow scallops
    S.sketch("Thumb grip")
    for k in range(5): S.circle(list(edge("(RU+GripR-GripD)", "", f"(sT+{k}*GripP)")), "GripR")
    S.end(); S.cmd("solid.extrude", sketch="Thumb grip", distance="PenT+2 mm", direction="symmetric", operation="cut", targets=["Stylus"], name="Thumb grip cut")
    pk = []
    for k in range(5):      # where each scallop meets the edge of the pen
        s0 = ev("sT")+k*ev("GripP"); cc = S.pt(edge("(RU+GripR-GripD)", "", str(s0)))
        for sg in (-1, 1):
            f = lambda s: math.dist(S.pt(U(str(s))), cc)-ev("GripR"); lo_, hi_ = s0, s0+sg*3.0
            for _ in range(50): m_ = (lo_+hi_)/2; lo_, hi_ = (m_, hi_) if f(m_) < 0 else (lo_, m_)
            pk.append(top(U(str(lo_)), 0))
    S.cmd("solid.fillet", edges=pk, radius="0.4 mm", tangent_chain=False, name="Thumb grip rounds")
    # ---- stripe: a groove on the front for a separate yellow inlay
    stripe(S, "Stripe groove", "0 mm"); S.cmd("solid.extrude", sketch="Stripe groove", distance="StrD", direction="negative", operation="cut", targets=["Stylus"], name="Stripe groove cut")
    return S

def stripe(S, name, gap):
    S.sketch(name, offset="PenT/2"); w = f"(StrW/2-{gap})"; a, b = "StrA", "StrB"
    x = S.arc(mid(a, w), mid(f"({a}+{b})/2", w), mid(b, w)); y = S.arc(f"{x}.end", mid(f"{b}+{w}", "0*StrW"), mid(b, f"(0-{w})"))
    z = S.arc(f"{y}.end", mid(f"({a}+{b})/2", f"(0-{w})"), mid(a, f"(0-{w})")); S.arc(f"{z}.end", mid(f"{a}-{w}", "0*StrW"), f"{x}.start"); S.end()

def inlay(S):
    stripe(S, "Stripe inlay", "0.1 mm")
    S.cmd("solid.extrude", sketch="Stripe inlay", distance="StrD", direction="negative", operation="new", name="Stripe inlay body", body_name="Stripe")

def refs(S):
    """Bought parts, for checks and pictures only: the silicone tip and the M4 x 16 stud."""
    a = S.ev(A("sN")); X = [math.cos(a), -math.sin(a), 0]; n = S.pt(mid("sN", "0 mm")); at = lambda d: [n[0]+d*X[0], n[1]+d*X[1], 0]
    r = S.ev("TipOD")/2
    S.cmd("solid.cylinder", base=at(-(TIP_OUT-r)), axis=X, radius=r, height=TIP_OUT-r+S.ev("TipIn"), operation="new", name="Tip skirt (ref)", body_name="Tip (ref)")
    S.cmd("solid.sphere", center=at(-(TIP_OUT-r)), radius=r, operation="join", targets=["Tip (ref)"], name="Tip dome (ref)")
    S.cmd("solid.cylinder", base=at(-0.5), axis=X, radius=2, height=5.5, operation="cut", targets=["Tip (ref)"], name="Tip bore (ref)")
    S.cmd("solid.cylinder", base=at(-0.5), axis=X, radius=1.75, height=16, operation="new", name="M4 stud (ref)", body_name="Stud (ref)")

def nose_test(S):
    """Three short noses to try the tip locks: 1 dot = A bare tip, 2 dots = B thread-wrapped, 3 dots = C metal tube."""
    for k, (n, extra) in enumerate((("A", "0 mm"), ("B", "0.7 mm"), ("C", "1.0 mm"))):
        y = 16*k; B = f"Nose {n}"; S.sketch(f"Nose {n} outline")
        S.cmd("sketch.draw.dimensioned", command="sketch.rectangle.two_point", params={"p0": [0, y], "p1": [24, y+9.2]}, dimensions={"width": "24 mm", "height": "9.2 mm"}); 
        if k: S.cmd("sketch.dimension", entities=["origin", "p1"], type="vertical", value=f"{y} mm");
        S.cmd("sketch.finish")
        S.cmd("solid.extrude", sketch=f"Nose {n} outline", distance="PenT", operation="new", name=B, body_name=B)
        S.cmd("solid.fillet", edges=[[0, y, 4.5], [0, y+9.2, 4.5], [24, y, 4.5], [24, y+9.2, 4.5]], radius="1.5 mm", body=B, name=f"{B} corners")
        S.cmd("solid.chamfer", edges=[[12, y, 9]], distance="EdgeC", distance2="EdgeZ", body=B, name=f"{B} front facet"); S.cmd("solid.chamfer", edges=[[12, y, 0]], distance="EdgeC", distance2="EdgeZ", flip=True, body=B, name=f"{B} back facet")
        S.cmd("solid.hole", position=[0, y+4.6, 4.5], direction=[1, 0, 0], diameter="StudD", depth="StudL", type="counterbore", cb_diameter=f"TipOD+{extra}", cb_depth="TipIn", name=f"{B} lock")
        for j in range(k+1): S.cmd("solid.cylinder", base=[13+3*j, y+4.6, 8.4], radius=0.8, height=2, operation="cut", targets=[B], name=f"{B} dot {j+1}")

def ring_test(S, dots):
    """The real ring on a short handle, with a hole for a luggage scale hook."""
    stylus(S, plain=True); S.cmd("solid.box", corner=[-5, -60, -10], length=68, width=100, height=20, operation="cut", targets=["Stylus"], name="Cut handle short")
    c = S.pt(mid("70", "0 mm")); S.cmd("solid.cylinder", base=[*c, -10], radius=2.5, height=20, operation="cut", targets=["Stylus"], name="Hook hole")
    for j in range(dots): S.cmd("solid.cylinder", base=[*S.pt(mid(str(76+2.6*j), "0 mm")), S.ev("PenT")/2-0.6], radius=0.8, height=2, operation="cut", targets=["Stylus"], name=f"Dot {j+1}")

def nose_facets(S):
    """Middle of the four facet edges on the nose face."""
    h = S.ev("PenT")/2; o = []
    for E, sg in ((U, 1), (L, -1)):
        e, c = S.pt(E("sN")), S.pt(mid("sN", "0 mm")); w = math.dist(e, c); f = (w-S.ev("EdgeC")/2)/w; p = [c[0]+(e[0]-c[0])*f, c[1]+(e[1]-c[1])*f]
        o += [[*p, h-S.ev("EdgeZ")/2], [*p, -h+S.ev("EdgeZ")/2]]
    return o

def tipend(g, sg):         # outermost point of a rounded ring end
    k = f"(Rot+{g})"; d = "RingT/2"; r = "(RingR+RingT/2)"
    s1, s2 = ("+", "-") if sg < 0 else ("-", "+")
    return (f"OX+{r}*cos{k}{s1}{d}*sin{k}", f"OY+{r}*sin{k}{s2}{d}*cos{k}")

if __name__ == "__main__":
    # gen_stylus.py WHAT out.json [NAME=EXPR ...]: a NAME=EXPR replaces that parameter's value
    what, out, S = sys.argv[1], sys.argv[2], Script(dict(a.split("=", 1) for a in sys.argv[3:])); params(S); holder_params(S)
    if what in ("stylus", "all", "path"): stylus(S); inlay(S)
    if what in ("holder", "all", "path"): holder(S, bump=what != "path"); tab(S)     # path: no bump, to check the rest of the way in
    if what in ("all", "path"): refs(S)
    if what == "nose_test": nose_test(S)
    if what.startswith("ring_test"): ring_test(S, int(what[-1]))
    col = {"stylus": ["Stylus", "Stripe"], "holder": ["Holder", "Tab"], "all": ["Stylus", "Stripe", "Holder", "Tab", "Tip (ref)", "Stud (ref)"]}.get(what, [])
    for b in col: S.cmd("appearance.assign", bodies=[b], color={"Stylus": "#e8e6e0", "Holder": "#4a4f56", "Tip (ref)": "#26282b", "Stud (ref)": "#b0b4b8"}.get(b, "#f0b010"))
    S.cmd("browser.visibility", folder="sketches", visible=False)      # they are still in the tree; show one to edit it
    S.dump(out)
