"""Reel 031: two units, one spacecraft."""
import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "r3d"))
from space import *
NIGHT = [(-1, "#05060F"), (0, "#0A0E24"), (.5, "#0D1030"), (1, "#05060F")]
DIR = Vector((.80, .10, -.42)).normalized()                             # where it is falling


def fall(n, off, heat):
    """The fall itself. off = frames after frame 0 of the Reel, so the last shot runs straight into the first."""
    reset(); sky(NIGHT, .8, stars=1.4); m = planet(60, (4, 48, -64), MARS, "#FF7A3C", 1.2, 5, .5); bake(m, n, lambda f: dict(rot=(.0, (f + off) * .0011, .4)))
    e, w = craft(1.0); br = 78
    bake(e, n, lambda f: dict(loc=(.05 * math.sin(f * 1.9) * heat(f), 0, .05 * math.sin(f * 2.7 + 1) * heat(f)), rot=(.25 + .05 * math.sin((f + off) * .05), -.62 + .06 * math.sin((f + off) * .07) + .02 * math.sin(f * 2.1) * heat(f), .55)))
    q = DIR.to_track_quat("-Z", "Y").to_euler()
    prof = [(0, -1.35), (.30, -1.31), (.62, -1.17), (.92, -.90), (1.16, -.52), (1.34, -.05), (1.45, .55), (1.50, 1.2), (1.47, 2.0), (1.36, 2.9), (1.18, 3.9), (.95, 5.0), (.68, 6.1), (.38, 7.1), (0, 8.0)]; P = []
    for u in np.linspace(0, 14, 71): j = min(13, int(u)); t = smooth(u - j) * .0 + (u - j); P.append((max(1e-3, mix(prof[j][0], prof[j + 1][0], t)), mix(prof[j][1], prof[j + 1][1], t)))
    for k, (c, s, st, no, base) in enumerate((("#FF2E08", 1.45, 1.7, 2.6, .10), ("#FF6A12", 1.22, 1.8, 3.4, .16), ("#FFA63A", 1.0, 1.8, 4.2, .16))):
        g = lathe([(r_ * s, z * s) for r_, z in P], glow(c, st, .05, (.62, .72, .80)[k], (.94, .97, 1.)[k], base, no, f"plasma{k}", .22), 96, rot=q)
        fl = g.data.materials[0].node_tree.nodes.get("flow"); em = [x for x in g.data.materials[0].node_tree.nodes if x.type == "EMISSION"][0].inputs[1]
        nt = g.data.materials[0].node_tree; mx = [x for x in nt.nodes if x.type == "MIX_SHADER"][0]; lk = mx.inputs[0].links[0]; sk = lk.from_socket; nt.links.remove(lk); mu = nt.nodes.new("ShaderNodeMath"); mu.operation = "MULTIPLY"; nt.links.new(sk, mu.inputs[0]); nt.links.new(mu.outputs[0], mx.inputs[0])   # cold flame is invisible, not black
        for f in range(-1, n + 2):
            mu.inputs[1].default_value = clamp(heat(f) / .3); mu.inputs[1].keyframe_insert("default_value", frame=f)
            em.default_value = st * max(.3, heat(f)) * (1 + .18 * math.sin(f * 1.3 + k) + .12 * math.sin(f * 2.9)); em.keyframe_insert("default_value", frame=f)
            if fl: fl.inputs["Location"].default_value = (0, 0, -(f + off) * .06); fl.inputs["Location"].keyframe_insert("default_value", frame=f)
        bake(g, n, lambda f: dict(scale=max(.001, .55 + .45 * heat(f)) * (1 + .02 * math.sin(f * 1.7 + k))))
    embers(n, 420, lambda f: (0, 0, 0), tuple(-DIR * .30), .035, spread=1.5, life=(14, 44), on=lambda f: heat(max(0, f)) ** 2)
    L = area(tuple(DIR * 3.2 + Vector((0, -1.4, 0))), (0, 0, 0), 900, 1.4, "#FF8A3A"); L2 = area((-4, -6, 5), (0, 0, 0), 520, 2, "#8FA8FF"); area((5, -5, 6), (0, 0, 0), 360, 1.6, "#FFE0B8"); sunlight((.7, .5, 0), 3.4, "#FFE3C4", .02)
    for f in range(-1, n + 2): L.data.energy = 1500 * heat(f) * (1 + .2 * math.sin(f * 1.9)); L.data.keyframe_insert("energy", frame=f)
    return e, w


def cam_burn(n, off, tot=128):
    c = camera(30, 4); t = lambda f: smooth((f + off) / tot) if off >= 0 else -smooth(-(f + off) / 70)
    fly(c, n, lambda f: (mix(-2.2, 2.6, .35 + .65 * t(f)), mix(-9.6, -7.6, max(-1, t(f))), mix(1.4, .3, t(f))), lambda f: (-.35, 0, -.35), roll=lambda f: mix(.10, -.06, t(f)), shake=.004 if off >= 0 else .001)


def burn(n): fall(n, 0, lambda f: 1.); cam_burn(n, 0)
def loop(n): fall(n, -n, lambda f: smooth((f - 8) / (n - 12))); cam_burn(n, -n)


def teams(n):
    """Two desks, two units, one spacecraft hanging between them. Nobody looks up."""
    reset(); desk("#1C2560"); w = wood(name="d", rough=.4)
    for s, col, word, unit, h0 in ((-1, "#E5484D", "POUNDS", "lb", 52), (1, "#2FB7A3", "METRIC", "N", 78)):
        x = s * 1.95; box(2.5, 1.1, .1, w, (x, .2, 1.15), bevel=.03); [box(.1, 1.0, 1.1, w, (x + q * 1.12, .2, 0), z0=0) for q in (-1, 1)]; sc = empty((x - s * .55, .1, 1.2), (0, 0, s * .25)); box(1.15, .07, .78, mat("#11131E", .3, .6, coat=.6), (0, 0, .5), bevel=.04, parent=sc); box(1.03, .02, .66, mat(col, .4, emit=1.6), (0, -.045, .5), parent=sc); box(.4, .3, .04, mat("#11131E", .4), (0, 0, .02), parent=sc); box(.08, .05, .2, mat("#11131E", .4), (0, .02, .1), parent=sc)
        p = person(shirt=col, trouser="#2A3A66", tash=s < 0, h=1.72, arm=(.7, .7)); bake(p, n, lambda f, x=x, s=s: dict(loc=(x + s * .62, .95, .30), rot=(0, .02 * math.sin(f * .16 + s), s * (-.45 + 2.6 * smooth((f - 116) / 18)))))
        b = slabword(word, 2.55, .86, col); bake(b, n, lambda f, x=x, h0=h0: dict(loc=(x, -.55, 4.35 + 3.2 * inn(1 - clamp((f - h0 + 9) / 9), 2) - .10 * bounce((f - h0) / FPS, .13)), rot=(0, .03 * math.sin(f * .1 + x), -.10 * (x > 0) + .10 * (x < 0)), scale=.001 if f < h0 - 9 else 1))
        [capsule(.012, 6, mat("#8A90A8", .5), (x + q * 1.0, -.5, 4.7), parent=None) for q in ()]
    e, _ = craft(.92); bake(e, n, lambda f: dict(loc=(-.45, .4, 5.75 + .10 * math.sin(f * .07)), rot=(.25, -.25 + .05 * math.sin(f * .06), .5 + f * .006)))
    three(1.1, 0, 3); area((0, -7, 8), (0, 0, 5.8), 420, 3); c = camera(31, 4); k = lambda f: smooth((f - 104) / 40)
    fly(c, n, lambda f: (mix(-1.6, 1.1, smooth(f / n)), mix(mix(-11.6, -11.2, smooth(f / 100)), -11.0, k(f)), mix(4.6, 3.6, smooth(f / n))), lambda f: (0, 0, mix(3.75, 3.35, k(f))), focus=lambda f: 11.2, roll=lambda f: mix(.03, -.02, smooth(f / n)))


def slabword(t, w, h, col, ink="#FFFFFF"):
    e = empty(); box(w, .26, h, mat(col, .32, coat=.5), bevel=.09, seg=4, parent=e); text(t, h * .52 if len(t) < 7 else w / len(t) * 1.45, mat(ink, .45), (0, -.135, 0), depth=.02, bevel=.004, parent=e); return e


def path(P, col, r=.07, emit=6, n=None, grow=None):
    """A dotted line; grow(f) = how much of it is drawn, 0..1."""
    m = mat(col, .4, emit=emit)
    for i, p in enumerate(P):
        o = ball(r, m, p, seg=12)
        if grow: bake(o, n, lambda f, i=i: dict(scale=max(.001, back(clamp((grow(f) * len(P) - i) / 2)))))


def cruise(n):
    """Earth to Mars. The green line is the plan, the red one is where it really goes."""
    reset(); sky(NIGHT, .9, stars=1.6); ea = planet(3.1, (-3.3, 2, -1.6), EARTH, "#4A9CFF", 1.6, 2.0, .15); ma = planet(5.2, (3.0, 31, 13.4), MARS, "#FF7A3C", 1.2, 2.6, .4, "#F6EDE4"); bake(ma, n, lambda f: dict(rot=(0, 0, f * .004))); bake(ea, n, lambda f: dict(rot=(0, 0, f * .006)))
    A, B = Vector((-1.2, .6, 1.1)), Vector((3.0, 23, 19.2)); C = Vector((-4.6, 10, 9.5)); bz = lambda t, d=0.: (1 - t) ** 2 * A + 2 * t * (1 - t) * C + t * t * B + Vector((1.0, 0, -3.0)) * d * t ** 1.3
    M = 54; path([bz(i / M) for i in range(1, M + 1)], "#19D97A", .070, 1.8, n, lambda f: 1.); u = lambda f: .06 + .84 * smooth(f / (n * 1.02)); path([bz(i / M, 1.) for i in range(1, M + 1)], "#FF2A1E", .095, 2.4, n, lambda f: u(f) - .02)
    e, _ = craft(.30); bake(e, n, lambda f: dict(loc=tuple(bz(u(f), 1.)), rot=(.4, -.3, .5 + f * .02), scale=.30 * (1 + 1.1 * u(f))))
    sunlight((.9, .55, 0), 4.2, "#FFE3C4", .02); area((-6, -8, 6), (0, 4, 3), 1600, 4, "#8FA8FF"); area((4, 14, 26), (2, 25, 15), 2600, 5, "#FFD9B0")
    c = camera(27); fly(c, n, lambda f: (mix(-.6, -3.8, smooth(f / n)), mix(-13.5, 3.5, smooth(f / n) ** 1.3), mix(3.2, 11.2, smooth(f / n))), lambda f: (mix(-.9, 2.0, smooth(f / n)), mix(8, 26, smooth(f / n)), mix(4.0, 15.2, smooth(f / n))), roll=lambda f: mix(-.08, .06, smooth(f / n)))


def low(n):
    """Skimming the planet: planned height in green, the real one in red."""
    reset(); sky(NIGHT, .9, stars=1.6); R_ = 30; O = Vector((0, 14, -31.5)); m = planet(R_, tuple(O), MARS, "#FF7A3C", 1.4, 4.2, .5); bake(m, n, lambda f: dict(rot=(0, -f * .0012, .3))); at = lambda a, h: tuple(O + Vector((math.sin(a) * (R_ + h), -14, math.cos(a) * (R_ + h)))) if False else (O.x + math.sin(a) * (R_ + h), O.y - 9.0, O.z + math.cos(a) * (R_ + h) * .985)
    path([at(-.30 + i * .0115, 5.0) for i in range(54)], "#19D97A", .060, 1.8); g = lambda f: smooth(f / 60); path([at(-.30 + i * .0115, 2.0) for i in range(54)], "#FF2A1E", .080, 2.6, n, lambda f: g(f) * .60)
    e, _ = craft(.78); bake(e, n, lambda f: dict(loc=at(-.30 + 54 * .0115 * (g(f) * .60 + .012), 2.0), rot=(.3, .15 + g(f) * .3, .45)))
    ar = mat("#FFB41E", .4, emit=1.6); x0 = -.02; o = box(.07, .07, 1, ar, at(x0 + .16, 2.2), z0=0); bake(o, n, lambda f: dict(scale=(1, 1, max(.001, 2.6 * back((f - 40) / 12)))))
    sunlight((.75, .6, 0), 4.0, "#FFE3C4", .02); area((-4, -6, 6), (0, 4, 1), 900, 3, "#8FA8FF")
    c = camera(30); fly(c, n, lambda f: (mix(-2.6, 1.2, smooth(f / n)), mix(-9.8, -8.4, smooth(f / n)), mix(4.6, 3.4, smooth(f / n))), lambda f: (mix(-1.0, .9, smooth(f / n)), 5, mix(1.6, 1.5, smooth(f / n))), roll=lambda f: mix(.09, -.05, smooth(f / n)))


def silent(n):
    """Pieces, cooling down. One light blinks, then it does not."""
    reset(); sky(NIGHT, .55, stars=1.8); m = planet(60, (-10, 62, -66), MARS, "#FF6A3E", .7, 5, .5); rnd = random.Random(4); g = mat("#F2A92E", .3, .9, coat=.3, bump=(9, .35)); pn = mat("#1B3FA8", .18, .4, coat=1.); wh = mat("#F1F3FA", .4); em = bpy.data.materials.new("hot"); em.use_nodes = True; b = em.node_tree.nodes["Principled BSDF"]; b.inputs["Base Color"].default_value = lin("#2A1510"); b.inputs["Emission Color"].default_value = lin("#FF4A12"); s = b.inputs["Emission Strength"]
    for f in range(-1, n + 2): s.default_value = 1.5 * (1 - smooth(f / 40)); s.keyframe_insert("default_value", frame=f)
    for i in range(34):
        p = Vector([rnd.gauss(0, q) for q in (1.0, 1.3, 1.1)]); v = p.normalized() * rnd.uniform(.006, .022); k = i % 5
        o = box(rnd.uniform(.4, .8), .04, rnd.uniform(.4, 1.0), pn if k < 2 else wh, bevel=.01) if k in (0, 1, 2) else box(rnd.uniform(.12, .5), rnd.uniform(.12, .4), rnd.uniform(.12, .5), g if k == 3 else em, bevel=.03); r0, w = [rnd.uniform(-3, 3) for _ in range(3)], [rnd.uniform(-.03, .03) for _ in range(3)]
        bake(o, n, lambda f, p=p, v=v, r0=r0, w=w: dict(loc=tuple(p + v * f), rot=[a + c * f for a, c in zip(r0, w)]))
    d = lathe([(1e-3, 0), (.25, .03), (.48, .13), (.62, .28), (.60, .28), (.46, .10), (.24, 0), (1e-3, -.03)], wh, 48); ld = bpy.data.materials.new("led"); ld.use_nodes = True; b = ld.node_tree.nodes["Principled BSDF"]; b.inputs["Base Color"].default_value = lin("#40100C"); b.inputs["Emission Color"].default_value = lin("#FF3B30"); q = b.inputs["Emission Strength"]; li = ball(.075, ld, (0, 0, .34), parent=d); pl = area((0, 0, 0), (0, 0, 1), 1, .2, "#FF3B30"); pl.parent = d; pl.location = (0, 0, .5)
    for f in range(-1, n + 2): v = 24 if f < 44 and (f // 7) % 2 == 0 else 0; q.default_value = v; q.keyframe_insert("default_value", frame=f); pl.data.energy = v * 1.6; pl.data.keyframe_insert("energy", frame=f)
    bake(d, n, lambda f: dict(loc=(.1 + f * .003, -1.7, .1), rot=(1.0 + f * .008, .3 + f * .006, .2)))
    sunlight((.9, .8, 0), 1.7, "#FFD3B0", .02); area((-5, -6, 4), (0, 0, 0), 330, 2.5, "#7F9CFF"); c = camera(32, 3.2); fly(c, n, lambda f: (mix(-.3, .5, f / n), mix(-5.6, -8.6, smooth(f / n)), mix(.5, .8, f / n)), lambda f: (0, 0, 0), focus=lambda f: mix(4.0, 7.0, smooth(f / n)), roll=lambda f: mix(-.05, .06, f / n))


def office(n):
    """Sales and accounts, back to back, each sure of its own number."""
    reset(); desk("#24307A"); w = wood(name="d", rough=.4)
    for s, col, word, num, h in ((-1, "#F2B632", "SALES", "₹4,80,000", 106), (1, "#4C7DF0", "ACCOUNTS", "₹4,08,000", 114)):
        x = s * 1.9; box(2.7, 1.2, .1, w, (x, 0, 1.0), bevel=.03); [box(.1, 1.1, .95, w, (x + q * 1.2, 0, 0), z0=0) for q in (-1, 1)]; b = slabword(word, 2.3, .56, col, "#2A1600" if s < 0 else "#FFFFFF"); b.location = (x, -.66, .56)
        mo = empty((x, .1, 1.05), (0, 0, -s * .10)); box(2.35, .12, 1.65, mat("#11131E", .3, .6, coat=.6), (0, 0, 1.12), bevel=.05, parent=mo); picture(sheet(word, num, col), 2.18, 1.48, (0, -.068, 1.12), 1.0, mo); box(.7, .5, .05, mat("#C9CEDD", .3, .8), (0, 0, .02), bevel=.02, parent=mo); box(.12, .08, .4, mat("#C9CEDD", .3, .8), (0, .06, .2), parent=mo)
        p = person(shirt=col, trouser="#2A3A66", tash=s > 0, h=1.72, arm=(.6, .6)); bake(p, n, lambda f, x=x, s=s: dict(loc=(x + s * 1.42, .55, .52), rot=(0, .025 * math.sin(f * .15 + s), s * -.55 + .10 * math.sin(f * .05))))
        t = slabword(num, 3.0, .86, "#FFFFFF" if s < 0 else "#FFFFFF", "#14161F"); bake(t, n, lambda f, s=s, x=x, h=h: dict(loc=(x * .52, -1.0 - .4 * (s > 0), 4.55 + (-.52 * s)), rot=(-.04, 0, .06 * s + .02 * math.sin(f * .3) * (f > h + 10)), scale=max(.001, back((f - h) / 8))))
    ne = text("≠" if False else "?", 1.2, mat("#FF4B3E", .3, emit=.3), (0, -1.6, 6.05), depth=.12); bake(ne, n, lambda f: dict(scale=max(.001, back((f - 128) / 8)), rot=(pi / 2, 0, .25 * math.sin(f * .12))))
    three(1.1, 0, 2.6); c = camera(31, 4); k = lambda f: smooth((f - 84) / 40)
    X = lambda f: mix(mix(-2.0, 1.9, smooth((f - 44) / 44)), 0, k(f)); fly(c, n, lambda f: (X(f) * .9, mix(-7.9, -11.4, k(f)), mix(2.8, 3.6, k(f))), lambda f: (X(f), 0, mix(1.85, 2.70, k(f))), focus=lambda f: mix(7.4, 10.8, k(f)), roll=lambda f: mix(-.03, .02, smooth(f / n)))


def sheet(word, num, col):
    from PIL import Image, ImageDraw, ImageFont
    p = os.path.join(TMP, f"sheet_{word}.png"); im = Image.new("RGB", (1120, 760), "#FFFFFF"); d = ImageDraw.Draw(im); F = lambda s: ImageFont.truetype(FONT, s); d.rectangle([0, 0, 1120, 96], fill=col); d.text((34, 48), f"{word.lower()}_sheet", font=F(52), fill="#14161F" if word == "SALES" else "#FFFFFF", anchor="lm"); rnd = random.Random(len(word))
    for j in range(8):
        y = 96 + j * 83; d.line([(0, y), (1120, y)], fill="#D5D9E6", width=3); hot = j == 3
        if hot: d.rectangle([0, y, 1120, y + 83], fill="#FFF1C4"); d.text((34, y + 42), "Customer A", font=F(46), fill="#14161F", anchor="lm"); d.text((1086, y + 42), num, font=F(56), fill="#14161F", anchor="rm")
        else: d.rounded_rectangle([34, y + 30, 34 + rnd.randrange(150, 330), y + 54], 8, fill="#AAB0C6"); d.rounded_rectangle([1086 - rnd.randrange(110, 220), y + 30, 1086, y + 54], 8, fill="#C4C9DA")
    im.save(p); return p


def screen(n):
    reset(); desk("#24307A"); e, h = tablet("trading-home-1600", 5.0, (300, 125, 936, 485), 1.05); bake(e, n, lambda f: dict(rot=(-.05, 0, mix(-.5, 0, smooth((f - 14) / 46)) + .012 * math.sin(f * .05))))
    for s, num, h0 in ((-1, "₹4,80,000", 0), (1, "₹4,08,000", 5)):          # both numbers fly into one screen
        t = slabword(num, 2.3, .66, "#FFFFFF", "#14161F"); bake(t, n, lambda f, s=s, h0=h0: (lambda k: dict(loc=(mix(s * 1.5, 0, k), mix(-2.6, -.3, k), mix(3.9 - s * .3, 1.8, k)), rot=(0, k * s * .8, s * .1), scale=max(.001, 1 - k)))(inn(clamp((f - 10 - h0) / 24), 2)))
    three(1.0, 0, 2.2); k = lambda f: smooth((f - 40) / 44); c = camera(30, 4); fly(c, n, lambda f: (mix(mix(2.6, 1.2, smooth(f / 50)), 0, k(f)), mix(-11.6, -9.0, k(f)), mix(3.0, 2.0, k(f))), lambda f: (0, 0, mix(2.0, 1.6, k(f))), focus=lambda f: mix(11, 8.8, k(f)), roll=lambda f: mix(.04, 0, smooth(f / 50)), shake=.001)


SHOTS = dict(burn=burn, teams=teams, cruise=cruise, low=low, silent=silent, office=office, screen=screen, loop=loop)
