# 代码视频模型能力榜单 · Code-to-video leaderboards

AA 和 Compass 最近同步于 **2026-12-14 22:12:25（北京时间，UTC+8）**。每天北京时间 08:17 计划核对这两份官方榜单。[最近同步记录](https://github.com/orange90/awesome-code2video/actions/workflows/update-leaderboards.yml) · [评测方法、历史费用与 token 快照](benchmarks.zh-CN.md)

## Rapidata LLM to Animation

**2026-12-12 独立快照** · 36 个模型参评。观众比较同题 Three.js 动画的前 7 秒。[查看完整原榜](https://www.benchmark.ai/llm-to-animation)

| 排名 | 模型 | 提供方 | 得分 ↑（95% 置信区间） |
|---:|---|---|---:|
| 1 | gpt-6.3-astra | OpenAI | 1500 ± 24 |
| 2 | gemini-4-neon | Google | 1454 ± 21 |
| 3 | gemini-4-carbon | Google | 1385 ± 20 |
| 4 | claude-fable-5.2 | Anthropic | 1384 ± 18 |
| 5 | gemini-4-argon | Google | 1290 ± 16 |

原榜选择 v1 的 Overall，涵盖所有模型和类别。此处列出前五名。200 道题共收集了 1,147,795 份回答。评审看不到提示词或代码，分别选出更喜欢和更愿意继续看的片段。Rapidata 用 Bradley–Terry 模型估计相对偏好。此分数不能与 AA 的 Elo 或 Compass 的平均名次直接比较。

这份快照不随每日榜单刷新。GPT-6.3 Astra 与 GPT-6 Astra 是不同版本。本次未核实 GPT-6.3 Astra 的推理档位或单样本美元费用。[评测方法](https://www.benchmark.ai/llm-to-animation/methodology) · [模型设置](https://www.benchmark.ai/llm-to-animation/settings) · [快照数据](../data/rapidata-2026-12-12.json)

This dated snapshot measures viewing preference. Scores cannot be compared across benchmarks. The inference setting and cost per sample for GPT-6.3 Astra remain unverified.

## Code2Video-AA

产品与品牌短片生成，共 30 个模型设置。按官方 Elo 从高到低排列，保留原站的不确定度。[Artificial Analysis 原榜](https://artificialanalysis.ai/evaluations/code2video-aa)

| 排名 | 模型与推理设置 | 提供方 | Elo ↑ |
|---:|---|---|---:|
| 1 | Claude Opus 5.5 (Max, Default Fallback) | Anthropic | 1536 ± 26 |
| 2 | Claude Sonnet 5.5 (Max, Default Fallback) | Anthropic | 1443 ± 24 |
| 3 | GPT-6 Astra (Max) | OpenAI | 1427 ± 24 |
| 4 | GPT-6.1 Sol (Max) | OpenAI | 1369 ± 23 |
| 5 | Claude Fable 5.1 (Max, Default Fallback) | Anthropic | 1325 ± 22 |
| 6 | Gemini 4 Argon (High) | Google | 1259 ± 22 |
| 7 | Claude Haiku 5.5 (Max) | Anthropic | 1192 ± 21 |
| 8 | Grok 4.7 (Xhigh) | SpaceXAI | 1127 ± 20 |
| 9 | DeepSeek V4.1 Flash (Max) | DeepSeek | 1053 ± 20 |
| 10 | MiMo-V2.6-Flash | Xiaomi | 1052 ± 20 |
| 11 | MiMo-V2.6-Pro | Xiaomi | 1052 ± 20 |
| 12 | Kimi K3 (Max) | Kimi | 1041 ± 20 |
| 13 | GLM-5.3 (Max) | Z AI | 1034 ± 20 |
| 14 | GPT-6 Luna (Max) | OpenAI | 1030 ± 20 |
| 15 | Qwen3.8 Max (0902) | Alibaba | 1021 ± 20 |
| 16 | Inkling 2 Small | Thinking Machines | 1020 ± 15 |
| 17 | Muse Spark 1.3 (Max) | Meta | 1019 ± 20 |
| 18 | Step 5 | StepFun | 1017 ± 20 |
| 19 | GPT-5.5 (Xhigh) | OpenAI | 1000 ± 0 |
| 20 | Muse Wonder (Max) | Meta | 997 ± 20 |
| 21 | GLM-5.3-Flash (Max) | Z AI | 975 ± 20 |
| 22 | Qwen3.8 27B (Xhigh) | Alibaba | 949 ± 20 |
| 23 | Mistral Large 4 Preview | Mistral | 931 ± 20 |
| 24 | Gemini 3.8 Flash (High) | Google | 899 ± 20 |
| 25 | Inkling 2 Mini | Thinking Machines | 870 ± 16 |
| 26 | Step 5 Preview | StepFun | 821 ± 21 |
| 27 | MiniMax-M3 | MiniMax | 724 ± 23 |
| 28 | Beam 1.0 | Reflection | 675 ± 25 |
| 29 | Inkling (Xhigh) | Thinking Machines | 467 ± 28 |
| 30 | Nemotron 3 Ultra 550B A55B (Reasoning) | NVIDIA | 304 ± 33 |

## Code2Video-Compass

文字、图片和视频参考生成视频代码，共 18 个模型，取官方 Overall 表。平均名次越低越好。ES 是成功交付可播放视频的比例，TC 是每道尝试任务的平均输出 token（含推理）。[项目榜单](https://code2video-compass.github.io/#leaderboard) · [官方数据](https://code2video-compass.github.io/benchmark-data.js)

| 模型 | 平均名次 ↓ | ES ↑ | TC |
|---|---:|---:|---:|
| Claude Opus 5.5 | 1.067 | 0.958 | 26,159 |
| Claude Sonnet 5.5 | 1.933 | 0.951 | 37,460 |
| GPT-6 Astra | 4.500 | 0.862 | 13,867 |
| Gemini 4 Argon | 4.600 | 0.921 | 16,411 |
| GPT-6.1 Sol | 5.233 | 0.870 | 10,993 |
| Claude Haiku 5.5 | 6.733 | 0.895 | 40,549 |
| Gemini 3.8 Flash | 6.800 | 0.919 | 15,541 |
| GPT-6 Luna | 8.600 | 0.897 | 8,619 |
| MiMo-V2.6-Pro | 8.733 | 0.870 | 28,769 |
| Kimi K3.1 Pro | 9.067 | 0.817 | 30,092 |
| DeepSeek-V4.1-Flash | 9.667 | 0.834 | 64,159 |
| Kimi K3 | 11.800 | 0.815 | 39,135 |
| GLM-5.3-Flash | 12.533 | 0.742 | 90,005 |
| Qwen3.8-Max | 14.133 | 0.741 | 48,646 |
| Qwen3.8-Flash | 14.933 | 0.739 | 49,246 |
| Qwen3.8-27B | 15.800 | 0.705 | 62,086 |
| MiniMax M3.1 Flash | 16.867 | 0.646 | 41,370 |
| MiniMax M3 | 18.000 | 0.597 | 13,167 |
