"""Reel 027: the late payment pile. Every shot is a function(n frames) that builds and animates one Blender scene."""
import math, os, random, sys
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "r3d"))
from lib import *
import bpy
from mathutils import Vector, noise

TMP = os.path.join(ROOT, "work"); os.makedirs(TMP, exist_ok=True)
pi = math.pi


def packs(k=1.0, h=.1): return bundle_mesh(1.5 * k, .66 * k, h, note_texture(os.path.join(TMP, "note.png")))


def pile(me, layers, step, loc=(0, 0, 0), seed=1, jitter=.03, twist=.035, z0=0, rz=0.):
    rnd = random.Random(seed); L = []
    for i in range(layers):
        L.append(obj(me, (loc[0] + rnd.uniform(-jitter, jitter), loc[1] + rnd.uniform(-jitter, jitter), z0 + i * step), (0, 0, rz + rnd.uniform(-twist, twist))))
    return L


def window_mat(base, lit, sx, sz, p=.45, strength=2.2, seed=0.):
    """Building face with a grid of randomly lit windows (object space)."""
    m = bpy.data.materials.new("win"); m.use_nodes = True; n = m.node_tree.nodes; l = m.node_tree.links; b = n["Principled BSDF"]
    b.inputs["Base Color"].default_value = lin(base); b.inputs["Roughness"].default_value = .35
    g = n.new("ShaderNodeNewGeometry"); s = n.new("ShaderNodeSeparateXYZ"); l.new(g.outputs["Position"], s.inputs[0])
    def M(op, a, b_=None):
        q = n.new("ShaderNodeMath"); q.operation = op
        for i, x in enumerate((a, b_)):
            if x is None: continue
            if isinstance(x, (int, float)): q.inputs[i].default_value = x
            else: l.new(x, q.inputs[i])
        return q.outputs[0]
    u = M("MULTIPLY", M("ADD", M("ADD", s.outputs[0], s.outputs[1]), seed), sx); v = M("MULTIPLY", s.outputs[2], sz)
    fu, fv = M("FRACT", u), M("FRACT", v)
    hole = M("MULTIPLY", M("MULTIPLY", M("GREATER_THAN", fu, .22), M("LESS_THAN", fu, .8)), M("MULTIPLY", M("GREATER_THAN", fv, .28), M("LESS_THAN", fv, .78)))
    c = n.new("ShaderNodeCombineXYZ"); l.new(M("FLOOR", u), c.inputs[0]); l.new(M("FLOOR", v), c.inputs[1])
    w = n.new("ShaderNodeTexWhiteNoise"); w.noise_dimensions = "3D"; l.new(c.outputs[0], w.inputs[0])
    sn = n.new("ShaderNodeSeparateXYZ"); l.new(g.outputs["Normal"], sn.inputs[0]); side = M("LESS_THAN", M("ABSOLUTE", sn.outputs[2]), .5)
    m.cycles.emission_sampling = "NONE"; on = M("MULTIPLY", M("MULTIPLY", hole, side), M("MULTIPLY", M("LESS_THAN", w.outputs[0], p), strength))
    b.inputs["Emission Color"].default_value = lin(lit); l.new(on, b.inputs["Emission Strength"]); return m


def invoice_texture(path, amt, days):
    if os.path.exists(path): return path
    from PIL import Image, ImageDraw, ImageFont
    im = Image.new("RGB", (620, 860), "#FBFAF5"); d = ImageDraw.Draw(im); F = lambda s: ImageFont.truetype(FONT, s)
    d.text((44, 40), "INVOICE", font=F(74), fill="#1A1C28"); d.rectangle([44, 140, 576, 146], fill="#1A1C28")
    for i in range(5):
        d.rounded_rectangle([44, 190 + i * 62, 44 + (300, 250, 330, 210, 280)[i], 212 + i * 62], 8, fill="#C9CAD2"); d.rounded_rectangle([470, 190 + i * 62, 576, 212 + i * 62], 8, fill="#DADBE1")
    d.text((44, 520), "TOTAL", font=F(44), fill="#6B6D7C"); d.text((576, 510), amt, font=F(62), fill="#1A1C28", anchor="ra")
    s = Image.new("RGBA", (560, 200)); e = ImageDraw.Draw(s); e.rounded_rectangle([8, 8, 552, 192], 26, outline="#D8363C", width=14); e.text((280, 74), "UNPAID", font=F(88), fill="#D8363C", anchor="mm"); e.text((280, 150), f"{days} DAYS", font=F(50), fill="#D8363C", anchor="mm")
    s = s.rotate(9, expand=True, resample=Image.BICUBIC); im.paste(s, (24, 590), s); im.save(path); return path


def invoices():
    T = [("₹84,000", 61), ("₹2,10,000", 97), ("₹46,500", 128), ("₹1,75,000", 210)]
    L = []
    for i, (a, d) in enumerate(T):
        p = invoice_texture(os.path.join(TMP, f"inv{i}.png"), a, d); g = 8; v = []; f = []; uv = []
        for y in range(g + 1):
            for x in range(g + 1): X, Y = x / g - .5, y / g - .5; v.append((X * .72, Y, .10 * math.sin(X * 3 + i) * math.cos(Y * 2.5 + i)))
        for y in range(g):
            for x in range(g):
                q = [y * (g + 1) + x, y * (g + 1) + x + 1, (y + 1) * (g + 1) + x + 1, (y + 1) * (g + 1) + x]; f.append(q); uv += [(k % (g + 1) / g, k // (g + 1) / g) for k in q]
        L.append(mesh("inv", v, f, imat(p, .6), True, uv))
    return L


# 1 -------------------------------------------------------------------------------------------------------------------
def street():
    sky([(-1, "#0A0E24"), (0, "#FF9A52"), (.12, "#D8607E"), (.34, "#6A3F9C"), (.62, "#27308A"), (1, "#0D1450")], .8, stars=.9)
    box(60, 60, .2, mat("#2A2C3D", .32, coat=.3, bump=(6, .15)), (0, 10, -.1))
    rnd = random.Random(4); w1 = window_mat("#2C3157", "#FFC46B", .8, .55, .5, 3)
    for s in (-1, 1):
        y = -3
        for i in range(7):
            h = rnd.choice((4.2, 5.6, 7.5, 9)); d = rnd.uniform(3.4, 4.4); x = s * (4.3 + rnd.uniform(0, .5) + 2.2)
            box(4.4, d - .12, h, (w1, mat("#3A3E68", .7), mat("#533B5F", .7))[i % 3], (x, y + d / 2, 0), bevel=.05, z0=0)
            box(.12, d * .72, 2.3, mat("#5D6587", .4, .6), (x - s * 2.24, y + d / 2, 0), z0=.05)                  # shutter
            box(.5, d * .84, .1, mat(("#E5484D", "#2FB7A3", "#F2B632")[(i + (s > 0)) % 3], .6), (x - s * 2.45, y + d / 2, 2.62), (0, s * .3, 0), bevel=.02)
            box(.06, d * .7, .5, mat(("#FFD98A", "#9FE8FF", "#FFB3A1")[(i + (s > 0)) % 3], .5, emit=3.2), (x - s * 2.26, y + d / 2, 3.1), bevel=.02)
            y += d
    area((-3, -6, 7), (0, 0, 4), 620, 4, "#FFD9A0"); area((4, 5, 10), (0, 0, 8), 900, 3, "#7FA0FF"); sunlight((1.05, 0, -.55), 1.5, "#FFC27A", .06)


def yard(n):
    reset(); street(); me = packs(1.35, .16)
    pile(me, 1500, .163, jitter=.05, twist=.05, rz=.12)
    person(shirt="#E0E4F2", trouser="#2A3A66", loc=(-1.12, -2.35, 0), rz=pi - .55, h=1.7, look_up=.5, arm=(.05, .1), tash=False)
    c = camera(16)
    fly(c, n, lambda f: (mix(-.3, .75, smooth(f / n)), -5.3 + .7 * f / n, mix(.5, .8, out(f / n))),
        lambda f: (0, 0, mix(4.9, 7.6, smooth(f / n * 1.05)) + 26 * inn((f - n + 9) / 9, 2)), roll=lambda f: mix(-.05, .04, f / n), shake=.002)


# 2, 8, 9 -------------------------------------------------------------------------------------------------------------
R = 300.
def earth(sun_dir=(-.75, .25, .35)):
    """Night side planet with city lights, clouds and a glowing limb. Surface point (0,0,0), centre (0,0,-R)."""
    m = bpy.data.materials.new("earth"); m.use_nodes = True; n = m.node_tree.nodes; l = m.node_tree.links; b = n["Principled BSDF"]
    tc = n.new("ShaderNodeTexCoord")
    def nz(sc, det, rough=.6):
        q = n.new("ShaderNodeTexNoise"); q.inputs["Scale"].default_value = sc; q.inputs["Detail"].default_value = det; q.inputs["Roughness"].default_value = rough; l.new(tc.outputs["Object"], q.inputs["Vector"]); return q.outputs[0]
    land = n.new("ShaderNodeValToRGB"); ramp(land, [(.47, "#0B2A5E"), (.495, "#1C5C7E"), (.51, "#2E5A3C"), (.6, "#6E6A42"), (.7, "#8D7B57")]); l.new(nz(.016, 9), land.inputs[0]); l.new(land.outputs[0], b.inputs["Base Color"])
    b.inputs["Roughness"].default_value = .55
    def M(op, a, c):
        q = n.new("ShaderNodeMath"); q.operation = op; q.use_clamp = op == "SUBTRACT"
        for i, x in enumerate((a, c)):
            if isinstance(x, (int, float)): q.inputs[i].default_value = x
            else: l.new(x, q.inputs[i])
        return q.outputs[0]
    v = n.new("ShaderNodeTexVoronoi"); v.inputs["Scale"].default_value = .55; l.new(tc.outputs["Object"], v.inputs["Vector"])
    dots = M("POWER", M("SUBTRACT", 1., M("MULTIPLY", v.outputs["Distance"], 1.9)), 5.); pop = M("MULTIPLY", M("SUBTRACT", nz(.03, 6), .47), 9.)
    lm = M("GREATER_THAN", nz(.016, 9), .505); l.new(M("MULTIPLY", M("MULTIPLY", dots, pop), M("MULTIPLY", lm, 7.)), b.inputs["Emission Strength"]); b.inputs["Emission Color"].default_value = lin("#FFB95A")
    e = ball(R, m, (0, 0, -R), seg=256)
    # clouds shell
    cm = bpy.data.materials.new("cl"); cm.use_nodes = True; n = cm.node_tree.nodes; l = cm.node_tree.links; b = n["Principled BSDF"]; b.inputs["Base Color"].default_value = (.9, .93, 1, 1); b.inputs["Roughness"].default_value = 1
    tc = n.new("ShaderNodeTexCoord"); q = n.new("ShaderNodeTexNoise"); q.inputs["Scale"].default_value = .03; q.inputs["Detail"].default_value = 10; q.inputs["Distortion"].default_value = .6; l.new(tc.outputs["Object"], q.inputs["Vector"])
    cr = n.new("ShaderNodeValToRGB"); ramp(cr, [(.5, "#000000"), (.72, "#D0D0D0")]); l.new(q.outputs[0], cr.inputs[0]); l.new(cr.outputs[0], b.inputs["Alpha"]); ball(R + 1.2, cm, (0, 0, -R), seg=256)
    # atmosphere: brighter toward grazing angles, fades out past the limb
    am = bpy.data.materials.new("atm"); am.use_nodes = True; n = am.node_tree.nodes; l = am.node_tree.links; n.clear()
    o = n.new("ShaderNodeOutputMaterial"); em = n.new("ShaderNodeEmission"); tr = n.new("ShaderNodeBsdfTransparent"); ad = n.new("ShaderNodeAddShader"); lw = n.new("ShaderNodeLayerWeight"); cr = n.new("ShaderNodeValToRGB")
    ramp(cr, [(0, "#000000"), (.06, "#0E2A66"), (.17, "#4E9BFF"), (.24, "#BFE4FF"), (.30, "#4C8DEB"), (.55, "#0B2050"), (1, "#020610")]); lw.inputs[0].default_value = .5
    inv = n.new("ShaderNodeMath"); inv.operation = "SUBTRACT"; inv.inputs[0].default_value = 1; l.new(lw.outputs["Facing"], inv.inputs[1]); l.new(inv.outputs[0], cr.inputs[0]); l.new(cr.outputs[0], em.inputs[0]); em.inputs[1].default_value = 1.15
    ge = n.new("ShaderNodeNewGeometry"); mu = n.new("ShaderNodeMath"); mu.operation = "MULTIPLY"; mu.inputs[1].default_value = 1.5; l.new(ge.outputs["Backfacing"], mu.inputs[0]); l.new(mu.outputs[0], em.inputs[1])
    l.new(em.outputs[0], ad.inputs[0]); l.new(tr.outputs[0], ad.inputs[1]); l.new(ad.outputs[0], o.inputs[0])
    a = ball(R * 1.035, am, (0, 0, -R), seg=256); a.visible_shadow = False; a.visible_diffuse = False; a.visible_glossy = False
    d = Vector(sun_dir).normalized(); s = sunlight((0, 0, 0), 3.2, "#FFE3BF", .01); s.rotation_euler = d.to_track_quat("Z", "Y").to_euler()
    sky([(-1, "#01020A"), (1, "#02030C")], 1, stars=1.6); return e


def wide(n):
    reset(); earth((-.9, .3, .16)); H = 112
    me = packs(4.4, .8); pile(me, int(H / .81), .81, jitter=.1, twist=.05, rz=.3); area((-34, -52, 60), (0, 0, 50), 190000, 30, "#FFC468"); area((26, -20, 80), (0, 0, 60), 26000, 20, "#6FA0FF")
    c = camera(30); d0 = n - 24
    def P(f):
        t = smooth(f / d0); p = Vector((mix(-46, 30, t), mix(-150, -170, t), mix(34, 62, t)))
        k = inn((f - d0) / 24, 3); return p.lerp(Vector((6, -16, 1.5)), k)
    fly(c, n, P, lambda f: (0, 0, mix(mix(34, 50, smooth(f / d0)), 1, inn((f - d0) / 24, 2))), roll=lambda f: mix(.06, -.05, smooth(f / n)))


# 3 -------------------------------------------------------------------------------------------------------------------
def table(n):
    reset(); sky([(-1, "#1A1420"), (0, "#4A3350"), (1, "#1B2350")], .5)
    wood = bpy.data.materials.new("wood"); wood.use_nodes = True; nn = wood.node_tree.nodes; l = wood.node_tree.links; b = nn["Principled BSDF"]
    tc = nn.new("ShaderNodeTexCoord"); mp = nn.new("ShaderNodeMapping"); mp.inputs["Scale"].default_value = (.25, 2.2, 1); no = nn.new("ShaderNodeTexNoise"); no.inputs["Scale"].default_value = 1.6; no.inputs["Detail"].default_value = 8; no.inputs["Distortion"].default_value = 1.2
    cr = nn.new("ShaderNodeValToRGB"); ramp(cr, [(.3, "#4A2413"), (.55, "#8A4B26"), (.75, "#B06B38")]); l.new(tc.outputs["Object"], mp.inputs[0]); l.new(mp.outputs[0], no.inputs["Vector"]); l.new(no.outputs[0], cr.inputs[0]); l.new(cr.outputs[0], b.inputs["Base Color"]); b.inputs["Roughness"].default_value = .55
    box(60, 40, 1, wood, (0, 6, -.5), bevel=.1)
    # cutting chai
    gl = mat("#EAF4FF", .04, coat=1, name="glass"); gl.node_tree.nodes["Principled BSDF"].inputs["Alpha"].default_value = .16
    cx, cy = 1.12, .42
    lathe([(1e-3, .02), (.27, .02), (.29, .05), (.37, .9), (.36, .91), (.345, .9), (.27, .1), (1e-3, .1)], gl, 40, (cx, cy, 0)); lathe([(1e-3, .105), (.265, .105), (.334, .74), (1e-3, .745)], mat("#C9783A", .3, emit=.18, coat=.6), 40, (cx, cy, 0))
    lathe([(1e-3, .75), (.3, .752), (.334, .742)], mat("#D9A066", .5), 40, (cx, cy, 0))
    for i in range(3): ball(.05 + .02 * i, mat("#E8BC88", .4), (cx - .12 + .1 * i, cy - .16 + .05 * i, .75), (1, 1, .4))
    # ledger, pen, calculator
    box(2.6, 1.9, .16, mat("#8E1F2B", .6, bump=(30, .1)), (-1.5, 2.5, .08), (0, 0, .22), .03); box(2.5, 1.8, .1, mat(PAPER, .8), (-1.5, 2.48, .1), (0, 0, .22)); box(2.6, .16, .17, mat("#D9B44A", .5), (-1.32, 1.68, .09), (0, 0, .22), .02)
    capsule(.05, 1.5, mat("#1B3FB0", .25, coat=1), (-1.9, 2.2, .24), (pi / 2, 0, 1.15))
    calc = empty((2.7, 2.6, 0), (0, 0, -.35)); box(1.1, 1.7, .16, mat("#20232F", .4), (0, 0, .08), bevel=.06, parent=calc); box(.9, .36, .02, mat("#9DB89B", .2), (0, .58, .165), parent=calc)
    for i in range(16): box(.17, .17, .06, mat("#F2B632" if i % 4 == 3 else "#E6E7EC", .5), (-.34 + (i % 4) * .227, .22 - (i // 4) * .25, .18), bevel=.03, parent=calc)
    me = packs(1, .1); hits = [9, 18]
    for i, h in enumerate(hits):
        o = obj(me)
        def fn(f, h=h, i=i):
            t = (f - h) / FPS; z = i * .103 + (max(0, -t) * 9) ** 2 * .9 + .10 * bounce(t, .11)
            return dict(loc=(-.15 + .02 * i, .1 - .015 * i, z), rot=(mix(0, .5, clamp(-t * 4)) * (1 if i else -1), mix(0, .35, clamp(-t * 4)), .16 - .1 * i + clamp(-t * 3) * .7))
        bake(o, n, fn)
    area((-4, -2, 5), (0, .5, 0), 420, 2.2, "#FFD49A"); area((5, 4, 3.5), (0, .5, .3), 260, 1.6, "#7F9CFF"); area((0, 7, 3), (0, 0, .4), 260, 3, "#FF9D5C")
    c = camera(38, 2.4)
    def P(f):
        t = out(f / n, 2); s = .09 * sum(bounce((f - h) / FPS, .07) for h in hits); return (mix(-1.6, .95, t), mix(-6.2, -5.0, t), mix(2.3, 1.25, t) + s + 3.2 * inn((f - n + 8) / 8, 2))
    fly(c, n, P, lambda f: (.3, .2, .22 + 9 * inn((f - n + 8) / 8, 2)), focus=lambda f: 4.95 + 1.2 * (1 - out(f / n, 2)), roll=lambda f: mix(.05, 0, out(f / n)))


# 4 -------------------------------------------------------------------------------------------------------------------
def man(n):
    reset(); sky([(-1, "#141832"), (0, "#2A3160"), (1, "#141A3C")], .5)
    box(14, 10, .2, mat("#3B4064", .3, coat=.4, bump=(3, .08)), (0, 1, -.1)); box(14, .2, 7, mat("#27305F", .8), (0, 3.2, 0), z0=0)
    rnd = random.Random(8)
    for k, x in enumerate((-1.75, 1.75)):                                                     # racks with cartons
        for z in (0.05, 1.05, 2.05, 3.05): box(2.0, .8, .06, mat("#E07A3A", .4, .3), (x, 2.55, z))
        for dx in (-.98, .98): box(.07, .8, 4, mat("#2D61C9", .4, .3), (x + dx, 2.55, 0), z0=0)
        for z in (0.08, 1.08, 2.08, 3.08):
            xx = x - .85
            while xx < x + .7: w = rnd.uniform(.34, .55); h = rnd.uniform(.35, .72); box(w - .03, .6, h, mat(rnd.choice(("#C08A55", "#B27A47", "#D29F68", "#8E6A8E")), .8), (xx + w / 2, 2.5, z), z0=0, bevel=.012); xx += w
    person(shirt="#E9EDF8", trouser="#2F3E70", loc=(.40, .12, 0), rz=-.95, h=1.7, look_up=.5, arm=(.12, .12))
    me = bundle_mesh(.225, .1, .01, note_texture(os.path.join(TMP, "note.png")))              # width x1.5 so it reads; height is true: 1 cm a pack
    N = 200; T0, T1 = -6, 40; rnd = random.Random(3)
    for i in range(N):
        h = T0 + (T1 - T0) * (i / N) ** .8; jx, jy, jr = rnd.uniform(-.006, .006), rnd.uniform(-.004, .004), rnd.uniform(-.07, .07); o = obj(me)
        def fn(f, h=h, i=i, jx=jx, jy=jy, jr=jr):
            t = (h - f) / FPS; z = i * .01
            return dict(loc=(-.3 + jx, 0 + jy, z + (max(0, t) * 3.4) ** 1.5 * 2.2), rot=(0, 0, .28 + jr + clamp(t * 3) * 2.2), scale=1 if t < .9 else .001)
        bake(o, n, fn)
    area((-2.6, -3, 4.2), (0, 0, 1.3), 190, 1.6, "#FFD9A6"); area((3, -.5, 3.6), (0, 0, 1.2), 120, 1.2, "#7C9BFF"); area((0, 2.2, 4.6), (0, 0, 1.4), 120, 2, "#FFB26B"); area((-.6, -1.2, 5.4), (-.3, 0, 0), 60, .5, "#FFE2AE")
    c = camera(36, 2.8); k = lambda f: smooth(f / 46)
    fly(c, n, lambda f: (mix(-.95, .35, k(f)), mix(-2.7, -3.7, k(f)), mix(.35, 1.75, k(f)) + 6 * inn((f - n + 8) / 8, 2)), lambda f: (mix(-.25, .03, k(f)), 0, mix(.4, 1.28, k(f)) + 9 * inn((f - n + 8) / 8, 2)), focus=lambda f: mix(2.7, 3.75, k(f)), shake=.0012)


# 5 -------------------------------------------------------------------------------------------------------------------
def spire(x, y, H):
    """Our own stepped super tall tower (generic), H high."""
    w = window_mat("#5C6BA8", "#FFE0A0", 1.1, .9, .5, 2.4); st = mat("#C9D4F5", .25, .7)
    for i, (r, a, b) in enumerate([(4.6, 0, .2), (4.0, .2, .36), (3.3, .36, .5), (2.6, .5, .62), (1.9, .62, .73), (1.2, .73, .82)]):
        for q in range(3):
            t = q * 2 * pi / 3 + .4; k = b - .035 * q * (1 if i < 5 else 0)
            o = box(r * 1.15, r * .9, (k - a) * H, w, (x + math.cos(t) * r * .42, y + math.sin(t) * r * .42, 0), (0, 0, t), .12, z0=a * H)
            o = box(r * 1.2, r * .95, .28, st, (x + math.cos(t) * r * .42, y + math.sin(t) * r * .42, k * H), (0, 0, t), .05)
        ball(r * .5, w, (x, y, a * H), (1, 1, .1))
    lathe([(.62, .8 * H), (.42, .88 * H), (.2, .94 * H), (.05, H), (1e-3, H)], st, 24, (x, y, 0)); ball(.22, mat("#FF4A3C", .4, emit=30), (x, y, H))


def city(n):
    reset(); sky([(-1, "#1A1B45"), (-.02, "#E98A5B"), (.06, "#C25E86"), (.22, "#4B3A92"), (.6, "#17205C"), (1, "#0A1036")], .75, stars=.5)
    rnd = random.Random(11); mats = [window_mat(c, l_, .9, .8, .42, 2.0, s) for c, l_, s in (("#2B3263", "#FFC979", 0), ("#39406F", "#FFE7B8", 3.3), ("#4A3A68", "#FF9F6B", 7.1), ("#22315E", "#9FD4FF", 9.2))]
    box(400, 400, 1, mat("#141A3D", .6), (0, 100, -.5))
    V = {i: ([], []) for i in range(4)}
    for gx in range(-14, 15):
        for gy in range(-3, 26):
            x, y = gx * 7 + rnd.uniform(-1, 1), gy * 7 + rnd.uniform(-1, 1)
            if math.hypot(x - 7, y - 12) < 8 or math.hypot(x + 3, y) < 6 or (abs(x) < 11 and y < -4): continue
            h = rnd.uniform(3, 14) + 20 * max(0, rnd.random() - .72) * 2; v, f = V[rnd.randrange(4)]; k = len(v)
            v += [(a + x, b_ + y, c) for a, b_, c in cube_v(rnd.uniform(3.4, 5), rnd.uniform(3.4, 5), h, 0)]; f += [[q + k for q in F] for F in CUBE_F]
    for i in range(4): obj(mesh("city", *V[i], mats[i]))
    spire(7, 13, 82.8)
    me = packs(2.7, .42); pile(me, 330, .43, (-3.2, 0, 0), jitter=.05, twist=.04, rz=.25)
    cm = mat("#F5D7DA", 1.0, name="cl2")
    for i, (x, y, z, s) in enumerate([(-14, 14, 60, 5), (16, 26, 66, 6), (-1, 44, 56, 9), (-10, 34, 74, 6), (24, 10, 52, 4), (-22, 44, 90, 8), (24, 50, 86, 8)]):
        e = cloud((x, y, z), s, i, cm); bake(e, n, lambda f, x=x, y=y, z=z: dict(loc=(x + f * .012, y, z)))
    sunlight((1.25, 0, -.9), 2.6, "#FFB27A", .05); area((-16, -24, 84), (-3, 0, 76), 26000, 12, "#FFD08A"); area((22, -14, 92), (3, 6, 76), 14000, 10, "#8FA8FF")
    c = camera(26); z = lambda f: mix(28, 90, smooth(f / (n - 14) * .97) ) + 40 * inn((f - n + 9) / 9, 2)
    fly(c, n, lambda f: (mix(-9, 6, smooth(f / n)), mix(-25, -31, f / n), z(f)), lambda f: (mix(1, 1.6, f / n), 4, z(f) - mix(-13, 9, smooth(f / (n - 14))) + 22 * inn((f - n + 9) / 9, 2)), roll=lambda f: mix(.07, -.03, smooth(f / n)))


# 6 -------------------------------------------------------------------------------------------------------------------
def everest(n):
    reset(); sky([(-1, "#7F9BE0"), (-.03, "#FFD9A8"), (.05, "#FF9E7A"), (.18, "#B66FA8"), (.42, "#3F4FA8"), (1, "#111C56")], .8, stars=.25)
    N = 540; S = 240.; H = 88.5; xs = np.linspace(-.5, .5, N); v = np.zeros((N * N, 3), np.float32)
    def ridged(x, y, o=6):
        a, s_, fr, w = 1., 0., 1., 1.
        for _ in range(o): q = max(1 - abs(noise.noise((x * fr + 7.3, y * fr + 2.1, .5))) * 1.7, 0) ** 2 * w; w = clamp(q * 1.5); s_ += q * a; fr *= 2.03; a *= .5
        return s_
    for j in range(N):
        for i in range(N):
            x, y = xs[i], xs[j]; r = math.hypot(x, y); th = math.atan2(y, x) + .35 * math.sin(r * 16)            # faceted pyramid: four aretes that wander
            face = 1 + .34 * abs(math.sin(1.5 * th + .5)) ** .8 + .10 * math.sin(5 * th + 2); base = max(0., 1 - (r * 2.0 * face) ** .86)
            rd = ridged(x * 5.5, y * 5.5); h = H * base + 20 * (rd - .95) * clamp(r * 7) * (1 - .3 * base) + 5 * (ridged(x * 19, y * 19, 4) - .9) * clamp(r * 12)
            v[j * N + i] = (x * S, y * S, h - 4 * clamp(r * 5))
    v[:, 2] -= 0; top = v[np.argmax(v[:, 2] - 200 * np.hypot(v[:, 0], v[:, 1]) / S)].copy(); v[:, 2] *= H / top[2]
    f = [(j * N + i, j * N + i + 1, (j + 1) * N + i + 1, (j + 1) * N + i) for j in range(N - 1) for i in range(N - 1)]
    m = bpy.data.materials.new("snow"); m.use_nodes = True; nn = m.node_tree.nodes; l = m.node_tree.links; b = nn["Principled BSDF"]; b.inputs["Roughness"].default_value = .7
    g = nn.new("ShaderNodeNewGeometry"); s = nn.new("ShaderNodeSeparateXYZ"); l.new(g.outputs["Normal"], s.inputs[0]); no = nn.new("ShaderNodeTexNoise"); no.inputs["Scale"].default_value = .22; no.inputs["Detail"].default_value = 8; l.new(g.outputs["Position"], no.inputs["Vector"])
    ad = nn.new("ShaderNodeMath"); ad.operation = "MULTIPLY_ADD"; ad.inputs[1].default_value = .55; l.new(no.outputs[0], ad.inputs[0]); at = nn.new("ShaderNodeAttribute"); at.attribute_name = "slope"; l.new(at.outputs["Fac"], ad.inputs[2])
    cr = nn.new("ShaderNodeValToRGB"); ramp(cr, [(.0, "#232A4A"), (.74, "#3B4470"), (.80, "#DCE6FF"), (1, "#FFFFFF")]); l.new(ad.outputs[0], cr.inputs[0]); l.new(cr.outputs[0], b.inputs["Base Color"])
    from scipy.ndimage import gaussian_filter as gf
    hz = gf(v[:, 2].reshape(N, N), 2.2); gy, gx = np.gradient(hz, S / (N - 1)); sl = 1 / np.sqrt(1 + gx * gx + gy * gy); mt = mesh("mt", v, f, m, True); mt.attributes.new("slope", "FLOAT", "POINT").data.foreach_set("value", sl.astype(np.float32).ravel())
    obj(mt, (0, 26, 0)); px, py = float(top[0]), float(top[1]) + 26
    pole = capsule(.12, 4.2, mat("#D8DCE8", .3, .8), (px, py, H - .3)); g_ = 14; fv = [(x / g_ * 3.6, 0, y * 2.1) for y in (0, 1) for x in range(g_ + 1)]; ff = [(i, i + 1, g_ + 2 + i, g_ + 1 + i) for i in range(g_)]
    fl = obj(mesh("flag", fv, ff, mat("#E5484D", .6), True), (px, py, H + 1.7)); sk = [fl.shape_key_add(name="b")] + [fl.shape_key_add(name=str(i)) for i in range(2)]
    for q, ph in ((1, 0), (2, pi / 2)):
        for i, d in enumerate(sk[q].data): d.co = Vector(fv[i]) + Vector((0, math.sin(fv[i][0] * 2.2 + ph) * .35 * fv[i][0] / 3.6 * 1.6, 0))
    for fr in range(-1, n + 2):
        for q, ph in ((1, 0), (2, pi / 2)): sk[q].slider_min = -1; sk[q].value = math.cos(fr * .5 + ph); sk[q].keyframe_insert("value", frame=fr)
    me = packs(2.6, .42); pile(me, 330, .43, (-13.5, -12, 0), jitter=.05, twist=.04, rz=.2)
    cm = mat("#FFE9DE", 1.0, name="cl3"); rnd = random.Random(5)
    for i in range(46):
        x, y = rnd.uniform(-95, 95), rnd.uniform(-6, 150); cloud((x, y, rnd.uniform(34, 45)), rnd.uniform(10, 18), i, cm)
    pl = empty(); w = mat("#F4F6FF", .3, coat=.5); capsule(.55, 5.6, w, (-2.8, 0, 0), (0, pi / 2, 0), parent=pl); box(1.5, 8.4, .14, w, (.1, 0, -.1), bevel=.05, parent=pl); box(.9, 3, .12, w, (-2.7, 0, .2), bevel=.04, parent=pl); box(1.1, .12, 1.5, mat("#F2B632", .4), (-2.8, 0, .9), (0, -.4, 0), .04, parent=pl)
    bake(pl, n, lambda fr: dict(loc=(mix(-46, 34, fr / n), 18, mix(100, 107, fr / n)), rot=(.12, -.09, .06)))
    sunlight((1.22, 0, -1.15), 5.2, "#FFC48A", .03); area((-34, -46, 92), (-11, -12, 88), 60000, 20, "#FFD08A")
    c = camera(30); zz = lambda f: mix(58, 99, smooth(f / (n - 10))) + 60 * inn((f - n + 8) / 8, 2)
    fly(c, n, lambda f: (mix(-9, 7, smooth(f / n)), mix(-56, -62, f / n), zz(f)), lambda f: (mix(-3, -2.5, f / n), 10, zz(f) - mix(-10, 9, smooth(f / n)) + 40 * inn((f - n + 8) / 8, 2)), roll=lambda f: mix(-.06, .03, smooth(f / n)))


# 7 -------------------------------------------------------------------------------------------------------------------
def floaters(n, count, zc, seed=3, r=(9, 26), size=5.2, arc=(-.62, pi + .62), hole=None):
    rnd = random.Random(seed); I = invoices()
    for i in range(count):
        a = rnd.uniform(*arc); q = rnd.uniform(*r); z = zc + rnd.uniform(-26, 26)
        while hole and hole[1] < z < hole[2] and min(abs(math.cos(a + k * .0022 * n / 4) * q) for k in range(5)) < hole[0]: a = rnd.uniform(*arc); q = rnd.uniform(*r); z = zc + rnd.uniform(-26, 26)
         rr = [rnd.uniform(-3, 3) for _ in range(3)]; w = [rnd.uniform(-.011, .011) for _ in range(3)]; o = obj(I[i % 4]); s = size * rnd.uniform(.7, 1.15)
        bake(o, n, lambda f, a=a, q=q, z=z, rr=rr, w=w, s=s: dict(loc=(math.cos(a + f * .0022) * q, math.sin(a + f * .0022) * q, z + math.sin(f * .02 + a) * .8), rot=[rr[k] + w[k] * f for k in range(3)], scale=s))


def space(n):
    reset(); earth((-.8, .45, .22)); me = packs(3.4, .55); pile(me, 330, .562, jitter=.07, twist=.05, rz=.25); floaters(n, 16, 92, r=(11, 30))
    area((-24, -36, 96), (0, 0, 84), 52000, 16, "#FFD18C"); area((26, -8, 104), (0, 0, 88), 30000, 14, "#6F9BFF")
    c = camera(25); z = lambda f: mix(26, 104, smooth(f / n * .93)) + 34 * inn((f - n + 8) / 8, 2)
    fly(c, n, lambda f: (mix(-17, 15, smooth(f / n)), mix(-30, -33, f / n), z(f)), lambda f: (mix(1.5, -1.5, f / n), 0, z(f) - mix(-6, 9, smooth(f / n)) + 14 * inn((f - n + 8) / 8, 2)), roll=lambda f: mix(.12, -.10, smooth(f / n)))


def top(n):
    reset(); earth((-.8, .45, .22)); H = 120.; me = packs(3.4, .55); L = pile(me, int(H / .562), .562, jitter=.07, twist=.05, rz=.25); zt = len(L) * .562
    k0 = 16                                                                                    # last packs land, then the number
    for j in range(5):
        o = obj(me); h = k0 - 14 + j * 4; bake(o, n, lambda f, h=h, j=j: dict(loc=(.05 * math.sin(j * 2), 0, zt + j * .562 + (max(0, h - f) * .34) ** 1.7 + .5 * bounce((f - h) / FPS, .1)), rot=(0, 0, .25 + .06 * math.sin(j * 3) + max(0, h - f) * .06)))
    zt += 5 * .562; gold = mat("#FFC23D", .22, .85, coat=.5, name="gold3d"); white = mat("#FFFFFF", .3, coat=.6, name="white3d")
    for s, sz, z, m, d in (("₹55,244", 5.6, 8.6, gold, 8), ("CRORE", 4.0, 3.7, white, 14)):
        o = text(s, sz, m, (0, -1, zt + z), depth=.13, bevel=.02)
        bake(o, n, lambda f, z=z, d=d: dict(loc=(0, -1, zt + z + .25 * math.sin(f * .035)), rot=(pi / 2, 0, mix(-1.5, 0, out((f - d) / 26, 4)) + .05 * math.sin(f * .02)), scale=max(.001, back((f - d) / 18))))
    floaters(n, 24, zt + 2, 9, (16, 42), 5.4, (.25, pi - .95), (21, zt - 3, zt + 15)); floaters(n, 7, zt - 9, 12, (12, 16), 4.6, (-.75, -.1)); floaters(n, 6, zt - 10, 15, (12, 16), 4.6, (pi - .5, pi + .1))
    area((-26, -36, zt + 14), (0, 0, zt), 60000, 14, "#FFD18C"); area((30, -14, zt + 10), (0, 0, zt + 2), 42000, 12, "#6F9BFF"); area((0, -30, zt + 8), (0, 0, zt + 6), 9000, 18, "#FFFFFF"); area((8, 26, zt + 20), (0, 0, zt + 6), 40000, 8, "#FFB25E")
    c = camera(27); t = lambda f: smooth(f / n)
    def P(f): a = mix(-.55, .62, f / n) * out(f / 40, 2) ; q = mix(26, 34, out(f / 60)) - 3 * t(f); return (math.sin(a) * q, -math.cos(a) * q, zt + mix(16, 5.5, out(f / 44)) + 3 * t(f))
    fly(c, n, P, lambda f: (0, 0, zt + mix(-6, 1.6, out(f / 40)) - 40 * inn((f - n + 8) / 8, 2)), roll=lambda f: mix(.08, -.05, t(f)))


# 10 ------------------------------------------------------------------------------------------------------------------
def desk(col="#20264F"):
    sky([(-1, "#0C1028"), (0, "#1F2858"), (1, "#0C1130")], .45); box(40, 24, 1, mat("#3A2A4A", .28, coat=.5, bump=(2, .04)), (0, 6, -.5), bevel=.1); box(40, .4, 24, mat(col, .85), (0, 9, 0), z0=-1)


def calendar(n):
    reset(); desk(); fr = mat("#E5484D", .3, coat=.6); dark = mat("#171A2E", .4); plate = mat("#FBF7EC", .5); ink = mat("#171A2E", .5)
    box(6.4, 2.6, .7, fr, (0, 0, .35), bevel=.18); box(6.4, 2.6, .9, fr, (0, 0, 5.35), bevel=.2)
    for x in (-3.0, 3.0): box(.5, 2.6, 5.4, fr, (x, 0, 2.9), bevel=.12)
    box(.18, 2.0, 4.6, fr, (0, .1, 2.9)); box(5.6, .3, 4.4, dark, (0, 1.2, 2.9))
    text("DAYS TO PAY", .56, mat("#FFFFFF", .4), (0, -1.32, 5.35), depth=.05)
    rad = 1.95; gd = mat("#FFC23D", .25, .8, coat=.4)
    for z in (2.9 - .72, 2.9 + .72): box(5.5, .1, .1, gd, (0, -1.36, z), bevel=.03)
    for x in (-2.72, 2.72): box(.1, .1, 1.54, gd, (x, -1.36, 2.9), bevel=.03)
    for x, d, turns, stop in ((-1.38, 4, 1, 36), (1.38, 5, 3, 50)):
        dr = empty((x, .75, 2.9)); s = 2 * rad * math.tan(pi / 10)
        for k in range(10):
            a = k * 2 * pi / 10; e = empty((0, 0, 0), (a, 0, 0), parent=dr); box(2.36, .1, s * .985, plate, (0, -rad, 0), bevel=.03, parent=e); text(str(k), 1.72 * .95, ink, (0, -rad - .05, 0), depth=.02, bevel=0, parent=e)
        end = -d * 2 * pi / 10; st = end + turns * 2 * pi + .6
        bake(dr, n, lambda f, st=st, end=end, stop=stop: dict(rot=(mix(st, end, back((f + 6) / (stop + 6), .5) if f < stop else 1), 0, 0)))
    for i, me in enumerate(invoices() * 2): obj(me, (-4.6 + 1.3 * (i % 4) + (5.2 if i > 3 else 0), -2.6 - .5 * (i % 3), .03 + .02 * i), (0, 0, .5 * math.sin(i * 2.4)), 2.3)
    area((-7, -8, 10), (0, 0, 3), 1500, 3, "#FFD3A0"); area((8, -3, 6), (0, 0, 3), 900, 2.4, "#7D9AFF"); area((0, 6, 11), (0, 0, 4), 900, 4, "#FF8A6B"); area((0, -9, 3), (0, 0, 3), 260, 5)
    c = camera(40, 2.6); fly(c, n, lambda f: (mix(-3.6, 1.7, smooth(f / n)), mix(-13.2, -12.0, smooth(f / n)), mix(1.9, 3.9, out(f / n))), lambda f: (0, 0, 3.0), roll=lambda f: mix(-.05, .015, out(f / n)), focus=lambda f: 11.6, shake=.0012)


def tall(im, ratio=2.06):
    """Lengthen the page screenshot to a phone's shape by repeating an empty row of its last card."""
    a = np.asarray(im); W, h = im.size[0], im.size[1]; rows = a[:, int(W * .1):int(W * .9)].astype(int); flat = [y for y in range(int(h * .85), h) if rows[y].std(axis=0).max() < 2]
    y = flat[-1]; b = np.concatenate([a[:y], np.repeat(a[y:y + 1], 34, 0)]); need = int(W * ratio) - len(b); g = np.tile(a[int(h * .855) if False else 90:91, 2:3], (max(need, 1), W, 1))
    line = a[y:y + 1].copy(); line[:, int(W * .042):int(W * .958)] = (222, 224, 222); return __import__("PIL.Image").Image.fromarray(np.concatenate([b, line, line, g]).astype(np.uint8))


def phone(n):
    reset(); desk("#1B2450")
    from PIL import Image, ImageDraw
    im = Image.open(os.path.join(ROOT, "assets/shots/trading-home-m.webp")).convert("RGB"); im = tall(im); W, H = im.size; p = os.path.join(TMP, "screen.png"); im.resize((1200, round(1200 * H / W)), Image.LANCZOS).save(p)
    ph = empty((0, 0, .12)); w = 3.7; h = w * H / W; fr = .16; body = box(w + fr * 2, .42, h + fr * 2, mat("#11131E", .22, .6, coat=.8), (0, 0, h / 2 + fr), bevel=.2, seg=6, parent=ph)
    y = -.225; obj(mesh("scr", [(-w / 2, y, fr), (w / 2, y, fr), (w / 2, y, h + fr), (-w / 2, y, h + fr)], [(0, 1, 2, 3)], imat(p, .3, emit=1.2), uv=[(0, 0), (1, 0), (1, 1), (0, 1)]), parent=ph)
    box(2.2, 1.3, .16, mat("#C9CEDD", .3, .8), (0, .2, -.04), bevel=.06, parent=ph)
    bake(ph, n, lambda f: dict(rot=(-.05, 0, mix(-.5, 0, smooth((f - 30) / 70)) + .02 * math.sin(f * .05))))
    # unpaid bills fly into the screen
    I = invoices(); rnd = random.Random(6)
    for i in range(22):
        o = obj(I[i % 4]); h0 = 14 + i * 3.3; a = rnd.uniform(-.2, pi + .2); q = rnd.uniform(4.2, 7.5); sx, sz = math.cos(a) * q, 4 + math.sin(a) * q * .8; sy = rnd.uniform(-7, -3); r0 = [rnd.uniform(-2, 2) for _ in range(3)]
        def fn(f, h0=h0, sx=sx, sy=sy, sz=sz, r0=r0):
            t = clamp((f - h0) / 26); k = inn(t, 2.4); return dict(loc=(mix(sx, 0, k), mix(sy, -.35, k), mix(sz + .3 * math.sin(f * .06 + sx), 4.0, k)), rot=[mix(r0[0] + f * .01, pi / 2, k), mix(r0[1], 0, k), mix(r0[2], 0, k)], scale=max(.001, 2.1 * (1 - k) ** .7) if t < 1 else .001)
        bake(o, n, fn)
    me = packs(1.3, .13); [pile(me, k, .133, (x, y_, 0), s, .02, .06, rz=r) for x, y_, k, s, r in ((-4.0, .6, 9, 2, .4), (4.1, .9, 14, 3, -.3), (3.5, -1.5, 4, 5, .5), (-3.5, -1.7, 2, 6, -.2))]
    area((-7, -8, 9), (0, 0, 4), 1200, 3, "#FFD3A0"); area((9, -2, 7), (0, 0, 4), 1100, 2.6, "#7D9AFF"); area((0, 6, 12), (0, 0, 5), 1200, 4, "#FFB45E")
    c = camera(36, 3.2); k = lambda f: smooth((f - n * .42) / (n * .42))
    fly(c, n, lambda f: (mix(mix(3.4, -.8, smooth(f / 90)), 0, k(f)), mix(mix(-16.5, -15, smooth(f / 90)), -7.3, k(f)), mix(mix(2.2, 4.8, smooth(f / 90)), 2.7, k(f))), lambda f: (0, 0, mix(3.9, 2.72, k(f))), roll=lambda f: mix(.05, 0, smooth(f / 80)), focus=lambda f: mix(15, 7.1, k(f)), shake=.001)


# last ----------------------------------------------------------------------------------------------------------------
def loop(n):
    """Looking straight down from the top of the pile: one more pack lands. Cuts back to frame 0."""
    reset(); sky([(-1, "#10163C"), (0, "#E58A62"), (.15, "#51407F"), (1, "#0B1136")], .8)
    rnd = random.Random(21); mats = [window_mat(c, l_, .9, .8, .42, 2.4, s) for c, l_, s in (("#2B3263", "#FFC979", 0), ("#39406F", "#FFE7B8", 3.3), ("#4A3A68", "#FF9F6B", 7.1))]; V = {i: ([], []) for i in range(3)}; Z = -190
    box(900, 900, 1, bpy.data.materials.get("x") or mat("#1B2250", .7), (0, 0, Z - .5)); glow = mat("#FFB45A", .5, emit=5)
    for gx in range(-20, 21):
        for gy in range(-20, 21):
            x, y = gx * 11, gy * 11
            if abs(gx) < 1 and abs(gy) < 1: continue
            h = rnd.uniform(4, 26); v, f = V[rnd.randrange(3)]; k = len(v); v += [(a + x, b_ + y, c) for a, b_, c in cube_v(7, 7, h, Z)]; f += [[q + k for q in F] for F in CUBE_F]
    for i in range(3): obj(mesh("c", *V[i], mats[i]))
    for g in range(-20, 21): box(.7, 460, .1, glow, (g * 11 + 5.5, 0, Z + .1)); box(460, .7, .1, glow, (0, g * 11 + 5.5, Z + .1))
    me = packs(4.4, .7); pile(me, 270, .71, z0=-270 * .71, jitter=.09, twist=.05, rz=.3, seed=4); h = 20
    o = obj(me); bake(o, n, lambda f: dict(loc=(.1, 0, (max(0, h - f) * .5) ** 1.6 + .8 * bounce((f - h) / FPS, .1)), rot=(0, 0, .34 + max(0, h - f) * .05)))
    cm = mat("#F7D9D2", 1., name="cl9"); [cloud((x, y, z), s, i, cm) for i, (x, y, z, s) in enumerate([(-22, 14, -90, 11), (26, -12, -105, 13), (16, 34, -120, 15), (-30, -26, -115, 13), (4, -40, -98, 11)])]
    sunlight((.8, .5, 0), 2.6, "#FFC590", .04); area((-10, -10, 16), (0, 0, 0), 5200, 6, "#FFD9A0"); area((14, 6, 12), (0, 0, -4), 3600, 5, "#86A0FF")
    c = camera(24); fly(c, n, lambda f: (mix(4.4, 2.6, smooth(f / n)), mix(-7.6, -6.2, smooth(f / n)), mix(11.5, 10, smooth(f / n)) + .25 * bounce((f - h) / FPS, .08)), lambda f: (.4, 1.0, -6), roll=lambda f: mix(-.12, .22, smooth(f / n)))


SHOTS = dict(yard=yard, wide=wide, table=table, man=man, city=city, everest=everest, space=space, top=top, calendar=calendar, phone=phone, loop=loop)
