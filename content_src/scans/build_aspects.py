"""Build the two ASPECTS slices: app/assets/js/aspects-data.js. Nothing here is drawn by hand.

Lower slice (basal ganglia): plate H01 of the Insula illustration library, with the MCA territory of plate B04a on the same section.
  Caudate, lentiform nucleus (putamen and globus pallidus) and internal capsule are the plate's own shapes. The insula is the plate's
  cortex medial to its own circular sulcus and Sylvian line. M1 | M2 follows the plate's Sylvian fissure.
Upper slice (ventricular bodies, MNI z = 26): the library has no plate at this level, so it is traced from the MNI152 tissue maps with
  the MCA territory of the Johns Hopkins arterial atlas, sized to the same frame as the lower slice.
Units: the plate's own (4.7 to the millimetre), moved so that x = 0 is the midline. x runs to the patient's left. Left side only; the app mirrors it.
Usage: python3 build_aspects.py <library>/3-Full-colour volumes.npz ../../app/assets/js/aspects-data.js   (see README.md)
"""
import glob, io, json, re, sys
import numpy as np
from PIL import Image
from playwright.sync_api import sync_playwright
from scipy import ndimage as nd
from shapely import affinity
from shapely.geometry import Polygon, box
from shapely.ops import unary_union
from skimage import measure
from skimage.morphology import convex_hull_image

LIB, VOL, OUT = sys.argv[1:4]; K, MID, UP = 4.7, 450.5, 3
TOP = 40   # the plates start above y = 0


def rasters(page, plate, ids):   # each named shape of a plate as a mask, 3 pixels to the unit
    svg = open(glob.glob("%s/*/unlabelled/%s_*.svg" % (LIB, plate))[0]).read(); out = {}
    for i in ids:
        page.set_content('<body style="margin:0;background:#000">' + svg)
        page.evaluate("""([i,t])=>{const s=document.querySelector('svg');s.setAttribute('viewBox',`0 ${-t} 900 920`);s.setAttribute('width',900);s.setAttribute('height',920);
          s.querySelectorAll('path,rect').forEach(e=>{if(e.id!==i)e.remove();else{e.setAttribute('fill','#fff');e.setAttribute('stroke','none')}});s.querySelectorAll('g').forEach(e=>e.removeAttribute('opacity'))}""", [i, TOP])
        out[i] = np.array(Image.open(io.BytesIO(page.screenshot())).convert("L")) > 127
    return out


def geom(mask, up, fx, fy, smooth=0.0, amin=30):   # mask[row, col] -> shape in plate units
    m = nd.gaussian_filter(np.pad(mask.astype(float), 2), smooth) if smooth else np.pad(mask.astype(float), 2)
    ps = []
    for c in measure.find_contours(m, 0.5):
        if len(c) > 8: ps.append(Polygon(np.c_[fx(c[:, 1] - 2), fy(c[:, 0] - 2)]).buffer(0))
    g = Polygon()
    for p in sorted(ps, key=lambda q: -q.area):
        if p.area >= amin: g = g.symmetric_difference(p)
    return g


def polys(g): return [p for p in getattr(g, "geoms", [g]) if isinstance(p, Polygon) and not p.is_empty]
def big(g): return max(polys(g), key=lambda p: p.area)
def soft(g, r): return g.buffer(-r).buffer(2 * r).buffer(-r)


def path(g, tol=0.35, amin=12):
    d = ""
    for p in polys(g.simplify(tol)):
        if p.area < amin: continue
        for ring in [p.exterior] + [h for h in p.interiors if Polygon(h).area > amin]:
            d += "M" + " ".join("%g,%g" % (round(x, 1), round(y, 1)) for x, y in list(ring.coords)[:-1]) + "Z"
    return d


HALF = box(-1.5, -100, 500, 1000)
with sync_playwright() as pw:
    br = pw.chromium.launch(); page = br.new_page(viewport={"width": 900, "height": 920}, device_scale_factor=UP)
    ids = "skull csf-spaces white-matter cerebral-cortex-left caudate-nucleus-left putamen-left globus-pallidus-left claustrum-left thalamus-left internal-capsule-left lateral-ventricle-left third-ventricle corpus-callosum choroid-plexus fornix".split()
    R = rasters(page, "H01", ids); R.update(rasters(page, "B04a", ["middle-cerebral-artery-territory-left", "lenticulostriate-territory-left"])); br.close()
fx, fy = (lambda c: (c + .5) / UP - MID), (lambda r: (r + .5) / UP - TOP)
G = {k: geom(v, UP, fx, fy, 1.2).intersection(HALF) for k, v in R.items()}

# ---- lower slice regions
cortex = G["cerebral-cortex-left"]
caud = max(polys(G["caudate-nucleus-left"]), key=lambda p: p.area)                 # the head; the tail is a separate small shape
lent = soft(unary_union([G["putamen-left"], G["globus-pallidus-left"]]).buffer(2.4).buffer(-2.4), 1)
ic = big(G["internal-capsule-left"]).difference(unary_union([caud, lent]).buffer(1.5))
SULCUS = [(577, 215), (580, 227), (590, 231), (597, 240), (606, 242), (621, 251), (627, 258), (627, 266), (637, 275), (641, 284), (640, 292), (637, 300), (640, 308), (643, 322), (647, 330), (647, 340), (639, 351),
          (648, 361), (650, 370), (646, 380), (636, 388), (637, 402), (631, 425), (616, 447)]   # the plate's own line between insula and opercula
ins = big(cortex.intersection(Polygon([(x - MID, y) for x, y in SULCUS] + [(560 - MID, 460), (520 - MID, 215)]))); ins = soft(ins, 1.5)
sylv = [(x - MID, y) for x, y in [(560, 200), (600, 236), (641, 300), (668, 306), (704, 298), (860, 250)]]
back = [(x - MID, y) for x, y in [(560, 430), (616, 446), (752, 486), (900, 530)]]
brain = unary_union([cortex, G["white-matter"], G["middle-cerebral-artery-territory-left"]])


def rim(g, hull, depth): return big(g.difference(unary_union([hull, affinity.scale(hull, -1, 1, origin=(0, 0))]).buffer(-depth)))   # an even depth from the surface


def tidy(g): return soft(big(g.buffer(-2.2)), 5)


brain_hull = Polygon(big(brain.buffer(14).buffer(-14)).exterior).union(box(-1.5, 30, 60, 820))
mca = G["middle-cerebral-artery-territory-left"].difference(unary_union([ins.buffer(3), G["claustrum-left"].buffer(6), lent, ic, caud.buffer(14), G["lateral-ventricle-left"].buffer(10), G["lenticulostriate-territory-left"].buffer(5)]))
mca = rim(big(mca), brain_hull, 145)
above = Polygon(sylv + [(900, -200), (-100, -200)]); below = Polygon(back + [(900, 1000), (-100, 1000), (-100, 430)])
low = dict(m1=tidy(mca.intersection(above)), m2=tidy(mca.difference(above).difference(below)), m3=tidy(mca.intersection(below)))
low.update(c=caud, l=lent, ic=ic, i=ins)

# ---- upper slice (4.45 units to the millimetre, so that both skulls fill the same frame)
K = 4.45
V = np.load(VOL); S = max(V["gm"].max(), V["wm"].max()); Z = 26
sl = lambda n: V[n][:, :, Z + 72].astype(float)[:, ::-1]                             # [x to the left, y to the back]
gm, wm, dk, art = sl("gm") / S, sl("wm") / S, sl("dk"), sl("art"); ti = gm + wm
XX, YY = np.meshgrid(np.arange(182) - 90, np.arange(218) - 91, indexing="ij"); L = XX >= 0
Y0 = None


def mm(mask, s=0.8, amin=30, half=True):   # millimetre mask -> plate units
    m = nd.zoom(np.asarray(mask, float), 6, order=1); m = nd.gaussian_filter(m, s * 6).T; a, b = 181 / (m.shape[1] - 1), 217 / (m.shape[0] - 1)
    ps = [Polygon(np.c_[((c[:, 1] - 2) * a - 90) * K, ((c[:, 0] - 2) * b - 91) * K + Y0]).buffer(0) for c in measure.find_contours(np.pad(m, 2), 0.5) if len(c) > 8]
    g = Polygon()
    for p in sorted(ps, key=lambda q: -q.area):
        if p.area >= amin: g = g.symmetric_difference(p)
    return g.intersection(HALF) if half else g


Y0 = 0.0; b0, b1 = big(mm(ti > .5, 2, half=False)).bounds, brain.bounds; Y0 = (b1[1] + b1[3] - b0[1] - b0[3]) / 2
disk = lambda r: np.hypot(*np.ogrid[-r:r + 1, -r:r + 1]) <= r
solid = np.pad(ti > .5, 30); hull = convex_hull_image(nd.binary_fill_holes(nd.binary_closing(solid, disk(14))))[30:-30, 30:-30]
up_brain = mm(ti > .5, .9); up_white = mm(wm > .5, 1.0, 60); up_vent = mm((nd.binary_dilation(np.isin(dk, [4])) | np.isin(art, [31])) & (ti < .75) & L, .8)
inner = mm(hull, 4, half=False).buffer(2.6 * K); outer = inner.buffer(6.2 * K).intersection(HALF); inner = inner.intersection(HALF)
u = mm(np.isin(art, [7, 9, 11, 13]), 1.2); u = Polygon(big(u.buffer(45).buffer(-45)).exterior).intersection(up_brain.buffer(9).buffer(-9)); hb = Polygon(big(up_brain.buffer(14).buffer(-14)).exterior).union(box(-1.5, b1[1] + 20, 60, b1[3] - 20))
u = rim(big(u).difference(up_vent.buffer(14)), hb, 145)
# the same two borders carried straight up from the traced basal ganglia slice (z = 4): Sylvian fissure at the surface, back of the insula
g4 = V["art"][:, :, 76][:, ::-1]; i4 = np.isin(V["dk"][:, :, 76][:, ::-1], [1035]); yi = YY[i4].max(); f = (g4 == 7); o = np.isin(g4, [9, 11, 13])
ya = YY[nd.binary_dilation(f, disk(2)) & nd.binary_dilation(o, disk(2)) & (XX > 52)].mean(); print("borders at mm", ya, yi)
cut = lambda y, x0: Polygon([(-100, -300), (600, -300), (600, (y + .12 * (600 / K - x0)) * K + Y0), (-100, (y + .12 * (-100 / K - x0)) * K + Y0)])
a, c = cut(ya, 60), cut(yi, 38)
high = dict(m4=tidy(u.intersection(a)), m5=tidy(u.intersection(c).difference(a)), m6=tidy(u.difference(c)))

skull = G["skull"]
vent = unary_union([G["lateral-ventricle-left"], G["third-ventricle"]])
data = {
    "low": {"skull": path(big(unary_union([skull, G["csf-spaces"]]).buffer(1).buffer(-1))), "csf": path(G["csf-spaces"].difference(skull)), "cortex": path(cortex),
            "white": path(G["white-matter"]), "deep": path(unary_union([G["thalamus-left"], G["claustrum-left"], G["caudate-nucleus-left"], G["putamen-left"], G["globus-pallidus-left"]])),
            "vent": path(vent), "tract": path(unary_union([G["corpus-callosum"], G["fornix"]])), "chor": path(G["choroid-plexus"]), "reg": {k: path(v) for k, v in low.items()}},
    "high": {"skull": path(outer), "csf": path(inner), "cortex": path(up_brain, .5), "white": path(up_white, .5), "vent": path(up_vent, .4), "reg": {k: path(v) for k, v in high.items()}}}
for lv, rg in (("low", low), ("high", high)):
    data[lv]["at"] = {k: [round(v, 1) for v in g.representative_point().coords[0]] if k == "i" else [round(g.centroid.x, 1), round(g.centroid.y, 1)] for k, g in rg.items()}
js = """/* ASPECTS slices, written by content_src/scans/build_aspects.py. Do not edit by hand.
   low: Insula illustration library, plates H01 and B04a. BodyParts3D, (c) The Database Center for Life Science, CC BY 4.0; adapted.
   high: MNI ICBM152 2009a symmetric template, Copyright (C) 1993-2009 Louis Collins, McConnell Brain Imaging Centre, Montreal Neurological Institute,
   McGill University; arterial territory from Liu CF et al., Sci Data 2023;10:74, (C) 2021 The Johns Hopkins University. This file is shared under CC BY-SA 4.0. */
window.AspectsData = %s;
""" % json.dumps(data, separators=(",", ":"))
open(OUT, "w").write(js); print(len(js), {k: len(v) if isinstance(v, str) else 0 for k, v in data["low"].items()}, data["low"]["at"], data["high"]["at"], {k: round(g.area / K / K) for k, g in {**low, **high}.items()})
