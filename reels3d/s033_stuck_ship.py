"""Sound of Reel 033: wind, a ship's horn, and one brave little engine."""
from sound import *


def score(TL, T, times):
    S = {n: a / 30 for n, a, k in TL}; L = {n: k / 30 for n, a, k in TL}; m = Mix(T); r = np.random.default_rng(6)
    def horn(d=1.5, f=82): n = int(d * SR); t = np.arange(n) / SR; return lp(sum(np.sign(np.sin(2 * np.pi * f * k * t)) * a for k, a in ((1, 1), (1.26, .8), (1.5, .6))), 620) * np.clip(t / .12, 0, 1) * np.clip((d - t) / .35, 0, 1)
    def wind(d): n = int(d * SR); t = np.arange(n) / SR; x = r.standard_normal(n); return (lp(x, 700) - lp(x, 160)) * (.55 + .45 * np.sin(2 * np.pi * .7 * t + 1)) * np.clip(t / .2, 0, 1) * np.clip((d - t) / .2, 0, 1)
    def bed(a, d, ch, g=.12, wet=.4): m.add(pad([hz(c) for c in ch], d + .3), a, g, wet=wet)
    def arp(a, d, ch, g=.09, st=.25): [m.add(pluck(hz(ch[i % len(ch)] + 12), .18), a + i * st, g, pan=(-1) ** i * .4, wet=.35) for i in range(int(d / st))]
    def beat(a, d, g=.5): [m.add(thud(50, .14, .15), a + i * .5, g) or m.add(tick(3000), a + i * .5 + .25, g * .25) for i in range(int(d / .5))]
    for n in S:
        if n != "ship": m.add(whoosh(.55), S[n] - .36, .26, wet=.25)
    m.add(horn(1.7), .05, .22, wet=.6); m.add(boom(), 0, .5, wet=.3); bed(0, L["ship"], (45, 52, 57, 60)); arp(0, L["ship"], (45, 52, 57, 60)); beat(0, L["ship"]); [m.add(tick(1200), (58 + 7 * k) / 30, .3, wet=.2) for k in range(6)]
    a = S["slide"]; m.add(wind(L["slide"]), a, .22, wet=.2); bed(a, L["slide"], (41, 48, 53, 56), .13); m.add(riser(142 / 30 - .1, 50, 260), a, .20, wet=.3); beat(a, 142 / 30, .35); m.add(horn(1.6, 73), a + 2.6, .13, wet=.8); m.add(boom(), a + 142 / 30, 1.1, wet=.5); m.add(thud(38, .6, .8), a + 142 / 30, 1.2, wet=.4); m.add(paper(.35), a + 143 / 30, .4, wet=.4)
    s = S["size"]; bed(s, L["size"], (43, 50, 55, 59, 62), .14, .6); arp(s, L["size"], (55, 59, 62, 67), .08, .125); m.add(riser(1.4, 60, 420), s, .18, wet=.4); m.add(thud(46, .4, .6), s + 44 / 30, .9, wet=.5); [m.add(ding(q), s + h / 30, .15, wet=.5) for h, q in ((58, 880), (68, 1175))]
    d = S["digger"]; n = int(L["digger"] * SR); t = np.arange(n) / SR; eng = lp(np.sign(np.sin(2 * np.pi * (31 + 5 * np.sin(2 * np.pi * t / 1.33)) * t)), 500) * (.7 + .3 * np.sin(2 * np.pi * 15 * t)); m.add(eng, d, .11, wet=.1); [m.add(pluck(hz(q), .12), d + .1 + k * .3, .20, wet=.2) for k, q in enumerate((60, 60, 67, 64, 60, 55, 60))]; [m.add(paper(.12), d + .5 + k * 1.33, .22) for k in range(2)]
    q = S["queue"]; m.add(horn(1.2, 110), q + .1, .09, pan=-.5, wet=.9); m.add(horn(1.2, 92), q + .7, .09, pan=.5, wet=.9); m.add(riser(L["queue"] * .9, 60, 330), q, .15, wet=.4); bed(q, L["queue"], (38, 45, 50, 53, 57), .15, .5); arp(q, L["queue"], (50, 57, 62, 65), .08, .125)
    o = S["office"]; bed(o, L["office"], (45, 52, 57, 60)); arp(o, 3.8, (45, 52, 57, 60)); [m.add(thud(150, .03, 1.2), o + (3 + 1.7 * i + 10) / 30, .3, pan=(-1) ** i * .4) for i in range(13)]; [m.add(tick(1500 if k % 2 else 1200), o + k * .5, .16, wet=.2) for k in range(int(L["office"] / .5))]; m.add(thud(70, .25, 1.2), o + 124 / 30, 1.1, wet=.3); [m.add(pluck(hz(q_), .3), o + (130 + 9 * k) / 30, .20, wet=.4) for k, q_ in enumerate((64, 63, 62, 61))]
    e = S["screen"]; m.add(horn(.9, 165), e + .4, .06, wet=.5)
    for i, ch in enumerate(((53, 57, 60, 65), (48, 55, 60, 64))): d_ = L["screen"] / 2; bed(e + i * d_, d_, ch, .14, .3); arp(e + i * d_, d_, ch, .10); beat(e + i * d_, d_, .35)
    bed(S["loop"], L["loop"], (45, 52, 57, 60)); m.add(riser(L["loop"], 60, 300), S["loop"], .17, wet=.2); return m
