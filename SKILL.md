---
name: luxury-3d-glass-perfume-commercial
description: End-to-end headless 3D commercial production pipeline for luxury perfume flacons, crystal glassware, cosmetics, watches, and jewelry. Uses Python bmesh parametric CAD modeling, Blender 4.3 Cycles physically based ray tracing (glass IOR, liquid meniscus, metallic anisotropy), Intel OpenImageDenoise (OIDN), Pillow + HarfBuzz/libraqm multilingual (English + RTL Arabic/Persian/Dari) editorial typography, and beat-locked 120 BPM FFmpeg H.264/AAC mastering — with zero AI video distortion or stock cutouts.
license: MIT
tags:
  - 3d-commercial
  - luxury-perfume
  - blender-cycles
  - crystal-glass-shader
  - product-visualization
  - cosmetic-rendering
  - rtl-typography
  - beat-synced-reel
  - instagram-reels
  - tiktok-luxury
---

# Luxury 3D Glass, Perfume & Haute-Product Commercial Skill (`SKILL.md`)

> **Public Open-Source Agent Skill** for generating photorealistic, studio-grade **9:16 vertical (`1080 × 1920`, `30/60 FPS`)** or **16:9 cinema** 3D product commercials for **perfumes, crystal flacons, luxury skincare, watches, spirits, and fine jewelry** completely from code in a headless Linux workspace.

---

## 1. What Makes This Skill Different (Zero "AI Video Slop")

Generative text-to-video models warp brand logos, melt crystal geometry, garble small silkscreened lettering, and blur edges with fake haze. **This skill uses zero generative AI video diffusion.** Every single pixel of the product is **100% deterministic, physically ray-traced 3D CGI** built from millimeter-exact CAD code:

1. **Sub-Millimeter Orthographic Caliper Measurement**: Measures exact height-to-width ratios (e.g., `1 : 1.647`, `68.0 mm × 112.0 mm`), glass wall thickness, solid crystal base weight (`20.5 mm`), chamfer angles, and sculpted cap silhouettes from reference product photos using Python + NumPy before writing a single vertex.
2. **Procedural `bmesh` Parametric 3D Reconstruction**: Builds watertight outer crystal glass, inner refractive cavity, curved surface-tension liquid meniscus, internal dip tube, beveled metallic plaques, and single-piece sculpted collars/caps in Blender Python (`bpy` + `bmesh`).
3. **Physically Based Ray-Traced Shaders (Blender 4.3 Cycles)**:
   - **High-Flint Crystal Glass**: `IOR = 1.525`, real wall refraction, procedural 2K/4K 16-bit bump/displacement relief maps, and zero-specular carbon-black diffuse silkscreen ink masks (`NICHE`, `LORIS`).
   - **Fragrance Liquid**: Nested dielectric interface (`IOR = 1.365`) with physically accurate `VolumeAbsorption` champagne-amber core glow.
   - **Brushed Champagne Gold**: Anisotropic metallic BSDF (`Metallic = 1.0`, radial micro-brushing roughness `0.16–0.22`) with debossed collar engraving.
   - **Natural Scent-World Props**: Vertex-displaced charred cedar/oud heartwood, volumetric amber resin crystals, and Bezier saffron filaments.
4. **Crisp Studio Full HD Clarity (Anti-Haze Rule)**:
   - **No fake bloom/halation fog, no heavy dark vignette, no coarse film grain, no floating dust clutter, and `use_dof = False` deep-focus prime lenses** so every glass facet and silkscreened letter stays razor-sharp at `1080 × 1920`.
5. **HarfBuzz / `libraqm` Multilingual Editorial Typography**:
   - Supports luxury Latin high-contrast serifs (**`Bodoni Moda Medium`**) alongside shaped Right-to-Left (**RTL**) Persian / Dari / Arabic calligraphy (**`Noto Naskh Arabic`**) with smooth per-glyph left-to-right reveals and top-to-bottom editorial cascades.
6. **Phase-Locked `120.0 BPM` Audio Beat-Sync & Lossless / `< 5 MB` Mastering**:
   - Aligns real studio instrumentation (e.g., Middle-Eastern Plucked Oud + 808 Luxury Trap, Deep Runway House, or Future Garage) via `librubberband` + onset autocorrelation so musical intros (`0:00–0:02`) drop on the exact frame of the hero reveal (`Frame 0061 = 2.000s`) and hit every cut (`5.0s, 6.0s, 7.0s, 8.0s, 9.5s, 11.0s, 13.0s`).

---

## 2. Complete Toolset, Software Stack & AI / Denoising Models Available & Used

### A. Agent Platform & AI Models
- **Agent Orchestration**: Built and executed autonomously on **Arena.ai Agent Mode** (which orchestrates frontier reasoning and multimodal vision models — including models such as Claude, ChatGPT, Gemini, Grok, Qwen, and Kimi — with sandboxed Linux code execution, visual QA inspection, web search, and cloud connectors).
- **AI / Neural Denoising Model Used in Rendering**:
  - **Intel OpenImageDenoise (`OIDN` v2)** inside Blender 4.3 Cycles — uses deep-learning neural ray-tracing filters guided by **Albedo + Normal auxiliary passes** (`use_pass_crypto` / denoising normal & albedo) to produce noise-free glass refraction and metallic reflections on CPU without blurring crisp edges.
- **Available Sandbox Generation Tools (Optional Extensions)**:
  - `generate_image` (Text-to-Image / Image Editing for moodboards or textures)
  - `add_voice` & `generate_speech` (Neural voiceover synthesis for narrated commercials)
  - `web_search` & `fetch_page` (Reference proportion lookup & CC-licensed studio music sourcing)
  - `google_drive` Connector (`create_file`, `upload_file`, `make_public` for automated cloud publishing)

### B. Core Engineering & Media Pipeline Tools Used
| Layer | Tool / Library | Exact Role in the Commercial Video |
| :--- | :--- | :--- |
| **3D Engine & Ray Tracer** | **Blender 4.3.2 LTS (`bpy`, `bmesh`, Cycles)** | Parametric 3D flacon & sculpted cap geometry, 5-light studio rim/crown/amber rig, 450-frame deterministic keyframe choreography, and physically based Cycles path tracing. |
| **Procedural 2K Textures** | **Python 3.13 + `NumPy` + `SciPy` + `Pillow`** | Generates 2048×2048 relief height maps (5×7 serpentine glass U-arches), feathered recess masks, custom vector `LORIS` / `NICHE` silkscreen ink masks, and brushed gold plaque bevels. |
| **Typography & Compositing** | **Pillow (`PIL`) + `libraqm` + `HarfBuzz` + `FreeType`** | Shapes RTL Persian/Dari (`رایحهٔ چوب و عنبر`, `فراتر از عطر`) in `Noto Naskh Arabic` and `WOOD SENSE` in `Bodoni Moda Medium`, plus Lanczos/CAS crisp Full HD upscaling. |
| **Audio Analysis & Beat Sync** | **FFmpeg 7.1 (`librubberband`) + Python Wave/NumPy** | Computes 1 ms kick/bass onset envelopes & autocorrelation BPM, phase-locks studio Creative Commons tracks (`Audial — Arabian Riches` Oud Trap, etc.) to `120.0 BPM`, and adds `-15 dB` 44 Hz sub-cut reinforcement. |
| **Video Encoding & QC** | **FFmpeg (`libx264` High@L4.2 + `aac`) + `ffprobe`** | Exports both **Studio Full HD Master (`CRF 13`, `40.1 Mbps`, `320 kbps` AAC)** and **Social-Ready `< 5 MB` (`2-pass 2360k`, `4.60 MiB`)** vertical `1080 × 1920` MP4s with BT.709 color & `+faststart`. |

---

## 3. Anatomy of the Video: Exactly What the `LORIS — WOOD SENSE` Reel Is Made Of

Every element inside the `15.000 s` (`450` frames @ `30.00 FPS`) commercial video was constructed from these building blocks:

1. **The 3D Perfume Flacon (`source/blender_pkg/bottle_geometry.py`)**:
   - **Outer Crystal Body**: `68.0 mm` width × `37.6 mm` depth × `112.0 mm` shoulder height (`1 : 1.647` aspect ratio), 45° beveled vertical side chamfers, `20.5 mm` heavy solid crystal base, and `2048×2048` procedural 5×7 serpentine U-arch glass relief.
   - **Sculpted Single-Piece Gold Cap**: `27.7 mm` cylindrical collar (`LORIS` debossed) flaring seamlessly into a `57.3 mm` crescent-saddle winged crown (`9.0 mm` vertical flat outer wingtips).
   - **Internal Physics**: Refractive inner glass cavity, champagne-amber perfume liquid with concave meniscus (`z = 104 mm`), curved translucent dip tube, and recessed brushed gold `WOOD SENSE` front plaque.
2. **The 3D Studio & Scent World (`source/blender_pkg/environment_and_lights.py`)**:
   - Gold-ringed obsidian & dark cedar hero pedestal, vertex-displaced charred cedar/oud wood block, raw amber-oud resin crystal (`VolumeAbsorption`), crimson saffron stigma curves, and a 5-area-light animated studio rig (Left Rim, Right Rim, Top Crown Specular Bar, Core Amber Backlight, Front Fill).
3. **The 6-Scene / 450-Frame Choreography (`source/blender_pkg/animation.py` & `compositing_and_typography.py`)**:
   - **`00:00–00:02` (`F001–060`) — Scene 1: The Hook**: Obsidian darkness, golden cap specular sweep, and large top-center **`WOOD SENSE`** (`Bodoni Moda Medium`) smooth left-to-right letter reveal (`F001–035`). Plucked Arabian Oud melody builds tension.
   - **`00:02–00:05` (`F061–150`) — Scene 2: Full Bottle Reveal**: **Main 808 Beat Drop (`2.000s`)** as the complete 3D bottle orbits out of shadow (`-34°` → `+18°`) with glowing amber heart.
   - **`00:05–00:08` (`F151–240`) — Scene 3: Macro Craftsmanship Cuts**: Three beat-locked macro cuts (`5.0s` `NICHE` crystal emboss, `6.0s` brushed gold `WOOD SENSE` plaque, `7.0s` sculpted winged gold cap).
   - **`00:08–00:11` (`F241–330`) — Scene 4: Wood & Amber World**: Macro glide over sculpted cedar, saffron, and glowing amber resin while **`رایحهٔ چوب`** / **`و عنبر`** (`Noto Naskh Arabic`) cascades smoothly top-to-bottom down the upper-left negative space (`F242–285`), followed by architectural cedar monoliths (`F286–330`).
   - **`00:11–00:13` (`F331–390`) — Scene 5: Symmetrical Hero Shot**: Authoritative 85mm dolly push-in with twin crystal rim highlights at peak studio brilliance.
   - **`00:13–00:15` (`F391–450`) — Scene 6: Brand Ending & Seamless Loop**: Centered hero flacon beneath steady top-center **`فراتر از عطر`** (`Noto Naskh Arabic`), dimming smoothly at `F432–450` into exact Frame `0001` loop closure.

---

## 4. Reusable 5-Step Workflow for Any Luxury Product (Perfume, Cosmetics, Watches, Glassware)

When applying this skill to a new luxury product, execute these 5 modular steps:

### Step 1 — Caliper Measurement & 2K Procedural Masks (`generate_textures.py`)
- Measure `width : depth : body_height : cap_height` from an orthographic product photo.
- Generate `2048 × 2048` grayscale height maps for any glass embossing, knurling, or watch-dial guilloché, plus crisp binary/anti-aliased masks for metallic foil or silkscreened logos.

### Step 2 — Parametric `bmesh` CAD & Cycles PBR Shaders (`blender_pkg/`)
- Model outer glass, inner cavity, liquid meniscus, and metallic hardware as separate manifold meshes with `Bevel` + `WeightedNormal` modifiers.
- Keep `cam.data.dof.use_dof = False` (or `f/8+`) when crisp Full HD commercial clarity is required.
- Memory-safe headless rendering rule on `< 2 GB` RAM sandboxes: render sequence frames at `pct=64` (`692 × 1228`) with Cycles `OIDN` denoising + Lanczos/CAS sharpening to `1080 × 1920`, and hero stills at `pct=72` (`778 × 1382`).

### Step 3 — Editorial Typography Rules (`compositing_and_typography.py`)
- Verify `PIL.features.check("raqm")` for RTL scripts (`direction="rtl"`, `language="fa"` or `"ar"`).
- **Luxury Art Direction Rule**: Use **1 large, authoritative headline at a time** in pure negative space — **zero decorative lines, zero dots, zero narrow condensed fonts, and zero unreadable micro-text**.

### Step 4 — Beat-Grid Audio Alignment (`generate_audio.py`)
- Choose a `120.0 BPM` cut grid (`1 beat = 0.500s = 15 frames @ 30 FPS`; `1 bar = 2.000s = 60 frames`).
- Time-stretch studio music cleanly with `ffmpeg -af rubberband=tempo=...:transients=crisp`, detect exact downbeat phase via kick-band (`< 180 Hz`) onset autocorrelation, and align the track's main drop to `Frame 0061` (`2.000s`).

### Step 5 — Dual-Master Encoding & Cloud Publishing
- **Master Archive**: `-c:v libx264 -preset slow -crf 13 -profile:v high -pix_fmt yuv420p -c:a aac -b:a 320k -movflags +faststart`
- **Social / WhatsApp / Fast-Share (`< 5 MB`)**: 2-pass `-b:v 2360k -maxrate 3300k -bufsize 5000k -c:a aac -b:a 192k`

---

## 5. Ready-to-Copy Social & Community Publish Post + Hashtags

Use this caption when sharing the public skill link and video showcase on **LinkedIn, X (Twitter), Instagram Reels, TikTok, YouTube Shorts, or Blender/AI Communities**:

> **How we built a Studio Full-HD 3D Luxury Perfume Commercial (`1080×1920`) 100% from Code — Zero AI Video Distortion**
>
> Instead of AI video generators that melt glass and warp brand typography, we engineered a deterministic **Python + Headless Blender 4.3 Cycles** commercial pipeline on **Arena.ai Agent Mode** and packaged it as a reusable **Public 3D Luxury Product Skill**!
>
> **What the video is made of:**
> - **Parametric 3D `bmesh` Crystal & Gold CAD**: Exact `1 : 1.647` flacon geometry, `IOR 1.525` flint glass refraction, procedural 2K serpentine relief, sculpted champagne-gold winged cap, liquid meniscus (`VolumeAbsorption`), charred cedar, saffron & amber resin.
> - **Neural Ray-Tracing Denoising**: Blender 4.3 Cycles + **Intel OpenImageDenoise (`OIDN`)** for crystal-clear reflections without haze or blur.
> - **Editorial Multilingual Typography**: `Bodoni Moda Medium` + `Noto Naskh Arabic` shaped via HarfBuzz/`libraqm` (`WOOD SENSE` · `رایحهٔ چوب و عنبر` · `فراتر از عطر`).
> - **120 BPM Beat-Locked Sound**: Plucked Middle-Eastern Oud & 808 Luxury Trap (*Audial — Arabian Riches*, CC BY-SA) phase-synced to drop on the exact `0:02` bottle reveal.

### Curated High-Reach Hashtags (Perfume, 3D Glass, CGI & Luxury Product Design)
`#3DProductAnimation` `#PerfumeCommercial` `#Blender3D` `#CyclesRender` `#LuxuryBranding` `#GlassRendering` `#ProductVisualization` `#CGIAdvertising` `#FragranceDesign` `#NichePerfume` `#OudPerfume` `#Cosmetic3D` `#ProceduralModeling` `#PythonForBlender` `#MotionDesign` `#LuxuryPackaging` `#3DAdvertising` `#StudioLighting` `#DigitalCraft` `#AgenticWorkflow` `#OpenSource3D` `#HauteParfumerie`
