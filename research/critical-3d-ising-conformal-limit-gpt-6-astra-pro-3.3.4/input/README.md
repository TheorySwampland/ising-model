# 输入说明

## 权威性

[完整题面](problem.md)固定本研究的模型与全部目标量词。其数学内容取自仓库 `research/critical-3d-ising-conformal-limit/input/problem.md`，读取提交 `ba4389f4a6f4f85a30cb3032da7c597db3e0a01c`，该文件 Git blob 为 `394eb642294ab182b7ed544644fef22d957211ee`。其上游是 Atlas 提交 `d0c8131eb9f51453042d264498160cf9bb410486` 的题目 13。

其他 unit 与 openai/math 中的研究记录都属于待核查的研究证据；它们没有高于本单元的证明地位。已读材料不自动成为前提。

## 读取记录

- 仓库根 AGENTS.md、初始化流程与入口模板已读取；共享文件不修改。
- 本单元在启动快照中仅有 .gitkeep。
- 为核对量词，读取原始 unit 的 ENTRY.md、input/problem.md、input/upstream/problem.md 与其 manifest，以及 3.3.3 的 ENTRY.md、input/problem.md。
- 只读参考另一 unit 的 even-spectral-gap-criterion.md、even-channel-curvature-criterion.md、even-bridge-contact.md 及对应审查；这些条目讨论不同的高斯观测或源流操作，其条件估计未作为本单元结论采用。
- 文献与二维方法的逐项来源和范围在 work/planar-method.md 及各证明文稿的来源节记录。
- 在块方差与全矩批次中，直接核对 Camia–Garban–Newman `arXiv:1205.6610v5` 的 Theorem 3.6，以及 Ding–Song–Sun `arXiv:2107.09243v3` 的 Corollary 1.3 / Remark 1.4。采用的是任意有限图的非均匀非负场 GHS 与协方差比较，不采用这些来源的二维极限或亚临界混合结论。推导与书目信息见 [moment-transfer.md](../work/moment-transfer.md)。
- 为精确对应 OS 正则性，核对 Adamo–Moriwaki–Tanimoto `arXiv:2407.18222v2` §2.5 的半范数 (21)、线性增长 (23) 与 Remark 2.17。该处只提供正则性定义及标记；本单元在一般维数中自行证明完整测试函数界，没有移植该文的二维 VOA 构造。闭图、Schwartz 核与 Hermite 估计的来源和推导见 [regularity-transfer.md](../work/regularity-transfer.md)。

## 保存原则

本单元保存自己的完整推导与计算，来源使用精确地址和版本。外部研究中的条件命题、启发或数值值不会升级成实际三维临界模型的定理。
