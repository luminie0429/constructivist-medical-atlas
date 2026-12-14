# 8 套构成主义矿物撞色卡库（v1.1）

> 所有色卡严格遵循 **2+1 黄金配色法（70% 透明留白/骨纸底 + 22% 低饱和矿物结构色阶 + 8% 单一焦点点睛色）**，并融入复古丝网版画**「意料之外，情理之中」**的冷暖微撞色逻辑，严禁高饱和蓝紫赛博渐变与霓虹发光，确保浅色纸底与深色暗黑底双模皆具出版物级质感。

可视化色卡总览：[../assets/palette_swatches.png](../assets/palette_swatches.png)

---

## 一、8 套色卡速查表（红 / 橙 / 黄 / 绿 / 青 / 蓝 / 紫 / 黑白灰）

| 编号 | 色卡名称 | 色系与撞色配方 | 22% 矿物结构 4 阶（深→浅） | 辅助管道/高光暖砂 | 8% 唯一焦点色 | 典型适用场景 |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **01** | **信号朱砂（默认招牌）**<br>*Signal Vermilion* | **红** · 冷灰蓝 × 暖砂 × 朱砂红 | `#293642` · `#4D6376` · `#879EB0` · `#BDCAD5` | `#DFD4C2` | `#D64531` | 通用临床医学、内科/外科/急救、学术网站主视觉 |
| **02** | **土星陶橙**<br>*Saturn Terracotta* | **橙** · 深紫褐 × 沙金 × 焦陶锈橙 | `#261E24` · `#52423D` · `#8F7A68` · `#C5B096` | `#E4D0A3` | `#CE5928` | 儿科、人文护理、母婴健康、复古天文版画风科普 |
| **03** | **铬金赭黄**<br>*Bauhaus Ochre* | **黄** · 深普蓝炭 × 奶油米 × 芥末黄 | `#1C2634` · `#3E4D5F` · `#7B899B` · `#BAC3CE` | `#ECE2CA` | `#DCA020` | 包豪斯风格封面、课堂汇报 PPT、学术海报 |
| **04** | **灰紫松绿**<br>*Plum & Sage* | **绿** · 暗灰紫影 × 脏松绿 × 橄榄黄绿 | `#352C3B` · `#466153` · `#7E9A8A` · `#B8C9BF` | `#E8E1D2` | `#6C9A42` | 康复医学、公共卫生、社区护理、植物与慢病管理 |
| **05** | **孔雀酒红**<br>*Peacock Claret* | **青** · 孔雀青绿 × 土黄砂 × 复古酒红 | `#153036` · `#295D68` · `#61909A` · `#ACC6CA` | `#E2CE9F` | `#A33244` | 重症监护 ICU、血液/检验、生物医学工程、撞色海报 |
| **06** | **普鲁士珊瑚**<br>*Prussian Coral* | **蓝** · 普鲁士深蓝 × 沙黄 × 珊瑚粉 | `#15253E` · `#2E4D75` · `#6C8AAA` · `#B2C4D6` | `#E8D8B4` | `#DC6C64` | 神经科学、心血管、严肃科研论文与高质感专题配图 |
| **07** | **暗梅鎏金**<br>*Aubergine Gold* | **紫** · 暗梅紫灰 × 象牙白 × 柔和淡金 | `#281D36` · `#503B66` · `#87759B` · `#C0B5CD` | `#EDE4D2` | `#E2B23B` | 免疫/风湿、妇产、肿瘤精准医疗（暖金压暗紫，零赛博紫） |
| **08** | **瑞士炭墨**<br>*Swiss Monochrome* | **黑白灰** · 纯无彩色炭墨版画 | `#141619` · `#3C4148` · `#7A818B` · `#BDC2C8` | `#E3E1DC` | `#111111` | 纯黑白版画风、论文打印版、极简讲义与手账贴纸 |

---

## 二、Prompt 色板注入段（按编号直接替换进 Master Prompt）

### 换色必加防串红声明（使用 `02`～`08` 色卡时必须放在 Prompt 第 1 段末尾！）
```text
IMPORTANT COLOR OVERRIDE: Borrow ONLY the geometric faceted printmaking style, grain texture, halftone dots, and drafting hairlines from the attached reference — STRICTLY REPLACE ALL colors with the exact custom palette below (ZERO leftover slate-blue or terracotta-red from the reference unless explicitly listed below).
```

### 各色卡标准英文段（直接填入 Master Prompt 第 3 节）

- **`01` 信号朱砂（默认，无需防串色覆盖）**：
  > `Muted mineral slate blues (#4D6376, #879EB0, #BDCAD5), warm stone sand (#DFD4C2), deep charcoal slate (#293642), plus ONE restrained ~8% matte signal terracotta vermilion (#D64531) geometric focal accent.`
- **`02` 土星陶橙（深紫褐 × 沙金 × 焦陶锈橙）**：
  > `Deep plum-charcoal shadows (#261E24), muted warm umber-taupe mineral facets (#52423D, #8F7A68, #C5B096), vintage Saturn sand-gold highlights (#E4D0A3), plus ONE restrained ~8% matte burnt rust-terracotta orange (#CE5928) geometric focal accent.`
- **`03` 铬金赭黄（深普蓝炭 × 奶油米 × 芥末铬黄）**：
  > `Deep Prussian-iron charcoal shadows (#1C2634), muted cool slate-graphite facets (#3E4D5F, #7B899B, #BAC3CE), warm vintage cream parchment (#ECE2CA), plus ONE restrained ~8% matte Bauhaus mustard ochre gold (#DCA020) geometric focal accent.`
- **`04` 灰紫松绿（暗灰紫影 × 脏松绿 × 橄榄黄绿）**：
  > `Muted dusty plum-ash deep shadows (#352C3B) paired with earthy sage-mineral greens (#466153, #7E9A8A, #B8C9BF), warm ivory cream (#E8E1D2), plus ONE restrained ~8% matte olive-moss chartreuse green (#6C9A42) geometric focal accent (unexpected editorial Risograph contrast, strictly low-saturation matte).`
- **`05` 孔雀酒红（孔雀青绿 × 土黄砂 × 复古酒红）**：
  > `Deep petrol charcoal (#153036) and muted vintage peacock teals (#295D68, #61909A, #ACC6CA), warm ochre sandstone highlights (#E2CE9F), plus ONE restrained ~8% matte vintage burgundy claret (#A33244) geometric focal accent (classic archival printmaking overprint contrast).`
- **`06` 普鲁士珊瑚（普鲁士深蓝 × 沙黄 × 哑光珊瑚粉）**：
  > `Deep Prussian navy shadows (#15253E) and classic architectural Prussian-to-mist steel blues (#2E4D75, #6C8AAA, #B2C4D6), warm sand yellow highlights (#E8D8B4), plus ONE restrained ~8% matte dusty coral pink (#DC6C64) geometric focal accent.`
- **`07` 暗梅鎏金（暗梅紫灰 × 象牙白 × 柔和淡金）**：
  > `Deep aubergine charcoal shadows (#281D36) and muted smoky plum-ash facets (#503B66, #87759B, #C0B5CD), warm ivory paper highlights (#EDE4D2), plus ONE restrained ~8% matte antique pale gold (#E2B23B) geometric focal accent (strictly matte vintage printmaking, ZERO neon violet or cyber blue-purple glow).`
- **`08` 瑞士炭墨（纯黑白灰）**：
  > `Strictly achromatic Swiss monochrome grayscale ONLY — matte mineral greys (#3C4148, #7A818B, #BDC2C8), pale bone grey (#E3E1DC), deep ink black (#141619), plus ONE bold ~8% solid matte carbon black (#111111) geometric focal accent. ZERO chromatic colors anywhere.`
