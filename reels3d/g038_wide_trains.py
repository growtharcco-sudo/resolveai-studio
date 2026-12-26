"""On-screen graphics of Reel 038."""
from ui import *
COVER_FRAME = 40


def graphics(fr, t, shot, f, n, F):
    if shot != "screen": brand(F, fr)
    if shot == "crash": mid(F, fr, label(F, "A true story from France, 2014", 34), 226, .95 * (1 - sm((f - 62) / 6))); card(F, fr, "341 trains", "every one drawn here", 300, sm((f - 84) / 8), GOLD, 720); mid(F, fr, label(F, "Source: Associated Press", 28), 438, .9 * sm((f - 88) / 8))
    if shot == "gap": mid(F, fr, label(F, "Gap drawn bigger than real", 30), 212, .9)
    if shot == "measure": mid(F, fr, pill(F, "Under 30 years old: measured", 50, GREEN, INK), 300, sm((f - 24) / 6) * (1 - sm((f - 50) / 6))); mid(F, fr, pill(F, "The old ones: not measured", 50, RED, WHITE), 300, sm((f - 57) / 6))
    if shot == "old": mid(F, fr, label(F, "Source: CNBC", 28), 212, .9)
    if shot == "cut": card(F, fr, f"{min(1300, int(1300 * sm((f - 8) / 58))):,}", "platforms to cut back", 300, sm((f - 4) / 7), GOLD, 720)
    if shot == "bill": mid(F, fr, label(F, "Source: Associated Press, NPR", 28), 212, .9 * sm((f - 24) / 8))
    if shot == "sheet": mid(F, fr, label(F, "Typical example", 30), 212, .9)
    if shot == "screen": demo(F, fr, f, 46)
    if shot == "loop": ending(F, fr, f)


def cover(fr, F): from ui import cover as c; c(F, fr, "341 TRAINS", "TOO WIDE", "They did not fit the station", 150, 168, 1240)
