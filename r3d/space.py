"""Space props: planets with an atmosphere, a toy spacecraft, plasma and embers."""
from sets import *


def _nt(name): m = bpy.data.materials.new(name); m.use_nodes = True; return m, m.node_tree.nodes, m.node_tree.links


def glow(color, strength=4., a=.35, b=.8, end=1., base=0., noise=0., name="glow", streak=1.):
    """See-through light by facing value (0 = middle of the shape, 1 = its edge): base at a, full at b, nothing at end."""
    m, n, l = _nt(name); n.clear(); o = n.new("ShaderNodeOutputMaterial"); t = n.new("ShaderNodeBsdfTransparent"); e = n.new("ShaderNodeEmission"); e.inputs[0].default_value = lin(color); e.inputs[1].default_value = strength; x = n.new("ShaderNodeMixShader")
    w = n.new("ShaderNodeLayerWeight"); w.inputs[0].default_value = .5; r = n.new("ShaderNodeValToRGB"); el = r.color_ramp.elements; W, K = (1, 1, 1, 1), (0, 0, 0, 1); el[0].position, el[0].color, el[1].position, el[1].color = a, (base, base, base, 1), b, W; q = el.new(end); q.color = K
    r.color_ramp.interpolation = "EASE"; l.new(w.outputs["Facing"], r.inputs[0]); f = r.outputs[0]
    if noise:
        tc = n.new("ShaderNodeTexCoord"); mp = n.new("ShaderNodeMapping"); mp.name = "flow"; mp.inputs["Scale"].default_value = (1, 1, streak); ns = n.new("ShaderNodeTexNoise"); ns.inputs["Scale"].default_value = noise; ns.inputs["Detail"].default_value = 3; rr = n.new("ShaderNodeMapRange"); rr.inputs[1].default_value = .35; rr.inputs[2].default_value = .65
        l.new(tc.outputs["Object"], mp.inputs[0]); l.new(mp.outputs[0], ns.inputs["Vector"]); l.new(ns.outputs[0], rr.inputs[0]); k = n.new("ShaderNodeMath"); k.operation = "MULTIPLY"; l.new(f, k.inputs[0]); l.new(rr.outputs[0], k.inputs[1]); f = k.outputs[0]
    l.new(f, x.inputs[0]); l.new(t.outputs[0], x.inputs[1]); l.new(e.outputs[0], x.inputs[2]); l.new(x.outputs[0], o.inputs[0]); m.cycles.emission_sampling = "NONE"; return m


def planet(r, loc, cols, air="#FF9A62", air_k=1.3, scale=2.2, bump=.35, cap=None, seg=160, rot=(0, 0, 0)):
    """cols = [(0..1, hex)] from low to high ground. cap = colour of polar ice."""
    m, n, l = _nt("planet"); b = n["Principled BSDF"]; b.inputs["Roughness"].default_value = .95; b.inputs["Specular IOR Level"].default_value = .1; tc = n.new("ShaderNodeTexCoord"); a = n.new("ShaderNodeTexNoise"); a.inputs["Scale"].default_value = scale; a.inputs["Detail"].default_value = 9; a.inputs["Roughness"].default_value = .62; a.inputs["Distortion"].default_value = .5
    mp = n.new("ShaderNodeMapping"); mp.inputs["Scale"].default_value = (1 / r,) * 3; l.new(tc.outputs["Object"], mp.inputs[0]); l.new(mp.outputs[0], a.inputs["Vector"]); c = n.new("ShaderNodeValToRGB"); ramp(c, cols); l.new(a.outputs[0], c.inputs[0]); col = c.outputs[0]
    v = n.new("ShaderNodeTexVoronoi"); v.inputs["Scale"].default_value = scale * 5; l.new(mp.outputs[0], v.inputs["Vector"]); vr = n.new("ShaderNodeMapRange"); vr.inputs[1].default_value = .10; vr.inputs[2].default_value = .22; vr.inputs[3].default_value = .72; l.new(v.outputs["Distance"], vr.inputs[0])
    mu = n.new("ShaderNodeVectorMath"); mu.operation = "SCALE"; l.new(col, mu.inputs[0]); l.new(vr.outputs[0], mu.inputs["Scale"]); col = mu.outputs[0]
    if cap:
        s = n.new("ShaderNodeSeparateXYZ"); l.new(mp.outputs[0], s.inputs[0]); mr = n.new("ShaderNodeMapRange"); mr.inputs[1].default_value = .86; mr.inputs[2].default_value = .93; l.new(s.outputs[2], mr.inputs[0]); mx = n.new("ShaderNodeMix"); mx.data_type = "RGBA"; l.new(mr.outputs[0], mx.inputs[0]); l.new(col, mx.inputs[6]); mx.inputs[7].default_value = lin(cap); col = mx.outputs[2]
    l.new(col, b.inputs["Base Color"]); bp = n.new("ShaderNodeBump"); bp.inputs["Strength"].default_value = bump; bp.inputs["Distance"].default_value = r * .02; l.new(a.outputs[0], bp.inputs["Height"]); l.new(bp.outputs[0], b.inputs["Normal"])
    o = ball(r, m, loc, rot=rot, seg=seg)
    if air: ball(r * 1.035, glow(air, air_k, .45, .74, .93, name="air"), loc, seg=seg)
    return o


MARS = [(.30, "#5E2414"), (.45, "#A5472A"), (.56, "#CC6B3C"), (.68, "#E59A62")]
EARTH = [(.30, "#0E3E8E"), (.50, "#1C63C4"), (.53, "#3E8E4E"), (.62, "#7FA05A"), (.70, "#F2F5FF")]


def craft(k=1., wings=True):
    """Our own toy orbiter: gold body, one solar wing, a dish. About 3 units across. Returns (empty, wing empty)."""
    e = empty(); e.scale = (k,) * 3; g = mat("#F2A92E", .28, .9, coat=.3, bump=(9, .35)); w = mat("#F1F3FA", .35, coat=.4); d = mat("#23263C", .5); box(1.0, 1.0, 1.25, g, bevel=.07, parent=e); box(1.06, 1.06, .12, w, (0, 0, .2), bevel=.03, parent=e)
    lathe([(1e-3, 0), (.25, .03), (.48, .13), (.62, .28), (.60, .28), (.46, .10), (.24, 0), (1e-3, -.03)], w, 48, (0, 0, .92), (.0, 0, 0), parent=e); capsule(.03, .30, d, (0, 0, .92), parent=e); ball(.06, mat("#FF5A4D", .3, emit=6), (0, 0, 1.26), parent=e); capsule(.06, .25, d, (0, 0, .62), parent=e)
    lathe([(.10, 0), (.13, -.1), (.24, -.34), (.22, -.34), (.10, -.1)], d, 32, (0, 0, -.62), parent=e); wg = empty((.52, 0, 0), parent=e); capsule(.035, .3, d, (0, 0, 0), (0, pi / 2, 0), parent=wg); pn = mat("#1B3FA8", .18, .4, coat=1.); ln = mat("#DDE4FF", .4)
    for i in range(3 if wings else 0):
        x = .72 + i * .86; box(.82, .05, 1.35, pn, (x, 0, 0), bevel=.012, parent=wg); [box(.80, .056, .016, ln, (x, 0, -.45 + q * .225), parent=wg) for q in range(5)]; [box(.016, .056, 1.33, ln, (x + s * .2, 0, 0), parent=wg) for s in (-1, 1)]
    return e, wg


def embers(n, N, birth, vel, r=.03, col="#FFB23E", emit=5, spread=.6, life=(20, 60), seed=1, f0=0, on=lambda f: 1.):
    """Sparks streaming away. birth(f) -> point, vel = units per frame."""
    rnd = random.Random(seed); S = [(rnd.uniform(-60, n + 2), rnd.uniform(*life), [rnd.gauss(0, 1) for _ in range(3)], [rnd.gauss(0, 1) for _ in range(3)], rnd.uniform(.4, 1.5)) for _ in range(N)]; pos = np.full((n + 2, N, 3), -500, np.float32)
    for f in range(n + 2):
        for i, (b, L, a, c, s) in enumerate(S):
            t = (f - b) % (L * 1.02 + 1) if True else 0
            if t < L and rnd is not None and (i % 100) / 100 < on(f): p = birth(f - t); pos[f, i] = [p[k] + vel[k] * t + a[k] * spread * .35 + c[k] * spread * .02 * t for k in range(3)]
    P = [ball(r * q, mat(k, .5, emit=e), seg=8) for q, k, e in ((1, col, emit), (.7, "#FFE6A8", emit * 1.4), (1.3, "#FF6A2E", emit * .7))]; return instances(pos, np.zeros_like(pos), [i % 3 for i in range(N)], P, f0, [s[4] for s in S])
