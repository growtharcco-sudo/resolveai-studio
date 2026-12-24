"""On-screen graphics of Reel 028."""
from ui import *
from ui import _c
COVER_FRAME = 62


def graphics(fr, t, shot, f, n, F):
    if shot != "screen": brand(F, fr)
    if shot == "giant":
        T = 87; 
        for i, w in enumerate(("HACKERS", "FIRE", "STRIKE")):
            a = T + 3 + i * 17; k = ("no", w)
            if k not in _c:
                im, d = F.layer(330, 130); d.rounded_rectangle([4, 14, 325, 116], 34, fill=(9, 12, 34, 215)); ff = F.B(54); d.text((165, 65), w, font=ff, fill=WHITE + (255,), anchor="mm"); L = ff.getlength(w) / 2 + 14; d.line([(165 - L, 72), (165 + L, 58)], fill=RED + (255,), width=11); _c[k] = im
            if f >= a: z = max(.05, pop(f, a)); im = _c[k].resize((int(330 * z), int(130 * z))); F.paste(fr, im, 200 + i * 340 - im.width / 2, 262 - im.height / 2, sm((f - a) / 5))
        if f < 80: mid(F, fr, label(F, "A true story, August 2023", 38), 222, sm(f / 1 + 1) * (1 - sm((f - 74) / 6)))
    if shot == "disk":
        p = min(100, round(100 * max(0, f) / 104)); full = f >= 104
        card(F, fr, "DISK FULL" if full else f"{p}% full", "Toyota's parts ordering system" , 300, 1 if not full or (f - 104) // 7 % 2 == 0 else .82, RED if full else GOLD, 700); mid(F, fr, label(F, "Illustration, not to scale", 27), 440, .85)
    if shot == "plants":
        from r3dcount import OFF
        k = sum(f >= o for o in OFF); card(F, fr, f"{14 - k} of 14 plants", "running", 300, 1, GOLD if k < 14 else RED); mid(F, fr, label(F, "Source: Toyota, 29 August 2023", 28), 438, .9)
    if shot == "cars": card(F, fr, "13,500 cars", "built every day. 1 toy = 1 real car", 300, sm((f - 34) / 10), GOLD, 760); mid(F, fr, label(F, "Average for early 2023, Reuters", 28), 438, .9 * sm((f - 40) / 10))
    if shot == "fix": mid(F, fr, label(F, "Production started again the next day", 38, WHITE, F.B), 262, sm((f - 18) / 8))
    if shot == "screen": demo(F, fr, f, 44)
    if shot == "loop": ending(F, fr, f)


def cover(fr, F): from ui import cover as c; c(F, fr, "1 FULL DISK", "14 FACTORIES STOPPED", "The true Toyota story of 2023", 150, 110)
