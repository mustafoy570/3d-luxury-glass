#!/usr/bin/env python3
"""
Master Deterministic 3D Frame Renderer for LORIS NICHE — WOOD SENSE.
Usage:
  /opt/blender43/blender -b -P /home/user/source/render_frames.py -- --start 1 --end 450 --step 1 --pct 50 --samples 12 --out /var/tmp/raw_frames
  Or render specific high-res hero/QC frames:
  /opt/blender43/blender -b -P /home/user/source/render_frames.py -- --frames 1,22,50,105,165,195,225,260,310,360,415 --pct 100 --samples 28 --out /home/user/source/qc_frames
Also exports `/home/user/source/loris_wood_sense.blend` when `--save-blend` is passed.
"""

import os
import sys
import time
import argparse
import bpy

sys.path.insert(0, "/home/user/source")
from blender_pkg.materials import create_all_materials
from blender_pkg.bottle_geometry import build_loris_bottle
from blender_pkg.environment_and_lights import build_studio_environment, setup_studio_lighting
from blender_pkg.animation import apply_frame_state


def parse_args():
    argv = sys.argv
    if "--" in argv:
        argv = argv[argv.index("--") + 1:]
    else:
        argv = []
    p = argparse.ArgumentParser()
    p.add_argument("--start", type=int, default=1)
    p.add_argument("--end", type=int, default=450)
    p.add_argument("--step", type=int, default=1)
    p.add_argument("--frames", type=str, default="", help="Comma-separated frame list override")
    p.add_argument("--pct", type=int, default=55, help="Resolution percentage of 1080x1920")
    p.add_argument("--samples", type=int, default=12)
    p.add_argument("--threads", type=int, default=0, help="0 = auto, or explicit thread count")
    p.add_argument("--out", type=str, default="/var/tmp/raw_frames")
    p.add_argument("--save-blend", type=str, default="")
    p.add_argument("--skip-existing", action="store_true")
    return p.parse_args(argv)


def build_complete_scene(samples=12, pct=55, threads=0):
    bpy.ops.wm.read_factory_settings(use_empty=True)

    mats = create_all_materials()
    bottle_root, bottle_parts = build_loris_bottle(mats)
    env_root, env_parts = build_studio_environment(mats)
    lights = setup_studio_lighting()

    # Setup 9:16 Vertical Cinema Camera
    cam_data = bpy.data.cameras.new("MainCamera")
    cam_data.lens = 85.0
    cam_data.sensor_width = 36.0
    cam_data.dof.use_dof = False  # 100% tack-sharp HD across every millimeter — zero optical blur hiding the product!
    cam_data.dof.aperture_fstop = 16.0

    cam_obj = bpy.data.objects.new("MainCamera", cam_data)
    bpy.context.collection.objects.link(cam_obj)
    scene = bpy.context.scene
    scene.camera = cam_obj

    focus_target = bpy.data.objects.new("Cam_Focus_Target", None)
    focus_target.location = (0.0, -0.018, 0.075)
    bpy.context.collection.objects.link(focus_target)
    cam_data.dof.focus_object = focus_target

    track = cam_obj.constraints.new(type="TRACK_TO")
    track.target = focus_target
    track.track_axis = "TRACK_NEGATIVE_Z"
    track.up_axis = "UP_Y"

    # Configure Timeline (450 frames @ 30 FPS)
    scene.frame_start = 1
    scene.frame_end = 450
    scene.render.fps = 30

    # Configure Cycles + OpenImageDenoise
    scene.render.engine = "CYCLES"
    scene.cycles.device = "CPU"
    scene.cycles.samples = samples
    scene.cycles.use_adaptive_sampling = True
    scene.cycles.adaptive_threshold = 0.035
    scene.cycles.use_denoising = True
    scene.cycles.denoiser = "OPENIMAGEDENOISE"
    scene.cycles.denoising_prefilter = "FAST"

    scene.cycles.max_bounces = 6
    scene.cycles.diffuse_bounces = 2
    scene.cycles.glossy_bounces = 3
    scene.cycles.transmission_bounces = 6
    scene.cycles.volume_bounces = 1
    scene.cycles.transparent_max_bounces = 4
    scene.cycles.caustics_reflective = False
    scene.cycles.caustics_refractive = False
    scene.cycles.sample_clamp_indirect = 8.0
    scene.cycles.adaptive_threshold = 0.05

    # Persistent data keeps BVH, textures & light trees in RAM across all 450 frames (huge speedup!)
    scene.render.use_persistent_data = True

    if threads > 0:
        scene.render.threads_mode = "FIXED"
        scene.render.threads = threads

    try:
        scene.view_settings.view_transform = "AgX"
        scene.view_settings.look = "AgX - Medium High Contrast"
    except Exception:
        scene.view_settings.view_transform = "Filmic"
        scene.view_settings.look = "Medium High Contrast"
    scene.view_settings.exposure = -0.22  # Controlled studio highlights — zero blown-out white glare!

    scene.render.resolution_x = 1080
    scene.render.resolution_y = 1920
    scene.render.resolution_percentage = pct
    scene.render.image_settings.file_format = "PNG"
    scene.render.image_settings.color_mode = "RGB"
    scene.render.image_settings.compression = 15

    return scene, bottle_root, env_parts, lights, cam_obj, focus_target


def main():
    args = parse_args()
    os.makedirs(args.out, exist_ok=True)

    scene, bottle_root, env_parts, lights, cam_obj, focus_target = build_complete_scene(
        samples=args.samples, pct=args.pct, threads=args.threads
    )

    if args.save_blend:
        # Bake keyframes across 1..450 into the saved .blend file so anyone opening it in Blender GUI can scrub the full timeline!
        for f in range(1, 451):
            scene.frame_set(f)
            apply_frame_state(f, bottle_root, env_parts, lights, cam_obj, focus_target)
            cam_obj.keyframe_insert(data_path="location", frame=f)
            cam_obj.data.keyframe_insert(data_path="lens", frame=f)
            cam_obj.data.dof.keyframe_insert(data_path="aperture_fstop", frame=f)
            focus_target.keyframe_insert(data_path="location", frame=f)
            bottle_root.keyframe_insert(data_path="location", frame=f)
            bottle_root.keyframe_insert(data_path="rotation_euler", frame=f)
            for lk in ("key_right", "fill_left", "back_amber", "top_crown", "sweep_front"):
                lights[lk].keyframe_insert(data_path="location", frame=f)
                lights[lk].data.keyframe_insert(data_path="energy", frame=f)
        bpy.ops.wm.save_as_mainfile(filepath=args.save_blend)
        print(f"Saved animated master .blend to {args.save_blend}")

    if args.frames:
        frame_list = [int(x.strip()) for x in args.frames.split(",") if x.strip()]
    else:
        frame_list = list(range(args.start, args.end + 1, args.step))

    t_start = time.time()
    for idx, f in enumerate(frame_list):
        out_path = os.path.join(args.out, f"frame_{f:04d}.png")
        if args.skip_existing and os.path.exists(out_path):
            continue
        t0 = time.time()
        scene.frame_set(f)
        # Vary noise seed gently per frame for organic film grain & zero static noise pattern
        scene.cycles.seed = 1000 + f
        apply_frame_state(f, bottle_root, env_parts, lights, cam_obj, focus_target)
        scene.render.filepath = out_path
        bpy.ops.render.render(write_still=True)
        dt = time.time() - t0
        elapsed = time.time() - t_start
        avg = elapsed / (idx + 1)
        rem = avg * (len(frame_list) - idx - 1)
        print(f"[RENDER] Frame {f:04d} ({idx+1}/{len(frame_list)}) saved in {dt:.2f}s | avg={avg:.2f}s | ETA={rem/60:.1f}m", flush=True)


if __name__ == "__main__":
    main()
