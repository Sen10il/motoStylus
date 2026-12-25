"""Ticket clip for the side of the Pilen holder. One print fits everywhere: left or right side, tab at the ring or at the tip.

The clip is the same above and below the orange line, so it can be turned over for the other side. It is two flat profiles that print
lying on their side without supports: the BASE holds every spring and the lower half of the hinge, the FLAP holds the magnet, the tab, the cam and the upper half.
One M2.5 x 8 screw is the hinge pin, another holds the base. The ledge that lines up the ticket is on the holder, on both sides.
Frame, on the holder's side wall: s = along the wall from the hinge end, h = out from the wall, z = across, 0 = the orange line.
For the holder, minus z is toward the fork tube. The clip has its own z: its plus side lies on the print bed (flap) and faces the fork tube on the left."""
import math, re

def params(S):
    P = S.param
    P("DetA", "35 deg", "TICKET CLIP: angle where the flap clicks open. Up to 40", fav=True)
    P("ClickT", "2 mm", "Ticket clip: click spring thickness. SETS HOW HARD IT CLICKS", fav=True)
    P("GripP", "0.35 mm", "Ticket clip: how far the ticket spring presses in. More = holds the paper tighter", fav=True); P("GripT", "0.7 mm", "Ticket clip: ticket spring thickness", fav=True)
    P("MagD", "6 mm", "Ticket clip: magnet diameter", fav=True); P("MagT", "3 mm", "Ticket clip: magnet thickness", fav=True); P("MagSkin", "0.5 mm", "Skin over the magnet in the holder")
    P("KW", "6.4 mm", "Clip: half its width"); P("KPs", "2 mm", "Hinge: distance from the end of the holder"); P("KRn", "2.5 mm", "Cam: radius in the clicks"); P("KRc", "2.85 mm", "Cam: radius between the clicks. The small ridge on the way to the first one")
    P("KRh", "3.8 mm", "Cam: top of the big hump behind the first click. The soft stop"); P("KHr", "1.5 mm", "Cam: hump roundness"); P("KHa", "30 deg", "Cam: the hump comes this far after the click")
    P("KNr", "1.2 mm", "Click spring: nose radius"); P("KPre", "0.15 mm", "Click spring: light push while it rests in a click"); P("KPh", "KRn+0.6 mm+ClickT+(KRh-KRn)+0.3 mm", "Hinge: distance out from the wall. Leaves room for the click spring to move")
    P("KFo", "KPh+HeadD/2+1.3 mm", "Flap: outer face, 1.3 mm over the screw head"); P("KFt", "2.4 mm", "Flap: thickness"); P("KZh", "KW-HeadH", "Hinge screw: its head sits here"); P("KNh", "KPh-KRn+KPre", "Click spring: top of the nose")
    P("KSs", "18.5 mm", "Screw: distance from the end of the holder. The same from both ends"); P("KFh", "4.5 mm", "Base: height of the foot"); P("KSm", "49 mm", "Magnets: distance from the hinge end")
    P("KSb", "43.6 mm", "Flap: magnet block starts"); P("KSt", "54.5 mm", "Flap: top face"); P("KGap", "0.4 mm", "Flap: gap to the wall, for the ticket"); P("KTabT", "2.6 mm", "Finger tab: thickness"); P("KTabL", "11 mm", "Finger tab: length", fav=True); P("KTabF", "Zf-0.8 mm-LineZ-(KSt+sH0-sD)*(Zf-Zm)/(sH1-sD)", "Finger tab: its sloped edge ends here. The slope runs parallel to the holder's mouth, 0.8 inside it")
    P("KTq", "KTabT*0.70711"); P("KLq", "KTabL*0.70711")
    P("LedgeH", "1.2 mm", "Ledge on the holder: the edge of the ticket rests on it"); P("LedgeZ", "0 mm-5.6 mm", "Ledge: its top")

class Wall:
    """The side wall of the holder. side: 1 = left, -1 = right (facing the holder, ring up). tab: 1 = tab at the ring end, -1 = at the tip end.
    part: the frame of the clip itself. On the left side its z points toward the fork tube, on the right side away from it."""
    def __init__(s, S, side=1, tab=1, part=False):
        s.S = S; ev = S.ev; k = (ev("HW1")-ev("HW0"))/(ev("sH1")-ev("sH0")); t = math.tan(ev("Draft"))
        u = [tab, tab*side*k, 0]; N = [-k, side, t]; n = lambda a: [x/math.sqrt(sum(q*q for q in a)) for x in a]; u = n(u); N = n(N)
        v = n([u[1]*N[2]-u[2]*N[1], u[2]*N[0]-u[0]*N[2], u[0]*N[1]-u[1]*N[0]]); s.v = [-x for x in v] if part or v[2] < 0 else v; s.u, s.N = u, N      # part: always the same hand, so it is one and the same part in every position
        w = "HW0" if tab > 0 else "HW1"; y = f"({w}+(Zf-LineZ)*sin(Draft)/cos(Draft))"; s.O = ["sH0" if tab > 0 else "sH1", y if side > 0 else f"0-{y}", "LineZ"]
    def at(s, a="0 mm", h="0 mm", z="0 mm"):
        o = []
        for i in range(3):
            t = s.O[i]
            for v, q in ((s.u[i], a), (s.N[i], h), (s.v[i], z)):
                if abs(v) > 1e-9 and q != "0 mm": t += f"+({q})*{v:.8f}" if v > 0 else f"-({q})*{-v:.8f}"
            o.append(t)
        return o
    def n(s, a, h, z): e = s.S.ev; a, h, z = e(a), e(h), e(z); return [e(s.O[i])+a*s.u[i]+h*s.N[i]+z*s.v[i] for i in range(3)]
    def out(s, name, pl, segs):
        """A closed outline. segs: start point, then ("l", end) or ("a", through, end)."""
        S = s.S; S.sketch(name, plane=pl); q = segs[0]; first = None
        for i, g in enumerate(segs[1:]):
            e = g[-1] if i < len(segs)-2 else f"{first}.start"; r = S.line(q, e) if g[0] == "l" else S.arc(q, g[1], e); first = first or r; q = f"{r}.end"
        S.end()
    def solid(s, name, segs, z0, z1, body, op="join"):       # a profile in (s, h) from height z0 to z1
        s.out(name+" outline", {"origin": s.at(z=f"(({z0})+({z1}))/2"), "x_dir": s.u, "y_dir": s.N}, segs); s.ex(name, f"({z1})-({z0})", body, op)
    def across(s, name, segs, a0, a1, body, op="cut"):        # a profile in (h, z) that runs along s
        s.out(name+" outline", {"origin": s.at(a=f"(({a0})+({a1}))/2"), "x_dir": s.N, "y_dir": s.v}, segs); s.ex(name, f"({a1})-({a0})", body, op)
    def face(s, name, segs, body):                            # a profile in (s, z) cut right through
        s.out(name+" outline", {"origin": s.at(h="10 mm"), "x_dir": s.u, "y_dir": s.v}, segs); s.ex(name, "60 mm", body, "cut")
    def ex(s, name, d, body, op): s.S.cmd("solid.extrude", sketch=name+" outline", distance=d, direction="symmetric", operation=op, name=name, **({"body_name": body} if op == "new" else {"targets": [body]}))
    def rod(s, name, a, h, z0, L, d, body, op="cut"): s.S.cmd("solid.cylinder", base=s.at(a, h, z0), axis=s.v, diameter=d, height=L, operation=op, name=name, **({"body_name": body} if op == "new" else {"targets": [body]}))
    def bore(s, name, a, z, h0, L, d, body, op="cut"): s.S.cmd("solid.cylinder", base=s.at(a, h0, z), axis=s.N, diameter=d, height=L, operation=op, name=name, **({"body_name": body} if op == "new" else {"targets": [body]}))

fix = lambda x: x if re.search("[A-Z]", x) else f"{x}+0*KPs"          # a plain number would leave the sketch point loose
mm = lambda *q: [fix(f"{x} mm" if isinstance(x, (int, float)) else x) for x in q]
def L(*p): return [mm(*p[0])]+[("l", mm(*q)) for q in p[1:]]+[("l", mm(*p[0]))]
NEG = lambda x: f"0 mm-({x})"

def ledge_room(W, name, a0, a1, body, upper=True):
    """45 degree cuts along both edges next to the wall: room for the holder's ledge, whichever way up the clip is."""
    q = "(LedgeZ+0.2 mm)"; g = "(LedgeH+0.15 mm)"      # the line passes this corner
    W.across(name+" lower", L((f"0 mm-3 mm", f"{q}+{g}+3 mm"), (f"0 mm-3 mm", "0 mm-20 mm"), (f"{g}+20 mm+{q}", "0 mm-20 mm")), a0, a1, body)
    if upper: W.across(name+" upper", L((f"0 mm-3 mm", f"0 mm-({q}+{g}+3 mm)"), (f"0 mm-3 mm", "20 mm"), (f"{g}+20 mm+{q}", "20 mm")), a0, a1, body)

def base(W, B="Clip base", TRY=lambda n, f: f(n)):
    S, ev = W.S, W.S.ev; lo, n = NEG("KW"), W.n
    f = lambda name, e, r, k="fillet": TRY(name, lambda nm: S.cmd("solid."+k, edges=e, **({"radius": f"{r} mm"} if k == "fillet" else {"distance": f"{r} mm"}), body=B, tangent_chain=False, name=nm))
    top = "(KFo-KFt-0.4 mm)"      # stays under the flap
    W.solid("Clip foot", L((12.5, .05), (12.5, "KFh"), (23.7, "KFh"), (24.5, "KFh-0.8 mm"), (24.5, .05)), lo, "KW", B, "new")
    # lower half of the hinge: a round knuckle and its neck, over the click spring and under the flap
    r = "2.5 mm"; W.solid("Hinge knuckle", [mm("KPs", f"KPh-{r}"), ("l", mm(13.4, f"KPh-{r}")), ("l", mm(15.2, "KFh-0.3 mm")), ("l", mm(12.6, top)), ("l", mm(6.4, top)), ("l", mm("KPs+1.25 mm", f"KPh+{r}*0.866")), ("a", mm(f"KPs-{r}", "KPh"), mm("KPs", f"KPh-{r}"))], lo, "0 mm-0.1 mm", B)
    # click spring: a strip under the cam with a round nose. It stops short of the hinge screw's head
    t = "(KNh-0.6 mm)"
    for nm, a0, a1 in (("over", t, f"{t}+0.45 mm"), ("under", f"{t}-ClickT-0.45 mm", f"{t}-ClickT")): W.solid(f"Slot {nm} the click spring", L((11, a0), (11, a1), (14.5, a1), (14.5, a0)), "0 mm-KW-1 mm", "KW+1 mm", B, "cut")      # the spring starts deep in the foot: longer, so it is stressed less
    W.solid("Click spring", [mm(15, f"{t}-ClickT"), ("l", mm(15, t)), ("l", mm("KPs-0.8 mm", t)), ("a", mm("KPs-0.8 mm-ClickT/2", f"{t}-ClickT/2"), mm("KPs-0.8 mm", f"{t}-ClickT")), ("l", mm(15, f"{t}-ClickT"))], lo, "KZh-0.2 mm", B)
    W.rod("Click spring nose", "KPs", "KNh-KNr", "0.2 mm", "KZh-0.4 mm", "2*KNr", B, "join")
    # ticket spring: a thin strip that jogs in to touch the paper, then ramps out as the lead-in. Drawn as it prints: the bend reaches GripP into the wall
    b, v, e = "1.95 mm", "36.4 mm", "41.4 mm"; g = "GripT"; j0 = f"({v}-({b}+GripP)*0.8)"; te = f"(({e}-{v})*0.8-GripP)"      # jog 51 degrees in, 39 degrees out
    W.solid("Ticket spring", L((24, b), (j0, b), (v, "0 mm-GripP"), (e, te), (f"{e}-{g}*0.6247", f"{te}+{g}*0.7809"), (f"{v}+{g}*0.1562", f"0 mm-GripP+{g}*1.4056"), (f"{j0}+{g}*0.4806", f"{b}+{g}"), (24, f"{b}+{g}")), lo, "2.4 mm", B)
    zc = "0 mm-2 mm"; f("Ticket spring contact round", [n(v, "0 mm-GripP", zc)], 1.2); f("Ticket spring bend rounds", [n(f"{v}+{g}*0.1562", f"0 mm-GripP+{g}*1.4056", zc), n(j0, b, zc), n(f"{j0}+{g}*0.4806", f"{b}+{g}", zc)], .6)
    ledge_room(W, "Ticket spring bevel", "31 mm", "40 mm", B, upper=False)      # 45 degrees: clears the holder's ledge and prints without support
    # a ridge that sits in the holder's orange-line slot, room for the ledge, and the two screw holes
    ledge_room(W, "Foot bevel", "12 mm", "25 mm", B)
    W.across("Clip locating ridge", L((.2, -.9), (-1.05, .3), (-1.05, .9), (.2, .9)), "13.2 mm", "23.8 mm", B, "join")
    W.bore("Clip screw hole", "KSs", "0 mm", "0 mm-2 mm", "10 mm", "ClearD", B); W.rod("Hinge screw pilot", "KPs", "KPh", "KZh-ScrewL-0.8 mm", "10 mm", "PilotD", B)
    f("Spring root", [n("24.5 mm", "1.95 mm+GripT", "0 mm-3 mm")], .5)
    f("Clip foot edges", [n("20 mm", "KFh", "KW"), n("20 mm", "KFh", lo)], .6, "chamfer")

def flap(W, B="Clip flap", TRY=lambda n, f: f(n)):
    S, ev = W.S, W.S.ev; n = W.n; c = "(KFo-KFt)"; hi = "(KFo-KTq)"; lo = NEG("KW"); zm = "0 mm"
    f = lambda name, e, r, k="fillet": TRY(name, lambda nm: S.cmd("solid."+k, edges=e, **({"radius": r} if k == "fillet" else {"distance": r}), body=B, tangent_chain=False, name=nm))
    W.solid("Flap arm", L(("KPs", "KFo"), ("KSt-KTq", "KFo"), ("KSt-KTq+KLq", "KFo+KLq"), ("KSt+KLq", f"{hi}+KLq"), ("KSt", hi), ("KSt", "KGap"), ("KSb", "KGap"), ("KSb-0.9 mm", "KGap+1.6 mm"), ("KSb-1.9 mm", f"{c}-1.2 mm"), ("KSb-3.6 mm", c), ("KPs", c)), lo, "KW", B, "new")
    f("Tab tip", [n("KSt-KTq+KLq", "KFo+KLq", zm), n("KSt+KLq", f"{hi}+KLq", zm)], "KTabT*0.45"); f("Tab sweep", [n("KSt-KTq", "KFo", zm)], "7 mm"); f("Tab root", [n("KSt", hi, zm)], "3 mm"); f("Magnet block rounds", [n("KSt", "KGap", zm), n("KSb", "KGap", zm)], "1 mm"); f("Channel rounds", [n("KSb-3.6 mm", c, zm), n("KSb-1.9 mm", f"{c}-1.2 mm", zm)], "1.2 mm")
    # upper half of the hinge: the cam, and a round part for the screw head. An angle a on the cam faces the click spring when the flap is open by a
    q = lambda d, a: (f"KPs-({d})*sin({a})", f"KPh-({d})*cos({a})"); z0 = "0.1 mm"; H = "KZh-0.1 mm"; T = "CamTool"
    W.solid("Room for the lower knuckle", L(("KPs-8 mm", "KPh-8 mm"), ("KPs+3.5 mm", "KPh-8 mm"), ("KPs+3.5 mm", "KFo+1 mm"), ("KPs-8 mm", "KFo+1 mm")), "0 mm-KW-1 mm", z0, B, "cut")
    W.rod("Cam", "KPs", "KPh", z0, H, "2*KRc", T, "new"); W.rod("Cam hump: soft stop", *q("KRh-KHr", "DetA+KHa"), z0, H, "2*KHr", T, "join")
    cut = "2*(KNr+0.05 mm)"; W.rod("Cam click: shut", *q("KRn+KNr+0.05 mm", "0 deg"), z0, H, cut, T); W.rod("Cam click: open", *q("KRn+KNr+0.05 mm", "DetA"), z0, H, cut, T)
    S.cmd("solid.combine", target=B, tools=[T], operation="join", name="Cam on the flap"); W.rod("Hinge screw head round", "KPs", "KPh", "KZh", "HeadH", "HeadD+2.6 mm", B, "join")
    W.rod("Hinge screw hole", "KPs", "KPh", "0 mm-1 mm", "KW+3 mm", "ScrewD+0.3 mm", B); W.rod("Hinge screw head recess", "KPs", "KPh", "KZh", "HeadH+2 mm", "HeadD", B)
    ledge_room(W, "Flap bevel", "KSb-2.5 mm", "KSt+0.2 mm", B)
    W.bore("Flap magnet pocket", "KSm", "0 mm", "KGap-3 mm", "MagT+3.2 mm", "MagD+0.2 mm", B)
    # silhouette: one top corner slopes in parallel to the holder's mouth and the tab goes on from there. The other edge stays straight: it lies on the print bed
    tp = "(KSt+KLq)"; m = "((Zf-Zm)/(sH1-sD))"; y = lambda v: f"0 mm-({v})"; r = "2.6 mm"
    W.face("Slope and tab", [mm(f"KSt-(KW+1 mm-KTabF)/{m}", y("KW+1 mm")), ("l", mm("KSt", y("KTabF"))), ("l", mm(f"{tp}-{r}", y("KTabF"))), ("a", mm(f"{tp}-{r}*0.2929", y(f"KTabF-{r}*0.2929")), mm(tp, y(f"KTabF-{r}"))), ("l", mm(f"{tp}+3 mm", y(f"KTabF-{r}"))), ("l", mm(f"{tp}+3 mm", y("KW+1 mm"))), ("l", mm(f"KSt-(KW+1 mm-KTabF)/{m}", y("KW+1 mm")))], B)
    W.face("Tab corner on the bed side", L((f"{tp}-2.2 mm", "KW"), (f"{tp}+1 mm", "KW-3.2 mm"), (f"{tp}+1 mm", "KW+1 mm"), (f"{tp}-2.2 mm", "KW+1 mm")), B)
    W.across("Flap orange line", L(("KFo-BandD", "0 mm-LineW/2"), ("KFo+1 mm", "0 mm-LineW/2"), ("KFo+1 mm", "LineW/2"), ("KFo-BandD", "LineW/2")), "KPs-8 mm", "KSt-KTq-2.5 mm", B)      # the same shallow step as on the stylus, printed between two filament changes
    TRY("Flap edges", lambda nm: S.cmd("solid.chamfer", edges=[n("28 mm", "KFo", "KW"), n("28 mm", "KFo", lo)], distance="0.6 mm", body=B, tangent_chain=True, name=nm))

def holder_cuts(S):
    """The same on both sides and at both ends: screw holes at the bottom of the orange slots, where an unused one hides under its strip,
    magnet pockets from the inside, and a ledge on the fork tube's side of each wall for the edge of the ticket."""
    for side, sn in ((1, "left"), (-1, "right")):
        W = Wall(S, side, 1); e = "LedgeZ"; g = "LedgeH"
        W.across(f"Ticket ledge {sn}", L((-.5, e), (g, e), (g, f"{e}-0.4 mm"), (-.5, f"{e}-0.9 mm-{g}")), "5 mm", "57 mm", "Holder", "join")
        for tab, tn in ((1, "tip end"), (-1, "ring end")):
            V = Wall(S, side, tab); V.bore(f"Clip screw pilot {sn}, {tn}", "KSs", "0 mm", "KFh-ScrewL", "ScrewL-KFh+0.5 mm", "PilotD", "Holder"); V.bore(f"Clip magnet pocket {sn}, {'ring end' if tab > 0 else 'tip end'}", "KSm", "0 mm", "0 mm-MagSkin-5.2 mm", "5.2 mm", "MagD+0.2 mm", "Holder")

def refs(W):
    """Bought parts, for checks and pictures: two screws and two magnets."""
    scr = lambda nm, p, ax: (W.S.cmd("solid.cylinder", base=p("0 mm-ScrewL"), axis=ax, diameter="PilotD", height="ScrewL", operation="new", name=nm+" shank", body_name=nm), W.S.cmd("solid.cylinder", base=p("0 mm"), axis=ax, diameter=5, height=2, operation="join", targets=[nm], name=nm+" head"))
    scr("Clip screw (ref)", lambda d: W.at("KSs", f"KFh+{d}", "0 mm"), W.N); scr("Hinge screw (ref)", lambda d: W.at("KPs", "KPh", f"KZh+{d}"), W.v)
    W.bore("Flap magnet (ref)", "KSm", "0 mm", "KGap+0.2 mm", "MagT", "MagD", "Flap magnet (ref)", "new"); W.bore("Holder magnet (ref)", "KSm", "0 mm", "0 mm-MagSkin-MagT", "MagT", "MagD", "Holder magnet (ref)", "new")

def colours(W, base_c, flap_c, line_c):
    S = W.S; steel = "#a9b0b7"
    for b, c in (("Clip base", base_c), ("Clip flap", flap_c), ("Hinge screw (ref)", steel), ("Flap magnet (ref)", steel), ("Holder magnet (ref)", steel), ("Clip screw (ref)", steel)): S.cmd("appearance.assign", bodies=[b], color=c)
    S.cmd("appearance.assign", body="Clip flap", faces=[W.n("28 mm", "KFo-BandD", "0 mm")], color=line_c)
