"""Sound of Reel 031: fire, a lonely cruise, then nothing."""
from sound import *


def roar(d, lo=60, hi=900):
    n = int(d * SR); x = np.random.default_rng(8).standard_normal(n); t = np.arange(n) / SR; return (lp(x, hi) * (.7 + .3 * np.sin(2 * np.pi * 5.3 * t) * np.sin(2 * np.pi * 1.7 * t)) + 1.6 * lp(x, lo * 2)) * np.clip(t / .05, 0, 1) * np.clip((d - t) / .12, 0, 1)


def score(TL, T, times):
    S = {n: a / 30 for n, a, k in TL}; L = {n: k / 30 for n, a, k in TL}; m = Mix(T); r = np.random.default_rng(2)
    for n in S:
        if n != "burn": m.add(whoosh(.55), S[n] - .36, .26, wet=.25)
    def bed(a, d, ch, g=.12, wet=.4): m.add(pad([hz(c) for c in ch], d + .3), a, g, wet=wet)
    def arp(a, d, ch, g=.09, st=.25, up=12): [m.add(pluck(hz(ch[i % len(ch)] + up), .18), a + i * st, g, pan=(-1) ** i * .4, wet=.35) for i in range(int(d / st))]
    m.add(boom(), 0, .8, wet=.4); m.add(roar(L["burn"]), 0, .17, wet=.2); bed(0, L["burn"], (38, 45, 50, 53), .15); [m.add(tick(r.uniform(1500, 4000)), r.uniform(0, L["burn"]), r.uniform(.05, .16), pan=r.uniform(-.8, .8)) for _ in range(90)]; [m.add(thud(52, .16, .15), i * .5, .5) for i in range(int(L["burn"] / .5))]
    a = S["teams"]; bed(a, L["teams"], (45, 52, 57, 60)); arp(a, L["teams"], (45, 52, 57, 60)); [m.add(thud(90, .14, 1.), a + h / 30, .8, wet=.25) or m.add(ding(q), a + h / 30, .12, wet=.4) for h, q in ((52, 880), (78, 988))]; m.add(thud(48, .5, .2), a + 118 / 30, .7, wet=.6)
    c = S["cruise"]; bed(c, L["cruise"], (41, 48, 53, 57, 64), .15, .7); [m.add(ding(1318 if k % 2 else 988), c + k * L["cruise"] / 9, .07, pan=(-1) ** k * .5, wet=.9) for k in range(9)]; arp(c, L["cruise"], (53, 57, 60, 64), .06, .125)
    l = S["low"]; bed(l, L["low"], (38, 44, 50, 53), .15); m.add(riser(L["low"], 70, 480), l, .22, wet=.3); [m.add(pluck(hz(81), .07), l + 1.1 + k * .16, .20, wet=.2) for k in range(11)]; m.add(roar(L["low"] * .7), l + L["low"] * .3, .07, wet=.2)
    s = S["silent"]; m.add(boom(), s, 1., wet=.9)
    for k in range(4): m.add(ding(1568), s + k * 14 / 30, .13 * (1 - k * .22), wet=.9)
    t = np.arange(int(.8 * SR)) / SR; m.add(np.sin(2 * np.pi * 1000 * t) * np.clip(t / .01, 0, 1) * np.clip((.8 - t) / .3, 0, 1), s + 36 / 30, .06, wet=.3)
    o = S["office"]; bed(o, L["office"], (43, 50, 55, 58)); arp(o, L["office"] * .6, (43, 50, 55, 58)); [m.add(tick(1700 if k % 2 else 1300), o + k * .5, .14) for k in range(int(L["office"] / .5))]; [m.add(thud(100, .1, .9), o + h / 30, .6) or m.add(pluck(hz(q), .2), o + h / 30, .2, wet=.3) for h, q in ((106, 72), (114, 71))]; m.add(pluck(hz(66), .5) + pluck(hz(67), .5), o + 128 / 30, .15, wet=.4)
    e = S["screen"]; [m.add(whoosh(.35), e + (h + 8) / 30, .14, pan=p) or m.add(thud(110, .08, .8), e + (h + 34) / 30, .45) for h, p in ((0, -.4), (5, .4))]
    for i, ch in enumerate(((53, 57, 60, 65), (48, 55, 60, 64))): d = L["screen"] / 2; bed(e + i * d, d, ch, .14, .3); arp(e + i * d, d, ch, .10)
    q = S["loop"]; bed(q, L["loop"], (38, 45, 50, 53), .14); m.add(roar(L["loop"]) * np.linspace(0, 1, int(L["loop"] * SR)) ** 2, q, .17, wet=.2); m.add(riser(L["loop"], 60, 300), q, .17, wet=.2); return m
