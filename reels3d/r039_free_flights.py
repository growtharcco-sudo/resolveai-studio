"""Reel 039: buy a vacuum cleaner, get two free flights to America."""
import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "r3d"))
from planes import *
SKYB = [(-1, "#8EC7F0"), (0, "#FFF0DA"), (.06, "#CBE7FA"), (.25, "#79BFF2"), (.7, "#2F86DC"), (1, "#1B5BB5")]


def vacuum(k=1., col="#E5484D", lit_=True):
    """An upright vacuum cleaner, 4 tall, facing -Y."""
    e = empty(); e.scale = (k,) * 3; c = mat(col, .22, coat=1.); d = mat("#23262E", .4, coat=.4); s = mat("#D9DFEC", .22, .9); w = mat("#F7F8FC", .3, coat=.8); b = mat("#3A4AA8", .75)
    box(1.75, 1.15, .52, c, (0, -.30, .16), z0=0, bevel=.20, seg=6, parent=e); box(1.80, .16, .16, d, (0, -.86, .16), bevel=.05, parent=e); box(.95, .10, .16, mat("#FFF6DC", .2, emit=4 if lit_ else .5), (0, -.88, .44), bevel=.05, parent=e); [lathe([(1e-3, -.10), (.24, -.10), (.28, 0), (.24, .10), (1e-3, .10)], d, 28, (x, y, .26), (0, pi / 2, 0), parent=e) for x in (-.82, .82) for y in (.12,)]; ball(.40, w, (0, .10, .70), (1.1, .9, .75), parent=e)
    h = empty((0, .16, .72), (.20, 0, 0), parent=e); lathe([(1e-3, 0), (.42, 0), (.58, .22), (.66, .8), (.62, 1.5), (.44, 1.9), (.20, 2.02), (1e-3, 2.02)], b, 48, (0, 0, .05), scale=(1, .8, 1), parent=h); lathe([(.60, 0), (.69, .04), (.69, .20), (.60, .24)], c, 48, (0, 0, .30), scale=(1, .82, 1), parent=h); lathe([(.45, 0), (.53, .05), (.40, .24), (.12, .30), (1e-3, .30)], c, 48, (0, 0, 1.86), scale=(1, .82, 1), parent=h); box(.5, .06, .34, w, (0, -.53, 1.12), bevel=.05, parent=h)
    capsule(.075, 1.35, s, (0, 0, 2.05), parent=h); capsule(.10, .42, d, (0, -.05, 3.30), (.5, 0, 0), parent=h); box(.20, .24, .20, c, (0, 0, 3.24), bevel=.05, parent=h); return e


def tag(t, w=2.0, col="#FFC83D"):
    e = empty(); p = plate(t, w, .95, col, "#14161F", .66, .10); p.parent = e; p.location = (0, 0, -.9); capsule(.018, .55, mat("#14161F", .5), (0, 0, -.45), parent=e); return e


def news_tex():
    from PIL import Image, ImageDraw, ImageFont
    p = os.path.join(TMP, "news39.png"); W, H = 1300, 1700; im = Image.new("RGB", (W, H), "#EFE8D6"); d = ImageDraw.Draw(im); F = lambda s: ImageFont.truetype(FONT, s); k = "#26221C"; d.text((W / 2, 90), "THE DAILY NEWS", font=F(110), fill=k, anchor="mm"); d.line([(50, 160), (W - 50, 160)], fill=k, width=8); d.text((60, 200), "1992", font=F(56), fill=k, anchor="lm"); d.text((W - 60, 200), "Business", font=F(56), fill=k, anchor="rm"); d.line([(50, 240), (W - 50, 240)], fill=k, width=5)
    for i, t in enumerate(("BUY A", "VACUUM,", "FLY FREE")): d.text((W / 2, 370 + i * 200), t, font=F(215), fill=k, anchor="mm")
    r = random.Random(2)
    for c in range(3):
        for i in range(24): d.rounded_rectangle([60 + c * 400, 920 + i * 31, 60 + c * 400 + r.randint(300, 370), 934 + i * 31], 6, fill="#A9A08C")
    im.save(p); return p


def show(n, off):
    """The offer: a vacuum cleaner on a cloud, and two airliners circling it."""
    reset(); sky(SKYB, .95); g = lambda f: f + off; cloudsea(n, .16, off, z=-5.5, rows=11, cols=11, y0=-28, dy=13, seed=11, col="#FFFFFF"); cloud((0, .7, -1.75), 2.6, 5); cloud((-2.6, 2.0, -1.9), 2.0, 8); cloud((2.8, 1.8, -2.0), 2.1, 9)
    v = vacuum(1.12); bake(v, n, lambda f: dict(loc=(0, 0, .30 + .06 * math.sin(g(f) * .09)), rot=(0, 0, .42 * math.sin(g(f) * .033 + .5)))); t = tag("£100", 2.0); bake(t, n, lambda f: dict(loc=(1.45, -.9, 3.35 + .06 * math.sin(g(f) * .09)), rot=(0, .16 * math.sin(g(f) * .10), -.1)))
    TR = []
    for q, col in ((0, "#2E7BE0"), (pi, "#F2A01E")):
        j = jet(.46, col); w = .050
        def P(t, q=q): a = w * t + q + .6; return (3.7 * math.sin(a), 2.8 * math.cos(a) + .5, 3.75 - 1.75 * math.cos(a))
        def R(f, q=q, P=P): a, b = Vector(P(g(f) - .5)), Vector(P(g(f) + .5)); v_ = (b - a).normalized(); return dict(loc=P(g(f)), rot=(-math.asin(v_.z), .55, math.atan2(v_.x, -v_.y)))
        bake(j, n, R); TR.append(P)
    w_ = mat("#FFFFFF", .9, emit=.35); pr = [ball(.10, w_, seg=10)]; N = 44; pos = np.array([[TR[i % 2](g(f) - 5 - (i // 2) * .9) for i in range(2 * N)] for f in range(n + 2)], np.float32); instances(pos, np.zeros_like(pos), [0] * (2 * N), pr, scale=np.array([[1.15 * (1 - (i // 2) / N) for i in range(2 * N)]] * (n + 2), np.float32))
    if off == 0:
        e = empty(); box(5.2, .10, 6.8, mat("#EFE8D6", .9), z0=0, bevel=.02, parent=e); picture(news_tex(), 5.18, 6.77, (0, -.056, 3.4), .15, e, .9); h = 112; bake(e, n, lambda f: dict(loc=(0, -5.6, .35 + 12 * inn(1 - clamp((f - h + 16) / 16), 1.7) + .25 * bounce((f - h) / FPS, .15)), rot=(-.06 + .05 * bounce((f - h) / FPS, .12), .06 * (1 - clamp((f - h + 16) / 16)), .05), scale=.001 if f < h - 16 else .74))
    sunlight((.75, .0, .6), 3.6, "#FFF0D8", .02); area((-6, -9, 7), (0, 0, 2), 1100, 4, "#FFF6EA"); area((7, -3, 5), (0, 0, 2), 600, 3, "#BFE0FF"); c = camera(28, 7); u = lambda f: g(f) / 100; k = lambda f: smooth((g(f) - 98) / 24)
    fly(c, n, lambda f: (mix(mix(-1.8, 1.3, smooth(u(f)) if g(f) > 0 else u(f) * .2), .3, k(f)), mix(-10.6 + .006 * g(f), -13.2 + .012 * (g(f) - 110), k(f)), mix(1.7 + .008 * g(f), 3.2, k(f))), lambda f: (0, 0, mix(2.45, 2.75, k(f))), focus=lambda f: mix(10.6, 10.6, k(f)), roll=lambda f: mix(-.04, .02, clamp(u(f))), shake=.003)


def fly_(n): show(n, 0)
def loop(n): show(n, -n)


def scale(n):
    """A balance: one vacuum cleaner against two flights."""
    reset(); desk("#24307A"); gd = mat("#F2C14A", .2, .95); lathe([(1e-3, 0), (1.5, 0), (1.55, .12), (1.3, .3), (.3, .5), (.16, 1.0), (.13, 5.0), (.22, 5.2), (1e-3, 5.3)], gd, 64, (0, .8, 0)); A = lambda f: mix(-.22, 0, 0) * (1 - smooth((f - 52) / 1)) if f < 58 else -.22 + .50 * out((f - 58) / 9) + .10 * bounce((f - 66) / FPS, .2)
    bm = empty((0, .8, 5.25)); capsule(.09, 4.9, gd, (-2.45, 0, 0), (0, pi / 2, 0), parent=bm); ball(.22, gd, parent=bm); bake(bm, n, lambda f: dict(rot=(0, A(f), 0)))
    def pan(s):
        e = empty(); lathe([(1e-3, -.02), (.9, .02), (1.25, .16), (1.28, .22), (1.2, .2), (.88, .08), (1e-3, .05)], gd, 64, (0, 0, -2.75), parent=e)
        for q in range(3): a = q * 2.094 + .5; v = Vector((1.22 * math.cos(a), 1.22 * math.sin(a), -2.55)); o = capsule(.018, v.length, gd, (0, 0, 0), parent=e); o.rotation_euler = v.to_track_quat("Z", "Y").to_euler()
        bake(e, n, lambda f: dict(loc=(s * 2.45 * math.cos(A(f)), .8, 5.25 - s * 2.45 * math.sin(A(f))), rot=(0, .03 * math.sin(f * .2 + s) + .08 * bounce((f - 60) / FPS, .2) * (f > 60), 0))); return e
    L, R = pan(-1), pan(1); v = vacuum(.50); v.parent = L; v.location = (0, 0, -2.66); v.rotation_euler = (0, 0, .35)
    for i, (c, h) in enumerate((("#2E7BE0", 48), ("#F2A01E", 55))): j = jet(.27, c); j.parent = R; bake(j, n, lambda f, i=i, h=h: dict(loc=(mix(4.5, -.05 + .1 * i, out((f - h + 16) / 16, 2)), -.1 + .2 * i, mix(3.2, -2.42 + .55 * i, out((f - h + 16) / 16, 2))), rot=(0, 0, 1.2 - 2.0 * i * .5), scale=.27 if f > h - 16 else .001))
    for t, x, z, h, c in (("£100", -1.35, 6.35, 26, "#F4F6FF"), ("£600", 1.35, 6.35, 66, "#FFC21A")): p = plate(t, 2.1, .95, c, "#14161F" if c != "#FF2E3A" else "#FFFFFF", .66); bake(p, n, lambda f, x=x, z=z, h=h: dict(loc=(x, -1.6, z), rot=(.24, 0, 0), scale=max(.001, back((f - h) / 8)) * (1 + .1 * math.exp(-max(0, f - h - 8) / 6))))
    three(1.35, 0, 3.4); area((0, -7, 6), (0, 0, 3.4), 340, 3); c = camera(30, 5); fly(c, n, lambda f: (mix(-2.4, 1.2, smooth(f / n)), mix(-11.2, -10.4, smooth(f / n)), mix(4.4, 3.6, smooth(f / n))), lambda f: (0, 0, 3.25), focus=lambda f: 11.2, roll=lambda f: mix(-.04, .02, f / n), shake=.001)


def crowd(n):
    """Everybody walks home with a vacuum cleaner."""
    reset(); sky([(-1, "#C98A5A"), (0, "#FFE0B0"), (.2, "#9CD0F2"), (1, "#4A9BE0")], .9); box(260, 300, 1, mat("#9BA3B8", .85), (0, 90, -.5)); [box(13, 300, .3, mat("#D5D9E4", .85), (s * 14.5, 90, 0)) for s in (-1, 1)]; [building(i, 13, 12, 18 + (i * 7) % 12).__setattr__("location", (s * 23, 6 + i * 13.5, 0)) for i in range(8) for s in (-1, 1)]; r = random.Random(4); pr = []; vc = ("#E5484D", "#2FB7A3", "#8E4FD0", "#F2A01E")
    for i in range(8): p = person(m_skin=("#E0AE8C", "#C98F68", "#8D5A3B", "#D9A17C")[i % 4], shirt=("#2E7BE0", "#E5484D", "#2FA86A", "#F2A01E", "#8E4FD0", "#F7F8FC", "#FF8FA8", "#2FB7A3")[i], trouser="#2A3A66", tash=i % 3 == 0, arm=(2.75, 2.75)); v = vacuum(.36, vc[i % 4], False); v.parent = p; v.location = (0, -.12, 1.78); v.rotation_euler = (0, pi / 2 * (1 if i % 2 else -1), 0) if i % 3 else (0, 0, .2); v.location = (-.55 if i % 2 else .55, -.10, 2.05) if i % 3 else (0, -.12, 1.85); pr.append(merge(p))
    P = [((c - 6.5) * 1.35 + r.uniform(-.25, .25), row * 1.75 + r.uniform(-.3, .3), r.randrange(8), r.uniform(0, 6.28)) for row in range(84) for c in range(14)]; v = -.045; pos = np.array([[(x, y - 3 + v * f, .09 * abs(math.sin(f * .24 + q))) for x, y, k, q in P] for f in range(n + 2)], np.float32); rot = np.array([[(0, .05 * math.sin(f * .24 + q), .08 * math.sin(q * 3)) for x, y, k, q in P] for f in range(n + 2)], np.float32); instances(pos, rot, [q[2] for q in P], pr)
    sunlight((.75, .0, .45), 3.4, "#FFE9C4", .02); area((-6, -12, 8), (0, 0, 2), 1500, 4, "#FFF1D8"); c = camera(27, 9); k = lambda f: smooth((f - 82) / 56); fly(c, n, lambda f: (mix(mix(-2.0, 1.0, f / 90), 0, k(f)), mix(-9.4, -13, k(f)), mix(mix(1.5, 2.2, f / 90), 13.5, k(f))), lambda f: (0, mix(3, 26, k(f)), mix(2.2, 0, k(f))), focus=lambda f: mix(8.5, 34, k(f)), roll=lambda f: mix(-.04, .02, f / n), shake=.003)


def notes_into(n, N, src, dst, life=34, seed=3, spread=(2.6, .6, 2.6)):
    p = os.path.join(TMP, "note2.png"); note_texture(p); r = random.Random(seed); S = [(r.uniform(0, life), [r.uniform(-1, 1) for _ in range(3)], [r.uniform(-3, 3) for _ in range(3)], [r.uniform(-.2, .2) for _ in range(3)], r.uniform(0, 6.28)) for _ in range(N)]; pos = np.zeros((n + 2, N, 3), np.float32); rot = np.zeros_like(pos); sc = np.zeros((n + 2, N), np.float32)
    for f in range(n + 2):
        for i, (b, a, q, w, h) in enumerate(S):
            t = ((f + b) % life) / life; e = inn(t, 2.2); d = dst(f); R = 1.5 * math.sin(pi * t) * (1 - t); pos[f, i] = [mix(src[j] + a[j] * spread[j], d[j], e) + (R * math.cos(h + 7 * t), 0, R * math.sin(h + 7 * t))[j] for j in range(3)]; rot[f, i] = [u + v * f for u, v in zip(q, w)]; sc[f, i] = min(1, t * 8) * mix(1, .35, inn(t, 5))
    return instances(pos, rot, [0] * N, [obj(mesh("note", cube_v(.66, .012, .29), CUBE_F, imat(p, .7), uv=[(0, 0), (0, 1), (1, 1), (1, 0), (0, 0), (1, 0), (1, 1), (0, 1)] + [(0, 0), (1, 0), (1, 1), (0, 1)] * 4))], scale=sc)


def suck(n):
    """The vacuum cleaner turns round and eats the company's money."""
    reset(); sky([(-1, "#1B1440"), (0, "#B3477A"), (.1, "#7A3C8E"), (.4, "#2F2870"), (1, "#120F33")], .8); box(160, 120, 1, mat("#4A4470", .6, coat=.2), (0, 30, -.5)); B = empty((2.3, 6.5, 0)); w = mat("#D9DDEB", .6); g = mat("#FFD98A", .3, emit=1.6); gk = mat("#26305A", .2, coat=.6); box(5.6, 5, 9.6, w, z0=0, bevel=.12, parent=B); [box(.86, .12, 1.0, g if (i * 3 + j) % 4 else gk, (-1.8 + i * 1.2, -2.5, 1.7 + j * 1.5), bevel=.03, parent=B) for i in range(4) for j in range(5)]; box(6.0, 5.4, .4, mat("#8E97B5", .5), (0, 0, 9.7), bevel=.08, parent=B); s = box(4.6, .3, 1.0, mat("#E5484D", .4), (0, -2.5, 9.0), bevel=.06, parent=B); text("COMPANY", .66, mat("#FFFFFF", .4, emit=.8), (0, -2.68, 9.0), depth=.03, parent=B); bake(B, n, lambda f: dict(loc=(2.3 + .05 * math.sin(f * 1.9), 6.5, 0), rot=(0, -.05 * smooth(f / 40) + .012 * math.sin(f * 1.7), -.12), scale=(1 - .10 * smooth(f / n), 1, 1 - .12 * smooth(f / n) + .012 * math.sin(f * 1.3))))
    V = vacuum(1.25, "#E5484D"); bake(V, n, lambda f: dict(loc=(-1.35 + .02 * math.sin(f * 2.2), .2, .03 * abs(math.sin(f * 1.7))), rot=(.02 * math.sin(f * 1.5), 0, pi - .85), scale=(1.25 * (1 + .05 * math.sin(f * .5)), 1.25, 1.25 * (1 + .03 * math.sin(f * .5 + 1))))); notes_into(n, 520, (2.2, 3.8, 5.0), lambda f: (-.55, .95, .35)); coin = coin_mesh(.26, .07); r = random.Random(7); N = 120; S = [(r.uniform(0, 30), r.uniform(0, 4.6), r.uniform(1.5, 4.5), r.uniform(-.3, .3)) for _ in range(N)]; ps = np.array([[((lambda t: (mix(x, -.5, inn(t, 1.8)), mix(y, .95, inn(t, 1.8)), .05 + .5 * abs(math.sin(t * 9)) * (1 - t)))(((f + b) % 30) / 30)) for b, x, y, w_ in S] for f in range(n + 2)], np.float32); rs = np.array([[(f * w_, f * .25, 0) for b, x, y, w_ in S] for f in range(n + 2)], np.float32); instances(ps, rs, [0] * N, [coin])
    area((-7, -7, 9), (0, 2, 3), 1700, 3.5, "#FFD9E8"); area((7, -5, 7), (1, 3, 4), 1200, 3, "#9FA9FF"); area((0, -8, 4), (0, 0, 2), 500, 3, "#FFFFFF"); c = camera(27, 7); fly(c, n, lambda f: (mix(-3.4, -.6, smooth(f / n)), mix(-8.6, -11.4, smooth(f / n)), mix(1.7, 3.6, smooth(f / n))), lambda f: (mix(-.4, .5, smooth(f / n)), 2, mix(2.8, 3.7, smooth(f / n))), focus=lambda f: mix(9.2, 12.5, f / n), roll=lambda f: mix(-.06, .03, f / n), shake=.006)


def counter():
    reset(); sky([(-1, "#5A2A12"), (0, "#C2571F"), (1, "#5A2A12")], .6); box(60, 50, 1, mat("#7A3B22", .5, coat=.2), (0, 6, -.5)); box(60, .4, 24, mat("#D9642A", .85), (0, 5.5, 0), z0=-1); wd = wood("#4A2413", "#7E4726", "#A66A3C", .3, name="ctr"); box(6.4, 2.0, 1.5, wd, (0, 1.0, 0), z0=0, bevel=.06); box(6.8, 2.3, .16, mat("#F7EBD3", .3, coat=.6), (0, 1.0, 1.58), bevel=.04)
    cols = ("#E5484D", "#FFC83D", "#35C978", "#FF8FA8", "#58C8FF"); [obj(mesh("flag", [(-.42, 0, 0), (.42, 0, 0), (0, 0, -.8)], [(0, 1, 2)], mat(cols[i % 5], .7)), ((i - 6) * .92, 3.6, 8.3 - 1.1 * (1 - ((i - 6) / 6) ** 2))) for i in range(13)]; lp = [ball(.10, mat(cols[(i + 2) % 5], .3, emit=5), ((i - 7) * .8, 3.4, 7.2 - .7 * (1 - ((i - 7) / 7) ** 2)), seg=12) for i in range(15)]


def gift(k=1.):
    e = empty(); e.scale = (k,) * 3; box(1.5, 1.5, 1.5, mat("#3A4AA8", .5), z0=0, bevel=.06, parent=e); g = mat("#F2C14A", .3, .6); box(1.53, .30, 1.53, g, (0, 0, -.01), z0=0, parent=e, bevel=.02); box(.30, 1.53, 1.53, g, (0, 0, -.01), z0=0, parent=e, bevel=.02); [ring(.26, .07, g, (s * .24, 0, 1.72), (pi / 2, 0, s * .4), e) for s in (-1, 1)]; ball(.12, g, (0, 0, 1.58), parent=e); return e


def shop(n):
    """Buy at 850, sell at 1,000."""
    assert 1000 - 850 == 150; counter(); g = gift(1.05); bake(g, n, lambda f: dict(loc=(0, .9, 1.66 + 5 * inn(1 - clamp((f - 6) / 12), 2) + .15 * bounce((f - 18) / FPS, .13)), rot=(0, 0, .5 + .010 * f)))
    for t, x, z, h, c, k in (("BUY ₹850", -1.45, 4.35, 60, "#F4F6FF", "#14161F"), ("SELL ₹1,000", 1.25, 5.45, 93, "#35C978", "#FFFFFF")): p = plate(t, 3.0 if x < 0 else 3.5, .92, c, k, .52); bake(p, n, lambda f, x=x, z=z, h=h: dict(loc=(x, -.2, z + .05 * math.sin(f * .12 + x)), rot=(0, 0, .06 * math.sin(f * .1)), scale=max(.001, back((f - h) / 8))))
    s = person(m_skin="#8D5A3B", shirt="#2FB7A3", trouser="#2A3A66", h=2.0, arm=(.3, 2.4)); bake(s, n, lambda f: dict(loc=(2.3, 2.7, .5 + .06 * abs(math.sin(f * .2))), rot=(0, .03 * math.sin(f * .15), -.2)))
    area((-6, -8, 9), (0, 1, 3), 1500, 3, "#FFE6C4"); area((7, -4, 6), (0, 1, 3), 700, 2.5, "#FFB45E"); area((0, -8, 4), (0, 1, 3), 300, 3); c = camera(30, 5); fly(c, n, lambda f: (mix(-2.6, 1.0, smooth(f / n)), mix(-9.6, -10.6, smooth(f / n)), mix(3.0, 4.0, smooth(f / n))), lambda f: (0, .6, mix(3.0, 3.7, smooth(f / 90))), focus=lambda f: 10.8, roll=lambda f: mix(-.04, .02, f / n))


def loss(n):
    """20% off. Every box that leaves takes money with it."""
    assert 1000 * 80 // 100 == 800 and 850 - 800 == 50; counter(); st = empty(); ang = 22; V = [((1.5 if i % 2 == 0 else 1.22) * math.cos(i * pi / ang), 0, (1.5 if i % 2 == 0 else 1.22) * math.sin(i * pi / ang)) for i in range(2 * ang)]; o = obj(mesh("star", V + [(x, .2, z) for x, _, z in V], [tuple(range(2 * ang))[::-1], tuple(range(2 * ang, 4 * ang))] + [(i, (i + 1) % (2 * ang), (i + 1) % (2 * ang) + 2 * ang, i + 2 * ang) for i in range(2 * ang)], mat("#FF2E3A", .3, coat=.6)), parent=st); wt = mat("#FFFFFF", .4, emit=.3); text("20%", 1.05, wt, (0, -.03, .28), depth=.05, parent=st); text("OFF", .72, wt, (0, -.03, -.55), depth=.05, parent=st); bake(st, n, lambda f: dict(loc=(0, .3, 5.6), rot=(0, .06 * math.sin(f * .15), .0), scale=max(.001, mix(2.6, 1, inn(clamp(f / 8), 2)) * (1 + .10 * bounce((f - 8) / FPS, .12))) if f > 0 else .001))
    for i in range(9):
        g = gift(.72); h = 14 + i * 8; bake(g, n, lambda f, i=i, h=h: (lambda t: dict(loc=(mix(-.6, 5.6, t), mix(.9, -2.6, t), 1.66 + 2.0 * math.sin(pi * min(1, t * 1.15)) - 1.2 * t), rot=(0, 0, t * 5), scale=.001 if f < h - 7 or t >= 1 else .72 * back((f - h + 7) / 7)))(clamp((f - h) / 26)))
    pr = [coin_mesh(.34, .09)]; r = random.Random(3); K = 34; S = [(j, r.uniform(-.04, .04)) for j in range(K)]; lv = [clamp((f - 12) / 66) for f in range(n + 2)]
    def cp(f, j, d):
        out_ = 12 + (K - 1 - j) * 1.95; t = max(0, f - out_); return (-2.15 + d - .09 * min(t, 30), .4 - .10 * min(t, 30), max(-1.5 if t > 30 else .05, 1.67 + j * .092 + (.10 * t - .014 * t * t if t else 0)))
    pos = np.array([[cp(f, j, d) for j, d in S] for f in range(n + 2)], np.float32); rot = np.array([[(.35 * max(0, f - 12 - (K - 1 - j) * 1.95), .2 * max(0, f - 12 - (K - 1 - j) * 1.95), 0) for j, d in S] for f in range(n + 2)], np.float32); instances(pos, rot, [0] * K, pr)
    p = plate("-₹50 EACH", 3.5, .98, "#14161F", "#FF6B6B", .60); bake(p, n, lambda f: dict(loc=(.5, -1.4, 2.95 + .05 * math.sin(f * .3)), rot=(0, .03 * math.sin(f * .5), 0), scale=max(.001, back((f - 50) / 8) * (1 + .05 * max(0, math.sin((f - 58) * .6)) * (f > 58))))); s = person(m_skin="#8D5A3B", shirt="#2FB7A3", trouser="#2A3A66", h=2.0, arm=(2.9, 2.9), look_up=.1); bake(s, n, lambda f: dict(loc=(2.3, 2.7, .5 + .05 * abs(math.sin(f * .5))), rot=(0, .08 * math.sin(f * .5), -.2)))
    area((-6, -8, 9), (0, 1, 3), 1500, 3, "#FFE6C4"); area((7, -4, 6), (0, 1, 3), 700, 2.5, "#FFB45E"); area((0, -8, 4), (0, 1, 3), 300, 3); c = camera(30, 5); fly(c, n, lambda f: (mix(1.6, -1.2, smooth(f / n)), mix(-9.4, -10.6, smooth(f / n)), mix(4.2, 3.6, smooth(f / n))), lambda f: (0, .6, mix(4.4, 3.7, smooth(f / 50))), focus=lambda f: 10.6, roll=lambda f: mix(.05, -.02, f / n), shake=.003)


def screen(n):
    reset(); desk("#24307A"); e, h = tablet("trading-inventory-1600", 5.0, (1085, 274, 1564, 625), 1.05); bake(e, n, lambda f: dict(rot=(-.05, 0, mix(.5, 0, smooth((f - 10) / 46)) + .012 * math.sin(f * .05))))
    for i, (t, a, c, k) in enumerate((("COST", -1.75, "#F4F6FF", "#14161F"), ("PRICE", 0, "#35C978", "#FFFFFF"), ("OFFER", 1.75, "#FF2E3A", "#FFFFFF"))): p = plate(t, 1.65, .66, c, k, .38); h0 = 2 + i * 7; bake(p, n, lambda f, a=a, h0=h0: (lambda k_: dict(loc=(mix(a, 0, k_), mix(-3.0, -.3, k_), mix(4.7, 2.0, k_)), rot=(0, 0, k_ * a * .4), scale=max(.001, 1 - k_) * back(max(0, f - i) / 7)))(inn(clamp((f - 24 - h0) / 24), 2)))
    three(1.0, 0, 2.2); k = lambda f: smooth((f - 50) / 42); c = camera(30, 4); fly(c, n, lambda f: (mix(mix(2.6, 1.2, smooth(f / 50)), 0, k(f)), mix(-12.4, -9.0, k(f)), mix(3.4, 2.3, k(f))), lambda f: (0, 0, mix(2.4, 1.85, k(f))), focus=lambda f: mix(11.6, 8.8, k(f)), roll=lambda f: mix(.04, 0, smooth(f / 50)), shake=.001)


SHOTS = dict(fly=fly_, scale=scale, crowd=crowd, suck=suck, shop=shop, loss=loss, screen=screen, loop=loop)
