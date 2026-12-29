# Blender 角色建模与示例动画

状态：ready ｜ 负责人：待接手 ｜ 更新时间：2026-12-25T15:40:14+08:00 ｜ 最近事件：20261225-20

- 本轮验收：用户已确认 [HP02 静态高模](../../../Art/Characters/NieFeng/Highpoly_v02/README.md) · [主工程](../../../Art/Characters/NieFeng/Highpoly_v02/NieFeng_HP02.blend) · [五视图对照](../../../Art/Characters/NieFeng/Highpoly_v02/Review/NF_HeadCompare.jpg)。已重开并验证模型、尺度、贴图，GLB 已重新导入。[校验清单](../../../Art/Characters/NieFeng/Highpoly_v02/SHA256SUMS.txt)覆盖 26 项交付文件。
- 接手顺序：本页 → [工作日志](LOG.md) 最后一条 → [HP02 说明](../../../Art/Characters/NieFeng/Highpoly_v02/README.md)。改动前先重开主工程确认 1.82 m 尺度与贴图打包，再从 HP02 另存新版本。
- 本阶段目标已完成：依用户上传的《风起之前》制作聂风静态高模。[HP01](../../../Art/Characters/NieFeng/Highpoly_v01/README.md) 仅作历史对照。
- 已完成：[执行方案](../../../Initialization/Blender角色制作方案.md)、[聂风静态原画 01《风起之前》](../../../Initialization/ConceptArt/NieFeng/Approved/NieFeng_WindBefore_01.png)与[人物背景](../../../Initialization/ConceptArt/NieFeng/聂风_人物背景.md)。用户已确认原画 01 通过。另有原创面具武者 [Kite 工程](../../../Art/Characters/Kite_Study/Kite_Study.blend)和[三段动作样片](../../../Art/Characters/Kite_Study/Kite_Motion.mp4)，仅作动作研究。
- 输入：用户指定 1998 年电影郑伊健版，先审原画。参考依据与提示词见[原画记录](concept-01.md)。既有网络图集有混版，详见[素材记录](../materials-collection/STATE.md)。
- 身体参考：[无风 A Pose 三视图及单图](apose-01.md)。HP01 脸型未通过，不作为身份基准。
- 已通过：[V3.2](../../../Initialization/ConceptArt/NieFeng/Approved/NF_FaceMaster_03_2.png)、[正面原画 01](front-01.md)、[头部五视图 01](head-views-01.md)。参见[版本索引](../../../Initialization/ConceptArt/NieFeng/README.md)。
- 用户已通过[人体结构 A Pose 01](body-apose-01.md)。按[头身并行方案](../../../Initialization/聂风_面部与分件高模方案.md)完成组装，验收 [HP02](../../../Art/Characters/NieFeng/Highpoly_v02/README.md)。未指定后续阶段前保持静态范围。
- 决策与约束：以 1998 电影郑伊健版、约 20 岁的青年感为身份基准，面部定稿 V3.2；发型与衣摆自然无风，飘动交给后续物理；Demo 控制工期与成本，不追加专项原画；[画布](https://lightai.lap.qq.com/canvas?canvas_id=yDPRzdxzZZyQ)生成已成功，勿重跑。
- 已知瑕疵：眼睑偏硬、眉眼细节部分来自贴图、发束块感、颈口与下摆开放边、头颈为重叠过渡；眼球、角膜、口腔未独立制作。
- 下一步：待用户选定重拓扑与 UV、骨架蒙皮、示例动画或 UE 5.9 导入之一；开工第一步从主工程另存，重开后复查贴图打包与尺度。
