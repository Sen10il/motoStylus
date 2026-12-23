"""Press-fit strips: an orange strip that pushes into a straight-sided slot and stays there without glue.
The strip is a little narrower than its slot, so it always starts. Small ribs on both long edges are a little wider than the slot: they
crush as it goes in and do the holding. The ribs start behind the front face, so they do not show, and they get thinner toward the back,
which makes the strip start easily and still lock by friction (6 degrees is less than the angle at which plastic slips on plastic)."""

def params(S):
    P = S.param
    P("StripGap", "0.15 mm", "Strip: gap to the slot, all round"); P("StripGrip", "0.1 mm", "Strip: the ribs are this much wider than the slot in total. More = tighter", fav=True); P("RibR", "0.6 mm", "Strip: rib radius"); P("RibIn", "0.4 mm", "Strip: ribs start this far behind the front face")

def finish_strip(S, body, name, front, back):
    """Bevels: 0.15 on the front edge (it is the first layer, which spreads a little), 0.2 on the back as a lead-in. front, back: a point on each edge."""
    S.cmd("solid.chamfer", edges=[front], distance="0.15 mm", body=body, name=f"{name} front bevel"); S.cmd("solid.chamfer", edges=[back], distance="0.2 mm", body=body, name=f"{name} lead-in")

def ribs(S, body, name, sketch, centres, depth):
    """Crush ribs. centres: expression points in the plane of the front face."""
    S.sketch(f"{name} ribs", **sketch)
    for c in centres: S.circle(c, "RibR")
    S.end(); S.cmd("solid.extrude", sketch=f"{name} ribs", start_offset="0 mm-RibIn", distance=f"{depth}-RibIn", direction="negative", taper="0 deg-6 deg", operation="join", targets=[body], name=f"{name} ribs body")
