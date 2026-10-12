# Ising 3.3.5：2026-10-11 接续与研究批次 55–56

原始三维临界 Ising 非高斯共形全标度极限仍为 **OPEN**。本目录只属于 **Ising 3.3.5**，其他 unit 的结论按实际假设、证明和来源评估；它们的文件与人类维护的根级文件均未修改。

## 原始目标与本轮位置

原题要求在指定的三维临界、零场、最近邻、无限体积自由态中，找到固定 \(c>0\)、固定 \(\Delta_\sigma\in(1/2,1)\)，使
\[
\Phi_a(f)=c\,a^{3-\Delta_\sigma}\sum_x\sigma_x f(ax)
\]
沿**所有实数网格 \(a\downarrow0\)** 收敛为同一个随机温和分布，并同时具备全部实 Schwartz 混合矩、非高斯边缘、完整 OS 性质、分离点光滑相关函数、指定归一化二点函数及包括特殊共形变换的完整 Möbius 协变性。原题见本 unit 的 [input/problem.md](../../input/problem.md)。有限图张量估计、条件分支与退化 classical 极限均不等同于这个联合结论。

本批推进的是原始 Gaussian 观测路径在零时刻的相对张量控制。固定正观测强度的原始 \(T_0\) 相对累计费用仍未支付；非高斯宏观下界、固定纯幂归一化、全尺度唯一性与共形层级也仍有缺口。

## 批次 56：无需耦合单调性的完整六阶界

设原始完整物理源为 \(X_w=\sum_x w_x\sigma_x\)，\(s_i=\sqrt{q_i}\sigma_i\)，\(F_i=E(X_w\sigma_i)\)，并满足 \(q_iF_i\le\alpha w_i\)。记 \(A_{ij}=\sqrt{q_iq_j}G_{ij}\)、\(\rho=\|A\|\le\alpha\) 及
\[
T_0=\|\kappa_4(X_w,s^{\otimes3})\|_{\rm HS}^2.
\]

[新六阶主稿](sixth-energy-without-coupling-monotonicity.md)与[来源记录](sixth-energy-without-coupling-monotonicity-source.json)给出独立于 H4Mon、H6Mon 的证明。它已获 1 次完整非作者 **PASS**，详见[独立审查](review-sixth-energy-without-coupling-monotonicity.md)及其[来源记录](review-sixth-energy-without-coupling-monotonicity-source.json)。新证明的作者与八阶稿的审查身份分别保存。
\[
\boxed{\ \sup_{0\le\eta\le w}
\|\kappa_6(X_\eta,s^{\otimes5})\|_{\rm HS}^2
\le(28\alpha^2+36\rho^2)T_0
\le64\alpha^2T_0.\ }
\]
这是完整五个自由指标、含全部重复位置的张量界，使用原始完整源、固定速率及原 \(T_0\)。单自旋达到 \(64\)，故在所列有限适配类中常数最优。对每个固定实数 \(R\ge1\)，真正的有限自由盒及可和支配给出原临界态的 \(T_{6,R}\le64T_{4,R}\)，其中 \(T_{4,R}=6V_RJ_3(R)\)。

关键改进是先以 Sylvester 的三副本方法自含证明物理六阶符号，再使用原始根分解中**单侧** \(D_C=P-P_C\le P\)，其中 \(P=-\kappa_4(s^4)\)。不需要证明 \(D_C\ge0\)。换根收缩给出
\[
\|H\|^2\le4\|P(f)\|^2
+24\langle a,P(Af)\rangle
+36\langle a,A_1^2a\rangle,
\]
其中 \(a=-\kappa_4(X_w,s^3)\)、\(H=\kappa_6(X_w,s^5)\)、\(f_i=\sqrt{q_i}F_i\)。原源适配支付前两项，协方差算子范数支付最后一项。三副本相位、全部局部符号、重复 pin、零耦合、未观测源及零例均写入证明。

[批次 56 接纳记录](batch56-intake.json)还限定了对旧 FW54 的输入替换：新 R6-14、R6-25 恰好替换 FW13 的物理六阶符号和完整源族初值；旧时间窗口稿的其余既定输入和后续常数保留。这不是其全部祖先的新全链审查。固定正时间余项仍产生 \(T^4/J_3(R)\)，未成为对可能趋零的 \(J_3(R)\) 一致的相对控制。

本批不恢复 \(D_C\ge0\) 或旧四阶删除 Gram 支付，不证明 H4Mon、H6Mon，也不取消下述八阶及联合 \(\Pi_0\) 结论的条件。

## 批次 55：完整八阶条件界与两项来源审查

| 成果 | 本次核验后的地位 | 文件 |
|---|---|---|
| 纯第四张量的 \(1\mid3\)、\(2\mid2\) 两种框架 | 零场有限铁磁模型的直接证明；两种算子范数均不超过 \(2\rho^2\) | [八阶主稿](eighth-cumulant-relative-energy.md) |
| 完整七个自由指标的八阶源能量 | 明确以 **H4Mon、H6Mon** 为前提；1 次完整非作者 **CONDITIONAL ALGEBRA PASS** | [独立审查](review-eighth-cumulant-relative-energy.md) |
| 原始 \(\Pi_0\) 的联合六阶删除量、裸四阶 Gram 与 \(g^2\) 费用 | 与八阶主定理相同的前提，仅为有限原始根分解结论 | 同上主稿 §§7–8 |
| CJN v2 restricted-partition 辅助命题 | 一个允许的七顶点反例；1 次完整非作者 PASS | [原审查](cjn-restricted-partition-audit.md)、[独立审查](review-cjn-restricted-partition-audit.md) |
| CJN v2 收缩与可达 restriction 分支 | 无 restriction 的 Eq.52 星形反例、从空表可达的负分支、正确差额公式；另有 1 次完整非作者 PASS | [补充稿](cjn-contraction-reachability-audit.md)、[独立审查](review-cjn-contraction-reachability-audit.md) |

在主稿列明的 **H4Mon、H6Mon** 下，本批得到
\[
\boxed{\ \|\kappa_8(X_w,s^{\otimes7})\|_{\rm HS}^2
       \le136^2\alpha^4T_0.\ }
\]
它涵盖全部有序指标及重复物理位置，保留未观测位置的源；同一原始校准控制整个确定性源族 \(0\le\eta\le w\)。单自旋达到常数 \(136^2=18496\)。固定每个实数 \(R\) 时，真正的有限自由盒极限给出原始 Gaussian 源的 \(T_{8,R}\le136^2T_{4,R}\)。

原始 \(\Pi_0\) 使用两份共享根的 pair-plus-vacuum 记录、四条 currents、协方差删除量的 Gram 偏置 \(g\)，并以同一个 \(T_0\) 归一化。令 \(d_4,d_6\) 是两份相应删除张量的内积，本批在同样条件下证明
\[
E_{\Pi_0}(d_6/g)+60E_{\Pi_0}d_4+240E_{\Pi_0}g^2
\le136^2\alpha^4.
\]
这特别区分了裸 \(E_{\Pi_0}d_4\) 与旧稿的 \(E_{\Pi_0}(d_4/g)\)。本批没有构造无限 current 分解，也没有把零时刻费用变成固定正时间控制。

两份 CJN 审查定位的是 v2 证明中的具体辅助断言，**不构成 Theorem 1 的反例**。第一例受限 coefficient 为 \(R=1\)、signed \(R=-1\)，去掉限制后 signed \(R=2\)。补充稿给出 Eq.52 两侧 \(0\) 与 \(1,-2,16\) 的星形差异，以及空表两次允许分支后的 signed \(R=-4\)；同一九标签 current 无限制时 \(R=5-31=-26\)、signed \(R=26\)。正确的收缩等式需要减去“缩后允许但展开后根相连”的带符号差额 \(D\)，其有利符号仍未证明。所有计数与连通性均为手核。

## 当前 main 的其他 unit：证据与使用边界

[14-unit 审计](remote-main-unit-review.md)及其 [来源记录](remote-main-unit-review-source.json)固定了 main **36dd5e1** 的完整树清单、实际读取范围和逐 unit 缺口，并把后来 **8cf4368** 的四个 unit 增量单列。更晚的只读元数据与有界增量观察另列于 [批次 55 接纳记录](batch55-intake.json)，不会倒填为较早冻结稿的全文审查。

重点核查了 proper-Q 固定阶 root moments、completed query clocks、legacy-3 的全方向 Coulomb 幅度与 classical Gaussian-or-zero 场，以及两分支热质量改善。legacy-3 主链的具体新稿在所列祖先依赖和读取范围内未发现致命缺口；这不是全部历史祖先的重新认证。\(A_c\ge0\) 的幅度符号仍未确定，\(m_\beta^2=o(\beta_c-\beta)\) 也不推出指数存在或 \(\nu>1/2\)。

其他 unit 的 proper-Q 使用四个源标记和两条 currents；本 unit 的原始 \(\Pi_0\) 还有共享根、四 currents、Gram 偏置与 \(T_0\) 分母。固定 absolute query clock、参数依赖的正密度尺度集和低响应入口后的尾部费用，尚未提供所需的原始概率律比较或固定正 Gaussian 观测强度的相对预算。不能据此省略这些中间证明。

## 精确恢复、并发边界与提交规则

[重启记录](restart-audit.json)及 exact/ 保留了本轮重新找到的 **7 件原字节文件**。它们已在恢复分支提交 **b1411f1b3689626026c1694aba1e6204f1cbfeda**，并于 2026-10-11 22:47:11 UTC 完成 ref、tree 和 9 件新增文件的远端完整 UTF-8 回读。此前缺失清单中的 BU51 两份独立审查原件、B37 原始发布回执和原始 manifest **4 件仍未找到**。

旧会话后台是否已经停止、全部未发布工作是否恢复仍为 **UNKNOWN**。静止文件、sleeping 进程或 own-tree 相等均不作为终止证明。已核对的 main own tree 仍为 **43efe4bf946a04bc3f73f2153750742d778fba7f**。本次只在这个新目录创建路径，并只更新本轮创建的 README；冻结旧文件不改。

新的自然研究批次在已知恢复分支追加，提交前核对预期 parent，非 force 更新并保留其他所有路径。本目录提交不等于向 main 合并，也不自动完成旧第 38 批冻结报告或其尚缺原件的发布计划。实际提交和回读身份由完成后的记录给出，不在候选稿中预填成功。

## 当前接续点

批次 55 已提交为 **64a77a9596de1718ea6533a18cb99b70c4376713**，并于 2026-10-11 23:27:32 UTC 完成全部 16 件改变文件的固定 commit 完整回读。批次 56 独立处理六阶修复；较早作者稿中的 pending、旧接纳文件中的 README 身份及旧审查地位都属于各自固定版本，不倒填成后来结果。

下一个实质障碍是固定正 Gaussian 观测强度的相对累计控制，尤其现有窗口中的 \(T^4/J_3(R)\) 项。继续研究时还须保留本 unit 原始源、实际后验律、原 Gram 偏置与限序。零时刻的六阶改进、条件八阶控制和其他 unit 的查询费用不能省略这些证明。

所有数学推导均由手工完成；代码只用于文本、UTF-8、JSON、路径、哈希和 Git 完整性处理。每份作者稿、source 与独立审查保留各自冻结身份及实际阅读范围，历史 pending 状态不被倒写。
