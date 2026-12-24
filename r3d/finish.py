"""Join the rendered shots, add captions, the height meter and labels, sound, and write queue-ready files.

python r3d/finish.py 027_cash_to_space <folder with the <shot>__<frame>.mp4 parts>  [--frames 0,200,...]
"""
import sys, os, json, glob, subprocess, importlib, math
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont, ImageFilter
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [HERE]
from render import timeline, ROOT, FPS
sys.path[:0] = [os.path.join(ROOT, "reels3d")]
W, H = 1080, 1920; GOLD = (255, 200, 66); WHITE = (255, 255, 255)
B = lambda s: ImageFont.truetype(f"{ROOT}/assets/fonts/InterTight-900.ttf", s); M = lambda s: ImageFont.truetype(f"{ROOT}/assets/fonts/InterTight-700.ttf", s)


def layer(w, h): im = Image.new("RGBA", (w, h)); return im, ImageDraw.Draw(im)
def shadowed(im, blur=14, a=.85):
    s = Image.new("RGBA", im.size, (4, 6, 20, 0)); s.putalpha(im.getchannel("A").filter(ImageFilter.GaussianBlur(blur)).point(lambda v: int(min(255, v * 1.7) * a))); return Image.alpha_composite(s, im)
def paste(fr, im, x, y, op=1.):
    """RGBA picture onto a BGR frame (top left x, y)."""
    a = np.asarray(im); h, w = a.shape[:2]; x, y = int(round(x)), int(round(y)); x0, y0 = max(0, -x), max(0, -y); x1, y1 = min(w, W - x), min(h, H - y)
    if x0 >= x1 or y0 >= y1: return
    p = a[y0:y1, x0:x1]; al = p[..., 3:4].astype(np.float32) * (op / 255); r = fr[y + y0:y + y1, x + x0:x + x1]; r[:] = (r * (1 - al) + p[..., 2::-1] * al).astype(np.uint8)


def chunks(cap, limit=17):
    """Two to four words at a time, never splitting a number from its unit."""
    w = cap.split(); out = []; cur = []
    for i, x in enumerate(w):
        cur.append(x); n = len(" ".join(cur)); nx = w[i + 1] if i + 1 < len(w) else None
        glue = nx and nx.strip(".,?") in ("lakh", "crore", "notes", "metres", "centimetres", "days") and x[-1:].isdigit()
        if nx is None or x[-1] in ".?" or (n + 1 + len(nx) > limit and not glue): out.append(cur); cur = []
    return out


def spoken(w):                                                         # rough speaking length of a caption word
    d = sum(c.isdigit() for c in w); return len(w) + d * 5.5 + (7 if "₹" in w else 0) + (3 if w[-1] in ".,?" else 0) + (14 if "resolveai.cc" in w else 0)


class Captions:
    def __init__(s, d, times):
        s.L = []; s.C = {}
        for p, (a, b) in zip(d["phrases"], times):
            cs = chunks(p["cap"]); tot = sum(spoken(w) for c in cs for w in c); t = a
            for c in cs:
                ws = []
                for w in c: e = t + (b - a) * spoken(w) / tot; ws.append((t, e)); t = e
                s.L.append((c, ws, ws[0][0], b + min(.25, p.get("pause", .2)) if c is cs[-1] else ws[-1][1]))
    def draw(s, fr, t, y=1395):
        for c, ws, a, b in s.L:
            if (a - .03 if a > .3 else 0) <= t < b:
                act = max((i for i, (x, _) in enumerate(ws) if x <= t + .02), default=0); k = (id(c), act)
                if k not in s.C:
                    sz = 104
                    while B(sz).getlength(" ".join(c)) > 940: sz -= 4
                    f = B(sz); sp = f.getlength(" "); tw = f.getlength(" ".join(c)); im, d = layer(W, 210); x = (W - tw) / 2
                    for i, w in enumerate(c): d.text((x, 105), w, font=f, fill=(GOLD if i == act else WHITE) + (255,), anchor="lm", stroke_width=5, stroke_fill=(8, 10, 26, 255)); x += f.getlength(w) + sp
                    s.C[k] = shadowed(im)
                q = 1 if a < .3 else min(1, (t - a + .03) / .12); z = 1 + .14 * (1 - q) ** 2; im = s.C[k]
                if z > 1.004: im = im.resize((int(W * z), int(210 * z)), Image.BILINEAR)
                paste(fr, im, (W - im.width) / 2, y - im.height / 2, .4 + .6 * q); return


def write_cover(R, W_, fr): R.cover(fr).save(f"{W_}/cover.png")


if __name__ == "__main__":
    rid, src = sys.argv[1], sys.argv[2]; d = json.load(open(f"{ROOT}/reels3d/{rid}.json")); tm = json.load(open(f"{ROOT}/reels3d/{rid}.times.json")); TL, total = timeline(rid); W_ = f"{ROOT}/work/{rid}"; os.makedirs(W_, exist_ok=True)
    G = importlib.import_module("g" + rid); cap = Captions(d, tm["times"]); start = {n: a for n, a, _ in TL}
    parts = {}
    for f in glob.glob(f"{src}/**/*__*.mp4", recursive=True): n, a = os.path.basename(f)[:-4].split("__"); parts[start[n] + int(a)] = f
    only = [int(x) for x in sys.argv[sys.argv.index("--frames") + 1].split(",")] if "--frames" in sys.argv else None
    if not only:
        enc = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-vf", "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p", "-c:v", "libx264", "-crf", "16", "-preset", "medium", "-profile:v", "high", "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709", f"{W_}/silent.tmp.mp4"], stdin=subprocess.PIPE)
    n = 0
    for a in sorted(parts):
        assert a == n or only, f"frames missing: {n}..{a - 1}"
        dec = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-i", parts[a], "-vf", "scale=in_color_matrix=bt709:in_range=tv", "-f", "rawvideo", "-pix_fmt", "bgr24", "-"], stdout=subprocess.PIPE); n = a
        while True:
            b = dec.stdout.read(W * H * 3)
            if len(b) < W * H * 3: break
            if not only or n in only:
                fr = np.frombuffer(b, np.uint8).reshape(H, W, 3).copy(); shot = [q for q in TL if q[1] <= n][-1]; raw = fr.copy() if n == G.COVER_FRAME else None
                G.graphics(fr, n / FPS, shot[0], n - shot[1], shot[2], sys.modules[__name__]); cap.draw(fr, n / FPS)
                if raw is not None: G.cover(raw, sys.modules[__name__]); cv2.imwrite(f"{W_}/cover.png", raw)
                if only: cv2.imwrite(f"{W_}/f{n:04d}.jpg", fr)
                else: enc.stdin.write(fr.tobytes())
            n += 1
    if only: sys.exit()
    assert n == total, (n, total); enc.stdin.close(); assert enc.wait() == 0; os.replace(f"{W_}/silent.tmp.mp4", f"{W_}/silent.mp4")
    import sound; m = importlib.import_module("s" + rid).score(TL, tm["total"], tm["times"]); sound.master(m, f"{W_}/voice.wav", f"{W_}/audio.wav")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", f"{W_}/silent.mp4", "-i", f"{W_}/audio.wav", "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "256k", "-t", str(total / FPS), "-movflags", "+faststart", f"{W_}/video.mp4"], check=True)
    au = float(subprocess.run(["ffprobe", "-v", "error", "-select_streams", "a", "-show_entries", "stream=duration", "-of", "csv=p=0", f"{W_}/video.mp4"], capture_output=True, text=True).stdout.strip().rstrip(",")); assert au > total / FPS - .1, f"sound ends early: {au} of {total / FPS}"; print("done", f"{W_}/video.mp4")
