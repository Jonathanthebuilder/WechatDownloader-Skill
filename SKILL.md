---
name: wechat-downloader
description: 下载微信公众号文章到本地，保留完整排版和样式。当用户请求下载微信文章链接（mp.weixin.qq.com）或保存微信文章内容时使用此技能。支持：批量下载文章、下载指定文章列表、保存文章HTML到本地、包含图片和样式。
---

# Wechat Downloader

下载微信公众号文章到本地，保留完整排版、图片和样式。

## 快速使用

直接使用脚本下载单篇文章：

```bash
python3 scripts/download_wechat.py "https://mp.weixin.qq.com/s/xxx" ./output
```

或通过Python调用：

```python
from scripts.download_wechat import download_article

download_article("https://mp.weixin.qq.com/s/xxx", "./output")
```

## 输出结构

```
output/
├── index.html         # 可直接在浏览器打开的本地化HTML
├── original.html      # 原始HTML备份
└── images/            # 下载的图片文件夹
    ├── img_0001.png
    ├── img_0002.jpg
    └── ...
```

## 关键技术点

### 1. 协议相对链接修复

**必须修复**，否则本地打开时CSS无法加载：

```python
# 将 //res.wx.qq.com 转换为 https://res.wx.qq.com
html_content = re.sub(r'href="//res\.wx\.qq\.com/', r'href="https://res.wx.qq.com/', html_content)
```

**原因**：协议相对链接 `//` 在本地文件打开时会被浏览器解析为 `file://`，导致CSS加载失败。

### 2. 微信图片域名识别

微信文章图片使用特定域名格式：

- `mmbiz.qpic.cn/mmbiz_png/` - PNG图片
- `mmbiz.qpic.cn/mmbiz_jpg/` - JPG图片
- `mmbiz.qpic.cn/mmbiz_gif/` - GIF图片
- `mmecoa.qpic.cn/mmecoa_*` - 另一种格式

### 3. HTML实体编码处理

HTML中存储的URL使用HTML实体编码（`&amp;`），替换时需要处理：

```python
# 先处理转义后的URL
for escaped_url, local_path in url_to_escaped.items():
    updated = updated.replace(f'data-src="{escaped_url}"', ...)
```

### 4. 图片类型判断

从URL路径判断，而非文件扩展名：

```python
if '/mmbiz_png/' in url:
    ext = '.png'
elif '/mmbiz_gif/' in url:
    ext = '.gif'
```

## 批量下载

对于多个文章链接，循环调用即可：

```python
urls = [
    "https://mp.weixin.qq.com/s/xxx1",
    "https://mp.weixin.qq.com/s/xxx2",
]

for i, url in enumerate(urls, 1):
    output_dir = f"article_{i}"
    download_article(url, output_dir)
```

## 验证下载质量

检查以下指标确保下载成功：

- **CSS引用**：应该有约19个 `href="https://res.wx.qq.com...css"`
- **本地图片**：`data-src="images/` 应该与发现图片数一致
- **剩余远程**：`data-src="https://mmbiz.qpic.cn` 应该为0

## 常见问题

### 图片下载失败

某些图片可能因为防盗链返回HTTP 200但内容为空，脚本会过滤掉小于500字节的响应。

### CSS未加载

确保协议相对链接已修复，检查 `href="https://res.wx.qq.com` 的数量是否正常（约19个）。
