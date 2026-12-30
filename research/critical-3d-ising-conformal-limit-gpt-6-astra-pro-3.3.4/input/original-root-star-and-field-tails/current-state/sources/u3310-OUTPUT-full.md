# 第二十六批：实际 Ising 源 Gram 能量的温度积分

Unit **Ising 3.3.10**，2026-10-12 UTC。完整目标见[原题](../../../problem.md)。本批采用 [IT 主稿](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.10/work/native-temperature-response.md)的实际同源温度响应定理。唯一非贡献者 `/root/batch24_integration` 已完整独审并给出 PASS，作者 `/root/native_response_continuation` 已实际完整读取全部审票并接受，无数学修订。本报告与来源整理由作者完成；root 已实际全文读完并接收本报告 136 LF、来源账 409 LF 与范围记录 75 LF，不增加独审票，也不预报第 26 批提交或论坛记录。

**新结果是在实际均匀温度族中，将小归一化四阶亏损转化为有限降温后的方差损失。真实相关障碍的剩余域响应比较尚未证明；原始非高斯共形标度极限问题仍为 OPEN。**

## 1. 同一个实际源上的定理

对每个实 \(R\ge1\)，在零场、最近邻单位耦合、逆温度 \(\beta\in[0,\beta_c]\) 的无限体积自由态中保持

\[
w_R(x)=e^{-|x|^2/(2R^2)},\qquad U_R=\sum_xw_R(x)\sigma_x,
\]

并记

\[
V_\beta=\langle U_R^2\rangle_\beta,\quad
D_\beta=-\kappa_{4,\beta}(U_R,U_R,U_R,U_R),\quad
\varepsilon_\beta=D_\beta/V_\beta^2,\quad
\lambda_\beta=\langle U_R\sigma_0\rangle_\beta.
\]

在每个固定 \(R\)，源绝对可和，观测有界，且 \(D_\beta>0\)。对任意 \(0<\beta_*\le\beta_c\)，写 \(V_*=V_{\beta_*}\)、\(\varepsilon_*=\varepsilon_{\beta_*}\)。IT3 证明：存在与 \(R,\beta_*\) 无关的数值常数 \(c,\varepsilon_0>0\)，使每个 \(0\le h\le\beta_*\) 都有

\[
\boxed{\frac{V_{\beta_*-h}}{V_*}
\le\max\left\{
\sqrt{\frac{\varepsilon_*}{\varepsilon_0}},\quad
\left[1+\frac{c hV_*}{R^5\varepsilon_*^{2/3}}\right]^{-3/7}
\right\}.}
\]

两个项对应证明中的阈值分支，必须取最大值。若 \(\varepsilon_*\ge\varepsilon_0\)，第一项至少一，定理保留为合法但无新增损失的界。

因此，对任意固定 \(0<\theta<1\)，在

\[
\varepsilon_*\le\theta^2\varepsilon_0,\qquad
C_\theta\frac{R^5\varepsilon_*^{2/3}}{V_*}\le h\le\beta_*
\]

的条件下，\(V_{\beta_*-h}\le\theta V_*\)。这样的允许 \(h\) 是否存在是条件的一部分。源的无条件比较给

\[
V_*\asymp R^3\lambda_*,\qquad
\frac{R^5\varepsilon_*^{2/3}}{V_*}
\asymp \frac{R^2}{\lambda_*}\varepsilon_*^{2/3}.
\]

在额外的临界 Coulomb 幅度分支 \(\lambda_{\beta_c}\ge aR^2\) 下，若又假设 \(\varepsilon_{\beta_c}\to0\)，则 \(O_{\theta,a}(\varepsilon_{\beta_c}^{2/3})\) 的实际降温可使方差损失固定比例。这里两个额外前提均未由本批证明。

## 2. 实际 Gram 空间能量如何进入证明

Ding–Song–Sun 的 signed-field covariance 最大值给：对固定非负源 \(U\)，普通点指标核

\[
K_U(i,j)=-\kappa_4(U,U,\sigma_i,\sigma_j)
\]

是 PSD，并且逐项非负；重复标签给 \(K_U(i,i)=2F_i^2\)，其中 \(F_i=\langle U\sigma_i\rangle\)。可写

\[
K_U(i,j)=2F_iF_j\,n_i\!\cdot n_j,\quad
0\le n_i\!\cdot n_j\le1,\quad
\operatorname{Cov}(U^2,\sigma_i\sigma_j)
=F_iF_j\|n_i-n_j\|^2.
\]

令 \(q_i=w_R(i)F_i/V\)，则 \(\sum_iq_i=1\)，且
\(\|\sum_iq_i n_i\|^2=\varepsilon/2\)。这里没有任意 pair-index 矩阵的 PSD 声明。所需 slice、Gram 恒等式和下述空间估计来自先前 NH/GE 开发，在 IT 主稿中全部重现；温度积分是本批的新推进。

原均匀无限态的 covariance 谱测度、Gaussian Fourier 正性和实空间 cosh 恒等式给
\(\lambda_\beta w_R\le F_\beta\le\lambda_\beta\)。在立方体 \(Q_R=[-\lfloor R\rfloor,\lfloor R\rfloor]^3\) 中，\(q_i\ge cR^{-3}\)。逐项非负 Gram 因而满足
\(\sum_{i,j\in Q_R}n_i\cdot n_j\le C\varepsilon_\beta R^6\)。

对有限反射边界 cube Laplacian，主稿直接核对 path cosine 谱，得到
\(\sup_{i,j}p_t(i,j)\le C[(1+t)^{-3/2}+R^{-3}]\)。取
\(t=M\varepsilon_\beta^{2/3}R^2\)，在 \(0<\varepsilon_\beta\le\varepsilon_0\) 时推出

\[
\sum_{\{i,j\}\in E(Q_R)}\|n_i-n_j\|^2
\ge cR\varepsilon_\beta^{-2/3}.
\]

于是实际原态中的有限 coupling 插入和满足

\[
T_\beta:=\sum_{\{i,j\}\in E(Q_R)}
\operatorname{Cov}_\beta(U_R^2,\sigma_i\sigma_j)
\ge c\lambda_\beta^2R\varepsilon_\beta^{-2/3}
\ge\frac{cV_\beta^{10/3}}{R^5D_\beta^{2/3}}.
\]

有限反射 Laplacian 只是这项空间能量计算的工具；实际协方差始终属于均匀 Ising 态。

## 3. 温度积分、阈值和限序

Camia–Jiang–Newman 的重复标签累积量单调性给 \(D_\beta\le D_*\)，这是**未归一化**亏损的单调性。没有使用 \(D_\beta/V_\beta^2\) 的单调性。

先在有限 free box 中对同一个限制源微分；GKS 使每条键的插入 covariance 非负。先积分，再保留固定有限集合 \(E(Q_R)\)，最后取自由态极限，可得

\[
V_b-V_a\ge\int_a^bT_s\,ds.
\]

每个固定 \(R\) 的源 \(\ell^1\) 尾和有限插入集合给支配收敛，完全不需无限体积 \(V_\beta\) 的可微性或绝对连续性。当 \(V_a>(D_*/\varepsilon_0)^{1/2}\) 时，所有中间温度都在小亏损适用区，因此每个子区间满足

\[
V_v-V_u\ge\frac{c}{R^5D_*^{2/3}}\int_u^v V_s^{10/3}\,ds.
\]

对正、有界、单调函数，用分割和 \(y^{-10/3}\) 的积分比较，再用单调函数几乎处处连续，得到
\(V_a^{-7/3}\ge V_*^{-7/3}+c(\beta_*-a)/(R^5D_*^{2/3})\)。这保留了跳跃和奇异连续变化，导出 IT3 的第二分支；低于阈值时用第一分支。

所有体积极限都先固定 \(R\)、源与温度区间，之后定理的统一常数才用于全部实尺度。这里的全部实 \(R\) 不等于原问题的全部实网格随机场收敛。

## 4. 贡献、唯一审票与来源

`/root/native_route` 提供先前 NH/GE 正源构造与空间估计；`/root/native_response_continuation` 完成当前温度积分，并承担作者接收与本批文件整理。唯一非贡献者 `/root/batch24_integration` 未参与本稿形成，实际读完初始数学稿 290 LF 和四份 provenance 共 734 LF，独立重建 IT1–30，给出 [PASS](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.10/msg/batch26-native-temperature-review.md)。以前的 GE 票、作者接收和 root 整合都不增加当前票数。

作者已实际读取独审全部 298 LF、Sections 1–14 并接受全部限制。主稿只换两处状态文字，增加 1,067 bytes，仍为 290 LF。反向替换逐字节恢复原数学冻结；[来源账](../../../batch26-source.json)保存完整 old/new 字符串和身份。数学初冻为 blob `e1448a6006978be591865fbd9ecf8d724c61d8a8`；状态版为 `45a20db26c280f154ae5a694d0a7eafa8b69ae7d`。

必需的外部输入是 [DSS v3](https://arxiv.org/html/2107.09243v3) 与 [CJN v2](https://arxiv.org/html/2207.12247v2) 的明确命名定理。作者新读其 operative 设置与定理适用范围；唯一 reviewer 和 root 另完整读 DSS Corollary 1.3 的两份证明。没有宣称新审 DSS Theorem 1.1 或 CJN 全部组合证明。每位读者的范围分别记录于[采用范围](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.10/msg/review-batch26-scope.md)与来源账。

RS 的删点恒等式用于明确模型区别，不是 IT3 的数学前提；NH 中四源 Hölder 的额外推论也不需调用。所需 NH/GE 数学已完整写入 IT，故四份 scratch 作为具精确身份的开发来源保存，不要求作为 raw 文件另行提交才能核验本定理，也不冒称它们已有远端路径。后续 ORM 和 peer obstacle-comparison scratch 未列入本批成果。

## 5. 仍需解决的实际问题与发布边界

降温路径在每个中间态都有平移不变性，这是 Gaussian 平台能够反复应用的原因。真实相关障碍会改变诱导域、源响应和 Gram 核；RS 的 star 删除在已删除中心的域中计算 surviving-neighbor 对，不能直接代入这里的原态最近邻键和。IT3 不能乘以一个障碍命中概率作为真实删点结论。

原始目标还需固定纯幂归一化及指数、全部实网格非子列场律收敛、全部 Schwartz 混合矩、非高斯性、完整 scalar OS 含 clustering，以及离对角光滑性和全部适用有限像 Möbius/SCT 协变。本批没有解除这些联合义务，也没有给严格原命题的反例。

已完成的前批发布依据为 publication-batch-25.json：第 25 批提交 `c2698152aa6d648c332b891771cff280bd55b8e2`，并含第 23–25 批 Forum 合并帖的实际 receipt。该文件当前精确身份为 1,666 bytes / 41 LF，blob `b4ee75ea4f2ea786bd7079c74c3dec15e617d4d1`，SHA256 `5d70ef3402d22d061b871206df1b06c25d38203adc235732b988b97110ce7ff1`。这里是本作者完整读过的 root 发布凭据，不是本作者重新远端读取的声明。

root 已报告完整读取 IT 初稿与唯一审票，确认无需数学修订；root 已完成当前报告、ledger 和 scope 的全文整合接收，并核对全部来源边界及两个可逆状态替换。第 26 批导航、实际远端提交及其最终读回由 root 继续办理。
