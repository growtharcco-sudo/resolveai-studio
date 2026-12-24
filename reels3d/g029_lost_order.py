"""On-screen graphics of Reel 029."""
from ui import *
from ui import _c
COVER_FRAME = 45
K = [(4, 0), (91, 100), (97, 100), (118, 700), (144, 700), (168, 3000), (192, 3000), (240, 36500)]


def graphics(fr, t, shot, f, n, F):
    if shot != "screen": brand(F, fr)
    if shot == "pit": mid(F, fr, label(F, "A typical shop's chat, after one year", 38), 222, .95)
    if shot == "rise":
        v = int(np.interp(f, [k[0] for k in K], [k[1] for k in K])); s = "in 1 day" if f < 97 else "in 1 week" if f < 144 else "in 1 month" if f < 192 else "in 1 year"
        card(F, fr, f"{v:,} messages", s, 300, sm(f / 8), GOLD, 760); mid(F, fr, label(F, "Typical example: 100 messages a day. Picture not to scale.", 28), 438, .9)
    if shot == "gold" and f >= 66:
        z = pop(f, 66); mid(F, fr, pill(F, "Sent 11 days ago. No reply.", 58, RED, WHITE), 300, sm((f - 66) / 5), z)
    if shot == "gone":
        k = "lost"
        if k not in _c:
            im, d = F.layer(560, 190); ff = F.B(130); d.text((280, 95), "₹2 lakh", font=ff, fill=GOLD + (255,), anchor="mm"); L = ff.getlength("₹2 lakh") / 2 + 16; d.line([(280 - L, 112), (280 + L, 84)], fill=RED + (255,), width=16); _c[k] = F.shadowed(im, 14)
        mid(F, fr, _c[k], 320, sm((f - 14) / 6), pop(f, 14))
    if shot == "shelf": mid(F, fr, label(F, "A number. A date. An owner.", 46, WHITE, F.B), 262, sm((f - 40) / 10))
    if shot == "screen": demo(F, fr, f, 44)
    if shot == "loop": ending(F, fr, f)


def cover(fr, F): from ui import cover as c; c(F, fr, "FIND THE", "₹2 LAKH ORDER", "36,500 messages. 1 real order.")
