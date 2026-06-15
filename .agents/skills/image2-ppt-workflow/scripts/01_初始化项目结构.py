# SPDX-License-Identifier: MIT
# Copyright (c) 2026 vluckyzhang

# -*- coding: utf-8 -*-
"""
初始化图片版 PPT 项目目录。

用法：
python .agents/skills/image2-ppt-workflow/scripts/01_初始化项目结构.py
"""

from pathlib import Path

DIRS = [
    "0-临时文件/A-代码",
    "0-临时文件/B-数据",
    "0-临时文件/C-图表",
    "0-临时文件/D-文档",
    "1-原始文件/A-报告文档",
    "1-原始文件/B-文献资料",
    "1-原始文件/C-图片素材",
    "1-原始文件/D-字体文件",
    "2-中间产物/A-资料分析",
    "2-中间产物/B-制作计划",
    "2-中间产物/C-页面规格",
    "2-中间产物/D-图片提示词",
    "2-中间产物/E-状态记录",
    "2-中间产物/F-日志",
    "3-资料产出/A-PPT图片",
    "3-资料产出/B-PPT文件",
    "3-资料产出/C-讲稿",
    "3-资料产出/D-交付清单",
]

PLACEHOLDERS = {
    "2-中间产物/A-资料分析/01_资料深度分析.md": "# 资料深度分析\n\n",
    "2-中间产物/A-资料分析/02_核心观点提炼.md": "# 核心观点提炼\n\n",
    "2-中间产物/B-制作计划/01_用户需求记录.md": "# 用户需求记录\n\n",
    "2-中间产物/B-制作计划/02_任务摘要.md": "# 任务摘要\n\n",
    "2-中间产物/B-制作计划/03_页面规划.md": "# 页面规划\n\n",
    "2-中间产物/B-制作计划/04_批次计划.md": "# 批次计划\n\n",
    "2-中间产物/C-页面规格/slide_specs.json": "{\n  \"deck\": {},\n  \"slides\": []\n}\n",
    "2-中间产物/C-页面规格/slide_specs.md": "# 页面规格说明\n\n",
    "2-中间产物/E-状态记录/build_state.json": "{\n  \"project_name\": \"图片版PPT制作项目\",\n  \"completed_pages\": [],\n  \"failed_pages\": []\n}\n",
    "2-中间产物/E-状态记录/qa_report.md": "# QA Report\n\n",
    "2-中间产物/F-日志/运行记录.md": "# 运行记录\n\n",
    "3-资料产出/D-交付清单/manifest.md": "# 交付清单\n\n",
}


def main() -> None:
    root = Path.cwd()
    for rel in DIRS:
        path = root / rel
        path.mkdir(parents=True, exist_ok=True)
        gitkeep = path / ".gitkeep"
        if not gitkeep.exists():
            gitkeep.write_text("", encoding="utf-8")

    for rel, content in PLACEHOLDERS.items():
        path = root / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        if not path.exists():
            path.write_text(content, encoding="utf-8")

    print("项目目录初始化完成。")
    print(f"项目根目录：{root}")


if __name__ == "__main__":
    main()
