# 双轨生图 Prompt 架构与防跑偏修正库（v1.0）

## 一、核心 4 个英文材质流派词（永远锁死）
1. `mid-century modernist constructivist printmaking`
2. `hard-edged low-poly geometric facets`
3. `matte silkscreen Risograph ink grain texture`
4. `ultra-thin architectural compass drafting hairlines`

---

## 二、Master Prompt 模板（方案一 / 方案二共用底座）

将 `[方括号]` 替换为 Step 1 确认后的意象草案与 Step 3 选定的参考母版/色卡：

```text
Match the EXACT artistic style, matte silkscreen/Risograph ink grain texture, hard-edged low-poly geometric facets, subtle halftone dot-matrix shading, and ultra-thin architectural compass drafting hairlines of the attached [REFERENCE_NAME] reference image (create a matching medical atlas series emblem, strictly DO NOT draw [REFERENCE_OBJECT]).
[IF_NON_DEFAULT_PALETTE: Insert IMPORTANT COLOR OVERRIDE from color_palettes_v2.md]

1. Subject & Anatomy: Instantly recognizable stylized [TARGET_MEDICAL_SUBJECT]. [DESCRIBE 2–3 KEY ANATOMICAL LANDMARKS TRANSLATED INTO CLEAN ANGULAR FACETED PLANES, PLUS ANY SLENDER TUBULAR/STRUCTURAL AXIS RENDERED IN THE WARM-SAND HIGHLIGHT TONE]. Completely clean and architectural (NO realistic wet flesh, NO medical gore, NO cartoon outlines).
2. Style & Details: Crisp flat hard-edged polygonal facets separated by razor-thin clean structural fissure gaps, tactile matte silkscreen ink grain INSIDE colored facets only, subtle halftone dot-matrix patch tucked inside one lower shadow facet, ONE delicate ultra-thin partial compass circle arc and subtle orthogonal drafting axis hairlines [OPTIONAL: + 1 TINY DOMAIN-SPECIFIC DRAFTING MOTIF, e.g. ECG zig-zag / concentric feedback rings / synaptic dots]. NO 3D glossy shading, NO soft airbrush gradients, NO neon glow.
3. Strict Locked 2+1 Palette: [PASTE EXACT PALETTE STRING FROM color_palettes_v2.md] — with the single restrained ~8% focal geometric circle/wedge nestled cleanly at [EXACT ANATOMICAL HUB].
4. Background & Framing (CRITICAL): Transparent background (PNG with alpha; or 100% pure solid flat white #FFFFFF background everywhere outside the emblem if transparency is unavailable), 1:1 square, centered isolated emblem filling ~72% of canvas with at least 15% clean empty margin on all 4 sides. ZERO dark backdrop panels, ZERO borders/frames, ZERO cast shadows, ZERO background grain, ZERO text, ZERO letters, ZERO numbers, ZERO watermarks.
```

---

## 三、方案一 vs 方案二交付规范

### 方案一：内置生图工具直出（如 `image-generator` / Nano Banana）
- 若工具支持参考图传入：优先绑定 Step 3 选定的单张参考母版路径（`assets/references/<file>.png`）；
- 若工具仅接受纯文本 Brief：把 Master Prompt 首段改写为纯文本风格锚定句（保留全部 4 个英文流派词 + 精准 HEX 色号 + 纯白底 `#FFFFFF` 约束），生成后再调用 `scripts/normalize_atlas.py` 自动精抠成真透明并输出浅深色质检图。

### 方案二：外接生图 AI 投喂包（ChatGPT / Gemini / 即梦等）
给用户输出以下固定 3 件套（保持简洁、零废话）：
1. **上传参考图（只传这 1 张）**：给出 `assets/references/<匹配母版>.png` 的本地可点击路径；
2. **可直接复制的英文 Prompt**：填好全部槽位的单个代码块；
3. **回传提示**：默认 1:1 高清方图即可，存下来（PNG/JPG 皆可）发回对话，按需一键跑 `normalize_atlas.py` 精抠齐平。

---

## 四、常见跑偏急救修正单句（直接追发给生图 AI）

| 跑偏现象 | 直接追发的英文修正指令 |
| :--- | :--- |
| 意外加了外框、纸边或文字编号 | `Remove all borders, frames, paper edges, text, letters, and numbers completely. Keep ONLY the isolated centered emblem on a clean transparent background.` |
| 铺了黑色/深色背景板 | `Remove the dark background completely. Output ONLY the isolated organ emblem on a clean transparent (or pure flat #FFFFFF white) background with zero backdrop.` |
| 变软、变 3D 渲染或出现写实血肉感 | `Flatten all shading into crisp hard-edged low-poly polygonal facets with matte silkscreen ink grain — strictly remove all 3D glossy highlights, soft gradients, and realistic organic flesh textures.` |
| 换色卡后仍残留母版的红点或岩蓝 | `Strictly remove all leftover terracotta red and slate blue from the reference image; recolor strictly using ONLY these exact HEX codes: [PASTE HEX LIST].` |
| 主体太小或边缘被裁切 | `Recenter the isolated emblem so it fills ~72% of the 1:1 square canvas with at least 15% clean empty margin on all four sides and zero cropped edges.` |
