"""Reel 034: two lakh lunchboxes and the marks on their lids."""
import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "r3d"))
from town import *
MORN = [(-1, "#C98B5A"), (0, "#FFD9A0"), (.07, "#FFB877"), (.24, "#F08A7A"), (.5, "#7A78C8"), (1, "#3A4BA8")]


def rows(w=50, l=4000, s=.62): return np.array([((i - (w - 1) / 2) * s, j * s, 0) for j in range(l) for i in range(w)], np.float32)


def street(n, off):
    """Exactly 200,000 lunchboxes: 50 across, 4,000 deep, all on the move."""
    reset(); sky(MORN, .95); box(9000, 9000, 1, mat("#4A4F66", .7), (0, 2000, -.5)); P = rows(); assert len(P) == 200000; rnd = random.Random(4); pr = [merge(dabba(c)) for c in MARK]; o = instances(P[None], np.array([[(0, 0, rnd.uniform(-.5, .5)) for _ in P]], np.float32), [rnd.randrange(6) for _ in P], pr, scale=np.full(len(P), .62, np.float32)); bake(o, n, lambda f: dict(loc=(0, -20 - (f + off) * .055, 0)))
    for s in (-1, 1): box(5, 3000, .5, mat("#8D8FA3", .8), (s * 18.6, 1400, 0), z0=0)
    B = [building(i, 18 + (i * 5) % 7, 15, 30 + (i * 13) % 27) for i in range(8)]; Q, R, K = [], [], []
    for s in (-1, 1):
        y = -14
        while y < 1500: k = rnd.randrange(8); w = 18 + (k * 5) % 7; Q.append((s * 29.6, y + w / 2, 0)); R.append((0, 0, -s * pi / 2 if s > 0 else pi / 2)); K.append(k); y += w + rnd.choice((.4, .4, 5))
    instances(np.array([Q], np.float32), np.array([R], np.float32), K, B)
    for i, (x, y, r) in enumerate(((-5.6, 9, .4), (6.2, 17, -.5), (-1.2, 33, .1), (9.5, 40, -.4), (-10, 46, .5))):
        p = dabbawala(5.2, m_skin=("#8D5A3B", "#6E4429")[i % 2], arm=(2.7, .3) if i % 2 else (.3, 2.6)); bake(p, n, lambda f, x=x, y=y, r=r, i=i: dict(loc=(x, y, .12 * abs(math.sin((f + off) * .16 + i))), rot=(0, .05 * math.sin((f + off) * .16 + i), r)))
    sunlight((.95, .0, .9), 3.6, "#FFD2A0", .03); area((-10, -12, 12), (0, 4, 1), 2600, 6, "#FFE8C8"); area((16, 0, 20), (0, 14, 2), 5000, 10, "#A9B8FF")
    c = camera(25); t = lambda f: smooth((f + off) / 156) if off >= 0 else -smooth(-(f + off) / 90); g = lambda a, b, u: a * (b / a) ** u
    fly(c, n, lambda f: (mix(-3.4, 4.0, max(0, t(f))) + 6 * min(0, t(f)), -6.5 + 3 * min(0, t(f)) + 0, g(3.6, 24, max(0, t(f))) - 1.7 * -min(0, t(f))), lambda f: (0, mix(14, 60, max(0, t(f))), mix(3.6, 1.0, max(0, t(f))) - 1.8 * -min(0, t(f))), roll=lambda f: mix(-.05, .03, max(-1, t(f)) if t(f) > 0 else t(f) * -.8))


def river(n): street(n, 0)
def loop(n): street(n, -n)


def home(n):
    """A kitchen door in the morning. One box changes hands."""
    reset(); sky(MORN, .55); W = mat("#2FA0A0", .85); box(14, .3, 9, mat("#3FB0A8", .85), (0, 2.4, 0), z0=0); fl = box(40, 30, .3, mat("#C9A27A", .8), (0, -8, -.15)); box(30, .32, .5, mat("#1F6F70", .7), (0, 2.38, .25)); dk = mat("#1B1F3A", .5)
    box(2.5, .34, 4.5, mat("#7A3B1E", .6), (1.15, 2.36, 0), z0=0, bevel=.05); box(2.1, .36, 4.2, mat("#FFD9A0", .5, emit=1.4), (1.15, 2.35, 0), z0=.05); box(1.3, .3, .9, mat("#F4EFE2", .6), (-2.4, 2.3, 3.2), bevel=.04); box(1.1, .32, .7, mat("#FFD48A", .5, emit=1.2), (-2.4, 2.28, 3.2))
    for i in range(14): box(.46, .03, .34, mat(("#F2B632", "#E5484D", "#2FA86A")[i % 3], .7), (.03 + i * .172, 2.12 - .02 * (i % 2), 4.72 - .16 * math.sin(i / 13 * pi)), (0, 0, 0), parent=None)
    wm = person(m_skin="#A56E48", shirt="#C2307A", trouser="#C2307A", tash=False, h=2.0, arm=(1.25, 1.25)); bake(wm, n, lambda f: dict(loc=(1.2, 1.35, .05), rot=(0, .02 * math.sin(f * .1), -.75))); ball(.10, mat("#17120F", .6), (0, .17, 1.52), parent=wm); lathe([(.33, .05), (.29, .25), (.23, .55), (.21, .78)], mat("#C2307A", .7), 30, parent=wm); box(.10, .05, .62, mat("#F2B632", .6), (-.06, -.18, 1.02), (0, .5, 0), .01, parent=wm)
    dw = dabbawala(2.05, m_skin="#8D5A3B", arm=(1.25, 1.25)); t0 = 40; bake(dw, n, lambda f: dict(loc=(-.55 - 1.3 * smooth((f - 62) / 30), .6 - .7 * smooth((f - 62) / 30), .05 + .05 * abs(math.sin(f * .3)) * (f > 62)), rot=(0, .03 * math.sin(f * .2), 1.55 + .0 - 1.3 * smooth((f - 60) / 14))))
    d = dabba("#E5484D", .58); bake(d, n, lambda f: (lambda u, v: dict(loc=(mix(mix(.62, .02, u), -1.72, v), mix(mix(.95, .72, u), -.75, v), 1.42 + .28 * math.sin(pi * u) * (u < 1)), rot=(0, 0, .5 + f * .01)))(smooth((f - 22) / 16), smooth((f - 62) / 30)))
    b = bicycle(8); b.scale = (1.55,) * 3; b.location = (-2.75, -.6, 0); b.rotation_euler = (.0, 0, .55); pass
    sunlight((.75, .0, -.7), 2.4, "#FFD2A0", .03); area((-5, -7, 6), (0, 1, 1.6), 700, 3, "#FFE3C0"); area((5, -5, 4), (0, 1, 1.4), 420, 3, "#9FB4FF"); c = camera(37, 4)
    fly(c, n, lambda f: (mix(2.0, -1.0, smooth(f / n)), mix(-8.4, -9.4, smooth(f / n)), mix(2.4, 2.1, f / n)), lambda f: (mix(.35, -.7, smooth(f / n)), 1, 1.55), focus=lambda f: 9.4, roll=lambda f: mix(.04, -.03, f / n))


def lid(n):
    """Looking down on one lid while the marks are painted."""
    reset(); sky([(-1, "#0C1028"), (0, "#3A3F86"), (1, "#FFD9A0")], .9); box(40, 40, 1, mat("#7A4326", .6, bump=(3, .1)), (0, 0, -1.5)); al = mat("#D6DBE6", .26, .92); R_ = 2.5; lathe([(R_ * 1.06, -1), (R_ * 1.06, -.12), (R_ * 1.03, 0), (R_ * .96, .02), (R_ * .93, -.05), (R_ * .88, .03), (1e-3, .07)], al, 96); [box(.5, 1.0, .5, mat("#B9C0D0", .30, .92), (s * (R_ + .25), 0, -.12), bevel=.08) for s in (-1, 1)]
    for i in range(6): d = dabba(MARK[i], 2.6); a = i * pi / 3 + .5; d.location = (math.cos(a) * 6.4, math.sin(a) * 6.4, -2.4)
    def paint(t, size, col, x, y, h, rz=0.):
        m = mat(col, .45, coat=.3); o = text(t, size, m, (x, y, .075), (0, 0, rz), depth=.02, bevel=.008); bake(o, n, lambda f: dict(loc=(x, y, .075 + 2.2 * inn(1 - clamp((f - h + 6) / 6), 2)), scale=.001 if f < h - 6 else 1 + .12 * math.exp(-max(0, f - h) / 3)))
    st = box(2.5, .30, .03, mat("#F2A01E", .45), (0, -1.55, .07), (0, 0, .03), .01); bake(st, n, lambda f: dict(scale=(max(.001, smooth((f - 14) / 10)), 1, 1)))
    paint("E", 1.75, "#D92B33", -1.0, .55, 46, .08); paint("12", 1.35, "#1F4FC4", .95, .72, 66, -.05); paint("3", 1.05, "#1E8A50", .15, -.72, 88, .04)
    area((-6, -5, 8), (0, 0, 0), 1100, 2.4, "#FFE0B8"); area((6, 3, 7), (0, 0, 0), 760, 2.4, "#A9B8FF"); area((0, -8, 3), (0, 0, 0), 300, 3); c = camera(30, 4)
    fly(c, n, lambda f: (mix(-1.6, 1.0, smooth(f / n)), mix(-5.4, -3.6, smooth(f / n)), mix(7.6, 8.8, smooth(f / n))), lambda f: (0, mix(-.4, -.55, f / n), 0), focus=lambda f: mix(9.0, 9.4, f / n), roll=lambda f: mix(-.10, .06, smooth(f / n)))


def train(n):
    """Twelve dabbawalas, one box, and a local train behind them."""
    reset(); sky(MORN, .75); pl = mat("#B7A690", .8); box(120, 9, 1.0, pl, (0, 0, 0), z0=-1.0); box(120, .5, .04, mat("#F2C832", .6), (0, 3.7, .01)); box(120, 30, .2, mat("#5B5148", .9), (0, 20, -1.5)); [box(120, .12, .16, mat("#9AA0B4", .3, .8), (0, 6.4 + s * .9, -1.3)) for s in (-1, 1)]
    B = [building(i, 14, 8, 14 + (i * 7) % 12) for i in range(6)]; instances(np.array([[(-70 + i * 14.4, 34 + (i % 3) * 3, -4) for i in range(11)]], np.float32), np.zeros((1, 11, 3), np.float32), [(i * 5) % 6 for i in range(11)], B)
    tr = empty(); c1, c2 = mat("#7A3FA0", .35, coat=.6), mat("#EFEFF6", .35, coat=.6); gl = mat("#FFE3AE", .4, emit=1.6); dk = mat("#20243C", .5)
    for i in range(9):
        x = (i - 1) * 15.4; box(15, 3.2, 4.2, c2, (x, 6.4, -.7), z0=0, bevel=.18, parent=tr); box(15.04, 3.24, 1.3, c1, (x, 6.4, -.5), z0=0, bevel=.1, parent=tr); box(15.04, 3.24, .3, c1, (x, 6.4, 2.75), z0=0, parent=tr)
        for k in range(9):
            if k % 3 == 1: box(1.35, .1, 2.6, dk, (x - 6.4 + k * 1.6, 4.76, -.35), z0=0, parent=tr); box(1.1, .12, 2.3, gl, (x - 6.4 + k * 1.6, 4.76, -.25), z0=0, parent=tr)
            else: box(1.15, .1, 1.05, gl, (x - 6.4 + k * 1.6, 4.76, 1.25), z0=0, bevel=.03, parent=tr)
    bake(tr, n, lambda f: dict(loc=(mix(8, -58, out(f / 92, 1.35)), 0, .012 * math.sin(f * 1.1))))
    N = 12; X = lambda i: (i - (N - 1) / 2) * 1.02; Y = lambda i: 1.7 - 3.4 * i / (N - 1) if False else .9 * math.sin(i * .55); hop = lambda f: clamp((f - 6) / 74) * (N - 1)
    for i in range(N): p = dabbawala(1.7 + .08 * math.sin(i * 2.1), m_skin=("#8D5A3B", "#6E4429", "#A56E48")[i % 3], shirt=("#F7F4EA", "#F7F4EA", "#EDE6D2")[i % 3], arm=(1.35, 1.35)); bake(p, n, lambda f, i=i: dict(loc=(X(i), Y(i), .10 * math.exp(-((hop(f) - i) / .35) ** 2)), rot=(0, .03 * math.sin(f * .1 + i), .95 * clamp((hop(f) - i) * 1.6, -1, 1) * -1 * (-1))))
    d = dabba("#E5484D", .52)
    def at(f): h = hop(f); i = min(N - 2, int(h)); u = h - i; s = smooth(u); return (mix(X(i), X(i + 1), s), mix(Y(i), Y(i + 1), s) - .62, 1.12 + .42 * math.sin(pi * s))
    bake(d, n, lambda f: dict(loc=at(f), rot=(0, .35 * math.sin(hop(f) * pi * 2) * .5, hop(f) * .8)))
    sunlight((.85, .0, -.6), 3.0, "#FFD2A0", .03); area((-6, -8, 7), (0, 0, 1), 900, 3.5, "#FFE3C0"); area((8, -5, 6), (2, 0, 1), 600, 3, "#A9B8FF"); c = camera(30, 4.5)
    fly(c, n, lambda f: (at(f)[0] * .84 + mix(-1.8, 1.2, f / n), mix(-6.3, -7.6, smooth(f / n)), mix(2.0, 2.5, f / n)), lambda f: (at(f)[0] * .84 + .2, 0, 1.35), focus=lambda f: mix(5.9, 7.1, smooth(f / n)), roll=lambda f: mix(-.04, .04, f / n))


def lunch(n):
    """The right desk, half past twelve."""
    reset(); sky([(-1, "#10142E"), (0, "#26306E"), (1, "#10142E")], .5); room(5.6, 4.0, 7.0, "#3B56A8", "#304788", shelves=False); w = wood(name="desk", rough=.38); box(4.2, 1.7, .14, w, (0, -.2, 1.45), bevel=.03); [box(.14, 1.5, 1.4, w, (s * 1.9, -.2, 0), z0=0) for s in (-1, 1)]; clock((0, 1.94, 5.35), .95, lambda f: 12.2 + .3 * smooth(f / 40), n)
    m = person(m_skin="#A56E48", shirt="#F2B632", trouser="#2A3A66", h=2.0, tash=True); bake(m, n, lambda f: dict(loc=(0, .95, .78 + .06 * bounce((f - 26) / FPS, .2)), rot=(0, .03 * math.sin(f * .15), 0))); 
    d = dabba("#E5484D", 1.25, lid=False); h = 20; lidm = empty(); bake(d, n, lambda f: dict(loc=(0, -.55, 1.52 + 4.5 * inn(1 - clamp(f / h), 2) + .22 * bounce((f - h) / FPS, .12)), scale=1.25 * (1 - .0) if f < 33 else .001))
    al = mat("#D6DBE6", .24, .92)
    for i, (col, x, name) in enumerate((("#F4F1E6", -1.18, "rice"), ("#E9A21E", 0, "dal"), ("#B8432A", 1.18, "curry"))):   # the three tiers slide apart
        b = lathe([(1e-3, 0), (.47, 0), (.50, .03), (.50, .34), (.47, .34), (.46, .26), (1e-3, .27)], al, 40); fo = ball(.45, mat(col, .7, bump=(14, .5)), (0, 0, .24), (1, 1, .34), parent=b); bake(b, n, lambda f, x=x, i=i: (lambda u: dict(loc=(x * u, -.62, 1.52 + (.34 * i) * (1 - u) + .5 * math.sin(pi * u)), scale=1 if f >= 33 else .001))(smooth((f - 33) / 12)))
        pass
    area((-4, -6, 7), (0, 0, 2), 620, 2, "#FFE0B8"); area((4.5, -5, 5), (0, 0, 2), 360, 2, "#9FB4FF"); area((0, -5, 2), (0, 0, 2), 90, 3); lamp((-1.6, -.2, 5.6), 110); c = camera(28, 4)
    fly(c, n, lambda f: (mix(-1.7, .9, smooth(f / n)), mix(-9.2, -8.0, smooth(f / n)), mix(3.6, 3.4, f / n)), lambda f: (0, 0, mix(3.05, 2.9, f / n)), focus=lambda f: mix(8.3, 7.2, smooth(f / n)), roll=lambda f: mix(-.04, .02, f / n))


def prof(n):
    """A lecture hall with a lunchbox on the pedestal."""
    reset(); desk("#3A2418"); box(9.4, .2, 5.4, mat("#7A4B28", .5), (0, 3.0, 4.6), bevel=.06); box(9.0, .22, 5.0, mat("#1F4A3A", .85, bump=(6, .06)), (0, 2.97, 4.6)); ch = mat("#F4F1E6", .9)
    for t, s, z, h in (("THE SECRET", .86, 5.95, 60), ("=", .86, 4.85, 74), ("THE SYSTEM", 1.0, 3.72, 88)): o = text(t, s, ch if t != "THE SYSTEM" else mat("#FFC83D", .8), (0, 2.84, z), depth=.004, bevel=0); bake(o, n, lambda f, h=h: dict(scale=.001 if f < h else (max(.02, smooth((f - h) / 9)), 1, 1)))
    lathe([(1e-3, 0), (.95, 0), (.95, .12), (.75, .2), (.68, 1.0), (.85, 1.12), (.85, 1.22), (1e-3, 1.22)], mat("#EFE9DC", .5), 48, (.95, -.4, 0)); d = dabba("#E5484D", 1.15); bake(d, n, lambda f: dict(loc=(.95, -.4, 1.22), rot=(0, 0, f * .03)))
    p = person(m_skin="#D9A17C", shirt="#25305E", trouser="#1B2140", hair="#D9D9DE", tash=False, h=2.15, arm=(.25, 1.9)); bake(p, n, lambda f: dict(loc=(-1.55, .3, 0), rot=(0, .025 * math.sin(f * .14), .35 + .15 * math.sin(f * .05)))); g = mat("#11131E", .3); [ring(.047, .008, g, (s * .056, -.175, 1.50), (pi / 2, 0, 0), p, 20) for s in (-1, 1)]; box(.06, .02, .28, mat("#E5484D", .5), (0, -.187, 1.10), bevel=.006, parent=p)
    for i in range(7): q = person(m_skin=("#8D5A3B", "#D9A17C", "#6E4429")[i % 3], shirt=("#4C7DF0", "#2FB7A3", "#FF8FA8", "#F2B632")[i % 4], tash=False, h=1.9, rz=pi, loc=((i - 3) * 1.35, -4.3, -1.25)); 
    three(.9, 0, 2.6); area((.95, -2.5, 7), (.95, -.4, 1.6), 420, .8, "#FFE0B0"); area((0, -3, 8), (0, 3, 4.6), 500, 4); c = camera(30, 4)
    fly(c, n, lambda f: (mix(2.4, -.8, smooth(f / n)), mix(-8.6, -11.2, smooth(f / n)), mix(2.3, 3.2, smooth(f / n))), lambda f: (mix(.4, 0, smooth(f / n)), 0, mix(2.1, 3.2, smooth((f - 30) / 60))), focus=lambda f: mix(8.4, 11.4, smooth(f / n)), roll=lambda f: mix(.04, -.02, smooth(f / n)))


def orders(n):
    """Plain boxes roll in. Each one gets its code."""
    reset(); desk("#24307A"); box(40, 2.4, .5, mat("#20243C", .5), (0, 0, .9), bevel=.08); [box(40, .12, .14, mat("#F2B632", .4, .3), (0, s * 1.2, 1.2)) for s in (-1, 1)]; [box(.16, 2.0, .9, mat("#8A90A8", .4, .6), (x, 0, 0), z0=0) for x in range(-12, 13, 4)]
    T, S = 22, 3.0; pos = lambda f: int(f // T) + smooth(((f % T) - 11) / 11); bx = [mat(q, .75) for q in ("#C08A55", "#D29F68", "#B27A47")]; hit = lambda i: i * T + 7
    pr = empty(); box(2.6, 1.9, .5, mat("#E5484D", .35, coat=.5), (0, 0, .25), bevel=.1, parent=pr); capsule(.22, 4, mat("#C9CEDD", .25, .9), (0, 0, .5), parent=pr); bake(pr, n, lambda f: dict(loc=(0, 0, 3.36 + 1.5 * (1 - math.exp(-(((f % T) - 7) / 2.4) ** 2)))))
    for i in range(-2, 8):
        o = empty(); box(2.1, 1.7, 1.9, bx[i % 3], (0, 0, 0), z0=0, bevel=.05, parent=o); box(.32, 1.72, 1.91, mat("#E8D9A8", .5), (0, 0, 0), z0=0, bevel=.03, parent=o); q = plate("?", 1.5, .8, "#C9CEDD", "#7A8098", .62, .06); q.parent = o; q.location = (0, -.88, 1.0); l = plate(f"{1042 + i}", 1.6, .86, "#FFFFFF", "#14161F", .56, .08); l.parent = o; g = plate(("A-3", "B-1", "C-2")[i % 3], .8, .36, MARK[i % 5], "#FFFFFF", .24, .07); g.parent = o
        bake(l, n, lambda f, i=i: dict(loc=(0, -.90, 1.06), scale=max(.001, back((f - hit(i)) / 6)))); bake(g, n, lambda f, i=i: dict(loc=(.35, -.93, .46), scale=max(.001, back((f - hit(i) - 2) / 6)))); bake(o, n, lambda f, i=i: dict(loc=((pos(f) - i) * S, 0, 1.18), scale=(1, 1, 1 - .10 * math.exp(-(((f % T) - 7) / 1.8) ** 2) * (abs(pos(f) - i) < .2))))
    three(1.3, 0, 2.2); c = camera(30, 4); fly(c, n, lambda f: (mix(-3.4, 2.6, smooth(f / n)), mix(-12.4, -10.2, smooth(f / n)), mix(4.2, 3.4, f / n) + .06 * math.exp(-(((f % T) - 8) / 1.5) ** 2)), lambda f: (mix(-.5, .6, smooth(f / n)), 0, 2.55), focus=lambda f: mix(11.6, 9.8, smooth(f / n)), roll=lambda f: mix(-.04, .03, f / n))


def screen(n):
    reset(); desk("#24307A"); e, h = tablet("factory-production-1600", 5.0, (300, 236, 960, 690), 1.05); bake(e, n, lambda f: dict(rot=(-.05, 0, mix(-.5, 0, smooth((f - 14) / 46)) + .012 * math.sin(f * .05))))
    for i, (x, y) in enumerate(((-2.3, -2.4), (2.2, -2.6), (-3.2, -1.2), (3.3, -.9))): d = dabba(MARK[i], .8); bake(d, n, lambda f, x=x, y=y, i=i: dict(loc=(x, y, .16 * bounce((f - 4 - i * 4) / FPS, .15) + 4 * inn(1 - clamp((f + 8 - i * 4) / 12), 2)), rot=(0, 0, i + .2)))
    three(1.0, 0, 2.2); k = lambda f: smooth((f - 44) / 46); c = camera(30, 4); fly(c, n, lambda f: (mix(mix(-2.6, -1.2, smooth(f / 50)), 0, k(f)), mix(-12.0, -9.0, k(f)), mix(3.4, 2.4, k(f))), lambda f: (0, 0, mix(2.1, 2.0, k(f))), focus=lambda f: mix(11.4, 8.8, k(f)), roll=lambda f: mix(-.04, 0, smooth(f / 50)), shake=.001)


SHOTS = dict(river=river, home=home, lid=lid, train=train, lunch=lunch, prof=prof, orders=orders, screen=screen, loop=loop)
