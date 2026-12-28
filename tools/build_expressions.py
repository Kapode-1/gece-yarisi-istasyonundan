#!/usr/bin/env python3
"""
Zero-Quota Identity-Locked Anime Expression Crafter (v1.3.0)
Generates 6 crisp expression variants directly from base RGBA portraits using
localized smooth Gaussian Liquify mesh warps (Pillow Image.MESH) + subtle painterly
lighting, eye catchlights, cheek blush, and expression accents:
  - deniz_tense.png    (furrowed brows, tightened lip, cool intense rim shadow)
  - deniz_soft.png     (relaxed brows, warm gentle smile, golden cheek warmth)
  - arda_excited.png   (raised brows, bright eyes, wide happy smile, warm glow)
  - arda_shocked.png   (high raised brows, widened eyes, surprised open mouth, pale shadow)
  - rasim_warm.png     (crinkled smiling eyes, lifted brows & mustache, warm amber sunrise glow)
  - eylul_warm.png     (soft relaxed brows, gentle hopeful smile, violet eye sparkle, soft blush)
"""

import math
from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter, ImageEnhance

ROOT = Path(__file__).resolve().parent.parent
CHAR_DIR = ROOT / "game" / "images" / "characters"


def liquify_region(im: Image.Image, box: tuple[int, int, int, int], pushes: list[tuple[float, float, float, float, float]], grid_n: int = 18) -> Image.Image:
    """
    Smooth Gaussian displacement warp (Photoshop Liquify style) inside `box=(x0,y0,x1,y1)`.
    `pushes` is a list of (cx, cy, radius, dx, dy) in full-image coordinates where pixels near
    (cx, cy) appear shifted by (+dx, +dy) in the output image.
    Boundary vertices of `box` have zero displacement for 100% seamless stitching.
    """
    x0, y0, x1, y1 = box
    bw, bh = x1 - x0, y1 - y0
    crop = im.crop(box)

    # Build grid of destination points and inverse-mapped source points
    xs = [bw * i / grid_n for i in range(grid_n + 1)]
    ys = [bh * j / grid_n for j in range(grid_n + 1)]

    def src_pt(ix, iy):
        lx, ly = xs[ix], ys[iy]
        if ix == 0 or ix == grid_n or iy == 0 or iy == grid_n:
            return (lx, ly)
        # Smooth edge falloff near box border so stitching is invisible
        fx = min(lx, bw - lx) / max(1.0, bw * 0.14)
        fy = min(ly, bh - ly) / max(1.0, bh * 0.14)
        edge = min(1.0, fx) * min(1.0, fy)
        gx, gy = x0 + lx, y0 + ly
        tdx, tdy = 0.0, 0.0
        for cx, cy, rad, dx, dy in pushes:
            d2 = (gx - cx) ** 2 + (gy - cy) ** 2
            r2 = rad * rad
            if d2 < r2 * 4.0:
                w = math.exp(-d2 / (0.45 * r2))
                tdx += dx * w
                tdy += dy * w
        # Inverse map: destination (lx, ly) samples from (lx - tdx, ly - tdy)
        return (
            max(0.0, min(bw, lx - tdx * edge)),
            max(0.0, min(bh, ly - tdy * edge)),
        )

    mesh = []
    for iy in range(grid_n):
        for ix in range(grid_n):
            bx0, by0 = int(round(xs[ix])), int(round(ys[iy]))
            bx1, by1 = int(round(xs[ix + 1])), int(round(ys[iy + 1]))
            if bx1 <= bx0 or by1 <= by0:
                continue
            tl = src_pt(ix, iy)
            bl = src_pt(ix, iy + 1)
            br = src_pt(ix + 1, iy + 1)
            tr = src_pt(ix + 1, iy)
            mesh.append(((bx0, by0, bx1, by1), (tl[0], tl[1], bl[0], bl[1], br[0], br[1], tr[0], tr[1])))

    warped = crop.transform((bw, bh), Image.MESH, mesh, resample=Image.BICUBIC)
    out = im.copy()
    out.paste(warped, (x0, y0))
    return out


def tint_opaque(im: Image.Image, r_mul: float, g_mul: float, b_mul: float, contrast: float = 1.0, sat: float = 1.0) -> Image.Image:
    rgba = im.convert("RGBA")
    r, g, b, a = rgba.split()
    rgb = Image.merge("RGB", (
        r.point(lambda p: min(255, max(0, int(p * r_mul)))),
        g.point(lambda p: min(255, max(0, int(p * g_mul)))),
        b.point(lambda p: min(255, max(0, int(p * b_mul)))),
    ))
    if contrast != 1.0:
        rgb = ImageEnhance.Contrast(rgb).enhance(contrast)
    if sat != 1.0:
        rgb = ImageEnhance.Color(rgb).enhance(sat)
    r2, g2, b2 = rgb.split()
    return Image.merge("RGBA", (r2, g2, b2, a))


def add_soft_overlay(im: Image.Image, shapes_fn, blur_r: float = 10.0) -> Image.Image:
    ov = Image.new("RGBA", im.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(ov)
    shapes_fn(d)
    if blur_r > 0:
        ov = ov.filter(ImageFilter.GaussianBlur(blur_r))
    # Mask overlay strictly to opaque pixels of base sprite
    base_a = im.getchannel("A")
    ov_a = ov.getchannel("A")
    from PIL import ImageChops
    ov.putalpha(ImageChops.darker(ov_a, base_a))
    return Image.alpha_composite(im, ov)


def build_all_expressions():
    # 1. DENIZ TENSE (furrowed inner brows, subtle serious mouth, cool dramatic tone)
    deniz = Image.open(CHAR_DIR / "deniz.png").convert("RGBA")
    dt = liquify_region(deniz, (255, 175, 495, 415), [
        # Inner brows pulled down & slightly inward
        (338, 224, 28, 4.0, 9.0),
        (386, 218, 28, -4.0, 9.0),
        # Outer brows slightly raised for sharp determined angle
        (292, 228, 24, 0.0, -3.5),
        (438, 218, 26, 0.0, -4.0),
        # Mouth corners pulled slightly down
        (342, 356, 22, 0.0, 4.5),
        (408, 352, 22, 0.0, 4.5),
    ])
    dt = tint_opaque(dt, 0.96, 0.97, 1.03, contrast=1.05, sat=0.91)
    dt = add_soft_overlay(dt, lambda d: (
        d.ellipse([288, 210, 444, 246], fill=(22, 18, 42, 42)),  # brow tension shadow
        d.ellipse([348, 216, 378, 242], fill=(38, 26, 48, 36)),  # glabella furrow shadow
    ), blur_r=8.0)
    dt.save(CHAR_DIR / "deniz_tense.png", "PNG", optimize=True)

    # 2. DENIZ SOFT (relaxed brows, warm gentle smile, softly feathered warmth)
    ds = liquify_region(deniz, (255, 175, 495, 415), [
        (322, 224, 24, 0.0, -5.0),
        (404, 218, 26, 0.0, -5.0),
        (312, 268, 20, 0.0, -3.0),
        (412, 262, 22, 0.0, -3.0),
        (340, 355, 24, -2.0, -7.5),
        (412, 352, 24, 2.0, -8.0),
        (376, 356, 20, 0.0, 2.0),
    ])
    ds = tint_opaque(ds, 1.03, 1.01, 0.98, contrast=1.01, sat=1.05)
    ds = add_soft_overlay(ds, lambda d: (
        d.ellipse([278, 286, 336, 328], fill=(235, 148, 130, 26)),
        d.ellipse([406, 280, 466, 326], fill=(235, 148, 130, 26)),
    ), blur_r=16.0)
    ds = add_soft_overlay(ds, lambda d: (
        d.ellipse([306, 250, 313, 257], fill=(255, 250, 236, 175)),
        d.ellipse([406, 244, 413, 251], fill=(255, 250, 236, 175)),
    ), blur_r=1.5)
    ds.save(CHAR_DIR / "deniz_soft.png", "PNG", optimize=True)

    # 3. ARDA EXCITED (lifted brows keeping eyes crisp, sparkling catchlights, natural joyful smile)
    arda = Image.open(CHAR_DIR / "arda.png").convert("RGBA")
    ae = liquify_region(arda, (280, 275, 540, 505), [
        # Tight brow radius (18) so brows lift cleanly without distorting eye arches
        (346, 314, 18, 0.0, -8.0),
        (456, 312, 18, 0.0, -8.0),
        # Gentle lower-lid smile lift
        (348, 378, 18, 0.0, -3.5),
        (458, 376, 18, 0.0, -3.5),
        # Natural upward smile on Arda's actual mouth line (y=446)
        (372, 446, 22, -2.0, -8.0),
        (434, 446, 22, 2.0, -8.0),
        (403, 448, 18, 0.0, 2.5),
    ])
    ae = tint_opaque(ae, 1.03, 1.02, 0.99, contrast=1.02, sat=1.07)
    ae = add_soft_overlay(ae, lambda d: (
        d.ellipse([306, 384, 368, 422], fill=(242, 150, 138, 32)),
        d.ellipse([442, 384, 504, 422], fill=(242, 150, 138, 32)),
    ), blur_r=16.0)
    ae = add_soft_overlay(ae, lambda d: (
        d.ellipse([348, 344, 357, 353], fill=(255, 255, 255, 215)),
        d.ellipse([454, 342, 463, 351], fill=(255, 255, 255, 215)),
    ), blur_r=1.5)
    ae.save(CHAR_DIR / "arda_excited.png", "PNG", optimize=True)

    # 4. ARDA SHOCKED (high brows, wide alert eyes, clean seamless anime surprised mouth, cool tension)
    ash = liquify_region(arda, (280, 275, 540, 505), [
        (346, 314, 20, -1.5, -11.0),
        (456, 312, 20, 1.5, -11.0),
        (348, 336, 16, 0.0, -4.5),
        (458, 334, 16, 0.0, -4.5),
        (348, 378, 16, 0.0, 3.5),
        (458, 376, 16, 0.0, 3.5),
        # Pull mouth corners gently inward and center downward for natural surprised expression
        (378, 446, 18, 9.0, 2.0),
        (428, 446, 18, -9.0, 2.0),
        (403, 449, 14, 0.0, 4.5),
    ])
    ash = tint_opaque(ash, 0.96, 0.98, 1.04, contrast=1.04, sat=0.92)
    ash = add_soft_overlay(ash, lambda d: (
        d.ellipse([315, 278, 498, 336], fill=(34, 50, 82, 36)),
    ), blur_r=14.0)
    ash.save(CHAR_DIR / "arda_shocked.png", "PNG", optimize=True)

    # 5. RASIM WARM (grandfatherly smiling eye crinkles, lifted brows & mustache, warm dawn amber light)
    rasim = Image.open(CHAR_DIR / "rasim.png").convert("RGBA")
    rw = liquify_region(rasim, (215, 215, 505, 465), [
        (286, 250, 28, 0.0, -7.0),
        (406, 248, 28, 0.0, -7.0),
        (292, 314, 24, 0.0, -6.0),
        (404, 310, 24, 0.0, -6.0),
        (274, 412, 30, -2.5, -8.0),
        (414, 408, 30, 2.5, -8.0),
    ])
    rw = tint_opaque(rw, 1.05, 1.02, 0.96, contrast=1.02, sat=1.07)
    rw = add_soft_overlay(rw, lambda d: (
        d.ellipse([240, 318, 322, 368], fill=(244, 170, 124, 28)),
        d.ellipse([388, 314, 468, 364], fill=(244, 170, 124, 28)),
    ), blur_r=16.0)
    rw = add_soft_overlay(rw, lambda d: (
        d.ellipse([288, 288, 296, 296], fill=(255, 248, 224, 180)),
        d.ellipse([398, 285, 406, 293], fill=(255, 248, 224, 180)),
    ), blur_r=1.5)
    rw.save(CHAR_DIR / "rasim_warm.png", "PNG", optimize=True)

    # 6. EYLUL WARM (soft relaxed brows, gentle bittersweet-hopeful smile, amethyst sparkle, feathered blush)
    eylul = Image.open(CHAR_DIR / "eylul.png").convert("RGBA")
    ew = liquify_region(eylul, (280, 215, 525, 425), [
        (336, 260, 24, 0.0, -5.0),
        (444, 252, 26, 0.0, -5.0),
        (338, 310, 20, 0.0, -4.0),
        (446, 302, 22, 0.0, -4.0),
        (376, 376, 22, -2.0, -8.0),
        (424, 374, 22, 2.0, -8.0),
        (400, 380, 18, 0.0, 2.0),
    ])
    ew = tint_opaque(ew, 1.03, 1.01, 0.99, contrast=1.01, sat=1.06)
    ew = add_soft_overlay(ew, lambda d: (
        d.ellipse([302, 316, 368, 360], fill=(244, 146, 156, 36)),
        d.ellipse([432, 308, 498, 354], fill=(244, 146, 156, 36)),
    ), blur_r=18.0)
    ew = add_soft_overlay(ew, lambda d: (
        d.ellipse([334, 284, 343, 293], fill=(255, 248, 255, 210)),
        d.ellipse([442, 276, 451, 285], fill=(255, 248, 255, 210)),
    ), blur_r=1.5)
    ew.save(CHAR_DIR / "eylul_warm.png", "PNG", optimize=True)

    print("Crafted all 6 refined identity-locked expression sprites cleanly!")


if __name__ == "__main__":
    build_all_expressions()
