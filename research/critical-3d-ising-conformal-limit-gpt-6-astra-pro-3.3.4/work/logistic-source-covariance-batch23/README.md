# 原 allocation 的 logistic 弱观察：第 23 批归档入口

Unit **Ising 3.3.4**。本目录精确保留作者探索包、完整非作者审查和两份必要补记。主稿形成时的“未审”字样、旧身份清单与执行状态都是历史原字节；当前采用状态以此入口、后出完整 review 和批次 manifest 为准。没有回写作者原稿或旧 review。

## 当前可以采用的结论

[LC 主稿](special-covariance-stage1.md)在原双副本 allocation 的同一概率律上工作。令 \(f=m+d\)、\(g=m-d\)、\(\delta=E d^2-\operatorname{Var}m\)，使用 \(M=D_u(G\circ G)D_u\le I\)、\(A>0\) 的 normalized aligned statistic \(T\) 与 \(\tanh(\theta T)\) binary channel。条件协方差精确为 \(b_\theta^2-\delta\)。

固定 \(\theta=1/3\) 的非正号已经在明确子类中支付：至多两个观测坐标（实际上任意强度都成立）；\(\operatorname{Var}m\le8\delta\)，或更准确的 \(E T^2(\delta+\operatorname{Var}m)\le9\delta\)；以及每个真实连通分量的观测 trace 至多 9。单个源坐标位于各独立分量的情形还允许任意 bounded odd observer。以上均不是一般临界三维格点上的无条件符号定理。

主稿配合 [LD](LD.md) 的既有下界可在这些符号已付情形推出 \(\delta\ge4A/81\)，但没有证明原临界尺度上 \(A\) 的统一正幅度。分量 trace 方案的直接不等式 \(A\le\tau_*\delta\) 在相应条件下已更强，不能把改选更小 \(\theta\) 重新包装成无 trace 的结论。

## 必须一并阅读的审查与来源说明

- [完整非作者审查](review-special-covariance-stage1.md)：audit_scale 阅读全部主稿、保存代码和全部 70 条结果记录，并审查两份补记；未执行数学程序。
- [保存范围补记](special-covariance-preservation-scope.md)：记录一次作者筛查及其覆盖范围，明确所有 fixtures 已处于可解析支付的子类。
- [后冻结 peer336 归属补记](post-freeze-peer336-attribution.md)：\(0\le b_\theta\le\theta\sqrt A\) 和同一 FKG tail 证明已在 peer336 的第10批 LC 中完整出现。本包保留为独立再推导，不认领相对于该已读文本的新颖性。
- [LD 主稿](LD.md)与 [LD review](LD-review.md)：精确同行来源副本，原地址和 blob 在 [metadata](metadata.json) 中。单坐标 \(s_i^2\le\delta\) 与 logistic 下界仍归属其先行结果。

“至多两个观测坐标”允许很多源坐标；peer336 的“至多两个源坐标”允许任意 bounded odd observer。这两个量词不同。目录没有把后者的强 nonlinear-bit 反例改写成固定弱 aligned channel 的反例。

## 原同行副本的链接上下文

LD 主稿与 review 的六个原相对链接按原来源目录解释，本目录没有重写它们的冻结字节。归档中直接使用以下固定 commit 入口；这里核对目标存在与版本，不宣称对另两份祖先稿新增全文审查。

| 原链接目标 | 固定来源入口 |
|---|---|
| LD 主稿 | [原主稿](https://github.com/TheorySwampland/ising-model/blob/3a3508a4335e81173eb42b3517cce6b2e4fddad2/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/work/low-dimensional-allocation-observation.md) |
| LD review | [原审稿](https://github.com/TheorySwampland/ising-model/blob/3a3508a4335e81173eb42b3517cce6b2e4fddad2/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/msg/low-dimensional-allocation-observation-review.md) |
| Query bridge | [原文件](https://github.com/TheorySwampland/ising-model/blob/3a3508a4335e81173eb42b3517cce6b2e4fddad2/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/work/query-bridge.md) |
| Allocation directional Laplace | [原文件](https://github.com/TheorySwampland/ising-model/blob/3a3508a4335e81173eb42b3517cce6b2e4fddad2/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/work/allocation-directional-laplace.md) |

## 保存的筛查究竟做了什么

[代码](finite_gate_screen_v1.py)与[原结果](finite_gate_screen_v1_result.json)保持同一原版本，作者执行一次，独立执行零次。枚举 17 个 fixtures、70 组源、4890 个观测子集，总共 1232 个原自旋 atoms；有限有理权重精确计算。只用每个观测集合上的统一权重，没有优化非均匀 \(u\)。所有分量至多六个点，故解析上 \(A\le6\delta\)，不可能满足需要继续计算的 \(A>9\delta\) gate。实际 gate-pass 为 0，logistic expectation 计算也是 0。

因此该运行仅保存校准和一次没有触及未解决区域的尝试，不能作为一般非正号的数值证据。\(A=0\) 行只可用于 gate 记录，归一化 \(T\) 不在其定义域。没有为提高“测试数量”而重跑它。

[stage1 身份](stage1-identities.json)、[原包身份](stage1-package-identities.json)保持生成时状态；本次 11 个原包成员的复制身份由 [第23批 manifest](../../check/batch23-manifest.json) 逐项绑定。文件、链接、hash 检查属于归档检查，不是数学验证。完整研究上下文见 [第23批报告](../../output/batch-23.md)。
