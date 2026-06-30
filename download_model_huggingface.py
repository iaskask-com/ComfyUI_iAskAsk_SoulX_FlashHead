"""
从 HuggingFace 下载 SoulX-FlashHead-1_3B 模型及 wav2vec2 模型

用法:
    python download_model_huggingface.py

默认下载到当前目录下的 models/ 文件夹
"""

import os
import sys
from pathlib import Path

MODEL_DIR = Path(__file__).parent / "models"
MODEL_DIR.mkdir(parents=True, exist_ok=True)


def download_from_huggingface():
    """从 HuggingFace 下载 SoulX-FlashHead-1_3B"""
    try:
        from huggingface_hub import snapshot_download
    except ImportError:
        print("正在安装 huggingface_hub...")
        os.system(f"{sys.executable} -m pip install huggingface_hub -U")
        from huggingface_hub import snapshot_download

    model_id = "Soul-AILab/SoulX-FlashHead-1_3B"
    target_dir = MODEL_DIR / "SoulX-FlashHead-1_3B"

    print(f"正在从 HuggingFace 下载 {model_id} ...")
    print(f"保存到: {target_dir}")
    snapshot_download(model_id, local_dir=str(target_dir), local_dir_use_symlinks=False)
    print("SoulX-FlashHead-1_3B 下载完成!")


def download_wav2vec2():
    """从 HuggingFace 下载 wav2vec2-base-960h"""
    wav2vec_dir = MODEL_DIR / "wav2vec2-base-960h"
    if wav2vec_dir.exists():
        print(f"wav2vec2 已存在: {wav2vec_dir}")
        return

    try:
        from huggingface_hub import snapshot_download
    except ImportError:
        print("正在安装 huggingface_hub...")
        os.system(f"{sys.executable} -m pip install huggingface_hub -U")
        from huggingface_hub import snapshot_download

    print("正在从 HuggingFace 下载 wav2vec2-base-960h ...")
    snapshot_download("facebook/wav2vec2-base-960h", local_dir=str(wav2vec_dir), local_dir_use_symlinks=False)
    print("wav2vec2 下载完成!")


if __name__ == "__main__":
    download_from_huggingface()
    download_wav2vec2()
    print(f"\n所有模型已下载到: {MODEL_DIR}")
    print("使用示例:")
    print(f"  --ckpt_dir {MODEL_DIR / 'SoulX-FlashHead-1_3B'}")
    print(f"  --wav2vec_dir {MODEL_DIR / 'wav2vec2-base-960h'}")
