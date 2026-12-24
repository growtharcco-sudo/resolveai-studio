"""On-screen graphics of Reel 034."""
from ui import *
COVER_FRAME = 150


def graphics(fr, t, shot, f, n, F):
    if shot != "screen": brand(F, fr)
    if shot == "river": card(F, fr, "2,00,000 a day", "every lunchbox here is one of them", 300, sm((f - 6) / 8), GOLD, 820); mid(F, fr, label(F, "Source: Harvard Business School", 28), 438, .9 * sm((f - 10) / 8))
    if shot == "home": mid(F, fr, label(F, "Illustration, not real footage", 30), 212, .9)
    if shot == "lid":
        for a, txt in ((34, "E = the station"), (58, "12 = the building"), (80, "3 = the floor")): b = {34: 58, 58: 80, 80: 999}[a]; mid(F, fr, pill(F, txt, 60, GOLD, INK), 300, sm((f - a) / 5) * (1 - sm((f - b + 4) / 4)))
        mid(F, fr, label(F, "Marks simplified", 30), 212, .9)
    if shot == "train": card(F, fr, "3 to 12 people", "carry each box", 300, sm((f - 18) / 8))
    if shot == "lunch": mid(F, fr, pill(F, "Right desk. On time.", 54, GREEN, INK), 300, pop(f, 40) if f > 40 else 0)
    if shot == "prof": mid(F, fr, label(F, "Harvard Business School's Stefan Thomke, in short", 32), 240, .95 * sm((f - 60) / 8))
    if shot == "orders": mid(F, fr, pill(F, "Does yours have a code?", 54, GOLD, INK), 300, sm((f - 40) / 8)); mid(F, fr, label(F, "Typical example", 30), 212, .9)
    if shot == "screen": demo(F, fr, f, 44)
    if shot == "loop": ending(F, fr, f)


def cover(fr, F): from ui import cover as c; c(F, fr, "2 LAKH LUNCHES", "ALMOST NO MISTAKES", "How Mumbai does it, every day", 140, 112)
