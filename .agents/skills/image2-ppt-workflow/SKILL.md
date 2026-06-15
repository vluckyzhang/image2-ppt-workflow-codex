---
name: image2-ppt-workflow
description: 当用户要求基于报告、论文、文献、文本或资料制作“图片版PPT”“Image 2 PPT”“用内置imagegen生成PPT图片并组装为pptx”时使用；当用户输入“$image2-ppt-workflow update”或要求更新/安装最新版 image2-ppt-workflow Skill 时，也使用本 Skill 的更新脚本从 GitHub 获取最新版本并安装。本Skill不使用OpenAI API，只使用Codex内置$imagegen生成图片，并用本地脚本将图片按顺序居中排版为pptx。适用于学术汇报、课程汇报、竞赛路演、研究报告、项目启动会等。
---

# Image 2 图片版 PPT 中文工作流 Skill

## 版权与维护信息

- 作者 / 维护者：vluckyzhang
- 邮箱：vluckyzhang@163.com
- 开源协议：MIT License
- SPDX-License-Identifier: MIT

## Update 指令优先级

如果用户输入或明确要求：

```text
$image2-ppt-workflow update
```

必须优先执行更新流程，不进入 PPT 制作流程，不询问页数/风格，不调用 `$imagegen`。

更新步骤：

1. 定位当前 Skill 目录下的更新脚本：`scripts/00_更新并安装Skill.py`。
2. 运行：

```bash
python .agents/skills/image2-ppt-workflow/scripts/00_更新并安装Skill.py
```

3. 如果当前 Skill 是全局安装，按实际位置运行同名脚本；常见位置包括：

```text
$CODEX_HOME/skills/image2-ppt-workflow/scripts/00_更新并安装Skill.py
~/.codex/skills/image2-ppt-workflow/scripts/00_更新并安装Skill.py
~/.agents/skills/image2-ppt-workflow/scripts/00_更新并安装Skill.py
```

4. 默认更新当前脚本所在的 Skill 目录；如用户指定项目或全局安装位置，可使用：

```bash
python path/to/00_更新并安装Skill.py --scope project
python path/to/00_更新并安装Skill.py --scope codex
python path/to/00_更新并安装Skill.py --target "path/to/image2-ppt-workflow"
```

5. 更新完成后，提示用户重启或刷新 Codex 会话，让新版 Skill 进入可发现列表。

## 0. 适用边界

本 Skill 用于“先生成每页 PPT 图片，再把图片装入 PPTX”的工作流。

本 Skill 不调用 OpenAI API，不编写图像 API 请求脚本。图片生成阶段必须使用 Codex 内置 `$imagegen` 工具能力。脚本只负责文件结构初始化、图片序号检查、批次提示词文件生成、图片居中排版为 PPTX、生成交付清单等本地文件处理工作。

如果用户明确要求生成可编辑 PPT 文本框、图表和形状，本 Skill 不是最佳选择，应改用专门的 PPTX 编辑 Skill 或 python-pptx 工作流。

## 1. 总体流程

必须按以下顺序执行，不得跳步：

1. 接收并整理用户资料；
2. 对报告、文档、文献或文本做深度分析；
3. 向用户列出制作计划问题；
4. 根据用户回答生成任务摘要；
5. 等待用户确认“任务无误，开始制作”；
6. 生成页面规划、批次计划、`slide_specs.json`、`build_state.json`；
7. 使用 `$imagegen` 按批次生成图片；
8. 每批完成后进行质检并更新状态文件；
9. 超过 10 页时等待用户回复“继续生成下一批”；
10. 全部图片完成后，用本地脚本将图片按顺序居中排版为 PPTX；
11. 输出 PPTX、图片文件夹、质检报告和交付清单。

## 2. 工作目录

默认在当前项目根目录使用以下结构：

```text
0-临时文件/
1-原始文件/
2-中间产物/
3-资料产出/
```

如目录不存在，先运行：

```bash
python .agents/skills/image2-ppt-workflow/scripts/01_初始化项目结构.py
```

## 3. 阶段一：资料深度分析

用户上传或粘贴资料后，先分析资料，不直接生成图片。

必须生成或更新：

```text
2-中间产物/A-资料分析/01_资料深度分析.md
2-中间产物/A-资料分析/02_核心观点提炼.md
```

资料分析至少包括：

1. 资料主题；
2. 研究对象；
3. 核心问题；
4. 逻辑结构；
5. 关键概念与关键词；
6. 章节层级；
7. 可视化重点；
8. 适合图示化表达的内容；
9. 不适合放入图片的长文本；
10. 封面、目录、章节页、总结页、致谢页的候选内容；
11. 可能需要用户补充的信息。

## 4. 阶段二：列计划问题

资料分析完成后，必须向用户询问制作计划，不能直接进入生成。

问题清单参考：

```text
references/02_列计划问题清单.md
```

必须确认的项目包括：

1. 页数：固定页数、范围页数或由 Codex 建议；
2. 图片比例：默认 16:9；自定义页眉页脚推荐 16:8；其他比例由用户输入；
3. 配色：浅色系、深色系、根据内容自拟配色、用户自定义；
4. 风格：学术简约风、科技风、商务风、卡通风、政务风、根据内容自拟风格、用户自定义；
5. 字体：中文默认宋体，英文默认 Times New Roman；用户可指定字体名称或字体文件路径；
6. 是否制作封面；如制作，封面内容自动决定还是用户自行输入；
7. 是否制作目录；
8. 是否生成章节过渡页；
9. 是否生成致谢页；如生成，内容自动决定还是用户自定义；
10. 是否最终生成 PPTX，默认是。

## 5. 阶段三：任务摘要与确认

根据用户回答生成任务摘要，并保存到：

```text
2-中间产物/B-制作计划/02_任务摘要.md
```

任务摘要格式参考：

```text
references/03_任务摘要模板.md
```

任务摘要后必须询问：

```text
请核对以上任务摘要。
如果无误，请回复“任务无误，开始制作”。
如果需要修改，请直接补充修改要求，我会重新整理任务摘要。
```

用户未确认前，不得生成图片。

如果用户补充新要求，必须重新整理任务摘要并再次等待确认。

## 6. 阶段四：页面规划与页面规格

用户确认后，先生成页面规划，不立即调用 `$imagegen`。

必须生成：

```text
2-中间产物/B-制作计划/03_页面规划.md
2-中间产物/C-页面规格/slide_specs.json
2-中间产物/C-页面规格/slide_specs.md
```

每页必须包含：

1. 页码；
2. 页面类型；
3. 页面标题；
4. 核心观点；
5. 页面内容；
6. 必须出现在图片中的文字；
7. 版式说明；
8. 图示元素；
9. 页眉页脚要求；
10. 图片生成提示词；
11. 负面约束；
12. 与前后页面衔接关系。

页面规格 JSON 必须尽量符合：

```text
schemas/slide_specs.schema.json
```

## 7. 阶段五：批次规划与状态文件

若总页数不超过 10 页，可作为一个批次生成。

若总页数超过 10 页，必须分批：

- 每批建议 5–8 页；
- 单批最多不超过 10 页；
- 每批完成后更新 `build_state.json`；
- 除非质检失败或用户要求修改，不得重做已完成页面。

必须生成：

```text
2-中间产物/B-制作计划/04_批次计划.md
2-中间产物/E-状态记录/build_state.json
```

状态文件模板参考：

```text
schemas/build_state.template.json
```

## 8. 阶段六：调用内置 $imagegen 生成图片

图片生成必须显式使用 `$imagegen`。

生成每页图片时，提示词必须包含：

1. 页码与总页数；
2. 页面类型；
3. 页面标题；
4. 页面核心观点；
5. 图片比例；
6. 配色；
7. 风格；
8. 中文字体与英文字体；
9. 必须出现的文字；
10. 版式结构；
11. 图示元素；
12. 页眉页脚与页码位置；
13. 负面约束。

通用提示词模板参考：

```text
references/05_图片提示词模板.md
```

图片保存到：

```text
3-资料产出/A-PPT图片/
```

文件命名必须使用三位序号：

```text
001_封面.png
002_目录.png
003_研究背景.png
```

## 9. 阶段七：图片质检

每批图片完成后，必须质检。

质检报告保存到：

```text
2-中间产物/E-状态记录/qa_report.md
```

质检内容参考：

```text
references/07_质检清单.md
```

如果某页失败，只重生成失败页，不重做整批。

## 10. 阶段八：超过 10 页的续跑规则

当前批次完成后，如果仍有未完成页面，必须输出：

```text
第 X 批已完成，已生成第 A–B 页。
下一批为第 C–D 页。
请回复“继续生成下一批”，我将读取 build_state.json 并继续制作，不会重做已完成页面。
```

用户回复继续后：

1. 读取 `build_state.json`；
2. 读取 `slide_specs.json`；
3. 生成下一批图片；
4. 更新状态文件；
5. 继续质检；
6. 重复直到全部完成。

## 11. 阶段九：生成 PPTX

全部图片完成后，运行：

```bash
python .agents/skills/image2-ppt-workflow/scripts/02_生成PPTX_图片居中排版.py --aspect-ratio 16:9
```

如果是 16:8：

```bash
python .agents/skills/image2-ppt-workflow/scripts/02_生成PPTX_图片居中排版.py --aspect-ratio 16:8
```

PPTX 规则：

1. 每张图片对应一页；
2. 页面尺寸与图片比例一致；
3. 图片按页面居中排版；
4. 保持完整，不裁切；
5. 不额外添加文字；
6. 不额外添加背景；
7. 不改变图片内容。

输出：

```text
3-资料产出/B-PPT文件/最终汇报PPT.pptx
3-资料产出/D-交付清单/manifest.md
```

## 12. 常用触发语

首次启动：

```text
请调用 $image2-ppt-workflow，基于我上传的资料制作图片版PPT。先分析资料并列计划，不要直接生成图片。
```

确认制作：

```text
任务无误，开始制作。
```

继续下一批：

```text
继续生成下一批。
```

只装入 PPTX：

```text
请调用 $image2-ppt-workflow，将 3-资料产出/A-PPT图片 中的图片按文件名顺序居中排版进 pptx。
```
