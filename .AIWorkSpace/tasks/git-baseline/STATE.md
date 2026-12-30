# Git 初始基线

状态：done ｜ 负责人：Codex ｜ 更新时间：2026-12-30T10:20:32+08:00 ｜ 最近事件：20261230-01

- 目标与验收：main 根提交包含正式资料、工程资产、工具及交接记录，排除本地缓存，二进制资产通过 LFS 校验。
- 证据：[忽略规则](../../../.gitignore)、[LFS 规则](../../../.gitattributes)、[使用说明](../../../README.md)。215 个资产文件已逐个核对指针。
- 范围：本地初始提交，不推送。远端状态与 LFS 容量未核实。
- 复查：git status --short、git log --oneline --max-parents=0、git lfs fsck。
- 分支归档：GenerateModelTest1 保存聂风实验及 R01 至 R04 高模的工作区快照，未推送。初始基线仍在 main。
