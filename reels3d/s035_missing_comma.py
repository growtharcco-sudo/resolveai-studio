"""Sound of Reel 035: a sunny farm, a gavel, and 127 happy drivers."""
from sound import *


def score(TL, T, times):
    S = {n: a / 30 for n, a, k in TL}; L = {n: k / 30 for n, a, k in TL}; m = Mix(T); r = np.random.default_rng(8)
    def bed(a, d, ch, g=.12, wet=.4): m.add(pad([hz(c) for c in ch], d + .3), a, g, wet=wet)
    def arp(a, d, ch, g=.09, st=.25): [m.add(pluck(hz(ch[i % len(ch)] + 12), .18), a + i * st, g, pan=(-1) ** i * .4, wet=.35) for i in range(int(d / st))]
    def beat(a, d, g=.5): [m.add(thud(50, .14, .15), a + i * .5, g) or m.add(tick(3000), a + i * .5 + .25, g * .25) for i in range(int(d / .5))]
    def at(s, f): return S[s] + f / 30
    for n in S:
        if n != "comma": m.add(whoosh(.55), S[n] - .36, .26, wet=.25)
    def moo(d=1.1, f=118): n = int(d * SR); t = np.arange(n) / SR; q = f * (1 + .18 * np.sin(np.pi * t / d)); return lp(np.sign(np.sin(2 * np.pi * np.cumsum(q) / SR)), 520) * np.clip(t / .15, 0, 1) * np.clip((d - t) / .35, 0, 1)
    def cheer(d): n = int(d * SR); t = np.arange(n) / SR; x = r.standard_normal(n); return (lp(x, 2200) - lp(x, 500)) * (.7 + .3 * np.sin(2 * np.pi * 5.3 * t + np.sin(9 * t))) * np.clip(t / .25, 0, 1) * np.clip((d - t) / .5, 0, 1)
    C = (48, 55, 60, 64); D = (53, 57, 60, 65)
    m.add(boom(), 0, .5, wet=.3); [m.add(paper(.06), r.uniform(0, L["comma"]), .10, pan=r.uniform(-.7, .7)) for _ in range(40)]; m.add(moo(), at("comma", 74), .09, pan=-.4, wet=.4)
    for a, d, c in ((0, 98 / 30, C), (98 / 30, L["comma"] - 98 / 30, (45, 52, 57, 60))): bed(a, d, c); arp(a, d, c)
    beat(0, 96 / 30, .42); m.add(thud(42, .5, 1.1), at("comma", 128), 1.2, wet=.45)
    w = S["words"]; bed(w, 112 / 30, (45, 52, 57, 60)); [m.add(thud(95, .09, 1.), at("words", q), .6, wet=.2) for q in (40, 56, 78)]; [m.add(tick(1300), w + k * .5, .14, wet=.2) for k in range(int(L["words"] / .5))]
    m.add(thud(48, .4, .9), at("words", 118), 1.0, wet=.4); m.add(ding(1175), at("words", 118), .12, wet=.5); bed(at("words", 118), 88 / 30, D); arp(at("words", 118), 82 / 30, D); [m.add(pluck(hz(q), .3), at("words", h), .24, wet=.4) for h, q in ((146, 72), (166, 76))]
    m.add(whoosh(.5), at("words", 198), .4, wet=.3); m.add(thud(70, .2, 1.1), at("words", 216), .8, wet=.3); bed(at("words", 212), 62 / 30, (50, 57, 62, 65)); m.add(pluck(hz(74), .4), at("words", 236), .26, wet=.4)
    a = S["trucks"]; n = int(L["trucks"] * SR); t = np.arange(n) / SR; m.add(lp(np.sign(np.sin(2 * np.pi * 47 * t + 2 * np.sin(2 * np.pi * 3 * t))), 260) * np.clip(t / .2, 0, 1) * np.clip((L["trucks"] - t) / .2, 0, 1), a, .16, wet=.1); hn = int(.55 * SR); ht = np.arange(hn) / SR; hk = lp(sum(np.sign(np.sin(2 * np.pi * q * ht)) for q in (277, 349)), 1500) * np.clip(ht / .03, 0, 1) * np.clip((.55 - ht) / .1, 0, 1); [m.add(hk, a + q, .06, pan=p, wet=.4) for q, p in ((1.25, .4), (1.95, -.4))]; bed(a, L["trucks"], D); beat(a, L["trucks"], .45); arp(a, L["trucks"], D)
    c = S["court"]; bed(c, 1.4, (43, 50, 55, 58), .14); m.add(riser(1.4, 60, 340), c, .18, wet=.4); m.add(thud(85, .16, 2.4), at("court", 45), 1.3, wet=.6); m.add(boom(), at("court", 45), .6, wet=.5); [m.add(pluck(hz(q), .5), at("court", 50 + 4 * i), .2, wet=.5) for i, q in enumerate((60, 64, 67, 72))]; bed(at("court", 47), 1.0, C, .15)
    q = S["crowd"]; m.add(cheer(L["crowd"] + .4), q, .26, wet=.35); bed(q, L["crowd"], D, .15); arp(q, L["crowd"], (65, 69, 72, 77), .10, .125); beat(q, L["crowd"], .5); m.add(moo(.8, 131), at("crowd", 48), .08, pan=.5, wet=.4)
    e = S["quote"]; bed(e, 82 / 30, (45, 52, 57, 60)); [m.add(tick(1500 if k % 2 else 1200), e + k * .5, .16, wet=.2) for k in range(int(L["quote"] / .5))]; [m.add(thud(130, .05, .5), at("quote", h), .4) or m.add(pluck(hz(z), .3), at("quote", h), .28, pan=p, wet=.4) for h, z, p in ((86, 72, -.4), (106, 66, .4))]; bed(at("quote", 106), L["quote"] - 106 / 30, (42, 48, 51, 57), .13); [m.add(pluck(hz(72 if k % 2 == 0 else 66), .15), at("quote", 134 + k * 8), .12, pan=(-1) ** (k + 1) * .5, wet=.4) for k in range(7)]
    for i, ch in enumerate((D, C)): d = L["screen"] / 2; bed(S["screen"] + i * d, d, ch, .14, .3); arp(S["screen"] + i * d, d, ch, .10); beat(S["screen"] + i * d, d, .35)
    [m.add(pluck(hz(67 + 4 * i), .2), at("screen", 2 + 7 * i), .18, wet=.3) for i in range(3)]; bed(S["loop"], L["loop"], C); m.add(riser(L["loop"], 60, 300), S["loop"], .16, wet=.2); return m
