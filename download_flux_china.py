#!/usr/bin/env python3
"""
FLUX.1-schnell 模型中国大陆镜像下载脚本
支持多个国内镜像源
"""

import os
import sys
import subprocess
from pathlib import Path

# 镜像源配置
MIRRORS = {
    "modelscope": {
        "name": "ModelScope镜像",
        "url": "https://modelscope.cn/black-forest-labs/FLUX.1-schnell.git",
        "description": "阿里云ModelScope官方镜像"
    },
    "hf-mirror": {
        "name": "HF-Mirror镜像", 
        "url": "https://hf-mirror.com/black-forest-labs/FLUX.1-schnell",
        "description": "HF-Mirror社区镜像"
    },
    "tuna": {
        "name": "清华大学镜像",
        "url": "https://mirrors.tuna.tsinghua.edu.cn/huggingface/black-forest-labs/FLUX.1-schnell",
        "description": "清华大学TUNA镜像"
    },
    "ustc": {
        "name": "中科大镜像",
        "url": "https://mirrors.ustc.edu.cn/huggingface/black-forest-labs/FLUX.1-schnell", 
        "description": "中国科学技术大学镜像"
    },
    "original": {
        "name": "原始地址",
        "url": "https://huggingface.co/black-forest-labs/FLUX.1-schnell",
        "description": "Hugging Face原始地址（可能较慢）"
    }
}

def check_git_lfs():
    """检查Git LFS是否安装"""
    try:
        result = subprocess.run(["git", "lfs", "version"], 
                              capture_output=True, text=True, check=True)
        print("✅ Git LFS已安装")
        return True
    except (subprocess.CalledProcessError, FileNotFoundError):
        print("❌ Git LFS未安装")
        print("请先安装Git LFS:")
        print("  macOS: brew install git-lfs")
        print("  Ubuntu: sudo apt install git-lfs")
        print("  Windows: https://git-lfs.github.com/")
        return False

def download_with_mirror(mirror_key, local_dir="./FLUX.1-schnell"):
    """使用指定镜像下载模型"""
    mirror = MIRRORS[mirror_key]
    
    print(f"\n🔄 尝试使用 {mirror['name']} 下载...")
    print(f"   描述: {mirror['description']}")
    print(f"   地址: {mirror['url']}")
    
    # 初始化git lfs
    subprocess.run(["git", "lfs", "install"], check=True)
    
    # 如果目录已存在，先删除
    if os.path.exists(local_dir):
        print(f"⚠️  目录 {local_dir} 已存在，正在删除...")
        subprocess.run(["rm", "-rf", local_dir], check=True)
    
    try:
        # 克隆仓库
        result = subprocess.run(
            ["git", "clone", mirror["url"], local_dir],
            capture_output=True,
            text=True,
            timeout=300  # 5分钟超时
        )
        
        if result.returncode == 0:
            print(f"✅ 使用 {mirror['name']} 下载成功！")
            print(f"   保存位置: {os.path.abspath(local_dir)}")
            return True
        else:
            print(f"❌ 使用 {mirror['name']} 下载失败:")
            print(f"   错误信息: {result.stderr}")
            return False
            
    except subprocess.TimeoutExpired:
        print(f"❌ 使用 {mirror['name']} 下载超时")
        return False
    except Exception as e:
        print(f"❌ 使用 {mirror['name']} 下载出错: {e}")
        return False

def download_with_huggingface_hub():
    """使用huggingface_hub下载"""
    try:
        from huggingface_hub import snapshot_download
    except ImportError:
        print("❌ huggingface_hub未安装")
        print("请运行: pip install huggingface_hub")
        return False
    
    print("\n🔄 尝试使用huggingface_hub下载...")
    
    try:
        snapshot_download(
            repo_id="black-forest-labs/FLUX.1-schnell",
            local_dir="./FLUX.1-schnell",
            local_dir_use_symlinks=False
        )
        print("✅ 使用huggingface_hub下载成功！")
        return True
    except Exception as e:
        print(f"❌ huggingface_hub下载失败: {e}")
        return False

def main():
    """主函数"""
    print("🚀 FLUX.1-schnell 中国大陆镜像下载工具")
    print("=" * 50)
    
    # 检查Git LFS
    if not check_git_lfs():
        print("\n请先安装Git LFS，然后重新运行此脚本")
        return
    
    # 显示可用镜像
    print("\n📋 可用的镜像源:")
    for i, (key, mirror) in enumerate(MIRRORS.items(), 1):
        print(f"  {i}. {mirror['name']} - {mirror['description']}")
    
    # 选择下载方式
    print("\n请选择下载方式:")
    print("  1. 自动尝试所有镜像源（推荐）")
    print("  2. 手动选择镜像源")
    print("  3. 使用huggingface_hub")
    
    choice = input("\n请输入选择 (1-3): ").strip()
    
    if choice == "1":
        # 自动尝试所有镜像源
        print("\n🔄 自动尝试所有镜像源...")
        
        # 首先尝试国内镜像
        for mirror_key in ["modelscope", "hf-mirror", "tuna", "ustc"]:
            if download_with_mirror(mirror_key):
                return
        
        # 如果国内镜像都失败，尝试原始地址
        print("\n⚠️  所有国内镜像都失败了，尝试原始地址...")
        if download_with_mirror("original"):
            return
        
        # 最后尝试huggingface_hub
        print("\n⚠️  Git方式都失败了，尝试huggingface_hub...")
        if download_with_huggingface_hub():
            return
        
        print("\n❌ 所有下载方式都失败了")
        
    elif choice == "2":
        # 手动选择镜像源
        try:
            mirror_num = int(input("请输入镜像源编号 (1-5): ")) - 1
            mirror_keys = list(MIRRORS.keys())
            if 0 <= mirror_num < len(mirror_keys):
                mirror_key = mirror_keys[mirror_num]
                if download_with_mirror(mirror_key):
                    return
            else:
                print("❌ 无效的选择")
        except ValueError:
            print("❌ 请输入有效的数字")
            
    elif choice == "3":
        # 使用huggingface_hub
        if download_with_huggingface_hub():
            return
    else:
        print("❌ 无效的选择")
        return
    
    print("\n❌ 下载失败，请检查网络连接或稍后重试")

if __name__ == "__main__":
    main() 