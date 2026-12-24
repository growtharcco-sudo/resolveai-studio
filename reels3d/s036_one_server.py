"""Sound of Reel 036: neon pulses, a trading bell and one very bad server."""
from sound import *


def score(TL, T, times):
    S = {n: a / 30 for n, a, k in TL}; L = {n: k / 30 for n, a, k in TL}; m = Mix(T); r = np.random.default_rng(9)
    def bed(a, d, ch, g=.12, wet=.4): m.add(pad([hz(c) for c in ch], d + .3), a, g, wet=wet)
    def arp(a, d, ch, g=.09, st=.25): [m.add(pluck(hz(ch[i % len(ch)] + 12), .18), a + i * st, g, pan=(-1) ** i * .4, wet=.35) for i in range(int(d / st))]
    def beat(a, d, g=.5): [m.add(thud(50, .14, .15), a + i * .5, g) or m.add(tick(3000), a + i * .5 + .25, g * .25) for i in range(int(d / .5))]
    def at(s, f): return S[s] + f / 30
    for n in S:
        if n != "flood": m.add(whoosh(.55), S[n] - .36, .26, wet=.25)
    def alarm(d): n = int(d * SR); t = np.arange(n) / SR; return lp(np.sign(np.sin(2 * np.pi * (520 + 180 * (np.floor(t * 4) % 2)) * t)), 1500) * np.clip((d - t) / .2, 0, 1)
    def syn(a, d, root, g=.16): [m.add(lp(np.sign(np.sin(2 * np.pi * hz(root + (0, 0, 12, 0, 7, 0, 12, 3)[i % 8]) * np.arange(int(.16 * SR)) / SR)), 700) * np.linspace(1, 0, int(.16 * SR)), a + i * .125, g, wet=.12) for i in range(int(d / .125))]
    def flut(a, d, N, g=.09): [m.add(paper(r.uniform(.02, .05)), a + r.uniform(0, d), g, pan=r.uniform(-.8, .8)) for _ in range(N)]
    M = (40, 47, 52, 55); m.add(boom(), 0, .8, wet=.35); syn(0, 116 / 30, 28); bed(0, L["flood"], M); beat(0, 116 / 30, .55); flut(0, L["flood"], 150); m.add(alarm(1.6), .1, .035, wet=.4); m.add(riser(2.8, 60, 420), .3, .16, wet=.3); m.add(thud(40, .6, .8), at("flood", 118), 1., wet=.5)
    e = S["eight"]; bed(e, 82 / 30, (48, 55, 60, 64)); [m.add(pluck(hz(z), .25), at("eight", 8 + 10.5 * i), .30, wet=.35) for i, z in enumerate((60, 62, 64, 67, 69, 72, 74))]; [m.add(thud(120, .04, .4), e + k * .275, .18) for k in range(10)]; m.add(pluck(hz(54), .6), at("eight", 100), .34, wet=.6); m.add(pluck(hz(53), .8), at("eight", 108), .34, wet=.6); bed(at("eight", 90), 50 / 30, (41, 47, 50, 56), .13, .6)
    o = S["open"]; [m.add(ding(q), o + h, g, wet=.6) for h, g in ((.12, .5), (.62, .4), (1.12, .3)) for q in (660, 880)]; bed(o, 1.9, (52, 59, 64, 67), .10); m.add(riser(1.1, 40, 200), at("open", 38), .3, wet=.4); m.add(boom(), at("open", 71), 1.0, wet=.4); m.add(alarm(1.7), at("open", 73), .045, wet=.4); syn(at("open", 71), 54 / 30, 28, .20); m.add(thud(75, .2, 1.4), at("open", 90), .8, wet=.3)
    q = S["orders"]; [m.add(pluck(hz(72 + (i * 5) % 12), .08), q + i * 1.7 / 40, .07 + .002 * i, pan=(-1) ** i * .5, wet=.3) for i in range(40)]; bed(q, 1.9, M); m.add(riser(2.0, 60, 520), q, .24, wet=.3); m.add(boom(), at("orders", 62), 1.2, wet=.4); syn(at("orders", 62), 55 / 30, 28, .22); beat(at("orders", 62), 55 / 30, .6); flut(at("orders", 62), 1.8, 170, .11); m.add(alarm(1.7), at("orders", 62), .04, wet=.4)
    g = S["gone"]; [m.add(ding(r.uniform(1800, 3600)) * .4, g + r.uniform(0, 1.3), .07, pan=r.uniform(-.7, .7), wet=.4) for _ in range(42)]; m.add(riser(1.3, 300, 60), g, .22, wet=.4); m.add(thud(60, .3, 1.6), at("gone", 40), 1.3, wet=.5); m.add(pad([hz(28)], 1.2), at("gone", 42), .25, wet=.3); [m.add(ding(2600) * .4, at("gone", 58 + 3.0 * k ** .8), .13, wet=.5) for k in range(6)]
    s = S["sales"]; bed(s, 86 / 30, (53, 57, 60, 65)); arp(s, 82 / 30, (53, 57, 60, 65)); [m.add(thud(150, .05, .8), at("sales", 10 + 10 * i), .45) or m.add(pluck(hz(z), .2), at("sales", 10 + 10 * i), .2, wet=.3) for i, z in enumerate((60, 62, 64, 65, 67, 69, 72))]; m.add(pluck(hz(54), .7), at("sales", 92), .32, wet=.5); bed(at("sales", 92), L["sales"] - 92 / 30, (42, 48, 51, 57), .13); [m.add(thud(130, .04, .6), at("sales", 98 + k * 5), .24, pan=(-1) ** k * .4) for k in range(13)]
    for i, ch in enumerate(((53, 57, 60, 65), (48, 55, 60, 64))): d = L["screen"] / 2; bed(S["screen"] + i * d, d, ch, .14, .3); arp(S["screen"] + i * d, d, ch, .10); beat(S["screen"] + i * d, d, .35)
    bed(S["loop"], L["loop"], M); syn(S["loop"], L["loop"], 28, .13); flut(S["loop"], L["loop"], 40); m.add(riser(L["loop"], 60, 300), S["loop"], .17, wet=.2); return m
