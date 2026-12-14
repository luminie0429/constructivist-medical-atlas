<div align="center">

# Constructivist Medical Atlas

**An Agent Skill for generating museum-grade, transparent-background constructivist & Risograph medical illustrations — engineered for both Light & Dark UI, slides, and scientific graphics.**

<p>
  <strong>English</strong> · <a href="./README_CN.md">简体中文</a>
</p>

<p>
  <img alt="Version" src="https://img.shields.io/badge/version-v1.1.0-191C22?style=flat-square" />
  <img alt="License" src="https://img.shields.io/badge/license-MIT-4D6376?style=flat-square" />
  <img alt="Agent Skill" src="https://img.shields.io/badge/Agent_Skill-Antigravity_%7C_Claude_Code_%7C_Cursor-D64531?style=flat-square" />
  <img alt="Python" src="https://img.shields.io/badge/Python-3.10%2B-295D68?style=flat-square" />
</p>

<img src="./assets/atlas_showcase.png" alt="Constructivist Medical Atlas — 8 Major Organ Systems in Light & Dark Mode" width="100%" />

</div>

---

## Why This Skill?

Medical visuals often fall into two extremes: overly gory realistic anatomy that triggers discomfort in web UIs, or flat generic icons that lose clinical identity.

**Constructivist Medical Atlas** bridges both worlds with one locked visual language:
- **Architectural Geometry × Clinical Accuracy**: Translates organs, cells, devices, and pathology motifs into crisp hard-edged low-poly planes while preserving unmistakable anatomical landmarks (e.g. 3-lobe right lung / 2-lobe left cardiac notch, J-curve stomach + C-loop duodenum, ECG trace, thyroid feedback rings).
- **Matte Silkscreen / Risograph Texture**: Fine ink grain inside facets, subtle halftone dot-matrix shadows, and ultra-thin compass drafting hairlines — zero glossy 3D plastic, zero cyber blue-purple gradients.
- **True-Alpha Dual-Mode Ready**: Isolated subjects with zero backdrop panels look equally crisp on bone-paper light surfaces and deep charcoal dark mode.
- **Dual-Path Auto-Routing**: Works out of the box whether your agent has a native image-generation tool (Path A) or needs a copy-ready Master Prompt + single shape-matched reference image for ChatGPT / Gemini / Midjourney (Path B).

---

## 8 Built-in Mineral Contrast Palettes (`v1.1`)

Every palette enforces the **70 / 22 / 8 Golden Ratio** (`70%` clean transparent space · `22%` low-saturation mineral structure · `8%` single editorial focal accent) with unexpected yet harmonious Risograph overprint pairings:

<p align="center">
  <img src="./assets/palette_swatches.png" alt="8 Constructivist Mineral Contrast Palettes v1.1" width="100%" />
</p>

| # | Palette | Color Family & Editorial Pairing | 8% Focal Accent |
| :---: | :--- | :--- | :---: |
| **01** | **Signal Vermilion** *(Default)* | Red · Mineral Slate × Warm Sand × Vermilion | `#D64531` |
| **02** | **Saturn Terracotta** | Orange · Deep Plum-Umber × Saturn Sand Gold × Rust Terracotta | `#CE5928` |
| **03** | **Bauhaus Ochre** | Yellow · Prussian Charcoal × Vintage Cream × Mustard Ochre | `#DCA020` |
| **04** | **Plum & Sage** | Green · Dusty Plum Shadow × Sage Mineral × Olive Moss | `#6C9A42` |
| **05** | **Peacock Claret** | Teal · Vintage Peacock Teal × Ochre Sand × Claret Burgundy | `#A33244` |
| **06** | **Prussian Coral** | Blue · Classic Prussian Navy × Warm Sand × Dusty Coral Pink | `#DC6C64` |
| **07** | **Aubergine Gold** | Purple · Smoky Aubergine × Ivory Paper × Antique Pale Gold | `#E2B23B` |
| **08** | **Swiss Monochrome** | B&W · Pure Achromatic Archival Printmaking Ink | `#111111` |

Full HEX specs and anti-color-bleed prompt overrides live in [`references/color_palettes_v2.md`](./references/color_palettes_v2.md).

---

## 6-Step Guided Workflow

```mermaid
flowchart LR
    A["1. Medical Topic"] --> B["2. 4-Line Concept Draft\n& Palette Selection"]
    B --> C["3. User Approval"]
    C --> D["4. Single Shape-Matched\nReference Anchor"]
    D --> E{"5. Dual-Path Generation"}
    E -->|Native Tool| F["Path A: Direct Image Gen"]
    E -->|No Tool / Fallback| G["Path B: Master Prompt\n+ 1 Reference PNG"]
    F --> H["6. 5-Point QA &\nnormalize_atlas.py"]
    G --> H
```

1. **Concept Draft First**: The agent never jumps straight to generation — it drafts a crisp 4-line blueprint (anatomical silhouette, geometric facets, exact placement of the 8% focal hub, and palette choice).
2. **User Sign-off**: Tweak anatomy or pick any of the 8 palettes (`01`–`08`).
3. **Single-Anchor Reference Matching**: Picks **strictly 1** shape-matched transparent PNG from `assets/references/` (8 built-in organ masters) so style stays locked without silhouette bleed.
4. **Auto-Routed Dual-Path Generation**:
   - **Path A**: Calls the agent's native image-generation tool directly (falls back automatically to Path B on quota/503 errors).
   - **Path B**: Outputs a copy-paste English Master Prompt + the exact single reference file path for ChatGPT / Gemini / any web generator.
5. **5-Point Visual QA**: Checks anatomical fidelity, matte low-poly texture, zero text/borders, palette accuracy, and provides one-line drift-fix prompts if needed.
6. **Optional Post-Processing (`scripts/normalize_atlas.py`)**: Auto-detects native RGBA, pure-black JPG, or pure-white JPG, strips backgrounds cleanly without dark/white fringes, normalizes optical body mass (ignoring 1–2px exterior compass hairlines), and exports Retina WebP/PNG + a light/dark QA contact sheet.

---

## Quick Installation

### Option 1 · Agent Skills CLI (Universal)
```bash
npx skills add luminie0429/constructivist-medical-atlas
```

### Option 2 · Clone Directly into Your Agent's Skills Directory

**Antigravity (Global)**
```bash
git clone https://github.com/luminie0429/constructivist-medical-atlas.git ~/.gemini/config/skills/constructivist-medical-atlas
```

**Claude Code (Global)**
```bash
git clone https://github.com/luminie0429/constructivist-medical-atlas.git ~/.claude/skills/constructivist-medical-atlas
```

**Cursor (Project-level)**
```bash
git clone https://github.com/luminie0429/constructivist-medical-atlas.git .cursor/skills/constructivist-medical-atlas
```

### Option 3 · Manual Use (ChatGPT / Gemini Web UI)
No CLI required — simply browse [`references/prompt_architecture_v1.md`](./references/prompt_architecture_v1.md) & [`references/color_palettes_v2.md`](./references/color_palettes_v2.md), attach **1** matching PNG from [`assets/references/`](./assets/references/), and paste the filled Master Prompt.

---

## Usage Examples

Once installed, prompt your agent naturally in **English or Chinese**:

- *"Generate a constructivist medical illustration of a **liver & gallbladder** using palette `02 Saturn Terracotta`."*
- *"Design a transparent constructivist emblem of a **neuron and synapse** in `06 Prussian Coral`."*
- *"帮我生成一张**听诊器**的构成主义医学插图，用 `05 孔雀酒红` 色卡。"*
- *"用默认 `01 信号朱砂` 画一套 **肾单位 / 胰腺 / 脊柱** 系列图谱，并帮我做光学齐平。"*

---

## Post-Processing & Optical Normalization Script

Install lightweight dependencies (`pillow` + `numpy` only — zero external APIs or heavy ML models):

```bash
pip install -r requirements.txt
```

Process a single image or batch-normalize an entire folder of generated emblems:

```bash
python scripts/normalize_atlas.py \
  --input ./raw_images/ \
  --output ./normalized_atlas/ \
  --size 420 \
  --fill 0.80 \
  --format both \
  --qa
```

- **Auto Background Detection**: Handles native RGBA PNGs, black-background flattened JPGs (edge-decontaminated alpha preserving narrow fissures and exterior hairlines), and white-background JPGs (border flood-fill protecting warm-sand interior facets).
- **Optical Mass Alignment**: Uses morphological opening to measure only the solid organ mass (ignoring 1–2px exterior drafting arcs) so every emblem in a multi-card series feels optically identical in size.
- **Dual-Backdrop QA Sheet**: `--qa` generates `qa_light_dark_check.png` displaying every processed asset side-by-side on bone-paper light (`#FCFBF8`) and deep charcoal (`#1A1D23`).

---

## Repository Structure

```text
constructivist-medical-atlas/
├── SKILL.md                                   # Agent Skill entry & 6-step workflow (bilingual triggers)
├── README.md                                  # English documentation
├── README_CN.md                               # Chinese documentation (简体中文)
├── ITERATION_LOG.md                           # Version changelog
├── requirements.txt                           # Python dependencies (pillow, numpy)
├── LICENSE                                    # MIT License
├── assets/
│   ├── atlas_showcase.png                     # 8-organ Light & Dark mode showcase poster
│   ├── palette_swatches.png                   # 8 mineral contrast palettes v1.1 swatch card
│   └── references/                            # 8 lossless, optically normalized transparent PNG anchors
│       ├── 01_respiratory_lungs.png
│       ├── 02_cardiovascular_heart.png
│       ├── 03_digestive_stomach.png
│       ├── 04_urinary_kidneys.png
│       ├── 05_hematologic_erythrocytes.png
│       ├── 06_endocrine_thyroid.png
│       ├── 07_rheumatologic_joint.png
│       └── 08_neurologic_brain.png
├── references/
│   ├── anatomy_translation_guide_v1.md        # 4-step gore-free anatomy translation & anchor routing table
│   ├── color_palettes_v2.md                   # 8 mineral contrast palettes + anti-color-bleed override
│   └── prompt_architecture_v1.md              # Locked 4-keyword Master Prompt + 5 drift-recovery fixes
└── scripts/
    └── normalize_atlas.py                     # Auto alpha matting, optical normalization & QA sheet CLI
```

---

## License

Released under the [MIT License](./LICENSE). Free for personal, academic, educational, and commercial design projects.
