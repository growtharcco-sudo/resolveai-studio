"""Sound of Reel 038: a train, sparks, a saw and one long bill."""
from sound import *


def score(TL, T, times):
    S = {n: a / 30 for n, a, k in TL}; L = {n: k / 30 for n, a, k in TL}; m = Mix(T); r = np.random.default_rng(11)
    def bed(a, d, ch, g=.12, wet=.4): m.add(pad([hz(c) for c in ch], d + .3), a, g, wet=wet)
    def arp(a, d, ch, g=.09, st=.25): [m.add(pluck(hz(ch[i % len(ch)] + 12), .18), a + i * st, g, pan=(-1) ** i * .4, wet=.35) for i in range(int(d / st))]
    def beat(a, d, g=.5): [m.add(thud(50, .14, .15), a + i * .5, g) or m.add(tick(3000), a + i * .5 + .25, g * .25) for i in range(int(d / .5))]
    def at(s, f): return S[s] + f / 30
    for n in S:
        if n != "crash": m.add(whoosh(.55), S[n] - .36, .26, wet=.25)
    def drone(d, f=62, n_=4, g0=1.): n = int(d * SR); t = np.arange(n) / SR; return lp(sum(np.sign(np.sin(2 * np.pi * f * (1 + .013 * k) * t + k)) for k in range(n_)) / n_, 340) * (.75 + .25 * np.sin(2 * np.pi * 1.7 * t)) * np.clip(t / .3, 0, 1) * np.clip((d - t) / .3, 0, 1) * g0
    def wind(d, f=700): n = int(d * SR); t = np.arange(n) / SR; return lp(r.standard_normal(n), f) * (.7 + .3 * np.sin(2 * np.pi * .6 * t)) * np.clip(t / .3, 0, 1) * np.clip((d - t) / .3, 0, 1)
    def tone(d, fs, c=1800): n = int(d * SR); t = np.arange(n) / SR; return lp(sum(np.sign(np.sin(2 * np.pi * q * t)) for q in fs) / len(fs), c) * np.clip(t / .03, 0, 1) * np.clip((d - t) / .12, 0, 1)
    C = (48, 55, 60, 64); Am = (45, 52, 57, 60); st = 25
    horn = tone(.62, (311, 370, 466)); m.add(horn, .05, .12, wet=.5); m.add(boom(), 0, .4, wet=.3); m.add(drone(1.0, 70, 4), 0, .26); m.add(riser(.8, 80, 500), 0, .2)
    n = int(1.15 * SR); t = np.arange(n) / SR; m.add((lp(r.standard_normal(n), 5200) - lp(r.standard_normal(n), 1500) * .4) * (.6 + .4 * np.sin(2 * np.pi * 31 * t)) * np.clip(t / .1, 0, 1) * np.clip((1.15 - t) / .6, 0, 1) + .5 * np.sin(2 * np.pi * (2350 + 60 * np.sin(2 * np.pi * 9 * t)) * t) * np.clip(t / .1, 0, 1) * np.clip((1.0 - t) / .7, 0, 1), at("crash", st - 8), .10, wet=.4)
    m.add(thud(42, .5, 1.6), at("crash", st), 1.3, wet=.4); m.add(thud(120, .12, 2.2), at("crash", st), .7, wet=.3); [m.add(thud(r.uniform(140, 420), .03, .8), at("crash", st + r.uniform(0, 34)), .16, pan=r.uniform(-.6, .6), wet=.3) for _ in range(26)]
    bed(at("crash", 40), (148 - 40) / 30, Am, .14); m.add(riser(1.9, 60, 340), at("crash", 66), .18, wet=.4); m.add(boom(), at("crash", 122), .5, wet=.5); beat(at("crash", 62), 86 / 30, .4)
    g = S["gap"]; bed(g, L["gap"], Am); m.add(thud(150, .05, .8), at("gap", 15), .6, wet=.2); [m.add(tone(.07, (880, 932), 2200), at("gap", 26 + 7 * i), .06, wet=.3) for i in range(5)]; m.add(thud(60, .2, 1.), at("gap", 31), .7, wet=.3)
    q = S["measure"]; bed(q, 1.5, C); arp(q, 1.5, C); m.add(whoosh(.5), q, .22); m.add(ding(1319), at("measure", 24), .16, wet=.4); m.add(ding(1760), at("measure", 28), .14, wet=.4); bed(at("measure", 45), 46 / 30, (41, 48, 53, 56), .15); [m.add(pluck(hz(z), .4), at("measure", 51 + 5 * i), .24, pan=i * .15, wet=.5) for i, z in enumerate((60, 59, 58, 57, 56))]
    o = S["old"]; bed(o, L["old"], (41, 48, 53, 57), .15, .6); m.add(wind(L["old"], 600), o, .10); [m.add(tick(1500 if k % 2 else 1100), o + k * (.5 - .012 * k), .20, wet=.4) for k in range(7)]; [m.add(ding(z), at("old", h), .20, wet=.7) for h, z in ((8, 523), (30, 523))]; m.add(thud(75, .15, 1.), at("old", 43), .8, wet=.3)
    c = S["cut"]; n = int(L["cut"] * SR); t = np.arange(n) / SR; saw = lp(np.sign(np.sin(2 * np.pi * (118 + 5 * np.sin(2 * np.pi * 2.1 * t)) * t)), 1300) * .5 + (lp(r.standard_normal(n), 6500) - lp(r.standard_normal(n), 2300)) * .55; m.add(saw * np.clip(t / .12, 0, 1) * np.clip((L["cut"] - t) / .15, 0, 1), c, .085, wet=.2); bed(c, L["cut"], Am); beat(c, L["cut"], .5); [m.add(thud(r.uniform(90, 180), .05, .9), c + .3 + k * .1, .20, pan=-.2, wet=.2) for k in range(int(L["cut"] / .1) - 4)]
    b = S["bill"]; m.add(whoosh(.6), b, .34); m.add(thud(48, .4, 1.4), at("bill", 20), 1.2, wet=.4); m.add(paper(.2), at("bill", 20), .4, wet=.3); bed(at("bill", 20), L["bill"] - 20 / 30, (43, 50, 55, 58), .16); m.add(ding(2093) * .8, at("bill", 26), .22, wet=.5); m.add(ding(1568) * .8, at("bill", 29), .22, wet=.5)
    s = S["sheet"]; bed(s, 90 / 30, (53, 57, 60, 65)); arp(s, 88 / 30, (53, 57, 60, 65)); m.add(pluck(hz(72), .3), at("sheet", 42), .26, wet=.3); miss = {3, 6, 11, 17, 18, 22, 29, 34, 37}; [m.add(pluck(hz(60 + i * .3), .06), at("sheet", 94 + i * 1.02), .17, pan=(i % 8 - 3.5) * .12, wet=.2) for i in range(40) if i not in miss]; m.add(riser(1.2, 60, 400), at("sheet", 96), .16, wet=.3); m.add(thud(50, .35, 1.3), at("sheet", 136), 1.1, wet=.4); m.add(pluck(hz(54), .7), at("sheet", 136), .32, wet=.5); bed(at("sheet", 136), 38 / 30, (42, 48, 51, 57), .13)
    for i, ch in enumerate(((53, 57, 60, 65), C)): d = L["screen"] / 2; bed(S["screen"] + i * d, d, ch, .14, .3); arp(S["screen"] + i * d, d, ch, .10); beat(S["screen"] + i * d, d, .35)
    [m.add(thud(150, .04, .7), at("screen", 4 + 3 * i), .30, pan=(i - 4) * .15, wet=.2) for i in range(9)]; bed(S["loop"], L["loop"], Am); beat(S["loop"], L["loop"], .35); m.add(riser(L["loop"], 60, 320), S["loop"], .18, wet=.2); return m
