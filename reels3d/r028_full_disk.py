"""Reel 028: one full disk, fourteen factories. Dominoes from start to end."""
import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "r3d"))
from sets import *
COL = ("#E5484D", "#F2B632", "#2FB7A3", "#4C7DF0", "#A98BFF", "#FF8A5B")
DUSK = [(-1, "#0A0E24"), (0, "#FF9A52"), (.10, "#D8607E"), (.30, "#6A3F9C"), (.6, "#27308A"), (1, "#0D1450")]


def slab(w, t, h, m, words=None, size=None, ink="#FFFFFF", mark=None):
    """A domino that stands with its front bottom edge on the origin and falls toward +Y. Words face -Y."""
    o = box(w, t, h, m, (0, 0, 0), bevel=min(t, h) * .16, seg=4, z0=0)
    for v in o.data.vertices: v.co.y -= t / 2
    ik = mat(ink, .4)
    if words:
        L = words.split("\n"); s = size or w * .8 / max(2.2, max(len(q) for q in L) * .62)
        for i, q in enumerate(L): text(q, s, ik, (0, -t - .002 * h, h * .56 - (i - (len(L) - 1) / 2) * s * 1.15), depth=.02, bevel=.004, parent=o)
    if mark: mark(o, w, t, h)
    return o


def drive(h=.62):
    """Our own generic hard disk, standing up like a domino."""
    w, t = h * .72, h * .2; o = slab(w, t, h, mat("#B9C1D6", .28, .85, coat=.4)); y = -t - .004 * h
    def ring(r, m, d, z): return lathe([(1e-3, d), (r, d), (r, 0)], m, 48, (0, y, z), (pi / 2, 0, 0), parent=o)
    box(w * .9, .02 * h, h * .92, mat("#2A3150", .4), (0, y, h * .5), bevel=.03 * h, parent=o); ring(w * .40, mat("#E8ECF8", .12, 1.), h * .03, h * .60); ring(w * .12, mat("#5B6486", .3, .8), h * .05, h * .60)
    arm = box(w * .07, h * .03, h * .42, mat("#F2B632", .3, .6), (w * .22, y - h * .045, h * .36), (0, .55, 0), .01 * h, parent=o); ball(h * .045, mat("#FF3B30", .3, emit=16), (-w * .32, y - h * .03, h * .12), parent=o)
    return o


def stairs(first, n, grow, gap, t=.17):
    """Domino row that grows: [(y centre, height, thickness)] starting at y=0."""
    D = []; y = 0.; h = first
    for i in range(n): D.append((y, h, h * t)); y += h * gap + h * grow * t / 2; h *= grow
    return D


def ground(c="#2A2C4A"): box(9000, 9000, .4, mat(c, .34, coat=.25), (0, 300, -.2))


ROW = stairs(.62, 15, 1.40, .52, .15)
def row(ang, n, plants=True):
    drv = drive(.62); drv.location = (0, ROW[0][0] + ROW[0][2] / 2, 0); bake_(drv, ang[:, 0], n); glow = []
    for i, (y, h, t) in enumerate(ROW[1:], 1):
        def windows(o, w, t_, h_, i=i):
            for k in range(5): box(w * .11, .012 * h_, h_ * .05, mat("#FFD98A", .5, emit=5), ((k - 2) * w * .17, -t_ - .004 * h_, h_ * .90), parent=o)
            for sx, hh in ((-.3, .16), (-.08, .11)): box(w * .10, t_ * .55, h_ * hh, mat("#F4EFE2", .6), (sx * w, -t_ / 2, h_ * .99), z0=0, bevel=.01 * h_, parent=o)
        o = slab(h * .62, t, h, mat(COL[i % 6], .32, coat=.5), str(i), h * .40, mark=windows); o.location = (0, y + t / 2, 0); bake_(o, ang[:, i], n)


def bake_(o, a, n): bake(o, n, lambda f: dict(rot=(-float(a[int(clamp(f, 0, len(a) - 1))]), 0, 0)))


def giant(n):
    reset(); sky(DUSK, .85, stars=.7); ground(); ang = phys.dominoes(ROW, n + 2, phys.times(ROW, 20, n - 14, .30)); row(ang, n)
    sunlight((1.12, 0, -.75), 2.6, "#FFB27A", .05); area((-1.8, -2.4, 2.4), (0, 0, .3), 42, .7, "#FFE0B0"); area((-60, -10, 60), (0, 60, 24), 90000, 24, "#FFD19A"); area((60, 20, 80), (0, 80, 30), 90000, 30, "#8FA8FF")
    c = camera(20, 8); k = lambda f: smooth((f - 20) / (n - 22)); e = lambda f: inn(k(f), 1.7)
    fly(c, n, lambda f: (mix(-.70, -62, e(f)), mix(-1.75 + .15 * f / n, 18, e(f)), mix(.30, 74, e(f))), lambda f: (mix(1.3, 4, k(f)), mix(9, 100, k(f)), mix(3.9, 14, k(f))), focus=lambda f: mix(1.8, 120, clamp((f - 24) / 40)), roll=lambda f: mix(-.05, .03, smooth(f / n)), shake=.0015)


CUBES = ("#4C7DF0", "#2FB7A3", "#FFFFFF", "#A98BFF", "#F2B632", "#8FD0FF")
def crate(W, D, H, name="DISK"):
    st = mat("#AEB7D0", .28, .8, coat=.4); dk = mat("#1B2146", .4)
    for s in (-1, 1): box(.16, D + .32, H, st, (s * (W / 2 + .08), 0, 0), z0=0, bevel=.04)
    box(W, .16, H, st, (0, D / 2 + .08, 0), z0=0, bevel=.04); box(W + .32, .16, H, st, (0, -D / 2 - .08, 0), z0=0, bevel=.04); box(W, D, .1, dk, (0, 0, .05))
    text(name, .95, mat("#FFFFFF", .5, emit=.25), (0, -D / 2 - .17, H * .68), depth=.012, bevel=0); return -D / 2 - .17


def disk(n):
    """Data pours into the disk, the gauge climbs, then it spills over and everything goes red."""
    reset(); sky([(-1, "#0C1028"), (0, "#26306E"), (.5, "#1A2258"), (1, "#0C1130")], .5); box(40, 30, 1, mat("#262C5A", .25, coat=.5, bump=(2, .04)), (0, 6, -.5)); W, D, H = 3.8, 2.6, 3.1; y = crate(W, D, H); r = .17; N = 1700; full = 104; rnd = random.Random(3)
    wall = [(s * (W / 2 + .08), 0, H / 2, .08, D / 2 + .16, H / 2) for s in (-1, 1)] + [(0, s * (D / 2 + .08), H / 2, W / 2 + .16, .08, H / 2) for s in (-1, 1)]
    pos, rot, _ = spheres("disk", N, r, (-14, -14, 0), (14, 14, 14), n + 1, lambda i: ((-60 + i * (full + 46) / 830) if i < 830 else full - 14 + (i - 830) * (n - full + 6) / (N - 830), rnd.gauss(0, .42 if i < 830 else .75), rnd.gauss(0, .34 if i < 830 else .6), rnd.uniform(7.2, 7.8), 0, 0, -5), wall, sub=8, it=5, mu=.4, pre=62)
    instances(pos, rot, [rnd.randrange(6) for _ in range(N)], [box(.27, .27, .27, mat(q, .3, coat=.4, emit=.25 if k in (0, 4, 5) else 0), bevel=.045) for k, q in enumerate(CUBES)])
    box(2.9, .05, .5, mat("#0E1230", .5), (0, y - .01, .85), bevel=.04); cells = 12
    for k in range(cells):
        g = bpy.data.materials.new(f"g{k}"); g.use_nodes = True; b = g.node_tree.nodes["Principled BSDF"]; c0 = lin("#35D07F" if k < 7 else "#F2B632" if k < 10 else "#FF3B30"); b.inputs["Base Color"].default_value = c0; b.inputs["Emission Color"].default_value = c0
        box(.19, .04, .36, g, (-1.29 + k * .2345, y - .05, .85), bevel=.02, parent=None); on = full * (k / (cells - 1)) ** 1.0; e = b.inputs["Emission Strength"]
        for f in range(-1, n + 2): e.default_value = (.05 if f < on else 2.6) if f < full else (3.4 if (f - full) // 7 % 2 == 0 else .5); e.keyframe_insert("default_value", frame=f)
        red = b.inputs["Emission Color"]; red.default_value = c0; red.keyframe_insert("default_value", frame=full - 1); red.default_value = lin("#FF2A20"); red.keyframe_insert("default_value", frame=full)
    L = [area((-4, -6, 6), (0, 0, 1.6), 1, 1.8, "#FF3B30"), area((4, -5, 3), (0, 0, 1.6), 1, 1.8, "#FF3B30")]
    for q in L:
        for f in range(-1, n + 2, 1): q.data.energy = 0 if f < full else mix(900, 260, ((f - full) % 14) / 14); q.data.keyframe_insert("energy", frame=f)
    K = [area((-6, -7, 8), (0, 0, 2), 1000, 2.4, "#FFD3A0"), area((7, -4, 6), (0, 0, 2), 760, 2.2, "#7D9AFF"), area((0, 6, 9), (0, 0, 3), 900, 3, "#FFB45E")]
    for q in K: e0 = q.data.energy; q.data.keyframe_insert("energy", frame=full - 1); q.data.energy = e0 * .3; q.data.keyframe_insert("energy", frame=full + 4)
    c = camera(27, 4); fly(c, n, lambda f: (mix(-3.6, 2.2, smooth(f / n)), mix(-9.4, -10.8, smooth(f / n)), mix(4.9, 4.0, smooth(f / n))), lambda f: (0, 0, mix(1.9, 2.5, smooth(f / n))), focus=lambda f: 9.0, roll=lambda f: mix(.05, -.03, smooth(f / n)) + .03 * math.exp(-max(0, f - full) / 8) * math.sin(f * 1.4) * (f >= full), shake=.001)


def chain(n):
    """Four slabs: the parts system, orders, parts, cars. Each lands on its spoken word."""
    reset(); sky(DUSK, .75, stars=.6); ground("#24284E"); H = (2.3, 3.1, 4.1, 5.4); D = []; y = 0
    for h in H: D.append((y, h, h * .15)); y += h * .74 + h * .1
    ang = phys.dominoes(D, n + 2, [12, 54, 90, 116, n - 12])
    for i, (w, q) in enumerate((("PARTS\nSYSTEM", "#E5484D"), ("ORDERS", "#F2B632"), ("PARTS", "#2FB7A3"), ("CARS", "#4C7DF0"))):
        o = slab(H[i] * .98, D[i][2], H[i], mat(q, .3, coat=.5), w, H[i] * (.19 if i == 0 else .22 if i == 1 else .27), "#FFFFFF" if i != 1 else "#2A1600"); o.location = (0, D[i][0] + D[i][2] / 2, 0); bake_(o, ang[:, i], n)
    dust = mat("#D8CDBE", .95, name="puff"); rnd = random.Random(2)
    for i in range(26):
        o = ball(.2, dust, seg=12); a = rnd.uniform(-pi, pi); s = rnd.uniform(.6, 1.6); h = n - 9; bake(o, n, lambda f, a=a, s=s: dict(loc=(math.cos(a) * (2.6 + (f - h) * .16 * s), D[3][0] + 3 + math.sin(a) * (3 + (f - h) * .16 * s), .2 + (f - h) * .03 * s), scale=max(.001, s * back(clamp((f - h) / 6))) if f > h else .001))
    sunlight((1.1, 0, -.8), 2.8, "#FFB98A", .05); area((-5, -6, 6), (0, 1, 2), 900, 2.4, "#FFE0B8"); area((8, 0, 9), (0, 6, 3), 1100, 3, "#8FA8FF")
    c = camera(24, 5); k = lambda f: smooth((f - 24) / (n - 34)); fly(c, n, lambda f: (mix(-2.1, -7.4, k(f)), mix(-5.2, -4.4, k(f)), mix(1.7, 6.0, k(f))), lambda f: (mix(.1, .2, k(f)), mix(1.8, 7.2, k(f)), mix(1.75, 2.5, k(f))), focus=lambda f: mix(5.4, 14, k(f)), roll=lambda f: mix(-.05, .03, smooth(f / n)), shake=.0012)


def factory(loc, col, i, n, off):
    """Toy factory whose windows, sign and smoke stop at frame `off`."""
    e = empty(loc); b = mat(col, .6); w = mat("#F4EFE2", .6); box(3.0, 2.2, 1.25, w, (0, 0, 0), z0=0, bevel=.05, parent=e); box(3.02, 2.22, .28, b, (0, 0, 0), z0=0, bevel=.04, parent=e)
    for k in range(3):                                                  # saw tooth roof
        x = -1.5 + k; obj(mesh("saw", [(x, -1.1, 1.25), (x + 1, -1.1, 1.25), (x + 1, 1.1, 1.25), (x, 1.1, 1.25), (x, -1.1, 1.85), (x, 1.1, 1.85)], [(0, 1, 4), (3, 5, 2), (4, 1, 2, 5), (0, 4, 5, 3)], b), parent=e)
    m = bpy.data.materials.new("lit"); m.use_nodes = True; p = m.node_tree.nodes["Principled BSDF"]; p.inputs["Base Color"].default_value = lin("#1A1E3A"); p.inputs["Emission Color"].default_value = lin("#FFC765"); s = p.inputs["Emission Strength"]
    for f, v in ((-1, 5), (off - 4, 5), (off - 3, .5), (off - 2, 4), (off - 1, .3), (off, 2), (off + 1, 0)): s.default_value = v; s.keyframe_insert("default_value", frame=f)
    for k in range(5): box(.4, .04, .42, m, (-1.15 + k * .575, -1.11, .78), parent=e)
    for k in range(3): box(.04, .42, .42, m, (1.51, -.6 + k * .6, .78), parent=e); box(.03, 1.9, .42, m, (-1.515 + k, 0, 1.54), parent=e)
    lathe([(.17, 0), (.13, 1.7), (.16, 1.72), (.16, 1.85), (.1, 1.85), (.1, 1.7)], mat("#C96A4A", .6), 20, (1.0, .6, 1.25), parent=e); sm = mat("#E9E4F4", 1., name="smoke")
    for k in range(5):
        o = ball(.24, sm, seg=14, parent=e); bake(o, n, lambda f, k=k: (lambda a: dict(loc=(1.0 + .45 * a, .6 + .1 * math.sin(k * 2 + a * 5), 3.1 + 1.7 * a), scale=max(.001, (.35 + 1.0 * a) * (1 - a) * 2.0) if f - a * 40 < off else .001))(((f + k * 8 + i * 3) % 40) / 40))


def plants(n):
    reset(); sky([(-1, "#070A1C"), (0, "#1A2258"), (1, "#0A0F2C")], .42, stars=.5); box(120, 120, 1, mat("#232A57", .5, bump=(1.2, .04)), (0, 0, -.5)); rd = mat("#141833", .6); ln = mat("#F4EFE2", .6)
    P = [(x * 4.7 + (.0 if len(r) == 3 else 0), y) for y, r in ((-7.6, (-.5, .5)), (-3.6, (-1, 0, 1)), (.4, (-1, 0, 1)), (4.4, (-1, 0, 1)), (8.4, (-1, 0, 1))) for x in r]
    for y in (-5.4, -1.4, 2.6, 6.6, 10.6): box(40, 1.1, .04, rd, (0, y, .01)); [box(.8, .07, .05, ln, (-14 + k * 1.9, y, .015)) for k in range(16)]
    order = [0, 1, 3, 2, 4, 6, 5, 7, 9, 8, 10, 12, 11, 13]; rnd = random.Random(1)
    for i, (x, y) in enumerate(P): factory((x, y, 0), COL[i % 6], i, n, 46 + order.index(i) * 4.3)
    for k, off in ((0, 104),): pass
    L = area((-14, -16, 20), (0, 0, 0), 5200, 5, "#FFD3A0"); M = area((14, 4, 22), (0, 0, 0), 5200, 7, "#6F8CFF")
    for q, a, b in ((L, 5200, 260), (M, 5200, 2400)):
        for f in range(-1, n + 2): q.data.energy = mix(a, b, smooth((f - 44) / 62)); q.data.keyframe_insert("energy", frame=f)
    c = camera(37, 6); fly(c, n, lambda f: (mix(-7.5, 5.5, smooth(f / n)), mix(-22, -24.5, smooth(f / n)), mix(15, 21, smooth(f / n))), lambda f: (0, mix(-1.2, -.2, smooth(f / n)), .5), focus=lambda f: 27, roll=lambda f: mix(.05, -.03, smooth(f / n)))


def car(col):
    """One toy car as a single mesh, 1.9 wide, 4.3 long, facing -Y."""
    import bmesh
    prof = [(-2.1, .35), (-2.15, .75), (-1.35, .95), (-.75, 1.48), (.75, 1.5), (1.45, 1.02), (2.1, .95), (2.1, .35)]; W = .92; bm = bmesh.new(); M = [mat(col, .22, coat=1), mat("#10142A", .1, coat=.8), mat("#0D0E14", .6), mat("#FFF3D0", .3, emit=2.5), mat("#C9CEDD", .3, .8)]
    def shell(pr, w0, w1, mi):
        a = [bm.verts.new((-(w1 if z > 1.1 else w0), y, z)) for y, z in pr]; b = [bm.verts.new(((w1 if z > 1.1 else w0), y, z)) for y, z in pr]; n = len(pr)
        for f in [bm.faces.new(a[::-1]), bm.faces.new(b)] + [bm.faces.new((a[i], a[(i + 1) % n], b[(i + 1) % n], b[i])) for i in range(n)]: f.material_index = mi
    shell(prof, W, .74, 0); shell([(-1.24, 1.0), (-.72, 1.42), (-.1, 1.44), (-.1, 1.0)], W + .012, .765, 1); shell([(.0, 1.0), (.0, 1.44), (.72, 1.44), (1.32, 1.02)], W + .012, .765, 1); shell([(-1.42, .98), (-.80, 1.50), (-.70, 1.505), (-1.25, .95)], .7, .64, 1)
    for x in (-W + .08, W - .08):
        for y in (-1.3, 1.35):
            c0 = [bm.verts.new((x - .13, y + .36 * math.cos(k * pi / 8), .36 + .36 * math.sin(k * pi / 8))) for k in range(16)]; c1 = [bm.verts.new((x + .13, v.co.y, v.co.z)) for v in c0]
            for f in [bm.faces.new(c0[::-1]), bm.faces.new(c1)] + [bm.faces.new((c0[k], c0[(k + 1) % 16], c1[(k + 1) % 16], c1[k])) for k in range(16)]: f.material_index = 2
        q = [bm.verts.new((x * .78 + dx, -2.14, z)) for dx, z in ((-.17, .62), (.17, .62), (.17, .76), (-.17, .76))]; bm.faces.new(q).material_index = 3
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces); me = bpy.data.meshes.new("car"); bm.to_mesh(me); bm.free(); [me.materials.append(m) for m in M]; return obj(me)


def cars(n):
    """Exactly 13,500 cars: 90 across, 150 deep."""
    reset(); sky(DUSK, .9, stars=.4); box(9000, 9000, 1, mat("#262B4E", .5), (0, 420, -.5)); rnd = random.Random(7); A, B = 90, 150; assert A * B == 13500
    P = np.array([[((i - (A - 1) / 2) * 2.75 + (.9 if i % 2 else -.0)), j * 5.6, 0] for j in range(B) for i in range(A)], np.float32); instances(P[None], np.zeros((1, len(P), 3), np.float32), [rnd.choices(range(6), (5, 3, 2, 2, 2, 1))[0] for _ in P], [car(q) for q in ("#F4F6FF", "#B9C1D6", "#E5484D", "#3E6BE8", "#1D2340", "#F2B632")])
    ln = mat("#C7CCE8", .7)
    sunlight((1.05, 0, -.7), 3.6, "#FFC08A", .04); area((-10, -14, 12), (0, 0, 1), 2600, 4, "#FFE0B8"); area((60, 60, 90), (0, 120, 0), 260000, 40, "#8FA8FF")
    c = camera(24); t = lambda f: smooth(f / (n * .93)) ; g = lambda a, b, f: a * (b / a) ** t(f)
    fly(c, n, lambda f: (mix(-3.4, 10, t(f)), -g(8, 190, f), g(1.7, 205, f)), lambda f: (mix(.4, 0, t(f)), mix(3, 330, t(f) ** 1.6), mix(1.0, 0, t(f))), roll=lambda f: mix(-.06, .03, t(f)))


def fix(n):
    reset(); desk("#1F2A66"); a = drive(1.5); a.location = (-1.95, .1, 0); b = drive(6.2); h = 9
    bake(b, n, lambda f: dict(loc=(.9, 2.6, (max(0, h - f) * .52) ** 1.7 + .5 * bounce((f - h) / FPS, .13)), rot=(0, .03 * math.exp(-max(0, f - h) / 6) * math.sin(f * 1.1), .10))); j = lambda f: .5 * bounce((f - h) / FPS, .16)
    bake(a, n, lambda f: dict(loc=(-1.95, -.6, j(f)), rot=(0, .12 * math.exp(-max(0, f - h) / 7) * math.sin(f * .9) * (f > h), .25)))
    text("OLD", .42, mat("#FFFFFF", .4), (-1.95, -2.4, .22), depth=.1); text("NEW", .8, mat("#FFC83D", .3, .4), (1.0, .55, .42), depth=.1)
    three(2.2, 0, 3); c = camera(28, 4.5); fly(c, n, lambda f: (mix(-2.6, .4, out(f / n)), -13.6 + .8 * f / n, mix(1.6, 3.0, out(f / n)) + .22 * bounce((f - h) / FPS, .08)), lambda f: (-.1, 0, 3.1), focus=lambda f: 14.3, roll=lambda f: mix(.05, -.01, out(f / n)) + .02 * math.exp(-max(0, f - h) / 5) * math.sin(f * 1.7) * (f > h))


def sheet_tex():
    from PIL import Image, ImageDraw, ImageFont
    p = os.path.join(TMP, "sheet.png"); im = Image.new("RGB", (900, 620), "#FFFFFF"); d = ImageDraw.Draw(im); F = lambda s: ImageFont.truetype(FONT, s); d.rectangle([0, 0, 900, 92], fill="#1F8A4C"); d.text((30, 46), "stock_final_FINAL_v7", font=F(50), fill="#FFFFFF", anchor="lm"); rnd = random.Random(2)
    for i in range(1, 7): d.line([(i * 150, 92), (i * 150, 620)], fill="#C9CEDD", width=3)
    for j in range(8):
        d.line([(0, 92 + j * 66), (900, 92 + j * 66)], fill="#C9CEDD", width=3)
        for i in range(6): d.rounded_rectangle([i * 150 + 20, 114 + j * 66, i * 150 + 20 + rnd.randrange(50, 110), 136 + j * 66], 6, fill="#E5484D" if rnd.random() < .12 else "#8D94AE")
    im.save(p); return p


def laptop_(k=1.):
    """Open laptop with the famous spreadsheet, origin at the front edge of its base."""
    e = empty(); al = mat("#C9CEDD", .28, .8, coat=.3); box(1.7 * k, 1.15 * k, .08 * k, al, (0, -.57 * k, .04 * k), bevel=.03 * k, parent=e); box(1.45 * k, .5 * k, .01, mat("#20243C", .5), (0, -.42 * k, .086 * k), parent=e)
    s = empty((0, 0, .08 * k), (-.28, 0, 0), parent=e); box(1.7 * k, .06 * k, 1.16 * k, al, (0, .03 * k, 0), z0=0, bevel=.03 * k, parent=s); picture(sheet_tex(), 1.58 * k, 1.05 * k, (0, -.006, .59 * k), 1.0, s); return e


def laptop(n):
    """Your own row of dominoes, and three small things that could be the first."""
    reset(); desk("#24307A"); names = ("BILLS", "STOCK", "ORDERS", "SALARY", "TRUST"); D = stairs(2.0, 5, 1.24, .62, .16); wob = lambda f, i: .022 * math.sin(f * .16 - i * .9) * math.exp(-i * .25)
    for i, (y, h, t) in enumerate(D): o = slab(h * .86, t, h, mat(COL[(i + 1) % 6], .3, coat=.5), names[i], h * .17, "#2A1600" if COL[(i + 1) % 6] == "#F2B632" else "#FFFFFF"); o.location = (0, y + t / 2 + 1.5, 0); bake(o, n, lambda f, i=i: dict(rot=(-max(0, wob(f, i)), 0, 0)))
    from_ = [0, 144, 168]; pop = lambda f, a, b: max(.001, back((f - a) / 7) * (1 - smooth((f - b + 5) / 5)))
    lp = laptop_(1.0); qm = text("?", 1.7, mat("#FFC83D", .25, .5, coat=.5), (0, -.2, .95), depth=.16, bevel=.03)
    bake(qm, n, lambda f: dict(loc=(0, -.2, .95 + .06 * math.sin(f * .12)), rot=(pi / 2, 0, .5 * math.sin(f * .06)), scale=pop(f, 30, 114)))
    fi = empty((0, 0, 0)); sh = box(1.15, .07, 1.5, mat("#FFFFFF", .5), (0, 0, 0), z0=0, bevel=.03, parent=fi); picture(sheet_tex(), 1.05, 1.05, (0, -.05, .82), .7, fi); text("EXCEL FILE", .15, mat("#1F8A4C", .5), (0, -.05, .16), depth=.02, bevel=0, parent=fi)
    bake(fi, n, lambda f: dict(loc=(0, .1, 0), rot=(-.05 + .04 * math.sin(f * .3), 0, .12), scale=pop(f, 114, 142)))
    bake(lp, n, lambda f: dict(loc=(0, .55, 0), rot=(0, 0, .12), scale=pop(f, 142, 166)))
    m = person(shirt="#FF8FA8", trouser="#2A3A66", tash=False, h=1.55, arm=(.05, 2.7)); bake(m, n, lambda f: dict(loc=(0, .45, 0), rot=(0, .05 * math.sin(f * .35), .15), scale=pop(f, 166, 999) * 1.55 / 1.7)); case = box(.5, .24, .42, mat("#F2B632", .4, coat=.4), (.62, .2, 0), z0=0, bevel=.05); bake(case, n, lambda f: dict(scale=pop(f, 170, 999)))
    three(1.2, 0, 2.2); area((-3, -5, 4), (0, 0, .8), 260, 1.4, "#FFE0B8"); c = camera(33, 4); k = lambda f: smooth((f - 60) / 54)
    fly(c, n, lambda f: (mix(mix(-5.6, -4.2, f / 80), -1.5, k(f)) + .5 * smooth((f - 114) / 90), mix(-7.6, -5.4, k(f)), mix(4.2, 1.6, k(f))), lambda f: (0, mix(2.2, 1.0, k(f)), mix(1.9, 1.55, k(f))), focus=lambda f: mix(9, 5.7, k(f)), roll=lambda f: mix(.05, -.02, smooth(f / n)), shake=.001)


def screen(n):
    """The row falls and stops against the screen."""
    reset(); desk("#24307A"); e, h = tablet("factory-home-1600", 5.0, (300, 118, 1262, 770), 1.05); D = [(-3.9 + i * 1.02, 2.0, .3) for i in range(4)]
    raw = phys.dominoes([(x, 1.9, .3) for x, _, _ in D], n + 2, [2, 9, 16, 23, 34]); lim = .62                       # the last one leans on the stand
    raw = np.minimum(raw, [lim + .02 * (3 - i) for i in range(4)])
    e.location = (.55, .4, .1); e.rotation_euler = (-.05, 0, .0)
    for i in range(4): o = box(.3, 1.2, 1.9, mat(COL[i], .3, coat=.5), z0=0, bevel=.05); [setattr(v.co, "x", v.co.x - .15) for v in o.data.vertices]; o.location = (-6.1 + i * 1.02, -.5, 0); bake(o, n, lambda f, i=i: dict(rot=(0, float(raw[int(clamp(f, 0, n)), i]), 0)))
    three(1.0, 0, 2.2); k = lambda f: smooth((f - 34) / 44); c = camera(30, 4)
    fly(c, n, lambda f: (mix(mix(-4.6, -3.4, smooth(f / 40)), .55, k(f)), mix(-11.5, -8.1, k(f)), mix(2.8, 2.2, k(f))), lambda f: (mix(-1.6, .55, k(f)), 0, mix(1.7, 2.0, k(f))), focus=lambda f: mix(11, 8.0, k(f)), roll=lambda f: mix(-.05, 0, smooth(f / 50)), shake=.001)


def loop(n):
    """Back to the first domino: it trembles."""
    reset(); sky(DUSK, .85, stars=.7); ground(); ang = np.zeros((n + 2, 15)); ang[:, 0] = [max(0, .10 * math.sin(f * .55) * smooth(f / 12) * (1 - smooth((f - n + 14) / 12))) for f in range(n + 2)]; row(ang, n)
    sunlight((1.12, 0, -.75), 2.6, "#FFB27A", .05); area((-1.8, -2.4, 2.4), (0, 0, .3), 42, .7, "#FFE0B0"); area((-60, -10, 60), (0, 60, 24), 90000, 24, "#FFD19A"); area((60, 20, 80), (0, 80, 30), 90000, 30, "#8FA8FF")
    c = camera(20, 8); k = lambda f: smooth(f / n); fly(c, n, lambda f: (mix(.9, -.70, k(f)), mix(-1.0, -1.75, k(f)), mix(.75, .30, k(f))), lambda f: (mix(0, 1.3, k(f)), mix(1, 9, k(f)), mix(.45, 3.9, k(f))), focus=lambda f: mix(1.25, 1.75, k(f)), roll=lambda f: mix(.1, -.05, k(f)))


SHOTS = dict(giant=giant, disk=disk, chain=chain, plants=plants, cars=cars, fix=fix, laptop=laptop, screen=screen, loop=loop)
