"""Reel 029: a two lakh order lost in a room full of chat messages."""
import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "r3d"))
from sets import *
RW, RD, RB = 4.4, 3.6, .145
LO, HI = (-RW / 2, -RD / 2, 0), (RW / 2, RD / 2, 12)
DESK = (-.35, .35, .95)                                                 # centre x, y and top


def inward(f, x, v, k):
    """Keeps towers from standing in the corners."""
    a = np.zeros((k, 3)); a[:, 0] = -5 * (x[:, 0] / 2.2) ** 3; a[:, 1] = -5 * (x[:, 1] / 1.8) ** 3; return a


def level(pos):
    """Top of the settled messages on every frame, smoothed."""
    L = []
    for f in range(len(pos) - 1):
        z = pos[f, :, 2]; q = z[(np.linalg.norm(pos[f + 1] - pos[f], axis=1) < .035) & (z > 0) & (np.abs(pos[f, :, 0]) < 1.1)]; L.append(float(np.percentile(q, 92)) if len(q) > 60 else 0.)
    L = np.maximum.accumulate(L + L[-1:]); k = np.ones(21) / 21; return np.convolve(np.pad(L, 10, "edge"), k, "valid")


def shopfit(man_z=0., laptop=True):
    x, y, z = DESK; w = wood("#5A2E17", "#9C5A30", "#C07C46", .35, name="desk")
    box(2.0, .9, .08, w, (x, y, z - .04), bevel=.02); box(1.9, .06, .8, w, (x, y - .3, .1), z0=0); [box(.08, .8, .9, w, (x + s * .92, y, 0), z0=0) for s in (-1, 1)]
    if laptop: box(.62, .42, .03, mat("#C9CEDD", .3, .8), (x - .1, y - .02, z + .015), bevel=.01); s = box(.62, .03, .42, mat("#C9CEDD", .3, .8), (x - .1, y - .25, z + .22), (.2, 0, 0), bevel=.01)


def pit(n):
    reset(); sky([(-1, "#141832"), (0, "#2A3160"), (1, "#141A3C")], .55); room(); N = 3350; rnd = random.Random(2)
    stay = [(.1, -.45, 4.0, .28, .24, .5)]
    pos, rot, _ = spheres("pit", N, RB, LO, HI, n + 1, lambda i: (-178 + i * 128 / 3150 if i < 3150 else rnd.uniform(2, n), rnd.uniform(-2, 2), rnd.uniform(-1.6, 1.6), rnd.uniform(6.2, 7.2), 0, 0, -3), stay, sub=8, it=5, mu=.12, guide=inward, pre=180)
    instances(pos, rot, [rnd.randrange(10) for _ in range(N)], chat())
    m = person(shirt="#E9EDF8", trouser="#2F3E70", loc=(.1, .3, 0), rz=-.1, h=1.7, look_up=.1, arm=(2.6, 2.75)); lv = level(pos)
    bake(m, n, lambda f: dict(loc=(.1 + .02 * math.sin(f * .21), -.45, float(lv[int(clamp(f, 0, n))]) - .42 + .035 * math.sin(f * .3)), rot=(.03 * math.sin(f * .17), .05 * math.sin(f * .24), -.1 + .3 * math.sin(f * .07))))
    lamp((-1.1, -.3, 5.75), 100); area((-3.6, -6, 7.5), (0, 0, 3.4), 640, 1.8, "#FFD9A6"); area((4, -5, 6), (0, 0, 3), 330, 1.8, "#8FA8FF"); area((0, -7, 1.5), (0, 0, 1.6), 130, 3, "#FFFFFF")
    c = camera(27, 4); fly(c, n, lambda f: (mix(-1.3, .7, smooth(f / n)), mix(-8.6, -6.6, out(f / n, 2)), mix(4.6, 5.3, smooth(f / n))), lambda f: (0, 0, mix(3.55, 4.25, smooth(f / n))), roll=lambda f: mix(-.05, .03, smooth(f / n)), focus=lambda f: mix(8.3, 6.5, out(f / n, 2)))


def rise(n):
    """The same shop, empty at first: a week, a month, a year of messages."""
    reset(); sky([(-1, "#141832"), (0, "#2A3160"), (1, "#141A3C")], .55); room(); shopfit(); rnd = random.Random(3)
    k = [(0, 0), (12, 0), (90, 26), (108, 160), (140, 420), (156, 900), (180, 1250), (194, 1600), (n - 38, 2650)]           # frame -> balls dropped so far
    B = [(DESK[0], DESK[1], .5, 1.0, .45, .45), (.62, .75, .85, .26, .2, .85)]
    def sp(i):
        for (a, p), (b, q) in zip(k, k[1:]):
            if p <= i < q: return (a + (b - a) * (i - p) / (q - p), rnd.uniform(-2, 2), rnd.uniform(-1.6, 1.6), rnd.uniform(6.6, 7.6), 0, 0, -4)
    pos, rot, _ = spheres("rise", 2650, RB, LO, HI, n + 1, sp, B, sub=8, it=5, mu=.12, guide=inward); instances(pos, rot, [rnd.randrange(10) for _ in range(2650)], chat())
    m = person(shirt="#E9EDF8", trouser="#2F3E70", loc=(.62, .75, 0), rz=-.45, h=1.7, look_up=0, arm=(.9, .15))
    lev = level(pos)
    bake(m, n, lambda f: dict(loc=(mix(.62, .3, clamp(float(lev[int(clamp(f, 0, n))]) - 1.2)), mix(.75, -.45, clamp(float(lev[int(clamp(f, 0, n))]) - 1.2)), max(0, float(lev[int(clamp(f, 0, n))]) - .62)), rot=(0, .04 * math.sin(f * .2), -.45 + .25 * math.sin(f * .05))))
    lamp((-1.1, -.3, 5.75), 130); area((-3.6, -6, 6.5), (0, 0, 1.6), 560, 1.8, "#FFD9A6"); area((4, -5, 5), (0, 0, 1.6), 300, 1.8, "#8FA8FF"); area((0, -7, 1.5), (0, 0, 1.4), 90, 3, "#FFFFFF")
    c = camera(27, 4); t = lambda f: smooth((f - 70) / (n - 90))
    fly(c, n, lambda f: (mix(1.9, -1.3, smooth(f / n)), mix(mix(-6.2, -7.2, smooth(f / 60)), -8.6, t(f)), mix(1.7, 4.3, t(f))), lambda f: (mix(.15, 0, t(f)), 0, mix(1.45, 3.1, t(f))), roll=lambda f: mix(.04, -.03, smooth(f / n)), focus=lambda f: mix(6.6, 8.2, t(f)))


def bed(z=0, w=9, d=9, layers=3, r=.5, seed=4, hole=0., k=1.24, y=0):
    """A still sea of chat bubbles, top at z."""
    rnd = random.Random(seed); P = []; s = r * 1.75
    for q in range(layers):
        for i in range(int(w / s) + 1):
            for j in range(int(d / s) + 1):
                x, yy = -w / 2 + i * s + rnd.uniform(-.2, .2) * s + (q % 2) * s / 2, y - d / 2 + j * s + rnd.uniform(-.2, .2) * s
                if math.hypot(x, yy) > hole: P.append((x, yy, z - q * s * .8 + rnd.uniform(-.25, .25) * r))
    N = len(P); rot = np.array([[rnd.uniform(-3.1, 3.1) for _ in range(3)] for _ in range(N)]); instances(np.array([P], np.float32), rot[None].astype(np.float32), [rnd.randrange(10) for _ in range(N)], chat(r * 2 * k))


def close(n):
    """Big ones land on the sea, one per spoken message."""
    reset(); sky([(-1, "#141832"), (0, "#3A3F86"), (.4, "#1B2256"), (1, "#0E1334")], .6); bed(-.5, 11, 13, 3, .5, y=2.5)
    T = [("Good\nmorning", "#FFFFFF", 1, (-.75, .2, 1.0)), ("Price?", "#BFF0CB", 21, (.95, -.1, 1.45)), ("Is it\nready?", "#FFFFFF", 36, (-.55, -.5, 2.25)), ("Good\nmorning", "#CFE0FF", 53, (.75, -.8, 2.95)), ("GOOD\nMORNING", "#BFF0CB", 67, (-.2, -1.4, 3.75))]
    for i, (t, col, h, p) in enumerate(T):
        o = bubble(t, 1.95, 1.22, .62, col, tail=(-1, 1)[i % 2])
        def fn(f, h=h, p=p, i=i):
            q = (f - h) / FPS; dz = 7 * max(0, -q * 4) ** 1.3 if q < 0 else -.22 * math.exp(-q * 7) * math.sin(q * 26); push = sum(.16 * math.exp(-max(0, f - T[j][2]) / 6) for j in range(i + 1, 5) if f >= T[j][2])
            return dict(loc=(p[0], p[1], p[2] + dz - push), rot=(-.08 + .5 * clamp(-q * 3), (-1) ** i * (.1 + .5 * clamp(-q * 3)), (-1) ** i * .16))
        bake(o, n, fn)
    area((-5, -7, 8), (0, 0, 2), 900, 2.2, "#FFD9A6"); area((6, -4, 5), (0, 0, 2), 620, 2, "#8FA8FF"); area((0, 5, 7), (0, 0, 2), 700, 3, "#FFB26B")
    c = camera(33, 3.2); fly(c, n, lambda f: (mix(-.5, .4, f / n), mix(-9.6, -8.8, f / n), mix(2.0, 3.2, smooth(f / n)) + sum(.07 * bounce((f - t[2]) / FPS, .07) for t in T)), lambda f: (0, 0, mix(1.35, 2.45, smooth(f / n)) + 3.5 * inn((f - n + 6) / 6, 2)), focus=lambda f: 8.4, roll=lambda f: mix(.04, -.03, f / n))


GOLDZ = 0.
def well(depth=16, r0=1.35, seed=6):
    """A shaft through the messages, gold light at the bottom."""
    rnd = random.Random(seed); P = []
    for i in range(1500):
        a = rnd.uniform(0, 2 * pi); q = r0 + rnd.random() ** 1.6 * 1.6; P.append((math.cos(a) * q, math.sin(a) * q, rnd.uniform(-.3, depth)))
    rot = np.array([[rnd.uniform(-3.1, 3.1) for _ in range(3)] for _ in P], np.float32); instances(np.array([P], np.float32), rot[None], [rnd.randrange(10) for _ in P], chat(.95))


def dive(n):
    reset(); sky([(-1, "#0A0E24"), (1, "#3A468C")], .3); well(); bed(-.6, 5, 5, 2, .5, 9)
    g = gold(1.7); g.location = (0, 0, .55); g.rotation_euler = (-pi / 2 + .12, 0, 0)
    for z, p in ((13, 60), (8, 40), (3.4, 50)): area((.3, 0, z + 1.5), (0, 0, z - 2), p, .7, "#BFD0FF" if z > 5 else "#FFC24A")
    ball(.01, mat("#FFC24A", emit=1)); c = camera(18); t = lambda f: inn(f / n, 1.5) * .55 + smooth(f / n) * .45
    fly(c, n, lambda f: (.28 * math.sin(f * .12), .28 * math.cos(f * .1) - .2, mix(17.5, 3.1, t(f))), lambda f: (0, 0, mix(8, 0, t(f))), roll=lambda f: mix(-.9, .0, t(f)))


def gold(k=2.3, dead=False):
    o = bubble("Need 200\npieces.\nURGENT", k, k * .72, k * .32, "#8D90A0" if dead else "#FFC83D", "#2A2C3A" if dead else "#3A2300", tail=-1)
    if not dead: b = o.data.materials[0].node_tree.nodes["Principled BSDF"]; b.inputs["Roughness"].default_value = .22
    return o


def gold_(n):
    """The order itself, wedged under everything. It pulses, dust settles on it, eleven days pass."""
    reset(); sky([(-1, "#070A1C"), (1, "#161C46")], .5); rnd = random.Random(5); P = []
    for i in range(1500):
        x, y, z = rnd.uniform(-5, 5), rnd.uniform(-1.0, 6), rnd.uniform(-1.2, 8.2)
        if ((x / 1.75) ** 2 + ((z - 1.75) / 1.55) ** 2 < 1 and y < 1.5) or (y < .2 and 0 < z < 3.6 and abs(x) < 2.0): continue
        P.append((x, y, z))
    rot = np.array([[rnd.uniform(-3.1, 3.1) for _ in range(3)] for _ in P], np.float32); instances(np.array([P], np.float32), rot[None], [rnd.randrange(10) for _ in P], chat(1.0))
    g = gold(2.55); bake(g, n, lambda f: dict(loc=(0, -.1, 1.75), rot=(-.04, .05 * math.sin(f * .07), .1 * math.sin(f * .045)), scale=1 + .035 * math.exp(-((f % 30) / 5)) * (f < 70)))
    dust = mat("#CBB88E", .9, name="dust", emit=.25)
    for i in range(90):
        o = ball(rnd.uniform(.008, .022), dust, seg=8); x, y, z, s = rnd.uniform(-2, 2), rnd.uniform(-2.4, .3), rnd.uniform(.2, 4.2), rnd.uniform(.3, 1); bake(o, n, lambda f, x=x, y=y, z=z, s=s: dict(loc=(x + .2 * math.sin(f * .03 * s + z), y, z - f * .006 * s)))
    k = area((-1.2, -3.2, 5.8), (0, -.2, 1.7), 300, .8, "#FFC24A"); area((3.6, -4.5, 3), (0, 0, 1.7), 130, 1.4, "#7F9CFF"); L = area((0, .8, 1.75), (0, -3, 1.75), 120, 1.2, "#FFB52E")
    for f in range(0, n + 1, 2): k.data.energy = mix(330, 60, smooth((f - 64) / 34)); L.data.energy = mix(130, 30, smooth((f - 64) / 34)); k.data.keyframe_insert("energy", frame=f); L.data.keyframe_insert("energy", frame=f)
    c = camera(35, 2.8); fly(c, n, lambda f: (mix(-1.0, .7, smooth(f / n)), mix(-7.8, -6.2, out(f / n, 2)), mix(2.4, 1.8, f / n)), lambda f: (0, 0, 1.75), focus=lambda f: mix(7.4, 5.9, out(f / n, 2)), roll=lambda f: mix(.05, -.02, f / n), shake=.001)


def gone(n):
    """He walks out of the lit shop next door with his boxes. Ours is dark."""
    reset(); sky([(-1, "#0A0E24"), (0, "#D8607E"), (.14, "#6A3F9C"), (.5, "#27308A"), (1, "#0D1450")], .7, stars=.8); box(30, 14, .3, mat("#2A2C3D", .25, coat=.5, bump=(6, .12)), (0, -2, -.15)); box(30, 1.6, .16, mat("#555B78", .7), (0, 1.0, .02), bevel=.03)
    for x, lit, wall in ((-2.05, 0, "#3A3E68"), (2.05, 1, "#8A4A54")):
        box(3.95, 3, 6.6, mat(wall, .8), (x, 4.0, 0), z0=0, bevel=.05); box(3.1, .2, 2.5, mat("#FFD48A", .5, emit=2.4) if lit else mat("#0B0E20", .15, coat=.8), (x, 2.46, 1.5), bevel=.02)
        for k in range(7): box(.52, 1.15, .06, mat(("#E5484D", "#F4EFE2")[k % 2] if lit else ("#4B5072", "#6C7196")[k % 2], .6), (x - 1.56 + k * .52, 1.95, 3.06), (.42, 0, 0), bevel=.01)
        box(3.5, .16, .72, mat("#F2B632" if lit else "#3C4166", .4, coat=.4), (x, 2.38, 3.95), bevel=.05); text("OPEN" if lit else "YOUR SHOP", .52 if lit else .42, mat("#2A1600" if lit else "#C7CCE8", .8), (x, 2.29, 3.94), depth=.01, bevel=0)
        if lit: [box(.44, .4, .42, mat(q, .7), (x - 1.1 + .5 * i, 2.2, .38 + .0 * i), bevel=.02) for i, q in enumerate(("#C08A55", "#B27A47", "#D29F68"))]
    g = gold(1.0, True); g.location = (-2.6, 1.4, .46); g.rotation_euler = (-.5, .3, .3)
    m = person(shirt="#2FB7A3", trouser="#2A3A66", h=1.75, rz=pi / 2 - .5, arm=(1.25, 1.25), tash=False); bx = empty(parent=m); wd = [mat(q, .75) for q in ("#C08A55", "#D29F68", "#B27A47")]
    for i in range(3): box(.62 - .05 * i, .5, .34, wd[i], (.0, -.52, .92 + .35 * i), (0, 0, .06 * (-1) ** i), .015, parent=bx); box(.08, .51, .345, mat("#E8D9A8", .5), (0, -.52, .92 + .35 * i), (0, 0, .06 * (-1) ** i), parent=bx)
    bake(m, n, lambda f: dict(loc=(mix(2.4, .5, f / n), mix(.6, -1.2, f / n), .1 + .05 * abs(math.sin(f * .3))), rot=(0, .035 * math.sin(f * .3), pi / 2 - 1.0 + .05 * math.sin(f * .3))))
    area((2.4, 1.6, 2.6), (1.4, -2, .6), 260, 1.6, "#FFC46B"); area((-6, -8, 7), (0, 0, 1.6), 620, 3, "#8FA8FF"); area((5, -7, 5), (1, 0, 1.4), 420, 2, "#FFD3A0"); sunlight((1.0, 0, -.7), .7, "#FF9F7A", .1)
    c = camera(27, 4); fly(c, n, lambda f: (mix(.9, -.4, f / n), mix(-7.9, -7.1, f / n), mix(1.5, 1.7, f / n)), lambda f: (mix(.3, .0, f / n), 0, 1.75), focus=lambda f: 7.3, roll=lambda f: mix(-.03, .02, f / n))


def shelf(n):
    """Chaos turned into slots: every message that is an order flies to its own numbered place."""
    reset(); desk("#1B2450"); wd = wood("#4A2413", "#8A4B26", "#B06B38", .45, name="cab"); C, Rw, s = 4, 7, 1.18; W, H = C * s, Rw * s; box(W + .3, 1.1, H + .3, mat("#141833", .7), (0, 1.0, H / 2 + .1)); rnd = random.Random(4)
    for i in range(C + 1): box(.09, 1.1, H + .1, wd, (-W / 2 + i * s, .4, 0), z0=.1)
    for j in range(Rw + 1): box(W + .1, 1.1, .09, wd, (0, .4, .1 + j * s))
    I = [(i, j) for j in range(Rw) for i in range(C)]; rnd.shuffle(I)
    for q, (i, j) in enumerate(I):
        a = (i, j) == (1, 3); x, z = -W / 2 + (i + .5) * s, .1 + (j + .5) * s; no = 1041 + (Rw - 1 - j) * C + i
        o = bubble(f"ORDER\n{no}", .96, .7, .3, "#FFC83D" if a else ("#FFFFFF", "#BFF0CB", "#CFE0FF")[(i + j) % 3], "#3A2300" if a else "#1A1C28", tail=(-1) ** i); h = 3 + q * 2.35 if not a else 74
        x0, y0, z0 = rnd.uniform(-5, 5), rnd.uniform(-7, -3), rnd.uniform(-1, 9); r0 = [rnd.uniform(-2.4, 2.4) for _ in range(3)]; g = mat("#35D07F", .4, emit=4, name="ok"); li = ball(.05, g, (x + .43, -.17, z - .47), seg=16); bake(li, n, lambda f, h=h: dict(scale=back((f - h - 19) / 6) if f > h + 19 else .001))
        def fn(f, h=h, x=x, z=z, x0=x0, y0=y0, z0=z0, r0=r0):
            t = clamp((f - h) / 20); k = smooth(t) ; p = math.sin(t * pi) * -1.2; b = .10 * bounce((f - h - 20) / FPS, .12); return dict(loc=(mix(x0 + .2 * math.sin(f * .05 + x), x, k), mix(y0, .16, k) + p - b, mix(z0 + .2 * math.sin(f * .06 + z), z + .04, k)), rot=[mix(q_ + f * .02, 0, k) for q_ in r0])
        bake(o, n, fn)
    three(1.1, 0, 4); area((0, -9, 4), (0, 0, 4), 420, 5)
    c = camera(29, 4); fly(c, n, lambda f: (mix(-3.4, 1.2, smooth(f / n)), mix(-12.4, -10.4, smooth(f / n)), mix(3.2, 4.5, smooth(f / n))), lambda f: (0, 0, 4.25), focus=lambda f: 11.3, roll=lambda f: mix(.05, -.015, smooth(f / n)))


def screen(n):
    reset(); desk("#1B2450"); e, h = tablet("trading-sales-1600", 5.0, (690, 262, 1590, 830), 1.05); e.scale = (1.0,) * 3; rnd = random.Random(6)
    bake(e, n, lambda f: dict(rot=(-.06, 0, mix(-.55, 0, smooth((f - 16) / 50)) + .015 * math.sin(f * .05))))
    P = [bubble(f"ORDER\n{202 - i}", .9, .62, .3, q, tail=(-1) ** i) for i, q in enumerate(("#FFC83D", "#FFFFFF", "#BFF0CB", "#CFE0FF", "#FFFFFF", "#BFF0CB", "#FFC83D", "#FFFFFF", "#CFE0FF", "#BFF0CB"))]
    for i, o in enumerate(P):
        h0 = 3 + i * 5; a = rnd.uniform(0, 2 * pi); sx, sz = math.cos(a) * 5, 2.4 + math.sin(a) * 4; r0 = [rnd.uniform(-2, 2) for _ in range(3)]; tz = .3 + h * (.60 - .049 * i)
        def fn(f, h0=h0, sx=sx, sz=sz, r0=r0, tz=tz): t = clamp((f - h0) / 24); k = inn(t, 2.2); return dict(loc=(mix(sx, -.4, k), mix(-4.5, -.25, k), mix(sz, tz, k)), rot=[mix(q, 0, k) for q in r0], scale=max(.001, 1.2 * (1 - k) ** .6) if t < 1 else .001)
        bake(o, n, fn)
    [setattr(o, "location", (x, y, .3)) or setattr(o, "rotation_euler", (-pi / 2 + .0, 0, r)) for o, (x, y, r) in zip(chat(1.1)[:5], ((-3.6, -1.6, .5), (3.4, -1.9, -.4), (-2.6, -3.0, -.2), (2.2, -3.2, .3), (4.2, .3, .8)))]
    three(1.0, 0, 2.4); k = lambda f: smooth((f - n * .40) / (n * .40)); c = camera(30, 4)
    fly(c, n, lambda f: (mix(mix(3.2, -.5, smooth(f / 60)), .1, k(f)), mix(mix(-12.4, -11, smooth(f / 60)), -8.3, k(f)), mix(3.6, 2.2, k(f))), lambda f: (0, 0, mix(2.0, 1.75, k(f))), focus=lambda f: mix(11, 8.1, k(f)), roll=lambda f: mix(.05, 0, smooth(f / 50)), shake=.001)


def loop(n):
    """From the ceiling, straight down on the sea of messages, falling back toward the room."""
    reset(); sky([(-1, "#141832"), (1, "#2A3160")], .6); room(h=9); N = 1600; rnd = random.Random(9)
    pos, rot, _ = spheres("lid", N, RB, LO, HI, n + 1, lambda i: (-90 + i * .055 if i < 1560 else rnd.uniform(0, n - 6), rnd.uniform(-2, 2), rnd.uniform(-1.6, 1.6), rnd.uniform(2.4, 4), 0, 0, -2), sub=8, it=5, mu=.12, guide=inward, pre=95); instances(pos, rot, [rnd.randrange(10) for _ in range(N)], chat())
    area((0, -.3, .5), (0, 0, 2), 60, 1.2, "#FFB52E"); area((-1.6, -2.2, 6.4), (0, 0, 1.6), 260, 1.2, "#FFD9A6"); area((2, 1.2, 6), (0, 0, 1.4), 130, 1, "#8FA8FF")
    c = camera(22); fly(c, n, lambda f: (mix(.5, 0, smooth(f / n)), mix(-1.2, -.5, smooth(f / n)), mix(7.6, 3.9, inn(f / n, 1.7))), lambda f: (0, .75, 1.2), roll=lambda f: mix(-.5, .25, smooth(f / n)))


SHOTS = dict(pit=pit, rise=rise, close=close, dive=dive, gold=gold_, gone=gone, shelf=shelf, screen=screen, loop=loop)
