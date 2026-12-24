"""Reel 036: seven servers got the update. The eighth did not."""
import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "r3d"))
from servers import *
CALM, BAD = "#38B4FF", "#FF0A18"


def lights(k=1., red=0., z=2.4, y=0):
    for q in (area((-6, y - 7, 7), (0, y, z), 900 * k, 3, "#BFD3FF"), area((7, y - 4, 5), (0, y, z), 520 * k, 2.6, "#7D6BFF"), area((0, y + 6, 8), (0, y, z), 800 * k, 4, "#5FA0FF")): q.visible_glossy = False
    if red: return area((0, y - 2.6, 3.6), (0, y - 3.5, 0), red, 1.4, "#FF4A3D")


def wall_of_paper(n, off):
    """The opening: one red server among eight, and the orders pouring out of it."""
    reset(); hall(); g = lambda f: f + off; cm = mat(CALM, .4, emit=1.8); rm = lit("bad", lambda f: (BAD, round(1 + .35 * math.sin(g(f) * .42), 2)), n, 2.0)
    for i in range(7): a = (i - 3) * .36; e, y = robot(i, cm); e.location = (6.6 * math.sin(a) * 1.05, 6.8 - 3.0 * abs(math.sin(a)), 0); e.rotation_euler = (0, 0, -a * .7); bake(y, n, lambda f, i=i: dict(loc=(.10 * math.sin(g(f) * .05 + i), -.745, 2.72), scale=(1, 1, .12 if (g(f) + i * 17) % 61 < 4 else 1))); b = badge(i + 1); b.parent = e; b.location = (0, -.2, 3.98)
    e, y = robot(8, rm, "angry", "#5A1D33", 1.22); bake(e, n, lambda f: dict(loc=(.05 * math.sin(g(f) * 2.1), .6, .04 * abs(math.sin(g(f) * 1.3))), rot=(0, .025 * math.sin(g(f) * 1.7), 0))); b = badge(8, "#FF2E3A", "#FFFFFF"); b.parent = e; b.location = (0, -.2, 3.98)
    src = (0, -.55, 2.80); fountain(n, 620, src, (0, -.045, .12), 50, 2, off, spread=(.022, .022, .035), split=.075, side=1.15); fountain(n, 300, (0, .4, 3.4), (0, -.03, .17), 62, 5, off, spread=(.022, .02, .03), split=.055, side=1.1); fountain(n, 70, (0, -.75, 2.45), (0, -.10, -.02), 30, 9, off, spread=(.022, .02, .012)); carpet(1700, (-7.5, -7, 7.5, 5), 1, lambda x, y: abs(x) < 1.0 and -.3 < y < 1.6, h=.12); lights(1.1, 420)
    c = camera(27, 6); u = lambda f: g(f) / 167; k = lambda f: smooth((g(f) - 116) / 40)
    fly(c, n, lambda f: (mix(mix(2.4, .5, u(f)), 0, k(f)), mix(mix(-9.4, -10.4, u(f)), -7.8, k(f)), mix(mix(1.7, 2.6, u(f)), 2.9, k(f))), lambda f: (0, 1.0, mix(mix(2.9, 3.05, u(f)), 3.1, k(f))), focus=lambda f: mix(10.6, 8.2, k(f)), roll=lambda f: mix(-.05, .02, u(f)), shake=.004)


def flood(n): wall_of_paper(n, 0)
def loop(n): wall_of_paper(n, -n)


def eight(n):
    """He updates seven. Then he goes home."""
    reset(); hall(); D = 2.35; hit = [8 + i * 10.5 for i in range(7)]
    for i in range(8):
        m = lit(f"r{i}", (lambda f, i=i: ("#5A668F", .25) if i == 7 or f < hit[i] else (CALM, 1.0 + round(max(0, 1 - (f - hit[i]) / 8), 1))), n, 1.8); e, y = robot(i, m, "calm" if i < 7 else "sleep"); e.location = (i * D, 0, 0); b = badge(i + 1, "#F4F6FF" if i < 7 else "#FFC83D"); b.parent = e; b.location = (-.25, -.2, 3.98)
        if i < 7: t = tickmark(1.25); bake(t, n, lambda f, i=i: dict(loc=(i * D + .1, -.4, 4.85 + .05 * math.sin(f * .12 + i)), rot=(0, 0, .3 * math.sin(f * .08 + i)), scale=max(.001, 1.25 * back((f - hit[i]) / 7))))
        if i < 7: bake(e, n, lambda f, i=i: dict(loc=(i * D, 0, .22 * max(0, math.sin((f - hit[i]) / 9 * pi)) * (0 <= f - hit[i] < 9))))
    X = lambda f: -1.2 + (6 * D + 1.3) * clamp(f / 76) if f < 82 else 6 * D + .1 - (f - 82) * .20
    p = person(shirt="#F2B632", trouser="#2A3A66", h=2.05, arm=(.3, 1.5)); bake(p, n, lambda f: dict(loc=(X(f), -2.1, .09 * abs(math.sin(f * .38)) * (f < 76 or f > 84)), rot=(0, .05 * math.sin(f * .38), mix(1.25, -1.5, smooth((f - 78) / 9))))); tb = box(.42, .05, .56, mat("#F4F6FF", .4, emit=.5), (.36, -.62, 1.22), (-.3, 0, 0), .03, parent=p)
    q = plate("?", 1.0, 1.0, "#FF2E3A", "#FFFFFF", .85); bake(q, n, lambda f: dict(loc=(7 * D, -.5, 5.0 + .08 * math.sin(f * .15)), rot=(0, 0, .35 * math.sin(f * .1)), scale=max(.001, back((f - 100) / 8))))
    lights(.9, 0, 2.4); area((7 * D, -5, 7), (7 * D, 0, 2), 700, 2, "#FFB45E"); area((D * 3, -7, 7), (D * 3, 0, 2), 1500, 5, "#BFD3FF"); c = camera(29, 5); k = lambda f: smooth((f - 74) / 24); cx = lambda f: mix(X(min(f, 76)) - .1, 7 * D - .15, k(f))
    fly(c, n, lambda f: (cx(f) + mix(2.6, -.9, k(f)), mix(-10.2, mix(-10.0, -8.2, smooth((f - 92) / 48)), k(f)), mix(2.5, 2.9, k(f))), lambda f: (cx(f), 0, 2.75), focus=lambda f: mix(9.4, 8.8, k(f)), roll=lambda f: mix(-.03, .02, f / n))


def open_(n):
    """The bell rings above. Down below, something wakes up."""
    reset(); hall("#1A1440", "#7A5BFF", True, False); br = mat("#F2B632", .16, .95); H = 9.6; pv = empty((0, 0, H + 1.9)); lathe([(1e-3, -.10), (.30, -.10), (.52, -.28), (.68, -.75), (.80, -1.35), (1.12, -1.85), (1.26, -2.0), (1.22, -2.06), (.95, -1.95), (.70, -1.4), (.5, -.5), (1e-3, -.35)], br, 72, scale=1.25, parent=pv); ball(.30, mat("#7A4B14", .3, .9), (0, 0, -2.5), parent=pv); box(5.4, .5, .4, mat("#3A2A4A", .5), (0, 0, H + 2.1), bevel=.08); [box(.4, .5, 13, mat("#3A2A4A", .5), (s * 2.7, 0, 0), z0=0, bevel=.08) for s in (-1, 1)]
    bake(pv, n, lambda f: dict(rot=(0, .62 * math.sin((f - 2) * .30) * math.exp(-max(0, f - 60) / 25) * smooth(f / 6 + .4), 0))); clock((0, -.2, H + 4.1), 1.35, lambda f: 9.5, n); s = plate("MARKET OPEN", 4.6, .95, "#35C978", "#FFFFFF"); s.location = (0, -.7, H - 2.1)
    w = 71; rm = lit("eye8", lambda f: ("#5A668F", .25) if f < w else (BAD, round(1 + 1.2 * max(0, 1 - (f - w) / 10) + .3 * math.sin(f * .5), 2)), n, 2.0); A, ya = robot(8, rm, "sleep", "#2B3156", 1.15); B, yb = robot(8, rm, "angry", "#5A1D33", 1.15); off = (0, 0, -40); jump = lambda f: .35 * bounce((f - w) / FPS, .2) if f >= w else 0
    bake(A, n, lambda f: dict(loc=(0, 0, 0) if f < w else off)); bake(B, n, lambda f: dict(loc=(.04 * math.sin(f * 2.1), 0, abs(jump(f))) if f >= w else off, rot=(0, .03 * math.sin(f * 1.7), 0)));
    for e in (A, B): b = badge(8, "#FFC83D"); b.parent = e; b.location = (0, -.2, 3.98)
    q = plate("OLD CODE", 2.6, .72, "#FF2E3A", "#FFFFFF"); bake(q, n, lambda f: dict(loc=(0, -1.0, 5.6 + .05 * math.sin(f * .2)), rot=(0, .03 * math.sin(f * .4), 0), scale=max(.001, back((f - 88) / 8))))
    lights(1., 0, 2.4); area((-5, -7, H + 5), (0, 0, H + 1), 1100, 3, "#FFE0B0"); area((6, -4, H + 3), (0, 0, H + 1), 700, 2.5, "#8F7BFF"); r = area((0, -2.6, 3.6), (0, -3.5, 0), 1, 1.4, "#FF4A3D")
    for f in range(n + 1): r.data.energy = 0 if f < w else 500 + 150 * math.sin(f * .5); r.data.keyframe_insert("energy", frame=f)
    c = camera(28, 5); k = lambda f: smooth((f - 44) / 24); fly(c, n, lambda f: (mix(-2.6 + .03 * f, .3, k(f)), mix(-11.8, mix(-9.6, -7.2, smooth((f - 60) / 60)), k(f)), mix(H - .4, 2.7, k(f))), lambda f: (0, 0, mix(H + 1.35, 3.15, k(f))), focus=lambda f: mix(11.6, 8.4, k(f)), roll=lambda f: mix(-.05, .02, k(f)), shake=.002)


def orders(n):
    """Exactly 212 envelopes in. Then the flood."""
    reset(); hall("#2A1230", "#FF3D6B"); rm = lit("bad", lambda f: (BAD, round(1 + .35 * math.sin(f * .42) + (1.2 if f > 60 else 0), 2)), n, 2.0); e, _ = robot(8, rm, "angry", "#5A1D33", 1.15); w = 62; bake(e, n, lambda f: dict(loc=((.03 if f < w else .08) * math.sin(f * 2.1), 0, 0), rot=(0, (.015 if f < w else .04) * math.sin(f * 1.7), 0), scale=1.15 * (1 + .07 * smooth((f - 44) / 14) * (1 - smooth((f - w) / 6))))); lathe([(.35, 0), (.45, .1), (1.25, 1.0), (1.30, 1.05), (1.22, 1.04), (.42, .16)], mat("#C9CEDD", .2, .9), 56, (0, 0, 4.0))
    ev = empty(); box(.62, .06, .42, mat("#FFF6DC", .7), parent=ev); m = mat("#F2B632", .5); [box(.40, .02, .03, m, (s * .15, -.036, .08), (0, s * .62, 0), parent=ev) for s in (-1, 1)]; ball(.05, mat("#E5484D", .3), (0, -.035, -.03), (1, .4, 1), parent=ev); ev = merge(ev); N = 212; r = random.Random(4); pos = np.zeros((n + 2, N, 3), np.float32); rot = np.zeros((n + 2, N, 3), np.float32); T = 34; S = [(-30 + i * 58 / N, r.uniform(-.5, .5), r.uniform(-.5, .5), r.uniform(0, 6)) for i in range(N)]
    for f in range(n + 2):
        for i, (h, a, b, q) in enumerate(S): t = clamp((f - h) / T); th = 5.6 * (1 - t); R = 4.4 * (1 - t) ** .8 + .1; pos[f, i] = (R * math.cos(th) + a * (1 - t), R * math.sin(th) + b * (1 - t), 5.0 + 3.6 * (1 - t) ** 1.2 + a * .6 * (1 - t) - (1.2 * inn((t - .9) / .1) if t > .9 else 0)) if f - h < T else (0, 0, 2.6); rot[f, i] = (.2 * math.sin(q + f * .1), .25 * math.sin(q * 2 + f * .13), th + pi / 2 + q * .1)
    instances(pos, rot, [0] * N, [ev]); src = (0, -.95, 2.62); fountain(n, 1500, src, (0, -.09, .085), 46, 2, 0, w, .005, (.035, .05, .05), split=.085, side=1.1); fountain(n, 600, src, (0, -.05, .16), 50, 7, 0, w, .006, (.05, .03, .04), split=.09); fountain(n, 160, (0, -.95, 2.4), (0, -.14, -.02), 32, 9, 0, w, .005, (.04, .04, .012)); lights(1.1, 420)
    c = camera(27, 6); k = lambda f: smooth((f - 50) / 14); fly(c, n, lambda f: (mix(-2.8 + .03 * f, .6, k(f)), mix(-12.2, mix(-9.0, -11.6, smooth((f - 62) / 50)), k(f)), mix(4.4, mix(2.0, 3.0, smooth((f - 62) / 50)), k(f))), lambda f: (0, 0, mix(4.45, 3.25, k(f))), focus=lambda f: mix(12, 9.4, k(f)), roll=lambda f: mix(-.04, .03, f / n), shake=.003)


def gone(n):
    """He hits STOP. The money is already through the floor."""
    reset(); hall("#141A3C", "#F2A01E", False); r = random.Random(5); P = []
    for i in range(24): x, y = (i % 8 - 3.5) * 1.28, 2.6 + (i // 8) * 1.35; P.append((x, y, r.randint(30, 58), 2 + r.random() * 22))
    K = [(x, y, j, s, r.uniform(-.03, .03)) for x, y, c, s in P for j in range(c)]; pos = np.array([[(x + d, y + d, j * .132 - 8.6 * inn(clamp((f - s) / 24), 1.7)) for x, y, j, s, d in K] for f in range(n + 2)], np.float32); instances(pos, np.zeros_like(pos), [0] * len(K), [coin_mesh(.56, .13)])
    bs = mat("#F2B632", .35, .3, coat=.6); lathe([(1e-3, 0), (1.75, 0), (1.75, .5), (1.62, .62), (1e-3, .62)], bs, 72, (0, -1.4, 0)); h = 40; bt = empty((0, -1.4, .6)); lathe([(1e-3, 0), (1.30, 0), (1.30, .42), (1.18, .60), (.8, .70), (1e-3, .74)], mat("#FF2E3A", .22, emit=.35, coat=1), 72, parent=bt); text("STOP", .50, mat("#14161F", .5), (0, -3.17, .31), depth=.03, bevel=.004)
    dn = lambda f: -.34 * smooth((f - h) / 3) + .10 * bounce((f - h - 3) / FPS, .1) * (f > h + 3); bake(bt, n, lambda f: dict(loc=(0, -1.4, .6 + dn(f)))); p = person(shirt="#F2B632", trouser="#2A3A66", h=1.75, arm=(2.6, 2.6)); bake(p, n, lambda f: dict(loc=(mix(3.6, 0, clamp((f - 8) / (h - 8))), mix(-3.2, -1.5, clamp((f - 8) / (h - 8))), max(mix(0, 1.32, clamp((f - 8) / (h - 8))) + 2.6 * math.sin(pi * clamp((f - 14) / (h - 14))), 1.32 + dn(f) if f >= h else 0)), rot=(.15 * math.sin(pi * clamp((f - 14) / 26)), 0, mix(-.9, .15, smooth((f - 10) / 24)))))
    cn = coin_mesh(.42, .1); bake(cn, n, lambda f: dict(loc=(1.9 - .02 * f, -2.6, .44 if f < 62 else mix(.44, .1, smooth((f - 62) / 10))), rot=(pi / 2 * (1 - smooth((f - 62) / 12)), 0, f * .5)))
    lights(1.2, 0, 2.2); area((0, -3, 9), (0, 3, 2), 1100, 4, "#FFD68A"); c = camera(28, 5); fly(c, n, lambda f: (mix(-2.6, .6, smooth(f / n)), mix(-11.6, -10.0, smooth(f / n)), mix(4.4, 4.9, smooth(f / n))), lambda f: (0, .4, mix(3.0, 2.0, smooth(f / 50))), focus=lambda f: 9.4, roll=lambda f: mix(-.05, .02, f / n), shake=.002)


def price(t, col): return plate(t, 1.28, .72, col, "#FFFFFF" if col != "#F4F6FF" else "#14161F", .42, .1)


def sales(n):
    """Seven new price boards. One old one, and a happy crowd."""
    reset(); sky([(-1, "#0F2E3A"), (0, "#1F7F8C"), (1, "#0F2E3A")], .7); box(80, 64, 1, mat("#F2C27A", .7), (0, 6, -.5)); box(80, .4, 24, mat("#1F8E96", .85), (0, 9, 0), z0=-1); hit = [10 + i * 10 for i in range(7)]; Q = [(x, y) for y in (4.5, 3.0, 1.5, 0) for x in (-1.15, 1.15)]; sk = ("#8D5A3B", "#C98F68", "#6E4429", "#D9A17C"); sh = ("#2E7BE0", "#8E4FD0", "#2FA86A", "#E07A3A", "#E5484D", "#2FB7A3", "#6F8CFF", "#F2A01E")
    for i, (x, y) in enumerate(Q):
        z = y
        if z and i % 2 == 0: box(4.9, 1.5, z, mat("#FFF1D8", .6), (0, y, 0), z0=0, bevel=.07)
        p = person(m_skin=sk[i % 4], shirt=sh[i], trouser="#2A3A66", tash=i % 2 == 0, arm=(1.65, 1.65) if i < 7 else (2.7, 2.7)); hp = (lambda f, i=i: .18 * max(0, math.sin((f - hit[i]) / 9 * pi)) * (0 <= f - hit[i] < 9)) if i < 7 else (lambda f: .16 * abs(math.sin(f * .22)) * (f > 92)); bake(p, n, lambda f, x=x, y=y, z=z, hp=hp, i=i: dict(loc=(x, y, z + hp(f)), rot=(0, .03 * math.sin(f * .1 + i), 0)))
        s = empty(parent=p); s.location = (0, -.62, 1.02); a = price("₹95", "#F4F6FF"); a.parent = s; a.location = (0, .06, 0)
        if i < 7: b = price("₹120", "#2FA86A"); b.parent = s; b.location = (0, -.0, 0); b.rotation_euler = (0, 0, pi); bake(s, n, lambda f, i=i: dict(loc=(0, -.62, 1.02), rot=(0, 0, pi * smooth((f - hit[i]) / 9)))); a.location = (0, -.06, 0); b.location = (0, .06, 0)
        else: bake(s, n, lambda f: (lambda k: dict(loc=(0, mix(-.62, -.30, k), 1.02 + 1.02 * k), rot=(0, .10 * k * math.sin(f * .25), 0)))(smooth((f - 90) / 14))); a.location = (0, 0, 0)
    for j in range(9):
        tx = 1.15 + (j % 5 - 2) * .62 + (.31 if j > 4 else 0); ty = -1.35 - .75 * (j // 5) - .12 * abs(j % 5 - 2); h0 = 96 + (j * 5) % 23; q = person(m_skin=sk[(j + 1) % 4], shirt=("#FF8FA8", "#FFC83D", "#58D68A", "#A98BFF")[j % 4], trouser="#4A2A5A", h=1.2, tash=j % 3 == 0, arm=(2.5, 2.7)); sd = 1 if j % 5 > 1 else -1
        bake(q, n, lambda f, tx=tx, ty=ty, h0=h0, j=j, sd=sd: dict(loc=(tx + sd * 6 * (1 - out((f - h0) / 26, 2)), ty - 2 * (1 - out((f - h0) / 26, 2)), .16 * abs(math.sin(f * .3 + j)) if f > h0 else -9), rot=(0, 0, pi + (tx - 1.15) * .35)))
    area((-7, -8, 9), (0, 1, 1.5), 1700, 3, "#FFE9C4"); area((8, -4, 6), (0, 1, 1.5), 900, 2.6, "#7DE0FF"); area((1.6, -3.0, 6.0), (1.15, 0, 1.2), 420, .8, "#FFFFFF"); c = camera(29, 5); k = lambda f: smooth((f - 82) / 26); fly(c, n, lambda f: (mix(mix(-2.6, .6, smooth(f / 90)), .7, k(f)), mix(mix(-10.4, -9.4, f / 90), mix(-7.4, -8.2, smooth((f - 100) / 70)), k(f)), mix(4.6, 3.1, k(f))), lambda f: (mix(0, .95, k(f)), mix(1.2, 0, k(f)), mix(2.75, 1.55, k(f))), focus=lambda f: mix(12, 8.3, k(f)), roll=lambda f: mix(-.03, .02, f / n))


def screen(n):
    reset(); desk("#24307A"); e, h = tablet("trading-inventory-1600", 5.0, (303, 274, 1220, 945), 1.05); bake(e, n, lambda f: dict(rot=(-.05, 0, mix(.5, 0, smooth((f - 10) / 46)) + .012 * math.sin(f * .05)))); sh = ("#2E7BE0", "#8E4FD0", "#2FA86A", "#E07A3A", "#E5484D", "#2FB7A3", "#6F8CFF", "#F2A01E")
    for i in range(8): x = (i - 3.5) * .60; p = person(m_skin=("#8D5A3B", "#C98F68")[i % 2], shirt=sh[i], trouser="#2A3A66", h=.95, arm=(.2, .2) if i % 3 else (.2, 2.6)); bake(p, n, lambda f, x=x, i=i: dict(loc=(x, mix(-6.4, -1.75 - .18 * (i % 2), out((f - i * 3) / 26, 2)), .10 * abs(math.sin(f * .3 + i)) * (1 - smooth((f - 40) / 12))), rot=(0, 0, pi - x * .12)))
    three(1.0, 0, 2.2); k = lambda f: smooth((f - 42) / 44); c = camera(30, 4); fly(c, n, lambda f: (mix(mix(2.6, 1.2, smooth(f / 50)), 0, k(f)), mix(-12.8, -9.6, k(f)), mix(3.8, 2.7, k(f))), lambda f: (0, 0, mix(2.2, 2.0, k(f))), focus=lambda f: mix(12, 9.5, k(f)), roll=lambda f: mix(.04, 0, smooth(f / 50)), shake=.001)


SHOTS = dict(flood=flood, eight=eight, open=open_, orders=orders, gone=gone, sales=sales, screen=screen, loop=loop)
