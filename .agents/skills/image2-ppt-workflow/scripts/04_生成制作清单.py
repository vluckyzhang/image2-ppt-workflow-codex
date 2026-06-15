# SPDX-License-Identifier: MIT
# Copyright (c) 2026 vluckyzhang

# -*- coding: utf-8 -*-
"""
生成图片版 PPT 项目的交付清单 manifest.md。

用法：
python .agents/skills/image2-ppt-workflow/scripts/04_生成制作清单.py
"""

from __future__ import annotations

from datetime import datetime
from pathlib import Path


def main() -> None:
    root = Path.cwd()
    image_dir = root / "3-资料产出/A-PPT图片"
    pptx_dir = root / "3-资料产出/B-PPT文件"
    manifest_path = root / "3-资料产出/D-交付清单/manifest.md"
    manifest_path.parent.mkdir(parents=True, exist_ok=True)

    images = sorted(list(image_dir.glob("*.png")) + list(image_dir.glob("*.jpg")) + list(image_dir.glob("*.jpeg")))
    pptx_files = sorted(pptx_dir.glob("*.pptx"))

    lines = []
    lines.append("# 图片版 PPT 交付清单")
    lines.append("")
    lines.append(f"生成时间：{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    lines.append("")
    lines.append("## 一、PPT 图片")
    lines.append("")
    if images:
        for img in images:
            lines.append(f"- `{img.as_posix()}`")
    else:
        lines.append("- 未找到图片文件。")

    lines.append("")
    lines.append("## 二、PPTX 文件")
    lines.append("")
    if pptx_files:
        for pptx in pptx_files:
            lines.append(f"- `{pptx.as_posix()}`")
    else:
        lines.append("- 未找到 PPTX 文件。")

    lines.append("")
    lines.append("## 三、中间产物")
    lines.append("")
    candidates = [
        "2-中间产物/A-资料分析/01_资料深度分析.md",
        "2-中间产物/A-资料分析/02_核心观点提炼.md",
        "2-中间产物/B-制作计划/02_任务摘要.md",
        "2-中间产物/B-制作计划/03_页面规划.md",
        "2-中间产物/B-制作计划/04_批次计划.md",
        "2-中间产物/C-页面规格/slide_specs.json",
        "2-中间产物/E-状态记录/build_state.json",
        "2-中间产物/E-状态记录/qa_report.md",
    ]
    for rel in candidates:
        path = root / rel
        mark = "存在" if path.exists() else "缺失"
        lines.append(f"- `{rel}`：{mark}")

    manifest_path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"已生成交付清单：{manifest_path}")


if __name__ == "__main__":
    main()
