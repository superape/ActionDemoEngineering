# ActionDemoEngineering

武侠动作游戏 Demo 的前期制作工程。首个目标是验证单场 Boss 战。当前版本为聂风 R04 全身静态高模，尚在精修。仅聂风高模和已审核参考图可作为制作输入，高模只供参考，其他旧资产和动画均弃用。仓库中还没有可启动的游戏工程。

## 从这里开始

- **聂风 R04 · 全身静态高模精修**　[原画与模型对照](Art/Characters/NieFeng/Highpoly_R04/Review.html) · [工程说明](Art/Characters/NieFeng/Highpoly_R04/README.md) · [当前交接](.AIWorkSpace/tasks/niefeng-head/STATE.md)

- **[历史变形实验 A01](Art/Characters/NieFeng/Experiment_A01/README.md)** · [姿势与参考图对照](Art/Characters/NieFeng/Experiment_A01/Review.html) · [实验交接](.AIWorkSpace/tasks/niefeng-a/STATE.md)。低模与绑定试验已完成，形变仍需返工。

- **聂风静态高模 HP02 · 历史参考**：[Blender 工程与分件说明](Art/Characters/NieFeng/Highpoly_v02/README.md) · [评审总览](Art/Characters/NieFeng/Highpoly_v02/Review/NF_Review.jpg) · [头部五视图对照](Art/Characters/NieFeng/Highpoly_v02/Review/NF_HeadCompare.jpg)。

- **查看角色档案**：[聂风 · 人物背景与原画《风起之前》](Initialization/ConceptArt/NieFeng/聂风_人物背景.md)。
- **聂风原画**：[版本索引](Initialization/ConceptArt/NieFeng/README.md) · [V3.2 正式面部基准](Initialization/ConceptArt/NieFeng/Approved/NF_FaceMaster_03_2.png) · [分件高模方案](Initialization/聂风_面部与分件高模方案.md)。
- **历史资料，已弃用**：[素材交接单](.AIWorkSpace/tasks/materials-collection/STATE.md) 列出四类图集、质量问题和复核顺序。参考范围为马荣成漫画《风云》、1998 年电影与 2002 年电视剧。
- **接手工作**：先读 [AGENTS.md](AGENTS.md)，再按 [工作区索引](.AIWorkSpace/README.md) 进入对应任务。无需依赖聊天记录。
- **核查素材**：在项目根目录运行 `python -X utf8 .AgentHub/tools/check_materials.py`（Python 3.10+、Pillow）。脚本只读，检查图片解码、清单匹配、重复文件和像素尺寸；人物与场景需人工看图确认。

## 目录分工

| 路径 | 保存内容 |
| --- | --- |
| [Initialization/](Initialization/) | 前期资料、图集、预览与候选备份 |
| [.AgentHub/](.AgentHub/README.md) | 项目共享的技能、规范、模板和工具 |
| [.AIWorkSpace/](.AIWorkSpace/README.md) | 任务索引、当前状态、决策、验证历史及各任务的临时文件 |

工作记录使用 UTF-8 和仓库相对路径。换机器时需要同步记录及其引用的正式产物；仅共享聊天或本地临时目录不足以恢复工作。

## Git 与大文件

首次克隆前安装 Git LFS 并运行 git lfs install。已有工作副本若只看到文本指针，在有权访问远端资产时运行 git lfs pull。用 git lfs ls-files 查看资产，运行 git lfs fsck 检查本地对象。

模型、图片、影音和 UE 资产由 [.gitattributes](.gitattributes) 管理。参考图、候选备份和评审图随工程提交。任务目录下的 	mp/、Blender 自动备份和 UE 构建缓存按 [.gitignore](.gitignore) 排除。提交前将需要长期保存的成果移出临时目录。
