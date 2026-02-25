# WeChat Downloader Skill for Claude Code

下载微信公众号文章到本地，保留完整排版和样式。

## 功能特性

- 下载微信公众号文章到本地
- 保留完整排版和样式
- 自动下载并本地化图片引用
- 支持批量下载文章
- 可离线浏览的 HTML 输出

## 安装

将 `wechat-downloader` 目录复制到 Claude Code 技能目录：
```bash
~/.claude/custom_skills/wechat-downloader/
```

## 使用方法

直接在 Claude Code 中使用：
- 输入包含微信文章链接的内容
- Claude 会自动检测并使用此技能下载文章

或命令行使用：
```bash
python3 scripts/download_wechat.py "https://mp.weixin.qq.com/s/xxx" ./output
```

通过 Python API 调用：
```python
from scripts.download_wechat import download_article
download_article("https://mp.weixin.qq.com/s/xxx", "./output")
```

## 贡献

欢迎提交 Issue 和 Pull Request 来改进这个技能。

## 许可证

MIT License