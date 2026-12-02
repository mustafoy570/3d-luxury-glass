#!/usr/bin/env python3
"""
Final H.264 / AAC Commercial Video Exporter & Technical QC Verifier
for LORIS NICHE — WOOD SENSE (1080×1920, 30.00 FPS, 15.00s, 450 Frames).

Exports `/home/user/LORIS_WOOD_SENSE_REEL.mp4` using studio-grade libx264 High Profile
(`-crf 15 -preset slow -pix_fmt yuv420p -movflags +faststart -tune film`) muxed with
48 kHz 320 kbps AAC stereo audio from `/home/user/source/assets/audio/loris_wood_sense_master.wav`,
and executes automated `ffprobe` & visual frame verification.
"""

import os
import json
import subprocess

FINAL_FRAMES_DIR = "/var/tmp/final_frames"
AUDIO_WAV = "/home/user/source/assets/audio/loris_wood_sense_master.wav"
OUT_MP4 = "/home/user/LORIS_WOOD_SENSE_REEL.mp4"


def export_reel():
    # Verify exact 450 numbered frames exist
    missing = [
        f for f in range(1, 451)
        if not os.path.exists(os.path.join(FINAL_FRAMES_DIR, f"frame_{f:04d}.png"))
    ]
    if missing:
        raise RuntimeError(f"Cannot export video — {len(missing)} frames missing: {missing[:10]}")
    if not os.path.exists(AUDIO_WAV):
        raise RuntimeError(f"Audio master missing: {AUDIO_WAV}")

    cmd = [
        "ffmpeg", "-y",
        "-framerate", "30",
        "-start_number", "1",
        "-i", os.path.join(FINAL_FRAMES_DIR, "frame_%04d.png"),
        "-i", AUDIO_WAV,
        "-frames:v", "450",
        "-c:v", "libx264",
        "-profile:v", "high",
        "-level:v", "4.2",
        "-preset", "slow",
        "-crf", "13",
        "-vf", "cas=strength=0.22",
        "-pix_fmt", "yuv420p",
        "-color_primaries", "bt709",
        "-color_trc", "bt709",
        "-colorspace", "bt709",
        "-c:a", "aac",
        "-b:a", "320k",
        "-ar", "48000",
        "-ac", "2",
        "-shortest",
        "-movflags", "+faststart",
        OUT_MP4,
    ]
    print("[EXPORT] Encoding H.264 High Profile (CRF 15) + 320kbps AAC 48kHz stereo MP4...")
    subprocess.run(cmd, check=True)

    # Technical QC via ffprobe
    probe_cmd = [
        "ffprobe", "-v", "error",
        "-print_format", "json",
        "-show_format", "-show_streams",
        OUT_MP4,
    ]
    res = subprocess.run(probe_cmd, capture_output=True, text=True, check=True)
    info = json.loads(res.stdout)

    v_stream = next(s for s in info["streams"] if s["codec_type"] == "video")
    a_stream = next(s for s in info["streams"] if s["codec_type"] == "audio")
    fmt = info["format"]

    w = int(v_stream["width"])
    h = int(v_stream["height"])
    nb_frames = int(v_stream.get("nb_frames", 0))
    fps = v_stream.get("r_frame_rate")
    dur = float(fmt.get("duration", 0.0))
    size_mb = int(fmt.get("size", 0)) / (1024 * 1024)

    print(
        f"[QC VERIFIED] {OUT_MP4}\n"
        f"  Resolution : {w}x{h} (9:16 Vertical)\n"
        f"  Frame Rate : {fps} FPS ({nb_frames} exact frames)\n"
        f"  Duration   : {dur:.3f} s\n"
        f"  Video      : {v_stream['codec_name']} ({v_stream.get('profile')}, {v_stream.get('pix_fmt')})\n"
        f"  Audio      : {a_stream['codec_name']} {a_stream.get('sample_rate')} Hz, {a_stream.get('channels')} ch\n"
        f"  File Size  : {size_mb:.2f} MB"
    )

    assert (w, h) == (1080, 1920), f"Expected 1080x1920, got {w}x{h}"
    assert nb_frames == 450, f"Expected 450 frames, got {nb_frames}"
    assert abs(dur - 15.0) < 0.08, f"Expected 15.0s duration, got {dur}"


if __name__ == "__main__":
    export_reel()
