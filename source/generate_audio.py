"""
Build & Beat-Sync 4 Authentic Luxury Commercial Soundtracks + Encode 4 <5MB 1080x1920 Reels
for LORIS NICHE — WOOD SENSE (450 Frames @ 30.00 FPS = 15.000s).

All 4 real studio-produced Creative Commons tracks are locked to the exact 120.0 BPM
(0.500s / 15-frame beat, 2.000s / 60-frame bar) editorial cut grid of the commercial:
  - 0.000s (F001): Scene 01 — The Hook (WOOD SENSE top-center L->R reveal)
  - 2.000s (F061): Scene 02 — Full 3D Bottle Reveal (main beat drop!)
  - 5.000s (F151): Shot 03A — NICHE Serpentine Glass Emboss Macro
  - 6.000s (F181): Shot 03B — Brushed Gold WOOD SENSE Plaque Macro
  - 7.000s (F211): Shot 03C — Sculpted Flared Gold Cap & LORIS Collar Macro
  - 8.000s (F241): Scene 04A — Cedar, Saffron & Amber + Persian Left Cascade
  - 9.500s (F286): Scene 04B — Architectural Cedar Monoliths
  - 11.000s (F331): Scene 05 — Symmetrical Hero Push-In
  - 13.000s (F391): Scene 06 — Brand Ending (فراتر از عطر) & Loop Fade
"""

import os
import subprocess
import wave
import numpy as np

SR = 48000
DURATION = 15.0
N_SAMPLES = int(SR * DURATION)

SONGS = [
    {
        "id": 1,
        "out_mp4": "/home/user/LORIS_WOOD_SENSE_01_DEEP_HOUSE.mp4",
        "wav_120": "/var/tmp/music_120/04_stoto_still_cant_sleep_120.wav",
        "start_sec": 66.184,
        "title": "Edition 01 — Deep Luxury House (Stoto — Still Can't Sleep, 120 BPM)",
        "hook_lpf_drop": False,  # Already has an organic 2.0s atmospheric synth build into the 2.00s bass drop!
    },
    {
        "id": 2,
        "out_mp4": "/home/user/LORIS_WOOD_SENSE_02_NIGHT_AESTHETICS.mp4",
        "wav_120": "/var/tmp/music_120/05_c152_night_aesthetics_120.wav",
        "start_sec": 62.059,
        "title": "Edition 02 — Viral TikTok Night-Aesthetics Phonk (C152 — Night Aesthetics, 120 BPM)",
        "hook_lpf_drop": True,   # Subtle underwater-to-crisp filter open across 0.0..1.98s into the 2.00s drop
    },
    {
        "id": 3,
        "out_mp4": "/home/user/LORIS_WOOD_SENSE_03_FUTURE_GARAGE.mp4",
        "wav_120": "/var/tmp/music_120/01_mokka_infinity_spin_120.wav",
        "start_sec": 46.107,
        "title": "Edition 03 — Haute-Couture Deep Future Garage (MokkaMusic — Infinity Spin, 120 BPM)",
        "hook_lpf_drop": False,  # Has an organic 2.0s garage filter break into the 2.00s beat drop!
    },
    {
        "id": 4,
        "out_mp4": "/home/user/LORIS_WOOD_SENSE_04_ARABIAN_OUD_TRAP.mp4",
        "wav_120": "/var/tmp/music_120/06_audial_arabian_riches_120.wav",
        "start_sec": 124.801,
        "title": "Edition 04 — Middle-Eastern Oud & Amber Luxury Trap (Audial — Arabian Riches, 120 BPM)",
        "hook_lpf_drop": False,  # Melodic oud intro 0..2s into the heavy 808 trap drop at 2.00s!
    },
]


def one_pole_lpf_stereo(audio, cutoff_curve, sr=SR):
    """Smooth time-varying 1-pole low-pass filter for luxury commercial intro reveal."""
    out = np.empty_like(audio)
    y0, y1 = 0.0, 0.0
    two_pi_dt = 2.0 * np.pi / sr
    alpha_arr = (two_pi_dt * cutoff_curve) / (1.0 + two_pi_dt * cutoff_curve)
    x0 = audio[:, 0]
    x1 = audio[:, 1]
    for i in range(len(audio)):
        a = alpha_arr[i]
        y0 += a * (x0[i] - y0)
        y1 += a * (x1[i] - y1)
        out[i, 0] = y0
        out[i, 1] = y1
    return out


def make_subtle_cut_polish(sr=SR):
    """
    Ultra-clean, non-intrusive luxury commercial foley/sub polish (< -16 dB under music)
    purely to tactilely lock key visual transitions without ever sounding synthetic.
    """
    layer = np.zeros((N_SAMPLES, 2), dtype=np.float32)

    # 1. Soft airy reverse-whoosh swell 1.55s -> 2.00s into Scene 02 Full Bottle Reveal
    n_sw = int(0.45 * sr)
    s_sw = int(1.55 * sr)
    rng = np.random.default_rng(2026)
    wn = rng.standard_normal((n_sw, 2)).astype(np.float32)
    t_sw = np.linspace(0.0, 1.0, n_sw, dtype=np.float32)
    fc = 350.0 + 3800.0 * (t_sw ** 2.4)
    sw = one_pole_lpf_stereo(wn, fc, sr)
    env = (t_sw ** 2.8) * np.sin(np.pi * np.minimum(1.0, (1.0 - t_sw) * 18.0 + 0.02))
    layer[s_sw:s_sw + n_sw] += sw * env[:, None] * 0.065

    # 2. Deep, clean 42 Hz sub-bass reinforcement thump (-15 dB) on major scene cuts: 2.0s, 8.0s, 11.0s, 13.0s
    for cut_t, amp in [(2.000, 0.14), (8.000, 0.11), (11.000, 0.13), (13.000, 0.09)]:
        n_th = int(0.28 * sr)
        idx = int(cut_t * sr)
        t = np.arange(n_th, dtype=np.float32) / sr
        freq = 44.0 + 48.0 * np.exp(-t * 32.0)
        phase = 2.0 * np.pi * np.cumsum(freq) / sr
        sub = np.sin(phase) * np.exp(-t * 11.5) * np.minimum(1.0, t / 0.004) * amp
        layer[idx:idx + n_th, 0] += sub
        layer[idx:idx + n_th, 1] += sub

    return layer


def build_song_wav(song, out_wav):
    with wave.open(song["wav_120"], "rb") as w:
        sr = w.getframerate()
        assert sr == SR
        raw = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).reshape(-1, 2).astype(np.float32) / 32768.0

    s0 = int(round(song["start_sec"] * SR))
    seg = raw[s0:s0 + N_SAMPLES].copy()
    if len(seg) < N_SAMPLES:
        seg = np.pad(seg, ((0, N_SAMPLES - len(seg)), (0, 0)))

    # Optional smooth filter-open across Scene 01 (0.00s -> 1.98s) so Scene 02 (2.00s) drops with dramatic impact
    if song["hook_lpf_drop"]:
        n_hook = int(2.00 * SR)
        t_h = np.linspace(0.0, 1.0, n_hook, dtype=np.float32)
        cutoff = 480.0 + 17500.0 * (t_h ** 3.2)
        seg[:n_hook] = one_pole_lpf_stereo(seg[:n_hook], cutoff, SR) * (0.78 + 0.22 * (t_h ** 1.5))[:, None]

    # Normalize track RMS cleanly before subtle commercial polish & mastering
    rms = float(np.sqrt(np.mean(seg ** 2)))
    if rms > 1e-5:
        seg = seg * (0.24 / rms)

    # Add subtle transition air swell & sub reinforcement
    seg = seg + make_subtle_cut_polish(SR)

    # Silky 0.18s fade-in at Frame 001 and smooth 0.85s luxury commercial loop fade-out at 14.15s..15.00s
    fi = int(0.18 * SR)
    seg[:fi] *= (np.linspace(0.0, 1.0, fi, dtype=np.float32) ** 1.2)[:, None]

    fo = int(0.85 * SR)
    t_out = np.linspace(0.0, 1.0, fo, dtype=np.float32)
    fade_out_curve = np.maximum(0.0, np.cos(0.5 * np.pi * t_out)) ** 1.6
    seg[-fo:] *= fade_out_curve[:, None]

    # Transparent soft-clip & true-peak ceiling at -0.8 dBFS (0.912)
    peak = float(np.max(np.abs(seg)))
    if peak > 0.912:
        seg = np.tanh(seg * (1.05 / peak)) * 0.912
    else:
        seg = seg * (0.90 / max(peak, 1e-5))

    pcm = np.clip(np.round(seg * 32767.0), -32768, 32767).astype(np.int16)
    with wave.open(out_wav, "wb") as w:
        w.setnchannels(2)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes(pcm.tobytes())


def encode_under_5mb_mp4(video_master, audio_wav, out_mp4, passlog_prefix):
    """
    2-pass H.264 High@L4.1 (1080x1920, 30 FPS) + 192 kbps 48kHz Stereo AAC.
    Pass 1 is cached once across all 4 songs; Pass 2 muxes each beat-synced song cleanly!
    """
    v_bitrate = "2360k"
    maxrate = "3300k"
    bufsize = "5000k"
    shared_passlog = "/var/tmp/mastered_songs/shared_x264_pass"

    if not os.path.exists(shared_passlog + "-0.log"):
        cmd_p1 = [
            "ffmpeg", "-y",
            "-i", video_master,
            "-c:v", "libx264", "-preset", "slow", "-profile:v", "high", "-level:v", "4.1",
            "-pix_fmt", "yuv420p", "-b:v", v_bitrate, "-maxrate", maxrate, "-bufsize", bufsize,
            "-pass", "1", "-passlogfile", shared_passlog,
            "-an", "-f", "mp4", "/dev/null"
        ]
        subprocess.run(cmd_p1, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, check=True)

    cmd_p2 = [
        "ffmpeg", "-y",
        "-i", video_master,
        "-i", audio_wav,
        "-map", "0:v:0", "-map", "1:a:0",
        "-c:v", "libx264", "-preset", "slow", "-profile:v", "high", "-level:v", "4.1",
        "-pix_fmt", "yuv420p", "-b:v", v_bitrate, "-maxrate", maxrate, "-bufsize", bufsize,
        "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709",
        "-pass", "2", "-passlogfile", shared_passlog,
        "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-ac", "2",
        "-movflags", "+faststart",
        "-shortest",
        out_mp4
    ]
    subprocess.run(cmd_p2, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, check=True)


def main():
    os.makedirs("/var/tmp/mastered_songs", exist_ok=True)
    video_master = "/var/tmp/master_video_only.mp4"
    assert os.path.exists(video_master), "Missing /var/tmp/master_video_only.mp4"

    for song in SONGS:
        wav_out = f"/var/tmp/mastered_songs/song_{song['id']:02d}.wav"
        build_song_wav(song, wav_out)
        passlog = f"/var/tmp/mastered_songs/x264_pass_{song['id']:02d}"
        encode_under_5mb_mp4(video_master, wav_out, song["out_mp4"], passlog)
        sz = os.path.getsize(song["out_mp4"])
        print(f"[OK] {os.path.basename(song['out_mp4']):44s} | {sz:,} bytes ({sz / (1024*1024):.2f} MiB / {sz / 1e6:.2f} MB) | {song['title']}")


if __name__ == "__main__":
    main()
