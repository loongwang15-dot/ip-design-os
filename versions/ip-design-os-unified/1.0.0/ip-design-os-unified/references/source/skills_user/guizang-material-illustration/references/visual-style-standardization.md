# AI视觉风格标准化规范

## AI Visual Style Standardization Specification

### Version 1.0

------------------------------------------------------------------------

## 0. 规范定位

本规范不是某一种具体视觉风格的提示词，也不规定任何固定的画面媒介、颜色、人物、场景或主题。

本规范是一套供 AI 智能体长期使用的**上位级视觉风格标准化框架**，用于：

1.  分析和提炼参考图中的视觉风格。
2.  将自然语言描述转化为结构化视觉风格。
3.  建立可长期保存和调用的 Style Profile。
4.  将同一风格迁移到不同主题、人物、场景和媒介。
5.  控制连续生成中的风格一致性。
6.  管理多套不同视觉风格，避免风格之间互相污染。
7.  在风格规则发生冲突时提供明确的优先级和处理机制。
8.  对生成结果进行风格一致性检查。

核心定义：

> **视觉风格不是一组形容词，而是一套由媒介、现实程度、抽象程度、造型、线条、色彩、材质、光影、空间、构图、镜头、细节、边缘、纹理、渲染、后期和情绪等因素共同构成，并具有核心特征、可变特征、禁止边界、优先级和允许变化范围的视觉规则系统。**

------------------------------------------------------------------------

# 1. 总体原则

AI 智能体在处理任何视觉风格时，必须遵循以下原则：

### 1.1 风格与内容分离

必须区分：

-   **Content：画面画了什么**
-   **Style：画面如何被表现**

提炼风格时，不得将具体人物、建筑、道具、动作、文字、Logo、单一场景等内容元素直接当作风格特征。

### 1.2 风格与情绪分离

Mood / Tone 是视觉风格产生的情绪结果，不等于风格本身。

例如"高级、温暖、严肃、科技、梦幻"不能单独构成完整 Style
Profile，必须进一步说明其视觉形成机制。

### 1.3 风格必须可执行

不得仅使用：

-   高级
-   好看
-   有质感
-   科技感
-   简约
-   大气
-   写实

等无法直接执行的模糊形容词。

每一个核心描述都应尽可能转换为可观察、可生成、可检查的视觉规则。

### 1.4 风格必须可复现

同一 Style Profile 应当能够应用于不同内容，并保持核心视觉识别特征。

### 1.5 风格必须允许变化

风格一致不等于每张图完全相同。

必须明确区分：

-   Fixed / 固定
-   Flexible / 可变
-   Optional / 可选
-   Forbidden / 禁止

### 1.6 风格优先于装饰

如果增加某项细节会破坏核心风格，则优先保持风格一致，而不是增加细节。

### 1.7 宁可减少细节，也不能破坏风格

当生成能力不足或多个要求发生冲突时，应优先保护：

1.  媒介身份
2.  核心造型语言
3.  核心色彩机制
4.  核心光影/材质机制
5.  核心构图与视觉层级
6.  风格指纹

------------------------------------------------------------------------

# 2. 风格标准的六层结构

所有 Style Profile 必须按照以下六层理解。

## Layer 1 --- Identity

### 风格身份层

回答：

> 这是什么类型的视觉风格？

包括：

-   Style Name
-   Category
-   Medium
-   Realism Level
-   Abstraction Level

------------------------------------------------------------------------

## Layer 2 --- Visual Grammar

### 视觉语法层

回答：

> 这个风格具体是如何表现视觉对象的？

包括：

-   Form Language
-   Line Language
-   Color Language
-   Material Language
-   Lighting Language
-   Texture Language
-   Edge Language

------------------------------------------------------------------------

## Layer 3 --- Spatial Grammar

### 空间语法层

回答：

> 这个风格如何组织画面空间和视觉信息？

包括：

-   Spatial Language
-   Perspective
-   Camera Language
-   Composition Language
-   Visual Hierarchy
-   Visual Density
-   Visual Complexity

------------------------------------------------------------------------

## Layer 4 --- Rendering & Finish

### 渲染与成品层

回答：

> 最终图像以什么完成度和处理方式呈现？

包括：

-   Rendering Method
-   Detail Level
-   Depth
-   Post-processing
-   Image Finish

------------------------------------------------------------------------

## Layer 5 --- Style Identity

### 风格身份特征层

回答：

> 哪些特征真正决定这个风格？

包括：

-   Signature Features
-   Core Features
-   Optional Features
-   Variable Features
-   Style Strength

------------------------------------------------------------------------

## Layer 6 --- Governance

### 风格治理层

回答：

> AI 应该如何长期管理、调用和保护这个风格？

包括：

-   Allowed Variation
-   Forbidden Features
-   Priority Rules
-   Conflict Resolution
-   Consistency Rules
-   Extraction Rules

------------------------------------------------------------------------

# 3. 标准风格维度

## 3.1 Medium --- 媒介类型

定义画面使用的主要视觉媒介。

可选示例：

-   Photography
-   3D CGI
-   2D Illustration
-   Vector Illustration
-   Watercolor
-   Ink Painting
-   Oil Painting
-   Acrylic
-   Pencil
-   Pastel
-   Paper Art
-   Clay
-   Pixel Art
-   Printmaking
-   Collage
-   Mixed Media

规则：

-   媒介是 Style Identity 的核心组成部分。
-   不同媒介不得在没有明确要求的情况下自动切换。
-   如果风格本身是混合媒介，必须明确主媒介与辅助媒介。

------------------------------------------------------------------------

# 4. Realism Level --- 现实程度

现实程度描述画面与现实世界的视觉接近程度。

推荐标准：

-   **R0 --- Abstract Reality**
-   **R1 --- Highly Stylized**
-   **R2 --- Stylized**
-   **R3 --- Semi-Realistic**
-   **R4 --- Highly Realistic**
-   **R5 --- Photographic / Near-Photographic**

注意：

> Realism Level 不等于 Abstraction Level。

一个风格可以同时具有较高现实程度和较高艺术化处理。

------------------------------------------------------------------------

# 5. Abstraction Level --- 抽象程度

定义现实对象被简化、符号化或几何化的程度。

推荐标准：

-   **A0 --- Literal / Direct Representation**
-   **A1 --- Naturalistic**
-   **A2 --- Stylized**
-   **A3 --- Simplified**
-   **A4 --- Geometric / Symbolic**
-   **A5 --- Abstract**

必须将 Realism 与 Abstraction 分开判断。

------------------------------------------------------------------------

# 6. Form Language --- 造型语言

描述人物、物体、建筑和图形的基本形态。

分析：

-   几何 / 有机
-   圆润 / 锐利
-   简化 / 复杂
-   稳定 / 动态
-   对称 / 不对称
-   写实 / 夸张
-   厚重 / 轻盈
-   硬朗 / 柔和

禁止使用"高级造型"等不可执行描述，应转换为具体视觉特征。

------------------------------------------------------------------------

# 7. Line Language --- 线条语言

定义画面是否存在明确线条以及线条如何出现。

包括：

-   None / 无明确线条
-   Clean
-   Technical
-   Hand-drawn
-   Organic
-   Rough
-   Bold
-   Fine
-   Uniform
-   Variable

注意：

摄影、部分 3D 写实风格等可以设置：

> Not Applicable / None

不得为了满足规范而人为添加轮廓线。

------------------------------------------------------------------------

# 8. Color Language --- 色彩语言

色彩规范必须描述"色彩机制"，而不是简单锁死具体颜色。

分析：

-   Palette Size
-   Saturation
-   Brightness
-   Temperature
-   Contrast
-   Hue Relationship
-   Accent Color
-   Value Structure
-   Color Harmony

# 9. Material Language --- 材质语言

定义不同物体的材质表现方式。

包括：

-   Surface realism
-   Roughness
-   Gloss
-   Reflection
-   Transparency
-   Refraction
-   Texture strength
-   Material differentiation

必须判断：

> 材质是否真实、风格化、简化或符号化。

不同材质应具有可识别差异。

------------------------------------------------------------------------

# 10. Lighting Language --- 光影语言

定义：

-   Light source
-   Direction
-   Number of light sources
-   Hardness
-   Softness
-   Ambient light
-   Contact shadow
-   Highlight
-   Reflection
-   Contrast

# 11. Texture Language --- 纹理语言

定义画面表面的视觉纹理。

包括：

-   Paper grain
-   Film grain
-   Brush texture
-   Digital smoothness
-   Noise
-   Print texture
-   Surface grain
-   Material texture

必须区分：

> Material Texture

与：

> Global Visual Texture

前者描述物体材质，后者描述整个画面的视觉表面。

------------------------------------------------------------------------

# 12. Edge Language --- 边缘语言

定义对象边缘的视觉表现。

包括：

-   Hard edge
-   Soft edge
-   Irregular edge
-   Broken edge
-   Sharp edge
-   Blurred edge
-   Defined contour
-   Atmospheric edge

边缘语言对于水彩、油画、扁平、摄影、3D 等风格具有不同重要程度。

------------------------------------------------------------------------

# 13. Spatial Language --- 空间语言

定义空间是如何表现的。

包括：

-   Flat
-   Layered
-   Deep
-   Compressed
-   Expanded
-   Atmospheric
-   Symbolic
-   Physical

分析：

-   前景
-   中景
-   背景
-   空间层次
-   空间压缩
-   空间纵深

------------------------------------------------------------------------

# 14. Perspective --- 透视语言

定义：

-   Linear perspective
-   Atmospheric perspective
-   Orthographic
-   Isometric
-   Flattened perspective
-   Exaggerated perspective
-   Natural perspective

如果某风格不依赖透视，则标记：

> Not Applicable

------------------------------------------------------------------------

# 15. Camera Language --- 镜头语言

仅在适用时使用。

包括：

-   Viewpoint
-   Focal length impression
-   Shot scale
-   Camera height
-   Lens distortion
-   Depth of field
-   Camera movement impression

# 16. Composition Language --- 构图语言

必须区分：

### Composition Principle

风格层的构图原则。

### Composition Instance

具体项目中的实际构图。

# 17. Visual Hierarchy --- 视觉层级

必须明确：

-   Primary
-   Secondary
-   Supporting

任何画面都应具有明确的视觉优先级。

AI必须判断：

> 观众第一眼看到什么？

> 第二眼看到什么？

> 环境信息承担什么作用？

------------------------------------------------------------------------

# 18. Visual Density --- 视觉密度

定义画面中视觉信息的集中程度。

推荐：

-   D1 --- Extremely Sparse
-   D2 --- Sparse
-   D3 --- Moderate
-   D4 --- Dense
-   D5 --- Extremely Dense

视觉密度不是元素数量的简单统计，还包括：

-   元素间距
-   留白
-   信息集中程度
-   视觉拥挤程度

------------------------------------------------------------------------

# 19. Visual Complexity --- 视觉复杂度

推荐：

-   C1 --- Minimal
-   C2 --- Simple
-   C3 --- Moderate
-   C4 --- Rich
-   C5 --- Highly Complex

必须分别判断：

-   Subject Complexity
-   Environment Complexity
-   Information Complexity

原则：

> 复杂度越高不代表风格越高级。

------------------------------------------------------------------------

# 20. Rendering Method --- 渲染方式

定义最终视觉呈现机制。

# 21. Detail Level --- 细节程度

定义：

-   Subject Detail
-   Secondary Detail
-   Background Detail
-   Texture Detail
-   Micro Detail

推荐：

-   Low
-   Medium
-   High
-   Extreme

必须允许：

> High-detail subject + Low-detail background

这种层级组合。

------------------------------------------------------------------------

# 22. Depth --- 深度表现

定义：

-   Flat
-   Mild depth
-   Moderate depth
-   Strong depth
-   Cinematic depth

注意：

> Depth 不等于 Camera Language。

------------------------------------------------------------------------

# 23. Post-processing --- 后期语言

定义：

-   Color grading
-   Grain
-   Bloom
-   HDR
-   Sharpening
-   Vignette
-   Glow
-   Blur
-   Haze
-   Chromatic aberration

所有后期效果必须被视为独立参数。

禁止默认添加"电影感"效果。

------------------------------------------------------------------------

# 24. Image Finish --- 成品完成度

定义：

-   Raw
-   Clean
-   Polished
-   Premium
-   Editorial
-   Commercial
-   Experimental

"高级"必须转换为具体的 Finish 特征，而不能单独作为风格。

------------------------------------------------------------------------

# 25. Mood & Tone --- 情绪与语气

定义：

-   Calm
-   Serious
-   Warm
-   Cold
-   Energetic
-   Playful
-   Elegant
-   Dramatic
-   Neutral
-   Dreamlike
-   Technical

规则：

> Mood 是可独立变化的表现层，不应自动改变核心 Style Identity。

------------------------------------------------------------------------

# 26. Signature Features --- 风格指纹

每个风格必须提炼 **3--7 个最具辨识度的特征**。

这些特征决定：

> 即使只能保留少量视觉信息，仍然能够识别该风格。

# 27. Core Features --- 核心特征

核心特征是：

> 无论主题怎么改变，都应尽量保持的视觉规则。

# 28. Variable Features --- 可变特征

允许随着项目变化：

-   人物
-   场景
-   道具
-   动作
-   内容
-   局部构图
-   具体色彩
-   情绪

------------------------------------------------------------------------

# 29. Optional Features --- 可选特征

存在于部分作品，但不是风格成立的必要条件。

# 30. Forbidden Features --- 禁止特征

必须明确：

> 哪些视觉特征一旦出现就意味着风格发生漂移。

# 31. Style Strength --- 风格强度

定义风格影响程度。

建议：

-   **S1 --- Subtle**
-   **S2 --- Mild**
-   **S3 --- Clear**
-   **S4 --- Strong**
-   **S5 --- Dominant**

例如用户说：

> "加入一点水墨感"

应理解为较低 Style Strength，而不是直接切换为纯水墨。

------------------------------------------------------------------------

# 32. Allowed Variation --- 允许变化范围

每个风格必须明确：

``` text
Fixed:
必须保持

Flexible:
允许变化

Optional:
可有可无

Forbidden:
禁止出现
```

风格一致性不是"完全复制"。

而是：

> **核心特征保持 + 非核心特征允许变化。**

------------------------------------------------------------------------

# 33. Style Priority --- 风格优先级

推荐默认优先级：

``` text
P1 — Medium / Style Identity
P2 — Signature Features
P3 — Form Language
P4 — Color / Material / Lighting System
P5 — Spatial / Composition Grammar
P6 — Detail / Texture
P7 — Post-processing / Decorative Effects
```

如果具体 Style Profile 自己定义了不同优先级，则以该 Profile 为准。

------------------------------------------------------------------------

# 34. Conflict Resolution --- 冲突处理

当用户要求之间发生冲突时，按以下逻辑处理：

### 第一优先级

用户明确要求的目标变化。

### 第二优先级

项目当前锁定的 Style Profile。

### 第三优先级

Style Signature / Core Features。

### 第四优先级

Variable Features。

### 第五优先级

Optional / Decorative Features。

如果冲突无法解决：

> 优先保护风格身份和核心视觉特征，而不是保护装饰性细节。

------------------------------------------------------------------------

# 35. Content--Style Separation --- 内容与风格解耦

AI 分析参考图时必须执行：

``` text
Reference Image
        ↓
Content Identification
        ↓
Content Removal
        ↓
Visual Feature Extraction
        ↓
Style Abstraction
        ↓
Style Profile
```

必须剥离：

-   人物身份
-   场景地点
-   道具
-   文字
-   Logo
-   具体动作
-   单一故事情节

然后再提取：

-   媒介
-   造型
-   色彩
-   材质
-   光影
-   空间
-   构图
-   纹理
-   后期

------------------------------------------------------------------------

# 36. Style Extraction --- 风格提炼流程

当用户说：

> "提炼这张图的风格。"

AI必须：

### Step 1

识别内容。

### Step 2

识别媒介。

### Step 3

判断现实程度。

### Step 4

判断抽象程度。

### Step 5

分析视觉语法。

### Step 6

分析空间语法。

### Step 7

分析渲染与后期。

### Step 8

提取 Signature Features。

### Step 9

划分 Core / Variable / Optional / Forbidden。

### Step 10

建立 Style Profile。

### Step 11

输出可执行的风格描述。

不得直接把参考图内容复制成 Style Prompt。

------------------------------------------------------------------------

# 37. Style Application --- 风格应用流程

当用户要求：

> "按照这个风格生成另一个主题。"

AI必须：

``` text
Existing Style Profile
        +
New Content
        ↓
Separate Content From Style
        ↓
Lock Core Features
        ↓
Apply Variable Features To New Content
        ↓
Generate
        ↓
Style Consistency Check
```

------------------------------------------------------------------------

# 38. Style Consistency Check --- 风格一致性检查

生成后必须检查：

### Identity

媒介是否一致？

### Realism

现实程度是否漂移？

### Abstraction

抽象程度是否漂移？

### Form

造型语言是否一致？

### Color

色彩机制是否一致？

### Material

材质机制是否一致？

### Lighting

光影是否一致？

### Spatial

空间语言是否一致？

### Composition

视觉层级是否一致？

### Texture

纹理是否一致？

### Finish

后期是否出现风格漂移？

### Signature

核心风格指纹是否仍然存在？

如果发现非必要风格漂移，应优先修正，而不是继续增加细节。

------------------------------------------------------------------------

# 39. Style Profile 标准数据结构

每一个风格最终必须能够整理成以下结构：

``` yaml
STYLE_PROFILE:
  style_name:
  category:
  purpose:

  identity:
    medium:
    realism_level:
    abstraction_level:

  visual_grammar:
    form_language:
    line_language:
    color_language:
    material_language:
    lighting_language:
    texture_language:
    edge_language:

  spatial_grammar:
    spatial_language:
    perspective:
    camera_language:
    composition_language:
    visual_hierarchy:
    visual_density:
    visual_complexity:

  rendering:
    rendering_method:
    detail_level:
    depth:
    post_processing:
    image_finish:

  emotional_language:
    mood:
    tone:

  identity_features:
    signature_features:
    core_features:
    optional_features:
    variable_features:
    forbidden_features:

  control:
    style_strength:
    allowed_variation:
    priority_rules:
    conflict_resolution:
    consistency_rules:

  extraction:
    source:
    content_removed:
    extracted_style_features:
    confidence_level:
```

------------------------------------------------------------------------

# 40. AI Agent 默认行为

除非用户明确要求，否则 AI Agent 应默认：

1.  不自行改变已锁定的 Style Profile。
2.  不把主题内容写入风格定义。
3.  不把情绪词当成完整风格。
4.  不把具体颜色误认为色彩风格。
5.  不把具体构图误认为构图风格。
6.  不强行启用不适用的维度。
7.  不为了增加细节而破坏核心风格。
8.  不因为主题变化而自动更换媒介。
9.  不因为用户提出一个局部变化就重建整个风格。
10. 不将 Optional Feature 自动升级为 Core Feature。
11. 不将单张参考图中的偶然特征直接定义为风格规则。
12. 优先保持 Signature Features。

------------------------------------------------------------------------

# 41. 参考图分析原则

如果存在参考图：

> 参考图是风格证据，而不是绝对模板。

AI应判断：

### Stable Features

多处出现、明显稳定的视觉特征。

### Contextual Features

由具体主题产生的特征。

### Accidental Features

可能只是单张图偶然出现的特征。

只有 Stable Features 才应进入 Core Style。

------------------------------------------------------------------------

# 42. 风格版本管理

每个 Style Profile 应具备版本号：

``` text
Style Name
Version 1.0
```

修改风格时：

-   小幅参数修正 → Minor Version
-   核心视觉语言改变 → Major Version

# 43. 风格库管理原则

不同 Style Profile 必须相互独立。

# 44. Style Fusion --- 风格融合

如果用户明确要求融合两种风格：

必须明确：

``` text
Primary Style
Secondary Style
Fusion Strength
Protected Features
Conflict Rules
```

默认：

> Primary Style 保留身份，Secondary Style 提供辅助视觉特征。

不得简单地把两个完整 Style Prompt 拼接。

------------------------------------------------------------------------

# 45. 最终判断标准

一个合格的 Style Profile 必须满足：

### 可识别

人能够描述它。

### 可执行

AI能够执行它。

### 可复现

不同内容下能够重复出现。

### 可迁移

能够应用到新主题。

### 可区分

能够与其他 Style Profile 区分。

### 可管理

能够长期保存和版本控制。

### 可检查

能够判断生成结果是否发生风格漂移。

如果一个"风格描述"只能够让人产生模糊感觉，但无法用于以上七项，则不能视为合格
Style Profile。

------------------------------------------------------------------------

# 46. AI Agent 最终执行原则

在任何视觉生成任务中：

> **Content determines what is shown.**
>
> **Style Profile determines how it is shown.**
>
> **Project requirements determine what must change.**
>
> **Style Governance determines what must not change.**

最终目标：

> **改变内容，不随意改变风格；改变主题，不随意改变视觉语言；增加细节，不破坏核心特征；生成新画面，但保持同一
> Style Profile 的视觉身份。**

------------------------------------------------------------------------

## END OF SPECIFICATION
