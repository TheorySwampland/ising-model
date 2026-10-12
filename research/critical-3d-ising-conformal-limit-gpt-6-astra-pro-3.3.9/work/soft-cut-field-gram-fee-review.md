# SCF 完整非作者、非盲数学审查

Ising 3.3.9。审者：/root/overlap_subdivision_review。2026-10-12 UTC。**完整 SCF1–31、全部未编号证明、作者 freeze、来源与适用范围 PASS；必改数学项 0，未解决 blocker 0，候选修补 0。** 本票写定后实际全文自读，再交付精确冻结身份；它不修改作者两件冻结对象或任何旧来源。

本票接受的是有限原实际 law 下的一项充分费用改进及其严格校准。它没有支付一般图或原临界三维模型的剩余指数费用，也没有把原 likelihood-only \(\mathcal L\) 升级为 moving 第四张量或原共形场结论。

## 1. 精确冻结对象、实际全文阅读和角色

| 对象 | bytes / LF / CR | SHA256 | Git blob |
|---|---:|---|---|
| soft-cut-field-gram-fee.md | 29,010 / 395 / 0 | 39978f1c039a920516d9eb04a59a24ce55ddc8141e809f3c5d882d6d85feed8f | edc993fdb464068a06657668f63cb5d4d5bd30fb |
| soft-cut-field-gram-fee-author-freeze.json | 34,049 / 499 / 0 | d0c27083304baf344527c32f5b6ba93d078214ae58e530aaa606b2531a396f94 | 6c9ae83bbb4d49c2df3f36a809217175a0c34739 |

路径均在 /workspace/scratch/8adc72944d9b/。作者 /root/repeated_sector_bounds 在已授权持续研究的续程中、root 会话中断期间，将两件精确完整冻结对象交给本审者执行这一次完整审查；本审者已向 root 同步该调度事实。没有将此过程说成 root 已经完成新采用阅读，更没有接管它未交付的 CIG 审票。

本人在收到精确冻结身份后才首次打开 SCF。主稿完整读取范围为 **1–150、151–300、301–395**；freeze 完整读取范围为 **1–175、176–350、351–499**，各返回均完整无截断。核查覆盖每个编号、全部未编号证明、实际 law、源与率、归一化、退化情况、极限、来源和形成说明，不以摘要或标签代替全文。

本人未参与 SCF 形成，未在冻结前打开其主稿、checkpoint 或 calibration，未给作者提供任何半场、heat-bath、entropy、星族或 Gram 计算的形成步骤。此前收到的只有等待冻结的角色通知。本人是旧 APM 和 OGM 的指定完整非作者审者，也是本 unit NMT、NSM、NCP 的数学作者；这些既有关系予以披露，但不构成 SCF 形成贡献。本票是一张非作者、非盲完整票，不声称与全部祖先无历史关系，不增加旧来源票数。

本人没有打开 root 的 CIG review draft，也没有采用 SCF 作者在冻结时尚未收到的 BIP 审票或作者接收。CIG 所需 calculus 在 SCF 内完整重证；BIP 在这里仅提供明确列出的 profile 和费用定义。作者自读、源账、消息和未来实际接收均不算本票之外的独立票。

## 2. 原有限实验、完整 current 与 Gram：SCF1–5

### 2.1 所有源和观察坐标保持原态

原模型是有限、无自环、有限非负 pair 耦合、自由零场 Ising。\(s_i=\sqrt{q_i}\sigma_i\) 在整个原顶点集定义，因此
\[
\|s\|^2=\sum_iq_i,\qquad
A_{ij}=\sqrt{q_iq_j}G_0(i,j),\qquad A_{ii}=q_i.
\]
没有删去零率的物理自旋；它们仍可传递原耦合，只是在加权信号中为零。正源但零率的点仍在 \(X,F_k\) 和端点混合内。

适配 \(q_iF_i\le w_i\) 与完整观察空间的 \(\rho=\|A\|_{\rm op}\le1\) 必须区分。源自由观察块并不因适配而自动得到此谱界。SCF 正文已显式区分：有限确定集合的 score／likelihood 论证无需适配或人为截率；涉及 \(\rho\) 时使用实际完整矩阵范数；星族另行证明其完整谱界。不存在把 GL 的 source-active block 范数暗中当成一般完整空间范数的问题。

### 2.2 两份 current 权和重复根

采用 \(Z_U(0)=2^{-|U|}\sum e^{\sum J_e\sigma_e}\)，使其恰为 source-empty current partition。对完整 sourced-plus-vacuum 正支撑联合根组件分解，内部权为 \(W_{xk}(C)\)，每条 crossing current 均为零，外部两个 current 分别无源。因而外部贡献恰为 \(Z_{V\setminus C}(0)^2\)，除以两份全域 source-empty 分母后得到
\[
\widehat Q_{xk}(C)
=W_{xk}(C)\frac{Z_{V\setminus C}(0)^2}{Z_V(0)^2}.
\]
对 \(C\) 求和为 \(G_0(x,k)\)。将端点先验 \(w_xG_0(x,k)/F_k\) 与该源扇区内两-current 概率相乘，得到 SCF2 的 \(Q_k\)，没有额外 \(G_0\) 或顶点数因子。

当 \(x=k\)，只有奇偶 source 取消，物理 root mark 保留；singleton 内两条零 current 给 \(W_{kk}(\{k\})=1\)。这正是后面星族 atom 所用的原重复根渠道。它不是我 NCP 中一条 current 的完整 odd-edge 分量，也不是自由选择的 connected-set law。

### 2.3 均值在平方内，Gram 权只用一次

本次全文读到的 RP1–3 给零场恒等式
\[
\kappa_{4,0}(X,s_i,s_j,s_k)
=-2f_kE_{Q_k}(B_C)_{ij}.
\]
故所有有序 \(i,j,k\) 与全部重合标签求和，正好是 SCF3 的
\[
T_0=4\sum_kf_k^2\|E_{Q_k}B_C\|_{\rm HS}^2.
\]
没有 Jensen 放大或 \(1/6\) 的额外归一化。RP 的另一预算定义使用 \(6E_0X^2\)，该因子在当前相对 Gram 概率中不被新增或丢失。

零场域比较给 \(0\le B_C\le A\) 逐项成立。两个同根支持组件都含 \(k\)，所以加权对角项为 \(q_k\)，\(g_k(C,D)\ge q_k^2>0\) 对 active root 成立。展开均值平方可见
\[
\sum_{k,C,D}4f_k^2Q_k(C)Q_k(D)g_k(C,D)=T_0.
\]
因此 \(\Pi_0\) 是原完整概率，\(g_k\) 只出现一次。其 Gram 重加权之后不再声称 \(C,D\) 独立。以上只用逐项非负性，不要求 \(B_C\) 是 PSD。

若 \(F_k=0\)，非负 raw current 权之和为零，原源响应与该 cumulant channel 也为零；若 \(q_k=0\)，它在完整张量中的权为零。无 active root 时不形成 \(\Pi_0\) 或归一化 \(\mathcal L\)。

### 2.4 同一实际输出与第三次逆密度

对 \(t>0\)，在全部原坐标上使用 Brownian endpoint Gaussian 密度 \(\varphi_t\)，则
\[
p_t(z)=\varphi_t(z)e^{-t\sum_iq_i/2}\zeta_V(z),\qquad
p^0_{C,t}(z)=\varphi_t(z)e^{-t\sum_{i\notin C}q_i/2}
              \zeta_{V\setminus C}(z).
\]
删除 signal 的坐标仍有同一个 pure-noise factor。比值恰为 \(e^{tM_C/2}R_C\)，所以单次原 \(P_t\) 期望留下
\[
E_{P_t}R_C^2R_D^2
=e^{-t(M_C+M_D)}
  \int (p^0_{C,t})^2(p^0_{D,t})^2p_t^{-3}.
\]
两个删除集允许相交甚至相等；重合质量仍在 \(M_C+M_D\) 里计两次。改用 \(Y=z/\sqrt t\) 只改变共同坐标 Jacobian，不改变该恒等式。\(t=0\) 则直接为一。

该密度、原当前 law 和初始 Gram 与已全文读取的 RP／GL 接口一致。**SCF1–5 PASS；这些原接口保留旧归属。**

## 3. 两侧 cut charge、有限半场与 DSS：SCF6–8

\(b_C(i)\) 对每条原 crossing edge 的两端均计入原 \(J_e\)，所以其正支撑 \(\mathcal B_C\) 包含 cut 的两侧。它不同于仅位于补域的 \(B(C)\)，也不同于删除矩阵 \(B_C\)。cut comparator 保留原全部顶点，仅把 crossing 耦合置零，零场时分解为两边原 induced free priors。

本文 score fee 的确定向量是
\[
v_C(i)=2\sqrt{q_i}\,m_{\rm cut}(b_C/2)_i.
\]
cut graph 上零场各点均值为零，非负场单调性给 \(m_{\rm cut}(b_C/2)_i\ge0\)。这里场是有限的实际 crossing charge 的一半，不是 hard pin 或另一个 current law。

本人独立打开 [Ding–Song–Sun 官方 v3](https://arxiv.org/html/2107.09243v3)，实际核查 rendered 48–81 的有限模型、Theorem 1.1、Corollary 1.3 及相邻 mixed-field 警告。所需定理允许任意有限背景场和有限非负扰动；并没有沿任意 mixed-sign ray 的单调性。当前不审其完整归纳证明，也不采用临界处的 subcritical mixing 推论。

DSS 的逐项 covariance 上界加 FKG 和零场恢复非负边，给 SCF8。对加权 covariance \(\mathsf C_h\) 和任意实向量 \(a\)，
\[
a^{\mathsf T}\mathsf C_ha
\le |a|^{\mathsf T}\mathsf C_h|a|
\le |a|^{\mathsf T}A|a|
\le\rho\|a\|^2.
\]
这不是 \(\mathsf C_h\preceq A\) 的声明。对 \(L(\theta)=\log E_{\rm cut,0}e^{\theta a\cdot s}\)，有 \(L(0)=L'(0)=0\)、\(L''(\theta)\le\rho\|a\|^2\)；两次积分即 SCF8 的 sub-Gaussian 式。所有倾斜场有限，零率坐标无需反演。**SCF6–8 PASS。**

## 4. full/cut 的有限 heat-bath 次序与半场 score：SCF9–11

先比较 lower cut law 与 full law。若当前 full 配置逐坐标不低于 lower cut 配置，更新点 \(i\) 的非 crossing 邻居贡献亦不低，而 full 的 crossing 局部场至少为 \(-b_C(i)\)。因此 full 条件 plus 概率不低于 cut 在背景 \(h-b_C\) 下的 plus 概率。共同更新位置、共同 uniform 能维持该次序。

对 full 与 upper cut 同理：upper 配置的非 crossing 局部场不低于 full，额外确定场 \(+b_C(i)\) 至少抵消 full crossing 邻居的任何可能贡献。于是 upper cut 的条件 plus 概率不低于 full。

有限耦合和有限实场使每个有限 spin heat-bath 链不可约并具有唯一 stationary marginal。对上述保持次序的联合链取 Cesàro 平均及收敛子列，得到具有正确两边 stationary marginal 的有序 coupling。因此 SCF9 的两侧 stochastic order 成立。空图是单态退化情形。这个证明没有使用 mixed-field coupling monotonicity，更没有给原 current 支撑建立 FKG。

在固定 cut graph 上，将 DSS 的非负扰动取 \(b_C/2\)。背景先取 \(h+b_C/2\)，再取 \(h-b_C/2\)，分别得到
\[
m_{\rm cut}(h+b_C)-m_{\rm cut}(h)
 \le 2m_{\rm cut}(b_C/2),\qquad
m_{\rm cut}(h)-m_{\rm cut}(h-b_C)
 \le 2m_{\rm cut}(b_C/2).
\]
两左边非负来自普通场单调性，右边的因子二来自零场 spin flip。使用完整 \(b_C\) 作扰动会得到另一更粗的式；这里两次 background shift 恰好验证作者所用的一半。

SCF9 将 full mean 夹在同样的两端，因此 full mean 与 cut 在同一 \(h\) 的 mean 的差，无论符号如何，逐项绝对值都被上式右端控制。乘 \(\sqrt{q_i}\)，平方求和得到
\[
\|E_{{\rm full},h}s-E_{{\rm cut},h}s\|^2\le\mathscr E_C
\]
对所有实 \(h\) 一致成立。没有把各坐标最坏场声明成同一个物理样本；这是每一固定场都成立的确定上界。**SCF9–11 PASS。**

## 5. 原实际 innovation 与相同输出积分：SCF12–16

### 5.1 cut-output comparator 与 deleted-noise law 不混用

cut-output prior 仍在 \(C\) 内保留原 induced signal。因此它与 full prior 都有确定的同一平方范数 \(\sum_iq_i\)，不同于 \(p^0_{C,t}\)。共同 Gaussian 和该范数修正相消后，
\[
\ell_C=\frac{p_t^{{\rm cut},C}}{p_t}
=\frac{\zeta_C\zeta_{V\setminus C}}{\zeta_V}
=\zeta_C R_C.
\]
free zero-field induced prior 的 \(E s=0\) 给 \(\zeta_C(z_C)\ge1\) 对每个实 \(z_C\) 成立，故 \(R_C\le\ell_C\)。

这是合法的逐输出上比较。它没有以 cut prior 生成原目标中的自旋，没有给原 current、\(\Pi_0\)、原率或 \(P_t\) 重新归一化，也没有将 SCF5 的 deleted-noise law 改叫 cut-output law。即使 \(C=V\)，cut 与 full 相同、\(\ell_C=1\)，而 \(R_C=1/\zeta_V\le1\)，两者也明确不同。

### 5.2 正确过滤中的 Brownian

有限静态 signal 混合相对于 Wiener measure 的密度是
\[
L_\mu(t,z)=E_\mu
   \exp(s\cdot z-\tfrac12t\|s\|^2).
\]
当前平方范数为常数，因此该混合的 posterior 是相应 Ising prior 在原物理场 \(h_i=\sqrt{q_i}z_i\) 下的 law；观察路径的充分统计量是 endpoint \(z(t)\)。Bayes 与有界 signal 给原过滤下的 innovation
\[
d\mathcal W=dz-m_{\rm full}\,dt
\]
为 Brownian。原 independent planted noise \(W\) 本身不是被拿来代替这个 innovation。

亦可直接对 \(\log L_\mu=\log\zeta_\mu-\tfrac12t\sum_iq_i\) 用 Itô：\(\operatorname{tr}\operatorname{Cov}_\mu(s)=\sum_iq_i-\|m_\mu\|^2\)，故
\[
d\log L_\mu=m_\mu\cdot dz-\tfrac12\|m_\mu\|^2dt.
\]
两套混合相减，令 \(\Delta=m_{\rm cut}-m_{\rm full}\)，再代原 innovation，得到
\[
d\log\ell_C
=\Delta\cdot d\mathcal W-\tfrac12\|\Delta\|^2dt.
\]
漂移交叉项准确相消，符号与 SCF13 一致。SCF11 逐场成立，故对整个原随机轨迹亦有 \(\|\Delta\|^2\le\mathscr E_C\)。

### 5.3 \(p\) 次矩与 common-output Cauchy–Schwarz

对任意有限 \(p\ge1,t\ge0\)，
\[
\ell_C(t)^p
=\mathcal{E}\!\left(p\int_0^\cdot\Delta\,d\mathcal W\right)_t
  \exp\!\left(\frac{p(p-1)}2\int_0^t\|\Delta\|^2du\right).
\]
二次变差至多 \(p^2t\mathscr E_C<\infty\)，确定 Novikov 界保证该 stochastic exponential 的期望为一。因 \(p(p-1)\ge0\)，其余因子可由确定指数上界移出。于是 SCF14 及 \(R_C\le\ell_C\) 给 SCF15。\(p=1\) 也是正确端点；\(\ell_C\) 本身是归一化 likelihood，而 \(R_C\) 只需其矩上界。

两个确定集合的四次矩均在同一个原 \(P_t\) 下估计，Cauchy–Schwarz 给
\[
E_{P_t}R_C^2R_D^2
\le(E R_C^4)^{1/2}(E R_D^4)^{1/2}
\le e^{3t(\mathscr E_C+\mathscr E_D)}.
\]
常数 \(3\) 来自 \(4(4-1)/2=6\) 后各取平方根。没有假设两因子独立。最后仅按原非负概率 \(\Pi_0\) 求和，得到 SCF16。这里估计的对象仍是 SCF5 的同一个三次逆密度积分。**SCF12–16 PASS。**

## 6. 旧线性费用比较与有限熵饱和：SCF17–22

沿 cut graph 上的非负场路径 \(\theta b_C/2\) 积分 covariance，零场 mean 为零，故
\[
2m_{\rm cut}(b_C/2)\le G_{\rm cut}b_C\le G_0b_C
\]
逐项成立。两边非负，乘原 \(\sqrt Q\) 并逐项平方得到
\[
\mathscr E_C
\le b_C^{\mathsf T}G_{\rm cut}QG_{\rm cut}b_C
\le b_C^{\mathsf T}G_0QG_0b_C=K_C.
\]
本人定向读到的 CIG1 与 CIG3 正是这个 \(K_C\) 和系数 \(3t\)。此处比较所需 finite calculus 已在 SCF 自足重建，无需借用未交付的 CIG 审票。**SCF17–18 PASS。**

令 \(\mu=\mu_{\rm cut,0}\)、\(\nu=\mu_{\rm cut,b_C/2}\)。所有有限配置概率均正。对任意实 \(a\)，有限 entropy 变分式及 SCF8 给
\[
D_{\rm KL}(\nu\Vert\mu)
\ge a\cdot E_\nu s-\log E_\mu e^{a\cdot s}
\ge a\cdot E_\nu s-\tfrac12\rho\|a\|^2.
\]
第一步也直接来自在 \(\nu\) 下对 \((d\mu/d\nu)e^{a\cdot s}\) 用 Jensen。若 \(\rho>0\)，取 \(a=E_\nu s/\rho\)，即
\[
\|E_\nu s\|^2\le2\rho D_{\rm KL}(\nu\Vert\mu),\qquad
\mathscr E_C\le8\rho D_C^+.
\]
若 \(\rho=0\)，由 \(A_{ii}=q_i\) 得所有率零，不需取逆。**SCF19–20 PASS。**

对辅助标量 \(U_C=b_C\cdot\sigma/2\) 和 \(\psi(u)=\log E_\mu e^{uU_C}\)，有
\[
D(\nu_u\Vert\mu)=u\psi'(u)-\psi(u),\qquad
\frac{d}{du}D(\nu_u\Vert\mu)=u\psi''(u)
=u\operatorname{Var}_{\nu_u}(U_C)\ge0
\]
对 \(u\ge0\) 成立。有限 \(b_C\ge0\) 的最大值集合，恰为所有 \(\mathcal B_C\) 自旋为 plus 的事件；不强迫其它坐标。

若此正支撑非空，令 \(u\to\infty\)。有限配置求和将 \(\nu_u\) 收敛到 \(\mu\) 在该事件上的条件法。最大值外有严格正有限能隙，使 \(u(\psi'(u)-\max U_C)\to0\)，而 \(\psi(u)-u\max U_C\to\log\mu(\sigma_{\mathcal B_C}=+)\)。因此 entropy 极限准确为该事件概率的负对数。

从 \(u=1\) 到无限的单调性给有限半场 entropy 的上界。cut 零场仍为 ferromagnet，每点 plus 概率 \(1/2\)；有限 FKG 迭代给
\(\mu(\sigma_{\mathcal B_C}=+)\ge2^{-|\mathcal B_C|}\)。于是 SCF22 的全部常数成立。无限辅助场只用于界有限场的 entropy，不改变原模型或实际输出。若 \(\mathcal B_C=\varnothing\)，则 \(U_C=0\)、\(\nu=\mu\)、\(\mathscr E_C=D_C^+=0\)。**SCF21–22 PASS。**

## 7. Canonical 星族的原源、原率及完整 Gram atom：SCF23–26

### 7.1 原比例率与完整谱界

令 \(a=n^{-1/2}\)、\(J=\operatorname{atanh}a\)、\(w_i=1\)，\(n\ge2\)。中心 fair，给定中心后叶自旋独立，故
\[
G_0(0,i)=a,\quad G_0(i,j)=a^2\ (i\ne j\text{ 为叶}),\quad G_0(i,i)=1.
\]
由此
\[
F_0=1+na,\qquad F_i=1+a+(n-1)a^2,\qquad
F_0-F_i=(n-1)a(1-a)\ge0.
\]
所以这里确为同一 finite star 的 canonical prescription
\(q_i=w_i/\max_jF_j=q_n=1/(1+\sqrt n)\)，不是为某个坏 component 另外选择的率。

所有源和率严格正，\(q_nF_i\le1=w_i\)，完整矩阵 \(q_nG_0\) 的行和至多一。对称矩阵的绝对行和界给 \(\rho_n\le1\)。同时
\[
(n+1)q_n\ge n/(2\sqrt n)=\sqrt n/2\to\infty .
\]
这不是有界总观察率类。没有要求 \(\rho_n\) 等于一或有正下界，也没有把有限 \(n\)-依赖 normalization 认作原临界三维的 \(\lambda_R\)。**SCF23–24 PASS。**

### 7.2 原重复根 atom 的概率

取 \(k=0,C_*=\{0\}\)。原 endpoint 只能是 \(x=0\)，singleton 内两个 current 均零。对 star 的归一化 spin partition 逐叶求和，\(Z_V(0)=(\cosh J)^n\)；删中心后叶彼此独立，补域零场 partition 为一。因此
\[
Q_0(C_*)=F_0^{-1}(\cosh J)^{-2n}
=q_n(1-1/n)^n=q_nu_n.
\]
这也等于原 repeated-endpoint prior \(q_n\) 乘每条边两 vacuum currents 都为零的概率之积；不会少掉一份 vacuum 或把奇偶零源当成未标记根。

\(f_0^2=q_nF_0^2=1/q_n\)，\(g_0(C_*,C_*)\ge q_n^2\)。每个量来自与其它 root 共用的原 law，atom 不是条件于人为选择几何后重新归一化的概率。**SCF25 PASS。**

### 7.3 完整 \(T_0\) 不能被省略

逐项 \(0\le E_{Q_k}B_C\le A_n\) 给
\(\|E_{Q_k}B_C\|_{\rm HS}^2\le\operatorname{tr}A_n^2\)。这里是均值矩阵的逐项界，不是以 \(E\|B_C\|^2\) 替换其平方。

所有 \(n+1\) 个 root 的
\[
\sum_kf_k^2=\sum_kq_nF_k^2\le(n+1)/q_n,
\qquad \operatorname{tr}A_n^2\le n+1
\]
来自上节 \(F_k\le1/q_n\) 与完整谱界。因此
\(T_0\le4(n+1)^2/q_n\)，包含了其它 root 的全部归一化贡献。

而所选 atom 的原 numerator 至少为
\(4(1/q_n)(q_nu_n)^2q_n^2=4q_n^3u_n^2\)。除以完整 \(T_0>0\)，得
\[
\Pi_0(0,C_*,C_*)\ge\frac{q_n^4u_n^2}{(n+1)^2}.
\]
对 \(n\ge2\)，\(\log(1-1/n)\ge-1/(n-1)\) 给
\(u_n\ge e^{-n/(n-1)}\ge e^{-2}\)；再用
\(q_n\ge(2\sqrt n)^{-1}\)、\((n+1)^2\le4n^2\)，正好得到 \(e^{-4}/(64n^4)\)。所有不等号方向和系数四都正确。**SCF26 PASS。**

## 8. 真正原 \(\Pi_0\) 下的三种费用分离：SCF27–30

在这个 atom，原 charge 是中心 \(nJ\)、每叶 \(J\)。由于 \(G_0\) 和 charge 逐项非负，\(K_{C_*}\) 的中心坐标贡献至少为 \(q_n(nJ)^2\)。\(J\ge\tanh J=a\) 给
\[
K_{C_*}\ge q_nn\ge\sqrt n/2.
\]

BIP6–7 的 \(B(C_*)\) 恰为全部叶；SCF 使用的 \(\Gamma(C_*)\) 是原 full prior 在该 all-plus event 下的加权完整 mean square。每个 pinned 叶项贡献 \(q_n\)，故
\(\Gamma(C_*)\ge nq_n\ge\sqrt n/2\)。其余中心项非负，未被用于此下界。这个计算确实涉及 profile 本身，并非仅涉及 BIP 的 cardinality 上界。**SCF27 PASS。**

取原 \(\Pi_0\) 中 \(C=D=C_*\) 的单个正 atom，两个旧费用的指数均非负，故
\[
E_{\Pi_0}e^{3t(K_C+K_D)}
\ge\frac{e^{-4}}{64n^4}e^{3t\sqrt n},
\]
\[
E_{\Pi_0}e^{(26t+4\rho_nt^2)(\Gamma(C)+\Gamma(D))}
\ge\frac{e^{-4}}{64n^4}e^{26t\sqrt n}.
\]
任意固定 \(t>0\) 时，指数增长超过该多项式概率损失，两式均趋无穷。无需 \(\rho_n\) 的正下界，也不变更时间随 \(n\) 的次序。任意声称统一正时间区间内支付这些具体费用的图无关常数，都会受到这种固定正时间检验。

这些是不再省略 \(T_0\) 的完整 root/component/Gram 平均。它们只是特定充分上界费用发散，不是 \(N_{CD}\)、\(\mathcal L\) 或真实第四张量发散。BIP 在此只用已经读到的 exact profile／exponent 定义，其未采用的其它 theorem 不参与上述证明。**SCF28 PASS。**

### 8.1 新 soft fee 覆盖全部支持组件

star 中任意 connected nonempty set 不是“含中心和 \(m\) 个叶”，就是“一个 singleton 叶”。这是原 complete positive-union component 的全部几何可能，不是典型事件分解。

若 \(C\) 含中心和 \(m\) 叶，cut graph 是一个 \(m\)-star 加 \(n-m\) 个孤立外叶。其半场为中心 \(H=(n-m)J/2\)，保留内叶为零，外叶为 \(J/2\)。因保留叶零场，各叶求和的 \(\cosh J\) 不偏向中心，其中心 mean 为 \(\tanh H\)，每个保留叶 mean 为 \(a\tanh H\)，每个外叶 mean 为 \(\tanh(J/2)\)。于是 SCF29 第一支成立。

若 \(C\) 是 singleton 叶，detached 叶和剩余 star 的中心均收半场 \(J/2\)；其它叶零场。中心 mean 与 detached 叶 mean 均为 \(\tanh(J/2)\)，其余每叶 mean 为 \(a\tanh(J/2)\)。这给第二支中的准确 \(2+(n-1)a^2\)，没有少算 cut 两侧。

\(ma^2\le1\)、\(n\tanh^2(J/2)\le na^2=1\) 给第一支至多三；第二支的括号至多三，而 \(\tanh^2(J/2)\le1\)。所以每个支持组件都有 \(\mathscr E_C\le12q_n\)。全组件对应 \(m=n\)，charge 和费用均恰为零。**SCF29 PASS。**

对任意原支持 \(k,C,D\)，指数至多 \(72q_nt\)。完整 \(\Pi_0\) 已是概率，故
\[
1\le E_{\Pi_0}e^{3t(\mathscr E_C+\mathscr E_D)}
\le e^{72q_nt}\to1.
\]
在每个固定 \([0,T]\) 上，用 \(e^{72q_nT}-1\to0\) 得一致收敛。这里不再需要估计 \(T_0\)；它在定义概率时已经原样保留。这也没有声称真实 \(\mathcal L(t)\) 必然趋一。**SCF30 PASS。**

### 8.2 旧森林与 off-diagonal 结果不重计

已全文读取并核对其完整审票的 GL18–19，给所有有限 forest、所有实 field 的原 current 初始 Gram 质量至多一。因此该 star family 的真实 \(\mathcal L(t)\le1\) 早已由 GL 支付，SCF 没有给它添加新的实际质量 theorem。

本人作为旧 OGM 审者，本次又直接回读 OGM1 的 exact ordered 定义。当前 star 中，中心—叶两个方向的 \(G_{ij}^2\) 总和为 \(2na^2=2\)，不同叶的有序总和为 \(n(n-1)a^4=1-1/n\)。故原 \(\mathcal S=q_n^2(3-1/n)\to0\)，SCF 的比较句无误。

KH/APM 旧 individual-pair star／product／弱连接机制亦保持其既有归属。当前校准的新合同是三个具体充分费用在同一个原完整 Gram 平均中的差异，不是重做森林原 \(\mathcal L\) 支付，也不是否定旧 individual-pair 障碍。

## 9. 原三维代入、退化情形和 moving 范围：SCF31

SCF31 只是对一个实际有限物理图 \(H\) 代入原 prescribed \(q_x=w_R(x)/\lambda_R\)：
\[
\mathscr E_{H,R}(C)
=\frac4{\lambda_R}\sum_{x\in H}w_R(x)
   m_{{\rm cut}(H,C),b_C/2}(x)^2.
\]
它没有把原 \(\lambda_R\) 换成 finite star 的 \(1+\sqrt n\)，没有重调率，也没有给缺失的 infinite original normalization 新建存在性 theorem。

要在原三维路线使用 SCF16，仍须在原有限 \(\Pi_{0,H,R}\) 下支付完整
\(\exp[3t(\mathscr E_{H,R}(C)+\mathscr E_{H,R}(D))]\) 的所需一致控制，再处理适用的 infinite-volume/current-Gram passage。本文没有完成这些步骤。增长 degree、衰减耦合的 star 不构成固定最近邻度数和固定临界耦合 cubic model 的反例。SCF22 的 count fee 也不是原 current boundary tail 定理。

如果 cut 没有正耦合 crossing，\(b_C=0\)、cut=full、\(\mathscr E_C=0\)，partition factorization 给 \(R_C=1/\zeta_C\le1\)；\(C=\varnothing,V\)、零 coupling 与 disconnected graph 都覆盖。零率仍不删除物理自旋或产生逆率。若 \(\rho=0\)，所有率为零、所有 \(\zeta\) 与比值为一；没有 active root 时只保留 raw 零张量，不形成 normalized \(\Pi_0\)。

moving \(H_C(h)\) 是 posterior covariance／score 组合，并非当前固定 \(B_C(0)\) 的 Gram mark；SCF 的固定集合 likelihood moment 不控制 RP5 中的 moving contraction 或其可能的符号与 \(g^{-1}\) 因子。因此没有原正第四振幅、非 Gaussian 场极限、固定纯幂或 OS／cluster／共形后果。

全 Gaussian 仅是当前路线的一个原探针。原题要求的全部实 Schwartz 混合矩、固定 \(c,\Delta\)、全部正实 mesh 的无子列唯一场，以及完整有限像 Möbius/SCT 联合目标保持 OPEN。**SCF31 和全部末尾边界、退化声明 PASS。**

## 10. 本审者实际来源读取与字节范围

以下是本审者本轮实际读取，不复制作者的历史全文账。27 个来源的完整路径、SHA256、bytes 和 LF 由精确 SCF author-freeze 绑定，本人已逐项与实际本地字节比较。连同主稿和6件历史保护对象共 **34 个不同文件，0 mismatch**，首次完成于 2026-10-12T16:36:08.021965+00:00。字节核对不是正文阅读。

| 来源 | 完整 LF | exact Git blob | 本审者本轮实际读深及范围 |
|---|---:|---|---|
| RP main | 266 | 016dbf0d0bddadbda6910aa0f24852657732f497 | 新全文1–150、151–266；原 current、零场张量、一次 Gram 与共同输出；未新增祖先票。 |
| RP full review | 217 | d8ba732cb9a75395b695a3120ae7a3bfea6b6e9e | 新全文1–217；亲见对同 main 身份的完整 RP1–10 PASS；其来源全读范围不归入本人。 |
| GL main | 330 | 3fbd1217a482f7cbcdcbcf95e5a30b98ee68906b | 新全文1–170、171–330；原 actual 接口与 GL18–19 旧 forest 结论。 |
| GL full review | 157 | 69c513289e96d23a1b7ca27691fbcdb6c95a22af | 初次1–157的中段显示截断；实际用45–94无截断补齐，现已覆盖完整157。未把初次截断宣称完整。 |
| CBG main | 426 | bde1cdc0f940c7e8faa743e17df7ffb720faab12 | 仅1–135连续读取：原定义、归一化和旧边界方法；不称全文新读。 |
| CBG author freeze | 433 | 12a13c4d69cba17d07569886923696b58f473cab | 本次仅完整字节身份核对，不作语义全文阅读声明。 |
| CBG full review | 286 | a8880532d5a7bee1ead7c2db1531342a30af9765 | 本次仅字节核对，未直接新读其正文。 |
| CBG actual reception | 91 | 156a12ba64599da48bd16e50fb6a490df7545eb1 | 新全文1–91；亲见实际作者对精确286 LF票的接受，不把其复述算本人已读该票。 |
| CIG main | 352 | 9f57c0dc0a3f013a4c87699d4c864150f3fd37ad | 仅1–160连续读：K、旧 cut-output likelihood 和原接口；未审其完整 cubic calibration。 |
| CIG author freeze | 274 | 5e0c39f35e76f8a6e79ad7df02a1b63997ba1f41 | 仅字节核对；没有读取其未交付 review draft。 |
| BIP main | 334 | 69fcc8a725ab97aa689925fc1dcd658cbf3d5171 | 仅1–150连续读；采用 exact Gamma、complement boundary 和 exponent 作为比较定义，不依赖 BIP theorem。 |
| BIP author freeze | 354 | 6ae806cbc20d1e4aa0f053826f295cf7b1f5c790 | 仅字节核对；本次不读另行进行的 BIP 审票／实际接收。 |
| KH main | 319 | 1ef076b7b482cf292b887e88fffdd1e751031a5e | 本次仅字节核对；旧 APM 查重读取范围按本人历史完整审票保留，不新计全文。 |
| KH full review | 166 | f44854206ebcdcbe1ef02c1edf994aeb90433892 | 本次仅字节核对，旧归属比较；不新增 KH 票或接收。 |
| APM v3 main | 502 | a58ef5bc76e30d552bd4012a3f9f957e4f5a2368 | 本人旧完整指定审查的对象；当前只核字节，未重新全文读。 |
| APM final review | 388 | 1c8891e710887ed1cfa19d1adc08895c02baabfd | 本人所写并全文自读的旧票；当前仅核身份，不计 SCF 第二票。 |
| APM actual reception | 62 | 599afb7a79dc7249119b70b750390d55bc0f07bc | 当前仅核字节，不声称本轮全文读取其正文。 |
| OGM main | 470 | 83b12715ebba64c18abbe823cb5ba09babc3a01c | 本人旧完整审查对象；当前连续1–78及定向检索，核 exact ordered Soff 定义。 |
| OGM author freeze | 273 | 755854128820bfee433f90d61c475c7f7e138bcd | 本次仅身份核对；旧审查读深不扩为新的全文阅读。 |
| OGM final review | 494 | c93ac695535a7690f18f32748facfd0d11d1b71f | 本人已完成的旧完整票；当前仅身份，不重复投票。 |
| OGM actual reception | 126 | a9c1c6e22255ab6a4a83eaf793974d04d9c771c1 | 本次仅身份核对，不新称全文；旧链的实际接收身份保持。 |
| WR main | 337 | d4395a5ebe78a94055ba97f0dde786d558eca86f | 新读1–30、102–175；核原 symmetric-boundary 作者及 WR10/14–15 的已有有限 DSS 使用。 |
| WR checker review | 155 | 952b56ccd51169873c4ec85e0e08d510a51b27b5 | 本次仅身份核对；作者说过的 checker/calibration 范围不抬成本人新全文数学审查。 |
| conditional-response | 593 | 5eacf6575c55c01304e6e275d8c1cab02b07b778 | 本次仅身份；不使用其额外磁响应或 entropy theorem。 |
| joint-boundary-response | 311 | c5bb078f6fbbb7f38f7c58fb556e2b76d6d52894 | 本次仅身份；其实际原作者归属按原账保留，不因 SCF 作者读取而转移。 |
| joint-boundary-response review | 154 | 419152d67bab74519cb260a0116dc22ec054d248 | 本次仅身份，无新的正文读取或祖先票。 |
| patch-response | 469 | 77f182683e43546178187daae5b21caaa465d9c6 | 仅420–469连续读，含较早 peer cut-pressure intake 记录；没有新读被引用 peer 主稿。 |

RP／GL main 与 review 的 fixed-ref 来源及路径按 author-freeze 逐件绑定；GL/RP 两份完整审票直接绑定的 main Git blob 与实际缓存一致。两篇旧 main 中历史 pending／checkpoint 文字，不被改写；完整旧审票的精确身份另行证明其已审范围。本次没有新读它们独立命名的 author acceptance，也不把其旧 source/freeze 数百行自动算成本人的新阅读。

DSS 是本次另行直接核查的外部 primary 输入，不属于上述27个本地对象计数。工具返回官方 rendering 0–161，实际采用与核查的是模型、Theorem 1.1、Corollary 1.3 与 mixed-field 限制的48–81；不声称新的全篇证明审计。其标题与公式出处为官方 arXiv:2107.09243v3。

patch-response 的 420–469 是本人实际读到的早期 intake 记录。该记录指向 unit 3.3.8 的 field-weighted-cut-batch-06，fixed ref 3b9e1c32f0f16780ef15d6362e03fcaba241851e、blob 78c54e22d6933fdb96debead6b51bf054227355e；本人没有打开该 peer body，不把其 pressure 结果作为 SCF 前提。这里的归属承认不产生全局首创或全库查重承诺。

6件 preservation guards 仅按 bytes／LF／CR／SHA256／Git blob 核对，没有显示或语义阅读其正文，也没有让历史 checkpoint 成为新数学前提。尤其没有打开 root 未交付的 CIG 审票。作者 freeze 对自身历史阅读和形成的叙述仍是作者的角色记录；本票不声称亲历作者的所有旧操作。

## 11. 逐号完整判定与准确新增范围

| 项 | 判定 | 本票核查位置 |
|---|---|---|
| SCF1 | PASS | §2.1：完整原源、原率、实际 full-space rho 与适配边界。 |
| SCF2 | PASS | §2.2：两-current 正联合组件、外部平方、重复根与 raw 零渠道。 |
| SCF3 | PASS | §2.3：原第四张量、均值平方、g 一次和完整 T0。 |
| SCF4 | PASS | §2.4：同一原自旋／Gaussian 输出、实际物理场。 |
| SCF5 | PASS | §2.4：删除 signal 的质量因子与单次 P^-3。 |
| SCF6 | PASS | §3：两側 physical cut charge 与不同 boundary 符号。 |
| SCF7 | PASS | §3：全顶点 cut prior、有限半场、原 q 加权非负 mean。 |
| SCF8 | PASS | §3：精确 DSS 前件、逐项 covariance 与二次积分；无 Loewner 偷换。 |
| SCF9 | PASS | §4：有限 heat-bath 两侧比较与正确 stationary coupling。 |
| SCF10 | PASS | §4：两次 DSS half-field background shift 与正确系数二。 |
| SCF11 | PASS | §4：逐场 weighted score 的统一确定费用。 |
| SCF12 | PASS | §5.1：全范数 cancellation、cut-output 与 deleted-noise 的区分。 |
| SCF13 | PASS | §5.2：原 observation filtration、真正 innovation 与精确 drift。 |
| SCF14 | PASS | §5.3：有限 Novikov、p(p-1) 的方向及 p=1 端点。 |
| SCF15 | PASS | §5.3：同一原 P_t 的确定集合矩、全有限 p/t。 |
| SCF16 | PASS | §5.3：同输出 Cauchy–Schwarz 和未变的 Pi0 average。 |
| SCF17 | PASS | §6：非负半场路径的 covariance 积分。 |
| SCF18 | PASS | §6：逐项平方及 exact CIG 线性费用；时间常数不增加。 |
| SCF19 | PASS | §6：有限正概率的两种 cut priors 与 KL 方向。 |
| SCF20 | PASS | §6：entropy 变分、优化与系数8及 rho=0。 |
| SCF21 | PASS | §6：有限正场射线 entropy 导数和非负性。 |
| SCF22 | PASS | §6：有限配置最大值事件、entropy 极限与 FKG 概率下界。 |
| SCF23 | PASS | §7.1：canonical 等正源比例率及所有标签相关式。 |
| SCF24 | PASS | §7.1：全正适配、完整谱界及发散总率。 |
| SCF25 | PASS | §7.2：原 repeated-root singleton atom、双 vacuum 因子。 |
| SCF26 | PASS | §7.3：完整 root 和 T0 上界，精确原 Pi0 atom 下界。 |
| SCF27 | PASS | §8：原线性费用与 hard profile 本身的 sqrt n 下界。 |
| SCF28 | PASS | §8：完整原 Gram 平均的旧充分费用固定正时间发散。 |
| SCF29 | PASS | §8.1：每个 supported component 的两种精确 cut mean formula。 |
| SCF30 | PASS | §8.1：真实 full Pi0 soft fee squeeze 与 compact-time 一致性。 |
| SCF31 | PASS | §9：原 Gaussian/lambda_R 仅有限代入，未付三维与 moving 范围。 |

本票同时覆盖原 main 的所有未编号论证、末尾所有退化情形、角色、来源和 author-freeze。没有需通过额外未完成计算才能决定的数学项；没有建议作者回补一个新前提或改变原 law。

新增内容按作者所述的有限合同采用：specific full-versus-cut heat-bath sandwich 后接 DSS finite half-field，进入同一原 actual likelihood，继而有限 entropy saturation 与 full original Gram 下的 canonical fee separation。DSS、有限 heat-bath 方法、Gaussian mixture innovation、entropy 变分、树相关、原 RP/GL/CBG 接口以及 KH/APM/OGM 的旧结论均不重计为新一般定理。

## 12. 审票冻结、自读和后续实际接收

**整稿 PASS，0 必改数学项，0 blocker，0 候选修补。** 这是一张完整非作者、非盲 SCF 票；不是 CIG、BIP、GL、RP 或其它来源的新整稿票，也不预签 parent 采用和作者接收。

所有数学核查为手工解析重建。没有运行模拟、数值扫描、枚举、quadrature、CAS、符号 checker 或形式证明器。Python 仅通过 uv run --no-project python 核对文本／JSON／文件身份。仅新写本审票，不改作者两件、来源、历史保护件、旧 NCP 四链、repo、peer unit、remote 或 AGENTS.md；不读 AGENTS2.md 正文。

本票最终写定后，本人须实际全文自读全部内容，再复核主稿、freeze 和全部绑定身份及额外保留的 NCP 四链，才向作者和 root 交付精确 bytes／LF／CR／SHA256／Git blob。最终消息记录实际完成的自读范围和核验时间；本票不嵌入自身哈希，也不把尚未发生的实际作者接收写成已完成。

实际数学作者应亲自全文读取此最终精确审票，另写真实接收。root 恢复后的采用阅读另行记账，不增加第二票。本票及后续接收均不支付原临界三维正第四振幅或原全部实 Schwartz 共形场联合目标。

