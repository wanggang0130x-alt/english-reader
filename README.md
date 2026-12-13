# English Reader · 王总英语点读

[在线使用 · Open the reader](https://wanggang0130x-alt.github.io/english-reader/) · [贡献指南 · Contributing](CONTRIBUTING.md)

面向中文学习者的英语点读网页。打开一节课程，点击英文单词或下划线词块即可听发音、查看中文释义。点击段落左侧的 ▶ 练习跟读。在阅读文章中，可以先听全文，再展开中文核对理解。

English Reader helps Chinese speakers practise English. Tap a word or an underlined phrase to hear it and see its meaning. Play a single paragraph or listen to a complete reading, then reveal the translation to check your understanding. Choose 0.75×, 0.85× or 1× playback speed.

## 本地运行 · Run locally

在仓库根目录执行以下命令。页面无需构建，保留音频目录与网页的相对位置即可。

Run the following command from the repository root, then open [localhost](http://127.0.0.1:8000/). The site has no build step. Keep the audio directory alongside the page.

```sh
python3 -m http.server 8000 --bind 127.0.0.1
```

## 文件结构 · Repository layout

| Path | 内容 | Purpose |
| --- | --- | --- |
| `index.html` | 已生成的页面、词典和课程数据 | Generated page with embedded styles, scripts, glossary and entries |
| `audio/` | 单词和段落音频 | MP3 files referenced by the page |
| `tests/` | 发布前检查 | Audio reference checks and Chromium interaction tests |

页面通过 `#/lesson/<id>` 和 `#/reading/<id>` 定位内容。分享时可以直接复制地址栏里的链接。

Each entry has a shareable URL. Copy the address after opening a lesson or reading. The repository does not include the content generator, so direct edits to the HTML may be overwritten.

## 授权 · Licensing

[MIT](LICENSE) 仅适用于页面代码（HTML 结构、CSS 和 JavaScript 逻辑）、测试和工作流。内嵌的 DATA 数据、课程、阅读材料、翻译、词典和音频不在授权范围内。复用这些内容需要另行确认权限。

The [MIT license](LICENSE) covers only the HTML structure, CSS, JavaScript logic, tests and workflow code. Embedded DATA, lessons, readings, translations, glossary content and audio are excluded. Check rights separately before reusing those materials.
