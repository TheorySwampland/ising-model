# CWS：临界 Curie–Weiss 原软场费用障碍的完整非作者审查

Ising **3.3.9**；2026-10-12 UTC。指定审者 **/root/source_split_review**；本稿唯一新数学作者 **/root/repeated_sector_bounds**。本文件是对下列精确 CWS-author-v1 的一次非作者、非盲完整审查。**完整 CWS1–18、全部未编号证明及作者 freeze PASS；0 必须数学修订、0 未解决 blocker、0 候选修补。** 原三维共形标度极限问题仍 OPEN。

## 1. 精确对象、全部正文与实际形成角色

| 对象 | Bytes / LF / CR | SHA256 | Git blob |
| --- | ---: | --- | --- |
| critical-curie-weiss-soft-fee-obstruction.md | 28,998 / 327 / 0 | 2b21c501eb55f10c37c9c6e265b822e10f4cfa90f44464cbae373cad8bd86fb1 | bc3abeea25453860d6e4af44984a4c46ae8dda6b |
| critical-curie-weiss-soft-fee-obstruction-author-freeze.json | 18,036 / 304 / 0 | 440dc1c48ef530ce3f3e3775755ed0150d7758012c3192dee638602553cf9d1c | 4e79dabd94de6d04be361f78c1bdbb17742ab5aa |

两路径均在 /workspace/scratch/8adc72944d9b/。作者 freeze 的时间为 **2026-10-12T16:58:58.179267+00:00**。收到最终身份后，本人首次读取主稿 **1–180、181–327**，两段完整；作者 freeze 的 **304 LF** 以一次完整输出读取，均无截断。全七节、CWS1–18、所有未编号证明、来源表、形成和程序声明都在审查对象内。本人于 **17:01:42 UTC** 行政重算 main、18 件直接来源、4 件保护对象共 **23 个不同路径**的 bytes/LF/CR/SHA256/Git blob，全部吻合；freeze 自身另核上表身份。

本次调度沿 root 已授权的持续原 Gram／moving 费用研究与真实完整审查续程，由实际作者在 root 会话 stream disconnected 期间作出，并已向 root 同步。本文不因此声称 root 现在已经全文阅读、审查、采用或发布 CWS，也不替它完成尚未正式交付的 CIG 审票。

本人没有参与 CWS 形成，没有提前打开其未冻结正文或 checkpoint，也未提供其临界族选择、好窗、Gram 下界、两个标量渐近或费用发散的公式、步骤、修补。此前只有旧 KH locator／读深和路线去重交流。本人是旧 QTM、QFM、GMR、CGE 等稿的数学作者，也是旧 NMT/NSM/NCP/BIP 的审者；尤其 CWS 使用的 QTM 是本人先行稿，CWS 作者又是 CGE 的完整非作者审者。这些关系如实披露。因此本票是**CWS 新组合的非作者、非盲完整审查**，不是与全部证明链毫无关系的外部盲审，不增加一张 QTM、CGE、OGM、SCF 或 BIP 审票。

本人在开始 CWS 正文之前实际单段全文读回了 BIP 作者接收全部 102 LF，并核准其五身份。那是已完成另一链的接收回读，增加零票；不是 CWS 的数学前提。其与 CWS 的先后形成时刻按作者具名 freeze 记录保留，文件 hash 本身不被当作本人独立目击另一 agent 所有历史推导的证据。

## 2. CWS1–2 与未编号原法合同：无率、源或 Gram 替换

### 2.1 每个有限实例确实合法

在 \(K_N\)、\(N\ge2\) 的每条**无序**非自环边置 \(J_{ij}=1/N\)，有限 Hamiltonian 为
\[
 \sum_{i<j}\frac{\sigma_i\sigma_j}{N}
   =\frac{M_N^2-N}{2N},\qquad M_N=\sum_i\sigma_i .
\]
这明确了后来 Gaussian 积分的 \(1/(2N)\) 和临界参数；没有多计每条物理边。

原全源 \(w_i=1\) 给 \(X=M_N\)、\(F_i=\chi_N\)。取该同一有限模型的原 \(q_N=1/\chi_N\)，故每个位置严格正且
\[
 q_NF_i=1=w_i,\qquad
 A_N=q_NG_N,\qquad A_N\mathbf1=\mathbf1 .
\]
\(G_N\) 是零场 covariance、对称 PSD、逐项非负；行和一使 \(A_N\) 有特征值一，并以无穷范数控制所有特征值绝对值不超过一。于是**完整**观察空间的 \(\rho_N=1\)。没有删去任何无源或未观察块来产生谱界；此族所有源、率、物理根都活跃。有限自旋取值还给 \(1\le\chi_N\le N\)，所以 \(0<q_N\le1\)。

### 2.2 真正 complete-current 分量及 endpoint

归一化 \(Z_U(0)=2^{-|U|}\sum e^{\sum J_e\sigma_e}\) 正是有限 sourceless current partition。对两条 factorial-weight current，源为 \((x\triangle k,\varnothing)\)，取它们的**全部正计数联合支撑**中 retained root 的完整分量 \(C\)。内部 connected 权为 \(W_{xk}(C)\)，所有跨 \(C\) 边计数为零，外部两条 current 都无源，给准确平方因子
\[
 W_{xk}(C)\left[\frac{Z_{V\setminus C}(0)}{Z_V(0)}\right]^2 .
\]
先按 \(G_N(x,k)/\chi_N\) 选择 endpoint，再乘该扇区下的原两-current 条件概率，正好得到主稿的 \(Q_k\)。这里 endpoint **并非均匀**：重复根的概率为 \(1/\chi_N\)，其余各为 \(r_N/\chi_N\)。后来原 \(\Pi_0\) 的根边际均匀来自根置换对称和完整 \(T_0\)，不能倒填为这个 endpoint 先验的均匀性。

当 \(x=k\)，仅奇源集合抵消，物理根仍在；singleton 内部两条零 current 权为一。正偶数边、真空环和分支均未删除。对所有 \(C\) 的分解和恢复每个 endpoint 的 \(G_N(x,k)\)，再按原源求和给总概率一。有限耦合使所有 current factorial 和收敛；有界 finite-set 函数的后续期望是对至多 \(2^N\) 个集合求和。没有用 FK、odd-edge law 或别的随机图连通律证明 CWS5 或 CWS13。

### 2.3 一次 Gram 与完整分母

零延拓的 \(B_C=q_N(G_N-G_N^{V\setminus C})\) 由零场 GKS 域比较满足
\(0\le B_C\le A_N\) **逐项**。不需要 \(B_C\succeq0\)；在本票也不使用删除 covariance 的 Loewner 序。原第四 current 恒等式给
\[
 -\kappa_{4,0}(X,s_i,s_j,s_k)
      =2f_kE_{Q_k}B_C(i,j),\qquad
 f_k=\sqrt{q_N}\chi_N,\quad f_k^2=\chi_N .
\]
对全部有序且可重复的 \(i,j,k\) 求平方，原分母确为
\[
 T_0=4\sum_k f_k^2\|E_{Q_k}B_C\|_{\rm HS}^2.
\]
展开均值的平方，只产生两份在同根条件下的 \(Q_k\) 与**一次**
\(g_k(C,D)=\sum_{ij}B_C(i,j)B_D(i,j)\)。因此
\[
 \Pi_0(k,C,D)
 =\frac{4f_k^2}{T_0}Q_k(C)Q_k(D)g_k(C,D).
\]
这里没有额外的排列或 \(1/6\) 因子。每个支持集合含根，\(B_C(k,k)=q_N\)，故 \(g_k(C,D)\ge q_N^2>0\)、\(T_0>0\)。重复标记和共同根对角都保留；稍后的窗口下界会再使用大量非对角项，不能只凭这个趋小的根对角宣称概率一致为正。

### 2.4 同一个 actual output 仍是比较对象

原信号 \(s_i=\sqrt{q_N}\sigma_i\)，一份原 sample 和独立标准 Brownian 给 \(z=ts+W_t\)。固定场是 \(\sqrt{q_N}z_i=tq_N\sigma_i+\sqrt{tq_N}Z_i\)。有限 zero-field prior 的全局自旋翻转给 \(\zeta_U(z)\ge1\)，但一般 \(R_C=\zeta_{V\setminus C}/\zeta_V\) 不因此必小于一。

对 \(t>0\)，signal 的平方范数恒为 \(\|s\|^2=\sum_iq_i=Nq_N\)，直接写 Gaussian mixture 得
\[
 p_t=\varphi_t e^{-tNq_N/2}\zeta_V,\qquad
 p^0_{C,t}=\varphi_t e^{-t(Nq_N-S_C)/2}\zeta_{V\setminus C},
 \qquad \frac{p^0_{C,t}}{p_t}=e^{tS_C/2}R_C.
\]
删除位置仍带原噪声。故同一 \(P_t\) 下
\[
 E_{P_t}R_C^2R_D^2
 =e^{-t(S_C+S_D)}
    \int (p^0_{C,t})^2(p^0_{D,t})^2p_t^{-3}.
\]
重叠质量计两次；CWS 的费用下界没有取消这项或把第三逆幂变成另一个法则。\(t=0\) 直接从 ratio 的值处理，不用退化 Gaussian 的 Lebesgue 密度。主稿没有用 soft fee 下界来 lower-bound 此 integrand。

### 2.5 真实 cut 与 retained denominator

cut\((C)\) 是同一完整顶点集，只把原 \(\delta C\) 的边设零。原两侧 charge
\(b_C(i)=\sum_{e\in\delta C:e\ni i}J_e\) 都计入，其场为 \(b_C/2\)，费用为
\[
 \mathscr E_C=4\sum_i q_N
       (E_{\mathrm{cut}(C),\,b_C/2}\sigma_i)^2.
\]
已直接对照 SCF7；本 CWS 下界只需要这个明确定义，不使用 SCF 的 likelihood 定理作为推导前提。

当 \(|C|=m\)，cut 是大小 \(m\) 与 \(N-m\) 的两个独立完整块，**块内边仍为 \(1/N\)**。两块的场分别为 \((N-m)/(2N)\)、\(m/(2N)\)，原 rate 在全部位置仍为 \(q_N\)。删去 \(m\) 点后的零场相关必须为 \(r_{N-m,N}\)，不是把 \(J\) 或率按新大小重新临界化。相关 \(r_{n,N}\) 只在 \(n\ge2\) 时定义；渐近段中该条件对所有窗口中的整数 \(m\) 最终一致成立。

**CWS1–2 及 §1 全部未编号合同：PASS。**

## 3. CWS3–5：原一二阶恒等式准确饱和

本段直接采用并重建旧 QTM7/23 的所需有限阶恒等式。QTM 是本审者自己的先行稿，已具有 root 的完整非作者审票及本人的实际接收；这不是新的 QTM 票，更不重计为 CWS 新一二矩定理。旧 RP7、rooted DG5/CR4 的归属保留。

为核准确系数，令
\[
 H_C(z)=R_C(z)^2,\quad
 L_C(z)=S_C-\|d_C(z)\|^2,\quad
 f(z)_i=\operatorname{Cov}_h(X,s_i),\quad
 v(z)_i=\operatorname{Cov}_h(\sigma_k,s_i).
\]
固定零场的 \(F_k,Q_k\) 不随 \(z\) 改变。QTM7 原恒等式为
\[
 F_k E_{Q_k}[H_CL_C]=v(z)^{\mathsf T}f(z).
\]
它来自原 polarized covariance identity
\(\operatorname{Cov}_h(X,\sigma_k)=F_kE_{Q_k}R_C^2\)
和每个 \(\sigma_i^2=1\) 的精确有限微分；QTM §2 已完整给 ghost/color-switch、两份外部 partition 及从正场到全实场的解析恒等延拓。这里只在零场取有限次微分，不以一般第四 Ursell 耦合单调性或 CJN 为前提。

在零场 \(H_C=1,d_C=0\)，
\[
 f_i=\sqrt{q_N}\chi_N,\qquad
 v_i=\sqrt{q_N}G_N(k,i),\qquad A_N f=f,
\]
且
\[
 v^{\mathsf T}f
  =q_N\chi_N\sum_iG_N(k,i)
  =\chi_N=F_k.
\]
故 \(E_{Q_k}S_C=1\) 是等式。

令 \(\Delta=\sum_i\partial_{z_i}^2\) 为**全部原观察坐标**的 Laplacian。由整体 spin flip，\(H_C,L_C,f,v\) 在零场的一阶导数均为零，而 \(\partial_a(d_C)_i=B_C(i,a)\)。又
\[
 \Delta H_C(0)=-2\operatorname{tr}B_C=-2S_C,\qquad
 \Delta L_C(0)=-2\sum_{i,a}B_C(i,a)^2 .
\]
所以左边的 Laplacian 准确为
\[
 -2F_kE_{Q_k}[S_C^2+\|B_C\|_{\rm HS}^2].
\]
对任意奇线性 \(Y\)，恒定自旋平方给
\[
 \kappa_4(Y,s_i,s_j,s_j)
 =-2\operatorname{Cov}(Y,s_j)\operatorname{Cov}(s_i,s_j)
\]
于零场，物理标签可以重合。因此
\(\Delta v=-2A_Nv\)、\(\Delta f=-2A_Nf\)。乘积的右边为
\[
 (\Delta v)^{\mathsf T}f+v^{\mathsf T}\Delta f
 =-4v^{\mathsf T}A_Nf=-4F_k.
\]
所有 first-derivative cross terms 为零。原 \(F_k>0\) 可除，得到
\[
 E_{Q_k}(S_C^2+\|B_C\|_{\rm HS}^2)=2,\qquad
 E_{Q_k}S_C^2\le2.
\]
不存在换源后才饱和、遗失 \(\sqrt q\)、固定根额外乘 \(q_k\) 或与 \(\Pi_0\) 一二矩混同的步骤。

Paley–Zygmund 在 \(\theta=1/2\) 给
\[
 Q_k(S_C\ge1/2)
 \ge\frac{(1-\theta)^2(ES_C)^2}{ES_C^2}\ge\frac18.
\]
平方 Markov 给 \(Q_k(S_C>8)\le2/64=1/32\)，故
\[
 Q_k(1/2\le S_C\le8)\ge3/32.
\]
非严格／严格端点按上述分解恰好兼容，重复根或离散质量不影响。该证明是实际 \(Q_k\) 的有限矩结论，不需假定某种 cluster association 或先证明几何分布极限。

**CWS3–5：PASS。** 新应用只用这些旧一二阶事实；QTM 的常数 14、QFM、任何一般高阶 cumulant 假设均不进入本证明。


## 4. CWS6–9：固定紧参数的零场四次密度极限

### 4.1 有限 Gaussian identity 与原分母

对 \(n=N-m\) 个 spins，保留每边 \(1/N\)，有
\[
 \sum_{i<j\le n}\frac{\sigma_i\sigma_j}{N}
   =\frac{M_n^2-n}{2N},\qquad
 e^{M_n^2/(2N)}
 =\sqrt{\frac{N}{2\pi}}\int_{\mathbb R}
          e^{-Ny^2/2+yM_n}\,dy .
\]
这是完成平方的有限实积分，不是从另一个随机模型采取的 \(Q_k\) law。求 spins 和后，latent \(y\) 的密度正比
\[
 e^{-Ny^2/2}\cosh(y)^n.
\]
不依赖 spins 的 \(e^{-n/(2N)}\) 在概率中取消。条件于 \(y\)，各 spin 独立且 mean 为 \(\tanh y\)，因此**不同**坐标的相关为
\(r_{n,N}=E\tanh^2y\)；对角仍为一而非此值。后面的 \(n\ge2\) 与这个使用匹配。

令 \(a=m/\sqrt N\in[0,A]\)，其中 \(A<\infty\) 固定，并只考虑满足此条件的整数 \(m\)。对充分大 \(N\)，\(n\ge N/2\ge2\)。在 \(x=N^{1/4}y\) 和每个固定 \(|x|\le L\) 上，
\[
 -\frac{Ny^2}{2}+n\log\cosh y
 =-\frac a2x^2-\frac{x^4}{12}
   +\frac{a}{12\sqrt N}x^4+O_L(N^{-1/2}).
\]
由 \(\log\cosh y=y^2/2-y^4/12+O(y^6)\) 得到，所有余项对该 \(a\) 范围一致。这里 \(m\) 导致的 \(-ax^2/2\) 保留，未将补域改回临界耦合 \(1/n\)。

### 4.2 归一化与所有所需矩的真实一致主控

局部 Taylor 收敛本身不够交换相关或磁化期望。主稿给出的两段尾界足够，具体核查如下。

选固定小 \(\epsilon>0\) 使
\(\log\cosh y\le y^2/2-cy^4\) 于 \(|y|\le\epsilon\)，\(c>0\)。于是该区间上
\[
 -Ny^2/2+n\log\cosh y
 \le -my^2/2-cn y^4
 \le-(c/2)x^4 .
\]
在 \(|y|>\epsilon\)，函数
\[
 \frac{y^2/2-\log\cosh y}{y^2}
\]
连续、严格正，且在无穷处趋于 \(1/2\)。严格正性也可直接由
\((y^2/2-\log\cosh y)'=y-\tanh y>0\) 于 \(y>0\)、偶性和原点零值核实。故此区间有统一下界 \(c_\epsilon>0\)。因为 \(n\le N\) 且 \(\log\cosh y\ge0\)，原指数不超过
\[
 -c_\epsilon Ny^2
 =-c_\epsilon\sqrt N\,x^2
 \le-c_\epsilon x^2 .
\]
常数吸收不影响任何标号系数。这给整个 \(x\) 轴一个与 \(N,m\) 无关的可积主控，例如
\[
 e^{-cx^4/2}+e^{-c_\epsilon x^2},
\]
乘以每个固定非负幂 \(|x|^p\) 仍可积。归一化常数在 \([-1,1]\) 上即有依赖 \(A\) 的正下界；极限的 quartic normalizer 也在紧 \(a\) 区间有统一正下界。

先截到固定 \([-L,L]\) 用一致 Taylor 收敛，再用上述主控令 \(L\to\infty\)，即可得到 scaled latent law 的收敛及其各固定非负阶绝对矩收敛，全部一致于允许的整数 \(m\)。这个证明也给密度的 \(L^1\) 主控；没有仅凭弱收敛交换无界函数。

令
\[
 \nu_a(dx)=Z(a)^{-1}e^{-ax^2/2-x^4/12}\,dx,\qquad
 v(a)=E_{\nu_a}x^2.
\]
虽然 finite representation 使用 Gaussian integral，极限 density 是这个**quartic** density。它不是高温 Gaussian 极限，也不是关于原 current 分量的 distributional statement。

最后
\[
 0\le \sqrt N\,\tanh^2(N^{-1/4}x)\le x^2
\]
且在每个固定有界区间一致趋于 \(x^2\)，所以同一带二次权的主控证明
\[
 \sup_{\substack{m\ {\rm integer}\\0\le m/\sqrt N\le A}}
 \left|\sqrt N\,r_{N-m,N}-v(m/\sqrt N)\right|\longrightarrow0.
\]
对 \(m=0\)，再用 \(\chi_N=1+(N-1)r_N\) 得
\(\chi_N/\sqrt N\to v_0=v(0)>0\)。正性和有限性直接来自正 quartic density 的二阶矩；未插入未证的临界幅度。

### 4.3 严格下降确有量化用途

quartic 尾允许对 \(a\) 微分；规范化后的 quotient rule 给
\[
 v'(a)
 =-\frac12\{E_{\nu_a}x^4-(E_{\nu_a}x^2)^2\}
 =-\frac12\operatorname{Var}_{\nu_a}(x^2)<0.
\]
每个有限 \(a\ge0\) 下密度处处正，\(x^2\) 不退化于常数，故是不等号严格成立。没有从未付的 finite-complement susceptibility 凸性推导这个事实；它是显式连续 quartic family 的直接导数。

**CWS6–9：PASS。** 极限、UI、紧参数和 retained \(1/N\) 的范围均准确。只对各有限 auxiliary spin 积分求值，不对 \(Q_k\) 采取另一 thermodynamic-limit law。

## 5. CWS10–13：好窗在原一次 Gram 概率中保留正质量

设 \(\mathcal I_N=\{C:1/2\le q_N|C|\le8\}\)。从
\(\frac12v_0\sqrt N\le\chi_N\le2v_0\sqrt N\)，准确得到
\[
 \delta=\frac{v_0}{4}\le\frac{|C|}{\sqrt N}
       \le16v_0=K,\qquad C\in\mathcal I_N .
\]
这是原 \(Q_k\) 矩给出的窗口；没有假设一个尚未证明的临界 component-size limit。原率的两侧界均在此用到。

令 \(d=v_0-v(\delta)>0\)。CWS8 在 \(a\in[0,K]\) 上的一致误差最终小于 \(d/4\)，而 \(v(a)\le v(\delta)\) 于 \(a\ge\delta\)。因此对所有窗口内集合同时有
\[
 r_N-r_{N-|C|,N}\ge d/(2\sqrt N).
\]
此处两个误差各取 \(d/4\)，主稿的 \(1/2\) 系数足够；没有把仅对固定 \(m\) 的极限用于移动 \(m\sim\sqrt N\)。

若 \(C,D\in\mathcal I_N\)，则
\[
 |V\setminus(C\cup D)|\ge N-2K\sqrt N\ge N/2
\]
于充分大 \(N\)。该结论不要求 \(C,D\) 不交；相反原支持中它们共同含根。对外部任意有序不同 \(i,j\)，两个 zero-extended kernels 都仍在其对应补域内，故
\[
 B_C(i,j)=q_N(r_N-r_{N-|C|,N})
   \ge\frac{d}{4v_0N},
\]
\(B_D\) 同样成立。外部至少有 \(N^2/8\) 个有序不同坐标对，因而
\[
 g_k(C,D)\ge
 \frac{N^2}{8}\left(\frac{d}{4v_0N}\right)^2
 =\frac{d^2}{128v_0^2}=g_*>0 .
\]
这里确实使用了 \(N(N-1)\) 型有序 off-diagonal 数量；若任意改成无序再漏乘二会影响常数，本稿没有该问题。根对角仍保留，只是无需它提供此项一致下界。

上界也在原 Gram 中成立。由 \(0\le B_C,B_D\le A_N\) 逐项，
\[
 0\le g_k(C,D)\le\sum_{ij}A_N(i,j)^2.
\]
完全图对称性给
\(G_N=(1-r_N)I+r_N\mathbf1\mathbf1^{\mathsf T}\)，故 \(A_N\) 的特征值为一及 \(q_N(1-r_N)\)（后者重数 \(N-1\)）。于是
\[
 \|A_N\|_{\rm HS}^2
 =1+(N-1)q_N^2(1-r_N)^2
 \le1+\frac4{v_0^2}=C_* .
\]
只用 \(0\le r_N\le1\) 和 \(q_N\le2/(v_0\sqrt N)\)。没有对单个 \(B_C\) 作 PSD 假设。

定义 \(D_N=E_{Q_k\otimes Q_k}g_k(C,D)\)。根置换将原 currents、源权、所有 kernels 和有序 Gram 同时推前，所以该 \(D_N\) 与 \(k\) 无关。其严格正性由共同根对角保证；\(D_N\le C_*\) 是刚才逐 pair 上界。完整分母恰为
\[
 T_0=4N\chi_ND_N,
\quad
 \Pi_0(k,C,D)=\frac1NQ_k(C)Q_k(D)\frac{g_k(C,D)}{D_N}.
\]
这是**精确等式**，不是 \(T_0\) 的渐近替代或把根均匀 law 任意套入原问题。两个 \(Q_k\) 在这个 base representation 中条件独立；乘 \(g/D_N\) 后不再宣称独立。

最终直接在原概率求和：
\[
\begin{aligned}
 \Pi_0(C,D\in\mathcal I_N)
 &=\frac1N\sum_k
  \frac{E_{Q_k\otimes Q_k}
   [g_k\,\mathbf1_{\mathcal I_N}(C)\mathbf1_{\mathcal I_N}(D)]}{D_N}\\
 &\ge \frac{g_*}{C_*}
        \left(\frac3{32}\right)^2
 =p_*>0 .
\end{aligned}
\]
这里必须用**分母的上界** \(D_N\le C_*\)；单有正根对角或 raw atom 可能性不够。本稿两项都完整支付。支持是实际 current 支持，positive event 直接来自 CWS5，未另造一对人工集合后假设其 Gram probability。

**CWS10–13：PASS。** 所有 constants 固定、正且与 \(N,k,C,D\) 无关，窗口及 Gram 结论从某个共同有限 \(N_0\) 起成立。

## 6. CWS14–16：半 cut 场下的一致 Laplace 与真实 mean 下界

### 6.1 变换、尺度和唯一极大点

窗口中 \(m=|C|\)、\(n=N-m\)，补域的原 cut 场为
\(h=m/(2N)>0\)。给有限 Gaussian representation 加 \(hM_n\)，并把 latent \(y\) 平移成 \(z=y+h\)，得到
\[
 \frac{d\mu_{n,N,h}}{dz}\ \propto\
    e^{-N(z-h)^2/2+n\log\cosh z}.
\]
条件 spin mean 为 \(\tanh z\)，所以 \(M_{n,N}(h)=E_{\mu_{n,N,h}}\tanh z\)。这一标量 \(z\) 只是辅助积分变量，不是 §2.4 的原输出向量。这是已定义 deterministic fee 内的 auxiliary prior，外层平均仍保持原 \(\Pi_0\)。

写 \(a=m/\sqrt N\in[\delta,K]\)、\(u=N^{1/6}z\)，先取消不依赖 \(u\) 的 \(-Nh^2/2\)。指数为
\[
 E_{N,a}(u)
 =-\frac N2z^2+n\log\cosh z+\frac m2z.
\]
在 \(|u|\le L\) 上完整展开给
\[
 E_{N,a}(u)
 =N^{1/3}\left(\frac a2u-\frac{u^4}{12}\right)
     -\frac a2N^{1/6}u^2+O_{K,L}(1).
\]
具体地，quartic 的补正为 \(aN^{-1/6}u^4/12\)，六次项为 \(O(1)\)，更高项更小。主稿写出的下一 quadratic 项的量级与符号均正确；除以 \(N^{1/3}\) 后才一致趋于
\(\phi_a(u)=au/2-u^4/12\)。

其导数为 \(a/2-u^3/3\)，在整个实轴上仅有一个零点
\[
 u_a=(3a/2)^{1/3}>0,\qquad
 \phi_a(u_a)=u_a^4/4>0 .
\]
\(\phi_a\to-\infty\) 于两端，故它是唯一全局最大点。\(a\in[\delta,K]\) 保证 \(u_a\) 与最大值都有一致正下界；如果允许 \(a\downarrow0\)，不能未经检查就沿用这里的正最大值主控，本稿已明确排除该端点。

### 6.2 集中及无界一阶观测的尾部支付

把主稿的 uniform Laplace 论证写成以下明确步骤即可核查其期望极限。

首先 \(\{u_a:a\in[\delta,K]\}\) 为正的紧区间。连续性和局部一致误差给固定宽度的小区间，在各自 \(u_a\) 附近其有限指数至少为 \(\gamma N^{1/3}\)，\(\gamma>0\) 不依赖 \(a\)。因此 \(u\)-密度的归一化积分至少为一个固定正长度乘 \(e^{\gamma N^{1/3}}\)。

其次，对每个 \(\eta>0\) 和足够大但固定的 \(L\)，紧集合
\[
 \{(a,u):\delta\le a\le K,\ |u|\le L,\ |u-u_a|\ge\eta\}
\]
上的 \(\phi_a(u_a)-\phi_a(u)\) 有严格正下界。选择更小的 \(u_a\) 邻域供分母下界，使其 limiting exponent 距最大值小于该 gap 的四分之一；局部误差是 \(o(N^{1/3})\)，包括 \(-aN^{1/6}u^2/2\)。故固定 \(L\) 内离开 \(\eta\) 邻域的归一化质量指数趋零，且一致于 \(a\)。

第三，\(|z|\le\epsilon\) 时上段 quartic Taylor 界给
\[
 E_{N,a}(u)
 \le N^{1/3}\{K|u|/2-cu^4/2\}.
\]
负 quadratic 项可向上丢弃。取固定大 \(L\) 使括号于 \(|u|>L\) 上至多 \(-cu^4/4\)，便有可积且带任意固定 polynomial weight 的一致尾界。

最后，\(|z|>\epsilon\) 上的同一 strict gap 给
\[
 E_{N,a}(u)
 \le -c_\epsilon Nz^2+(K/2)\sqrt N\,|z|.
\]
对充分大 \(N\) 及 \(|z|>\epsilon\)，后一项可吸收入前一项的一半，得到
\[
 E_{N,a}(u)\le-c'Nz^2=-c'N^{2/3}u^2 .
\]
此区间的 \(|u|>\epsilon N^{1/6}\)，Gaussian 尾的消失与上面的正归一化下界兼容；没有在一个扩张区间上错误采用 bounded-\(u\) Taylor remainder。

两类尾界可先对充分大 \(N\) 一致使用；任何需要保留的有限多个小 \(N\) 只给有限个有限 Gaussian integrals，不影响 UI。特别是
\[
 \lim_{L\to\infty}\sup_{\substack{N\ {\rm sufficiently\ large}\\
              \delta\le m/\sqrt N\le K}}
 E_{\mu_{n,N,h}}\!\left[|u|\mathbf1_{\{|u|>L\}}\right]=0 .
\]
结合紧区间的 uniform concentration，\(u-u_a\) 的一阶绝对均值一致趋零。这份 UI 是实际 scaled auxiliary latent variable 的 UI，不是只在 limiting density 中计算一阶矩，也不是关于 \(Q_k\) 的新矩断言。

因为
\[
 \left|N^{1/6}\tanh(N^{-1/6}u)\right|\le|u|
\]
并且该函数在有界 \(u\) 上一致趋于 \(u\)，同一尾控制终于给
\[
 \sup_{\substack{m\ {\rm integer}\\
       \delta\le m/\sqrt N\le K}}
 \left|N^{1/6}M_{N-m,N}(m/(2N))
          -(3m/(2\sqrt N))^{1/3}\right|\longrightarrow0 .
\]
负 \(u\) 尾也被包含；没有仅凭正最大点而忽略磁化期望的负尾。主稿 CWS15 的 notation 正好表示这个 supremum statement。

### 6.3 费用系数

令 \(\ell_*=\frac12(3\delta/2)^{1/3}>0\)。一致 mean 极限给每个窗口内 \(C\) 上
\[
 M_{N-|C|,N}(|C|/(2N))\ge\ell_*N^{-1/6}.
\]
在费用中只保留补域 \(N-|C|\ge N/2\) 个位置，并用原 \(q_N\ge1/(2v_0\sqrt N)\)，得到
\[
\begin{aligned}
 \mathscr E_C
 &\ge 4q_N(N-|C|)\ell_*^2 N^{-1/3}\\
 &\ge\frac{\ell_*^2}{v_0}N^{1/6}
       =c_*N^{1/6}.
\end{aligned}
\]
系数四、半域数量、原 susceptibility rate 的二倍误差准确合成 \(c_*=\ell_*^2/v_0\)。inside block 的每个平方贡献非负，保留它只会增大费用；没有换掉其中的原坐标或率。空间响应的 \(N^{-1/6}\) 与原 \(q_N\asymp N^{-1/2}\) 同时保留，正是此费用可增长的有限机制。

**CWS14–16：PASS。** 两次标量变换都是 exact finite representations；唯一期望极限所需的 tails/UI 已实际支付，且所有整数窗口参数一致。

## 7. CWS17–18：真正发散的对象和旧实际质量支付

上述 \(N_0,p_*,c_*\) 可先选定，与观察时间无关。对每个固定 \(t>0\)，原概率中的好窗具有质量至少 \(p_*\)，其上两份费用各至少 \(c_*N^{1/6}\)，故
\[
 E_{\Pi_0}e^{3t(\mathscr E_C+\mathscr E_D)}
 \ge p_*e^{6c_*tN^{1/6}}\longrightarrow\infty .
\]
这是对真实**联合原 Gram 概率**的期望，完整 \(T_0\) 已由 CWS13 付清；不是先在 rare deterministic pair 上证明大费用、再省略其平均概率。全部有限 \(N\) 的期望本身有限，结论是沿规定无限序列无一致界。\(t=0\) 时该期望严格等于一，不在发散断言中；本稿亦不把固定正时间断言偷换为未经检查的 \(t_N\downarrow0\) 结论。

同一事件与费用非负性给
\[
 E_{\Pi_0}(\mathscr E_C+\mathscr E_D)
 \ge2p_*c_*N^{1/6}.
\]
它是直接的一阶费用后果，不是新的第三占据矩或平方质量 UI 反例，也未证明该 \(N^{1/6}\) 量级 sharp。

实际质量采用旧 OGM 的已闭合定理。直接代入同一模型：
\[
 \mathcal S_N=N(N-1)q_N^2r_N^2
  =\frac N{N-1}(1-q_N)^2\le2.
\]
这只用准确 \(\chi_N=1+(N-1)r_N\)，不需临界渐近。OGM13–14 的
\[
 \Phi_1(1/16)
 =\frac3{32}(\log2-\tfrac12)
\]
乘 \(\mathcal S_N\le2\)，即得
\[
 \mathcal L_N(t)\le
 \exp\!\left[\frac3{16}(\log2-\tfrac12)\right],
 \qquad N\ge2,\quad0\le t\le1/16 .
\]
该范围处于 OGM 的严格 \(t\rho<1/8\) 内。OGM19–20 明确已覆盖每个有限同耦合 \(J\ge0\)，包括 \(J=1/N\)，没有只限其 \(J=\beta/(N-1)\)、\(\beta\le1/2\) 的另一个 MC 子族。因此本票把 CWS18 计为**旧 theorem 的准确引用和代入**，增加零项 actual-\(\mathcal L\) 新定理。它也不支付本临界族的统一 MC sign 或 moving tensor。

新 CWS17 下界作用于 SCF 充分上界的右侧，并不 lower-bound actual \(N_{CD}\) 或 \(\mathcal L\)。原共同 \(P^{-3}\)、两删除因子和 Gram 平均没有消失；恰因只是一项充分费用，它可发散而 actual 量保持上述旧上界。SCF 的 likelihood inequality 本身不受反驳，也不是本下界论证必须先调用的 premise。

CGE 的对象是 \(W=q_N(|C|+|D|)\) 的实际矩和指数矩，先固定 \(0<\beta<1\) 再取 \(N\to\infty\)，随后以包含实际指数期望接近条件的确定性 \(N_m\) 配合 \(\beta_m\uparrow1\)。本人定向回读了 CGE23–29 和范围段，确认它没有证明所有 \(N,\beta\) 的联合一致界，更没有宣称 critical \(\beta=1\) 的 soft-field fee 支付。CWS 使用 \(J=1/N\) 且控制不同的全空间响应费用；两个结论和限序严格区分。本票不将任何 CGE 结论移到新的 critical window，也不称 CWS 为 CGE 的反例。

**CWS17–18：PASS。** 新增的严格障碍仅为这项充分费用在一般有限适配类中的一致支付失败；旧完全图 actual 上界、原 \(\Pi_0\) 占据矩问题、固定最近邻三维模型及原共形目标都保留各自范围。


## 8. 本人实际来源读取、归属与闭合范围

本表所有来源都由 §1 所绑定的 CWS freeze 保留完整路径、bytes/LF/CR、SHA256 和 Git blob。本人实际按全部五项身份逐件核过；下表另列最直接的 bytes/LF/Git 供定位。**身份核验不等于正文阅读。** “此前”只指本审者本人在同一持续任务中的实际历史阅读；作者或旧审者读过的更深祖先不转抄给本人。

| 直接来源 | Bytes / LF / Git blob | 本审者实际阅读与采用范围 |
| --- | --- | --- |
| peer_alb_upstream/root-pair-posterior-budget.md | 15,923 / 266 / 016dbf0d0bddadbda6910aa0f24852657732f497 | 本人旧 QTM 形成时实际全文读 1–155、156–266；刚完成 BIP 时重读 1–140。本次 CWS 仅复核身份。原有限 current/field 合同在本票所读 QTM、OGM、SCF 中再直接核实，不借 CWS 作者的阅读。 |
| peer_two_terminal_reference/review-root-pair-posterior-budget.md | 18,961 / 217 / d8ba732cb9a75395b695a3120ae7a3bfea6b6e9e | 本人在前一 BIP 审查中完整读 1–110、111–217；本次仅复核身份。不据此宣称本人新读 RP 全部祖先或另名实际作者接收。 |
| weighted-current-third-moment.md | 29,924 / 446 / d2c2d13b9574f837e7350e869320bfdd1e511b44 | 本人为原数学作者；本次实际重读 1–129、345–390，完整涵盖原有限模型、QTM5–7、旧一二矩 QTM23 与来源限定。不是本次重读全部 446 LF，更不是对自己旧稿新增非作者票。 |
| weighted-current-third-moment-author-freeze.json | 9,120 / 166 / 7c097fdb17801b8f475dbbe68586c9654bc9f690 | 本次仅五身份核验，未重读全部 166 LF；本人旧形成／自读记录仍属其历史 freeze，不借 CWS 作者本轮全读扩张自己的读深。 |
| weighted-current-third-moment-review.md | 18,723 / 240 / d250e1d21f5105cfa13088205fc750c2783a40de | 本次单段完整 1–240；核 root 的一张完整非作者、非盲 QTM PASS 及旧 trace、重复标签、有限依赖范围。本文仅使用其已确定的一二阶接口。 |
| weighted-current-third-moment-acceptance.md | 9,883 / 84 / 4ed7b59f5d5b1e4e9725e43ba892fb92c4e6be71 | 本人旧实际作者接收；本次单段完整读回 1–84，核原接收及一般 CJN 不进入 QTM 的范围。不是 CWS 的新增审查。 |
| off-diagonal-gram-mass-payment.md | 33,458 / 470 / 83b12715ebba64c18abbe823cb5ba09babc3a01c | 本次 1–115、210–263、340–365。核原 current/Gram/actual density、OGM12–14 与 OGM19–20 的 all-finite-uniform-coupling theorem。未本次全文审其 470 LF。 |
| off-diagonal-gram-mass-payment-author-freeze.json | 13,422 / 273 / 755854128820bfee433f90d61c475c7f7e138bcd | 本次身份核验，未新读 273 LF 正文。由已读实际接收和旧票对应段核旧链范围，不以 hash 冒充全读。 |
| off-diagonal-gram-mass-payment-review.md | 43,249 / 494 / c93ac695535a7690f18f32748facfd0d11d1b71f | 本次 1–67、199–284、356–407、468–494。核 overlap_subdivision_review 的完整旧票身份、实际 generator/积分、原平均、all-J 完全图与最终范围。不称本轮全读 494 LF 或新重审 DSS 全证明。 |
| off-diagonal-gram-mass-payment-acceptance.md | 12,656 / 126 / a9c1c6e22255ab6a4a83eaf793974d04d9c771c1 | 本次单段完整 1–126。核真实作者已经全读旧 494-LF 票后的接收，特别 all-J actual bound 与另一个 high-temperature MC 子族的区别。 |
| curie-weiss-original-gram-mass-exponential-bound.md | 31,388 / 518 / a06298faf4e068ee72e43cc67cc532f8966310bb | 本人是原作者，既有全文形成／自读已冻结；本次定向重读 1–54、352–478，核原率、一次 Gram、固定 beta、实际 UI、确定性四条件选族和未付 critical-window 范围。仅作比较，不是 CWS 下界前提。 |
| curie-weiss-original-gram-mass-exponential-bound-author-freeze.json | 18,660 / 286 / fed98664676d4ca0cfd1446a024ee729414c4cfa | 本次仅复核身份；本人旧完整作者 freeze 读取保留原记录，不称此次再全文读 286 LF。 |
| curie-weiss-original-gram-mass-exponential-bound-review.md | 25,776 / 374 / 2bc52c3dea38ff5e6306f2421bc8d73c68bd17c1 | 本人此前实际作者接收时完整读 1–130、131–260、261–374；本次仅复核身份。该完整票由现 CWS 作者撰写，交叉角色披露，不计为 CWS 票或无关联盲审。 |
| curie-weiss-original-gram-mass-exponential-bound-acceptance.md | 13,551 / 90 / 1de8e0a00367fbd1f8704a54ca634962c4353ee0 | 本人旧实际作者接收并完整自读过 90 LF；本次仅身份复核。旧接收所付实际矩与限序保持原范围。 |
| soft-cut-field-gram-fee.md | 29,010 / 395 / edc993fdb464068a06657668f63cb5d4d5bd30fb | 本次 1–125、158–214、361–395。直接核 SCF7 的全顶点、原率、双侧 crossing charge 与半场定义；另核同名 fee 的 actual upper-bound 接口及范围。SCF15–16 不作 CWS 下界推导前提；未本次全文审 SCF。 |
| soft-cut-field-gram-fee-author-freeze.json | 34,049 / 499 / 6c9ae83bbb4d49c2df3f36a809217175a0c34739 | 本次身份核验，未新全文读 499 LF；不把 CWS 作者所记的先前 SCF 自读扩为本审者自读。 |
| soft-cut-field-gram-fee-review.md | 34,702 / 438 / 689a78854753aec06fe2959f71c3c81903754e99 | 本次 1–69、390–438。核 overlap_subdivision_review 的具名完整旧票、原合同及最终逐条范围；未新审其中未读的 heat-bath/entropy/星族证明，不增加 SCF 票。 |
| soft-cut-field-gram-fee-acceptance.md | 10,448 / 84 / 388e5a8dcb02ac9491eded029cd7f576e31a226a | 本次单段完整 1–84。核实际作者完整读最终 438-LF 票后接收的声明、具体数学与 source/role 边界；该闭合在 CWS checkpoint 之后、完整作者 freeze 之前。 |

全部路径相对于 /workspace/scratch/8adc72944d9b/。本次没有把表外部分登记为新阅读；仅因某段引用更深论文，也不自动构成本人的更深阅读。OGM 的 scalar covariance/Poincare 支付在本票作为它自己已审、已实际接收的旧定理采用；本次不复制其审者对 AC、FCM、MF、DSS 等深源的全文或局部阅读记录。

初次 broad rg 导航输出出现截断；它只是文件内条号／标题定位，不计任何完整来源阅读。后来所列每个正文范围都由独立 sed/cat 返回完整内容，source table 不依赖那次丢失的导航行。CGE 的 beta 关键词导航同样不计读深，其必要实际正文已在上表准确重读。

CWS 的零场自由域比较以普通有限 ferromagnetic GKS 为明确继承输入；新的 scalar Gaussian identity、两个统一渐近和 Gram 事件在本票均解析重建，不从外部不匹配的临界模型声明迁移。没有新声称完成 GKS 原始文献全审。DSS/SCF 的 likelihood 方法不是 CWS17 下界的逻辑前提；任何一般 CJN、EH、全阶 Ursell 单调性、HM6 或 current-support FKG 都未使用。

作者所列 RP/QTM/OGM/CGE/SCF 的先后自读和接收记录保持各原署名。QTM23 的旧一二矩仍归 RP/DG/CR；OGM19–20 的实际完全图 theorem 仍归 OGM；SCF 的 exact fee 定义仍归 SCF；CGE 的不同 original occupation-mass 结论仍归 CGE。有限 Gaussian transform、quartic 与 cubic-root 机制不登记为新一般定理。CWS 新增范围是本原法下的好窗、一次 Gram 正概率与特定 soft-fee 发散组合；“新增”不声明全球或整个未读仓库不存在先行同等结论。

## 9. 保护、原题和后续接收边界

freeze 的四件保护对象按以下实际范围处置：

| 保护对象 | Bytes / LF / Git blob | 本审者处置 |
| --- | --- | --- |
| critical-curie-weiss-soft-fee-checkpoint.md | 14,187 / 219 / 1df63cea045b6041b2d6c399a9cc8df29d6988b9 | 只做字节身份核验，未打开数学正文；不从形成中或旧 checkpoint 取得新证明，不改历史 pending 状态。 |
| cut-interaction-actual-gram-fee.md | 24,653 / 352 / 9f57c0dc0a3f013a4c87699d4c864150f3fd37ad | 只核身份，未打开或采用正文。 |
| cut-interaction-actual-gram-fee-author-freeze.json | 19,297 / 274 / 5e0c39f35e76f8a6e79ad7df02a1b63997ba1f41 | 只核身份，未把它的祖先或未交付 CIG 审票作为前提。 |
| joint-boundary-influence-gram-fee-acceptance.md | 10,910 / 102 / f16ab7e9d1585bf70e5b57584e55c6030cbc350b | 本次开始时实际单段全读 102 LF 并核五身份；仅确认自己已完成 BIP 票的实际作者接收，增加零票，不是 CWS premise。 |

Root 尚未正式交付的 CIG review draft 没有被本人打开、补写、完成、hash 或计票。本人也未读取未列为 CWS 直接源的旧 SCF calibration/checkpoint，不以这些对象修补 CWS。自己的 CGE 主稿、freeze、票、接收和其它冻结稿保持原字节。

原三维固定度最近邻临界模型与这里度数增长、边耦合 \(1/N\) 改变的有限完全图序列不同。本票不将其作为原三维假设内的反例。原全 Gaussian 探针、原 \(\lambda_R\)、无限自由态及 actual \(\Pi_0\) passage 都没有被这里的有限 susceptibility 替换；也未证明新的原三维指数费用、moving 第四张量或正非 Gaussian 振幅。

有限费用失败仍不是固定纯幂、全正实网格唯一场、全部 real Schwartz 混合矩、OS/clustering、分离光滑 kernels 与完整有限定义域 conformal covariance 合取目标的反证或解答。原 Ising 3.3.9 问题继续 **OPEN**。同样，正文并未推出完整 critical CW current-size distribution、critical \(\beta=1\) 的 occupation exponential moment theorem 或这些量的反例；不能把“本稿未证明”误报成“不可能”。

作者 freeze 的“零票待审”继续按其冻结时间解释，本票是之后针对整个精确对象形成的一次判断，不改其历史字节。收到本票最终五身份后，实际作者须亲自全文读最终审票并另存 acceptance／异议。Root 恢复后的全文采用、打包和发布需分别真实发生，不由旧任务消息、作者自读、source adoption 或本票预先宣布。

## 10. 全部条号覆盖与最终判定

| 覆盖对象 | 完整审查结论 |
| --- | --- |
| CWS1 | \(K_N\)、无序 \(1/N\) 边、全源全率、原 susceptibility、exact \(qF=w\)、完整 \(\rho=1\)：PASS。 |
| §1.1 未编号 current/Gram/output | 源 endpoint、完整两 current、两份外部 partition、重复根、全部有序重复标签、一次 \(g\)、正对角、完整 \(T_0\)、同一 actual \(p^{-3}\)：PASS。 |
| CWS2 与 §1.2 | 原 \(q_N|C|\)、补图 retained \(1/N\) 与 \(q_N\)、双侧 cut field/SCF 定义：PASS。 |
| CWS3 | 原固定 \(F_k,Q_k\) 下的 exact field trace、全实场有限身份与旧 QTM7 归属：PASS。 |
| CWS4 | 饱和的旧一二矩等式、spin-square repeated-label 微分、\(-2/-4\) 常数：PASS。 |
| CWS5 | 原概率 Paley–Zygmund/平方 Markov、\(1/8,1/32,3/32\) 和窗口端点：PASS。 |
| CWS6 | 有限 Gaussian 积分、对角常数消去、条件独立与真正 off-diagonal correlation：PASS。 |
| CWS7 | \(m/\sqrt N\) 紧参数、quartic density、统一 normalizer、所有所需绝对矩主控：PASS。 |
| CWS8 | 移动整数 \(m\) 的统一相关极限、scaled tanh 的无界函数支付、原 \(\chi_N/\sqrt N\to v_0>0\)：PASS。 |
| CWS9 | 可积微分、variance 公式及严格下降：PASS。 |
| CWS10 | 原大小窗变为 \([\delta,K]\sqrt N\)、\(\delta=v_0/4,K=16v_0\)：PASS。 |
| CWS11 | 真正补域删除差、两个一致误差、至少 \(N^2/8\) 个有序非对角项、\(g_*=d^2/(128v_0^2)\)：PASS。 |
| CWS12 | 逐项 Gram 上界、完整谱重数、\(C_*=1+4/v_0^2\)，无 \(B_C\) PSD 假设：PASS。 |
| CWS13 | 精确根对称／原 \(T_0=4N\chi_ND_N\)、一次 \(g/D_N\)、真实 good-window probability \(p_*>0\)：PASS。 |
| CWS14 | 原半 cut 场 \(m/(2N)\)、有限 latent 平移、\(N^{1/3}\) 主项与负 \(N^{1/6}\) 次项：PASS。 |
| CWS15 | 唯一正 maximizer、紧参数统一 gap、两段尾和实际 first-moment UI、scaled tanh mean：PASS。 |
| CWS16 | 全原补域坐标、原率、平方 mean、系数四和 \(c_*N^{1/6}\)：PASS。 |
| CWS17 | 原联合 \(\Pi_0\) 的每个固定 \(t>0\) 指数费用发散、一阶费用后果、共同 \(N_0\)：PASS。 |
| CWS18 | 旧 OGM all-J actual bound 的准确代入、\(1/16\) 区间、常数及非反例范围：PASS，增加零项新 actual theorem。 |
| 全部未编号证明、§§6–7、完整 freeze | 源读深、真实 formation/交叉角色、均匀性、finite law、原问题 OPEN 与未用深源范围：PASS。 |

**最终完整判定：精确 CWS-author-v1 PASS；0 必须数学修订、0 未解决 blocker、0 候选修补。** 本票未通过添加未声明的新假设来支付候选，也没有把缺口留给一次未来模拟。所写尾部与常数重建是冻结后审查记录，候选自身的同一 uniform domination/Laplace 论证已足够，不要求新版本。

本人的全部数学工作是解析重建、有限恒等式、确定性求和和实积分尾估计。没有运行数学程序、numerical search、enumeration、quadrature、simulation、CAS、symbolic/received/legacy checker。Python 仅经 uv run --no-project python 用于文本、JSON、bytes/LF/CR/SHA256/Git blob 行政核验。没有新子代理参与本票，旧 TPA 子任务未参与此证明。

唯一新写入是本 scratch 审票；所有作者冻结、来源、保护件、repo snapshot、canonical、其它 unit、共享文件及 remote 保持不变，AGENTS2 未读。最终交付前本人须实际全文自读本票并重核绑定身份，再给实际 bytes/LF/CR/SHA256/Git blob；这些完成事实记在最终交付消息中，不把循环自身 hash 写入正文。后续作者实际接收增加零票，本稿完整指定非作者票仅此一张。





