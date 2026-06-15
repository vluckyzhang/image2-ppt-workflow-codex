# image2-ppt-workflow

这是一个中文 Codex Skill，用于基于报告、论文、文献、文本资料制作“图片版 PPT”。

## 特点

- 不使用 OpenAI API；
- 使用 Codex 内置 `$imagegen` 生成图片；
- 支持超过 10 页时每批固定生成 10 张图片，并通过状态文件续跑；
- 支持将图片按顺序居中排版为 PPTX；
- 全流程中文；
- 强制先分析资料、再列计划、再生成任务摘要、用户确认后再制作。

## 安装位置

将整个 `image2-ppt-workflow` 文件夹放到：

```text
.agents/skills/image2-ppt-workflow/
```

或全局目录：

```text
~/.agents/skills/image2-ppt-workflow/
```

## 推荐调用

```text
请调用 $image2-ppt-workflow，基于我上传的资料制作图片版PPT。先分析资料并列计划，不要直接生成图片。
```

## 更新 Skill

在 Codex 中输入：

```text
$image2-ppt-workflow update
```

Skill 会从 GitHub 获取最新版并安装到当前 Skill 目录。

也可以手动运行：

```bash
python .agents/skills/image2-ppt-workflow/scripts/00_更新并安装Skill.py
```

安装到 Codex 全局 skills 目录：

```bash
python .agents/skills/image2-ppt-workflow/scripts/00_更新并安装Skill.py --scope codex
```

## 本地依赖

仅 PPTX 组装脚本需要：

```bash
pip install python-pptx pillow
```

图片生成本身不需要 API Key，因为它依赖 Codex 内置 `$imagegen`。


## 作者与协议

- 作者 / 维护者：vluckyzhang
- 邮箱：vluckyzhang@163.com
- 开源协议：MIT License
- SPDX-License-Identifier: MIT

本 Skill 不包含任何商业字体、私有文档、API Key 或第三方版权素材。
