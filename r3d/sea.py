"""Sea, canal banks and container ships. 1 unit = 10 metres."""
from sets import *
import bmesh
BOX = ("#E5484D", "#F2B632", "#2FB7A3", "#4C7DF0", "#F4EFE2", "#FF8A5B", "#8E6AD8", "#2E9E5B")


def water(col="#0C4F78", deep="#083050", wave=.10, scale=.55, y=0., size=2000, loc=(0, 0, 0), w=None):
    m = bpy.data.materials.new("water"); m.use_nodes = True; n = m.node_tree.nodes; l = m.node_tree.links; b = n["Principled BSDF"]; b.inputs["Roughness"].default_value = .10; b.inputs["Specular IOR Level"].default_value = .55; tc = n.new("ShaderNodeTexCoord"); mp = n.new("ShaderNodeMapping"); mp.name = "flow"; l.new(tc.outputs["Object"], mp.inputs[0])
    a = n.new("ShaderNodeTexNoise"); a.inputs["Scale"].default_value = scale; a.inputs["Detail"].default_value = 5; a.inputs["Distortion"].default_value = .8; l.new(mp.outputs[0], a.inputs["Vector"]); bp = n.new("ShaderNodeBump"); bp.inputs["Strength"].default_value = wave * 3; bp.inputs["Distance"].default_value = .25; l.new(a.outputs[0], bp.inputs["Height"]); l.new(bp.outputs[0], b.inputs["Normal"])
    c = n.new("ShaderNodeTexNoise"); c.inputs["Scale"].default_value = scale * .07; l.new(mp.outputs[0], c.inputs["Vector"]); r = n.new("ShaderNodeValToRGB"); ramp(r, [(.35, deep), (.65, col)]); l.new(c.outputs[0], r.inputs[0]); l.new(r.outputs[0], b.inputs["Base Color"])
    s = size / 2; o = obj(mesh("water", [(-(w or s), -s, 0), ((w or s), -s, 0), ((w or s), s, 0), (-(w or s), s, 0)], [(0, 1, 2, 3)], m), loc); return o


def flow(o, n, v):
    k = o.data.materials[0].node_tree.nodes["flow"].inputs["Location"]
    for f in range(-1, n + 2): k.default_value = [q * f for q in v]; k.keyframe_insert("default_value", frame=f)


def sand(name="sand"):
    m = bpy.data.materials.new(name); m.use_nodes = True; n = m.node_tree.nodes; l = m.node_tree.links; b = n["Principled BSDF"]; b.inputs["Roughness"].default_value = .95; tc = n.new("ShaderNodeTexCoord"); a = n.new("ShaderNodeTexNoise"); a.inputs["Scale"].default_value = .28; a.inputs["Detail"].default_value = 8; l.new(tc.outputs["Object"], a.inputs["Vector"]); r = n.new("ShaderNodeValToRGB"); ramp(r, [(.32, "#B9854E"), (.52, "#DDAE72"), (.70, "#F0CC94")]); l.new(a.outputs[0], r.inputs[0]); l.new(r.outputs[0], b.inputs["Base Color"])
    bp = n.new("ShaderNodeBump"); bp.inputs["Strength"].default_value = .5; bp.inputs["Distance"].default_value = .5; l.new(a.outputs[0], bp.inputs["Height"]); l.new(bp.outputs[0], b.inputs["Normal"]); return m


def bank(side, half, m, L=900, h=1.1, seed=1):
    """One side of the canal: a slope out of the water, then desert with soft dunes."""
    rnd = np.random.default_rng(seed); X = np.array([0, .7, 1.8, 3.4, 6, 11, 20, 40, 90, 300]); Z = np.array([-.8, .15, .75, h, h, h, h, h, h, h]); Y = np.linspace(-120, L, 260); V = []; ph = rnd.uniform(0, 6, 4)
    for y in Y:
        for x, z in zip(X, Z): d = 0 if x < 4 else (math.sin(y * .11 + ph[0] + x * .05) + .6 * math.sin(y * .27 + ph[1] - x * .08)) * min(1.6, (x - 4) * .05); V.append((side * (half + x + .25 * math.sin(y * .35 + ph[2])), y, z + d))
    k = len(X); F = [(j * k + i, j * k + i + 1, (j + 1) * k + i + 1, (j + 1) * k + i)[::side] for j in range(len(Y) - 1) for i in range(k - 1)]; return obj(mesh("bank", V, F, m, True))


def ship(L=40., B=5.9, H=3.1, hull="#1E3A5F", detail=True, seed=1, high=7, one=False):
    """Container ship along +Y (bow), waterline at z=0. Returns an empty (or one joined mesh object if one=True)."""
    bm = bmesh.new(); M = [mat(hull, .4, coat=.3), mat("#A33A2E", .6), mat("#EDEFF7", .5), mat("#1A1D2B", .3), mat("#C9CEDD", .5)] + [mat(q, .6) for q in BOX]; rnd = random.Random(seed)
    def half_w(t, z):                                                    # t 0 stern .. 1 bow
        b = 1 if t < .80 else math.cos(min(1, (t - .80) / .20) * pi / 2) ** (.62 + .5 * (1 - z)); s = .82 + .18 * min(1, t / .06); return B / 2 * b * s * (1 if z > .35 or t < .8 else mix(.72, 1, z / .35))
    N = 40 if detail else 14; zs = [-.9, .25, H * .55, H] if detail else [-.4, H]; R_ = []
    for z in zs:
        q = max(0, z / H); T = [i / N for i in range(N + 1)]; sh = lambda t: (t - .5) * L * (1 + .0 * q) + (.035 * L * (q - .5) if t > .97 else 0); pr = [(half_w(t, q), sh(t), z + (.45 * max(0, (t - .86) / .14) if z == H else 0)) for t in T]; R_.append([bm.verts.new(p) for p in pr] + [bm.verts.new((-x, y, zz)) for x, y, zz in pr[::-1]])
    k = len(R_[0])
    for a, (r0, r1) in enumerate(zip(R_, R_[1:])):
        for i in range(k): f = bm.faces.new((r0[i], r0[(i + 1) % k], r1[(i + 1) % k], r1[i])); f.material_index = 1 if a == 0 and detail else 0
    bm.faces.new(R_[-1]).material_index = 4
    def cube(cx, cy, z0, sx, sy, sz, mi):
        v = [bm.verts.new((x + cx, y + cy, z + z0)) for x, y, z in cube_v(sx, sy, sz, 0)]
        for f in CUBE_F: bm.faces.new([v[i] for i in f]).material_index = mi
    if detail:
        bays = 22; by = L * .82 / bays
        for b in range(bays):
            y = -L * .455 + (b + .5) * by; t = y / L + .5
            if b in (4, 15): continue
            cols = int(half_w(min(1, t + .5 * by / L), 1) * 2 // .49); top = high - (2 if b < 2 or b > bays - 4 else 0) + rnd.choice((0, 0, -1))
            for c in range(cols):
                hh = max(1, top - (rnd.random() < .18))
                for lv in range(hh):
                    if c in (0, cols - 1) or lv >= hh - 1 or b in (3, 5, 14, 16, 0, bays - 1): cube((c - (cols - 1) / 2) * .49, y, H + .08 + lv * .52, .465, by * .94, .50, 5 + rnd.randrange(8))
        for y, hh, d in ((-L * .455 + 15.5 * by, 7.2, 1.1), (-L * .455 + 4.5 * by, 5.4, 1.2)):
            cube(0, y, H, B * .62, d, hh, 2); cube(0, y + .1, H + hh - .9, B * .92, d * .8, .7, 2)
            for lv in range(int(hh / .6) - 1): cube(0, y + d / 2 + .01, H + .5 + lv * .6, B * .52, .03, .22, 3)
            cube(0, y + d * .52, H + hh - .72, B * .86, .06, .34, 3)
        cube(0, -L * .455 + 4.5 * by - .2, H + 5.4, 1.6, .9, 1.6, 0)
    else:
        for b in range(6): cube(0, (-.38 + b * .135) * L, H, B * .8, L * .12, rnd.uniform(.5, 1.0) * H * .9, 5 + rnd.randrange(8))
        cube(0, -.42 * L, H, B * .7, L * .05, H * 1.5, 2)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces); me = bpy.data.meshes.new("ship"); bm.to_mesh(me); bm.free(); [me.materials.append(q) for q in M]; o = obj(me)
    if detail:
        for p in me.polygons: p.use_smooth = p.material_index in (0, 1)
        o.modifiers.new("e", "EDGE_SPLIT").split_angle = .6
    return o


def digger(k=1.):
    """Little yellow excavator, about 1 unit long. Returns (empty, boom, stick)."""
    e = empty(); e.scale = (k,) * 3; y = mat("#F6B21A", .4, coat=.5); d = mat("#1A1C28", .6); g = mat("#9CC2E8", .1, coat=1); 
    for s in (-1, 1): box(.22, 1.0, .22, d, (s * .30, 0, 0), z0=0, bevel=.09, seg=5, parent=e)
    t = empty((0, 0, .26), parent=e); box(.62, .78, .34, y, (0, -.08, 0), z0=0, bevel=.06, parent=t); box(.28, .36, .40, y, (-.16, .16, .30), z0=0, bevel=.04, parent=t); box(.29, .37, .24, g, (-.16, .165, .40), z0=0, bevel=.03, parent=t); box(.50, .20, .22, d, (0, -.44, .06), z0=0, bevel=.05, parent=t)
    b = empty((.10, .30, .26), parent=t); box(.10, .11, .95, y, (0, 0, 0), z0=0, bevel=.03, parent=b); s = empty((0, 0, .95), parent=b); box(.08, .09, .62, y, (0, 0, 0), z0=0, bevel=.03, parent=s); box(.26, .20, .20, d, (0, .04, .62), z0=0, bevel=.05, parent=s); return e, t, b, s
