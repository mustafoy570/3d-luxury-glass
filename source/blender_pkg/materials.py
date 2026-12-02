"""
Materials module for LORIS NICHE — WOOD SENSE (Blender 4.3 Cycles).
Defines physically based materials:
- Crystal glass with front raised relief emboss, recessed plaque pocket, and black silkscreen NICHE + LORIS print.
- Crystal glass back/sides with raised relief emboss.
- Pale champagne-amber fragrance liquid with physical volume absorption and realistic IOR (1.36).
- Polished champagne gold metal for sculptural flared cap and engraved LORIS neck collar.
- Brushed champagne gold metallic plaque with crisp black WOOD SENSE typography and beveled rim.
- Internal translucent dip-tube and metallic silver-gold atomizer stem.
- Architectural dark charred cedar & oud studio pedestal & sculpted wood elements.
- Studio cyclorama & bounce cards.
"""

import os
import bpy

TEX_DIR = "/home/user/source/assets/textures"


def _load_image(filename, colorspace="Non-Color"):
    path = os.path.join(TEX_DIR, filename)
    img = bpy.data.images.load(path, check_existing=True)
    img.colorspace_settings.name = colorspace
    return img


def create_all_materials():
    mats = {}

    # 1. FRONT GLASS MATERIAL (Crystal Glass + Emboss Relief + Black Silkscreen NICHE & LORIS)
    mat_front = bpy.data.materials.new("Mat_Glass_Front")
    mat_front.use_nodes = True
    nt = mat_front.node_tree
    nt.nodes.clear()

    out = nt.nodes.new("ShaderNodeOutputMaterial")
    mix_ink = nt.nodes.new("ShaderNodeMixShader")

    # Crystal Glass BSDF
    glass_bsdf = nt.nodes.new("ShaderNodeBsdfPrincipled")
    glass_bsdf.inputs["Base Color"].default_value = (0.992, 0.995, 0.990, 1.0)
    glass_bsdf.inputs["Roughness"].default_value = 0.022
    glass_bsdf.inputs["IOR"].default_value = 1.525
    glass_bsdf.inputs["Transmission Weight"].default_value = 1.0
    glass_bsdf.inputs["Specular IOR Level"].default_value = 0.55
    glass_bsdf.inputs["Coat Weight"].default_value = 0.15
    glass_bsdf.inputs["Coat Roughness"].default_value = 0.01

    # Glossy Black Silk-Screen Ink BSDF (for NICHE and LORIS)
    # Pure velvety carbon-black diffuse BSDF so front studio lights NEVER wash out NICHE or LORIS!
    ink_bsdf = nt.nodes.new("ShaderNodeBsdfDiffuse")
    ink_bsdf.inputs["Color"].default_value = (0.001, 0.001, 0.001, 1.0)
    ink_bsdf.inputs["Roughness"].default_value = 0.85

    tex_coord = nt.nodes.new("ShaderNodeTexCoord")

    # Emboss Height Map -> Bump
    tex_emboss = nt.nodes.new("ShaderNodeTexImage")
    tex_emboss.image = _load_image("glass_emboss_height.png", "Non-Color")
    tex_emboss.extension = "EXTEND"

    bump = nt.nodes.new("ShaderNodeBump")
    bump.inputs["Strength"].default_value = 0.55
    bump.inputs["Distance"].default_value = 0.0014

    # Subtle micro-imperfection noise so glass looks physically photographed
    noise = nt.nodes.new("ShaderNodeTexNoise")
    noise.inputs["Scale"].default_value = 45.0
    noise.inputs["Detail"].default_value = 3.0
    map_r = nt.nodes.new("ShaderNodeMapRange")
    map_r.inputs["From Min"].default_value = 0.3
    map_r.inputs["From Max"].default_value = 0.7
    map_r.inputs["To Min"].default_value = 0.016
    map_r.inputs["To Max"].default_value = 0.032

    # Ink Mask — boost contrast so anti-aliased interior is 100% opaque black ink
    tex_ink = nt.nodes.new("ShaderNodeTexImage")
    tex_ink.image = _load_image("front_ink_mask.png", "Non-Color")
    tex_ink.extension = "CLIP"
    ink_ramp = nt.nodes.new("ShaderNodeMapRange")
    ink_ramp.inputs["From Min"].default_value = 0.15
    ink_ramp.inputs["From Max"].default_value = 0.65
    ink_ramp.inputs["To Min"].default_value = 0.0
    ink_ramp.inputs["To Max"].default_value = 1.0

    nt.links.new(tex_coord.outputs["UV"], tex_emboss.inputs["Vector"])
    nt.links.new(tex_coord.outputs["UV"], tex_ink.inputs["Vector"])
    nt.links.new(tex_coord.outputs["Object"], noise.inputs["Vector"])
    nt.links.new(noise.outputs["Fac"], map_r.inputs["Value"])
    nt.links.new(map_r.outputs["Result"], glass_bsdf.inputs["Roughness"])

    nt.links.new(tex_emboss.outputs["Color"], bump.inputs["Height"])
    nt.links.new(bump.outputs["Normal"], glass_bsdf.inputs["Normal"])

    nt.links.new(tex_ink.outputs["Color"], ink_ramp.inputs["Value"])
    nt.links.new(ink_ramp.outputs["Result"], mix_ink.inputs["Fac"])
    nt.links.new(glass_bsdf.outputs["BSDF"], mix_ink.inputs[1])
    nt.links.new(ink_bsdf.outputs["BSDF"], mix_ink.inputs[2])
    nt.links.new(mix_ink.outputs["Shader"], out.inputs["Surface"])
    mats["glass_front"] = mat_front

    # 2. BACK & SIDE CRYSTAL GLASS (With Emboss on Back/Sides, Clear Polished Bevels)
    mat_body = bpy.data.materials.new("Mat_Glass_Body")
    mat_body.use_nodes = True
    ntb = mat_body.node_tree
    ntb.nodes.clear()
    out_b = ntb.nodes.new("ShaderNodeOutputMaterial")
    gb = ntb.nodes.new("ShaderNodeBsdfPrincipled")
    gb.inputs["Base Color"].default_value = (0.992, 0.995, 0.990, 1.0)
    gb.inputs["Roughness"].default_value = 0.022
    gb.inputs["IOR"].default_value = 1.525
    gb.inputs["Transmission Weight"].default_value = 1.0
    gb.inputs["Specular IOR Level"].default_value = 0.55

    tc_b = ntb.nodes.new("ShaderNodeTexCoord")
    te_b = ntb.nodes.new("ShaderNodeTexImage")
    te_b.image = _load_image("glass_emboss_back_height.png", "Non-Color")
    te_b.extension = "EXTEND"
    bump_b = ntb.nodes.new("ShaderNodeBump")
    bump_b.inputs["Strength"].default_value = 0.72
    bump_b.inputs["Distance"].default_value = 0.0016

    ntb.links.new(tc_b.outputs["UV"], te_b.inputs["Vector"])
    ntb.links.new(te_b.outputs["Color"], bump_b.inputs["Height"])
    ntb.links.new(bump_b.outputs["Normal"], gb.inputs["Normal"])
    ntb.links.new(gb.outputs["BSDF"], out_b.inputs["Surface"])
    mats["glass_body"] = mat_body

    # 3. CLEAR POLISHED CRYSTAL GLASS (Heavy Base, Beveled Edges, Inner Cavity)
    mat_clear = bpy.data.materials.new("Mat_Glass_Clear")
    mat_clear.use_nodes = True
    ntc = mat_clear.node_tree
    bsdf_c = ntc.nodes["Principled BSDF"]
    bsdf_c.inputs["Base Color"].default_value = (0.994, 0.996, 0.992, 1.0)
    bsdf_c.inputs["Roughness"].default_value = 0.018
    bsdf_c.inputs["IOR"].default_value = 1.525
    bsdf_c.inputs["Transmission Weight"].default_value = 1.0
    bsdf_c.inputs["Specular IOR Level"].default_value = 0.55
    mats["glass_clear"] = mat_clear

    # 4. FRAGRANCE LIQUID (Pale Champagne-Amber Gold with Volume Absorption)
    mat_liq = bpy.data.materials.new("Mat_Fragrance_Liquid")
    mat_liq.use_nodes = True
    ntl = mat_liq.node_tree
    ntl.nodes.clear()
    out_l = ntl.nodes.new("ShaderNodeOutputMaterial")
    bsdf_l = ntl.nodes.new("ShaderNodeBsdfPrincipled")
    # Sampled from official Wood Sense bottle: translucent pale champagne-amber
    bsdf_l.inputs["Base Color"].default_value = (0.98, 0.91, 0.68, 1.0)
    bsdf_l.inputs["Roughness"].default_value = 0.01
    bsdf_l.inputs["IOR"].default_value = 1.365
    bsdf_l.inputs["Transmission Weight"].default_value = 1.0

    vol_abs = ntl.nodes.new("ShaderNodeVolumeAbsorption")
    vol_abs.inputs["Color"].default_value = (0.95, 0.80, 0.44, 1.0)
    vol_abs.inputs["Density"].default_value = 6.5  # Realistic amber warmth across 36mm bottle depth

    ntl.links.new(bsdf_l.outputs["BSDF"], out_l.inputs["Surface"])
    ntl.links.new(vol_abs.outputs["Volume"], out_l.inputs["Volume"])
    mats["liquid"] = mat_liq

    # 5. POLISHED CHAMPAGNE GOLD CAP (Sculptural Flared Cap)
    mat_cap = bpy.data.materials.new("Mat_Gold_Cap")
    mat_cap.use_nodes = True
    ntm = mat_cap.node_tree
    ntm.nodes.clear()
    out_m = ntm.nodes.new("ShaderNodeOutputMaterial")
    bsdf_m = ntm.nodes.new("ShaderNodeBsdfPrincipled")
    # Sampled champagne gold (#EAD49C linear ~ 0.86, 0.69, 0.36)
    bsdf_m.inputs["Base Color"].default_value = (0.88, 0.71, 0.38, 1.0)
    bsdf_m.inputs["Metallic"].default_value = 1.0
    bsdf_m.inputs["Roughness"].default_value = 0.085
    bsdf_m.inputs["Anisotropic"].default_value = 0.22
    bsdf_m.inputs["Coat Weight"].default_value = 0.12
    bsdf_m.inputs["Coat Roughness"].default_value = 0.03

    # Subtle micro-polish variation
    tc_m = ntm.nodes.new("ShaderNodeTexCoord")
    ns_m = ntm.nodes.new("ShaderNodeTexNoise")
    ns_m.inputs["Scale"].default_value = 120.0
    mr_m = ntm.nodes.new("ShaderNodeMapRange")
    mr_m.inputs["To Min"].default_value = 0.068
    mr_m.inputs["To Max"].default_value = 0.105
    ntm.links.new(tc_m.outputs["Object"], ns_m.inputs["Vector"])
    ntm.links.new(ns_m.outputs["Fac"], mr_m.inputs["Value"])
    ntm.links.new(mr_m.outputs["Result"], bsdf_m.inputs["Roughness"])
    ntm.links.new(bsdf_m.outputs["BSDF"], out_m.inputs["Surface"])
    mats["gold_cap"] = mat_cap

    # 6. NECK COLLAR GOLD WITH ENGRAVED 'LORIS'
    mat_collar = bpy.data.materials.new("Mat_Gold_Collar")
    mat_collar.use_nodes = True
    ntcol = mat_collar.node_tree
    ntcol.nodes.clear()
    out_col = ntcol.nodes.new("ShaderNodeOutputMaterial")
    mix_col = ntcol.nodes.new("ShaderNodeMixShader")

    bsdf_col = ntcol.nodes.new("ShaderNodeBsdfPrincipled")
    bsdf_col.inputs["Base Color"].default_value = (0.88, 0.71, 0.38, 1.0)
    bsdf_col.inputs["Metallic"].default_value = 1.0
    bsdf_col.inputs["Roughness"].default_value = 0.095
    bsdf_col.inputs["Anisotropic"].default_value = 0.35

    dark_engrave = ntcol.nodes.new("ShaderNodeBsdfPrincipled")
    dark_engrave.inputs["Base Color"].default_value = (0.015, 0.010, 0.005, 1.0)
    dark_engrave.inputs["Metallic"].default_value = 0.25
    dark_engrave.inputs["Roughness"].default_value = 0.65

    tc_col = ntcol.nodes.new("ShaderNodeTexCoord")
    tex_col = ntcol.nodes.new("ShaderNodeTexImage")
    tex_col.image = _load_image("collar_loris_mask.png", "Non-Color")
    tex_col.extension = "CLIP"

    bump_col = ntcol.nodes.new("ShaderNodeBump")
    bump_col.invert = True
    bump_col.inputs["Strength"].default_value = 0.45
    bump_col.inputs["Distance"].default_value = 0.0004

    ntcol.links.new(tc_col.outputs["UV"], tex_col.inputs["Vector"])
    ntcol.links.new(tex_col.outputs["Color"], bump_col.inputs["Height"])
    ntcol.links.new(bump_col.outputs["Normal"], bsdf_col.inputs["Normal"])
    ntcol.links.new(tex_col.outputs["Color"], mix_col.inputs["Fac"])
    ntcol.links.new(bsdf_col.outputs["BSDF"], mix_col.inputs[1])
    ntcol.links.new(dark_engrave.outputs["BSDF"], mix_col.inputs[2])
    ntcol.links.new(mix_col.outputs["Shader"], out_col.inputs["Surface"])
    mats["gold_collar"] = mat_collar

    # 7. METALLIC 'WOOD SENSE' PLAQUE (Mix pure satin champagne-gold BSDF with velvety carbon-black Diffuse BSDF for razor-sharp legible WOOD SENSE!)
    mat_plaque = bpy.data.materials.new("Mat_Gold_Plaque")
    mat_plaque.use_nodes = True
    ntp = mat_plaque.node_tree
    ntp.nodes.clear()
    out_p = ntp.nodes.new("ShaderNodeOutputMaterial")
    mix_p = ntp.nodes.new("ShaderNodeMixShader")

    gold_p_bsdf = ntp.nodes.new("ShaderNodeBsdfPrincipled")
    gold_p_bsdf.inputs["Base Color"].default_value = (0.86, 0.70, 0.38, 1.0)
    gold_p_bsdf.inputs["Metallic"].default_value = 1.0
    gold_p_bsdf.inputs["Roughness"].default_value = 0.28  # Satin-brushed gold so specular reflection is creamy, never blown out!
    gold_p_bsdf.inputs["Anisotropic"].default_value = 0.55
    gold_p_bsdf.inputs["Anisotropic Rotation"].default_value = 0.25  # Vertical-spread satin sheen!

    black_p_bsdf = ntp.nodes.new("ShaderNodeBsdfDiffuse")
    black_p_bsdf.inputs["Color"].default_value = (0.0005, 0.0005, 0.0005, 1.0)

    tc_p = ntp.nodes.new("ShaderNodeTexCoord")
    tex_pt = ntp.nodes.new("ShaderNodeTexImage")
    tex_pt.image = _load_image("plaque_text_mask.png", "Non-Color")
    tex_pt.extension = "CLIP"

    pt_ramp = ntp.nodes.new("ShaderNodeMapRange")
    pt_ramp.inputs["From Min"].default_value = 0.15
    pt_ramp.inputs["From Max"].default_value = 0.60

    tex_pb = ntp.nodes.new("ShaderNodeTexImage")
    tex_pb.image = _load_image("plaque_bevel_height.png", "Non-Color")
    tex_pb.extension = "EXTEND"

    bump_p = ntp.nodes.new("ShaderNodeBump")
    bump_p.inputs["Strength"].default_value = 0.22
    bump_p.inputs["Distance"].default_value = 0.0003

    ntp.links.new(tc_p.outputs["UV"], tex_pt.inputs["Vector"])
    ntp.links.new(tc_p.outputs["UV"], tex_pb.inputs["Vector"])
    ntp.links.new(tex_pb.outputs["Color"], bump_p.inputs["Height"])
    ntp.links.new(bump_p.outputs["Normal"], gold_p_bsdf.inputs["Normal"])

    ntp.links.new(tex_pt.outputs["Color"], pt_ramp.inputs["Value"])
    ntp.links.new(pt_ramp.outputs["Result"], mix_p.inputs["Fac"])
    ntp.links.new(gold_p_bsdf.outputs["BSDF"], mix_p.inputs[1])
    ntp.links.new(black_p_bsdf.outputs["BSDF"], mix_p.inputs[2])
    ntp.links.new(mix_p.outputs["Shader"], out_p.inputs["Surface"])
    mats["gold_plaque"] = mat_plaque

    # 8. INTERNAL SPRAY TUBE (Translucent Frosted Polyethylene Dip Tube)
    mat_tube = bpy.data.materials.new("Mat_Spray_Tube")
    mat_tube.use_nodes = True
    bsdf_t = mat_tube.node_tree.nodes["Principled BSDF"]
    bsdf_t.inputs["Base Color"].default_value = (0.96, 0.96, 0.95, 1.0)
    bsdf_t.inputs["Roughness"].default_value = 0.22
    bsdf_t.inputs["IOR"].default_value = 1.49
    bsdf_t.inputs["Transmission Weight"].default_value = 0.88
    mats["spray_tube"] = mat_tube

    # 9. DARK CEDAR & OUD ARCHITECTURAL WOOD (100% Blender procedural 3D dark cedar/oud shader — razor-sharp grain at macro scale!)
    mat_wood = bpy.data.materials.new("Mat_Dark_Cedar_Oud")
    mat_wood.use_nodes = True
    ntw = mat_wood.node_tree
    ntw.nodes.clear()
    out_w = ntw.nodes.new("ShaderNodeOutputMaterial")
    bsdf_w = ntw.nodes.new("ShaderNodeBsdfPrincipled")
    bsdf_w.inputs["Specular IOR Level"].default_value = 0.16

    tc_w = ntw.nodes.new("ShaderNodeTexCoord")
    map_w = ntw.nodes.new("ShaderNodeMapping")
    map_w.inputs["Scale"].default_value = (140.0, 45.0, 22.0)  # True physical meter-to-millimeter wood grain scale!

    wave_rings = ntw.nodes.new("ShaderNodeTexWave")
    wave_rings.wave_type = "BANDS"
    wave_rings.bands_direction = "X"
    wave_rings.wave_profile = "SAW"
    wave_rings.inputs["Scale"].default_value = 3.2
    wave_rings.inputs["Distortion"].default_value = 9.5
    wave_rings.inputs["Detail"].default_value = 8.0
    wave_rings.inputs["Detail Scale"].default_value = 2.2

    # Fine micro wood pores
    noise_pores = ntw.nodes.new("ShaderNodeTexNoise")
    noise_pores.inputs["Scale"].default_value = 12.0
    noise_pores.inputs["Detail"].default_value = 10.0

    mix_grain = ntw.nodes.new("ShaderNodeMix")
    mix_grain.data_type = "FLOAT"
    mix_grain.inputs[0].default_value = 0.22

    ramp_wood = ntw.nodes.new("ShaderNodeValToRGB")
    ramp_wood.color_ramp.elements[0].position = 0.25
    ramp_wood.color_ramp.elements[0].color = (0.003, 0.0018, 0.0012, 1.0)  # Deep charred oud espresso
    e_mid = ramp_wood.color_ramp.elements.new(0.58)
    e_mid.color = (0.014, 0.007, 0.0035, 1.0)  # Rich dark cedar heartwood
    ramp_wood.color_ramp.elements[-1].position = 0.90
    ramp_wood.color_ramp.elements[-1].color = (0.038, 0.019, 0.008, 1.0)  # Warm roasted walnut-cedar vein

    mr_rough = ntw.nodes.new("ShaderNodeMapRange")
    mr_rough.inputs["To Min"].default_value = 0.42
    mr_rough.inputs["To Max"].default_value = 0.78

    bump_w = ntw.nodes.new("ShaderNodeBump")
    bump_w.inputs["Strength"].default_value = 0.85
    bump_w.inputs["Distance"].default_value = 0.0018

    ntw.links.new(tc_w.outputs["Object"], map_w.inputs["Vector"])
    ntw.links.new(map_w.outputs["Vector"], wave_rings.inputs["Vector"])
    ntw.links.new(map_w.outputs["Vector"], noise_pores.inputs["Vector"])
    ntw.links.new(wave_rings.outputs["Fac"], mix_grain.inputs[2])
    ntw.links.new(noise_pores.outputs["Fac"], mix_grain.inputs[3])
    ntw.links.new(mix_grain.outputs[0], ramp_wood.inputs["Fac"])
    ntw.links.new(mix_grain.outputs[0], mr_rough.inputs["Value"])
    ntw.links.new(mix_grain.outputs[0], bump_w.inputs["Height"])

    ntw.links.new(ramp_wood.outputs["Color"], bsdf_w.inputs["Base Color"])
    ntw.links.new(mr_rough.outputs["Result"], bsdf_w.inputs["Roughness"])
    ntw.links.new(bump_w.outputs["Normal"], bsdf_w.inputs["Normal"])
    ntw.links.new(bsdf_w.outputs["BSDF"], out_w.inputs["Surface"])
    mats["dark_wood"] = mat_wood

    # 10. POLISHED OBSIDIAN / REFLECTIVE DARK PEDESTAL TOP INLAY (Satin-polished dark slate/obsidian — soft reflections, zero sharp white softbox rectangles!)
    mat_ped_top = bpy.data.materials.new("Mat_Obsidian_Pedestal")
    mat_ped_top.use_nodes = True
    bsdf_pt = mat_ped_top.node_tree.nodes["Principled BSDF"]
    bsdf_pt.inputs["Base Color"].default_value = (0.002, 0.002, 0.0025, 1.0)
    bsdf_pt.inputs["Metallic"].default_value = 0.0
    bsdf_pt.inputs["Roughness"].default_value = 0.13
    bsdf_pt.inputs["IOR"].default_value = 1.48
    bsdf_pt.inputs["Specular IOR Level"].default_value = 0.28
    mats["obsidian_pedestal"] = mat_ped_top

    # 11. STUDIO FLOOR / DARK MATTE CYCLORAMA
    mat_cyc = bpy.data.materials.new("Mat_Studio_Cyc")
    mat_cyc.use_nodes = True
    bsdf_cyc = mat_cyc.node_tree.nodes["Principled BSDF"]
    bsdf_cyc.inputs["Base Color"].default_value = (0.006, 0.006, 0.007, 1.0)
    bsdf_cyc.inputs["Roughness"].default_value = 0.55
    bsdf_cyc.inputs["Specular IOR Level"].default_value = 0.25
    mats["studio_cyc"] = mat_cyc

    # 12. SCENT NOTE ARTISTIC ACCENTS (Scene 04: Deep authentic dried crimson saffron stigma!)
    mat_saffron = bpy.data.materials.new("Mat_Saffron_Filament")
    mat_saffron.use_nodes = True
    bsdf_saf = mat_saffron.node_tree.nodes["Principled BSDF"]
    bsdf_saf.inputs["Base Color"].default_value = (0.16, 0.004, 0.002, 1.0)
    bsdf_saf.inputs["Roughness"].default_value = 0.62
    bsdf_saf.inputs["Subsurface Weight"].default_value = 0.05
    mats["saffron"] = mat_saffron

    mat_amber_resin = bpy.data.materials.new("Mat_Amber_Resin")
    mat_amber_resin.use_nodes = True
    nt_ar = mat_amber_resin.node_tree
    nt_ar.nodes.clear()
    out_ar = nt_ar.nodes.new("ShaderNodeOutputMaterial")
    bsdf_ar = nt_ar.nodes.new("ShaderNodeBsdfPrincipled")
    bsdf_ar.inputs["Base Color"].default_value = (0.85, 0.42, 0.06, 1.0)
    bsdf_ar.inputs["Roughness"].default_value = 0.08
    bsdf_ar.inputs["IOR"].default_value = 1.54
    bsdf_ar.inputs["Transmission Weight"].default_value = 0.96
    vol_ar = nt_ar.nodes.new("ShaderNodeVolumeAbsorption")
    vol_ar.inputs["Color"].default_value = (0.72, 0.24, 0.02, 1.0)
    vol_ar.inputs["Density"].default_value = 65.0
    nt_ar.links.new(bsdf_ar.outputs["BSDF"], out_ar.inputs["Surface"])
    nt_ar.links.new(vol_ar.outputs["Volume"], out_ar.inputs["Volume"])
    mats["amber_resin"] = mat_amber_resin

    return mats
