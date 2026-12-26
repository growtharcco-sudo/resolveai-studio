"""On-screen graphics of Reel 037."""
from ui import *
COVER_FRAME = 112


def graphics(fr, t, shot, f, n, F):
    if shot != "screen": brand(F, fr)
    if shot == "planes": mid(F, fr, pill(F, "Where would you add armour?", 56, GOLD, INK), 300, sm((f - 64) / 7)); mid(F, fr, label(F, "Illustration, not real footage", 30), 212, .9)
    if shot == "holes": mid(F, fr, pill(F, "Most people say: here", 54, INK, WHITE), 300, sm((f - 6) / 7))
    if shot == "engine": mid(F, fr, pill(F, "Wrong", 72, RED, WHITE), 300, sm((f - 1) / 4) * (1 - sm((f - 22) / 5))); mid(F, fr, pill(F, "No holes here = armour here", 54, GREEN, INK), 300, sm((f - 32) / 6))
    if shot == "sea": mid(F, fr, pill(F, "You never see their holes", 54, INK, WHITE), 300, sm((f - 22) / 8))
    if shot == "board": card(F, fr, "Abraham Wald", "mathematician, studied damaged planes", 300, sm((f - 34) / 8), GOLD, 860); mid(F, fr, label(F, "Source: American Mathematical Society. Story simplified.", 28), 438, .9 * sm((f - 38) / 8))
    if shot in ("shop", "leave"): mid(F, fr, label(F, "Typical example", 30), 212, .9)
    if shot == "leave": mid(F, fr, pill(F, "No complaint. Just gone.", 54, INK, WHITE), 300, sm((f - 10) / 8))
    if shot == "screen": demo(F, fr, f, 62)
    if shot == "loop": ending(F, fr, f)


def cover(fr, F): from ui import cover as c; c(F, fr, "WHERE WOULD YOU", "ADD ARMOUR?", "Most people get this wrong", 112, 150, 1240)
