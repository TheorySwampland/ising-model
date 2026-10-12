# Ising 3.3.8 — batch 40：完整最小奇簇匹配证书消失

日期：2026-10-12 UTC。原始非高斯共形极限问题：**OPEN**。

本批证明，在原模型的方差归一化 Gaussian 源历史下，PM36 的
**整个最小奇簇匹配证书趋于零**。结论覆盖真实 vacuum 标签、
全部奇簇、零质量奇簇，以及在 fresh 删图 FK 抽样前确定的受支配混合探针。
它还控制原历史的 \(o(\sqrt N)\) 增长邻域内所有预选偶标记集合的
fresh 期望最大值。PW38 和 VI39 所需的正匹配均值前提因此不能由
这一证书实现；这些前批的条件推论保持有效。

这是对一个响应下界证书的消失定理。它没有给出真实外部响应或
Ising 方差损失的消失上界，也没有证明标度场高斯或否定原题。

[完整主稿](../work/minimum-parity-matching-collapse-batch-40.md)
保持恢复时的 547 LF 原文；
[完整非作者复核](../msg/review-minimum-parity-matching-collapse-batch-40.md)
覆盖 MC1–MC30 和全部未编号论证，**PASS、必修 0、完整内部独审票 1**。
[恢复形成与实际接收](../msg/formation-minimum-parity-matching-collapse-batch-40.md)
记录 root 于 19:46:03 UTC 完整收审并以编辑身份接受。
这不是缺席原作者的签名。精确版本及逐人读域见
[来源账](../input/batch-40-source-ledger.json)。

## 1. 定理作用于哪个量

固定原临界自由 FK–Ising 法 \(\varphi_E\)，所有存在的最近邻边耦合为
\(\beta_c\)。对固定非零非负可和源 \(w\)，记

\[
 V=G_E(w,w),\qquad F(x)=\sum_yw_yG_E(x,y),\qquad
 F_*=\sup_xF(x),\qquad a_*=\sup_xw_xF(x),\qquad
 n_{\rm eff}=V/F_*^2.
\]

原 completed source history \(h\sim\nu_w\) 保留全部零查询。
其查询边集为 \(K_h\)，真实奇 trail 的访问点集为 \(V_h\)，
删图 \(H_h=E\setminus K_h\) 保留全部顶点。
对角历史时 \(K_h=V_h=\varnothing\)，并保留
\(V(K_h)\subset V_h+B_1\)。

令 \(B_d=\{z:|z|_1\le d\}\)、\(D_{h,d}=V_h+B_d\)。
给定 \(h\)，随后使用 fresh、未作 parity 条件化的 \(\varphi_{H_h}\)。
每个有限偶集合 \(A\) 的所有奇簇 \(C_i\) 都参加完美匹配，
包括 \(M_i=\sum_{x\in C_i}w_x=0\) 的簇。定义

\[
 m_A^H(w)=\min_{\mathcal P}\sum_{\{i,j\}\in\mathcal P}2M_iM_j,\qquad
 e_A^H(w)=E_{\varphi_H}m_A^H(w),
\]
\[
 \Xi_{d,w}(h)=\frac1V
  \max_{\substack{A\subset D_{h,d}\\|A|\ {\rm even}}}e_A^{H_h}(w).
 \tag{1}
\]

无奇簇时成本为零。因每个 proper history 的 \(D_{h,d}\) 有限，
(1) 是有限最大值。
**最大值在 fresh 期望之后取**；没有允许看过 FK 样本再选 \(A\)。

## 2. 固定源的完整上界

对整数 \(R\ge1\)，[MB32](../work/mesoscopic-history-buffer-batch-32.md)
给出

\[
 b_R=|B_R|=\frac{4R^3+6R^2+8R+3}{3},\qquad s_R=4R^2+2,
\]
\[
 \theta_R(w)=\min\left\{1,
       \frac{b_{R-1}a_*+s_RF_*^2}{V}\right\}.
\]

令 \(C(0)\) 是原完整 FK 簇，并记

\[
 p_r=\varphi_E\{\operatorname{diam}_1 C(0)>r\},\quad
 \tau=e^{-12\beta_c},\quad \zeta=\tau/4,\quad
 \kappa=\tau(1-\log2)/4,\quad C_{\rm lin}=2/\tau.
\]

原临界自由 FK 无无限簇，故 \(p_r\downarrow0\)。
这里明确使用临界连续性输入，不假设一臂幂律、平均簇大小有限
或任何定量尾速率。

本批的统一估计为：对每个整数 \(d,r,m\ge1\)，

\[
 \boxed{\quad
 0\le E_{\nu_w}\Xi_{d,w}
 \le \min\left\{1,\,
 \frac{C_{\rm lin}m}{n_{\rm eff}}
 +2\sqrt{\theta_{d+r}(w)}
 +\sqrt{3\bigl(e^{-\kappa m}+p_r/\zeta\bigr)}
 \right\}.
 \quad}
 \tag{2}
\]

(2) 无需 \(|K_h|\)、\(|V_h|\)、\(|A|\) 或历史寿命的矩。

## 3. 为什么整个标记族都受到控制

证明保留原概率与实际簇源质量，包含以下相接步骤。

1. 对任意匹配逐对用 \(2ab\le a^2+b^2\)，得到
   \(m_A\le S=\sum_C M(C)^2\)；因此 \(e_A\le V_H\le V\)。
   在有限图上沿非负源方向使用 GHS，再用 FK 条件染色和 Jensen，
   得到 \(E_HS^2\le3V_H^2\le3V^2\)。
   上界 1 控制归一化 fresh 均值，不是 raw 配置成本的上界。

2. 若 \(k=|A|>0\)，取较大的格点二分颜色类，至少有 \(k/2\) 个标记。
   它们的 incident stars 边不交，即使可以共享邻点。
   每个 star 在此前信息下全关闭的条件概率至少为 \(\tau\)。
   反复条件期望给出真实生成函数界，使 singleton 奇簇数少于
   \(\zeta k\) 的概率至多 \(e^{-\kappa k}\)；没有假定 stars 独立。

3. 直径大于 \(r\) 的奇簇数至多被逐标记簇事件计数，其期望至多
   \(kp_r\)。Markov 与上一步合并表明：除去概率至多
   \(e^{-\kappa k}+p_r/\zeta\) 的事件，大奇簇都能各配一个不同 singleton。
   剩下的奇簇数量为偶数，全部是小簇，可以继续配完。

4. 每对都有一个小簇，所以该匹配成本至多 \(2\sqrt{S_{\rm sm}S}\)。
   因 \(A\subset V_h+B_d\)，整个小奇簇均在 \(V_h+B_{d+r}\) 内。
   定义原 covariance 质量
   \[
     T_{h,R}=\sum_{x\in D_{h,R},\,y}w_xw_yG_E(x,y).
   \]
   FK 比较给 \(E_HS_{\rm sm}\le T_{h,d+r}\)。
   好事件用 Cauchy–Schwarz，坏事件用实际概率及上面的二阶矩，
   因而
   \[
    e_A^{H_h}\le2\sqrt{VT_{h,d+r}}
       +\sqrt3V\sqrt{e^{-\kappa k}+p_r/\zeta}.
   \]

5. 对 \(k\le m\) 使用 [PMB37](../work/linear-parity-matching-budget-candidate.md)
   的线性预算 \(e_A\le C_{\rm lin}kF_*^2\)。
   对 \(k>m\) 用上一步；所得同一上界适用于所有预选 \(A\)，
   无需对集合数目作 union bound。
   最后 MB 的原概率逐点命中估计通过正项 Tonelli 给
   \(E_{\nu_w}T_{h,R}\le V\theta_R\)，再用 Jensen 得到 (2)。
   这是直接控制原 covariance 质量，没有反转 near-response 上界。

## 4. 全部实 Gaussian 尺度和真实 vacuum 证书

保留 \(g_N(x)=e^{-|x|^2/N^2}\)、\(A_N^2=G_E(g_N,g_N)\)、
\(w_N=g_N/A_N\)、\(V_N=1\)，所有实 \(N\ge4\)。
[PB18](../work/pinned-prefix-budget-batch-18.md) 与 MB 给

\[
 F_{*,N}^2\le(c_{\rm eff}N)^{-1},\qquad
 a_{*,N}\le(c_GN^3)^{-1},\qquad c_G=e^{-3/2}(3/4)^3 .
\]

将这些量代入 (2)，选 \(m_N\to\infty,\ m_N=o(N)\) 以及
\(r_N\to\infty,\ r_N=o(\sqrt N)\)，便得到

\[
 \boxed{\quad
 d_N\ge1,\ d_N=o(\sqrt N)
 \quad\Longrightarrow\quad
 E_{\nu_N}\Xi_{d_N,w_N}\longrightarrow0 .
 \quad}
 \tag{3}
\]

结论同时给 \(L^1(\nu_N)\) 与原概率收敛，覆盖全部实尺度，
没有抽取子列。固定 \(d=1\) 时可以取
\(m_N=\lfloor\sqrt N\rfloor,\ r_N=\lfloor N^{1/4}\rfloor\)；
显式项是 \(O(N^{-1/4})\) 加指数余项和
\(O(\sqrt{p_{r_N}})\)。最后一项没有声称幂速率。

[PM36](../work/parity-cluster-matching-response-batch-36.md) 的真标签律仍为

\[
 q_K(B)=\frac{t^{|B|}g_{\partial B}^{H}}
                  {\sum_{B'\subset K}t^{|B'|}g_{\partial B'}^{H}},
 \qquad t=\tanh\beta_c,\quad H=E\setminus K.
\]

每个 \(\partial B\subset V(K_h)\subset D_{h,1}\) 都在 (1) 的范围内。
对 \(0\le f,g\le w_N\)，在标量最优匹配上计算即可得
\(m_A(f,g)\le m_A(w_N)\)。
因此，探针允许依赖 \((h,B)\) 或另一个 pre-FK seed 时，仍有

\[
 E_{\nu_N}\sum_Bq_{K_h}(B)
       E_{\varphi_{H_h}}m_{\partial B}(f,g)\longrightarrow0.
 \tag{4}
\]

raw mixed cost 也在实际 \(\nu_Nq_K\varphi_H\) joint law 下依概率趋零，
这是由非负性和 Markov 推出。

若要同时使用 \(\mathcal M_K(f,g)\le R_K(f,g)\le L_K(f,g)\)
这一单一响应比较，探针仍须在标签抽取前由 \(h\) 固定。
不把该比较推广到任意 label-dependent 探针。
无论哪一范围，(4) 都只表明此最小证书无法提供正宏观响应下界。

## 5. 极限、来源与接收边界

先固定有限 \(K,A\) 与有限源支持，在有限自由子图证明。
有限个标记和源点的连接由有限路径见证，故 free exhaustion 下
有限分区稳定；匹配函数不必本身单调。
随后在固定可和源下截断，以 \((\sum w)^2\)、\((\sum w)^4\)
和上述更强矩预算通过极限。之后才按原 proper history 积分，
最后选择随 \(N\) 增长的参数。

临界簇有限性采用
[Panis v2 §1.1](https://arxiv.org/html/2406.15243v2#S1.SS1)
的精确参数与 wired 磁化关系，并由 free domination 得到原自由态结论。
root 与审者还分别检查了
[ADCS, arXiv:1311.1937v3](https://arxiv.org/pdf/1311.1937)
中的模型约定、连续性定理与最近邻三维适用范围。
二人实际 primary 读域在形成/审稿中逐项记载；没有声称全文审读或重新证明
这篇 33 页原论文。本报告作者没有继承他们的 primary 阅读。

PB 的原完整 covariance spectral 输入、有限非负场 GHS，
PM/PMB 的精确原法与匹配定义，以及 MB 的原历史命中界是已审前件。
NG 的 susceptibility 下界、VI39 的计数集中、PW38 的窗口界和
后续 B41 都不是本批证明前件。
PW/VI 只用于说明被排除的正证书前提，不据此推出窗口概率本身消失。

恢复稿署名 linear_response，原作者当前缺席。
matching_audit 是唯一完整非作者审者；root 已实际整篇接收其审稿，
仅以研究负责人的编辑身份接受。
本报告作者 publication_reconcile 完整读主稿547、审稿456、
形成180及原题18后作整合，未修改数学稿，也不增加独审票。
本文及来源账完成后的实读与身份核验另行记录。
本次恢复、审查和整合的数学模拟、枚举、CAS 和可执行证明程序均为 0；
Python 仅经 uv run 作文档核对。原稿较早的执行声明仍归原作者，
不补造缺失的执行日志。

## 6. 实际上一批与下一项研究义务

[实际 B39 回执](../msg/publication-batch-39.json)记录：
bf34186611504c9fef7cb4314d176889d339b5f3 已于
2026-10-12 19:45:44 UTC 完整核验，实际父为
3eb3d58549aee5881c614e68da21b0e46af30493。
8 文件共 261,035 bytes、3,606 LF，全部不可变正文、blob、
实际父差与 main 核对成功；根和 research 的外部条目、
十三个其他 unit 子树均保持不变。
距 B38 的 49 个并发提交完整保留；compare 达到 300 条上限，
完整外部路径数仍未知。第一次候选在 ref 写入前遇正常并发前移，
按新实际父重建后唯一一次非强制 expected-parent 更新成功。
没有缓存清理或认证变更。

B40 的父提交、commit 和发布核验尚待实际发生，不能由前批回执预填。

研究下一步应直接约束真实 parity 条件化造成的完整簇源质量增量，
或找到能控制真实 \(R_K\) 的其他可观测量；最小配对成本已被 (4) 排除。
[原题](../input/problem.md)的固定 \(\Delta_\sigma,c\)、全实网格全序列场极限、
全部 Schwartz 混合矩、非高斯性、完整 OS/聚类、光滑离对角相关函数、
归一化二点函数及 Möbius/SCT 协变仍未得到证明或严格否定。

