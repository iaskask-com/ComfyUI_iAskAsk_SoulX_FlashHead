# ComfyUI_iAskAsk_SOULX_FlashHead

[![iAskAsk](https://img.shields.io/badge/iAskAsk-Provider-8A2BE2)](http://iaskask.com/)
[![SoulX-FlashHead](https://img.shields.io/badge/SoulX--FlashHead-1.3B-blue)](https://github.com/Soul-AILab/SoulX-FlashHead)
[![English](https://img.shields.io/badge/Lang-English-blue)](README.md)

用于 [SoulX-FlashHead](https://github.com/Soul-AILab/SoulX-FlashHead) 的 ComfyUI 自定义节点 — 从参考图像和驱动音频生成说话头视频。

> **提供商网站**：[http://iaskask.com/](http://iaskask.com/)

![工作流](assets/workflow.png)

## 功能

- 通过单张肖像照片 + 音频生成逼真的说话头视频
- 支持 **Pro** 和 **Lite** 两种模型变体
- 长音频切片支持 — 可为任意长度音频生成连贯视频
- 自定义检查点路径，模型使用更灵活
- BFloat16/Float16 自动类型转换，节省内存

## 环境要求

通过 ComfyUI 管理器安装或手动安装：

```bash
pip install -r requirements.txt
```

主要依赖：`optimum-quanto`、`diffusers`、`transformers`、`librosa`、`imageio-ffmpeg`、`av`、`mediapipe`、`loguru`。


## 安装

```
ComfyUI/custom_nodes/
└── ComfyUI_iAskAsk_SoulX_FlashHead/
```

本插件使用 [SoulX-FlashHead](https://github.com/Soul-AILab/SoulX-FlashHead) 中的 `flash_head` 模块（作为子模块捆绑）。

## 模型下载

需要两个模型：**SoulX-FlashHead-1_3B**（约 12GB）和 **wav2vec2-base-960h**。提供了两个下载脚本：

| 地区 | 脚本 | 来源 |
|------|------|------|
| 全球 | `python download_model_huggingface.py` | [HuggingFace Hub](https://huggingface.co/Soul-AILab/SoulX-FlashHead-1_3B) |
| 中国 | `python download_model_modelscope.py` | [ModelScope](https://modelscope.cn/)（wav2vec2 回退到 HuggingFace） |

模型默认保存到 `models/` 目录。下载后，加载器节点的默认路径将自动生效：

- `ComfyUI/models/Soul-AILab/SoulX-FlashHead-1_3B/`
- `ComfyUI/models/facebook/wav2vec2-base-960h/`

## 节点

### iAskAsk Local SoulX FlashHead Loader（加载器）
加载 FlashHead 流水线。

| 参数 | 类型 | 默认值 | 描述 |
|------|------|--------|------|
| `model_type` | `pro` / `lite` | `lite` | 模型变体 |
| `ckpt_dir` | STRING | `ComfyUI/models/Soul-AILab/SoulX-FlashHead-1_3B` | 自定义检查点路径 |
| `wav2vec_dir` | STRING | `ComfyUI/models/facebook/wav2vec2-base-960h` | 自定义 wav2vec 路径 |

### iAskAsk Local FlashHead Sampler（采样器）
从流水线、参考图像和音频生成视频。

| 参数 | 类型 | 默认值 | 描述 |
|------|------|--------|------|
| `pipeline` | Pipeline | — | 来自加载器节点 |
| `ref_audio` | AUDIO | — | 驱动音频信号 |
| `avatar_image` | IMAGE | — | 参考人脸图像 |
| `seed` | INT | 42 | 随机种子（设为 -1 使用随机值） |
| `width` | INT | 512 | 输出视频宽度 |
| `height` | INT | 512 | 输出视频高度 |

## 使用方法

1. 按照 **SoulX-FlashHead**（子模块）的安装说明进行安装。
2. 使用上述脚本之一下载模型。
3. 从 `workflow/` 加载工作流（或创建自己的工作流）：
   - **iAskAsk Local SoulX FlashHead Loader** → 配置模型路径
   - **Load Image** → 加载参考肖像
   - **Load Audio** → 加载驱动音频
   - **iAskAsk Local FlashHead Sampler** → 连接流水线、图像、音频
   - **Preview/Export Video** → 预览/导出视频

![工作流](assets/workflow.png)

## 示例资源

`assets/` 目录中包含示例文件，方便快速测试：

- `girl_001.png` — 参考肖像
- `girl_001_voice.wav` — 驱动音频
- `girl_001_out.mp4` — 示例输出

## 测试说明

作者手动测试：
- 启动 ComfyUI，将宽度和高度固定为 **512×512**（推荐）
- 可连续运行 **1 分钟以上** 的生成测试，无问题

## 致谢

- [SoulX-FlashHead](https://github.com/Soul-AILab/SoulX-FlashHead) — 核心模型和推理流水线
- [iAskAsk](http://iaskask.com/) — ComfyUI 集成提供商

## 开发

本项目完全使用 [opencode](https://opencode.ai)（AI 编码工具）和 **DeepSeek V4 Flash Free** 模型（通过 opencode zen 完全免费）构建。
开发者进行了调试和测试。
