"""On-screen graphics of Reel 033."""
from ui import *
from ui import _c
COVER_FRAME = 8


def graphics(fr, t, shot, f, n, F):
    if shot != "screen": brand(F, fr)
    if shot == "ship": card(F, fr, f"Day {min(6, 1 + int(max(0, f - 58) / 7))} of 6", "nothing gets past", 300, sm((f - 54) / 6)); mid(F, fr, label(F, "A true story, 2021", 40), 222, .95 * (1 - sm((f - 46) / 6)))
    if shot == "slide": mid(F, fr, label(F, "Illustration, not real footage", 30), 212, .9)
    if shot == "size": mid(F, fr, label(F, "Lengths to scale", 32), 212, .9)
    if shot == "digger": mid(F, fr, label(F, "Yes. This really happened.", 44, WHITE, F.B), 262, sm((f - 22) / 8))
    if shot == "queue": card(F, fr, "400 ships", "Count them. More than this waited.", 300, sm((f - 14) / 8), GOLD, 780); mid(F, fr, label(F, "Source: NBC News, March 2021", 28), 438, .9 * sm((f - 18) / 8))
    if shot == "screen": demo(F, fr, f, 44)
    if shot == "loop": ending(F, fr, f)


def cover(fr, F): from ui import cover as c; c(F, fr, "1 STUCK SHIP", "400 WAITING", "The Suez Canal, March 2021", 150, 150)
