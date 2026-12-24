"""Reel 035: the comma that was not there."""
import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "r3d"))
from farm import *


def notes(n, N, birth, seed=3, up=.16, life=70, spread=2.2, off=0):
    """Banknotes on the wind."""
    p = os.path.join(TMP, "note2.png"); note_texture(p); rnd = random.Random(seed); S = [(rnd.uniform(0, life), [rnd.gauss(0, 1) for _ in range(3)], [rnd.uniform(-3, 3) for _ in range(3)], [rnd.uniform(-.14, .14) for _ in range(3)]) for _ in range(N)]; pos = np.zeros((n + 2, N, 3), np.float32); rot = np.zeros((n + 2, N, 3), np.float32)
    for f in range(n + 2):
        for i, (b, a, r, w) in enumerate(S): t = (f + off + b) % life; k = t / life; pos[f, i] = [birth[0] + a[0] * spread * (.2 + k) + 3.5 * k * k + .3 * math.sin(t * .15 + i), birth[1] + a[1] * spread * (.2 + k), birth[2] + up * t + .3 * a[2] + .25 * math.sin(t * .2 + i)]; rot[f, i] = [q + v * t for q, v in zip(r, w)]
    m = imat(p, .7); g = obj(mesh("note", cube_v(.62, .012, .27), CUBE_F, m, uv=[(0, 0), (0, 1), (1, 1), (1, 0), (0, 0), (1, 0), (1, 1), (0, 1)] + [(0, 0), (1, 0), (1, 1), (0, 1)] * 4)); return instances(pos, rot, [0] * N, [g])


def dairy(n, off, law=False):
    """The opening: a comma as big as the barn, and the money leaving."""
    reset(); sky(SKY, .85); z = hills(3); g = lambda f: f + off
    b = barn(.95); b.location = (-6.5, 15, 0); b.rotation_euler = (0, 0, .35); c = comma(1.75); bake(c, n, lambda f: dict(loc=(.55, 4.2, 3.05 + .10 * math.sin(g(f) * .05)), rot=(-.05, .05 * math.sin(g(f) * .04), -.25 + .10 * math.sin(g(f) * .03))))
    t, W = truck(); t.location = (6.3, 9.5, 0); t.rotation_euler = (0, 0, .45)
    for i, (x, y, r, k) in enumerate(((-3.0, .6, .5, 1.0), (3.6, 1.4, -.7, 1.05), (-4.7, 5.0, 1.0, 1.0), (1.4, -.9, .2, .95), (5.8, 4.6, -1.0, 1.0), (-1.4, 9.6, 2.6, 1.0))): e, h = cow(i + 1, k); e.location = (x, y, 0); e.rotation_euler = (0, 0, r); bake(h, n, lambda f, i=i: dict(rot=(-.25 + .10 * math.sin(g(f) * .09 + i) - .2 * (i == 3), 0, .25 * math.sin(g(f) * .05 + i * 2))))
    fence([(-16 + i * 3.2, 20.5 + 1.2 * math.sin(i * .5), 0) for i in range(12)]); notes(n, 170, (1.2, 5.6, 4.0), off=off); [cloud((x, y, h), s, i) for i, (x, y, h, s) in enumerate(((-34, 90, 34, 10), (26, 110, 40, 12), (50, 80, 26, 8), (-60, 120, 48, 13)))]
    if law:
        bk = empty(); cv = mat("#7A1F24", .45, coat=.3); pg = mat("#FBF7EA", .8); box(5.4, .9, 7.2, cv, (0, 0, 0), z0=0, bevel=.12, parent=bk); box(5.0, .74, 6.9, pg, (.24, 0, .15), z0=0, parent=bk); box(5.42, .08, 7.2, cv, (0, -.46, 0), z0=0, bevel=.03, parent=bk); gd = mat("#F2C14A", .25, .8); text("THE", .8, gd, (0, -.52, 5.7), depth=.03, parent=bk); text("LAW", 1.9, gd, (0, -.52, 4.2), depth=.03, parent=bk); box(3.6, .05, .08, gd, (0, -.52, 2.9), parent=bk)
        h0 = 128; bake(bk, n, lambda f: dict(loc=(-5.0, 6.6, 11 * inn(1 - clamp((f - h0 + 12) / 12), 2) + .35 * bounce((f - h0) / FPS, .15)), rot=(0, 0, .22), scale=.001 if f < h0 - 12 else 1))
    sunlight((.80, .0, .55), 3.4, "#FFE9C4", .02); area((-7, -8, 9), (0, 3, 2.5), 1300, 4, "#FFF1D8"); cm = camera(27, 9)
    if law: k = lambda f: smooth((f - 92) / 44)
    else: k = lambda f: 0
    u = lambda f: g(f) / 170
    fly(cm, n, lambda f: (mix(2.4 - 1.4 * u(f), -2.4, k(f)), mix(-11.2 - 1.2 * u(f), -12.6, k(f)), mix(2.0 + .5 * u(f), 2.7, k(f))), lambda f: (mix(.2, -2.2, k(f)), 4, mix(3.0 + .1 * u(f), 3.7, k(f))), focus=lambda f: mix(15, 17.5, k(f)), roll=lambda f: mix(-.03, .02, u(f)))


def comma_(n): dairy(n, 0, True)
def loop(n): dairy(n, -n)


def words(n):
    """One sentence, two meanings. The comma drops in, then it is taken away."""
    reset(); desk("#24307A"); a0 = lambda f: smooth((f - 118) / 14) * (1 - smooth((f - 206) / 12)); jn = lambda f: smooth((f - 212) / 12)
    def tone(name, keys):
        m = bpy.data.materials.new(name); m.use_nodes = True; b = m.node_tree.nodes["Principled BSDF"]; b.inputs["Roughness"].default_value = .32; b.inputs["Coat Weight"].default_value = .5; c = b.inputs["Base Color"]
        for f, q in keys: c.default_value = lin(q); c.keyframe_insert("default_value", frame=f)
        return m
    m1 = tone("t1", ((0, "#F4F6FF"), (120, "#F4F6FF"), (132, "#2FB7A3"), (208, "#2FB7A3"), (220, "#F2B632"))); m2 = tone("t2", ((0, "#F4F6FF"), (120, "#F4F6FF"), (132, "#6F8CFF"), (208, "#6F8CFF"), (220, "#F2B632"))); ink = mat("#14161F", .5)
    def tile(t, w, h, m, x, z, h0, up): 
        e = empty(); box(w, .3, h, m, bevel=.1, seg=4, parent=e); text(t, h * .60, ink, (0, -.155, 0), depth=.02, bevel=.004, parent=e); bake(e, n, lambda f: dict(loc=(x, 0, z + up * .46 * a0(f) - up * .12 * jn(f) + 5 * inn(1 - clamp((f - h0 + 9) / 9), 2) + .16 * bounce((f - h0) / FPS, .13)), rot=(0, .012 * math.sin(f * .07 + z), 0), scale=.001 if f < h0 - 9 else 1)); return e
    tile("PACKING", 4.3, 1.05, m1, 0, 5.55, 40, 1); tile("FOR SHIPMENT", 4.3, .92, m1, -.0, 4.45, 56, 1); tile("OR DISTRIBUTION", 4.9, .92, m2, 0, 3.05, 78, -1)
    c = comma(.40); bake(c, n, lambda f: dict(loc=(2.62, -.55, 4.10 + 5.5 * inn(1 - clamp((f - 106) / 12), 2) + .3 * bounce((f - 118) / FPS, .13) + (7 * inn((f - 200) / 16, 2) if f > 200 else 0)), rot=(0, .10 * math.sin(f * .1) + (.12 * (f - 200) if f > 200 else 0), 0), scale=.001 if f < 106 or f > 220 else 1))
    for t, col, x, z, h0, h1, ik in (("JOB 1", "#2FB7A3", 0, 6.85, 146, 204, "#FFFFFF"), ("JOB 2", "#6F8CFF", -1.45, 3.44, 166, 204, "#FFFFFF"), ("1 JOB: PACKING", "#F2B632", 0, 6.75, 236, 999, "#2A1600")): p = plate(t, 1.7 if len(t) < 7 else 4.2, .72, col, ik); bake(p, n, lambda f, x=x, z=z, h0=h0, h1=h1: dict(loc=(x, -.4, z), scale=max(.001, back((f - h0) / 8) * (1 - smooth((f - h1) / 6)))))
    three(1.2, 0, 4); area((0, -9, 4), (0, 0, 4.2), 380, 5); cm = camera(31, 4.5); fly(cm, n, lambda f: (mix(-2.0, 1.5, smooth(f / n)), mix(-10.8, -9.9, smooth(f / n)), mix(3.6, 4.7, smooth(f / n))), lambda f: (.22, 0, mix(4.0, 3.9, smooth(f / n))), focus=lambda f: mix(10.8, 10.0, smooth(f / n)), roll=lambda f: mix(-.03, .02, smooth(f / n)))


def trucks(n):
    """They drove."""
    reset(); sky(SKY, .9); z = hills(8, flat=9, amp=4.2); box(600, 5.6, .06, mat("#4A4F5E", .85), (0, 0, .02)); wh = mat("#F4EFE2", .7); [box(1.5, .13, .02, wh, (-120 + i * 3.4, 0, .065)) for i in range(72)]; [box(600, .12, .02, wh, (0, s * 2.6, .065)) for s in (-1, 1)]
    v = -.34
    for i, col in enumerate(("#2E7BE0", "#E5484D", "#2FA86A", "#F2A01E", "#8E4FD0")):
        t, W = truck("MILK", col); x0 = 12 + i * 8.6; bake(t, n, lambda f, x0=x0, i=i: dict(loc=(x0 + v * f, -1.15, .06 + .025 * abs(math.sin(f * .6 + i))), rot=(0, .008 * math.sin(f * .5 + i), 0))); [bake(w, n, lambda f: dict(rot=(0, v * f / .46, 0))) for w in W]; p = person(m_skin=("#8D5A3B", "#D9A17C")[i % 2], shirt="#F7F8FC", h=1.35, arm=(1.3, 1.3), tash=i % 2 == 0); p.parent = t; p.location = (-2.5, -.2, .9); p.rotation_euler = (0, 0, -pi / 2)
    fence([(-60 + i * 3.4, 4.6, 0) for i in range(36)]); rnd = random.Random(4)
    for i in range(9): e, h = cow(i, 1.0); e.location = (-30 + i * 6.5 + rnd.uniform(-1, 1), rnd.uniform(6.5, 10), 0); e.rotation_euler = (0, 0, rnd.uniform(-.6, .6)); bake(h, n, lambda f, i=i: dict(rot=(-.2, 0, .3 * math.sin(f * .06 + i))))
    b = barn(1.3); b.location = (-16, 32, 2); [cloud((x, y, h), s, i) for i, (x, y, h, s) in enumerate(((-34, 90, 30, 10), (20, 110, 36, 12), (-70, 100, 40, 10)))]
    sunlight((.85, .0, .4), 3.5, "#FFE9C4", .02); area((-8, -10, 8), (-6, 0, 1.6), 1200, 4, "#FFF1D8"); c = camera(29, 8); fly(c, n, lambda f: (mix(7, -12, f / n), mix(-9.6, -11.5, smooth(f / n)), mix(1.7, 3.2, smooth(f / n))), lambda f: (mix(10.5, -7.0, f / n), 0, mix(2.0, 1.9, f / n)), focus=lambda f: 9.6, roll=lambda f: mix(-.03, .03, f / n))


def court(n):
    """The gavel comes down for the drivers."""
    reset(); sky([(-1, "#1A120E"), (0, "#4A3226"), (1, "#1A120E")], .5); wd = wood("#3E1D0E", "#7A4224", "#A5673C", .32, name="court"); box(40, 24, 1, wd, (0, 4, -.5)); box(30, .5, 16, mat("#5A2F1C", .7), (0, 6.5, 0), z0=-1); st = mat("#EFE9DC", .5)
    for x in (-4.4, 4.4): lathe([(1e-3, 0), (.95, 0), (.95, .3), (.7, .45), (.62, 6.6), (.85, 6.9), (.95, 7.4), (1e-3, 7.4)], st, 40, (x, 5.2, 0))
    lathe([(1e-3, 0), (1.35, 0), (1.42, .1), (1.35, .34), (1.2, .42), (1e-3, .42)], wd, 64, (0, 0, 0)); g = empty(); gd = mat("#F2C14A", .22, .9); lathe([(1e-3, 0), (.52, 0), (.60, .08), (.60, .34), (.52, .42), (.52, 1.3), (.60, 1.38), (.60, 1.64), (.52, 1.72), (1e-3, 1.72)], wd, 48, (0, 0, -.86), parent=g); [ring(.57, .05, gd, (0, 0, s * .36), parent=g) for s in (-1, 1)]; capsule(.12, 3.4, wd, (.4, 0, 0), (0, pi / 2, 0), parent=g)
    h = 45; an = lambda f: (-.95 - .15 * math.sin(f * .1)) * (1 - inn(clamp((f - h + 7) / 7), 2)) if f < h else -.16 * bounce((f - h) / FPS, .16)
    bake(g, n, lambda f: (lambda a: dict(loc=(3.9 - 3.9 * math.cos(a), 0, 1.30 - 3.9 * math.sin(a)), rot=(0, -a if False else a * 1.0, 0)))(an(f)))
    s = plate("DRIVERS WIN", 5.0, 1.05, "#F2B632", "#2A1600"); bake(s, n, lambda f: dict(loc=(0, 1.8, 5.15 + 4 * inn(1 - clamp((f - h) / 9), 2) + .25 * bounce((f - h - 9) / FPS, .14)), rot=(-.04, 0, 0), scale=.001 if f < h else 1))
    area((-6, -7, 9), (0, 0, 1.5), 1300, 2.4, "#FFE0B8"); area((7, -4, 5), (0, 0, 1.5), 700, 2.2, "#8FA8FF"); area((0, 3, 10), (0, 4, 4), 700, 3, "#FFB45E"); c = camera(29, 4); fly(c, n, lambda f: (mix(-3.4, .8, smooth(f / n)), mix(-9.0, -11.2, smooth(f / n)), mix(2.3, 3.5, smooth(f / n)) + .22 * bounce((f - h) / FPS, .09)), lambda f: (mix(.6, 0, smooth(f / n)), 0, mix(1.7, 2.75, smooth(f / n))), focus=lambda f: mix(9, 11.4, smooth(f / n)), roll=lambda f: mix(-.05, .02, smooth(f / n)) + .015 * math.exp(-max(0, f - h) / 5) * math.sin(f * 1.6) * (f > h))


def crowd(n):
    """Exactly 127 drivers."""
    reset(); sky(SKY, .9); hills(5, flat=26); rnd = random.Random(6); pr = []
    for i in range(8): p = person(m_skin=("#8D5A3B", "#D9A17C", "#6E4429", "#C98F68")[i % 4], shirt=("#2E7BE0", "#E5484D", "#2FA86A", "#F2A01E", "#8E4FD0", "#F7F8FC", "#FF8FA8", "#2FB7A3")[i], trouser="#2A3A66", tash=i % 3 == 0, arm=(2.7, 2.6), look_up=.25); cp = mat("#F7F8FC", .6); ball(.17, cp, (0, .01, 1.56), (1, 1, .62), parent=p); box(.22, .16, .03, cp, (0, -.19, 1.56), (.1, 0, 0), .01, parent=p); pr.append(merge(p))
    P = []; row = 0
    while len(P) < 127:
        k = 7 + row
        for i in range(k):
            if len(P) < 127: P.append(((i - (k - 1) / 2) * 1.12 + rnd.uniform(-.12, .12), row * 1.35 + rnd.uniform(-.12, .12), 0))
        row += 1
    assert len(P) == 127; ph = [rnd.uniform(0, 6.28) for _ in P]; pos = np.array([[(x, y, .42 * abs(math.sin(f * .19 + p))) for (x, y, _), p in zip(P, ph)] for f in range(n + 2)], np.float32); rot = np.array([[(0, .08 * math.sin(f * .15 + p), .15 * math.sin(p * 3)) for p in ph] for f in range(n + 2)], np.float32); instances(pos, rot, [rnd.randrange(8) for _ in P], pr)
    p = os.path.join(TMP, "note2.png"); note_texture(p); N = 260; S = [(rnd.uniform(-9, 9), rnd.uniform(-2, 13), rnd.uniform(0, 9), rnd.uniform(-3, 3), rnd.uniform(-.1, .1)) for _ in range(N)]; ps = np.array([[(x + .4 * math.sin(f * .1 + r), y, (z - .055 * f) % 9 + .2) for x, y, z, r, w in S] for f in range(n + 2)], np.float32); rs = np.array([[(r + w * f * 1.3, w * f, r * 2 + w * f) for x, y, z, r, w in S] for f in range(n + 2)], np.float32); g = obj(mesh("note", cube_v(.5, .01, .22), CUBE_F, imat(p, .7), uv=[(0, 0), (0, 1), (1, 1), (1, 0), (0, 0), (1, 0), (1, 1), (0, 1)] + [(0, 0), (1, 0), (1, 1), (0, 1)] * 4)); instances(ps, rs, [0] * N, [g])
    t, _ = truck("MILK", "#2E7BE0"); t.location = (-3.0, 17.5, 0); t.scale = (1.5,) * 3; sunlight((.8, .0, .5), 3.4, "#FFE9C4", .02); area((-7, -9, 9), (0, 3, 1), 1200, 4, "#FFF1D8"); c = camera(28); fly(c, n, lambda f: (mix(-2.4, 2.4, smooth(f / n)), mix(-7.0, -11.5, smooth(f / n)), mix(2.2, 8.4, smooth(f / n))), lambda f: (0, mix(4, 5.5, smooth(f / n)), mix(1.4, .4, smooth(f / n))), roll=lambda f: mix(-.05, .03, smooth(f / n)))


def quote_tex():
    from PIL import Image, ImageDraw, ImageFont
    p = os.path.join(TMP, "quote.png"); im = Image.new("RGB", (900, 1240), "#FDFCF7"); d = ImageDraw.Draw(im); F = lambda s: ImageFont.truetype(FONT, s); d.rectangle([0, 0, 900, 150], fill="#1D2A66"); d.text((50, 76), "QUOTATION", font=F(84), fill="#FFFFFF", anchor="lm")
    for y in (200, 236): d.rounded_rectangle([50, y, 400 - (y - 200) * 2, y + 16], 8, fill="#AAB0C6")
    for j, (a, b) in enumerate((("Steel pipes, 200", "₹1,80,000"), ("Fittings, 50", "₹22,500"), ("GST 18%", "₹36,450"))): y = 330 + j * 118; d.line([(50, y + 84), (850, y + 84)], fill="#C9CEDD", width=4); d.text((50, y + 34), a, font=F(46), fill="#14161F", anchor="lm"); d.text((850, y + 34), b, font=F(46), fill="#14161F", anchor="rm")
    d.rounded_rectangle([30, 720, 870, 900], 24, fill="#FFE48A", outline="#E5484D", width=9); d.text((450, 772), "Transport", font=F(66), fill="#14161F", anchor="mm"); d.text((450, 846), "as applicable", font=F(66), fill="#14161F", anchor="mm"); d.text((50, 1010), "Total", font=F(64), fill="#14161F", anchor="lm"); d.text((850, 1010), "₹2,38,950", font=F(64), fill="#14161F", anchor="rm")
    for y in (1100, 1136): d.rounded_rectangle([50, y, 620, y + 14], 7, fill="#C4C9DA")
    im.save(p); return p


def quote(n):
    """One line on a quotation, two people, two answers."""
    assert 180000 + 22500 == 202500 and round(202500 * .18) == 36450 and 202500 + 36450 == 238950; reset(); desk("#24307A"); o = empty((0, .4, .1), (-.09, 0, 0)); box(4.7, .12, 6.4, mat("#FFFFFF", .7), z0=0, bevel=.04, parent=o); picture(quote_tex(), 4.6, 6.34, (0, -.066, 3.2), .15, o, .8)
    A = person(m_skin="#8D5A3B", shirt="#2FB7A3", trouser="#2A3A66", h=2.3, arm=(.2, 1.7)); B = person(m_skin="#C98F68", shirt="#FF8A5B", trouser="#2A3A66", h=2.3, tash=False, arm=(1.7, .2)); bake(A, n, lambda f: dict(loc=(-2.5, -1.5, .04 * abs(math.sin(f * .2)) * (f > 84)), rot=(0, .03 * math.sin(f * .13), .65 - .5 * smooth((f - 100) / 12)))); bake(B, n, lambda f: dict(loc=(2.5, -1.5, .04 * abs(math.sin(f * .22)) * (f > 104)), rot=(0, .03 * math.sin(f * .12 + 1), -.65 + .5 * smooth((f - 100) / 12))))
    for t, c, x, z, h, s in (("INCLUDED", "#58D68A", -1.35, 4.15, 86, -1), ("EXTRA", "#FF8FA8", 1.45, 4.95, 106, 1)): b = bubble(t, 2.5, 1.15, .45, c, tail=s); bake(b, n, lambda f, x=x, z=z, h=h, s=s: dict(loc=(x, -1.9, z + .05 * math.sin(f * .1 + x)), rot=(0, .04 * math.sin(f * .3 + x) * (f > 125), -.10 * s), scale=max(.001, back((f - h) / 8) * (1 + .06 * math.exp(-(((f - 125) % 22) / 4)) * (f > 125) * (s if False else 1)))))
    three(1.25, 0, 3); area((0, -9, 4), (0, 0, 3), 320, 4); c = camera(31, 4.5); k = lambda f: smooth((f - 26) / 34); q = lambda f: smooth((f - 76) / 20)
    fly(c, n, lambda f: (mix(mix(-2.6, .2, k(f)), 0, q(f)), mix(mix(-12.4, -8.4, k(f)), mix(-12.2, -11.0, smooth((f - 100) / 100)), q(f)), mix(mix(4.6, 2.7, k(f)), 3.2, q(f))), lambda f: (0, 0, mix(mix(3.2, 2.35, k(f)), 2.75, q(f))), focus=lambda f: mix(mix(12.6, 8.6, k(f)), 10.2, q(f)), roll=lambda f: mix(-.04, .02, smooth(f / n)))


def screen(n):
    reset(); desk("#24307A"); e, h = tablet("trading-sales-1600", 5.0, (690, 262, 1590, 830), 1.05); bake(e, n, lambda f: dict(rot=(-.05, 0, mix(-.5, 0, smooth((f - 14) / 46)) + .012 * math.sin(f * .05))))
    for i, (t, a, c) in enumerate((("GOODS", -1.7, "#FFFFFF"), ("TRANSPORT", 0, "#FFC83D"), ("GST", 1.8, "#FFFFFF"))): p = plate(t, 1.9, .62, c, "#14161F"); h0 = 2 + i * 7; bake(p, n, lambda f, a=a, h0=h0: (lambda k: dict(loc=(mix(a, 0, k), mix(-3.0, -.3, k), mix(4.7, 2.0, k)), rot=(0, 0, k * a * .4), scale=max(.001, 1 - k) * back(f / 7 if f > 0 else 0)))(inn(clamp((f - 16 - h0) / 24), 2)))
    three(1.0, 0, 2.2); k = lambda f: smooth((f - 44) / 44); c = camera(30, 4); fly(c, n, lambda f: (mix(mix(-2.6, -1.2, smooth(f / 50)), 0, k(f)), mix(-12.4, -9.0, k(f)), mix(3.4, 2.3, k(f))), lambda f: (0, 0, mix(2.4, 1.85, k(f))), focus=lambda f: mix(11.6, 8.8, k(f)), roll=lambda f: mix(-.04, 0, smooth(f / 50)), shake=.001)


SHOTS = dict(comma=comma_, words=words, trucks=trucks, court=court, crowd=crowd, quote=quote, screen=screen, loop=loop)
