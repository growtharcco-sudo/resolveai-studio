"""On-screen graphics of Reel 030. HITS = the frame each marble lands (from the physics), so every counter is exact."""
from ui import *
from ui import _c
COVER_FRAME = 60
HITS = [[8, 27, 34, 44, 47, 53, 59, 60, 63, 67, 69, 71, 76, 81, 87, 90, 95, 97, 98, 100, 101, 105, 106, 107, 110, 114, 123, 124, 134, 136, 140, 152, 153, 156, 158, 165, 172], [167, 172, 174, 190, 192, 197, 199, 201, 203, 205, 206, 211, 215, 220, 224, 228], [199, 206, 214, 220, 224, 225, 228, 228, 231, 233, 234, 237, 246, 247, 249, 253, 255, 257, 261, 262, 267, 269, 280, 286], [259, 267, 270, 275, 287, 291, 292, 295, 299, 300, 302, 305, 307, 309, 310, 312, 312, 318, 320, 324, 325, 329, 341]]
OFFS = {"drop": 0, "bins": 130, "hole": 291}
ROWS = (("within 1 hour", GREEN), ("within 1 day", GOLD), ("later than that", (255, 138, 61)), ("never", RED))


def graphics(fr, t, shot, f, n, F):
    if shot != "screen": brand(F, fr)
    if shot == "rack": k = int(max(0, min(23, (f - 8) / 2.6 + 1))) if f >= 8 else 0; card(F, fr, f"{k} of 100", "never get a reply", 300, 1, RED if k else GOLD); mid(F, fr, label(F, "1 marble = 1% of the enquiries sent", 30), 438, .92)
    if shot in OFFS:
        g = f + OFFS[shot]; c = [sum(h <= g for h in H) for H in HITS]; op = sm((f - 60) / 10) if shot == "drop" else 1
        if shot == "hole": op = 1 - sm((f - 72) / 10)
        act = 0 if g < 192 else 1 if g < 237 else 2 if g < 293 else 3; im, d = F.layer(860, 176)
        for i, (s, col) in enumerate(ROWS):
            x = 8 + i * 214; on = i == act; d.rounded_rectangle([x, 4, x + 202, 172], 30, fill=(9, 12, 34, 215), outline=(col if on else (90, 96, 130)) + (255,), width=6 if on else 3); d.text((x + 101, 66), str(c[i]), font=F.B(84), fill=(col if on or c[i] else (150, 156, 185)) + (255,), anchor="mm"); d.text((x + 101, 138), s, font=F.M(25), fill=(235, 238, 250, 255), anchor="mm")
        if op > .01: mid(F, fr, im, 290, op)
    if shot == "wall": card(F, fr, "2,241 companies", "each building is one. Dark = never replied.", 300, sm((f - 20) / 10), GOLD, 780); mid(F, fr, label(F, "US companies, Harvard Business Review, 2011", 28), 438, .92 * sm((f - 24) / 10))
    if shot == "screen": demo(F, fr, f, 44)
    if shot == "loop": ending(F, fr, f)


def cover(fr, F): from ui import cover as c; c(F, fr, "23 OF THESE 100", "GET NO REPLY", "2,241 companies tested", 122, 132)
