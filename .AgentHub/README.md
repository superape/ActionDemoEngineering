# AgentHub

这里存放项目共享的 Agent 定义、规则和工作流。任务进展、决策、验证记录和临时产物统一放在 [.AIWorkSpace](../.AIWorkSpace/README.md)，接手与交接按 [workspace-handoff](skills/workspace-handoff/SKILL.md) 执行。

| 目录 | 用途 |
| --- | --- |
| `agents/` | 角色定义、职责和工具权限 |
| `skills/` | 可复用技能，每项技能单独建目录并以 SKILL.md 为入口 |
| `rules/` | 项目约定、操作边界和验收要求 |
| `workflows/` | 多步骤工作流，例如素材收集、筛选和归档 |
| `prompts/` | 可复用的提示词 |
| `tools/` | 工具适配器和辅助脚本 |
| `hooks/` | 任务开始、结束等事件触发的脚本 |
| `configs/` | 可共享的运行配置与配置示例 |
| `context/` | 项目背景、术语表和长期有效的决策记录 |
| `templates/` | 任务单、交付报告等文档模板 |
| `evals/` | 评测用例、基准样本和评分标准 |
| `tests/` | 工具、钩子与工作流的自动化测试 |

这些目录是项目组织约定，运行器需要显式配置才能加载规则、技能或钩子。
