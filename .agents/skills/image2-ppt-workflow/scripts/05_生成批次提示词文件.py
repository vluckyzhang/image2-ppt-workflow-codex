# SPDX-License-Identifier: MIT
# Copyright (c) 2026 vluckyzhang

# -*- coding: utf-8 -*-
"""
根据 slide_specs.json 和 build_state.json 生成当前批次的 $imagegen 提示词文件。

注意：本脚本不调用 API，也不生成图片；它只把每页提示词整理成 Markdown，方便 Codex 在对话中逐页调用内置 $imagegen。

用法：
python .agents/skills/image2-ppt-workflow/scripts/05_生成批次提示词文件.py --batch 1
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="生成批次提示词文件。")
    parser.add_argument("--slide-specs", default="2-中间产物/C-页面规格/slide_specs.json")
    parser.add_argument("--build-state", default="2-中间产物/E-状态记录/build_state.json")
    parser.add_argument("--batch", type=int, default=None, help="批次编号。不提供则读取 build_state.current_batch")
    parser.add_argument("--output-dir", default="2-中间产物/D-图片提示词")
    return parser.parse_args()


def load_json(path: Path) -> dict[str, Any]:
    if not path.exists():
        raise FileNotFoundError(f"文件不存在：{path}")
    return json.loads(path.read_text(encoding="utf-8"))


def infer_total_pages(slide_specs: dict[str, Any]) -> int:
    deck = slide_specs.get("deck", {})
    total_pages = deck.get("total_pages")
    if total_pages:
        return int(total_pages)

    slides = slide_specs.get("slides", [])
    if not slides:
        raise ValueError("slide_specs.json 中缺少 deck.total_pages，且 slides 为空，无法校验批次。")
    return max(int(s.get("page_no", 0)) for s in slides)


def validate_batch_plan(build_state: dict[str, Any], total_pages: int) -> None:
    batch_plan = build_state.get("batch_plan", [])
    if not batch_plan:
        return

    expected_batches = (total_pages + 9) // 10
    if len(batch_plan) != expected_batches:
        raise ValueError(f"批次数量不符合固定 10 页规则：应为 {expected_batches} 批，实际为 {len(batch_plan)} 批。")

    for index, batch in enumerate(batch_plan):
        batch_no = int(batch.get("batch", index + 1))
        pages = [int(p) for p in batch.get("pages", [])]
        start = index * 10 + 1
        end = min(start + 9, total_pages)
        expected_pages = list(range(start, end + 1))

        if batch_no != index + 1:
            raise ValueError(f"批次编号不连续：应为 {index + 1}，实际为 {batch_no}。")
        if pages != expected_pages:
            raise ValueError(f"第 {batch_no} 批页码不符合固定 10 页规则：应为 {expected_pages}，实际为 {pages}。")


def main() -> None:
    args = parse_args()
    root = Path.cwd()
    slide_specs = load_json(root / args.slide_specs)
    build_state = load_json(root / args.build_state)
    total_pages = infer_total_pages(slide_specs)
    validate_batch_plan(build_state, total_pages)

    batch_no = args.batch or int(build_state.get("current_batch", 1))
    batch = next((b for b in build_state.get("batch_plan", []) if int(b.get("batch")) == batch_no), None)
    if not batch:
        raise ValueError(f"未找到批次：{batch_no}")

    pages = set(int(p) for p in batch.get("pages", []))
    slides = [s for s in slide_specs.get("slides", []) if int(s.get("page_no")) in pages]
    slides = sorted(slides, key=lambda s: int(s.get("page_no")))

    deck = slide_specs.get("deck", {})
    output_dir = root / args.output_dir
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / f"batch_{batch_no:02d}_prompts.md"

    lines = []
    lines.append(f"# Batch {batch_no:02d} 图片生成提示词")
    lines.append("")
    lines.append("说明：以下提示词用于在 Codex 对话中逐页调用内置 `$imagegen`。本文件不执行 API 调用。")
    lines.append("")

    for s in slides:
        page_no = int(s["page_no"])
        lines.append(f"## 第 {page_no:03d} 页：{s.get('title', '')}")
        lines.append("")
        lines.append("```text")
        lines.append(f"请使用 $imagegen 生成第 {page_no} 页 PPT 图片。")
        lines.append("")
        lines.append("页面信息：")
        lines.append(f"- 页码：{page_no}/{deck.get('total_pages', '')}")
        lines.append(f"- 页面类型：{s.get('slide_type', '')}")
        lines.append(f"- 页面标题：{s.get('title', '')}")
        lines.append(f"- 核心观点：{s.get('core_message', '')}")
        lines.append(f"- 图片比例：{deck.get('aspect_ratio', '')}")
        lines.append(f"- 配色：{deck.get('color_theme', '')}")
        lines.append(f"- 风格：{deck.get('style', '')}")
        lines.append(f"- 中文字体：{deck.get('font_cn', '')}")
        lines.append(f"- 英文字体：{deck.get('font_en', '')}")
        lines.append("")
        lines.append("页面必须出现的文字：")
        required_text = s.get("required_text", [])
        if isinstance(required_text, list):
            for item in required_text:
                lines.append(f"- {item}")
        else:
            lines.append(str(required_text))
        lines.append("")
        lines.append("版式要求：")
        lines.append(s.get("layout_instruction", ""))
        lines.append("")
        lines.append("图示要求：")
        lines.append(s.get("visual_instruction", ""))
        lines.append("")
        lines.append("页眉页脚要求：")
        lines.append(s.get("header_footer_instruction", "保持统一页眉、页脚和页码位置。"))
        lines.append("")
        lines.append("补充提示词：")
        lines.append(s.get("image_prompt", ""))
        lines.append("")
        lines.append("负面约束：")
        lines.append(s.get("negative_prompt", "不要生成乱码，不要生成错误页码，不要生成无关水印，不要让文字溢出页面。"))
        lines.append("```")
        lines.append("")

    output_path.write_text("\n".join(lines), encoding="utf-8")
    print(f"已生成批次提示词文件：{output_path}")


if __name__ == "__main__":
    main()
