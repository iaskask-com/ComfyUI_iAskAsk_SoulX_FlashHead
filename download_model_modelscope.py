"""
从 ModelScope 下载 SoulX-FlashHead-1_3B 模型及 wav2vec2 模型

用法:
    python download_model.py

默认下载到当前目录下的 models/ 文件夹
"""

import os
import sys
from pathlib import Path

MODEL_DIR = Path(__file__).parent / "models"
MODEL_DIR.mkdir(parents=True, exist_ok=True)


def download_from_modelscope():
    """从 ModelScope 下载 SoulX-FlashHead-1_3B"""
    try:
        from modelscope import snapshot_download
    except ImportError:
        print("正在安装 modelscope...")
        os.system(f"{sys.executable} -m pip install modelscope -U")
        from modelscope import snapshot_download

    model_id = "Soul-AILab/SoulX-FlashHead-1_3B"
    target_dir = MODEL_DIR / "SoulX-FlashHead-1_3B"

    print(f"正在从 ModelScope 下载 {model_id} ...")
    print(f"保存到: {target_dir}")
    snapshot_download(model_id, cache_dir=str(target_dir))
    print("SoulX-FlashHead-1_3B 下载完成!")


def download_wav2vec2():
    """从 HuggingFace / ModelScope 下载 wav2vec2-base-960h"""
    wav2vec_dir = MODEL_DIR / "wav2vec2-base-960h"
    if wav2vec_dir.exists():
        print(f"wav2vec2 已存在: {wav2vec_dir}")
        return

    # 优先从 ModelScope 下载
    try:
        from modelscope import snapshot_download
        model_id = "wenntang98/wav2vec2-base-960h"
        print(f"正在从 ModelScope 下载 {model_id} ...")
        snapshot_download(model_id, cache_dir=str(wav2vec_dir))
        print("wav2vec2 下载完成!")
        return
    except Exception as e:
        print(f"ModelScope 下载失败: {e}")

    # 备选: 从 HuggingFace 下载
    try:
        from huggingface_hub import snapshot_download as hf_download
        print("正在从 HuggingFace 下载 wav2vec2-base-960h ...")
        hf_download("facebook/wav2vec2-base-960h", local_dir=str(wav2vec_dir))
        print("wav2vec2 下载完成!")
    except ImportError:
        print("请安装 huggingface_hub: pip install huggingface_hub")
        raise


if __name__ == "__main__":
    download_from_modelscope()
    download_wav2vec2()
    print(f"\n所有模型已下载到: {MODEL_DIR}")
    print("使用示例:")
    print(f"  --ckpt_dir {MODEL_DIR / 'SoulX-FlashHead-1_3B'}")
    print(f"  --wav2vec_dir {MODEL_DIR / 'wav2vec2-base-960h'}")
