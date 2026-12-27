# 案例二：在 CueLearn 里验证重练评分

[产品仓库](https://github.com/Khk-NL/CueLearn)中的播放器、字幕和复习排程属于前期开发成果。本案例聚焦一次精听改动。以下链接指向原始证据。

| 决策 | 证据 |
| --- | --- |
| 一次打开视频算一轮，主动重练只更新本轮纠正状态 | [A8 及交互原型](https://github.com/Khk-NL/CueLearn/blob/8fbc9352/prompt_contract.md#验收场景) |
| 双语样例掩盖默认短课缺译文的情况，增加 A9 | [真实数据断言](https://github.com/Khk-NL/CueLearn/blob/8fbc9352/tests/test_listening_sample.py) · [修复提交](https://github.com/Khk-NL/CueLearn/commit/8d7235b1273883eef45573980095433627764898) |
| 先检查自动化结果，再比对播放器画面与保存的记录 | [原 PR #7](https://github.com/Khk-NL/CueLearn/pull/7) · [原项目 CI](https://github.com/Khk-NL/CueLearn/actions/runs/52149174016) · [实机截图](https://github.com/Khk-NL/CueLearn/blob/8fbc9352/docs/readme/listening-retry.png) |

时间顺序为先完成原 PR，再提取通用 Skill，最后在独立仓库验证 CLI。原 PR 的 AI 贡献估算只适用于当时的产品迭代。
