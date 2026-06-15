# SPDX-License-Identifier: MIT
# Copyright (c) 2026 vluckyzhang

# -*- coding: utf-8 -*-
"""
将已生成的 PPT 图片按文件名顺序居中排版进 PPTX。

用法：
python .agents/skills/image2-ppt-workflow/scripts/02_生成PPTX_图片居中排版.py --aspect-ratio 16:9
python .agents/skills/image2-ppt-workflow/scripts/02_生成PPTX_图片居中排版.py --aspect-ratio 16:8
python .agents/skills/image2-ppt-workflow/scripts/02_生成PPTX_图片居中排版.py --width 13.333 --height 6.666

依赖：
pip install python-pptx pillow
"""

from __future__ import annotations

import argparse
from pathlib import Path
from typing import Tuple

from PIL import Image
from pptx import Presentation
from pptx.util import Inches

RATIO_SIZE = {
    "16:9": (13.333, 7.5),
    "16:8": (13.333, 6.666),
    "4:3": (10.0, 7.5),
    "5:3": (12.5, 7.5),
    "2:1": (14.0, 7.0),
    "a4-landscape": (11.69, 8.27),
    "a4-portrait": (8.27, 11.69),
}


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="将图片居中排版为 PPTX。")
    parser.add_argument("--image-dir", default="3-资料产出/A-PPT图片", help="图片目录")
    parser.add_argument("--output", default="3-资料产出/B-PPT文件/最终汇报PPT.pptx", help="输出 PPTX 路径")
    parser.add_argument("--aspect-ratio", default="16:9", help="比例：16:9、16:8、4:3、5:3、2:1、a4-landscape、a4-portrait")
    parser.add_argument("--width", type=float, default=None, help="自定义页面宽度，单位英寸")
    parser.add_argument("--height", type=float, default=None, help="自定义页面高度，单位英寸")
    return parser.parse_args()


def resolve_slide_size(args: argparse.Namespace) -> Tuple[float, float]:
    if args.width and args.height:
        return args.width, args.height
    if args.aspect_ratio not in RATIO_SIZE:
        allowed = ", ".join(RATIO_SIZE.keys())
        raise ValueError(f"未知比例：{args.aspect_ratio}。可选：{allowed}，或使用 --width --height 自定义。")
    return RATIO_SIZE[args.aspect_ratio]


def collect_images(image_dir: Path) -> list[Path]:
    exts = ["*.png", "*.jpg", "*.jpeg", "*.webp"]
    images: list[Path] = []
    for ext in exts:
        images.extend(image_dir.glob(ext))
    images = sorted(images, key=lambda p: p.name)
    if not images:
        raise FileNotFoundError(f"未找到图片：{image_dir}")
    return images


def add_centered_picture(slide, image_path: Path, slide_w_in: float, slide_h_in: float) -> None:
    with Image.open(image_path) as img:
        img_w, img_h = img.size
        img_ratio = img_w / img_h

    page_ratio = slide_w_in / slide_h_in

    if img_ratio > page_ratio:
        width = Inches(slide_w_in)
        height = width / img_ratio
        left = Inches(0)
        top = (Inches(slide_h_in) - height) / 2
    else:
        height = Inches(slide_h_in)
        width = height * img_ratio
        top = Inches(0)
        left = (Inches(slide_w_in) - width) / 2

    slide.shapes.add_picture(str(image_path), left, top, width=width, height=height)


def main() -> None:
    args = parse_args()
    root = Path.cwd()
    image_dir = root / args.image_dir
    output_path = root / args.output
    output_path.parent.mkdir(parents=True, exist_ok=True)

    slide_w_in, slide_h_in = resolve_slide_size(args)
    images = collect_images(image_dir)

    prs = Presentation()
    prs.slide_width = Inches(slide_w_in)
    prs.slide_height = Inches(slide_h_in)
    blank_layout = prs.slide_layouts[6]

    for image_path in images:
        slide = prs.slides.add_slide(blank_layout)
        add_centered_picture(slide, image_path, slide_w_in, slide_h_in)

    prs.save(output_path)
    print(f"已生成 PPTX：{output_path}")
    print(f"共插入图片：{len(images)} 张")


if __name__ == "__main__":
    main()
