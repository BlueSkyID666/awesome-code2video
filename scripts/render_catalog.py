#!/usr/bin/env python3
"""Generate bilingual catalog entries and llms.txt from the primary JSON index."""

from __future__ import annotations

import argparse
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
START = '<!-- CATALOG:START -->'
END = '<!-- CATALOG:END -->'
CATEGORIES = [
    ('foundations', 'Foundations', '媒体与动画基础'),
    ('frameworks', 'Video frameworks and agent tools', '视频框架与 Agent 工具'),
    ('templates', 'Templates and shot recipes', '模板与镜头配方'),
    ('agents', 'Generation and production agents', '生成与制作 Agent'),
    ('models', 'Training and structured animation models', '训练与结构化动画模型'),
    ('hybrid', 'Physics, simulation and code–pixel hybrids', '物理模拟与代码和像素混合路线'),
    ('benchmarks', 'Benchmarks and evaluation', '基准与评测'),
    ('comparisons', 'Video-model comparisons', '视频生成模型对照'),
]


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



def replace_block(text: str, content: str) -> str:
    if text.count(START) != 1 or text.count(END) != 1:
        raise ValueError('Expected one catalog block in each generated document')
    prefix, rest = text.split(START)
    _, suffix = rest.split(END)
    return f'{prefix}{START}\n\n{content}\n\n{END}{suffix}'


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
        parts = [overview]
        for category, en, zh in CATEGORIES:
            if category == 'comparisons':
                continue
            entries = [entry_markdown(r, lang) for r in records if r['category'] == category]
            if entries:
                title = zh if lang == 'zh' else en
                parts.append(f'## {title}\n\n' + '\n'.join(entries))
        outputs[path] = replace_block(path.read_text(encoding='utf-8'), '\n\n'.join(parts))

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
    for category, en, _ in CATEGORIES:
        llms.extend(['', f'## {en}', ''])
        for item in records:
            if item['category'] == category:
                url = next(iter(item['links'].values()))
                llms.append(f'- [{item["name"]}]({url}): {item["summary_en"]} {item["selection"]["use_note_en"]}')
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
