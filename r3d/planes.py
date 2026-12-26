"""Aircraft: a four-engine bomber with bullet holes, a white airliner, clouds, smoke."""
from servers import *
DUSK = [(-1, "#3A3F78"), (-.05, "#F2A071"), (.0, "#FFC98A"), (.10, "#F08C7A"), (.3, "#6A5AA8"), (.7, "#26316F"), (1, "#141B45")]


def wing(P, t, m, parent, dih=0.):
    """A flat tapered panel. P = 4 corners (x, y) root front, tip front, tip back, root back; t = (root, tip) thickness."""
    V = []
    for s in (1, -1):
        for i, (x, y) in enumerate(P): k = t[0] if i in (0, 3) else t[1]; V.append((x, y, s * k / 2 * (1 if i in (0, 1) else .35) + abs(x) * dih))
    F = [(0, 1, 2, 3), (7, 6, 5, 4), (0, 4, 5, 1), (1, 5, 6, 2), (2, 6, 7, 3), (3, 7, 4, 0)]
    if P[1][0] > P[0][0]: F = [f[::-1] for f in F]
    o = obj(mesh("wing", V, F, m), parent=parent); b = o.modifiers.new("b", "BEVEL"); b.width = .05; b.segments = 3; return o


WX = lambda x: (-1.55 + abs(x) * .16, 1.15 - abs(x) * .10)      # wing front and back edge at span x
ENG = (-3.1, -1.65, 1.65, 3.1)


def bomber(k=1., body="#77824F", belly="#C9CDBB", spin=True, holes=True, seed=2):
    """Faces -Y, 11 across. Returns (empty, props, hole points)."""
    e = empty(); e.scale = (k,) * 3; m = mat(body, .5, .1, coat=.25); d = mat("#23262E", .5); g = mat("#17233F", .06, coat=1.); y = mat("#F2C14A", .5); R = (pi / 2, 0, 0)
    lathe([(1e-3, 0), (.34, .10), (.52, .36), (.62, .9), (.66, 2.2), (.62, 4.2), (.46, 6.0), (.26, 7.6), (.10, 8.1), (1e-3, 8.15)], m, 48, (0, 4.6, 0), R, (1, 1.05, 1), e).rotation_euler = (pi / 2, 0, 0)
    e.children[-1].rotation_euler = (-pi / 2, 0, 0); e.children[-1].location = (0, -3.5, 0)
    ball(.50, g, (0, -3.10, .02), (.94, 1.0, .94), parent=e); ball(.36, g, (0, -2.1, .50), (.95, 1.9, .9), parent=e); ball(.30, g, (0, .9, .60), parent=e); ball(.26, g, (0, 4.72, .10), (.8, .9, .8), parent=e)
    for s in (-1, 1):
        wing([(s * .4, WX(.4)[0]), (s * 5.5, WX(5.5)[0]), (s * 5.5, WX(5.5)[1]), (s * .4, WX(.4)[1])], (.36, .12), m, e, .03); ball(.15, m, (s * 5.5, -.05, .165), (.8, 4.2, .5), parent=e); wing([(s * .1, 3.25), (s * 2.1, 3.5), (s * 2.1, 4.35), (s * .1, 4.45)], (.18, .08), m, e)
    f = obj(mesh("fin", [(x, *p) for x in (-.07, .07) for p in ((2.6, .4), (3.7, 2.0), (4.5, 2.05), (4.6, .2))], [(0, 1, 2, 3), (7, 6, 5, 4), (0, 4, 5, 1), (1, 5, 6, 2), (2, 6, 7, 3), (3, 7, 4, 0)], m), parent=e); f.modifiers.new("b", "BEVEL").width = .04
    PR = []
    for x in ENG:
        z = abs(x) * .03; q = lathe([(1e-3, 0), (.30, 0), (.38, .10), (.38, .9), (.30, 1.6), (.10, 2.3), (1e-3, 2.32)], m, 36, (x, -2.25, z), (-pi / 2, 0, 0), parent=e); lathe([(.30, -.01), (.36, -.03), (.40, .05), (.39, .14)], y, 36, (x, -2.25, z), (-pi / 2, 0, 0), parent=e); ball(.29, d, (x, -2.24, z), (1, .3, 1), parent=e)
        p = empty((x, -2.42, z), parent=e); ball(.13, d, (0, 0, 0), (1, 1.4, 1), parent=p)
        for j in range(3): b = box(.13, .035, .82, d, (.42 * math.sin(j * 2.094), 0, .42 * math.cos(j * 2.094)), (0, j * 2.094, 0), .02, parent=p); ty = box(.135, .037, .12, y, (.78 * math.sin(j * 2.094), 0, .78 * math.cos(j * 2.094)), (0, j * 2.094, 0), parent=p)
        PR.append(p)
    H = hole_points(seed) if holes else []; dk = mat("#0A0B10", .9); rim = mat("#E6E9F2", .35, .8)
    for x, yy, z, r, side in H:
        rot = (0, 0, 0) if side == 0 else (0, side * .9, 0); lathe([(1e-3, .012), (r * .72, .012), (r * .74, .016)], dk, 14, (x, yy, z), rot, parent=e); lathe([(r * .70, 0), (r * .78, .045), (r * 1.12, .018), (r * 1.2, 0)], rim, 9, (x, yy, z), rot, parent=e, smooth_=False)
    return e, PR, H


def hole_points(seed=2):
    """Bullet holes on the wings, body and tail, and never on an engine."""
    r = random.Random(seed); H = []
    while len(H) < 46:
        x = r.uniform(-5.2, 5.2)
        if abs(x) < .75 or min(abs(x - q) for q in ENG) < .52: continue
        a, b = WX(x); y = r.uniform(a + .3, b - .25); t = mix(.36, .12, (abs(x) - .4) / 5.1); v = (y - a) / (b - a); H.append((x, y, t / 2 * mix(1, .35, v) + abs(x) * .03 + .004, r.uniform(.10, .18), 0))
    for y in (-.6, -.1, .2, 1.6, 1.95, 2.3, 2.7, 3.0): s = r.choice((-1, 0, 1)); rad = .66 if y < .8 else mix(.62, .40, (y - .8) / 2.4); a = s * .75; H.append((rad * math.sin(a), y, rad * math.cos(a) * 1.03, r.uniform(.09, .15), s))
    for x in (-1.6, -1.1, -.7, .8, 1.3, 1.75): H.append((x, r.uniform(3.7, 4.1), .075, r.uniform(.09, .14), 0))
    return H


def spin(PR, n, w=1.9, g=lambda f: f, stop=()):
    for i, p in enumerate(PR): bake(p, n, (lambda f, i=i: dict(rot=(0, 0 if i in stop else w * g(f) + i, 0))))


def jet(k=1., col="#2E7BE0"):
    """White airliner facing -Y, 9 long."""
    e = empty(); e.scale = (k,) * 3; w = mat("#F7F8FC", .25, .05, coat=.8); c = mat(col, .3, coat=.7); g = mat("#17233F", .08, coat=1); s = mat("#C9CEDD", .25, .8)
    lathe([(1e-3, 0), (.25, .08), (.45, .32), (.58, .8), (.60, 1.4), (.60, 6.0), (.45, 7.4), (.20, 8.8), (1e-3, 9.0)], w, 48, (0, -4.5, 0), (-pi / 2, 0, 0), parent=e); box(.62, .32, .16, g, (0, -3.93, .30), (.55, 0, 0), .05, parent=e)
    for q in (-1, 1):
        [box(.03, .16, .20, g, (q * .598, -2.9 + i * .34, .14), bevel=.01, parent=e) for i in range(15)]; wing([(q * .4, -1.4), (q * 4.6, 1.5), (q * 4.6, 2.1), (q * .4, .9)], (.26, .08), w, e, .07); wing([(q * .1, 3.2), (q * 1.7, 4.2), (q * 1.7, 4.6), (q * .1, 4.2)], (.14, .06), w, e, .05); lathe([(1e-3, .2), (.22, .2), (.27, 0), (.32, .05), (.32, .8), (.20, 1.4), (1e-3, 1.4)], c, 32, (q * 1.75, -1.35, -.28), (-pi / 2, 0, 0), parent=e); box(.06, .5, .5, c, (q * 4.62, 1.8, .55), (0, q * .3, 0), .02, parent=e)
    f = obj(mesh("fin", [(x, *p) for x in (-.07, .07) for p in ((2.6, .4), (4.0, 2.1), (4.7, 2.1), (4.3, .3))], [(0, 1, 2, 3), (7, 6, 5, 4), (0, 4, 5, 1), (1, 5, 6, 2), (2, 6, 7, 3), (3, 7, 4, 0)], c), parent=e); f.modifiers.new("b", "BEVEL").width = .04; return e


def cloudsea(n, v=0., off=0, z=-7., rows=9, cols=9, dx=13., dy=15., seed=4, y0=-20., s=(4.5, 8.), avoid=None, col="#FFFFFF"):
    """A floor of clouds that drifts past. v = units per frame towards +Y."""
    r = random.Random(seed); m = mat(col, .95); P = []
    P = [cloud((0, 0, 0), 1., seed + i, m) for i in range(6)]
    S = [((i - (cols - 1) / 2) * dx + r.uniform(-4, 4), j * dy + r.uniform(-5, 5), z + r.uniform(-1, .8), r.uniform(*s), r.randrange(6), r.uniform(0, 6.28)) for i in range(cols) for j in range(rows)]; L = rows * dy
    pos = np.array([[(x, y0 + (y + v * (f + off)) % L, zz) for x, y, zz, *_ in S] for f in range(n + 2)], np.float32); rot = np.array([[(0, 0, q[5]) for q in S]] * (n + 2), np.float32)
    return instances(pos, rot, [q[4] for q in S], P, scale=[q[3] for q in S])


def smoke(n, N, src, vel, life=60, seed=3, off=0, col="#3A3B45", r=(.12, .9)):
    """Puffs that leave src(f) and grow. src: frame -> point."""
    rn = random.Random(seed); m = mat(col, .95); pr = [ball(1, m, seg=16)]; S = [(rn.uniform(0, life), [rn.gauss(0, 1) for _ in range(3)], rn.uniform(.7, 1.3)) for _ in range(N)]; pos = np.zeros((n + 2, N, 3), np.float32); sc = np.zeros((n + 2, N), np.float32)
    for f in range(n + 2):
        for i, (b, a, q) in enumerate(S): t = (f + off + b) % life; k = t / life; p = src(f - t); pos[f, i] = [p[j] + vel[j] * t + a[j] * .5 * k for j in range(3)]; sc[f, i] = q * mix(r[0], r[1], k ** .7) * (1 - smooth((k - .75) / .25))
    return instances(pos, np.zeros_like(pos), [0] * N, pr, scale=sc)
