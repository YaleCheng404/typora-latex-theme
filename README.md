<h1 align="center">LaTeX Theme</h1>

<p align="center">Typora 2 的中文论文主题</p>

<p align="center">
  <a href="https://github.com/YaleCheng404/typora-latex-theme/releases/latest/download/latex.typora-extension">下载完整扩展</a>
  &nbsp;·&nbsp;
  <a href="https://github.com/YaleCheng404/typora-latex-theme/releases/latest/download/latex-lite.typora-theme">下载纯主题</a>
  &nbsp;·&nbsp;
  <a href="#安装">安装说明</a>
</p>

<p align="center">
  <img src="assets/store/extensions/screenshot.webp" width="780" alt="完整版导出的 A4 课程封面与双语正文">
</p>

## 安装

需要 Typora 2.0.0 Beta 5 或更新版本。两个包可以同时安装。[版本记录](https://github.com/YaleCheng404/typora-latex-theme/releases/latest)

| 版本 | 包含内容 | 菜单名称 |
| --- | --- | --- |
| LaTeX Theme | 主题、双语论文模板、课程封面 | LaTeX |
| LaTeX Lite | 论文主题 | LaTeX Lite |

- 完整扩展在「设置 → 扩展 → 从文件安装」中导入 `latex.typora-extension`。装好后到「设置 → 视图」选择 LaTeX。
- 纯主题在「设置 → 视图 → 从本地文件安装」中导入 `latex-lite.typora-theme`，再选用 LaTeX Lite。

要跟随系统切换明暗外观，将外观设为「自动」，深色主题设为「与浅色相同」。[Typora 主题设置](https://docs.typora.io/guide/themes)

<details>
<summary>浅色与深色预览</summary>

<img src="assets/store/themes/cover.webp" width="640" alt="同一篇论文在 LaTeX Lite 的浅色与深色外观下显示公式、标题和三线表">

</details>

## 写论文

安装完整扩展后，打开「文件 → 从模板新建 → LaTeX Theme」，选择「双语论文」。用 Tab 在题名、作者、摘要等填写项之间跳转。在文档开头输入 `/cover`，选择「课程论文封面」即可插入封面和分页。中英文校名可以直接填写。[Typora 模板和代码片段](https://docs.typora.io/guide/templates-and-snippets)

正文从二级标题写起。在「视图 → 自动编号」开启标题编号后，Markdown 和 `[toc]` 目录都会更新。[Typora 自动编号](https://docs.typora.io/guide/writing-modes#auto-numbering)

## 论文版式

两版适合写课程论文、文献综述和实验报告，都支持六级标题、三线表和方括号脚注。

| 位置 | 字号与样式 |
| --- | --- |
| 正文 | 小四（12 pt），宋体风格常规字，1.5 倍行距 |
| 题名 | 二号（22 pt），黑体风格粗字，居中 |
| 章、节、小节标题 | 三号（16 pt）、四号（14 pt）、小四（12 pt），均用黑体风格粗字 |

课程另给了模板时，以模板为准。[课程论文格式范例](https://gs.cuc.edu.cn/py/2018/0524/c5007a129261/page.htm) · [文献综述格式范例](https://jgxy.shiep.edu.cn/_upload/article/files/a1/89/87d931d2418a8abbc0f77d3024c2/5d0ecb61-879c-4591-b37b-d9c737c35e60.pdf#page=17)

两版内置 Latin Modern 2.007 的 Roman 和 Mono 字体。中文正文优先用 Noto Serif SC，标题优先用 Noto Sans SC。缺少这些字体时，正文可用系统宋体，标题可用苹方或微软雅黑等。Linux 可安装 Noto Serif CJK SC 和 Noto Sans CJK SC。

阅读时先用系统为显示器推荐的缩放，再在 Typora 的「视图 → 放大」或「缩小」调整窗口。Windows 的快捷键是 `Ctrl+Shift+=` 和 `Ctrl+Shift+-`。交稿前用导出的 A4 页面检查字号、行距和分页。[Typora 窗口缩放](https://docs.typora.io/guide/window#zoom)

## 导出

- **PDF**　选 A4，上边距 18 mm、下边距 16 mm、左右各 20 mm。Windows Beta 5 未应用边距时，在导出配置的「插入额外内容 (HTML)」中填入 `<style>@page { size: A4; margin: 18mm 20mm 16mm 20mm; }</style>`。
- **HTML**　选带样式的版本。Beta 5 导出的内嵌目录可能无法跳到标题。
- **Word**　可保留正文、标题和分页，字体取决于导出配置。需要保留三线表时，选 PDF 或带样式的 HTML。

[Typora 导出设置](https://docs.typora.io/guide/export)

## 构建与许可

用 Python 3.11 或更新版本在仓库根目录运行 `python build.py`。`dist/` 存放安装包，`dist/store/` 存放商店投稿。主题样式位于 `latex-theme/themes/latex/`。

项目源自 Keldos-Li 和贡献者的中文论文主题，沿用 GPL-3.0。字体许可随安装包附带。[原项目](https://github.com/Keldos-Li/typora-latex-theme) · [鸣谢与许可](credits.md) · [GPL-3.0](LICENSE)
