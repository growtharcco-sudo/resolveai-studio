"""Server room with characters: robots with faces, order slips, coins, price boards."""
from town import *


def lit(name, fn, n, emit=4., rough=.4):
    """An emissive material whose colour changes over time. fn(f) = (hex, strength)."""
    m = bpy.data.materials.new(name); m.use_nodes = True; b = m.node_tree.nodes["Principled BSDF"]; b.inputs["Roughness"].default_value = rough; c, e, s = b.inputs["Base Color"], b.inputs["Emission Color"], b.inputs["Emission Strength"]; last = None
    for f in range(-1, n + 2):
        q = fn(f)
        if q == last: continue
        if last is not None: c.default_value = e.default_value = lin(last[0]); s.default_value = last[1] * emit; [k.keyframe_insert("default_value", frame=f - 1) for k in (c, e, s)]
        c.default_value = e.default_value = lin(q[0]); s.default_value = q[1] * emit; [k.keyframe_insert("default_value", frame=f) for k in (c, e, s)]; last = q
    return m


def mixhex(a, b, t):
    A, B = ([int(h[i:i + 2], 16) for i in (1, 3, 5)] for h in (a, b)); return "#%02X%02X%02X" % tuple(round(p + (q - p) * clamp(t)) for p, q in zip(A, B))


def robot(num, glow_m, eye="calm", body="#2B3156", k=1.):
    """A server with a face, 3.5 tall, facing -Y. Returns (empty, eyes empty)."""
    e = empty(); e.scale = (k,) * 3; b = mat(body, .30, .35, coat=.7); d = mat("#0B0E1C", .22, coat=.8); s = mat("#8E97B5", .28, .85); box(1.72, 1.4, 3.3, b, (0, 0, .14), z0=0, bevel=.16, seg=5, parent=e); [box(.3, .3, .2, d, (x, y, .06), bevel=.04, parent=e) for x in (-.6, .6) for y in (-.45, .45)]
    box(1.46, .1, 1.12, d, (0, -.68, 2.62), bevel=.12, seg=5, parent=e); y = empty((0, -.745, 2.72), parent=e)
    for q in (-1, 1):
        if eye == "angry": box(.34, .05, .26, glow_m, (q * .32, 0, 0), (0, q * .42, 0), .06, 4, parent=y); box(.50, .07, .17, d, (q * .32, -.01, .17), (0, q * .42, 0), parent=y)
        elif eye == "sleep": box(.34, .05, .055, glow_m, (q * .32, 0, -.03), bevel=.02, parent=y)
        else: box(.23, .05, .36, glow_m, (q * .32, 0, 0), bevel=.10, seg=5, parent=y)
    if eye == "angry": box(.92, .06, .20, glow_m, (0, -.745, 2.28), bevel=.05, parent=e); [box(.03, .08, .22, d, (-.35 + i * .14, -.75, 2.28), parent=e) for i in range(6)]
    elif eye == "sleep": box(.22, .05, .055, glow_m, (0, -.745, 2.34), bevel=.02, parent=e)
    else: [box(.10, .05, .05, glow_m, (x, -.745, 2.33 + abs(x) * .28), (0, -x * 2.0, 0), .015, parent=e) for x in (-.18, -.09, 0, .09, .18)]
    for i in range(5):
        z = .52 + i * .30; box(1.44, .07, .23, d, (0, -.69, z), bevel=.03, parent=e); [box(.05, .03, .05, glow_m if (i + j + num) % 3 else s, (-.58 + j * .12, -.735, z), bevel=.01, parent=e) for j in range(4)]; [box(.05, .03, .13, s, (.14 + j * .1, -.735, z), parent=e) for j in range(5)]
    capsule(.035, .34, s, (.5, 0, 3.42), parent=e); ball(.09, glow_m, (.5, 0, 3.84), parent=e); box(.56, .56, .06, mat("#F4F6FF", .4), (0, -.0, 3.46), bevel=.02, parent=e); return e, y


def badge(num, col="#F4F6FF", ink="#14161F"): return plate(str(num), .62, .62, col, ink, .46, .14)


def tickmark(k=1.):
    e = empty(); e.scale = (k,) * 3; lathe([(1e-3, 0), (.42, 0), (.46, .05), (.42, .10), (1e-3, .10)], mat("#35C978", .3, coat=.6), 40, (0, .05, 0), (pi / 2, 0, 0), parent=e); w = mat("#FFFFFF", .5, emit=.6); box(.13, .06, .24, w, (-.13, -.07, -.06), (0, -.75, 0), .02, parent=e); box(.13, .06, .46, w, (.07, -.07, .02), (0, .65, 0), .02, parent=e); return e


def slip_protos(k=1.):
    from PIL import Image, ImageDraw, ImageFont
    P = []
    for t, c in (("BUY", "#1F9D5A"), ("SELL", "#E0383F"), ("BUY", "#2C5FD6")):
        p = os.path.join(TMP, f"slip_{t}_{c[1:]}.png"); im = Image.new("RGB", (300, 400), "#FFFFFF"); d = ImageDraw.Draw(im); d.rectangle([0, 0, 300, 120], fill=c); d.text((150, 62), t, font=ImageFont.truetype(FONT, 88), fill="#FFFFFF", anchor="mm"); [d.rounded_rectangle([30, y, w, y + 18], 9, fill="#B9C0D4") for y, w in ((160, 260), (205, 210), (250, 240))]; d.rounded_rectangle([30, 310, 270, 365], 12, fill=c); im.save(p)
        P.append(obj(mesh("slip", cube_v(.36 * k, .01, .48 * k), CUBE_F, imat(p, .7, emit=.12), uv=[(0, 0), (0, 1), (1, 1), (1, 0), (0, 0), (1, 0), (1, 1), (0, 1)] + [(0, 0), (1, 0), (1, 1), (0, 1)] * 4)))
    return P


def coin_mesh(r=.5, h=.13): return lathe([(1e-3, 0), (r * .80, 0), (r * .84, .015), (r * .96, .015), (r, .03), (r, h - .03), (r * .96, h - .015), (r * .84, h - .015), (r * .80, h), (1e-3, h)], mat("#F6BC33", .20, .95), 40)


def carpet(N, box_, seed=1, avoid=None, protos=None, h=.05):
    """Papers lying on the floor."""
    r = random.Random(seed); P = []; R = []
    while len(P) < N:
        x, y = r.uniform(box_[0], box_[2]), r.uniform(box_[1], box_[3])
        if avoid and avoid(x, y): continue
        P.append((x, y, .02 + r.random() * h)); R.append((-pi / 2 + r.uniform(-.22, .22), r.uniform(-.2, .2), r.uniform(0, 6.28)))
    return instances(np.array([P] * 2, np.float32), np.array([R] * 2, np.float32), [r.randrange(3) for _ in P], protos or slip_protos())


def fountain(n, N, src, vel, life=48, seed=2, off=0, start=None, g=.0065, spread=(.05, .03, .04), floor=.05, k=1., split=0., side=0.):
    """Slips shot out of src. Loops forever, or starts at `start`."""
    r = random.Random(seed); S = [(r.uniform(0, life), [r.gauss(0, 1) for _ in range(3)], [r.uniform(-3, 3) for _ in range(3)], [r.uniform(-.22, .22) for _ in range(3)], r.uniform(-.34, .34)) for _ in range(N)]; pos = np.full((n + 2, N, 3), -60, np.float32); rot = np.zeros((n + 2, N, 3), np.float32)
    for f in range(n + 2):
        for i, (b, a, q, w, x0) in enumerate(S):
            t = (f + off + b) % life
            if start is not None and f - t < start: continue
            z = src[2] + (vel[2] + spread[2] * a[2]) * t - g * t * t; pos[f, i] = (src[0] + x0 + side * (1 if x0 > 0 else -1) + (vel[0] + spread[0] * a[0] + split * (1 if x0 > 0 else -1)) * t, src[1] + (vel[1] + spread[1] * a[1]) * t, max(floor, z)); rot[f, i] = [u + v * t for u, v in zip(q, w)]
    return instances(pos, rot, [r.randrange(3) for _ in S], slip_protos(k))


def hall(col="#141A3C", glowc="#3D6BFF", rows=True, top=True):
    """Dark hall with a mirror floor, light strips and racks far behind."""
    sky([(-1, "#070A18"), (0, "#121A40"), (.4, "#0A0F26"), (1, "#070A18")], .55); box(90, 70, 1, mat("#10142C", .16, .25, coat=.6), (0, 10, -.5)); box(90, .4, 26, mat(col, .7), (0, 17, 0), z0=-1); gm = mat(glowc, .4, emit=7)
    for i in range(-5, 6): box(.10, .1, 12, gm, (i * 3.1, 16.7, 0), z0=0); top and box(.07, 24, .05, gm, (i * 3.1, 5, 8.6))
    if rows:
        d = mat("#1C2246", .35, .3); r = random.Random(3); L = [mat(c, .4, emit=5) for c in ("#58D6FF", "#3D6BFF", "#7CFFB2")]
        for i in range(-6, 7):
            x = i * 2.1 + (.5 if i >= 0 else -.5); box(1.7, 1.4, 5.2, d, (x, 13.8, 0), z0=0, bevel=.08); [box(.09, .04, .05, L[r.randrange(3)], (x + r.uniform(-.7, .7), 13.08, .4 + r.random() * 4.5)) for _ in range(16)]
