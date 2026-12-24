"""On-screen graphics of Reel 036."""
from ui import *
COVER_FRAME = 60


def graphics(fr, t, shot, f, n, F):
    if shot != "screen": brand(F, fr)
    if shot == "flood":
        k = sm((f - 6) / 84); card(F, fr, f"-${int(460 * k)} million", "lost in 45 minutes", 300, sm((f - 4) / 6), (255, 96, 96), 780)
        mid(F, fr, label(F, "Knight Capital, 2012. Source: US SEC", 28), 438, .9 * sm((f - 8) / 8))
    if shot == "eight": card(F, fr, f"{max(0, min(7, int((f - 8) / 10.5) + 1)) if f >= 8 else 0} of 8", "servers updated", 300, sm((f + 2) / 6))
    if shot == "open": mid(F, fr, label(F, "Illustration, not real footage", 30), 212, .9)
    if shot == "orders":
        if f < 62: card(F, fr, f"{min(212, int(212 * max(0, f + 2) / 50))} in", "customer orders", 300, 1., GOLD, 700)
        else: card(F, fr, f"{min(4000000, int(4000000 * sm((f - 62) / 34))):,} out", "orders sent to the market", 300, 1., (255, 96, 96), 860)
        mid(F, fr, label(F, "Source: US SEC", 28), 438, .9)
    if shot == "gone": card(F, fr, "$460 million", "gone in 45 minutes", 300, sm((f - 44) / 8), (255, 96, 96), 780)
    if shot == "sales": mid(F, fr, label(F, "Typical example", 30), 212, .9); mid(F, fr, pill(F, "Old price: ₹25 lost on each", 54, RED, WHITE), 300, sm((f - 104) / 8))
    if shot == "screen": demo(F, fr, f, 44)
    if shot == "loop": ending(F, fr, f)


assert 120 - 95 == 25
def cover(fr, F): from ui import cover as c; c(F, fr, "1 FORGOTTEN SERVER", "$460 MILLION", "Lost in 45 minutes", 112, 140)
