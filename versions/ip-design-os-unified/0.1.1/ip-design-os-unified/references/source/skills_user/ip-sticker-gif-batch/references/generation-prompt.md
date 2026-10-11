# 动态生成 Prompt 模板（image_to_video）

> 调用 `image_to_video` 前，必须先 Read `doubao-creative-video/SKILL.md`。以下模板用于把 Motion Plan 转成生成 Prompt，并按需翻译为英文（模型对英文动作描述通常更稳定，可中英混合：动作用英文，锁定约束用中英双语强调）。

## 模板

```
Reference image is the ONLY source of character identity, costume, colors, pose, composition and all text.
Task: animate this sticker character performing ONE clear main action.

MAIN ACTION: <主动作描述，来自 Motion Plan，如 "clench right fist and punch upward twice with body following">
ACTION LEVEL: <L1/L2/L3>
BODY FOLLOW: <肩膀/上半身/手臂/头等可见部分>
EXPRESSION: <表情强化，如 "determined, energetic smiling eyes">
MOUTH: <辅助说话，如 "mouth slightly speaks the word 加油">
SECONDARY MOTION: <衣服/头发轻微惯性，如 "subtle cloth inertia only">

HARD CONSTRAINTS (must follow all):
1. Keep the character IDENTICAL: same face, facial features, hairstyle, hat, ears, outfit, accessories, colors, body proportions. NO redesign.
2. Keep composition 100% fixed: same canvas ratio, same framing, same crop, same character size and position, same background. NO camera movement, NO zoom, NO pan, NO rotation, NO shake. NO new background elements.
3. Keep ALL original text EXACTLY as in the reference: same characters, same font, same position, same size. Text must stay static and clear, never deform, flicker, drift, or get covered by the character's arm/hand. NO new text.
4. Only animate body parts visible in the reference image. NEVER generate legs, feet, shoes or any hidden body parts that are not in the frame.
5. NO new props, no new characters, no new decorations, no logos.
6. Loop-friendly: start and end pose must match the original reference pose so the GIF loops smoothly.
7. Style: lively 3D/2.5D sticker animation, clear rhythm, slightly exaggerated, clean and snappy — NOT cinematic, NOT realistic, NO slow-motion drama.
```

## Prompt 编写红线

- 不写「镜头运动、推拉、旋转、晃动、变焦」。
- 不写「改变背景、增加场景、更换服装、换发型」。
- 不写「生成完整身体/腿/鞋子」——若原图是半身，明确写 `NEVER generate legs, feet, shoes, or any body parts below the waist`。
- 不写「重新排版文字、修改文字」——明确写文字 100% 保持原样且不被遮挡。
- 主动作必须具体可执行（动作名称 + 次数 + 身体跟随），避免只有「微笑、眨眼、呼吸」。
