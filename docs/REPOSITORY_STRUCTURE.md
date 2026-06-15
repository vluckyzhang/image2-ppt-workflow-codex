# Repository Structure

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
│        └─ assets/
├─ .github/
│  ├─ ISSUE_TEMPLATE/
│  └─ PULL_REQUEST_TEMPLATE.md
├─ docs/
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

## 根目录文件

- `README.md`：GitHub 首页说明。
- `LICENSE`：MIT 开源协议。
- `AUTHORS.md`：作者和维护者信息。
- `NOTICE`：版权、署名和素材边界说明。
- `CONTRIBUTING.md`：贡献指南。
- `SECURITY.md`：安全策略。
- `CODE_OF_CONDUCT.md`：社区行为准则。
- `CHANGELOG.md`：版本更新记录。
- `requirements.txt`：本地脚本依赖。

## Skill 目录

- `.agents/skills/image2-ppt-workflow/SKILL.md`：Codex Skill 主说明文件。
- `references/`：工作流说明、问题清单、提示词模板、质检清单等。
- `schemas/`：项目配置、状态文件和页面规划的 JSON 模板。
- `scripts/`：更新安装、初始化、图片序号检查、批次提示词生成、PPTX 组装、交付清单生成脚本。
- `assets/`：可选素材目录，不建议提交商业字体或版权素材。
