"""Render a 3D Reel, or one share of it.

python r3d/render.py 027_cash_to_space --voice                 narration + timings (work/<id>/)
python r3d/render.py 027_cash_to_space --still yard:0 top:60   test frames (half size, add --full for full size)
python r3d/render.py 027_cash_to_space --part 3/20             this share of all frames -> work/<id>/frames/<shot>/
"""
import sys, os, json, importlib, time
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
sys.path[:0] = [HERE, os.path.join(ROOT, "pipeline"), os.path.join(ROOT, "reels3d")]
FPS = 30; PRE = .13                                                     # cut to a new shot just before its phrase


def timeline(rid):
    """[(shot, first frame, frames)] and the total, from the phrase timings."""
    d = json.load(open(f"{ROOT}/reels3d/{rid}.json")); t = json.load(open(f"{ROOT}/reels3d/{rid}.times.json"))
    total = round(t["total"] * FPS); s = [(p["shot"], 0 if i == 0 else round((t["times"][i][0] - PRE) * FPS)) for i, p in enumerate(d["phrases"]) if p.get("shot")]
    return [(n, a, (s[i + 1][1] if i + 1 < len(s) else total) - a) for i, (n, a) in enumerate(s)], total


if __name__ == "__main__":
    rid = sys.argv[1]; W = f"{ROOT}/work/{rid}"; os.makedirs(W, exist_ok=True)
    if "--voice" in sys.argv:
        import voice
        d = json.load(open(f"{ROOT}/reels3d/{rid}.json")); _, t, T = voice.synth(d["phrases"], f"{W}/voice.wav")
        json.dump({"times": t, "total": T}, open(f"{ROOT}/reels3d/{rid}.times.json", "w")); print("voice", T, "s"); sys.exit()
    R = importlib.import_module("r" + rid); TL, total = timeline(rid); import bpy, lib
    if "--still" in sys.argv:
        for a in [x for x in sys.argv[sys.argv.index("--still") + 1:] if ":" in x]:
            n, f = a.split(":"); k = {q[0]: q[2] for q in TL}[n]; t0 = time.time(); R.SHOTS[n](k); s = bpy.context.scene; t1 = time.time()
            if "--full" not in sys.argv: s.render.resolution_percentage = 50; s.cycles.samples = 24
            for g in f.split(","):
                s.frame_set(int(g)); s.render.filepath = f"{W}/still_{n}_{int(g):03d}.png"; bpy.ops.render.render(write_still=True)
            print(f"STILL {n} n={k} build {t1 - t0:.1f}s render {(time.time() - t1) / len(f.split(',')):.1f}s", flush=True)
        sys.exit()
    i, N = map(int, sys.argv[sys.argv.index("--part") + 1].split("/"))    # interleaved by cost: contiguous share of every shot list
    a, b = total * i // N, total * (i + 1) // N
    for n, s0, k in TL:
        lo, hi = max(a, s0), min(b, s0 + k)
        if lo < hi: t0 = time.time(); R.SHOTS[n](k); lib.render(lo - s0, hi - s0, f"{W}/frames/{n}"); print(f"{n} {lo - s0}..{hi - s0 - 1} in {time.time() - t0:.0f}s", flush=True)
