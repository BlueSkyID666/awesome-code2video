# 代码视频项目图文导览

核对日期：2026-12-03。[返回目录](../README.zh-CN.md) · [作品与流程图](gallery.md) · [费用说明](costs-and-tokens.md)

这份导览按实际任务解释工具和研究：输入什么、经过哪些步骤、能复用哪部分，以及制作时会出现哪些费用。下列介绍依据原项目文档；图片是作者发布的预览或方法图。本仓库没有安装并统一实测这些项目。

## 按任务找起点

| 想完成的任务 | 可以先看 | 需要准备或修改 |
|---|---|---|
| 产品功能、SaaS 宣传片 | Video Shotcraft | 真实截图、准确文案、品牌样式、镜头安排 |
| 对话故事、手机展示、短场景模板 | varg code2video templates | 对话 JSON、页面或素材，以及具体模板要求的输入 |
| 自己搭建视频生成服务 | Revideo、Remotion、HyperFrames | 场景代码、参数接口、渲染环境与任务队列 |
| 用 HTML 做短片并检查字幕版式 | givemotion | 可编辑的 HTML 工程、字体与素材；先用作者演示了解效果 |
| 修改 Agent 生成的网页镜头并保留源镜头 | OpenFilm | 可编辑的 film.html 时间线、网页镜头和命令行缩略图总览 |
| 已有素材自动剪辑 | Editly | 视频、图片、音频与剪辑配置 |
| 浏览器里的时间轴编辑器 | Diffusion Studio Core | 时间轴、交互界面、浏览器媒体能力与部署设置 |
| 用编程 Agent 剪辑已有录屏并添加字幕 | OrkasVideoStudio | 本地素材、剪辑说明、Node.js 与 FFmpeg |
| 带配音的数学或算法解释 | Manim Video Agent、Show Lab Code2Video | 内容、知识核验、布局检查、模型与声音服务配置 |
| 论文演讲视频 | Paper2Video / PaperTalker | 管线所需论文源文件、讲稿及可选参考媒体 |
| 数据驱动的图表叙事 | DATAREEL | 数据表、表达意图、时长与风格参考 |

## Video Shotcraft

[原始仓库](https://github.com/Vincentwei1021/video-shotcraft) · [动态镜头画廊](https://vincentwei1021.github.io/video-shotcraft/) · [可编辑模板](https://github.com/Vincentwei1021/video-shotcraft/tree/main/template)

![Video Shotcraft 作者发布的镜头预览拼图](../assets/upstream/shotcraft.webp)

*作者提供的预览，Apache-2.0；来源、固定版本与原始许可证见 [图片署名](../THIRD_PARTY_NOTICES.md)。点击原项目画廊可查看运动过程。*

这个项目补充了产品宣传片制作中的镜头设计知识。它围绕真实页面截图、分镜、Remotion 动画、节奏、声音和逐帧检查组织工作。镜头配方可以告诉 Agent 怎样处理标题、卡片、界面操作、数据和片尾。

例如，做一个研究工具的功能演示，可以先把真实页面和操作结果准备好，再选择标题揭示、界面聚焦、功能切换和片尾等镜头。每个镜头都要调整自己的页面坐标、字号、视觉重点和停留时间。镜头配方有实现参考，降低了完全从空白工程开始的工作量。

上游还提供模板和后续编辑工具，文档介绍了可编辑工程及剪映草稿等交付方式。具体兼容条件以对应导出指南为准。代码与文档采用 Apache-2.0，音频和第三方素材分别保留自己的许可；制作费用可能包括编程模型、Remotion 使用许可、声音素材和渲染。

## varg code2video templates

[原始仓库](https://github.com/vargHQ/code2video-templates) · [模板索引](https://github.com/vargHQ/code2video-templates/blob/master/AGENTS.md)

这个仓库把不同类型的短视频做成 Agent 可读的文件夹，每种模板附输入要求、修改位置和渲染说明。当前文档列有聊天记录、手机折叠展示、笔记打字、卡片解释和字幕等类型。

选择模板时，先判断自己的内容能否适应该模板的结构。聊天模板可以接收对话数据；产品页面展示需要替换截图或页面；一个完整解释短片通常还要重新安排信息顺序。模板中已有的素材和时长也需要复核。

它明确区分了本地代码渲染与生成素材两条路径。HTML、Canvas、WebGL、Python 模板可以使用本地渲染环境；另外的生成素材模板会调用 Seedance、Kling、Veo、声音等服务。这些路径会产生不同账单，不能把本地模板的费用描述套用到整个仓库。仓库主体为 MIT，内置第三方代码遵循随附说明。

## Revideo

[当前仓库](https://github.com/midrender/revideo) · [官方文档](https://docs.re.video/)

![Revideo 官方 TypeScript 场景的魔方动画预览](../assets/upstream/revideo.gif)

*上游模板预览，MIT。这里只展示作者提供的 GIF，没有在本地重新渲染。*

Revideo 通过 TypeScript 场景描述图形、文字、媒体和动作，提供无界面渲染 API 与 React 预览播放器。它适合把视频工程接到自己的应用中，通过参数或数据生成不同版本。

图中的魔方示例包含明确的组件与运动过程。实际复用时，可以沿着这种方式把可重复出现的对象做成组件，再通过场景函数组织时间。它提供的是渲染与场景能力，脚本、声音和 Agent 编排可以由外层应用补充。

一些旧目录使用 redotvideo/revideo 地址；当前原始仓库已经迁到 midrender/revideo，本目录使用新地址。主体采用 MIT。README 还披露了匿名渲染计数及关闭设置，部署前可以查看当前遥测实现。模型调用、外部素材和托管计算另行计费。

## HyperFrames

[原始仓库](https://github.com/heygen-com/hyperframes) · [v0.10.45](https://github.com/heygen-com/hyperframes/releases/tag/v0.10.45) · [时间线 JSON 规范](https://github.com/heygen-com/hyperframes/blob/v0.10.45/packages/core/schemas/timeline-import.json)

v0.10.45 发布了用于交接剪辑的 `hyperframes-timeline/1` JSON 规范和解析器，可用来检查片段、时长与转场是如何表达的。规范提到的 `hyperframes init --timeline` 尚未随该版本发布；将时间线导入为可编辑工程的命令和 OTIO 转换器是[上游分阶段开发计划](https://github.com/heygen-com/hyperframes/pull/9892)的后续步骤。

**证据：** 已核对 v0.10.45 的格式规范、命令行源码与上游 PR；未安装或试跑导入。

## givemotion

[原始仓库](https://github.com/givemotion/givemotion) · [作者发布的演示与生成记录](https://givemotion.org/#styles)

givemotion 让编程 Agent 用 HTML、CSS 和 JavaScript 写可编辑的视频，用无界面 Chrome 逐帧取图，再用 FFmpeg 导出 MP4。它也提供选帧预览和文本裁切、重叠等版式检查。适合需要反复改标题或字幕的短片，例如先做一段带字幕的图表解释，再查看文字最密集的帧。

代码采用 MIT。项目页列出的示例是作者发布的单次生成记录，不是本仓库实测或独立质量比较。本地渲染和外部编程模型费用应分开计算。

## OpenFilm

[原始仓库](https://github.com/openfilm/openfilm) · [格式规范](https://openfilm.dev/spec/) · [CLI 文档](https://openfilm.dev/docs/cli/) · [v0.5.5 发布记录](https://github.com/openfilm/openfilm/releases/tag/v0.5.5)

OpenFilm 把镜头和剪辑分开：网页负责画出镜头，`film.html` 负责把镜头、素材与音轨排到时间线上。比如 Agent 已经生成标题镜头，只想改标题时，可以用时间线中的元素覆盖保留源镜头，再用 `film look` 生成缩略图总览查看结果。官方文档还说明了同一时间点的重复取帧检查，但这不代表不同机器的渲染结果一致。

**证据：** 官方规范、CLI 文档和 2026-12-08 的 v0.5.5 发布记录；未安装或实跑。

## cinetic

[原始仓库与作者样片](https://github.com/Leonxlnx/cinetic#readme) · [v2.0.0 发布记录](https://github.com/Leonxlnx/cinetic/releases/tag/v2.0.0)

cinetic 是基于 Remotion 的 Agent 技能和动效组件库，适合做发布片、更新视频与界面演示。比如先用动态标题和产品界面做一段演示，再用作者文档中的逐帧工具检查一个转场，看看观众的注意力是否还能跟住界面里的目标。它依赖 Remotion，不是独立渲染器。

**证据：** 作者发布样片、README 和版本记录，未在本项目安装或渲染。仓库为 MIT，复用配乐、图标等素材时应另核许可。

## Huashu Motion

[原始仓库](https://github.com/alchaincyf/huashu-motion) · [v0.6.1](https://github.com/alchaincyf/huashu-motion/releases/tag/v0.6.1) · [作者的画面批注演示](https://github.com/alchaincyf/huashu-motion/blob/v0.6.1/README.md#指着画面改)

一支片子以 `index.html` 为可编辑源文件。审阅发布片时，可以在浏览器编辑器里暂停到某一帧，点中要改的按钮或字幕。批注会附上时间点、场景、元素和源码位置，供 Agent 修改后回到同一处复查。作者的批注演示用重建界面呈现，代码细节是示意；仓库还提供作者发布的成片供参考。

它与同作者的 Huashu Art Motion 是两个仓库：前者适合在画面里批注、迭代发布片；后者的目录示例重点是用 JSON 调整解说图表与动效时间。这里依据 v0.6.1 的源码和作者文档，未本地安装或渲染。仓库采用 MIT；素材和配乐的复用许可需另核对。

## Huashu Art Motion

[原始仓库和作者样片](https://github.com/alchaincyf/huashu-art-motion#readme) · [可编辑的图表 JSON](https://github.com/alchaincyf/huashu-art-motion/blob/ca7faa69ef7fd4e811a097ed4363d04810767157/scripts/engine/examples/t3_finance_chart.json) · [v1.3.2 发布记录](https://github.com/alchaincyf/huashu-art-motion/releases/tag/v1.3.2)

这是面向中文创作者的代码动画 Agent 技能。可以先用上游的七秒图表示例看清结构：标题、数据和动效时间点分开写。改一个柱子的数值或高亮出现的时间时，不必重写整幕。Open Design 内置的是这个上游项目的改编版本，不另算一个原始工具。

**证据：** 作者文档及固定版本示例；本项目未安装或渲染。v1.3.2 于 2026-12-11 发布，更新的是分镜色板检查，不是新渲染引擎。

## Editly

[原始仓库](https://github.com/mifi/editly) · [官方示例](https://github.com/mifi/editly/tree/master/examples)

Editly 是基于 Node.js 和 FFmpeg 的声明式剪辑工具。它可以接收现成视频、图片、标题和音频，用 JSON5 配置、命令行或 JavaScript API 组织片段、图层和转场。

它特别适合素材已经准备好的任务。例如，把一组产品图、几段演示录屏和固定片尾组合成不同长短的视频，剪辑规则可以保留在配置中。AI 可以帮助生成配置，重复运行同一规则时也可以直接使用已有配置。

这里的复用单位主要是剪辑说明和素材组织方式。复杂的自定义画面可结合 Canvas 等接口，但需要相应实现工作。项目采用 MIT，运行依赖 FFmpeg、ffprobe 及相关图形环境。没有额外调用生成服务的剪辑过程，主要消耗渲染计算与存储。

## Diffusion Studio Core

[当前仓库](https://github.com/diffusionstudio/core) · [官方文档](https://docs.diffusion.studio/docs)

Diffusion Studio Core 使用 TypeScript、Canvas 和 WebCodecs 在浏览器里处理时间轴、图层、文字、音频、关键帧和最终输出。项目名称含有 Diffusion，但它的核心定位是视频合成引擎。

开发者可以把这个引擎放进自己的编辑器，在界面中调整素材，再输出视频。它适合需要浏览器预览、交互编辑和媒体合成的应用。它不会自动替应用设计完整的时间轴界面，也不是直接根据一句提示词生成电影画面的模型。

代码许可证是 MPL-2.0；当前 README 另外说明了渲染水印和付费去水印密钥。评估成本时，应把源码许可、输出要求和实际采用的渲染方案分别核对。浏览器功能支持及部署所需的跨源隔离设置，也要按官方文档确认。

## OpenVideoHarness

[项目仓库](https://github.com/ZLHad/OpenVideoHarness) · [v0.12.0 发布记录](https://github.com/ZLHad/OpenVideoHarness/releases/tag/v0.12.0) · [作者 Studio 演示](https://zlhad.top/OpenVideoHarness/docs/site/?lang=en#studio) · [固定版本的版本对比文档](https://github.com/ZLHad/OpenVideoHarness/blob/d606fec469c57acf3c058e2757bef1b91ff95102/docs/project-format.md)

如果只想改 5–8 秒的画面、保留其他画面和原声，可以在 Studio 按时间段留意见，再对照修改前后的成片。v0.12.0 之后的 12 月 13 日源码提交记录了 `versions audit`：分别比较两版的画面、声音和时序，标出指定范围之外的差异，把无法确认的片段留给人复看。该命令的证据来自固定源码提交，不归入 v0.12.0 的已发布功能。

目录依据作者的发布记录、演示和源码文档，未安装或本地渲染。仓库源码为 MIT；配乐、素材及可选在线服务的费用和许可需另核对。

## OrkasVideoStudio

[独立项目仓库](https://github.com/Orkas-AI/Orkas-VideoStudio) · [固定版本的功能和安装说明](https://github.com/Orkas-AI/Orkas-VideoStudio/blob/3bedf938fa23e3cbaa62791accc55853d61dbf7e/README.md) · [MIT 许可证](https://github.com/Orkas-AI/Orkas-VideoStudio/blob/3bedf938fa23e3cbaa62791accc55853d61dbf7e/LICENSE)

如果已经录好一段产品演示，可以把录屏和剪辑说明交给现有编程 Agent。它可通过 CLI 或 MCP 调用时间线和媒体编辑工具，裁剪片段、添加字幕并渲染本地 MP4。检查每个场景和字幕的位置，再把确认后的版本交付。该例依据上游文档，没有本地实跑。

源码为 MIT。需要 Node.js 22 或更新版本以及 FFmpeg 和 ffprobe。剪辑和字幕制作无需媒体供应商密钥。可选的图片、视频或语音生成使用自行配置的供应商账户，可能另行计费。

## Manim Video Agent

[原始仓库](https://github.com/aviasthana1/manim-video-agent)

这个项目把 Markdown brief 接到场景规划、代码生成、静态和视觉检查、渲染、配音及合成。其结构允许单独使用部分模块，也允许某个场景失败后局部重试。

对数学或算法解释而言，场景隔离很有用。比如傅里叶级数讲解可以依次组织单个波形、谐波叠加和频域解释；修改其中一段时，可以保留已经确认的其他场景。知识内容、标签与声音时序都需要在输出后检查。

它的 README 将项目标为 alpha 开发工具，并列出 Python、Manim、FFmpeg、OpenRouter 与 Inworld 等依赖。代码采用 MIT。生成的 Python 会在渲染时执行，上游文档为共享服务和不可信输入提供了隔离建议；模型与配音用量会形成外部费用。

## Show Lab Code2Video

[论文](https://arxiv.org/abs/2510.01174) · [代码](https://github.com/showlab/Code2Video) · [项目演示](https://showlab.github.io/Code2Video/)

![Show Lab Code2Video 官方方法图](../assets/upstream/code2video.png)

*原始方法图，MIT；点击图片可打开原尺寸。图中的案例和结果属于原作者展示。*

这项研究把知识讲解组织成规划、编码与视觉评价三个部分。规划阶段确定讲解顺序和素材，编码阶段生成 Manim 程序，评价阶段根据渲染结果反馈空间布局等问题。方法图展示了如何把运行错误和视觉问题接回修改过程。

它适合学习教育视频 Agent 怎样组织任务，以及怎样评价生成视频。复用时要核对模型配置、素材接口、Manim API 和论文中的任务范围。研究系统的实验表现与一套直接部署给普通用户的产品体验，需要分别评价。仓库采用 MIT，模型、素材服务和渲染会带来实际开销。

## Paper2Video PaperTalker

[论文](https://arxiv.org/abs/2510.05096) · [代码](https://github.com/showlab/Paper2Video) · [官方样例](https://showlab.github.io/Paper2Video/)

![PaperTalker 官方论文演讲视频制作流程](../assets/upstream/paper2video.png)

*原始方法图，MIT。人物讲解是上游展示的可选模块，不是本仓库生成的人物视频。*

Paper2Video 同时提供论文演讲视频评测和 PaperTalker 制作框架，处理幻灯片、字幕、指针、语音及可选人物讲解。它补充的是学术表达这一类具体任务。

README 中的制作管线使用 LaTeX 论文源文件及相关参考输入，不能据此把所有任意 PDF 都视为已经支持的一键输入。生成的幻灯片也要检查图表、公式、引用和讲解次序。人物模块可以跳过，使用时要单独准备其依赖环境。

研究中的代码主体采用 MIT。人物生成依赖、模型权重和参考媒体具有各自条件；模型调用、TTS、可选人物渲染与计算资源也会分别产生费用。它是相邻的演讲视频制作流程，和 Manim 或网页动效的侧重点不同。

## DATAREEL

[论文](https://arxiv.org/abs/2604.25220) · [数据与代码仓库](https://github.com/vis-nlp/DataReel) · [项目页](https://data-reel.github.io/)

DATAREEL 研究从数据表、表达意图、目标时长和风格参考出发，生成可执行的数据动画与同步字幕。它有助于讨论数据叙事：先选择需要表达的变化，再安排图表和解释的出现时间。

可沿时间线回看 2024 年的 Data Director，了解多个 Agent 怎样从数据安排叙事和动画，再看 DATAREEL 把哪些环节做成了可比较的任务。[Data Director 论文](https://arxiv.org/abs/2408.03876)

比如一段按季度变化的经营数据，视频可以依次强调趋势、拐点和对照。这是任务示例；实际生成过程必须使用准确数据，保持坐标和单位一致，并检查字幕是否与画面同步。

它首先是一项研究评测，包含数据、生成和评价相关工作。公开仓库不自动赋予所有数据的再分发权限，使用前应查看对应数据条款。它还可以与 Animation2Code 和 VibeVideoBench 一起阅读：三者分别补充数据叙事、参考动画重建和完整音视频交付的评价角度。

## 几项评测应该怎样搭配阅读

| 关注的问题 | 评测入口 | 评估重点 |
|---|---|---|
| 知识讲解是否有效 | MMMC / TeachQuiz | 教育场景及其知识传递代理指标 |
| 数学解题动画能否逐步讲对 | [VisualEDU](https://aclanthology.org/2025.findings-emnlp.889/) | 检查模型能否理解题意、编写 Manim 代码并生成连贯的分步解答 |
| 完整视频是否满足要求 | Code2Video-Compass | 多种输入、类型与复杂度 |
| 参考动画的运动是否还原 | [Animation2Code](https://arxiv.org/abs/2606.28593) | 分开检查外观和时间动态 |
| 在限制时间内能否交付含声音成片 | [VibeVideoBench](https://arxiv.org/abs/2610.35864) | 任务要求、音视频质量和交付可靠性 |
| 修改是否正确，其他内容是否保留 | AVCodeEdit | 局部与全局编辑、音画对应及保留情况 |

这些任务的输入、工具环境和判分方式各不相同，应沿各自的任务定义阅读结果。[完整评测目录](../README.zh-CN.md#测评与反馈层)

## 学习资源

- [The Nature of Code](https://natureofcode.com/) 用可运行的 p5.js 例子讲力、振荡和粒子系统。可以先改重力或初速度，再用 [saveGif()](https://p5js.org/reference/p5/saveGif/) 导出动图观察差别。
- [The Book of Shaders](https://thebookofshaders.com/) 从片元着色器入门，页面中可以直接修改代码。做片头纹理时，可先试渐变和噪声，再用时间变量控制变化速度。
