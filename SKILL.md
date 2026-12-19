---
name: constructivist-medical-atlas
description: >-
  Constructivist Medical Atlas Illustration Skill (v1.2) / 构成主义医学图谱插画生成 Skill。
  Trigger whenever the user asks to generate, design, or extend any medical, anatomical, nursing,
  or life-science illustration in a mid-century constructivist / structuralist / low-poly faceted /
  matte Risograph printmaking style with transparent background (organs, systems, cells, tissues,
  medical devices, surgical structures, or pathology emblems).
  Built-in 6-step workflow: 4-line concept draft approval → 8 mineral 70/22/8 editorial palettes
  (default: 01 Signal Vermilion) → zero-drift pure-text generation first (with single shape-matched
  reference fallback for weaker models) → auto-routed dual-path execution (Path A: native image-gen;
  Path B: copy-paste English Master Prompt) → Python lossless transparent matting (incl. enclosed
  compass-arc white pocket removal) & optical-mass normalization.
  支持中英文双语触发与自动跟随用户语言作答。
---

# Constructivist Medical Atlas · 构成主义医学图谱插画 Skill（v1.2）

以**「建筑制图的理性秩序 × 复古丝网印刷微颗粒 × 严谨医学解剖彩蛋」**为核心视觉语言，稳定产出可无痛适配浅色/深色网页、学术 PPT、科普图文与学习卡片的透明底医学独立图腾。

> **视觉门面预览**：
> - 8 大系统浅/深色双模成品总览：[assets/atlas_showcase.png](./assets/atlas_showcase.png)
> - 8 套矿物构成主义色卡总览：[assets/palette_swatches.png](./assets/palette_swatches.png)

---

## 一、按需加载参考模块

1. **解剖转译与单锚点参考图匹配（Step 1 必读）**：[references/anatomy_translation_guide_v1.md](./references/anatomy_translation_guide_v1.md)
2. **8 套 70/22/8 矿物撞色卡与防串色规则（换色时必读）**：[references/color_palettes_v2.md](./references/color_palettes_v2.md)
3. **双轨生图 Prompt 骨架（v2.0 纯文本零串形优先 + 兜底锚点与急救词，Step 3 必读）**：[references/prompt_architecture_v2.md](./references/prompt_architecture_v2.md)（旧版归档：`prompt_architecture_v1.md`）
4. **一键透明精抠（含闭合环内白腔剔除）+ 光学体量齐平后处理脚本（Step 6 调用）**：[scripts/normalize_atlas.py](./scripts/normalize_atlas.py)
5. **版本迭代日志**：[ITERATION_LOG.md](./ITERATION_LOG.md)

---

## 二、标准六步执行流程

### Step 1 · 提炼「意象草案」（禁止跳过直接生图）
收到用户主题（如“帮我画一张肝脏/胰腺/听诊器/肾单位/新冠病毒的医学结构主义插图”）后，先读取 [anatomy_translation_guide_v1.md](./references/anatomy_translation_guide_v1.md)，用极简 4 行输出**意象草案**供用户确认：
1. **解剖主体与识别特征**：用什么视角与**具象核心解剖/器物标志**保证 0.3 秒一眼可辨（彻底去血肉恐怖谷，转为建筑/器物几何语言；避免空泛抽象隐喻）；
2. **构成与材质骨架**：多面体切面分区、暖砂导流管/主轴、局部半色调网点区、带小方端点的极细圆规辅助线或轨道环；
3. **8% 焦点色落点**：唯一的几何焦点圆/切面落在哪个核心生理/病理枢纽；
4. **配色方案**：默认 **`01 信号朱砂（招牌冷灰蓝×朱砂红）`**，顺带一行列出可切换的其余 7 套撞色矿物卡供选（`02 土星陶橙 / 03 铬金赭黄 / 04 灰紫松绿 / 05 孔雀酒红 / 06 普鲁士珊瑚 / 07 暗梅鎏金 / 08 瑞士炭墨`），并附 [palette_swatches.png](./assets/palette_swatches.png) 供直观挑色。

### Step 2 · 用户修改与拍板
按用户反馈微调解剖细节、构图动势或色卡编号，直至用户确认意象草案。

### Step 3 · 生图模式路由（纯文本零串形优先 → 单锚点兜底）
读取 [prompt_architecture_v2.md](./references/prompt_architecture_v2.md) 组装英文 Master Prompt：
- **模式 A（默认首选 · 纯文本零串形）**：面向 GPT-image-2.6 等现代强指令生图模型，**不上传任何器官参考图**，直接通过 4 大英文材质流派词 + 精确 6 色 HEX + 半色调网点 + 带小方端点圆规细弧 + 纯白 `#FFFFFF` 底锁死风格，彻底杜绝“图生图串形/原轮廓换色”干扰；
- **模式 B（弱模型/漂移兜底 · 单锚点参考图）**：仅当纯文本风格偏软、丢失丝网颗粒时，从 [assets/references/](./assets/references/) 中严格只选 **1 张** 形态最接近的母版，并在 Prompt 首句声明 `CREATE A BRAND-NEW ILLUSTRATION FROM SCRATCH, DO NOT TRACE REFERENCE SHAPE`（换色时叠加 [color_palettes_v2.md](./references/color_palettes_v2.md) 的防串红声明）。

### Step 4 · 自动双轨路由生图（方案一 / 方案二）
意象草案确认后，**自动检测当前环境能力**并路由，无需多问废话：
- **方案一（内置生图工具直出）**：当前会话存在可用生图工具（如 `image-generator` / Nano Banana），且用户未要求外接生图时，按 [prompt_architecture_v2.md](./references/prompt_architecture_v2.md) 组装完整 Brief 并直接调用工具生成。
  - 若遇到服务端 503 满载、限额或调用失败，**立即透明告知并无缝切入方案二**。
- **方案二（外接生图 AI 投喂包）**：当前环境无生图工具、工具报错或用户主动要求发给 GPT-image-2.6 / Gemini / 即梦等网页端生成时，直接交付开箱即用的**纯文本零串形英文 Prompt**（默认无需传参考图；仅当某模型纯文本跑偏时再按需附单张参考图路径），并提醒拿到图后（PNG/JPG、透明底/白底/黑底皆可）直接回传进入 Step 6。

### Step 5 · 视觉质检（收到成品图后必检）
先用看图能力或肉眼过 5 项硬指标：
- [ ] 解剖特征一眼可辨、无医学硬伤、无血肉恐怖感；
- [ ] 保持硬边低多面体切面 + 复古丝网颗粒 + 极细圆规线，无 3D 光泽/卡通粗描边；
- [ ] 无多余文字、字母、数字、外框、投影或水印；
- [ ] 严格命中目标色卡（换色时未残留蓝灰或旧朱砂红）；
- [ ] 若出现轻微跑偏，直接取用 [prompt_architecture_v2.md](./references/prompt_architecture_v2.md) 的单句修正词重出。

### Step 6 ·（可选）一键透明精抠与光学体量齐平
需要用于网页、PPT 或成套系列拼图时，直接运行内置脚本 [scripts/normalize_atlas.py](./scripts/normalize_atlas.py)：
```bash
python scripts/normalize_atlas.py --input <原图或文件夹> --output <输出目录> --size 420 --fill 0.80 --format both --qa
```
脚本自动完成：
1. 自动识别原生透明 RGBA / 纯黑底无黑边抠图 / 纯白底**外圈漫水 + 闭合圆规环内纯白空腔剔除**（精准保护内部暖砂/象牙着色切面与切面间细缝，浅/深色双模零白块残留）；
2. 过滤 1–2px 外围圆规细线，按**实心器官主体轮廓**居中归一化，保证同系列所有图视觉大小齐平；
3. 导出高清轻量 WebP / PNG，并生成浅/深色双底质检图 `qa_light_dark_check.png`。

---

## 三、核心视觉硬红线（全场景不可违背）
1. **单图纯主体、零背景块**：严禁铺设深黑太空底、色块矩形底或装饰画框；
2. **严守 70/22/8 矿物色系**：禁止高饱和蓝紫赛博渐变、霓虹外发光与高饱和彩虹糖果色；
3. **零文字零水印**：图面绝不出现任何中英文标题、数字编号或角标。
