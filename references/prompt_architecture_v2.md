# 双轨生图 Prompt 架构与防跑偏修正库（v2.0 · 纯文本零串形升级版）

> **v2.0 核心实战突破**：实测发现，前沿强模型（如 **GPT-image-2.6** / 新一代多模态图像模型）在附带单张器官参考图时，极易激活「图生图原轮廓改色模式」，导致新主题被强行画成参考图的轮廓（例如传了胃图，画儿科主题也被强行画成一只换色胃）。  
> 相反，只要把 **4 大英文材质流派词 + 精确 6 色 HEX + 半色调网点 + 带小方端点圆规细弧 + 纯白 `#FFFFFF` 底** 锁死在纯文本 Prompt 里，**不传任何参考图即可 100% 稳定复现全套构成主义版画基因**，彻底消灭串形并省去逐张挑图的时间！

---

## 一、核心 4 个英文材质流派词（永远锁死）
1. `mid-century modernist constructivist printmaking`
2. `hard-edged low-poly geometric facets`
3. `matte silkscreen Risograph ink grain texture`
4. `ultra-thin architectural compass drafting hairlines`

---

## 二、模式 A：纯文本零串形 Master Prompt（默认首选 · GPT-image-2.6 / 前沿模型适用）

**适用条件**：GPT-image-2.6、新款 DALL·E / Imagen / Nano Banana 等强指令遵循模型。**无需上传任何参考图**，将 `[方括号]` 替换为 Step 1 确认后的意象草案与 [color_palettes_v2.md](./color_palettes_v2.md) 色卡段即可：

```text
Create a standalone mid-century modernist constructivist medical atlas emblem illustration from scratch.

1. Subject & Composition: An instantly recognizable stylized [TARGET_MEDICAL_SUBJECT]. [DESCRIBE 2–3 CONCRETE ANATOMICAL OR DEVICE LANDMARKS TRANSLATED INTO 7–12 CRISP ANGULAR LOW-POLY FACETED MINERAL PLANES, PLUS ANY SLENDER TUBULAR/STRUCTURAL AXIS RENDERED IN THE WARM-SAND HIGHLIGHT TONE]. Completely clean architectural modernist printmaking — ZERO realistic wet flesh, ZERO medical gore, ZERO human faces/eyes, ZERO cartoon outlines.
2. Artistic Style & Texture (STRICT): Mid-century modernist constructivist printmaking, hard-edged low-poly geometric facets separated by razor-thin clean white structural fissure gaps, tactile matte silkscreen Risograph ink grain texture INSIDE colored facets ONLY, one subtle halftone dot-matrix shading patch tucked inside a lower shadow facet, plus ONE delicate ultra-thin architectural compass circle arc with fine orthogonal drafting hairlines and tiny square endpoints [OPTIONAL: + 1 TINY DOMAIN-SPECIFIC DRAFTING MOTIF, e.g. ECG zig-zag / calibration ticks / concentric barrier arcs / synaptic dots]. Strictly flat matte 2D printmaking — ZERO 3D glossy shading, ZERO soft airbrush gradients, ZERO neon glow.
3. Strict Locked 2+1 Mineral Palette ([PALETTE_NAME]): [PASTE EXACT PALETTE STRING & HEX CODES FROM color_palettes_v2.md] — with the single restrained ~8% solid geometric focal circle/wedge nestled cleanly at [EXACT ANATOMICAL HUB]. [ADD NEGATIVE COLOR GUARD, e.g. ZERO slate-blue, ZERO bright red, ZERO rainbow colors.]
4. Background & Framing (CRITICAL): 100% pure solid flat white #FFFFFF background everywhere outside the emblem (or transparent PNG with alpha), 1:1 square, centered isolated emblem filling ~72% of canvas with at least 15% clean empty margin on all 4 sides. ZERO dark backdrop panels, ZERO borders/frames, ZERO cast shadows, ZERO background grain, ZERO text, ZERO letters, ZERO numbers, ZERO watermarks.
```

> **选型秘诀（防抽象翻车）**：描述主体时尽量给**具象几何构造**（例如“大小两枚无五官圆头 + 弧形环抱剪影”“三组递增阶梯柱 + 斜上曲线”“倒置多级分叉气管 + 独立菱形肺泡囊”），避免只写“抽象双弧”“抽象生命感”等模糊隐喻。

---

## 三、模式 B：单锚点参考图兜底模板（仅在弱模型/风格漂移时启用）

仅当所用生图模型纯文本跑不出复古丝网颗粒或切面质感时，才按 [anatomy_translation_guide_v1.md](./anatomy_translation_guide_v1.md) 挑选 **1 张** 形态最接近的透明母版（`assets/references/*.png`），并在首段强制声明防描边：

```text
CREATE A BRAND-NEW ILLUSTRATION FROM SCRATCH (DO NOT edit, trace, or keep ANY silhouette, contour, or organ shape from the attached reference — use the attached [REFERENCE_NAME] image STRICTLY as a texture/grain/line-style swatch ONLY; strictly DO NOT draw [REFERENCE_OBJECT]).
[IF_NON_DEFAULT_PALETTE: Insert IMPORTANT COLOR OVERRIDE from color_palettes_v2.md]

1. Subject & Composition: ...
2. Artistic Style & Texture (STRICT): ...
3. Strict Locked 2+1 Mineral Palette: ...
4. Background & Framing (CRITICAL): ...
```

---

## 四、常见跑偏急救修正单句（直接追发给生图 AI）

| 跑偏现象 | 直接追发的英文修正指令 |
| :--- | :--- |
| 传参考图后被强行画成参考图轮廓（串形） | **立即改用模式 A（不传参考图纯文本重跑）**；或追发：`Discard the silhouette of the reference image completely and draw a brand-new [TARGET] from scratch.` |
| 意外加了外框、纸边或文字编号 | `Remove all borders, frames, paper edges, text, letters, and numbers completely. Keep ONLY the isolated centered emblem on a pure flat #FFFFFF white background.` |
| 铺了黑色/深色背景板 | `Remove the dark background completely. Output ONLY the isolated emblem on a pure flat #FFFFFF white (or transparent) background with zero backdrop.` |
| 变软、变 3D 渲染或出现写实血肉感 | `Flatten all shading into crisp hard-edged low-poly polygonal facets with matte silkscreen ink grain — strictly remove all 3D glossy highlights, soft gradients, and realistic organic textures.` |
| 换色卡后仍残留蓝灰或旧朱砂红 | `Strictly remove all leftover slate blue and bright vermilion red; recolor strictly using ONLY these exact HEX codes: [PASTE HEX LIST].` |
| 主体太小或边缘被裁切 | `Recenter the isolated emblem so it fills ~72% of the 1:1 square canvas with at least 15% clean empty margin on all 4 sides and zero cropped edges.` |
