#!/usr/bin/env python3
"""Validate resource metadata and local Markdown references without network access."""

from __future__ import annotations

import datetime as dt
import hashlib
import json
from pathlib import Path
import re
import sys
from urllib.parse import unquote, urlsplit

from render_catalog import CATEGORIES, LAYERS, expected_outputs
from update_leaderboards import rapidata_block


ROOT = Path(__file__).resolve().parents[1]


def main() -> int:
    errors: list[str] = []
    catalog = json.loads((ROOT / "data/resources.json").read_text(encoding="utf-8"))
    reviewed = dt.date.fromisoformat(catalog["last_reviewed"])
    ids: set[str] = set()
    readmes = [(ROOT / name).read_text(encoding="utf-8") for name in ("README.md", "README.zh-CN.md")]
    for chinese, text in zip((False, True), readmes):
        if text.count(rapidata_block(chinese=chinese)) != 1:
            errors.append("Rapidata preview missing, duplicated or stale in a README")
    rankings = (ROOT / "docs/leaderboards.md").read_text(encoding="utf-8")
    if rankings.count(rapidata_block(chinese=True, details=True)) != 1:
        errors.append("Rapidata snapshot missing, duplicated or stale in docs/leaderboards.md")
    costs = (ROOT / 'docs/costs-and-tokens.md').read_text(encoding='utf-8')
    for item in catalog["resources"]:
        item_id = item.get("id", "")
        if not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", item_id) or item_id in ids:
            errors.append(f"Invalid or duplicate ID: {item_id}")
        ids.add(item_id)
        for key in ("name", "summary_en", "summary_zh"):
            if not isinstance(item.get(key), str) or not item[key].strip():
                errors.append(f"{item_id}: missing {key}")
        if item.get("category") not in CATEGORIES:
            errors.append(f"{item_id}: unknown category")
        if item.get("category") == "comparisons":
            if "layer" in item:
                errors.append(f"{item_id}: cost comparisons must stay outside the six layers")
        elif item.get("layer") not in LAYERS:
            errors.append(f"{item_id}: missing or unknown layer")
        year = item.get("year")
        if year is not None and (not isinstance(year, int) or not 1900 <= year <= reviewed.year):
            errors.append(f"{item_id}: invalid year {year}")
        if item.get("first_publication"):
            try:
                published = dt.date.fromisoformat(item["first_publication"])
                if published > reviewed or published.year != year:
                    errors.append(f"{item_id}: publication date inconsistent with review/year")
            except ValueError:
                errors.append(f"{item_id}: invalid publication date")
        links = item.get("links", {})
        if not links:
            errors.append(f"{item_id}: no primary links")
        for label, url in links.items():
            parsed = urlsplit(url)
            if parsed.scheme != "https" or not parsed.netloc or parsed.username or parsed.password:
                errors.append(f"{item_id}: invalid public HTTPS link {label}")
        note = item.get('selection')
        if not isinstance(note, dict) or any(not isinstance(note.get(key), str) or not note[key].strip()
                for key in ('evidence_en', 'evidence_zh', 'use_note_en', 'use_note_zh')):
            errors.append(f'{item_id}: incomplete bilingual selection note')
        if item.get('profile'):
            target = (ROOT / urlsplit(item['profile']).path).resolve()
            if not target.is_relative_to(ROOT) or not target.is_file():
                errors.append(f'{item_id}: missing local project profile')
        for text in ([costs] if item.get("category") == "comparisons" else readmes):
            if item.get("name", "") not in text:
                errors.append(f"{item_id}: absent from published catalog")

    local_count = 0
    for file in ROOT.rglob("*.md"):
        if ".git" in file.parts:
            continue
        source = file.read_text(encoding="utf-8")
        for match in re.finditer(r"!?\[[^\]]*\]\(([^\s)]+)\)", source):
            target = match.group(1).strip("<>")
            parsed = urlsplit(target)
            if parsed.scheme or not parsed.path:
                continue
            resolved = (file.parent / unquote(parsed.path)).resolve()
            if not resolved.is_relative_to(ROOT) or not resolved.exists():
                errors.append(f"{file.relative_to(ROOT)}: missing or non-portable reference {target}")
            local_count += 1
        if "/Users/" in source or "computer://" in source:
            errors.append(f"{file.relative_to(ROOT)}: local-only path in public documentation")
    media_count = 0
    media = json.loads((ROOT / 'data/media.json').read_text(encoding='utf-8'))
    for asset in media['assets']:
        media_count += 1
        if asset.get('resource_id') not in ids:
            errors.append(f"Media {asset.get('id')}: unknown resource")
        for field in ('file', 'license_file'):
            target = (ROOT / asset[field]).resolve()
            if not target.is_relative_to(ROOT) or not target.is_file():
                errors.append(f"Media {asset.get('id')}: missing {field}")
        image = (ROOT / asset['file']).resolve()
        if image.is_relative_to(ROOT) and image.is_file():
            digest = hashlib.sha256(image.read_bytes()).hexdigest()
            if digest != asset['sha256']:
                errors.append(f"Media {asset['id']}: source checksum changed")
        if not re.fullmatch(r'[0-9a-f]{40}', asset.get('upstream_commit', '')):
            errors.append(f"Media {asset.get('id')}: missing pinned source commit")
    if not errors:
        for path, expected in expected_outputs().items():
            if not path.is_file() or path.read_text(encoding='utf-8') != expected:
                errors.append(f'{path.name}: generated index is stale; run scripts/render_catalog.py')
    if errors:
        print("Validation failed:\n" + "\n".join(f"- {error}" for error in errors))
        return 1
    print(f"Validated {len(ids)} resources and {local_count} local Markdown references.")
    print(f'Verified {media_count} upstream media checksums and retained license files; generated indexes are current.')
    print("External availability and linked-project execution are outside this check.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
