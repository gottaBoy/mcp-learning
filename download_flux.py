#!/usr/bin/env python3
"""
FLUX.1-schnell 模型下载脚本
"""

import os
import sys
from pathlib import Path

def download_flux_model():
    """
    下载FLUX.1-schnell模型
    https://huggingface.co/spaces/black-forest-labs/FLUX.1-schnell
    """
    
    try:
        from huggingface_hub import snapshot_download
    except ImportError:
        print("请先安装 huggingface_hub:")
        print("pip install huggingface_hub")
        return False
    
    repo_id = "black-forest-labs/FLUX.1-schnell"
    local_dir = "./FLUX.1-schnell"
    
    print(f"开始下载 {repo_id} 模型...")
    print(f"下载目录: {os.path.abspath(local_dir)}")
    
    try:
        snapshot_download(
            repo_id=repo_id,
            local_dir=local_dir,
            local_dir_use_symlinks=False  # 在Windows上避免符号链接问题
        )
        print(f"✅ 模型下载完成！保存在: {os.path.abspath(local_dir)}")
        return True
    except Exception as e:
        print(f"❌ 下载失败: {e}")
        return False

def download_with_git():
    """使用git下载模型"""
    
    repo_url = "https://huggingface.co/black-forest-labs/FLUX.1-schnell"
    local_dir = "./FLUX.1-schnell"
    
    print(f"使用git下载 {repo_url}...")
    
    # 检查git-lfs是否安装
    if os.system("git lfs version") != 0:
        print("请先安装 Git LFS:")
        print("https://git-lfs.github.com/")
        return False
    
    # 初始化git lfs
    os.system("git lfs install")
    
    # 克隆仓库
    if os.system(f"git clone {repo_url} {local_dir}") == 0:
        print(f"✅ 模型下载完成！保存在: {os.path.abspath(local_dir)}")
        return True
    else:
        print("❌ git克隆失败")
        return False

if __name__ == "__main__":
    print("FLUX.1-schnell 模型下载工具")
    print("=" * 40)
    
    # 检查是否已存在
    if os.path.exists("./FLUX.1-schnell"):
        print("⚠️  模型目录已存在: ./FLUX.1-schnell")
        response = input("是否重新下载？(y/N): ")
        if response.lower() != 'y':
            print("取消下载")
            sys.exit(0)
    
    # 尝试使用huggingface_hub下载
    print("方法1: 使用huggingface_hub下载")
    if download_flux_model():
        sys.exit(0)
    
    # 如果失败，尝试使用git
    print("\n方法2: 使用git下载")
    if download_with_git():
        sys.exit(0)
    
    print("\n❌ 所有下载方法都失败了")
    print("请检查网络连接或手动下载") 