# Awesome Code2Video [![Awesome](https://awesome.re/badge.svg)](https://awesome.re)

这里收录用代码生成、修改或评测视频的工具与研究。可以从产品宣发、数学科普或 Agent 成片评测出发，先看效果，再看源码和采用条件。

[English](README.md) · [每日模型榜单](docs/leaderboards.md) · [创意编程教材](docs/project-guide.zh-CN.md#学习资源) · [作品画廊](docs/gallery.md) · [发展时间线](docs/timeline.md) · [知乎长文](docs/article.zh-CN.md)

## 项目宣传片

**本视频由 GPT-6.3 Astra 制作。** · 60 秒 · [English version](README.md#project-trailer)

https://github.com/user-attachments/assets/4df70c98-5d8f-4b8c-bc47-714628d19e83

## 分类目录

- [模型榜单前五名](#模型榜单前五名)
- [按任务选路线](#按任务选路线)
- [名称与范围](#名称与范围)

<!-- LAYERS:START -->

- [模型层](#模型层)
- [智能体层](#智能体层)
- [知识与资源层](#知识与资源层)
- [创作框架层](#创作框架层)
- [执行与渲染层](#执行与渲染层)
- [测评与反馈层](#测评与反馈层)

<!-- LAYERS:END -->

- [时间线与配图](#时间线与配图)
- [贡献与维护](#贡献与维护)
- [许可](#许可)

## 模型榜单前五名

<!-- LEADERBOARDS:START -->

**Rapidata LLM to Animation · Overall**

**2026-12-12 独立快照** · 36 个模型参评。观众比较同题 Three.js 动画的前 7 秒。[查看完整原榜](https://www.benchmark.ai/llm-to-animation)

| 排名 | 模型 | 提供方 | 得分 ↑（95% 置信区间） |
|---:|---|---|---:|
| 1 | gpt-6.3-astra | OpenAI | 1500 ± 24 |
| 2 | gemini-4-neon | Google | 1454 ± 21 |
| 3 | gemini-4-carbon | Google | 1385 ± 20 |
| 4 | claude-fable-5.2 | Anthropic | 1384 ± 18 |
| 5 | gemini-4-argon | Google | 1290 ± 16 |

AA 和 Compass 最近同步于 **2026-12-18 13:27:06（北京时间，UTC+8）**。 [查看完整榜单与指标说明](docs/leaderboards.md)

**Code2Video-AA**

| 排名 | 模型与推理设置 | 提供方 | Elo ↑ |
|---:|---|---|---:|
| 1 | Claude Opus 5.5 (Max, Default Fallback) | Anthropic | 1536 ± 26 |
| 2 | Claude Sonnet 5.5 (Max, Default Fallback) | Anthropic | 1443 ± 24 |
| 3 | GPT-6 Astra (Max) | OpenAI | 1427 ± 24 |
| 4 | GPT-6.1 Sol (Max) | OpenAI | 1369 ± 23 |
| 5 | Claude Fable 5.1 (Max, Default Fallback) | Anthropic | 1325 ± 22 |

**Code2Video-Compass · Overall**

| 模型 | 平均名次 ↓ | 成功交付率 ↑ | 每题平均输出 token |
|---|---:|---:|---:|
| Claude Opus 5.5 | 1.067 | 0.958 | 26,159 |
| Claude Sonnet 5.5 | 1.933 | 0.951 | 37,460 |
| GPT-6 Astra | 4.500 | 0.862 | 13,867 |
| Gemini 4 Argon | 4.600 | 0.921 | 16,411 |
| GPT-6.1 Sol | 5.233 | 0.870 | 10,993 |

<!-- LEADERBOARDS:END -->

## 按任务选路线

| 想做什么 | 先看效果 | 打开源码或实验方法 | 采用前先弄清什么 |
|---|---|---|---|
| 产品宣发、界面更新 | [Shotcraft 成片画廊](https://vincentwei1021.github.io/video-shotcraft/) | [可编辑镜头模板](https://github.com/Vincentwei1021/video-shotcraft/tree/main/template) | 准备自己的截图和品牌素材，按页面重调镜头位置。团队使用前看 [Remotion 许可](https://www.remotion.dev/pricing)。 |
| 数学、算法科普 | [Manim 动画与对应代码](https://docs.manim.community/en/stable/examples.html) | [Manim](https://github.com/ManimCommunity/manim) · [Show Lab 教学 Agent](https://github.com/showlab/Code2Video) | 精确表达公式可从 Manim 起步，交给 Agent 写代码后仍要复核推导、标签和时序。 |
| 让 Agent 独立交成片 | [九套系统的成片质量与费用](docs/benchmarks.zh-CN.md#vibevideobench) | [VibeVideoBench 原始实验](https://arxiv.org/html/2610.35864v3) | 对齐任务、时间预算和工具环境，再比较可播放率、质量与 API 费用。 |

[什么时候需要生成式视频素材？看 Seedance 的用法与费用对照](docs/costs-and-tokens.md#when-to-use-generated-footage)

## 名称与范围

Programmatic Video 通常指程序控制的编排、编辑与渲染。Video as Code 强调工程可编辑、可复用和可版本管理。Code-to-Video、Code-based Video Generation 强调代码作为中间表示。Agentic Video Creation 强调 AI 操作制作流程，也可能调用生图、生视频和编辑工具。

这些名称有交集，目前没有一个统一覆盖所有工作的命名标准。本仓库使用 awesome-code2video 作为目录名。

Show Lab 的 Code2Video、HeyGen Code2Video Benchmark、Code2Video-AA、Code2Video-Compass 是不同项目。Lottie 生成属于相邻的结构化动画方向。

典型流程是：需求 → 分镜 → 代码 → 渲染 → 查看画面 → 修改 → 交付。本地渲染不需要每一帧都调用一次大模型。

<!-- CATALOG:START -->

主清单收录 48 个工具与研究项目。上次统一核对资料的日期为 2026-12-05，后续增补见[变更记录](CHANGELOG.md)。

本目录按项目的主要用途分为六层，每项只收录一次。例如 [HyperFrames](#创作框架层) 用于编排场景，也提供 [Studio 智能体](https://hyperframes.studio/) 和[可复用组件](https://hyperframes.heygen.com/catalog)。

<a name="训练与结构化动画模型"></a>

## 模型层

模型从需求和参考素材生成动画代码或可编辑图形，这里也收录相关训练方法。

- [ManimTrainer / ManimAgent](https://arxiv.org/abs/2604.18364) - 研究监督微调、强化学习与渲染反馈如何协同改善 Manim 动画生成。训练生成 Manim 代码的模型时，可用论文中的实验比较引入渲染反馈后的变化。（2026 · 原始论文）
- [OmniLottie](https://arxiv.org/abs/2603.02138) - 将 Lottie 转为结构化序列，学习多模态矢量动画生成；提供 MMLottie-2M。准备可编辑矢量动画的训练数据时，可以从 MMLottie-2M 和作者示例了解输入与目标动画如何配对。（2026 · 论文与项目页 · [项目页](https://openvglab.github.io/OmniLottie/)）
- [LottieGPT](https://arxiv.org/abs/2604.11792) - 通过 Lottie tokenizer 自回归生成可编辑的矢量动画。目标是让模型交付设计师还能继续修改的矢量动画时，可以研究它如何把 Lottie 表示成可生成的序列。（2026 · 论文与项目页 · [项目页](https://lottiegpt.github.io/)）
- [SenseNova 6.8 Code2Video](https://github.com/OpenSenseNova/SenseNova-6.8-Code2Video) - 面向代码短视频制作的开放权重模型及工作流；发布以定性展示为主。要用可下载权重做短视频代码生成实验时，可从发布示例起步，再用自己的脚本需求评估效果。（2026 · 发布仓库与权重 · [权重](https://huggingface.co/sensenova/SenseNova-6.8-Code2Video)）
- [ManimCode](https://arxiv.org/abs/2611.08294) - 从包含渲染、反馈与修订的数据中学习生成、检查和修改 Manim 程序。要教模型修正成片时，可参考论文的修订轨迹，把画面问题和对应的 Manim 代码改动配成训练样本。（2026 · 原始论文）

<a name="生成与制作-agent"></a>

## 智能体层

智能体拆解任务、规划分镜、调用工具，再根据预览和报错修改场景。

- [LogoMotion](https://arxiv.org/abs/2405.07065) - 根据设计内容生成 Logo 动画代码，并通过视觉反馈修复。做 Logo 出场动画时，可参考论文的视觉反馈方法，逐次检查动画有没有破坏原来的图形和字形。（2024 · 原始论文）
- [TheoremExplainAgent](https://arxiv.org/abs/2502.19400) - 通过规划与 Manim 代码生成长篇定理讲解视频，并提出 TheoremExplainBench。一个证明需要分镜讲解时，可以沿作者的例片逐幕检查假设和中间步骤何时引入。（2025 · 论文与项目页 · [会议论文](https://aclanthology.org/2025.acl-long.332/) · [源码](https://github.com/TIGER-AI-Lab/TheoremExplainAgent) · [项目页](https://tiger-ai-lab.github.io/TheoremExplainAgent/)）
- [Code2Video — Show Lab](https://arxiv.org/abs/2510.01174) - 使用 Planner、Coder、Critic 组织教育动画，并修复代码和视觉布局。适合研究教学 Agent，成片中的推导仍需校验。（2025 · 论文与作者样片 · [会议论文](https://proceedings.mlr.press/v306/chen26bx.html) · [源码](https://github.com/showlab/Code2Video) · [项目页](https://showlab.github.io/Code2Video/) · [详解](docs/project-guide.zh-CN.md#show-lab-code2video)）
- [Coda-DaVinci](https://arxiv.org/abs/2611.26595) - 按任务选择三维代理、模拟和提示方式，引导视频生成模型。镜头需要明确的三维布局或运动约束时，可以按论文中的任务对照，判断要给视频模型提供哪种三维参考。（2026 · 原始论文）
- [EcoVid](https://arxiv.org/abs/2611.40472) - 使用语音时间锚点、几何反馈与缓存感知上下文管理改善跨框架制作流程。制作连续讲解镜头时，如果配音和动作错位，或图形相互遮挡，可以借鉴论文的时间锚点和几何反馈方法。（2026 · 原始论文）
- [OpenVideoHarness](https://github.com/ZLHad/OpenVideoHarness) - 面向编程 Agent 的多引擎视频工作台，把可编辑源码和成片放在同一项目中，支持按镜头或时间段审阅。只想改一个镜头时可用。v0.12.0 之后的固定源码版本记录了如何分别核对画面和声音是否在指定范围外发生变化；无法判断的差异仍需人工复看。（2026 · 固定版本的发布记录、作者 Studio 演示及版本对比文档；未本地实跑 · [发布说明](https://github.com/ZLHad/OpenVideoHarness/releases/tag/v0.12.0) · [demo](https://zlhad.top/OpenVideoHarness/docs/site/?lang=en#studio) · [revision_docs](https://github.com/ZLHad/OpenVideoHarness/blob/d606fec469c57acf3c058e2757bef1b91ff95102/docs/project-format.md) · [详解](docs/project-guide.zh-CN.md#openvideoharness)）
- [OrkasVideoStudio](https://github.com/Orkas-AI/Orkas-VideoStudio) - 让编程 Agent 通过 CLI 或 MCP 在本地剪辑素材、编排场景、添加字幕并渲染 MP4 的视频工具。已经有录屏或实拍素材时，可让现有编程 Agent 剪出片段并添加字幕，检查成片后交付本地 MP4。剪辑和字幕无需媒体供应商密钥。（固定版本的官方 README 与 MIT 许可证；未本地实跑 · [文档](https://github.com/Orkas-AI/Orkas-VideoStudio/blob/3bedf938fa23e3cbaa62791accc55853d61dbf7e/README.md) · [许可](https://github.com/Orkas-AI/Orkas-VideoStudio/blob/3bedf938fa23e3cbaa62791accc55853d61dbf7e/LICENSE) · [详解](docs/project-guide.zh-CN.md#orkasvideostudio)）
- [Manim Video Agent](https://github.com/aviasthana1/manim-video-agent) - 从 Markdown brief 出发，规划、检查、渲染并配音 Manim 场景，支持按场景重试。带配音的课程需要分场景返工时，可先核对讲稿与公式，再单独重试有问题的一幕。（项目仓库 · [详解](docs/project-guide.zh-CN.md#manim-video-agent)）
- [Paper2Video / PaperTalker](https://arxiv.org/abs/2510.05096) - 论文演讲视频工作流与评测，组织幻灯片、字幕、指针、语音及可选人物讲解。按管线要求准备论文源文件，核对讲解、图表与页序。（2025 · 论文与作者样片 · [源码](https://github.com/showlab/Paper2Video) · [项目页](https://showlab.github.io/Paper2Video/) · [详解](docs/project-guide.zh-CN.md#paper2video-papertalker)）
- [ALGOGEN](https://arxiv.org/abs/2605.12159) - 先用 Python 记录算法执行轨迹，再按指定布局渲染动画。讲排序或遍历时，可先逐步核对元素状态，再调整画面布局。（2026 · 原始论文）
- [LAVE](https://arxiv.org/abs/2402.10294) - 使用自然语言和 Agent 剪辑已有素材的研究原型。研究如何用一句话改剪辑时，可以沿着素材描述、编辑计划和时间线操作看一次修改怎样完成。（2024 · 原始论文）

<a name="模板与镜头配方"></a>

## 知识与资源层

技能指南（Skills）说明如何制作，模板和组件提供可以直接修改的镜头。

- [Remotion Agent Skills](https://github.com/remotion-dev/skills) - 指导编程 Agent 制作 Remotion 视频的官方技能。让编程 Agent 修改现有 Remotion 工程时，可以按任务选用字幕或镜头编排规则。（2026 · 官方文档 · [文档](https://www.remotion.dev/docs/agents/skills)）
- [cinetic](https://github.com/Leonxlnx/cinetic) - 面向产品发布片与功能更新视频的 Remotion Agent 技能和组件库，提供抽帧与转场检查工具。做产品发布短片时，可以用组件库编排一段界面演示，再逐帧检查一个转场，确认焦点没有跳丢。（2026 · 作者 README、发布样片及 v2.0.0 发布记录；未本地渲染 · [示例](https://github.com/Leonxlnx/cinetic#readme) · [发布说明](https://github.com/Leonxlnx/cinetic/releases/tag/v2.0.0) · [详解](docs/project-guide.zh-CN.md#cinetic)）
- [Huashu Motion](https://github.com/alchaincyf/huashu-motion) - 面向产品发布片的编程 Agent 技能和浏览器编辑器，影片以可编辑 HTML 保存，支持在画面上批注。审阅 Agent 制作的发布片时，可暂停到有问题的一帧，点中具体元素留下带时间点的批注，让 Agent 知道该改哪段 HTML。（2026 · 固定版本的技能源码、作者文档及样片；未本地实跑 · [demo](https://github.com/alchaincyf/huashu-motion/blob/v0.6.1/README.md#指着画面改) · [发布说明](https://github.com/alchaincyf/huashu-motion/releases/tag/v0.6.1) · [许可](https://github.com/alchaincyf/huashu-motion/blob/v0.6.1/LICENSE) · [详解](docs/project-guide.zh-CN.md#huashu-motion)）
- [Huashu Art Motion](https://github.com/alchaincyf/huashu-art-motion) - 面向中文创作的代码动画 Agent 技能，用可编辑的场景配置和时间点制作艺术动画与旁白解说。做旁白图表时，可从可编辑 JSON 入手，单独改一个数据值或一个动效时间点，不用重写整幕。（2026 · 作者文档及固定版本的示例源码；未本地渲染 · [example](https://github.com/alchaincyf/huashu-art-motion/blob/ca7faa69ef7fd4e811a097ed4363d04810767157/scripts/engine/examples/t3_finance_chart.json) · [发布说明](https://github.com/alchaincyf/huashu-art-motion/releases/tag/v1.3.2) · [详解](docs/project-guide.zh-CN.md#huashu-art-motion)）
- [Video Shotcraft](https://github.com/Vincentwei1021/video-shotcraft) - 面向产品宣传片的 Remotion 镜头配方、预览与制作工作流，支持可继续编辑的交付。需要自己的产品截图，还要按界面位置调整镜头。（作者成片与模板 · [作品](https://vincentwei1021.github.io/video-shotcraft/) · [模板](https://github.com/Vincentwei1021/video-shotcraft/tree/main/template) · [详解](docs/project-guide.zh-CN.md#video-shotcraft)）
- [varg code2video templates](https://github.com/vargHQ/code2video-templates) - Agent 可读的 HTML、Canvas、WebGL 和 Python 模板，区分本地渲染与需付费服务的生成素材路线。手里有对话记录时，可先挑聊天场景模板，再核对该模板是否要调用付费素材服务。（模板索引 · [索引](https://github.com/vargHQ/code2video-templates/blob/master/AGENTS.md) · [详解](docs/project-guide.zh-CN.md#varg-code2video-templates)）

<a name="视频框架与-agent-工具"></a>

## 创作框架层

创作框架提供编程接口，用代码描述场景、动作和时间线。

- [MoviePy](https://github.com/Zulko/moviepy) - 使用 Python 自动剪辑、处理和合成视频。已有片段、字幕和旁白，要按不同组合批量出片时，可以把剪辑步骤写成 Python 函数，每次传入一组素材。（官方文档 · [文档](https://zulko.github.io/moviepy/)）
- [Blender](https://www.blender.org/) - 可通过脚本控制的三维场景、动画、渲染和模拟。制作产品环绕镜头时，可以用脚本固定相机路径，换一个三维模型就能沿用同一套运镜。（官方文档 · [文档](https://docs.blender.org/api/current/)）
- [Manim Community](https://github.com/ManimCommunity/manim) - 数学动画引擎；社区分支形成于 2020 年。用 Python 控制公式和几何关系，需要自己调布局、渲染。（2020 · 社区文档与动画示例 · [文档](https://docs.manim.community/en/stable/) · [历史](https://docs.manim.community/en/stable/faq/installation.html) · [示例](https://docs.manim.community/en/stable/examples.html)）
- [Remotion](https://github.com/remotion-dev/remotion) - 基于 React 的视频工程、预览、渲染和应用工具。用 React 批量出不同版本，团队使用前核对公司许可。（2021 · 官方文档与许可 · [项目页](https://www.remotion.dev/) · [发布说明](https://www.remotion.dev/blog/introducing-remotion) · [许可](https://www.remotion.dev/pricing)）
- [Motion Canvas](https://github.com/motion-canvas/motion-canvas) - 使用 TypeScript 编排矢量动画，并与配音同步。讲解流程图时，如果箭头要对准旁白中的某个词出现，可以先录音，再按语音提示点编排动画。（官方文档 · [文档](https://motioncanvas.io/docs/)）
- [HyperFrames](https://github.com/heygen-com/hyperframes) - 使用 HTML、CSS、媒体及可定位时间的动画生成视频，支持 Agent 与 Studio 工作流。适合用 HTML/CSS 做动效。v0.10.45 已公开用于交接剪辑的时间线 JSON 格式；用命令行导入为可编辑工程的功能仍在开发中。（2026 · 官方文档与 v0.10.45 格式规范；此版本尚无导入命令 · [项目页](https://hyperframes.studio/) · [渲染规则](https://github.com/heygen-com/hyperframes/blob/main/docs/concepts/determinism.mdx) · [timeline_schema](https://github.com/heygen-com/hyperframes/blob/v0.10.45/packages/core/schemas/timeline-import.json) · [发布说明](https://github.com/heygen-com/hyperframes/releases/tag/v0.10.45) · [详解](docs/project-guide.zh-CN.md#hyperframes)）
- [givemotion](https://github.com/givemotion/givemotion) - 面向编程 Agent 的 HTML/CSS/JavaScript 视频引擎，支持帧预览、自动版式检查和本地 MP4 导出。做解释短片时，可以先抽帧检查字幕是否被裁切，再把可编辑的 HTML 工程导出为 MP4。（2026 · 作者文档及演示，未在本项目实跑 · [示例](https://givemotion.org/#styles) · [详解](docs/project-guide.zh-CN.md#givemotion)）
- [OpenFilm](https://github.com/openfilm/openfilm) - 面向编程 Agent 的 HTML 视频格式和工具链，支持可手动编辑的时间线、可复用的网页镜头与命令行预览。Agent 写好网页镜头后，可以在 film.html 里覆盖标题而不改写镜头，再用命令行生成缩略图总览来检查。（2026 · 官方格式规范、CLI 文档与 v0.5.5 发布记录，未在本项目实跑 · [spec](https://openfilm.dev/spec/) · [guide](https://openfilm.dev/docs/cli/) · [发布说明](https://github.com/openfilm/openfilm/releases/tag/v0.5.5) · [详解](docs/project-guide.zh-CN.md#openfilm)）
- [Revideo](https://github.com/midrender/revideo) - 使用 TypeScript 编写场景，提供无界面渲染 API 和 React 预览播放器；仓库已迁移至 midrender。应用需要在 React 里预览，又要在后台渲染同一段 TypeScript 场景时，可以共用一套场景代码。（官方文档 · [文档](https://docs.re.video/) · [详解](docs/project-guide.zh-CN.md#revideo)）
- [Editly](https://github.com/mifi/editly) - 使用 Node.js 与 FFmpeg 按声明式配置剪辑素材，提供 JSON5、命令行和 JavaScript API。已有一组片段，主要工作是排顺序、设转场时，可以从示例剪辑清单改一份配置。（仓库示例 · [示例](https://github.com/mifi/editly/tree/master/examples) · [详解](docs/project-guide.zh-CN.md#editly)）
- [canvas-sketch](https://github.com/mattdesl/canvas-sketch) - 在浏览器运行 JavaScript 生成动画，可导出编号帧序列或视频。还要做后期合成时导出逐帧图片，只需成片时可通过 FFmpeg 直接写出 MP4。（官方导出示例 · [导出](https://github.com/mattdesl/canvas-sketch/blob/master/docs/exporting-artwork.md)）
- [p5.js](https://p5js.org/) - 用 JavaScript 编写图形与动画的创意编程库。可从配套教材《The Nature of Code》挑一个力或粒子系统的示例，改一个参数，用 saveGif() 导出短动图。（官方文档与作者教材 · [配套教材](https://natureofcode.com/) · [导出](https://p5js.org/reference/p5/saveGif/)）

<a name="媒体与动画基础"></a>
<a name="物理模拟与代码和像素混合路线"></a>

## 执行与渲染层

模拟器计算运动轨迹，渲染和媒体引擎负责生成画面、合成音视频并编码输出。

- [FFmpeg](https://ffmpeg.org/) - 媒体处理、编码和合成基础设施。一批成片要统一分辨率、编码或音轨时，可以把交付规格写成同一条命令。（官方文档 · [文档](https://ffmpeg.org/documentation.html)）
- [GPT4Motion](https://arxiv.org/abs/2311.12631) - GPT-4 编写 Blender 物理脚本，模拟结果再引导扩散模型生成视频。希望物体怎么落下、怎么碰撞由模拟控制，画面外观交给视频模型时，可以看论文如何连接这两步。（2023 · 原始论文 · [会议论文](https://openaccess.thecvf.com/content/CVPR2024W/PBDL/papers/Lv_GPT4Motion_Scripting_Physical_Motions_in_Text-to-Video_Generation_via_Blender-Oriented_GPT_CVPRW_2024_paper.pdf)）
- [MoReGen](https://arxiv.org/abs/2512.04221) - Agent、物理模拟器和渲染器生成运动视频，以 MoReSet 研究轨迹与物理有效性。验收条件涉及物体运动轨迹时，可以用 MoReSet 对照要求的路径与实际模拟结果。（2025 · 论文与代码 · [源码](https://github.com/ostadabbas/MoReGen-Multi-Agent-Motion-Reasoning-Engine)）
- [Diffusion Studio Core](https://github.com/diffusionstudio/core) - 基于 TypeScript、Canvas 与 WebCodecs 的浏览器视频合成引擎，适合时间轴媒体应用。开发浏览器内的时间轴编辑器时可用它做合成。先核对目标浏览器的媒体能力与无水印导出条款。（官方文档 · [文档](https://docs.diffusion.studio/docs) · [详解](docs/project-guide.zh-CN.md#diffusion-studio-core)）

<a name="基准与评测"></a>

## 测评与反馈层

通过标准任务检查交付情况、需求完成度和画面质量，为选型与修改提供依据。

- [MMMC / TeachQuiz](https://arxiv.org/abs/2510.01174) - Code2Video 提出的教育视频评测及知识传递代理指标。想评估教学片传达了多少知识时，可参考 TeachQuiz 的题目与评分，并区分代理指标和真实学生的学习效果。（2025 · 论文与代码 · [源码](https://github.com/showlab/Code2Video)）
- [Code2Video-Compass](https://arxiv.org/abs/2610.28416) - 覆盖文字、图片和视频参考输入的通用代码视频生成评测。想知道模型遇到文字、图片或视频参考时表现如何，可在同一任务子集上比较，并单独查看成功执行率。（2026 · 论文与项目页 · [项目页](https://code2video-compass.github.io/)）
- [HeyGen Code2Video Benchmark](https://www.heygen.com/research/introducing-code2video-benchmark) - 在 HyperFrames 上执行创意 brief，使用五个维度评价动效设计。给 HyperFrames 短片设计评审表时，可以借用原始创意任务和五个评分维度。（2026 · 作者评测报告）
- [Code2Video-AA](https://artificialanalysis.ai/articles/code2video-aa) - Artificial Analysis 对创意 brief 评测的独立实施，报告 token 和调用成本。适合看品牌短片，引用时保留推理设置和价格快照日期。（2026 · 官方榜单与评测方法 · [榜单](https://artificialanalysis.ai/evaluations/code2video-aa)）
- [AVCodeEdit](https://arxiv.org/abs/2611.41298) - 检查音视频编辑正确性，以及未要求修改内容的保留情况。验收局部改稿时，可用它分别检查指定内容是否改对，以及相邻镜头和声音是否保留。（2026 · 论文与项目页 · [项目页](https://avcodeedit.github.io/)）
- [DATAREEL](https://arxiv.org/abs/2604.25220) - 由数据表、表达意图、时长与风格参考生成可执行数据动画及同步字幕的评测。适合评估动态图表叙事，留意数值与字幕同步。（2026 · 论文与公开评测 · [源码](https://github.com/vis-nlp/DataReel) · [项目页](https://data-reel.github.io/) · [Data Director](https://arxiv.org/abs/2408.03876) · [详解](docs/project-guide.zh-CN.md#datareel)）
- [Animation2Code](https://arxiv.org/abs/2606.28593) - 从参考视频重建可执行网页动画，分开评估外观与时间动态是否一致。适合看参考动画还原，比较模型时对齐输入帧率。（2026 · 论文与作者案例 · [源码](https://github.com/anya-ji/animation2code) · [项目页](https://anya-ji.github.io/animation2code-website/)）
- [VibeVideoBench](https://arxiv.org/abs/2610.35864) - 在不提供生图、生视频模型的环境中，评估 Agent 按要求交付完整音视频的能力。比较对象含模型与 Agent 工具环境，API 费用不含渲染和人工审片。（2026 · 论文与费用表）
- [VisPhyWorld / VisPhyBench](https://github.com/TIGER-AI-Lab/VisPhyWorld) - 从参考视频重建可执行的物理模拟，VisPhyBench 提供评测场景。用参考场景分别检查画面和运动，尤其适合观察碰撞或遮挡时物体是否沿合理轨迹移动。（2026 · 作者仓库与评测数据 · [论文](https://arxiv.org/abs/2602.13294) · [数据集](https://huggingface.co/datasets/TIGER-Lab/VisPhyBench-Data)）
- [Rapidata LLM to Animation](https://www.benchmark.ai/llm-to-animation) - 观众两两比较同题生成的 Three.js 动画的前 7 秒。适合判断短动画能否吸引观众。需求遵循和音画同步需另行评估。（2026 · 人工偏好榜与评测协议 · [评测方法](https://www.benchmark.ai/llm-to-animation/methodology)）

<!-- CATALOG:END -->

## 时间线与配图

[时间线说明](docs/timeline.md) · [能力演进图](assets/01-capability-timeline.png) · [两种路线图](assets/02-two-routes.png) · [配图来源与提示词](docs/illustrations.md)

能力曲线表示可自动完成任务范围的定性变化。AI 编程与渲染反馈逐步进入制作流程；曲线没有使用实测画质或性能指数。

## 贡献与维护

[六套评测的排名、token 与费用](docs/benchmarks.zh-CN.md) · [九个项目详解](docs/project-guide.zh-CN.md) · [结构化目录](data/resources.json) · [推荐项目](https://github.com/orange90/awesome-code2video/issues/new?template=resource.md) · [纠正排名或价格](https://github.com/orange90/awesome-code2video/issues/new?template=correction.md)

[贡献指南](CONTRIBUTING.md) · [变更记录](CHANGELOG.md)

## 许可

本仓库原创目录、文章、插图和脚本采用 [MIT License](LICENSE)。链接指向的论文、软件、模型与数据遵循各自许可；本仓库不分发第三方代码或权重副本。新增的原项目预览图保留原始许可，详见 [第三方图片署名](THIRD_PARTY_NOTICES.md)。
