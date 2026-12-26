"""On-screen graphics of Reel 039."""
from ui import *
COVER_FRAME = 30


def graphics(fr, t, shot, f, n, F):
    if shot != "screen": brand(F, fr)
    if shot == "fly": card(F, fr, "2 FREE FLIGHTS", "with one vacuum cleaner", 300, sm((f - 34) / 8) * (1 - sm((f - 92) / 6)), GOLD, 800); mid(F, fr, label(F, "Illustration, not a real newspaper", 30), 222, .9 * sm((f - 108) / 8))
    if shot == "scale": mid(F, fr, label(F, "Hoover UK, 1992", 38), 226, .95)
    if shot == "crowd": card(F, fr, f"{min(200000, int(200000 * sm((f - 92) / 40))):,}+", "people bought one", 300, sm((f - 90) / 6), GOLD, 760); mid(F, fr, label(F, "Source: NZ Herald", 28), 438, .9 * sm((f - 94) / 8))
    if shot == "suck": card(F, fr, f"-£{int(50 * sm((f - 8) / 62))} million", "around, estimates vary", 300, sm((f - 4) / 7), (255, 96, 96), 780)
    if shot in ("shop", "loss"): mid(F, fr, label(F, "Typical example", 30), 212, .9)
    if shot == "shop": mid(F, fr, pill(F, "You earn ₹150", 58, GREEN, INK), 300, sm((f - 104) / 6))
    if shot == "loss": mid(F, fr, pill(F, "₹1,000 less 20% = ₹800", 54, RED, WHITE), 300, sm((f - 26) / 6))
    if shot == "screen": demo(F, fr, f, 52)
    if shot == "loop": ending(F, fr, f)


assert 1000 - 850 == 150 and 1000 * 80 // 100 == 800
def cover(fr, F): from ui import cover as c; c(F, fr, "BUY A VACUUM", "FLY FREE", "The offer that cost £50 million", 124, 176, 1240)
