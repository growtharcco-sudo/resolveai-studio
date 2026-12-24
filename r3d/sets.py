"""Ready-made places and props for 3D Reels, shared by every script."""
import random
from lib import *
import phys
from phys import bubble, instances, spheres

TMP = os.path.join(ROOT, "work"); pi = math.pi


def wood(a="#4A2413", b="#8A4B26", c="#B06B38", rough=.5, sc=1.6, name="wood"):
    m = bpy.data.materials.new(name); m.use_nodes = True; n = m.node_tree.nodes; l = m.node_tree.links; p = n["Principled BSDF"]
    tc = n.new("ShaderNodeTexCoord"); mp = n.new("ShaderNodeMapping"); mp.inputs["Scale"].default_value = (.25, 2.2, 2.2); no = n.new("ShaderNodeTexNoise"); no.inputs["Scale"].default_value = sc; no.inputs["Detail"].default_value = 6; no.inputs["Distortion"].default_value = 1.2
    cr = n.new("ShaderNodeValToRGB"); ramp(cr, [(.3, a), (.55, b), (.75, c)]); l.new(tc.outputs["Object"], mp.inputs[0]); l.new(mp.outputs[0], no.inputs["Vector"]); l.new(no.outputs[0], cr.inputs[0]); l.new(cr.outputs[0], p.inputs["Base Color"]); p.inputs["Roughness"].default_value = rough; return m


def picture(path, w, h, loc=(0, 0, 0), emit=1., parent=None, rough=.3):
    """A flat image facing -Y, centred on loc."""
    return obj(mesh("pic", [(-w / 2, 0, -h / 2), (w / 2, 0, -h / 2), (w / 2, 0, h / 2), (-w / 2, 0, h / 2)], [(0, 1, 2, 3)], imat(path, rough, emit=emit), uv=[(0, 0), (1, 0), (1, 1), (0, 1)]), loc, parent=parent)


def shot(name, crop=None, wide=1600):
    """A real demo screenshot (assets/shots), optionally cropped, as a PNG path."""
    from PIL import Image
    p = os.path.join(TMP, f"shot_{name}_{'_'.join(map(str, crop or ()))}.png")
    if not os.path.exists(p): im = Image.open(os.path.join(ROOT, f"assets/shots/{name}.webp")).convert("RGB"); im = im.crop(crop) if crop else im; im.resize((wide, round(wide * im.height / im.width)), Image.LANCZOS).save(p)
    from PIL import Image as I; im = I.open(p); return p, im.width / im.height


def tablet(name, w=5.2, crop=None, emit=1.1):
    """A tablet on a stand showing a real demo screen. Returns (empty, height). Its screen centre is at (0, -.13, h/2+.2)."""
    p, r = shot(name, crop); h = w / r; e = empty((0, 0, .1)); box(w + .36, .2, h + .36, mat("#11131E", .22, .6, coat=.8), (0, 0, h / 2 + .18), bevel=.09, seg=5, parent=e)
    picture(p, w, h, (0, -.112, h / 2 + .18), emit, e); box(w * .5, 1.2, .14, mat("#C9CEDD", .3, .8), (0, .25, -.03), bevel=.05, parent=e); return e, h


def room(w=4.4, d=3.6, h=6.6, wall="#3A4486", side="#2F3873", shelves=True):
    """A tall cutaway shop, open at the front."""
    box(w + .5, d + .4, .3, wood("#4B2E25", "#7A4B38", "#95624B", .4, name="floor"), (0, 0, -.15)); W = mat(wall, .85); S = mat(side, .85)
    box(w + .5, .25, h, W, (0, d / 2 + .125, 0), z0=0); [box(.25, d + .5, h, S, (s * (w / 2 + .125), .125, 0), z0=0) for s in (-1, 1)]
    box(w, .06, .22, mat("#E9EDF8", .5), (0, d / 2 - .03, .11)); y = d / 2 - .16; wd = wood(name="shelf", rough=.45); rnd = random.Random(8)
    for z in (2.35, 3.35, 4.35, 5.35) if shelves else ():
        box(w - .5, .42, .07, wd, (0, y - .06, z), bevel=.015); x = -w / 2 + .42
        while x < w / 2 - .5:
            q = rnd.uniform(.24, .44); hh = rnd.uniform(.3, .66); box(q - .04, .3, hh, mat(rnd.choice(("#E07A3A", "#F2B632", "#2FB7A3", "#C08A55", "#8E6AD8", "#E9EDF8")), .6), (x + q / 2, y - .06, z + .035), z0=0, bevel=.03); x += q + (.2 if rnd.random() < .2 else 0)
    if not shelves: return
    box(1.0, .05, .62, mat("#11131E", .4), (1.25, d / 2 - .05, 1.55), bevel=.04); box(.9, .02, .52, mat("#FFD98A", .5, emit=.8), (1.25, d / 2 - .085, 1.55))


def lamp(loc, power=130, drop=1.2):
    x, y, z = loc; capsule(.012, drop, mat("#11131E", .5), (x, y, z)); lathe([(.05, .22), (.12, .2), (.34, .0), (.33, -.01), (.11, .17)], mat("#F2B632", .35, .3, coat=.5), 40, loc); ball(.1, mat("#FFE3AE", .5, emit=14), (x, y, z + .03)); return area((x, y, z - .06), (x, y, 0), power, .5, "#FFD9A0")


def desk(col="#20264F"):
    sky([(-1, "#0C1028"), (0, "#1F2858"), (1, "#0C1130")], .45); box(40, 24, 1, mat("#3A2A4A", .44, coat=.12, bump=(2, .04)), (0, 6, -.5), bevel=.1); box(40, .4, 24, mat(col, .85), (0, 9, 0), z0=-1)


def three(k=1., y=0., z=3.):
    area((-7, y - 8, z + 6), (0, y, z), 1300 * k, 3, "#FFD3A0"); area((9, y - 3, z + 3), (0, y, z), 1000 * k, 2.6, "#7D9AFF"); area((0, y + 6, z + 8), (0, y, z + 1), 1100 * k, 4, "#FFB45E")


CHAT = (("Good\nmorning", "#FFFFFF"), ("Price?", "#58D68A"), ("Is it\nready?", "#FFFFFF"), ("Ok", "#6FA6FF"), ("Hello?", "#58D68A"), ("Call me", "#FF8FA8"), ("Thanks!", "#A98BFF"), ("Send\nphoto", "#FFFFFF"), ("Address\nplease", "#58D68A"), ("Good\nnight", "#6FA6FF"))
def chat(k=.36): return [bubble(t, k, k * .64, k * .36, c, tail=(1, -1)[i % 2]) for i, (t, c) in enumerate(CHAT)]
