# 项目接手入口

在本仓库开始、恢复、暂停或交接工程任务时，读取并执行 [workspace-handoff](.AgentHub/skills/workspace-handoff/SKILL.md)。即使客户端未自动发现项目技能，也可直接按该文件操作。

1. 读 [.AIWorkSpace/README.md](.AIWorkSpace/README.md)，按本次用户要求选择任务。读任务的 `STATE.md` 与 `LOG.md` 最近一条，检查实际文件和工作树。
2. 用户当前要求决定工作范围。记录中的下一步是接手建议，不自动触发执行。纯查询无需写日志。
3. 产生实质变化时按技能更新记录。把可复用能力放在 `.AgentHub/`，交接信息写入 `.AIWorkSpace/tasks/<id>/`，临时产物放在该任务的 `tmp/` 子目录。
