# SPDX-License-Identifier: MIT
# Copyright (c) 2026 vluckyzhang

# -*- coding: utf-8 -*-
"""
检查 PPT 图片文件名序号是否连续。

用法：
python .agents/skills/image2-ppt-workflow/scripts/03_检查图片序号完整性.py --total-pages 30
"""

from __future__ import annotations

import argparse
import re
from pathlib import Path


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="检查图片序号完整性。")
    parser.add_argument("--image-dir", default="3-资料产出/A-PPT图片", help="图片目录")
    parser.add_argument("--total-pages", type=int, default=None, help="总页数")
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    image_dir = Path.cwd() / args.image_dir
    images = sorted(list(image_dir.glob("*.png")) + list(image_dir.glob("*.jpg")) + list(image_dir.glob("*.jpeg")))

    pattern = re.compile(r"^(\d{3})[_-].+\.(png|jpg|jpeg)$", re.IGNORECASE)
    found = {}
    bad_names = []

    for path in images:
        m = pattern.match(path.name)
        if not m:
            bad_names.append(path.name)
            continue
        no = int(m.group(1))
        found.setdefault(no, []).append(path.name)

    max_page = args.total_pages or (max(found.keys()) if found else 0)
    missing = [i for i in range(1, max_page + 1) if i not in found]
    duplicates = {k: v for k, v in found.items() if len(v) > 1}

    print("# 图片序号检查结果")
    print(f"图片目录：{image_dir}")
    print(f"识别图片数：{len(found)}")
    print(f"检查总页数：{max_page}")

    if missing:
        print(f"缺失页：{missing}")
    else:
        print("缺失页：无")

    if duplicates:
        print("重复页：")
        for no, names in duplicates.items():
            print(f"  {no:03d}: {names}")
    else:
        print("重复页：无")

    if bad_names:
        print("命名不规范文件：")
        for name in bad_names:
            print(f"  {name}")
    else:
        print("命名不规范文件：无")


if __name__ == "__main__":
    main()
