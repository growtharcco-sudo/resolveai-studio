"""Reel 030: a hundred customers as marbles. 37, 16, 24, and the 23 nobody answers."""
import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "r3d"))
from sets import *
MC = ("#4C7DF0", "#2FB7A3", "#F2B632", "#FF6F7D", "#A98BFF", "#FF9A4B")
BW, BH, R = 4.8, 11.0, .165; X = (-1.8, -.6, .6, 1.8); COUNT = (37, 16, 24, 23)
NEVER = random.Random(12).sample(range(100), 23)


def marbles(r): return [ball(r, mat(q, .12, coat=1), seg=40) for q in MC]


def backdrop(c="#26307A"): sky([(-1, "#0C1028"), (0, "#26306E"), (.5, "#1A2258"), (1, "#0C1130")], .5); box(60, .4, 60, mat(c, .85), (0, 2.6, 0))


# 1, last ---------------------------------------------------------------------------------------------------------------
def tray():
    backdrop(); w = wood("#6B3B1E", "#A9683A", "#C98B55", .35, name="tray"); box(7.0, .35, 7.0, w, (0, .45, 4.2), bevel=.12)
    for s in (-1, 1): box(.28, .8, 7.2, w, (s * 3.5, .2, 4.2), bevel=.08); box(7.2, .8, .28, w, (0, .2, 4.2 + s * 3.5), bevel=.08)
    cup = mat("#4A2413", .6); P = []
    for i in range(100): x, z = -2.93 + (i % 10) * .651, 4.2 + 2.93 - (i // 10) * .651; P.append((x, 0, z)); lathe([(.24, 0), (.27, .06), (.30, .05), (.30, -.02)], cup, 28, (x, .27, z), (pi / 2, 0, 0))
    area((-6, -8, 10), (0, 0, 4.4), 1300, 2.6, "#FFD9A6"); area((7, -5, 6), (0, 0, 4), 900, 2.4, "#8FA8FF"); area((0, -9, 2), (0, 0, 4), 240, 4); return P


def lone(i): return mat(MC[(i * 7 + i // 10) % 6], .12, coat=1)
CAM0 = ((-1.9, -14.6, 3.4), (.0, 0, 3.75), -.05)


def rack(n):
    """All hundred. Twenty three lose their colour one by one, then fall away."""
    reset(); P = tray(); G = mat("#3A3E55", .5); sw = sorted(NEVER, key=lambda i: (i * 37) % 101)
    for i, p in enumerate(P):
        if i in sw:
            k = sw.index(i); t0 = 8 + k * 2.6; t1 = 98 + (k * 7) % 23; m = bpy.data.materials.new(f"dead{i}"); m.use_nodes = True; b = m.node_tree.nodes["Principled BSDF"]; b.inputs["Roughness"].default_value = .15; b.inputs["Coat Weight"].default_value = 1; c = b.inputs["Base Color"]
            for f, q in ((-1, MC[(i * 7 + i // 10) % 6]), (t0, MC[(i * 7 + i // 10) % 6]), (t0 + 5, "#1A1C2C")): c.default_value = lin(q); c.keyframe_insert("default_value", frame=int(f))
            o = ball(.285, m, seg=40); bake(o, n, lambda f, p=p, t0=t0, t1=t1: (lambda a, u: dict(loc=(p[0], p[1] - .5 * clamp(u * 5) - .25 * math.exp(-((f - t0 - 3) / 3) ** 2), p[2] - 9 * max(0, u - .08) ** 2), scale=1 - .10 * a))(clamp((f - t0) / 5), max(0, (f - t1) / FPS)))
        else: o = ball(.285, lone(i), p, seg=40)
    c = camera(31, 5); fly(c, n, lambda f: (mix(CAM0[0][0], 1.6, smooth(f / n)), mix(CAM0[0][1], -13.0, smooth(f / n)), mix(CAM0[0][2], 4.3, smooth(f / n))), lambda f: (0, 0, mix(3.75, 3.7, smooth(f / n))), focus=lambda f: mix(14.4, 13, smooth(f / n)), roll=lambda f: mix(CAM0[2], .03, smooth(f / n)))


def loop(n):
    """A hundred new ones fly into the tray: ends exactly on frame 0."""
    reset(); P = tray(); rnd = random.Random(4)
    for i, p in enumerate(P):
        h = 2 + ((i * 37) % 100) * .32; a = rnd.uniform(-2.6, 2.6); z0 = rnd.uniform(9.5, 13); o = ball(.285, lone(i), seg=40)
        bake(o, n, lambda f, h=h, a=a, z0=z0, p=p: (lambda t: dict(loc=(mix(a, p[0], out(t, 2)), mix(-3.2, 0, smooth(t)) - .16 * bounce((f - h - 18) / FPS, .1), mix(z0, p[2], t * t * .4 + t * .6))))(clamp((f - h) / 18)))
    c = camera(31, 5); k = lambda f: smooth(f / n); fly(c, n, lambda f: (mix(2.2, CAM0[0][0], k(f)), mix(-11, CAM0[0][1], k(f)), mix(6.4, CAM0[0][2], k(f))), lambda f: (0, 0, mix(5.6, CAM0[1][2], k(f))), focus=lambda f: mix(11, 14.4, k(f)), roll=lambda f: mix(.08, CAM0[2], k(f)))


# 2, 3, 4: one marble run ----------------------------------------------------------------------------------------------------
PEGS = [(x, 5.75 + j * .80, .05) for j in range(6) for x in [-3.2 + i * .92 + (.46 if j % 2 else 0) for i in range(8)] if abs(x) < 1.98]
CLS = np.repeat(np.arange(4), COUNT)
LEN = 385
WIN = ((-26, 112), (121, 156), (163, 208), (228, 276)); SEED = 2
def chute(f): return float(np.interp(f, [-40, 113, 121, 157, 163, 209, 228, 400], [-1.55, -1.55, -.55, -.55, .6, .6, 1.55, 1.55]))
def run(seed=None):
    """The whole run, 385 frames. SEED was picked so the slots hold exactly 37, 16, 24 and 23."""
    sd = SEED if seed is None else seed; wall = [(X[i] - .6, 0, 1.95, .035, .3, 1.95) for i in (1, 2, 3)] + [(x, 0, -.1, .6, .3, .1) for x in X[:3]]; rnd = random.Random(sd); S = []; k = {c: 0 for c in range(4)}
    for c in CLS: a, b = WIN[c]; f = a + (b - a) * k[c] / COUNT[c]; S.append((f, chute(f) + rnd.uniform(-.1, .1), rnd.uniform(-.02, .02), 11.3, rnd.uniform(-.9, .9), 0, -3)); k[c] += 1
    order = np.argsort(np.array(S, np.float32)[:, 0], kind="stable"); tx = np.array([X[CLS[i]] for i in order])
    def guide(f, x, v, n):
        a = np.zeros((n, 3)); z = x[:, 2]; up = z > 3.8; a[:, 0] = np.where(up, np.interp(z, [3.8, 5.2, 5.8, 10.5], [170, 110, 10, 6]) * (tx[:n] - x[:, 0]) - np.interp(z, [5.2, 5.9], [17, .8]) * v[:, 0], 0); a[:, 0] += np.where((z < 3.6) & (tx[:n] > 1.5), 60 * (1.8 - x[:, 0]) - 14 * v[:, 0], 0); a[:, 2] = np.where(up, -.15 * v[:, 2], np.where(z < -.5, -1.1 * v[:, 2] - 6, 0)); return a
    p, r, o = spheres(f"run{sd}", 100, R, (-BW / 2, -.19, -60), (BW / 2, .19, 14), LEN + 2, lambda i: S[i], wall, PEGS, guide, g=19, sub=10, it=6, mu=.10, rest=.42, zfree=4.3, pre=28); return p, r, CLS[o]


def board(off):
    p, r, cl = run(); w = wood("#6B3B1E", "#A9683A", "#C98B55", .35, name="board"); lw = wood("#8A552E", "#D09A66", "#E6BB8B", .35, name="light")
    box(BW + .1, .2, BH, lw, (0, .32, 0), z0=.0); [box(.24, .8, BH + .3, w, (s * (BW / 2 + .12), 0, 0), z0=-.15, bevel=.06) for s in (-1, 1)]; box(.0 + 3.6, .8, .2, w, (-.6, 0, -.1), bevel=.05)
    for x in (X[1] - .6, X[2] - .6, X[3] - .6): box(.07, .7, 3.9, w, (x, 0, 0), z0=0, bevel=.02)
    br = mat("#E9C46A", .2, .9, coat=.3); [obj(lathe([(1e-3, .0), (.075, .02), (.055, .05), (.055, .6), (1e-3, .6)], br, 20).data, (x, -.32, z), (-pi / 2, 0, 0)) for x, z, _ in PEGS]
    fu = lathe([(.75, .55), (.80, .55), (.36, 0), (.32, 0)], br, 40, (0, 0, 11.0)); bake(fu, 170, lambda f: dict(loc=(sum(chute(f + off + d) for d in range(-3, 4)) / 7, 0, 11.0 + .03 * math.sin(f * 1.3)))); instances(p, r, [random.Random(i).randrange(6) for i in range(100)], marbles(R), f0=-off)
    for i, (t, c) in enumerate((("1 HOUR", "#35C978"), ("1 DAY", "#F2B632"), ("LATER", "#FF8A3D"), ("NEVER", "#E5484D"))):
        box(1.1, .1, .42, mat(c, .4, coat=.4), (X[i], -.46, 4.02 if i > 9 else -.46), bevel=.05); text(t, .235, mat("#FFFFFF" if i != 1 else "#2A1600", .5), (X[i], -.52, -.46), depth=.03, bevel=.006)
    # the shaft under NEVER
    dk = mat("#0A0C1C", .9); [box(.1, .9, 40, dk, (X[3] + s * .66, .0, -20.7)) for s in (-1, 1)]; box(1.4, .1, 40, dk, (X[3], .5, -20.7))
    return p, cl


def lights(k=1.): area((-5, -7, 9), (0, 0, 5), 1100 * k, 2.4, "#FFD9A6"); area((6, -5, 5), (0, 0, 4), 800 * k, 2.2, "#8FA8FF"); area((0, -8, 1), (0, 0, 2), 260 * k, 4)


def drop(n):
    reset(); backdrop(); board(0); lights(); c = camera(26, 5)
    fly(c, n, lambda f: (mix(-2.4, 1.6, smooth(f / n)), mix(-8.6, -12.4, smooth(f / n)), mix(9.6, 5.0, smooth(f / n))), lambda f: (0, 0, mix(9.6, 4.4, smooth(f / n * 1.05))), focus=lambda f: mix(8.8, 12.4, smooth(f / n)), roll=lambda f: mix(.07, -.02, smooth(f / n)))


def bins(n):
    reset(); backdrop(); board(130); lights(); c = camera(28, 4.5); K = [(0, X[0], 2.6), (56, X[0], 2.2), (70, X[1], 1.8), (102, X[1], 1.8), (114, X[2], 2.0), (n, X[2] + .3, 2.1)]; I = lambda f, j: float(np.interp(f, [q[0] for q in K], [q[j] for q in K])); S = lambda f, j: sum(I(f + d, j) for d in range(-8, 9)) / 17
    fly(c, n, lambda f: (S(f, 1) * .75 + .5, mix(-8.6, -7.4, f / n), S(f, 2) + .3), lambda f: (S(f, 1) * .62, 0, S(f, 2) - .95), focus=lambda f: mix(8.5, 7.3, f / n), roll=lambda f: .02 * math.sin(f * .03))


def hole(n):
    """Down the shaft after the last ones, into the dark."""
    reset(); backdrop("#161C48"); board(291); lights(.55); area((X[3], -1.4, 5.5), (X[3], 0, 0), 120, .5, "#FFE0B0"); a = area((X[3], -.2, -1.2), (X[3], 0, -8), 90, .5, "#FF5A4D")
    c = camera(27, 5); k = lambda f: smooth((f - 16) / 44)
    fly(c, n, lambda f: (mix(.6, X[3], k(f)), mix(-7.0, -5.6, k(f)), mix(2.4, -7.4, k(f))), lambda f: (mix(1.3, X[3], k(f)), 0, mix(1.7, -9.0, k(f))), focus=lambda f: mix(7, 5.8, k(f)), roll=lambda f: mix(.0, .10, k(f)))


# 5 ------------------------------------------------------------------------------------------------------------------------
def wall(n):
    """2,241 little offices, 27 by 83. The dark ones (23%) never answered."""
    reset(); sky([(-1, "#0A0E24"), (0, "#FF9A52"), (.10, "#D8607E"), (.30, "#6A3F9C"), (.6, "#27308A"), (1, "#0D1450")], .55, stars=.7); box(9000, 9000, 1, mat("#1E2450", .55), (0, 400, -.5)); rnd = random.Random(3); A, B = 27, 83; assert A * B == 2241
    dead = set(rnd.sample(range(A * B), round(A * B * .23))); P = np.array([[((i % A) - 13) * 3.1, (i // A) * 3.6, 0] for i in range(A * B)], np.float32)
    def office(col, h, lit):
        import bmesh
        bm = bmesh.new()
        def q(cx, cy, cz, sx, sy, sz, mi):
            v = [bm.verts.new((x + cx, y + cy, z + cz)) for x, y, z in cube_v(sx, sy, sz, 0)]
            for f in CUBE_F: bm.faces.new([v[k] for k in f]).material_index = mi
        q(0, 0, 0, 2.1, 2.1, h, 0); q(0, 0, h, 1.9, 1.9, .12, 2); q(0, -1.06, 0, .42, .05, .75, 2)
        for z in np.arange(1.05, h - .5, .82):
            for x in (-.62, 0, .62): q(x, -1.055, z, .4, .04, .46, 1); q(1.055, x, z, .04, .4, .46, 1)
        me = bpy.data.meshes.new("office"); bm.to_mesh(me); bm.free(); [me.materials.append(m) for m in (mat(col, .7), mat("#FFD07A", .5, emit=5.5) if lit else mat("#0B0D1C", .2), mat("#11142C" if not lit else "#E9EDF8", .6))]; return obj(me)
    pr = [office(c, h, True) for c, h in (("#4C5CC8", 2.2), ("#8A5AB8", 3.0), ("#C75B72", 3.9), ("#2F8F93", 2.6))] + [office("#23263C", h, False) for h in (2.4, 3.3)]
    instances(P[None], np.zeros((1, len(P), 3), np.float32), [(4 + rnd.randrange(2)) if i in dead else rnd.randrange(4) for i in range(len(P))], pr); [setattr(m.cycles, "emission_sampling", "NONE") for m in bpy.data.materials]
    sunlight((1.1, 0, -.75), 1.5, "#FFB98A", .05); area((-40, -40, 60), (0, 30, 0), 42000, 20, "#8FA8FF")
    c = camera(25); t = lambda f: smooth(f / (n * .95)); g = lambda a, b, f: a * (b / a) ** t(f); fly(c, n, lambda f: (mix(-3.5, 9, t(f)), -g(7.5, 92, f), g(2.4, 104, f)), lambda f: (0, mix(3, 172, t(f) ** 1.5), mix(2.2, 0, t(f))), roll=lambda f: mix(.06, -.03, t(f)))


def night(n):
    """After hours. The phone lights up on an empty desk, the clock runs, nobody comes."""
    reset(); sky([(-1, "#0A0E24"), (0, "#1A2258"), (1, "#0C1130")], .3); room(6.2, 4.4, 7.6, "#33408A", "#2A3576", shelves=False); wd = wood("#5A2E17", "#9C5A30", "#C07C46", .32, name="desk"); box(4.4, 1.7, .14, wd, (0, -.4, 1.45), bevel=.03); [box(.14, 1.5, 1.4, wd, (s * 2.0, -.4, 0), z0=0) for s in (-1, 1)]
    dk = mat("#1B1F3A", .5); ch = empty((-1.1, .75, 0), (0, 0, .5)); box(1.0, .16, 1.3, dk, (0, .4, 2.25), bevel=.07, parent=ch); box(1.0, .95, .16, dk, (0, 0, 1.2), bevel=.06, parent=ch); capsule(.05, 1.0, mat("#8A90A8", .3, .8), (0, 0, .1), parent=ch)
    ck = empty((0, 2.0, 5.55)); ck.scale = (1.25,) * 3; lathe([(1e-3, .06), (.92, .06), (1.0, .12), (1.06, .06), (1.06, 0), (1e-3, 0)], mat("#F2B632", .3, .5, coat=.5), 64, (0, 0, 0), (pi / 2, 0, 0), parent=ck); lathe([(1e-3, .0), (.93, .0)], mat("#FBF7EC", .5, emit=.35), 64, (0, -.075, 0), (pi / 2, 0, 0), parent=ck)
    for k in range(12): a = k * pi / 6; box(.05, .03, .16 if k % 3 == 0 else .09, mat("#1A1C28", .5), (.78 * math.sin(a), -.09, .78 * math.cos(a)), (0, a, 0), parent=ck)
    turn = lambda f: 9 + 10.5 * smooth((f - 34) / (n - 38))
    for L, w, sp in ((.46, .075, 1 / 12), (.70, .05, 1.)):
        h = empty((0, -.11, 0), parent=ck); box(w, .025, L, mat("#1A1C28", .4), (0, 0, 0), z0=-.08, parent=h); bake(h, n, lambda f, sp=sp: dict(rot=(0, turn(f) * 2 * pi * sp, 0)))
    ph = empty((.55, -.75, 1.53), (0, 0, -.18)); s = empty(parent=ph, rot=(-.32, 0, 0)); box(1.0, .12, 1.9, mat("#11131E", .25, .6, coat=.8), z0=0, bevel=.05, parent=s); scr = box(.88, .02, 1.74, mat("#9CC2FF", .3, emit=1.6), (0, -.07, .08), z0=0, bevel=.02, parent=s)
    for i, (t, c, h, p) in enumerate((("Price\nplease?", "#FFFFFF", 8, (-.80, -1.25, 2.95)), ("Hello?", "#58D68A", 40, (.85, -1.35, 3.55)), ("Anyone\nthere?", "#FF8FA8", 72, (-.75, -1.4, 4.05)))):
        o = bubble(t, 1.35, .85, .36, c, tail=(1, -1)[i % 2]); bake(o, n, lambda f, h=h, p=p, i=i: dict(loc=(mix(.5, p[0], out((f - h) / 9)), p[1], mix(2.6, p[2], out((f - h) / 9)) + .03 * math.sin(f * .1 + i)), rot=(-.04, 0, (-1) ** i * .10), scale=max(.001, back((f - h) / 9))))
    area((.5, -1.6, 2.7), (0, .6, 2.2), 34, .9, "#9CC2FF"); area((3.8, -5.5, 6.5), (0, 0, 2.5), 330, 2, "#6F8CFF"); area((-3.6, -5, 5.6), (0, 0, 3), 200, 1.6, "#FFC98F"); area((0, -.2, 7.2), (0, 1.9, 5.4), 170, .8, "#FFE0B0")
    c = camera(27, 4); fly(c, n, lambda f: (mix(-1.8, .9, smooth(f / n)), mix(-10.4, -8.9, smooth(f / n)), mix(3.0, 3.9, smooth(f / n))), lambda f: (0, 0, mix(3.3, 3.8, smooth(f / n))), focus=lambda f: mix(9.0, 7.7, smooth(f / n)), roll=lambda f: mix(-.04, .02, f / n))


def screen(n):
    """An enquiry lands, the answer pops straight back, the lead sits in the pipeline."""
    reset(); desk("#24307A"); e, h = tablet("hub-pipeline-1600", 4.8, (270, 170, 880, 560), 1.05); bake(e, n, lambda f: dict(rot=(-.05, 0, mix(.45, 0, smooth((f - 18) / 50)) + .012 * math.sin(f * .05))))
    q = bubble("Price\nplease?", 1.5, .95, .4, "#FFFFFF", tail=-1); a = bubble("Hi! Got it.\nQuote coming.", 2.0, .95, .4, "#58D68A", tail=1); m = ball(.3, mat("#4C7DF0", .12, coat=1), seg=40)
    fade = lambda f: 1 - smooth((f - 56) / 12)
    bake(q, n, lambda f: dict(loc=(-1.15, -1.5, 3.6), rot=(0, 0, .12), scale=max(.001, back((f - 3) / 8) * fade(f)))); bake(a, n, lambda f: dict(loc=(1.0, -1.7, 2.6), rot=(0, 0, -.10), scale=max(.001, back((f - 24) / 8) * fade(f))))
    bake(m, n, lambda f: dict(loc=(-3.4 + .4 * smooth(f / n), -1.8, .3 + 3.5 * max(0, 1 - f / 9) ** 1.5 + .6 * bounce((f - 9) / FPS, .2)), rot=(f * .02, 0, f * .03)))
    three(1.0, 0, 2.2); k = lambda f: smooth((f - 44) / 40); c = camera(30, 4)
    fly(c, n, lambda f: (mix(mix(-3.0, -1.6, smooth(f / 50)), 0, k(f)), mix(-11.4, -8.0, k(f)), mix(3.2, 2.3, k(f))), lambda f: (0, 0, mix(2.3, 1.95, k(f))), focus=lambda f: mix(9.8, 7.8, k(f)), roll=lambda f: mix(-.04, 0, smooth(f / 50)), shake=.001)


SHOTS = dict(rack=rack, drop=drop, bins=bins, hole=hole, wall=wall, night=night, screen=screen, loop=loop)
