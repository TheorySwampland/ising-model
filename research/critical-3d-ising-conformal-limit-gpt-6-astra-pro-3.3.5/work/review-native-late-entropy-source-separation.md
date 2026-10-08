# NE 完整非作者审查：实际 native 的晚时微观信息与源响应

2026-10-08 UTC。Ising 3.3.5，第十九批。审查者：peer_survey_b。结论：**PASS，NE1–19 未发现必改数学、归一化或范围问题**。这是非盲完整非作者审查；审查者没有参与 NE 的开发。审查者曾参与既有 FNC 和 NPG 的作者工作，以下明确把它们作为已发表输入重新检查其适用范围，不将审查者对旧输入的作者角色登记为那些旧稿的新独审。

审查对象为 [native-late-entropy-source-separation.md](native-late-entropy-source-separation.md) 的完整冻结稿：22,431 bytes，449 LF，SHA256 `c5d3187c9ccc389ed6d44b02d894931c7bf576a1986b23da9500dce71ebecd3c`，Git blob `abd0191be522147fce6f2a3a04bdc6153f17d2f0`。该完整本地身份已独立核对。采用的已发表源快照为 `d6e49bf6cbf0a49368a5a4377ae7918d8b62261c`。本审查不预先认证新稿已远端提交。

## 1. 审查范围与先有归属

完整读取 NE 六节及来源表，逐式重建 NE1–19。直接重新读取 RC 全文、TI 全文、NPG 全文、FNC 的两过滤漂移/条件协方差/过程证明及固定尺度 passage，另核 GN7–9 对任意共同实场和 pins 的具体 covariance 输入。PC 第6–8节的原 source、既有 endpoint event、径向路径顶点与容量接口直接读取；本审查没有重新认证 PC 的 gate 稿件部分。未重新审查外部 DSS 双重归纳证明或整个原 current finiteness 祖先链。本文新增的一点 Gibbs 条件化和 Brownian likelihood 计算在下面独立重建。

先有的路径事件与径向 transversal 归属于 3.3.4 PC23–27 和更早的 3.3.2 native path 定理；本稿使用 RC2 的既有同一 SQ 列表作重构，未要求把两个独立抽出的列表相交。TI 已有 trace/entropy 恒等式，NPG 已有线性 MMSE、分别过滤的 Doob 尾和 covariance 差平方积分尾。NE 的新增内容是实际临界最近邻实验中，时间等于原 \(\lambda_R\) 后仍保留 \(cR\) 微观条件熵的证明，以及它与这些既有源响应尾预算在同一实验中的组合。附带的 \(s<1\) 径向路径 Riesz 界被准确标为旧机制推论。

## 2. 原 law、同一 SQ 和非加权 native 几何

NE 的 \(U,S\) 是单条原 sourced current 的 marked odd 记录，端点密度始终为 \(w_aw_bG(a-b)/V_R\)，重复端点保留物理根。\(A_R=S\cap B_{b_0R}\) 是其确定规则截断。新原自旋和 Brownian 噪声与整个 metadata 联合独立；硬值 \(\sigma_{A_R}\) 才作为额外观测。这是原 native 实验，没有把 independent sourced-plus-vacuum 的 complete 分量代入 \(S\)，也没有按 query loss、容量、相交或熵重新加权。

NE6 的两式分别由
\[
 F_R(a)\le\lambda_R,\qquad
 V_R\ge\lambda_R\sum_iw_i^2,
 \qquad
 \sum_aw_aw_{a+z}\le\sum_aw_a^2
\]
得到。第二个卷积比较是平移后的 \(\ell^2\) Cauchy–Schwarz，不遗漏完整 Gaussian 源的尾部。RC8 的局部包络含对角项，对 \(|z|_\infty\le R\) 求三维壳和给 \(\chi_d/\lambda_R\le C((d+1)/R)^{3/2}\)。先固定大 \(K\) 处理原端点边缘的 Gaussian 尾，再固定小 \(u>0\)，两个坏事件各不超过 \(1/4\)，故 NE7 的原概率至少 \(1/2\)。不需要事件独立。

在这个事件上端点不同，原 odd 源分量中的路径跨越从 \(a\) 起的每个整数径向壳。不同壳上的第一顶点是不同点，且都位于 \(B_{(K+1)R}\)。因此 NE8 给的是原未加权 \(P(|A_R|\ge\lfloor uR\rfloor+1)\ge1/2\) 及 \(E|A_R|\ge cR\)。它不声称全部 native 分量位于该盒，也不把一个 loss-weighted query index 当作路径长度。固定 \(R\) 时原 complete native law 先由既有有限源/自由外盒 passage 建立，随后才使用已构造的路径；没有跨尺度一致 localization 的隐藏要求。

## 3. NE9–13：晚时熵下界的独立重建

先条件于 \(U=u\)，使 \(A=A_R(u)\) 成为确定有限集合。按任意确定次序写条件熵链式公式。每一项继续条件于其余所有自旋只会减小熵，因此
\[
 H(\sigma_A\mid\mathcal G_t,U)
 \ge \sum_{i\in A}
 E\,h_2\bigl(P(\sigma_i=+1\mid\sigma_{i^c},\mathcal G_t,U)\bigr)
\]
成立；再对 \(U\) 积分给 NE9。这里右侧是实际条件熵函数的平均，没有把 conditional entropy 的随机版本与其平均混淆。

给定所有其余自旋，最近邻 DLR 一点条件律的场为
\(h_i^0=\beta_c\sum_{j\sim i}\sigma_j\)，故 \(|h_i^0|\le6\beta_c\)。给定这些自旋后，其他坐标的 Gaussian drift 已固定，独立噪声不再提供关于 \(\sigma_i\) 的信息。本站 Brownian path 的 likelihood 为
\(\exp\{\sqrt{q_i}\sigma_iY_i(t)-tq_i/2\}\)，其 spin-dependent 部分只依赖终点。因此后验场准确为
\(h_i^0+\sqrt{q_i}Y_i(t)\)，而非把系数误写为 \(q_iY_i(t)\) 或遗漏 \(\sqrt{q_i}\)。这重建了 NE10。

在所规定的时间 \(t=\lambda_R\)，有 \(tq_i=w_i\le1\)。在原生成概率空间中，事件 \(|B_i(t)|\le\sqrt t\) 以固定正概率 \(p_*\) 发生，并独立于原 spins 和 metadata。在此事件上
\[
 |h_i^0+\sqrt{q_i}Y_i(t)|
 \le 6\beta_c+tq_i+\sqrt{tq_i}\le6\beta_c+2.
\]
有限的原 \(\beta_c\) 使 NE11 定义的 \(h_*>0\)。条件于任意固定 \(U=u\)，每个被选点的熵函数平均均至少 \(h_*\)；故 \(H(\sigma_{A_R}\mid\mathcal G_{\lambda_R},U)\ge h_*E|A_R|\ge cR\)。不要求被选点的噪声事件共同发生，也不要求不同点自旋独立。尤其不能在已条件于 Gaussian 输出之后继续声称该事件独立；作者没有作这种替换。

NE13 是 TI 有限硬 pattern 熵耗散的尾区间版本。固定 \(R\) 时 pattern space 至多 \(2^{|B_{b_0R}|}\)，熵有限；有限观察窗下 posterior 熵的漂移为 \(-\mathcal T_A/2\)。增加观察窗时，条件概率收敛，熵有统一有限上界，而 integrand 可由 \(4\sum_iq_i\) 支付每个有限时间区间。再令终时趋于无穷：全部 \(q_i>0\)，逐坐标 \(Y_i(t)/(\sqrt{q_i}t)\to\sigma_i\)，所以有限硬 pattern 最终被恢复，余熵趋零。由此确得
\[
 \int_T^\infty\mathcal T_A(t)\,dt
 =2H(\sigma_{A_R}\mid\mathcal G_T,U).
\]
此处不存在两个无穷熵相减。代入 \(T=\lambda_R\) 得 NE4 第一行。

## 4. NE14–17：同一晚时区间的源响应上界

源始终为 \(F=X_R/\sqrt{V_R}\)。审查直接计算 NE14 的线性观测估计器：信号部分正好等于 \(F\)，独立噪声平方和为
\[
 \frac1{T V_R}\sum_i\frac{w_i^2}{q_i}
 =\frac{\lambda_RW_R}{T V_R}\le\frac{K_0}{T}.
\]
固定 \(R\) 时信号绝对收敛，噪声在 \(L^2\) 收敛。\(V_R\ge\lambda_R\sum_iw_i^2\) 给共同有限 \(K_0\)，没有从一个未经控制的谱逆矩推断 MMSE。

增加 \((U,\sigma_A)\) 只减小平均 MMSE。分别在各自 filtration 中，对两个 posterior martingale 使用 Itô 等距、最终恢复 \(F\)，得到两条 covariance-square 尾积分等于各自 MMSE。随后才用 \((a-c)^2\le2a^2+2c^2\)，所以 NE15 中的常数为 \(4K_0/T\)，没有对实际 covariance 差使用不存在的硬集合单调性。

同样，每一条自身 filtration 的 martingale 从时间 \(T\) 起有 Doob 常数 4；加上终值残差的 \(L^2\) 三角不等式给常数 9。将两条过程与共同终值 \(F\) 比较，再相减，给 \(36K_0/T\)。较小 posterior 未被误当作较大 filtration 的 martingale。有理时间有限网、有限终时递增及既有连续版本足以通过 supremum，不假设观察窗投影随时间一致收敛。

这些估计对每个固定 \(R\) 的每个有限 \(T>0\) 成立，因此可以逐尺度取 \(T=\lambda_R\)，无需额外收敛速度。NE4 第二、三行不需要 \(\delta_R\to0\)。熵尾积分有限且至少 \(cR\)，故 NE17 的比值界 \(C/(R\lambda_R)\le CR^{-5/2}\) 方向正确；它排除作者所写的该晚时窗口上的固定正比例 transfer，没有推出源信息正幅度。

## 5. NE18–19：硬子记录的全过程 passage

对每个确定时间，\(\mathcal K_t^A\subseteq\mathcal K_t^S\)，条件期望塔给 \(Z_A=E[Z_S\mid\mathcal K_t^A]\) 与 \(J_A\le J_S\)。独立 metadata 保证 \(E[F\mid\mathcal G_t,U]=E[F\mid\mathcal G_t]\)。NPG5 的规范化原 native gain 上界因此给 \(J_A(t)\le\theta_R+td_R\)。\(d_R\) 是另一个独立原 complete-component 质量 law 与其谱混合的确定 \(W_1\) 误差；这里未将它当作观察后的随机选择，也未把其 \(d_R\to0\) 归因于单独一个第四 cumulant 的形式小量。

关键是作者随后在子记录自己的 filtration 中重建 SDE，而非把上述逐时投影移过期望内的 supremum。审查采用 \(b_i=w_i/\sqrt{V_R}\) 重写该计算。条件于 \((U,\mathcal G_t)\)，令 \(R_{ij}=E[d_i^A d_j^A\mid U,\mathcal G_t]\)。共同背景下 pin 单调性与 FKG 给 \(R_{ij}\ge0\)，而 \(Z_A=\sum_i b_i d_i^A\)。GN9 的任意共同实场 covariance 输入给
\[
 0\le c_i\le F_R(i)/\sqrt{V_R},\qquad
 0\le q_i c_i\le b_i.
\]
因此系数逐项比较确得 \(0\le E[Z_A\beta_A]\le J_A\) 及 \(E\beta_A^2\le J_A\)。这一结论依赖 GN/DSS 的具体场统一上界；FKG 本身只支付 \(R_{ij}\) 的符号，作者的来源表对此已经区分。

真实漂移的符号为负，故
\[
 J_A'=\mathcal B_A-2E[Z_A\beta_A].
\]
积分、丢掉非正的 \(-J_A(0)\)，并代入 \(J_A(t)\le\theta_R+td_R\)，给 NE19 第一行的 \((1+2T)\theta_R+(T+T^2)d_R\)。将过程分成初值、martingale 和漂移，分别平方预算为 \(3J_A(0)\)、\(12\int_0^T\mathcal B_A\) 和 \(3T\int_0^TJ_A\)，即得第二行的 \(15+24T+3T^2\)。两个常数和所有 \(V_R\) 因子均已核对。

先固定 \(T\)，在同一 SQ 的所述 \(\delta_R\to0\)、既有质量律输入分支上让前段趋零，再以 NE15–16 令 \(T\to\infty\)，得到 NE5。显式两种优化也正确：取 \(T=(\sqrt\theta+d^{1/3})^{-1}\) 得 \((3+4K_0)(\sqrt\theta+d^{1/3})\)；取 \(T=(\theta^{1/3}+d^{1/4})^{-1}\) 得 \((42+36K_0)(\theta^{1/3}+d^{1/4})\)，在相应和不超过一的范围使用。零和情形由任意有限区间零界再放大区间处理，不需要定义无穷终时的估计器。

## 6. 最终范围及执行记录

主结论是在规定的原临界模型、原 source/native law 和同一 fresh spin/noise 实验中，一个确定有限空间窗的微观信息在时间 \(\lambda_R\) 后仍有线性预算，而同一晚时段的规范化源响应已经消失。它是 trace 与 source 两类量不能直接转换的实际模型证书，不是非高斯正 Binder 幅度，也不是同 SQ 缺陷消失分支存在的证明。NE5 仍是附带的条件必要结论。完整共形全极限义务保持未解。

本审查没有提出新定理、修改作者数学或运行任何数学枚举、模拟、旧 checker。只执行读取、精确文件身份核对和新增本审查文件。作者报告的“无新数值程序”与所审文本一致；文件身份核对不被计为数学校准。所有 peer 文件保持只读。上述 PASS 覆盖完整冻结的 NE1–19 及其明确范围，不扩大为其全部外部祖先已经重新证明。
