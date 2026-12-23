"""Sound score of Reel 027: the music climbs a step with every stage, stops dead in space, and lands on the number."""
from sound import *


def score(TL, T, times):
    S = {n: a / 30 for n, a, k in TL}; L = {n: k / 30 for n, a, k in TL}; m = Mix(T)
    for n in ("wide", "table", "man", "city", "everest", "space", "top", "calendar", "phone", "loop"): m.add(whoosh(.62), S[n] - .40, .34, wet=.25)
    m.add(boom(), 0, .55, wet=.3)
    # pulse and chords: one step higher for each stage of the climb
    st = [("yard", 45, "m"), ("table", 45, "m"), ("man", 47, "m"), ("city", 50, "M"), ("everest", 52, "m")]
    ends = [S["table"], S["man"], S["city"], S["everest"], S["space"]]; beat = .25
    for i, ((n, r, q), e) in enumerate(zip(st, ends)):
        a = S[n]; d = e - a; ch = [r, r + 7, r + 12, r + (15 if q == "m" else 16)]; m.add(pad([hz(c) for c in ch], d + .3), a, .10 + .012 * i, wet=.3)
        t = a; k = 0
        while t < e - .05: m.add(pluck(hz([ch[0], ch[2], ch[1], ch[3]][k % 4] + 12), .16 + .02 * i), t, .10 + .022 * i, pan=(-.4, .4)[k % 2], wet=.3); m.add(thud(48, .12, .1), t, (.16 + .03 * i) if k % 2 == 0 else 0); t += beat; k += 1
    m.add(riser(S["space"] - S["man"], 60, 380), S["man"], .11, wet=.2)
    # the drop: space is almost silent
    m.add(boom(), S["space"] + .02, .6, wet=.6); m.add(pad([hz(33), hz(40), hz(52)], S["top"] - S["space"] + .4), S["space"], .10, wet=.8)
    for k in range(9): m.add(pluck(hz((76, 71, 79, 83, 74)[k % 5]), .6), S["space"] + .4 + k * .42, .045, pan=(-1) ** k * .6, wet=1.)
    # table, stacking man, last packs
    for h in (9, 18): m.add(thud(70, .16, .9), S["table"] + h / 30, .8, wet=.12); m.add(paper(.06), S["table"] + h / 30, .5)
    for i in range(0, 200, 5): h = -6 + 46 * (i / 200) ** .8; m.add(paper(.018), S["man"] + h / 30, .22 + .1 * i / 200, pan=-.3); m.add(tick(700 + 9 * i), S["man"] + h / 30, .06, pan=-.3)
    for j in range(5): m.add(thud(56 + 5 * j, .2, .7), S["top"] + (2 + 4 * j) / 30, .55, wet=.4)
    m.add(boom(), S["top"] + 18 / 30, 1., wet=.6); m.add(ding(880), S["top"] + 22 / 30, .12, wet=.8); m.add(ding(1318), S["top"] + 24 / 30, .10, wet=.8)
    m.add(pad([hz(c) for c in (38, 45, 50, 53, 57)], L["top"] + .3), S["top"] + .5, .15, wet=.5)
    # counter: ratchet slowing down, two clunks
    t = 0
    for k in range(26): m.add(tick(1500), S["calendar"] + t, .16, wet=.05); t += .022 + .0021 * k
    m.add(thud(90, .1, 1.), S["calendar"] + 36 / 30, .5, wet=.1); m.add(thud(80, .14, 1.), S["calendar"] + 50 / 30, .7, wet=.15); m.add(pad([hz(c) for c in (45, 52, 57)], L["calendar"] + .3), S["calendar"], .11, wet=.3)
    # bills fly in, brighter chords, card
    for i in range(22): m.add(whoosh(.3), S["phone"] + (14 + i * 3.3 + 8) / 30, .07, pan=(-1) ** i * .5); m.add(paper(.03), S["phone"] + (40 + i * 3.3) / 30, .16)
    d = L["phone"] / 2
    for i, ch in enumerate(((53, 57, 60, 65), (48, 55, 60, 64))): m.add(pad([hz(c) for c in ch], d + .3), S["phone"] + i * d, .14, wet=.3); [m.add(pluck(hz(ch[k % 4] + 12), .22), S["phone"] + i * d + k * .25, .10, pan=(-1) ** k * .4, wet=.3) for k in range(int(d / .25))]
    m.add(ding(1568), S["phone"] + 150 / 30, .14, wet=.4)
    m.add(thud(52, .3, 1.), S["loop"] + 20 / 30, 1., wet=.3); m.add(paper(.07), S["loop"] + 20 / 30, .5); m.add(riser(L["loop"], 80, 330), S["loop"], .13, wet=.2)
    return m
