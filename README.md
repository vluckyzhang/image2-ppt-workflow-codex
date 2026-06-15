# Image2 PPT Workflow Skill

> 一个面向 Codex 的中文工作流 Skill：基于用户提供的报告、论文、文献、文本等资料，先进行深度分析与页面规划，再使用 Codex 内置 `$imagegen` 分批生成 PPT 图片，最后将图片按顺序居中排版为 `.pptx` 文件。

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Skill Language](https://img.shields.io/badge/language-Chinese-blue.svg)](#)
[![Codex Skill](https://img.shields.io/badge/Codex-Skill-green.svg)](#)

## 项目定位

本项目不是普通提示词集合，而是一个面向 Codex 的“图片版 PPT 生成工作流 Skill”。它适用于：

- 学术汇报 PPT
- 课程汇报 PPT
- 竞赛路演 PPT
- 研究报告 PPT
- 项目启动会 PPT
- 文献综述类 PPT
- 需要先生成每页图片、再组装为 PPTX 的场景

## 核心特性

1. **不使用 OpenAI API**：图片生成阶段只使用 Codex 内置 `$imagegen` 能力。
2. **先分析后制作**：先深度分析用户资料，再列计划、生成页面规划。
3. **交互式确认**：在用户确认“任务无误，开始制作”前，不生成图片。
4. **适配长 PPT**：超过 10 页时每批固定生成 10 张图片，最后不足 10 页按剩余页数生成，并通过状态文件续跑。
5. **自动组装 PPTX**：本地脚本将生成图片按顺序居中排版为 `.pptx`。
6. **中文优先**：整个 Skill、模板、提示词和工作流均采用中文。

## 推荐目录位置

将本仓库中的 `.agents/skills/image2-ppt-workflow/` 放到你的 Codex 项目根目录：

```text
your-project/
├─ .agents/
│  └─ skills/
│     └─ image2-ppt-workflow/
└─ ...
```

## 快速开始

### 1. 安装依赖

本项目的脚本只负责本地文件处理和 PPTX 组装，不调用图像 API。

```bash
pip install -r requirements.txt
```

### 2. 初始化项目结构

```bash
python .agents/skills/image2-ppt-workflow/scripts/01_初始化项目结构.py
```

### 3. 在 Codex 中调用 Skill

在开始前，先把报告、论文、文献、讲稿、需求说明或其他资料上传到 Codex，或放入项目的 `1-原始文件/` 目录。然后在 Codex 中明确调用本 Skill：

```text
请调用 $image2-ppt-workflow，基于我上传的资料制作图片版PPT。先分析资料并列计划，不要直接生成图片。
```

本 Skill 的默认工作方式是“先分析、再确认、后制作”。第一次调用时不要直接要求生成图片，建议让 Codex 先完成以下事情：

1. 整理用户提供的资料来源和制作目标；
2. 生成资料深度分析，提炼主题、研究对象、核心问题、章节结构和可视化重点；
3. 判断哪些内容适合图示化表达，哪些长文本、公式或参考文献需要人工复核；
4. 列出制作计划问题，确认页数、图片比例、配色、风格、字体、封面、目录、章节页、致谢页和是否生成 PPTX；
5. 根据用户回答生成任务摘要，等待用户确认。

资料分析阶段会优先产出或更新：

```text
2-中间产物/A-资料分析/01_资料深度分析.md
2-中间产物/A-资料分析/02_核心观点提炼.md
```

如果你已经有明确要求，可以在首次调用时一并说明。例如：

```text
请调用 $image2-ppt-workflow，基于我上传的论文制作一份 12 页图片版PPT。
要求：16:9，学术简约风，浅色背景，中文宋体，英文 Times New Roman。
请先分析资料、提炼页面结构并列出制作计划问题，不要直接生成图片。
```

Codex 给出制作计划问题后，可以按下面格式回复：

```text
页数：12页
比例：16:9
风格：学术简约风
配色：浅色背景，蓝灰主色
字体：中文宋体，英文 Times New Roman
封面：需要，标题从资料中提炼
目录：需要
章节过渡页：需要
致谢页：需要
最终生成 PPTX：需要
```

当 Codex 生成任务摘要后，需要你明确确认。只有确认后，Skill 才会进入页面规划、批次规划和 `$imagegen` 图片生成阶段：

```text
任务无误，开始制作。
```

如果任务摘要有问题，不要回复确认语，直接补充修改要求，例如：

```text
请把总页数改为 10 页，不要致谢页，风格改为科技风，其他要求不变。
```

### 4. 更新 Skill

在 Codex 中输入：

```text
$image2-ppt-workflow update
```

Skill 会从 GitHub 获取最新版并安装到当前 Skill 目录。也可以手动运行：

```bash
python .agents/skills/image2-ppt-workflow/scripts/00_更新并安装Skill.py
```

安装到 Codex 全局 skills 目录：

```bash
python .agents/skills/image2-ppt-workflow/scripts/00_更新并安装Skill.py --scope codex
```

### 5. 用户确认后开始生成

```text
任务无误，开始制作。
请先生成页面规划、批次计划、slide_specs.json 和 build_state.json。
然后生成第1批图片。
如果总页数超过10页，第1批固定生成第1–10页共10张图片，不要一次性生成全部。
如果总页数不足10页，或最后一批剩余不足10页，则按实际剩余页数生成。
```

### 6. 继续下一批

```text
继续生成下一批。
请读取 build_state.json 和 slide_specs.json，不要重做已完成页面。
```

### 7. 图片完成后组装 PPTX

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
页面规划
↓
批次规划
↓
内置 $imagegen 分批生成图片
↓
每批质检
↓
全部图片完成
↓
图片居中排版为 PPTX
↓
输出 PPTX + 图片 + manifest
```

## 文件结构

```text
.
├─ .agents/
│  └─ skills/
│     └─ image2-ppt-workflow/
│        ├─ SKILL.md
│        ├─ README.md
│        ├─ references/
│        ├─ schemas/
│        ├─ scripts/
│        │  └─ 00_更新并安装Skill.py
│        └─ assets/
├─ .github/
│  ├─ ISSUE_TEMPLATE/
│  └─ PULL_REQUEST_TEMPLATE.md
├─ docs/
├─ 素材/
│  └─ 微信群聊二维码.png
├─ AUTHORS.md
├─ CHANGELOG.md
├─ CODE_OF_CONDUCT.md
├─ CONTRIBUTING.md
├─ LICENSE
├─ NOTICE
├─ README.md
├─ SECURITY.md
└─ requirements.txt
```

## 作者与交流

- 作者 / 维护者：vluckyzhang
- 邮箱：<vluckyzhang@163.com>
- 开源协议：MIT License
- 年份：2026

<p align="center">
  <img src="./素材/微信群聊二维码.png" alt="微信群聊二维码：2026 All in AI 交流学习" width="320">
</p>

<p align="center">微信群：2026 All in AI 交流学习。若二维码过期，可通过邮箱联系更新。</p>

## 开源协议

本项目采用 [MIT License](LICENSE)。你可以自由使用、复制、修改、合并、发布、分发、再授权和销售本项目副本，但必须保留版权声明和许可声明。

## 重要说明

- 本项目不包含任何字体文件、商业模板、私有 API Key 或第三方版权素材。
- 请勿将受版权保护的字体文件、付费模板、机构 Logo、个人隐私资料、课程内部文件直接提交到公开仓库。
- 本项目的 PPTX 组装逻辑只是把图片放入幻灯片页面，不会把图片中文字转成可编辑文本框。
- 图片中文字的准确性取决于 `$imagegen` 输出质量，长文本、复杂公式、参考文献页建议人工复核。

## 贡献

欢迎提交 Issue 和 Pull Request。请先阅读 [CONTRIBUTING.md](CONTRIBUTING.md)。

## 安全问题

如果发现安全问题或隐私泄露风险，请参考 [SECURITY.md](SECURITY.md)。
