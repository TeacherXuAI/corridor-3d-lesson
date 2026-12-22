# corridor-3d-lesson

[![Version](https://img.shields.io/badge/version-v1.0-blue)](https://github.com/TeacherXuAI/corridor-3d-lesson/releases/tag/v1.0)
[![Showcase](https://img.shields.io/badge/精品案例-7%20套%2035%20页-0f766e)](#效果展示)
[![Palettes](https://img.shields.io/badge/立体配色-12%20组色卡-6366f1)](#内置立体配色与页面应用)

适用于 AI 工作台与智能体的 **3D 互动 PPT 制作技能（Skill）**（原名 SlideCraft 3D-PPT）。只需用自然语言描述主题和想要演示的内容，即可一键生成带有立体卡片层次和真实 3D 模型交互的离线 HTML 演示文稿，并支持同步导出可编辑的 PPTX。

本项目由 **[徐老师AI / TeacherXuAI](https://github.com/TeacherXuAI)** 开发维护，开源免费。整套技能规范与下方的全部 7 套 35 页精品案例，均在 **豆包工作** 环境中打磨完成，遵循通用 Agent Skill 标准——**只需下载一个通用技能包 `corridor-3d-lesson.zip`**，即可在 **豆包工作、WorkBuddy、Codex、Claude Code** 等主流 AI 工具中通用，无需区分版本。

**[下载 corridor-3d-lesson.zip](https://github.com/TeacherXuAI/corridor-3d-lesson/releases/download/v1.0/corridor-3d-lesson.zip) · [下载 7 套真实成品](https://github.com/TeacherXuAI/corridor-3d-lesson/releases/download/v1.0/SlideCraft-3D-PPT-Showcase.zip) · [效果展示](#效果展示) · [快速开始](#快速开始) · [问题反馈](https://github.com/TeacherXuAI/corridor-3d-lesson/issues)**

![corridor-3d-lesson 豆包原生七套 35 页走廊立体卡片总览](docs/showcase/overview-v5.jpg)

## 功能特性

- **真实 3D 交互演示**：告别传统的纯文字静态模板，生成的演示文稿支持在台上直接拖拽旋转模型、分层拆解结构、剖切观察和实时调整参数，把复杂原理讲透。
- **高级版式与立体层次**：内置 **7 套 35 张精品版式参考** 与 **12 组立体配色卡**（含 9 组页面实景应用对照），遵循 16:9 投影字号、60/30/10 配色比例与走廊透视立体卡片秩序，直接对标高质量演示水准。
- **HTML 与 PPTX 双格式交付**：现场演讲或分享直接使用离线单文件 HTML，断网双击浏览器即可全屏放映；需要二次修改文字数据或给同事留档时，可同步输出原生可编辑的 PPTX。
- **一套技能全平台通用**：全部能力在豆包工作环境中打磨定型，不绑定单一平台。一个标准技能包即可直接用于豆包工作、WorkBuddy、Codex、Claude Code 等支持 Skill 的工具。

## 效果展示

以下 **7 套共 35 页真实成品** 全部在 **豆包工作** 环境中制作完成，每一套都附带**匿名可读的豆包工作原始对话记录**，可以直接点开查看完整生成过程与提示词，也可以下载离线 HTML 在浏览器中亲自操作。

### 太阳系宜居带与深空探测（主案例）

海军蓝、暖奶油白与落日珊瑚红配色。支持 3D 太阳系轨道拖拽、火星与木卫二双视口对比、冰壳分层剖切拆解，以及可 360° 放大观察的毅力号火星车与欧罗巴快船模型。[查看豆包工作实测对话](https://www.doubao.com/thread/xUhH5WfITSgG8aiAu)

![太阳系宜居带与深空探测 3D 互动演示](docs/showcase/demo-solar.gif)

### 更多实机成品（附豆包工作原始对话）

| 中国古建斗拱与抗震智慧 | 摄影镜头光圈与成像 |
| :---: | :---: |
| ![中国古建斗拱与抗震智慧](docs/showcase/demo-dougong.gif) | ![摄影镜头光圈与成像](docs/showcase/demo-lens.gif) |
| 3D 榫卯斗拱逐层拆装与承重传力演示 · [查看豆包对话](https://www.doubao.com/thread/xv4SrwgKlpWF2TNr8) | 镜片光路拆解，实时调节光圈看通光与景深变化 · [查看豆包对话](https://www.doubao.com/thread/xu0Zxdx9v7AZ9e09X) |

| 人形机器人架构全解析 | 机械表擒纵机构 |
| :---: | :---: |
| ![人形机器人架构全解析](docs/showcase/demo-robot.gif) | ![机械表擒纵机构](docs/showcase/demo-watch.gif) |
| 机械手抓取演示、关节执行器拆解与减速比对比 · [查看豆包对话](https://www.doubao.com/thread/xOv5QE6CVbjL52L16) | 发条盒、轮系与擒纵结构齿轮联动与分步演示 · [查看豆包对话](https://www.doubao.com/thread/x0OGlDwkoYs4YXXj4) |

| 音乐厅声学空间 | 大模型如何生成答案 |
| :---: | :---: |
| ![音乐厅声学空间](docs/showcase/demo-concert.gif) | ![大模型如何生成答案](docs/showcase/demo-llm.gif) |
| 3D 厅堂切换座位、调反射板角度观察声路与混响 · [查看豆包对话](https://www.doubao.com/thread/xKh29MCY6ZJ46Ojjq) | 立体证据台自由抽换上下文，直观观察模型回答变化 · [查看豆包对话](https://www.doubao.com/thread/xKeDKwPsnpEi3JK6h) |

### 装上 Skill 换题一键复现：《自行车变速怎么换来省力》

装好 Skill 后，换一个完全不同的新主题，不需要传任何外部模型，一句话即可直接生成同款立体卡片骨架与可拖拽拆解的 3D 传动演示。[查看豆包工作换题实测对话](https://www.doubao.com/thread/xq9TGLLJdPeNuZlh3)

![Skill 换题实测：自行车变速 3D 互动演示](docs/showcase/demo-bike.jpg)

### 七套 35 页精修立体课堂总览

![corridor-3d-lesson 七套 35 页精修案例总览](docs/showcase/overview-7decks.jpg)

想在自己电脑上亲自点开拖一拖？直接下载 **[SlideCraft-3D-PPT-Showcase.zip](https://github.com/TeacherXuAI/corridor-3d-lesson/releases/download/v1.0/SlideCraft-3D-PPT-Showcase.zip)**（内含上述 7 套完整离线 HTML 演示文稿、1 套《自行车变速》实测案例及 35 张高清页面图），解压后用 Chrome 或 Edge 双击即可体验。

## 内置立体配色与页面应用

技能包内置了 **12 组立体配色卡**、**9 组真实页面配色应用示范**、**35 张精品版式参考图** 以及可离线交互取色的 `assets/palettes.html`（打开后按 `S` 展开色带，点击色块即可复制 HEX 色号）。制作时既可以让 AI 自动匹配，也可以直接在提示词里点名配色名称（如「火星日落」「青瓦乌龙」「薄荷暮色」）。

![12 组立体配色卡动态预览](docs/showcase/demo-palettes.gif)

![9 组配色页面应用对照](references/applications.jpg)

<details>
<summary>展开查看 12 组完整配色色号大图</summary>

![12 组配色色卡](references/palettes.jpg)

</details>

## 兼容环境

本项目提供一个**全平台通用的标准 Skill 安装包**，不需要按平台区分下载版本：

| 使用环境 | 支持方式 |
| --- | --- |
| **豆包工作**（电脑版） | 原生打磨与实测环境，在「插件 · 技能」中直接上传 `corridor-3d-lesson.zip` 即可使用 |
| **WorkBuddy** | 通用 Skill 标准兼容，导入技能包或解压到技能目录即可调用 |
| **Codex / Claude Code / 其他 AI 智能体** | 解压后保留完整的 `corridor-3d-lesson` 文件夹，放入技能目录或让智能体读取 `SKILL.md` |
| **演示放映** | 任意支持 WebGL 的现代浏览器（推荐 Chrome / Edge），支持完全离线播放 |
| **二次编辑** | PowerPoint、Keynote、WPS 等常规演示软件均可打开编辑导出的 PPTX |

## 快速开始

### 1. 下载通用技能包

前往 **[v1.0 发布页](https://github.com/TeacherXuAI/corridor-3d-lesson/releases/tag/v1.0)**，在 **Assets** 中下载 **[corridor-3d-lesson.zip](https://github.com/TeacherXuAI/corridor-3d-lesson/releases/download/v1.0/corridor-3d-lesson.zip)**。

> 请勿直接点击仓库右上角的「Code → Download ZIP」，那样会带上演示动图和说明文档，且目录结构不适合直接上传到技能管理。

### 2. 导入到你的 AI 工具

- **在豆包工作中使用**：打开豆包电脑版，切换到「豆包工作」，在左侧打开「插件 · 技能」，点击「添加 → 上传技能」，直接选择刚才下载的 `corridor-3d-lesson.zip`。上传完成后打开 **Corridor 3d Lesson**（`corridor-3d-lesson`），点击「在对话中使用」即可。
- **在 WorkBuddy / Codex / 其他智能体中使用**：解压 `corridor-3d-lesson.zip`，将完整的 `corridor-3d-lesson` 文件夹放入工具对应的技能目录，或直接放进项目目录中让智能体先读取 `SKILL.md` 再开始生成。请保留整个文件夹，不要只复制单个 `SKILL.md`，否则会丢失内置配色和 35 张精品版式参考图。

### 3. 一句话开始生成

装好技能后，不需要背复杂指令，直接把**主题、配色偏好（可选）和希望观众怎么互动**说清楚就行；如果除了现场演示的 HTML，还需要一份常规 PPTX 留档或手工改字，在句尾加上「附可编辑 PPTX」即可。

可以参考下面几类常见场景的写法：

- **知识科普 / 教学课件**：
  > 用火星日落配色做一套 5 页的《太阳系宜居带与深空探测》3D 互动 PPT，可以拖拽观察行星，并能剖开木卫二的冰壳看内部结构。
- **产品介绍 / 硬件拆解**：
  > 给潜在客户做一套新款降噪耳机的 3D 互动产品发布 PPT，支持在页面里旋转拆解声学结构，对比开启和关闭降噪的效果，附可编辑 PPTX。
- **方案汇报 / 业务复盘**：
  > 帮我做一份年度运营复盘汇报 PPT，用深色科技风配色，重点清晰展示核心指标趋势和不同策略方案的对比，同时导出 HTML 演示版和可编辑 PPTX。

## 演示操作与注意事项

- **放映快捷键**：在浏览器中打开生成的 HTML 后，按键盘左右方向键 `←` / `→` 翻页，按数字键 `1`–`5` 快速跳页；页面中的 3D 模型支持鼠标左键拖拽旋转、滚轮缩放以及按钮一键复位。
- **关于双格式**：所有 3D 旋转、拆解与动态参数交互均在离线 HTML 中运行；导出的 PPTX 为原生可编辑文本、图形与图表，方便发给同事留档或微调文字内容。
- **演示前自查**：不同电脑安装的中文字体略有差异，正式上台前建议在目标放映设备上用浏览器和 PowerPoint/Keynote 各自打开过一遍，确认字号、换行与数据准确。

## 本地构建

如果你修改了仓库中的 `SKILL.md`、配色卡或版式参考图，可以在仓库根目录使用 Python 3.9+ 重新打包通用技能包：

```bash
python3 tools/build.py
```

构建产物会生成在 `dist/` 目录中（含 `corridor-3d-lesson.zip` 与 `SHA256SUMS.txt`）。

## 问题反馈

如果你在导入技能、生成效果或浏览器播放中遇到问题，或有新的配色、版式建议，欢迎通过 **[GitHub Issues](https://github.com/TeacherXuAI/corridor-3d-lesson/issues)** 提交反馈。提交时建议附上使用的 AI 工具名称、你的提示词和相关截图，方便快速定位。

## 作者与交流

维护者：**[徐老师AI / TeacherXuAI](https://github.com/TeacherXuAI)**。

我平时分享 AI 模型测评、教程和各种好玩的智能产品，也会把自己打磨好的工作流和开源小工具分享出来。抖音、视频号、小红书全平台同名，搜索 **「徐老师AI」** 即可找到。

**微信：`XLSbenren`**。工具交流、使用体验或合作联系，添加时请备注「GitHub + 来意」。使用问题建议优先提交 Issue，方便其他朋友一起查阅。

如果这个项目对你有帮助，欢迎点一个 **Star** 支持维护。本项目完全开源免费，直接下载即可使用，无需关注或添加微信。

## 许可与说明

交互式 3D HTML 演示文稿可选内联开源三维引擎 Three.js（MIT 协议），完整版权与第三方声明见 [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md)。技能核心规则定义见 [SKILL.md](SKILL.md)。仓库中所有展示案例数据均为演示示例，实际汇报使用时请替换为你的真实数据。
