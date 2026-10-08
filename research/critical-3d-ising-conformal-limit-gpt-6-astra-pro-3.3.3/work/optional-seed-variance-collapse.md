# 可选种子均值的主尺度等价：更小的实际 bubble 方差预算

第59批经[完整非作者审稿](review-optional-seed-variance-collapse.md)采用，全部数学正文保持。原待审及 AQ 状态属于冻结时的历史记录；AQ 已在第57批发布并另有精确绑定。root 是本稿作者。[来源、角色及仍开放预算](../input/optional-seed-variance-source-audit.md)。

Ising 3.3.3，2026-10-08 UTC。作者：root。此稿组合其他平等 unit 已发布的 SMV coverage/Efron–Stein 证明与本 unit AQ 的全 root bubble 估计；新改进是保留单种子 bubble 尺度，而不提前放大为 covariance operator norm。AQ 的作者贡献归 current_six_degree_continuation 与 root；此稿不是对 AQ 的独立审稿。完整非作者审稿待做。旧稿、其他 unit 和既有冻结文件未改。

在同一实际临界 Schwartz 自源的 CK 扩展律中，设 \(M_R\) 为原碰撞分量的源质量，\(\alpha\) 为完整 charge-zero 停止记录，\(S\) 为其独立可选种子。本文证明
\[
E\!\left[\left(E[M_R\mid\alpha,S]-E[M_R\mid\alpha]\right)^2\right]
\le C_f\chi_R^{3/2}=o(\chi_R^2).
\tag{SV1}
\]
这不是完整 \(M_R^2\) 或停止记录均值平方的上界。它将 SMV19 的可选种子方差 \(O(\chi_R^2)\) 改进为相对于该尺度消失的误差；SMV 的另两个非负预算仍开放。原碰撞条件及 \(\delta_R=D_R/(2V_R^2)\) 始终保留。

## 1. 固定图上的单种子常数

令 \(H\) 为任意有限 free、零场、非负有限二体耦合的 Ising 图。取两条独立原 vacuum currents，\(C_z\) 是包含孤立根的完整正支撑分量。取确定的非负观察者 \(g\)，确定 mandatory 集 \(A\) 与不交 optional 集 \(U\)，并在 \(U\) 上独立 Bernoulli 激活种子 \(S\)，与 currents 独立。对确定 \(T\) 定义
\[
M_H(T)=\sum_zg_z\mathbf1_{\{C_z\cap T\ne\varnothing\}},\quad
F(S)=E_H^{00}M_H(A\cup S),\quad F_0=F(\varnothing),\quad
\mu=E_SF(S).
\tag{SV2}
\]
此处的 \(F\) 已对实际 vacuum law 积分；尚未对可选种子积分。置
\[
B_g^H(t)=\sum_zg_zG_H(t,z)^2,\qquad
b_*=\max_{t\in U}B_g^H(t),
\tag{SV3}
\]
若 \(U=\varnothing\) 则 \(b_*=0\)。这里无需 \(g_t>0\)，也未用矩阵范数替代 \(b_*\)。

完整分量的逐样本 coverage 恒等式给，对 \(t\notin S\)，
\[
0\le F(S\cup\{t\})-F(S)
=E_H^{00}\!\left[g(C_t)\mathbf1_{\{C_t\cap(A\cup S)=\varnothing\}}\right]
\le B_g^H(t)\le b_*.
\tag{SV4}
\]
最后一步之前用的是精确 singleton switching \(E g(C_t)=\sum_zg_zG_H(t,z)^2\)，没有在该等式中插入额外事件。

另一个逐分量计数是
\[
\sum_{t\in S}\{F(S)-F(S\setminus\{t\})\}\le F(S)-F_0.
\tag{SV5}
\]
固定一份 current partition，左边只计没有 mandatory 种子且恰有一个被选 optional 种子的分量，每个计一次；右边还允许多个被选种子的分量。因此可先逐样本证明，再对同一个 vacuum law 平均。它不需要 current association 或 arbitrary-set deletion monotonicity。

若 \(p_t\) 为各 Bernoulli 参数，product variance tensorization 给
\[
\begin{aligned}
\operatorname{Var}_S F
&\le\sum_{t\in U}p_t(1-p_t)E_{S\setminus t}(\Delta_tF)^2\\
&\le b_*\sum_{t\in U}p_t E_{S\setminus t}\Delta_tF\\
&=b_*E_S\sum_{t\in S}[F(S)-F(S\setminus\{t\})]\\
&\le\boxed{\,b_*(\mu-F_0)\,}.
\end{aligned}
\tag{SV6}
\]
为说明第一行的常数，按固定顺序对独立 seeds 建立 Doob martingale，方差为各 martingale difference 平方之和。对尚未揭示的独立坐标用 Jensen，可将第 \(t\) 项上界为 \(E\operatorname{Var}_{S_t}(F\mid S_{\ne t})=p_t(1-p_t)E(\Delta_tF)^2\)。等价的独立重采样推导中，两个不等 Bernoulli 值概率为 \(2p_t(1-p_t)\)，与 Efron–Stein 的 \(1/2\) 抵消。此后只用 \(0\le\Delta_tF\le b_*\)、丢去因子 \(1-p_t\) 和 SV5。

\(p_t=0\) 或 \(1\)、空 \(A/U\)、断开图、重叠分量和零观察者均允许。可把必激活 optional 点移入 \(A\)，但证明不要求这样做。SV6 是 SMV3–SMV5 的同一证明保留更小常数的直接加强，不宣称 coverage 或 Efron–Stein 方法是本稿首创。

## 2. 实际临界全 root bubble

沿用原 \(\mathbb Z^3\) 最近邻临界自由零场，令
\[
G(x)=\langle\sigma_0\sigma_x\rangle,\quad
\chi_R=\sum_{\|x\|_\infty\le R}G(x),\quad f_R(x)=f(x/R)
\tag{SV7}
\]
且 \(f\) 固定、非零、非负 Schwartz。\(R\) 为充分大的实数。已有 infrared 输入 \(G(x)\le C/(1+\|x\|_\infty)\)、固定倍数 susceptibility 比较和 \(\chi_R\ge cR^{4/3}\) 保留各自来源范围。

下面重述 AQ11–AQ13，以明确 SV6 所需的是 bubble 而非 operator norm。对任意固定 \(c>0\) 和 \(u\ge1\)，三维壳层求和及 \(G^2\le(C/u)G\) 给
\[
\mathcal B_{cR}:=\sum_{\|x\|_\infty\le cR}G(x)^2
\le C_c\left(u+\frac{\chi_R}{u}\right)
\le C_c'\sqrt{\chi_R}
\quad\text{取 }u\asymp\sqrt{\chi_R}.
\tag{SV8}
\]
若 \(u>cR\)，外部和为空，所用上界仍成立。这是 OC13–OC14 的中心 bubble 分割。

平方核 \(G^2\) 是两份独立零场 spins 的 \(\tau_x=\sigma_x\sigma'_x\) 协方差，因而正定。对格点方块 \(B_k\)，取三角窗
\(\phi_k=(\mathbf1_{B_k}*\mathbf1_{-B_k})/|B_k|\)。
它在 \(B_k\) 上至少为 \(1/8\)，支撑在 \(B_{2k}\)，且不超过 1。对两份平移的 \(\tau\) 方块和用 covariance Cauchy–Schwarz，得
\[
\sup_y\sum_{x\in B_k}G(y-x)^2
\le8\sum_x\phi_k(x)G(x)^2\le8\mathcal B_{2k}.
\tag{SV9}
\]
这里从 \(G^2\ge0\) 与三角窗下界得到第一步，再用平移方块 covariance 的绝对值上界；没有要求每个方向上的点态空间单调性。

令 \(k=\lfloor R\rfloor\)、\(\ell=2k+1\)。整数格点被 \(\ell j+B_k\) 精确分割，且
\(a_{j,R}=\sup_{z\in\ell j+B_k}f(z/R)\le C_{f,N}(1+\|j\|_\infty)^{-N}\)，\(N>3\)。所以 \(\sum_j a_{j,R}\le C_f\) 一致。SV8–SV9 与 Tonelli 给
\[
B^*_{f,R}:=\sup_t\sum_z f_R(z)G(t-z)^2
\le C_f\sqrt{\chi_R}.
\tag{SV10}
\]
任何实际有限 free outer graph、CK 初始 edge-deleted graph 及其后的 vertex-deleted complement 都由 ferromagnetic GKS 支配于同一原无限 \(G\)。因此这些图的 optional-site \(b_*\) 统一不超过 SV10，包括远离 \(f_R\) 正核心的种子和 \(f_R(t)=0\) 的点。此证明没有把 \(\|\sqrt f G\sqrt f\|\) 也改成 \(O(\sqrt\chi)\)；该范数仍只用 \(O(\chi)\)。


## 3. 同一原碰撞律中的条件均值

取原四个物理标记由同一 \(f_R\) 抽样、pair-pair 正规化 \(V_R^2\)，再对四标记相连 \(E_4\) 条件化的 \(\widehat Q_R\)。所有重复标记仍作为物理位置保留，源集仅在 current 边界中取异或。CK 的 ancillary 扩展 \(\widetilde Q_R\) 保留原标记/total-current marginal；它不是单色 native law。

\(\alpha\) 包括全部 charge-zero 停止查询及其 residues，特别是 queried zeros；\(H_\alpha\) 删除全部 queried edges，保留顶点。给定 \(\alpha\)，mandatory seed 为 \(A_\alpha\)，optional 集 \(U_\alpha\) 有限，独立激活 \(S\subset U_\alpha\)，随后 residual total law 是 \(H_\alpha\) 上的真实双 vacuum。其命中 \(A_\alpha\cup S\) 的分量并集恢复原 \(K\)。不在此之外再次条件化整份 \(K\) 或原单色数据来宣称独立性。

令
\[
M_R=\sum_{z\in K}f_R(z),\quad
F_R=E[M_R\mid\alpha,S],\quad
\mu_R=E[M_R\mid\alpha],\quad
F_{\alpha,0,R}=E_H^{00}M_H(A_\alpha).
\tag{SV11}
\]
最右量为 mandatory-only 真正 vacuum 均值。它不等于把整个 collision component 当作一个 residual component。对固定 \(\alpha\) 的独立 optional law，SV6、SV10 给
\[
\operatorname{Var}_S(F_R\mid\alpha)
\le C_f\sqrt{\chi_R}\,(\mu_R-F_{\alpha,0,R}).
\tag{SV12}
\]

先说明 SV11–SV12 在实际无限自由态中的含义。固定实数 \(R\)，令 \(W_R=\sum_zf_R(z)<\infty\)。SX/FE 的有限物理源完整记录 TV，及 CK 在每份有限记录上的有限局部 residue kernel，给 \(\widetilde Q_{R,n}\to\widetilde Q_R\) 的完整 countable-record TV。原 \(K\) 在每个固定 \(R\) 有限几乎处处，质量 \(M_{R,n},M_R\le W_R\)。

对固定正概率 limiting cell \((\alpha,S)=(a,s)\)，相应 event probability \(p_n(a,s)\) 收敛到正的 \(p(a,s)\)；有限完整记录上 mass 稳定，再用界 \(W_R\) 截掉小概率尾，可得 mass numerator 收敛。因此
\[
\frac{E_n[M_{R,n}\mathbf1_{\{\alpha=a,S=s\}}]}{p_n(a,s)}
\longrightarrow
\frac{E[M_R\mathbf1_{\{\alpha=a,S=s\}}]}{p(a,s)}.
\tag{SV13}
\]
同样对 \(\alpha\)-only 的 quotient 成立。给定每个固定 \(\alpha\)，optional 集及其参数最终固定；有限 critical coupling 使每个 optional 激活率小于 1，故 mandatory-only 的空 \(S\) cell 概率也为正。零概率 cells 不参与 conditional identities。

全部条件均值在 \([0,W_R]\)，平方在 \([0,W_R^2]\)。先截取有限多个 \(\alpha/S\) cells 再用 TV 控制剩余尾，可传递每个平方平均与条件方差；不需要随 \(R\) 一致的平方可积性。有限图中的 SV12 已使用 SV10 的统一原无限 \(G\) 上界，故这一步无须先证明随机图谱范数收敛。于是 SV12 在每个正概率原 limiting \(\alpha\) 上成立，积分也成立。

最后用 SX/AB 的已证明原同源一阶矩 \(E M_R\le C_f\chi_R\)，得到
\[
\begin{aligned}
E(F_R-\mu_R)^2
&=E_\alpha\operatorname{Var}_S(F_R\mid\alpha)\\
&\le C_f\sqrt{\chi_R}\,E(\mu_R-F_{\alpha,0,R})\\
&\le C_f'\chi_R^{3/2}.
\end{aligned}
\tag{SV14}
\]
这是先完成每个固定 \(R\) 的 free outer/record passage，再令实数 \(R\) 增大。没有重新抽取有利尺度列、重选源或取消碰撞条件。

## 4. 主尺度等价与已有正分位

精确投影正交性和 SV14 给
\[
0\le E F_R^2-E\mu_R^2=E(F_R-\mu_R)^2
\le C_f\chi_R^{3/2},
\qquad
\left\|\frac{F_R-\mu_R}{\chi_R}\right\|_2
\le C_f\chi_R^{-1/4}\longrightarrow0.
\tag{SV15}
\]
保留的 \(\chi_R\ge cR^{4/3}\) 还给最后误差 \(O_f(R^{-1/3})\)。这只是在原扩展律中两个 normalized conditional means 的差趋零，未证明任一 normalized square 一致有界。对固定 \(\varepsilon>0\)，
\[
\widetilde Q_R(|F_R-\mu_R|>\varepsilon\chi_R)
\le C_f\varepsilon^{-2}\chi_R^{-1/2}.
\tag{SV16}
\]
因而两者在任一已有共同 weak subsequence 上有相同 scalar limit，joint limit 支撑于对角线。tightness 本身只需 \(F_R,\mu_R\ge0\) 和 \(EF_R=E\mu_R=EM_R\le C_f\chi_R\) 的 Markov 界；这不声称全序列或原 spin field 的唯一标度极限。

可以接上已经发布的 LQ 正分位，但正分位不是从 SV14 单独推出。一般地，对 \(M\ge0\)、\(\mathscr G\) 及 \(\mu=E[M\mid\mathscr G]\)，有
\[
P(M\ge m,\mu\le a)
\le \frac1m E[\mu\mathbf1_{\{\mu\le a\}}]\le\frac a m,\qquad a,m>0.
\tag{SV17}
\]
取 \(\mathscr G=\sigma(\alpha)\) 或 \(\sigma(\alpha,S)\)，并用 LQ 的 \(P(M_R\ge u_f\chi_R)\ge p_f\)，各自给出 conditional mean 的 \(\chi_R\) 正分位。两者还能处在同一窗口：从 mass event 中分别删除
\(\{\mu_R\le a\chi_R\}\)、\(\{F_R\le a\chi_R\}\)，取 \(a=p_fu_f/8\)，由 SV17 总共至多损失 \(p_f/4\)。再用 \(E(F_R+\mu_R+M_R)\le3C_f\chi_R\)，取充分大固定 \(B\) 删去其超过 \(B\chi_R\) 的事件，至多再损失 \(p_f/4\)。因此
\[
\widetilde Q_R\!\left(
M_R\ge u_f\chi_R,\quad
a\chi_R<F_R,\mu_R\le B\chi_R,\quad
M_R\le B\chi_R\right)\ge p_f/2 .
\tag{SV18}
\]
SV18 是 conditional means 的共同正窗口；SV15 更说明它们的相对差消失。两种陈述的证明输入分别说明，未用尚未证明的 \(EM_R^2=O(\chi_R^2)\)。

## 5. 更小的 seed 项仍不关闭完整质量预算

为避免把一个已控制项误当作全部障碍，沿用 SMV 的实际 residual partition。给定 \((\alpha,S)\)，置
\[
Z_{\mathrm{same},R}
=\sum_{C\text{ 为 }H_\alpha\text{ 中被种子命中的 residual 分量}}
       \left(\sum_{z\in C}f_R(z)\right)^2,
\quad
\mathcal R_{\alpha,R}(S)
=\operatorname{Var}(M_R\mid\alpha,S)
 -E[Z_{\mathrm{same},R}\mid\alpha,S].
\tag{SV19}
\]
\(Z_{\mathrm{same}}\) 不使用恢复 queried edges 后那个单一的原 \(K\) 作为 partition。它在每份完整有限记录中由删除全部 \(F_\alpha\) 后的支撑恢复，包括原本 queried zero edges 的图信息。固定 \(R\) 时它和 \(M_R^2\) 都由 \(W_R^2\) 控制，故 SMV 的 bounded-cell passage 正好适用。

记 \(\Lambda_R=C_f\chi_R\) 为所有实际 residual covariance operator 的统一上界。SMV7/SMV10 在每个 conditional kernel 中给
\[
F_R^2+\mathcal R_{\alpha,R}(S)^+
\le E[M_R^2\mid\alpha,S]
\le F_R^2+2\Lambda_R F_R+\mathcal R_{\alpha,R}(S)^+.
\tag{SV20}
\]
这里沿用其真实首次分量发现与三访问证明，只在本稿前面的独立 seed 方差中改用 \(B^*_{f,R}\)。\(\Lambda_R\) 没有被错误替换为 bubble。

令 \(\mathcal C_R=E\mathcal R_{\alpha,R}(S)^+\)。积分 SV20 并保留 SV14 的更小项，得到
\[
\begin{aligned}
E\mu_R^2+\mathcal C_R
&\le EM_R^2\\
&\le E\mu_R^2+\mathcal C_R+2\Lambda_R EM_R
+C_f\sqrt{\chi_R}\,E(\mu_R-F_{\alpha,0,R}).
\end{aligned}
\tag{SV21}
\]
末项为 \(O_f(\chi_R^{3/2})\)；倒数第二项仍为 \(O_f(\chi_R^2)\)。因此 SMV20 中必须同时控制的 \(E\mu_R^2/\chi_R^2\) 与 \(\mathcal C_R/\chi_R^2\) 两个非负量仍然开放，不能从它们与 \(EM_R^2\) 的有界差反推出任一量有界。相应 actual adaptive cost 平方、清除六阶负部预算也未因此证明。

原无条件律仍满足 \(Q_R(E_4\cap A)=\delta_R\widehat Q_R(A)\)，并未获得 \(\liminf_R\delta_R>0\)。此稿不证明单色 native mass/capacity、microscopic hard recovery、固定纯幂全网格/全部 Schwartz 矩、非高斯性或完整 OS/聚类及 Möbius/SCT 共形结论。

## 6. 实际来源及审稿边界

SMV 的已发布 canonical 320 LF 与完整 review148 LF在 root 此次全文读完，实际源为 commit f84da68abc7e784f7b24aad4db26a18a21d08ab6。重建了其 coverage、Bernoulli 方差系数、true residual partition、两项正部 gate 和 fixed-\(R\) bounded quotient；review所述单独 raw/canonical map未在此次另取或重跑，不宣称新的全部底层映射审计。该 unit 的 HM159和BA227主稿全文读作背景，HM/BA各自完整review与numerical drivers尚未作为root新完整阅读或执行；其有限数值校准不是本稿前提。

AQ 原冻作者233 LF、source ledger341 LF、freeze50 LF均全文读且将重新核对字节；其中 global \(G^2\) bubble 证明在此完整复述，作者归属不因复用而改变。LQ 主稿及完整独审已由 root 全读并在第56批 d186c1416c8d4e45e91b3ba1ee0595b9aba3c2bf 采用，SV17–SV18用其已发布条件正分位。SV6、SV14–SV16、SV21不依赖LQ的正分位定理。

SX295/完整review250、MQ259/完整review199、FM307、PC293在本连续接续已全文读取；这里只用SX的同源一阶均值、完整记录和正锥/翻译覆盖输入。OC此次补读235–290（特别是OC13–14）的中心bubble证明，MS保留此前1–140所用固定倍数比较；不夸大为root新全文阅读。CK的实际lift和独立可选种子、FE的完整临界记录屏障及historical infrared/GKS/SG输入，保留AQ/SMV/既有已审稿指定的原始来源深度。未把GKS推广成任意current event的单调性，未新增原始论文全篇审计声明。

本稿新推导及组合由root提出。其他unit的作者/reviewer身份保持原记录；本稿另需未参与冻结前推导的完整非作者审稿。所有精确文件身份、读段、冻结时间和之后的实际采用/发布分别记录。原始联合问题仍未解决。
