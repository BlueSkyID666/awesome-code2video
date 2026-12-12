#!/usr/bin/env python3
"""Render the daily AA and Compass rankings alongside a dated Rapidata snapshot."""

import argparse
from datetime import datetime
import html
from html.parser import HTMLParser
import json
import math
from pathlib import Path
import re
from zoneinfo import ZoneInfo

ROOT = Path(__file__).resolve().parents[1]
PAGE = ROOT / "docs/leaderboards.md"
RAPIDATA = ROOT / "data/rapidata-2026-12-12.json"


class Tables(HTMLParser):
    """Read visible HTML table cells, including text split by nested spans."""

    def __init__(self):
        super().__init__()
        self.tables = []
        self.table = self.row = self.cell = None

    def handle_starttag(self, tag, attrs):
        if tag == "table":
            self.table = []
        elif self.table is not None and tag == "tr":
            self.row = []
        elif self.row is not None and tag in ("th", "td"):
            self.cell = []

    def handle_data(self, data):
        if self.cell is not None:
            self.cell.append(data)

    def handle_endtag(self, tag):
        if tag in ("th", "td") and self.cell is not None:
            self.row.append(" ".join("".join(self.cell).split()))
            self.cell = None
        elif tag == "tr" and self.row is not None:
            self.table.append(self.row)
            self.row = None
        elif tag == "table" and self.table is not None:
            self.tables.append(self.table)
            self.table = None


def label(value):
    if not isinstance(value, str) or not value.strip() or len(value) > 250:
        raise ValueError("Invalid model or provider name")
    plain = " ".join(value.split())
    return re.sub(r"([\\|`*_\[\]~])", r"\\\1", html.escape(plain, quote=False))


def aa_rows(source):
    parser = Tables()
    parser.feed(source)
    parser.close()
    matches = [table[1:] for table in parser.tables
               if table and table[0] == ["", "Creator", "Name", "Elo"]]
    counts = set(re.findall(r"See all (\d+) models", source))
    if len(matches) != 1 or counts != {str(len(matches[0]))} or not matches[0]:
        raise ValueError("AA ranking table missing, incomplete, or total no longer verifiable")
    rows = []
    seen = set()
    last_elo = math.inf
    for place, (rank, creator, model, score) in enumerate(matches[0], 1):
        parts = re.fullmatch(r"(\d+)\s*±\s*(\d+)", score)
        if int(rank) != place or not parts or (creator, model) in seen:
            raise ValueError(f"Invalid AA rank, score or duplicate at row {place}")
        elo, margin = map(int, parts.groups())
        if elo > last_elo:
            raise ValueError("AA results no longer ordered by Elo")
        last_elo = elo
        seen.add((creator, model))
        rows.append(f"| {place} | {label(model)} | {label(creator)} | {elo} ± {margin} |")
    return rows


def compass_rows(source):
    prefix = "window.COMPASS_DATA = "
    source = source.strip()
    if not source.startswith(prefix):
        raise ValueError("Unexpected Compass data format")
    data = json.loads(source.removeprefix(prefix).removesuffix(";"))
    models = {m["id"]: label(m["name"]) for m in data["models"]}
    results = [r for r in data["results"] if r["setting"] == "Overall"]
    if (not models or len(results) != len(models) or len(models) != data["counts"]["models"]
            or len(models) != len(data["models"]) or {r["model"] for r in results} != models.keys()):
        raise ValueError("Compass Overall results do not match the published model inventory")
    rows = []
    for row in sorted(results, key=lambda r: (r["paper_average_rank"], r["model"])):
        rank = row["paper_average_rank"]
        success = row["metrics"]["ES"]["value"]
        tokens = row["metrics"]["TC"]["value"]
        if not (1 <= rank <= len(models) and 0 <= success <= 1 and math.isfinite(tokens) and tokens >= 0):
            raise ValueError(f"Invalid Compass metrics for {row['model']}")
        rows.append(f"| {models[row['model']]} | {rank:.3f} | {success:.3f} | {tokens:,g} |")
    return rows


def rapidata_block(*, chinese, details=False):
    """Preserve the independent snapshot date when the daily boards refresh."""
    data = json.loads(RAPIDATA.read_text(encoding="utf-8"))
    date = datetime.strptime(data["date"], "%Y-%m-%d").date().isoformat()
    url = data["source"]
    count = data["total_models"]
    entries = data["top_five"]
    if (RAPIDATA.name != f"rapidata-{date}.json" or url != "https://www.benchmark.ai/llm-to-animation"
            or data["benchmark"] != "Rapidata LLM to Animation v1"
            or (data["view"], data["models"], data["categories"]) != ("Overall", "All models", "All categories")
            or len(entries) != 5 or len({r["model"] for r in entries}) != 5
            or type(count) is not int or count < 5
            or any(type(data[k]) is not int or data[k] < 1 for k in ("clip_seconds", "prompts", "responses"))):
        raise ValueError("Invalid Rapidata snapshot identity, filters or coverage")
    rows = []
    previous = math.inf
    for index, entry in enumerate(entries, 1):
        score, margin = entry["score"], entry["ci95_half_width"]
        if (entry["rank"] != index or type(score) is not int or type(margin) is not int
                or margin < 0 or score > previous):
            raise ValueError(f"Invalid Rapidata score or rank at row {index}")
        previous = score
        rows.append(f"| {index} | {label(entry['model'])} | {label(entry['provider'])} | {score} ± {margin} |")

    title = "Rapidata LLM to Animation"
    heading = f"## {title}" if details else f"**{title} · Overall**"
    seconds = data["clip_seconds"]
    if chinese:
        note = (f"**{date} 独立快照** · {count} 个模型参评。观众比较同题 Three.js 动画的前 {seconds} 秒。"
                f"[查看完整原榜]({url})")
        header = "| 排名 | 模型 | 提供方 | 得分 ↑（95% 置信区间） |"
    else:
        note = (f"**{date} snapshot** · {count} models. Viewers compared the first {seconds} seconds of Three.js "
                f"animations made from the same prompt. [Full leaderboard]({url})")
        header = "| Rank | Model | Provider | Score ↑ (95% CI) |"
    block = [heading, "", note, "", header, "|---:|---|---|---:|", *rows]
    if details:
        block += [
            "", f"原榜选择 v1 的 Overall，涵盖所有模型和类别。此处列出前五名。{data['prompts']} 道题共收集了 "
            f"{data['responses']:,} 份回答。评审看不到提示词或代码，分别选出更喜欢和更愿意继续看的片段。"
            "Rapidata 用 Bradley–Terry 模型估计相对偏好。此分数不能与 AA 的 Elo 或 Compass 的平均名次直接比较。", "",
            "这份快照不随每日榜单刷新。GPT-6.3 Astra 与 GPT-6 Astra 是不同版本。"
            "本次未核实 GPT-6.3 Astra 的推理档位或单样本美元费用。"
            f"[评测方法]({url}/methodology) · [模型设置]({url}/settings) · [快照数据](../data/{RAPIDATA.name})", "",
            "This dated snapshot measures viewing preference. Scores cannot be compared across benchmarks. "
            "The inference setting and cost per sample for GPT-6.3 Astra remain unverified.",
        ]
    return "\n".join(block)


def homepage_preview(path, aa, compass, synced_at, chinese):
    start = "<!-- LEADERBOARDS:START -->"
    end = "<!-- LEADERBOARDS:END -->"
    original = path.read_text(encoding="utf-8")
    if original.count(start) != 1 or original.count(end) != 1 or original.index(start) > original.index(end):
        raise ValueError(f"{path.name}: expected one leaderboard preview block")

    if chinese:
        status = f"AA 和 Compass 最近同步于 **{synced_at}（北京时间，UTC+8）**。"
        details = "[查看完整榜单与指标说明](docs/leaderboards.md)"
        aa_header = "| 排名 | 模型与推理设置 | 提供方 | Elo ↑ |"
        compass_header = "| 模型 | 平均名次 ↓ | 成功交付率 ↑ | 每题平均输出 token |"
    else:
        status = f"AA and Compass last synced **{synced_at} (Beijing time, UTC+8)**."
        details = "[Full rankings and metric definitions](docs/leaderboards.md)"
        aa_header = "| Rank | Model and settings | Provider | Elo ↑ |"
        compass_header = "| Model | Average rank ↓ | Execution success rate ↑ | Mean output tokens per task |"

    block = [
        rapidata_block(chinese=chinese), "",
        f"{status} {details}", "",
        "**Code2Video-AA**", "", aa_header, "|---:|---|---|---:|", *aa[:5], "",
        "**Code2Video-Compass · Overall**", "", compass_header, "|---|---:|---:|---:|", *compass[:5],
    ]
    prefix, remainder = original.split(start)
    _, suffix = remainder.split(end)
    return prefix + start + "\n\n" + "\n".join(block) + "\n\n" + end + suffix


def main():
    args = argparse.ArgumentParser(description=__doc__)
    args.add_argument("aa_html", type=Path)
    args.add_argument("compass_js", type=Path)
    files = args.parse_args()
    aa = aa_rows(files.aa_html.read_text(encoding="utf-8"))
    compass = compass_rows(files.compass_js.read_text(encoding="utf-8"))
    synced_at = datetime.now(ZoneInfo("Asia/Shanghai")).strftime("%Y-%m-%d %H:%M:%S")
    lines = [
        "# 代码视频模型能力榜单 · Code-to-video leaderboards", "",
        f"AA 和 Compass 最近同步于 **{synced_at}（北京时间，UTC+8）**。每天北京时间 08:17 计划核对这两份官方榜单。"
        "[最近同步记录](https://github.com/orange90/awesome-code2video/actions/workflows/update-leaderboards.yml) · "
        "[评测方法、历史费用与 token 快照](benchmarks.zh-CN.md)", "",
        rapidata_block(chinese=True, details=True), "",
        "## Code2Video-AA", "",
        f"产品与品牌短片生成，共 {len(aa)} 个模型设置。按官方 Elo 从高到低排列，保留原站的不确定度。"
        "[Artificial Analysis 原榜](https://artificialanalysis.ai/evaluations/code2video-aa)", "",
        "| 排名 | 模型与推理设置 | 提供方 | Elo ↑ |", "|---:|---|---|---:|", *aa, "",
        "## Code2Video-Compass", "",
        f"文字、图片和视频参考生成视频代码，共 {len(compass)} 个模型，取官方 Overall 表。"
        "平均名次越低越好。ES 是成功交付可播放视频的比例，TC 是每道尝试任务的平均输出 token（含推理）。"
        "[项目榜单](https://code2video-compass.github.io/#leaderboard) · "
        "[官方数据](https://code2video-compass.github.io/benchmark-data.js)", "",
        "| 模型 | 平均名次 ↓ | ES ↑ | TC |", "|---|---:|---:|---:|", *compass, "",
    ]
    outputs = {PAGE: "\n".join(lines)}
    for filename, chinese in [("README.md", False), ("README.zh-CN.md", True)]:
        path = ROOT / filename
        outputs[path] = homepage_preview(path, aa, compass, synced_at, chinese)
    for path, content in outputs.items():
        temporary = path.with_suffix(".md.tmp")
        temporary.write_text(content, encoding="utf-8")
        temporary.replace(path)
    print(f"Verified {len(aa)} AA rows and {len(compass)} Compass rows.")


if __name__ == "__main__":
    main()
