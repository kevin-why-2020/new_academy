# Huayi Wang · Academic homepage

[Home](https://kevin-why-2020.github.io/new_academy/) · [Publications](https://kevin-why-2020.github.io/new_academy/publications/) · [CV](https://kevin-why-2020.github.io/new_academy/cv/)

静态学术主页，默认英文，支持切换中文。文章标题和摘要保留原文。无需 Jekyll、Node.js 或外部字体。

## 维护

- 编辑 `tools/papers.json` 更新论文。前两条显示在首页。将图放进 `assets/`，填写文件名。手稿归入 `manuscript`，没有作者列表时不生成 BibTeX。
- 在 `tools/build.py` 更新个人简介、教育经历和联系方式。样式和交互分别位于 `assets/site.css` 和 `assets/site.js`。
- 在仓库根目录使用 Python 3.9 或更高版本运行以下命令。生成器只使用标准库。

```sh
python3 tools/build.py
python3 -m http.server 8000 --bind 127.0.0.1
```

访问 <http://127.0.0.1:8000/> 检查结果。请同时提交源文件和重新生成的三个 HTML 文件。直接修改 HTML 会在下次生成时被覆盖。

## 发布

GitHub Pages 从发布分支的根目录提供静态文件，保留 `.nojekyll`。迁移域名时请同时更新生成器中的 URL 并重新生成。
