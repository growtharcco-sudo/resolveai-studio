"""Reel 033: one ship across the canal, four hundred behind it."""
import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "r3d"))
from sea import *
DAY = [(-1, "#C9A070"), (0, "#FFE0B0"), (.06, "#FFD39A"), (.22, "#8EC5EE"), (.6, "#3E8FD6"), (1, "#1E5FAE")]
HALF = 11.5; ANG = -.95                                                  # half width of the canal, angle of the stuck ship


def day(k=1., rot=(.85, .0, .75)): sky(DAY, .75 * k); sunlight(rot, 3.6 * k, "#FFE2B4", .02)


def canal(n, seed=1): s = sand(); w = water("#1577A0", "#0C5079", .10, .6, loc=(0, 380, 0), size=1000, w=HALF + 2); flow(w, n, (.0, -.010, .004)); [bank(q, HALF, s, seed=seed + q) for q in (-1, 1)]; return s


def palms(P, seed=3):
    rnd = random.Random(seed); tr = mat("#8A6240", .9); lf = mat("#2F8F4E", .7)
    for x, y, z in P:
        e = empty((x, y, z), (rnd.uniform(-.08, .08), rnd.uniform(-.08, .08), rnd.uniform(0, 6))); k = rnd.uniform(.8, 1.2); e.scale = (k,) * 3; capsule(.05, 1.0, tr, r2=.035, parent=e)
        for i in range(8): a = i * pi / 4; obj(mesh("leaf", [(0, -.05, 1.04), (0, .05, 1.04), (.32, .09, 1.16), (.32, -.09, 1.16), (.68, .0, .92)], [(0, 1, 2, 3), (3, 2, 4)], lf), rot=(0, 0, a), parent=e)


def queue_ships(n_, y0, seed=2, spread=(HALF * .35, 14.), rows=1):
    """Small waiting ships drawn as instances."""
    rnd = random.Random(seed); pr = [ship(20, 3.4, 1.9, q, False, i) for i, q in enumerate(("#1E3A5F", "#8E2F2A", "#22604F", "#3A3F55", "#C06A2B"))]; P, R = [], []
    for i in range(n_): P.append((rnd.uniform(-1, 1) * spread[0], y0 + i * spread[1] + rnd.uniform(-1.5, 1.5), 0)); R.append((0, 0, pi + rnd.uniform(-.06, .06)))
    return instances(np.array([P], np.float32), np.array([R], np.float32), [rnd.randrange(5) for _ in P], pr)


def stuck(n, off):
    """The opening, seen from the air. The last shot flows into it."""
    reset(); day(); canal(n); s = ship(); s.location = (0, 6, .1); s.rotation_euler = (0, -.02, ANG); queue_ships(44, 44); rnd = random.Random(8); palms([(q * (HALF + rnd.uniform(5, 30)), rnd.uniform(-30, 160), 1.0) for i in range(70) for q in ((-1, 1)[i % 2],)])
    foam(s); c = camera(26); t = lambda f: smooth((f + off) / 106) if off >= 0 else -smooth(-(f + off) / 90)
    fly(c, n, lambda f: (mix(-16, 11, .3 + .7 * t(f)) if t(f) >= 0 else mix(-7.9, -26, -t(f)), mix(-37, -50, t(f)) if t(f) >= 0 else mix(-37, -26, -t(f)), mix(21, 46, t(f)) if t(f) >= 0 else mix(21, 9, -t(f))), lambda f: (0, mix(12, 40, t(f)) if t(f) >= 0 else mix(12, 6, -t(f)), mix(0, -2, max(0, t(f)))), roll=lambda f: mix(-.05, .03, max(-1, t(f)) if t(f) > 0 else t(f)))


def foam(s): pass
def ship_(n): stuck(n, 0)
def loop(n): stuck(n, -n)


def slide(n):
    """Wind, a slow turn, and the bow goes into the bank."""
    reset(); day(.92, (1.0, 0, 1.0)); s = canal(n, 4); o = ship(); h = 142; t = lambda f: smooth((f - 34) / (h - 34)); hit = lambda f: math.exp(-max(0, f - h) / 5) * math.sin((f - h) * 1.3) * (f >= h)
    bake(o, n, lambda f: dict(loc=(mix(0, 0, t(f)), mix(-34, 6, out(f / h, 1.5)), .1), rot=(.004 * math.sin(f * .1), .05 * math.sin(min(1, t(f)) * pi) - .02 * t(f) + .012 * hit(f), ANG * t(f) ** 1.5)))
    rnd = random.Random(8); palms([(q * (HALF + rnd.uniform(5, 26)), rnd.uniform(-40, 70), 1.0) for i in range(46) for q in ((-1, 1)[i % 2],)]); N = 700; du = [(rnd.uniform(-60, 60), rnd.uniform(-60, 60), rnd.uniform(.5, 13), rnd.uniform(.9, 1.8), rnd.uniform(0, 6)) for _ in range(N)]; pos = np.zeros((n + 2, N, 3), np.float32)
    for f in range(n + 2):
        for i, (x, y, z, v, p) in enumerate(du): pos[f, i] = ((x + v * f + 60) % 120 - 60, y + math.sin(f * .06 + p) * 1.5, z + .5 * math.sin(f * .1 + p))
    g = mat("#F3D9AC", .9, emit=.5); st = [obj(mesh("streak", cube_v(q, .035, .035), CUBE_F, g)) for q in (1.4, 2.6, .8)]; instances(pos, np.zeros_like(pos), [i % 3 for i in range(N)], st)
    a = ANG; bx, by = -math.sin(a) * 20, 6 + math.cos(a) * 20; m = mat("#E3BC84", .95, name="puff")
    for i in range(30):
        b = ball(.8, m, seg=12); u, k = rnd.uniform(-pi, pi), rnd.uniform(.5, 1.4); bake(b, n, lambda f, u=u, k=k: dict(loc=(bx + math.cos(u) * (1 + (f - h) * .10 * k), by + math.sin(u) * (1 + (f - h) * .10 * k), .6 + (f - h) * .06 * k), scale=max(.001, k * back(clamp((f - h) / 7))) if f > h else .001))
    c = camera(27); fly(c, n, lambda f: (mix(-24, -4, smooth(f / n)), mix(-44, -34, smooth(f / n)), mix(12, 33, smooth(f / n)) + .5 * hit(f)), lambda f: (0, mix(-16, 7, smooth(f / 90)), mix(3, 0, smooth(f / n))), roll=lambda f: mix(.05, -.03, smooth(f / n)) + .012 * hit(f))


def lattice(h=33.):
    """A tall iron lattice tower in the shape everybody knows from Paris."""
    bm = bmesh.new(); w = lambda z: 6.2 * math.exp(-z / 9.0) + .28; m = mat("#8A6A4C", .5, .4)
    def bar(a, b, r=.16):
        a, b = Vector(a), Vector(b); q = (b - a).to_track_quat("Z", "Y"); L = (b - a).length; v = [bm.verts.new(a + q @ Vector(p)) for p in cube_v(r, r, L, 0)]; [bm.faces.new([v[i] for i in f]) for f in CUBE_F]
    zs = [0]; 
    while zs[-1] < h * .93: zs.append(zs[-1] + max(.9, w(zs[-1]) * .55))
    for z0, z1 in zip(zs, zs[1:]):
        a, b = w(z0), w(z1); C0 = [(-a, -a), (a, -a), (a, a), (-a, a)]; C1 = [(-b, -b), (b, -b), (b, b), (-b, b)]; k = .8 if z0 < 4.5 else 0; r = .30 if z0 < 8 else .20 if z0 < 18 else .13
        for i in range(4):
            j = (i + 1) % 4; bar((*C0[i], z0), (*C1[i], z1), r)
            if k: 
                for u in (.42, .58) if False else (): pass
                q = [(mix(C0[i][d], C0[j][d], .30)) for d in (0, 1)]; q1 = [(mix(C1[i][d], C1[j][d], .30 + .05)) for d in (0, 1)]; e_ = [(mix(C0[j][d], C0[i][d], .30)) for d in (0, 1)]; e1 = [(mix(C1[j][d], C1[i][d], .35)) for d in (0, 1)]; bar((*q, z0), (*q1, z1), .2); bar((*e_, z0), (*e1, z1), .2); bar((*C0[i], z0), (*q1, z1), .11); bar((*C0[j], z0), (*e1, z1), .11)
            else: bar((*C0[i], z0), (*C1[j], z1), r * .55); bar((*C0[j], z0), (*C1[i], z1), r * .55); bar((*C1[i], z1), (*C1[j], z1), r * .6)
    for z, t in ((5.7, .5), (11.6, .35), (27.6, .25)): 
        k = w(z) + .45; v = [bm.verts.new((x, y, zz + z)) for x, y, zz in cube_v(2 * k, 2 * k, t, 0)]; [bm.faces.new([v[i] for i in f]) for f in CUBE_F]
    bar((0, 0, h * .92), (0, 0, h), .22); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); me = bpy.data.meshes.new("tower"); bm.to_mesh(me); bm.free(); me.materials.append(m); return obj(me)


def size(n):
    """The ship stands up beside the tower, and keeps going."""
    reset(); sky([(-1, "#0A0E24"), (0, "#FF9A52"), (.10, "#D8607E"), (.30, "#6A3F9C"), (.6, "#27308A"), (1, "#0D1450")], .8, stars=.7); box(3000, 3000, 1, mat("#2A2C4A", .4, coat=.2), (0, 600, -.5)); t = lattice(33); t.location = (7.8, 6, 0); s = ship(); u = lambda f: back(clamp((f - 4) / 40), .5)
    p = empty((-6.6, 4, 0)); s.parent = p; s.location = (0, 20, 3.3); s.rotation_euler = (0, 0, 0); bake(p, n, lambda f: dict(rot=(pi / 2 * u(f), 0, .0 - .55 * smooth((f - 20) / 70)), loc=(-6.6, 4, 0)))
    g = mat("#FFC83D", .4, emit=1.2); hh = lambda f: smooth((f - 56) / 16)
    for z, x0, x1, h0 in ((33, 1.6, 12.4, 56), (40, -11.5, -1.0, 66)): b = box(1, .16, .16, g); bake(b, n, lambda f, z=z, x0=x0, x1=x1, h0=h0: dict(loc=((x0 + x1) / 2, 0, z), scale=((x1 - x0) * max(.001, smooth((f - h0) / 10)), 1, 1)))
    for tx, x, z, h0 in (("330 m", 7.6, 35.0, 58), ("400 m", -6.2, 42.0, 68)): q = text(tx, 2.6, mat("#FFFFFF", .6), (x, 0, z), depth=.02, bevel=0); bake(q, n, lambda f, h0=h0: dict(scale=max(.001, back((f - h0) / 8))))
    for i in range(16): pe = person(h=.17, loc=(-9 + i * 1.25, -4.0 + (i % 3) * .5, 0), rz=i, shirt=BOX[i % 8]); 
    sunlight((1.05, 0, -.7), 2.8, "#FFC08A", .04); area((-40, -50, 40), (0, 4, 18), 60000, 18, "#FFE0B8"); area((44, -20, 30), (0, 4, 20), 42000, 18, "#8FA8FF"); area((0, 40, 60), (0, 4, 22), 50000, 20, "#FFB45E")
    c = camera(27); k = lambda f: smooth(f / 84); fly(c, n, lambda f: (mix(-14, 3, k(f)), mix(-44, -57, k(f)), mix(2.4, 12, k(f))), lambda f: (mix(-2, .4, k(f)), 0, mix(9, 18.6, k(f))), roll=lambda f: mix(.05, -.01, k(f)))


def digger_(n):
    """The bow, a wall of steel, and one small digger."""
    reset(); day(1., (.8, 0, .35)); m = sand(); V = []; NX, NY = 90, 90
    gz = lambda x, y: .10 * math.sin(x * .9) * math.cos(y * .8) + .42 * math.exp(-((x - .55) ** 2 + (y - 2.5) ** 2) / 1.1) + .8 * smooth((y - 2.6) / 3) + .5 * smooth((abs(x) - 6) / 9)
    for j in range(NY + 1):
        for i in range(NX + 1): x, y = (i / NX - .5) * 44, (j / NY - .35) * 44; V.append((x, y, gz(x, y)))
    obj(mesh("ground", V, [(j * (NX + 1) + i, j * (NX + 1) + i + 1, (j + 1) * (NX + 1) + i + 1, (j + 1) * (NX + 1) + i) for j in range(NY) for i in range(NX)], m, True)); s = ship(high=8); s.rotation_euler = (0, 0, pi - .16); s.location = (3.35, 22.6, .35)
    X0, Y0 = -.35, 1.0; e, t, b, k = digger(.62); e.location = (X0, Y0, gz(X0, Y0) + .02); e.rotation_euler = (0, 0, -.55); w = lambda f: f * 2 * pi / 40
    bake(t, n, lambda f: dict(rot=(0, 0, .45 * smooth(.5 + .5 * math.sin(w(f) - 1.2)) - .1))); bake(b, n, lambda f: dict(rot=(-.95 + .28 * math.sin(w(f)), 0, 0))); bake(k, n, lambda f: dict(rot=(-1.45 + .45 * math.sin(w(f) + 1.0), 0, 0)))
    for i, (x, y, r, c_) in enumerate(((-1.35, .55, -.7, "#FF8A3D"), (-1.68, .95, -.9, "#F2B632"))): person(shirt=c_, trouser="#2F3E70", h=.36, loc=(x, y, gz(x, y)), rz=pi + r, arm=(.1, 2.3 if i else .1), look_up=.6)
    rnd = random.Random(3); sd = mat("#D9A868", .95, name="grain"); N = 90; B = [(rnd.uniform(0, n), rnd.gauss(0, .06), rnd.gauss(0, .06), rnd.uniform(.8, 1.4)) for _ in range(N)]
    for (h0, dx, dy, v) in B: o = ball(.020 * v, sd, seg=8); bake(o, n, lambda f, h0=h0, dx=dx, dy=dy, v=v: (lambda q: dict(loc=(.15 + dx + q * dx * 2, 1.75 + dy, .55 + .9 * q * v - 4.9 * q * q), scale=1 if 0 < q < .42 else .001))(((f - h0) % 40) / FPS))
    area((-6, -7, 6), (0, 2, 2), 700, 4, "#FFE8C8"); c = camera(25, 5.6); q = lambda f: smooth(f / n); fly(c, n, lambda f: (mix(-1.5, -2.6, q(f)), mix(-1.5, -4.2, q(f)), mix(.72, .80, q(f))), lambda f: (mix(-.35, .15, q(f)), 2, mix(.50, 1.45, q(f))), focus=lambda f: mix(2.9, 5.6, q(f)), roll=lambda f: mix(-.05, .03, q(f)))


def queue(n):
    """Exactly four hundred ships at anchor."""
    reset(); sky([(-1, "#0A2A44"), (0, "#FFC98F"), (.08, "#FF9E6E"), (.28, "#7A6FC0"), (.7, "#28459A"), (1, "#142A70")], .75); w = water("#12658E", "#0A3E63", .12, .30, loc=(0, 700, 0), size=6000); flow(w, n, (.01, -.012, .004)); rnd = random.Random(5); pr = [ship(20, 3.4, 1.9, q, False, i) for i, q in enumerate(("#1E3A5F", "#8E2F2A", "#22604F", "#3A3F55", "#C06A2B"))]; A, B = 16, 25; assert A * B == 400
    P = [((i - (A - 1) / 2) * 13.5 + rnd.uniform(-2.4, 2.4), j * 31 + (i % 2) * 14 + rnd.uniform(-4, 4), 0) for j in range(B) for i in range(A)]; R = [(0, 0, pi + rnd.uniform(-.16, .16)) for _ in P]; pos = np.array([[(x, y, .10 * math.sin(f * .09 + x)) for x, y, z in P] for f in range(n + 2)], np.float32); rot = np.array([[(.010 * math.sin(f * .08 + i), .018 * math.sin(f * .07 + i * 2), r[2]) for i, r in enumerate(R)] for f in range(n + 2)], np.float32); instances(pos, rot, [rnd.randrange(5) for _ in P], pr)
    sunlight((1.05, 0, -.8), 3.6, "#FFCF9A", .03); c = camera(25); t = lambda f: smooth(f / (n * .95)); g = lambda a, b, f: a * (b / a) ** t(f); fly(c, n, lambda f: (mix(-14, 10, t(f)), -g(34, 190, f), g(9, 215, f)), lambda f: (0, mix(14, 330, t(f) ** 1.5), mix(4, 0, t(f))), roll=lambda f: mix(-.06, .03, t(f)))


def office(n):
    """The approvals desk. A line of people, an empty chair."""
    reset(); desk("#24307A"); w = wood(name="d", rough=.4); y0 = 2.6; box(3.2, 1.2, .12, w, (0, y0, 1.12), bevel=.03); box(3.1, .08, 1.0, w, (0, y0 - .5, .06), z0=0, bevel=.02); [box(.1, 1.1, 1.1, w, (s * 1.5, y0, 0), z0=0) for s in (-1, 1)]
    dk = mat("#1B1F3A", .5); ch = empty((0, y0 + 1.15, 0)); box(1.05, .16, 1.5, dk, (0, .35, 2.05), bevel=.08, parent=ch); box(1.0, .9, .16, dk, (0, 0, 1.0), bevel=.06, parent=ch); capsule(.05, .9, mat("#8A90A8", .3, .8), (0, 0, .1), parent=ch); bake(ch, n, lambda f: dict(rot=(0, 0, .35 * math.sin(f * .05) + 0)))
    b = slabw("APPROVALS", 3.0, .62, "#F2B632", "#2A1600"); b.location = (0, y0 + .5, 4.35); h = 124; s = slabw("ON LEAVE", 2.9, .82, "#E5484D", "#FFFFFF"); bake(s, n, lambda f: dict(loc=(0, y0 - .1, 3.15 + 5 * inn(1 - clamp((f - h + 10) / 10), 2) - .25 * bounce((f - h) / FPS, .14)), rot=(0, .06 * math.exp(-max(0, f - h) / 9) * math.sin(f * .7) * (f > h) - .05, 0), scale=.001 if f < h - 10 else 1)); pp = mat("#FFFFFF", .7); rnd = random.Random(2)
    for i in range(46): q = box(.62, .46, .035, pp if i % 7 else mat("#FFD9A6", .7), (.95 + rnd.uniform(-.05, .05), y0 + rnd.uniform(-.04, .04), 1.20 + i * .037), (0, 0, rnd.uniform(-.25, .25)), .004)
    for i in range(13):
        x, y = (.95 * math.sin(i * .62)) * (1 if i else 0), y0 - 1.75 - i * .98; p = person(m_skin=("#8D5A3B", "#C98F68", "#6E4429")[i % 3], shirt=("#4C7DF0", "#2FB7A3", "#FF8FA8", "#F4F6FF", "#A98BFF", "#FF8A5B")[i % 6], trouser="#2A3A66", tash=i % 3 == 0, h=1.7, arm=(1.15, 1.15)); q = empty(parent=p); box(.36, .02, .48, pp, (0, -.52, 1.02), (.5, 0, 0), .004, parent=q); tp = 3 + i * 1.7
        bake(p, n, lambda f, x=x, y=y, i=i, tp=tp: dict(loc=(x, y + 2.0 * inn(1 - clamp((f - tp) / 12), 2) * -1, .05 * abs(math.sin(f * .3)) * (f < tp + 12)), rot=(0, .035 * math.sin(f * .11 + i), pi + .30 * math.sin(f * .045 + i * 1.7) * (f > 60)), scale=max(.001, 1.0 * back((f - tp) / 10))))
    three(1.4, 0, 2.2); area((0, -14, 9), (0, -5, 1), 1200, 5, "#FFE8D0"); c = camera(29, 5); k = lambda f: smooth((f - 92) / 34)
    fly(c, n, lambda f: (mix(mix(5.2, 3.0, smooth(f / 100)), .9, k(f)), mix(mix(-16.8, -14.6, smooth(f / 100)), -7.6, k(f)), mix(mix(7.4, 6.4, smooth(f / 100)), 4.9, k(f))), lambda f: (mix(.2, 0, k(f)), mix(-3.0, y0, k(f)), mix(1.5, 2.75, k(f))), focus=lambda f: mix(13.5, 9.6, k(f)), roll=lambda f: mix(-.04, .02, smooth(f / n)))


def slabw(t, w, h, col, ink="#FFFFFF"): e = empty(); box(w, .24, h, mat(col, .32, coat=.5), bevel=.08, seg=4, parent=e); text(t, min(h * .60, w / len(t) * 1.42), mat(ink, .5), (0, -.125, 0), depth=.02, bevel=.004, parent=e); return e


def screen(n):
    reset(); desk("#24307A"); e, h = tablet("hub-projects-1600", 5.0, (270, 168, 1100, 700), 1.05); bake(e, n, lambda f: dict(rot=(-.05, 0, mix(.5, 0, smooth((f - 14) / 46)) + .012 * math.sin(f * .05))))
    s = ship(4.6, .9, .42, "#1E3A5F", True, 2, 3); bake(s, n, lambda f: dict(loc=(mix(-6.5, 7.5, smooth(f / 120)), -1.9, .32 + .02 * math.sin(f * .2)), rot=(0, .03 * math.sin(f * .12), -pi / 2)))
    three(1.0, 0, 2.2); k = lambda f: smooth((f - 44) / 46); c = camera(30, 4); fly(c, n, lambda f: (mix(mix(-2.8, -1.4, smooth(f / 50)), 0, k(f)), mix(-12.0, -9.0, k(f)), mix(3.0, 2.2, k(f))), lambda f: (0, 0, mix(1.9, 1.75, k(f))), focus=lambda f: mix(11.4, 8.8, k(f)), roll=lambda f: mix(.04, 0, smooth(f / 50)), shake=.001)


SHOTS = dict(ship=ship_, slide=slide, size=size, digger=digger_, queue=queue, office=office, screen=screen, loop=loop)
