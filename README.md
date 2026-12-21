# SlideCraft 3D-PPT

[![Version](https://img.shields.io/badge/version-v1.0-blue)](https://github.com/TeacherXuAI/slidecraft-3d-ppt/releases/tag/v1.0)
[![Templates](https://img.shields.io/badge/模板-24%20套双格式-0f766e)](#内置配色与模板)
[![Palettes](https://img.shields.io/badge/配色-12%20组立体色卡-6366f1)](#内置配色与模板)

适用于 AI 工作台与智能体的 **3D 互动 PPT 制作技能（Skill）**。只需用自然语言描述主题和想要演示的内容，即可一键生成带 3D 模型交互的离线 HTML 演示文稿，并同步支持输出可编辑的 PPTX。

本项目由 **[徐老师AI / TeacherXuAI](https://github.com/TeacherXuAI)** 开发维护，开源免费。整套技能规范与下方的全部展示案例，均在 **豆包工作** 环境中实测打磨完成，遵循通用 Agent Skill 标准——**只需下载一个通用技能包**，即可在 **豆包工作、WorkBuddy、Codex、Claude Code** 等主流 AI 工作台与智能体中通用，无需区分版本。

**[下载通用技能包](https://github.com/TeacherXuAI/slidecraft-3d-ppt/releases/download/v1.0/SlideCraft-3D-PPT-V1.0.zip) · [下载 7 套真实案例](https://github.com/TeacherXuAI/slidecraft-3d-ppt/releases/download/v1.0/SlideCraft-3D-PPT-Showcase.zip) · [下载离线模板预览](https://github.com/TeacherXuAI/slidecraft-3d-ppt/releases/download/v1.0/SlideCraft-3D-PPT-Gallery.html) · [快速开始](#快速开始) · [问题反馈](https://github.com/TeacherXuAI/slidecraft-3d-ppt/issues)**

![SlideCraft 3D-PPT 七套 35 页真实案例总览](docs/showcase/overview-7decks.jpg)

## 功能特性

- **真实 3D 交互演示**：告别传统的纯文字静态模板，生成的演示文稿支持在台上直接拖拽旋转模型、分层拆解结构、剖切观察和实时调整参数，把抽象概念直接讲透。
- **HTML 与 PPTX 双格式交付**：现场演讲或上课直接使用离线单文件 HTML，断网双击浏览器即可全屏播放；需要二次修改文字数据或给同事留档时，可同步输出原生可编辑的 PPTX。
- **开箱即用的视觉体系**：内置 12 组立体配色卡、35 张版式参考图与 24 套双格式基础模板，覆盖科技产品、方案汇报、知识科普、课程教学与空间展示等常见场景。
- **一套技能全平台通用**：全部能力在豆包工作环境中打磨定型，不绑定单一平台。一个标准技能包即可直接用于豆包工作、WorkBuddy、Codex、Claude Code 等支持 Skill 的工具。

## 效果展示

以下 7 套、共 35 页真实案例均在 **豆包工作** 环境中制作完成。每套均为单文件离线 HTML，支持直接用电脑浏览器全屏放映和实时交互。

### 太阳系宜居带与深空探测

3D 太阳系轨道、火星与木卫二双视口对比、冰壳分层剖切拆解，以及可 360° 旋转观察的毅力号火星车模型。

![太阳系宜居带与深空探测 3D 互动演示](docs/showcase/demo-solar.gif)

### 更多实机案例

| 中国古建斗拱与抗震智慧 | 摄影镜头光圈与成像 |
| :---: | :---: |
| ![中国古建斗拱与抗震智慧](docs/showcase/demo-dougong.gif) | ![摄影镜头光圈与成像](docs/showcase/demo-lens.gif) |
| 3D 榫卯斗拱逐层拆装与传力路径演示 | 镜片光路拆解，实时调节光圈看通光与景深变化 |

| 人形机器人架构全解析 | 机械表擒纵机构 |
| :---: | :---: |
| ![人形机器人架构全解析](docs/showcase/demo-robot.gif) | ![机械表擒纵机构](docs/showcase/demo-watch.gif) |
| 机械手抓取演示、关节执行器拆解与减速比对比 | 发条盒、轮系与擒纵结构齿轮联动与分步演示 |

| 音乐厅声学空间 | 大模型如何生成答案 |
| :---: | :---: |
| ![音乐厅声学空间](docs/showcase/demo-concert.gif) | ![大模型如何生成答案](docs/showcase/demo-llm.gif) |
| 3D 厅堂切换座位、调反射板角度观察声路与混响 | 立体证据台自由抽换上下文，直观观察模型输出变化 |

想在自己电脑上亲自点开拖一拖？直接下载 **[SlideCraft-3D-PPT-Showcase.zip](https://github.com/TeacherXuAI/slidecraft-3d-ppt/releases/download/v1.0/SlideCraft-3D-PPT-Showcase.zip)**（内含上述 7 套离线 HTML 演示文稿、1 套《自行车变速》实测案例及 35 张高清页面图），解压后用 Chrome 或 Edge 双击即可体验。

## 内置配色与模板

技能包内置了 **12 组立体配色卡**、**9 组真实页面配色应用示范** 以及 **24 套涵盖五大类场景的双格式模板**（每套均含离线 HTML 与可编辑 PPTX），制作时既可以让 AI 自动匹配，也可以直接在提示词里指定配色名称。

![12 组立体配色卡动态预览](docs/showcase/demo-palettes.gif)

![9 组配色页面应用对照](references/applications.jpg)

<details>
<summary>展开查看 12 组完整配色色号与 24 套模板预览</summary>

### 12 组立体配色色号

![12 组配色色卡](references/palettes.jpg)

### 24 套双格式模板离线预览界面

![24 套双格式模板预览](docs/images/gallery.jpg)

</details>

如果暂时不想安装技能，也可以直接下载单文件离线浏览器 **[SlideCraft-3D-PPT-Gallery.html](https://github.com/TeacherXuAI/slidecraft-3d-ppt/releases/download/v1.0/SlideCraft-3D-PPT-Gallery.html)**，用电脑浏览器打开就能按分类试播全部 24 套模板、查看并复制 12 组配色色号，喜欢哪套直接单独保存对应的 HTML 或 PPTX。

## 兼容环境

本项目提供一个**全平台通用的标准 Skill 安装包**，不需要按平台区分下载版本：

| 使用环境 | 支持方式 |
| --- | --- |
| **豆包工作**（电脑版） | 原生打磨与实测环境，在「插件 · 技能」中直接上传通用 ZIP 即可使用 |
| **WorkBuddy** | 通用 Skill 标准兼容，导入技能包或解压到技能目录即可调用 |
| **Codex / Claude Code / 其他 AI 智能体** | 解压后保留完整的 `slidecraft-3d-ppt` 文件夹，放入技能目录或让智能体读取 `SKILL.md` |
| **演示放映** | 任意支持 WebGL 的现代浏览器（推荐 Chrome / Edge），支持完全离线播放 |
| **二次编辑** | PowerPoint、Keynote、WPS 等常规演示软件均可打开编辑导出的 PPTX |

## 快速开始

### 1. 下载通用技能包

前往 **[v1.0 发布页](https://github.com/TeacherXuAI/slidecraft-3d-ppt/releases/tag/v1.0)**，在 **Assets** 中下载 **[SlideCraft-3D-PPT-V1.0.zip](https://github.com/TeacherXuAI/slidecraft-3d-ppt/releases/download/v1.0/SlideCraft-3D-PPT-V1.0.zip)**。

> 请勿直接点击仓库右上角的「Code → Download ZIP」，那样会带上演示动图和说明文档，且目录结构不适合直接上传到技能管理。

### 2. 导入到你的 AI 工具

- **在豆包工作中使用**：打开豆包电脑版，切换到「豆包工作」，在左侧打开「插件 · 技能」，点击「添加 → 上传技能」，直接选择刚才下载的 `SlideCraft-3D-PPT-V1.0.zip`。上传完成后打开 **Slidecraft 3d Ppt**，点击「在对话中使用」即可。
- **在 WorkBuddy / Codex / 其他智能体中使用**：解压 `SlideCraft-3D-PPT-V1.0.zip`，将完整的 `slidecraft-3d-ppt` 文件夹放入工具对应的技能目录，或直接放进项目目录中让智能体先读取 `SKILL.md` 再开始生成。请保留整个文件夹，不要只复制单个 `SKILL.md`，否则会丢失内置的配色、版式图和模板。

### 3. 一句话开始生成

装好技能后，不需要背复杂指令，直接把**主题、风格/配色偏好（可选）和希望观众怎么互动**说清楚就行；如果除了现场演示的 HTML，还需要一份常规 PPTX 留档或手工改字，在句尾加上「附可编辑 PPTX」即可。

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

如果你修改了仓库中的 `SKILL.md`、模板或配色资源，可以在仓库根目录使用 Python 3.9+ 重新打包通用技能包与离线模板浏览器：

```bash
python3 tools/build.py
```

构建产物会生成在 `dist/` 目录中（含 `SlideCraft-3D-PPT-V1.0.zip`、`SlideCraft-3D-PPT-Gallery.html` 与 `SHA256SUMS.txt`）。仅重新打包技能 ZIP 可加上 `--packs-only`。

## 问题反馈

如果你在导入技能、生成效果或浏览器播放中遇到问题，或有新模板、新配色建议，欢迎通过 **[GitHub Issues](https://github.com/TeacherXuAI/slidecraft-3d-ppt/issues)** 提交反馈。提交时建议附上使用的 AI 工具名称、你的提示词和相关截图，方便快速定位。

## 作者与交流

维护者：**[徐老师AI / TeacherXuAI](https://github.com/TeacherXuAI)**。

我平时分享 AI 模型测评、教程和各种好玩的智能产品，也会把自己打磨好的工作流和开源小工具分享出来。抖音、视频号、小红书全平台同名，搜索 **「徐老师AI」** 即可找到。

**微信：`XLSbenren`**。工具交流、使用体验或合作联系，添加时请备注「GitHub + 来意」。使用问题建议优先提交 Issue，方便其他朋友一起查阅。

如果这个项目对你有帮助，欢迎点一个 **Star** 支持维护。本项目完全开源免费，直接下载即可使用，无需关注或添加微信。

## 许可与说明

本项目内置的离线 HTML 模板包含开源三维引擎 Three.js（MIT 协议），完整版权与第三方声明见 [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md)。技能核心规则定义见 [SKILL.md](SKILL.md)。仓库中所有展示案例与模板数据均为演示示例，实际汇报使用时请替换为你的真实数据。
