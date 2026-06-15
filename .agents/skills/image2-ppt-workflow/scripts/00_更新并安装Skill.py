# SPDX-License-Identifier: MIT
# Copyright (c) 2026 vluckyzhang

# -*- coding: utf-8 -*-
"""
从 GitHub 获取最新版 image2-ppt-workflow Skill 并安装。

典型用法：
python .agents/skills/image2-ppt-workflow/scripts/00_更新并安装Skill.py
python .agents/skills/image2-ppt-workflow/scripts/00_更新并安装Skill.py --scope codex
python .agents/skills/image2-ppt-workflow/scripts/00_更新并安装Skill.py --target "D:/path/to/image2-ppt-workflow"
"""

from __future__ import annotations

import argparse
import os
import shutil
import sys
import tempfile
import urllib.request
import zipfile
from datetime import datetime
from pathlib import Path


SKILL_NAME = "image2-ppt-workflow"
DEFAULT_REF = "main"
ARCHIVE_URL_TEMPLATE = (
    "https://github.com/vluckyzhang/image2-ppt-workflow-codex/archive/refs/heads/{ref}.zip"
)
SOURCE_SKILL_REL = Path(".agents") / "skills" / SKILL_NAME


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="从 GitHub 更新并安装 image2-ppt-workflow Skill。")
    parser.add_argument("--ref", default=DEFAULT_REF, help="GitHub 分支或引用名，默认 main。")
    parser.add_argument(
        "--archive-url",
        default=None,
        help="自定义 GitHub zip 压缩包 URL；不提供时使用官方仓库 main 分支。",
    )
    parser.add_argument(
        "--scope",
        choices=["current", "project", "codex", "agents"],
        default="current",
        help="安装目标：current=当前脚本所在 Skill；project=当前项目 .agents；codex=~/.codex；agents=~/.agents。",
    )
    parser.add_argument("--target", default=None, help="自定义安装目标目录，优先级高于 --scope。")
    parser.add_argument("--timeout", type=int, default=120, help="下载超时时间，单位秒。")
    parser.add_argument("--dry-run", action="store_true", help="只显示将执行的操作，不改动文件。")
    parser.add_argument(
        "--no-preserve-assets",
        action="store_true",
        help="默认会保留旧 Skill assets/ 下用户新增的素材；使用本参数可关闭保留。",
    )
    return parser.parse_args()


def current_skill_dir() -> Path:
    return Path(__file__).resolve().parent.parent


def codex_skills_dir() -> Path:
    codex_home = os.environ.get("CODEX_HOME")
    if codex_home:
        return Path(codex_home).expanduser() / "skills"
    return Path.home() / ".codex" / "skills"


def resolve_target(args: argparse.Namespace) -> Path:
    if args.target:
        return Path(args.target).expanduser().resolve()

    if args.scope == "current":
        return current_skill_dir()
    if args.scope == "project":
        return (Path.cwd() / ".agents" / "skills" / SKILL_NAME).resolve()
    if args.scope == "codex":
        return (codex_skills_dir() / SKILL_NAME).resolve()
    if args.scope == "agents":
        return (Path.home() / ".agents" / "skills" / SKILL_NAME).resolve()

    raise ValueError(f"未知安装范围：{args.scope}")


def archive_url(args: argparse.Namespace) -> str:
    if args.archive_url:
        return args.archive_url
    return ARCHIVE_URL_TEMPLATE.format(ref=args.ref)


def download_archive(url: str, output_path: Path, timeout: int) -> None:
    request = urllib.request.Request(
        url,
        headers={
            "User-Agent": "image2-ppt-workflow-updater",
            "Accept": "application/zip,application/octet-stream,*/*",
        },
    )
    with urllib.request.urlopen(request, timeout=timeout) as response:
        with output_path.open("wb") as f:
            shutil.copyfileobj(response, f)


def extract_skill_dir(archive_path: Path, extract_root: Path) -> Path:
    with zipfile.ZipFile(archive_path) as zf:
        zf.extractall(extract_root)

    for candidate in extract_root.iterdir():
        source = candidate / SOURCE_SKILL_REL
        if source.exists() and (source / "SKILL.md").exists():
            validate_source_skill(source)
            return source

    raise FileNotFoundError("压缩包中未找到 .agents/skills/image2-ppt-workflow/SKILL.md。")


def validate_source_skill(source: Path) -> None:
    required = [
        source / "SKILL.md",
        source / "scripts",
        source / "references",
        source / "schemas",
    ]
    missing = [p for p in required if not p.exists()]
    if missing:
        names = ", ".join(str(p.relative_to(source)) for p in missing)
        raise FileNotFoundError(f"GitHub 版本缺少必要文件或目录：{names}")


def asset_files(root: Path) -> list[Path]:
    assets = root / "assets"
    if not assets.exists():
        return []
    return [
        path.relative_to(root)
        for path in assets.rglob("*")
        if path.is_file() and path.name != ".gitkeep"
    ]


def restore_preserved_assets(backup: Path, target: Path) -> tuple[int, int]:
    copied = 0
    skipped = 0
    for rel in asset_files(backup):
        src = backup / rel
        dst = target / rel
        if dst.exists():
            skipped += 1
            continue
        dst.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(src, dst)
        copied += 1
    return copied, skipped


def install_skill(source: Path, target: Path, preserve_assets: bool, dry_run: bool) -> Path | None:
    backup: Path | None = None
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

    if dry_run:
        print("dry-run：不会改动本地文件。")
        print(f"将从：{source}")
        print(f"安装到：{target}")
        if target.exists():
            print("目标目录已存在，正式运行时会先创建备份再替换。")
        if preserve_assets:
            print("正式运行时会保留旧 assets/ 下用户新增且新版中不存在的素材。")
        return None

    target.parent.mkdir(parents=True, exist_ok=True)

    if target.exists():
        backup = target.parent / f".{SKILL_NAME}_backup_{timestamp}"
        shutil.move(str(target), str(backup))

    try:
        shutil.copytree(source, target)
        if backup and preserve_assets:
            copied, skipped = restore_preserved_assets(backup, target)
            print(f"已保留旧 assets/ 用户素材：复制 {copied} 个，跳过 {skipped} 个。")
    except Exception:
        if target.exists():
            shutil.rmtree(target)
        if backup and backup.exists():
            shutil.move(str(backup), str(target))
        raise

    return backup


def main() -> int:
    args = parse_args()
    target = resolve_target(args)
    url = archive_url(args)

    print("开始更新 image2-ppt-workflow Skill。")
    print(f"GitHub 压缩包：{url}")
    print(f"安装目标：{target}")

    with tempfile.TemporaryDirectory(prefix="image2_ppt_update_") as tmp:
        tmp_dir = Path(tmp)
        archive_path = tmp_dir / "source.zip"
        extract_root = tmp_dir / "extract"
        extract_root.mkdir(parents=True, exist_ok=True)

        print("正在下载最新版 Skill...")
        download_archive(url, archive_path, args.timeout)
        print("正在解压并校验 Skill...")
        source = extract_skill_dir(archive_path, extract_root)

        backup = install_skill(
            source=source,
            target=target,
            preserve_assets=not args.no_preserve_assets,
            dry_run=args.dry_run,
        )

    if args.dry_run:
        print("dry-run 完成。")
    else:
        print("更新安装完成。")
        if backup:
            print(f"旧版本备份目录：{backup}")
        print("请重启或刷新 Codex 会话，让新版 Skill 进入可发现列表。")

    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except Exception as exc:
        print(f"更新失败：{exc}", file=sys.stderr)
        raise SystemExit(1)
