#!/usr/bin/env python3
"""Moto stylus, concept A (Pilen) with an open ring that flexes. Writes a SolidCraft command script.

Usage: python3 gen_pilen.py WHAT out.json [ring=N|K] [NAME=EXPR ...]     WHAT: stylus | core | holder | adapter | all | path | ring_test | tip_test
Rings: N = short narrow neck, K = the long thin section of the Karambit.
Axes: +X runs from the tip to the ring, +Y across the pen, +Z away from the bike. The pen's back is Z 0.
Both parts print as they lie in the model: pen on its back, holder on its tape face, no supports.
"""
import math, os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from sclib import Script
import clip, joint, pressfit, tiplock

RINGS = {"N": {"FlexT": "2.3 mm", "FlexA": "-99 deg", "FlexB": "-67 deg", "FlexRi": "11 mm", "GapA": "38 deg", "GapB": "108 deg"},
         "K": {"FlexT": "2.7 mm", "FlexA": "-101 deg", "FlexB": "-38 deg", "FlexRi": "4 mm", "GapA": "41 deg", "GapB": "111 deg"}}
ACCENT, HOLDER, BODY = "#F07A18", "#1b1c1e", "#3a3f45"      # orange, black, graphite

def params(S, ring):
    P = S.param
    # ---- measure these and type them in: they are favourites, so SolidCraft lists them first
    P("TipDomeD", "8 mm", "Silicone tip: widest diameter outside the pen. From memory: check it. Up to 9 mm fits with no other change", fav=True)
    P("TipOD", "6 mm", "Silicone tip: diameter of the part inside the pen. ASSUMED: measure it", fav=True)
    P("TipOut", "8.5 mm", "Silicone tip: length that shows. ASSUMED: measure it", fav=True)
    P("TipIn", "5 mm", "Silicone tip: length held inside the pen. MEASURED by Scotty", fav=True); P("TipID", "3.6 mm", "Silicone tip bore. MEASURED by Scotty")
    P("RingR", "16 mm", "Ring hole radius. Glove measured 26 x 30 mm by Scotty: 30/2 + 1", fav=True); P("Len", "120 mm", "Length from tip to ring", fav=True)
    tiplock.params(S, "0.55 mm", "0.95 mm", "0.7 mm")      # grip 0.55: found by printing it
    P("TipRoom", "TipDomeD/2+0.4 mm", "Half width of the space for the tip"); P("PenT", "max(9.6 mm, PocketD+2.4 mm)", "Pen thickness: grows by itself for a pocket over 7.2 mm"); P("sN", "8 mm", "Nose face"); P("sS", "52 mm", "Widest point of the arrow")
    P("WN", "max(6 mm, TipRoom+1.1 mm, TSeat+THeadH)", "Half width of the arrow at the nose, before the taper"); P("WS", "WN+2.3 mm", "Half width at the widest point"); P("WV", "WN+0.4 mm", "Half width at the waist")
    P("NoseR", "max(TipDomeD/2+0.7 mm, PocketD/2+1.2 mm)", "Nose: radius at the end, 0.7 outside the silicone. It stops on the ledge beside the tip"); P("NoseL", "6 mm", "Nose: length of the taper. Longer looks slimmer, but the head of the tip screw then stands out")
    P("Facet", "2.4 mm", "45 degree facet on the shank. The holder's lips hook over it"); P("EdgeC", "0.8 mm", "Bevel everywhere else")
    P("RingT", "5 mm", "Ring thickness"); P("OX", "sN-TipOut+Len-RingR-RingT", "Ring centre"); P("PsiR", "125 deg", "Where the shoulder lines touch the ring")
    r = RINGS[ring]
    P("GapA", r["GapA"], "Ring gap: start angle"); P("GapB", r["GapB"], "Ring gap: end angle"); P("FlexT", r["FlexT"], "Neck thickness. SETS THE RELEASE LOAD", fav=True)
    P("FlexA", r["FlexA"], "Neck: shank end"); P("FlexB", r["FlexB"], "Neck: arm end"); P("FlexRi", r["FlexRi"], "Neck: hollow radius"); P("FlexRo", "4 mm", "Neck: outer round")
    P("BandH", "2 mm", "Accent band height: second colour change at BandZ+BandH"); P("BandZ", "(PenT-BandH)/2", "Accent band starts here: first colour change"); P("BandD", "0.25 mm", "Accent band sits this far in")
    P("sG", "44 mm", "Catch groove"); P("GrR", "2.7 mm", "Catch groove radius"); P("GrD", "0.55 mm", "Catch groove depth")
    # holder
    P("Fit", "0.3 mm", "Side gap"); P("Lift", "0.35 mm", "Gap under the pen: the tongue holds it up against the lips"); P("LipGap", "0.04 mm", "Gap at the lips, measured straight up"); P("LipO", "1.4 mm", "How far each lip reaches over the pen")
    P("Floor", "4 mm", "Floor thickness: room for the screw head"); P("TonT", "2.4 mm", "Tongue thickness. SETS THE HOLDING FORCE"); P("Front", "1.8 mm", "Holder front stands this far above the pen")
    P("sH0", "-4.5 mm", "Holder bottom end"); P("sH1", "56 mm", "Holder mouth"); P("HW0", "WN+2.7 mm", "Half width of the front at the bottom"); P("HW1", "WS+4.7 mm", "Half width of the front at the mouth"); P("Draft", "5 deg", "Side walls lean out toward the tape"); P("HFacet", "1.6 mm", "Holder front bevel")
    P("TonW", "6.6 mm", "Tongue width"); P("SlotW", "1.2 mm", "Slot round the tongue"); P("sT0", "20 mm", "Tongue root"); P("sT1", "46.8 mm", "Tongue end"); P("BumpH", "1.2 mm", "Bump height above the floor"); P("BumpR", "2.6 mm", "Bump radius"); P("Seat", "0.15 mm", "Bump sits this far toward the tip, so it pushes the pen home")
    P("sA", "5.5 mm", "Point of the window"); P("WinN", "WN-Facet-0.4 mm+LipGap+0.06 mm", "Half width of the window over the nose: wide enough to leave no flat ceiling"); P("sB", "25 mm", "Window reaches full width"); P("sD", "47 mm", "Tray starts, front starts to slope"); P("Zm", "5 mm", "Front height at the mouth"); P("FlareW", "2.6 mm", "Tray sides open this much in every 10 mm"); P("Ramp", "1.7 mm", "Tray floor drops this much")
    P("Zf", "PenT+Front", "Holder front"); P("Zo", "0-Lift", "Holder floor"); P("Zb", "Zo-Floor", "Tape face"); P("Zt", "Zb+TonT", "Top of the tongue")
    P("sSc", "14.2 mm", "Screw"); joint.params(S)
    # the orange line on the holder's side walls: a slot and a printed strip, level with the stylus's accent band
    P("LineA", "3 mm", "Orange line: end near the tip"); P("LineB", "50.5 mm", "Orange line: end near the mouth", fav=True); P("LineW", "BandH", "Orange line: height. The same as the stylus's band"); P("LineZ", "PenT/2", "Orange line: level with the middle of the stylus")
    P("LineD", "1.2 mm", "Orange line: slot depth"); pressfit.params(S)
    clip.params(S)
    P("LineR", "(HW1-HW0)*(LineB-LineA)/(sH1-sH0)", "Orange line: how far the wall runs out over its length"); P("LineL", "sqrt((LineB-LineA)^2+LineR^2)", "Orange line: length along the wall")
    P("Slope", "(WS-WN)/(sS-sN)", "Arrow taper"); P("sC", "sD-(Fit+LipO)/(FlareW/(10 mm)-Slope)", "Lips start to open: one straight line from here to the mouth")

W = lambda s: f"(WN+Slope*(({s})-sN))"          # half width of the arrow at station s
def ring(r, a): return (f"OX+({r})*cos({a})", f"({r})*sin({a})")
def neg(p): return (p[0], f"0-({p[1]})")

def arcmid(S, n, c, r, a, b):
    S.param(f"{n}x", f"(({a[0]})+({b[0]}))/2-({c[0]})"); S.param(f"{n}y", f"(({a[1]})+({b[1]}))/2-({c[1]})"); S.param(f"{n}l", f"sqrt({n}x^2+{n}y^2)")
    return (f"{c[0]}+{n}x*({r})/{n}l", f"{c[1]}+{n}y*({r})/{n}l")

def corner(S, n, a, b, c, r):
    """Round the corner b between a and c with radius r: returns start, middle and end of the arc."""
    P = S.param
    P(f"{n}u", f"sqrt((({a[0]})-({b[0]}))^2+(({a[1]})-({b[1]}))^2)"); P(f"{n}v", f"sqrt((({c[0]})-({b[0]}))^2+(({c[1]})-({b[1]}))^2)")
    P(f"{n}ux", f"(({a[0]})-({b[0]}))/{n}u"); P(f"{n}uy", f"(({a[1]})-({b[1]}))/{n}u"); P(f"{n}vx", f"(({c[0]})-({b[0]}))/{n}v"); P(f"{n}vy", f"(({c[1]})-({b[1]}))/{n}v")
    P(f"{n}k", f"{n}ux*{n}vx+{n}uy*{n}vy"); P(f"{n}t", f"({r})*sqrt((1+{n}k)/(1-{n}k))"); P(f"{n}h", f"({r})/sqrt((1-{n}k)/2)-({r})"); P(f"{n}w", f"sqrt(({n}ux+{n}vx)^2+({n}uy+{n}vy)^2)")
    return (f"{b[0]}+{n}t*{n}ux", f"{b[1]}+{n}t*{n}uy"), (f"{b[0]}+{n}h*({n}ux+{n}vx)/{n}w", f"{b[1]}+{n}h*({n}uy+{n}vy)/{n}w"), (f"{b[0]}+{n}t*{n}vx", f"{b[1]}+{n}t*{n}vy")

def step(S, n, a, sg):
    """S-curve from the ring's outside down to the neck at angle a."""
    P = S.param; ro, rf = "(RingR+RingT)", "(RingR+FlexT)"
    if "FlexS" not in S.p: P("FlexS", f"acos((({rf}+FlexRi)^2+({ro}-FlexRo)^2-(FlexRi+FlexRo)^2)/(2*({rf}+FlexRi)*({ro}-FlexRo)))", "Angle taken by each S-curve")
    b = f"({a}{sg}FlexS)"; ci, co = ring(f"{rf}+FlexRi", a), ring(f"{ro}-FlexRo", b)
    P(f"{n}cx", ci[0]); P(f"{n}cy", ci[1]); P(f"{n}ox", co[0]); P(f"{n}oy", co[1]); ci, co = (f"{n}cx", f"{n}cy"), (f"{n}ox", f"{n}oy"); q = "FlexRi/(FlexRi+FlexRo)"
    on, fl = ring(ro, b), ring(rf, a); j = (f"{ci[0]}+({co[0]}-{ci[0]})*{q}", f"{ci[1]}+({co[1]}-{ci[1]})*{q}")
    return on, arcmid(S, n+"p", co, "FlexRo", on, j), j, arcmid(S, n+"q", ci, "FlexRi", j, fl), fl

def tipend(g, sg):
    d, r = "RingT/2", "(RingR+RingT/2)"; s1, s2 = ("+", "-") if sg < 0 else ("-", "+")
    return (f"OX+{r}*cos({g}){s1}{d}*sin({g})", f"{r}*sin({g}){s2}{d}*cos({g})")

def outline(S, name):
    """Whole pen outline: arrow, waist, shoulders, open ring. Returns the middle of every edge, for the accent colour."""
    ro, ri = "RingR+RingT", "RingR"
    S.param("TX", f"OX+({ro})*cos(PsiR)"); S.param("TY", f"({ro})*sin(PsiR)"); S.param("VX", "TX-(TY-WV)*sin(PsiR)/(0-cos(PsiR))", "Waist")
    p0, p1, v, t = ("sN-2 mm", W("sN-2 mm")), ("sS", "WS"), ("VX", "WV"), ("TX", "TY")
    c1, c2 = corner(S, "CS", p0, p1, v, "60 mm"), corner(S, "CV", p1, v, t, "14 mm")
    fb, fa = step(S, "FB", "FlexB", "+"), step(S, "FA", "FlexA", "-"); M = []
    S.sketch(name); q = None
    def L(a, b): nonlocal q; r = S.line(q or a, b); q = r+".end"; M.append(((S.pt(a)[0]+S.pt(b)[0])/2, (S.pt(a)[1]+S.pt(b)[1])/2)); return r
    def C(m, b): nonlocal q; r = S.arc(q, m, b); q = r+".end"; M.append(tuple(S.pt(m))); return r
    first = L(p0, c1[0]); C(c1[1], c1[2]); L(c1[2], c2[0]); C(c2[1], c2[2]); L(c2[2], t); C(ring(ro, "(PsiR+GapB)/2"), ring(ro, "GapB")); C(tipend("GapB", -1), ring(ri, "GapB"))
    C(ring(ri, "(GapB+GapA+360 deg)/2"), ring(ri, "GapA")); C(tipend("GapA", 1), ring(ro, "GapA"))
    C(ring(ro, "(GapA+FlexB+FlexS)/2"), fb[0]); C(fb[1], fb[2]); C(fb[3], fb[4]); C(ring("RingR+FlexT", "(FlexA+FlexB)/2"), fa[4]); C(fa[3], fa[2]); C(fa[1], fa[0])
    C(ring(ro, "(FlexA-FlexS-PsiR)/2"), neg(t)); L(neg(t), neg(c2[2])); C(neg(c2[1]), neg(c2[0])); L(neg(c2[0]), neg(c1[2])); C(neg(c1[1]), neg(c1[0])); L(neg(c1[0]), neg(p0))
    S.line(q, first+".start"); S.end(); return M

def band(S):
    # accent band: a shallow step round the edge, printed in the accent colour between two colour changes. It starts at the tip screw
    S.cmd("solid.extrude", sketch="Stylus outline", thin=True, thickness="BandD", side="inside", start_offset="BandZ", distance="BandH", operation="new", name="Accent band", body_name="BandTool")
    S.cmd("solid.box", corner=["sN-20 mm", "-20 mm", "-5 mm"], length="20 mm+TScrX", width="40 mm", height="PenT+10 mm", operation="cut", targets=["BandTool"], name="Accent band start")
    S.cmd("solid.combine", target="Stylus", tools=["BandTool"], operation="cut", name="Accent band cut")

def stylus(S, plain=False):
    ev = S.ev; T = ev("PenT"); m = ev("Slope"); n = math.hypot(1, m); one = ["Stylus"]
    M = outline(S, "Stylus outline")
    S.cmd("solid.extrude", sketch="Stylus outline", distance="PenT", name="Body", body_name="Stylus")
    p = [30, S.ev(W("30")), T]; S.cmd("solid.chamfer", edges=[p], distance="EdgeC", name="Front bevel"); S.cmd("solid.chamfer", edges=[[*p[:2], 0]], distance="EdgeC", name="Back bevel")
    # the arrow's wide facets: straight 45 degree cuts that run out by themselves where the outline turns in
    for sy, yn in ((1, "left"), (-1, "right")):
        for z, zs, zn in (("PenT", 1, "front"), ("0*PenT", -1, "back")):
            nm = f"Arrow facet {zn} {yn}"; S.sketch(nm, plane={"origin": ["sN-5 mm", f"{sy}*{W('sN-5 mm')}", z], "x_dir": [-m/n, sy/n, 0], "y_dir": [0, 0, zs]})
            S.line(["0-Facet-2 mm", "2 mm+0*Facet"], ["2 mm+0*Facet", "0-Facet-2 mm"]); S.line("l1.end", ["2 mm+0*Facet", "2 mm+0*PenT"]); S.line("l2.end", "l1.start"); S.end()
            S.cmd("solid.extrude", sketch=nm, distance="67 mm", direction="positive" if sy*zs > 0 else "negative", operation="cut", targets=one, name=nm+" cut")
    if plain: band(S); return M
    S.cmd("solid.box", corner=["sN-20 mm", "-20 mm", "-5 mm"], length="20 mm", width="40 mm", height="20 mm", operation="cut", targets=one, name="Nose trim")
    # the taper: a bullet shape turned round the tip's axis. It runs out by itself on the flat faces and the facets
    e = "(sqrt((WN+Slope*NoseL)^2+(PenT/2-Facet)^2)+0.03 mm)"; S.sketch("Nose taper", plane={"origin": ["sN", "0 mm", "PenT/2"], "x_dir": [1, 0, 0], "y_dir": [0, 1, 0]}); z = "0*NoseL"
    S.arc([z, "NoseR-0.45 mm"], ["0.13 mm+0*NoseL", "NoseR-0.13 mm"], ["0.4 mm+0*NoseL", "NoseR+0.05 mm"]); S.arc("a1.end", ["0.4*NoseL", f"NoseR+0.6*({e}-NoseR)"], ["NoseL", e]); S.line("a2.end", ["NoseL", "WN+8 mm"]); S.line("l1.end", ["0 mm-1*NoseL/4", "WN+8 mm"]); S.line("l2.end", ["0 mm-1*NoseL/4", "NoseR-0.45 mm"]); S.line("l3.end", "a1.start"); S.end()
    S.cmd("solid.revolve", sketch="Nose taper", axis={"origin": ["sN", "0 mm", "PenT/2"], "dir": [1, 0, 0]}, angle="360 deg", operation="cut", targets=one, name="Nose taper cut")
    band(S)
    tiplock.cuts(nose(S), None, TRY=TRY)
    S.sketch("Catch grooves", plane={"origin": ["sG", "0 mm", "0 mm"], "x_dir": [1, 0, 0], "y_dir": [0, 0, 1]}); S.circle(["0*GrR", "PenT+GrR-GrD"], "GrR"); S.circle(["0*GrR", "GrD-GrR"], "GrR"); S.end()
    S.cmd("solid.extrude", sketch="Catch grooves", distance="30 mm", direction="symmetric", operation="cut", targets=one, name="Catch grooves cut")
    w = math.sqrt(ev("GrR")**2-(ev("GrR")-ev("GrD"))**2); g = ev("sG")
    S.cmd("solid.fillet", edges=[[g+k*w, 0, z] for k in (-1, 1) for z in (0, T)], radius="0.4 mm", tangent_chain=False, name="Catch groove rounds")
    return M

SKIP = set(os.environ.get('SKIP', '').split('|'))      # to find a failing round: SKIP='Name|Name'
def TRY(name, f):
    if name not in SKIP: f(name)

def holder(S, bump=True):
    ev = S.ev; H = ["Holder"]; T, zb, zo, zf, s0, s1, m = [ev(k) for k in ("PenT", "Zb", "Zo", "Zf", "sH0", "sH1", "Slope")]
    fil = lambda name, e, rad, **k: S.cmd("solid.fillet", edges=e, radius=rad, body="Holder", name=name, **k)
    def poly(name, pts, plane="XY", offset=None):
        S.sketch(name, plane=plane, offset=offset)
        for i in range(len(pts)): S.line(pts[0] if i == 0 else f"l{i}.end", pts[i+1] if i < len(pts)-1 else "l1.start")
        S.end()
    sym = lambda pts: pts+[neg(q) for q in reversed(pts)]
    tan = math.tan(ev("Draft")); lean = lambda z: (zf-z)*tan          # how much wider the holder is at height z than at the front
    hw = lambda s: ev("HW0")+(s-s0)/(s1-s0)*(ev("HW1")-ev("HW0"))
    # ---- body: a wedge that grows toward the mouth, side walls leaning out to a wide tape face
    b = "(Zf-Zb)*sin(Draft)/cos(Draft)"; poly("Holder outline", sym([("sH0", f"HW0+{b}"), ("sH1", f"HW1+{b}")]), offset="Zb")
    S.cmd("solid.extrude", sketch="Holder outline", distance="Zf-Zb", taper="0 deg-Draft", operation="new", name="Holder body", body_name="Holder")
    e0, e1 = s0+lean(0), s1-lean(0)      # the end walls lean too
    fil("Bottom corners", [[s0+lean(0)*0+ (0-zb)*tan, sy*(hw(s0)+lean(0)), 0] for sy in (1, -1)], "3.6 mm"); fil("Mouth corners", [[s1-(0-zb)*tan, sy*(hw(s1)+lean(0)), 0] for sy in (1, -1)], "2 mm")
    S.cmd("solid.chamfer", edges=[[25, hw(25), zf]], distance="HFacet", body="Holder", name="Front bevel")
    # the front slopes down to the mouth, so the pen can come in from the front as well as along the holder
    S.sketch("Mouth slope", plane={"origin": ["0 mm", "0 mm", "0 mm"], "x_dir": [1, 0, 0], "y_dir": [0, 0, 1]})
    S.line(["sD", "Zf"], ["sH1", "Zm"]); S.line("l1.end", ["sH1+8 mm", "Zm-8 mm*(Zf-Zm)/(sH1-sD)"]); S.line("l2.end", ["sH1+8 mm", "Zf+6 mm"]); S.line("l3.end", ["sD", "Zf+6 mm"]); S.line("l4.end", "l1.start"); S.end()
    S.cmd("solid.extrude", sketch="Mouth slope", distance="80 mm", direction="symmetric", operation="cut", targets=H, name="Mouth slope cut")
    sl = (zf-ev("Zm"))/(s1-ev("sD")); zq = lambda x: zf-(x-ev("sD"))*sl; F = ev("HFacet"); xe = (s1+zb*tan+tan*0-(zf-s1*0)*0-tan*(zf+ev("sD")*sl))/(1-tan*sl)      # where the slope meets the leaning end wall
    xc = ev("sD")+F/2/sl; ys = lambda x: hw(x)+lean(zq(x))
    fil("Mouth slope rounds", [[ev("sD"), 0, zf], [xe, 0, zq(xe)]]+[[xc, sy*(hw(xc)-F/2+lean(zf-F)/2), zf-F/2] for sy in (1, -1)]+[[51.5, sy*ys(51.5), zq(51.5)] for sy in (1, -1)], "1 mm")
    # ---- channel: the pen's own shape plus the gaps. Its top edges are cut at 45 degrees, which leaves the two lips
    q = "(Fit+Facet+0.4 mm-LipGap)"
    poly("Channel", sym([("sN-0.15 mm", f"{W('sN-0.15 mm')}+Fit"), ("sH1+6 mm", f"{W('sH1+6 mm')}+Fit")]), offset="Zo")
    S.cmd("solid.extrude", sketch="Channel", distance="PenT+0.4 mm-Zo", operation="new", name="Channel tool", body_name="ChannelTool")
    wy = lambda s: ev(W(str(s)))+ev("Fit"); S.cmd("solid.chamfer", edges=[[30, wy(30), T+0.4], [30, -wy(30), T+0.4]], distance=q, body="ChannelTool", name="Lip angle")
    S.cmd("solid.combine", target="Holder", tools=["ChannelTool"], operation="cut", name="Channel cut")
    # ---- chamber for the tip: open at the bottom to drain, roof at 45 degrees so it prints without support
    ch, ct = ev("TipRoom"), ev("PenT/2+TipRoom")+0.3
    S.cmd("solid.box", corner=["sH0-6 mm", "0-TipRoom", "PenT/2-TipRoom"], length="sN+0.5 mm-sH0+6 mm", width="2*TipRoom", height="2*TipRoom+0.3 mm", operation="new", name="Tip chamber tool", body_name="ChamberTool")
    S.cmd("solid.chamfer", edges=[[0, ch, ct], [0, -ch, ct]], distance="TipRoom-1.6 mm", body="ChamberTool", name="Chamber roof")
    S.cmd("solid.combine", target="Holder", tools=["ChamberTool"], operation="cut", name="Tip chamber cut")
    # ---- window: an arrow point that opens to the lips, then clears them completely at the mouth
    lip = lambda s: f"{W(s)}-LipO"
    fl = lambda s: f"({W('sD')}+Fit+FlareW/(10 mm)*(({s})-sD))"
    poly("Window", [("sA", "0*LipO"), ("sN-0.15 mm", "WinN"), ("sB", lip("sB")), ("sC", lip("sC")), ("sH1+4 mm", fl("sH1+4 mm")), neg(("sH1+4 mm", fl("sH1+4 mm"))), neg(("sC", lip("sC"))), neg(("sB", lip("sB"))), neg(("sN-0.15 mm", "WinN"))], offset="PenT/2")
    S.cmd("solid.extrude", sketch="Window", distance="Zf", operation="cut", targets=H, name="Window cut")
    L = lambda s: ev(lip(str(s))); sA, sB, sC = ev("sA"), ev("sB"), ev("sC"); zm = zf-0.9
    fil("Window point", [[sA, 0, zm]], "1 mm"); fil("Arrow corners", [[ev("sN")-0.15, sy*ev("WinN"), zm] for sy in (1, -1)], "2 mm"); fil("Window shoulders", [[sB, sy*L(sB), zm] for sy in (1, -1)], "10 mm"); fil("Lip ends", [[sC, sy*L(sC), zm] for sy in (1, -1)], "6 mm")
    # ---- mouth: an open tray with flared sides and a floor that ramps down, so the pen can be pushed in without aiming
    def sec(name, s, side, z):
        S.sketch(name, plane={"origin": [s, "0 mm", "0 mm"], "x_dir": [0, 1, 0], "y_dir": [0, 0, 1]}); k = [[f"0-({side})", z], [side, z], [side, "Zf+3 mm"], [f"0-({side})", "Zf+3 mm"]]
        for i in range(4): S.line(k[0] if i == 0 else f"l{i}.end", k[i+1] if i < 3 else "l1.start")
        S.end()
    sec("Tray inner", "sD", f"{W('sD')}+Fit", "Zo"); sec("Tray outer", "sH1+4 mm", fl("sH1+4 mm"), "Zo-Ramp")
    S.cmd("solid.loft", sections=[{"sketch": "Tray inner"}, {"sketch": "Tray outer"}], operation="cut", targets=H, name="Tray")
    # ---- spring tongue in the floor: it prints flat on the bed and pushes the pen up against the lips
    a, o = "TonW/2", "(TonW/2+SlotW)"
    poly("Tongue slot", [("sT0", a), ("sT1", a), neg(("sT1", a)), neg(("sT0", a)), neg(("sT0", o)), neg(("sT1+SlotW", o)), ("sT1+SlotW", o), ("sT0", o)], offset="Zb-1 mm")
    S.cmd("solid.extrude", sketch="Tongue slot", distance="Floor+1.2 mm", operation="cut", targets=H, name="Tongue slot cut")
    # the tongue is thinner than the floor: its top slopes down from the root, so an incoming nose never meets a step
    S.sketch("Tongue top", plane={"origin": ["0 mm", "0 mm", "0 mm"], "x_dir": [1, 0, 0], "y_dir": [0, 0, 1]})
    S.line(["sT0", "Zo"], ["sT0+7 mm", "Zt"]); S.line("l1.end", ["sT1+SlotW", "Zt"]); S.line("l2.end", ["sT1+SlotW", "Zo+1 mm"]); S.line("l3.end", ["sT0", "Zo+1 mm"]); S.line("l4.end", "l1.start"); S.end()
    S.cmd("solid.extrude", sketch="Tongue top", distance="TonW+SlotW", direction="symmetric", operation="cut", targets=H, name="Tongue top cut")
    if bump:
        S.sketch("Catch bump", plane={"origin": ["sG-Seat", "0 mm", "Zo+BumpH-BumpR"], "x_dir": [1, 0, 0], "y_dir": [0, 0, 1]})
        j = S.arc(["0-BumpR", "0*Zo"], ["0*Zo", "BumpR"], ["BumpR", "0*Zo"]); S.line(f"{j}.end", ["BumpR", "Zt-0.4 mm-(Zo+BumpH-BumpR)"]); S.line("l1.end", ["0-BumpR", "Zt-0.4 mm-(Zo+BumpH-BumpR)"]); S.line("l2.end", f"{j}.start"); S.end()
        S.cmd("solid.extrude", sketch="Catch bump", distance="TonW-1 mm", direction="symmetric", operation="join", targets=H, name="Catch bump body")
    joint.holder_holes(S, ("sSc", "0 mm"))
    # ---- edges
    mid_ = (sB+sC)/2; lw = ev("LipO"); zl = T-ev("Facet")+lw+ev("LipGap"); sD, k1 = ev("sD"), (s1-ev("sD"))/(s1+4-ev("sD")); fy = lambda k: ev(fl(str(sD+k*(s1+4-sD)))); zr = zo-k1*ev("Ramp")
    fil("Window rim", [[mid_, L(mid_), zf]], "0.6 mm")
    xm = lambda z: s1-(z-zb)*tan; kx = lambda x: (x-sD)/(s1+4-sD)
    TRY("Tray floor edge", lambda n: fil(n, [[xm(zr), 0, zo-kx(xm(zr))*ev("Ramp")]], "0.5 mm", tangent_chain=False))
    if bump: TRY("Bump sides", lambda n: fil(n, [[ev("sG-Seat"), sy*ev("TonW-1 mm")/2, zo+ev("BumpH")] for sy in (1, -1)], "0.5 mm", tangent_chain=False))
    aT, oT, xt = ev("TonW/2"), ev("TonW/2+SlotW"), ev("sT1")
    TRY("Tongue end top", lambda n: S.cmd("solid.chamfer", edges=[[xt, 0, ev("Zt")]], distance="0.4 mm", body="Holder", tangent_chain=False, name=n))
    TRY("Slot far edge top", lambda n: S.cmd("solid.chamfer", edges=[[xt+ev("SlotW"), 0, zo-(xt+ev("SlotW")-sD)/(s1+4-sD)*ev("Ramp")]], distance="0.4 mm", body="Holder", tangent_chain=False, name=n))
    TRY("Tongue roots", lambda n: fil(n, [[ev("sT0"), sy*y, zb+1] for sy in (1, -1) for y in (aT, oT)], "0.55 mm", tangent_chain=False))
    TRY("Tongue corners", lambda n: fil(n, [[xt, sy*aT, zb+1] for sy in (1, -1)], "0.8 mm", tangent_chain=False))
    TRY("Slot bed edges", lambda n: S.cmd("solid.chamfer", edges=[[33, sy*y, zb] for sy in (1, -1) for y in (aT, oT)]+[[xt, 0, zb], [xt+ev("SlotW"), 0, zb]], distance="0.4 mm", body="Holder", name=n))
    TRY("Recess rim", lambda n: S.cmd("solid.chamfer", edges=[[ev("sSc")+ev("HeadD")/2, 0, zo]], distance="0.4 mm", body="Holder", name=n))
    TRY("Nest bevel", lambda n: S.cmd("solid.chamfer", edges=[[25, hw(25)+lean(zb), zb]], distance="NestC", body="Holder", name=n))
    xb = lambda z: s0+(z-zb)*tan
    zc0 = T/2-ch; TRY("Drain edges", lambda n: S.cmd("solid.chamfer", edges=[[xb(3), sy*ch, 3] for sy in (1, -1)]+[[xb(zc0), 0, zc0]], distance="0.4 mm", body="Holder", tangent_chain=False, name=n))

def line(S):
    """The orange line: the same straight slot in both side walls, and a press-fit strip for each. Both strips are the same part and print front face down."""
    ev = S.ev; k = (ev("HW1")-ev("HW0"))/(ev("sH1")-ev("sH0")); t = math.tan(ev("Draft")); y0 = "HW0+(HW1-HW0)*(LineA-sH0)/(sH1-sH0)+(Zf-LineZ)*sin(Draft)/cos(Draft)"
    for sg, side in ((1, "left"), (-1, "right")):
        u = [1, sg*k, 0]; m = math.hypot(1, k); u = [x/m for x in u]; N = [-k, sg, t]; m = math.sqrt(sum(x*x for x in N)); N = [x/m for x in N]      # along the wall, and out of it
        xd = [-x for x in u] if sg > 0 else u; v = [N[1]*xd[2]-N[2]*xd[1], N[2]*xd[0]-N[0]*xd[2], N[0]*xd[1]-N[1]*xd[0]]
        straight_strip(S, side, {"origin": ["LineA", y0 if sg > 0 else f"0-({y0})", "LineZ"], "x_dir": xd, "y_dir": v}, "0-" if sg > 0 else "", [ev("LineA"), sg*ev(y0), ev("LineZ")], u, v, N, "LineL", 8, "Holder")

def straight_strip(S, side, plane, s, o, u, v, N, length, n, target, grips=("StripGrip",), away=(0,)):
    """A slot of the given length in target, and a strip for it with n pairs of ribs. grips and away: more strips to try, moved up by away."""
    ev = S.ev; e = lambda x: f"{s}({x})"; z = "0*LineW"
    def outline(name, r, pl):
        S.sketch(name, plane=pl); a = S.arc([z, r], [e(f"0-({r})"), z], [z, f"0-({r})"]); l = S.line(f"{a}.end", [e(length), f"0-({r})"]); b = S.arc(f"{l}.end", [e(f"{length}+{r}"), z], [e(length), r]); S.line(f"{b}.end", f"{a}.start"); S.end()
    if target: outline(f"Orange line slot {side}", "LineW/2", plane); S.cmd("solid.extrude", sketch=f"Orange line slot {side}", distance="LineD", direction="negative", operation="cut", targets=[target], name=f"Orange line slot {side} cut")
    for i, (g, a) in enumerate(zip(grips, away)):
        nm = f"Strip {side}"+(f" {i+1}" if len(grips) > 1 else ""); pl = dict(plane, origin=[plane["origin"][0], plane["origin"][1], f"{plane['origin'][2]}+{a} mm"]) if a else plane; r = "(LineW/2-StripGap)"; d = "(LineD-0.1 mm)"
        outline(nm, r, pl); S.cmd("solid.extrude", sketch=nm, distance=d, direction="negative", operation="new", name=nm+" body", body_name=nm)
        q = lambda y, x: [o[j]+(a if j == 2 else 0)+u[j]*ev(length)/2+v[j]*y-N[j]*x for j in range(3)]; pressfit.finish_strip(S, nm, nm, q(ev(r), 0), q(ev(r), ev(d)))
        h = f"(LineW/2+{g}/2-RibR)"; pressfit.ribs(S, nm, nm, {"plane": pl}, [[e(f"{length}*{(2*j+1)/(2*n)}"), f"{w}{h}"] for j in range(n) for w in ("", "0-")], d)
        for j in range(i+1 if len(grips) > 1 else 0): c = [o[m]+(a if m == 2 else 0)+u[m]*(ev(length)/2+1.8*(j-i/2))-N[m]*(ev(d)-0.4) for m in range(3)]; S.cmd("solid.cylinder", base=c, axis=[-x for x in N], diameter="0.9 mm", height="2 mm", operation="cut", targets=[nm], name=f"{nm} dot {j+1}")

def adapter(S):
    """Fork adapter: carries on the holder's own side walls, with a curve for the tube and its tape. Prints standing on its mouth end."""
    ev = S.ev; A = ["Adapter"]; zb, s0, s1 = ev("Zb"), ev("sH0"), ev("sH1"); tan = math.tan(ev("Draft")); hb = ev("(Zf-Zb)")*tan
    hw = lambda x: ev("HW0")+hb+(x-s0)/(s1-s0)*(ev("HW1")-ev("HW0")); R, zc = ev("SadR"), zb-ev("AdT")-ev("SadR"); tn = "sin(Draft)/cos(Draft)"
    def block(name, body, z, grow, dist, down):      # the holder's outline at height z, grown by grow, with the same corners and lean
        w = f"((Zf-({z}))*{tn}+{grow})"; e = f"((({z})-Zb)*{tn}-{grow})"; S.sketch(name+" outline", offset=z); pts = [(f"sH0+{e}", f"HW0+{w}"), (f"sH1-{e}", f"HW1+{w}"), (f"sH1-{e}", f"0-HW1-{w}"), (f"sH0+{e}", f"0-HW0-{w}")]
        for i in range(4): S.line(pts[0] if i == 0 else f"l{i}.end", pts[i+1] if i < 3 else "l1.start")
        S.end(); S.cmd("solid.extrude", sketch=name+" outline", distance=dist, direction="negative" if down else "positive", taper="Draft" if down else "0 deg-Draft", operation="new", name=name, body_name=body)
        zm = ev(z)+(-2 if down else 2); q, gr = (zb-zm)*tan, ev(grow)
        for n, x, rad, sg in (("bottom", s0-q-gr, "3.6 mm", -1), ("mouth", s1+q+gr, "2 mm", 1)): S.cmd("solid.fillet", edges=[[x, sy*(hw(x-sg*(q+gr))+q+gr), zm] for sy in (1, -1)], radius=rad, body=body, name=f"{name} {n} corners")
    block("Adapter body", "Adapter", "Zb+RimH", "0*Zb", "RimH+AdT+9 mm", True)
    # the nest: a copy of the holder's bevelled bottom, a little larger, cut out of the top. What is left is the rim
    block("Nest tool", "NestTool", "Zb", "NestGap", "5 mm", False); S.cmd("solid.chamfer", edges=[[25, hw(25)+ev("NestGap"), zb]], distance="NestC", body="NestTool", name="Nest tool bevel")
    S.cmd("solid.combine", target="Adapter", tools=["NestTool"], operation="cut", name="Nest")
    S.cmd("solid.cylinder", base=["sH0-30 mm", "0 mm", "Zb-AdT-SadR"], axis="X", radius="SadR", height="sH1-sH0+60 mm", operation="cut", targets=A, name="Tube curve")
    y = hw(25)+0.9
    for _ in range(40): z = zc+math.sqrt(R*R-y*y); y = hw(25)+(zb-z)*tan
    S.cmd("solid.fillet", edges=[[25, y, z]], radius="0.9 mm", body="Adapter", name="Curve edge round")
    # room for the holder's spring tongue to move. The end slopes, so it prints without support
    S.sketch("Tongue room", plane={"origin": ["0 mm", "0 mm", "0 mm"], "x_dir": [1, 0, 0], "y_dir": [0, 0, 1]})
    S.line(["sT0-2.8 mm", "Zb"], ["sT0-1.2 mm", "Zb-1.6 mm"]); S.line("l1.end", ["sT1+SlotW+0.8 mm", "Zb-1.6 mm"]); S.line("l2.end", ["sT1+SlotW+0.8 mm", "Zb+1 mm"]); S.line("l3.end", ["sT0-2.8 mm", "Zb+1 mm"]); S.line("l4.end", "l1.start"); S.end()
    S.cmd("solid.extrude", sketch="Tongue room", distance="TonW+2*SlotW+1 mm", direction="symmetric", operation="cut", targets=A, name="Tongue room cut")
    joint.pilot(S, ("sSc", "0 mm"))

def nose(S): return tiplock.Frame(S, ["sN", "0 mm", "PenT/2"], [1, 0, 0], [0, 1, 0])

def refs(S, screw=True):
    """Bought parts, for checks and pictures only: the silicone tip, its screw and the holder's screw."""
    tiplock.refs(nose(S))
    if screw: joint.screw_ref(S, ("sSc", "0 mm"))

def ring_test(S, rg):
    """The real ring on a short handle, with a hole for a luggage scale hook. One dot = N, two dots = K."""
    stylus(S, plain=True); T = S.ev("PenT")
    S.cmd("solid.box", corner=[-5, -30, -5], length=67, width=60, height=20, operation="cut", targets=["Stylus"], name="Cut handle short")
    S.cmd("solid.cylinder", base=[68, 0, -5], radius=2.5, height=20, operation="cut", targets=["Stylus"], name="Hook hole")
    for j in range(1 if rg == "N" else 2): S.cmd("solid.cylinder", base=[75+3*j, 0, T-0.6], radius=0.8, height=2, operation="cut", targets=["Stylus"], name=f"Dot {j+1}")

def tip_test(S):
    """The real nose, cut short, with a piece of both slots behind the socket. Dots: 1 = loosest, 2 = the normal size, 3 = tightest.
    Three cores (bore + 0.2, 0.4, 0.6), three strips for the Karambit's slot on top and three for the holder's side slot (ribs + 0, 0.1, 0.2)."""
    P = S.param; ev = S.ev; P("StrL", "16 mm", "Karambit slot: length without its round ends"); P("StrW", "2.4 mm", "Karambit slot: width"); P("StrD", "1.2 mm", "Karambit slot: depth"); P("StrR", "150 mm", "Karambit slot: curve")
    P("StrX", "sN+TipIn+CoreTail+1.5 mm+(StrL+StrW)/2", "Both slots: middle. Behind the socket, where the block is solid"); P("BlockX", "StrX+(StrL+StrW)/2+1.9 mm", "End of the test block")
    G = ("0*StripGrip", "0.1 mm", "0.2 mm")
    stylus(S); S.cmd("solid.box", corner=["BlockX", "-40 mm", "-5 mm"], length="140 mm", width="80 mm", height="20 mm", operation="cut", targets=["Stylus"], name="Cut nose short")
    a = lambda s: f"(({s})/StrR*57.29578 deg)"; q = lambda s, r, y: (f"StrX+(StrR+{r})*sin({a(s)})", f"{y}-StrR+(StrR+{r})*cos({a(s)})")
    def curved(name, w, y):
        A, B, m = "0-StrL/2", "StrL/2", "0*StrL"; n = f"(0-{w})"; f = lambda s, r: q(s, r, y); S.sketch(name, offset="PenT")
        x = S.arc(f(A, w), f(m, w), f(B, w)); k = S.arc(f"{x}.end", f(f"{B}+{w}", "0*StrW"), f(B, n)); z = S.arc(f"{k}.end", f(m, n), f(A, n)); S.arc(f"{z}.end", f(f"{A}-{w}", "0*StrW"), f"{x}.start"); S.end()
    curved("Karambit slot", "(StrW/2)", "0*StrW"); S.cmd("solid.extrude", sketch="Karambit slot", distance="StrD", direction="negative", operation="cut", targets=["Stylus"], name="Karambit slot cut")
    for i, g in enumerate(G):
        nm, y = f"Top strip {i+1}", f"({14+6*i} mm)"; w, d = "(StrW/2-StripGap)", "(StrD-0.1 mm)"; curved(nm, w, y); S.cmd("solid.extrude", sketch=nm, distance=d, direction="negative", operation="new", name=nm+" body", body_name=nm)
        e = S.pt(q("0*StrL", w, y)); pressfit.finish_strip(S, nm, nm, [*e, ev("PenT")], [*e, ev(f"PenT-{d}")])
        pressfit.ribs(S, nm, nm, {"offset": "PenT"}, [list(q(f"StrL*{(2*j-2)/6:.4f}", f"({s}(StrW/2+{g}/2-RibR))", y)) for j in range(3) for s in ("", "0-")], d)
        for j in range(i+1): S.cmd("solid.cylinder", base=[f"StrX+{1.8*(j-i/2)+2.6:.2f} mm", y, f"PenT-{d}-1 mm"], diameter="0.9 mm", height="1.4 mm", operation="cut", targets=[nm], name=f"{nm} dot {j+1}")
    # the holder's side slot, on the side without the tip screw. The holder's wall leans 5 degrees; here it is upright
    m = ev("Slope"); h = math.hypot(1, m); u, N = [1/h, -m/h, 0], [-m/h, -1/h, 0]; v = [0, 0, 1]; P("SideL", "StrL-1 mm", "Side slot: length without its round ends"); x0 = "StrX-StrL/2"
    o = [ev(x0), -ev(W(x0)), ev("PenT/2")]; straight_strip(S, "side", {"origin": [x0, f"0-{W(x0)}", "PenT/2"], "x_dir": u, "y_dir": v}, "", o, u, v, N, "SideL", 3, "Stylus", G, (14, 20, 26))
    for k in range(3): tiplock.core(tiplock.Frame(S, ["sN", f"0 mm-{14+9*k} mm", "PenT/2"], [1, 0, 0], [0, 1, 0]), f"Core {k+1}", f"(TipID+{0.2*(k+1):.1f} mm)", k+1)

def finish(S, what, M, rg, gone=None):
    """Colours, hidden sketches, parameter groups and the two ring configurations."""
    bodies = {"stylus": ["Stylus"], "holder": ["Holder", "Strip left", "Strip right"], "core": ["Core"], "all": ["Stylus", "Core", "Holder", "Strip left", "Strip right", "Adapter", "Tip (ref)", "Tip screw (ref)", "Screw (ref)"], "adapter": ["Adapter"], "tip_test": ["Stylus"]+[f"{n} {i}" for n in ("Core", "Top strip", "Strip side") for i in (1, 2, 3)]}.get(what, [])
    col = {"Stylus": BODY, "Holder": HOLDER, "Adapter": HOLDER, "Screw (ref)": "#c9ccd0", "Tip (ref)": "#26282b", "Core": ACCENT, "Tip screw (ref)": "#c9ccd0"}
    for b in bodies:
        if b != gone: S.cmd("appearance.assign", bodies=[b], color=col.get(b, ACCENT))
    if "Stylus" in bodies and M: S.cmd("appearance.assign", body="Stylus", faces=[[x, y, S.ev("BandZ+BandH/2")] for x, y in M], color=ACCENT)
    S.cmd("browser.visibility", folder="sketches", visible=False)
    S.cmd("parameters.group.create", id=9001, name="Worked out (do not edit)")
    known = 0
    for c in S.c:
        if c["command"] == "parameters.add" and c["params"]["name"][:2] in ("CS", "CV", "FA", "FB") or c["params"].get("name") in ("TX", "TY", "VX", "FlexS", "Zf", "Zo", "Zb", "Slope", "sC"):
            if c["command"] == "parameters.add" and c["params"]["name"] not in ("FlexA", "FlexB"): known += 1; S.g.append(c["params"]["name"])
    for n in S.g: S.cmd("parameters.group.assign", name=n, group=9001)
    if what in ("stylus", "all"):
        keys = list(RINGS["N"]); S.cmd("config.configure", params=keys)
        for r, nm in (("N", "Ring N: narrow neck"), ("K", "Ring K: Karambit")): S.cmd("config.row", name=nm, values={f"param:{k}": v for k, v in RINGS[r].items()}, reply="short")
        S.cmd("config.row", name="Default", delete=True, reply="short"); S.cmd("config.activate", row="Ring N: narrow neck" if rg == "N" else "Ring K: Karambit", reply="short")

if __name__ == "__main__":
    what, out, a = sys.argv[1], sys.argv[2], dict(x.split("=", 1) for x in sys.argv[3:]); rg = a.pop("ring", "N"); side, tab = a.pop("clip", "left"), a.pop("tab", "ring")
    S = Script(a); S.g = []; params(S, rg); M = []
    if what in ("stylus", "all", "path"): M = stylus(S)
    if what in ("core", "all", "path"): tiplock.core(nose(S))
    if what in ("holder", "all", "path"): holder(S, bump=what != "path"); line(S); clip.holder_cuts(S)      # path: no bump, to check the rest of the way in
    if what in ("adapter", "all"): adapter(S)
    if what in ("clip", "all") and side != "none":
        W = clip.Wall(S, 1 if side == "left" else -1, -1 if tab == "tip" else 1, part=True); clip.base(W, TRY=TRY); clip.flap(W, TRY=TRY); clip.refs(W); clip.colours(W, HOLDER, BODY, ACCENT)
        if what == "all": S.cmd("solid.remove", bodies=[f"Strip {side}"], name="No strip under the clip")
    if what in ("all", "path"): refs(S, screw=what == "all")
    if what == "ring_test": ring_test(S, rg)
    if what == "tip_test": tip_test(S)
    finish(S, what, M, rg, f"Strip {side}" if what == "all" else None); S.dump(out)
