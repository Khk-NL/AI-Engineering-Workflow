# 工具与模板的跨项目复用

## 现场演示：终端输出的人工复核

在仓库根目录用 PowerShell 执行。先检查程序，再生成本机审查页。页面内含待审快照，文件名每轮换一个，便于回看。

```powershell
python verify.py
python examples/task-filter/tasks.py examples/task-filter/input.json
$check = ".agents/skills/ai-engineering-workflow/scripts/check.py"
$demo = "examples/task-filter"
python $check "$demo/review.json" "$demo/pending.json" --prepare .local/r1.html
Start-Process .local/r1.html
```

H1 初始待审，生成成功后返回 1。对照终端检查“丙、甲”的顺序和中文显示。填写观察和审查人，选择通过或退回。下载的 JSON 放到 .local/r1.json。每轮重新确认全部人工项，保持待验的项会导出为 pending。

```powershell
python $check "$demo/review.json" .local/r1.json
Copy-Item -Recurse $demo .local/revision2
Add-Content .local/revision2/input.json -Value " " -Encoding utf8
python $check .local/revision2/review.json .local/r1.json --prepare .local/r2.html
```

最后一条仅改变副本中的空白。预期 H1 显示 stale review，返回 1。新页面保留上一轮意见。实际返工时，先用[变更单](../templates/documents/change.md)标出原因和影响范围，再补反例、改实现、复跑测试和更新自动证据。复审后另存 r2.json，重新核对。回退时恢复变更单中的基线，再运行相同的检查。

![终端输出审查页](review.png)

## 版本范围与证据

[审查契约](../examples/task-filter/review.json)在 A1 至 A4 上增加 H1。[初始记录](../examples/task-filter/pending.json)是示例快照。迁移时替换两份输入，files 仅列契约目录内的相关文件，包含实现、样例及测试。检查器对这些文件的字节、契约和自动记录计算 SHA-256。换行变化也会提示复审。新增依赖时同步扩充清单。页面中的证据来自记录，实际输出以当轮运行结果为准。

人工结论包含 role、reviewer、reviewedAt、evidence 和 revision。检查器识别缺项、常见 AI 自测标签和旧版本。身份由填写人声明，正式审查以对应提交的 GitHub Review 为依据。CI 验证程序和示例规则，实际人工决定单独保留。个人项目由作者记录自验，涉及独立复核时请另一位审查人提交意见。

## 跨客户端接力与个人知识库

Codex、WorkBuddy、Antigravity、DSH 共用已有 sessionFlow 任务。沿用它的任务编号、看板和交付摘要。当前机器通过 Voyager 读取历史。切换客户端时先看当前工作线程，再用项目名和场景编号查遗漏的依据。工作流只传递本轮基线、证据位置和下一步。

```sh
python knowledge/library.py task-filter active
python knowledge/library.py my-project --init
```

第二条在 .local/knowledge 下新建 draft.json。填入项目、选择、依据、复核版本和重查条件，按主题重命名后再建下一张卡。个人偏好可使用 personal 作为项目名。项目卡只保留稳定决定，完整会话归 sessionFlow。公开样例见[决策卡](../knowledge/example.json)。历史意见与当前契约冲突时，保留来源并按最新决定修改。

## 技能与 MCP 选择

| 场景 | 工具 | 人工检查 |
| --- | --- | --- |
| 新需求 | [ai-engineering-workflow](../.agents/skills/ai-engineering-workflow/SKILL.md) | 核定范围、输入和反例 |
| 接手与返工 | [review-handoff](../.agents/skills/review-handoff/SKILL.md)、Voyager | 核对实际提交和上一轮意见 |
| 代码与页面 | open-code-review、frontend-design、playwright-cli | 复现问题，检查窄屏及真实操作 |
| 文档与答辩 | humanizer-zh、documents、presentations、pdf | 按原模板核对标题、页数、导出和链接 |

前两项 Skill 随仓库提供，其他技能按本机安装情况调用。复制 [MCP 配置](../mcp/config.example.toml)中需要的单节，替换本机解释器路径并启用。已有 Voyager 时直接复用。GitHub 用只读权限查看 PR 和 CI，Playwright 使用隔离会话打开测试页面。连接后先查一条已知记录或读取页面标题。密钥留在环境变量中。

## 模板选用与替换

| 用途 | 可编辑入口 |
| --- | --- |
| 需求与验收 | [Issue](../.github/ISSUE_TEMPLATE.md)、[PR](../.github/pull_request_template.md)、[契约](../.agents/skills/ai-engineering-workflow/assets/contract.json) |
| 项目维护 | [变更单](../templates/documents/change.md)、[交接单](../templates/documents/handoff.md) |
| 课程材料 | [报告](../templates/documents/report.md)、[答辩提纲](../templates/documents/slides.md) |
| 前端原型 | [页面结构](../.agents/skills/ai-engineering-workflow/assets/review/index.html)、[样式](../.agents/skills/ai-engineering-workflow/assets/review/style.css)、[操作逻辑](../.agents/skills/ai-engineering-workflow/assets/review/app.js) |

学校原件放在 .local/templates。复制后替换正文，保留指定章节、母版、字号和行距。标题用主题和具体场景，编号和命令放正文。前端模板通过 --prepare 填充数据，改样式后重新生成。离线样式来自 [Pico CSS 2.1.1](https://github.com/picocss/pico/tree/v2.1.1)，随附原版压缩 CSS 和 [MIT 许可](../.agents/skills/ai-engineering-workflow/assets/review/vendor/LICENSE.md)。
