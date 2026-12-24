"""City and people props: lunchboxes, bicycles, trains, buildings, clocks, and merge() to turn any prop into one light mesh."""
from space import *
import bmesh


def merge(e, name="merged", keep=False):
    """Everything under e becomes one mesh object with its origin at e, cheap enough to draw a thousand times."""
    bpy.context.view_layer.update(); dg = bpy.context.evaluated_depsgraph_get(); inv = e.matrix_world.inverted(); bm = bmesh.new(); M = []; L = [e] + list(e.children_recursive)
    for o in L:
        if o.type not in ("MESH", "FONT", "CURVE"): continue
        me = bpy.data.meshes.new_from_object(o.evaluated_get(dg), depsgraph=dg); me.transform(inv @ o.matrix_world); sl = [s.material for s in o.material_slots] or [None]; ix = []
        for m in sl:
            if m not in M: M.append(m)
            ix.append(M.index(m))
        k = len(bm.faces); bm.from_mesh(me); bm.faces.ensure_lookup_table()
        for f in bm.faces[k:]: f.material_index = ix[min(f.material_index, len(ix) - 1)]
        bpy.data.meshes.remove(me)
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free(); [me.materials.append(m) for m in M]
    if not keep: [bpy.data.objects.remove(o) for o in L]
    return obj(me)


def dabba(mark="#E5484D", k=1., lid=True):
    """Aluminium lunchbox: three tiers, clip and handle, a painted mark on the lid. 1 unit tall at k=1."""
    e = empty(); al = mat("#D6DBE6", .24, .92); al2 = mat("#B9C0D0", .30, .92); r = .40; p = [(1e-3, 0), (r * .94, 0), (r, .03)]
    for i in range(3): z = i * .27; p += [(r, z + .24), (r * 1.035, z + .25), (r * 1.035, z + .275), (r, z + .285)]
    p += [(r, .84), (r * .96, .875), (r * .55, .90), (1e-3, .905)]; lathe(p, al, 28, parent=e)
    for s in (-1, 1): box(.05, .10, .80, al2, (s * (r + .025), 0, .46), bevel=.012, parent=e)
    box(2 * r + .10, .09, .035, al2, (0, 0, .93), bevel=.012, parent=e); T = 12
    for i in range(T): a, b = pi * i / T, pi * (i + 1) / T; pa, pb = Vector((math.cos(a) * r * .72, 0, .94 + math.sin(a) * .30)), Vector((math.cos(b) * r * .72, 0, .94 + math.sin(b) * .30)); q = (pb - pa).to_track_quat("Z", "Y").to_euler(); capsule(.022, (pb - pa).length, al2, tuple(pa), tuple(q), parent=e)
    if lid: lathe([(1e-3, .912), (.13, .912), (.13, .906)], mat(mark, .5), 20, (.17, -.13, 0), parent=e); box(.20, .05, .012, mat("#14161F", .5), (-.15, -.17, .906), (0, 0, .4), parent=e)
    e.scale = (k,) * 3; return e


MARK = ("#E5484D", "#2E7BE0", "#2FA86A", "#F2A01E", "#8E4FD0", "#14161F")


def dabbawala(h=1.7, **kw):
    kw.setdefault("shirt", "#F7F4EA"); kw.setdefault("trouser", "#EFEADC"); p = person(h=h, **kw); w = mat("#FFFFFF", .75)
    box(.235, .34, .10, w, (0, .012, 1.685), (-.05, 0, 0), .035, 4, parent=p); box(.05, .30, .07, w, (0, .012, 1.735), (-.05, 0, 0), .02, 3, parent=p); return p


def ring(R_, r, m, loc=(0, 0, 0), rot=(0, 0, 0), parent=None, seg=40):
    return lathe([(R_ + r * math.cos(t), r * math.sin(t)) for t in np.linspace(0, 2 * pi, 11)], m, seg, loc, rot, parent=parent)


def bicycle(load=8):
    e = empty(); b = mat("#1A1C28", .5); g = mat("#8A90A8", .3, .8); f = mat("#1E6B4A", .4, coat=.4)
    for y in (-.55, .55):
        ring(.34, .025, b, (0, y, .36), (0, pi / 2, 0), e); ring(.05, .03, g, (0, y, .36), (0, pi / 2, 0), e, 12)
        for k in range(8): a = k * pi / 4; capsule(.006, .30, g, (0, y, .36), (a, 0, 0), parent=e)
    def bar(a, c, r=.022, m=f): a, c = Vector(a), Vector(c); capsule(r, (c - a).length, m, tuple(a), tuple((c - a).to_track_quat("Z", "Y").to_euler()), parent=e)
    S, H, B, R1, F1 = (0, .22, .92), (0, -.38, .95), (0, .10, .36), (0, .55, .36), (0, -.55, .36)
    for a, c in ((S, H), (H, B), (B, S), (B, R1), (S, R1), (H, F1)): bar(a, c)
    bar(H, (0, -.36, 1.12)); bar((-.27, -.34, 1.14), (.27, -.34, 1.14), .02, b); box(.16, .28, .06, b, (0, .24, 1.0), bevel=.03, parent=e); box(.44, .50, .03, g, (0, .60, .80), parent=e)
    for i in range(load): d = dabba(MARK[i % 6], .30); d.parent = e; d.location = ((-.26, .26)[i % 2], .42 + .14 * (i // 2) if i < 6 else .5, .46) if i < 6 else ((-.13, .13)[i % 2], .60, .82)
    return e


def building(seed=1, w=16, d=14, h=40):
    """Old-city block: balconies, shutters, lit windows, shop awnings. One mesh."""
    rnd = random.Random(seed); bm = bmesh.new(); pal = (("#E8A15C", "#C8763A"), ("#7FB6B0", "#4E8C88"), ("#E9C46A", "#C79A35"), ("#D98880", "#B25C55"), ("#A9B7DE", "#6F80B8"), ("#EFE3CF", "#C9B48F"))[seed % 6]; M = [mat(pal[0], .8), mat(pal[1], .8), mat("#FFD48A", .5, emit=1.8), mat("#27304F", .25), mat("#2E9E8A", .7), mat("#E5484D", .7), mat("#F4EFE2", .7)]
    def q(cx, cy, cz, sx, sy, sz, mi):
        v = [bm.verts.new((x + cx, y + cy, z + cz)) for x, y, z in cube_v(sx, sy, sz, 0)]
        for f in CUBE_F: bm.faces.new([v[k] for k in f]).material_index = mi
    q(0, 0, 0, w, d, h, 0); q(0, 0, h, w + .8, d + .8, .8, 1); fl = 5.6; n = int(w // 4)
    for lv in range(int(h // fl)):
        z = lv * fl
        if lv: q(0, -d / 2 - .5, z, w * .94, 1.0, .3, 1)
        for i in range(n):
            x = (i - (n - 1) / 2) * (w * .9 / n)
            if lv == 0: q(x, -d / 2 - .02, .2, w / n * .7, .2, 3.6, 3 if rnd.random() < .5 else 2); q(x, -d / 2 - .9, 3.9, w / n * .78, 1.8, .15, rnd.choice((4, 5, 6)))
            else: q(x, -d / 2 - .02, z + 1.4, w / n * .46, .2, 2.7, 2 if rnd.random() < .45 else 3); q(x - w / n * .33, -d / 2 - .05, z + 1.4, w / n * .15, .25, 2.7, 4); q(x + w / n * .33, -d / 2 - .05, z + 1.4, w / n * .15, .25, 2.7, 4)
            if lv: q(x, -d / 2 - .95, z + 1.25, w / n * .8, .10, .10, 6); [q(x + t * w / n * .12, -d / 2 - .95, z + .3, .08, .08, .95, 6) for t in range(-3, 4)]
    if seed % 2: q(w * .2, 0, h + .8, 4, 4, 3.4, 6)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces); me = bpy.data.meshes.new("bldg"); bm.to_mesh(me); bm.free(); [me.materials.append(m) for m in M]; return obj(me)


def clock(loc, k=1., turn=None, n=0):
    """Wall clock facing -Y. turn(f) = hours."""
    ck = empty(loc); ck.scale = (k,) * 3; lathe([(1e-3, .06), (.92, .06), (1.0, .12), (1.06, .06), (1.06, 0), (1e-3, 0)], mat("#F2B632", .3, .5, coat=.5), 64, rot=(pi / 2, 0, 0), parent=ck); lathe([(1e-3, .0), (.93, .0)], mat("#FBF7EC", .5, emit=.35), 64, (0, -.075, 0), (pi / 2, 0, 0), parent=ck)
    for i in range(12): a = i * pi / 6; box(.05, .03, .16 if i % 3 == 0 else .09, mat("#1A1C28", .5), (.78 * math.sin(a), -.09, .78 * math.cos(a)), (0, a, 0), parent=ck)
    for L, w, sp in ((.46, .075, 1 / 12), (.70, .05, 1.)): h = empty((0, -.11, 0), parent=ck); box(w, .025, L, mat("#1A1C28", .4), (0, 0, 0), z0=-.08, parent=h); bake(h, n, lambda f, sp=sp: dict(rot=(0, turn(f) * 2 * pi * sp, 0)))
    return ck


def plate(t, w, h, col, ink="#FFFFFF", size=None, d=.24):
    e = empty(); box(w, d, h, mat(col, .32, coat=.5), bevel=min(.09, h * .14), seg=4, parent=e)
    L = t.split("\n"); s = size or min(h * .60 / len(L) ** .85, w / max(1, max(len(q) for q in L)) * 1.45)
    for i, q in enumerate(L): text(q, s, mat(ink, .5), (0, -d / 2 - .005, (-(i - (len(L) - 1) / 2)) * s * 1.18), depth=.02, bevel=.004, parent=e)
    return e


def steam(n, loc, N=9, r=.2, rise=1.3, col="#FFFFFF"):
    m = bpy.data.materials.get("steam") or glow(col, .30, .0, .02, .32, 1., name="steam")
    for i in range(N): o = ball(r, m, seg=16); bake(o, n, lambda f, i=i: (lambda a: dict(loc=(loc[0] + .12 * math.sin(a * 5 + i), loc[1] + .05 * math.cos(i * 2 + a * 4), loc[2] + rise * a), scale=max(.001, (.5 + 1.6 * a) * math.sin(pi * a))))(((f + i * 47 / N) % 47) / 47))
