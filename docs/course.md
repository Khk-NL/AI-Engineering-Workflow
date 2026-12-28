# 软件工程课程实践材料

**软件工程课程个人作业 · 梁恩华**

| 课程任务 | 交付物与核查入口 |
| --- | --- |
| 工作流设计 20% | [五阶段流程图](../docs/workflow.svg) · [Skill](../.agents/skills/ai-engineering-workflow/SKILL.md) · [多 Agent 调度](../.agents/skills/ai-engineering-workflow/references/collaboration.md) |
| 工具链 30% | [全局规范](../AGENTS.md) · [协作契约](../prompt_contract.md) · [一键验证](../verify.py) · [CI 配置](../.github/workflows/checks.yml) · [GitHub Actions](https://github.com/Khk-NL/AI-Engineering-Workflow/actions) |
| 微型项目 30% | [Issue #1](https://github.com/Khk-NL/AI-Engineering-Workflow/issues/1) · [命令行源码](../examples/task-filter/tasks.py) · [测试](../examples/task-filter/test_cli.py) · [PR #2 与 AI 参与说明](https://github.com/Khk-NL/AI-Engineering-Workflow/pull/2) · [提交历史](https://github.com/Khk-NL/AI-Engineering-Workflow/commits/main/) |
| 反思与总结 20% | [个人反思](../docs/Reflection.md) · [答辩 PPT](presentation.pptx) · [逐页演讲稿](speech.md) · [CueLearn 实践案例](../examples/cuelearn/README.md) |

[人工审查与退回演示](../docs/toolkit.md) · [工作流首页](../README.md)

## 跨项目迁移与调用

将整个 [.agents/skills/ai-engineering-workflow](../.agents/skills/ai-engineering-workflow) 目录复制到目标项目的 `.agents/skills/` 下。在目标项目中打开新的 Codex 会话，给出该项目的需求与验证命令。这里的示范指令适用于本仓库。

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

样例输入中丙已启用，乙已隐藏，甲使用默认值。预期依次输出丙和甲。第二条命令运行检查器和任务筛选测试，再核对 [A1 至 A4 的记录](../examples/task-filter/results.json)。

| 检查器返回码 | 含义 |
| --- | --- |
| 0 | 契约和记录逐项对应，所有场景标为通过 |
| 1 | 至少一项失败或待验收 |
| 2 | 输入格式、场景编号或必填证据存在问题 |

检查器读取声明，业务测试实际执行程序。人工审查示例从 H1 待验开始。详见[试跑说明](../examples/task-filter/README.md)。
