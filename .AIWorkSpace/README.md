# 工作区索引

从当前请求选择任务，先读状态，再读最近记录并核实产物。任务目录名是稳定 ID；这里仅维护入口，进度以各任务的状态页为准。

每项任务统一放在 `.AIWorkSpace/tasks/<id>/`。用 `STATE.md` 保存恢复点，`LOG.md` 记录历史；草稿、临时下载与中间文件按需放入同一任务的 `tmp/`。冷启动只依赖任务记录及其引用的正式产物。

| 任务 ID | 范围 | 接手 | 追溯 |
| --- | --- | --- | --- |
| niefeng-head | 聂风 R04 · 全身高模精修 | [当前状态](tasks/niefeng-head/STATE.md) | [工作日志](tasks/niefeng-head/LOG.md) |
| niefeng-a | 聂风实验 A · 历史变形测试 | [当前状态](tasks/niefeng-a/STATE.md) | [工作日志](tasks/niefeng-a/LOG.md) |
| materials-collection | 影视与漫画参考素材收集、筛选及复核 | [当前状态](tasks/materials-collection/STATE.md) | [工作日志](tasks/materials-collection/LOG.md) |
| blender-character | Blender 角色建模、绑定与示例动画 | [当前状态](tasks/blender-character/STATE.md) | [工作日志](tasks/blender-character/LOG.md) |
| git-baseline | Git 初始提交与 LFS 配置 | [当前状态](tasks/git-baseline/STATE.md) | [工作日志](tasks/git-baseline/LOG.md) |

新建、切换、暂停、验收和跨 Agent 交接遵循 [workspace-handoff](../.AgentHub/skills/workspace-handoff/SKILL.md)。项目概况见 [根目录说明](../README.md)。
