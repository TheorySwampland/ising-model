# 第二十五批：与可能 Ising 幂指数匹配的分数阶障碍方差

Unit **Ising 3.3.10**，2026-10-12 UTC。完整目标见[原题](../input/problem.md)。本批采用 [FOC 主稿](../work/fractional-obstacle-calibration.md)的已审数学结果；唯一非贡献者已全文审查，原作者 `/root` 已完整读取并接受全部审票，无数学修订。本报告由 `/root/batch25_integration` 整理，不增加独审票，也不预填第 25 批未来提交或论坛记录。

**已证明的是分数阶 walk 障碍的同源方差精确阶，以及保留原 Ising law 的条件性容量接口。实际 Ising 幂律、源幅度下界与障碍响应尚未证明；原始联合目标仍为 OPEN。** 这里选择的指数是探针参数，不是三维 Ising 临界指数的结论。

## 1. 新基准及其准确参数域

固定

\[
1<p<\frac32,\qquad \nu=3-p\in\left(\frac32,2\right),
\qquad s=\frac\nu2\in\left(\frac34,1\right).
\]

常数可依赖这个固定参数，不声称在区间端点保持一致。设 \(A=-\Delta\) 是整个 \(\mathbb Z^3\) 上、每条有向最近邻边跳跃率为一的 Laplacian。先构造全空间算子 \(A^s\)，其负号给一个总率有限、允许长跳跃的对称 Markov generator；之后才在所选域外 kill。其 Green 核满足

\[
g_s(x)\asymp_p(1+|x|)^{-p}.
\]

对非空有限集 \(E\)，用非负概率电荷定义容量

\[
\operatorname{cap}_{g_s}(E)
=\left[\min_{\substack{\mu\ge0,\ \operatorname{supp}\mu\subset E\\
\sum_x\mu(x)=1}}\mu^{\mathsf T}g_s\mu\right]^{-1}.
\]

另规定 \(\operatorname{cap}_{g_s}(\varnothing)=0\)。

独立障碍边缘律 \(\mathcal O_s^u\) 的归一化精确为

\[
\mathbb P(\mathcal O_s^u\cap E=\varnothing)
=e^{-u\operatorname{cap}_{g_s}(E)}.
\]

这是经典 weighted interlacement 的避集边缘律。主稿给了本论证所需的直接有限构造与极限，不声明新创了整个 interlacement 过程。

保持全部实 \(R\ge1\) 上的同一个完整 Gaussian 源

\[
w_R(x)=e^{-|x|^2/(2R^2)},\qquad
W_{s,R}(u)=\mathbb E\,w_R^{\mathsf T}
g_{s,\mathbb Z^3\setminus\mathcal O_s^u}w_R.
\]

FOC4 证明

\[
\boxed{W_{s,R}(\alpha/R^p)
\le C_pR^{6-p}\min\{1,\alpha^{-\nu/p}\}}
\quad(R\ge1\text{ real},\ \alpha>0),
\]

以及匹配下界

\[
\boxed{W_{s,R}(\alpha/R^p)
\ge c_pR^{6-p}\min\{1,\alpha^{-\nu/p}\}}
\quad(R\ge1\text{ real},\ 0<\alpha\le R^p).
\]

这一匹配将 capacity 的 \(R^p\) 尺度、walk 的 \(L^\nu\) 时间尺度和原完整源的 \(R^3\) 体积同时保留。下界的 \(\alpha\le R^p\) 是实质范围，不能从上界继承全部强度域。\(g_{s,D}\) 是全空间长跳 walk 离开 \(D\) 时被杀死的 Green；没有将它识别成 \((A_D)^{-s}\)，也没有把它当作已经 kill 的最近邻 Green 的质量混合。

## 2. 分数阶 walk 与障碍归一化的证明

若 \(p_t\) 是原最近邻 walk 的 heat kernel，则

\[
q_s(z)=\frac{s}{\Gamma(1-s)}
\int_0^\infty p_t(z)t^{-1-s}\,dt\quad(z\ne0),
\qquad \rho_s=\sum_{z\ne0}q_s(z)<\infty.
\]

\(1-p_t(0)\le\min(1,6t)\) 支付总率在零和无穷处的可积性。相应 compound Poisson walk 的符号为 \(a(k)^s\)，其中 \(a(k)=2\sum_j(1-\cos k_j)\)。其 Green 为

\[
g_s(x)=\frac1{\Gamma(s)}\int_0^\infty t^{s-1}p_t(x)\,dt.
\]

\(a^{-s}\) 在三维可积，故 walk transient，有限 Green 矩阵严格正定。主稿从一维 Fourier contour shift 和 Poisson/Stirling 下界直接推导所需的三维 heat estimates，再积分得到以下对 \(z\ne0\)、实 \(L\ge1\) 的估计：

\[
q_s(z)\asymp_p|z|^{-3-\nu},\qquad
\sum_{|z|>L}q_s(z)\le C_pL^{-\nu},\qquad
\sum_{0<|z|\le L}|z|^2q_s(z)\le C_pL^{2-\nu}.
\]

小时间另用 \(p_t(x)\le C_cte^{-c|x|}\)、\(x\ne0,\ 0<t\le1\)，保证 jump-rate 积分在零处可积。仅有空间指数衰减而缺少 \(t\) 因子的较弱 heat 界不足以完成这一步。所引用离散分数阶文献的一维公式未被代替成三维定理。

在有限 \(U\) 中取已经构造好的 \(A^s\) 的 principal restriction，行和为实际外跳率

\[
\kappa_U(x)=\sum_{y\notin U}q_s(x-y)>0.
\]

每个 \(x\in U\) 独立启动均值 \(u\kappa_U(x)\) 的 Poisson 数目 walks，离开 \(U\) 时 kill。若 \(h_E\) 是先命中 \(E\) 再离开 \(U\) 的概率，则正平衡电荷与对称性给

\[
\sum_{x\in U}\kappa_U(x)h_E(x)
=\operatorname{cap}_{g_{s,U}}(E).
\]

Poisson thinning 于是给精确有限避集律。固定有限测试集，随 \(U\uparrow\mathbb Z^3\)，killed Green 单调趋于全空间 Green，有限概率电荷 simplex 上能量一致收敛，容量单调下降。有限窗口 inclusion–exclusion 与可数乘积扩张给所需障碍边缘律。

这只构造本证明所需的固定强度 marginal，不要求全强度共同轨迹空间。对应 weighted graph 的 conductances 为 \(q_s\)、vertex measure 为 \(\rho_s\)，embedded walk 的 visits Green 为 \(\rho_s g_s\)；这两个 \(\rho_s\) 因子抵消，经典 weighted capacity 恰为这里的 \(\operatorname{cap}_{g_s}\)。不额外乘 \(\rho_s\)，也不导入 bounded-degree percolation theorem。

## 3. 占据能量支付时间积分

令 \(X_t\) 为上述 fractional walk，\(\mathcal R_t\) 为包含时间零的完整路径 range。先条件于路径、再使用避集律，非负 Tonelli 给精确源公式

\[
W_{s,R}(u)=\int_0^\infty\sum_xw_R(x)
E_x\!\left[w_R(X_t)e^{-u\operatorname{cap}_{g_s}(\mathcal R_t)}\right]dt.
\]

Fourier 上界给 \(\sup_xp_t^{(s)}(x)\le C_p(1+t)^{-3/\nu}\)。在半径 \(t^{1/\nu}\) 球内外分开 Green 平方矩，得到

\[
E_0g_s(X_t)^2\le C_p(1+t)^{-2p/\nu}.
\]

用同一条路径的归一化占据测度作为容量试探电荷。若

\[
I_t=\int_0^t\int_0^t g_s(X_v-X_r)\,dv\,dr,
\]

则 \(\operatorname{cap}_{g_s}(\mathcal R_t)\ge t^2/I_t\)。Minkowski 给

\[
\|I_t\|_2\le C_p\int_0^t(t-v)(1+v)^{-p/\nu}\,dv
\le C_pt^{2-p/\nu}.
\]

这里仅用 stationary increments，没有假设不同时间对的增量独立。由 \(e^{-z}\le Cz^{-2}\)，

\[
E_0e^{-u\operatorname{cap}_{g_s}(\mathcal R_t)}
\le\min\{1,C_pu^{-2}t^{-2p/\nu}\},
\qquad
\int_0^\infty E_0e^{-u\operatorname{cap}_{g_s}(\mathcal R_t)}dt
\le C_pu^{-\nu/p}.
\]

\(2p<3\) 支付 Green 平方空间和，\(p<\nu\) 支付 Minkowski 中的时间差积分，\(2p>\nu\) 支付最后的时间尾；这三项限制均在 \(1<p<3/2\) 成立。\(\|w_R\|_\infty=1\)、\(\sum w_R\asymp R^3\) 给 \(W_{s,R}(u)\le C_pR^3u^{-\nu/p}\)。无障碍的相同完整源方差为 \(\asymp R^{6-p}\)，两界取小便得 FOC4 上半部。

匹配下界取 \(L=R\min(1,\alpha^{-1/p})\ge1\)。将 jumps 分为大于 \(L\) 和不大于 \(L\) 两部分，前者的 Poisson 尾和后者的 Doob 二阶最大不等式给：在 \(c_pL^\nu\) 时间内保持在半径 \(L\) 球中的概率至少 \(1/2\)。该事件上 range capacity 至多 \(C_pL^p\)，\(uL^p\le1\)，两端原 Gaussian 权重均有正下界；完整源和时间积分贡献 \(c_pR^3L^\nu\)。

当 \(u>1\) 时，非空 range 至少有 singleton capacity \(1/g_s(0)\)。分拆半个强度另得

\[
W_{s,R}(u)\le C_pR^3u^{-\nu/p}e^{-u/(2g_s(0))}.
\]

因此没有全微观强度上的匹配幂下界声明，也没有端点一致常数或精确强强度指数渐近声明。

## 4. 原 Ising law 的精确连接

FOC5 保留 NCO22 的原 Gaussian ordered marks、原最近邻 \(\beta_c\) current law 和完整 marked odd-edge component \(S\)。重复物理端点保留其 mark；\(S\) 不被替换成正边 component、augmented component 或 FK cluster。

对每个确定诱导域，NCO 已经在固定 \(R\) 的 complete-record 与 free-covariance 极限后证明

\[
Q_R\{S\subset D\}\le\frac{V_R^{\mathrm{Ising}}(D)}{V_R}.
\]

现在分别条件于独立障碍和原几乎处处有限的 \(S\)，得

\[
E_{Q_R}e^{-u\operatorname{cap}_{g_s}(S)}
\le \mathcal A_R^{(p)}(u)
:=\frac{\mathbb E V_R^{\mathrm{Ising}}
(\mathbb Z^3\setminus\mathcal O_s^u)}{V_R}\le1.
\]

分子仍是原最近邻自由删域 Ising covariance：保留键的耦合全部等于原 \(\beta_c\)。长跳 walk 只选择独立探针。这里没有凭障碍局部收敛去交换无限 Ising covariance 极限。

原 \(G\) 非负、偶且正定，Gaussian 恒等式无条件给

\[
F_R=G*w_R,\quad \lambda_R=F_R(0),\qquad
\lambda_Rw_R(x)\le F_R(x)\le\lambda_R,
\qquad V_R\asymp R^3\lambda_R.
\]

下界来自 \(\cosh\) 恒等式，上界来自 Gaussian Fourier 的非负性及 \(F_R\) 的正定性。这一结论没有假设 \(G\) 的空间幂下界。

## 5. 尚未支付的 Ising 条件与已经证明的条件推论

本批保留两项独立的实际模型输入：

| 未证明的输入 | 准确形式 | 用途 |
|---|---|---|
| FOC6 | 对同一个固定 \(p\)，\(G(x)\le C_0(1+\lvert x\rvert)^{-p}\)，且所有充分大实 \(R\) 有 \(\lambda_R\ge aR^{3-p}\) | 原正电荷容量与 probe capacity 的比较及正确源幅度 |
| FOC7 | 某个固定 \(\alpha>0,\theta\in(0,1)\) 使所有充分大实 \(R\) 有 \(\mathcal A_R^{(p)}(\alpha/R^p)\le\theta\) | 原 Ising 方差在独立障碍中的固定比例收缩 |

FOC6 的上半部与 \(g_s\) 下界仅导出非负电荷能量比较：\(\operatorname{cap}_G(E)\ge c_{p,C_0}\operatorname{cap}_{g_s}(E)\)。没有推导带符号 covariance 的 PSD order。若 \(E\subset Q_{MR}\)，原 weighted capacity 满足

\[
c_R(E)\ge c_{p,C_0,M}\frac{\lambda_R}{R^3}
\operatorname{cap}_{g_s}(E).
\]

FOC7 与精确避集接口给

\[
Q_R\{\operatorname{cap}_{g_s}(S)>bR^p\}\ge1-\sqrt\theta,
\qquad b=\frac{\log(1/\theta)}{2\alpha}.
\]

直接引用 CT9 的全实尺度 complete-component containment，并经 NSR 中同一实际 joint law 的 \(S\subseteq C\) 传递。取固定足够大的 \(M\)，得到

\[
Q_R\{c_R(S)\ge c_{p,C_0,M}ab\}
\ge\frac{1-\sqrt\theta}{2}
\quad\text{for every sufficiently large real }R.
\]

这里相交事件只用 union bound，不要求容量与 containment 独立。再用 NSR6–NSR7 的

\[
E_{Q_R}c_R(S)\le2\delta_R-\delta_R^2\le2\delta_R,
\qquad \delta_R=\frac{3V_R^2-E(M_{w_R}^4)}{2V_R^2},
\]

可条件性得到归一化四阶亏损的固定正下界。该推论仍依赖 FOC6 与 FOC7；将它传入场极限还需要原归一化、tightness 与 mixed-moment 结论。

## 6. 足以支付 FOC7 的比较及限序

FOC34 提出一个足够、尚未证明的替代输入。在无界的允许强度集合 \(\mathcal J\) 上，对每个固定 \(\alpha\in\mathcal J\)，要求存在有限 \(C_*(\alpha)\) 和实阈值 \(R_0(\alpha)\)，使

\[
\mathbb E V_R^{\mathrm{Ising}}
(\mathbb Z^3\setminus\mathcal O_s^{\alpha/R^p})
\le C_*(\alpha)W_{s,R}(\alpha/R^p)
\quad(R\ge R_0(\alpha)\text{ real}),
\]

并要求

\[
\liminf_{\substack{\alpha\to\infty\\\alpha\in\mathcal J}}
C_*(\alpha)\alpha^{-\nu/p}=0.
\]

在 FOC6 的源下界下，已证 benchmark 导出

\[
\limsup_{R\to\infty}\mathcal A_R^{(p)}(\alpha/R^p)
\le\frac{C_p}{a}C_*(\alpha)\alpha^{-\nu/p}.
\]

先从允许强度中选定使右侧严格小于一的单个 \(\alpha\)，再选 \(\theta\) 并取其后所有充分大实 \(R\)。这不要求强度阈值一致，不插入 \(\alpha=\alpha(R)\)。\(C_*(\alpha)=o(\alpha^{\nu/p})\) 在所有大强度成立是更强的充分条件，非必要输入。

FOC34 比较相同 Gaussian 源、相同障碍集合下的两种已准确区分的模型。它不从全空间 pointwise FOC6 自动成立。所有域的 killed fractional Green 二次型支配若另行证明可作为足够条件；NCO 的最近邻直段 entrywise 反例没有排除这个 fractional 或 averaged 比较。

## 7. 审查、来源与本批范围

| 对象 | Bytes / LF | Git blob | SHA256 |
|---|---:|---|---|
| FOC 被审数学冻结 | 29,713 / 433 | f5a2fe2cc546ef7e8d3b57da6cfc69827370a6de | 5ffa98848c19bb829d230d52173a67df8e462aa1eff051953a09f059f58aaa9f |
| FOC 作者接收状态版 | 30,531 / 433 | 842898852fc36826fc51f00d123ad95dc3e298a3 | 81d9099761a5f334fc14b914aad65de70c199fb60bc9c013fc87c78fe6d0ad7b |
| 唯一独审 | 35,956 / 436 | 8bfb0c0f7717f6fe0f6fd346990b581b9a93a08d | 65ffc99ca6bacda764e719141356a97bd248d7ee6342e74f3c4f78f902439cc9 |

作者 `/root` 形成完整论证，不能提供独立票。唯一非贡献者 `/root/fsp_independent_review` 完整读取初冻 433 LF，重建 FOC1–35，完整读取 NCO22、NSR20、CT 三份直接数学 main 共 1,204 LF，并按审票记录直接核对必要 primary 范围，给 **PASS，无 REQUEST CHANGES**。同一 agent 对另一篇 folded-source 稿的早先票不计入 FOC。

作者随后实际读取审票全部 436 LF、Sections 1–13，接受模型、源、容量归一化、各参数域、限序及来源边界。接收后仅改开头和末尾两段状态句，增加 818 bytes、LF 不变。整合者完整读取 canonical 主稿和审票，读取 exact old/new 状态串并反向替换，逐字节恢复被审冻结及两个 hash。该操作是整合核对，不增加独审票。完整可逆字符串已保存在[来源账](../input/batch25-source.json)，无需保存主稿副本。

直接来源固定为 NCO22 commit `70b71b85b207307ffb5df0e468de5aba52c4839e`、NSR20 commit `93a401730c0d8262bf7eeeee05d8dd5cc145657a`，以及前一提交中的 peer 3.3.3 CT。作者和审者的阅读深度分别记账；未将源文的祖先自动升级为本批递归全链审查。Teixeira v1 的整个 §2 用于 weighted normalization；Ciaurri 等 v1 的指定 semigroup、negative-power 和二维讨论用于经典来源归属，三维 heat/jump 界在主稿中直接证明。详见[采用范围](../msg/review-batch25-scope.md)和原独审。

FOC 冻结时普通 walk 的 WOV 是未发布的动机稿；现在第 23 批已由 root 实际发布到 commit `75ca4d77c33feefd50261e66f6e2ef10d378ba1d`。其发布没有使它成为 FOC 新数学前提。第 24 批及其独审同样不是本批证明的输入。本整合只写本报告、来源账与范围记录；主稿、独审、导航及远端发布由 root 分别负责。

当前真正未付的是 FOC6 的实际 Ising upper power／source lower amplitude、FOC7 或 FOC34 的实际障碍响应，以及原固定纯幂归一化、全实网格随机场与全部 Schwartz 混合矩、非高斯极限、完整 scalar OS、离对角光滑性与全 Möbius/SCT 协变联合要求。下一步应控制保留端点之间的实际 Ising 相关对障碍删除的响应，或找到无需这些幂输入的原生机制。原题未解决，也未得到其严格反例。
