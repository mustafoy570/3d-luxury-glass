#!/usr/bin/env python3
"""
Procedural PBR Texture & Brand Asset Generator for LORIS NICHE — WOOD SENSE.
Generates:
1. High-resolution emboss height/bump map matching the exact Loris Niche continuous ribbon/arch glass relief.
2. Vector-accurate brand masks:
   - NICHE wordmark (with stylized lowercase-form 'e' at cap height)
   - LORIS wordmark (with signature split 'O' and exclamation-style 'I' / '!')
   - WOOD SENSE recessed gold plaque typography + bevel height map
3. Procedural dark cedar & oud wood PBR maps (albedo, roughness, bump) for studio pedestal & Wood Sense World.
4. Verification sheet comparing generated brand marks side-by-side with official reference crops.
"""

import os
import math
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

OUT_DIR = "/home/user/source/assets/textures"
os.makedirs(OUT_DIR, exist_ok=True)


def draw_niche_logo(size=(2048, 2048)):
    """
    Generates the front glass 'NICHE' black silk-screen mask on UV-mapped front face,
    plus a standalone high-res logo PNG for typography/verification.
    Matches official reference:
    - Geometric thin/regular sans-serif N, I, C, H, and a circular cap-height 'e' with horizontal crossbar.
    """
    W, H = size
    img = Image.new("L", (W, H), 0)
    draw = ImageDraw.Draw(img)

    # Let's draw on a dedicated logo canvas 1600x400 with 4x supersampling for razor-sharp curves
    LW, LH = 2400, 600
    logo = Image.new("L", (LW, LH), 0)
    d = ImageDraw.Draw(logo)

    stroke = 54
    top = 110
    bot = 490
    h = bot - top  # 380

    # Total width centered around LW/2 = 1200
    x = 405

    # --- N ---
    nw = 265
    # Left vertical
    d.rectangle([x, top, x + stroke, bot], fill=255)
    # Right vertical
    d.rectangle([x + nw - stroke, top, x + nw, bot], fill=255)
    # Diagonal from top-left to bottom-right
    poly_n = [
        (x, top),
        (x + stroke * 1.15, top),
        (x + nw, bot),
        (x + nw - stroke * 1.15, bot),
    ]
    d.polygon(poly_n, fill=255)
    x += nw + 88

    # --- I ---
    d.rectangle([x, top, x + stroke, bot], fill=255)
    x += stroke + 84

    # --- C ---
    cy = (top + bot) / 2
    r = h / 2 + 6
    cx = x + r
    bbox_out = [cx - r, cy - r, cx + r, cy + r]
    bbox_in = [cx - r + stroke, cy - r + stroke, cx + r - stroke, cy + r - stroke]
    c_layer = Image.new("L", (LW, LH), 0)
    cd = ImageDraw.Draw(c_layer)
    cd.pieslice(bbox_out, start=38, end=322, fill=255)
    cd.ellipse(bbox_in, fill=0)
    logo = Image.composite(Image.new("L", (LW, LH), 255), logo, c_layer)
    d = ImageDraw.Draw(logo)
    x += int(2 * r * 0.90) + 74

    # --- H ---
    hw = 275
    d.rectangle([x, top, x + stroke, bot], fill=255)
    d.rectangle([x + hw - stroke, top, x + hw, bot], fill=255)
    mid_y = int(cy - stroke / 2)
    d.rectangle([x, mid_y, x + hw, mid_y + stroke], fill=255)
    x += hw + 72

    # --- stylized cap-height 'e' ---
    er = h / 2 + 6
    ecx = x + er
    ebbox_out = [ecx - er, cy - er, ecx + er, cy + er]
    ebbox_in = [ecx - er + stroke, cy - er + stroke, ecx + er - stroke, cy + r - stroke]
    ebbox_in = [ecx - er + stroke, cy - er + stroke, ecx + er - stroke, cy + er - stroke]
    e_layer = Image.new("L", (LW, LH), 0)
    ed = ImageDraw.Draw(e_layer)
    ed.pieslice(ebbox_out, start=34, end=360, fill=255)
    ed.ellipse(ebbox_in, fill=0)
    bar_y0 = int(cy - stroke * 0.48)
    bar_y1 = int(cy + stroke * 0.52)
    ed.rectangle([int(ecx - er + stroke * 0.35), bar_y0, int(ecx + er), bar_y1], fill=255)
    logo = Image.composite(Image.new("L", (LW, LH), 255), logo, e_layer)

    # Anti-alias downsample 2x
    logo_aa = logo.resize((1200, 300), Image.Resampling.LANCZOS)
    logo_aa.save(os.path.join(OUT_DIR, "logo_niche_alpha.png"))
    return logo_aa


def draw_loris_logo():
    """
    Generates the exact official LORIS wordmark:
    - L: clean vertical + horizontal leg
    - O: signature split circle (top arc + bottom arc separated by a clean horizontal gap across the equator!)
    - R: clean geometric R with curved bowl and angled leg
    - I: signature exclamation-like vertical stem with small break near bottom ('!')
    - S: balanced geometric S curve
    """
    LW, LH = 2000, 600
    logo = Image.new("L", (LW, LH), 0)
    d = ImageDraw.Draw(logo)

    stroke = 46
    top = 120
    bot = 480
    h = bot - top  # 360
    cy = (top + bot) / 2

    x = 310

    # --- L ---
    lw = 195
    d.rectangle([x, top, x + stroke, bot], fill=255)
    d.rectangle([x, bot - stroke, x + lw, bot], fill=255)
    x += lw + 54

    # --- Split O ---
    r = h / 2 + 6
    ocx = x + r
    o_layer = Image.new("L", (LW, LH), 0)
    od = ImageDraw.Draw(o_layer)
    od.ellipse([ocx - r, cy - r, ocx + r, cy + r], fill=255)
    od.ellipse([ocx - r + stroke, cy - r + stroke, ocx + r - stroke, cy + r - stroke], fill=0)
    gap_h = 24
    od.rectangle([int(ocx - r - 10), int(cy - gap_h), int(ocx + r + 10), int(cy + gap_h)], fill=0)
    logo = Image.composite(Image.new("L", (LW, LH), 255), logo, o_layer)
    d = ImageDraw.Draw(logo)
    x += int(2 * r) + 64

    # --- R ---
    rw = 235
    d.rectangle([x, top, x + stroke, bot], fill=255)
    bowl_h = int(h * 0.55)
    br = bowl_h / 2
    bcy = top + br
    bcx = x + rw * 0.46
    d.rectangle([x, top, int(bcx), top + stroke], fill=255)
    d.rectangle([x, top + bowl_h - stroke, int(bcx), top + bowl_h], fill=255)
    r_layer = Image.new("L", (LW, LH), 0)
    rd = ImageDraw.Draw(r_layer)
    rd.pieslice([bcx - br, bcy - br, bcx + br, bcy + br], start=270, end=90, fill=255)
    rd.ellipse([bcx - br + stroke, bcy - br + stroke, bcx + br - stroke, bcy + br - stroke], fill=0)
    logo = Image.composite(Image.new("L", (LW, LH), 255), logo, r_layer)
    d = ImageDraw.Draw(logo)
    leg_x0 = bcx + br * 0.15
    leg_y0 = top + bowl_h - stroke * 0.4
    d.polygon([
        (leg_x0 - stroke * 0.55, leg_y0),
        (leg_x0 + stroke * 0.60, leg_y0),
        (x + rw + 12, bot),
        (x + rw + 12 - stroke * 1.15, bot),
    ], fill=255)
    x += rw + 68

    # --- Stylized I ('!' split stem) ---
    split_y0 = int(top + h * 0.65)
    split_y1 = int(top + h * 0.77)
    d.rectangle([x, top, x + stroke, split_y0], fill=255)
    d.rectangle([x, split_y1, x + stroke, bot], fill=255)
    x += stroke + 64

    # --- S ---
    font_path = "/home/user/source/assets/fonts/Montserrat-Variable.ttf"
    fnt = ImageFont.truetype(font_path, 505)
    try:
        fnt.set_variation_by_axes([600])
    except Exception:
        pass
    s_tmp = Image.new("L", (600, 600), 0)
    sd = ImageDraw.Draw(s_tmp)
    sd.text((80, 18), "S", font=fnt, fill=255)
    sbbox = s_tmp.getbbox()
    s_crop = s_tmp.crop(sbbox).resize((240, h + 12), Image.Resampling.LANCZOS)
    logo.paste(s_crop, (x, top - 6), s_crop)

    logo_aa = logo.resize((1000, 300), Image.Resampling.LANCZOS)
    logo_aa.save(os.path.join(OUT_DIR, "logo_loris_alpha.png"))
    return logo_aa


def generate_emboss_and_front_maps():
    """
    Generates:
    1. `glass_emboss_height.png` (2048x2048, 16-bit-like smooth grayscale) for the front/back glass panel.
       Looking closely at `crop_niche_pattern.png`:
       - Repeating rows of continuous double-track rounded U-arches / serpentine ribbons!
       - Specifically: 7 arch columns across the front panel, 5 horizontal rows from shoulder to lower chamber.
       - Plus a recessed rectangular pocket where the gold WOOD SENSE plaque sits!
    2. `front_ink_mask.png` (2048x2048): crisp black silk-screen ink mask containing `NICHE` in the upper-middle
       and `LORIS` centered on the thick crystal base below the recessed chamber.
    """
    W, H = 2048, 3360  # Matches authentic Loris Niche bottle body aspect ratio (68mm x 112mm -> 1 : 1.646)

    # 1. Emboss height map (128 = neutral flat glass, >128 = raised glass ridge)
    y_grid, x_grid = np.mgrid[0:H, 0:W].astype(np.float32)
    xn = x_grid / W  # 0..1 left to right
    yn = y_grid / H  # 0..1 top to bottom

    height = np.zeros((H, W), dtype=np.float32)

    # Panel region where pattern lives:
    # Top margin: yn = 0.065 .. Bottom of liquid chamber: yn = 0.785
    # Left/right margin inside beveled edges: xn = 0.08 .. 0.92
    in_panel_x = np.clip((xn - 0.075) / 0.025, 0, 1) * np.clip((0.925 - xn) / 0.025, 0, 1)
    in_panel_y = np.clip((yn - 0.060) / 0.022, 0, 1) * np.clip((0.790 - yn) / 0.022, 0, 1)
    panel_mask = in_panel_x * in_panel_y

    n_cols = 6.5  # ~6.5 full arch periods across panel width (7 vertical arch columns)
    u = (xn - 0.08) / 0.84 * n_cols  # 0 .. 6.5

    n_rows = 6
    row_y0 = 0.066
    row_h = (0.780 - row_y0) / n_rows  # ~0.119 per row (5 rows above plaque + 1 row framing bottom of plaque!)

    ribbon_val = np.zeros_like(height)

    for r_idx in range(n_rows):
        yc0 = row_y0 + r_idx * row_h
        # Local v inside row: 0 (top of row) to 1 (bottom of row)
        v = (yn - yc0) / row_h
        # Only compute near this row
        row_mask = (v >= -0.15) & (v <= 1.15)
        if not np.any(row_mask):
            continue

        uu = u[row_mask]
        vv = v[row_mask]

        # Phase within one arch period [0, 1):
        # 0.00..0.50: upward arch (cap at v=0.16, vertical legs from v=0.16 to v=0.84 at phase 0.08 and 0.42)
        # 0.50..1.00: downward U-turn connecting leg at 0.42 to next leg at 1.08 (bottom cap at v=0.84)
        # Wait: let's check crop_niche_pattern.png!
        # In each row, we see repeating U-arches (∩) side by side, connected at their bottoms (∪)!
        # That IS a continuous meander / stadium wave!
        # Specifically, in period p in [0, 1):
        # Center of upward arch ∩ is at p = 0.25, y_center = 0.26, radius R = 0.17 (in u-units, scaled to match aspect)
        # Center of downward arch ∪ is at p = 0.75, y_center = 0.74, radius R = 0.17
        # Vertical straight segments at p = 0.08 and p = 0.42.. wait: if ∩ has radius 0.25, then legs are at p=0.0 and p=0.5!
        # If legs are shared at p=0.0 and p=0.5, let's check crop_niche_pattern.png:
        # Look closely at the vertical stems: there are TWO vertical stems side-by-side with a tiny gap, OR each ribbon has thickness!
        # Because the ribbon itself is a thick rounded track with raised edges (double-line relief), a single centerline meander at p=0 and p=0.5 with half-width w=0.14 creates:
        # - At p=0.25: top arch ∩
        # - At p=0.75: bottom arch ∪
        # - Along vertical stems (p=0.0 and p=0.5): twin raised ridges on either side of the stem centerline!
        p = np.mod(uu, 1.0)

        # Convert u-distance and v-distance into physical isotropic units (mm-proportional)
        # One period in x is (0.84 * 68mm) / 6.5 = 8.79 mm.
        # One row in y is (0.119 * 112mm) = 13.33 mm.
        sx = 8.79
        sy = 13.33

        # Distance to meander centerline in mm:
        # Segment 1: top semicircle centered at (p=0.25, v=0.24) with radius R = 0.25 * sx = 2.36 mm
        R = 0.25 * sx  # 2.3575 mm
        v_top = 0.22
        v_bot = 0.78

        # For any point (p, vv), check symmetry:
        # Left half p in [0, 0.5]: upward arch centered at (0.25, v_top), vertical stems at p=0 and p=0.5 for v in [v_top, v_bot]
        # Right half p in [0.5, 1.0]: downward arch centered at (0.75, v_bot), vertical stems at p=0.5 and p=1.0 for v in [v_top, v_bot]
        d_min = np.full_like(uu, 999.0)

        # Vertical stems at p = 0.0, 0.5, 1.0 for vv in [v_top, v_bot]
        vv_clamped = np.clip(vv, v_top, v_bot)
        dy_stem = (vv - vv_clamped) * sy
        for p_stem in (0.0, 0.5, 1.0):
            dx_stem = (p - p_stem) * sx
            d_stem = np.hypot(dx_stem, dy_stem)
            d_min = np.minimum(d_min, d_stem)

        # Top arch centered at (0.25, v_top) for vv <= v_top (and smooth join)
        dx_t = (p - 0.25) * sx
        dy_t = (vv - v_top) * sy
        r_t = np.hypot(dx_t, dy_t)
        d_top_arch = np.where(dy_t <= 0.0, np.abs(r_t - R), np.hypot(np.abs(dx_t) - R, dy_t))
        d_min = np.minimum(d_min, d_top_arch)

        # Bottom arch centered at (0.75, v_bot) for vv >= v_bot
        dx_b = (p - 0.75) * sx
        dy_b = (vv - v_bot) * sy
        r_b = np.hypot(dx_b, dy_b)
        d_bot_arch = np.where(dy_b >= 0.0, np.abs(r_b - R), np.hypot(np.abs(dx_b) - R, dy_b))
        d_min = np.minimum(d_min, d_bot_arch)

        # Profile of the embossed glass rib as a function of distance d_min (in mm):
        # Looking at crop_niche_pattern.png:
        # Each ribbon is ~2.8mm wide total (half-width ~1.4mm):
        # It has a smooth raised outer bead + subtle inner flute (double-beaded glass relief)
        # Main raised flat-topped rounded ridge of half-width 1.15mm, with a delicate center groove of depth 0.30
        outer_profile = np.exp(-0.5 * (d_min / 0.92) ** 4)
        inner_groove = 0.38 * np.exp(-0.5 * (d_min / 0.34) ** 2)
        prof = np.clip(outer_profile - inner_groove, 0.0, 1.0)

        # Fade neatly at row top/bottom boundaries so rows sit cleanly with a tiny horizontal breathing gap
        row_env = np.clip((vv + 0.02) / 0.06, 0, 1) * np.clip((1.02 - vv) / 0.06, 0, 1)
        ribbon_val[row_mask] = np.maximum(ribbon_val[row_mask], prof * row_env)

    height = ribbon_val * panel_mask

    # Flatten emboss smoothly behind the recessed gold WOOD SENSE plaque!
    # Let's check exact plaque coordinates from our pixel measurements of loris_at_wood_sense_2.png:
    # Bottle body y = 403..823 (height = 420 px), width = 261 px (x = 409..670, center = 539.5)
    # Gold plaque y = 672..726 -> yn = (672-403)/420 = 0.640 to (726-403)/420 = 0.769 (center yn = 0.705, height = 0.129)
    # Gold plaque x = 467..612 -> xn = (467-409)/261 = 0.222 to (612-409)/261 = 0.778 (width = 0.556)
    px0, px1 = 0.217, 0.783
    py0, py1 = 0.630, 0.758
    in_plaque = (
        np.clip((xn - (px0 - 0.015)) / 0.015, 0, 1)
        * np.clip(((px1 + 0.015) - xn) / 0.015, 0, 1)
        * np.clip((yn - (py0 - 0.015)) / 0.015, 0, 1)
        * np.clip(((py1 + 0.015) - yn) / 0.015, 0, 1)
    )
    # Recess pocket in glass (-0.5) where the gold plaque sits!
    height = height * (1.0 - in_plaque) - 0.45 * in_plaque

    # Also slightly smooth the glass surface right under the NICHE letters?
    # Look at crop_niche_pattern.png: NO! The emboss runs right behind/underneath the NICHE silk-screen print!
    # You can clearly see the vertical emboss ridges passing through N, I, C, H, e! That's a super authentic detail.

    # Normalize height to 0..255 (with neutral flat glass at 96, recess at 20, raised ridges up to 245)
    # Note: row 0 in numpy/PIL is TOP of image, and Blender UV v=1 is row 0 (TOP)!
    h_u8 = np.clip(96.0 + height * 145.0, 0, 255).astype(np.uint8)
    emboss_img = Image.fromarray(h_u8, mode="L").filter(ImageFilter.GaussianBlur(radius=1.4))
    emboss_img.save(os.path.join(OUT_DIR, "glass_emboss_height.png"))

    # Also save front recess alpha mask so the glass directly over the recessed gold plaque is optically flat (zero emboss/recess distortion!)
    recess_u8 = np.clip(in_plaque * 255.0, 0, 255).astype(np.uint8)
    Image.fromarray(recess_u8, mode="L").save(os.path.join(OUT_DIR, "front_recess_mask.png"))

    # Back/Side emboss map (without the front plaque recess!)
    height_back = ribbon_val * panel_mask
    hb_u8 = np.clip(96.0 + height_back * 145.0, 0, 255).astype(np.uint8)
    Image.fromarray(hb_u8, mode="L").filter(ImageFilter.GaussianBlur(radius=1.4)).save(
        os.path.join(OUT_DIR, "glass_emboss_back_height.png")
    )

    # 2. Front black ink mask (`front_ink_mask.png`) for NICHE + LORIS on glass
    ink = Image.new("L", (W, H), 0)
    niche_logo = draw_niche_logo()
    loris_logo = draw_loris_logo()

    # Exact placement from loris_at_wood_sense_2.png:
    # NICHE y = 477..510 -> yn = (477-397)/428 = 0.187 to (510-397)/428 = 0.264 (center yn = 0.225)
    # NICHE x = 474..608 -> width = 134/260 = 0.515 * 2048 = 1055 px
    nw_target = int(W * 0.545)
    nh_target = int(nw_target * (300 / 1200))
    niche_resized = niche_logo.resize((nw_target, nh_target), Image.Resampling.LANCZOS)
    nx = (W - nw_target) // 2
    ny = int(H * 0.222 - nh_target / 2)
    ink.paste(niche_resized, (nx, ny), niche_resized)

    lw_target = int(W * 0.395)
    lh_target = int(lw_target * (300 / 1000))
    loris_resized = loris_logo.resize((lw_target, lh_target), Image.Resampling.LANCZOS)
    lx = (W - lw_target) // 2
    ly = int(H * 0.860 - lh_target / 2)
    ink.paste(loris_resized, (lx, ly), loris_resized)

    ink.save(os.path.join(OUT_DIR, "front_ink_mask.png"))

    # 3. Collar engraved LORIS mask (`collar_loris_mask.png`) wrapped cylindrically around neck!
    CW, CH = 4096, 512
    collar_mask = Image.new("L", (CW, CH), 0)
    cl_w = int(CW * 0.178)
    cl_h = int(cl_w * (260 / 1000))
    cl_logo = loris_logo.resize((cl_w, cl_h), Image.Resampling.LANCZOS)
    collar_mask.paste(cl_logo, ((CW - cl_w) // 2, int(CH * 0.45 - cl_h / 2)), cl_logo)
    collar_mask.save(os.path.join(OUT_DIR, "collar_loris_mask.png"))

    # 4. Gold Plaque `WOOD SENSE` mask & bevel map (`plaque_text_mask.png`, `plaque_bevel_height.png`)
    PW, PH = 1600, 600
    p_mask = Image.new("L", (PW, PH), 0)
    pd = ImageDraw.Draw(p_mask)
    font_path = "/home/user/source/assets/fonts/Montserrat-Variable.ttf"
    p_font = ImageFont.truetype(font_path, 112)
    try:
        p_font.set_variation_by_axes([760])  # Bold matching ref
    except Exception:
        pass

    def draw_tracked_centered(draw_obj, text, y_center, font, tracking=14):
        widths = [font.getlength(ch) for ch in text]
        total_w = sum(widths) + tracking * (len(text) - 1)
        xc = (PW - total_w) / 2
        for ch, cw in zip(text, widths):
            draw_obj.text((xc, y_center), ch, font=font, fill=255, anchor="lm")
            xc += cw + tracking

    draw_tracked_centered(pd, "WOOD", PH * 0.38, p_font, tracking=14)
    draw_tracked_centered(pd, "SENSE", PH * 0.64, p_font, tracking=14)
    p_mask.save(os.path.join(OUT_DIR, "plaque_text_mask.png"))

    # Plaque brushed micro-grain + beveled border height map
    py, px = np.mgrid[0:PH, 0:PW].astype(np.float32)
    edge_dist = np.minimum(np.minimum(px, PW - 1 - px), np.minimum(py, PH - 1 - py))
    bevel = np.clip(edge_dist / 28.0, 0.0, 1.0)
    # Fine horizontal brushed gold sheen
    rng = np.random.default_rng(42)
    noise = rng.normal(0.0, 1.0, (PH, PW // 16))
    brushed = np.array(Image.fromarray((noise * 30 + 128).clip(0, 255).astype(np.uint8)).resize((PW, PH), Image.Resampling.BILINEAR), dtype=np.float32) - 128.0
    plaque_h = np.clip(bevel * 215.0 + brushed * 0.25 - np.array(p_mask, dtype=np.float32) * 0.35, 0, 255).astype(np.uint8)
    Image.fromarray(plaque_h, mode="L").save(os.path.join(OUT_DIR, "plaque_bevel_height.png"))


def generate_wood_textures():
    """
    Generates authentic dark cedar & oud wood PBR textures (2048x2048) for the studio pedestal and Scene 04 Wood Sense World.
    """
    W, H = 2048, 2048
    rng = np.random.default_rng(108)

    y, x = np.mgrid[0:H, 0:W].astype(np.float32)
    xn = x / W
    yn = y / H

    # Multi-octave organic domain-warped wood grain (cedar / dark agarwood)
    warp = np.zeros((H, W), dtype=np.float32)
    for freq, amp in [(3, 0.08), (7, 0.035), (15, 0.015), (31, 0.007)]:
        low = rng.uniform(-1, 1, (freq + 2, freq + 2)).astype(np.float32)
        up = np.array(Image.fromarray(((low + 1) * 127.5).astype(np.uint8)).resize((W, H), Image.Resampling.BICUBIC), dtype=np.float32) / 127.5 - 1.0
        warp += up * amp

    # Architectural quarter-sawn dark cedar & oud wood grain
    r = (xn - 0.35) * 1.8 + warp * 0.55 + 0.14 * np.sin(yn * 4.5 + warp * 2.0)
    rings = 0.5 + 0.5 * np.sin(r * 95.0)
    rings = rings ** 2.2  # crisp architectural latewood veins

    # Fine longitudinal wood pores/fibers
    fibers_low = rng.normal(0, 1, (H // 12, W)).astype(np.float32)
    fibers = np.array(Image.fromarray((fibers_low * 35 + 128).clip(0, 255).astype(np.uint8)).resize((W, H), Image.Resampling.BILINEAR), dtype=np.float32) / 255.0

    grain = np.clip(rings * 0.55 + fibers * 0.45, 0.0, 1.0)

    # Rich dark charred cedar / oud albedo: deep espresso-charcoal (#0E0A08) to rich dark walnut-cedar (#3A2417)
    r_ch = (14 + grain * 46).clip(0, 255).astype(np.uint8)
    g_ch = (10 + grain * 27).clip(0, 255).astype(np.uint8)
    b_ch = (8 + grain * 15).clip(0, 255).astype(np.uint8)
    albedo = np.stack([r_ch, g_ch, b_ch], axis=-1)
    Image.fromarray(albedo, mode="RGB").save(os.path.join(OUT_DIR, "dark_cedar_albedo.png"))

    # Roughness map (early wood smoother 0.24, pores/latewood 0.48)
    rough = (65 + (1.0 - grain) * 65).clip(0, 255).astype(np.uint8)
    Image.fromarray(rough, mode="L").save(os.path.join(OUT_DIR, "dark_cedar_roughness.png"))

    # Bump map
    bump = (grain * 220 + fibers * 35).clip(0, 255).astype(np.uint8)
    Image.fromarray(bump, mode="L").save(os.path.join(OUT_DIR, "dark_cedar_bump.png"))


def build_verification_sheet():
    """Creates a visual QA comparison sheet of our generated brand marks & emboss vs official reference crops."""
    sheet = Image.new("RGB", (1400, 900), (22, 22, 25))
    d = ImageDraw.Draw(sheet)

    # Paste reference crops on left, generated assets on right
    for idx, (ref_p, title) in enumerate([
        ("/home/user/source/references/crop_niche_pattern.png", "Official Ref: NICHE + Glass Emboss"),
        ("/home/user/source/references/crop_plaque_loris.png", "Official Ref: Plaque + LORIS"),
    ]):
        im = Image.open(ref_p).convert("RGB").resize((360, 320), Image.Resampling.LANCZOS)
        sheet.paste(im, (50, 60 + idx * 410))
        d.text((50, 32 + idx * 410), title, fill=(235, 215, 175))

    # Generated emboss + ink preview
    emb = Image.open(os.path.join(OUT_DIR, "glass_emboss_height.png")).convert("RGB")
    ink = Image.open(os.path.join(OUT_DIR, "front_ink_mask.png"))
    comp = Image.composite(Image.new("RGB", emb.size, (15, 15, 15)), emb, ink)
    comp_vis = comp.resize((380, 520), Image.Resampling.LANCZOS)
    sheet.paste(comp_vis, (480, 60))
    d.text((480, 32), "Generated 2K Emboss Height + Front Ink Mask", fill=(235, 215, 175))

    # Generated Plaque preview
    p_h = np.array(Image.open(os.path.join(OUT_DIR, "plaque_bevel_height.png")), dtype=np.float32) / 255.0
    p_m = np.array(Image.open(os.path.join(OUT_DIR, "plaque_text_mask.png")), dtype=np.float32) / 255.0
    gold_rgb = np.zeros((p_h.shape[0], p_h.shape[1], 3), dtype=np.uint8)
    gold_rgb[..., 0] = (p_h * 240 * (1 - p_m * 0.88)).clip(0, 255)
    gold_rgb[..., 1] = (p_h * 214 * (1 - p_m * 0.88)).clip(0, 255)
    gold_rgb[..., 2] = (p_h * 162 * (1 - p_m * 0.88)).clip(0, 255)
    p_vis = Image.fromarray(gold_rgb).resize((400, 150), Image.Resampling.LANCZOS)
    sheet.paste(p_vis, (920, 60))
    d.text((920, 32), "Generated Gold Plaque Map", fill=(235, 215, 175))

    # Generated Wood preview
    w_vis = Image.open(os.path.join(OUT_DIR, "dark_cedar_albedo.png")).resize((400, 400), Image.Resampling.LANCZOS)
    sheet.paste(w_vis, (920, 280))
    d.text((920, 252), "Generated Dark Cedar & Oud Albedo", fill=(235, 215, 175))

    sheet.save(os.path.join(OUT_DIR, "qa_texture_verification.png"))
    print("Saved QA texture verification sheet.")


if __name__ == "__main__":
    generate_emboss_and_front_maps()
    generate_wood_textures()
    build_verification_sheet()
    print("All procedural PBR textures and brand masks generated successfully.")
