"""On-screen graphics shared by 3D Reels: brand line, labels, pills, cards, the cover."""
import numpy as np
_c = {}
INK = (14, 16, 34); GOLD = (255, 200, 66); RED = (229, 72, 77); GREEN = (53, 201, 120); WHITE = (255, 255, 255)


def sm(x): x = max(0, min(1, x)); return x * x * (3 - 2 * x)
def pop(f, a, d=8):
    x = max(0, min(1, (f - a) / d)) - 1; return x * x * (2.6 * x + 1.6) + 1
def label(F, txt, size=30, fill=(235, 238, 250), font=None):
    k = ("l", txt, size, fill)
    if k not in _c: f = (font or F.M)(size); w = int(f.getlength(txt)) + 60; im, d = F.layer(w, size * 2 + 20); d.text((w / 2, size + 10), txt, font=f, fill=fill + (255,), anchor="mm"); _c[k] = F.shadowed(im, 8, .95)
    return _c[k]
def pill(F, txt, size, bg, fg):
    k = ("p", txt, size, bg)
    if k not in _c: f = F.B(size); w = int(f.getlength(txt) + size * 1.5); h = int(size * 1.8); im, d = F.layer(w + 40, h + 40); d.rounded_rectangle([20, 20, w + 20, h + 20], h // 2, fill=bg + (255,)); d.text((20 + w / 2, 20 + h / 2), txt, font=f, fill=fg + (255,), anchor="mm"); _c[k] = F.shadowed(im, 12, .6)
    return _c[k]
def mid(F, fr, im, y, op=1., z=1.):
    if op <= 0 or z <= .02: return
    if abs(z - 1) > .004: im = im.resize((max(1, int(im.width * z)), max(1, int(im.height * z))))
    F.paste(fr, im, (F.W - im.width) / 2, y - im.height / 2, min(1, op))
def card(F, fr, big, small, y=300, op=1., col=GOLD, w=640):
    """A number card: big line in colour, small line in white."""
    k = ("c", big, small, col, w)
    if k not in _c:
        im, d = F.layer(w, 210); d.rounded_rectangle([0, 0, w - 1, 209], 40, fill=(9, 12, 34, 212), outline=col + (255,), width=4); s = 84
        while F.B(s).getlength(big) > w - 60: s -= 4
        d.text((w / 2, 76), big, font=F.B(s), fill=col + (255,), anchor="mm"); s = 46
        while F.M(s).getlength(small) > w - 60: s -= 2
        d.text((w / 2, 158), small, font=F.M(s), fill=WHITE + (255,), anchor="mm"); _c[k] = im
        if len(_c) > 900: _c.clear(); _c[k] = im
    mid(F, fr, _c[k], y, op)
def brand(F, fr): mid(F, fr, label(F, "ResolveAI", 34, WHITE, F.B), 152, .85)
def ending(F, fr, f): mid(F, fr, pill(F, "resolveai.cc", 74, GOLD, INK), 300, sm(f / 6)); mid(F, fr, label(F, "Follow for more", 42, WHITE, F.B), 420, sm(f / 6))
def demo(F, fr, f, a=40): mid(F, fr, pill(F, "Live demo, sample data", 40, INK, WHITE), 215, .97 * sm((f - a) / 10))
def cover(F, fr, l1, l2, sub, s1=150, s2=124, y=1090):
    g = np.linspace(0, 1, F.H)[:, None, None]; fr[:] = (fr * (1 - .72 * np.clip((g - (y - 230) / F.H) / .16, 0, 1))).astype(np.uint8)
    for txt, sz, yy, col in ((l1, s1, y, WHITE), (l2, s2, y + 145, GOLD)):
        while F.B(sz).getlength(txt) > 1000: sz -= 4
        im, d = F.layer(F.W, 260); d.text((F.W / 2, 130), txt, font=F.B(sz), fill=col + (255,), anchor="mm", stroke_width=6, stroke_fill=(8, 10, 26, 255)); F.paste(fr, F.shadowed(im, 18), 0, yy - 130)
    s = 44
    while F.B(s).getlength(sub) > 880: s -= 2
    p = pill(F, sub, s, WHITE, INK); F.paste(fr, p, (F.W - p.width) / 2, y + 240)
