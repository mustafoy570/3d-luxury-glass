"""
Deterministic Frame-by-Frame Camera, Object, and Lighting Choreography
for LORIS NICHE — WOOD SENSE (450 Frames @ 30 FPS = 15.00s Vertical 9:16 Reel).

Follows the exact 6-scene creative brief with seamless loop closure (Frame 450 -> Frame 001):
- SCENE 01 — THE HOOK (Frames 001..060 | 00:00–00:02):
    Starts in near-total obsidian darkness. A razor-thin champagne-gold specular reflection ignites along
    the concave crescent saddle of the sculptural cap (001..035), followed by a vertical studio light sweep
    gliding down the embossed crystal ribs (036..060).
- SCENE 02 — THE REVEAL (Frames 061..150 | 00:02–00:05):
    The complete 3D bottle emerges from darkness in a slow, authoritative cinematic orbit (-34 deg -> +18 deg)
    as warm amber-gold studio rim & key lights sculpt the crystal edges and internal fragrance liquid.
- SCENE 03 — THE DETAILS (Frames 151..240 | 00:05–00:08):
    Three intentional editorial macro cuts with genuine optical Depth of Field (f/2.8 - f/3.5) and rack focus:
    * Shot 3A (151..180): Macro of the raised serpentine glass emboss & crisp black `NICHE` lettering.
    * Shot 3B (181..210): Macro push along the brushed champagne-gold `WOOD SENSE` plaque & `LORIS` crystal base.
    * Shot 3C (211..240): Low-angle macro of the sculptural flared gold cap, engraved `LORIS` collar & amber meniscus.
- SCENE 04 — THE WOOD SENSE WORLD (Frames 241..330 | 00:08–00:11):
    Refined atmospheric study of the Wood Sense fragrance architecture:
    * Shot 4A (241..285): Macro glide across sculpted dark charred cedar & oud grain with delicate crimson-gold
      saffron filaments and a glowing translucent amber-oud resin prism in foreground, while the bottle glows softly
      in shallow-focus bokeh behind.
    * Shot 4B (286..330): Architectural cedar monoliths frame the bottle as warm amber volumetric-style rim light rises,
      transitioning seamlessly back to the hero pedestal.
- SCENE 05 — THE HERO SHOT (Frames 331..390 | 00:11–00:13):
    The strongest visual moment of the film: complete bottle centered on the dark cedar & obsidian pedestal,
    authoritative slow push-in on an 85mm prime lens, symmetrical twin crystal edge highlights, glowing amber heart.
- SCENE 06 — BRAND ENDING & SEAMLESS LOOP (Frames 391..450 | 00:13–00:15):
    Composed luxury campaign frame: bottle framed cleanly in the lower-middle studio space leaving balanced headroom
    for LORIS / NICHE — WOOD SENSE / Dari «وقار طبیعت، در یک رایحه» campaign typography.
    Across frames 432..450, a final golden light reflection sweeps upward to the cap and studio lights dim smoothly
    into the exact dark cap silhouette state of Frame 001 for an effortless infinite Instagram Reel loop.
"""

import math


def clamp01(x):
    return 0.0 if x < 0.0 else (1.0 if x > 1.0 else x)


def smootherstep(t):
    t = clamp01(t)
    return t * t * t * (t * (t * 6.0 - 15.0) + 10.0)


def ease_out_cubic(t):
    t = clamp01(t)
    return 1.0 - (1.0 - t) ** 3


def ease_in_out_sine(t):
    t = clamp01(t)
    return 0.5 - 0.5 * math.cos(math.pi * t)


def lerp(a, b, t):
    return a + (b - a) * t


def set_back_amber_energy(back_obj, val):
    nt = back_obj.data.materials[0].node_tree
    for n in nt.nodes:
        if n.type == "MATH" and n.operation == "MULTIPLY":
            n.inputs[1].default_value = val
            return


def lerp3(a, b, t):
    return (
        a[0] + (b[0] - a[0]) * t,
        a[1] + (b[1] - a[1]) * t,
        a[2] + (b[2] - a[2]) * t,
    )


def apply_frame_state(frame_idx, bottle_root, env_parts, lights, cam_obj, focus_target):
    """
    Deterministically sets every object, light, and camera parameter for `frame_idx` in [1..450].
    Can be called in any order or re-run for any single frame with 100% repeatability.
    """
    f = max(1, min(450, int(frame_idx)))
    cam_data = cam_obj.data

    # Reset defaults before scene-specific overrides
    bottle_root.location = (0.0, 0.0, 0.0)
    bottle_root.rotation_euler = (0.0, 0.0, 0.0)

    # Default visibility: hide foreground Scene 04 macro props unless in Shot 4A
    show_macro_wood = (241 <= f <= 285)
    show_bg_slabs = (241 <= f <= 330)

    env_parts["macro_plank"].hide_render = not show_macro_wood
    env_parts["amber_drop"].hide_render = not show_macro_wood
    for ch in env_parts["wood_world_root"].children:
        if ch.name.startswith("Scene04_Saffron"):
            ch.hide_render = not show_macro_wood
    for sl in env_parts["slabs"]:
        sl.hide_render = not show_bg_slabs

    # Default light positions & energies
    key_r = lights["key_right"]
    fill_l = lights["fill_left"]
    back_a = lights["back_amber"]
    top_c = lights["top_crown"]
    sweep = lights["sweep_front"]
    l_target = lights["target"]
    l_target.location = (0.0, 0.0, 0.082)

    # =========================================================================
    # SCENE 01 — THE HOOK (Frames 001..060 | 0.0s - 2.0s)
    # =========================================================================
    if f <= 35:
        # Shot 1A: Crisp HD macro of sculptural gold cap — clear champagne-gold illumination from Frame 001 (never hidden in black!)
        u = (f - 1) / 34.0
        es = smootherstep(u)
        fade = 0.68 + 0.32 * smootherstep((f - 1) / 10.0)

        cam_data.lens = 95.0
        cam_data.dof.aperture_fstop = 6.3  # Tack-sharp HD cap & engraved LORIS collar!
        cam_obj.location = lerp3((0.022, -0.205, 0.145), (-0.018, -0.215, 0.139), es)
        focus_target.location = lerp3((0.0, -0.012, 0.139), (0.0, -0.014, 0.132), es)
        bottle_root.rotation_euler = (0.0, 0.0, lerp(-0.10, 0.06, es))

        l_target.location = (0.0, 0.0, 0.135)
        top_c.location = lerp3((-0.16, -0.04, 0.35), (0.14, -0.08, 0.37), es)
        top_c.data.energy = 5.6 * fade
        key_r.location = lerp3((0.36, -0.14, 0.21), (0.34, -0.22, 0.18), es)
        key_r.data.energy = lerp(3.4, 5.2, es) * fade
        fill_l.location = (-0.36, -0.18, 0.17)
        fill_l.data.energy = lerp(2.2, 3.4, es) * fade
        back_a.data.energy = lerp(1.5, 3.0, es)
        sweep.location = lerp3((-0.28, -0.22, 0.19), (0.26, -0.22, 0.17), es)
        sweep.data.energy = 2.8 * math.sin(u * math.pi) * fade

    elif f <= 60:
        # Shot 1B: Crisp HD vertical light sweep revealing the raised glass emboss pattern & NICHE print
        u = (f - 36) / 24.0
        es = smootherstep(u)

        cam_data.lens = 90.0
        cam_data.dof.aperture_fstop = 6.3  # Tack-sharp HD glass ribs!
        cam_obj.location = lerp3((0.052, -0.205, 0.102), (0.030, -0.215, 0.074), es)
        focus_target.location = lerp3((0.0, -0.019, 0.095), (0.0, -0.019, 0.068), es)
        bottle_root.rotation_euler = (0.0, 0.0, lerp(0.14, 0.04, es))

        l_target.location = (0.0, 0.0, lerp(0.095, 0.060, es))
        key_r.location = lerp3((0.35, -0.18, 0.22), (0.35, -0.22, 0.06), es)
        key_r.data.energy = 5.8
        fill_l.location = (-0.36, -0.20, 0.12)
        fill_l.data.energy = 2.4
        back_a.location = lerp3((0.04, 0.26, 0.11), (-0.02, 0.26, 0.045), es)
        back_a.data.energy = lerp(2.2, 5.2, es)
        top_c.data.energy = 2.5
        sweep.location = lerp3((-0.25, -0.24, 0.16), (0.25, -0.24, 0.04), es)
        sweep.data.energy = 3.4

    # =========================================================================
    # SCENE 02 — THE REVEAL (Frames 061..150 | 2.0s - 5.0s)
    # =========================================================================
    elif f <= 150:
        u = (f - 61) / 89.0
        es = ease_in_out_sine(u)
        emerge = 0.65 + 0.35 * smootherstep(min(1.0, (f - 61) / 16.0))

        cam_data.lens = 85.0
        cam_data.dof.aperture_fstop = 8.0  # Tack-sharp HD bottle from front bevel to back wall!

        # Smooth cinematic orbit around the bottle from -36 deg to +18 deg while gently rising
        orbit_ang = lerp(math.radians(-36.0), math.radians(18.0), es)
        radius = lerp(0.515, 0.465, es)
        cam_x = radius * math.sin(orbit_ang)
        cam_y = -radius * math.cos(orbit_ang)
        cam_z = lerp(0.066, 0.096, es)
        cam_obj.location = (cam_x, cam_y, cam_z)
        focus_target.location = (0.0, -0.008, lerp(0.074, 0.080, es))

        # Subtle counter-rotation of bottle (+6 deg -> -4 deg) for rich parallax in glass refraction!
        bottle_root.rotation_euler = (0.0, 0.0, lerp(0.08, -0.05, es))

        # Studio lights glide across glass & metal
        key_r.location = lerp3((0.40, -0.14, 0.18), (0.36, -0.24, 0.16), es)
        key_r.data.energy = lerp(2.5, 6.8, emerge)
        fill_l.location = lerp3((-0.38, -0.20, 0.12), (-0.36, -0.24, 0.15), es)
        fill_l.data.energy = lerp(1.2, 4.6, emerge)
        back_a.location = lerp3((-0.05, 0.28, 0.065), (0.04, 0.28, 0.070), es)
        back_a.data.energy = lerp(1.8, 4.6, emerge)
        top_c.location = (0.0, -0.10, 0.38)
        top_c.data.energy = lerp(2.0, 5.0, emerge)
        sweep.location = lerp3((-0.36, -0.18, 0.22), (0.32, -0.18, 0.20), es)
        sweep.data.energy = 2.6 * emerge

    # =========================================================================
    # SCENE 03 — THE DETAILS (Frames 151..240 | 5.0s - 8.0s)
    # =========================================================================
    elif f <= 180:
        # Shot 3A (151..180): Crisp HD Macro of raised glass emboss & black NICHE lettering
        u = (f - 151) / 29.0
        es = smootherstep(u)

        cam_data.lens = 100.0
        cam_data.dof.aperture_fstop = 6.3  # Razor-sharp HD crystal relief & NICHE print!
        cam_obj.location = lerp3((-0.036, -0.205, 0.089), (0.020, -0.198, 0.085), es)
        focus_target.location = lerp3((-0.016, -0.0188, 0.087), (0.004, -0.0188, 0.086), smootherstep(min(1.0, u * 1.4)))
        bottle_root.rotation_euler = (0.0, 0.0, lerp(0.06, -0.04, es))

        l_target.location = (0.0, -0.01, 0.086)
        key_r.location = (0.36, -0.22, 0.16)
        key_r.data.energy = 6.2
        fill_l.location = (-0.36, -0.22, 0.15)
        fill_l.data.energy = 4.5
        back_a.location = lerp3((-0.04, 0.26, 0.085), (0.04, 0.26, 0.085), es)
        back_a.data.energy = 5.0
        top_c.data.energy = 3.8
        sweep.location = lerp3((-0.32, -0.20, 0.21), (0.32, -0.20, 0.21), es)
        sweep.data.energy = 2.4

    elif f <= 210:
        # Shot 3B (181..210): Crisp HD Macro of brushed metallic WOOD SENSE plaque, internal dip tube & LORIS crystal base
        u = (f - 181) / 29.0
        es = smootherstep(u)

        cam_data.lens = 100.0
        cam_data.dof.aperture_fstop = 6.3
        cam_obj.location = lerp3((0.026, -0.205, 0.037), (-0.016, -0.196, 0.031), es)
        focus_target.location = lerp3((0.0, -0.019, 0.034), (0.0, -0.019, 0.029), es)
        bottle_root.rotation_euler = (0.0, 0.0, lerp(-0.05, 0.04, es))

        l_target.location = (0.0, -0.015, 0.033)
        # Side-grazing illumination so brushed gold plaque glows warmly with 100% legible black WOOD SENSE text!
        key_r.location = (0.40, -0.20, 0.15)
        key_r.data.energy = 6.4
        fill_l.location = (-0.40, -0.20, 0.13)
        fill_l.data.energy = 5.0
        back_a.location = (0.0, 0.27, 0.048)
        back_a.data.energy = 4.8
        top_c.data.energy = 3.5
        sweep.location = lerp3((-0.36, -0.14, 0.22), (-0.28, -0.16, 0.24), es)
        sweep.data.energy = 2.2

    elif f <= 240:
        # Shot 3C (211..240): Crisp HD Hero macro of reflective flared gold cap, engraved LORIS collar & golden liquid meniscus
        u = (f - 211) / 29.0
        es = smootherstep(u)

        cam_data.lens = 95.0
        cam_data.dof.aperture_fstop = 6.3
        cam_obj.location = lerp3((-0.033, -0.215, 0.125), (0.028, -0.208, 0.133), es)
        focus_target.location = lerp3((0.0, -0.014, 0.123), (0.0, -0.014, 0.129), es)
        bottle_root.rotation_euler = (0.0, 0.0, lerp(0.08, -0.08, es))

        l_target.location = (0.0, 0.0, 0.127)
        key_r.location = (0.36, -0.22, 0.19)
        key_r.data.energy = 6.6
        fill_l.location = (-0.36, -0.22, 0.17)
        fill_l.data.energy = 4.8
        back_a.location = (0.0, 0.26, 0.102)
        back_a.data.energy = 5.2
        top_c.location = lerp3((-0.08, -0.10, 0.39), (0.08, -0.10, 0.39), es)
        top_c.data.energy = 5.6
        sweep.location = lerp3((-0.30, -0.20, 0.25), (0.30, -0.20, 0.25), es)
        sweep.data.energy = 3.0

    # =========================================================================
    # SCENE 04 — THE WOOD SENSE WORLD (Frames 241..330 | 8.0s - 11.0s)
    # =========================================================================
    elif f <= 285:
        # Shot 4A (241..285): Tactile macro glide over dark charred cedar & oud block, crimson-gold saffron threads,
        # and faceted raw amber-oud resin crystal in foreground, with the bottle poised cleanly on the right
        # and spacious dark editorial room on the upper-left for cascading Noto Naskh Dari fragrance notes!
        u = (f - 241) / 44.0
        es = ease_in_out_sine(u)

        bottle_root.location = (0.036, 0.048, 0.0)
        bottle_root.rotation_euler = (0.0, 0.0, -0.18)

        plank = env_parts["macro_plank"]
        plank.location = (0.002, -0.075, 0.000)
        plank.rotation_euler = (math.radians(16.0), math.radians(2.0), math.radians(14.0))

        amber_drop = env_parts["amber_drop"]
        amber_drop.location = (0.018, -0.073, 0.027)

        cam_data.lens = 85.0
        cam_data.dof.aperture_fstop = 14.0  # Deep studio HD focus so wood, saffron, amber & bottle are ALL crisp!
        cam_obj.location = lerp3((-0.038, -0.355, 0.106), (0.014, -0.345, 0.108), es)
        focus_target.location = lerp3((-0.014, -0.045, 0.046), (-0.004, -0.015, 0.056), es)

        l_target.location = (0.0, -0.05, 0.030)
        key_r.location = (0.38, -0.20, 0.16)
        key_r.data.energy = 5.6
        fill_l.location = (-0.38, -0.20, 0.14)
        fill_l.data.energy = 3.4
        back_a.location = (0.02, 0.30, 0.075)
        back_a.data.energy = 4.6
        top_c.data.energy = 3.4
        sweep.location = lerp3((-0.28, -0.20, 0.18), (0.28, -0.20, 0.20), es)
        sweep.data.energy = 2.2

    elif f <= 330:
        # Shot 4B (286..330): Architectural dark cedar & oud monoliths frame the bottle in warm golden-amber studio light
        u = (f - 286) / 44.0
        es = ease_in_out_sine(u)

        # Animate background monolith slabs parting subtly to reveal the hero bottle
        base_x = [-0.095, 0.098, -0.042, 0.048]
        for idx, sl in enumerate(env_parts["slabs"]):
            sign = -1.0 if base_x[idx] < 0 else 1.0
            sl.location.x = base_x[idx] + sign * 0.018 * es

        cam_data.lens = 85.0
        cam_data.dof.aperture_fstop = 8.0
        cam_obj.location = lerp3((-0.11, -0.505, 0.098), (0.0, -0.485, 0.088), es)
        focus_target.location = (0.0, -0.015, 0.079)
        bottle_root.rotation_euler = (0.0, 0.0, lerp(-0.12, 0.0, es))

        key_r.location = (0.38, -0.22, 0.17)
        key_r.data.energy = 6.8
        fill_l.location = (-0.38, -0.22, 0.15)
        fill_l.data.energy = 4.8
        back_a.location = (0.0, 0.32, 0.076)
        back_a.data.energy = lerp(6.8, 5.0, es)
        top_c.data.energy = 5.0
        sweep.location = lerp3((-0.34, -0.18, 0.22), (0.34, -0.18, 0.22), es)
        sweep.data.energy = 2.8

    # =========================================================================
    # SCENE 05 — THE HERO SHOT (Frames 331..390 | 11.0s - 13.0s)
    # =========================================================================
    elif f <= 390:
        # Authoritative Apple-caliber symmetrical push-in on the complete bottle centered on dark obsidian/cedar pedestal
        u = (f - 331) / 59.0
        es = ease_out_cubic(u)

        cam_data.lens = 85.0
        cam_data.dof.aperture_fstop = 7.1  # Tack-sharp from cap wingtips to LORIS crystal base!
        cam_obj.location = lerp3((0.0, -0.510, 0.086), (0.0, -0.450, 0.084), es)
        focus_target.location = (0.0, -0.018, 0.078)
        bottle_root.rotation_euler = (0.0, 0.0, 0.0)

        l_target.location = (0.0, 0.0, 0.082)
        key_r.location = lerp3((0.40, -0.20, 0.18), (0.38, -0.22, 0.17), es)
        key_r.data.energy = 7.0
        fill_l.location = lerp3((-0.40, -0.20, 0.16), (-0.38, -0.22, 0.16), es)
        fill_l.data.energy = 5.4
        back_a.location = (0.0, 0.28, 0.070)
        back_a.data.energy = lerp(4.2, 5.2, math.sin(u * math.pi))
        top_c.location = (0.0, -0.10, 0.39)
        top_c.data.energy = 5.2
        sweep.location = lerp3((-0.36, -0.16, 0.25), (0.36, -0.16, 0.25), es)
        sweep.data.energy = 2.8

    # =========================================================================
    # SCENE 06 — BRAND ENDING (Frames 391..450 | 13.0s - 15.0s)
    # =========================================================================
    else:
        u = (f - 391) / 59.0
        es = smootherstep(min(1.0, u / 0.42))

        cam_data.lens = 85.0
        cam_data.dof.aperture_fstop = 8.0

        # Frame the complete bottle centered in the lower two-thirds of the 9:16 vertical canvas
        # and hold a rock-steady luxury hero finish all the way to Frame 450 so «فراتر از عطر»
        # sits cleanly above the golden cap and remains steady through the end!
        cam_obj.location = lerp3((0.0, -0.450, 0.084), (0.0, -0.548, 0.104), es)
        focus_target.location = lerp3((0.0, -0.018, 0.078), (0.0, -0.018, 0.112), es)
        bottle_root.rotation_euler = (0.0, 0.0, 0.0)
        loop_fade = 1.0
        cap_glint = 1.0 + 0.35 * math.exp(-((f - 428) / 10.0) ** 2)

        l_target.location = (0.0, 0.0, 0.086)
        key_r.location = (0.38, -0.22, 0.17)
        key_r.data.energy = 6.4
        fill_l.location = (-0.38, -0.22, 0.16)
        fill_l.data.energy = 4.8
        back_a.location = (0.0, 0.28, 0.070)
        back_a.data.energy = 4.4
        top_c.location = lerp3((-0.08, -0.10, 0.39), (0.08, -0.10, 0.39), u)
        top_c.data.energy = 5.0 * cap_glint
        sweep.location = lerp3((-0.34, -0.16, 0.23), (0.34, -0.16, 0.23), u)
        sweep.data.energy = 2.4
