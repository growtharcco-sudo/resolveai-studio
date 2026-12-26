"""Sound of Reel 039: a cheerful advert, a tipping scale and a very hungry vacuum."""
from sound import *


def score(TL, T, times):
    S = {n: a / 30 for n, a, k in TL}; L = {n: k / 30 for n, a, k in TL}; m = Mix(T); r = np.random.default_rng(12)
    def bed(a, d, ch, g=.12, wet=.4): m.add(pad([hz(c) for c in ch], d + .3), a, g, wet=wet)
    def arp(a, d, ch, g=.09, st=.25): [m.add(pluck(hz(ch[i % len(ch)] + 12), .18), a + i * st, g, pan=(-1) ** i * .4, wet=.35) for i in range(int(d / st))]
    def beat(a, d, g=.5): [m.add(thud(50, .14, .15), a + i * .5, g) or m.add(tick(3000), a + i * .5 + .25, g * .25) for i in range(int(d / .5))]
    def at(s, f): return S[s] + f / 30
    for n in S:
        if n != "fly": m.add(whoosh(.55), S[n] - .36, .26, wet=.25)
    def drone(d, f=62, n_=4, g0=1.): n = int(d * SR); t = np.arange(n) / SR; return lp(sum(np.sign(np.sin(2 * np.pi * f * (1 + .013 * k) * t + k)) for k in range(n_)) / n_, 340) * (.75 + .25 * np.sin(2 * np.pi * 1.7 * t)) * np.clip(t / .3, 0, 1) * np.clip((d - t) / .3, 0, 1) * g0
    def wind(d, f=700): n = int(d * SR); t = np.arange(n) / SR; return lp(r.standard_normal(n), f) * (.7 + .3 * np.sin(2 * np.pi * .6 * t)) * np.clip(t / .3, 0, 1) * np.clip((d - t) / .3, 0, 1)
    def tone(d, fs, c=1800): n = int(d * SR); t = np.arange(n) / SR; return lp(sum(np.sign(np.sin(2 * np.pi * q * t)) for q in fs) / len(fs), c) * np.clip(t / .03, 0, 1) * np.clip((d - t) / .12, 0, 1)
    C = (48, 55, 60, 64); F_ = (53, 57, 60, 65); G = (43, 50, 55, 59)
    def vac(d, f=165): n = int(d * SR); t = np.arange(n) / SR; q = f * (1 - np.exp(-t / .25) * .7); return (lp(np.sign(np.sin(2 * np.pi * np.cumsum(q) / SR)), 900) * .5 + (lp(r.standard_normal(n), 3200) - lp(r.standard_normal(n), 500)) * .7) * np.clip(t / .15, 0, 1) * np.clip((d - t) / .25, 0, 1)
    def jet_(d): n = int(d * SR); t = np.arange(n) / SR; return lp(r.standard_normal(n), 1500) * np.sin(np.pi * t / d) ** 2
    m.add(boom(), 0, .45, wet=.3)
    for i, ch in enumerate((C, F_)): a = i * 1.65; bed(a, 1.65, ch); arp(a, 1.65, ch, .11, .1875)
    beat(0, 3.3, .45); [m.add(jet_(1.0), q, .22, pan=p, wet=.2) for q, p in ((.1, -.6), (1.3, .6), (2.4, -.6))]; m.add(whoosh(.5), at("fly", 98), .36); m.add(thud(52, .35, 1.2), at("fly", 112), 1.1, wet=.4); m.add(paper(.2), at("fly", 112), .3, wet=.3); bed(at("fly", 112), (185 - 112) / 30, (45, 52, 57, 60), .14); [m.add(tick(1300), at("fly", 116 + 15 * k), .16, wet=.2) for k in range(5)]
    s = S["scale"]; bed(s, L["scale"], (45, 52, 57, 60)); [m.add(tick(1200), s + k * .375, .13, wet=.2) for k in range(int(L["scale"] / .375))]; m.add(pluck(hz(69), .3), at("scale", 26), .28, wet=.3); [m.add(whoosh(.45), at("scale", h - 14), .26, pan=.4) or m.add(ding(1800) * .5, at("scale", h), .2, pan=.4, wet=.4) for h in (48, 55)]; m.add(thud(55, .3, 1.4), at("scale", 66), 1.1, wet=.4); m.add(ding(700) * .6, at("scale", 66), .24, wet=.5); m.add(pluck(hz(57), .6), at("scale", 66), .3, wet=.4)
    c = S["crowd"]
    for i, ch in enumerate((F_, G, C)): d = L["crowd"] / 3; bed(c + i * d, d, ch); arp(c + i * d, d, ch, .10, .1875)
    beat(c, L["crowd"], .5); n = int(L["crowd"] * SR); t = np.arange(n) / SR; x = r.standard_normal(n); m.add((lp(x, 1500) - lp(x, 350)) * (.7 + .3 * np.sin(2 * np.pi * 4.7 * t)) * np.clip(t / .3, 0, 1) * np.clip((L["crowd"] - t) / .3, 0, 1) * (.5 + .5 * t / L["crowd"]), c, .16, wet=.3); m.add(riser(1.6, 60, 380), at("crowd", 84), .18, wet=.3); m.add(boom(), at("crowd", 134), .4, wet=.5)
    k = S["suck"]; m.add(vac(L["suck"]), k, .13, wet=.15); bed(k, L["suck"], (40, 47, 52, 55), .16); beat(k, L["suck"], .5); [m.add(paper(r.uniform(.03, .06)), k + r.uniform(0, L["suck"] - .1), .10, pan=r.uniform(-.2, .8)) for _ in range(90)]; [m.add(ding(r.uniform(1800, 3400)) * .4, k + r.uniform(0, L["suck"] - .1), .05, pan=.2, wet=.3) for _ in range(30)]
    p = S["shop"]; bed(p, L["shop"], F_); arp(p, L["shop"], F_, .10, .25); beat(p, L["shop"], .38); m.add(thud(110, .1, 1.), at("shop", 18), .7, wet=.2); m.add(pluck(hz(65), .3), at("shop", 60), .28, wet=.3); [m.add(pluck(hz(z), .3), at("shop", 93 + 3 * i), .26, wet=.3) for i, z in enumerate((69, 72, 77))]
    l = S["loss"]; m.add(thud(60, .25, 1.6), at("loss", 8), 1.1, wet=.3); bed(l, 48 / 30, (45, 51, 54, 60), .14); beat(l, L["loss"], .45); [m.add(whoosh(.3), at("loss", 12 + 8 * i), .18, pan=.4) for i in range(9)]; [m.add(ding(r.uniform(1900, 2900)) * .45, at("loss", 12 + 1.95 * i), .10, pan=-.5, wet=.3) for i in range(34)]; m.add(pluck(hz(54), .8), at("loss", 50), .34, wet=.5); m.add(pluck(hz(53), .8), at("loss", 58), .3, wet=.5); bed(at("loss", 50), 42 / 30, (42, 48, 51, 57), .13)
    for i, ch in enumerate((F_, C)): d = L["screen"] / 2; bed(S["screen"] + i * d, d, ch, .14, .3); arp(S["screen"] + i * d, d, ch, .10); beat(S["screen"] + i * d, d, .35)
    [m.add(pluck(hz(67 + 4 * i), .2), at("screen", 2 + 7 * i), .18, wet=.3) for i in range(3)]; bed(S["loop"], L["loop"], G); arp(S["loop"], L["loop"], G, .10, .1875); beat(S["loop"], L["loop"], .4); m.add(riser(L["loop"], 60, 340), S["loop"], .18, wet=.2); return m
