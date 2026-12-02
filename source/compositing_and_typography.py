#!/usr/bin/env python3
"""
Post-Production Compositing, Optical Motion Synthesis, Luxury Color Grading,
Editorial Typography & Dari RTL Shaping Pipeline for LORIS NICHE — WOOD SENSE.

Editorial Typography Direction:
1. Scene 01 (Frames 1..56):
   - Big, editorial fancy `WOOD SENSE` in `Bodoni Moda Medium` (optical size 72pt, weight 500)
     centered in the upper header space (`y = 265`).
   - Letters reveal smoothly from LEFT to RIGHT (`W -> O -> O -> D ->   -> S -> E -> N -> S -> E`),
     with zero lines, dots, or tiny/narrow sub-labels.
2. Scene 04 / Wood & Amber Scene (Frames 242..326):
   - Fragrance notes of Wood & Amber (`رایحهٔ چوب` then `و عنبر`) in `Noto Naskh Arabic`
     at a large, bold editorial scale, cascading smoothly from TOP to BOTTOM on the LEFT side of the frame.
   - Zero lines, dots, or tiny/narrow micro-text.
3. Scene 06 / Final Brand Ending (Frames 392..450):
   - Large, editorial `فراتر از عطر` in `Noto Naskh Arabic` centered in the upper header space
     above the bottle (`y = 295`), fading in gently and remaining steady through the end of the reel.
   - Zero lines, dots, or tiny/narrow sub-labels.
"""

import os
import sys
import math
import glob
import shutil
import argparse
import subprocess
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H = 1080, 1920

RAW_DIR = "/var/tmp/raw_3d_frames"
FINAL_DIR = "/var/tmp/final_frames"

FONT_DIR = "/home/user/source/assets/fonts"

SHOT_RANGES = [
    (1,   35,  "01A_Hook_Cap_Glint"),
    (36,  60,  "01B_Hook_Emboss_Sweep"),
    (61,  150, "02_Full_Bottle_Reveal"),
    (151, 180, "03A_Macro_Niche_Emboss"),
    (181, 210, "03B_Macro_WoodSense_Plaque"),
    (211, 240, "03C_Macro_Sculptural_Cap"),
    (241, 285, "04A_WoodSense_Cedar_Saffron"),
    (286, 330, "04B_WoodSense_Amber_Monolith"),
    (331, 390, "05_Hero_Shot_PushIn"),
    (391, 450, "06_Brand_Ending_Dari_Loop"),
]


def load_bodoni_medium(size_px):
    path = os.path.join(FONT_DIR, "BodoniModa-Variable.ttf")
    font = ImageFont.truetype(path, size=size_px, layout_engine=ImageFont.Layout.RAQM)
    # Axes: [Weight (400..900), Optical size (6..96)] -> Medium = 500, Display optical size = 72
    try:
        font.set_variation_by_axes([500, 72])
    except Exception:
        try:
            font.set_variation_by_name("Medium")
        except Exception:
            pass
    return font


def load_noto_naskh_dari(size_px, weight=560):
    path = os.path.join(FONT_DIR, "NotoNaskhArabic-Variable.ttf")
    font = ImageFont.truetype(path, size=size_px, layout_engine=ImageFont.Layout.RAQM)
    try:
        font.set_variation_by_axes([weight])
    except Exception:
        pass
    return font


def smoothstep01(x):
    x = max(0.0, min(1.0, float(x)))
    return x * x * (3.0 - 2.0 * x)


def ease_out_cubic(x):
    x = max(0.0, min(1.0, float(x)))
    return 1.0 - ((1.0 - x) ** 3)


def render_bodoni_wood_sense_ltr(canvas_rgba, frame_idx):
    """
    Scene 01 (`image-1`):
      Displays `WOOD SENSE` in large editorial `Bodoni Moda Medium` at top-center (`cy = 258`),
      with letters gently appearing one-by-one from LEFT to RIGHT and holding cleanly,
      then softly fading out before Scene 02 reveal.
    """
    if frame_idx > 57:
        return canvas_rgba

    # Overall fade-out at end of Scene 01 (frames 49..57) so transition to Scene 02 is seamless
    global_fade = 1.0
    if frame_idx >= 49:
        global_fade = 1.0 - smoothstep01((frame_idx - 49) / 8.0)
    if global_fade <= 0.005:
        return canvas_rgba

    text = "WOOD SENSE"
    # Render on 2x supersampled layer for razor-sharp Bodoni Moda serifs and sub-pixel glide
    ss = 2
    lw, lh = W * ss, 560 * ss
    txt_layer = Image.new("RGBA", (lw, lh), (0, 0, 0, 0))
    sh_layer = Image.new("RGBA", (lw, lh), (0, 0, 0, 0))
    dt = ImageDraw.Draw(txt_layer)
    ds = ImageDraw.Draw(sh_layer)

    font = load_bodoni_medium(114 * ss)
    tracking = 12.0 * ss

    advs = []
    for ch in text:
        if ch == " ":
            advs.append(34.0 * ss)
        else:
            advs.append(dt.textlength(ch, font=font))
    total_w = sum(advs) + tracking * (len(text) - 1)

    bb_ref = dt.textbbox((0, 0), "W", font=font)
    cap_h = bb_ref[3] - bb_ref[1]
    cy = 255 * ss
    base_y = cy - bb_ref[1] - cap_h / 2.0

    # Staggered left-to-right per-character reveal across frames 2..31 (~1.0s smooth editorial wave)
    non_space_indices = [i for i, c in enumerate(text) if c != " "]
    n_chars = len(non_space_indices)

    cur_x = (lw - total_w) / 2.0
    char_rank = 0
    for idx, (ch, adv) in enumerate(zip(text, advs)):
        if ch != " ":
            start_f = 2.0 + char_rank * 2.35
            dur_f = 9.5
            prog = smoothstep01((frame_idx - start_f) / dur_f)
            char_rank += 1
            if prog > 0.004:
                alpha = int(round(255 * prog * global_fade))
                sh_alpha = int(round(185 * prog * global_fade))
                # Subtle left-to-right drift (-14px -> 0px) as each letter materializes
                dx = -14.0 * ss * (1.0 - ease_out_cubic((frame_idx - start_f) / dur_f))
                ds.text((cur_x + dx, base_y + 4 * ss), ch, font=font, fill=(0, 0, 0, sh_alpha))
                dt.text((cur_x + dx, base_y), ch, font=font, fill=(247, 241, 228, alpha))
        cur_x += adv + tracking

    sh_small = sh_layer.resize((W, 560), Image.Resampling.LANCZOS).filter(ImageFilter.GaussianBlur(radius=8.5))
    txt_small = txt_layer.resize((W, 560), Image.Resampling.LANCZOS)

    out = canvas_rgba.copy()
    out.alpha_composite(sh_small, (0, 0))
    out.alpha_composite(txt_small, (0, 0))
    return out


def render_dari_phrase_patch(text, font_size, weight=560, fill_rgb=(247, 241, 228)):
    """
    Renders a single RTL Dari phrase in `Noto Naskh Arabic` at 2x supersampling
    and returns `(text_rgba, shadow_rgba)` cropped with generous padding.
    """
    ss = 2
    font = load_noto_naskh_dari(font_size * ss, weight=weight)
    pad = 48 * ss
    tmp = Image.new("RGBA", (100, 100), (0, 0, 0, 0))
    dtmp = ImageDraw.Draw(tmp)
    bb = dtmp.textbbox((0, 0), text, font=font, direction="rtl", language="fa")
    tw, th = bb[2] - bb[0], bb[3] - bb[1]

    pw, ph = tw + 2 * pad, th + 2 * pad
    t_hi = Image.new("RGBA", (pw, ph), (0, 0, 0, 0))
    s_hi = Image.new("RGBA", (pw, ph), (0, 0, 0, 0))
    dt = ImageDraw.Draw(t_hi)
    ds = ImageDraw.Draw(s_hi)

    ox = pad - bb[0]
    oy = pad - bb[1]
    ds.text((ox, oy + 4 * ss), text, font=font, fill=(0, 0, 0, 220), direction="rtl", language="fa")
    dt.text((ox, oy), text, font=font, fill=(fill_rgb[0], fill_rgb[1], fill_rgb[2], 255), direction="rtl", language="fa")

    t_lo = t_hi.resize((pw // ss, ph // ss), Image.Resampling.LANCZOS)
    s_lo = s_hi.resize((pw // ss, ph // ss), Image.Resampling.LANCZOS).filter(ImageFilter.GaussianBlur(radius=9.5))
    return t_lo, s_lo


def scale_rgba_alpha(img_rgba, opacity):
    if opacity >= 0.999:
        return img_rgba
    r, g, b, a = img_rgba.split()
    a = a.point(lambda p: int(round(p * opacity)))
    return Image.merge("RGBA", (r, g, b, a))


def composite_scene04_wood_amber(canvas_rgba, frame_idx, patches):
    """
    Scene 04 (`image-2`, Frames 242..326):
      Displays the Wood & Amber scent notes in large editorial `Noto Naskh Arabic`
      on the LEFT side of the screen, descending smoothly from TOP to BOTTOM:
        - First: `رایحهٔ چوب` glides down from the upper-left (`y: 120 -> 250`)
        - Immediately following: `و عنبر` glides down beneath it (`y: 235 -> 382`)
      Positioned cleanly in the dark vertical cedar margin on the left (`x_left = 78`),
      with a soft dark studio scrim behind the top-left corner so legibility is 100% effortless.
    """
    if frame_idx < 242 or frame_idx > 326:
        return canvas_rgba

    fade_out = 1.0
    if frame_idx >= 314:
        fade_out = 1.0 - smoothstep01((frame_idx - 314) / 12.0)
    if fade_out <= 0.005:
        return canvas_rgba

    p_line1, s_line1 = patches["sc4_line1"]  # «رایحهٔ چوب»
    p_line2, s_line2 = patches["sc4_line2"]  # «و عنبر»

    # Line 1 («رایحهٔ چوب») descends top-to-bottom across frames 243..261
    t1 = (frame_idx - 243.0) / 18.0
    op1 = smoothstep01(t1 * 1.25) * fade_out
    y1 = 105.0 + (238.0 - 105.0) * ease_out_cubic(t1)

    # Line 2 («و عنبر») cascades top-to-bottom right below Line 1 across frames 256..275
    t2 = (frame_idx - 256.0) / 19.0
    op2 = smoothstep01(t2 * 1.25) * fade_out
    y2 = 225.0 + (372.0 - 225.0) * ease_out_cubic(t2)

    out = canvas_rgba.copy()

    # Subtle localized top-left luxury studio scrim so warm ivory Naskh letters pop over wood/bottle edge
    scrim_op = max(op1, op2) * 0.52
    if scrim_op > 0.01:
        scrim = patches["sc4_scrim"]
        out.alpha_composite(scale_rgba_alpha(scrim, scrim_op), (0, 0))

    # Left-side editorial alignment (`x = 74`, with generous 48px patch padding compensated)
    x_left = 74 - 48
    if op1 > 0.005:
        yi1 = int(round(y1)) - 48
        out.alpha_composite(scale_rgba_alpha(s_line1, op1), (x_left, yi1))
        out.alpha_composite(scale_rgba_alpha(p_line1, op1), (x_left, yi1))

    if op2 > 0.005:
        yi2 = int(round(y2)) - 48
        out.alpha_composite(scale_rgba_alpha(s_line2, op2), (x_left, yi2))
        out.alpha_composite(scale_rgba_alpha(p_line2, op2), (x_left, yi2))

    return out


def composite_scene06_ending(canvas_rgba, frame_idx, patches):
    """
    Scene 06 (`image-3`, Frames 395..450):
      Displays `فراتر از عطر` in large editorial `Noto Naskh Arabic` in the upper-center
      header space (`cy = 285`), appearing gently and remaining COMPLETELY STEADY through
      the very end of the reel (`Frame 450`)!
      Zero lines, zero dots, zero tiny or narrow sub-labels.
    """
    if frame_idx < 395:
        return canvas_rgba

    # Gentle 18-frame fade-in (frames 395..413), then stays 100% steady all the way to frame 450!
    prog = smoothstep01((frame_idx - 395.0) / 18.0)
    if prog <= 0.005:
        return canvas_rgba

    p_end, s_end = patches["sc6_end"]  # «فراتر از عطر»
    # Subtle upward settle (8px -> 0px) during the gentle fade-in, then locked rock-steady through frame 450
    dy = 8.0 * (1.0 - ease_out_cubic((frame_idx - 395.0) / 18.0))

    cx = W // 2
    cy = int(round(288.0 + dy))
    px = cx - p_end.width // 2
    py = cy - p_end.height // 2

    out = canvas_rgba.copy()
    # Soft top studio header gradient so the upper space is pure velvet black even on frames 395..405
    scrim_top = patches["sc6_scrim"]
    out.alpha_composite(scale_rgba_alpha(scrim_top, prog * 0.72), (0, 0))
    out.alpha_composite(scale_rgba_alpha(s_end, prog), (px, py))
    out.alpha_composite(scale_rgba_alpha(p_end, prog), (px, py))
    return out


def build_editorial_patches():
    """Pre-builds 2x-supersampled `Noto Naskh Arabic` patches & soft studio scrims."""
    # Scene 04 left-cascading Wood & Amber notes (Large editorial Noto Naskh Arabic, 86px)
    sc4_line1 = render_dari_phrase_patch("رایحهٔ چوب", font_size=86, weight=600, fill_rgb=(248, 242, 228))
    sc4_line2 = render_dari_phrase_patch("و عنبر", font_size=86, weight=600, fill_rgb=(238, 214, 164))

    # Radial soft studio scrim for top-left of Scene 04
    yy, xx = np.mgrid[0:760, 0:680].astype(np.float32)
    dist = np.sqrt(((xx - 190.0) / 390.0) ** 2 + ((yy - 310.0) / 340.0) ** 2)
    alpha_sc4 = np.clip(1.0 - dist, 0.0, 1.0) ** 1.65
    sc4_arr = np.zeros((760, 680, 4), dtype=np.uint8)
    sc4_arr[..., 0] = 6
    sc4_arr[..., 1] = 5
    sc4_arr[..., 2] = 4
    sc4_arr[..., 3] = (alpha_sc4 * 210.0).astype(np.uint8)
    sc4_scrim = Image.fromarray(sc4_arr, mode="RGBA")

    # Scene 06 top-center `فراتر از عطر` (Large editorial Noto Naskh Arabic, 98px)
    sc6_end = render_dari_phrase_patch("فراتر از عطر", font_size=98, weight=600, fill_rgb=(248, 243, 232))

    # Top header velvet scrim for Scene 06 so text sits cleanly in dark space above bottle cap
    sc6_arr = np.zeros((500, W, 4), dtype=np.uint8)
    for y in range(500):
        t = max(0.0, 1.0 - y / 480.0)
        sc6_arr[y, :, 0] = 4
        sc6_arr[y, :, 1] = 4
        sc6_arr[y, :, 2] = 4
        sc6_arr[y, :, 3] = int(round(195 * (t ** 1.5)))
    sc6_scrim = Image.fromarray(sc6_arr, mode="RGBA")

    return {
        "sc4_line1": sc4_line1,
        "sc4_line2": sc4_line2,
        "sc4_scrim": sc4_scrim,
        "sc6_end": sc6_end,
        "sc6_scrim": sc6_scrim,
    }


def grade_and_bloom_frame(img_rgb, frame_idx, rng_grain):
    """
    Pure Crystal-Clear HD Luxury Mastering at 1080x1920:
      - Zero hazy glow/bloom filters, zero blurry overlays, zero coarse grain!
      - Precision Lanczos4 upscale + two-stage fine optical micro-sharpening.
    """
    if img_rgb.size != (W, H):
        img_rgb = img_rgb.resize((W, H), Image.Resampling.LANCZOS)

    sharp = img_rgb.filter(ImageFilter.UnsharpMask(radius=0.95, percent=58, threshold=1))
    sharp = sharp.filter(ImageFilter.UnsharpMask(radius=0.50, percent=32, threshold=1))

    arr = np.asarray(sharp, dtype=np.float32) / 255.0
    graded = np.clip((arr - 0.008) / 0.992, 0.0, 1.0)
    graded = np.where(graded < 0.5, 0.5 * ((2.0 * graded) ** 1.03), 1.0 - 0.5 * ((2.0 * (1.0 - graded)) ** 1.03))

    dither = rng_grain.uniform(-0.0012, 0.0012, size=(H, W, 1)).astype(np.float32)
    graded = np.clip(graded + dither, 0.0, 1.0)

    return Image.fromarray((graded * 255.0 + 0.5).astype(np.uint8), mode="RGB")


def interpolate_shot_frames(shot_start, shot_end, raw_dir, interp_dir):
    """Intra-shot optical-flow motion compensation strictly within `[shot_start .. shot_end]`."""
    os.makedirs(interp_dir, exist_ok=True)
    missing = [f for f in range(shot_start, shot_end + 1)
               if not os.path.exists(os.path.join(raw_dir, f"frame_{f:04d}.png"))]
    if not missing:
        for f in range(shot_start, shot_end + 1):
            shutil.copy2(
                os.path.join(raw_dir, f"frame_{f:04d}.png"),
                os.path.join(interp_dir, f"frame_{f:04d}.png"),
            )
        return

    anchors = sorted([
        f for f in range(shot_start, shot_end + 1)
        if os.path.exists(os.path.join(raw_dir, f"frame_{f:04d}.png"))
    ])
    if len(anchors) < 2:
        raise RuntimeError(f"Not enough rendered anchor frames in [{shot_start}..{shot_end}]: {anchors}")

    for f in anchors:
        shutil.copy2(
            os.path.join(raw_dir, f"frame_{f:04d}.png"),
            os.path.join(interp_dir, f"frame_{f:04d}.png"),
        )

    tmp_sub = os.path.join("/var/tmp", f"mci_{shot_start}_{shot_end}")
    if os.path.exists(tmp_sub):
        shutil.rmtree(tmp_sub)
    os.makedirs(tmp_sub, exist_ok=True)

    step2_anchors = [anchors[0]]
    for a in anchors[1:]:
        if a - step2_anchors[-1] == 2:
            step2_anchors.append(a)

    if len(step2_anchors) >= 2:
        for idx, a in enumerate(step2_anchors):
            shutil.copy2(
                os.path.join(raw_dir, f"frame_{a:04d}.png"),
                os.path.join(tmp_sub, f"in_{idx:04d}.png"),
            )
        cmd = [
            "ffmpeg", "-y", "-v", "error",
            "-framerate", "15",
            "-i", os.path.join(tmp_sub, "in_%04d.png"),
            "-vf", "minterpolate=fps=30:mi_mode=mci:mc_mode=aobmc:me_mode=bidir:vsbmc=1:scd=none",
            "-vsync", "0",
            os.path.join(tmp_sub, "out_%04d.png"),
        ]
        subprocess.run(cmd, check=True)

        for k in range(len(step2_anchors) - 1):
            f_mid = step2_anchors[k] + 1
            out_idx = 2 * k + 2
            cand = os.path.join(tmp_sub, f"out_{out_idx:04d}.png")
            dest = os.path.join(interp_dir, f"frame_{f_mid:04d}.png")
            if not os.path.exists(dest) and os.path.exists(cand):
                shutil.copy2(cand, dest)

    for f in range(shot_start, shot_end + 1):
        dest = os.path.join(interp_dir, f"frame_{f:04d}.png")
        if not os.path.exists(dest):
            prev_a = max([a for a in anchors if a <= f], default=anchors[0])
            next_a = min([a for a in anchors if a >= f], default=anchors[-1])
            im0 = Image.open(os.path.join(raw_dir, f"frame_{prev_a:04d}.png")).convert("RGB")
            im1 = Image.open(os.path.join(raw_dir, f"frame_{next_a:04d}.png")).convert("RGB")
            alpha = 0.0 if next_a == prev_a else (f - prev_a) / float(next_a - prev_a)
            Image.blend(im0, im1, alpha).save(dest)

    shutil.rmtree(tmp_sub, ignore_errors=True)


def generate_poster(graded_hero_path, patches, out_poster="/home/user/LORIS_WOOD_SENSE_POSTER.png"):
    """
    Creates `/home/user/LORIS_WOOD_SENSE_POSTER.png` (1080×1920) with large, clean editorial
    `Bodoni Moda Medium` (`WOOD SENSE`) and `Noto Naskh Arabic` (`فراتر از عطر`) —
    zero lines, zero dots, zero tiny or narrow fonts.
    """
    hero_rgb = Image.open(graded_hero_path).convert("RGB")
    rng = np.random.default_rng(777)
    graded = grade_and_bloom_frame(hero_rgb, 415, rng).convert("RGBA")

    # Clean upper velvet scrim
    graded.alpha_composite(patches["sc6_scrim"], (0, 0))

    # Editorial Bodoni Moda Medium `WOOD SENSE` at y = 195 + Noto Naskh Arabic `فراتر از عطر` at y = 335
    ss = 2
    lw, lh = W * ss, 480 * ss
    t_layer = Image.new("RGBA", (lw, lh), (0, 0, 0, 0))
    s_layer = Image.new("RGBA", (lw, lh), (0, 0, 0, 0))
    dt = ImageDraw.Draw(t_layer)
    ds = ImageDraw.Draw(s_layer)

    f_bod = load_bodoni_medium(98 * ss)
    tracking = 10.0 * ss
    text_en = "WOOD SENSE"
    advs = [(30.0 * ss if c == " " else dt.textlength(c, font=f_bod)) for c in text_en]
    tot_w = sum(advs) + tracking * (len(text_en) - 1)
    bb_w = dt.textbbox((0, 0), "W", font=f_bod)
    cap_h = bb_w[3] - bb_w[1]
    by = 185 * ss - bb_w[1] - cap_h / 2.0
    cx_cur = (lw - tot_w) / 2.0
    for ch, adv in zip(text_en, advs):
        if ch != " ":
            ds.text((cx_cur, by + 4 * ss), ch, font=f_bod, fill=(0, 0, 0, 190))
            dt.text((cx_cur, by), ch, font=f_bod, fill=(247, 241, 228, 255))
        cx_cur += adv + tracking

    s_small = s_layer.resize((W, 480), Image.Resampling.LANCZOS).filter(ImageFilter.GaussianBlur(radius=8.0))
    t_small = t_layer.resize((W, 480), Image.Resampling.LANCZOS)
    graded.alpha_composite(s_small, (0, 0))
    graded.alpha_composite(t_small, (0, 0))

    p_dari, s_dari = render_dari_phrase_patch("فراتر از عطر", font_size=84, weight=600, fill_rgb=(242, 222, 178))
    px = W // 2 - p_dari.width // 2
    py = 348 - p_dari.height // 2
    graded.alpha_composite(s_dari, (px, py))
    graded.alpha_composite(p_dari, (px, py))

    graded.convert("RGB").save(out_poster, quality=98)
    print(f"Saved Poster to {out_poster}")


def generate_contact_sheet(final_dir, out_sheet="/home/user/LORIS_WOOD_SENSE_CONTACT_SHEET.jpg"):
    """Generates `/home/user/LORIS_WOOD_SENSE_CONTACT_SHEET.jpg` showcasing 12 key frames."""
    key_specs = [
        (8,   "F0008 — 01A: WOOD SENSE (L->R Start)"),
        (30,  "F0030 — 01A: WOOD SENSE (Bodoni Moda)"),
        (78,  "F0078 — 02: Full Bottle Reveal"),
        (125, "F0125 — 02: 3/4 Crystal Orbit"),
        (165, "F0165 — 03A: NICHE Relief Macro"),
        (195, "F0195 — 03B: Gold Plaque Macro"),
        (225, "F0225 — 03C: Sculpted Gold Cap"),
        (268, "F0268 — 04A: رایحهٔ چوب و عنبر (Left)"),
        (310, "F0310 — 04B: Wood & Amber World"),
        (365, "F0365 — 05: Hero Studio Climax"),
        (418, "F0418 — 06: فراتر از عطر (Top Center)"),
        (450, "F0450 — 06: فراتر از عطر (Steady End)"),
    ]

    cols, rows = 4, 3
    tw, th = 432, 768
    pad_x, pad_y = 38, 64
    header_h = 135
    cw = cols * tw + (cols + 1) * pad_x
    ch = header_h + rows * (th + pad_y) + 28

    sheet = Image.new("RGB", (cw, ch), (12, 11, 10))
    draw = ImageDraw.Draw(sheet)

    f_title = load_bodoni_medium(42)
    f_cap = ImageFont.truetype(os.path.join(FONT_DIR, "Montserrat-Variable.ttf"), size=16, layout_engine=ImageFont.Layout.RAQM)
    try:
        f_cap.set_variation_by_axes([450])
    except Exception:
        pass
    f_cap_ar = load_noto_naskh_dari(18, weight=550)

    draw.text((pad_x, 38), "LORIS NICHE  —  WOOD SENSE", font=f_title, fill=(244, 237, 222))

    for idx, (fnum, label) in enumerate(key_specs):
        r = idx // cols
        c = idx % cols
        x0 = pad_x + c * (tw + pad_x)
        y0 = header_h + r * (th + pad_y)

        fpath = os.path.join(final_dir, f"frame_{fnum:04d}.png")
        im = Image.open(fpath).convert("RGB").resize((tw, th), Image.Resampling.LANCZOS)
        sheet.paste(im, (x0, y0))
        use_f = f_cap_ar if any("\u0600" <= ch <= "\u06FF" for ch in label) else f_cap
        draw.text((x0 + 4, y0 + th + 12), label, font=use_f, fill=(226, 218, 202))

    sheet.save(out_sheet, quality=95, subsampling=0)
    print(f"Saved Contact Sheet to {out_sheet}")


def composite_from_graded_base(base_dir, out_dir, poster_raw_path, out_poster, out_sheet):
    """
    Fast compositing path when 450 clean graded 1080x1920 3D frames already exist in `base_dir`.
    """
    os.makedirs(out_dir, exist_ok=True)
    print("[1/3] Pre-rendering 2x-supersampled Bodoni Moda Medium & Noto Naskh Arabic editorial plates...")
    patches = build_editorial_patches()

    print("[2/3] Compositing Scene 01, Scene 04, and Scene 06 editorial typography across 450 frames...")
    for f in range(1, 451):
        rgba = Image.open(os.path.join(base_dir, f"frame_{f:04d}.png")).convert("RGBA")
        if f <= 57:
            rgba = render_bodoni_wood_sense_ltr(rgba, f)
        elif 242 <= f <= 326:
            rgba = composite_scene04_wood_amber(rgba, f, patches)
        elif f >= 395:
            rgba = composite_scene06_ending(rgba, f, patches)

        rgba.convert("RGB").save(os.path.join(out_dir, f"frame_{f:04d}.png"), compress_level=1)
        if f % 75 == 0 or f == 450:
            print(f"  -> Mastered frame {f:04d}/0450")

    print("[3/3] Generating Poster & Contact Sheet deliverables...")
    hero_src = poster_raw_path if (poster_raw_path and os.path.exists(poster_raw_path)) else os.path.join(base_dir, "frame_0415.png")
    generate_poster(hero_src, patches, out_poster=out_poster)
    generate_contact_sheet(out_dir, out_sheet=out_sheet)


def run_full_pipeline(in_dir=None, out_dir=FINAL_DIR, poster_raw_path=None,
                      out_poster="/home/user/LORIS_WOOD_SENSE_POSTER.png",
                      out_sheet="/home/user/LORIS_WOOD_SENSE_CONTACT_SHEET.jpg"):
    interp_dir = in_dir if in_dir else "/var/tmp/interp_3d_frames"
    if not in_dir:
        os.makedirs(interp_dir, exist_ok=True)
        print("[1/4] Reconstructing 450 shot-accurate 3D frames via intra-shot optical motion compensation...")
        for s0, s1, sname in SHOT_RANGES:
            interpolate_shot_frames(s0, s1, RAW_DIR, interp_dir)
            print(f"  -> Completed shot {sname} [{s0:04d}..{s1:04d}]")

    os.makedirs(out_dir, exist_ok=True)
    patches = build_editorial_patches()
    rng_grain = np.random.default_rng(202611)

    for f in range(1, 451):
        im = Image.open(os.path.join(interp_dir, f"frame_{f:04d}.png")).convert("RGB")
        rgba = grade_and_bloom_frame(im, f, rng_grain).convert("RGBA")
        if f <= 57:
            rgba = render_bodoni_wood_sense_ltr(rgba, f)
        elif 242 <= f <= 285:
            rgba = composite_scene04_wood_amber(rgba, f, patches)
        elif f >= 395:
            rgba = composite_scene06_ending(rgba, f, patches)

        rgba.convert("RGB").save(os.path.join(out_dir, f"frame_{f:04d}.png"), compress_level=1)
        if f % 75 == 0 or f == 450:
            print(f"  -> Mastered frame {f:04d}/0450")

    hero_src = poster_raw_path if (poster_raw_path and os.path.exists(poster_raw_path)) else os.path.join(interp_dir, "frame_0415.png")
    generate_poster(hero_src, patches, out_poster=out_poster)
    generate_contact_sheet(out_dir, out_sheet=out_sheet)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--graded-base", default=None, help="Directory of 450 already-graded clean 1080x1920 frames")
    ap.add_argument("--in-dir", default=None, help="Directory of 450 ungraded interpolated 3D frames")
    ap.add_argument("--out-dir", default=FINAL_DIR)
    ap.add_argument("--poster-raw", default="/var/tmp/poster_raw/frame_0415.png")
    ap.add_argument("--poster", default="/home/user/LORIS_WOOD_SENSE_POSTER.png")
    ap.add_argument("--contact-sheet", default="/home/user/LORIS_WOOD_SENSE_CONTACT_SHEET.jpg")
    args = ap.parse_args()

    if args.graded_base:
        composite_from_graded_base(
            args.graded_base,
            args.out_dir,
            args.poster_raw,
            args.poster,
            args.contact_sheet,
        )
    else:
        run_full_pipeline(
            in_dir=args.in_dir,
            out_dir=args.out_dir,
            poster_raw_path=args.poster_raw,
            out_poster=args.poster,
            out_sheet=args.contact_sheet,
        )
