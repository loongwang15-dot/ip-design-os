# Style Library

Reusable illustration styles for this skill. Each style is stored as a standard Style Profile per `references/visual-style-standardization.md`.

When a style is locked for a task, use its "Prompt fragment" verbatim in every image of that task, and keep the accent color, ratio, and brushwork consistent across the set.

To add a new style: append a new profile below following the same YAML structure.

---

## 1. guizang-3d-diorama

```yaml
STYLE_PROFILE:
  style_name: guizang-3d-diorama
  category: editorial / 3D miniature
  purpose: AI / workflow / tech explainers, manual hero illustrations, social-card centerpieces

  identity:
    medium: 3D material illustration (digital render, physical miniature look)
    realism_level: R3 Semi-Realistic
    abstraction_level: A2 Stylized

  visual_grammar:
    form_language: simplified rounded geometric forms, stable static poses, no dramatic action
    line_language: clean black ink outlines, uniform weight
    color_language: off-white studio background, light-gray physical surfaces, ONE vivid accent color (IKB blue #002FA7 default), limited palette, medium saturation
    material_language: matte physical miniature surfaces, soft contact shadows, like a small physical model
    lighting_language: soft studio top light, mild contact shadows, no dramatic gradients
    texture_language: smooth digital surface, no paper grain, subtle material differentiation
    edge_language: hard clean edges, defined silhouette

  spatial_grammar:
    spatial_language: layered, centered object on plain background
    perspective: natural perspective, mild depth
    camera_language: eye-level, straight-on, medium shot
    composition_language: centered object with generous safe margins, no crop
    visual_hierarchy: primary object centered, accent arrows/dots secondary
    visual_density: D2 Sparse
    visual_complexity: C2 Simple

  rendering:
    rendering_method: stylized 3D render, Swiss editorial style
    detail_level: Medium (object detail high, background plain)
    depth: mild depth
    post_processing: clean, no grain, no bloom
    image_finish: Polished / Editorial

  emotional_language:
    mood: calm, analytical, professional
    tone: clean, credible

  identity_features:
    signature_features:
      - off-white studio background
      - black ink outlines + light-gray physical surfaces
      - single IKB blue accent used sparingly
      - objects feel like small physical miniature models
    core_features:
      - medium: 3D miniature look
      - single accent color
      - black ink outlines
      - off-white background
    optional_features:
      - accent color swap per project (orange/green/yellow/red)
    variable_features:
      - subject matter, chart data, labels
    forbidden_features:
      - decorative blobs, bokeh, gradient orbs
      - logos, watermarks, fake brand marks
      - dense legends or paragraph text inside image
      - cute characters for serious topics

  control:
    style_strength: S3 Clear
    allowed_variation: accent color, subject, labels
    priority_rules: P1 medium → P2 signature → P3 form → P4 color/material/lighting → P5 composition → P6 detail → P7 post
    conflict_resolution: user's explicit request > locked style > signature features > variable > optional
    consistency_rules: same accent color across a set, same off-white background, same outline weight

  extraction:
    source: Guizang material illustration default visual system
    content_removed: specific logos, brand names, real people
    extracted_style_features: Swiss editorial 3D miniature
    confidence_level: high
```

**Prompt fragment**: clean Swiss editorial 3D material illustration, off-white studio background, black ink outlines, refined light-gray physical miniature surfaces, one vivid IKB blue (#002FA7) accent for arrows and active blocks only, soft studio light, mild contact shadows, like a physical miniature diorama.

---

## 2. flat-commercial-safety

```yaml
STYLE_PROFILE:
  style_name: flat-commercial-safety
  category: commercial illustration / safety training
  purpose: construction safety training manuals, corporate safety education materials, modern industrial communication graphics

  identity:
    medium: 2D commercial illustration (flat graphic forms + subtle dimensional shading)
    realism_level: R2 Stylized
    abstraction_level: G2 Graphic Simplification
    dimensionality: V1-V2 Very subtle dimensionality (flat graphic appearance is dominant)

  visual_grammar:
    form_language: clean geometric forms + simplified stylized forms, moderate abstraction, clear silhouettes, recognizable structures
    line_language: no heavy outlines, form defined by clean color blocks and subtle gradients
    color_language: large clean color blocks, restrained commercial palette, cool blue-gray architectural tones + safety yellow + fluorescent lime-green; slight tonal gradients for depth; no complex real-world color variation, no high-saturation game colors, no cinematic warm-cool contrast
    material_language: highly simplified, no real material textures (no metal roughness, no plastic texture, no fabric weave, no complex reflections, no micro-wear, no surface grain); material distinction only by color, value, and subtle gradient
    lighting_language: soft, even, diffuse lighting; low contrast; only very light shadows and minimal tonal variation for volume; no hard shadows, no strong ground projection, no cinematic rim light, no strong highlights, no bloom/glow/lens flare
    texture_language: low texture intensity, clean surfaces
    edge_language: clean edges, clear silhouettes

  spatial_grammar:
    spatial_language: clear foreground-midground-background layering, but graphically simplified; not photographic perspective
    perspective: simplified perspective, not photorealistic spatial perspective
    camera_language: wide framing, eye-level, moderate angle; not extreme wide-angle, not strong depth of field
    composition_language: balanced asymmetry, clear subject hierarchy, controlled negative space toward sky; main action centered
    visual_hierarchy: primary action centered, characters secondary, background subordinate
    visual_density: D2-D3 Sparse to Moderate
    visual_complexity: C2 Simple

  rendering:
    rendering_method: flat commercial illustration with subtle tonal gradients
    detail_level: Low-Medium, reduced detail density, high silhouette readability
    depth: simplified atmospheric depth, soft blue-gray haze in background
    post_processing: clean, no grain, no bloom, no glow
    image_finish: Commercial / Corporate safety communication

  emotional_language:
    mood: professional, clear, approachable, educational, calm
    tone: bright, light, simple, modern

  identity_features:
    signature_features:
      - flat commercial illustration with very subtle dimensionality
      - large clean color blocks
      - simplified geometric forms
      - cool blue-gray palette + safety yellow + fluorescent lime-green
      - soft even diffuse lighting, low contrast
      - highly simplified materials (color/value only)
      - simplified background with atmospheric haze
      - light, clean, transparent, modern corporate safety aesthetic
    core_features:
      - medium: 2D commercial illustration (NOT 3D CGI, NOT photorealistic)
      - flat graphic appearance is dominant, dimensionality is minimal (V1-V2)
      - clean color blocks, no real material textures
      - soft even diffuse lighting, no strong shadows
      - simplified stylized characters, not photorealistic
    optional_features:
      - specific construction elements, number of workers
    variable_features:
      - subject content, scene, props, action
    forbidden_features:
      - photorealistic, realistic 3D CGI, PBR rendering, architectural visualization, cinematic 3D
      - hyper-realistic detailed material rendering
      - game art, anime, manga
      - pure flat vector icon style (too flat, no subtle dimensionality)
      - heavy shadows, strong 3D volume
      - complex textures, highly detailed environment
      - harsh outlines, heavy black contours
      - oversaturated colors, neon colors, glow, bloom, lens flare, extreme HDR
      - distorted anatomy, malformed hands, extra/missing fingers
      - text, typography, captions, logos, watermark

  control:
    style_strength: S4 Strong
    allowed_variation: subject, scene, props, specific ratio, number of characters
    priority_rules: P1 medium/flat illustration → P2 signature → P3 form/geometry → P4 color/lighting → P5 spatial → P6 detail → P7 post
    conflict_resolution: user explicit request > locked style > signature features > variable > optional; if conflict, protect flat graphic identity over dimensional effects
    consistency_rules: use image_edit with style reference image; same clean color blocks, same soft lighting, same simplified forms across the set

  extraction:
    source: user-provided premium commercial safety illustration reference
    content_removed: specific characters, specific construction site, specific action
    extracted_style_features: flat commercial, clean color blocks, subtle dimensionality, cool blue-gray, soft diffuse lighting
    confidence_level: high

  execution:
    default_ratio: 16:9
    style_reference_url: https://aka.doubaocdn.com/s/C6fiJR2pa3
    validated_sample_url: https://aka.doubaocdn.com/s/orTwCZRTp2
```

**Prompt fragment**: Clean stylized commercial illustration with flat graphic forms and subtle dimensional shading. 2D commercial illustration language, clear large color blocks, simplified geometric forms. Very subtle dimensionality (V1-V2), flat graphic appearance is dominant. Simplified stylized characters with clean silhouettes, simplified facial features. Soft even diffuse lighting, low contrast, no strong shadows. Highly simplified materials (color and value only, no real textures). Cool blue-gray architectural palette with safety yellow and fluorescent lime-green accents. Simplified background with soft blue-gray atmospheric haze. Clean, light, simple, modern, professional. Do not interpret "dimensional" as realistic 3D. The dimensionality should come primarily from subtle tonal gradients and minimal shading, while the dominant visual language remains flat graphic illustration. No photorealism, no 3D CGI, no PBR, no anime, no heavy shadows, no complex textures, no text, no logos, no watermark.

---

## 3. watercolor-textbook

```yaml
STYLE_PROFILE:
  style_name: watercolor-textbook
  category: educational illustration / hand-drawn
  purpose: training posters, children's-textbook feel, approachable safety education

  identity:
    medium: watercolor + colored pencil on paper
    realism_level: R2 Stylized
    abstraction_level: A2 Stylized

  visual_grammar:
    form_language: gentle organic forms, slightly simplified but recognizable
    line_language: thin pencil outlines, hand-drawn, not perfectly straight
    color_language: warm cream paper background, soft watercolor washes, muted natural palette, medium-low saturation
    material_language: watercolor pigment on paper, visible wash edges, slight paper grain
    lighting_language: even diffused light, no strong shadows
    texture_language: visible watercolor wash texture + paper grain
    edge_language: soft irregular edges from watercolor bleeds

  spatial_grammar:
    spatial_language: layered, flat-ish depth
    perspective: natural perspective, mild
    camera_language: eye-level, medium shot
    composition_language: centered subject with breathing room
    visual_hierarchy: subject primary, background secondary
    visual_density: D2 Sparse
    visual_complexity: C2 Simple

  rendering:
    rendering_method: hand-painted watercolor + colored pencil
    detail_level: Medium
    depth: mild depth
    post_processing: paper texture overlay, no digital effects
    image_finish: Editorial / Textbook

  emotional_language:
    mood: warm, friendly, approachable
    tone: gentle, educational

  identity_features:
    signature_features:
      - warm cream paper background
      - soft watercolor washes with visible bleed edges
      - thin pencil outlines
      - muted natural palette
    core_features:
      - watercolor medium
      - cream paper tone
      - hand-drawn pencil lines
    optional_features:
      - colored pencil hatching
    variable_features:
      - subject, scene, props
    forbidden_features:
      - sharp digital vector edges
      - high-saturation neon colors
      - dramatic harsh shadows
      - photorealistic textures

  control:
    style_strength: S3 Clear
    allowed_variation: subject, palette mood
    priority_rules: P1 medium/watercolor → P2 signature → P3 form → P4 color → P5 spatial → P6 detail → P7 post
    consistency_rules: same paper tone, same wash softness across a set

  extraction:
    source: warm educational textbook illustration
    content_removed: specific textbook titles, real people
    extracted_style_features: watercolor + pencil on cream paper
    confidence_level: high
```

**Prompt fragment**: warm hand-drawn watercolor and colored-pencil illustration, warm cream paper background, soft watercolor washes, gentle pencil outlines, approachable educational textbook illustration mood.

---

## 4. realistic-3d-cgi-safety  (LOCKED - default for this project)

```yaml
STYLE_PROFILE:
  style_name: realistic-3d-cgi-safety
  category: commercial 3D render / safety promo
  purpose: construction safety training manuals, accident-scene illustrations, professional safety promotion posters

  identity:
    medium: 3D CGI render (physically based rendering)
    realism_level: R4 Highly Realistic
    abstraction_level: A1 Naturalistic

  visual_grammar:
    form_language: realistic human anatomy, real-world object proportions, no stylization
    line_language: None (no outlines, form defined by light and shadow)
    color_language: safety-promo palette: dark navy workwear, fluorescent yellow-green vests, yellow hard hats, light gray concrete, green safety mesh, red-white barriers; medium-high saturation, controlled, bright and clean
    material_language: PBR materials: cotton twill workwear texture, brushed metal, concrete roughness, glass transparency/reflection, plastic hard hats; material differentiation clear
    lighting_language: natural daylight from upper-left, hard directional sunlight, clear soft cast shadows to lower-right, soft ambient fill, fine contact shadows
    texture_language: real material textures (concrete pores, fabric weave, metal scratches), no global grain
    edge_language: hard defined edges, realistic silhouettes

  spatial_grammar:
    spatial_language: deep physical space, clear foreground/midground/background
    perspective: linear perspective, natural
    camera_language: eye-level, medium-wide shot, moderate depth of field, cinematic
    composition_language: left character as visual guide, center accident area as focal point, right heavy object as weight; clear visual guide lines
    visual_hierarchy: primary = accident/action, secondary = character(s), supporting = background construction
    visual_density: D3 Moderate
    visual_complexity: C3-C4 Moderate to Rich (subject clear, background detailed but blurred)

  rendering:
    rendering_method: physically based rendering (PBR), high-end 3D CGI
    detail_level: High (subject detail high, background moderate-blurred)
    depth: cinematic depth
    post_processing: moderate HDR (not overdone), natural color grading, subtle depth-of-field blur, no bloom/glow
    image_finish: Premium / Commercial safety promo

  emotional_language:
    mood: serious, cautionary, professional
    tone: bright, clear, credible

  identity_features:
    signature_features:
      - high-end PBR 3D CGI with realistic materials
      - upper-left daylight casting clear shadows to lower-right
      - dark navy workwear + fluorescent lime-green vests + yellow hard hats
      - cinematic wide composition with clear visual guide lines
      - bright clean professional safety-promo look
    core_features:
      - medium: 3D CGI (NOT anime, NOT 2D illustration)
      - PBR realistic materials
      - upper-left directional daylight
      - safety-promo color palette
      - human anatomy accuracy (hands, face, proportions)
    optional_features:
      - specific construction elements (glass, rebar, scaffolding type)
      - number of workers
    variable_features:
      - subject content, scene, props, action
      - specific ratio (default 16:9, user may request 21:9 etc.)
    forbidden_features:
      - cartoon / anime / 2D flat / children's illustration style
      - over-HDR, over-saturation, strong glow, neon effects
      - blood, red stains on ground
      - fake brand text / numbers on machinery
      - deformed hands (six fingers, fused fingers), deformed face, wrong proportions
      - text, titles, logos, watermarks inside image

  control:
    style_strength: S4 Strong
    allowed_variation: subject, scene, props, specific ratio, number of characters
    priority_rules: P1 medium/PBR 3D CGI → P2 signature features → P3 form/human anatomy → P4 color/material/lighting → P5 composition → P6 detail → P7 post
    conflict_resolution: user explicit request > locked style > signature features > variable > optional; if conflict, protect medium identity and core visual features over decorative detail
    consistency_rules: must use image_edit with the style reference image as reference, NOT pure text-to-image; same lighting direction, same material quality, same color temperature across the set

  extraction:
    source: user-uploaded GPT-generated construction safety illustration (glass-fall reference)
    content_removed: specific characters, glass-stack scene, construction site identity
    extracted_style_features: PBR 3D CGI, upper-left daylight, safety-promo palette, cinematic composition
    confidence_level: high

  execution:
    default_ratio: 16:9
    style_reference_url: https://aka.doubaocdn.com/s/t0E227XOFw
    validated_sample_url: https://aka.doubaocdn.com/s/hNgCD6aDTO
    known_qa_issues:
      - model adds red blood on ground after accident scenes → explicitly state "clean gray ground, no red stains"
      - faces/hands may be malformed in complex poses → regenerate or local-edit
      - machinery gains fake brand text → explicitly say "no logos, no text on machinery"
      - workwear looks plastic → emphasize "realistic cotton twill texture"
```

**Prompt fragment**: high-end PBR 3D CGI construction safety illustration, modern high-quality 3D render, bright sunny construction site, realistic human anatomy with cotton twill workwear fabric, fluorescent yellow-green safety vests, yellow hard hats, natural daylight from upper-left casting clear shadows to lower-right, soft ambient light, fine contact shadows, real concrete and material textures, moderate depth of field, cinematic wide composition, bright clean professional safety-promo colors, no blood, no text, no logos, no watermark.
