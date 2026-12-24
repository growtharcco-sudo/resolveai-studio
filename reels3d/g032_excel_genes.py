"""On-screen graphics of Reel 032."""
from ui import *
from ui import _c
COVER_FRAME = 55


def graphics(fr, t, shot, f, n, F):
    if shot != "screen": brand(F, fr)
    if shot == "helix": mid(F, fr, label(F, "A true story, 2020", 40), 222, .95)
    if shot == "papers": mid(F, fr, label(F, "Study: Genome Biology, 2016 (3,597 papers)", 32), 222, .95); f >= 100 and card(F, fr, "1 in 5 papers", "with Excel gene lists had errors", 370, sm((f - 100) / 6), RED, 760)
    if shot == "rename" and f >= 52: card(F, fr, "MARCHF1", "the official name now", 300, sm((f - 52) / 6))
    if shot == "codes" and f >= 150: card(F, fr, "Tip: set the column to Text", "before you type or paste codes", 300, sm((f - 150) / 8), GOLD, 860)
    if shot == "screen": demo(F, fr, f, 44)
    if shot == "loop": ending(F, fr, f)


def cover(fr, F): from ui import cover as c; c(F, fr, "27 HUMAN GENES", "RENAMED FOR EXCEL", "MARCH1 kept turning into 1-Mar", 122, 112)
