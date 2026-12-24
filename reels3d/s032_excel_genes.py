"""Sound of Reel 032: a curious little lab tune, typewriter keys and cells flipping."""
from sound import *


def score(TL, T, times):
    S = {n: a / 30 for n, a, k in TL}; L = {n: k / 30 for n, a, k in TL}; m = Mix(T); r = np.random.default_rng(4)
    for n in S:
        if n != "helix": m.add(whoosh(.5), S[n] - .34, .26, wet=.25)
    def key(a, g=.4): m.add(thud(210, .02, 1.8), a, g); m.add(tick(1900), a, g * .5)
    def flip(a, g=.8): m.add(whoosh(.22), a - .04, .22); m.add(thud(120, .07, 1.5), a + .28, g, wet=.15); m.add(pluck(hz(63), .25) + pluck(hz(57), .25), a + .30, .15, wet=.3)
    ch = ((45, 52, 57, 60), (41, 48, 53, 57), (48, 55, 60, 64), (43, 50, 55, 59)); end = S["screen"]; b = 0; i = 0
    while b < T - .1:                                                   # one tune runs under everything
        c = ch[int(b / 2) % 4]; q = c[(0, 2, 1, 3, 2, 3, 1, 2)[i % 8]] + 12 + (12 if i % 8 in (3, 6) else 0); m.add(pluck(hz(q), .16), b, .085, pan=(-1) ** i * .4, wet=.3)
        if i % 8 == 0: m.add(pad([hz(x) for x in c], 2.2), b, .11, wet=.4)
        if i % 4 == 0: m.add(thud(50, .13, .15), b, .42)
        if i % 4 == 2: m.add(tick(3200), b, .12)
        b += .25; i += 1
    m.add(boom(), 0, .5, wet=.4); m.add(ding(1318), 72 / 30, .16, wet=.5); c = S["cell"]
    for k in range(6): key(c + (8 + 4 * k + 4) / 30)
    for k in range(5): key(c + (144 + 4 * k + 4) / 30)
    flip(c + 122 / 30); flip(c + 170 / 30); p = S["papers"]; [m.add(paper(.07), p + (17 + 6 * k) / 30, .35, pan=(k - 2) * .3) or m.add(thud(130, .05, 1.), p + (17 + 6 * k) / 30, .35) for k in range(5)]; m.add(thud(80, .2, 1.4), p + 105 / 30, 1., wet=.3); m.add(boom(), p + 105 / 30, .35, wet=.4)
    g = S["rename"]; [m.add(whoosh(.4), g + k * .45, .07, pan=(-1) ** k * .6) for k in range(6)]; m.add(thud(95, .12, 1.4), g + 51 / 30, .9, wet=.25); [m.add(ding(q), g + (52 + 3 * k) / 30, .13, wet=.5) for k, q in enumerate((1046, 1318, 1568))]
    o = S["codes"]; [flip(o + h / 30, .8 if h < 140 else .45) for h in (96, 134, 152, 156, 160, 162, 164, 168, 170, 172)]; e = S["screen"]; [m.add(whoosh(.3), e + (16 + 8 * k) / 30, .12) or m.add(pluck(hz(q), .2), e + (36 + 8 * k) / 30, .22, wet=.3) for k, q in enumerate((72, 76, 79))]
    m.add(riser(L["loop"], 80, 320), S["loop"], .15, wet=.2); return m
