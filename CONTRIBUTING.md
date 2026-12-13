# 参与维护 · Contributing

报告问题时请附上课程或阅读链接、浏览器版本、设备、操作步骤、预期结果和实际结果。音频问题请标明单词或段落及播放速度。截图请遮盖个人信息。

For a bug report, include the entry URL, browser version, device, reproduction steps, expected result and observed result. For playback issues, identify the word or paragraph and speed. Remove personal details from screenshots.

## 本地检查 · Local checks

使用 Python 3.12，在仓库根目录运行以下命令。测试会临时启动仅本机可访问的服务器。

Use Python 3.12 from the repository root. The tests start and stop their own loopback HTTP server.

```sh
python3 -m venv .venv
. .venv/bin/activate
python -m pip install -r tests/requirements.txt
python -m playwright install chromium
python tests/check_reader.py
```

如已安装 Chromium，可跳过浏览器下载并设置 `CHROMIUM_PATH`。测试检查音频引用、文件头、页面导航、朗读按钮、词卡和翻译开关。请另行试听改动涉及的音频。

To use an existing Chromium installation, skip the browser download and set `CHROMIUM_PATH` to its executable. Tests check audio references and headers, navigation, playback button counts, word cards and translation controls. Listen to affected clips manually to verify pronunciation and timing.

## 提交变更 · Proposing changes

一次解决一个问题，说明验证方式。页面为生成文件，请说明如何在下次生成时保留修复。只提交有权分享的内容，并说明新增素材的来源及授权。请勿直接插入未经审核的 HTML。

Keep each change focused and include verification steps. Explain how to preserve fixes when the page is regenerated. Supply sources and permissions for any new materials. Review embedded markup carefully because the reader renders entry HTML directly. See [license scope](LICENSE).
