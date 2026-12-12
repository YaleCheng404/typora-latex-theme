# LaTeX Theme

![Typora 2 的 LaTeX Theme 预览，展示双语论文和深色外观](assets/readme/banner.webp)

面向课程论文和实验报告的 Typora 2 中文排版模板。用 Markdown 写作，内置明暗主题、六级标题、三线表、参考文献脚注、双语论文模板和通用课程封面。编辑和导出共用同一套样式。

## 安装与写作

1. 在 [GitHub Releases](https://github.com/YaleCheng404/typora-latex-theme/releases) 下载 `latex.typora-extension`。支持 Windows、macOS 和 Linux，建议使用 Typora 2.0.0 Beta 5 或更新版本。
2. 在 Typora 的「设置 → 扩展 → 从文件安装」中安装 LaTeX Theme，然后在「设置 → 视图」的主题列表中选择「LaTeX」。将外观设为「自动」，深色主题设为「与浅色相同」，即可跟随系统切换。
3. 从「文件 → 从模板新建 → LaTeX Theme」选择「双语论文」。按 Tab 填写题名、作者、摘要和关键词。在文档开头输入 `/cover`，选择「课程论文封面」，即可插入一页通用封面。
4. 在「视图 → 自动编号」中启用标题编号。编号会写入 Markdown，正文标题从二级开始，`[toc]` 同步显示编号。

[Typora 主题设置](https://docs.typora.io/guide/themes) · [模板和代码片段](https://docs.typora.io/guide/templates-and-snippets) · [自动编号](https://docs.typora.io/guide/writing-modes#auto-numbering)

「澄川大学」及校徽是封面示例。中英文校名可在插入时直接填写。更换校徽时，替换 `latex-theme/themes/latex/cover-crest.png` 后重新构建即可。

## 效果预览

![同一段论文在浅色和深色外观下的分级标题、公式与三线表](assets/readme/light-dark.webp)

![Typora 导出 PDF 的前两页，左侧是课程论文封面，右侧是含双语摘要和目录的正文](assets/readme/paper.webp)

## 字体

公开包内置 **Latin Modern Roman** 和 **Latin Modern Mono**。中文优先使用本机的家族宋及方正公文黑体、楷体和仿宋，缺少时按系统字体回退。Linux 可安装 Noto Serif CJK SC 和 Noto Sans CJK SC。

本机完整包也内置上述七个中文字体文件。家族宋限个人本地试用，方正字体须符合字库授权。完整包及含有受限字库数据的导出文件请按相应授权使用。[字体来源与使用条款](https://github.com/Keldos-Li/typora-latex-theme-fonts)

## 导出

- **PDF** 在「设置 → 导出与发布 → PDF」选择 A4，页边距设为上 18 mm、下 16 mm、左右各 20 mm。如果 Windows Beta 5 导出未应用边距，可在同一配置的「插入额外内容 (HTML)」填写以下样式。

  ```html
  <style>@page { size: A4; margin: 18mm 20mm 16mm 20mm; }</style>
  ```

- **HTML** 使用带样式的 HTML 导出。Beta 5 导出的内嵌目录可保留层级，但目录链接可能无法跳转。
- **Word** 从 Typora 菜单导出，正文和标题样式来自主题设置。三线表等 CSS 装饰以 HTML 和 PDF 的显示为准。

[Typora 导出设置](https://docs.typora.io/guide/export)

## 构建

使用 Python 3.11 或更新版本，在仓库根目录运行。

| 命令 | 安装包 |
| --- | --- |
| `python build.py` | `dist/latex.typora-extension` |
| `python build.py --local` | `dist/local/latex-local.typora-extension` |

完整包首次构建时从字体仓库的固定提交下载并校验中文字体。构建过程用 WOFF 封装家族宋，保留原字形和字重，减小 Typora 载入和嵌入字体的体积。首次转换前安装 FontTools。

```sh
python -m pip install "fonttools==4.69.1"
```

两个包使用同一个扩展 ID，重新安装所选版本即可切换。

## 鸣谢

感谢 Keldos-Li 和原项目贡献者。本主题沿用了他们为中文论文设计的字体搭配、标题层级和三线表样式，并在此基础上迁移至 Typora 2。[原项目](https://github.com/Keldos-Li/typora-latex-theme)

主题源码采用 [GPL-3.0](LICENSE)。上游项目署名及许可见 [credits.md](credits.md)，字体许可证随安装包附带。
