"""The tip lock both pens share: a printed core with a shoulder, and one 1.6 x 4 screw from the side.
The core's pin stretches the bore of the silicone tip a little and stiffens it. The skirt of the tip stops at the shoulder. Behind the
shoulder a tail slides into a socket in the pen. One flat runs along the whole core: it is the key that lines up the
screw hole, and the face the core prints on, so the layers run along the pin. The screw goes through the pen's wall and the silicone into the core.

Frame: O = middle of the nose face, X = axis into the pen, Y = the side the screw comes from. O is three expressions, X and Y are numbers."""
import math

def params(S, core_grip="0.4 mm", wall="1.4 mm", back="0.3 mm"):
    P = S.param
    P("TipHole", "9 mm", "Silicone tip: depth of the hole in it. ASSUMED: measure it with a matchstick", fav=True)
    P("CoreGrip", core_grip, "The core is this much thicker than the bore of the tip: more = tighter", fav=True)
    P("TScrL", "4 mm", "Tip screw: length under the head", fav=True); P("TScrD", "1.6 mm", "Tip screw: thread diameter", fav=True)
    P("THeadD", "3.4 mm", "Tip screw: room for the head, head diameter + 0.4", fav=True); P("THeadH", "1.4 mm", "Tip screw: tallest head that stays below the surface", fav=True)
    P("CoreD", "TipID+CoreGrip", "Core: pin diameter"); P("PocketD", "sqrt(TipOD^2-TipID^2+CoreD^2)+0.1 mm", "Tip pocket: the skirt after the core has stretched it, + 0.1")
    P("CorePin", "min(TipHole-1 mm, TipIn+3 mm)", "Core: pin length. Stops 1 mm short of the end of the hole, and leaves the dome free to flatten"); P("CoreTail", "7 mm", "Core: length behind the shoulder")
    P("CoreFit", "0.3 mm", "Core: tail is this much thinner than its socket"); P("CoreT", "PocketD-CoreFit", "Core: tail and shoulder diameter"); P("CoreF", "CoreD/2*cos(45 deg)", "Core: the flat, measured from the axis. 45 degrees, so it prints without support")
    P("CoreRel", "0.25 mm", "Core: shallow flats on both sides of the tail. Room for the socket's ceiling, which sags a little in the print")
    P("TWall", wall, "Pen wall under the screw head"); P("TScrX", f"max(2.5 mm, TipIn/2+{back})", "Tip screw: distance from the nose"); P("TPil", "TScrD-0.25 mm", "Hole the tip screw cuts its thread in"); P("TSeat", "PocketD/2+TWall", "Tip screw: head seat, measured from the axis")

class Frame:
    def __init__(s, S, O, X, Y): s.S, s.O, s.X, s.Y = S, O, X, Y; s.Z = [X[1]*Y[2]-X[2]*Y[1], X[2]*Y[0]-X[0]*Y[2], X[0]*Y[1]-X[1]*Y[0]]
    def at(s, x="0 mm", y="0 mm"):       # a point as expressions
        o = []
        for i in range(3):
            t = s.O[i]
            for v, q in ((s.X[i], x), (s.Y[i], y)):
                if abs(v) > 1e-9 and q != "0 mm": t += f"+({q})" if abs(v-1) < 1e-9 else f"-({q})" if abs(v+1) < 1e-9 else f"+({q})*{v:.7f}" if v > 0 else f"-({q})*{-v:.7f}"
            o.append(t)
        return o
    def n(s, x, y=0, z=0):               # the same point as numbers, for a pick
        e = s.S.ev; x, y, z = e(x), e(y), e(z); return [e(s.O[i])+x*s.X[i]+y*s.Y[i]+z*s.Z[i] for i in range(3)]
    def cyl(s, name, p, axis, r, h, op, body, new=None):
        k = {"targets": [body]} if op != "new" else {"body_name": body}
        s.S.cmd("solid.cylinder", base=p, axis=axis, diameter=r, height=h, operation=op, name=name, **k)
    def dee(s, name, x, d, f):           # a circle with one flat, square to the axis
        s.S.sketch(name, plane={"origin": s.at(x), "x_dir": [-v for v in s.Z], "y_dir": s.Y}); w = f"sqrt(({d})^2/4-({f})^2)"
        a = s.S.arc([f"0-{w}", f"0-({f})"], ["0*CoreF", f"({d})/2"], [w, f"0-({f})"]); s.S.line(f"{a}.end", f"{a}.start"); s.S.end()

def cuts(F, side, body="Stylus", TRY=lambda n, f: f(n)):
    """Pocket, socket and screw hole in the nose of a pen. side(x, z) = distance from the axis to the pen's side, for the picks on the recess rim."""
    S, ev = F.S, F.S.ev
    F.cyl("Tip pocket", F.at("0 mm-1 mm"), F.X, "PocketD", "TipIn+1 mm", "cut", body)
    F.dee("Core socket", "TipIn-0.5 mm", "PocketD", "CoreF+CoreFit/2"); S.cmd("solid.extrude", sketch="Core socket", distance="CoreTail+0.8 mm", operation="cut", targets=[body], name="Core socket cut")
    F.cyl("Tip screw hole", F.at("TScrX"), F.Y, "TPil", "TSeat+0.5 mm", "cut", body); F.cyl("Tip screw head recess", F.at("TScrX", "TSeat"), F.Y, "THeadD", "6 mm", "cut", body)
    q, r = ev("TScrX"), ev("THeadD")/2
    if side is None: S.cmd("solid.cone", base=F.at("TScrX", "TSeat+THeadH-0.4 mm"), axis=F.Y, radius="THeadD/2", top_radius="THeadD/2+1 mm", height="1 mm", operation="cut", targets=[body], name="Tip screw recess rim")      # a flared rim: works on the tapered nose at any size
    else: TRY("Tip screw recess rim", lambda n: S.cmd("solid.chamfer", edges=[F.n(q+a*r, side(q+a*r, b*r), b*r) for a, b in ((1, 0), (-1, 0), (0, 1), (0, -1))], distance="0.2 mm", body=body, name=n))
    TRY("Pocket rim", lambda n: S.cmd("solid.chamfer", edges=[F.n(0, 0, ev("PocketD")/2)], distance="0.3 mm", body=body, name=n))

def core(F, body="Core", D="CoreD", dots=0):
    """The core. D: pin diameter, for the test cores. dots: marks on the tail."""
    S, ev = F.S, F.S.ev; r, R = ev(D)/2, ev("CoreT")/2; x0, xs, x1 = ev("TipIn-CorePin"), ev("TipIn"), ev("TipIn+CoreTail")
    n = lambda s: f"{body} {s}"
    F.dee(n("tail outline"), "TipIn", "CoreT", "CoreF"); S.cmd("solid.extrude", sketch=n("tail outline"), distance="CoreTail", operation="new", name=n("tail"), body_name=body)
    F.dee(n("pin outline"), "TipIn-CorePin", D, "CoreF"); S.cmd("solid.extrude", sketch=n("pin outline"), distance="CorePin", operation="join", targets=[body], name=n("pin"))
    F.cyl(n("screw hole"), F.at("TScrX", "TSeat-TScrL-0.4 mm"), F.Y, "TPil", "6 mm", "cut", body)
    S.cmd("solid.fillet", edges=[F.n(xs, r)], radius=f"(CoreT-{D})/7", body=body, name=n("pin root round"))       # the most loaded line of the core
    S.cmd("solid.chamfer", edges=[F.n(x0, r)], distance=f"{D}/8", body=body, name=n("pin lead-in")); S.cmd("solid.chamfer", edges=[F.n(x1, R)], distance="0.4 mm", body=body, tangent_chain=False, name=n("tail lead-in"))
    S.cmd("solid.chamfer", edges=[F.n(xs, R)], distance=f"(CoreT-{D})/8", body=body, tangent_chain=False, name=n("shoulder bevel"))
    S.sketch(n("tail relief outline"), plane={"origin": F.at("TipIn-0.5 mm"), "x_dir": [-v for v in F.Z], "y_dir": F.Y}); w, o = "CoreT/2-CoreRel", "CoreT/2+2 mm"      # last, so the lead-in stays whole
    for k, s in ((0, ""), (4, "0-")):
        q = [(f"{s}({a})", b) for a, b in ((w, f"0-({o})"), (o, f"0-({o})"), (o, o), (w, o))]
        for i in range(4): S.line(q[0] if i == 0 else f"l{k+i}.end", q[i+1] if i < 3 else f"l{k+1}.start")
    S.end(); S.cmd("solid.extrude", sketch=n("tail relief outline"), distance="CoreTail+2 mm", operation="cut", targets=[body], name=n("tail relief"))
    for j in range(dots): F.cyl(n(f"dot {j+1}"), F.at(f"TipIn+{1.7+1.8*j} mm", "CoreT/2-0.6 mm"), F.Y, "1 mm", "2 mm", "cut", body)

def refs(F):
    """Bought parts, for checks and pictures only: the silicone tip on the core, and the screw."""
    S, ev = F.S, F.S.ev; L, rd = ev("TipOut"), ev("TipDomeD")/2; T = "Tip (ref)"
    F.cyl("Tip body (ref)", F.n(-(L-rd)), F.X, 2*rd, L-rd, "new", T); S.cmd("solid.sphere", center=F.n(-(L-rd)), radius=rd, operation="join", targets=[T], name="Tip dome (ref)")
    F.cyl("Tip skirt (ref)", F.n(-1), F.X, ev("PocketD-0.1 mm"), 1+ev("TipIn"), "join", T); F.cyl("Tip bore (ref)", F.n(ev("TipIn-TipHole")), F.X, ev("CoreD"), ev("TipHole")+1, "cut", T)
    F.cyl("Tip screw shank (ref)", F.n(ev("TScrX"), ev("TSeat-TScrL")), F.Y, ev("TPil"), ev("TScrL"), "new", "Tip screw (ref)"); F.cyl("Tip screw head (ref)", F.n(ev("TScrX"), ev("TSeat")), F.Y, ev("THeadD-0.4 mm"), ev("THeadH"), "join", "Tip screw (ref)")
