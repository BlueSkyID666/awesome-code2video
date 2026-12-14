#!/usr/bin/env python3
"""Generate bilingual catalog entries and llms.txt from the primary JSON index."""

from __future__ import annotations

import argparse
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
# Keep the original topic taxonomy for consumers of the JSON catalog.
CATEGORIES = {'foundations', 'frameworks', 'templates', 'agents', 'models',
              'hybrid', 'benchmarks', 'comparisons'}

LAYERS = {
    'models': (
        'Models', '模型层',
        'Models learn to turn prompts and references into animation code or editable graphics.',
        '模型从需求和参考素材生成动画代码或可编辑图形，这里也收录相关训练方法。'),
    'agents': (
        'Agents', '智能体层',
        'Agents plan shots, run tools and revise scenes using previews and error reports.',
        '智能体拆解任务、规划分镜、调用工具，再根据预览和报错修改场景。'),
    'resources': (
        'Knowledge and resources', '知识与资源层',
        'Skills guide production decisions. Templates and components provide editable shots to reuse.',
        '技能指南（Skills）说明如何制作，模板和组件提供可以直接修改的镜头。'),
    'frameworks': (
        'Authoring frameworks', '创作框架层',
        'Frameworks let authors express scenes, motion and timing in code.',
        '创作框架提供编程接口，用代码描述场景、动作和时间线。'),
    'execution': (
        'Execution and rendering', '执行与渲染层',
        'Simulators compute motion. Rendering and media engines turn scenes into frames and combine audio and video.',
        '模拟器计算运动轨迹，渲染和媒体引擎负责生成画面、合成音视频并编码输出。'),
    'evaluation': (
        'Evaluation and feedback', '测评与反馈层',
        'Benchmarks check delivery, fidelity to the brief and visual quality. Results guide model selection and revisions.',
        '通过标准任务检查交付情况、需求完成度和画面质量，为选型与修改提供依据。'),
}

# Preserve existing links to sections in both READMEs.
OLD_ANCHORS = {
    'models': [('training-and-structured-animation-models', '训练与结构化动画模型')],
    'agents': [('generation-and-production-agents', '生成与制作-agent')],
    'resources': [('templates-and-shot-recipes', '模板与镜头配方')],
    'frameworks': [('video-frameworks-and-agent-tools', '视频框架与-agent-工具')],
    'execution': [('foundations', '媒体与动画基础'),
                  ('physics-simulation-and-codepixel-hybrids', '物理模拟与代码和像素混合路线')],
    'evaluation': [('benchmarks-and-evaluation', '基准与评测')],
}


ZH_LINK_LABELS = {
    'article': '文章', 'code': '源码', 'docs': '文档', 'examples': '示例',
    'gallery': '作品', 'history': '历史', 'index': '索引', 'leaderboard': '榜单',
    'license': '许可', 'paper': '论文', 'pricing': '价格', 'proceedings': '会议论文',
    'project': '项目页', 'release': '发布说明', 'rules': '渲染规则', 'methodology': '评测方法',
    'template': '模板', 'weights': '权重', 'export': '导出', 'book': '配套教材', 'dataset': '数据集',
}


def entry_markdown(item: dict, lang: str, *, in_guide: bool = False) -> str:
    primary, *others = item['links'].items()
    labels = ZH_LINK_LABELS if lang == 'zh' else {}
    links = [f'[{labels.get(label, label)}]({url})' for label, url in others]
    if item.get('profile'):
        profile = ('../' if in_guide else '') + item['profile']
        label = '详解' if lang == 'zh' else 'Guide (中文)'
        links.append(f'[{label}]({profile})')
    note = item['selection']
    details = [note['evidence_' + lang], *links]
    if item.get('year'):
        details.insert(0, str(item['year']))
    sources = ' · '.join(details)
    title = f"- [{item['name']}]({primary[1]})"
    if lang == 'zh':
        return f"{title} - {item['summary_zh']}{note['use_note_zh']}（{sources}）"
    reason = note['use_note_en'].removesuffix('.')
    return f"{title} - {item['summary_en']} {reason} ({sources})."



def replace_block(text: str, content: str, marker: str = 'CATALOG') -> str:
    start = f'<!-- {marker}:START -->'
    end = f'<!-- {marker}:END -->'
    if text.count(start) != 1 or text.count(end) != 1:
        raise ValueError(f'Expected one {marker} block in each generated document')
    prefix, rest = text.split(start)
    _, suffix = rest.split(end)
    return f'{prefix}{start}\n\n{content}\n\n{end}{suffix}'


def llm_entry(item: dict) -> str:
    url = next(iter(item['links'].values()))
    return f'- [{item["name"]}]({url}): {item["summary_en"]} {item["selection"]["use_note_en"]}'


def expected_outputs() -> dict[Path, str]:
    data = json.loads((ROOT / 'data/resources.json').read_text(encoding='utf-8'))
    records = data['resources']
    comparisons = [r for r in records if r['category'] == 'comparisons']
    core = len(records) - len(comparisons)
    reviewed = data['last_reviewed']
    outputs = {}
    for file, lang in [('README.md', 'en'), ('README.zh-CN.md', 'zh')]:
        path = ROOT / file
        if lang == 'zh':
            overview = (f'主清单收录 {core} 个工具与研究项目。'
                        f'上次统一核对资料的日期为 {reviewed}，后续增补见[变更记录](CHANGELOG.md)。')
        else:
            overview = (f'The main list covers {core} tools and research projects. '
                        f'Catalog review dated {reviewed}. [Later additions](CHANGELOG.md).')
        if lang == 'zh':
            overview += ('\n\n本目录按项目的主要用途分为六层，每项只收录一次。'
                         '例如 [HyperFrames](#创作框架层) 用于编排场景，'
                         '也提供 [Studio 智能体](https://hyperframes.studio/) 和'
                         '[可复用组件](https://hyperframes.heygen.com/catalog)。')
        else:
            overview += ('\n\nEach project appears once, grouped by its primary role across six layers. '
                         'For example, [HyperFrames](#authoring-frameworks) supports scene authoring '
                         'and also offers a [Studio agent](https://hyperframes.studio/) and '
                         '[reusable components](https://hyperframes.heygen.com/catalog).')
        parts = [overview]
        toc = []
        for layer, (en, zh, description_en, description_zh) in LAYERS.items():
            title, description = (zh, description_zh) if lang == 'zh' else (en, description_en)
            entries = [entry_markdown(r, lang) for r in records if r.get('layer') == layer]
            anchor = title.lower().replace(' ', '-')
            toc.append(f'- [{title}](#{anchor})')
            aliases = [f'<a name="{cn if lang == "zh" else eng}"></a>'
                       for eng, cn in OLD_ANCHORS[layer]]
            parts.extend(['\n'.join(aliases), f'## {title}', description, '\n'.join(entries)])
        source = path.read_text(encoding='utf-8')
        source = replace_block(source, '\n'.join(toc), marker='LAYERS')
        outputs[path] = replace_block(source, '\n\n'.join(parts))

    guide = ROOT / 'docs/costs-and-tokens.md'
    versions = []
    for item in comparisons:
        versions.append(entry_markdown(item, 'en', in_guide=True) + '<br>\n  '
                        + item['selection']['use_note_zh'])
    outputs[guide] = replace_block(guide.read_text(encoding='utf-8'), '\n'.join(versions))
    llms = ['# Awesome Code2Video', '',
            '> Curated primary-source resources for programmatic video, code-based generation and agentic production.', '',
            f'Last reviewed: {data["last_reviewed"]}. Metadata and documentation review; not a unified runtime evaluation.', '',
            'Repository: https://github.com/orange90/awesome-code2video',
            'Structured catalog: https://github.com/orange90/awesome-code2video/blob/main/data/resources.json',
            'Visual guide: https://github.com/orange90/awesome-code2video/blob/main/docs/gallery.md',
            'Chinese project guide: https://github.com/orange90/awesome-code2video/blob/main/docs/project-guide.zh-CN.md',
            'Model rankings and Rapidata snapshot: https://github.com/orange90/awesome-code2video/blob/main/docs/leaderboards.md',
            'Benchmark comparison: https://github.com/orange90/awesome-code2video/blob/main/docs/benchmarks.zh-CN.md', '',
            'Text/vision and provider video tokens are distinct billing units. Check upstream licenses, dependencies and dated pricing.']
    for layer, (title, _, description, _) in LAYERS.items():
        llms.extend(['', f'## {title}', '', description, ''])
        for item in records:
            if item.get('layer') == layer:
                llms.append(llm_entry(item))
    llms.extend(['', '## Video-model comparisons', ''])
    llms.extend(llm_entry(item) for item in comparisons)
    outputs[ROOT / 'llms.txt'] = '\n'.join(llms) + '\n'
    return outputs


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check', action='store_true')
    args = parser.parse_args()
    changed = []
    for path, expected in expected_outputs().items():
        if not path.exists() or path.read_text(encoding='utf-8') != expected:
            changed.append(path.name)
            if not args.check:
                path.write_text(expected, encoding='utf-8')
    if args.check and changed:
        print('Generated indexes need refresh: ' + ', '.join(changed))
        return 1
    print(('Checked' if args.check else 'Updated') + ' bilingual catalog entries and llms.txt.')
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
