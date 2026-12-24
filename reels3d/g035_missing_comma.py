"""On-screen graphics of Reel 035."""
from ui import *
COVER_FRAME = 20


def graphics(fr, t, shot, f, n, F):
    if shot != "screen": brand(F, fr)
    if shot == "comma": card(F, fr, "$5,000,000", "for one missing comma", 300, sm((f - 40) / 8) * (1 - sm((f - 94) / 8)), GOLD, 700); mid(F, fr, label(F, "A true story", 40), 222, .95 * (1 - sm((f - 34) / 6))); mid(F, fr, label(F, "Illustration, not real footage", 30), 212, .9 * sm((f - 104) / 8))
    if shot == "words":
        for a, b, x, c in ((4, 108, "What the law said", WHITE), (118, 200, "How the dairy read it", WHITE), (212, 999, "How the drivers read it", WHITE)): mid(F, fr, pill(F, x, 54, INK, c), 300, sm((f - a) / 6) * (1 - sm((f - b) / 6)))
    if shot == "court": mid(F, fr, label(F, "US appeals court, 2017", 34), 230, .95)
    if shot == "crowd": card(F, fr, "127 drivers", "$5 million settlement, 2018", 300, sm((f - 8) / 8), GOLD, 760); mid(F, fr, label(F, "Settled with no admission of fault. Source: Bloomberg Law", 28), 438, .9 * sm((f - 12) / 8))
    if shot == "quote": mid(F, fr, label(F, "Typical example", 30), 212, .9); mid(F, fr, pill(F, "One line. Two answers.", 54, GOLD, INK), 300, sm((f - 134) / 8))
    if shot == "screen": demo(F, fr, f, 44)
    if shot == "loop": ending(F, fr, f)


def cover(fr, F): from ui import cover as c; c(F, fr, "1 MISSING COMMA", "$5 MILLION", "A true story from a dairy", 130, 160, 1290)
