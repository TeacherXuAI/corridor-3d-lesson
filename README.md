<div align="center">

# SlideCraft 3D-PPT

**把观众的「如果多开一台呢？」变成台上可以直接拖动的演示。**

[下载豆包版][db]　 · 　[下载 Codex 版][cx]　 · 　[打开离线模板馆][gallery]　 · 　[看同题实测](examples/)

<img src="docs/images/coffee.jpg" width="740" alt="豆包和 Codex 实测，同样两台咖啡机，左边按轮数画图，右边按分钟画图。">

<sub>徐老师 AI　 · 　V1.0　 · 　24 套模板　 / 　12 组配色　 / 　35 张版式参考</sub>

</div>

## 选一个版本就够了

两版共用一套模板。想让观众动手，用 HTML 放映。想改标题、数字和图表，打开 PPTX。网页互动只在 HTML 里运行。

| 使用环境 | 第一次怎么用 |
| --- | --- |
| [豆包教师工作台][db] | 豆包电脑版进入教师工作台，打开「插件 · 技能」，点「添加 → 上传技能」，选择完整 ZIP。打开 **Slidecraft 3d Ppt**，点「在对话中使用」。 |
| [Codex][cx] | 解压到项目，保留整个 `slidecraft-3d-ppt` 文件夹。让 Codex 读取里面的 `SKILL.md` 后发需求。已安装时可用 `$slidecraft-3d-ppt` 指定技能。 |

> 给我一套市民服务厅排队的互动 PPT，附可编辑版

试试第 4 页。36 人等候，窗口从 6 个加到 7 个，为什么还是要 6 轮？把滑杆拖到 8 个，再看看结果。

<p align="center"><img src="docs/images/city.jpg" width="680" alt="两端市民服务厅第 2 页的模型分层与文字布局一致"></p>

## 换成自己的题

告诉它**给谁讲、哪个条件可以变、结果怎么算**。已有合适的模板就直接取用，改了数据就同步重做推演。主题完全不同，可以明确要求从头建模。

> 给我做一套 5 页的咖啡店排队互动 PPT，附可编辑版，早高峰有 30 杯待做，没有新增订单，每台咖啡机每轮出 2 杯，每轮 3 分钟，各台同时开工，最后一轮不足也按整轮算，让我在 1 到 5 台之间切换，看到做完全部订单需要几轮、多少分钟。

两端的五档时间都是 **45、24、15、12、9 分钟**。豆包这次导出的图表有选中标签难辨的问题，可编辑稿还出现了跨卡文字和旧题备注。示例保留原件，直接上台建议用这组的 Codex 稿。[查看对照、修订范围和实测条件](examples/) · [下载两组原件][tests]

<details>
<summary><b>先逛一圈模板馆</b>　不用安装技能</summary>

下载[离线模板馆][gallery]，用电脑浏览器打开。按主题搜索，点封面试播，再单独保存 HTML 或 PPTX。

<p align="center"><img src="docs/images/gallery.jpg" width="565" alt="模板馆含科技产品、门店服务、空间出行、教学科普、方案评估五类"></p>

[24 套缩略图](references/templates.jpg) · [12 组色卡](references/palettes.jpg) · [配色应用](references/applications.jpg)

</details>

<details>
<summary><b>放映、核对和重新打包</b></summary>

- 浏览器里用方向键翻页，按数字键跳页。第 2 页拖动模型，第 3 页打开卡片，第 4 页调整参数。三维交互需要浏览器支持 WebGL。
- 示例采用模拟数据。换题后核对最后一轮、图表单位和演讲者备注。不要只检查封面。
- 下载技能请选择上方的专用 ZIP。直接下载仓库会带上说明和测试文件。只复制一个 Markdown 会丢掉配色、样张和双格式模板。
- Python 3.9+ 在仓库根目录运行 `python3 tools/build.py`，在 `dist/` 生成两个安装包、模板馆、实测包和校验清单。只打包技能可加 `--packs-only`。
- [技能规则](SKILL.md) · [第三方组件说明](THIRD_PARTY_NOTICES.md) · [反馈问题](https://github.com/TeacherXuAI/slidecraft-3d-ppt/issues)

</details>

[db]: https://github.com/TeacherXuAI/slidecraft-3d-ppt/releases/download/v1.0/SlideCraft-3D-PPT-Doubao-V1.0.zip
[cx]: https://github.com/TeacherXuAI/slidecraft-3d-ppt/releases/download/v1.0/SlideCraft-3D-PPT-Codex-V1.0.zip
[gallery]: https://github.com/TeacherXuAI/slidecraft-3d-ppt/releases/download/v1.0/SlideCraft-3D-PPT-Gallery.html
[tests]: https://github.com/TeacherXuAI/slidecraft-3d-ppt/releases/download/v1.0/SlideCraft-3D-PPT-Examples.zip
