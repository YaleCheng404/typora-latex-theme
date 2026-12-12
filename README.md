# LaTeX Theme

适合用 Typora 写中文课程论文、文献综述和实验报告。两版共用明暗配色、六级标题、三线表和方括号脚注。

![同一篇论文在 LaTeX Lite 浅色与深色主题下的排版](assets/store/themes/cover.webp)

## 安装

使用 Typora 2.0.0 Beta 5 或更新版本。[GitHub Releases](https://github.com/YaleCheng404/typora-latex-theme/releases/latest)

| 版本 | 安装包 | 用法 |
| --- | --- | --- |
| LaTeX Theme | `latex.typora-extension` | 在「设置 → 扩展 → 从文件安装」中导入。在「设置 → 视图」选择 LaTeX。 |
| LaTeX Lite | `latex-lite.typora-theme` | 在「设置 → 视图 → 从本地文件安装」选择安装包，再选用 LaTeX Lite。 |

两个版本可以同时安装。要跟随系统切换明暗外观，在「设置 → 视图」将外观设为「自动」，深色主题设为「与浅色相同」。[Typora 主题设置](https://docs.typora.io/guide/themes)

## 论文模板和封面

安装 LaTeX Theme 扩展后，从「文件 → 从模板新建 → LaTeX Theme」选择「双语论文」。按 Tab 依次填写题名、作者和摘要。在文档开头输入 `/cover`，选中「课程论文封面」即可插入封面和分页。中英文校名可以直接填写。[Typora 模板和代码片段](https://docs.typora.io/guide/templates-and-snippets)

正文从二级标题写起。要给章节编号，在「视图 → 自动编号」中开启标题编号，Markdown 和 `[toc]` 目录会同步更新。[Typora 自动编号](https://docs.typora.io/guide/writing-modes#auto-numbering)

![从 Typora 导出的课程论文封面和双语正文](assets/store/extensions/screenshot.webp)

## 论文版式与阅读缩放

正文用小四（12 pt）宋体风格常规字，行距为 1.5 倍。题名用二号（22 pt），正文的章、节、小节分别用三号（16 pt）、四号（14 pt）、小四（12 pt），标题用黑体风格粗字。课程或学院另给了模板时，以模板为准。[课程论文格式范例](https://gs.cuc.edu.cn/py/2018/0524/c5007a129261/page.htm) · [文献综述格式范例](https://jgxy.shiep.edu.cn/_upload/article/files/a1/89/87d931d2418a8abbc0f77d3024c2/5d0ecb61-879c-4591-b37b-d9c737c35e60.pdf#page=17)

阅读时先采用系统为显示器建议的缩放，再用 Typora 的「视图 → 放大」或「视图 → 缩小」调整窗口。Windows 可按 `Ctrl+Shift+=` 放大，按 `Ctrl+Shift+-` 缩小。交作业时以导出的 A4 页面核对字号和行距。[Typora 窗口缩放](https://docs.typora.io/guide/window#zoom)

两版内置 Latin Modern 2.007 的 Roman 和 Mono 字体。中文正文优先使用 Noto Serif SC，再回退到系统宋体等字体。标题优先使用 Noto Sans SC，苹方和微软雅黑也可作为回退字体。Linux 可安装 Noto Serif CJK SC 和 Noto Sans CJK SC。

## 导出

- PDF 选 A4，上下边距分别设为 18 mm 和 16 mm，左右各 20 mm。Windows Beta 5 未应用边距时，在导出配置的「插入额外内容 (HTML)」中填入 `<style>@page { size: A4; margin: 18mm 20mm 16mm 20mm; }</style>`。
- HTML 选择带样式的版本。Beta 5 导出的内嵌目录可能无法跳到标题。
- Word 可保留正文、标题和分页，字体取决于导出配置。需要保留三线表时，使用 PDF 或带样式的 HTML。

[Typora 导出设置](https://docs.typora.io/guide/export)

## 构建

使用 Python 3.11 或更新版本，在仓库根目录运行 `python build.py`。两个安装包写入 `dist/`，商店投稿目录位于 `dist/store/`。主题样式在 `latex-theme/themes/latex/`。

项目沿用 Keldos-Li 和贡献者的中文论文主题。字体许可随包附带。[原项目](https://github.com/Keldos-Li/typora-latex-theme) · [鸣谢与许可](credits.md) · [GPL-3.0](LICENSE)
