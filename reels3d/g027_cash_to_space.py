"""On-screen graphics of Reel 027: the height meter, the climb map, small print, end labels, the cover."""
import math
COVER_FRAME = 24
CLIMB = {"table": (.02, .02), "man": (.02, 2.), "city": (120., 830.), "everest": (3000., 9000.), "space": (20000., 100000.), "top": (110488., 110488.)}   # metres; 1 crore = 2 m
STOPS = [(.02, "2 cm"), (2., "2 m"), (828., "828 m"), (8849., "8.8 km"), (1e5, "100 km")]
_c = {}


def sm(x): x = max(0, min(1, x)); return x * x * (3 - 2 * x)
def height(shot, f, n):
    a, b = CLIMB[shot]
    if shot == "man": return .01 * max(1, min(200, 200 * max(0, (f + 6) / 46) ** 1.25))
    return a * (b / a) ** sm(f / 26) * (1 + .06 * sm((f - n * .5) / (n * .5)) * (shot != 'table'))
def hs(m): return f"{m * 100:.0f} cm" if m < 1 else f"{m:.1f} m" if m < 10 else f"{m:,.0f} m" if m < 1000 else f"{m / 1000:.1f} km" if m < 1e5 else f"{m / 1000:.0f} km"
def indian(n):
    s = str(int(n)); h, t = s[:-3], s[-3:]
    while h: t = h[-2:] + "," + t; h = h[:-2]
    return t
def rs(m):
    c = m / 2
    return f"₹{c * 100:.0f} lakh" if c < .995 else f"₹{c:.0f} crore" if c < 10 else f"₹{indian(round(c))} crore"


def label(F, txt, size=30, fill=(235, 238, 250), font=None):
    k = (txt, size, fill)
    if k not in _c:
        f = (font or F.M)(size); w = int(f.getlength(txt)) + 60; im, d = F.layer(w, size * 2 + 20); d.text((w / 2, size + 10), txt, font=f, fill=fill + (255,), anchor="mm"); _c[k] = F.shadowed(im, 8, .9)
    return _c[k]


def pill(F, txt, size, bg, fg):
    k = ("pill", txt, size)
    if k not in _c: f = F.B(size); w = int(f.getlength(txt) + size * 1.5); h = int(size * 1.8); im, d = F.layer(w + 40, h + 40); d.rounded_rectangle([20, 20, w + 20, h + 20], h // 2, fill=bg + (255,)); d.text((20 + w / 2, 20 + h / 2), txt, font=f, fill=fg + (255,), anchor="mm"); _c[k] = F.shadowed(im, 12, .6)
    return _c[k]


def graphics(fr, t, shot, f, n, F):
    W = F.W
    if shot != "phone": w = label(F, "ResolveAI", 34, (255, 255, 255), F.B); F.paste(fr, w, (W - w.width) / 2, 108, .8)
    if shot in CLIMB:
        m = height(shot, f, n); op = sm(f / 8) if shot == "table" else 1
        big = shot != "top"; im, d = F.layer(620, 210); d.rounded_rectangle([0, 0, 619, 209], 40, fill=(9, 12, 34, 205), outline=(255, 200, 66, 255), width=4)
        d.text((310, 74), rs(m) if shot != "top" else "₹55,244 crore", font=F.B(76), fill=F.GOLD + (255,), anchor="mm"); d.text((310, 154), "pile height  " + hs(m), font=F.M(46), fill=(255, 255, 255, 255), anchor="mm")
        if big: F.paste(fr, im, (W - 620) / 2, 214, op)
        # climb map on the left edge
        x, y0, y1 = 62, 1160, 560; lo, hi = math.log(.02), math.log(1.1049e5); Y = lambda v: y0 + (y1 - y0) * (math.log(v) - lo) / (hi - lo); im, d = F.layer(230, 700); oy = 510
        d.rounded_rectangle([x - 4, y1 - oy, x + 4, y0 - oy], 4, fill=(255, 255, 255, 110)); d.rounded_rectangle([x - 5, Y(m) - oy, x + 5, y0 - oy], 5, fill=F.GOLD + (255,))
        for v, s in STOPS:
            on = m >= v * .98; d.ellipse([x - 10, Y(v) - oy - 10, x + 10, Y(v) - oy + 10], fill=(F.GOLD if on else (190, 196, 220)) + (255,)); d.text((x + 24, Y(v) - oy), s, font=F.M(29), fill=((255, 255, 255) if on else (190, 196, 220)) + (255,), anchor="lm")
        d.ellipse([x - 17, Y(m) - oy - 17, x + 17, Y(m) - oy + 17], fill=(255, 255, 255, 255)); d.ellipse([x - 11, Y(m) - oy - 11, x + 11, Y(m) - oy + 11], fill=F.GOLD + (255,)); F.paste(fr, F.shadowed(im, 8, .8), 0, oy, op)
        if shot in ("city", "everest", "space"): s = label(F, "Height to scale, about 0.1 mm a note. Width enlarged.", 27); F.paste(fr, s, (W - s.width) / 2, 424, .95)
        if shot == "top":
            s = label(F, "Pile height: about 110 km", 44, (255, 255, 255), F.B); F.paste(fr, s, (W - s.width) / 2, 196, sm((f - 26) / 10)); s = label(F, "Source: PIB, MSME Samadhaan claims up to June 2026", 28); F.paste(fr, s, (W - s.width) / 2, 276, sm((f - 40) / 10))
    if shot in ("yard", "wide"): s = label(F, "₹500 notes, one straight pile", 34); F.paste(fr, s, (W - s.width) / 2, 176, .95)
    if shot == "calendar": s = label(F, "MSMED Act, for registered micro and small suppliers", 30); F.paste(fr, s, (W - s.width) / 2, 300, sm((f - 30) / 10))
    if shot == "phone":
        s = pill(F, "Live demo, sample data", 40, (14, 16, 34), (255, 255, 255)); F.paste(fr, s, (W - s.width) / 2, 150, .97 * sm((f - 60) / 10))
    if shot == "loop":
        p = pill(F, "resolveai.cc", 74, F.GOLD, (14, 16, 34)); F.paste(fr, p, (W - p.width) / 2, 220, sm(f / 6)); s = label(F, "Follow for more", 42, (255, 255, 255), F.B); F.paste(fr, s, (W - s.width) / 2, 392, sm(f / 6))


def cover(fr, F):
    import numpy as np
    g = np.linspace(0, 1, F.H)[:, None, None]; fr[:] = (fr * (1 - .62 * np.clip((g - .52) / .3, 0, 1))).astype(np.uint8)
    for txt, sz, y, col in (("THIS PILE", 150, 1090, F.WHITE), ("REACHES SPACE", 124, 1235, F.GOLD)):
        im, d = F.layer(F.W, 260); d.text((F.W / 2, 130), txt, font=F.B(sz), fill=col + (255,), anchor="mm", stroke_width=6, stroke_fill=(8, 10, 26, 255)); F.paste(fr, F.shadowed(im, 18), 0, y - 130)
    p = pill(F, "₹55,244 crore in late payment claims", 44, (255, 255, 255), (14, 16, 34)); F.paste(fr, p, (F.W - p.width) / 2, 1330)
