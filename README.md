# LaTeX Theme

![Typora 2 的 LaTeX Theme 预览，展示双语论文和深色外观](assets/readme/banner.webp)

LaTeX Theme 是一套用于 Typora 2 的中文论文样式，适合用 Markdown 写课程论文和实验报告。主题有浅色和深色外观，支持六级标题、三线表和参考文献脚注。扩展附带双语论文模板和课程论文封面。导出 HTML 或 PDF 时会沿用论文的排版。

## 安装与写作

安装包可在 Windows、macOS 和 Linux 上使用，需要 Typora 2.0.0 Beta 5 或更新版本。

1. 下载 `latex.typora-extension`。[GitHub Releases](https://github.com/YaleCheng404/typora-latex-theme/releases)
2. 打开「设置 → 扩展 → 从文件安装」，选中下载的安装包。再到「设置 → 视图」的主题列表选「LaTeX」。要跟随系统明暗切换，外观选「自动」，深色主题选「与浅色相同」。
3. 从「文件 → 从模板新建 → LaTeX Theme」打开「双语论文」，按 Tab 在题名、作者、摘要和关键词等填写项之间跳转。要加封面，在文档开头输入 `/cover`，选择「课程论文封面」。
4. 在「视图 → 自动编号」开启标题编号。正文从二级标题开始。编号会写入 Markdown，也会显示在 `[toc]` 目录中。

[Typora 主题设置](https://docs.typora.io/guide/themes) · [模板和代码片段](https://docs.typora.io/guide/templates-and-snippets) · [自动编号](https://docs.typora.io/guide/writing-modes#auto-numbering)

封面用「澄川大学」和校徽作示例。插入时可以填写中英文校名。要换校徽，替换 `latex-theme/themes/latex/cover-crest.png` 再构建。

## 效果预览

![同一段论文在浅色和深色外观下的分级标题、公式与三线表](assets/readme/light-dark.webp)

![Typora 导出 PDF 的前两页，左侧是课程论文封面，右侧是含双语摘要和目录的正文](assets/readme/paper.webp)

## 字体

公开包附带 Latin Modern Roman 和 Latin Modern Mono。中文优先使用系统里已有的家族宋和方正公文黑体、楷体、仿宋，缺少时会回退到其他系统字体。Linux 可安装 Noto Serif CJK SC 和 Noto Sans CJK SC。

本机完整包还包含七个中文字体文件。家族宋仅供个人本地试用，方正公文字体按原字库授权使用。分发完整包或嵌入了这些字体的导出文件，也须遵守相应授权。[字体来源与使用条款](https://github.com/Keldos-Li/typora-latex-theme-fonts)

## 导出

- 导出 PDF 时，在「设置 → 导出与发布 → PDF」选择 A4。页边距设为上 18 mm、下 16 mm、左右各 20 mm。如果 Windows 版 Beta 5 导出时没有应用边距，把下面这行加到同一配置的「插入额外内容 (HTML)」。

  ```html
  <style>@page { size: A4; margin: 18mm 20mm 16mm 20mm; }</style>
  ```

- 导出 HTML 时，选带样式的版本。Beta 5 导出的内嵌目录会保留层级，目录链接可能无法跳到标题。
- 从 Typora 菜单导出 Word，正文和标题沿用主题设置。要保留三线表等 CSS 样式，可以导出 HTML 或 PDF。

[Typora 导出设置](https://docs.typora.io/guide/export)

## 构建

在仓库根目录用 Python 3.11 或更新版本运行下列命令。

| 命令 | 安装包 |
| --- | --- |
| `python build.py` | `dist/latex.typora-extension` |
| `python build.py --local` | `dist/local/latex-local.typora-extension` |

首次构建完整包时，脚本从字体仓库的固定提交下载中文字体并核对校验值。家族宋转为 WOFF 后保留原字形和字重，Typora 加载或嵌入的字体文件也更小。首次转换需要 FontTools。

```sh
python -m pip install "fonttools==4.69.1"
```

两个安装包用的是同一个扩展 ID。要切换版本，直接安装另一种即可。

## 鸣谢

感谢 Keldos-Li 和原项目贡献者。Typora 2 版沿用了原项目的中文论文字体搭配、标题层级和三线表样式。[原项目](https://github.com/Keldos-Li/typora-latex-theme)

主题源码采用 [GPL-3.0](LICENSE)，字体许可随安装包附带。上游作者和许可见 [credits.md](credits.md)。
