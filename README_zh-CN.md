<div align="center">

# 中维圆方

**由 DOORS 中文维基维护的开源多语言字体**

[English](README.md) | **简体中文**

[![License](https://img.shields.io/badge/License-SIL%20OFL%201.1-B96C00?style=flat-square)](OFL.txt)
[![Characters](https://img.shields.io/badge/Unicode-44%2C935%20chars-2F1B15?style=flat-square)](#支持范围)
[![Languages](https://img.shields.io/badge/Languages-SC%20%7C%20TC%20%7C%20JP%20%7C%20KO%20%7C%20PL-5C3A21?style=flat-square)](#支持范围)

[下载字体](#下载与安装) · [支持范围](#支持范围) · [从源码生成](#从源码生成) · [协议与致谢](#协议与致谢)

<br>

<img src="assets/specimen.png" alt="中维圆方多语言字体效果样张" width="100%" />

</div>

<br>

## 简介

**中维圆方（ZhongWeiYuanFang）** 是由 [DOORS 中文维基](https://github.com/DOORS-Chinese-Wiki) 维护的开源多语言字体，包含中文、日文、韩文、拉丁字母、波兰语变音字母、符号及自定义 Emoji 字形。字体以思源黑体（Source Han Sans / Noto Sans CJK）为 CJK 底字，并合入了 **DARKOVARD** 的 `DOORS (Revamped)` 拉丁字形与 Emoji，可用于维基、字幕、海报、游戏模组及各类个人或商业设计项目。

## 支持范围

共收录 **44,951** 个 Unicode 字符（另含 OpenType 连字字形），覆盖以下语言与符号：

| 语种 | 状态 | 收录内容 |
| :--- | :---: | :--- |
| **SC 简体中文** | ✅ | 统一表意文字基本区（20,992）+ 扩展 A（6,592）+ 扩展 B+（2,369）+ 中文标点 |
| **TC 繁体中文** | ✅ | Big5 常用与扩展繁体字 |
| **JP 日文** | ✅ | 平假名、片假名与常用日文汉字 |
| **KO 韩文（한국어）** | ✅ | 全部 11,172 个现代韩文音节（`U+AC00`–`U+D7A3`），包含 KS X 1001 收录的 2,350 个常用音节 |
| **PL 波兰语** | ✅ | 完整 18 个波兰语变音字母（`Ą/ą`、`Ć/ć`、`Ę/ę`、`Ł/ł`、`Ń/ń`、`Ó/ó`、`Ś/ś`、`Ź/ź`、`Ż/ż`），基于原版 DOORS 拉丁风格制作 |
| **Latin & Emoji** | ✅ | 英文、数字、符号、65 个 DOORS 自定义 Emoji（如 `🚪` `👁` `💀` `🔦` `🔒` `🛗` `🪙` `🪷`），以及 DOORS Wiki 中/英文站图标（`🇨🇳` 通过 OpenType 连字显示中文站图标，`🔤` 显示英文站图标） |

## 下载与安装

前往 [GitHub Releases](https://github.com/doorswiki/font/releases/latest) 下载最新版本，或在 [`fonts/`](fonts/) 目录中任选一种格式直接获取：

- **[`ZhongWeiYuanFang-Regular.ttf`](fonts/ZhongWeiYuanFang-Regular.ttf)** — 兼容性最广，适合 Windows / Office / 剪映 / 游戏引擎
- **[`ZhongWeiYuanFang-Regular.otf`](fonts/ZhongWeiYuanFang-Regular.otf)** — 体积更小，适合 Adobe / Affinity 等排版与设计软件
- **[`ZhongWeiYuanFang-Regular.woff2`](fonts/ZhongWeiYuanFang-Regular.woff2)** — 网页专用 WOFF2 格式，体积最小，适合网站与 Web 应用
- **ZhongWeiYuanFang Mono** — [TTF](fonts/ZhongWeiYuanFangMono-Regular.ttf) · [OTF](fonts/ZhongWeiYuanFangMono-Regular.otf) · [WOFF2](fonts/ZhongWeiYuanFangMono-Regular.woff2)

常规版和等宽版均内置 [18 个图标](src/icons/mapping.json)，无需另装图标字体。Mono 的英文和数字占一格，汉字和图标占两格。为保持对齐，Mono 关闭了字偶距和连字。

> [!TIP]
> `.ttf` 与 `.otf` 二选一安装即可，避免软件内出现重名冲突。安装后在字体列表中搜索 **「中维圆方」** 或 **ZhongWeiYuanFang**。`.woff2` 不会安装到系统中，请通过网页的 `@font-face` 加载。

### 以 @font-face 方式安装 WOFF2 网页字体

浏览器通过 CSS 的 `@font-face` 加载 WOFF2 文件，而不是系统字体安装器。在样式表中加入：

```css
@font-face {
  font-family: "doorsfont";
  src: url("https://cdn.jsdelivr.net/gh/doorswiki/font@main/fonts/ZhongWeiYuanFang-Regular.woff2") format("woff2");
  font-weight: normal;
  font-style: normal;
  font-display: swap;
}
```

之后即可在 CSS 中任意引用该字体族：

```css
body {
  font-family: "doorsfont", sans-serif;
}
```

> [!NOTE]
> 若自行托管字体文件，可将 `src` 指向自己的副本，例如 `url("/fonts/ZhongWeiYuanFang-Regular.woff2")`。建议保留 `format("woff2")` 提示与 `font-display: swap`，让文字在字体加载期间保持可见。

## 从源码生成

仓库提供了生成脚本 [`src/doors_font_maker.py`](src/doors_font_maker.py)，用于转换 CJK 底字。发行版还包含单独生成的韩文音节，以及手工维护的拉丁字母、波兰语字母和 Emoji。仅运行此脚本无法生成完整的发行版字体。

```bash
pip install -r requirements.txt

python3 src/doors_font_maker.py \
  SourceHanSansSC-Heavy.otf \
  output/ZhongWeiYuanFang.ttf \
  --name "中维圆方" \
  --merge-latin "DOORS (Revamped).otf"
```

<details>
<summary>展开查看常用参数与目录结构</summary>

### 常用参数

| 参数 | 默认值 | 说明 |
| :--- | :--- | :--- |
| `--chars` | 全部 | 仅处理指定字符，用于快速测试 |
| `--seed` | `42` | 随机种子 |
| `--merge-latin` | 无 | 合并英文与 Emoji 字体文件 |
| `--workers` | 自动 | 并行进程数 |

### 目录结构

```text
font/
├── assets/
│   └── specimen.png                      # 效果样张
├── fonts/
│   ├── ZhongWeiYuanFang-Regular.ttf   # TrueType 成品
│   ├── ZhongWeiYuanFang-Regular.otf   # OpenType CFF 成品
│   ├── ZhongWeiYuanFangMono-Regular.{ttf,otf,woff2}
│   └── ZhongWeiYuanFang-Regular.woff2 # WOFF2 网页字体
├── src/
│   └── doors_font_maker.py               # 字体生成脚本
├── OFL.txt                               # SIL OFL 1.1 协议
├── requirements.txt                      # Python 依赖
├── README.md                             # 英文说明文档
└── README_zh-CN.md                       # 简体中文说明文档
```

</details>

## 协议与致谢

- **开源协议**：本字体依据 **[SIL Open Font License 1.1](OFL.txt)** 开源。个人、维基、视频、游戏模组和商用设计均可免费使用，也可自由修改与分发（需保留 `OFL.txt` 与原版权声明，不得单独售卖字体文件本身）。
- **网站内容**：本仓库中的网站源码与内容（HTML、CSS、JavaScript、文案及图片）采用 **[CC BY-SA 4.0](LICENSE-CC-BY-SA-4.0.txt)** 协议授权；字体文件不在此协议范围内，仍采用 SIL OFL 1.1 协议。
- **CJK 底字**：衍生自 Adobe / Google 开源的 [Source Han Sans / Noto Sans CJK](https://github.com/adobe-fonts/source-han-sans)（SIL OFL 1.1）。韩文音节改自思源黑体韩文版（Source Han Sans KR，Copyright 2014–2025 Adobe）。
- **拉丁字母与 Emoji**：合入了 **DARKOVARD** 制作的 `DOORS (Revamped)`（SIL OFL 1.1，已获原作者授权）中的部分字形，以保持视觉一致。
- **字体说明**：**中维圆方（ZhongWeiYuanFang）** 是由 [DOORS 中文维基](https://zh.doorsgame.wiki) 维护的独立开源多语言字体，整合了以上字形来源，并非 `DOORS (Revamped)` 的直接修改版或多语言分支。
