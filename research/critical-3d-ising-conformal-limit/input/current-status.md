# 文献核对

核对日期：2026-09-29。上游 `main` 为 `d0c8131eb9f51453042d264498160cf9bb410486`，本地 reference `d7e9b6539ea2336cc65745ba58370b94bf3e43fd` 已包含它。采用 [修订后的完整题档](upstream/problem.md)，固定来源见 [清单](upstream/manifest.json)。

| 来源 | 已核对的内容 | 适用范围 |
| --- | --- | --- |
| [Aizenman–Duminil-Copin–Sidoravicius, 1311.1937v3](https://arxiv.org/abs/1311.1937v3)，2014-06-29 | 三维最近邻模型的临界自发磁化连续消失；为最新修订，另保存题档引用的 v1 | 给出严格临界态基线，不构造所需随机场极限 |
| [Duminil-Copin, 2208.00864v1](https://arxiv.org/abs/2208.00864v1)，2022-08-01，§8.4 | TeX 明确区分确定候选 CFT 的数据与证明三维 Ising 收敛到 CFT | 文献中明确的问题定位；并非后续年份全部结果的穷尽结论 |
| [Ghosh–Zheng, 2608.06497v1](https://arxiv.org/abs/2608.06497v1)，2026-08-06 | product analytic functional 的 CFT bootstrap 约束 | 已在 CFT 层工作，未构造指定格点场的概率律及矩极限 |
| [Ibañez–Tissier–De Polsi, 2608.25103v1](https://arxiv.org/abs/2608.25103v1)，2026-08-25 | derivative expansion 近似中的共形 Ward identity | 近似方案的进展，未证明题面全部极限与 OS 公理 |

检索包括 `3D Ising scaling limit conformal 2026 proof` 与 `three-dimensional Ising scaling limit 2026`，并核对上表论文和上游的完整 open-status 记录。本次没有检出覆盖整个指定命题的证明或反例；此为有限文献核对。

设计保留自由边界无限体积态、全部 Schwartz 测试函数、无子列极限与所有混合矩。共形条件包括 special conformal transformations；插入点及其像须为有限且互异点。不能缩为仅平移、旋转和 dilation。\(\Delta_\sigma\) 与归一化常数的存在是待证结论，bootstrap 给出的近似值不作为前提。

[arXiv 索引](arxiv/README.md) 同时保留 1311.1937v1 和 v3，避免用新版本悄悄覆盖上游所引版本。其余主要 TeX、附图、bibliography 与原始包也已保存；本次未启动概率证明、模拟或 RG 研究。
