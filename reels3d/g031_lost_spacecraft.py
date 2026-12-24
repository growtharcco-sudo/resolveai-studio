"""On-screen graphics of Reel 031."""
from ui import *
from ui import _c
COVER_FRAME = 40


def graphics(fr, t, shot, f, n, F):
    if shot != "screen": brand(F, fr)
    if shot == "burn": mid(F, fr, label(F, "A true story, 1999", 40), 222, .95)
    if shot == "cruise": card(F, fr, f"Month {min(9, 1 + int(9 * f / 84))} of 9", "on the way to Mars", 300, sm(f / 6)); mid(F, fr, label(F, "Green: the plan. Red: the real path.", 34), 440, .95)
    if shot == "low": card(F, fr, f"{int(round(170 * sm((f - 38) / 22)))} km too low", "on arrival at Mars", 300, sm((f - 34) / 6), RED); mid(F, fr, label(F, "Illustration, not to scale. Source: NASA", 28), 438, .9)
    if shot == "silent":
        im, d = F.layer(760, 170); d.rounded_rectangle([0, 0, 759, 169], 36, fill=(9, 12, 34, 212)); x = np.arange(30, 731, 4); p = [(int(u), int(85 - (46 * np.sin(u * .09 + f * .5) * np.exp(-((u - 380) / 220) ** 2) * max(0, 1 - f / 34)))) for u in x]; d.line(p, fill=(GREEN if f < 34 else RED) + (255,), width=6, joint="curve"); mid(F, fr, im, 300, 1.)
        if f >= 40: mid(F, fr, pill(F, "NO SIGNAL", 58, RED, WHITE), 450, sm((f - 40) / 4), pop(f, 40))
    if shot == "office": mid(F, fr, label(F, "A typical example", 34), 222, .9)
    if shot == "screen": demo(F, fr, f, 44)
    if shot == "loop": ending(F, fr, f)


def cover(fr, F): from ui import cover as c; c(F, fr, "$125 MILLION", "UNIT MIX-UP", "Why NASA lost a spacecraft", 140, 140)
