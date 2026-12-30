# 版本管理日志

## 20261229-01 · 2026-12-29T20:44:23+08:00 · Codex

- 在空的 main 分支准备首次本地提交。仅为本工程路径添加当前用户的 Git 信任例外，执行 git lfs install --local。
- 按 .gitattributes 核验暂存区 215 个资产指针，大小与 SHA-256 均匹配工作树原件。任务 tmp 目录未暂存。已有 Markdown 行尾空格保留。
- 本次范围限本地。提交后可运行 git log --oneline --max-parents=0 和 git lfs fsck 复核。

## 20261230-01 · 2026-12-30T10:20:32+08:00 · Codex

- 在用户已切换的 GenerateModelTest1 分支归档实验 A、聂风高模 R01 至 R04、检查工具与交接文档，包含已弃用的 Kite_Study 三个文件的删除记录。任务临时目录继续忽略。
- 已对照原件核验 68 个新增 LFS 指针。发现 Git 自动转为 LF 后，与四份高模清单不符的文件共 7 个。仅针对这些 JSON 和 HTML 的路径保留原始字节，校验清单不变。
- 只做本地提交，未推送。复查可用 git log -1 GenerateModelTest1 和 git lfs fsck --dry-run GenerateModelTest1。
