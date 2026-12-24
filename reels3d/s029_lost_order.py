"""Sound of Reel 029: a rain of message pops that gets out of hand, then one quiet gold note."""
from sound import *


def score(TL, T, times):
    S = {n: a / 30 for n, a, k in TL}; L = {n: k / 30 for n, a, k in TL}; m = Mix(T); r = np.random.default_rng(3)
    for n in S:
        if n != "pit": m.add(whoosh(.55), S[n] - .36, .28, wet=.25)
    def blip(k=0): f = hz((84, 88, 91, 79, 86)[k % 5]); n = int(.12 * SR); t = np.arange(n) / SR; return np.sin(2 * np.pi * (f * t + 90 * t * t)) * env(n, .002, .03)
    def rain(a, d, rate, g):
        t = 0
        while t < d: m.add(blip(int(r.integers(5))), a + t, g * r.uniform(.5, 1), pan=r.uniform(-.8, .8), wet=.12); m.add(thud(r.uniform(130, 220), .03, .8), a + t + .03, g * .8, pan=r.uniform(-.8, .8)); t += r.exponential(1 / rate(t / d))
    m.add(boom(), 0, .5, wet=.3); rain(0, L["pit"], lambda u: 14, .09)
    for i in range(int(L["pit"] / .25)): m.add(pluck(hz((57, 64, 69, 72)[i % 4]), .18), i * .25, .11, pan=(-1) ** i * .4, wet=.3)
    m.add(pad([hz(c) for c in (45, 52, 57, 60)], L["pit"] + .2), 0, .12, wet=.3); a = S["rise"]; rain(a, L["rise"], lambda u: 2 + 46 * u ** 2.2, .10)
    for i in range(int(L["rise"] / .25)): u = i * .25 / L["rise"]; ch = ((48, 55, 60, 64), (45, 52, 57, 60), (41, 48, 53, 57), (43, 50, 55, 59))[min(3, int(u * 4))]; m.add(pluck(hz(ch[i % 4] + 12), .18), a + i * .25, .07 + .06 * u, pan=(-1) ** i * .4, wet=.3); m.add(thud(48, .12, .1), a + i * .25, .3 * u if i % 2 == 0 else 0)
    m.add(riser(L["rise"] * .55, 60, 400), a + L["rise"] * .45, .17, wet=.3)
    for f in (91, 140, 188): m.add(thud(60, .2, .8), a + f / 30, .5, wet=.2)
    c = S["close"]
    for k, f in enumerate((1, 21, 36, 53, 67)): m.add(thud(95 - 6 * k, .12, 1.), c + f / 30, .7, wet=.15); m.add(blip(k), c + f / 30, .34, wet=.3)
    m.add(whoosh(1.3, False), S["dive"] - .1, .5, wet=.4); m.add(riser(L["dive"], 300, 60), S["dive"], .2, wet=.4); g = S["gold"]; m.add(boom(), g, .5, wet=.8); m.add(ding(880), g + .1, .20, wet=.9); m.add(ding(1318), g + .22, .14, wet=.9)
    m.add(pad([hz(33), hz(45), hz(52)], L["gold"] + .3), g, .13, wet=.8); [m.add(thud(46, .16, .1), g + k * 1.0 + d, .42) for k in range(2) for d in (0, .18)]; m.add(thud(52, .4, .5), g + 66 / 30, .8, wet=.5); [m.add(tick(1100), g + 2.3 + k * .15, .14, wet=.5) for k in range(11)]
    o = S["gone"]; [m.add(thud(140, .04, 1.2), o + k * .35, .28, pan=.2, wet=.3) for k in range(6)]; m.add(ding(1976), o + .1, .12, wet=.6); m.add(pad([hz(q) for q in (40, 47, 51, 55)], L["gone"] + .3), o, .14, wet=.5); m.add(thud(44, .4, .6), o + 14 / 30, .8, wet=.4)
    h = S["shelf"]; [m.add(tick(900 + 22 * q), h + (3 + q * 2.35 + 19) / 30, .20, pan=(-1) ** q * .4) or m.add(pluck(hz((60, 64, 67, 72, 76)[q % 5] + 12 * (q // 14)), .12), h + (3 + q * 2.35 + 19) / 30, .08, wet=.3) for q in range(28)]
    m.add(pad([hz(q) for q in (48, 55, 60, 64)], L["shelf"] + .3), h, .14, wet=.3); e = S["screen"]; [m.add(whoosh(.3), e + (3 + 5 * i + 12) / 30, .08, pan=(-1) ** i * .5) or m.add(blip(i), e + (27 + 5 * i) / 30, .18) for i in range(10)]
    for i, ch in enumerate(((53, 57, 60, 65), (48, 55, 60, 64))): d = L["screen"] / 2; m.add(pad([hz(q) for q in ch], d + .3), e + i * d, .14, wet=.3); [m.add(pluck(hz(ch[k % 4] + 12), .22), e + i * d + k * .25, .10, pan=(-1) ** k * .4, wet=.3) for k in range(int(d / .25))]
    rain(S["loop"], L["loop"], lambda u: 14, .09); m.add(riser(L["loop"], 80, 330), S["loop"], .15, wet=.2); return m
