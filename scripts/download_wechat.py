#!/usr/bin/env python3
"""
微信文章下载器
下载微信公众号文章到本地，包括图片和完整样式
"""
import re
import os
import sys
import requests
import html
from urllib.parse import urlparse

def download_article(url, output_dir="."):
    """
    下载微信文章到本地

    Args:
        url: 微信文章链接
        output_dir: 输出目录
    """
    HEADERS = {
        'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36',
    }

    print(f"正在下载文章: {url}")

    # 1. 获取HTML
    response = requests.get(url, headers=HEADERS, timeout=30)
    response.raise_for_status()
    html_content = response.text
    print(f"HTML获取成功，大小: {len(html_content)} 字符")

    # 2. 修复协议相对链接（关键修复）
    # 将 //res.wx.qq.com 转换为 https://res.wx.qq.com
    # 否则本地打开时CSS无法加载
    html_content = re.sub(r'href="//res\.wx\.qq\.com/', r'href="https://res.wx.qq.com/', html_content)
    html_content = re.sub(r'src="//res\.wx\.qq\.com/', r'src="https://res.wx.qq.com/', html_content)
    print(f"已修复协议相对链接")

    # 3. 保存原始HTML
    os.makedirs(output_dir, exist_ok=True)
    original_path = os.path.join(output_dir, "original.html")
    with open(original_path, 'w', encoding='utf-8') as f:
        f.write(html_content)

    # 4. 提取图片URL - 微信图片域名特征
    patterns = [
        r'data-src="(https://[^"]*mmbiz\.qpic\.cn/[^"]+)"',
        r'data-src="(https://[^"]*mmecoa\.qpic\.cn/[^"]+)"',
    ]

    urls = []
    for pattern in patterns:
        urls.extend(re.findall(pattern, html_content))

    # 去重（处理HTML实体编码）
    seen = set()
    unique_urls = []
    for url in urls:
        decoded = html.unescape(url)
        if decoded not in seen:
            seen.add(decoded)
            unique_urls.append(decoded)

    print(f"\n发现图片: {len(unique_urls)} 张")

    # 5. 下载图片
    images_dir = os.path.join(output_dir, "images")
    os.makedirs(images_dir, exist_ok=True)

    url_to_local = {}
    url_to_escaped = {}

    for i, url in enumerate(unique_urls, 1):
        # 清理URL
        clean_url = url
        clean_url = re.sub(r'#.*', '', clean_url)
        clean_url = re.sub(r'&wxfrom=[^&]*&wx_lazy=[^&]*(&wx_co=[^&]*)?&tp=wxpic', '', clean_url)
        clean_url = re.sub(r'&from=appmsg', '', clean_url)

        # 从URL路径判断图片类型（微信特有格式）
        path = clean_url.lower()
        if '/mmbiz_png/' in path or '/mmecoa_png/' in path:
            ext = '.png'
        elif '/mmbiz_gif/' in path:
            ext = '.gif'
        elif '/mmbiz_jpg/' in path or '/mmecoa_jpg/' in path:
            ext = '.jpg'
        elif '/mmbiz_jpeg/' in path:
            ext = '.jpg'
        elif '/mmbiz_webp/' in path:
            ext = '.webp'
        else:
            # 从wx_fmt参数获取
            fmt = re.search(r'wx_fmt=(png|jpg|jpeg|gif|webp)', clean_url)
            ext = f'.{fmt.group(1)}' if fmt else '.jpg'
            if ext == '.jpeg':
                ext = '.jpg'

        filename = f"img_{i:04d}{ext}"
        local_path = f"images/{filename}"

        try:
            img_resp = requests.get(clean_url, headers={'Referer': 'https://mp.weixin.qq.com/'}, timeout=30)
            if img_resp.status_code == 200 and len(img_resp.content) > 500:
                filepath = os.path.join(images_dir, filename)
                with open(filepath, 'wb') as f:
                    f.write(img_resp.content)
                url_to_local[url] = local_path
                url_to_escaped[html.escape(url)] = local_path
                print(f"[{i}/{len(unique_urls)}] ✓ {filename} ({len(img_resp.content)} bytes)")
            else:
                print(f"[{i}/{len(unique_urls)}] ✗ HTTP {img_resp.status_code}")
        except Exception as e:
            print(f"[{i}/{len(unique_urls)}] ✗ Error: {e}")

    print(f"\n下载完成: {len(url_to_local)} 张图片")

    # 6. 更新HTML中的图片链接为本地路径
    updated = html_content

    # 先处理转义后的URL（HTML中实际存储的格式）
    for escaped_url, local_path in url_to_escaped.items():
        updated = updated.replace(f'data-src="{escaped_url}"', f'data-src="{local_path}" src="{local_path}"')
        updated = updated.replace(f'src="{escaped_url}"', f'src="{local_path}"')

    # 再处理未转义的URL
    for original_url, local_path in url_to_local.items():
        updated = updated.replace(f'data-src="{original_url}"', f'data-src="{local_path}" src="{local_path}"')
        updated = updated.replace(f'src="{original_url}"', f'src="{local_path}"')

    # 7. 保存最终HTML
    index_path = os.path.join(output_dir, "index.html")
    with open(index_path, 'w', encoding='utf-8') as f:
        f.write(updated)

    # 验证
    css_count = len(re.findall(r'href="https://res\.wx\.qq\.com[^"]*\.css', updated))
    remaining = len(re.findall(r'data-src="https://[^"]*mmbiz\.qpic\.cn', updated))
    local_refs = len(re.findall(r'data-src="images/', updated))

    print(f"\n✅ 保存完成!")
    print(f"   - CSS引用: {css_count} 个")
    print(f"   - 本地图片: {local_refs} 个")
    print(f"   - 剩余远程: {remaining} 个")
    print(f"\n📖 打开 {index_path} 查看文章")

    return {
        'images': len(url_to_local),
        'css': css_count,
        'remaining': remaining,
        'index_path': index_path
    }

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("用法: python3 download_wechat.py <微信文章URL> [输出目录]")
        print("示例: python3 download_wechat.py https://mp.weixin.qq.com/s/xxx ./output")
        sys.exit(1)

    url = sys.argv[1]
    output_dir = sys.argv[2] if len(sys.argv) > 2 else "output"

    download_article(url, output_dir)
