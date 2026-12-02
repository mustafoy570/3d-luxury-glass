"""
Studio Environment & Lighting Rig for LORIS NICHE — WOOD SENSE.
Builds:
1. Luxury architectural pedestal:
   - Outer sculpted dark charred cedar & oud cylinder/plinth with beveled brass-gold hairline accent.
   - Mirror-polished dark obsidian top inlay so the crystal base casts authentic reflection (matching official product photography!).
2. Dark studio cyclorama & subtle organic cedar/oud architectural slats in the background (used especially in Scene 04 Wood Sense World).
3. Cinematographer's 5-Light Perfume Studio Rig:
   - Key Softbox Strip Light (tall vertical strip light for crisp champagne-gold & crystal edge highlights)
   - Rim / Backlight Amber-Gold Glow (illuminating the pale amber fragrance liquid from behind through the embossed glass!)
   - Left Cool-Warm Fill Strip (sculpting the symmetrical cap horns and bevels)
   - Overhead Top Specular Card (defining the concave saddle of the sculptural gold cap!)
   - Pedestal Grazing Accent Light (revealing natural dark cedar & oud wood grain)
"""

import math
import bpy
import bmesh


def build_studio_environment(mats):
    env_root = bpy.data.objects.new("Env_Root", None)
    bpy.context.collection.objects.link(env_root)

    # 1. Luxury Pedestal (Top surface at Z = 0.0000 so bottle rests physically on it!)
    # Outer dark cedar & oud architectural monolith cylinder
    bpy.ops.mesh.primitive_cylinder_add(
        vertices=96,
        radius=0.115,
        depth=0.16,
        location=(0.0, 0.0, -0.0802),
    )
    ped_wood = bpy.context.active_object
    ped_wood.name = "Pedestal_Dark_Cedar"
    bpy.ops.object.mode_set(mode="EDIT")
    bpy.ops.uv.cube_project(cube_size=0.16)
    bpy.ops.object.mode_set(mode="OBJECT")
    bpy.ops.object.modifier_add(type="BEVEL")
    ped_wood.modifiers["Bevel"].width = 0.0025
    ped_wood.modifiers["Bevel"].segments = 3
    for p in ped_wood.data.polygons:
        p.use_smooth = True
    ped_wood.data.materials.append(mats["dark_wood"])
    ped_wood.parent = env_root

    # Thin champagne-gold hairline trim ring inset around pedestal top
    bpy.ops.mesh.primitive_torus_add(
        major_radius=0.102,
        minor_radius=0.0007,
        major_segments=96,
        minor_segments=16,
        location=(0.0, 0.0, -0.0002),
    )
    ped_ring = bpy.context.active_object
    ped_ring.name = "Pedestal_Gold_Trim"
    for p in ped_ring.data.polygons:
        p.use_smooth = True
    ped_ring.data.materials.append(mats["gold_cap"])
    ped_ring.parent = env_root

    # Mirror-polished dark obsidian top inlay (Z = 0.0000) for crisp luxury bottle reflection
    bpy.ops.mesh.primitive_cylinder_add(
        vertices=96,
        radius=0.1015,
        depth=0.004,
        location=(0.0, 0.0, -0.0020),
    )
    ped_top = bpy.context.active_object
    ped_top.name = "Pedestal_Obsidian_Inlay"
    for p in ped_top.data.polygons:
        p.use_smooth = True
    ped_top.data.materials.append(mats["obsidian_pedestal"])
    ped_top.parent = env_root

    # 2. Studio Floor & Curved Dark Charcoal Cyclorama
    bpy.ops.mesh.primitive_plane_add(size=4.0, location=(0.0, 0.0, -0.16))
    floor = bpy.context.active_object
    floor.name = "Studio_Floor"
    floor.data.materials.append(mats["studio_cyc"])
    floor.parent = env_root

    # 3. Scene 04 "Wood Sense World" Sculptural Oud & Cedar Architectural Installation
    # (Kept hidden by default in pure bottle shots or subtly blurred in background; brought forward in Scene 04!)
    wood_world_root = bpy.data.objects.new("Wood_World_Set", None)
    wood_world_root.parent = env_root
    bpy.context.collection.objects.link(wood_world_root)

    # Sculpted dark cedar & oud monolith slabs arranged in an architectural radial rhythm
    slab_specs = [
        ((-0.092, 0.20, 0.08), (0.032, 0.014, 0.26), (0.0, 0.04, 0.42)),
        (( 0.096, 0.22, 0.09), (0.034, 0.015, 0.28), (0.0, -0.04, -0.44)),
        ((-0.038, 0.28, 0.11), (0.048, 0.016, 0.34), (0.0, 0.0, 0.22)),
        (( 0.045, 0.25, 0.06), (0.030, 0.012, 0.22), (0.0, -0.03, -0.32)),
    ]
    slabs = []
    for idx, (loc, scale, rot) in enumerate(slab_specs):
        bpy.ops.mesh.primitive_cube_add(size=1.0, location=loc, rotation=rot)
        sl = bpy.context.active_object
        sl.name = f"Wood_Monolith_{idx}"
        sl.scale = scale
        bpy.ops.object.transform_apply(scale=True)
        bpy.ops.object.mode_set(mode="EDIT")
        bpy.ops.uv.cube_project(cube_size=0.14)
        bpy.ops.object.mode_set(mode="OBJECT")
        bpy.ops.object.modifier_add(type="BEVEL")
        sl.modifiers["Bevel"].width = 0.0018
        sl.modifiers["Bevel"].segments = 3
        for p in sl.data.polygons:
            p.use_smooth = True
        sl.data.materials.append(mats["dark_wood"])
        sl.parent = wood_world_root
        slabs.append(sl)

    # Foreground sculpted charred cedar & oud architectural block for Scene 04 macro pass
    # Subdivide into a 96x64 grid and displace vertices physically along Z & Y with organic wood-bark / split-heartwood ridges!
    bm_m = bmesh.new()
    bmesh.ops.create_grid(bm_m, x_segments=96, y_segments=64, size=1.0)
    # Extrude downward to give solid slab thickness
    top_faces = list(bm_m.faces)
    ret = bmesh.ops.extrude_face_region(bm_m, geom=top_faces)
    ext_verts = [e for e in ret["geom"] if isinstance(e, bmesh.types.BMVert)]
    for v in bm_m.verts:
        # Scale to 110mm x 60mm horizontal footprint
        v.co.x *= 0.055
        v.co.y *= 0.030
    for v in ext_verts:
        # Sculpted split cedar & oud ridges on top face!
        ux = v.co.x * 160.0
        uy = v.co.y * 55.0
        ridge = (
            0.0022 * math.sin(ux * 1.4 + 0.8 * math.sin(uy * 0.9))
            + 0.0011 * math.sin(ux * 3.7 + 1.2 * math.cos(uy * 1.7))
            + 0.0005 * math.cos(ux * 8.3 + uy * 2.5)
        )
        v.co.z = 0.022 + ridge
    bmesh.ops.recalc_face_normals(bm_m, faces=bm_m.faces)
    mesh_m = bpy.data.meshes.new("Macro_Cedar_Slab_Mesh")
    bm_m.to_mesh(mesh_m)
    bm_m.free()
    for p in mesh_m.polygons:
        p.use_smooth = True
    macro_plank = bpy.data.objects.new("Scene04_Macro_Cedar_Slab", mesh_m)
    macro_plank.location = (-0.006, -0.075, 0.0)
    macro_plank.rotation_euler = (0.14, 0.04, 0.28)
    macro_plank.data.materials.append(mats["dark_wood"])
    macro_plank.parent = wood_world_root
    bpy.context.collection.objects.link(macro_plank)

    # Faceted Raw Amber-Oud Resin Crystal & 3 Delicate Saffron Filaments resting on the cedar block!
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=1, radius=0.0095, location=(0.008, -0.072, 0.031))
    amber_drop = bpy.context.active_object
    amber_drop.name = "Scene04_Amber_Oud_Resin"
    amber_drop.scale = (1.25, 0.85, 0.72)
    # Keep faceted crystal faces crisp with subtle edge bevel!
    bpy.ops.object.modifier_add(type="BEVEL")
    amber_drop.modifiers["Bevel"].width = 0.0008
    amber_drop.modifiers["Bevel"].segments = 2
    for p in amber_drop.data.polygons:
        p.use_smooth = False
    amber_drop.data.materials.append(mats["amber_resin"])
    amber_drop.parent = wood_world_root

    for s_i, (sx, sy, sz, srot) in enumerate([
        (-0.012, -0.075, 0.0235, 0.25),
        (-0.006, -0.071, 0.0240, -0.18),
        (-0.018, -0.080, 0.0232, 0.52),
    ]):
        c_data = bpy.data.curves.new(f"SaffronThread_{s_i}", type="CURVE")
        c_data.dimensions = "3D"
        c_data.bevel_depth = 0.00034
        c_data.bevel_resolution = 5
        sp = c_data.splines.new("BEZIER")
        sp.bezier_points.add(1)
        sp.bezier_points[0].co = (sx - 0.013, sy - 0.004, sz)
        sp.bezier_points[0].handle_right = (sx - 0.003, sy + 0.002, sz + 0.0022)
        sp.bezier_points[1].co = (sx + 0.014, sy + 0.005, sz + 0.0008)
        sp.bezier_points[1].handle_left = (sx + 0.004, sy - 0.001, sz + 0.0018)
        saf_obj = bpy.data.objects.new(f"Scene04_Saffron_{s_i}", c_data)
        saf_obj.rotation_euler = (0, 0, srot)
        saf_obj.data.materials.append(mats["saffron"])
        saf_obj.parent = wood_world_root
        bpy.context.collection.objects.link(saf_obj)

    # Hide Scene 04 foreground elements by default (controlled deterministically per frame!)
    macro_plank.hide_render = True
    amber_drop.hide_render = True
    for ch in wood_world_root.children:
        if ch.name.startswith("Scene04_Saffron"):
            ch.hide_render = True

    return env_root, {
        "ped_wood": ped_wood,
        "ped_top": ped_top,
        "ped_ring": ped_ring,
        "wood_world_root": wood_world_root,
        "macro_plank": macro_plank,
        "amber_drop": amber_drop,
        "slabs": slabs,
    }


def setup_studio_lighting():
    """
    Sets up dark luxury World shader + 5 precision studio area lights with Track-To targets
    so light sweeps can be animated smoothly and deterministically across frames.
    """
    scene = bpy.context.scene
    world = scene.world
    if not world:
        world = bpy.data.worlds.new("StudioWorld")
        scene.world = world
    world.use_nodes = True
    wn = world.node_tree.nodes
    wl = world.node_tree.links
    wn.clear()

    w_out = wn.new("ShaderNodeOutputWorld")
    w_bg = wn.new("ShaderNodeBackground")
    # Rich near-black charcoal studio environment (#050506) with subtle vertical gradient for realistic metal reflections!
    tc = wn.new("ShaderNodeTexCoord")
    sep = wn.new("ShaderNodeSeparateXYZ")
    ramp = wn.new("ShaderNodeValToRGB")
    ramp.color_ramp.elements[0].position = 0.0
    ramp.color_ramp.elements[0].color = (0.003, 0.003, 0.004, 1.0)
    ramp.color_ramp.elements[1].position = 1.0
    ramp.color_ramp.elements[1].color = (0.018, 0.014, 0.010, 1.0)
    w_bg.inputs["Strength"].default_value = 0.65

    wl.new(tc.outputs["Generated"], sep.inputs["Vector"])
    wl.new(sep.outputs["Z"], ramp.inputs["Fac"])
    wl.new(ramp.outputs["Color"], w_bg.inputs["Color"])
    wl.new(w_bg.outputs["Background"], w_out.inputs["Surface"])

    lights_root = bpy.data.objects.new("Lights_Root", None)
    bpy.context.collection.objects.link(lights_root)

    target = bpy.data.objects.new("Light_Target", None)
    target.location = (0.0, 0.0, 0.082)
    target.parent = lights_root
    bpy.context.collection.objects.link(target)

    def make_area_light(name, loc, size_x, size_y, energy, color, spread_deg=85, track=True):
        ldata = bpy.data.lights.new(name=name, type="AREA")
        ldata.shape = "RECTANGLE"
        ldata.size = size_x
        ldata.size_y = size_y
        ldata.energy = energy
        ldata.color = color
        ldata.spread = math.radians(spread_deg)
        lobj = bpy.data.objects.new(name, ldata)
        lobj.location = loc
        if name == "Back_Amber_Core":
            lobj.visible_camera = False
            lobj.visible_transmission = True
            lobj.visible_glossy = True
            lobj.visible_diffuse = True
        else:
            lobj.visible_camera = False  # Never show bright white softbox rectangles directly in camera background!
        lobj.parent = lights_root
        bpy.context.collection.objects.link(lobj)
        if track:
            con = lobj.constraints.new(type="TRACK_TO")
            con.target = target
            con.track_axis = "TRACK_NEGATIVE_Z"
            con.up_axis = "UP_Y"
        return lobj

    # 1. Right Key Tall Strip Softbox (Positioned at 52 deg studio side-front so crystal bevels & gold cap wings gleam while front plaque stays glare-free!)
    key_right = make_area_light(
        "Key_Strip_Right",
        loc=(0.38, -0.22, 0.16),
        size_x=0.09,
        size_y=0.40,
        energy=6.5,
        color=(1.0, 0.94, 0.84),
        spread_deg=65,
    )

    # 2. Left Fill Tall Strip Softbox (Balanced symmetrical edge highlight on left crystal bevel & cap horn)
    fill_left = make_area_light(
        "Fill_Strip_Left",
        loc=(-0.38, -0.22, 0.14),
        size_x=0.08,
        size_y=0.38,
        energy=4.8,
        color=(0.98, 0.95, 0.90),
        spread_deg=68,
    )

    # 3. Warm Amber Backlight / Core Glow (Placed behind the bottle +Y to illuminate the amber fragrance & glass emboss!)
    back_amber = make_area_light(
        "Back_Amber_Core",
        loc=(0.0, 0.28, 0.066),
        size_x=0.095,
        size_y=0.145,
        energy=4.8,
        color=(1.0, 0.82, 0.48),
        spread_deg=55,
    )

    # 4. Overhead Cap Crown Specular Softbox (Defines the concave saddle top of the gold cap & top shoulder bevel)
    top_crown = make_area_light(
        "Top_Crown_Light",
        loc=(0.0, -0.10, 0.38),
        size_x=0.24,
        size_y=0.14,
        energy=4.8,
        color=(1.0, 0.93, 0.80),
        spread_deg=75,
    )

    # 5. Sweeping Specular Hero Light (Grazing side-top accent so flat front plaque never gets direct glare!)
    sweep_front = make_area_light(
        "Front_Sweep_Light",
        loc=(-0.34, -0.16, 0.24),
        size_x=0.06,
        size_y=0.28,
        energy=2.6,
        color=(1.0, 0.93, 0.82),
        spread_deg=48,
    )

    return {
        "root": lights_root,
        "target": target,
        "key_right": key_right,
        "fill_left": fill_left,
        "back_amber": back_amber,
        "top_crown": top_crown,
        "sweep_front": sweep_front,
    }
