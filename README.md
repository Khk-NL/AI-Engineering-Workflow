# AI 原生软件工程工作流

**软件工程课程个人作业 · 梁恩华**

我把一次需求变更拆成五个阶段，给每个阶段指定输入、可核对的结果和需要我决定的事项。这个仓库提供可移植的 Codex Skill、验收记录检查器和一个能独立运行的任务筛选工具。运行示例只需 Python 3.10 或更高版本。

| 课程任务 | 交付物与核查入口 |
| --- | --- |
| 工作流设计 20% | [五阶段流程图](docs/workflow.svg) · [Skill](.agents/skills/ai-engineering-workflow/SKILL.md) · [多 Agent 调度](.agents/skills/ai-engineering-workflow/references/collaboration.md) |
| 工具链 30% | [全局规范](AGENTS.md) · [协作契约](prompt_contract.md) · [一键验证](verify.py) · [CI 配置](.github/workflows/checks.yml) · [GitHub Actions](https://github.com/Khk-NL/AI-Engineering-Workflow/actions) |
| 微型项目 30% | [Issue #1](https://github.com/Khk-NL/AI-Engineering-Workflow/issues/1) · [命令行源码](examples/task-filter/tasks.py) · [测试](examples/task-filter/test_cli.py) · [PR #2 与 AI 参与说明](https://github.com/Khk-NL/AI-Engineering-Workflow/pull/2) · [提交历史](https://github.com/Khk-NL/AI-Engineering-Workflow/commits/main/) |
| 反思与总结 20% | [个人反思](docs/Reflection.md) · [答辩 PPT](docs/presentation.pptx) · [CueLearn 实践案例](examples/cuelearn/README.md) |

## 课堂演示与后续修改

[人工审查与退回演示](docs/toolkit.md) · [审查页预览](docs/review.png) · [复审 Skill](.agents/skills/review-handoff/SKILL.md) · [MCP 配置](mcp/config.example.toml) · [项目知识卡](knowledge/example.json) · [文档模板](templates/documents)

先用 sessionFlow 找到上次交付，再核对当前版本。自动检查覆盖筛选规则，人工复核关注终端里的中文显示。修改契约、自动证据或清单中的文件后，旧结论会转为待复审。退回意见和回退方案随变更单保留。

## 工作流设计

![五阶段中 AI 的产出、工程师的决策，以及两条返回路径](docs/workflow.svg)

我在需求阶段确认边界，在原型阶段选取反例。实现完成后，先看测试实际覆盖了哪些输入，再对照差异和运行记录决定是否合并。测试失败就保留失败用例并修复实现。真实体验偏离目标时，先修订需求，再补测试。

## 开发流程与工具

1. 用 [GitHub Issue 模板](.github/ISSUE_TEMPLATE.md)记录真实样例和反例。用 [Given / When / Then](prompt_contract.md) 明确可观察结果。
2. 在 VS Code 打开仓库，使用 Git 建立特性分支。在 Codex 中调用下方 Skill。只想试跑时，直接使用终端命令。
3. 单助手依次实现、复查。多助手模式下，主助手固定基线、契约和可写目录，独立助手验证边界。两者出现分歧时，先重跑最小反例，再由我决定规则。
4. 用 Python unittest 执行断言，用检查器核对编号、证据和复核人。按 Conventional Commits 提交，在 [PR 模板](.github/pull_request_template.md)中记录检查结果和 AI 参与范围。合并前核对实际 CI 状态。

## 跨项目迁移与调用

将整个 [.agents/skills/ai-engineering-workflow](.agents/skills/ai-engineering-workflow) 目录复制到目标项目的 `.agents/skills/` 下。在目标项目中打开新的 Codex 会话，给出该项目的需求与验证命令。这里的示范指令适用于本仓库。

```text
$ai-engineering-workflow 请只读复核 examples/task-filter 下的契约。
启动一个独立子 Agent 核对 A4 的反例。主助手运行 python verify.py。
汇总各编号的实际结果、证据和待人工确认项，保留当前文件。
```

## 现场演示：命令行筛选与证据核对

在仓库根目录运行以下命令。

```sh
python examples/task-filter/tasks.py examples/task-filter/input.json
python verify.py
```

样例输入中丙已启用，乙已隐藏，甲使用默认值。预期依次输出丙和甲。第二条命令运行 11 项检查器测试和 6 项任务筛选测试，再核对 [A1 至 A4 的记录](examples/task-filter/results.json)。

| 检查器返回码 | 含义 |
| --- | --- |
| 0 | 契约和记录逐项对应，所有场景标为通过 |
| 1 | 至少一项失败或待验收 |
| 2 | 输入格式、场景编号或必填证据存在问题 |

检查器读取声明，业务测试实际执行程序。人工审查示例从 H1 待验开始。详见[试跑说明](examples/task-filter/README.md)。

## 来源与许可

本人确定课程方向、复用目标和演示范围，AI 辅助实现、验证和整理材料。早期工作流、流程图和示例迁自 [CueLearn 的历史版本](https://github.com/Khk-NL/CueLearn/tree/55d6217f438876472a6e96919052ad136620312a)，沿用 [AGPLv3](LICENSE)。CueLearn 的产品历史及原作者贡献保留在原仓库。
