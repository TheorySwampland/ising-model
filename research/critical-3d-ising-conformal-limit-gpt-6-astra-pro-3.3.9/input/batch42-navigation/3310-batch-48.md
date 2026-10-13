# 第四十八批：停止式 RI 探索证书与全实数尺度传递

Unit：**Ising 3.3.10**。原“三维临界 Ising 模型的非高斯共形标度极限”仍 **OPEN**。

## 1. 本批解决的问题与仍缺的输入

本批把第47批的边界 BFS 热预算改为可预测的阈值停止证书，并证明从几何尺度网格传递到**全部实数尺度**的严格比较。它还构造一个可测事件，使同一个事件上的响应下界同时覆盖整个尺度区间。

关键前提仍未支付：没有构造一族有限首达历史，其总概率在所有充分大尺度上有统一正下界。本批的充分条件不是原非高斯共形场问题的等价改写，也没有证明原 RI 宏观正响应。

[冻结主稿](../work/stopped-bfs-geometric-transfer-candidate-frozen.md)的131行、[原来源](../input/batch48-author-source-frozen.json)和[作者冻结](../input/batch48-author-freeze.json)保持原字节不变。它们最初在恢复提交 `24b1dfb849f18061dc42b27f3585a0a11f5701a4` 中以 pending 状态存档；当前采用和实际接收记录与历史形成状态分开。第47批依赖见[正式报告](batch-47.md)和[来源索引](../input/batch47-source.json)。

## 2. 原模型和可预测停止

固定 \(\alpha>0,\varepsilon>0\)。保留原临界最近邻 Ising、完整 \(w_R(x)=e^{-|x|^2/(2R^2)}\)、原方差 \(V_R=G_E(w_R,w_R)\)、每条有向边跳率为一的普通 RI。令
\[
 U=4(1-\tanh^2\beta_c)/\tanh\beta_c,\qquad
 h_R=\sup_v(G_Ew_R)(v)^2/V_R\longrightarrow0.
\]
所有热导数 \(\tau_i\) 属于实际更新图、查询前适应源，且 \(\tau_i/V_R\le Uh_R\)。已占据邻点使非种子查询的条件占据概率至少 \(1/36\)。

先执行全部边界种子，再于非种子 proposal 累计首次达到 \(\varepsilon V_R\) 时停止。**使累计量越过阈值的那次查询仍须执行，然后停止。** 是否包含该次查询在其占据答案被观察以前已经确定。记首达事件为 \(H\)，则在 \(H\) 上
\[
 \varepsilon\le F_{\rm stop}/V_R\le\varepsilon+Uh_R,\qquad
 E\Theta_{\rm stop}\ge \varepsilon V_R P(H)/36.
\]
全方差损失支配停止前实际删点损失，故对固定有限 \(J_N\)
\[
 \frac{E d_E(O^u;w_R)}{V_R}
 \ge\frac{\varepsilon P(H)}{36U}-\frac{E_N(w_R)}{V_R}-2p_u,
 \qquad p_u=1-e^{-u/\gamma}.
\]
被省略的种子损失非负，所以下界不另减种子费。原 source-removal 费用必须保留。

首达节点的查询前历史是互斥的有限 cylinder。其概率
\[
 \rho(A,B)=\sum_{T\subset A}(-1)^{|T|}
              e^{-u\operatorname{cap}_g(B\cup T)}
\]
完整保留；选取若干首达节点即可给首达概率下界，无需枚举停止后的全部切口。不能从交错和中单独删除项。因为单步至多 \(Uh_RV_R\)，任何命中至少需要 \(\lceil\varepsilon/(Uh_R)\rceil\) 个非种子查询；固定查询数的证书不能支付大尺度命中。

## 3. 从网格到全部实数尺度

固定 \(\lambda\ge1,r\ge1\)。令 \(L_E(w,O)=V_E(w)-V_{E-O}(w)\) 为 full loss。其核逐项非负，且对非负源及切口均单调。此单调性没有被冒用于 retained-source 响应或局部响应的背景图。

Gaussian Poisson 求和在每个频率给
\(\widehat w_{\lambda r}\le\lambda^3\widehat w_r\)，从而
\[
 V_r\le V_R\le V_{\lambda r}\le\lambda^6V_r,\qquad r\le R\le\lambda r.
\]
在共同 RI 标记 Poisson 耦合下，
\(O^{\alpha/(\lambda r)}\subset O^{\alpha/R}\)。因此无需探索便有
\[
 \frac{E d_E(O^{\alpha/R};w_R)}{V_R}
 \ge\lambda^{-6}
       \frac{E d_E(O^{\alpha/(\lambda r)};w_r)}{V_r}
       -2p_{\alpha/R}.
\]
网格端必须保留**较弱强度** \(\alpha/(\lambda r)\)。这不是同一 \(\alpha/r\) 网格条件与全实数目标的未经证明的等价关系。

固定 \(\lambda>1\)，取 \(r_n=r_0\lambda^n\)，\(r_0\ge1\)。各有限域由 ORM 选得
\[
 E_{N_n}(w_{r_n})/V_{r_n}
 \le\min\{1/r_n,\varepsilon/(576(\log2)U)\}.
\]
若在强度 \(\alpha/(\lambda r_n)\) 的停止探索中，某有限首达 cylinder 家族 \(\Gamma_n\) 满足
\[
 q_n^{\rm cert}=\sum_{h\in\Gamma_n}\rho(A(h),B(h))\ge q_*>0
\]
对所有充分大 \(n\) 成立，则
\[
 \liminf_{\text{实数 }R\to\infty}
 \frac{E d_E(O^{\alpha/R};w_R)}{V_R}
 \ge\frac{\varepsilon q_*}{36U\lambda^6}>0.
\]
**本批没有证明或实例化这项统一正概率前提。**

## 4. 一个事件控制整个尺度区间

令 \(q_r\) 为尺度 \(r\)、强度 \(\alpha/(\lambda r)\) 的首达概率，取共同源移除上包络
\(Q_{\rm env}=Q_E(w_{\lambda r},O^{\alpha/r})\)。
在 \(E_N(w_r)/V_r\le\varepsilon/(576(\log2)U)\) 下，停止式指数超鞅和一次 Markov 控制给一个显式可测事件，其概率至少
\[
 q_r-e^{-\varepsilon/(288Uh_r)}
       -1152(\log2)U\lambda^6p_{\alpha/r}/\varepsilon,
\]
并使每个 \(R\in[r,\lambda r]\) 同时满足
\[
 d_E(O^{\alpha/R};w_R)/V_R
 \ge \varepsilon/[144(\log2)U\lambda^6].
\]
先在未归一化的 full-loss 层比较，再除一次方差，保留 \(\lambda^6\) 而无多余 \(\lambda^{12}\)。这是一个可测事件推出所有逐点不等式，不借用不可数下确界的可测性，也不声称不同尺度区间共享同一个高概率事件。

## 5. 审查、接收与剩余缺口

[完整新独审](../msg/batch48-stopped-bfs-geometric-transfer-review.md)给全部 S0–S7、所有无编号论证及退化情形一张 scoped PASS，0 数学 R1。root 和主要作者均实际完整接收该票及[handoff](../input/batch48-independent-review-handoff.json)，作者另立[新接受记录](../input/batch48-author-review-acceptance.json)。形成、实际接收与文档均不增加独审票。精确身份和真实时序见[非嵌套来源索引](../input/batch48-source.json)与[采用范围](../msg/review-batch48-scope.md)。

早期原件和作者接受记录中的 B47 pending 是各自保存时的真实状态；后续第47批正式采用单独可核验，不回填这些历史文本。本批仅在该依赖完成以后正式采用。

仍需支付真实临界更新图上的宏观热预算。临界幂指数或振幅、唯一全 mesh 场极限、非高斯性、全 Schwartz 联合矩、OS/clustering、分离点光滑性与完整 Möbius/SCT 均不由本批条件定理得到。尚无该确切模型的反例。
