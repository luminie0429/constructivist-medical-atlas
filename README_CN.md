<div align="center">

# Constructivist Medical Atlas · 构成主义医学图谱插画 Skill

**专为浅色/深色双模网页 UI、学术 PPT 与医学科普打造的「构成主义 × 复古丝网版画」透明底医学插画 Agent Skill。**

<p>
  <a href="./README.md">English</a> · <strong>简体中文</strong>
</p>

<p>
  <img alt="Version" src="https://img.shields.io/badge/version-v1.1.0-191C22?style=flat-square" />
  <img alt="License" src="https://img.shields.io/badge/license-MIT-4D6376?style=flat-square" />
  <img alt="Agent Skill" src="https://img.shields.io/badge/Agent_Skill-Antigravity_%7C_Claude_Code_%7C_Cursor-D64531?style=flat-square" />
  <img alt="Python" src="https://img.shields.io/badge/Python-3.10%2B-295D68?style=flat-square" />
</p>

<img src="./assets/atlas_showcase.png" alt="构成主义医学图谱 8 大系统浅深双模展示海报" width="100%" />

</div>

---

## 为什么做这个 Skill？

医学插画常陷入两难：写实解剖图带血肉恐怖感，贴进复习网页或科普卡片容易劝退；普通扁平简笔画又丢掉了临床识别度与学术质感。

**Constructivist Medical Atlas** 用一套锁死的视觉语言同时解决这两个痛点：
- **建筑几何 × 严谨解剖彩蛋**：将器官、细胞、医疗器械与病理机制转译为干净的硬边低多面体切面，同时精准保留核心解剖标志（如右肺三叶/左肺二叶与心切迹、胃 J 形弯与十二指肠 C 形框、极细 ECG 心电折线、甲状腺负反馈圆环）。
- **复古丝网 / Risograph 版画质感**：切面内嵌细腻哑光油墨颗粒、局部半色调网点阴影与极细圆规制图辅助线——零 3D 塑料反光、零廉价蓝紫赛博渐变。
- **真透明底、浅深双模通吃**：纯主体零背景块，放到骨纸浅色卡片或炭黑深色模式里都像美术馆版画一样融洽。
- **双轨自动路由生图**：当前智能体有内置生图工具时自动直出（方案一）；无工具、限额报错或用户想用 ChatGPT / Gemini 网页端生图时，自动交付精准英文 Prompt + 单张按形匹配的透明参考母版（方案二）。

---

## 内置 8 套构成主义矿物撞色卡（`v1.1`）

全部色卡严守 **2+1 黄金配色法（70% 透明留白/骨纸底 · 22% 低饱和矿物结构色阶 · 8% 单一撞色焦点）**，融入复古版画**「意料之外，情理之中」**的冷暖套印张力：

<p align="center">
  <img src="./assets/palette_swatches.png" alt="8 套构成主义矿物撞色卡 v1.1" width="100%" />
</p>

| 编号 | 色卡名称 | 色系与撞色配方 | 8% 焦点色 |
| :---: | :--- | :--- | :---: |
| **01** | **信号朱砂** *(默认招牌)* | 红 · 冷灰蓝 × 暖砂 × 朱砂红 | `#D64531` |
| **02** | **土星陶橙** | 橙 · 深紫褐 × 沙金 × 焦陶锈橙 | `#CE5928` |
| **03** | **铬金赭黄** | 黄 · 深普蓝炭 × 奶油米 × 芥末黄 | `#DCA020` |
| **04** | **灰紫松绿** | 绿 · 暗灰紫影 × 脏松绿 × 橄榄黄绿 | `#6C9A42` |
| **05** | **孔雀酒红** | 青 · 孔雀青绿 × 土黄砂 × 复古酒红 | `#A33244` |
| **06** | **普鲁士珊瑚** | 蓝 · 普鲁士深蓝 × 沙黄 × 珊瑚粉 | `#DC6C64` |
| **07** | **暗梅鎏金** | 紫 · 暗梅紫灰 × 象牙白 × 柔和淡金 | `#E2B23B` |
| **08** | **瑞士炭墨** | 黑白灰 · 纯无彩色版画炭墨 | `#111111` |

完整 HEX 色号、英文 Prompt 注入段与换色防串红覆盖指令详见 [`references/color_palettes_v2.md`](./references/color_palettes_v2.md)。

---

## 完整 6 步工作流

```mermaid
flowchart LR
    A["1. 提出医学主题"] --> B["2. 4 行意象草案\n+ 挑色卡"]
    B --> C["3. 用户确认微调"]
    C --> D["4. 按形匹配单张\n透明母版"]
    D --> E{"5. 双轨自动路由"}
    E -->|内置生图工具| F["方案一：工具直出"]
    E -->|外接 AI / 自动降级| G["方案二：英文 Prompt\n+ 单张参考 PNG"]
    F --> H["6. 五项质检 &\nnormalize_atlas.py"]
    G --> H
```

1. **先出意象草案，不盲目生图**：每次先给 4 行简明草案（解剖识别点、多面体构成与暖砂主干、8% 焦点色落点、色卡建议）。
2. **用户拍板**：按需微调解剖细节或切换 `01`～`08` 任意色卡。
3. **单锚点母版按形匹配**：从内置 8 张真透明母版（`assets/references/`）中**严格只选 1 张形态最接近的参考图**，锁死画风且防止轮廓串味。
4. **双轨自动路由生图**：
   - **方案一**：检测到可用内置生图工具直接调用（如遇 503/限额自动切方案二）；
   - **方案二**：一键输出可直接复制给 ChatGPT / Gemini / 即梦的英文 Master Prompt + 单张参考图路径。
5. **五项硬指标质检**：逐项核验解剖准确度、哑光丝网颗粒、零文字零外框与色卡命中率，并提供 5 句高频跑偏急救修正词。
6. **可选一键精抠与光学齐平（`scripts/normalize_atlas.py`）**：自动识别原生透明 PNG、纯黑底 JPG 或纯白底 JPG，无黑/白边精抠并过滤外围 1–2px 圆规细线按实心器官体量光学居中齐平，同步输出浅/深双底质检图。

---

## 快速安装

### 方式一：Agent Skills CLI（通用一键安装）
```bash
npx skills add luminie0429/constructivist-medical-atlas
```

### 方式二：直接克隆到对应客户端的 Skills 目录

**Antigravity（全局）**
```bash
git clone https://github.com/luminie0429/constructivist-medical-atlas.git ~/.gemini/config/skills/constructivist-medical-atlas
```

**Claude Code（全局）**
```bash
git clone https://github.com/luminie0429/constructivist-medical-atlas.git ~/.claude/skills/constructivist-medical-atlas
```

**Cursor（项目级）**
```bash
git clone https://github.com/luminie0429/constructivist-medical-atlas.git .cursor/skills/constructivist-medical-atlas
```

### 方式三：零门槛手动用法（直接配合 ChatGPT / Gemini 网页端）
无需任何命令行，直接翻看 [`references/prompt_architecture_v1.md`](./references/prompt_architecture_v1.md) 和 [`references/color_palettes_v2.md`](./references/color_palettes_v2.md)，从 [`assets/references/`](./assets/references/) 挑 **1 张** 形态最接近的母版上传，粘贴填好的英文 Prompt 即可稳定出图。

---

## 对话触发示例（中英文皆可）

装好后直接跟 AI 说：
- 「帮我生成一张**肝脏和胆囊**的构成主义医学插图，用 `02 土星陶橙` 色卡」
- 「画一个透明底的**神经元突触**结构主义图腾，配色用 `06 普鲁士珊瑚`」
- 「用默认 `01 信号朱砂` 扩展一套**听诊器 / 肾单位 / 胰腺**配图，顺便帮我跑光学齐平」
- *"Generate a constructivist medical illustration of a **mitochondrion** in `07 Aubergine Gold`."*

---

## 一键透明精抠与光学体量齐平脚本

仅依赖 `pillow` 与 `numpy`（零外部 API、零大模型权重下载）：

```bash
pip install -r requirements.txt
```

单图或整目录批量处理：

```bash
python scripts/normalize_atlas.py \
  --input ./raw_images/ \
  --output ./normalized_atlas/ \
  --size 420 \
  --fill 0.80 \
  --format both \
  --qa
```

- **三种底图自动识别**：原生透明 RGBA 无损保留；纯黑底 JPG 边缘去色溢精抠（保留内部叶间裂与外围圆规细线）；纯白底 JPG 外圈漫水精抠（保护内部暖砂/象牙浅色块不被误抠）。
- **实心体量光学对齐**：用形态学开运算剥离 1–2px 外围圆规线后仅测量实心器官边界，让一整套卡片排在一起视觉大小完全齐平。
- **双底质检表**：加 `--qa` 自动生成 `qa_light_dark_check.png`，一眼检查每张图在浅骨纸底（`#FCFBF8`）和深炭底（`#1A1D23`）的边缘干净度。

---

## 仓库目录结构

```text
constructivist-medical-atlas/
├── SKILL.md                                   # Agent Skill 入口与 6 步工作流（中英双语触发）
├── README.md                                  # 英文说明文档
├── README_CN.md                               # 中文说明文档
├── ITERATION_LOG.md                           # 版本迭代日志
├── requirements.txt                           # Python 依赖（pillow, numpy）
├── LICENSE                                    # MIT 开源协议
├── assets/
│   ├── atlas_showcase.png                     # 8 大系统浅/深双模展示海报
│   ├── palette_swatches.png                   # 8 套矿物撞色卡 v1.1 预览图
│   └── references/                            # 8 张光学齐平真透明 PNG 参考母版
│       ├── 01_respiratory_lungs.png
│       ├── 02_cardiovascular_heart.png
│       ├── 03_digestive_stomach.png
│       ├── 04_urinary_kidneys.png
│       ├── 05_hematologic_erythrocytes.png
│       ├── 06_endocrine_thyroid.png
│       ├── 07_rheumatologic_joint.png
│       └── 08_neurologic_brain.png
├── references/
│   ├── anatomy_translation_guide_v1.md        # 四步去恐怖谷解剖转译法 & 单锚点路由表
│   ├── color_palettes_v2.md                   # 8 套矿物撞色卡库 & 换色防串红指令
│   └── prompt_architecture_v1.md              # 锁死 4 流派词 Master Prompt & 跑偏急救句库
└── scripts/
    └── normalize_atlas.py                     # 通用透明精抠 + 光学齐平 + 双底质检 CLI
```

---

## 开源协议

基于 [MIT License](./LICENSE) 开源，欢迎自由用于个人学习笔记、科研演示、医学科普与商业视觉项目。
