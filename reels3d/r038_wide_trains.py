"""Reel 038: 341 trains, a few centimetres too wide."""
import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "r3d"))
from rail import *
STOP = 25


def folk(P, look=0., seed=2):
    r = random.Random(seed); out_ = []
    for i, (x, y, z, rz) in enumerate(P): p = person(m_skin=("#E0AE8C", "#8D5A3B", "#C98F68")[i % 3], shirt=("#E5484D", "#2FA86A", "#F2A01E", "#8E4FD0", "#FF8FA8", "#2FB7A3")[i % 6], trouser="#2A3A66", tash=i % 3 == 0, arm=(r.choice((.2, 2.4)), r.choice((.2, .2, 2.5))), look_up=look); p.location = (x, y, z); p.rotation_euler = (0, 0, rz); out_.append(p)
    return out_


def station(n, off):
    """The train squeezes in and gets stuck. Then the camera rises: 341 of them."""
    reset(); sky(SKY, .9); g = lambda f: f + off; box(700, 700, .5, mat("#7FB35A", .95), (0, 250, -1.0)); track(-40, 330); slab(-1, y0=-30, y1=26); slab(1, y0=-30, y1=26); canopy(-1); canopy(1); house((-13.5, 12, .9), 1.05); box(10, 40, 2, mat("#B7A88F", .9), (-13, 6, -.95), z0=0)
    Y = lambda t: (.66 * (STOP - t) ** 1.05 if t < STOP else 0) - 1.0 - (.5 * (1 - math.exp(-(t - STOP) / 6)) if t > STOP else 0); T = train(18, GAP + .62); bake(T, n, lambda f: dict(loc=(.03 * math.sin(g(f) * 2.3) * (STOP - 6 < g(f) < STOP + 26), Y(g(f)), .05 * abs(math.sin(g(f) * 1.9)) * (STOP - 6 < g(f) < STOP + 22)), rot=(0, .012 * math.sin(g(f) * 1.5) * (STOP - 6 < g(f) < STOP + 26), 0)))
    st = mat("#B09F84", .9)
    rn = random.Random(2)
    for s in (-1, 1):
        for i in range(16):
            y0 = -1.2 + i * .75; h0 = STOP - 8 + rn.uniform(0, 10); a = [rn.uniform(-.25, .5), rn.uniform(-.2, .2), rn.uniform(.1, .5)]; b = box(.62, .7, .34, st, bevel=.05); bake(b, n, lambda f, s=s, y0=y0, h0=h0, a=a: (lambda k: dict(loc=(s * (GAP / 2 + .32 + .30 * k), y0, 1.06 + .34 * k * a[2] * 2), rot=(a[1] * k, -s * (.35 + a[0]) * k, a[1] * k)))(out((g(f) - h0) / 7)))
        N = 70; S = [(rn.uniform(-3, 8), rn.uniform(STOP - 6, STOP + 16), rn.uniform(.02, .10), rn.uniform(-.06, .05), rn.uniform(.06, .22), rn.uniform(-.4, .4)) for _ in range(N)]; ps = np.array([[(s * (GAP / 2 + .1 + vx * max(0, g(f) - h)), y + vy * max(0, g(f) - h), max(1.12, 1.1 + vz * (g(f) - h) - .011 * (g(f) - h) ** 2) if g(f) > h else -5) for y, h, vx, vy, vz, w in S] for f in range(n + 2)], np.float32); rs = np.array([[(w * g(f), w * f, 0) for *_, w in S] for f in range(n + 2)], np.float32); instances(ps, rs, [0] * N, [box(.17, .13, .12, st, bevel=.02)])
    sparks(n, 420, lambda t, s: (s * (GAP / 2 + .06), random.Random(int(t * 97) + s).uniform(-1.5, 6), 1.25), lambda t: STOP - 9 < t + off < STOP + 20, v=(.10, .08, .17)); folk([(-2.6, -4.2, 1.17, .9), (-3.6, -2.2, 1.17, 1.2), (2.7, -4.6, 1.17, -.8), (3.7, -1.6, 1.17, -1.2), (-4.3, -5.6, 1.17, .5), (4.4, -5.4, 1.17, -.5)])
    C = [(c * 5.4 * s, 62 + r * 24) for r in range(10) for c in range(1, 18) for s in (-1, 1)]; assert len(C) + 1 == 341; pr = [merge(train(19, 3.3, q, eyes=False)) for q in ("#1F6FE0", "#1FA5A0", "#E0503A")]; pos = np.array([[(x, y, 0) for x, y in C]] * 2, np.float32); instances(pos, np.zeros_like(pos), [(i // 34) % 3 for i in range(len(C))], pr); box(200, 260, .3, mat("#8B7F72", .95), (0, 180, -.6))
    sunlight((.72, .0, .55), 3.6, "#FFEBCB", .02); area((-6, -12, 8), (0, 0, 2), 1500, 4, "#FFF1D8"); area((6, -10, 4), (0, 0, 2), 500, 3, "#CFE0FF"); c = camera(26, 9); k = lambda f: smooth((g(f) - 62) / 66)
    fly(c, n, lambda f: (mix(1.9 - .010 * g(f), -4, k(f)), mix(-10.4 + .012 * g(f), -34, k(f)), mix(2.5, 47, k(f))), lambda f: (0, mix(0, 72, k(f)), mix(2.35, 0, k(f))), focus=lambda f: mix(10, 80, k(f)), roll=lambda f: mix(-.05, .02, clamp(g(f) / 80)), shake=.006)


def crash(n): station(n, 0)
def loop(n): station(n, -n)


def gap(n):
    """Close on the overlap: a few centimetres."""
    reset(); sky(SKY, .8); track(-20, 40); slab(-1, y0=-9, y1=30); slab(1, y0=-9, y1=30); box(80, 60, .5, mat("#7FB35A", .95), (0, 60, -1)); W = GAP + .5; T = train(18, W); bake(T, n, lambda f: dict(loc=(0, mix(3.2, .25, out(f / 26)), 0)))
    rd = lit("over", lambda f: ("#FF2230", round(.7 + .5 * math.sin(f * .45), 2)), n, 4.); q = [box((W - GAP) / 2 + .03, 1.7, 1.5, rd, (0, 0, 0), z0=0, bevel=.02) for s in (-1, 1)]; [bake(o, n, lambda f, s=s: dict(loc=(s * (GAP / 2 + (W - GAP) / 4 + .015), .85, 1.14), scale=(1, 1, max(.001, back((f - 24) / 9))))) for o, s in zip(q, (-1, 1))]
    rl = empty(); y = mat("#FFD23F", .4, coat=.6); k_ = mat("#14161F", .6); box(3.9, .10, .52, y, (0, 0, 0), bevel=.03, parent=rl); [box(.022, .02, .26 if i % 5 == 0 else .15, k_, (-1.85 + i * .0925, -.055, .26 - (.13 if i % 5 == 0 else .075)), parent=rl) for i in range(41)]; bake(rl, n, lambda f: dict(loc=(0, -1.0, 2.78 + 4 * inn(1 - clamp((f - 4) / 11), 2) + .12 * bounce((f - 15) / FPS, .12))))
    p = plate("TOO WIDE", 2.9, .68, "#FF2E3A", "#FFFFFF"); bake(p, n, lambda f: dict(loc=(0, -1.1, 3.62), rot=(0, .02 * math.sin(f * .3), 0), scale=max(.001, back((f - 30) / 8)))); folk([(-3.4, -.6, 1.17, 1.0), (3.4, -.4, 1.17, -1.0)])
    sunlight((.72, .0, .55), 3.2, "#FFEBCB", .02); area((-5, -9, 6), (0, 0, 2), 900, 3, "#FFF1D8"); c = camera(32, 5); fly(c, n, lambda f: (mix(-2.0, 1.2, smooth(f / n)), mix(-9.2, -7.8, smooth(f / n)), mix(1.9, 2.7, smooth(f / n))), lambda f: (0, 0, 2.05), focus=lambda f: mix(8.8, 7.4, f / n), roll=lambda f: mix(-.04, .02, f / n))


def measure(n):
    """He measures the shiny new platform. The old ones wait in the dark."""
    reset(); sky(SKY, .75); box(200, 80, .5, mat("#7FB35A", .95), (40, 10, -1)); D = 11.
    for i in range(6):
        x = i * D; new = i == 0; track(-12, 24, x); slab(-1, not new, -9, 20, w=3.4, x=x); slab(1, not new, -9, 20, w=3.4, x=x); canopy(1, not new, -2, 18, x=x - 1.6)
        if new: t = tickmark(1.9); bake(t, n, lambda f: dict(loc=(0, -6.0, 4.1 + .08 * math.sin(f * .15)), rot=(0, 0, .25 * math.sin(f * .12)), scale=1.9 * max(.001, back((f - 24) / 8))))
        else: q = plate("?", 1.5, 1.5, "#5A668F", "#FFFFFF", 1.2); bake(q, n, lambda f, x=x, i=i: dict(loc=(x, -6.0, 4.1 + .08 * math.sin(f * .13 + i)), rot=(0, 0, .35 * math.sin(f * .1 + i)), scale=max(.001, back((f - 46 - i * 5) / 8))))
    p = person(m_skin="#E0AE8C", shirt="#F2B632", trouser="#2A3A66", h=1.9, arm=(1.5, 1.2)); ball(.20, mat("#F4F6FF", .3, coat=.6), (0, .0, 1.57), (1, 1.05, .75), parent=p); bake(p, n, lambda f: dict(loc=(-2.0, -8.0, 1.17 + .04 * abs(math.sin(f * .2))), rot=(0, 0, mix(1.1, .3, smooth((f - 22) / 14))))); tp = mat("#FFD23F", .4); b = box(GAP, .22, .04, tp, (0, -8.3, 1.75)); bake(b, n, lambda f: dict(loc=(-GAP / 2 + GAP / 2 * smooth(f / 16), -8.3, 1.8), scale=(max(.02, smooth(f / 16)), 1, 1)))
    sunlight((.72, .0, .5), 3.4, "#FFEBCB", .02); area((-5, -17, 8), (0, -7, 2), 1500, 4, "#FFF1D8"); c = camera(28, 7); k = lambda f: smooth((f - 34) / 44); fly(c, n, lambda f: (mix(1.6, 13, k(f)), mix(-16.5, -23, k(f)), mix(3.2, 9.5, k(f))), lambda f: (mix(-.2, 18, k(f)), -6 + 6 * k(f), mix(2.4, 1.5, k(f))), focus=lambda f: mix(9.5, 24, k(f)), roll=lambda f: mix(-.03, .03, f / n))


def old(n):
    """The old station. The clock has been turning for fifty years."""
    reset(); sky([(-1, "#8A7A5A"), (0, "#FFD9A0"), (.1, "#F6B98A"), (.4, "#A9A0D0"), (1, "#5A6FB8")], .85); box(160, 90, .5, mat("#8FA85A", .95), (0, 20, -1)); box(26, 14, 2.1, mat("#B7A88F", .9), (0, 6, -.95), z0=0); r = random.Random(5); [box(1.55, 1.16, .1, mat(("#C2B296", "#B09F84", "#BBAA8C")[r.randrange(3)], .9), (-12.4 + i * 1.6, -.4 + j * 1.2, 1.16 + r.uniform(-.02, .02)), (r.uniform(-.015, .015), r.uniform(-.015, .015), 0), .03) for i in range(16) for j in range(6)]
    house((0, 8.6, 1.1), 1.0); clock((0, 5.35, 1.1 + 6.0), 1.05, lambda f: 3 + f * .55, n); g = mat("#6FA548", .9); [capsule(.05, r.uniform(.3, .8), g, (r.uniform(-9, 9), -.9 + r.uniform(-.1, .15), 1.0), (r.uniform(-.3, .3), r.uniform(-.4, .4), 0), r2=.01) for _ in range(90)]
    wd = mat("#7A4A2C", .7); [box(2.6, .5, .1, wd, (3.4, 3.0, 1.75), bevel=.03), box(2.6, .1, .6, wd, (3.4, 3.3, 2.25), bevel=.03)]; [box(.12, .5, .6, mat("#2F3B4A", .5), (3.4 + q, 3.0, 1.2), z0=0) for q in (-1.1, 1.1)]; o = person(m_skin="#E0AE8C", shirt="#7A8A6A", trouser="#4A4650", hair="#F0F0F0", h=1.7, arm=(.4, .4)); o.location = (-2.6, 2.2, 1.17); o.rotation_euler = (0, 0, .4); capsule(.035, .85, wd, (-2.25, 1.75, 1.17))
    lf = [obj(mesh("leaf", [(0, -.14, 0), (.09, 0, .03), (0, .16, 0), (-.09, 0, .03)], [(0, 1, 2, 3)], mat(q, .8))) for q in ("#E0862E", "#C9482E", "#F2B632")]; N = 130; S = [(r.uniform(-8, 8), r.uniform(-4, 6), r.uniform(0, 11), r.uniform(.04, .08), r.uniform(-.12, .12)) for _ in range(N)]; ps = np.array([[((x - .05 * f + .5 * math.sin(f * .07 + z)), y, 1.2 + (z - v * f) % 11) for x, y, z, v, w in S] for f in range(n + 2)], np.float32); rs = np.array([[(w * f * 1.5 + x, w * f, x + w * f) for x, y, z, v, w in S] for f in range(n + 2)], np.float32); instances(ps, rs, [i % 3 for i in range(N)], lf)
    s = plate("BUILT 50+ YEARS AGO", 5.6, .80, "#7A3F2C", "#FFF1D8"); bake(s, n, lambda f: dict(loc=(0, .6, 5.32 + 5 * inn(1 - clamp((f - 34) / 9), 2) + .15 * bounce((f - 43) / FPS, .13)), scale=.001 if f < 34 else 1))
    sunlight((1.0, .0, .7), 3.4, "#FFC98A", .03); area((-7, -9, 8), (0, 5, 3), 1500, 4, "#FFE6C4"); c = camera(28, 7); fly(c, n, lambda f: (mix(3.4, -1.6, smooth(f / n)), mix(-7.6, -10.6, smooth(f / n)), mix(4.6, 4.2, smooth(f / n))), lambda f: (0, 6, mix(6.4, 5.0, smooth(f / 50))), focus=lambda f: 14.5, roll=lambda f: mix(.05, -.02, f / n))


def cut(n):
    """A saw as tall as a man takes a slice off the platform."""
    reset(); sky(SKY, .8); box(200, 90, .5, mat("#7FB35A", .95), (0, 30, -1)); track(-40, 60); canopy(1, True, -20, 40); slab(1, y0=-40, y1=50, edge=GAP / 2 + .5, w=6.5); slab(-1, y0=-40, y1=50); V = -.26; Y = lambda f: 9 + V * f; st = mat("#C2B296", .9)
    for i in range(48):
        y = -16 + i * .75; b = box(.52, .73, 1.80, st, bevel=.03); h = (9 - y) / -V; r = random.Random(i); a = [r.uniform(-1, 1) for _ in range(3)]
        def m_(f, y=y, h=h, a=a): t = max(0, f - h - 3); return dict(loc=(GAP / 2 + .25 - .075 * min(t, 24) - .015 * min(t, 24) * a[0], y, max(-.05, .22 - .010 * t * t + .05 * t)), rot=(a[1] * .06 * min(t, 14), -.11 * min(t, 14), a[2] * .04 * min(t, 14)))
        bake(b, n, m_)
    S = empty(); bl = mat("#D9DFEC", .18, .95); lathe([(1e-3, -.03), (1.5, -.035), (1.5, .035), (1e-3, .03)], bl, 96, (0, 0, 0), (0, pi / 2, 0), parent=S); [box(.06, .20, .24, bl, (0, 1.53 * math.cos(q), 1.53 * math.sin(q)), (q + .5, 0, 0), parent=S) for q in np.linspace(0, 2 * pi, 37)[:-1]]; lathe([(1e-3, -.09), (.42, -.09), (.42, .09), (1e-3, .09)], mat("#E5484D", .4), 40, rot=(0, pi / 2, 0), parent=S); [box(.02, .10, .55, mat("#5A6480", .4), (.04, .85 * math.cos(q), .85 * math.sin(q)), (q + pi / 2, 0, 0), parent=S) for q in (0, 1.57, 3.14, 4.71)]; bake(S, n, lambda f: dict(loc=(GAP / 2 + .53, Y(f), 1.45 + .02 * math.sin(f * 2)), rot=(1.15 * f, 0, 0)))
    M = empty(); og = mat("#F2A01E", .35, coat=.6); dk = mat("#23262E", .5); box(1.7, 2.3, 1.25, og, (1.25, .5, 1.7), bevel=.14, parent=M); box(.5, 3.2, .16, og, (.16, 0, 2.55 + .5), bevel=.05, parent=M); [lathe([(1e-3, -.14), (.32, -.14), (.36, 0), (.32, .14), (1e-3, .14)], dk, 28, (1.25 + q, y, 1.45), (0, pi / 2, 0), parent=M) for q in (-.8, .8) for y in (-.3, 1.3)]; bake(M, n, lambda f: dict(loc=(GAP / 2 + .53, Y(f), .03 * math.sin(f * 2.2)))); d = person(m_skin="#8D5A3B", shirt="#2E7BE0", trouser="#2A3A66", h=1.7, arm=(1.3, 1.3)); ball(.20, mat("#FFD23F", .3, coat=.6), (0, .0, 1.57), (1, 1.05, .75), parent=d); bake(d, n, lambda f: dict(loc=(GAP / 2 + 1.8, Y(f) + 2.6, 1.17 + .06 * abs(math.sin(f * .3))), rot=(0, .04 * math.sin(f * .3), 0)))
    sparks(n, 900, lambda t, s: (GAP / 2 + .5, Y(t) - .9, 1.2), lambda t: True, v=(.13, .16, .26), life=26, r=.04); area((0, 0, 0), (1, 0, 0), 1, 1); sunlight((.72, .0, .55), 3.1, "#FFEBCB", .02); L = area((-1, 0, 2), (2, 0, 1), 260, .8, "#FFB45E"); bake(L, n, lambda f: dict(loc=(-1.0, Y(f) - 2.6, 2.4), rot=(1.1, 0, -.9)))
    c = camera(27, 6); fly(c, n, lambda f: (mix(-2.4, -1.0, smooth(f / n)), Y(f) - mix(7.2, 9.0, smooth(f / n)), mix(2.0, 3.9, smooth(f / n))), lambda f: (GAP / 2 + .2, Y(f) + .4, mix(1.7, 1.75, f / n)), focus=lambda f: mix(7.4, 9, f / n), roll=lambda f: mix(-.06, .03, f / n), shake=.006)


def bill_tex():
    from PIL import Image, ImageDraw, ImageFont
    p = os.path.join(TMP, "bill38.png"); im = Image.new("RGB", (900, 1500), "#FFFDF6"); d = ImageDraw.Draw(im); F = lambda s: ImageFont.truetype(FONT, s); d.rectangle([0, 0, 900, 210], fill="#1D2A66"); d.text((450, 108), "THE BILL", font=F(120), fill="#FFFFFF", anchor="mm"); d.text((450, 330), "Platforms to cut", font=F(62), fill="#5A6172", anchor="mm"); d.text((450, 470), "1,300", font=F(190), fill="#14161F", anchor="mm")
    for i in range(6): d.rounded_rectangle([80, 640 + i * 62, 80 + (420, 360, 480, 300, 440, 380)[i], 662 + i * 62], 11, fill="#C4C9DA"); d.rounded_rectangle([680, 640 + i * 62, 820, 662 + i * 62], 11, fill="#C4C9DA")
    d.line([(60, 1050), (840, 1050)], fill="#14161F", width=8); d.rounded_rectangle([40, 1100, 860, 1420], 30, fill="#FFE48A", outline="#E5484D", width=12); d.text((450, 1190), "€50", font=F(170), fill="#C2202B", anchor="mm"); d.text((450, 1340), "MILLION", font=F(110), fill="#C2202B", anchor="mm"); im.save(p); return p


def bill(n):
    """The bill lands on the platform."""
    reset(); sky(SKY, .8); box(120, 90, .5, mat("#7FB35A", .95), (0, 30, -1)); box(40, 16, 1.6, mat("#B7A88F", .9), (0, 4, -.5), z0=0); r = random.Random(5); [box(1.55, 1.16, .1, mat(("#C2B296", "#B09F84", "#BBAA8C")[r.randrange(3)], .9), (-12.4 + i * 1.6, -3.4 + j * 1.2, 1.12), bevel=.03) for i in range(16) for j in range(8)]; house((-9, 12, 1.1), 1.1); canopy(1, True, 4, 30)
    e = empty(); box(3.72, .08, 6.2, mat("#FFFDF6", .8), z0=0, bevel=.02, parent=e); picture(bill_tex(), 3.7, 6.17, (0, -.045, 3.1), .12, e, .85); h = 20; bake(e, n, lambda f: dict(loc=(0, 1.2, 1.17 + 11 * inn(1 - clamp(f / h), 1.6) + .30 * bounce((f - h) / FPS, .16)), rot=(-.05 + .10 * bounce((f - h) / FPS, .12), .05 * (1 - clamp(f / h)), mix(.25, 0, smooth(f / 30)))))
    for i, p in enumerate(folk([(-2.3, -.6, 1.17, pi + .5), (2.3, -.5, 1.17, pi - .5), (-1.5, -1.7, 1.17, pi + .2), (1.6, -1.8, 1.17, pi - .2)], .5)): L = tuple(p.location); R = tuple(p.rotation_euler); bake(p, n, lambda f, L=L, R=R, i=i: dict(loc=(L[0] * (1 + .12 * smooth((f - h) / 6)), L[1], L[2] + .45 * max(0, math.sin((f - h) / 11 * pi)) * (0 < f - h < 11)), rot=R))
    sunlight((.72, .0, .55), 3.3, "#FFEBCB", .02); area((-5, -9, 8), (0, 1, 4), 1300, 4, "#FFF1D8"); c = camera(29, 6); fly(c, n, lambda f: (mix(-2.2, .7, smooth(f / n)), mix(-10.8, -9.2, smooth(f / n)), mix(2.4, 3.6, smooth(f / n)) + .15 * bounce((f - h) / FPS, .09)), lambda f: (0, 1, mix(4.4, 3.95, smooth(f / 40))), focus=lambda f: 11, roll=lambda f: mix(-.05, .02, f / n))


def sheet(n):
    """The sheet says 40. The rack holds 31."""
    reset(); sky([(-1, "#16204A"), (0, "#33468C"), (1, "#16204A")], .6); box(60, 50, 1, mat("#8F95A8", .5, coat=.2), (0, 6, -.5)); box(60, .4, 20, mat("#3B4C96", .85), (0, 5, 0), z0=-1); bl = mat("#E5702E", .4, .2, coat=.4); st = mat("#C9CEDD", .3, .7); X0, Z0, dx, dz = -3.5, .5, .875 * 1.13, 1.12
    for i in range(5): box(8.2, 1.4, .12, st, (0, 2.2, .38 + i * dz))
    [box(.16, .16, 6.2, bl, (q, 2.2 + y, 0), z0=0) for q in (-4.1, 0, 4.1) for y in (-.7, .7)]; miss = {3, 6, 11, 17, 18, 22, 29, 34, 37}; assert 40 - len(miss) == 31; cb = [mat(q, .8) for q in ("#C99A62", "#BC8B54", "#D3A66E")]; tp = mat("#F1E3C4", .6); k = 0; gl = mat("#35E08A", .4, emit=1.2); rr = mat("#FF3A46", .4, emit=1.6)
    for i in range(40):
        c_, r_ = i % 8, 4 - i // 8; x, z = (c_ - 3.5) * .99 + (.04 if c_ > 3 else -.04), .44 + r_ * dz
        if i in miss:
            fr = empty((x, 1.75, z + .40)); [box(.66, .05, .05, rr, (0, 0, s * .31), parent=fr) for s in (-1, 1)]; [box(.05, .05, .66, rr, (s * .31, 0, 0), parent=fr) for s in (-1, 1)]; h = 94 + i * 1.02; bake(fr, n, lambda f, x=x, z=z, h=h: dict(loc=(x, 1.75, z + .40), scale=max(.001, back((f - h) / 6)))); continue
        e = empty(); box(.80, .85, .74, cb[i % 3], z0=0, bevel=.03, parent=e); box(.16, .87, .76, tp, (0, 0, -.005), z0=0, parent=e); h = 94 + i * 1.02; bake(e, n, lambda f, x=x, z=z, h=h: dict(loc=(x, 2.05 - .30 * max(0, math.sin((f - h) / 7 * pi)) * (0 < f - h < 7), z), rot=(0, 0, .04 * math.sin(x * 9)))); t = ball(.10, gl, (.25, -.44, .60), (1, .4, 1), parent=e, seg=14); bake(t, n, lambda f, h=h: dict(loc=(.25, -.44, .60), scale=max(.001, back((f - h) / 6)))); k += 1
    assert k == 31; P = [plate("SHEET: 40", 4.2, 1.05, "#F4F6FF", "#14161F"), plate("SHELF: 31", 4.2, 1.05, "#FF2E3A", "#FFFFFF")]; bake(P[0], n, lambda f: dict(loc=(0, .6, 7.0 + .04 * math.sin(f * .1)), rot=(0, 0, pi * smooth((f - 130) / 8)), scale=max(.001, back((f - 42) / 8)) if f < 134 else .001)); bake(P[1], n, lambda f: dict(loc=(0, .6, 7.0 + .04 * math.sin(f * .1)), rot=(0, 0, pi * smooth((f - 130) / 8) - pi), scale=(1 + .12 * math.exp(-max(0, f - 138) / 6)) if f >= 134 else .001))
    p = person(m_skin="#8D5A3B", shirt="#F2B632", trouser="#2A3A66", h=1.75, arm=(.3, 1.5)); bake(p, n, lambda f: dict(loc=(mix(-2.6, 2.7, smooth((f - 92) / 44)), -.6, .07 * abs(math.sin(f * .35)) * (92 < f < 136)), rot=(0, 0, mix(.35, pi - .5, smooth((f - 80) / 12)) if f < 138 else mix(pi - .5, 0, smooth((f - 138) / 10))))); box(.42, .05, .56, mat("#F4F6FF", .4, emit=.4), (.34, -.55, 1.1), (-.3, 0, 0), .03, parent=p)
    three(1.3, 0, 3.4); area((0, -5, 9), (0, 2, 3), 500, 4, "#FFF1D8"); c = camera(29, 6); fly(c, n, lambda f: (mix(-2.6, 1.6, smooth(f / n)), mix(-10.0, -11.2, smooth(f / 90)), mix(3.6, 4.5, smooth(f / n))), lambda f: (mix(-.3, 0, smooth(f / 60)), 1.6, mix(3.0, 3.75, smooth(f / 70))), focus=lambda f: 12.4, roll=lambda f: mix(-.03, .02, f / n))


def screen(n):
    reset(); desk("#24307A"); e, h = tablet("trading-inventory-1600", 5.0, (303, 274, 1220, 945), 1.05); bake(e, n, lambda f: dict(rot=(-.05, 0, mix(-.5, 0, smooth((f - 10) / 46)) + .012 * math.sin(f * .05)))); cb = mat("#C99A62", .8); tp = mat("#F1E3C4", .6)
    for i in range(9):
        q = empty(); box(.62, .62, .56, cb, z0=0, bevel=.03, parent=q); box(.13, .64, .58, tp, (0, 0, -.005), z0=0, parent=q); x, z = ((i % 3) - 1) * .68 + (2.0 if i // 3 % 2 else -2.0), 0; h0 = 4 + i * 3; bake(q, n, lambda f, i=i, h0=h0: (lambda k: dict(loc=(mix((i - 4) * .8, 0, k), mix(-3.4 + .3 * (i % 2), -.2, k), mix(.45 + 5 * inn(1 - clamp((f - h0 + 8) / 8), 2), 2.0, k) + 1.4 * math.sin(pi * k)), rot=(k * 3, 0, .3 * i + k * 4), scale=max(.001, 1 - k)))(inn(clamp((f - 24 - i * 3) / 20), 1.6)))
    three(1.0, 0, 2.2); k = lambda f: smooth((f - 44) / 40); c = camera(30, 4); fly(c, n, lambda f: (mix(mix(-2.6, -1.2, smooth(f / 50)), 0, k(f)), mix(-12.4, -9.2, k(f)), mix(3.6, 2.5, k(f))), lambda f: (0, 0, mix(2.2, 1.95, k(f))), focus=lambda f: mix(11.6, 9.0, k(f)), roll=lambda f: mix(-.04, 0, smooth(f / 50)), shake=.001)


SHOTS = dict(crash=crash, gap=gap, measure=measure, old=old, cut=cut, bill=bill, sheet=sheet, screen=screen, loop=loop)
