#!/usr/bin/env python3
"""
检查FLUX.1-schnell Hugging Face Space的详细信息
"""

import requests
import json
from urllib.parse import urljoin

def check_flux_space():
    """检查FLUX.1-schnell Space的信息"""
    
    # Space的基本信息
    space_info = {
        "name": "FLUX.1-schnell",
        "organization": "black-forest-labs",
        "space_url": "https://huggingface.co/spaces/black-forest-labs/FLUX.1-schnell",
        "direct_url": "https://black-forest-labs-flux-1-schnell.hf.space",
        "api_url": "https://api-inference.huggingface.co/models/black-forest-labs/FLUX.1-schnell"
    }
    
    print("🚀 FLUX.1-schnell Hugging Face Space 信息")
    print("=" * 50)
    
    for key, value in space_info.items():
        print(f"{key.replace('_', ' ').title()}: {value}")
    
    print("\n📋 访问方式:")
    print("1. 网页界面: https://black-forest-labs-flux-1-schnell.hf.space")
    print("2. Spaces页面: https://huggingface.co/spaces/black-forest-labs/FLUX.1-schnell")
    print("3. API调用: https://api-inference.huggingface.co/models/black-forest-labs/FLUX.1-schnell")
    
    print("\n💡 主要功能:")
    print("- 在线模型演示")
    print("- Web用户界面")
    print("- REST API接口")
    print("- 模型文档和示例")
    
    print("\n🔧 使用建议:")
    print("1. 如果想快速体验模型功能，直接访问网页界面")
    print("2. 如果想集成到应用中，使用API接口")
    print("3. 如果想本地运行，下载模型文件")
    
    # 尝试获取Space的详细信息
    try:
        api_url = "https://huggingface.co/api/spaces/black-forest-labs/FLUX.1-schnell"
        response = requests.get(api_url, timeout=10)
        
        if response.status_code == 200:
            data = response.json()
            print(f"\n📊 Space状态: {data.get('stage', 'Unknown')}")
            print(f"🖥️  硬件: {data.get('hardware', 'Unknown')}")
            print(f"👥 点赞数: {data.get('likes', 'Unknown')}")
            
            if 'tags' in data:
                print(f"🏷️  标签: {', '.join(data['tags'])}")
                
        else:
            print(f"\n⚠️  无法获取Space详细信息 (状态码: {response.status_code})")
            
    except Exception as e:
        print(f"\n⚠️  获取Space信息时出错: {e}")

def test_space_access():
    """测试Space是否可访问"""
    
    print("\n🔍 测试Space可访问性...")
    
    urls_to_test = [
        "https://black-forest-labs-flux-1-schnell.hf.space",
        "https://huggingface.co/spaces/black-forest-labs/FLUX.1-schnell"
    ]
    
    for url in urls_to_test:
        try:
            response = requests.get(url, timeout=10)
            if response.status_code == 200:
                print(f"✅ {url} - 可访问")
            else:
                print(f"⚠️  {url} - 状态码: {response.status_code}")
        except Exception as e:
            print(f"❌ {url} - 无法访问: {e}")

if __name__ == "__main__":
    check_flux_space()
    test_space_access()
    
    print("\n🎯 总结:")
    print("black-forest-labs-flux-1-schnell.hf.space 是FLUX.1-schnell模型的")
    print("在线演示和API服务地址，你可以直接在上面体验模型功能！") 