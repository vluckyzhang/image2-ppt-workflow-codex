# Image2 PPT Workflow Codex

面向 Codex 的原创中文 Skill 工作流：基于报告、论文、文献、文本等资料，先分析与规划，再使用 Codex 内置 `$imagegen` 生成每页 PPT 图片，最后用本地脚本按顺序居中排版为 `.pptx` 文件。

[![Version](https://img.shields.io/badge/version-0.1.0-blue.svg)](CHANGELOG.md)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Codex Skill](https://img.shields.io/badge/Codex-Skill-green.svg)](#)
[![Language](https://img.shields.io/badge/language-%E4%B8%AD%E6%96%87-red.svg)](#)

快速安装 · 核心能力 · 使用示例 · 联系与交流

---

## 项目简介

`image2-ppt-workflow-codex` 是一个面向 Codex 的“图片版 PPT”制作工作流 Skill，适用于学术汇报、课程汇报、竞赛路演、研究报告、项目启动会、文献综述等场景。

本项目为 **vluckyzhang 原创项目**，不是从其他项目 fork 或改编而来。README 结构参考了 [`vluckyzhang/cnki-skills-codex`](https://github.com/vluckyzhang/cnki-skills-codex) 的开源呈现方式，但项目设计、工作流规则、脚本和 Skill 内容均围绕图片版 PPT 制作场景独立编写。

## 核心能力

| 能力 | 说明 |
| --- | --- |
| 资料分析 | 对报告、论文、文献或文本进行结构化分析，提炼主题、章节、观点和图示化重点 |
| 计划确认 | 先向用户确认页数、比例、配色、风格、字体、封面、目录、致谢页等制作要求 |
| 页面规划 | 生成页面规划、批次计划、`slide_specs.json` 和 `build_state.json` |
| 图片生成 | 使用 Codex 内置 `$imagegen` 分批生成每页 PPT 图片，不调用 OpenAI API |
| 批次续跑 | 超过 10 页时按批次生成，读取状态文件继续制作，不重复已完成页面 |
| 质量检查 | 每批生成后检查图片序号、页面完整性、文字可读性、比例和风格一致性 |
| PPTX 组装 | 用本地脚本将图片按文件名顺序居中排版到 `.pptx` |

## 版本

当前发布版本：`0.1.0`

更新记录见 [CHANGELOG.md](CHANGELOG.md)。

## 快速安装

### 1. 安装依赖

本项目脚本只负责本地文件处理和 PPTX 组装，不调用图像 API。

```bash
pip install -r requirements.txt
```

### 2. 放置 Skill

将本仓库中的 `.agents/skills/image2-ppt-workflow/` 放到你的 Codex 项目根目录：

```text
your-project/
├─ .agents/
│  └─ skills/
│     └─ image2-ppt-workflow/
└─ ...
```

也可以放到全局 skills 目录，具体位置以你的 Codex 环境为准。

### 3. 初始化工作目录

```bash
python .agents/skills/image2-ppt-workflow/scripts/01_初始化项目结构.py
```

初始化后会创建：

```text
0-临时文件/
1-原始文件/
2-中间产物/
3-资料产出/
```

## 使用示例

在 Codex 中调用：

```text
请调用 $image2-ppt-workflow，基于我上传的资料制作图片版PPT。先分析资料并列计划，不要直接生成图片。
```

用户确认后开始制作：

```text
任务无误，开始制作。
请先生成页面规划、批次计划、slide_specs.json 和 build_state.json。
然后生成第1批图片。
如果总页数超过10页，只生成第1批，不要一次性生成全部。
```

继续下一批：

```text
继续生成下一批。
请读取 build_state.json 和 slide_specs.json，不要重做已完成页面。
```

图片完成后组装 PPTX：

```bash
python .agents/skills/image2-ppt-workflow/scripts/02_生成PPTX_图片居中排版.py --aspect-ratio 16:9
```

其他比例示例：

```bash
python .agents/skills/image2-ppt-workflow/scripts/02_生成PPTX_图片居中排版.py --aspect-ratio 16:8
```

## 工作流

```text
资料输入
↓
资料深度分析
↓
列计划问题
↓
任务摘要
↓
用户确认
↓
页面规划与页面规格
↓
批次规划与状态文件
↓
内置 $imagegen 分批生成图片
↓
每批质检与状态更新
↓
全部图片完成
↓
图片居中排版为 PPTX
↓
输出 PPTX + 图片 + 质检报告 + manifest
```

## 仓库结构

```text
.agents/
  skills/
    image2-ppt-workflow/
      SKILL.md
      README.md
      references/
      schemas/
      scripts/
      assets/
.github/
  ISSUE_TEMPLATE/
  PULL_REQUEST_TEMPLATE.md
docs/
素材/
  微信群聊二维码.png
AUTHORS.md
CHANGELOG.md
CODE_OF_CONDUCT.md
CONTRIBUTING.md
LICENSE
NOTICE
README.md
SECURITY.md
requirements.txt
```

## 前置要求

- Codex Desktop 或支持 Codex skills 的 Codex 环境。
- 可用的 Codex 内置 `$imagegen` 图片生成能力。
- Python 3.10 或更高版本。
- `python-pptx` 和 `Pillow`，用于本地 PPTX 组装和图片尺寸读取。

## 联系与交流

邮箱：vluckyzhang@163.com

![微信群聊二维码：2026 All in AI 交流学习](素材/微信群聊二维码.png)

微信群：2026 All in AI 交流学习。若二维码过期，可通过邮箱联系更新。

## 合规与限制

- 本项目不包含任何字体文件、商业模板、私有 API Key、账号 Cookie 或第三方版权素材。
- 请勿将受版权保护的字体文件、付费模板、机构 Logo、个人隐私资料、课程内部文件提交到公开仓库。
- 本项目不绕过任何平台、模型、软件或服务的权限限制。
- PPTX 组装逻辑只是把图片放入幻灯片页面，不会把图片中文字转成可编辑文本框。
- 图片中文字的准确性取决于 `$imagegen` 输出质量；长文本、复杂公式、参考文献页建议人工复核。

## 开源协议

本项目采用 [MIT License](LICENSE)。你可以自由使用、复制、修改、合并、发布、分发、再授权和销售本项目副本，但必须保留版权声明和许可声明。

## 贡献

欢迎提交 Issue 和 Pull Request。请先阅读 [CONTRIBUTING.md](CONTRIBUTING.md)。

## 安全问题

如果发现安全问题或隐私泄露风险，请参考 [SECURITY.md](SECURITY.md)。
