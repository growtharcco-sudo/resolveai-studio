"""Sound of Reel 037: engines above the clouds, then silence."""
from sound import *


def score(TL, T, times):
    S = {n: a / 30 for n, a, k in TL}; L = {n: k / 30 for n, a, k in TL}; m = Mix(T); r = np.random.default_rng(10)
    def bed(a, d, ch, g=.12, wet=.4): m.add(pad([hz(c) for c in ch], d + .3), a, g, wet=wet)
    def arp(a, d, ch, g=.09, st=.25): [m.add(pluck(hz(ch[i % len(ch)] + 12), .18), a + i * st, g, pan=(-1) ** i * .4, wet=.35) for i in range(int(d / st))]
    def beat(a, d, g=.5): [m.add(thud(50, .14, .15), a + i * .5, g) or m.add(tick(3000), a + i * .5 + .25, g * .25) for i in range(int(d / .5))]
    def at(s, f): return S[s] + f / 30
    for n in S:
        if n != "planes": m.add(whoosh(.55), S[n] - .36, .26, wet=.25)
    def drone(d, f=62, n_=4, g0=1.): n = int(d * SR); t = np.arange(n) / SR; return lp(sum(np.sign(np.sin(2 * np.pi * f * (1 + .013 * k) * t + k)) for k in range(n_)) / n_, 340) * (.75 + .25 * np.sin(2 * np.pi * 1.7 * t)) * np.clip(t / .3, 0, 1) * np.clip((d - t) / .3, 0, 1) * g0
    def wind(d, f=700): n = int(d * SR); t = np.arange(n) / SR; return lp(r.standard_normal(n), f) * (.7 + .3 * np.sin(2 * np.pi * .6 * t)) * np.clip(t / .3, 0, 1) * np.clip((d - t) / .3, 0, 1)
    def tone(d, fs, c=1800): n = int(d * SR); t = np.arange(n) / SR; return lp(sum(np.sign(np.sin(2 * np.pi * q * t)) for q in fs) / len(fs), c) * np.clip(t / .03, 0, 1) * np.clip((d - t) / .12, 0, 1)
    C = (45, 52, 57, 60); Dm = (50, 57, 62, 65)
    m.add(boom(), 0, .5, wet=.4); m.add(drone(L["planes"]), 0, .22, wet=.2); m.add(wind(L["planes"]), 0, .16); bed(0, L["planes"], C, .14); arp(0, L["planes"], C, .06, .5); m.add(riser(1.5, 60, 300), at("planes", 58), .14, wet=.4)
    h = S["holes"]; bed(h, L["holes"], Dm); [m.add(thud(120, .07, 1.), at("holes", q), .6, wet=.2) or m.add(pluck(hz(z), .2), at("holes", q), .18, wet=.3) for q, z in ((14, 62), (21, 65), (28, 69), (35, 62))]; [m.add(tick(1300), h + k * .25, .11, wet=.2) for k in range(int(L["holes"] / .25))]
    e = S["engine"]; m.add(thud(55, .3, 1.2), at("engine", 3), 1., wet=.4); m.add(pluck(hz(50), .6), at("engine", 3), .3, wet=.5); bed(at("engine", 14), L["engine"] - 14 / 30, (48, 55, 60, 64), .15); [m.add(ding(q), at("engine", 14 + 5 * i), .08, pan=(i - 1.5) * .3, wet=.5) or m.add(thud(170, .04, 1.), at("engine", 40 + 5 * i), .5, wet=.25) for i, q in enumerate((1047, 1175, 1319, 1568))]
    s = S["sea"]; m.add(drone(L["sea"], 54, 3), s, .16, wet=.3); m.add(wind(L["sea"], 900), s, .24); n = int(L["sea"] * SR); t = np.arange(n) / SR; k = t / L["sea"]; m.add(np.sin(2 * np.pi * np.cumsum(620 - 330 * k ** 1.3) / SR) * np.clip(t / .4, 0, 1) * np.clip((L["sea"] - t) / .6, 0, 1), s, .035, wet=.5); bed(s, L["sea"] + .5, (38, 45, 50, 53), .18, .7); m.add(boom(), at("sea", 66), .35, wet=.7)
    b = S["board"]; bed(b, L["board"], Dm, .12); arp(b, L["board"], Dm, .07, .375); [m.add(thud(95, .05, .8), at("board", q), .26, wet=.3) for q in range(4, 46, 9)]; [m.add(paper(.05), at("board", 50 + i * 3.4), .14, pan=.3, wet=.3) for i in range(12)]; m.add(ding(1319), at("board", 38), .10, wet=.6)
    p = S["shop"]; F_ = (53, 57, 60, 65); bed(p, L["shop"], F_); arp(p, L["shop"], F_, .09, .25); beat(p, L["shop"], .42); [m.add(pluck(hz(z), .2), at("shop", 26 + 8 * i), .24, pan=(-1) ** i * .4, wet=.3) for i, z in enumerate((65, 69, 72, 76, 77))]
    l = S["leave"]; m.add(wind(L["leave"], 500), l, .20); bed(l, L["leave"], (38, 45, 50, 53), .14, .7); [m.add(thud(85, .05, .7), at("leave", q), .32, wet=.5) for q in range(3, 60, 10)]
    for i, ch in enumerate((F_, (48, 55, 60, 64))): d = L["screen"] / 2; bed(S["screen"] + i * d, d, ch, .14, .3); arp(S["screen"] + i * d, d, ch, .10); beat(S["screen"] + i * d, d, .35)
    [m.add(tone(.05, (960, 1200), 2400), at("screen", 40 + 2.4 * i), .06, wet=.3) for i in range(10)]; [m.add(pluck(hz(z), .3), at("screen", 52 + 9 * i), .24, wet=.4) for i, z in enumerate((67, 72, 76))]
    bed(S["loop"], L["loop"], C); m.add(drone(L["loop"]), S["loop"], .20, wet=.2); m.add(wind(L["loop"]), S["loop"], .14); m.add(riser(L["loop"], 60, 300), S["loop"], .15, wet=.2); return m
