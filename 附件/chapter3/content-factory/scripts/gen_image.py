#!/usr/bin/env python3
"""
配图生成脚本 - AI 内容工厂
用法: python gen_image.py --prompt "图片描述" --output "输出路径"

支持两种模式：
1. 有 API Key 时：调用 DALL-E API 生成真实图片
2. 无 API Key 时：生成带文字描述的 SVG 占位图
"""

import argparse
import os
import sys
from pathlib import Path

# 尝试导入可选依赖
try:
    import requests
    HAS_REQUESTS = True
except ImportError:
    HAS_REQUESTS = False


def generate_placeholder_svg(prompt: str, output_path: str, width: int = 1200, height: int = 675):
    """生成 SVG 占位图，包含 prompt 文字描述"""
    # 截断过长的 prompt
    display_text = prompt[:80] + "..." if len(prompt) > 80 else prompt

    svg_content = f'''<?xml version="1.0" encoding="UTF-8"?>
<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}">
  <defs>
    <linearGradient id="bg" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" style="stop-color:#667eea;stop-opacity:1" />
      <stop offset="100%" style="stop-color:#764ba2;stop-opacity:1" />
    </linearGradient>
  </defs>
  <rect width="{width}" height="{height}" fill="url(#bg)"/>
  <rect x="40" y="40" width="{width-80}" height="{height-80}" rx="16" ry="16"
        fill="none" stroke="rgba(255,255,255,0.3)" stroke-width="2" stroke-dasharray="8,4"/>
  <text x="{width//2}" y="{height//2 - 30}" text-anchor="middle"
        font-family="Arial, sans-serif" font-size="24" fill="white" font-weight="bold">
    AI Generated Image Placeholder
  </text>
  <text x="{width//2}" y="{height//2 + 20}" text-anchor="middle"
        font-family="Arial, sans-serif" font-size="16" fill="rgba(255,255,255,0.8)">
    {display_text}
  </text>
  <text x="{width//2}" y="{height - 60}" text-anchor="middle"
        font-family="Arial, sans-serif" font-size="12" fill="rgba(255,255,255,0.5)">
    {width}x{height} · content-factory · placeholder
  </text>
</svg>'''

    # 确保输出目录存在
    os.makedirs(os.path.dirname(output_path) if os.path.dirname(output_path) else ".", exist_ok=True)

    # 如果输出路径是 .png，保存为 .svg（占位模式）
    if output_path.endswith('.png'):
        output_path = output_path.replace('.png', '.svg')

    with open(output_path, 'w', encoding='utf-8') as f:
        f.write(svg_content)

    print(f"✓ 占位图已生成: {output_path}")
    return output_path


def generate_with_api(prompt: str, output_path: str, api_key: str):
    """调用 OpenAI DALL-E API 生成图片"""
    if not HAS_REQUESTS:
        print("⚠ requests 库未安装，回退到占位图模式")
        return generate_placeholder_svg(prompt, output_path)

    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json"
    }

    payload = {
        "model": "dall-e-3",
        "prompt": prompt,
        "n": 1,
        "size": "1792x1024",
        "quality": "standard"
    }

    try:
        response = requests.post(
            "https://api.openai.com/v1/images/generations",
            headers=headers,
            json=payload,
            timeout=60
        )
        response.raise_for_status()

        image_url = response.json()["data"][0]["url"]

        # 下载图片
        img_response = requests.get(image_url, timeout=30)
        img_response.raise_for_status()

        os.makedirs(os.path.dirname(output_path) if os.path.dirname(output_path) else ".", exist_ok=True)
        with open(output_path, 'wb') as f:
            f.write(img_response.content)

        print(f"✓ 图片已生成: {output_path}")
        return output_path

    except Exception as e:
        print(f"⚠ API 调用失败 ({e})，回退到占位图模式")
        return generate_placeholder_svg(prompt, output_path)


def main():
    parser = argparse.ArgumentParser(description="AI 内容工厂 - 配图生成脚本")
    parser.add_argument("--prompt", required=True, help="图片描述 prompt")
    parser.add_argument("--output", required=True, help="输出文件路径")
    parser.add_argument("--api-key", default=None, help="OpenAI API Key（也可通过 OPENAI_API_KEY 环境变量设置）")

    args = parser.parse_args()

    # 获取 API Key
    api_key = args.api_key or os.environ.get("OPENAI_API_KEY")

    if api_key:
        generate_with_api(args.prompt, args.output, api_key)
    else:
        print("ℹ 未检测到 API Key，使用占位图模式")
        generate_placeholder_svg(args.prompt, args.output)


if __name__ == "__main__":
    main()
