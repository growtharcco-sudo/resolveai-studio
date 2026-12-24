"""Sound of Reel 028: every domino is a note going down, then the lights die."""
from sound import *


def score(TL, T, times):
    S = {n: a / 30 for n, a, k in TL}; L = {n: k / 30 for n, a, k in TL}; m = Mix(T)
    for n in S:
        if n != "giant": m.add(whoosh(.55), S[n] - .36, .30, wet=.25)
    h = [20, 23.1, 26.6, 30.4, 34.6, 39.3, 44.5, 50.2, 56.5, 63.6, 71.3, 79.9, 89.4, 99.9, 111.5, 132.0];                       # phys.times(...) of shot giant
    m.add(pad([hz(c) for c in (38, 45, 50, 53)], 1.0), 0, .10, wet=.4); m.add(tick(900), .2, .25); m.add(riser(h[-1] / 30 - .7, 50, 240), .7, .16, wet=.3)
    for i, f in enumerate(h[1:]): k = i / 14; m.add(thud(120 - 78 * k, .10 + .45 * k, 1. - .4 * k), f / 30, .35 + .75 * k, pan=.3 - .5 * k, wet=.15 + .4 * k); m.add(pluck(hz(74 - 2 * i), .2), f / 30, .10, wet=.4)
    m.add(boom(), h[-1] / 30, 1., wet=.6)
    s = S["disk"]; full = 104 / 30
    for k in range(120): t = k * (full / 120); m.add(tick(1200 + 14 * k), s + t, .05 + .0006 * k, pan=(-1) ** k * .4)
    for k in range(12): m.add(pluck(hz(57 + k), .12), s + full * k / 11, .13, wet=.2)
    m.add(pad([hz(c) for c in (45, 52, 57, 60)], full + .2), s, .10, wet=.3)
    for k in range(4): m.add(pluck(hz(70 if k % 2 else 76), .22) + pluck(hz(69 if k % 2 else 75), .22), s + full + k * .47, .20, wet=.2)
    m.add(boom(), s + full, .5, wet=.4); c = S["chain"]
    for j, f in enumerate((54, 90, 116, L["chain"] * 30 - 12)): m.add(thud(86 - 12 * j, .25 + .12 * j, .9), c + f / 30, .75 + .12 * j, wet=.35)
    m.add(pad([hz(q) for q in (43, 50, 55, 58)], L["chain"] + .2), c, .12, wet=.3); p = S["plants"]
    for k in range(int(46 / 30 / .16) + 1): m.add(thud(70, .06, .5), p + k * .16, .16); m.add(tick(700), p + k * .16 + .08, .10)
    n = int((104 + 4) / 30 * SR); t = np.arange(n) / SR; hum = lp(np.sign(np.sin(2 * np.pi * 55 * t)) + np.sin(2 * np.pi * 110 * t), 420) * np.clip((104 / 30 - t) / 2.0, 0, 1); m.add(hum, p, .10)
    for k in range(14): m.add(thud(150 - 6 * k, .07, 1.2), p + (46 + k * 4.3) / 30, .5, pan=(-1) ** k * .5, wet=.5)
    m.add(boom(), p + 107 / 30, .8, wet=.9); q = S["cars"]; m.add(riser(L["cars"] * .92, 60, 330), q, .16, wet=.4)
    for i in range(int(L["cars"] / .125)): m.add(pluck(hz((50, 57, 62, 65, 69, 62, 57, 62)[i % 8] + 12), .16), q + i * .125, .05 + .07 * i / 32, pan=(-1) ** i * .5, wet=.3)
    m.add(pad([hz(c_) for c_ in (38, 45, 50, 53, 57)], L["cars"] + .3), q, .13, wet=.4); m.add(thud(48, .4, 1.), S["fix"] + 9 / 30, 1.2, wet=.4); m.add(boom(), S["fix"] + 9 / 30, .4, wet=.3); m.add(ding(1318), S["fix"] + 24 / 30, .16, wet=.5)
    l = S["laptop"]; [m.add(tick(1700 if k % 2 else 1300), l + k * .5, .20, wet=.2) for k in range(int(L["laptop"] / .5))]; m.add(pad([hz(c_) for c_ in (40, 47, 52, 55)], L["laptop"] + .3), l, .11, wet=.4)
    for f in (114, 142, 166): m.add(pluck(hz(76), .15), l + f / 30, .2, wet=.3); m.add(thud(110, .08, .8), l + f / 30, .4)
    e = S["screen"]; [m.add(thud(100, .08, .9), e + f / 30, .5) for f in (9, 16, 23, 34)]
    for i, ch in enumerate(((53, 57, 60, 65), (48, 55, 60, 64))): d = L["screen"] / 2; m.add(pad([hz(c_) for c_ in ch], d + .3), e + i * d, .14, wet=.3); [m.add(pluck(hz(ch[k % 4] + 12), .22), e + i * d + k * .25, .09, pan=(-1) ** k * .4, wet=.3) for k in range(int(d / .25))]
    [m.add(tick(900), S["loop"] + k * .19, .16) for k in range(8)]; m.add(riser(L["loop"], 70, 260), S["loop"], .15, wet=.2); return m
