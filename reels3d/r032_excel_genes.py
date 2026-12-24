"""Reel 032: the spreadsheet that made scientists rename human genes."""
import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "r3d"))
from space import *
BP = (("#FF6F7D", "#4C7DF0"), ("#2FB7A3", "#A98BFF"), ("#4C7DF0", "#FF6F7D"), ("#A98BFF", "#2FB7A3"))
LAB = [(-1, "#0B1030"), (0, "#1C2A72"), (.45, "#2B2F86"), (1, "#0D1238")]


def helix(e, N=90, R_=1.35, step=.30, tw=.34, gold=()):
    """DNA standing along z, hung on empty e. gold = rungs that shine."""
    bead = ball(.17, mat("#F4F6FF", .25, coat=.8), seg=24); me = bead.data; bpy.data.objects.remove(bead); rod = {}
    def half(c, em=0): 
        k = (c, em)
        if k not in rod: o = capsule(.085 if not em else .12, R_ * .80, mat(c, .3, coat=.6, emit=em), seg=0) if False else capsule(.085 if not em else .125, R_ * .80, mat(c, .3, coat=.6, emit=em)); rod[k] = o.data; bpy.data.objects.remove(o)
        return rod[k]
    z0 = -N * step / 2
    for i in range(N):
        a = i * tw; z = z0 + i * step; c = BP[(i * 7 + i // 5) % 4]; g = i in gold
        for s in (0, 1):
            t = a + s * pi; p = (math.cos(t) * R_, math.sin(t) * R_, z); obj(me, p, parent=e)
            for q in (1, 2): t2 = t + tw * q / 3; obj(me, (math.cos(t2) * R_, math.sin(t2) * R_, z + step * q / 3), scale=.86, parent=e)
            obj(half("#FFC83D" if g else c[s], .55 if g else 0), p, (0, -pi / 2, t), parent=e)


GENES = [k * 3 + 4 for k in range(27)]; assert len(GENES) == 27          # exactly 27 golden ones


def gridwall(y, w=26, h=34, z=0, s=1.55):
    """A giant spreadsheet as the back wall."""
    from PIL import Image, ImageDraw, ImageFont
    p = os.path.join(TMP, "gridwall.png")
    if not os.path.exists(p):
        im = Image.new("RGB", (1664, 2176), "#1D2A66"); d = ImageDraw.Draw(im); f = ImageFont.truetype(FONT, 40); rnd = random.Random(3)
        for i in range(14):
            for j in range(35):
                x, y_ = i * 128, j * 64; head = j == 0 or i == 0; d.rectangle([x, y_, x + 126, y_ + 62], fill="#1F7A48" if head else ("#24337A" if (i + j) % 2 else "#223070"))
                if head: d.text((x + 63, y_ + 31), ("" if i == 0 and j == 0 else chr(64 + i) if j == 0 else str(j)), font=f, fill="#BFE8CF", anchor="mm")
                elif rnd.random() < .55: d.rounded_rectangle([x + 18, y_ + 24, x + 18 + rnd.randrange(36, 92), y_ + 38], 6, fill="#3A4B9C")
        im.save(p)
    return picture(p, w, h, (0, y, z), .55)


def tag(t, w=2.5, col="#FFFFFF", ink="#14161F"): from_ = slab(t, w, .8, col, ink); return from_
def slab(t, w, h, col, ink="#FFFFFF", size=None):
    e = empty(); box(w, .26, h, mat(col, .32, coat=.5), bevel=.09, seg=4, parent=e); text(t, size or min(h * .60, w / max(1, len(t)) * 1.5), mat(ink, .5), (0, -.135, 0), depth=.02, bevel=.004, parent=e); return e


def dna(n, off):
    """The opening. off lets the last shot flow into frame 0."""
    reset(); sky(LAB, .8); gridwall(9, z=0); e = empty(); helix(e, 90, 1.35, .30, .34, GENES); g = lambda f: f + off
    bake(e, n, lambda f: dict(rot=(.10, .16, g(f) * .022), loc=(.1, 0, 0)))
    area((-6, -7, 6), (0, 0, 0), 1500, 2.6, "#FFD9A6"); area((7, -5, -2), (0, 0, 0), 1100, 2.4, "#8FA8FF"); area((4, 4, 8), (0, 0, 2), 900, 2.5, "#FF9BB5"); area((0, 3, 0), (0, 9, 0), 700, 6, "#7F9CFF")
    c = camera(30, 4); t = lambda f: g(f) / 117
    fly(c, n, lambda f: (mix(-1.5, 1.7, t(f)), mix(-8.6, -11.8, t(f)), mix(-1.6, 1.3, t(f))), lambda f: (0, 0, mix(-.2, .5, t(f))), focus=lambda f: mix(7.4, 10.6, t(f)), roll=lambda f: mix(-.10, .06, t(f)))


def helix_(n): dna(n, 0)
def loop(n): dna(n, -n)


def flap(front, back_, w, h, col="#FFFFFF", c2="#FFD9D6", s1=.62, s2=.62):
    """A cell that turns over: value in front, what it becomes behind."""
    e = empty(); box(w, .16, h, mat("#FFFFFF", .45, coat=.2), bevel=.05, seg=3, parent=e); box(w * .985, .17, h * .97, mat(c2, .45), (0, .012, 0), bevel=.05, parent=e)
    if front: text(front, h * s1, mat("#14161F", .5), (0, -.085, 0), depth=.02, bevel=0, parent=e)
    if back_: text(back_, h * s2, mat("#C8202F", .5), (0, .105, 0), (pi / 2, pi, pi), depth=.02, bevel=0, parent=e)
    return e


def cell(n):
    """Type a gene name, press enter, watch it flip into a date."""
    reset(); sky(LAB, .7); box(60, .4, 60, mat("#1B2560", .9), (0, 1.2, 0)); W, H = 3.35, 1.18; gx, gz = 3.45, 1.28; hd = mat("#1F8A4C", .5); wt = mat("#EEF1FA", .55); rnd = random.Random(2); bar = mat("#B9C0D8", .6)
    for i in range(-2, 3):
        for j in range(-5, 6):
            if (i, j) in ((0, 1), (0, -1)): continue
            head = j == 4 or i == -2; box(W, .2, H, hd if head else wt, (i * gx, 0, j * gz), bevel=.05)
            if head: text({4: "ABCDE"[i + 2]}.get(j) or str(5 - j), .5, mat("#FFFFFF", .5), (i * gx + (1.0 if i == -2 and j != 4 else 0), -.11, j * gz), depth=.02, bevel=0)
            elif rnd.random() < .6: box(rnd.uniform(.8, 2.2), .03, .17, bar, (i * gx, -.11, j * gz), bevel=.03)
    for (z, a, b, t0, fl, sz) in ((1, "MARCH1", "1-Mar", 8, 122, .66), (-1, "SEPT2", "2-Sep", 144, 170, .66)):
        e = flap(None, b, W, H, s2=.72); turn = lambda f, fl=fl: -pi * back(clamp((f - fl) / 11), 1.2)
        bake(e, n, lambda f, z=z, fl=fl: dict(loc=(0, -.12 - .9 * math.sin(clamp((f - fl) / 11) * pi), z * gz), rot=(turn(f, fl), 0, 0)))
        cw = .485; x0 = -cw * (len(a) - 1) / 2
        for k, ch in enumerate(a):                                      # letters are typed one by one
            h0 = t0 + k * 4; o = text(ch, H * sz, mat("#14161F", .5), (x0 + k * cw, -.09, 0), depth=.03, bevel=.004, parent=e); bake(o, n, lambda f, h0=h0, k=k: dict(loc=(x0 + k * cw, -.09 - 1.2 * (1 - out((f - h0) / 5)), 0), scale=.001 if f < h0 else mix(1.6, 1, out((f - h0) / 5))))
        fr = empty((0, -.2, z * gz)); gm = mat("#19C56B", .4, emit=1.0); [box(W + .1, .05, .07, gm, (0, 0, s * H / 2), parent=fr) for s in (-1, 1)]; [box(.07, .05, H + .1, gm, (s * W / 2, 0, 0), parent=fr) for s in (-1, 1)]; bake(fr, n, lambda f, t0=t0, fl=fl, z=z: dict(scale=1 if t0 - 6 < f < fl + 2 else .001))
    area((-6, -9, 7), (0, 0, 0), 1500, 2.6, "#FFE3C0"); area((7, -7, 1), (0, 0, 0), 900, 2.4, "#9FB4FF"); area((0, -9, -7), (0, 0, 0), 350, 4)
    c = camera(30, 4.5); k = lambda f: smooth((f - 124) / 24); fly(c, n, lambda f: (mix(mix(-3.2, -.8, smooth(f / 60)), 1.3, k(f)), mix(mix(-8.6, -7.6, smooth(f / 60)), -8.4, k(f)), mix(mix(3.2, 1.6, smooth(f / 60)), .2, k(f)) + .10 * bounce((f - 131) / FPS, .1) + .10 * bounce((f - 180) / FPS, .1)), lambda f: (0, 0, mix(.85, -.35, k(f))), focus=lambda f: mix(mix(9, 7.6, smooth(f / 60)), 8.4, k(f)), roll=lambda f: mix(-.07, .04, smooth(f / n)))


def papers(n):
    """Five papers with gene lists. One of them turns red."""
    reset(); desk("#24307A"); P = []
    for i in range(5):
        x = (i - 2) * 1.62; o = empty((x, .9 - .22 * abs(i - 2), .02)); bad = i == 3; a = paper_tex(i, False); box(1.42, .06, 2.0, mat("#FFFFFF", .7), (0, 0, 0), z0=0, bevel=.02, parent=o); picture(a, 1.40, 1.96, (0, -.034, 1.0), .0, o, .8)
        if bad:
            r = empty(parent=o); picture(paper_tex(i, True), 1.40, 1.96, (0, -.040, 1.0), .0, r, .8); bake(r, n, lambda f: dict(scale=.001 if f < 100 else 1)); st = slab("1-Mar", 1.35, .52, "#E5484D"); st.parent = o; bake(st, n, lambda f: dict(loc=(0, -.32 - 1.5 * (1 - out((f - 100) / 6)), 1.18), rot=(0, -.16, 0), scale=.001 if f < 100 else mix(1.7, 1, out((f - 100) / 6))))
        bake(o, n, lambda f, x=x, i=i, bad=bad: dict(loc=(x, .9 - .22 * abs(i - 2) - (.9 * smooth((f - 106) / 14) if bad else 0), .02 + 6 * inn(1 - clamp((f - 4 - i * 6) / 13), 2) + .18 * bounce((f - 17 - i * 6) / FPS, .13)), rot=(-.10, .04 * math.exp(-max(0, f - 17 - i * 6) / 6) * math.sin(f * 1.1) * (f > 17 + i * 6), (2 - i) * .06)))
    three(1.3, 0, 1.6); area((0, -8, 3), (0, 0, 1.2), 300, 3); c = camera(33, 4); k = lambda f: smooth((f - 88) / 30)
    fly(c, n, lambda f: (mix(mix(-3.4, -1.0, smooth(f / 90)), 1.5, k(f)), mix(-11.6, -8.6, k(f)), mix(2.9, 2.0, k(f))), lambda f: (mix(0, 1.35, k(f)), 0, mix(1.35, 1.25, k(f))), focus=lambda f: mix(12, 8.6, k(f)), roll=lambda f: mix(-.05, .03, smooth(f / n)))


def paper_tex(i, bad):
    from PIL import Image, ImageDraw, ImageFont
    p = os.path.join(TMP, f"paper{i}{int(bad)}.png"); im = Image.new("RGB", (700, 980), "#FFE9E6" if bad else "#FCFCFF"); d = ImageDraw.Draw(im); F = lambda s: ImageFont.truetype(FONT, s); rnd = random.Random(i); d.rounded_rectangle([50, 50, 620 - 40 * (i % 3), 84], 8, fill="#2B3152"); d.rounded_rectangle([50, 104, 430, 128], 8, fill="#8D94AE")
    for y in range(160, 380, 26): d.rounded_rectangle([50, y, rnd.randrange(480, 650), y + 11], 5, fill="#C4C9DA")
    d.rectangle([50, 410, 650, 930], outline="#8D94AE", width=4); G = ["BRCA1", "TP53", "MARCH1", "EGFR", "MYC", "KRAS"]
    for j, g in enumerate(G):
        y = 410 + j * 86; hot = bad and j == 2; d.rectangle([50, y, 650, y + 86], fill="#E5484D" if hot else None, outline="#8D94AE", width=3); d.text((80, y + 44), "1-Mar" if hot else g, font=F(52), fill="#FFFFFF" if hot else "#14161F", anchor="lm"); d.rounded_rectangle([420, y + 34, 420 + rnd.randrange(90, 200), y + 52], 8, fill="#FFFFFF" if hot else "#AAB0C6")
    im.save(p); return p


def rename(n):
    """White flag. Then an F drops into the name."""
    reset(); sky(LAB, .8); gridwall(9, z=4); box(40, 24, 1, mat("#2A2F6A", .55, bump=(2, .04)), (0, 6, -.5)); e = empty((0, 3.4, 5)); helix(e, 60, 1.35, .30, .34, [i for i in range(60) if i % 3 == 1]); bake(e, n, lambda f: dict(rot=(0, 0, f * .022)))
    L = "MARCH"; cw = .74; col = "#FFFFFF"
    def key(ch, c, ink): q = empty(); box(.70, .30, .92, mat(c, .32, coat=.5), bevel=.09, seg=4, parent=q); text(ch, .66, mat(ink, .5), (0, -.155, 0), depth=.02, bevel=.004, parent=q); return q
    sl = lambda f: smooth((f - 38) / 9); z = 4.35
    for k, ch in enumerate(L): q = key(ch, col, "#14161F"); bake(q, n, lambda f, k=k: dict(loc=((k - 2.5 - .5 * sl(f)) * cw, -.4, z + .05 * math.sin(f * .12 + k * .5)), rot=(0, 0, .04 * math.sin(f * .1 + k))))
    q = key("1", col, "#14161F"); bake(q, n, lambda f: dict(loc=((2.5 + .5 * sl(f)) * cw, -.4, z + .05 * math.sin(f * .12 + 3)), rot=(0, 0, .04 * math.sin(f * .1 + 5))))
    q = key("F", "#FFC83D", "#3A2300"); bake(q, n, lambda f: dict(loc=(2.0 * cw + .0, -.45, z + 5 * inn(1 - clamp((f - 40) / 11), 2) + .22 * bounce((f - 51) / FPS, .13)), scale=.001 if f < 38 else 1))
    for s, sh in ((-1, "#F4F6FF"), (1, "#F4F6FF")):
        p = person(m_skin=("#8D5A3B", "#C98F68")[s > 0], shirt=sh, trouser="#3A4470", hair=("#17120F", "#3A2314")[s > 0], h=1.7, tash=s < 0, arm=(.3, 2.7) if s < 0 else (2.6, .3)); p.scale = (1.25,) * 3; bake(p, n, lambda f, s=s: dict(loc=(s * 1.25, .2, .03 * abs(math.sin(f * .2 + s))), rot=(0, .06 * math.sin(f * .22 + s), -s * .18)))
        fl = empty(); capsule(.025, 1.5, mat("#C08A55", .5), (0, 0, 0), parent=fl); m = mat("#FFFFFF", .8); NX, NZ = 14, 8; cl = obj(mesh("flag", [(i / NX * 1.15, 0, .75 + j / NZ * .72) for j in range(NZ + 1) for i in range(NX + 1)], [(j * (NX + 1) + i, j * (NX + 1) + i + 1, (j + 1) * (NX + 1) + i + 1, (j + 1) * (NX + 1) + i) for j in range(NZ) for i in range(NX)], m, True), parent=fl); cl.modifiers.new("s", "SOLIDIFY").thickness = .02
        wv = cl.modifiers.new("w", "WAVE"); wv.use_x = True; wv.use_y = False; wv.height = .13; wv.width = .55; wv.narrowness = 3.2; wv.speed = .05; wv.time_offset = -200; wv.use_normal = True
        bake(fl, n, lambda f, s=s: dict(loc=(s * 1.25 + s * -.02 + (.36 if s < 0 else -.36), -.05, 1.95), rot=(0, (.22 if s < 0 else -.22) + .28 * math.sin(f * .22 + s), 0 if s < 0 else 0)))
    area((-6, -8, 8), (0, 0, 2.6), 1300, 2.6, "#FFE0B8"); area((7, -5, 5), (0, 0, 2.6), 900, 2.4, "#9FB4FF"); area((0, 6, 9), (0, 2, 4), 900, 3, "#FF9BB5"); c = camera(30, 4)
    fly(c, n, lambda f: (mix(-1.8, 1.0, smooth(f / n)), mix(-12.0, -10.4, smooth(f / n)), mix(2.4, 3.4, smooth(f / n)) + .08 * bounce((f - 51) / FPS, .1)), lambda f: (0, 0, 2.95), focus=lambda f: mix(11.8, 10.2, smooth(f / n)), roll=lambda f: mix(-.04, .03, smooth(f / n)))


def codes(n):
    """Your own shelf. The labels start turning over."""
    reset(); sky([(-1, "#0C1028"), (0, "#26306E"), (1, "#0C1130")], .5); box(60, .4, 60, mat("#232C66", .85), (0, 1.4, 0)); st = mat("#3E57C8", .4, .3, coat=.3); C = [["3-4", "3-Apr", 96], ["00125", "125", 134], ["10-12", "10-Dec", 152], ["5/6", "5-Jun", 160], ["0042", "42", 168], ["1E5", "1.00E+05", 156], ["2-3", "2-Mar", 164], ["00070", "70", 172], ["8-9", "8-Sep", 162], ["7E2", "7.00E+02", 170]]
    W, H = 3.3, 2.25; bx = [mat(q, .75) for q in ("#C08A55", "#D29F68", "#B27A47")]; tp = mat("#E8D9A8", .5); pos = [(-.5, 1), (.5, 1)] + [(a, b) for b in (0, 2, -1, 3) for a in (-.5, .5)]
    for b in range(-3, 6): box(W * 4 + .2, 1.5, .12, st, (0, .3, (b - .5) * H - .02), bevel=.02)
    for a in (-2, -1, 0, 1, 2): box(.16, 1.5, H * 9, st, (a * W, .3, H), bevel=.02)
    for i, (a, b) in enumerate(pos + [(s, b) for b in range(-2, 5) for s in (-1.5, 1.5)] + [(s, b) for b in (-2, 4) for s in (-.5, .5)]):
        o = empty((a * W, 0, b * H)); box(2.75, 1.2, 1.72, bx[i % 3], (0, .2, -.14), bevel=.04, parent=o); box(.34, 1.22, 1.73, tp, (0, .2, -.14), bevel=.03, parent=o); v = C[i] if i < len(C) else None
        fp = flap(v[0] if v else ("A-%d" % (100 + i)), v[1] if v else None, 2.25, .86, s1=.66, s2=.62 if not v or len(v[1]) < 7 else .46); fp.parent = o
        if v: bake(fp, n, lambda f, h=v[2] - 0: dict(loc=(0, -.56 - .7 * math.sin(clamp((f - h) / 11) * pi), -.1), rot=(-pi * back(clamp((f - h) / 11), 1.2), 0, 0)))
        else: fp.location = (0, -.56, -.1)
    area((-6, -10, 8), (0, 0, 2.4), 1500, 2.6, "#FFE0B8"); area((7, -8, 3), (0, 0, 2), 1000, 2.4, "#9FB4FF"); c = camera(30, 4); z1 = H; k = lambda f: smooth((f - 138) / 34); j = lambda f: smooth((f - 36) / 26)
    fly(c, n, lambda f: (mix(mix(-2.8, mix(-1.75, 1.65, smooth((f - 104) / 22)) * .7, j(f)), .8, k(f)), mix(mix(-12.5, -6.6, j(f)), -13.6, k(f)), mix(mix(3.6, z1 + .5, j(f)), 2.9, k(f))), lambda f: (mix(mix(0, mix(-1.65, 1.65, smooth((f - 104) / 22)), j(f)), 0, k(f)), 0, mix(mix(1.8, z1 - .35, j(f)), 1.9, k(f))), focus=lambda f: mix(mix(12, 6.2, j(f)), 13.2, k(f)), roll=lambda f: mix(.05, -.03, smooth(f / n)))


def screen(n):
    reset(); desk("#24307A"); e, h = tablet("factory-inventory-1600", 4.7, (300, 268, 1120, 940), 1.05); bake(e, n, lambda f: dict(rot=(-.05, 0, mix(-.5, 0, smooth((f - 14) / 46)) + .012 * math.sin(f * .05))))
    for i, (t, a) in enumerate((("3-4", -1.6), ("00125", 1.5), ("1E5", -.4))):   # the codes go in and stay as typed
        q = slab(t, 1.7, .62, "#FFFFFF", "#14161F"); h0 = 4 + i * 8; bake(q, n, lambda f, a=a, h0=h0: (lambda k: dict(loc=(mix(a, 0, k), mix(-3.0, -.3, k), mix(4.6, 2.2, k)), rot=(0, 0, k * a * .4), scale=max(.001, 1 - k) * out(f / 5)))(inn(clamp((f - 8 - h0) / 24), 2)))
    three(1.0, 0, 2.2); k = lambda f: smooth((f - 40) / 44); c = camera(30, 4); fly(c, n, lambda f: (mix(mix(-2.6, -1.2, smooth(f / 50)), 0, k(f)), mix(-12.0, -8.9, k(f)), mix(3.4, 2.4, k(f))), lambda f: (0, 0, mix(2.3, 2.0, k(f))), focus=lambda f: mix(11.4, 8.7, k(f)), roll=lambda f: mix(-.04, 0, smooth(f / 50)), shake=.001)


SHOTS = dict(helix=helix_, cell=cell, papers=papers, rename=rename, codes=codes, screen=screen, loop=loop)
