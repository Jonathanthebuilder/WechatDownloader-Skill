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

  使用方法

  直接在 Claude Code 中使用：
  - 输入包含微信文章链接的内容
  - Claude 会自动检测并使用此技能下载文章

  或命令行使用：
  python3 scripts/download_wechat.py "https://mp.weixin.qq.com/s/xxx" ./output

  贡献

  欢迎提交 Issue 和 Pull Request 来改进这个技能。

  许可证

  MIT License

  **LICENSE 文件**：
  ```text
  MIT License

  Copyright (c) 2026 Jonathan

  Permission is hereby granted, free of charge, to any person obtaining a copy
  of this software and associated documentation files (the "Software"), to deal
  in the Software without restriction, including without limitation the rights
  to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
  copies of the Software, and to permit persons to whom the Software is
  furnished to do so, subject to the following conditions:

  The above copyright notice and this permission notice shall be included in all
  copies or substantial portions of the Software.

  THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
  IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
  FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
  AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
  LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
  OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
  SOFTWARE.

  仓库结构

  wechat-downloader-skill/
  ├── README.md
  ├── LICENSE
  ├── SKILL.md
  ├── CLAUDE.md
  ├── scripts/
  │   └── download_wechat.py
  └── examples/
      └── sample-output/
