# LaTeX Theme

适用于 Typora 2 的中文 LaTeX 论文主题。支持明暗外观、六级标题、三线表、公式和方括号脚注。正文默认五号（10.5 pt）、1.618 倍行距。

![LaTeX 的论文排版预览](assets/store/extensions/screenshot.webp)

## 安装

需要 Typora 2.0.0 Beta 5 或更新版本。下载已发布的安装包，按对应入口安装。[GitHub Releases](https://github.com/YaleCheng404/typora-latex-theme/releases)

| 安装包 | 安装入口 | 内容 |
| --- | --- | --- |
| `latex.typora-extension` | 设置 → 扩展 → 从文件安装 | LaTeX、编号大纲、双语论文模板、课程封面 |
| `latex-lite.typora-theme` | 设置 → 视图 → 从本地文件安装 | LaTeX Lite 纯主题 |

安装后在「设置 → 视图」选择 LaTeX 或 LaTeX Lite。要跟随系统明暗外观，将外观设为「自动」，深色主题选「与浅色相同」。[Typora 主题设置](https://docs.typora.io/guide/themes)

## 写作与导出

- 在「设置 → 视图」的主题选项中调整纸面大小、缩放、正文对齐、引文、代码边框和标题编号。编号可从 H2、H1 开始或关闭。
- 启用完整扩展时，允许扩展只读访问当前文档。编号大纲用这项权限读取标题，点击条目即可跳转。[Typora 扩展权限](https://docs.typora.io/guide/extensions#permissions)
- 从「文件 → 从模板新建 → LaTeX Theme」选择「双语论文」，按 Tab 跳转填写项。输入 `/cover` 可插入课程封面。[Typora 模板与片段](https://docs.typora.io/guide/templates-and-snippets)
- 使用 Typora 原生引文功能时，可在文档的 YAML 区指定 `bibliography` 和 `csl`。仓库附有 GB/T 7714 顺序编码制示例。[示例文档](examples/citations.md) · [BibTeX 文献库](examples/references.bib) · [Typora 引文指南](https://docs.typora.io/guide/citations)
- 导出 PDF 时选择 A4，主题为纸面设置了上 18 mm、左右各 20 mm、下 16 mm 的页边距。导出 HTML 时选择带样式的版本。[Typora 导出设置](https://docs.typora.io/guide/export)

西文正文优先使用 Paper Roman，代码优先使用 Paper Mono。macOS 和 Windows 的中文正文优先回退到家族宋，Linux 优先用 Noto 或思源宋体。标题、引文和表头按各自的字形需求选择本机字体。[字体来源与许可](latex-theme/themes/latex/fonts/MANIFEST-LaTeX-Paper.txt)

## 构建

用 Python 3.11 或更新版本在仓库根目录运行 `python build.py`。安装包位于 `dist/`，商店投稿源码位于 `dist/store/`。

安装包使用仓库中已有的 WOFF2。要重新生成字体，下载 Latin Modern 2.007 OTF 压缩包，在仓库根目录运行下列命令。依赖版本由脚本固定。[GUST 字体归档](https://www.gust.org.pl/projects/e-foundry/latin-modern/download/Latin_Modern-otf-2_007-31_03_2026.zip)

```sh
uv run --python 3.15 scripts/prepare-paper-fonts.py Latin_Modern-otf-2_007-31_03_2026.zip
```

项目采用 GPL-3.0，随包字体采用 GUST 字体许可。[上游主题与编号大纲](https://github.com/Keldos-Li/typora-latex-theme/pull/209) · [鸣谢](credits.md) · [GPL-3.0](LICENSE)
