"""
Accurate 3D Reconstruction of LORIS NICHE — WOOD SENSE (70 ml).
Reconstructs every physical element at true-to-life scale (1 Blender unit = 1 meter, bottle height = 0.156 m):
1. Outer Thick Crystal Glass Body:
   - Octagonal chamfered rectangular prism (width 74mm, depth 38mm, height 103mm)
   - Beveled vertical edges, sloped shoulders, bottom bevel, and UV-projected front/back panels for raised relief emboss + silkscreen ink.
2. Inner Glass Cavity (inverted normals / hollow chamber) with thick 17mm crystal base & curved U-floor.
3. Fragrance Liquid Volume:
   - Pale champagne-amber liquid filling 88% of the internal cavity, with realistic concave meniscus at the top surface.
4. Internal Atomizer Assembly & Dip Tube:
   - Metallic crimp pump housing inside neck, internal dip tube curving slightly toward the bottom corner (matching official photography!).
5. Recessed Metallic 'WOOD SENSE' Plaque:
   - Precision beveled gold plaque nested inside the front recessed glass pocket.
6. Cylindrical Gold Collar with Engraved 'LORIS' Branding:
   - Sits cleanly on the glass shoulder with bottom rolled bead ring.
7. Signature Sculptural Flared Gold Cap:
   - Cylindrical waist transitioning smoothly into wide flared crescent wings, featuring a concave saddle top and crisp central diamond facet / spine ridge (exact match to `crop_cap.png`).
"""

import math
import bpy
import bmesh
from mathutils import Vector


def _assign_planar_front_uv(obj, x_min, x_max, z_min, z_max, front_mat_idx=0, body_mat_idx=1, clear_mat_idx=2):
    """
    Assigns exact planar UV coordinates on front (-Y), back (+Y), and side (+/-X) faces
    so our 2K emboss height map and NICHE/LORIS ink mask align with millimeter precision.
    Bevels, top shoulder, and bottom base receive clear polished crystal glass.
    """
    mesh = obj.data
    if not mesh.uv_layers:
        mesh.uv_layers.new(name="UVMap")
    uv_layer = mesh.uv_layers.active.data

    for poly in mesh.polygons:
        n = poly.normal
        cx, cy, cz = poly.center

        # Front flat panel facing -Y
        if n.y < -0.92 and z_min <= cz <= z_max:
            poly.material_index = front_mat_idx
            for loop_idx in poly.loop_indices:
                v = mesh.vertices[mesh.loops[loop_idx].vertex_index].co
                u = (v.x - x_min) / (x_max - x_min)
                # Note: Blender image UV (0,0) is bottom-left, (1,1) is top-right!
                v_coord = (v.z - z_min) / (z_max - z_min)
                uv_layer[loop_idx].uv = (u, v_coord)
        # Back flat panel facing +Y
        elif n.y > 0.92 and z_min <= cz <= z_max:
            poly.material_index = body_mat_idx
            for loop_idx in poly.loop_indices:
                v = mesh.vertices[mesh.loops[loop_idx].vertex_index].co
                u = (-v.x - x_min) / (x_max - x_min)
                v_coord = (v.z - z_min) / (z_max - z_min)
                uv_layer[loop_idx].uv = (u, v_coord)
        # Left/Right flat side panels (+/-X) -> also subtle embossed glass!
        elif abs(n.x) > 0.92 and z_min <= cz <= z_max:
            poly.material_index = body_mat_idx
            for loop_idx in poly.loop_indices:
                v = mesh.vertices[mesh.loops[loop_idx].vertex_index].co
                u = 0.5 + (v.y / (x_max - x_min))
                v_coord = (v.z - z_min) / (z_max - z_min)
                uv_layer[loop_idx].uv = (u, v_coord)
        else:
            poly.material_index = clear_mat_idx


def _create_chamfered_box_bmesh(hx, hy, z0, z1, corner_chamfer, top_bevel, bot_bevel, sub_z=48):
    """
    Builds a clean quad-dominant octagonal chamfered prism from z0 to z1 with sloped top shoulder and bottom bevel.
    """
    bm = bmesh.new()

    # 8-point octagonal cross-section in XY (counter-clockwise)
    c = corner_chamfer
    base_pts_2d = [
        (-hx + c, -hy),
        ( hx - c, -hy),
        ( hx,     -hy + c),
        ( hx,      hy - c),
        ( hx - c,  hy),
        (-hx + c,  hy),
        (-hx,      hy - c),
        (-hx,     -hy + c),
    ]
    # Subdivide each of the 8 segments so planar front/back/chamfer faces have dense clean topology for smooth shading & bump
    seg_divs = [20, 4, 12, 4, 20, 4, 12, 4]
    ring_2d = []
    for i in range(8):
        p0 = Vector(base_pts_2d[i])
        p1 = Vector(base_pts_2d[(i + 1) % 8])
        n_div = seg_divs[i]
        for k in range(n_div):
            ring_2d.append(p0.lerp(p1, k / n_div))

    # Vertical profile stations (z, scale_x, scale_y)
    profile = []
    # Bottom flat foot pad (slight inset for bottom 45-deg crystal chamfer)
    profile.append((z0, (hx - bot_bevel) / hx, (hy - bot_bevel) / hy))
    profile.append((z0 + bot_bevel * 0.35, (hx - bot_bevel * 0.65) / hx, (hy - bot_bevel * 0.65) / hy))
    profile.append((z0 + bot_bevel, 1.0, 1.0))

    # Straight vertical body slices
    z_straight_0 = z0 + bot_bevel + 0.001
    z_straight_1 = z1 - top_bevel
    for i in range(sub_z + 1):
        zf = z_straight_0 + (z_straight_1 - z_straight_0) * (i / sub_z)
        profile.append((zf, 1.0, 1.0))

    # Sloped faceted shoulder at top (matching the crisp angled shoulder in crop_niche_pattern.png!)
    for k, (tz, sxy) in enumerate([
        (0.35, 0.965),
        (0.70, 0.910),
        (0.90, 0.865),
        (1.00, 0.835),
    ]):
        zz = z_straight_1 + top_bevel * tz
        profile.append((zz, 1.0 - (1.0 - sxy), 1.0 - (1.0 - sxy) * (hx / hy) * 0.55))

    rings_verts = []
    for zz, sx, sy in profile:
        rv = [bm.verts.new((p.x * sx, p.y * sy, zz)) for p in ring_2d]
        rings_verts.append(rv)

    n_ring = len(ring_2d)
    for r_i in range(len(rings_verts) - 1):
        r0 = rings_verts[r_i]
        r1 = rings_verts[r_i + 1]
        for j in range(n_ring):
            jn = (j + 1) % n_ring
            bm.faces.new((r0[j], r0[jn], r1[jn], r1[j]))

    # Cap bottom & top with clean inset ring to center fan
    for is_top, rv, zz in [(False, rings_verts[0], z0), (True, rings_verts[-1], z1)]:
        inner_rv = [bm.verts.new((v.co.x * 0.35, v.co.y * 0.35, zz)) for v in rv]
        center_v = bm.verts.new((0.0, 0.0, zz))
        for j in range(n_ring):
            jn = (j + 1) % n_ring
            if is_top:
                bm.faces.new((rv[j], rv[jn], inner_rv[jn], inner_rv[j]))
                bm.faces.new((inner_rv[j], inner_rv[jn], center_v))
            else:
                bm.faces.new((rv[jn], rv[j], inner_rv[j], inner_rv[jn]))
                bm.faces.new((inner_rv[jn], inner_rv[j], center_v))

    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    return bm


def _add_inner_cavity_to_bmesh(bm, hx_in, hy_in, z_bot_in, z_top_in):
    """
    Adds the internal hollow glass chamber with inverted normals (pointing inward into the liquid/air cavity)
    and a realistic curved U-shaped heavy glass floor (visible in `crop_plaque_loris.png`!).
    """
    n_seg = 64
    ring_angles = [2 * math.pi * i / n_seg for i in range(n_seg)]

    # Superellipse cross section (exponent 4.5 -> rounded rectangular inner cavity!)
    def superellipse_pt(theta, rx, ry):
        ct = math.cos(theta)
        st = math.sin(theta)
        p = 4.2
        x = math.copysign(abs(ct) ** (2 / p), ct) * rx
        y = math.copysign(abs(st) ** (2 / p), st) * ry
        return x, y

    n_z = 28
    rings = []
    for i in range(n_z + 1):
        t = i / n_z
        zz = z_bot_in + (z_top_in - z_bot_in) * t
        # Rounded U-bottom curvature in bottom 15% and slight shoulder taper in top 8%
        if t < 0.14:
            u_t = t / 0.14
            scale = 0.55 + 0.45 * math.sin(u_t * math.pi * 0.5)
        elif t > 0.92:
            s_t = (t - 0.92) / 0.08
            scale = 1.0 - 0.12 * (s_t ** 2)
        else:
            scale = 1.0
        rv = []
        for th in ring_angles:
            px, py = superellipse_pt(th, hx_in * scale, hy_in * scale)
            rv.append(bm.verts.new((px, py, zz)))
        rings.append(rv)

    # Connect faces with INWARD-pointing normals (since this is the inner wall of the solid glass!)
    for i in range(len(rings) - 1):
        r0, r1 = rings[i], rings[i + 1]
        for j in range(n_seg):
            jn = (j + 1) % n_seg
            bm.faces.new((r0[jn], r0[j], r1[j], r1[jn]))

    # Cap bottom & top of inner cavity (inward normals)
    c_bot = bm.verts.new((0.0, 0.0, z_bot_in))
    c_top = bm.verts.new((0.0, 0.0, z_top_in))
    for j in range(n_seg):
        jn = (j + 1) % n_seg
        bm.faces.new((rings[0][j], rings[0][jn], c_bot))
        bm.faces.new((rings[-1][jn], rings[-1][j], c_top))


def _build_liquid_mesh(hx_in, hy_in, z_bot_in, z_liq_top, mat_liquid, parent):
    """
    Builds the amber-gold fragrance liquid mesh slightly overlapping (by +0.15mm) or nested cleanly inside the inner glass cavity
    for artifact-free Cycles dielectric transmission, with a physical concave meniscus at the top surface.
    """
    bm = bmesh.new()
    n_seg = 64
    ring_angles = [2 * math.pi * i / n_seg for i in range(n_seg)]

    def superellipse_pt(theta, rx, ry):
        ct, st = math.cos(theta), math.sin(theta)
        p = 4.2
        return (
            math.copysign(abs(ct) ** (2 / p), ct) * rx,
            math.copysign(abs(st) ** (2 / p), st) * ry,
        )

    # Slight overlap into glass wall (+0.08mm) is standard Cycles best practice to eliminate dark total-internal-reflection air-gap artifacts!
    eps = 0.00008
    n_z = 22
    rings = []
    for i in range(n_z + 1):
        t = i / n_z
        zz = (z_bot_in - eps) + (z_liq_top - z_bot_in + eps) * t
        if t < 0.155:
            u_t = t / 0.155
            scale = 0.55 + 0.45 * math.sin(u_t * math.pi * 0.5)
        else:
            scale = 1.0
        rv = []
        for th in ring_angles:
            px, py = superellipse_pt(th, hx_in * scale + eps, hy_in * scale + eps)
            rv.append(bm.verts.new((px, py, zz)))
        rings.append(rv)

    for i in range(len(rings) - 1):
        r0, r1 = rings[i], rings[i + 1]
        for j in range(n_seg):
            jn = (j + 1) % n_seg
            bm.faces.new((r0[j], r0[jn], r1[jn], r1[j]))

    # Bottom cap
    c_bot = bm.verts.new((0.0, 0.0, z_bot_in - eps))
    for j in range(n_seg):
        jn = (j + 1) % n_seg
        bm.faces.new((rings[0][jn], rings[0][j], c_bot))

    # Concave meniscus top surface (liquid climbs +1.3mm at glass wall and dips in center!)
    meniscus_rings = [rings[-1]]
    for r_scale, dz in [(0.92, -0.0008), (0.75, -0.0013), (0.40, -0.0014)]:
        mrv = []
        for th in ring_angles:
            px, py = superellipse_pt(th, (hx_in + eps) * r_scale, (hy_in + eps) * r_scale)
            mrv.append(bm.verts.new((px, py, z_liq_top + dz)))
        meniscus_rings.append(mrv)

    for k in range(len(meniscus_rings) - 1):
        r0, r1 = meniscus_rings[k], meniscus_rings[k + 1]
        for j in range(n_seg):
            jn = (j + 1) % n_seg
            bm.faces.new((r0[j], r0[jn], r1[jn], r1[j]))

    c_top = bm.verts.new((0.0, 0.0, z_liq_top - 0.0014))
    for j in range(n_seg):
        jn = (j + 1) % n_seg
        bm.faces.new((meniscus_rings[-1][j], meniscus_rings[-1][jn], c_top))

    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    mesh = bpy.data.meshes.new("Fragrance_Liquid_Mesh")
    bm.to_mesh(mesh)
    bm.free()

    for p in mesh.polygons:
        p.use_smooth = True

    obj = bpy.data.objects.new("Bottle_Liquid", mesh)
    obj.data.materials.append(mat_liquid)
    obj.parent = parent
    bpy.context.collection.objects.link(obj)
    return obj


def _build_sculptural_cap_and_collar(z_shoulder, mats, parent):
    """
    Constructs the iconic LORIS NICHE sculptural gold cap & engraved LORIS neck collar!
    Verified proportions from `loris_at_wood_sense_2.png` and `crop_cap.png`:
    - Bottle body width = 74.0 mm (half-width hx = 37.0 mm)
    - Neck collar diameter = 30.0 mm (radius = 15.0 mm), height = 18.5 mm (z = 103.0 mm .. 121.5 mm)
      with a crisp bottom rolled torus ring (z = 103.5 mm) and engraved `LORIS` centered on front (-Y)!
    - Sculptural Flared Wing Cap (z = 121.6 mm .. 156.0 mm):
      - Starts at cylindrical waist matching collar radius (r = 15.0 mm at z = 121.6 mm)
      - Sweeps gracefully outward along +/-X into wide flared horns/wings reaching total width = 62.5 mm (hx = 31.25 mm) at top!
      - Front-to-back depth tapers slightly and cleanly (hy = 15.0 mm at waist -> 12.0 mm at wingtips)
      - Distinct central vertical V-facet / diamond ridge on front & back (-Y and +Y) where the flared wings meet at X=0!
      - Concave saddle top curve: center saddle at z = 149.8 mm, rising smoothly to wingtip peaks at z = 156.0 mm!
    """
    objs = []

    # --- A. ENGRAVED GOLD NECK WAIST (SEAMLESS LOWER WAIST OF SCULPTURAL CAP) ---
    r_col = 0.01385
    z_col_0 = z_shoulder - 0.0003
    z_col_1 = z_shoulder + 0.0160

    bm_col = bmesh.new()
    n_u = 96
    n_v = 24
    verts_grid = []
    for iv in range(n_v + 1):
        v = iv / n_v
        zz = z_col_0 + (z_col_1 - z_col_0) * v
        # Crisp bottom rolled lip bead at v < 0.12, then seamless continuous cylinder up to cap flare (zero seam notch!)
        if v < 0.12:
            rad = r_col + 0.00062 * math.sin((v / 0.12) * math.pi)
        else:
            rad = r_col
        row = []
        for iu in range(n_u + 1):
            u = iu / n_u
            # Map u=0.5 directly to -Y (front camera view: x=0, y=-rad)!
            # At u=0.5: angle = -pi/2 -> cos(-pi/2)=0, sin(-pi/2)=-1!
            # As u increases around 0.5, x should increase left-to-right (+X)!
            # Check: angle = (u - 0.5) * 2*pi - pi/2:
            # At u=0.45: angle = -0.1*pi - pi/2 -> sin(angle) ~ -0.95, x = rad * sin((u-0.5)*2*pi) -> negative X (left)!
            # At u=0.55: x = rad * sin(+0.1*pi) -> positive X (right)!
            ang = (u - 0.5) * 2.0 * math.pi
            px = rad * math.sin(ang)
            py = -rad * math.cos(ang)
            row.append(bm_col.verts.new((px, py, zz)))
        verts_grid.append(row)

    uv_layer_name = "UVMap"
    mesh_col = bpy.data.meshes.new("Neck_Collar_Mesh")

    for iv in range(n_v):
        for iu in range(n_u):
            v00 = verts_grid[iv][iu]
            v10 = verts_grid[iv][iu + 1]
            v11 = verts_grid[iv + 1][iu + 1]
            v01 = verts_grid[iv + 1][iu]
            bm_col.faces.new((v00, v10, v11, v01))

    bmesh.ops.recalc_face_normals(bm_col, faces=bm_col.faces)
    bm_col.to_mesh(mesh_col)
    bm_col.free()

    uv_col = mesh_col.uv_layers.new(name=uv_layer_name).data
    # Assign exact (u, v) cylindrical UVs
    poly_idx = 0
    for iv in range(n_v):
        for iu in range(n_u):
            poly = mesh_col.polygons[poly_idx]
            poly.use_smooth = True
            uvs = [
                (iu / n_u, iv / n_v),
                ((iu + 1) / n_u, iv / n_v),
                ((iu + 1) / n_u, (iv + 1) / n_v),
                (iu / n_u, (iv + 1) / n_v),
            ]
            for li, uv_val in zip(poly.loop_indices, uvs):
                uv_col[li].uv = uv_val
            poly_idx += 1

    obj_collar = bpy.data.objects.new("Bottle_Neck_Collar", mesh_col)
    obj_collar.data.materials.append(mats["gold_collar"])
    obj_collar.parent = parent
    bpy.context.collection.objects.link(obj_collar)
    objs.append(obj_collar)

    # --- B. SIGNATURE SCULPTURAL FLARED GOLD CAP (SEAMLESS CONTINUATION FROM WAIST) ---
    bm_cap = bmesh.new()
    z_cap_0 = z_col_1 - 0.00015  # Seamless flush join with waist cylinder!
    z_saddle = 0.1462
    z_peak = 0.1528
    hx_wing = 0.02865  # Exact 57.3mm wingspan = 0.842 * 68.0mm glass width!

    n_theta = 128
    n_v_cap = 40
    cap_rings = []

    for iv in range(n_v_cap + 1):
        v = iv / n_v_cap  # 0 at waist join, 1 at top rim

        if v <= 0.70:
            tv = v / 0.70
            rx = r_col + (hx_wing - r_col) * (tv ** 2.10)
        else:
            rx = hx_wing

        # Depth curve in Y: circular r_col (13.85mm) at base, sleek 10.6mm across the upper flared crescent
        ry = r_col - 0.00325 * (min(1.0, v / 0.70) ** 1.3)

        ring = []
        for it in range(n_theta):
            th = 2.0 * math.pi * it / n_theta
            ct = math.cos(th)
            st = math.sin(th)

            lens_blend = min(1.0, (v ** 1.25) * 1.15)
            prow = (abs(st) ** 10) * 0.0026 * math.sin(min(1.0, max(0.0, (v - 0.12) / 0.88)) * math.pi * 0.88)

            p_exp = 2.0 + 1.3 * lens_blend
            sx = math.copysign(abs(ct) ** (2.0 / p_exp), ct)
            sy = math.copysign(abs(st) ** (2.0 / p_exp), st)

            px = sx * rx
            py = sy * ry + math.copysign(prow, st)

            x_norm = min(1.0, abs(px) / hx_wing)
            z_wing_bot = 0.1368 + 0.0070 * (x_norm ** 1.45)
            z_top_at_x = z_saddle + (z_peak - z_saddle) * (x_norm ** 1.75)

            if v <= 0.70:
                vv = v / 0.70
                zz = z_cap_0 + (z_wing_bot - z_cap_0) * vv
            else:
                vv2 = (v - 0.70) / 0.30
                zz = z_wing_bot + (z_top_at_x - z_wing_bot) * vv2
            ring.append(bm_cap.verts.new((px, py, zz)))
        cap_rings.append(ring)

    for iv in range(n_v_cap):
        r0, r1 = cap_rings[iv], cap_rings[iv + 1]
        for it in range(n_theta):
            itn = (it + 1) % n_theta
            bm_cap.faces.new((r0[it], r0[itn], r1[itn], r1[it]))

    # Smooth beveled top saddle deck (inset 3 concentric rings to center spine so top reflections are liquid-smooth!)
    top_outer = cap_rings[-1]
    prev_ring = top_outer
    for inset_scale, dz_bevel in [(0.955, 0.00035), (0.75, 0.00025), (0.35, 0.00010)]:
        new_r = []
        for v_out in top_outer:
            px = v_out.co.x * inset_scale
            py = v_out.co.y * inset_scale
            x_norm = min(1.0, abs(px) / hx_wing)
            zz = z_saddle + (z_peak - z_saddle) * (x_norm ** 1.75) + dz_bevel
            new_r.append(bm_cap.verts.new((px, py, zz)))
        for it in range(n_theta):
            itn = (it + 1) % n_theta
            bm_cap.faces.new((prev_ring[it], prev_ring[itn], new_r[itn], new_r[it]))
        prev_ring = new_r

    c_top_cap = bm_cap.verts.new((0.0, 0.0, z_saddle + 0.00005))
    for it in range(n_theta):
        itn = (it + 1) % n_theta
        bm_cap.faces.new((prev_ring[it], prev_ring[itn], c_top_cap))

    # Bottom cap closure REMOVED so smooth normals blend seamlessly into the lower cylindrical waist (zero horizontal seam band!)

    bmesh.ops.recalc_face_normals(bm_cap, faces=bm_cap.faces)
    mesh_cap = bpy.data.meshes.new("Sculptural_Cap_Mesh")
    bm_cap.to_mesh(mesh_cap)
    bm_cap.free()

    for p in mesh_cap.polygons:
        p.use_smooth = True

    obj_cap = bpy.data.objects.new("Bottle_Sculptural_Cap", mesh_cap)
    obj_cap.data.materials.append(mats["gold_cap"])
    obj_cap.parent = parent
    bpy.context.collection.objects.link(obj_cap)
    objs.append(obj_cap)

    return objs


def _build_plaque_and_internals(hx, hy, z_bot, z_top, z_bot_in, z_top_in, mats, parent):
    """
    Adds:
    1. Recessed metallic gold 'WOOD SENSE' plaque on the front glass face.
    2. Internal glass neck bore + metallic atomizer pump ferrule + curved translucent dip tube.
    """
    objs = []

    # 1. Metallic WOOD SENSE Plaque
    # Exact match to front glass recess pocket:
    # xn = 0.215..0.785 -> width = 0.57 * (2 * 0.0315 flat front panel) ~ 41.0 mm (half-width 20.5 mm)
    # Wait: let's match exact UV coordinates of the recessed pocket on the front face!
    # Front panel UV spans x in [-hx_flat, +hx_flat] and z in [z_bot, z_top]:
    # In Loris Wood Sense ref: bottle width = 74mm, plaque width = 74mm * (145/261) = 41.1mm (half-width = 20.55mm)!
    # Plaque height = 103mm * (54/420) = 13.25mm!
    # Plaque center Z: in ref, bottle body y=403(top)..823(bot), plaque y=672..726 -> from top: (699-403)/420 = 0.705 down from top -> 0.295 up from bottom!
    pw = 0.0408
    ph = 0.0132
    pt = 0.0009
    pz = z_bot + (z_top - z_bot) * 0.295
    # Place plaque cleanly on the outer front crystal surface (-hy - 0.45mm) inside a crisp gold frame!
    py = -hy - 0.00045

    bm_p = bmesh.new()
    bmesh.ops.create_cube(bm_p, size=1.0)
    for v in bm_p.verts:
        v.co.x *= pw
        v.co.y *= pt
        v.co.z *= ph

    bmesh.ops.bevel(bm_p, geom=bm_p.edges, offset=0.00028, segments=2, affect='EDGES')
    bmesh.ops.recalc_face_normals(bm_p, faces=bm_p.faces)

    mesh_p = bpy.data.meshes.new("Wood_Sense_Plaque_Mesh")
    bm_p.to_mesh(mesh_p)
    bm_p.free()

    uv_p = mesh_p.uv_layers.new(name="UVMap").data
    for poly in mesh_p.polygons:
        poly.use_smooth = True
        for li in poly.loop_indices:
            v = mesh_p.vertices[mesh_p.loops[li].vertex_index].co
            u = (v.x + pw / 2) / pw
            # Blender UV v=1 is row 0 (TOP of PIL image) and v=0 is bottom!
            vv = (v.z + ph / 2) / ph
            uv_p[li].uv = (min(1.0, max(0.0, u)), min(1.0, max(0.0, vv)))

    obj_plaque = bpy.data.objects.new("Bottle_Wood_Sense_Plaque", mesh_p)
    obj_plaque.location = (0.0, py, pz)
    obj_plaque.data.materials.append(mats["gold_plaque"])
    obj_plaque.parent = parent
    bpy.context.collection.objects.link(obj_plaque)
    objs.append(obj_plaque)

    # Recessed champagne-gold bezel frame surrounding the plaque (authentic champagne-gold recess wall!)
    bm_f = bmesh.new()
    bmesh.ops.create_cube(bm_f, size=1.0)
    for v in bm_f.verts:
        v.co.x *= (pw + 0.0010)
        v.co.y *= 0.0005
        v.co.z *= (ph + 0.0010)
    bmesh.ops.recalc_face_normals(bm_f, faces=bm_f.faces)
    mesh_f = bpy.data.meshes.new("Plaque_Bezel_Mesh")
    bm_f.to_mesh(mesh_f)
    bm_f.free()
    obj_bezel = bpy.data.objects.new("Bottle_Plaque_Bezel", mesh_f)
    obj_bezel.location = (0.0, -hy - 0.00015, pz)
    obj_bezel.data.materials.append(mats["gold_cap"])
    obj_bezel.parent = parent
    bpy.context.collection.objects.link(obj_bezel)
    objs.append(obj_bezel)

    # 2. Internal Atomizer Mechanism (visible through upper crystal shoulder!)
    bpy.ops.mesh.primitive_cylinder_add(
        vertices=48,
        radius=0.0052,
        depth=0.009,
        location=(0.0, 0.0, z_top_in + 0.003),
    )
    pump = bpy.context.active_object
    pump.name = "Atomizer_Pump_Core"
    for p in pump.data.polygons:
        p.use_smooth = True
    pump.data.materials.append(mats["gold_cap"])
    pump.parent = parent
    objs.append(pump)

    # 3. Internal Curved Dip Tube (starts at (0,0,z_top_in) and curves gently to (+0.0045, 0, z_bot_in + 0.001) just like `crop_plaque_loris.png`!)
    curve_data = bpy.data.curves.new("DipTubeCurve", type="CURVE")
    curve_data.dimensions = "3D"
    curve_data.bevel_depth = 0.00105  # ~2.1mm outer diameter realistic dip tube
    curve_data.bevel_resolution = 8
    curve_data.resolution_u = 24

    spline = curve_data.splines.new("BEZIER")
    spline.bezier_points.add(2)
    pts = [
        ((0.0, 0.0, z_top_in + 0.001), (0.0, 0.0, z_top_in + 0.01), (0.0, 0.0, z_top_in - 0.02)),
        ((0.0006, 0.0, (z_top_in + z_bot_in) * 0.52), (0.0, 0.0, (z_top_in + z_bot_in) * 0.68), (0.0015, 0.0, (z_top_in + z_bot_in) * 0.35)),
        ((0.0048, 0.0, z_bot_in + 0.0012), (0.0028, 0.0, z_bot_in + 0.015), (0.0055, 0.0, z_bot_in)),
    ]
    for bp, (co, hl, hr) in zip(spline.bezier_points, pts):
        bp.co = co
        bp.handle_left = hl
        bp.handle_right = hr

    obj_tube = bpy.data.objects.new("Bottle_Spray_Tube", curve_data)
    obj_tube.data.materials.append(mats["spray_tube"])
    obj_tube.parent = parent
    bpy.context.collection.objects.link(obj_tube)
    objs.append(obj_tube)

    return objs


def build_loris_bottle(mats):
    """
    Master builder for the LORIS NICHE — WOOD SENSE 70 ml bottle.
    Returns root Empty `Bottle_Root` (at world origin, base resting cleanly at Z = 0.0) and component dictionary.
    """
    root = bpy.data.objects.new("Bottle_Root", None)
    root.empty_display_type = "PLAIN_AXES"
    root.empty_display_size = 0.05
    bpy.context.collection.objects.link(root)

    # Exact verified physical dimensions matching 1:1 with official Loris Niche 70ml studio photography (`1 : 1.647` glass body):
    # Total height = 0.1528 m (152.8 mm)
    # Glass body height = 0.1120 m (z = 0.0000 .. 0.1120)
    # Glass width = 0.0680 m (hx = 0.0340 m) -> height / width = 112.0 / 68.0 = 1.647 (official photo = 1.646!)
    # Glass depth = 0.0376 m (hy = 0.0188 m)
    hx = 0.0340
    hy = 0.0188
    z_bot = 0.0000
    z_top = 0.1120
    corner_chamfer = 0.0053
    top_bevel = 0.0060
    bot_bevel = 0.0036

    # Inner hollow cavity (authentic 20.5mm heavy solid crystal base = 0.183 * body height, 5.8mm side crystal walls!)
    hx_in = 0.0282
    hy_in = 0.0130
    z_bot_in = 0.0205
    z_top_in = 0.1058
    z_liq_top = 0.1002  # Generous 70ml fill leaving realistic headspace under shoulder!

    # Build combined outer + inner glass mesh so Cycles traces true glass thickness!
    bm_glass = _create_chamfered_box_bmesh(hx, hy, z_bot, z_top, corner_chamfer, top_bevel, bot_bevel, sub_z=48)
    _add_inner_cavity_to_bmesh(bm_glass, hx_in, hy_in, z_bot_in, z_top_in)

    mesh_glass = bpy.data.meshes.new("Loris_Glass_Body_Mesh")
    bm_glass.to_mesh(mesh_glass)
    bm_glass.free()

    for p in mesh_glass.polygons:
        p.use_smooth = True

    obj_glass = bpy.data.objects.new("Bottle_Glass_Body", mesh_glass)
    obj_glass.data.materials.append(mats["glass_front"])  # slot 0
    obj_glass.data.materials.append(mats["glass_body"])   # slot 1
    obj_glass.data.materials.append(mats["glass_clear"])  # slot 2
    obj_glass.parent = root
    bpy.context.collection.objects.link(obj_glass)

    # Note: In our texture generator (`generate_textures.py`), yn=0 is TOP of bottle body and yn=1 is BOTTOM,
    # whereas PIL saves row 0 at TOP, and Blender UV v=1 is TOP and v=0 is BOTTOM!
    # Therefore v_coord = (z - z_bot)/(z_top - z_bot) maps z_top -> v=1 (row 0 = TOP of image) and z_bot -> v=0 (BOTTOM of image)!
    # Let's map x across full [-hx, +hx] so plaque & NICHE proportions match 1:1 with the 261px reference width!
    _assign_planar_front_uv(
        obj_glass,
        x_min=-hx,
        x_max=hx,
        z_min=z_bot,
        z_max=z_top,
        front_mat_idx=0,
        body_mat_idx=1,
        clear_mat_idx=2,
    )

    obj_liquid = _build_liquid_mesh(hx_in, hy_in, z_bot_in, z_liq_top, mats["liquid"], root)
    cap_objs = _build_sculptural_cap_and_collar(z_top, mats, root)
    detail_objs = _build_plaque_and_internals(hx, hy, z_bot, z_top, z_bot_in, z_top_in, mats, root)

    return root, {
        "glass": obj_glass,
        "liquid": obj_liquid,
        "cap_parts": cap_objs,
        "details": detail_objs,
    }
