"""Sound of Reel 034: tabla-like taps, tin lids, a train and one lunch bell."""
from sound import *


def score(TL, T, times):
    S = {n: a / 30 for n, a, k in TL}; L = {n: k / 30 for n, a, k in TL}; m = Mix(T); r = np.random.default_rng(7)
    def bed(a, d, ch, g=.12, wet=.4): m.add(pad([hz(c) for c in ch], d + .3), a, g, wet=wet)
    def arp(a, d, ch, g=.09, st=.25): [m.add(pluck(hz(ch[i % len(ch)] + 12), .18), a + i * st, g, pan=(-1) ** i * .4, wet=.35) for i in range(int(d / st))]
    def beat(a, d, g=.5): [m.add(thud(50, .14, .15), a + i * .5, g) or m.add(tick(3000), a + i * .5 + .25, g * .25) for i in range(int(d / .5))]
    def at(s, f): return S[s] + f / 30
    for n in S:
        if n != "river": m.add(whoosh(.55), S[n] - .36, .26, wet=.25)
    def tin(f=2100): d = ding(f) * .5; k = thud(420, .03, .6) * .5; d[:len(k)] += k; return d
    def taps(a, d, g=.42): [m.add(thud((92, 0, 140, 92, 0, 140, 170, 140)[i % 8] or 60, .11, .25), a + i * .1875, g * (1 if i % 4 == 0 else .55), pan=(-1) ** i * .2, wet=.15) for i in range(int(d / .1875)) if i % 8 not in (1, 4)]
    C = (50, 57, 62, 66)
    m.add(boom(), 0, .55, wet=.3); bed(0, L["river"], C); arp(0, L["river"], C); taps(0, L["river"]); [m.add(tin(r.uniform(1500, 3200)), r.uniform(0, L["river"]), .05, pan=r.uniform(-.8, .8), wet=.6) for _ in range(34)]
    bed(S["home"], L["home"], (52, 59, 64, 68)); arp(S["home"], L["home"], (52, 59, 64, 68)); taps(S["home"], L["home"], .32); m.add(tin(1900), at("home", 30), .2, wet=.4); [m.add(ding(2300), at("home", 62 + q), .11, pan=-.4, wet=.4) for q in (0, 5)]
    bed(S["lid"], L["lid"], (48, 55, 60, 64)); [m.add(thud(150, .05, 1.0), at("lid", q), .6, wet=.25) or m.add(tin(1500 + 220 * i), at("lid", q), .18, wet=.5) for i, q in enumerate((34, 58, 80))]; [m.add(tick(1300), S["lid"] + k * .375, .13, wet=.2) for k in range(int(L["lid"] / .375))]
    a = S["train"]; n = int(L["train"] * SR); t = np.arange(n) / SR; w = lp(r.standard_normal(n), 420) * np.clip(t / .3, 0, 1) * np.clip((L["train"] - t) / .3, 0, 1); m.add(w, a, .5, wet=.2); [m.add(thud(110, .05, .9), a + q * .52 + z, .42, pan=.3, wet=.25) for q in range(int(L["train"] / .52)) for z in (0, .11)]; hn = int(.8 * SR); ht = np.arange(hn) / SR; m.add(lp(sum(np.sin(2 * np.pi * q * ht) for q in (311, 370, 466)), 1800) * np.clip(ht / .05, 0, 1) * np.clip((.8 - ht) / .2, 0, 1), a + .15, .10, wet=.6); bed(a, L["train"], C)
    b = S["lunch"]; bed(b, L["lunch"], (55, 59, 62, 67), .14, .5); arp(b, L["lunch"], (55, 59, 62, 67)); m.add(thud(120, .1, 1.), at("lunch", 22), .7, wet=.2); [m.add(ding(q), at("lunch", h), .15, wet=.5) for h, q in ((40, 1175), (46, 1568))]
    p = S["prof"]; bed(p, L["prof"], (45, 52, 57, 60), .12); arp(p, 1.9, (45, 52, 57, 60)); m.add(riser(1.7, 60, 380), p + .3, .15, wet=.4); m.add(boom(), at("prof", 74), .6, wet=.4); bed(at("prof", 74), L["prof"] - 74 / 30, (50, 57, 62, 66, 69), .16, .6)
    o = S["orders"]; bed(o, L["orders"], (45, 52, 57, 60)); taps(o, L["orders"], .3); [m.add(thud(80, .12, 1.4), at("orders", q), .55, wet=.2) for q in range(18, 95, 24)]
    for i, ch in enumerate((C, (55, 59, 62, 67))): d = L["screen"] / 2; bed(S["screen"] + i * d, d, ch, .14, .3); arp(S["screen"] + i * d, d, ch, .10); taps(S["screen"] + i * d, d, .34)
    bed(S["loop"], L["loop"], C); taps(S["loop"], L["loop"]); m.add(riser(L["loop"], 60, 300), S["loop"], .15, wet=.2); return m
