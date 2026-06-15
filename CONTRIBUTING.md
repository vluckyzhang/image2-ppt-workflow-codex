# Contributing Guide

感谢你关注 Image2 PPT Workflow Skill。

## 贡献方式

你可以通过以下方式参与：

1. 提交 Bug Report；
2. 提交功能建议；
3. 优化中文提示词；
4. 补充页面类型模板；
5. 优化 PPTX 组装脚本；
6. 增加质检规则；
7. 改进 README 和文档。

## 开发原则

本项目坚持以下原则：

- 不使用 OpenAI API 生成图片；
- 图片生成仅通过 Codex 内置 `$imagegen` 能力完成；
- 脚本只负责本地文件处理、状态检查、提示词导出和 PPTX 组装；
- 所有 Skill 说明、模板和用户交互默认使用中文；
- 不提交字体文件、版权图片、私有文档、API Key、账号密码等敏感内容。

## Pull Request 要求

提交 PR 前请检查：

- [ ] 修改内容与本 Skill 的“不使用 API”边界一致；
- [ ] 文档仍保持中文优先；
- [ ] Python 脚本可在本地运行；
- [ ] 没有提交私有资料、测试图片、字体文件或 Key；
- [ ] 如新增脚本，已在 README 或相关文档中说明用途。

## Commit 信息建议

建议使用简洁前缀：

```text
feat: 新增页面模板
fix: 修复PPTX比例计算
 docs: 更新使用说明
refactor: 优化脚本结构
chore: 调整项目配置
```

## 本地测试

```bash
pip install -r requirements.txt
python .agents/skills/image2-ppt-workflow/scripts/01_初始化项目结构.py
python .agents/skills/image2-ppt-workflow/scripts/03_检查图片序号完整性.py
```

如需要测试 PPTX 组装，请先放入若干测试图片到：

```text
3-资料产出/A-PPT图片/
```

然后运行：

```bash
python .agents/skills/image2-ppt-workflow/scripts/02_生成PPTX_图片居中排版.py --aspect-ratio 16:9
```
