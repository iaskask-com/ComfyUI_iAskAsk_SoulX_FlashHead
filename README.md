# ComfyUI_iAskAsk_SOULX_FlashHead

ComfyUI custom nodes for [SoulX-FlashHead](https://github.com/Soul-AILab/SoulX-FlashHead) — generate talking head videos from a reference image and audio.

![alt text](assets/workflow.png)

## Nodes

### iAskAsk Local SoulX FlashHead Loader
Loads the FlashHead pipeline with optional custom model paths.


| Parameter | Type | Default | Description |
|-----------|------|---------|-------------|
| `model_type` | `pro` / `lite` | `lite` | Model variant |
| `ckpt_dir` | STRING | `models/Soul-AILab/SoulX-FlashHead-1_3B` | Custom checkpoint path |
| `wav2vec_dir` | STRING | `models/facebook/wav2vec2-base-960h` | Custom wav2vec path |

### iAskAsk Local FlashHead Sampler
Generates video from a pipeline, reference image, and audio.

| Parameter | Type | Default | Description |
|-----------|------|---------|-------------|
| `pipeline` | Pipeline | — | From Loader node |
| `ref_audio` | AUDIO | — | Driving audio |
| `avatar_image` | IMAGE | — | Reference face image |
| `seed` | INT | 42 | Random seed |
| `width` | INT | 512 | Output width |
| `height` | INT | 512 | Output height |

## Setup

```
ComfyUI/custom_nodes/
└── ComfyUI_iAskAsk_Local_FlashHead/
```

This plugin shares the `flash_head` module from https://github.com/Soul-AILab/SoulX-FlashHead

http://iaskask.com/
