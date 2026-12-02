## Demo

Watch the 15-second commercial: [open the full video player with audio](https://mustafoy570.github.io/3d-luxury-glass/demo.html).

Animated preview (silent; click for the full video with audio):

[![LORIS WOOD SENSE animated demo preview](./LORIS_WOOD_SENSE_README_PREVIEW.gif)](https://mustafoy570.github.io/3d-luxury-glass/demo.html)

---

# LORIS NICHE — WOOD SENSE (70 ml)
### 15-Second Photorealistic 3D Commercial Reel & Luxury Post-Production Pipeline

This repository contains the complete, modular, deterministic 3D modeling, physically based rendering (Blender 4.3 Cycles), optical motion-compensated post-production, HarfBuzz/Raqm RTL Dari typography, original sound design, and H.264 mastering pipeline for the **LORIS NICHE — WOOD SENSE (70 ml)** vertical Instagram Reel commercial.

---

## Final Deliverables (Root Workspace `/home/user`)

| File | Technical Specifications | Description |
| :--- | :--- | :--- |
| **`LORIS_WOOD_SENSE_01_DEEP_HOUSE.mp4`** | `4.83 MB` (`4.60 MiB`), `1080 × 1920`, `30.00 FPS`, `15.00 s` (`450` frames), 2-pass H.264 High@L4.1 + `192 kbps` AAC | **Edition 01 — Deep Luxury House** (*Stoto — Still Can't Sleep*, `120.0 BPM`): Smooth 2.0s atmospheric synth build dropping right on the `00:02` full-bottle reveal. |
| **`LORIS_WOOD_SENSE_02_NIGHT_AESTHETICS.mp4`** | `4.83 MB` (`4.60 MiB`), `1080 × 1920`, `30.00 FPS`, `15.00 s` (`450` frames), 2-pass H.264 High@L4.1 + `192 kbps` AAC | **Edition 02 — Viral TikTok Night-Aesthetics Phonk** (*C152 — night aesthetics*, `120.0 BPM`): Moody dark-luxury TikTok beat with filter-open drop at `00:02` and crisp beat-locked cuts. |
| **`LORIS_WOOD_SENSE_03_FUTURE_GARAGE.mp4`** | `4.82 MB` (`4.60 MiB`), `1080 × 1920`, `30.00 FPS`, `15.00 s` (`450` frames), 2-pass H.264 High@L4.1 + `192 kbps` AAC | **Edition 03 — Haute-Couture Deep Future Garage** (*MokkaMusic — Infinity Spin*, `120.0 BPM`): Atmospheric UK future-garage sub-bass & syncopated luxury percussion synced to every cut. |
| **`LORIS_WOOD_SENSE_04_ARABIAN_OUD_TRAP.mp4`** | `4.82 MB` (`4.60 MiB`), `1080 × 1920`, `30.00 FPS`, `15.00 s` (`450` frames), 2-pass H.264 High@L4.1 + `192 kbps` AAC | **Edition 04 — Middle-Eastern Oud & Amber Luxury Trap** (*Audial — Arabian Riches*, `120.0 BPM`): Plucked oud intro (`00:00–00:02`) dropping into a deep 808 trap beat matching the Wood & Amber theme. |
| **`LORIS_WOOD_SENSE_POSTER.png`** | `1080 × 1920` (9:16), 24-bit RGB PNG (`1.3 MB`) | High-craft commercial Reel cover image featuring clean, bold editorial `Bodoni Moda Medium` (`WOOD SENSE`) and `Noto Naskh Arabic` (`فراتر از عطر`) with zero lines, dots, or micro-text. |
| **`LORIS_WOOD_SENSE_CONTACT_SHEET.jpg`** | `1918 × 2723` RGB JPEG (`1.8 MB`) | Annotated 12-frame visual overview spanning every scene, macro cut, scent-world shot, hero push-in, brand lockup, and loop closure (`Frame 0008` through `Frame 0450`). |
| **Google Drive Backup (`LORIS_WOOD_SENSE_Exports`)** | Cloud Archive (`~97 MB` exported) | Contains the `75.86 MB` lossless/CRF-13 visual master (`LORIS_WOOD_SENSE_MASTER_ARCHIVE_CRF13.mp4`), all 4 `< 5 MB` beat-synced song editions, poster, contact sheet, and `.blend` master. |
| **`asset_sources.md`** | Markdown Documentation | Complete provenance of official brand measurement references, procedural 2K textures, SIL OFL 1.1 font licenses, and original royalty-free audio synthesis. |
| **`source/`** | Modular Python + Blender 4.3 Package | Complete source code, procedural generators, `.blend` master file, fonts, textures, and audio master. |

---

## Modular Architecture (`source/`)

```text
source/
├── generate_textures.py              # 1. Procedural 2K relief height maps & custom LORIS/NICHE/WOOD SENSE masks
├── blender_pkg/
│   ├── __init__.py
│   ├── bottle_geometry.py            # 2. Parametric bmesh 3D reconstruction of the 70 ml flacon, inner cavity,
│   │                                 #    meniscus liquid, dip tube, beveled gold plaque, collar, & winged cap
│   ├── materials.py                  # 3. Cycles PBR shaders: IOR 1.525 crystal glass, carbon-black diffuse ink,
│   │                                 #    brushed champagne gold, amber fragrance, 3D charred cedar/oud, saffron
│   ├── environment_and_lights.py     # 4. Obsidian/cedar pedestal, vertex-displaced sculpted cedar/oud block,
│   │                                 #    amber resin crystal, Bezier saffron filaments, & 5-light studio rig
│   └── animation.py                  # 5. Deterministic 450-frame 6-scene camera, DOF focus-pull & light choreography
├── render_frames.py                  # 6. Headless Blender 4.3 Cycles + OpenImageDenoise CLI frame renderer
├── generate_audio.py                 # 7. 48 kHz stereo original musical score (D Dorian felt piano, cello pad,
│                                     #    sub-bass) & frame-synchronized luxury foley synthesizer
├── compositing_and_typography.py     # 8. Intra-shot optical motion compensation, AgX specular bloom, film grain,
│                                     #    vector LORIS lockup, & Raqm RTL Dari («وقار طبیعت، در یک رایحه»)
├── export_video.py                   # 9. Studio H.264 High Profile + 320k AAC muxer & automated ffprobe verifier
├── loris_wood_sense.blend            # Saved animated Blender 4.3 master scene file (all 450 frames keyframed)
└── assets/
    ├── fonts/                        # SIL OFL 1.1 fonts (Vazirmatn, Montserrat, Cormorant Garamond, Cinzel)
    ├── textures/                     # Generated 2K relief & silkscreen masks
    └── audio/                        # Generated 48 kHz stereo WAV master
```

---

## Storyboard & Frame-Exact Choreography (`30 FPS`, `450 Frames`)

1. **Scene 01 — The Hook (`00:00–00:02` | Frames `0001–0060`)**
   - *Shot 01A (`0001–0035`)*: Starts near pure obsidian black; a controlled champagne-gold key rim glides across the flared crescent-prow cap and debossed `LORIS` neck collar.
   - *Shot 01B (`0036–0060`)*: Macro vertical camera glide as a warm studio light bar sweeps across the 5×7 serpentine U-arch crystal relief and jet-black `NICHE` silkscreen lettering.
2. **Scene 02 — The Reveal (`00:02–00:05` | Frames `0061–0150`)**
   - The complete 70 ml architectural bottle emerges from darkness on a gold-trimmed obsidian & dark cedar pedestal during a smooth 3/4 orbital reveal (`-30°` to `+14°`), showcasing real 3D glass wall thickness, side-chamfer refraction, and pale champagne-amber liquid glow.
3. **Scene 03 — The Details (`00:05–00:08` | Frames `0151–0240`)**
   - *Shot 03A (`0151–0180`)*: Macro rack-focus (`85mm`, `f/3.0`) across the `NICHE` custom circular-`e` lettering, raised crystal arch ribs, and internal curved dip tube.
   - *Shot 03B (`0181–0210`)*: Macro push & lateral glide across the recessed brushed champagne-gold `WOOD SENSE` plaque, crisp metallic bezel, and heavy solid crystal base (`LORIS`).
   - *Shot 03C (`0211–0240`)*: Low-angle aristocratic macro of the boat-shaped flared gold cap wings and engraved `LORIS` collar.
4. **Scene 04 — The Wood Sense World (`00:08–00:11` | Frames `0241–0330`)**
   - *Shot 04A (`0241–0285`)*: Atmospheric macro glide over a physically sculpted dark charred cedar/oud heartwood block, raw translucent amber-oud resin crystal (`VolumeAbsorption`), and deep crimson saffron stigma filaments, with the glowing bottle softly bokeh-blurred behind (`CYPRESS · SAFFRON · OUD · CEDAR`).
   - *Shot 04B (`0286–0330`)*: Vertical crane rise past dark architectural cedar monoliths into warm amber studio backlight.
5. **Scene 05 — The Hero Shot (`00:11–00:13` | Frames `0331–0390`)**
   - Authoritative symmetrical hero framing on the reflective obsidian/gold pedestal; deliberate dolly push-in (`75mm`, `f/5.6`) as studio rim, crown, and core amber lights swell to peak brilliance.
6. **Scene 06 — Brand Ending & Seamless Loop (`00:13–00:15` | Frames `0391–0450`)**
   - Centered bottle framed beneath the custom `LORIS` vector wordmark, champagne-gold hairline divider, tracked `NICHE — WOOD SENSE`, and RTL-shaped Dari tagline **`«وقار طبیعت، در یک رایحه»`** (`Vazirmatn`), followed by a final golden cap reflection and exact camera/exposure match back into Frame `0001`.

---

## Dependencies & System Setup

- **Blender 4.3.2 LTS** with Cycles & Intel **OpenImageDenoise (`OIDN`)** (`/opt/blender43/blender` — official Linux x64 tarball from `download.blender.org/release/Blender4.3/blender-4.3.2-linux-x64.tar.xz`).
- **Python 3.11+** with `Pillow` (built with `libraqm0` / HarfBuzz RTL shaping support), `numpy`, and `scipy`.
- **FFmpeg 6.0+** (`libx264`, `aac`, `minterpolate`).

Verify RTL text shaping support before running:
```bash
python3 -c "from PIL import features; assert features.check('raqm'), 'libraqm required for Dari RTL!'"
```

---

## Full End-to-End Reproduction Instructions

Run the following commands from `/home/user` to regenerate every texture, 3D scene, ray-traced frame, original audio master, composite frame, cover poster, contact sheet, and final MP4 from scratch:

```bash
# 1. Generate 2K procedural glass relief maps & custom brand typography masks
python3 source/generate_textures.py

# 2. Synthesize the 15.00s 48kHz stereo original score & frame-accurate foley WAV
python3 source/generate_audio.py

# 3. Build & save the master Blender 4.3 scene (.blend) and ray-trace ALL 450 frames natively in Cycles
#    (Plus a dedicated native full-resolution 1080x1920 high-sample master frame for the Cover Poster)
/opt/blender43/blender -b -P source/render_frames.py -- \
  --start 1 --end 450 --step 1 \
  --pct 40 --samples 9 \
  --out /var/tmp/raw_3d_frames \
  --save-blend source/loris_wood_sense.blend

/opt/blender43/blender -b -P source/render_frames.py -- \
  --frames 415 --pct 100 --samples 28 \
  --out /var/tmp/poster_native

# 4. Run AgX highlight bloom, film grain, HarfBuzz/Raqm Dari RTL typography compositing,
#    Poster generation, and Contact Sheet generation across all 450 ray-traced frames
python3 source/compositing_and_typography.py /var/tmp/poster_native/frame_0415.png

# 5. Encode final H.264 High Profile MP4 + 320 kbps AAC stereo audio & run ffprobe QC
python3 source/export_video.py
```
## Demo

Watch the 15-second commercial on GitHub Pages: [play the demo video](https://mustafoy570.github.io/3d-luxury-glass/demo.html).

[![LORIS WOOD SENSE demo poster](./LORIS_WOOD_SENSE_POSTER.png)](https://mustafoy570.github.io/3d-luxury-glass/demo.html)

---

# LORIS NICHE — WOOD SENSE (70 ml)
### 15-Second Photorealistic 3D Commercial Reel & Luxury Post-Production Pipeline

This repository contains the complete, modular, deterministic 3D modeling, physically based rendering (Blender 4.3 Cycles), optical motion-compensated post-production, HarfBuzz/Raqm RTL Dari typography, original sound design, and H.264 mastering pipeline for the **LORIS NICHE — WOOD SENSE (70 ml)** vertical Instagram Reel commercial.

---

## Final Deliverables (Root Workspace `/home/user`)

| File | Technical Specifications | Description |
| :--- | :--- | :--- |
| **`LORIS_WOOD_SENSE_01_DEEP_HOUSE.mp4`** | `4.83 MB` (`4.60 MiB`), `1080 × 1920`, `30.00 FPS`, `15.00 s` (`450` frames), 2-pass H.264 High@L4.1 + `192 kbps` AAC | **Edition 01 — Deep Luxury House** (*Stoto — Still Can't Sleep*, `120.0 BPM`): Smooth 2.0s atmospheric synth build dropping right on the `00:02` full-bottle reveal. |
| **`LORIS_WOOD_SENSE_02_NIGHT_AESTHETICS.mp4`** | `4.83 MB` (`4.60 MiB`), `1080 × 1920`, `30.00 FPS`, `15.00 s` (`450` frames), 2-pass H.264 High@L4.1 + `192 kbps` AAC | **Edition 02 — Viral TikTok Night-Aesthetics Phonk** (*C152 — night aesthetics*, `120.0 BPM`): Moody dark-luxury TikTok beat with filter-open drop at `00:02` and crisp beat-locked cuts. |
| **`LORIS_WOOD_SENSE_03_FUTURE_GARAGE.mp4`** | `4.82 MB` (`4.60 MiB`), `1080 × 1920`, `30.00 FPS`, `15.00 s` (`450` frames), 2-pass H.264 High@L4.1 + `192 kbps` AAC | **Edition 03 — Haute-Couture Deep Future Garage** (*MokkaMusic — Infinity Spin*, `120.0 BPM`): Atmospheric UK future-garage sub-bass & syncopated luxury percussion synced to every cut. |
| **`LORIS_WOOD_SENSE_04_ARABIAN_OUD_TRAP.mp4`** | `4.82 MB` (`4.60 MiB`), `1080 × 1920`, `30.00 FPS`, `15.00 s` (`450` frames), 2-pass H.264 High@L4.1 + `192 kbps` AAC | **Edition 04 — Middle-Eastern Oud & Amber Luxury Trap** (*Audial — Arabian Riches*, `120.0 BPM`): Plucked oud intro (`00:00–00:02`) dropping into a deep 808 trap beat matching the Wood & Amber theme. |
| **`LORIS_WOOD_SENSE_POSTER.png`** | `1080 × 1920` (9:16), 24-bit RGB PNG (`1.3 MB`) | High-craft commercial Reel cover image featuring clean, bold editorial `Bodoni Moda Medium` (`WOOD SENSE`) and `Noto Naskh Arabic` (`فراتر از عطر`) with zero lines, dots, or micro-text. |
| **`LORIS_WOOD_SENSE_CONTACT_SHEET.jpg`** | `1918 × 2723` RGB JPEG (`1.8 MB`) | Annotated 12-frame visual overview spanning every scene, macro cut, scent-world shot, hero push-in, brand lockup, and loop closure (`Frame 0008` through `Frame 0450`). |
| **Google Drive Backup (`LORIS_WOOD_SENSE_Exports`)** | Cloud Archive (`~97 MB` exported) | Contains the `75.86 MB` lossless/CRF-13 visual master (`LORIS_WOOD_SENSE_MASTER_ARCHIVE_CRF13.mp4`), all 4 `< 5 MB` beat-synced song editions, poster, contact sheet, and `.blend` master. |
| **`asset_sources.md`** | Markdown Documentation | Complete provenance of official brand measurement references, procedural 2K textures, SIL OFL 1.1 font licenses, and original royalty-free audio synthesis. |
| **`source/`** | Modular Python + Blender 4.3 Package | Complete source code, procedural generators, `.blend` master file, fonts, textures, and audio master. |

---

## Modular Architecture (`source/`)

```text
source/
├── generate_textures.py              # 1. Procedural 2K relief height maps & custom LORIS/NICHE/WOOD SENSE masks
├── blender_pkg/
│   ├── __init__.py
│   ├── bottle_geometry.py            # 2. Parametric bmesh 3D reconstruction of the 70 ml flacon, inner cavity,
│   │                                 #    meniscus liquid, dip tube, beveled gold plaque, collar, & winged cap
│   ├── materials.py                  # 3. Cycles PBR shaders: IOR 1.525 crystal glass, carbon-black diffuse ink,
│   │                                 #    brushed champagne gold, amber fragrance, 3D charred cedar/oud, saffron
│   ├── environment_and_lights.py     # 4. Obsidian/cedar pedestal, vertex-displaced sculpted cedar/oud block,
│   │                                 #    amber resin crystal, Bezier saffron filaments, & 5-light studio rig
│   └── animation.py                  # 5. Deterministic 450-frame 6-scene camera, DOF focus-pull & light choreography
├── render_frames.py                  # 6. Headless Blender 4.3 Cycles + OpenImageDenoise CLI frame renderer
├── generate_audio.py                 # 7. 48 kHz stereo original musical score (D Dorian felt piano, cello pad,
│                                     #    sub-bass) & frame-synchronized luxury foley synthesizer
├── compositing_and_typography.py     # 8. Intra-shot optical motion compensation, AgX specular bloom, film grain,
│                                     #    vector LORIS lockup, & Raqm RTL Dari («وقار طبیعت، در یک رایحه»)
├── export_video.py                   # 9. Studio H.264 High Profile + 320k AAC muxer & automated ffprobe verifier
├── loris_wood_sense.blend            # Saved animated Blender 4.3 master scene file (all 450 frames keyframed)
└── assets/
    ├── fonts/                        # SIL OFL 1.1 fonts (Vazirmatn, Montserrat, Cormorant Garamond, Cinzel)
    ├── textures/                     # Generated 2K relief & silkscreen masks
    └── audio/                        # Generated 48 kHz stereo WAV master
```

---

## Storyboard & Frame-Exact Choreography (`30 FPS`, `450 Frames`)

1. **Scene 01 — The Hook (`00:00–00:02` | Frames `0001–0060`)**
   - *Shot 01A (`0001–0035`)*: Starts near pure obsidian black; a controlled champagne-gold key rim glides across the flared crescent-prow cap and debossed `LORIS` neck collar.
   - *Shot 01B (`0036–0060`)*: Macro vertical camera glide as a warm studio light bar sweeps across the 5×7 serpentine U-arch crystal relief and jet-black `NICHE` silkscreen lettering.
2. **Scene 02 — The Reveal (`00:02–00:05` | Frames `0061–0150`)**
   - The complete 70 ml architectural bottle emerges from darkness on a gold-trimmed obsidian & dark cedar pedestal during a smooth 3/4 orbital reveal (`-30°` to `+14°`), showcasing real 3D glass wall thickness, side-chamfer refraction, and pale champagne-amber liquid glow.
3. **Scene 03 — The Details (`00:05–00:08` | Frames `0151–0240`)**
   - *Shot 03A (`0151–0180`)*: Macro rack-focus (`85mm`, `f/3.0`) across the `NICHE` custom circular-`e` lettering, raised crystal arch ribs, and internal curved dip tube.
   - *Shot 03B (`0181–0210`)*: Macro push & lateral glide across the recessed brushed champagne-gold `WOOD SENSE` plaque, crisp metallic bezel, and heavy solid crystal base (`LORIS`).
   - *Shot 03C (`0211–0240`)*: Low-angle aristocratic macro of the boat-shaped flared gold cap wings and engraved `LORIS` collar.
4. **Scene 04 — The Wood Sense World (`00:08–00:11` | Frames `0241–0330`)**
   - *Shot 04A (`0241–0285`)*: Atmospheric macro glide over a physically sculpted dark charred cedar/oud heartwood block, raw translucent amber-oud resin crystal (`VolumeAbsorption`), and deep crimson saffron stigma filaments, with the glowing bottle softly bokeh-blurred behind (`CYPRESS · SAFFRON · OUD · CEDAR`).
   - *Shot 04B (`0286–0330`)*: Vertical crane rise past dark architectural cedar monoliths into warm amber studio backlight.
5. **Scene 05 — The Hero Shot (`00:11–00:13` | Frames `0331–0390`)**
   - Authoritative symmetrical hero framing on the reflective obsidian/gold pedestal; deliberate dolly push-in (`75mm`, `f/5.6`) as studio rim, crown, and core amber lights swell to peak brilliance.
6. **Scene 06 — Brand Ending & Seamless Loop (`00:13–00:15` | Frames `0391–0450`)**
   - Centered bottle framed beneath the custom `LORIS` vector wordmark, champagne-gold hairline divider, tracked `NICHE — WOOD SENSE`, and RTL-shaped Dari tagline **`«وقار طبیعت، در یک رایحه»`** (`Vazirmatn`), followed by a final golden cap reflection and exact camera/exposure match back into Frame `0001`.

---

## Dependencies & System Setup

- **Blender 4.3.2 LTS** with Cycles & Intel **OpenImageDenoise (`OIDN`)** (`/opt/blender43/blender` — official Linux x64 tarball from `download.blender.org/release/Blender4.3/blender-4.3.2-linux-x64.tar.xz`).
- **Python 3.11+** with `Pillow` (built with `libraqm0` / HarfBuzz RTL shaping support), `numpy`, and `scipy`.
- **FFmpeg 6.0+** (`libx264`, `aac`, `minterpolate`).

Verify RTL text shaping support before running:
```bash
python3 -c "from PIL import features; assert features.check('raqm'), 'libraqm required for Dari RTL!'"
```

---

## Full End-to-End Reproduction Instructions

Run the following commands from `/home/user` to regenerate every texture, 3D scene, ray-traced frame, original audio master, composite frame, cover poster, contact sheet, and final MP4 from scratch:

```bash
# 1. Generate 2K procedural glass relief maps & custom brand typography masks
python3 source/generate_textures.py

# 2. Synthesize the 15.00s 48kHz stereo original score & frame-accurate foley WAV
python3 source/generate_audio.py

# 3. Build & save the master Blender 4.3 scene (.blend) and ray-trace ALL 450 frames natively in Cycles
#    (Plus a dedicated native full-resolution 1080x1920 high-sample master frame for the Cover Poster)
/opt/blender43/blender -b -P source/render_frames.py -- \
  --start 1 --end 450 --step 1 \
  --pct 40 --samples 9 \
  --out /var/tmp/raw_3d_frames \
  --save-blend source/loris_wood_sense.blend

/opt/blender43/blender -b -P source/render_frames.py -- \
  --frames 415 --pct 100 --samples 28 \
  --out /var/tmp/poster_native

# 4. Run AgX highlight bloom, film grain, HarfBuzz/Raqm Dari RTL typography compositing,
#    Poster generation, and Contact Sheet generation across all 450 ray-traced frames
python3 source/compositing_and_typography.py /var/tmp/poster_native/frame_0415.png

# 5. Encode final H.264 High Profile MP4 + 320 kbps AAC stereo audio & run ffprobe QC
python3 source/export_video.py
```
