"""Dairy country: hills, fences, cows, a barn, milk trucks and one very big comma."""
from town import *
SKY = [(-1, "#6FA35A"), (0, "#FFE9C4"), (.05, "#FFD9A6"), (.2, "#9CD0F2"), (.6, "#4A9BE0"), (1, "#2A6FC0")]


def hills(seed=1, col=("#5E9E3F", "#7CBB4C", "#A5D25E"), flat=16, amp=5., size=320, N=130):
    """Rolling grass, flat near the middle. Returns the height function."""
    r = np.random.default_rng(seed); ph = r.uniform(0, 6, 8)
    def z(x, y): d = math.hypot(x, y); k = smooth((d - flat) / 40); return k * amp * (1 + .8 * math.sin(x * .05 + ph[0]) * math.cos(y * .045 + ph[1]) + .5 * math.sin(x * .11 + ph[2] + y * .07))
    V = []; g = [((i / N) * 2 - 1) for i in range(N + 1)]; g = [math.copysign(abs(q) ** 1.7, q) * size for q in g]
    for y in g:
        for x in g: V.append((x, y, z(x, y)))
    m = bpy.data.materials.new("grass"); m.use_nodes = True; n = m.node_tree.nodes; l = m.node_tree.links; b = n["Principled BSDF"]; b.inputs["Roughness"].default_value = .95; tc = n.new("ShaderNodeTexCoord"); a = n.new("ShaderNodeTexNoise"); a.inputs["Scale"].default_value = .22; a.inputs["Detail"].default_value = 8; l.new(tc.outputs["Object"], a.inputs["Vector"]); c = n.new("ShaderNodeValToRGB"); ramp(c, list(zip((.34, .52, .70), col))); l.new(a.outputs[0], c.inputs[0]); l.new(c.outputs[0], b.inputs["Base Color"])
    f = n.new("ShaderNodeTexNoise"); f.inputs["Scale"].default_value = 9; l.new(tc.outputs["Object"], f.inputs["Vector"]); bp = n.new("ShaderNodeBump"); bp.inputs["Strength"].default_value = .5; bp.inputs["Distance"].default_value = .15; l.new(f.outputs[0], bp.inputs["Height"]); l.new(bp.outputs[0], b.inputs["Normal"])
    k = N + 1; obj(mesh("hills", V, [(j * k + i, j * k + i + 1, (j + 1) * k + i + 1, (j + 1) * k + i) for j in range(N) for i in range(N)], m, True)); return z


def cow(seed=1, k=1.):
    """Round toy cow facing -Y, about 1.5 tall. Returns (empty, head empty)."""
    e = empty(); e.scale = (k,) * 3; m = bpy.data.materials.get(f"cow{seed % 3}")
    if not m:
        m = bpy.data.materials.new(f"cow{seed % 3}"); m.use_nodes = True; n = m.node_tree.nodes; l = m.node_tree.links; b = n["Principled BSDF"]; b.inputs["Roughness"].default_value = .7; tc = n.new("ShaderNodeTexCoord"); mp = n.new("ShaderNodeMapping"); mp.inputs["Location"].default_value = (seed * 3.1, seed * 1.7, seed); a = n.new("ShaderNodeTexNoise"); a.inputs["Scale"].default_value = 1.5; l.new(tc.outputs["Object"], mp.inputs[0]); l.new(mp.outputs[0], a.inputs["Vector"]); c = n.new("ShaderNodeValToRGB"); ramp(c, [(.47, "#FBF8F0"), (.50, "#22242E")]); l.new(a.outputs[0], c.inputs[0]); l.new(c.outputs[0], b.inputs["Base Color"])
    pk = mat("#F4A9A8", .6); dk = mat("#22242E", .6); wh = mat("#FBF8F0", .7); ball(.52, m, (0, .1, .98), (.92, 1.45, .90), parent=e, seg=36)
    for x in (-.26, .26):
        for y in (-.42, .58): capsule(.095, .5, wh, (x, y, .18), r2=.12, parent=e); lathe([(1e-3, 0), (.115, 0), (.105, .15), (1e-3, .16)], dk, 20, (x, y, 0), parent=e)
    ball(.2, pk, (0, .42, .55), (1, 1, .7), parent=e); capsule(.02, .6, wh, (0, .84, .62), (-.12, 0, 0), parent=e); ball(.06, dk, (0, .80, .60), (1, 1, 1.6), parent=e)
    h = empty((0, -.72, 1.32), parent=e); ball(.27, m, (0, 0, 0), (.95, 1.05, 1.1), parent=h); ball(.19, pk, (0, -.24, -.10), (1.1, .8, .8), parent=h)
    for s in (-1, 1): ball(.036, dk, (s * .11, -.25, .09), parent=h); ball(.02, dk, (s * .07, -.385, -.08), parent=h); ball(.10, m, (s * .30, .02, .12), (1.5, .5, .8), (0, s * .4, 0), parent=h); capsule(.035, .12, mat("#E9D9B0", .5), (s * .13, .03, .24), (0, s * .5, 0), r2=.015, parent=h)
    return e, h


def truck(name="MILK", col="#2E7BE0"):
    """Milk tanker facing -X, about 6 long. Returns (empty, wheels)."""
    e = empty(); c = mat(col, .3, coat=.7); w = mat("#F7F8FC", .25, .1, coat=.8); d = mat("#16181F", .6); g = mat("#1B2340", .1, coat=1); s = mat("#C9CEDD", .25, .9); box(6.4, 1.3, .22, d, (0, 0, .62), bevel=.04, parent=e); box(1.5, 1.75, 1.75, c, (-2.45, 0, .55), z0=0, bevel=.16, seg=5, parent=e); box(.08, 1.45, .75, g, (-3.18, 0, 1.75), (0, .10, 0), .03, parent=e); [box(.75, .04, .62, g, (-2.45, q * .875, 1.75), bevel=.03, parent=e) for q in (-1, 1)]; box(.12, 1.7, .26, s, (-3.2, 0, .68), bevel=.05, parent=e); [ball(.13, mat("#FFF3D0", .3, emit=3), (-3.2, q * .62, 1.02), (.5, 1, 1), parent=e) for q in (-1, 1)]
    lathe([(1e-3, 0), (.70, .03), (.92, .16), (1.0, .4), (1.0, 3.7), (.92, 3.94), (.70, 4.07), (1e-3, 4.1)], w, 56, (-1.45, 0, 1.75), (0, pi / 2, 0), (.86, 1, 1), parent=e); [ring(1.012, .035, s, (-1.45 + q, 0, 1.75), (0, pi / 2, 0), e) for q in (.5, 1.5, 2.6, 3.6)]; box(.7, .5, .16, s, (.6, 0, 2.63), bevel=.05, parent=e)
    text(name, .95, c, (.6, -1.005, 1.72), depth=.01, bevel=0, parent=e); W = []
    for x in (-2.35, .9, 2.0):
        for y in (-.78, .78): q = empty((x, y, .46), parent=e); lathe([(1e-3, -.16), (.40, -.16), (.46, -.11), (.46, .11), (.40, .16), (1e-3, .16)], d, 32, rot=(pi / 2, 0, 0), parent=q); lathe([(1e-3, -.17), (.22, -.17), (.24, -.12)], s, 6, rot=(pi / 2, 0, 0), parent=q); lathe([(.24, .12), (.22, .17), (1e-3, .17)], s, 6, rot=(pi / 2, 0, 0), parent=q); W.append(q)
    return e, W


def comma(k=1., m=None):
    """A fat glossy comma, about 3.4 k tall, standing upright, its centre at the origin."""
    c = bpy.data.curves.new("comma", "CURVE"); c.dimensions = "2D"; c.fill_mode = "BOTH"; s = c.splines.new("BEZIER"); P = [((-1.0, .75), (-1.0, .20), (-1.0, 1.30)), ((0, 1.75), (-.55, 1.75), (.58, 1.75)), ((1.05, .62), (1.05, 1.25), (1.05, -.45)), ((-.62, -1.65), (.45, -1.35), (-.72, -1.62)), ((-.70, -1.38), (-.78, -1.50), (-.10, -1.05)), ((.10, -.25), (.10, -.62), (-.05, -.25)), ((-1.0, .75), (-.62, -.25), (-1.0, .75))]; P = P[:-1]
    s.bezier_points.add(len(P) - 1)
    for b, (p, l, r) in zip(s.bezier_points, P): b.co = (*p, 0); b.handle_left = (*l, 0); b.handle_right = (*r, 0)
    s.bezier_points[0].handle_left = (-1.0, .18, 0); s.bezier_points[-1].handle_right = (-.62, -.25, 0); s.use_cyclic_u = True; s.resolution_u = 24; c.extrude = .36; c.bevel_depth = .13; c.bevel_resolution = 5; c.materials.append(m or mat("#E3262E", .16, coat=1.)); e = empty(); o = obj(c, rot=(pi / 2, 0, 0), scale=(k,) * 3, parent=e); return e


def barn(k=1.):
    e = empty(); e.scale = (k,) * 3; r = mat("#B5352C", .75); w = mat("#F7F4EA", .7); g = mat("#4A4F66", .6); box(8, 10, 5, r, z0=0, parent=e); P = [(-4.3, 5.0), (-3.0, 7.4), (0, 9.0), (3.0, 7.4), (4.3, 5.0)]
    V = [(x, y, z) for y in (-5.02, 5.02) for x, z in P]; obj(mesh("gable", V, [(0, 1, 2, 3, 4), (9, 8, 7, 6, 5)], r), parent=e)
    for (x0, z0), (x1, z1) in zip(P, P[1:]): d = Vector((x1 - x0, 0, z1 - z0)); n = Vector((-d.z, 0, d.x)).normalized() * .25; v = [(x0, y, z0) for y in (-5.6, 5.6)] + [(x1, y, z1) for y in (5.6, -5.6)]; v += [(a + n.x, b, c + n.z) for a, b, c in v]; obj(mesh("roof", v, CUBE_F, g), parent=e)
    box(3.2, .1, 3.6, w, (0, -5.04, 0), z0=0, parent=e); box(2.9, .12, 3.3, r, (0, -5.05, .15), z0=0, parent=e); [box(.22, .14, 4.4, w, (0, -5.07, 1.8), (0, s * .72, 0), parent=e) for s in (-1, 1)]; box(1.5, .1, 1.5, w, (0, -5.06, 6.3), parent=e); box(1.2, .12, 1.2, mat("#27304F", .3), (0, -5.07, 6.3), parent=e); return e


def fence(P, m=None):
    m = m or mat("#F7F4EA", .7)
    for a, b in zip(P, P[1:]):
        a, b = Vector(a), Vector(b); L = (b - a).length; q = math.atan2(b.y - a.y, b.x - a.x); box(.18, .18, 1.3, m, tuple(a), z0=-.2, bevel=.02); [box(L, .07, .16, m, tuple((a + b) / 2 + Vector((0, 0, z))), (0, -math.atan2(b.z - a.z, math.hypot(b.x - a.x, b.y - a.y)), q)) for z in (.45, .85)]
