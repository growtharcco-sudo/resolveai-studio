"""ResolveAI 3D kit: Blender (bpy) building blocks for Reels. Free: pip install bpy, Cycles on the CPU.

Look: premium toy diorama at dusk. Navy night, gold cash, soft light, real motion blur and depth of field.
Everything is animated by functions of the frame number and baked to keys (bake), so any frame range can be
rendered alone: GitHub Actions renders a Reel in parallel (see .github/workflows/render3d.yml).
"""
import bpy, math, os, random
import numpy as np
from mathutils import Vector, Euler

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FONT = os.path.join(ROOT, "assets/fonts/InterTight-900.ttf")
FPS = 30
GOLD, NAVY, PAPER, INK, TEAL, RED = "#F2B632", "#0C1230", "#F4EFE2", "#14161F", "#2FB7A3", "#E5484D"


def lin(h):
    h = h.lstrip("#"); c = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    return tuple(x / 12.92 if x <= .04045 else ((x + .055) / 1.055) ** 2.4 for x in c) + (1.0,)


# easing -------------------------------------------------------------------------------------------------------------
def clamp(x, a=0., b=1.): return max(a, min(b, x))
def smooth(x): x = clamp(x); return x * x * x * (x * (6 * x - 15) + 10)
def out(x, p=3): return 1 - (1 - clamp(x)) ** p
def inn(x, p=3): return clamp(x) ** p
def mix(a, b, t): return a + (b - a) * t
def back(x, s=1.6): x = clamp(x) - 1; return x * x * ((s + 1) * x + s) + 1
def bounce(t, d=.16):
    """Settle after a hit at t=0 (seconds): small damped hops."""
    return abs(math.sin(t / d * math.pi)) * math.exp(-t * 9) if t > 0 else 0


# scene --------------------------------------------------------------------------------------------------------------
def reset(samples=14, res=(1080, 1920), look="AgX - Medium High Contrast", exposure=0.0):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    s = bpy.context.scene; s.render.engine = "CYCLES"; c = s.cycles
    c.device = "CPU"; c.samples = samples; c.use_adaptive_sampling = True; c.adaptive_threshold = .02
    c.use_denoising = True; c.denoiser = "OPENIMAGEDENOISE"; c.denoising_input_passes = "RGB_ALBEDO_NORMAL"
    c.max_bounces = 4; c.diffuse_bounces = 1; c.glossy_bounces = 2; c.transmission_bounces = 3; c.transparent_max_bounces = 12
    c.caustics_reflective = c.caustics_refractive = False; c.sample_clamp_indirect = 4; c.sample_clamp_direct = 12
    r = s.render; r.resolution_x, r.resolution_y = res; r.fps = FPS; r.use_motion_blur = True; r.motion_blur_shutter = .5
    r.use_persistent_data = True; r.image_settings.file_format = "PNG"; r.image_settings.color_mode = "RGB"; r.image_settings.compression = 5
    s.view_settings.view_transform = "AgX"; s.view_settings.look = look; s.view_settings.exposure = exposure
    s.world = bpy.data.worlds.new("w")
    import phys; phys.HOOKS.clear(); bpy.app.handlers.frame_change_pre.append(lambda sc, dg=None: phys.frame_hooks(sc))
    return s


def link(o): bpy.context.scene.collection.objects.link(o); return o


def sky(stops, strength=1.0, stars=0.0, sun=None):
    """Vertical gradient world: stops = [(elevation -1..1, '#hex')]. stars = brightness of a star field."""
    w = bpy.context.scene.world; w.use_nodes = True; n = w.node_tree.nodes; l = w.node_tree.links; n.clear()
    o = n.new("ShaderNodeOutputWorld"); bg = n.new("ShaderNodeBackground"); bg.inputs[1].default_value = strength
    tc = n.new("ShaderNodeTexCoord"); sp = n.new("ShaderNodeSeparateXYZ"); mr = n.new("ShaderNodeMapRange"); cr = n.new("ShaderNodeValToRGB")
    mr.inputs[1].default_value = -1; mr.inputs[2].default_value = 1
    l.new(tc.outputs["Generated"], sp.inputs[0]); l.new(sp.outputs[2], mr.inputs[0]); l.new(mr.outputs[0], cr.inputs[0])
    ramp(cr, [((e + 1) / 2, c) for e, c in stops]); col = cr.outputs[0]
    if stars:
        vo = n.new("ShaderNodeTexVoronoi"); vo.inputs["Scale"].default_value = 170
        wn = n.new("ShaderNodeTexNoise"); wn.inputs["Scale"].default_value = 60
        m = n.new("ShaderNodeMapRange"); m.inputs[1].default_value = .11; m.inputs[2].default_value = .02
        l.new(tc.outputs["Generated"], vo.inputs["Vector"]); l.new(vo.outputs["Distance"], m.inputs[0])
        l.new(tc.outputs["Generated"], wn.inputs["Vector"])
        p = n.new("ShaderNodeMath"); p.operation = "POWER"; p.inputs[1].default_value = 5; l.new(wn.outputs[0], p.inputs[0])
        k = n.new("ShaderNodeMath"); k.operation = "MULTIPLY"; l.new(m.outputs[0], k.inputs[0]); l.new(p.outputs[0], k.inputs[1])
        k2 = n.new("ShaderNodeMath"); k2.operation = "MULTIPLY"; k2.inputs[1].default_value = stars * 30; l.new(k.outputs[0], k2.inputs[0])
        a = n.new("ShaderNodeVectorMath"); a.operation = "ADD"; l.new(col, a.inputs[0]); l.new(k2.outputs[0], a.inputs[1]); col = a.outputs[0]
    l.new(col, bg.inputs[0]); l.new(bg.outputs[0], o.inputs[0])


def ramp(cr, stops):
    e = cr.color_ramp.elements
    while len(e) > 1: e.remove(e[0])
    e[0].position, e[0].color = stops[0][0], lin(stops[0][1])
    for p, c in stops[1:]: x = e.new(p); x.color = lin(c)


_M = {}
def mat(color, rough=.55, metal=0., emit=0., coat=0., name=None, bump=None):
    k = name or (color, rough, metal, emit, coat, bump)
    if k in _M and _M[k] in bpy.data.materials: return bpy.data.materials[_M[k]]
    m = bpy.data.materials.new(str(k)[:50]); m.use_nodes = True; b = m.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = lin(color); b.inputs["Roughness"].default_value = rough; b.inputs["Metallic"].default_value = metal
    b.inputs["Coat Weight"].default_value = coat
    if emit: b.inputs["Emission Color"].default_value = lin(color); b.inputs["Emission Strength"].default_value = emit
    if bump:
        n = m.node_tree.nodes; l = m.node_tree.links; t = n.new("ShaderNodeTexNoise"); t.inputs["Scale"].default_value = bump[0]
        bp = n.new("ShaderNodeBump"); bp.inputs["Strength"].default_value = bump[1]; l.new(t.outputs[0], bp.inputs["Height"]); l.new(bp.outputs[0], b.inputs["Normal"])
    _M[k] = m.name; return m


def imat(path, rough=.5, emit=0., alpha=False):
    """Image material (uses the mesh UVs)."""
    m = bpy.data.materials.new(os.path.basename(path)); m.use_nodes = True; n = m.node_tree.nodes; l = m.node_tree.links; b = n["Principled BSDF"]
    t = n.new("ShaderNodeTexImage"); t.image = bpy.data.images.load(path); t.extension = "EXTEND"
    l.new(t.outputs[0], b.inputs["Base Color"]); b.inputs["Roughness"].default_value = rough
    if emit: l.new(t.outputs[0], b.inputs["Emission Color"]); b.inputs["Emission Strength"].default_value = emit; b.inputs["Base Color"].default_value = (0, 0, 0, 1)
    if alpha: l.new(t.outputs[1], b.inputs["Alpha"])
    return m


# meshes -------------------------------------------------------------------------------------------------------------
def mesh(name, v, f, m=None, smooth_=False, uv=None):
    me = bpy.data.meshes.new(name); me.from_pydata([tuple(x) for x in v], [], [tuple(x) for x in f]); me.update()
    if uv is not None:
        u = me.uv_layers.new(); u.data.foreach_set("uv", np.asarray(uv, np.float32).ravel())
    if smooth_: me.polygons.foreach_set("use_smooth", [True] * len(me.polygons))
    if m: me.materials.append(m)
    return me


def obj(me, loc=(0, 0, 0), rot=(0, 0, 0), scale=(1, 1, 1), parent=None):
    o = bpy.data.objects.new(me.name if me else "empty", me); o.location = loc; o.rotation_euler = rot
    o.scale = (scale,) * 3 if isinstance(scale, (int, float)) else scale; o.parent = parent
    return link(o)


def empty(loc=(0, 0, 0), rot=(0, 0, 0), parent=None): return obj(None, loc, rot, parent=parent)


CUBE_F = [(0, 3, 2, 1), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)]
def cube_v(sx, sy, sz, z0=None):
    x, y = sx / 2, sy / 2; a, b = (-sz / 2, sz / 2) if z0 is None else (z0, z0 + sz)
    return [(-x, -y, a), (x, -y, a), (x, y, a), (-x, y, a), (-x, -y, b), (x, -y, b), (x, y, b), (-x, y, b)]


def box(sx, sy, sz, m, loc=(0, 0, 0), rot=(0, 0, 0), bevel=0., seg=3, parent=None, z0=None):
    o = obj(mesh("box", cube_v(sx, sy, sz, z0), CUBE_F, m), loc, rot, parent=parent)
    if bevel: b = o.modifiers.new("b", "BEVEL"); b.width = bevel; b.segments = seg; smooth_obj(o)
    return o


def smooth_obj(o): o.data.polygons.foreach_set("use_smooth", [True] * len(o.data.polygons)); return o


def lathe(profile, m, seg=48, loc=(0, 0, 0), rot=(0, 0, 0), scale=1, parent=None, smooth_=True):
    """Revolve [(radius, z)] round z: cups, heads, bottles, towers."""
    v = [(r * math.cos(2 * math.pi * i / seg), r * math.sin(2 * math.pi * i / seg), z) for r, z in profile for i in range(seg)]
    f = [(j * seg + i, j * seg + (i + 1) % seg, (j + 1) * seg + (i + 1) % seg, (j + 1) * seg + i) for j in range(len(profile) - 1) for i in range(seg)]
    return obj(mesh("lathe", v, f, m, smooth_), loc, rot, scale, parent)


def ball(r, m, loc=(0, 0, 0), scale=(1, 1, 1), rot=(0, 0, 0), parent=None, seg=32):
    k = seg // 2; prof = [(max(1e-4, math.sin(math.pi * i / k)) * r, -math.cos(math.pi * i / k) * r) for i in range(k + 1)]
    return lathe(prof, m, seg, loc, rot, scale, parent)


def capsule(r, h, m, loc=(0, 0, 0), rot=(0, 0, 0), r2=None, parent=None, scale=1):
    """Rounded limb from z=0 (radius r) to z=h (radius r2)."""
    r2 = r2 or r; n = 8
    p = [(max(1e-4, r * math.sin(math.pi / 2 * i / n)), -r * math.cos(math.pi / 2 * i / n)) for i in range(n + 1)]
    p += [(max(1e-4, r2 * math.cos(math.pi / 2 * i / n)), h + r2 * math.sin(math.pi / 2 * i / n)) for i in range(n + 1)]
    return lathe(p, m, 28, loc, rot, scale, parent)


def text(s, size, m, loc=(0, 0, 0), rot=(math.pi / 2, 0, 0), depth=.08, bevel=.012, align="CENTER", parent=None):
    c = bpy.data.curves.new("t", "FONT"); c.body = s; c.size = size; c.extrude = depth * size; c.bevel_depth = bevel * size; c.bevel_resolution = 3
    c.align_x = align; c.align_y = "CENTER"; c.space_word = 1.9
    c.font = bpy.data.fonts.get("InterTight") or bpy.data.fonts.load(FONT); c.materials.append(m)
    return obj(c, loc, rot, parent=parent)


# light and camera ---------------------------------------------------------------------------------------------------
def aim(o, target): o.rotation_euler = (Vector(target) - Vector(o.location)).to_track_quat("-Z", "Y").to_euler()


def area(loc, target, power, size, color="#FFFFFF", size_y=None):
    d = bpy.data.lights.new("a", "AREA"); d.energy = power; d.size = size; d.color = lin(color)[:3]
    if size_y: d.shape = "RECTANGLE"; d.size_y = size_y
    o = obj(d, loc); aim(o, target); o.visible_camera = False; return o


def sunlight(rot, strength, color="#FFFFFF", angle=.03):
    d = bpy.data.lights.new("s", "SUN"); d.energy = strength; d.color = lin(color)[:3]; d.angle = angle; return obj(d, rot=rot)


def camera(lens=35, fstop=None):
    d = bpy.data.cameras.new("c"); d.lens = lens; d.sensor_fit = "VERTICAL"; d.sensor_height = 36; d.clip_start = .005; d.clip_end = 20000
    o = obj(d); bpy.context.scene.camera = o
    if fstop: d.dof.use_dof = True; d.dof.aperture_fstop = fstop
    return o


def bake(o, n, fn, pad=1):
    """fn(frame float) -> dict(loc=, rot=, scale=). Baked on every frame so motion blur is true."""
    for f in range(-pad, n + pad + 1):
        r = fn(float(f))
        if "loc" in r: o.location = r["loc"]; o.keyframe_insert("location", frame=f)
        if "rot" in r: o.rotation_euler = r["rot"]; o.keyframe_insert("rotation_euler", frame=f)
        if "scale" in r:
            s = r["scale"]; o.scale = (s,) * 3 if isinstance(s, (int, float)) else s; o.keyframe_insert("scale", frame=f)


def fly(cam, n, pos, look, roll=None, focus=None, lens=None, shake=0.):
    """Camera path: pos(f), look(f) -> points; optional roll(f) radians, focus(f) metres, lens(f)."""
    prev = None
    for f in range(-1, n + 2):
        p, t = Vector(pos(f)), Vector(look(f))
        q = (t - p).to_track_quat("-Z", "Y"); e = q.to_euler("XYZ", prev) if prev else q.to_euler()
        if roll: e = (q @ Euler((0, 0, roll(f))).to_quaternion()).to_euler("XYZ", prev) if prev else (q @ Euler((0, 0, roll(f))).to_quaternion()).to_euler()
        if shake:
            e.x += shake * (math.sin(f * .9) + math.sin(f * 1.7 + 1)) * .5; e.y += shake * math.sin(f * 1.3 + 2)
        cam.location = p; cam.rotation_euler = e; cam.keyframe_insert("location", frame=f); cam.keyframe_insert("rotation_euler", frame=f); prev = e.copy()
        if cam.data.dof.use_dof: cam.data.dof.focus_distance = focus(f) if focus else (t - p).length; cam.data.dof.keyframe_insert("focus_distance", frame=f)
        if lens: cam.data.lens = lens(f); cam.data.keyframe_insert("lens", frame=f)


# props --------------------------------------------------------------------------------------------------------------
def note_texture(path):
    """Our own stylised note face (no portrait, no emblem, no real banknote design)."""
    if os.path.exists(path): return path
    from PIL import Image, ImageDraw, ImageFont
    W, H = 1500, 660; im = Image.new("RGB", (W, H), "#C9C3A8"); d = ImageDraw.Draw(im)
    for i in range(0, 900, 14): d.ellipse([W * .22 - i, H / 2 - i, W * .22 + i, H / 2 + i], outline="#B7B08F", width=3)
    d.rectangle([24, 24, W - 24, H - 24], outline="#7D7A5E", width=10); d.rectangle([50, 50, W - 50, H - 50], outline="#A09B7C", width=4)
    f = ImageFont.truetype(FONT, 262); d.text((W * .222, H / 2), "500", font=f, fill="#5E6B4E", anchor="mm")
    f = ImageFont.truetype(FONT, 120); d.text((W - 90, 80), "₹500", font=f, fill="#6B6A4C", anchor="ra"); d.text((90, H - 80), "₹", font=f, fill="#6B6A4C", anchor="ls")
    d.rectangle([W * .70, 50, W * .725, H - 50], fill="#8FA07A"); im.save(path); return path


def bundle_mesh(sx=1.5, sy=.66, h=.1, tex=None, band=True):
    """A pack of 100 notes: note face on top, fine paper lines on the sides, a white paper band."""
    v = cube_v(sx, sy, h, 0); f = list(CUBE_F)
    uv = [(0, 0), (0, 1), (1, 1), (1, 0), (0, 0), (1, 0), (1, 1), (0, 1)] + [(0, 0), (1, 0), (1, 1), (0, 1)] * 4
    me = mesh("bundle", v, f, None, uv=uv)
    top = imat(tex, .7); me.materials.append(top)
    m = bpy.data.materials.new("edges"); m.use_nodes = True; n = m.node_tree.nodes; l = m.node_tree.links; b = n["Principled BSDF"]; b.inputs["Roughness"].default_value = .8
    tc = n.new("ShaderNodeTexCoord"); mp = n.new("ShaderNodeMapping"); mp.inputs["Scale"].default_value = (.6, .6, 260 / (h / .1) * .1 / .1)
    ns = n.new("ShaderNodeTexNoise"); ns.inputs["Scale"].default_value = 1.0; cr = n.new("ShaderNodeValToRGB"); ramp(cr, [(.34, "#7E7A5C"), (.5, "#CFC9AC"), (.7, "#ECE7CF")])
    l.new(tc.outputs["Object"], mp.inputs[0]); l.new(mp.outputs[0], ns.inputs["Vector"]); l.new(ns.outputs[0], cr.inputs[0]); l.new(cr.outputs[0], b.inputs["Base Color"])
    me.materials.append(m)
    for i, p in enumerate(me.polygons): p.material_index = 0 if i < 2 else 1
    if band:   # merged into the same mesh so thousands of packs stay light
        import bmesh
        bm = bmesh.new(); bm.from_mesh(me); g = bmesh.ops.create_cube(bm, size=1)["verts"]
        for q in g: q.co = Vector((q.co.x * sx * .16, q.co.y * (sy * 1.012), q.co.z * h * 1.03 + h / 2))
        me.materials.append(mat(GOLD, .45))
        for fa in {fa for q in g for fa in q.link_faces}: fa.material_index = 2
        bm.to_mesh(me); bm.free()
    return me


def person(m_skin="#8D5A3B", shirt="#2D5BD0", trouser="#22263A", hair="#17120F", h=1.7, loc=(0, 0, 0), rz=0., tash=True, arm=(0, 0), look_up=0.):
    """Toy figure, h metres tall, facing -Y. arm = (left, right) raise in radians."""
    k = h / 1.7; r = empty(loc, (0, 0, rz)); r.scale = (k,) * 3; sk = mat(m_skin, .5); sh = mat(shirt, .7); tr = mat(trouser, .75); ha = mat(hair, .6); shoe = mat("#0F1016", .35)
    for s in (-1, 1):
        capsule(.085, .62, tr, (s * .11, 0, .13), r2=.105, parent=r); ball(.1, shoe, (s * .11, -.05, .06), (.95, 1.55, .62), parent=r)
        a = arm[0 if s < 0 else 1]; sw = empty((s * .232, 0, 1.17), (-a, -s * .10, 0), parent=r)
        capsule(.062, .30, sh, (0, 0, -.30), r2=.066, parent=sw); capsule(.047, .2, sk, (0, 0, -.52), r2=.05, parent=sw); ball(.062, sk, (0, 0, -.56), parent=sw)
    lathe([(1e-3, .66), (.2, .67), (.235, .74), (.225, .95), (.245, 1.12), (.22, 1.24), (.12, 1.31), (1e-3, 1.32)], sh, 40, (0, 0, 0), scale=(1, .72, 1), parent=r)
    box(.03, .012, .5, mat("#FFFFFF", .7), (0, -.178, .98), bevel=.004, parent=r)
    capsule(.06, .06, sk, (0, 0, 1.3), parent=r); hd = empty((0, 0, 1.36), (-look_up, 0, 0), parent=r)
    ball(.155, sk, (0, 0, .13), (.95, .95, 1.1), parent=hd); ball(.163, ha, (0, .022, .165), (.98, .98, .98), parent=hd); ball(.15, sk, (0, -.028, .115), (.97, .97, 1.1), parent=hd)
    for s in (-1, 1):
        ball(.017, mat("#0B0B0E", .2), (s * .055, -.166, .14), parent=hd); ball(.034, sk, (s * .15, 0, .12), (.6, .9, 1.2), parent=hd)
        box(.05, .012, .012, ha, (s * .055, -.168, .185), (0, s * .12, 0), .004, parent=hd)
    ball(.024, sk, (0, -.18, .105), parent=hd)
    if tash: ball(.04, ha, (0, -.168, .068), (1.35, .5, .42), parent=hd)
    return r


def cloud(loc, s=1., seed=0, m=None, n=26, flat=.55):
    """Soft cumulus: big puffs low, small ones on top, flat base. All puffs in one mesh."""
    rnd = random.Random(seed); m = m or mat("#FFFFFF", .95, name="cloud"); V = []; F = []; g = 20; k = g // 2
    for i in range(n):
        a = rnd.uniform(-1, 1); e = (1 - a * a) ** .5; r = s * mix(.42, .16, rnd.random() ** .8) * mix(.55, 1, e)
        c = (a * s * 1.35, rnd.uniform(-.45, .45) * s * e, rnd.random() ** 1.4 * s * .62 * e); o = len(V)
        for j in range(k + 1):
            for q in range(g):
                t = math.pi * j / k; u = 2 * math.pi * q / g; z = c[2] - math.cos(t) * r
                V.append((c[0] + math.sin(t) * math.cos(u) * r, c[1] + math.sin(t) * math.sin(u) * r, max(z, -.12 * s) if z < 0 else z))
        F += [(o + j * g + q, o + j * g + (q + 1) % g, o + (j + 1) * g + (q + 1) % g, o + (j + 1) * g + q) for j in range(k) for q in range(g)]
    return obj(mesh("cloud", V, F, m, True), loc)


def render(n0, n1, path):
    """Render frames n0..n1-1 to path/%04d.png."""
    s = bpy.context.scene; os.makedirs(path, exist_ok=True)
    for f in range(n0, n1):
        s.cycles.seed = f; s.frame_set(f); s.render.filepath = os.path.join(path, f"{f:04d}.png")
        bpy.ops.render.render(write_still=True)
