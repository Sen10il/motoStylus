"""The joint between a holder and an adapter: one 2.5 x 8 screw for plastic from the holder side, and a bevelled
nest: the holder's bottom edge sits in a raised rim on the adapter, which centres it and stops it turning.
Both generators use it, so any adapter fits by the same rules. Zb is the holder's tape face and Floor its thickness."""

def params(S):
    P = S.param
    P("ForkD", "51 mm", "Outside of the FIXED upper fork tube, where the adapter goes. REPORTED, not measured: check it", fav=True)
    P("TapeT", "1.1 mm", "Thickness of the VHB tape", fav=True)
    P("ScrewL", "8 mm", "Screw length under the head", fav=True); P("ScrewD", "2.5 mm", "Screw thread diameter", fav=True)
    P("HeadD", "5.6 mm", "Room for the screw head: head diameter + 0.6", fav=True); P("HeadH", "2.2 mm", "Depth of the head recess: head height + 0.2 or more", fav=True)
    P("ClearD", "ScrewD+0.4 mm", "Screw hole in the holder"); P("PilotD", "ScrewD-0.4 mm", "Hole the screw cuts its thread in")
    P("NestC", "1.8 mm", "45 degree bevel round the holder's bottom edge. It drops into the adapter's rim"); P("RimH", "1.3 mm", "Height of the adapter's rim: lower than the bevel, which leaves an even seam line"); P("NestGap", "0.15 mm", "Side gap in the nest")
    P("AdT", "ScrewL-(Floor-HeadH)+1 mm", "Adapter thickness at its thinnest line: leaves 1 mm past the screw"); P("SadR", "ForkD/2+TapeT", "Adapter curve: tube radius + tape")

def cyl(S, name, at, z, d, h, op, body): S.cmd("solid.cylinder", base=[at[0], at[1], z], diameter=d, height=h, operation=op, targets=[body], name=name)

def holder_holes(S, screw):
    """Holes in the holder, at screw = (x, y) expressions."""
    cyl(S, "Screw hole", screw, "Zb-1 mm", "ClearD", "Floor+2 mm", "cut", "Holder"); cyl(S, "Screw head recess", screw, "Zb+Floor-HeadH", "HeadD", "HeadH+1 mm", "cut", "Holder")

def pilot(S, screw):
    ev = S.ev; q = S.pt(screw); S.cmd("solid.hole", position=[screw[0], screw[1], "Zb"], direction=[0, 0, -1], diameter="PilotD", depth="AdT-0.5 mm", name="Screw pilot")
    S.cmd("solid.chamfer", edges=[[q[0]+ev("PilotD")/2, q[1], ev("Zb")]], distance="0.4 mm", body="Adapter", name="Pilot lead-in")

def screw_ref(S, screw):
    """The screw, for pictures and checks: 5 x 2 mm pan head (assumed)."""
    S.cmd("solid.cylinder", base=[*screw, "Zb+Floor-HeadH-ScrewL"], diameter="PilotD", height="ScrewL", operation="new", name="Screw shank (ref)", body_name="Screw (ref)")
    S.cmd("solid.cylinder", base=[*screw, "Zb+Floor-HeadH"], diameter=5, height=2, operation="join", targets=["Screw (ref)"], name="Screw head (ref)")
