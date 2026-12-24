"""Sound of Reel 030: glass and wood. Every marble that lands makes its own click, then the shaft swallows them."""
from sound import *


def score(TL, T, times):
    from g030_no_reply import HITS
    S = {n: a / 30 for n, a, k in TL}; L = {n: k / 30 for n, a, k in TL}; m = Mix(T); r = np.random.default_rng(5)
    def glass(f=3200): n = int(.25 * SR); t = np.arange(n) / SR; return (np.sin(2 * np.pi * f * t) + .5 * np.sin(2 * np.pi * f * 1.71 * t) * np.exp(-t / .01)) * env(n, .0008, .028) + .5 * lp(r.standard_normal(n), 1800) * env(n, .0008, .008)
    for n in S:
        if n != "rack": m.add(whoosh(.5), S[n] - .32, .26 if n not in ("bins", "hole") else .10, wet=.25)
    m.add(boom(), 0, .4, wet=.3)
    for k in range(23): m.add(pluck(hz(76 - k), .10), (8 + k * 2.6) / 30, .13, wet=.3); m.add(thud(70, .05, .5), (8 + k * 2.6) / 30, .2)
    for k in range(23): m.add(glass(2200 + 40 * k), (100 + (k * 7) % 23) / 30, .16, pan=(-1) ** k * .5, wet=.5)
    m.add(pad([hz(c) for c in (45, 52, 57, 60)], L["rack"] + .2), 0, .12, wet=.4); a = S["drop"]; D = L["drop"] + L["bins"] + 1.2; t = 0
    while t < D: m.add(glass(r.uniform(2300, 4200)), a + t, r.uniform(.05, .14), pan=r.uniform(-.7, .7), wet=.12); t += r.exponential(.055)
    for k, H in enumerate(HITS[:3]):
        for j, h in enumerate(H): m.add(thud(150 + 6 * j, .035, 1.2), a + h / 30, .34, pan=-.4 + .3 * k); m.add(pluck(hz((57, 60, 64)[k] + 12 + (j % 5) * 2), .09), a + h / 30, .07, wet=.2)
        m.add(ding((1318, 1175, 988)[k]), a + H[-1] / 30, .18, wet=.5)
    for i in range(int((L["drop"] + L["bins"]) / .25)): ch = ((45, 52, 57, 60), (41, 48, 53, 57), (43, 50, 55, 59))[min(2, int(i * .25 / 3.3))]; m.add(pluck(hz(ch[i % 4] + 12), .16), a + i * .25, .08, pan=(-1) ** i * .4, wet=.3); m.add(thud(48, .12, .1), a + i * .25, .24 if i % 2 == 0 else 0)
    h = S["hole"]; [m.add(whoosh(.7, False), h + max(0, q - 291) / 30 + .1, .07, pan=.2, wet=.9) for q in HITS[3][::2]]; m.add(pad([hz(33), hz(39)], 1.8), h, .16, wet=.8); m.add(boom(), h + 63 / 30, .7, wet=1.)
    w = S["wall"]; m.add(riser(L["wall"] * .9, 60, 330), w, .15, wet=.4); m.add(pad([hz(c) for c in (38, 45, 50, 53, 57)], L["wall"] + .3), w, .14, wet=.4)
    for i in range(int(L["wall"] / .125)): m.add(pluck(hz((50, 57, 62, 65, 69, 62, 57, 62)[i % 8] + 12), .16), w + i * .125, .05 + .06 * i / 32, pan=(-1) ** i * .5, wet=.3)
    g = S["night"]; m.add(pad([hz(c) for c in (40, 47, 52, 55)], L["night"] + .3), g, .10, wet=.5)
    for f in (8, 40, 72): [m.add(pluck(hz(q), .10), g + f / 30 + d, .24, wet=.35) for q, d in ((84, 0), (88, .09))]
    t = .1; k = 0
    while t < L["night"]: m.add(tick(1600 if k % 2 else 1250), g + t, .22, wet=.3); t += .42 if t < 1.1 else .10; k += 1
    e = S["screen"]; m.add(glass(2600), e + 9 / 30, .4, wet=.2); [m.add(pluck(hz(q), .10), e + f / 30, .24, wet=.3) for q, f in ((84, 3), (88, 24), (91, 27))]
    for i, ch in enumerate(((53, 57, 60, 65), (48, 55, 60, 64))): d = L["screen"] / 2; m.add(pad([hz(q) for q in ch], d + .3), e + i * d, .14, wet=.3); [m.add(pluck(hz(ch[k % 4] + 12), .22), e + i * d + k * .25, .10, pan=(-1) ** k * .4, wet=.3) for k in range(int(d / .25))]
    [m.add(glass(2200 + 18 * i), S["loop"] + (20 + i * .32) / 30, .10, pan=(-1) ** i * .5, wet=.2) for i in range(100)]; m.add(riser(L["loop"], 80, 330), S["loop"], .14, wet=.2); return m
