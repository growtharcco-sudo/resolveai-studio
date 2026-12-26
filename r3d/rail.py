"""Railway: a wide modern train, platforms old and new, a station, a saw, a stock rack."""
from town import *
from servers import lit, coin_mesh, tickmark
from farm import SKY
GAP = 3.0                                    # what fits between the platform edges


def train(L=17., W=3.0, col="#1F6FE0", k=1., head=True, eyes=True):
    """One regional train car with a rounded nose, front at y=0, facing -Y. Rail level z=0."""
    e = empty(); e.scale = (k,) * 3; w = mat("#EEF1F8", .28, .1, coat=.8); c = mat(col, .28, coat=.8); g = mat("#141B33", .07, coat=1); d = mat("#1B1D26", .6); y = mat("#FFC83D", .35, coat=.5); H = 3.9
    V = []; F = []; pr = [(-.5, .55), (-.5, 2.6), (-.47, 3.35), (-.34, 3.82), (-.12, H), (.12, H), (.34, 3.82), (.47, 3.35), (.5, 2.6), (.5, .55)]; ys = [(0, .74, 1.05, .0), (.10, .86, .8, 0), (.5, .96, .35, 0), (1.3, 1., .1, 0), (2.2, 1., 0, 0), (L, 1., 0, 0)]
    for yy, s, cut, _ in ys: V += [(x * W * s, yy + (.55 * max(0, (z - 1.6) / 2.3) ** 1.4 if yy < 2 else 0), .55 + (z - .55) * (1 - .10 * (1 - s) * 3)) for x, z in pr]
    n = len(pr); F = [(i * n + j, i * n + (j + 1) % n, (i + 1) * n + (j + 1) % n, (i + 1) * n + j) for i in range(len(ys) - 1) for j in range(n)] + [tuple(range(n))[::-1], tuple(range(len(V) - n, len(V)))]
    o = obj(mesh("body", V, F, w), parent=e); b = o.modifiers.new("b", "BEVEL"); b.width = .07; b.segments = 3; b.limit_method = "ANGLE"
    for s in (-1, 1): box(.05, L - 2.6, .95, g, (s * W * .5, L / 2 + 1.0, 2.55), bevel=.02, parent=e); box(.05, L - 2.2, .55, c, (s * W * .5, L / 2 + .9, 1.15), bevel=.02, parent=e); [box(.07, 1.3, 2.3, y, (s * W * .5, q, 1.95), bevel=.03, parent=e) for q in np.arange(4.2, L - 1, 5.2)]
    if head:
        box(W * .74, .16, 1.12, g, (0, .16, 2.62), (-.32, 0, 0), .14, 5, parent=e); box(W * .80, .14, .62, c, (0, .0, 1.18), (0, 0, 0), .12, 4, parent=e); box(W * .5, .3, .26, d, (0, -.05, .62), bevel=.06, parent=e); hl = mat("#FFF6DC", .3, emit=7 if eyes else .6); [ball(.17, hl, (s * W * .29, -.07, 1.20), (1.25, .4, .8), parent=e) for s in (-1, 1)]; box(1.0, .1, .22, mat("#FFB02E", .4, emit=2.5), (0, .42, 3.42), (-.3, 0, 0), .03, parent=e)
    box(W * .82, L - 1, .5, d, (0, L / 2 + .4, .38), parent=e); [lathe([(1e-3, -.07), (.42, -.07), (.46, 0), (.42, .07), (1e-3, .07)], mat("#7C8398", .4, .8), 24, (s * .78, q, .42), (0, pi / 2, 0), parent=e) for s in (-1, 1) for q in (1.8, 3.6, L - 3.6, L - 1.8)]; return e


def track(y0=-40, y1=120, x=0.):
    m = mat("#8A8F9F", .3, .9); b = mat("#6D6258", .95, bump=.4) if False else mat("#6D6258", .95); s = mat("#5A4634", .85); box(GAP + .6, y1 - y0, .3, b, (x, (y0 + y1) / 2, -.55)); [box(.10, y1 - y0, .16, m, (x + q * .78, (y0 + y1) / 2, -.08)) for q in (-1, 1)]; [box(2.5, .28, .12, s, (x, y, -.30)) for y in np.arange(y0, min(y1, 60), .75)]


def slab(side, old=True, y0=-40, y1=60, edge=GAP / 2, w=7., h=1.1, x=0.):
    """A platform on one side of the track."""
    top = mat("#B7A88F" if old else "#E9EDF5", .9 if old else .35, coat=0 if old else .4); f = mat("#8E7F6A" if old else "#C9D0E0", .9); L = y1 - y0; cx = x + side * (edge + w / 2); box(w, L, h + .7, f, (cx, (y0 + y1) / 2, -.7), z0=0); yl = mat("#FFC83D", .6)
    r = random.Random(3)
    if old: [box(w * .5 - .05, 1.16, .10, mat(("#C2B296", "#B09F84", "#BBAA8C")[r.randrange(3)], .9), (cx + (q - .5) * w * .5, y0 + .6 + i * 1.2, h + .02 + r.uniform(-.012, .012)), bevel=.03) for i in range(int(L / 1.2)) for q in (0, 1)]
    else: box(w, L, .10, top, (cx, (y0 + y1) / 2, h + .02), bevel=.02)
    box(.22, L, .03, yl, (x + side * (edge + .55), (y0 + y1) / 2, h + .085))


def canopy(side, old=True, y0=-6, y1=40, x=0., h=1.1):
    cx = x + side * 5.2; p = mat("#3F6B57" if old else "#C9CEDD", .5, 0 if old else .8); rf = mat("#7A3F2C" if old else "#DDE6F5", .8 if old else .1, coat=0 if old else 1)
    for y in np.arange(y0, y1, 6.): capsule(.11, 3.5, p, (cx, y, h)); [capsule(.05, 1.1, p, (cx, y, h + 2.9), (0, s * .9, 0)) for s in (-1, 1)]
    if old:
        for s in (-1, 1): box(3.0, y1 - y0 + 3, .12, rf, (cx + s * 1.35, (y0 + y1) / 2, h + 3.95), (0, s * .30, 0), .03)
    else: box(4.6, y1 - y0 + 3, .14, rf, (cx, (y0 + y1) / 2, h + 3.8), (0, -side * .08, 0), .05)


def house(loc, k=1., name="GARE"):
    """Old brick station with a clock."""
    e = empty(loc); e.scale = (k,) * 3; br = mat("#B4573E", .85); st = mat("#F0E4CC", .8); rf = mat("#4A5470", .7); g = mat("#2A3556", .15, coat=.6); box(9, 5, 5.2, br, z0=0, parent=e, bevel=.05); box(3.6, 5.6, 7.4, br, (0, 0, 0), z0=0, parent=e, bevel=.05); [box(9.3, 5.3, .22, st, (0, 0, z), parent=e, bevel=.03) for z in (.12, 5.2)]
    obj(mesh("roof", [(-4.7, -2.8, 5.3), (4.7, -2.8, 5.3), (4.7, 2.8, 5.3), (-4.7, 2.8, 5.3), (-3.6, 0, 7.2), (3.6, 0, 7.2)], [(0, 1, 5, 4), (2, 3, 4, 5), (1, 2, 5), (3, 0, 4)], rf), parent=e); obj(mesh("roof2", [(-2, -3.1, 7.4), (2, -3.1, 7.4), (2, 3.1, 7.4), (-2, 3.1, 7.4), (0, 0, 10.2)], [(0, 1, 4), (1, 2, 4), (2, 3, 4), (3, 0, 4)], rf), parent=e)
    for x in (-3.4, 3.4): [box(1.1, .1, 1.7, st, (x, -2.52, z), parent=e, bevel=.03) or box(.85, .12, 1.45, g, (x, -2.54, z), parent=e) for z in (1.8, 4.0)]
    box(1.7, .1, 2.8, st, (0, -2.82, 0), z0=0, parent=e, bevel=.04); box(1.4, .12, 2.6, mat("#3F6B57", .5), (0, -2.84, 0), z0=0, parent=e); box(3.0, .14, .7, mat("#1D2A66", .5), (0, -2.86, 3.5), parent=e, bevel=.03); text(name, .5, mat("#FFFFFF", .5, emit=.3), (0, -2.95, 3.5), depth=.02, parent=e); return e


def sparks(n, N, birth, on, seed=5, v=(.16, .10, .20), g=.012, life=22, r=.035, col="#FFC457"):
    rn = random.Random(seed); pr = [ball(r, mat(col, .4, emit=14), seg=8)]; S = [(rn.uniform(0, life), [rn.gauss(0, 1) for _ in range(3)], rn.choice((-1, 1))) for _ in range(N)]; pos = np.full((n + 2, N, 3), -90, np.float32)
    for f in range(n + 2):
        for i, (b, a, s) in enumerate(S):
            t = (f + b) % life
            if f - t < 0 or not on(f - t): continue
            p = birth(f - t, s); pos[f, i] = [p[0] - s * abs(a[0]) * v[0] * t, p[1] + (a[1] * v[1] - v[1]) * t, max(.0, p[2] + (abs(a[2]) * v[2]) * t - g * t * t)]
    return instances(pos, np.zeros_like(pos), [0] * N, pr)
