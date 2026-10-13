# GPL-author-v1：完整非作者、非盲审查

2026-10-13 UTC；Ising 3.3.9。唯一指定审者：**/root/overlap_subdivision_review**（OR）；真实数学作者：**/root/repeated_sector_bounds**（RS）。

**结论：PASS 全部 GPL1–21、全部未编号论证、四件作者记录及其实际适用范围。0 必须数学修改，0 blocker，0 candidate patch。** 本记录只构成 GPL 的一张完整非作者票；不增加任何祖先票，不预签作者接收、root 采用或出版。

支付的是原观察测度下的局部先验相对密度矩，以及原有限 Gram 概率中明确几何子扇区的实际正时间上界。未知的加权补事件、完整 \(L/M_1\)、signed tensor 和原正四点幅度仍未支付。无限体积结论限于固定 \(R,t\) 的 spin/noise 输出，不含无限 current/\(\Pi_0\) 的构造。

## 1. 冻结对象、角色和实际阅读

### 1.1 精确对象

共同目录为 /workspace/scratch/8adc72944d9b；共同 stem 为 critical-gaussian-local-prior-likelihood-transfer。

| 对象 | bytes / LF | SHA256 | Git blob |
|---|---:|---|---|
| .md | 17746 / 376 | d9b4efffe8c7310e77a4030beb058831a6b28f378cd47e4f0364d84bf5e5b715 | aa0f6aa5f78d90d002417a1e99e34b280533fae7 |
| -author-inputs.json | 12048 / 268 | ec43cfd2f6ba0590b4b8ae86b9ea7540cf65f36cfb715ed1f4164fc651491ab5 | 1455c29859090e1c54f7404183d4ce816324b659 |
| -author-freeze.json | 4650 / 54 | 5ad2a57940445a435469b5fd29ceb17f9b0f77997e1a0073cbadd933a8cdd2a6 | fad5ec689a015294ee6fb043a0cc1ffafc2bae2e |
| -author-final-guard.json | 4491 / 93 | c49efc881dd0ba8c6f524475ed6b8ce79f83b1844277892f38aa0c8904ec34b1 | 1777ae30961c6fd35a37457aa3c081d438269cb0 |

四件均 0 CR、0 NUL、final LF。审者在指定之后于 06:58:44.562412 UTC 首次独立七身份核准，输出 2ff7ca。主稿先完整读 1–200 / 201–376（a187d8 / 8824e1），后单次全文重读 376 LF（0b6889）；inputs 268 LF（5b681e）及 freeze 54 / guard 93 LF（251c3b，后 b5943d 重读）均完整返回。

作者 freeze 的 pending/selfread 文字是形成时的状态；随后 author-final-guard 明确记录 GM 来源说明更正后的最终完整自读和正式交付。该更正发生于作者正式冻结前，内容是本地 GM 245 LF 与旧整票 raw-main 身份一致的归属说明。本审查没有修改这四件，也不把作者自读算作审票。

### 1.2 非盲关系

OR 未参与 GPL 公式、证明或修补；此前只获冻结后的正式任务及公开旧源信息。OR 是旧 GTR、OGM、SCF、GCL、RSM、CCS 等指定审者，最近亦完成 ABT；这些旧角色不成为本票的独立性虚假主张。OR 自己的 native 形成研究在首次打开 GPL 前隔离暂停，两份私人记录只作字节保护，不进入 GPL 数学前提。

RS 是 GPL 唯一数学作者，也是旧 SFA/GTR/CBG/BIP/CPH 作者及 GPI 唯一完整审者。Root 是 GPI 作者、SFA 旧审者；**GTR 唯一旧审者是 OR，root 对 GTR 的采用不增加审票。** GPI 的独立角色澄清与实际作者接收均已由本审者亲读，采用其更正后的准确角色。Root 对 GPL 的任务范围分派不是数学形成或修补。

本审查不继承 RS、root 或任何祖先审者的阅读深度。此次没有指定第二审者或将条号拆给不同人审查。

## 2. 本审者实际来源范围

| 来源 | 本次实际阅读 | 使用与限制 |
|---|---|---|
| GPI 主稿 | 全 314 LF，f07665 / 8e0233 | 单 pin 的混合背景影响、Gaussian 最大值、shell split、固定 \(R\) 输出接口 |
| GPI 完整票 | 全 297 LF，d72aef | 全部正文已完整显示；同次聚合截断在另一个 web 结果，未截此票正文 |
| GPI 角色澄清 / 作者接收 | 全 17 / 46 LF，ed4054 | 确认真实旧角色与 root 实际接收；其余 GPI 行政记录只核身份 |
| GM 主稿 / 完整票 | 全 245 / 154 LF，006dbc / 5568d7 | 逐式重建 GM5–9；旧票精确绑定本地 raw 主稿，没有新定位作者接收 |
| RP 主稿 | 1–210 LF，be4eb8、aa7a92 补齐中段 | 原 \(Q_k,\Pi_0,T_0\)、同输出 \(p^{-3}\)、RP8；其余未新全读 |
| CPH 主稿 | 120–175 LF，65b5f7 | CPH11–16 的旧 cut quotient，尤其 CPH11–13；不使用其后 Curie–Weiss 结论 |
| CBG 主稿 | 95–310 LF，0e1a6e | pin 影响、原三标签条件创新、同输出矩计算及既有边界费用 |
| BIP 主稿 | 92–182、220–274 LF，ad1a0d / 861185 | 原同时边界 profile、有限熵界、条件似然机制；不借为全图费用已付 |
| SFA 主稿 | 7–59、135–170 LF，32d276 / 5482cf | 原 \(w/\lambda\)、适配、IR 和 \(\lambda_R\to\infty\) 接口；其旧 freeze/review/acceptance 本次只核身份 |
| GTR 主稿 | 本次 identity-only | 旧完整审者关系如实保留；GPL 不使用 GTR 曲率为前提 |
| DSS 官方 v3 | 直接网页 finite-model/pinning、Theorem 1.1 及 Corollary 1.3 的窄段，网页行 48–81，turn318view0 | 没有新全读整个归纳证明或全篇 |

DSS 的实际官方定位为 <https://arxiv.org/html/2107.09243v3>。本审者核其允许混合背景与固定 pin 的边界影响陈述；未把整篇传输或作者读史算作本人全文。既有有限 Ising/临界相关基础按上述已闭合接口采用，不新审完所有更早来源。未新增外部论文宽响应副本。

author-inputs 的 21 项全部进行了七身份比较（cc40d0，0 mismatch），其中未在表中列为语义阅读的行政件保持 identity-only。完整阅读 source ledger 本身不等于读其列出的每件证明。最终 delivery 列出逐件身份和本审者范围，旧 GTR/ABT 审票与私人形成件另列保护对象。

## 3. GPL1–5：任意局部先验改权的统一 score 直径

有限 prior 的全部耦合有限、非负，base fields 任意有限实数，因此所有 spin pattern 有正概率。\(q_i\ge0\) 固定；\(s_i=\sqrt{q_i}\sigma_i\) 的平方范数为 \(\sum_iq_i\)。非 Ising 的辅助 \(\nu=f\mu\) 仍有相同信号范数，不需要对 \(\nu\) 使用相关不等式。

在固定其它 pins 后翻转 \(a\)，DSS 边界比较给每个自由坐标变化不超过 \(2G^0(i,a)\)。可将其它 pins 移入有限混合背景，并用诱导图零场域比较；也可直接使用 DSS 的允许无穷 pin 约定。翻转点自己的变化为 2，其它固定点为 0，故加权坐标同样满足比较。这里没有除以可能趋零的条件方差。

因此单次加权均值变化范数不超过 \(2\sqrt{d_q(a)}\)。逐个翻转两个完整 \(A\)-assignment 的不同 pins，三角不等式给 GPL4。相同 pins 无需翻转；使用全部 \(A\) 只是统一上界。任意 observation field 及原 base field 均作为共同背景保留。

由于 \(f\) 仅依赖 \(\sigma_A\)，在任一有正 \(\nu\) 权重的 assignment 下，两个 prior 的条件 spin law 完全相同；再给定同一 observation 后仍相同。两 posterior 均值是同一有限组向量的两个凸组合。具体以两个权重数组的乘积展开其差，范数至多最大成对距离，证明 GPL5。

即使 \(f\) 在许多 patterns 上为零，上述条件分解依然成立。没有使用 \(f\) 的正下界、最大值的统一上界、pin event 的最小概率或辅助 prior 的 FKG。空 \(A\) 时 \(f=1\)；零费 \(H_q(A)=0\) 时输出均值差恒零。GPL1–5 PASS。

## 4. GPL6–7：原测度的创新、正矩和逆矩

设 \(Z_\mu(z)=E_\mu e^{z\cdot s}\)、\(Z_\nu(z)=E_\nu e^{z\cdot s}\)。两输出的公共因子为 Brownian 密度乘 \(e^{-t\sum q/2}\)，故 \(D_f=Z_\nu/Z_\mu\)。有 \(\nabla\log D_f=m_\nu-m_\mu=\Delta\)，以及
\[
 \Delta_z\log D_f
 =\operatorname{tr}\operatorname{Cov}_\nu(s)
  -\operatorname{tr}\operatorname{Cov}_\mu(s)
 =-\|m_\nu\|^2+\|m_\mu\|^2 .
\]
在实际原输出下 \(dO=m_\mu\,dt+dW\)，Itô 的漂移恰为 \(-\|\Delta\|^2/2\)，证明 GPL6。这里 \(W\) 是原输出 filtration 的 innovation，不是直接把 planted noise 当作该 filtration 的 Brownian motion。有限 bounded signals 保证该滤波计算。

令 \(r\) 为实数，则
\[
 D_f(t)^r=
 \mathcal E\!\left(r\int_0^t\Delta_u\,dW_u\right)
 \exp\!\left\{\frac{r(r-1)}2\int_0^t\|\Delta_u\|^2\,du\right\}.
\]
\(\int\|\Delta\|^2\le4tH_q(A)\) 是每条路径上的确定界。指数 martingale 由 Novikov 为均值一。对 \(r=p\ge1\) 或 \(r=-p\) 剩余系数非负，分别得到 \(2p(p-1)tH\) 与 \(2p(p+1)tH\)。不能把后一式误写成与正矩相同的 \(p-1\) 系数。

\(p=1\) 正矩本来就是 density 的积分一；\(t=0\) 是单点原输出，\(D=1\)。其它有限时刻是处处正的有限 Gaussian mixtures，因而逆矩无定义漏洞。上述确定直径界使常数与罕见事件的归一化幅度无关。

\(E(D-1)^2=ED^2-1\) 给 GPL7 第一式；TV 的 \(1/2\) 来自 density 的 \(L^1\) 距离，再用 Cauchy–Schwarz。有限输出路径中的 \(D_f\) 是 martingale，Doob 的系数 4 正确。\(f,A\) 必须先固定；正文已明确不允许在期望内免费自适应选取。GPL6–7 及未编号有限路径结论 PASS。

## 5. GPL8–11：原 Gaussian 费用和真实无限输出

### 5.1 确定的原模型输入

此处 \(G\) 固定为原临界 free 状态，\(q=w_R/\lambda_R\) 的分母是原无限和，在每个有限域都不重调。\(\lambda_R,B_R\) 在固定实 \(R\) 有限且正。零场 \(G^2\) 正定，格点 Gaussian 的 Fourier transform 非负；其卷积的实部余弦至多 1，给
\(\sum_xw_R(x)G(x-a)^2\le B_R\)。finite free 域比较随后给 \(d_q^V(a)\le\delta_R\)。

对 \(|x|_\infty\le L\)，原 IR 上界的平方按壳求和为 \(O(L)\)；外部 \(G^2\le(C/L)G\)，故 \(B_R\le CL+C\lambda_R/L\)。取 \(L=\lceil\sqrt{\lambda_R}\rceil\) 得 \(\delta_R\le C\lambda_R^{-1/2}\)。同时 \(G^2\le G\) 给 \(\delta_R\le1\)，原 \(\lambda_R\to\infty\) 保证其趋零。没有把增长费用 SFA11 误当成常数。这些均是已付 GPI/SFA 接口，非 GPL 新相关界。

因此 \(H_q^V(A)\le |A|^2\delta_R\)，对移动位置和有限域统一。Gaussian probe 是当前路线的固定原探针，不是原题全部实 Schwartz 要求的替换。GPL8–10 PASS。

### 5.2 两次通过的顺序与逆矩

先固定 \(R,t,A,f\)。有限 energy 保证无限 Gibbs/free 状态中每个有限 pin pattern 有正概率；故这个固定有限 pattern 函数 \(f\) 有限且 bounded。这里不需要跨 \(R\) 的共同 bound。

固定有限观察坐标 \(W\)，采用含 \(A\cup W\) 的 free boxes，将同一个 \(f\) 除以 \(E_{\mu_V}f\)，同时只在本步骤观察 \(W\)。这是证明有限输出 marginals 的投影步骤，不是改变最终原实验。有限 spin marginals 收敛使归一化常数趋一，原/辅助 finite-mixture coefficients 收敛；\(t>0\) 的分母处处正。

对 Lebesgue 变量直接应用 Fatou 于 \(p_V(z)D_V(z)^p\) 及 \(p_V(z)D_V(z)^{-p}\)，即可传递上界。仅有 mixture 的 TV 收敛本不足以传递逆矩；正文明确选择正确论证。\(t=0\) 单独为 \(D=1\)。

随后在固定无限 spin/noise 空间中增加 \(W\)。\(D_W=E[f\mid O_{t,W}]\) 是 bounded martingale，收敛到全部坐标条件期望。正幂 bounded convergence、负幂以 \(0^{-p}=\infty\) 作 Fatou；有限逆矩上界排除极限 density 为零。由条件期望的积分恒等式确认它确实是完整输出 RN 密度，而不是只有形式上的极限。

各坐标 Brownian bridge 与 endpoint 及 spin 独立，有限 cylinder 验证后扩至可数乘积，故固定 horizon 的 history/endpoint 信息一致。没有使用形式的无限维 Itô。GPL7 在此采用其固定时刻两条显示界；有限路径 Doob 论证不被解释为对 \(R\)、pin choice 或任意无限时间的 supremum 支付。

最后才令实 \(R\to\infty\)。若 \(t_R|A_R|^2\delta_R\to0\)，显式上界给实际 \(L^2\) 收敛；各固定 \(p\ge1\) 的正/逆矩又由 Jensen 下界一夹逼。对任意 deterministic \(f_R\) 统一，不要求它们一致 bounded。GPL11 PASS；没有附带无限 current/\(\Pi_0\) 极限。

## 6. GPL12–15：共同输出、cut density 和原 \(p^{-3}\)

GPL12 仅在同一 \(P_t\) 下用 Cauchy–Schwarz。各四阶界指数为 \(24tH\)，平方根后正好 \(12t(H_A+H_B)\)。两个 sets 可重叠，两个 ratio 不独立。直接 Itô 检查的剩余漂移为
\(\|\Delta_f\|^2+\|\Delta_g\|^2+4\Delta_f\cdot\Delta_g\)，上界为三倍平方范数和；交叉项没有被删除。

现在恢复零 base field。切去所有 crossing edges 后的 full-vertex prior 是 \(\mu_C\otimes\mu_{C^c}\)，其原 prior density 为 GPL13 的 partition 常数乘 \(e^{-V_C}\)。\(2^{-|U|}\) 因 \(|C|+|C^c|=|V|\) 抵消，且此 density 的均值为一，只依赖 positive crossing edges 的两个端点 \(P_C\)。

所有原观察坐标仍在，两个 prior 的信号范数相同，所以输出比精确等于 \(\zeta_C\zeta_{C^c}/\zeta_V\)。零场 spin flip/Jensen 给 \(\zeta_C\ge1\)，于是原 deletion ratio \(R_C=\zeta_{C^c}/\zeta_V\le D_{f_C}\)。这一不等式确实只在本节零场使用，不把任意 base fields 的局部定理误用于该 Jensen 步骤。

CPH11–13 已包含上述 cut 与 output 恒等式；这里重新核算是必要的 law 检查，不算 GPL 首创。空/满 cut 或没有正 crossing edge 时 \(f_C=1\)、\(D=1\)，而 \(R_C=1/\zeta_C\le1\)，并未错误声称所有 deletion ratio 都等于一。

对两个 deterministic cuts 应用 GPL12 后再用 \(R_C\le D_{f_C}\)，得到 GPL15。按原 deleted-output convention，
\[
 E_{P_t}R_C^2R_D^2
 =e^{-t(M_C+M_D)}
   \int (p^0_{C,t})^2(p^0_{D,t})^2p_t^{-3}.
\]
正好只由同一个实际密度抵消一幂。辅助 full-spin cut prior 仅作支配，不替换 deleted-output 的纯噪声坐标，不删除 mass damping。GPL12–15 PASS。

## 7. GPL16–18：完整原概率及静态 mark

RP 的 source-plus-vacuum complete union root law 保留两个物理端点和重复端点的 marked root。零场 deletion covariance 加权矩阵 entrywise 非负，但一般不假设 PSD。活跃根下 \(B_C(k,k)=q_k\)，故 \(g_k(C,D)\ge q_k^2\)；\(T_0=4\sum_kq_kF_k^2\|E_{Q_k}B_C\|^2>0\)。

对独立原 \(Q_k\otimes Q_k\) 后的 **一次** \(g\) 权重求和恰为 \(T_0\)，证明 GPL16 的 \(\Pi_0\) 归一化。没有把 \(\|EB\|^2\) 换成 \(E\|B\|^2\)。无活跃根时 normalized law 不成立，稿件正确使用 raw-zero 约定。

GPL17 是在静态 \((k,C,D)\) 记录上的未归一化 sector contribution；\(E\) 不能在给定输出后免费重选。非负静态 \(h\) 逐记录乘 GPL15 再积分即 GPL18。若右侧费用未控制，这只是有意义的充分界；不能由它的定义推断原整体预算已付。GPL16–18 PASS。

## 8. GPL19–20：确实支付的几何子扇区

在原 critical Gaussian finite free box 中，\(F^V_i\le(G*w_R)(i)\le\lambda_R\)，从而 \(q_iF_i^V\le w_i\)。源与 rate 都保持原值。Gaussian full positive source 使该应用没有 source-free active block 的歧义；一般 GM 的 source-active convention 仍正确。

在 \(E_R=\{|P_C|^2+|P_D|^2\le b_R^2\}\) 上，指数至多 \(12T\delta_Rb_R^2\)。因此 GPL20 前两式直接按原未归一化 \(\Pi_0\) 积分成立，尤其 \(L_E\) 右侧保留 \(\Pi_0(E)\)，没有悄悄除去它。

### 8.1 旧 GM9 常数 4 的原归一化复核

令 \(a_k=2f_kE_{Q_k}B_C\)，以 comparison source \(qF\) 定义 \(b\)。写未加权物理 deletion covariance 为 \(K_C=G^V-G^{V\setminus C}\)，则 RP8 在零场对两个物理 fields 求导，左侧是
\(-2E[M_CK_C+K_CD_qK_C]\)；右侧两项分别来自两个 covariance 的二阶导，零场一阶 odd 导数消失。加回 \(\sqrt q\) 后是
\[
 2f_kE_{Q_k}(M_CB_C+B_C^2)=(A^{(1)}a)_k+b_k.
\]
只作用根这一条 tensor leg，没有多余的三倍系数。重复物理标签是普通 partition 导数，也包含在该恒等式中。

零场负四 cumulant 的逐项非负性以及 \(qF\le w\) 给 \(0\le b\le a\)。源活跃 Schur 界给 \(\|A\|\le1\)。将上述式与 \(E_{Q_k}B_D=a_k/(2f_k)\) 配对并乘原 \(4f_k^2/T_0\)，恰好得到
\[
 E_{\Pi_0}\!\left[M_C+
 \frac{\langle B_C^2,B_D\rangle}{g_k(C,D)}\right]
 =\frac{\langle a,A^{(1)}a+b\rangle}{T_0}\le2.
\]
\(\langle B_C^2,B_D\rangle\ge0\) 源于 entrywise 非负的三项乘积，不是错误的 PSD deletion order。交换 \(C,D\) 并丢弃两个非负成本，得 \(E_{\Pi_0}W\le4\)。该 contraction 必须完成全部根求和；不是每根的四。

本审者全读 GM 主/整票并独立核算上述直接输入。GM 整票中的 raw-main 行精确匹配现缓存 245 LF 身份；未宣称重新定位其独立作者接收或新审完 NW/NL 等祖先。

### 8.2 常数、边界与量词

因此 \(M_{1,E}\le4e^{12T\delta_Rb_R^2}\) 确实是实际正时间预算。事件没有假设 \(|C|,|D|\) 或其质量有界，允许大 interiors。取 \(b_R=\delta_R^{-1/4}\) 给 \(b_R\to\infty\)、\(\delta_Rb_R^2=\sqrt{\delta_R}\to0\)，于是两项**上界**趋其初始常数。

这里不推出 \(L_E(t)-\Pi_0(E)\to0\)、不推出 sector 的正质量下界，更不证明完整 \(L\) 趋一。实 \(R\) 全部适用；有限域统一是由原无限 \(\lambda_R,\delta_R\) 确定界给出，不能独自创建无限 \(\Pi_0\)。

若 \(r(C)\) 为外侧正边界顶点数，每个外侧点至多 6 个内侧邻点，故 crossing endpoints 总数至多 \(7r(C)\)。这仍是物理边界，观察率为零的点也不能未经定义删除。满域时外侧边界为空，前述 cut convention 一致。GPL19–20 及全部量词 PASS。

## 9. GPL21、来源差别与最终判定

GPL21 是原非负量按互补静态事件精确分解。小 \(\Pi_0(E^c)\) 本身不能控制 \(E_{\Pi_0}1_{E^c}WN_{CD}\) 或 \(E_{\Pi_0}1_{E^c}N_{CD}\)；稿件明确保留这两个实际加权问题。GPL18 的 boundary exponential fee 没有在全原分布下被支付。

GPI 的 first-power cardinality KL 控制的是不同的绝对 posterior 信息；GPL 的 squared-cardinality 控制相对 output density，包含无小 pin-probability 损失的 inverse moments。CBG 的三标签条件输出漂移与 GPL 的原分母输出创新不同，旧机制归属已保留。BIP 的 simultaneous profile 可对某些 cuts 给更小参数，本稿没有声称一致优于全部旧边界结果。

本稿没有以正 density ratios 代替 signed 四端点 tensor；没有支付 inverse two-point loss、small-spectrum remainder、signed cumulative term、完整 \(M_1/L\)、原临界规范化正第四幅度或全场极限。原 \(N^{-2}\) native 研究也不由此 \(\Pi_0\) 定理自动获得转移。

**终审 PASS：GPL1–21 全部编号、全部未编号证明、source/freeze/guard 及以上原 law/限序/角色范围。0 必改，0 blocker，0 候选修补。** 概率直径、原创新、无限输出 Fatou 与原 Gram 子扇区都按实际对象成立；有限几何增量不被扩大为完整原题解决。

此票仅在最终实际全文自读、delivery 全文自读和完整七身份守卫后正式交付。所有作者及旧来源字节保持原样。数学全为人工解析；自写 uv Python 仅用于文本、JSON、路径、时间与 hash。未运行数学程序、收到的 helper、Git CLI，未读 AGENTS2，未改 repo/remote/其它 unit，也未打开其它形成稿。真实作者接收与 root 采用均是交付后的独立行为。
