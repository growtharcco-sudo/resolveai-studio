"""Reel 037: the bullet holes nobody saw."""
import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "r3d"))
from planes import *


def air(n, off):
    """Twelve bombers coming home above the clouds at sunset, full of holes."""
    reset(); sky(DUSK, .9); g = lambda f: f + off; cloudsea(n, .55, off, z=-9, rows=13, cols=11, y0=-45, dy=15, col="#FFE6D8")
    e, PR, _ = bomber(1.); spin(PR, n, 1.9, g); bake(e, n, lambda f: dict(loc=(.15 * math.sin(g(f) * .05), 0, .16 * math.sin(g(f) * .07)), rot=(-.02, .05 * math.sin(g(f) * .045), 0)))
    pr = []
    for i in range(3): q, P2, _ = bomber(1., seed=i + 5); pr.append(merge(q))
    S = [(-9, 9, -1.2), (9.5, 10, -.6), (-18, 19, -2.4), (0, 21, 1.2), (19, 20, -1.6), (-28, 31, -3), (-9.5, 33, .8), (10, 34, 1.6), (29, 32, -2.4), (-1, 47, 3), (20, 48, 2.2)]; assert len(S) + 1 == 12
    pos = np.array([[(x + .3 * math.sin(g(f) * .04 + i), y, z + .3 * math.sin(g(f) * .06 + i * 2)) for i, (x, y, z) in enumerate(S)] for f in range(n + 2)], np.float32); rot = np.array([[(0, .05 * math.sin(g(f) * .05 + i), 0) for i in range(len(S))] for f in range(n + 2)], np.float32); instances(pos, rot, [i % 3 for i in range(len(S))], pr)
    sunlight((1.05, .0, 2.5), 4.2, "#FFB27A", .03); area((-7, -9, 8), (0, 0, 0), 1500, 5, "#FFE2CC"); area((8, -3, 6), (0, 0, 0), 700, 4, "#A9B4FF")
    c = camera(26, 9); u = lambda f: g(f) / 116; k = lambda f: smooth((g(f) - 54) / 46)
    fly(c, n, lambda f: (mix(mix(-4.4, -3.2, u(f)), .4, k(f)), mix(mix(-7.6, -8.2, u(f)), -6.4, k(f)), mix(mix(4.7, 5.0, u(f)), 9.4, k(f))), lambda f: (mix(.1, 0, k(f)), mix(1.2, .5, k(f)), mix(.9, 0, k(f))), focus=lambda f: mix(9.5, 11, k(f)), roll=lambda f: mix(-.10, .03, u(f)), shake=.004)


def planes(n): air(n, 0)
def loop(n): air(n, -n)


def armour(col="#FF4A3D", w=1.7, h=1.2, t=""):
    p = plate(t, w, h, col, "#FFFFFF", .42, .16); return p


def model(n, right):
    """The plane as a model on a desk. First plates land on the holes, then on the engines."""
    reset(); desk("#24307A"); st = mat("#C9CEDD", .25, .9); lathe([(1e-3, 0), (1.5, 0), (1.5, .12), (.2, .3), (.12, 1.6), (1e-3, 1.6)], st, 48, (0, 1.6, 0)); R = empty((0, 1.2, 4.0)); bake(R, n, lambda f: dict(rot=(1.02, .02 * math.sin(f * .06), (.20 - .12 * f / n) * (-1 if right else 1)), scale=.70 if right else .60)); e, PR, _ = bomber(1.); e.parent = R; spin(PR, n, .12)
    if not right:
        for x, y, h0 in ((-4.4, .0, 14), (4.4, .0, 21), (0, 1.9, 28), (0, 3.9, 35)):
            a = armour("#FF4A3D", 1.35, .95, "HERE?"); a.parent = R; bake(a, n, lambda f, x=x, y=y, h0=h0: dict(loc=(x, y, .75 + 5 * inn(1 - clamp((f - h0 + 7) / 7), 2) + .2 * bounce((f - h0) / FPS, .12)), rot=(-pi / 2 + .0, 0, 0), scale=.001 if f < h0 - 7 else 1))
    else:
        gm = lit("eng", lambda f: ("#36E08A", round(.6 + .5 * math.sin(f * .3), 2)), n, 3.)
        for i, x in enumerate(ENG):
            h0 = 24 + i * 5; r = ring(.62, .07, gm, (x, -1.5, .10), (0, 0, 0), R); bake(r, n, lambda f, x=x, h0=h0: dict(loc=(x, -1.5, .55), scale=max(.001, back((f - h0 + 12) / 8))))
            a = plate("", .95, 1.7, "#36C97A", "#FFFFFF", .4, .16); a.parent = R; t = tickmark(.75); t.parent = a; t.location = (0, -.16, 0); bake(a, n, lambda f, x=x, h0=h0: dict(loc=(x, -1.45, .62 + 5 * inn(1 - clamp((f - h0 - 9) / 7), 2) + .15 * bounce((f - h0 - 16) / FPS, .12)), rot=(-pi / 2, 0, 0), scale=.001 if f < h0 + 9 else 1))
    three(1.35, 0, 4); area((0, -7, 8), (0, 0, 4), 420, 3); c = camera(30, 5)
    if right: fly(c, n, lambda f: (mix(-1.6, .6, smooth(f / n)), mix(-9.4, -7.6, smooth(f / 34)), mix(6.0, 6.3, f / n)), lambda f: (0, 0, mix(4.2, 4.5, smooth(f / 34))), focus=lambda f: mix(9.8, 8.3, smooth(f / 34)), roll=lambda f: mix(.04, -.02, f / n))
    else: fly(c, n, lambda f: (mix(2.2, -.4, smooth(f / n)), mix(-10.2, -9.2, f / n), mix(5.0, 6.0, f / n)), lambda f: (0, 0, 4.1), focus=lambda f: 10.2, roll=lambda f: mix(-.05, .02, f / n))


def holes(n): model(n, False)
def engine(n): model(n, True)


def sea(n):
    """One bomber, hit in the engine, sinking into the clouds."""
    reset(); sky([(-1, "#2A2E5E"), (-.03, "#C9736A"), (.02, "#E59A78"), (.14, "#8A5A86"), (.4, "#3A3878"), (1, "#12163A")], .8); cloudsea(n, .42, 0, z=-9, rows=13, cols=11, y0=-30, dy=16, col="#D9B7C4", seed=7)
    X = lambda f: (mix(3.6, -1.6, f / n), mix(17, 3.5, f / n), mix(6.2, -6.6, inn(f / n, 1.5))); e, PR, _ = bomber(1.15); spin(PR, n, 1.7, stop=(2,)); bake(e, n, lambda f: dict(loc=X(f), rot=(-.12 - .30 * f / n, mix(.10, .40, f / n) + .03 * math.sin(f * .3), -.30)))
    hot = lit("hot", lambda f: ("#FF7A1E", round(1 + .5 * math.sin(f * 1.3) + .3 * math.sin(f * 2.9), 2)), n, 6.); fl = [ball(.42, hot, (1.65, -1.0 + .55 * i, .12), (1 - .2 * i, 1.7, .9 - .15 * i), parent=e, seg=18) for i in range(3)]; [bake(o, n, lambda f, i=i: dict(loc=(1.65, -1.0 + .55 * i, .16), scale=((1 - .2 * i) * (1 + .15 * math.sin(f * 1.7 + i)), 1.6 + .4 * math.sin(f * 2.1 + i), .85))) for i, o in enumerate(fl)]
    def src(f): q = min(0, f); p = X(max(0, f)); p = (p[0] - .067 * q, p[1] - .175 * q, p[2] - .02 * q); return (p[0] + 1.9, p[1] - .6, p[2] + .5)
    smoke(n, 220, src, (.01, .05, .03), 54, 3, 0, "#34343E", (.16, .95)); sunlight((1.2, .0, .5), 3.0, "#FF9E70", .03); area((-7, -7, 9), (1, 7, 0), 2600, 6, "#FFD9C8"); area((9, 2, 9), (1, 9, 0), 1500, 5, "#9FA9FF")
    c = camera(29, 9); fly(c, n, lambda f: (mix(-3.6, -2.6, f / n), mix(-8.5, -9.5, f / n), mix(4.2, 4.6, f / n)), lambda f: (mix(1.6, -.9, f / n), 5, mix(3.4, -.9, smooth(f / n))), focus=lambda f: mix(25, 14, f / n), roll=lambda f: mix(.06, -.03, f / n), shake=.003)


def board_tex():
    from PIL import Image, ImageDraw, ImageFont
    p = os.path.join(TMP, "wald.png"); W, H = 1500, 1150; im = Image.new("RGB", (W, H), "#20352E"); d = ImageDraw.Draw(im); r = random.Random(1); F = lambda s: ImageFont.truetype(FONT, s); [d.line([(x := r.randint(0, W), y := r.randint(0, H)), (x + r.randint(-260, 260), y + r.randint(-50, 50))], fill="#264038", width=r.randint(8, 34)) for _ in range(90)]
    s = 118; T = lambda x, y: (W / 2 + x * s, 520 + (y - .3) * s); ck = "#EDF3EA"
    for q in (-1, 1): d.line([T(q * .55, -1.45), T(q * 5.5, -.65), T(q * 5.5, .6), T(q * .55, 1.1)], fill=ck, width=8, joint="curve"); d.line([T(q * .3, 3.25), T(q * 2.1, 3.5), T(q * 2.1, 4.3), T(q * .1, 4.4)], fill=ck, width=8, joint="curve")
    d.line([T(-.55, -2.6), T(-.35, -3.3), T(0, -3.5), T(.35, -3.3), T(.55, -2.6), T(.62, 1.2), T(.2, 4.4), T(-.2, 4.4), T(-.62, 1.2), T(-.55, -2.6)], fill=ck, width=8, joint="curve")
    for x, y, *_ in hole_points(2): a, b = T(x, y); d.ellipse([a - 11, b - 11, a + 11, b + 11], fill="#FF6B5E")
    for x in ENG: a, b = T(x, -1.6); d.rounded_rectangle([a - 32, b - 80, a + 32, b + 90], 26, outline="#FFD84D", width=9); d.text((a, b - 128), "?", font=F(86), fill="#FFD84D", anchor="mm")
    im.save(p); return p


def board(n):
    """A 1940s office. A man, a blackboard and one question."""
    reset(); sky([(-1, "#2B1E17"), (0, "#5A4030"), (1, "#2B1E17")], .5); wd = wood("#4A2413", "#7E4726", "#A66A3C", .4, name="floorw"); box(40, 24, 1, wd, (0, 4, -.5)); box(40, .5, 18, mat("#6E7F78", .85), (0, 5.2, 0), z0=-1); box(40, .6, 2.4, mat("#4F3524", .6), (0, 5.05, 0), z0=0); fr = wood("#3A1B0E", "#6A3A20", "#8E5730", .4, name="frame"); box(8.3, .3, 6.5, fr, (0, 3.6, 4.9), bevel=.06); picture(board_tex(), 7.8, 5.98, (0, 3.42, 4.9), .35, None, .8); box(7.6, .4, .12, fr, (0, 3.35, 1.72)); [box(.36, .1, .1, mat(c, .8), (x, 3.3, 1.83), bevel=.03) for x, c in ((-2, "#FFFFFF"), (-1.4, "#FFD84D"), (1.8, "#FF6B5E"))]
    p = person(m_skin="#E0AE8C", shirt="#7A6A58", trouser="#33303A", hair="#2A1E18", h=3.1, tash=False, arm=(.15, 2.0)); w = 46; bake(p, n, lambda f: dict(loc=(mix(4.6, 2.5, smooth(f / w)), mix(.6, 1.6, smooth(f / w)), .07 * abs(math.sin(f * .33)) * (f < w)), rot=(0, .03 * math.sin(f * .33) * (f < w), mix(-1.1, pi - .55, smooth(f / (w + 6))))))
    dk = wood("#5A2F1C", "#8A5230", "#B0774A", .35, name="deskw"); box(3.4, 1.5, .16, dk, (-2.6, -.6, 1.7), bevel=.04); [box(.18, .18, 1.7, dk, (-2.6 + x, -.6 + y, 0), z0=0) for x in (-1.5, 1.5) for y in (-.6, .6)]; [box(1.0, .72, .05, mat("#F4EFE0", .8), (-2.9 + .05 * i, -.7 + .03 * i, 1.81 + .05 * i), (0, 0, .1 * i)) for i in range(5)]
    b, PR, _ = bomber(.17); b.location = (-1.75, -.6, 2.35); b.rotation_euler = (.0, .15, .6); capsule(.03, .5, mat("#C9CEDD", .3, .9), (-1.75, -.6, 1.78))
    area((-5, -5, 9), (0, 3, 4), 1700, 2.5, "#FFDDAE"); area((6, -3, 6), (0, 3, 3), 600, 2.2, "#9FB4FF"); area((0, .5, 9.5), (0, 3.6, 5), 500, 2, "#FFE8C8"); c = camera(29, 5); k = lambda f: smooth((f - 36) / 56)
    fly(c, n, lambda f: (mix(-2.6, .3, k(f)), mix(-9.6, -6.6, k(f)), mix(3.6, 4.6, k(f))), lambda f: (mix(.2, 0, k(f)), 3.4, mix(4.2, 4.75, k(f))), focus=lambda f: mix(12.6, 10, k(f)), roll=lambda f: mix(-.04, .015, f / n))


GREY = ("#8C90A3", "#7D8196", "#9A9EB0")


def shopfront(loc=(0, 5, 0)):
    e = empty(loc); w = mat("#F7EBD3", .7); box(8.4, 3, 6.4, w, (0, 1.5, 0), z0=0, bevel=.08, parent=e); box(5.6, .2, 2.7, mat("#27304F", .15, coat=.6), (-.9, -.02, 2.3), parent=e, bevel=.05); box(1.7, .2, 3.7, mat("#7A4224", .5), (2.9, -.02, 0), z0=0, bevel=.05, parent=e); box(8.0, .3, 1.15, mat("#2E7BE0", .5), (0, -.12, 5.5), bevel=.08, parent=e); text("SHOP", .86, mat("#FFFFFF", .4, emit=.5), (0, -.28, 5.48), depth=.04, parent=e)
    for i in range(10): box(.82, 1.7, .10, mat("#E5484D" if i % 2 else "#FFFFFF", .7), (-3.7 + i * .822, -.75, 4.15), (.42, 0, 0), .03, parent=e)
    sh = random.Random(3); [box(.42, .3, sh.uniform(.3, .6), mat(("#FFC83D", "#58D68A", "#FF8FA8", "#6F8CFF")[(i + j) % 4], .5), (-3.3 + i * .6, -.12, 1.35 + j * 1.05), z0=0, bevel=.03, parent=e) for i in range(9) for j in range(2)]; return e


def street(): reset(); sky([(-1, "#C98A5A"), (0, "#FFE0B0"), (.2, "#9CD0F2"), (1, "#4A9BE0")], .9); box(90, 60, 1, mat("#D8B98A", .85), (0, 6, -.5)); box(90, 40, 1, mat("#C9A574", .9), (0, 26, -.45)); [building(i, 9, 7, 13 + (i * 5) % 8).__setattr__("location", (-31 + i * 10.5, 16, 0)) for i in range(7)]


CUST = [(-3.2, 2.0), (-2.0, 2.6), (-.7, 2.1), (.6, 2.7), (1.9, 2.0), (3.1, 2.6), (-2.7, .4), (-1.4, .9), (0, .3), (1.4, .9), (2.7, .3), (-.8, -1.0), (.9, -1.1)]


def shop(n):
    """Thirteen customers who stay, all of them talking."""
    street(); shopfront(); assert len(CUST) == 13; sk = ("#8D5A3B", "#C98F68", "#6E4429", "#D9A17C"); sh = ("#2E7BE0", "#E5484D", "#2FA86A", "#F2A01E", "#8E4FD0", "#2FB7A3", "#FF8FA8")
    for i, (x, y) in enumerate(CUST): p = person(m_skin=sk[i % 4], shirt=sh[i % 7], trouser="#2A3A66", h=1.75, tash=i % 2 == 0, arm=(2.4 if i % 3 == 0 else .2, 1.4 if i % 2 else .2)); bake(p, n, lambda f, x=x, y=y, i=i: dict(loc=(x, y, .13 * abs(math.sin(f * .22 + i * 1.7))), rot=(0, .04 * math.sin(f * .2 + i), .5 * math.sin(i * 2.3) + .15 * math.sin(f * .08 + i))))
    T = (("Discount?", -2.2, .9, 3.4, 26), ("More colours!", 1.6, .4, 4.15, 34), ("Good shop!", -1.6, -.6, 2.45, 42), ("Too slow!", 1.9, -.8, 2.95, 50), ("One more!", 0, 1.6, 5.05, 58)); C = ("#FFFFFF", "#FFE48A", "#C9F7D8", "#FFD0D8", "#D8E2FF")
    for i, (t, x, y, z, h) in enumerate(T): b = bubble(t, max(2.1, len(t) * .235), .86, .34, C[i], tail=(-1) ** i); bake(b, n, lambda f, x=x, y=y, z=z, h=h, i=i: dict(loc=(x, y - 1.0, z + .06 * math.sin(f * .13 + i)), rot=(0, .03 * math.sin(f * .2 + i), 0), scale=max(.001, back((f - h) / 7))))
    sunlight((.75, .0, .5), 3.2, "#FFE9C4", .02); area((-6, -9, 8), (0, 1, 2), 1300, 4, "#FFF1D8"); c = camera(29, 6); fly(c, n, lambda f: (mix(-3.0, 1.2, smooth(f / n)), mix(-10.5, -10.0, smooth(f / n)), mix(2.2, 3.5, smooth(f / n))), lambda f: (0, 1.5, mix(2.5, 2.8, smooth(f / n))), focus=lambda f: 11, roll=lambda f: mix(-.04, .03, f / n))


def leave(n):
    """Three grey customers walk away. No bubble, no word."""
    street(); shopfront(); sh = ("#2E7BE0", "#E5484D", "#2FA86A", "#F2A01E", "#8E4FD0", "#2FB7A3", "#FF8FA8")
    for i, (x, y) in enumerate(CUST[:11]): p = person(m_skin=("#8D5A3B", "#C98F68")[i % 2], shirt=sh[i % 7], trouser="#2A3A66", h=1.75, tash=i % 2 == 0, arm=(2.4 if i % 3 == 0 else .2, .2)); bake(p, n, lambda f, x=x, y=y, i=i: dict(loc=(x, y, .13 * abs(math.sin(f * .22 + i * 1.7))), rot=(0, 0, pi + .4 * math.sin(i))))
    for i, (x, h0) in enumerate(((-1.6, 0), (.1, 5), (1.7, 11))): g = GREY[i]; p = person(m_skin=g, shirt=g, trouser="#6B6F84", hair="#5C6076", h=1.9, tash=False, arm=(.1, .1), look_up=-.25); bake(p, n, lambda f, x=x, h0=h0, i=i: dict(loc=(x * mix(1, 1.35, f / n), -1.4 - .075 * f - i * .35, .07 * abs(math.sin(f * .3 + i))), rot=(.06, .05 * math.sin(f * .3 + i), .08 * (x))))
    sunlight((.75, .0, .5), 2.3, "#FFD9A8", .02); area((-6, -11, 7), (0, -4, 1), 900, 4, "#B9C4FF"); c = camera(30, 2.8); fly(c, n, lambda f: (mix(.8, -.3, smooth(f / n)), mix(-10.8, -13.0, smooth(f / n)), mix(2.4, 2.1, f / n)), lambda f: (0, 0, mix(2.2, 1.9, f / n)), focus=lambda f: mix(9.0, 6.8, f / n), roll=lambda f: mix(.03, -.02, f / n))


def screen(n):
    reset(); desk("#24307A"); e, h = tablet("trading-sales-1600", 5.0, (530, 275, 1400, 870), 1.05); bake(e, n, lambda f: dict(rot=(-.05, 0, mix(-.5, 0, smooth((f - 10) / 46)) + .012 * math.sin(f * .05))))
    for i, (x, c, sk) in enumerate(((-1.45, "#2E7BE0", "#8D5A3B"), (0, "#F2A01E", "#C98F68"), (1.45, "#2FA86A", "#6E4429"))):
        h0 = 52 + i * 9
        for s, vis in ((c, True), (GREY[i], False)): p = person(m_skin=sk if vis else GREY[i], shirt=s, trouser="#2A3A66" if vis else "#6B6F84", hair="#17120F" if vis else "#5C6076", h=1.05, tash=vis and i != 1, arm=(2.5, .2) if vis else (.1, .1)); bake(p, n, lambda f, x=x, vis=vis, h0=h0: dict(loc=(x, -2.0, .25 * max(0, math.sin((f - h0) / 12 * pi)) * (0 < f - h0 < 12)), rot=(0, 0, .1 * x), scale=(1 if (f >= h0) == vis else .001) * back(min(1, .3 + f / 8))))
    ph = plate("CALL", 1.5, .62, "#35C978", "#FFFFFF", .36); bake(ph, n, lambda f: dict(loc=(0, -.9, 4.15 + .06 * math.sin(f * .2)), rot=(0, .10 * math.sin(f * 1.6) * (40 < f < 75), 0), scale=max(.001, back((f - 36) / 8) * (1 - smooth((f - 84) / 8)))))
    three(1.0, 0, 2.2); k = lambda f: smooth((f - 60) / 40); c = camera(30, 4); fly(c, n, lambda f: (mix(mix(-2.6, -1.0, smooth(f / 50)), 0, k(f)), mix(-12.4, -9.4, k(f)), mix(3.4, 2.7, k(f))), lambda f: (0, 0, mix(2.2, 1.95, k(f))), focus=lambda f: mix(11.6, 9.3, k(f)), roll=lambda f: mix(-.04, 0, smooth(f / 50)), shake=.001)


SHOTS = dict(planes=planes, holes=holes, engine=engine, sea=sea, board=board, shop=shop, leave=leave, screen=screen, loop=loop)
