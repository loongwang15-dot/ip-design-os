# GIF 压缩流程（≤500KB）

> 微信表情商店主图硬性要求：**文件 ≤ 500KB**（超 1 字节即审核不通过）。本文件记录经过实测验证的 ffmpeg 调色板两步压缩法，以及自动迭代参数策略。

## 为什么用 ffmpeg 而不是 Pillow

Pillow 原生 GIF 编码器效率低，在同等画质下输出体积通常是 ffmpeg 调色板法的 2~3 倍。实测对比（同一 480×640、75帧、2479KB 源文件）：

| 工具 | 达到 500KB 所需参数 | 画质感受 |
|---|---|---|
| Pillow | 240px 宽 + 跳帧2 + 64色 | 色带明显、帧卡顿 |
| ffmpeg 调色板法 | 200px 宽 + 8fps + 64色 | 颜色过渡自然、帧间平滑 |

ffmpeg 的 `palettegen=stats_mode=diff` + `paletteuse=diff_mode=rectangle` 只对帧间变化区域做有损处理，静态区域逐帧保留，远优于全帧重编码。

## ffmpeg 二进制获取

环境中可能没有预装 ffmpeg。通过 Python `imageio-ffmpeg` 包获取预编译二进制：

```powershell
python -m pip install imageio-ffmpeg --quiet
python -c "import imageio_ffmpeg; print(imageio_ffmpeg.get_ffmpeg_exe())"
```

输出路径形如：
`...\site-packages\imageio_ffmpeg\binaries\ffmpeg-win-x86_64-v7.1.exe`

后续所有命令中 `FFMPEG` 变量指向该路径。

## 两步压缩法

### Step 1：生成自适应调色板（palettegen）

```
ffmpeg -y -i input.gif -vf "fps=<FPS>,scale=<WIDTH>:-1:flags=lanczos,palettegen=max_colors=<COLORS>:stats_mode=diff" -update 1 palette.png
```

关键参数：
- `fps=<FPS>`：降帧率，直接减少总帧数（如 10→8fps）。
- `scale=<WIDTH>:-1`：等比缩放到指定宽度，高度自动计算，`flags=lanczos` 保证缩放质量。
- `palettegen=max_colors=<COLORS>`：调色板颜色数（256/128/64），颜色越少体积越小。
- `stats_mode=diff`：只统计帧间差异区域的颜色分布，动画区域调色板更精准。
- `-update 1`：**必须加**，ffmpeg 7.x 写单帧 PNG 时需要此参数，否则 palettegen 会输出警告且调色板不正确。

### Step 2：用调色板编码（paletteuse）

```
ffmpeg -y -i input.gif -i palette.png -lavfi "fps=<FPS>,scale=<WIDTH>:-1:flags=lanczos [x]; [x][1:v] paletteuse=dither=bayer:bayer_scale=5:diff_mode=rectangle" output.gif
```

关键参数：
- `[x][1:v]`：把缩放后的视频流与调色板流串联。
- `dither=bayer:bayer_scale=5`：有序抖动，比默认 floyd-steinberg 抖动产生的 GIF 体积小很多，且画质可接受。
- `diff_mode=rectangle`：只在帧间差异矩形区域应用调色板，进一步减小体积。

## 自动参数迭代表

从最高画质开始尝试，**首个满足 ≤500KB 的组合即停**。参数按优先级排列（越靠前画质越好）：

| 优先级 | 宽度 | 帧率 | 颜色 | 适用场景 |
|---|---|---|---|---|
| 1 | 240px | 12fps | 256 | 源文件较小（<2MB）、动作少 |
| 2 | 240px | 12fps | 128 | |
| 3 | 240px | 12fps | 64 | |
| 4 | 220px | 12fps | 256 | |
| 5 | 220px | 12fps | 128 | |
| 6 | 220px | 12fps | 64 | |
| 7 | 240px | 10fps | 256 | |
| 8 | 240px | 10fps | 128 | |
| 9 | 240px | 10fps | 64 | |
| 10 | 220px | 10fps | 256 | |
| 11 | 220px | 10fps | 128 | |
| 12 | 220px | 10fps | 64 | |
| 13 | 200px | 10fps | 256 | |
| 14 | 200px | 10fps | 128 | |
| 15 | 200px | 10fps | 64 | |
| 16 | 240px | 8fps | 256 | |
| 17 | 240px | 8fps | 128 | |
| 18 | 240px | 8fps | 64 | |
| 19 | 220px | 8fps | 256 | |
| 20 | 220px | 8fps | 128 | |
| 21 | 220px | 8fps | 64 | |
| 22 | 200px | 8fps | 256 | |
| 23 | 200px | 8fps | 128 | |
| 24 | 200px | 8fps | 64 | |
| 25 | 180px | 8fps | 128 | 兜底：源文件很大（>3MB） |
| 26 | 180px | 8fps | 64 | 兜底 |

**实测结果**：对 1.3~4MB 的竖版 IP 表情包（480×640~480×854，45~75帧），绝大多数在第 15~24 档之间命中（200px/8~10fps/64色 ≈ 400~500KB）。

## 批量处理脚本模板

```python
import subprocess, os

FFMPEG = "<imageio_ffmpeg 返回的 ffmpeg.exe 路径>"
TARGET = 500 * 1024  # 500KB

def compress_one(input_path, output_path, palette_path):
    strategies = [
        (240,12,256),(240,12,128),(240,12,64),
        (220,12,256),(220,12,128),(220,12,64),
        (240,10,256),(240,10,128),(240,10,64),
        (220,10,256),(220,10,128),(220,10,64),
        (200,10,256),(200,10,128),(200,10,64),
        (240,8,256),(240,8,128),(240,8,64),
        (220,8,256),(220,8,128),(220,8,64),
        (200,8,256),(200,8,128),(200,8,64),
        (180,8,128),(180,8,64),
    ]
    for w, fps, c in strategies:
        # palettegen
        subprocess.run([FFMPEG,"-y","-i",input_path,"-vf",
            f"fps={fps},scale={w}:-1:flags=lanczos,palettegen=max_colors={c}:stats_mode=diff",
            "-update","1",palette_path], capture_output=True)
        if not os.path.exists(palette_path): continue
        # paletteuse
        subprocess.run([FFMPEG,"-y","-i",input_path,"-i",palette_path,"-lavfi",
            f"fps={fps},scale={w}:-1:flags=lanczos [x]; [x][1:v] paletteuse=dither=bayer:bayer_scale=5:diff_mode=rectangle",
            output_path], capture_output=True)
        if os.path.exists(output_path) and os.path.getsize(output_path) <= TARGET:
            return os.path.getsize(output_path), f"{w}px/{fps}fps/{c}c"
    return None, None
```

## 压缩后验证

1. **文件大小**：`os.path.getsize(output) <= 500 * 1024`。
2. **动画完整性**：用 Read 打开输出 GIF 查看，确认帧数完整、循环正常、无卡死。
3. **文字清晰度**：确认压缩后原图文字仍可读（降色后文字不应模糊到无法辨认）。
4. **IP 一致性**：角色面部、服装颜色不应出现明显色偏或色块。

## 微信表情包规格备忘

| 项目 | 要求 |
|---|---|
| 文件大小 | ≤ 500KB（主图） |
| 格式 | GIF（动图）或 PNG（静图） |
| 尺寸 | 建议 240×240，最大 ≤ 500×500 |
| 动画时长 | 建议 ≤ 3 秒 |
| 帧数 | 建议 ≤ 20 帧更安全 |
| 缩略图 | ≤ 50KB，与主图数量一致 |
