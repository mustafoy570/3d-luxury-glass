# Asset Sources, Fonts, Audio & Provenance Documentation

## Project: **LORIS NICHE — WOOD SENSE (70 ml)** — 15-Second 3D Commercial Reel

Every visual, 3D, typographic, and sonic asset used in the final rendered deliverables (`LORIS_WOOD_SENSE_REEL.mp4`, `LORIS_WOOD_SENSE_POSTER.png`, and `LORIS_WOOD_SENSE_CONTACT_SHEET.jpg`) was either **built and ray-traced deterministically from scratch via code** or rendered using **open-source SIL Open Font License (OFL 1.1)** fonts.

**Zero stock videos, zero AI video generation models, zero copyrighted music tracks, and zero pasted 2D product cutouts were used in the rendered video.**

---

## 1. Visual Reference Photographs (Used Strictly for Proportion Measurement & Brand Verification Only)

The following official LORIS Parfum product photographs were inspected during pre-production solely to measure exact millimeter/pixel ratios, cap saddle curvature, raised glass U-arch counts, custom `LORIS` / `NICHE` / `WOOD SENSE` letterforms, and liquid/metallic RGB values. **None of these external images are composited or embedded inside the final rendered video or poster** — the bottle in the commercial is a 100% full-3D parametric `bmesh` reconstruction ray-traced in Blender 4.3 Cycles.

| File in Workspace | Source URL | Original Dimensions | Role / Usage Rights |
| :--- | :--- | :--- | :--- |
| `source/references/loris_official_wood_sense.png` | `https://lorisparfum.com/cdn/shop/files/NICHE_Wood_Sense.png?v=1756841482` | `1000 × 1000 px` | Official Loris Parfum global product listing (`lorisparfum.com`). Used strictly as visual proportion & note verification reference (Cypress leaf, Saffron, Cardamom / Bulgarian Rose, Coconut / Oud, Cedar, Leather). Not embedded in final deliverables. |
| `source/references/loris_at_wood_sense_2.png` | `https://lorisparfum.at/cdn/shop/files/3_1.webp` | `1080 × 1080 px` | Official Loris Parfum Austria isolated front elevation (`lorisparfum.at`). Used strictly for sub-pixel orthographic caliper measurements (`W=261 px`, `H=602 px`, cap collar/wing ratios, plaque bezel geometry). Not embedded in final deliverables. |
| `source/references/loris_at_wood_sense_1.png` | `https://lorisparfum.at/cdn/shop/files/yeni-wood-sense-web.webp` | `1080 × 1080 px` | Official Loris Parfum Austria packaging & bottle photograph. Used strictly to verify matte charcoal/gold palette and `EXTRACT PARFUM` nomenclature. Not embedded in final deliverables. |
| `image-search/loris-niche-parfum-70ml-instagram-photo--4.png` | Official Loris Niche 3/4 angled studio photograph | `1080 × 1350 px` | Used strictly to verify 3/4 flacon depth (`~0.48 W`), 45° vertical side chamfer facets, boat/prow cap diamond profile, and side-wall arch relief. Not embedded in final deliverables. |

---

## 2. Procedural 3D Textures & Brand Relief Masks (100% Original Code-Generated)

Generated deterministically by `/home/user/source/generate_textures.py` into `/home/user/source/assets/textures/`:

| Generated Texture Asset | Dimensions | License / Rights | Purpose in 3D Scene |
| :--- | :--- | :--- | :--- |
| `glass_emboss_height.png` | `2048 × 2048 px` (16-bit/8-bit linear) | 100% Original Code (Full Commercial Rights) | Front recessed crystal panel relief height map: 5 horizontal rows × 7 connected double-contour serpentine U-arches (`∩`/`∪`), routed cleanly around the `WOOD SENSE` plaque recess. |
| `glass_emboss_back_height.png` | `2048 × 2048 px` | 100% Original Code | Rear & beveled side-wall crystal arch relief height map. |
| `front_recess_mask.png` | `2048 × 2048 px` | 100% Original Code | Smoothly feathered spatial window isolating bump relief to the recessed front crystal panel. |
| `front_ink_mask.png` | `2048 × 2048 px` | 100% Original Code | High-resolution silkscreen mask driving a zero-specular carbon-black `ShaderNodeBsdfDiffuse` mix on the outer glass for the custom geometric `NICHE` wordmark (with circular crossbar `e`) and lower `LORIS` stencil-split logo. |
| `plaque_text_mask.png` & `plaque_bevel_height.png` | `2048 × 1024 px` | 100% Original Code | Shader-mix mask and bevel map for the recessed brushed champagne-gold `WOOD SENSE` metallic plaque. |
| `collar_loris_mask.png` | `2048 × 512 px` | 100% Original Code | Cylindrical UV mask for the debossed/engraved `LORIS` wordmark on the satin champagne-gold atomizer collar. |

---

## 3. Fonts & Typography Licenses (Verified Commercial & Social Media Redistribution Rights)

All fonts used for Dari/Persian RTL shaping and English editorial typography are licensed under the **SIL Open Font License, Version 1.1 (OFL-1.1)**, which explicitly permits **free commercial use, broadcast, social media video embedding, modification, and redistribution**.

| Font Family | Files Used | Designer / Foundry | Source URL | License | Usage in Project |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Bodoni Moda** | `source/assets/fonts/BodoniModa-Variable.ttf` | Indestructible Type (Owen Earl) | `https://github.com/google/fonts/tree/main/ofl/bodonimoda` | **SIL Open Font License 1.1** (`OFL-1.1`) | Used (`Medium`, optical size `72pt`) for the large editorial `WOOD SENSE` left-to-right title reveal in Scene 01 and on `LORIS_WOOD_SENSE_POSTER.png`. |
| **Noto Naskh Arabic** | `source/assets/fonts/NotoNaskhArabic-Variable.ttf` | Google Noto Project / Monotype | `https://github.com/google/fonts/tree/main/ofl/notonaskharabic` | **SIL Open Font License 1.1** (`OFL-1.1`) | Used with HarfBuzz / `libraqm` (`direction="rtl"`, `language="fa"`) for the large editorial Dari fragrance notes (`رایحهٔ چوب و عنبر`) cascading down the left in Scene 04 and the closing headline (`فراتر از عطر`) in Scene 06 and on `LORIS_WOOD_SENSE_POSTER.png`. |
| **Vazirmatn** | `source/assets/fonts/Vazirmatn-Regular.ttf`, `Vazirmatn-Light.ttf`, `Vazirmatn-Medium.ttf`, `Vazirmatn-Bold.ttf` | Saber Rastikerdar / Vazirmatn Project | `https://github.com/rastikerdar/vazirmatn` | **SIL Open Font License 1.1** (`OFL-1.1`) | Bundled in `source/assets/fonts/` as an additional verified OFL Persian/Dari typeface. |
| **Montserrat** | `source/assets/fonts/Montserrat-Variable.ttf` | Julieta Ulanovsky, Sol Matas, Juan Pablo del Peral, Jacques Le Bailly | `https://github.com/JulietaUla/Montserrat` (via Google Fonts OFL repository) | **SIL Open Font License 1.1** (`OFL-1.1`) | Used for tracked luxury English sub-branding (`NICHE — WOOD SENSE`), subtle Scene 04 scent-note caption (`CYPRESS · SAFFRON · OUD · CEDAR`), poster edition line (`70 ML · EXTRACT PARFUM`), and contact sheet technical annotations. |
| **Cormorant Garamond** & **Cinzel** | `source/assets/fonts/CormorantGaramond-Regular.ttf`, `Cinzel-Variable.ttf` | Christian Thalmann (Catharsis Fonts) / Natanael Gama | Google Fonts (`github.com/google/fonts`) | **SIL Open Font License 1.1** (`OFL-1.1`) | Bundled in `source/assets/fonts/` as verified OFL editorial serif alternatives. |

---

## 4. Music & Beat-Synced Luxury Soundtracks (4 Verified Creative Commons Commercial Editions)

All 4 commercial reel editions (`< 5 MB` each, `1080×1920`, `30 FPS`, `120.0 BPM`) use authentic studio-recorded Creative Commons instrumental tracks from **Wikimedia Commons**, time-locked (`rubberband` phase-coherent stretch where needed) to `120.0 BPM` (`0.500s` per beat / `2.000s` per bar) so that the musical phrasing and bass drops hit directly on every editorial cut (`0.00s` Hook, `2.00s` Full Bottle Reveal Drop, `5.00s` / `6.00s` / `7.00s` Macro Cuts, `8.00s` Wood & Amber Cascade, `9.50s` Monoliths, `11.00s` Hero Push-In, and `13.00s` Brand Ending):

| Reel Edition | Artist & Track | Source URL | License | Tempo & Sync |
| :--- | :--- | :--- | :--- | :--- |
| **`LORIS_WOOD_SENSE_01_DEEP_HOUSE.mp4`** (`4.83 MB`) | **Stoto** — *Still Can't Sleep* | `https://commons.wikimedia.org/wiki/File:Stoto_-_Still_Can%27t_Sleep.opus` | **CC BY 3.0** | Native `120.0 BPM` (`66.184s–81.184s`: 2.0s atmospheric synth build into heavy `2.00s` deep-house bassline drop). |
| **`LORIS_WOOD_SENSE_02_NIGHT_AESTHETICS.mp4`** (`4.83 MB`) | **C152** — *night aesthetics* | `https://commons.wikimedia.org/wiki/File:C152_-_night_aesthetics.opus` | **CC BY-SA 3.0** | Native `120.0 BPM` (`62.059s–77.059s`: low-pass filter reveal opening into crisp viral TikTok night-luxury phonk drop at `2.00s`). |
| **`LORIS_WOOD_SENSE_03_FUTURE_GARAGE.mp4`** (`4.82 MB`) | **MokkaMusic** — *Infinity Spin (Deep Future Garage)* | `https://commons.wikimedia.org/wiki/File:MokkaMusic_-_Infinity_Spin_(Deep_Future_Garage).ogg` | **CC BY 3.0** | `130 -> 120.0 BPM` (`rubberband` crisp transient stretch, `46.107s–61.107s`: 2.0s garage filter break into `2.00s` sub-bass groove). |
| **`LORIS_WOOD_SENSE_04_ARABIAN_OUD_TRAP.mp4`** (`4.82 MB`) | **Audial** — *Arabian Riches* | `https://commons.wikimedia.org/wiki/File:Audial_-_Arabian_Riches.ogg` | **CC BY-SA 3.0** | `110 -> 120.0 BPM` (`rubberband` crisp transient stretch, `124.801s–139.801s`: 2.0s Middle-Eastern oud melody into `2.00s` 808 luxury trap drop). |
