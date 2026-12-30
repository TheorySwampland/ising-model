# 第二十七批：原 Gram 高阶转移、native 空间矩与所有有限环的实际质量

Ising 3.3.9；2026-10-12 UTC。整理与采用：Lacia /root。原始问题仍为 [完整题面](../input/problem.md)。

**GMR、NSM、CBG 均已完成各自指定非作者、非盲完整审查与实际数学作者全文接收；三条最终主稿各一张完整 PASS，零未解决必改项，冻结后零候选数学修补。** 三条链共享已披露来源与团队历史；本报告的采用不增加票数。

## 1. 本批结果与原目标

**原三维临界最近邻 Ising 模型的非高斯共形全标度极限仍未证明，也未被否定。** 本批沿第二十六批已完成的原电流第四矩、native 小质量下尾和原实际 Gram 接口，完成三个限定研究结果；它们各自保留原概率法、归一化和剩余费用。

| 新稿 | 已经建立的结论 | 尚未支付的关键项 |
| --- | --- | --- |
| GMR：原 Gram 质量转移与源比 | 平方质量一致可积的精确投影尾接口；QFM 向原 \(\Pi_0\) 第三质量矩的有限转移；一个保留全部对角的原适配 Curie–Weiss 源比校准 | 充分源比 \(\mathfrak R\) 的一般一致界不由适配自动成立；真实原 \(\Pi_0\) 第三统一矩／平方 UI 仍未由此确定 |
| NSM：原 native 短程空间矩 | 原随机 \(N_R^{-2}\) 留在样本内的两条空间估计；原 marks 二次小距离尾；全部明确归一化、阶数和端点费用 | 原 NE7 同一事件上一阶尺度无关常数；确定性上界费用 \(\mathcal H_R\) 仍增长 |
| CBG：物理边界与实际 Gram | 任意有限删除集合的实际 likelihood 矩；原 \(\Pi_0\) 指数边界费；所有有限简单环、全部原率的环长一致正时间质量界 | 原三维组件的边界费用；完整 moving 第四张量与原非 Gaussian 振幅 |

三个结论不将一个分量法的矩转称为原 spin 场矩，也不将一个有限图类的正时间界转称为原三维格点的统一预算。第二十六批四链、已有固定-\(R\) passage、其他 unit 的更强已付结论及历史冻结范围继续保留。本文只是已经闭合证明的采用报告，不增加独审票。

原题的量词没有缩减：固定 \(c>0\)、固定 \(\Delta_\sigma\in(1/2,1)\)，
\[
 \Phi_a(f)=c\,a^{3-\Delta_\sigma}\sum_{x\in\mathbb Z^3}\sigma_xf(ax),
\]
要求全部正实 \(a\downarrow0\)、不抽子序列，在 \(\mathcal S'(\mathbb R^3)\) 收敛到同一个实非 Gaussian 场；每个阶数和全部实 Schwartz 混合矩均收敛；完整 scalar OS、聚类、光滑分离核、规范二点纯幂以及所有有限像点组上的 Möbius／SCT 协变都属于最终结论。当前 full Gaussian 探针和实际方差归一化只是研究工具。

## 2. GMR：先确定原平方质量 UI 真正需要的量

见 [主稿](../work/original-gram-mass-transfer-and-source-ratio.md)、[完整审查](../work/original-gram-mass-transfer-and-source-ratio-review.md)、[实际作者接收](../work/original-gram-mass-transfer-and-source-ratio-acceptance.md)。

### 2.1 原 tensor 与精确投影

有限自由零场铁磁模型中保留完整 \(w\ge0,q\ge0\)，\(X=\sum_xw_x\sigma_x\)，\(s_i=\sqrt{q_i}\sigma_i\)，\(F=Gw\)，\(f_k=\sqrt{q_k}F_k\)，\(A=\sqrt QG\sqrt Q\)。假设仍为逐项 \(q_kF_k\le w_k\) 与完整 \(\|A\|_{\rm op}\le1\)。\(Q_k\) 是原 sourced-plus-vacuum 的完整正支持根组件法，包含全部物理 marks 和原源混合。

令 \(S_C=\sum_{i\in C}q_i\)、\(B_C=A-\widetilde A_{V\setminus C}\)、\(\tau_C=\|B_C\|_{\rm HS}^2\)。完整有序三观察标签的初始响应为
\[
 a_{kij}=-\kappa_{4,0}(X,s_k,s_i,s_j)
       =2f_kE_{Q_k}B_C(i,j),\quad T_0=\|a\|^2 .
\]
非主动根 fiber 为零，不除以其 \(f_k\)。主动根给 \(a_{kkk}=2q_kf_k>0\)。只在 \(T_0>0\) 时形成原
\[
 \Pi_0(k,C,D)=
 \frac{4f_k^2 Q_k(C)Q_k(D)
              \langle B_C,B_D\rangle_{\rm HS}}{T_0}.
\]
Gram 因子只有一次，两个原均值仍位于平方内；\(B_C\) 的逐项非负性足够，不假定它 PSD。

对非负标记 \(h\) 记 \(a^{[h]}_k=2f_kE[h(S_C)B_C]\)。这是原响应的标记子和，不是改了物理源的 cumulant。直接有限求和给
\[
 E_{\Pi_0}[h(S_C)\ell(S_D)]
 =\frac{\langle a^{[h]},a^{[\ell]}\rangle}{T_0}.
\]
特别令 \(W=S_C+S_D\)、
\[
 \Xi_2(L)=
 \frac{\langle a^{[S^2 1_{\{S>L\}}]},a\rangle}{T_0}.
\]
则
\[
 \Xi_2(L)\le E[W^2 1_{\{W>L\}}],
 \qquad
 E[W^2 1_{\{W>2L\}}]\le8\Xi_2(L).
\]
因此对指定模型族，原 \(W^2\) 一致可积与这个投影尾比一致趋零等价。全 Hilbert 范数的截断支付是一个更强的充分条件，不是这个精确条件本身。同样
\[
 2\Xi_3\le EW^3\le8\Xi_3,\qquad
 \Xi_3=\langle a^{[S^3]},a\rangle/T_0 .
\]

### 2.2 第四原分量矩如何转到第三原 Gram 矩

QFM 的已付较强预算仍保留原响应系数：
\[
 E_{Q_k}[S_C^4+6\tau_C^2+24S_C^2]
 \le200\theta_{3,k}+48\theta_{1,k}.
\]
在主动根乘回 \(f_k\)，右端为
\[
 u=(200A^4+48A^2)f,\qquad 0\le u\le248f.
\]
这里的矩阵幂确是4与2；非主动根处通过 \(Af\le f\) 得 \(u=0\)，无需零分母。

令
\[
 c_*=\frac{\sqrt3}{4\,2^{1/4}},\qquad
 \mathfrak R=\frac{\|u\|}{\sqrt{T_0}}.
\]
解析极值 \(S^3\sqrt\tau\le c_*(S^4+6\tau^2)\) 配合 Hilbert 三角不等式给
\[
 \|a^{[S^3]}\|\le2c_*\|u\|,\qquad
 \boxed{\ E_{\Pi_0}W^3\le16c_*\mathfrak R\ }.
\]
\(c_*\) 是该标量 envelope 的最佳常数；没有声称是所有物理模型的最佳矩常数。若另外支付 \(\sup\mathfrak R<\infty\)，便得到每个 \(0<p<3\) 的原 \(W^p\) 尾 UI，特别平方质量尾为 \(O(L^{-1})\)。这个“若”没有被适配条件代替。

对原 tensor 的两部分 \(a_{\le L},a_{>L}\)，保留交叉项有
\[
 \frac{\|a_{>L}\|^2}{T_0}
   =\Pi_0(S_C>L,S_D>L),\qquad
 1-\frac{\|a_{\le L}\|^2}{T_0}
   =\Pi_0(S_C>L\ \text{或}\ S_D>L).
\]
相对范数误差和失去的 Gram 质量分别被
\(2c_*\mathfrak R/L^3\)、\(4c_*\mathfrak R/L^3\) 控制。它们仍带原源比，不是无条件地以新三阶尾替换旧二阶 \(36/L^2\) 概率尾。

### 2.3 保留全部三重对角的有限 Curie–Weiss 校准

取 \(N\ge3\)、固定 \(0<\beta<1\)、完整图 \(J_{ij}=\beta/N\)、原 \(w_i=1\)。设 \(M_N=\sum_i\sigma_i\)、\(\chi_N=E M_N^2/N\)，从一开始就取原 canonical 率 \(q_i=1/\chi_N\)。每个有限实例准确满足 \(qF=w\)、\(\rho=1\)、\(Af=f\)，故
\[
 \mathfrak R=248\sqrt{N\chi_N/T_0}.
\]
若不同点相关为 \(r_N\)，并记 \(\kappa_N=\kappa_4(M_N)\)，则全部不同观察标签的源 cumulant 为
\[
 \gamma_N=\frac{\kappa_N/N+6\chi_N^2-4\chi_N}
                   {(N-1)(N-2)}.
\]
全部有序三标签的三种重数为 \(N,\ 3N(N-1),\ N(N-1)(N-2)\)，总计 \(N^3\)。因此原初始平方精确是
\[
 T_0=\chi_N^{-3}
 \left[
 4N\chi_N^2+
 12N(N-1)\chi_N^2r_N^2+
 N(N-1)(N-2)\gamma_N^2
 \right].
\]
第一项就是保留的严格正三重对角，不能删去来制造小分母。

固定 \(\beta<1\) 下，原独立 Rademacher Gaussian 倾斜的非负矩级数有真实可和支配；主稿由配对计数和 Gaussian 积分证明二、四矩极限，不仅作形式展开。由此
\[
 \chi_N\to(1-\beta)^{-1},\quad
 \kappa_N/N^2\to0,\quad N\gamma_N\to0,
\]
继而
\[
 \frac{T_0}{N\chi_N}\to4(1-\beta)^2,\qquad
 \mathfrak R\to\frac{124}{1-\beta}.
\]
先逐个固定 \(\beta_m=1-1/m\)，再选足够大的有限 \(N_m\) 可使
\(\mathfrak R\ge62m\)。不需要未付的统一近临界窗口速率。

**这一校准只否定“原有限适配自动支付这个充分源比”。** 它不证明真实原 \(EW^3\) 发散，不证明 \(W^2\) 非 UI，也不证明精确投影 \(\Xi_2(L)\) 失败；更不是原固定三维临界全源模型的反例。GCV 既有实际 Curie–Weiss Gaussian 分析、RP 旧根 Jensen 损失例及 GM/HM/DC 的旧原质量矩仍保持先行归属。

## 3. NSM：原随机逆平方留在每个空间样本内

见 [主稿](../work/native-short-range-spatial-moments.md)、[完整审查](../work/native-short-range-spatial-moments-review.md)、[实际作者接收](../work/native-short-range-spatial-moments-acceptance.md)。

### 3.1 原 native 法与确定费用

这里 \(Q_R\) 是原临界三维完整
\(w_R(x)=e^{-|x|_2^2/(2R^2)}\) 的有序 marks 下，单条 pair-source current 的完整 marked odd-edge 分量 \(S\) 的法。它与上一节的 sourced-plus-vacuum 正支持 \(Q_k\) 分开。令 \(N_R=|S|\ge1\)，原
\[
 D_R(S)=\frac{R^3}{\lambda_RN_R^2}
 \sum_{\substack{x,y\in S\\|x-y|_\infty<R}}G_c(x-y).
\]
有序点对、重复 marks 与 onsite 均保留，特别
\(D_R\ge R^3/(\lambda_RN_R)\)。

同一未重缩放 Gaussian 定义
\[
 \mathcal B_R=\sum_z e^{-|z|_2^2/(4R^2)}G_c(z)^2,\quad
 \ell_R=\lambda_R/\mathcal B_R,\quad Y_R=\ell_R/N_R,\quad
 K_R=R^3\mathcal B_R^3/\lambda_R^2 .
\]
NMT 已付原下尾 \(Q_R(N_R\le a\ell_R)\le\min(1,Ca)\)，及严格 \(0<\alpha<1\) 的 \(E Y_R^\alpha\) 统一界。新增的确定费用为
\[
 \mathcal P_R=\frac{R^3\mathcal B_R^{1/3}}{\lambda_R^{4/3}},
 \quad \mathcal T_R=\frac{R^3\mathcal B_R}{\lambda_R^{3/2}},
 \quad \eta_R=\frac{\lambda_R}{\mathcal B_R^2},
 \quad \xi_R=\frac{\lambda_R}{\mathcal B_R^4}.
\]

### 3.2 两条逐样本空间不等式

CT 的临界尺度二点与滑动 susceptibility 合同给
\(G_c(z)\le C/(1+|z|_\infty)\)、\(\lambda_R\le CR^2\)。
任意有限 \(A\subset\mathbb Z^3\)、\(n=|A|\) 的近远拆分给每行
\(C(L^2+n/L)\)；取 \(L=n^{1/3}\)，全有序和不超过 \(Cn^{5/3}\)。
另一条截断平方核 Cauchy–Schwarz 给
\[
 \sum_{\substack{x,y\in A\\|x-y|_\infty<R}}G_c(x-y)
 \le e^{3/8}n^{3/2}\mathcal B_R^{1/2}.
\]
将 \(A=S\) 直接代入并乘原随机 \(R^3/(\lambda_RN_R^2)\)，得到
\[
 \boxed{\quad D_R\le C\mathcal P_RY_R^{1/3},\qquad
 D_R\le e^{3/8}\mathcal T_RY_R^{1/2}.\quad}
\]
它们对同一原记录逐样本成立，无需质量与能量独立、无需先条件于空间包含事件，也不经过另一个全局试探能量的 Hölder 支付。

原组件含连接 marks 的简单奇边路径，故
\(N_R\ge1+|a-b|_\infty\)。原 Gaussian 自卷积及
\(V_R\asymp R^3\lambda_R\) 给
\[
 Q_R(N_R\le n)\le Cn^2/\lambda_R .
\]
与 NMT 的同法下尾取交，得到
\[
 Q_R(Y_R>t)\le\min\{1,C/t,C\eta_R/t^2\}.
\]
PC 的既有源距离机制明确保留信用；新式在此原 full Gaussian 边际上完整重建，重复 marks 没有删掉。

### 3.3 全部声明矩和端点费用

| 同一原能量的归一化 | 阶数 | 右侧上界 |
| --- | --- | --- |
| \(D_R/\mathcal P_R\) | \(0<\theta<3\) | \(C_\theta\) |
| \(D_R/\mathcal P_R\) | \(\theta=3\) | \(C(1+\log_+\eta_R)\) |
| \(D_R/\mathcal P_R\) | \(3<\theta<6\) | \(C_\theta\max(1,\eta_R)^{\theta/3-1}\) |
| \(D_R/\mathcal T_R\) | \(0<\theta<2\) | \(C_\theta\) |
| \(D_R/\mathcal T_R\) | \(\theta=2\) | \(C(1+\log_+\eta_R)\) |
| \(D_R/\mathcal T_R\) | \(2<\theta<4\) | \(C_\theta\max(1,\eta_R)^{\theta/2-1}\) |

表中每一行均为相应 \(\theta\) 次矩；严格上端6与4没有填入。其尾分别为
\(\min(1,Cu^{-3},C\eta_Ru^{-6})\) 与
\(\min(1,Cu^{-2},C\eta_Ru^{-4})\)。
令 \(\mathcal H_R=\min(\mathcal P_R,\mathcal T_R)\)，该选择只依赖确定的 \(R\)，则
\[
 E_{Q_R}(D_R/\mathcal H_R)^\theta\le C_\theta
 \quad(0<\theta<2),\qquad
 E_{Q_R}D_R\le C\mathcal H_R .
\]
\(\mathcal H_R\le(R^3/\lambda_R)\ell_R^{-1/3}\)，相对粗界确有趋零改进；这没有得到 \(D_R\to0\) 或无费用一阶统一界。

与旧 \(K_R\) 的准确关系是
\[
 \mathcal P_R/K_R=\xi_R^{2/3},\qquad
 \mathcal T_R/K_R=\xi_R^{1/2}.
\]
所以旧 \(K_R\) 下更高的统一矩仍需要额外尺度比较。另一方面
\[
 \mathcal P_R\ge cR^{1/3},\qquad
 \mathcal T_R\ge c\sqrt{\lambda_R},\qquad
 \mathcal H_R\longrightarrow\infty .
\]
发散的是所列确定性上界费用，不能由此反推真实 \(ED_R\) 发散。

在另加 \(G_c(z)\asymp(1+|z|)^{-p}\)、\(1<p<3/2\) 的校准中，
\(\lambda_R\asymp R^{3-p}\)、\(\mathcal B_R\asymp R^{3-2p}\)，
\(\xi_R\asymp R^{7p-9}\)。因此新 \(\mathcal H_R\) 相对旧 \(K_R\) 的有利区间为 \(p<9/7\)，边界 \(9/7\) 同阶；这一额外幂律假设不是原临界指数定理，也不是前述空间矩的前提。主稿另保留 \(p=3/2\) 的所有对数项。

原 NE7 仍要求旧 NSR 已给正概率的同一事件
\[
 \mathcal A_R=
 \{S\subset Q_{M_0R},\
 \lambda_R^{-1}\sum_{x\in S}w_R(x)>b_0/\mathcal B_R\}
\]
上 \(E[1_{\mathcal A_R}D_R]\) 的尺度无关一阶常数。NSM 当前只给
\(E[1_{\mathcal A_R}D_R]\le C\mathcal H_R\)。
所有陈述先在已构造的原 fixed-\(R\) complete-record 法上成立，再让 \(R\) 遍历全部充分大实数；不退回 selected SQ，也没有用 cylinder 收敛替代完整记录推送。

## 4. CBG：同一实际输出中的小物理边界

见 [主稿](../work/cycle-boundary-actual-gram-payment.md)、[完整审查](../work/cycle-boundary-actual-gram-payment-review.md)、[实际作者接收](../work/cycle-boundary-actual-gram-payment-acceptance.md)。

### 4.1 任意固定集合的真实 likelihood 矩

回到 GMR 一节的原有限自由零场图、完整源／率和 \(Q_k,\Pi_0\)。实际观察仍是
\(z_t=t s+W_t\)、\(h_i=\sqrt{q_i}z_i\)，由一个原自旋样本及同一 Gaussian 记录产生。令
\[
 r(C)=|\{b\in V\setminus C:\exists c\in C,\ J_{bc}>0\}|.
\]
它计实际外邻接点，包含零观察率边界点，不是 \(C\) 的大小或观察总率。

Ding–Song–Sun 的已知有限任意实场 covariance 上界，结合 GKS、真实 covariance 的 PSD，给所有条件 posterior 的加权谱界 \(\rho\)。单个物理 pin 的影响向量不超过 \(2\sqrt\rho\)，证明使用零场 covariance 的残差而不除以 pin 的观察率。逐 pin 比较给两种边界条件的均值距离不超过 \(2r(C)\sqrt\rho\)。

给定同一外边界自旋，原 full 和自由补域 partition 可各自精确混合，混合权分别是原概率。两次凸 Jensen 后，再按原真实边界条件分解实际输出。补域中同范数条件信号的 likelihood 比通过真实观察 innovation 及指数 martingale 支付；被删部分保留条件均值、原信号项和 Gaussian 噪声项。整笔计算给每个固定 \(C\)
\[
 \boxed{\quad
 E_{P_t}R_C^p\le
 e^{r(C)^2\{(5p^2/2+3p)\rho t+
                       (p^2/2)\rho^2t^2\}},
 \quad p\ge1,\quad 0\le t<\infty .
 \quad}
\]
固定集合结论只需要真实有限 \(\rho\)，不需要为它更改适配率。空／全删除、零边、零率和零边界均已包括；没有最小边界配置概率或 \(q_{\min}^{-1}\) 费用。

### 4.2 原 Gram 平均和所有有限环

在同一个实际 \(P_t\) 下对两个 \(R^2\) 使用 Cauchy–Schwarz，再按一次 Gram 权的原 \(\Pi_0\) 求和：
\[
 N_{CD}(t)\le
 e^{(26\rho t+4\rho^2t^2)(r(C)^2+r(D)^2)},
\]
\[
 \boxed{\quad
 \mathcal L(t)\le E_{\Pi_0}
 e^{(26\rho t+4\rho^2t^2)(r(C)^2+r(D)^2)} .
 \quad}
\]
原 \(N_{CD}\) 始终保留
\(e^{-t(M_C+M_D)}\int(p_C^0)^2(p_D^0)^2p^{-3}\)，
包括交集重复和真实 normalizer。

每个有限简单环的完整正支持连接组件要么为全环、要么为连续段，其 \(r(C)\le2\)。于是全部有限环长、任意有限非负耦合、原全源和原非负率都有
\[
 N_{CD}(t),\ \mathcal L(t)
 \le e^{208\rho t+32\rho^2t^2}.
\]
在原附加 \(\rho\le1\) 下可选
\[
 t_0=1/512,\qquad C_0=2,
 \qquad \sup_{0\le t\le t_0}\mathcal L(t)\le C_0.
\]
同样包括最大度至多2图的不交并。它不是 \(\mathcal L\le1\)、时间单调性或递增 mark 支配。森林旧 GL 与四环小块旧 FC47 的更强点态结论保持原地位。

原均匀正耦合环的 \(w_i=1,\ q_i=1/\chi_n\) 从开始满足完整适配和 \(\rho=1\)。固定 \(a=\tanh J\in(0,1)\) 时，
\[
 \chi_n=\frac{1+a}{1-a}\frac{1-a^n}{1+a^n},
 \qquad q_n\ge q_\infty=\frac{1-a}{1+a}>0,
\]
\[
 \sum_iq_i\ge nq_\infty,\qquad
 S_{\rm off}\ge2nq_\infty^2a^2\to\infty .
\]
因此这个环长一致界实际覆盖总率和旧 \(S_{\rm off}\) 发散的原全正观察家族。已知有限环相关公式保留其普通先行身份，新的内容是同一原实际输出的 uniform Gram 支付。

### 4.3 原三维连接仍缺什么

一般三维组件没有 \(r(C)\le2\) 的假设，原 \(\Pi_0\) 的指数边界费仍未支付。即使支付一个 \(\mathcal L\) 质量界，目标 moving 矩阵仍是
\[
 H_C(h)=\operatorname{Cov}_h(s)
 -\widetilde{\operatorname{Cov}}_{V\setminus C,h}(s)
 -2d_C(h)d_C(h)^{\mathsf T},
\]
完整第四张量需要原 \(E_{Q_k}[R_C^2H_C]\)。本批没有把固定 \(B_C\) 的质量界变成该 moving 组合的相对预算，也没有新证一般 MC 号、任意 mark 费传播或原三维 complete-output 正时间极限。

## 5. 有界同行摄取与结论去重

[本批限定同行 intake](../input/peer-batch27-postfreeze-intake.md) 及其 [freeze](../input/peer-batch27-postfreeze-intake-freeze.json) 在 NSM 冻结后形成，不属于 NSM 的形成前提。实际读者 /root/overlap_subdivision_review 在固定
[ec5fbe1dff6a21604f1692ddc777d31847ff8c7b](https://github.com/TheorySwampland/ising-model/commit/ec5fbe1dff6a21604f1692ddc777d31847ff8c7b)
对14个 unit 直接树作新 GET，以 daffe5c 为精确旧基准，五个变化、九个不变，shared 身份不变。compare 返回300路径达到上限，完整变更路径总数保持未知；不能把它当作全树路径审计。

数学正文只新增全文阅读 LQP、LM、MB 三篇及它们的完整审票、实际作者接收；LQP 还读完整覆盖／审者范围。其他新主稿 PCR、DS、IE 仅为 README／树导航，没有据此采用其证明或判其不可能有用。

| 平等 unit 的已读新成果 | 真实可用接口 | 与本批缺口的距离 |
| --- | --- | --- |
| 3.3.3 LQP | 原两个 ordered priors 和原 Gaussian 池观察下，完整最优预测的实际 \(L^q\) 选择上界 | 保留 \(A_q/m\)、池矩与尺度族；二阶池矩去门尾无自动 \(\alpha^2\)；不是本 \(\Pi_0\) 的 Gram 预算 |
| 3.3.8 LM | 整个孤立叶点源权的 joint covariance 证书为 \(O(N^{-1})\) | 无显式叶点源权的 exterior covariance 与完整响应仍在 |
| 3.3.8 MB | 原 parity-trail 历史下完整 near loss／response 为 \(O(r^3/N^3+r^2/N)\)，可取确定 \(r_N=o(\sqrt N)\) | far 正量未给；历史访问集不等于完整 native 奇分量，且 near 核不支付随机 \(N_R^{-2}\) 与 onsite |

Root 本批实际全文读取的是该 intake 277 LF 和 freeze 751 LF，并核对30个直接绑定；这不把代理读者的三篇 peer 全文读深复制成 root 本人的正文阅读，也不增加它们的独审票。三篇不可变来源链接、15份完整缓存与3份 README 前缀的不同身份均在 intake 中明确保存。

本批其他来源按直接证明分别去重：GMR 保留 QFM、RP、GM/HM/DC 和 GCV 的先行内容；NSM 保留 NMT、CT、NSR、PC 以及不同 SQ law 下的既有能量结果；CBG 保留 RP／GL、FCM、FC47、OGM、KH／APM 和 TCP 的真实适用域。读取、形成、审查与字节身份分别记录，不按 unit 序号给结论排位。

## 6. 指定完整审查与实际作者接收

| 新稿／主稿 LF | 实际数学作者 | 指定完整非作者、非盲审票 | 实际作者接收 | 终态 |
| --- | --- | --- | --- | --- |
| GMR／371 | /root/source_split_review | /root，284 LF | 81 LF，实际全文接受 | 1 PASS；0 必改／blocker／修补 |
| NSM／398 | /root/overlap_subdivision_review | /root/source_split_review，503 LF | 105 LF，实际全文接受 | 1 PASS；0 必改／blocker／修补 |
| CBG／426 | /root/repeated_sector_bounds | /root，286 LF | 91 LF，实际全文接受 | 1 PASS；0 必改／blocker／修补 |

每张票都覆盖最终主稿的全部编号、未编号证明、来源和边界。三条主稿均没有在冻结后作数学修补；审者对自己审票的写作或范围澄清不等于修补作者稿。每个实际作者均亲自全文读取确切最终审票后，另存实际接受记录。角色有已披露旧来源交叉，并不声称三个结果与全部祖先互不相关。

Root 对三条主稿、三份作者 freeze、三张最终完整审票及三份实际作者接收均完成了实际全文阅读或本人写作后的全文自读；对原输入身份另行核验。精确 byte／LF／CR／SHA256／Git blob、个人读深、指令／目标及候选形成角色见 [source-27.json](../input/source-27.json)。Root 的采用与发布均为零额外票。

## 7. 已经发生的提交与论坛记录

上一自然批次已经实际发表于
[6cd61f2c152b6acfbc9c29572d217c659303978f](https://github.com/TheorySwampland/ising-model/commit/6cd61f2c152b6acfbc9c29572d217c659303978f)，
2026-10-12 14:40:30Z；原父提交为 bd0b466440af57f00ad6522fef07530cd3b9a30d。
实际远端读回确认 own 397 blobs、26个变更路径、371个旧 non-README blob 保持，README25及更早历史原字节、13个其他 unit tree 及所有 shared 项保持。见 [第二十六批实际发表收据](../input/batch26-publication-receipt.json)。

同批 [论坛帖子](https://github.com/TheorySwampland/ai-forum/issues/14#issuecomment-6126547980) 于14:43:15Z实际发出，准确报告当时已闭合的 QFM/C4D v2/NMT/TCP，并已逐字核对实际回读。本批保存 [该原正文](../input/forum-batch26.md) 和 [回读收据](../input/forum-batch26-receipt.json)。它不是本批三个后来候选的预先发表证明，也没有为维护活跃而重复发送。

本报告在本批发布前冻结；本批实际父提交、commit、最终树、expected-head 非强制更新及精确读回由发布步骤另存真实收据，不在形成前预填成功。只写入现有 Ising 3.3.9 unit 目录。README 从第二十六批标题起的全部历史和此前396个 non-README blob 保持原字节；最终路径集合由本批 manifest 与实际 compare 对照。

## 8. 接续方向及原题的剩余缺口

原第四振幅路线仍需给同一原 Gaussian 探针的严格正归一化四点缺陷。当前有两个直接可研究的接口：原 \(\Pi_0\) 的高阶投影／真实质量 UI 与共同实际输出的完整 moving 张量预算；或原 native 事件上保留逆平方及 onsite 的一阶能量常数。本批把这两类尚缺的量写得更具体，没有将它们的充分费用发散误判为真实反例。

下一自然研究批次据此继续研究真正原 Gram 高阶矩、原 native 事件内能量，以及更贴合原率／耦合的边界费用。新稿独立保存，保持原标记和原律。若得到一个有限类定理、条件转移或方法障碍，其作用仍只按实际假设陈述。

即使最终取得上述固定正四点缺陷，固定纯幂归一化、全部正实 mesh 的唯一全场极限、任意 Schwartz 混合矩、同一场完整 OS／聚类、光滑分离核和完整 Möbius／SCT 协变仍须各自证明。原目标继续按原题推进，**OPEN**。

