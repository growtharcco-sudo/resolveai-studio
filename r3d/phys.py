"""Physics for 3D Reels: thousands of tumbling objects (balls.c) and true domino chains. Deterministic, so every machine
gets the same motion; results are cached in work/phys/."""
import ctypes, hashlib, math, os, subprocess
import numpy as np
from lib import *
import bpy

_L = None
def _lib():
    global _L
    if _L is None:
        so = os.path.join(ROOT, "work/phys/balls.so"); src = os.path.join(ROOT, "r3d/balls.c"); os.makedirs(os.path.dirname(so), exist_ok=True)
        if not os.path.exists(so) or os.path.getmtime(so) < os.path.getmtime(src): subprocess.run(["gcc", "-O3", "-ffast-math", "-mavx2", "-mfma", "-shared", "-fPIC", "-o", so, src, "-lm"], check=True)
        _L = ctypes.CDLL(so)
    return _L


def spheres(key, n, r, lo, hi, frames, spawn, boxes=(), pegs=(), guide=None, g=9.8, sub=8, it=4, mu=.5, rest=.3, damp=.999, pre=0, zfree=1e9):
    """Simulate n balls. spawn(i) -> (frame, x, y, z, vx, vy, vz). guide(f, x, v, live) -> acceleration (n, 3) or None.
    Returns pos (frames, n, 3), rot (frames, n, 3) with unborn balls far below. pre = frames run before frame 0.
    zfree: above this height they pass each other (no jams in a peg board)."""
    import inspect
    r = np.full(n, r, np.float32) if np.isscalar(r) else np.asarray(r, np.float32)
    sp = np.array([spawn(i) for i in range(n)], np.float32); o = np.argsort(sp[:, 0], kind="stable"); sp, r = sp[o], r[o]
    h = hashlib.md5(repr((key, n, frames, pre, lo, hi, g, sub, it, mu, rest, damp, zfree, [list(b) for b in boxes], [list(p) for p in pegs])).encode() + sp.tobytes() + r.tobytes() + open(os.path.join(ROOT, "r3d/balls.c"), "rb").read() + (inspect.getsource(guide).encode() if guide else b"")).hexdigest()[:12]
    p = os.path.join(ROOT, f"work/phys/{key}_{h}.npz"); os.makedirs(os.path.dirname(p), exist_ok=True)
    kept = os.path.join(ROOT, "reels3d/phys", os.path.basename(p)); p = kept if os.path.exists(kept) else p      # runs that must be exact are kept in the repo
    if os.path.exists(p): z = np.load(p); return z["pos"], z["rot"], z["order"]
    L = _lib(); F = ctypes.POINTER(ctypes.c_float); C = lambda a: a.ctypes.data_as(F); f32 = lambda a: np.ascontiguousarray(np.asarray(a, np.float32))
    x = sp[:, 1:4].copy(order="C"); v = sp[:, 4:7].copy(order="C"); lo, hi = f32(lo), f32(hi); b = f32(np.asarray(boxes).reshape(-1, 6)); c = f32(np.asarray(pegs).reshape(-1, 3))
    rng = np.random.default_rng(5); ax = rng.normal(size=(n, 3)); ax /= np.linalg.norm(ax, axis=1, keepdims=True); ang = rng.uniform(0, 6.28, n); base = rng.uniform(-3.14, 3.14, (n, 3))
    P = np.full((frames, n, 3), -500, np.float32); Rr = np.zeros((frames, n, 3), np.float32); spin = np.zeros((n, 3)); w = rng.uniform(-1, 1, (n, 3))
    for f in range(-pre, frames):
        k = int(np.searchsorted(sp[:, 0], f, "right"))
        if k:
            a = np.zeros((k, 3), np.float32)
            if guide: q = guide(f, x[:k], v[:k], k); a = f32(q) if q is not None else a
            x0 = x[:k].copy()
            L.run(k, C(x), C(v), C(r), C(a), C(lo), C(hi), len(b), C(b), len(c), C(c), ctypes.c_float(1 / FPS), sub, it, ctypes.c_float(g), ctypes.c_float(mu), ctypes.c_float(rest), ctypes.c_float(damp), ctypes.c_float(zfree))
            d = np.linalg.norm(x[:k] - x0, axis=1); d = np.where(d < .004, 0, d); spin[:k] += w[:k] * (d / r[:k])[:, None] * .9
            if f >= 0: P[f, :k] = x[:k]; Rr[f] = base + spin
    np.savez(p + ".tmp.npz", pos=P, rot=Rr, order=o); os.replace(p + ".tmp.npz", p); return P, Rr, o


def instances(pos, rot, kinds, protos, f0=0, scale=None):
    """Draw simulated objects as instances of protos (objects). kinds[i] picks one. True motion blur through velocity."""
    n = pos.shape[1]; me = bpy.data.meshes.new("pts"); me.vertices.add(n)
    for a, t in (("p", "FLOAT_VECTOR"), ("dp", "FLOAT_VECTOR"), ("r", "FLOAT_VECTOR"), ("dr", "FLOAT_VECTOR"), ("f", "FLOAT"), ("k", "INT"), ("s", "FLOAT")): me.attributes.new(a, t, "POINT")
    me.attributes["k"].data.foreach_set("value", np.asarray(kinds, np.int32)); me.attributes["s"].data.foreach_set("value", np.ones(n, np.float32) if scale is None else np.asarray(scale if np.ndim(scale) == 1 else scale[0], np.float32))
    col = bpy.data.collections.new("protos")
    for i, o in enumerate(protos):
        o.name = f"p{i:03d}"
        for c in list(o.users_collection): c.objects.unlink(o)
        col.objects.link(o)
    ob = obj(me); g = bpy.data.node_groups.new("inst", "GeometryNodeTree"); g.interface.new_socket("G", in_out="INPUT", socket_type="NodeSocketGeometry"); g.interface.new_socket("G", in_out="OUTPUT", socket_type="NodeSocketGeometry")
    N = g.nodes; l = g.links; I = N.new("NodeGroupInput"); O = N.new("NodeGroupOutput")
    def at(name, t="FLOAT_VECTOR"): a = N.new("GeometryNodeInputNamedAttribute"); a.data_type = t; a.inputs[0].default_value = name; return a.outputs[0]
    T = N.new("GeometryNodeInputSceneTime"); d = N.new("ShaderNodeMath"); d.operation = "SUBTRACT"; l.new(T.outputs["Frame"], d.inputs[0]); l.new(at("f", "FLOAT"), d.inputs[1])
    def moved(a, b): s = N.new("ShaderNodeVectorMath"); s.operation = "SCALE"; l.new(at(b), s.inputs[0]); l.new(d.outputs[0], s.inputs["Scale"]); q = N.new("ShaderNodeVectorMath"); l.new(at(a), q.inputs[0]); l.new(s.outputs[0], q.inputs[1]); return q.outputs[0]
    sp = N.new("GeometryNodeSetPosition"); l.new(I.outputs[0], sp.inputs[0]); l.new(moved("p", "dp"), sp.inputs["Position"])
    ci = N.new("GeometryNodeCollectionInfo"); ci.inputs[0].default_value = col; ci.inputs["Separate Children"].default_value = True; ci.inputs["Reset Children"].default_value = True
    ip = N.new("GeometryNodeInstanceOnPoints"); l.new(sp.outputs[0], ip.inputs["Points"]); l.new(ci.outputs[0], ip.inputs["Instance"]); ip.inputs["Pick Instance"].default_value = True; l.new(at("k", "INT"), ip.inputs["Instance Index"])
    er = N.new("FunctionNodeEulerToRotation"); l.new(moved("r", "dr"), er.inputs[0]); l.new(er.outputs[0], ip.inputs["Rotation"]); l.new(at("s", "FLOAT"), ip.inputs["Scale"]); l.new(ip.outputs[0], O.inputs[0])
    ob.modifiers.new("i", "NODES").node_group = g; F = len(pos)
    def upd(sc, _=None):
        if me.name not in bpy.data.meshes: return
        f = max(0, min(F - 1, sc.frame_current - f0)); e = min(F - 1, f + 1); a = me.attributes
        dp = pos[e] - pos[f]; bad = np.abs(dp).max(1) > 5; dp = np.where(bad[:, None], 0, dp)
        for k, q in (("p", pos[f]), ("dp", dp), ("r", rot[f]), ("dr", rot[e] - rot[f])): a[k].data.foreach_set("vector", np.ascontiguousarray(q, np.float32).ravel())
        if scale is not None and np.ndim(scale) == 2: a["s"].data.foreach_set("value", np.ascontiguousarray(scale[f], np.float32))
        a["f"].data.foreach_set("value", np.full(n, sc.frame_current, np.float32)); me.update(); me.update_tag()
    HOOKS.append(upd); return ob


HOOKS = []
def frame_hooks(sc):
    for h in list(HOOKS):
        try: h(sc)
        except ReferenceError: HOOKS.remove(h)


# dominoes -----------------------------------------------------------------------------------------------------------
def _push(a, A, B):
    """Smallest angle of domino B when A leans at angle a. A, B = (pivot x, height, thickness)."""
    cx, cz = A[0] + A[1] * math.sin(a), A[1] * math.cos(a)
    lo, hi = 0., math.pi / 2
    def free(q):                                                        # corner of A is behind B's back face
        bx, bz = B[0] - B[2] * math.cos(q), B[2] * math.sin(q); return (cx - bx) * math.cos(q) - (cz - bz) * math.sin(q) <= 0
    if cx < B[0] - B[2] or free(0): return 0.
    for _ in range(22):
        m = (lo + hi) / 2
        if free(m): hi = m
        else: lo = m
    return hi


def _inv(B0, B1, q):
    """How far domino B0 can lean when the next one, B1, is at angle q."""
    lo, hi = 0., math.pi / 2
    for _ in range(24):
        m = (lo + hi) / 2
        if _push(m, B0, B1) <= q: lo = m
        else: hi = m
    return lo


def times(D, start, end, p=.5):
    """Hit times for a row: small ones fall quicker (time ~ height ** p). Last value = the last one lies flat."""
    k = [h ** p for _, h, _ in D]; k[-1] *= 1.6; t = [start]
    for q in k: t.append(t[-1] + q * (end - start) / sum(k))
    return t


def dominoes(D, frames, T):
    """D = [(x centre, height, thickness)], T = frame each one starts to move, plus the frame the last one lands.
    Each falls onto the next, then follows it down without ever passing through. Returns angles (frames, n), radians."""
    B = [(x + t / 2, h, t) for x, h, t in D]; n = len(B); C = [_inv(B[i], B[i + 1], 0.) for i in range(n - 1)] + [math.pi / 2]; A = np.zeros((frames, n), np.float32)
    for f in range(frames):
        for i in range(n - 1, -1, -1):
            u = (f - T[i]) / max(1e-3, T[i + 1] - T[i])
            if u <= 0: continue
            if u < 1: A[f, i] = C[i] * (.3 * u + .7 * u * u)
            elif i == n - 1: A[f, i] = C[i] - .10 * abs(math.sin((f - T[n]) / 5 * math.pi)) * math.exp(-(f - T[n]) / 4)
            else: A[f, i] = max(C[i], _inv(B[i], B[i + 1], float(A[f, i + 1])))
    return A


def bake_domino(o, piv, ang, axis="x", pad=1):
    """o's origin must be its front bottom edge. ang = angles over frames; leans toward +axis."""
    F = len(ang)
    bake(o, F - 1, lambda f: dict(rot=(0, float(ang[int(max(0, min(F - 1, f)))]), 0) if axis == "x" else (-float(ang[int(max(0, min(F - 1, f)))]), 0, 0)), pad)


def bubble(txt, w=1.0, h=.62, d=.34, col="#FFFFFF", ink="#1A1C28", tail=1, name=None):
    """A chunky 3D chat bubble with its message printed on both faces, about 1 unit wide, centred on its middle."""
    import bmesh
    from PIL import Image, ImageDraw, ImageFont
    p = os.path.join(ROOT, "work", "bub_" + hashlib.md5(repr((txt, w, h, col, ink)).encode()).hexdigest()[:10] + ".png")
    if not os.path.exists(p):
        W, H = 640, int(640 * h / w); im = Image.new("RGB", (W, H), col); dr = ImageDraw.Draw(im); L = txt.split("\n"); s = 200
        while max(ImageFont.truetype(FONT, s).getlength(t) for t in L) > W * .8 or s * 1.12 * len(L) > H * .74: s -= 4
        f = ImageFont.truetype(FONT, s); [dr.text((W / 2, H / 2 + (i - (len(L) - 1) / 2) * s * 1.12), t, font=f, fill=ink, anchor="mm") for i, t in enumerate(L)]; im.save(p)
    m = imat(p, .32); m.node_tree.nodes["Principled BSDF"].inputs["Coat Weight"].default_value = .35; side = mat(col, .32, coat=.35)
    r = h * .42; n = 7; out_ = []
    for cx, cz, a0 in ((w / 2 - r, h / 2 - r, 0), (-w / 2 + r, h / 2 - r, 90), (-w / 2 + r, -h / 2 + r, 180), (w / 2 - r, -h / 2 + r, 270)):
        out_ += [(cx + r * math.cos(math.radians(a0 + 90 * i / n)), cz + r * math.sin(math.radians(a0 + 90 * i / n))) for i in range(n + 1)]
    bm = bmesh.new(); b = min(.09, d * .3); rings = []
    prof = [(-d / 2, 1)] + [(-d / 2 + b * (1 - math.cos(math.pi / 2 * i / 4)), 1 - math.sin(math.pi / 2 * i / 4)) for i in range(1, 5)]; prof += [(-y, k) for y, k in prof[::-1]]
    for y, k in prof: q = 1 - b * k / (w / 2), 1 - b * k / (h / 2); rings.append([bm.verts.new((x * q[0], y, z * q[1])) for x, z in out_])
    N = len(out_)
    for a, c in zip(rings, rings[1:]):
        for i in range(N): bm.faces.new((a[i], c[i], c[(i + 1) % N], a[(i + 1) % N])).smooth = True
    F1 = bm.faces.new(rings[0]); F2 = bm.faces.new(rings[-1][::-1])
    tx = tail * w * .34; tv = [bm.verts.new(v) for v in ((tx - .10 * w, -d * .3, -h * .40), (tx + .08 * w, -d * .3, -h * .36), (tx + .15 * w * tail, -d * .3, -h * .74), (tx - .10 * w, d * .3, -h * .40), (tx + .08 * w, d * .3, -h * .36), (tx + .15 * w * tail, d * .3, -h * .74))]
    for q in ((0, 1, 2), (5, 4, 3), (1, 4, 5, 2), (2, 5, 3, 0)): bm.faces.new([tv[i] for i in q])
    uv = bm.loops.layers.uv.new(); bm.faces.ensure_lookup_table()
    for fa in bm.faces:
        fa.material_index = 1
        for lp in fa.loops: x, z = lp.vert.co.x / w + .5, lp.vert.co.z / h + .5; lp[uv].uv = (1 - x if fa is F2 else x, z)
    F1.material_index = F2.material_index = 0; bmesh.ops.recalc_face_normals(bm, faces=bm.faces); me = bpy.data.meshes.new("bubble"); bm.to_mesh(me); bm.free(); me.materials.append(m); me.materials.append(side); return obj(me)
