# AI Engineering Workflow

面向 AI 编程助手的开发与审查工具。用场景编号关联用户故事、测试证据和人工意见，文件变更后提醒复审。

[使用指南](docs/toolkit.md) · [示例项目](examples/task-filter/README.md) · [文档模板](templates/documents) · [课程材料](docs/course.md)

## 从用户故事到版本发布

![五阶段开发流程。测试失败时修复实现，需求变化时重新评审用户故事。](docs/lifecycle.svg)

[需求分析](.agents/skills/ai-engineering-workflow/references/requirements.md) · [需求追踪矩阵](prompt_contract.md) · [五阶段职责分工](docs/workflow.svg)

## 多 Agent 协作

默认由一个助手顺序执行。启用多 Agent 后，实现和验证共用同一份需求基线。

![开发 Skill 将验收标准交给实现和验证助手，主助手汇总结果，工程师决定合并或退回。](docs/agents.svg)

[开发 Skill](.agents/skills/ai-engineering-workflow/SKILL.md) · [协作规则](.agents/skills/ai-engineering-workflow/references/collaboration.md) · [项目知识库](knowledge) · [可选 MCP 集成](mcp/config.example.toml)

## 人工审查与版本追踪

![检查器生成离线审查页，审查人导出记录。版本变化或退回后，交接助手整理复测项，更新输入后重新核验。](docs/review-flow.svg)

[检查器](.agents/skills/ai-engineering-workflow/scripts/check.py) · [审查页预览](docs/review.png) · [交接 Skill](.agents/skills/review-handoff/SKILL.md) · [持续集成](.github/workflows/checks.yml)

## 项目接入

将所需的 [Skill 目录](.agents/skills)复制到目标仓库的 `.agents/skills/` 下。检查器使用 Python 3.10+ 标准库，审查页可离线打开。

## 来源与许可

本项目采用 [AGPLv3](LICENSE)。早期工作流、流程图和示例源自 [CueLearn](https://github.com/Khk-NL/CueLearn/tree/55d6217f438876472a6e96919052ad136620312a)。离线审查页使用 Pico CSS 2.1.1，保留其 [MIT 许可](.agents/skills/ai-engineering-workflow/assets/review/vendor/LICENSE.md)。
