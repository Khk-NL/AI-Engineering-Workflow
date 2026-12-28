# AI Engineering Workflow

一套面向 AI 编程助手的开发与审查工具。它把需求、测试结果和人工意见按场景编号关联起来，让接手的人看得出改动依据，也能判断上次验收的结论是否仍适用于当前代码。

[核心功能](#核心功能) · [系统架构](#系统架构) · [使用指南](docs/toolkit.md) · [项目示例](examples/task-filter/README.md) · [课程材料](docs/course.md)

## 核心功能

- **需求工程**　从用户故事提炼验收标准。每条故事说明角色、目标和收益。启用故事追踪后，检查器会标出缺少验收场景的故事，以及引用了未知故事的场景。参见[需求分析与迭代规划](.agents/skills/ai-engineering-workflow/references/requirements.md)。

- **需求与测试追踪**　用具体输入、操作和预期结果描述需求。每个场景都有独立编号，检查器会指出缺失的记录、重复编号和待验项。
- **多 Agent 协作**　主助手确定基线和改动范围，独立助手从反例出发复核。出现分歧时，开发者可以对照同一份输入和实际输出决定采用哪条规则。
- **离线人工审查**　浏览器页面并排展示自动检查记录和人工验收项。审查人可以填写观察结果、退回修改或确认通过，导出 JSON 留档。
- **版本复审**　检查器根据需求契约、自动检查记录和指定文件的内容生成版本指纹。任一输入变化后，旧的人工结论会标为待复审，原意见仍可查阅。
- **跨会话交接**　项目知识卡记录设计选择、来源和复查条件。切换编程助手后，可以从上次的决定和待办继续工作。

![离线审查页，左侧列出自动检查与文件，右侧填写人工观察和结论](docs/review.png)

## 系统架构

两个 Skill 负责组织开发与交接。Python 检查器读取项目文件，生成独立的 HTML 审查页。各组件通过 JSON 文件交换数据，核心审查流程可在本地离线运行。

```mermaid
flowchart LR
    K[项目知识卡] --> S[开发 Skill]
    S --> U[用户故事]
    U --> C[需求契约与验收标准]
    T[项目测试] --> R[自动检查记录]
    C --> V[Python 检查器]
    R --> V
    F[待审文件] --> V
    V --> P[离线审查页]
    P --> H[人工审查记录]
    H --> V
    V --> D[验收状态]
    D --> A[交接 Skill]
    A -->|退回或版本变化| S
    classDef agent fill:#ede8ff,stroke:#9982ce,color:#29234a
    classDef review fill:#dff1ff,stroke:#7eaacc,color:#153759
    class S,A agent
    class V,P,H,D review
```

| 组件 | 职责 |
| --- | --- |
| [开发 Skill](.agents/skills/ai-engineering-workflow/SKILL.md) | 拆分需求、组织实现与验证，整理 PR 证据 |
| [检查器](.agents/skills/ai-engineering-workflow/scripts/check.py) | 核对场景与记录，计算版本指纹，标记失败、待验和过期结论 |
| [审查页模板](.agents/skills/ai-engineering-workflow/assets/review) | 展示本轮快照，收集人工意见，导出审查记录 |
| [交接 Skill](.agents/skills/review-handoff/SKILL.md) | 对照当前版本复核历史证据，整理影响范围与下一步 |
| [本地知识库](knowledge) | 按项目和关键词查询决策卡，私有卡片保存在本机 |

项目自己的测试工具负责执行断言，检查器负责核对记录。审查页中的姓名由填写人声明。需要独立身份确认时，以对应提交的 GitHub Review 为准。

## 开发流程与人工决策

开发者在需求阶段确定边界，在实现阶段复核代码与测试，在交付阶段决定合并或退回。测试失败时保留反例并修复实现。实际体验偏离目标时，先修订验收场景。

![五阶段开发流程与人工决策](docs/workflow.svg)

## 项目接入

将所需的 [Skill 目录](.agents/skills)完整复制到目标仓库的 `.agents/skills/` 下。开发任务使用 `$ai-engineering-workflow`，接手旧任务或处理退回意见时使用 `$review-handoff`。检查器需要 Python 3.10 或更高版本，仅使用标准库。

已有 sessionFlow 的项目可以通过 Voyager 检索历史任务。[MCP 配置示例](mcp/config.example.toml)还提供 GitHub 和 Playwright 的可选连接。各项服务默认关闭。

[接入与复审指南](docs/toolkit.md) · [多 Agent 协作](.agents/skills/ai-engineering-workflow/references/collaboration.md) · [文档模板](templates/documents) · [持续集成](.github/workflows/checks.yml) · [实践案例](examples/cuelearn/README.md)

## 来源与许可

本项目采用 [AGPLv3](LICENSE)。早期工作流、流程图和示例源自 [CueLearn](https://github.com/Khk-NL/CueLearn/tree/55d6217f438876472a6e96919052ad136620312a)。离线审查页使用 Pico CSS 2.1.1，保留其 [MIT 许可](.agents/skills/ai-engineering-workflow/assets/review/vendor/LICENSE.md)。
