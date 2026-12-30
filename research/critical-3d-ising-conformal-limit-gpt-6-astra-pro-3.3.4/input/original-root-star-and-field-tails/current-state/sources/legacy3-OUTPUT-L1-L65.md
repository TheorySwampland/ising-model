# 研究状态

日期：2026-10-12。当前为第十七批，从已同步的 5bde89b9 开始，起始工作树干净。恢复时已再次完整阅读 [ENTRY](../../../../ENTRY.md)，保留 [固定题面](../../../problem.md) 的完整目标。上一批的均匀能量、增长体观测与局部偶融合构成实质进展。本批将融合行为推进到同一原亏损控制的显式宽度，取得完整体记录在亏损负幂窗口的源预测及其强度趋于无穷的连续极限，还证明 susceptibility 尺度的实际亏损时钟、四荷分量的 connected 局部相遇比较和有限 cylinder 的热矩阵元桥接。**本批未判定 \(A_c\) 的符号；完整联合命题尚未解决，完成一个研究批次不等同于达成目标。**

## 完成条件

| 原题要求 | 当前证据 | 判断 |
| --- | --- | --- |
| 指定 \(\mathbb Z^3\) 最近邻、零场、临界自由无限态 | 本批原模型推导均保持该状态；有限图和改变 Hamiltonian 的结果另行注明 | 模型未替换 |
| 存在固定 \(\Delta_\sigma\in(1/2,1)\) 和固定 \(c>0\) | 已证明 Coulomb 端点振幅 \(A_c\ge0\) 存在；其是否为零及零分支的异常指数、幅度仍未知 | 未完成 |
| 全部实网格 \(a\downarrow0\) 的 \(\mathcal S'\) 场律收敛 | 经典 \(\Delta=1/2\) 归一化已有完整 Gaussian-or-zero 极限；原题允许范围内的非退化场尚未构造 | 未完成 |
| 任意阶实 Schwartz 混合矩收敛 | 经典归一化已有全部矩收敛；原题的固定异常归一化仍未确定 | 未完成 |
| 至少一个非高斯边缘律 | 真实局部插入与原能量已有正全自旋重叠，负 clock 项有原亏损上界；投影后的非二次正下界及原 native 宏观容量下界仍缺失 | 未完成 |
| 完整 OS 性质，包括欧氏不变、反射正性和聚类 | 继承 tangent 与奇偶聚类结果保留其量词；原题的完整场仍未构造 | 未完成 |
| 光滑分离点函数、单位 Riesz 二点和全部 Möbius 协变 | 分离点解析性有继承证明；次二次信息判据仍未支付，优化正包络也有二次代价。固定归一化与全律相似协变仍缺失 | 未完成 |
| 或：严格否定确切模型与存在量词 | 若 \(A_c>0\)，已证明原题全部允许指数均不紧；尚未证明这一前提，故没有实际否定 | 未完成 |

这份逐项判断是完成审计的当前结果：证据不足以将目标标记完成。工作仍在推进，不存在需要 Owner 补充资料才能继续的已确认阻塞。

## 第十七批显式融合与原四阶抵消

[定量融合](../../../../../critical-3d-ising-conformal-limit-3/work/quantitative-fusion-response.md) 保持原临界态、原块平均
\[
m_R(x)=R^{-3}\sum_u\rho((u-x)/R)\sigma_u,
\qquad
W_{N,R}=N^{-2}\sum_xh(x/N)
\bigl(m_R(x)^2-E m_R(x)^2\bigr),
\]
以及一个固定正 envelope 的 raw classical deficit
\(d_N=-\kappa_4(N^{-5/2}\sum g(x/N)\sigma_x)\to0\)。新的确定性常宽管只含 \(O(R)\) 个顶点和 incident edges，同时保持二顶点连通性。准确双副本／FK completion 因此将两对源自旋的远距 covariance 交给两条 native 边，代价为 \(e^{CR}\)，而非填满三维盒的 \(e^{CR^3}\)。不同颜色的任意入口都由 Menger 重接，完整簇权重和条件 normalizer 保留。

近处 pairing 方差为 \(O(R^{-2})\)，远处使用前批原能量行和速率，得到
\[
\boxed{
E W_{N,R}^2
\le C\left[\frac RN+e^{C_0R}(N^{-1}+d_N^{1/7})\right].
}
\]
令 \(L_N=\log(1/d_N)\)。Contact 下界 \(d_N\ge cN^{-7}\) 支付全部实数尺度，并给出明确宽度
\[
\boxed{
R_N^-={L_N\over14C_0},\qquad
E W_{N,R_N^-}^2\le C[L_N/N+d_N^{1/14}]\to0.
}
\]
另一端先用完全相同的 lattice covariance 构造 Gaussian comparator。正 Wick 余项与原二次系数的 cap 给每个固定阶数
\[
\left|E W_{N,R}^p-E(W_{N,R}^{\mathrm G})^p\right|
\le C_p d_N(N/R)^{3p}.
\]
实际 centering 的各次幂已显式支付。对任意 \(R\to\infty\)、\(R/N\to0\)，Gaussian comparator 的精确 cell covariance 在 Hilbert–Schmidt 范数中趋于 Coulomb 核；无需原二点收敛速率，也没有变宽 Riemann 误差。故同一明确宽度
\[
\boxed{R_N^+=Ne^{-\sqrt{L_N}}}
\]
使原 \(W_{N,R_N^+}\) 按场边缘律及全部固定阶矩趋于
\(W(h)=\langle:\!\mathsf G_{A_c}^{2}\!:,h\rangle\)。

两种宽度还定位了原四阶张量的一份实际抵消。若 \(a_{uv}\) 是原块平方的二次系数，则
\[
\mathcal H_{N,R}=-\sum_{u,v,s,t}a_{uv}a_{st}U_4(u,v,s,t)
=\operatorname{Var}W_{N,R}^{\mathrm G}-\operatorname{Var}W_{N,R}.
\]
在 \(A_c>0\) 上，它于 \(R_N^-\) 趋于
\(2A_c^2\iint h(z)h(w)|z-w|^{-2}\,dz\,dw>0\)，于 \(R_N^+\) 趋零。这里的权重集中于两对靠近的格点，不能替换成原光滑源的四次张量积，因而不提供原整体亏损的正下极限。两段之间的范围仍未控制。已有更强的 scalar native-capacity 下界 \(\delta_N\gtrsim1/\log N\) 没有被重复报告为新结果。

