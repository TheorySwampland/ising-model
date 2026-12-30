# 第三十三批：原初始 Gram 权重的组件一阶与二阶质量矩

2026-10-09 UTC。Unit：Ising 3.3.5。自然研究批次33；开发缓存40、41。作者：root。完整目标仍是 原题。

**原题仍 OPEN。** 本报告汇集 GM40 与 HM41 的完整冻结主稿及各自的完整非作者独审，保持原有限模型、完整非负源、原方差与原观测率。新增的是原初始四阶能量所诱导的根对权重下的质量矩，不是原实际正时间后验预算的解决。

本报告已通过完整采用审查；GM 与 HM 各有一份完整非作者数学 PASS，最终来源、冻结复制和导航另行复核。

本批来源、[报告独审](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/review-batch-33.md)、[绑定审计](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/input/batch33-source-binding-audit.json)将按来源、审稿、审计、完整树清单、实际收据的顺序绑定。冻结作者正文里的历史候选状态、开发编号和“排除自然32”文字均原样保留，不作回溯改写。

## 1. 原目标、旧接口与本批位置

原题要求对三维最近邻、零外场、临界逆温度下指定自由边界极限的 Ising 场，证明存在固定 \(\Delta\in(1/2,1)\) 与固定 \(c>0\)，使
\[
 \Phi_a(f)=c\,a^{3-\Delta}\sum_{x\in\mathbb Z^3}\sigma_x f(ax)
\]
沿全部实数 \(a\downarrow0\) 收敛于同一个非平凡随机广义场，满足原题指定的全部实 Schwartz 混合矩、OS 条件、非高斯性、离开对角线的相关函数正则性、纯幂两点函数及完整 Möbius／SCT 共形协变。子列、预设 CFT、仅相似变换或只付有限体积预算均不作为原题完成。

第31批 [RP](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/root-pair-posterior-budget.md) 已把完整实际后验四阶预算写成
\[
 \frac{\mathcal Q_4(t)}J=E_{\Pi_0}\Psi(t),\qquad
 J=\frac{T_0}{6V}.
\]
其中 \(\Pi_0\) 精确保留原组件均值在平方内；它不是先对组件平方再平均的替代权重。旧逐根 \(Q_k\) 的质量矩和 score 抵消，不能直接充当 \(\Pi_0\) 的矩界。

第32批 [SB](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/single-observation-spectral-budget.md)、[端点短稿](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/single-observation-endpoint-corollaries.md)、[EQ](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/equal-pair-variance-payment.md) 已支付特定整个单点、独立乘积或平衡双点实验；这些结果没有给出增长相互作用记录的逐点分解。本批直接处理一般有限观测集合的原 \(\Pi_0\) 初始权重，不限制图度数、树结构或观测点数。

本批只采用以下两份新数学对象及各自的完整非作者独审：

| 对象 | 完整冻结正文 | 完整非作者独审 | 本批贡献 |
|---|---|---|---|
| GM40，245 LF | [初始 Gram 组件质量](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/initial-gram-component-mass.md) | [GM 独审](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/review-initial-gram-component-mass.md) | 原 \(\Pi_0\) 下的一阶质量及矩阵收缩的精确恒等式与一致上界 |
| HM41，386 LF | [Gram 组件二阶矩](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/gram-component-second-moment.md) | [HM 独审](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/review-gram-component-second-moment.md) | 交叉质量矩、同一组件二阶矩、总质量二阶矩；显式采用 CJN 的四阶单调性前提 |

两份主稿作者均为 root 与 complex_strip_author；完整非作者审阅者为 gram_pair_review40，但分别就两份完整对象给出独立的审查结论。HM 作者侧 child 的局部手核未读取最终 main/source，不计完整独审。报告采用与来源复核不增加 GM、HM 或祖先的数学票。

## 2. 保留的模型、非退化分支与原权重

两稿均在有限零场铁磁二体 Ising 模型上证明。保留全部自旋、完整源
\[
 X=\sum_xw_x\sigma_x,\quad w_x\ge0,\qquad
 F_i=E_0X\sigma_i,\quad V=E_0X^2,
\]
和原固定率 \(q_i\ge0\)，假设
\[
 q_iF_i\le w_i.
\]
原 Gaussian-source 应用中的 \(q_i=w_i/\lambda_R\) 仍须按原定义取值；这里没有重新标定 \(q\) 或把完整 \(V\) 换成观察到的源的方差。

加权矩阵仅记在 \(I_{\rm src}=\{i:q_i>0,F_i>0\}\) 上：
\[
 s_i=\sqrt{q_i}\sigma_i,\quad f_i=\sqrt{q_i}F_i>0,\quad
 A_{ij}=E_0s_is_j,\quad \rho=\|A\|_{\rm op}\le1.
\]
证明用 \(Af\le f\) 的显式 Schur 界。零源组件与原源所在组件在每个实场下因子分解，其一源累积量和删图差矩阵行均为零；这只解释为何可以限制加权矩阵指标，未删除实际观测、未改变原实验。无关零源组件上的大 \(q_i\) 不应被计入 \(\rho\)。

保持 RP 的 source-plus-vacuum 两条电流完整并集之根组件 \(C\)、原 \(Q_k\) 和原归一化。记
\[
 \mathsf B_C=\sqrt{D_q}
   (\operatorname{Cov}_0^\Lambda-\operatorname{Cov}_0^{\Lambda\setminus C})
   \sqrt{D_q},\qquad M_C=q(C)=\operatorname{tr}\mathsf B_C,
\]
其中补图自旋在删除点按零延拓。\(\mathsf B_C\) 逐项非负；没有使用删图差半正定序。令
\[
 \mathfrak a_{kij}=-\kappa_{4,0}(X,s_k,s_i,s_j),\quad
 T_0=\|\mathfrak a\|_{\rm HS}^2,\quad
 g_k(C,D)=\langle\mathsf B_C,\mathsf B_D\rangle_{\rm HS}.
\]
原恒等式及原概率为
\[
 \mathfrak a_k=2f_kE_{Q_k}\mathsf B_C,\qquad
 \Pi_0(k,C,D)=\frac{4f_k^2}{T_0}Q_k(C)Q_k(D)g_k(C,D).
\]
若有活动根，则 \(\mathfrak a_{kkk}=2q_k^{3/2}F_k>0\)、\(g_k(C,D)\ge q_k^2>0\)，因此 \(T_0,V>0\) 且该概率有定义。若没有活动根，一源张量在每个实场下均为零，不形成 \(\Pi_0\) 或除以 \(T_0\) 的比值。

## 3. GM：支付原初始权重的一阶质量

GM 从旧 RP8 的同一个实场组件恒等式作两次场导数。令
\[
 X_1=\sum_iq_iF_i\sigma_i,\qquad
 \mathfrak b_{kij}=-\kappa_{4,0}(X_1,s_k,s_i,s_j).
\]
源系数比较及零场负四阶号给出 \(0\le\mathfrak b\le\mathfrak a\)。旧 identity 的精确加权版本为
\[
 2f_kE_{Q_k}[M_C\mathsf B_C+\mathsf B_C^2]
       =(A^{(1)}\mathfrak a+\mathfrak b)_k.
\]
这里 \(A^{(1)}\) 只作用在根指标；不是三条指标各有一个未说明费用。引入非负收缩
\[
 \mathcal K(C,D)=
 \frac{\langle\mathsf B_C^2,\mathsf B_D\rangle_{\rm HS}}{g_k(C,D)}.
\]
完整根求和与原 \(\Pi_0\) 归一化给出
\[
 E_{\Pi_0}[M_C+\mathcal K(C,D)]
  =\frac{\langle\mathfrak a,A^{(1)}\mathfrak a+\mathfrak b\rangle}{T_0}
  \le\rho+1\le2.
\]
交换 \(C,D\) 后相加，
\[
 E_{\Pi_0}[M_C+M_D+\mathcal K(C,D)+\mathcal K(D,C)]\le4.
\]
特别地 \(E_{\Pi_0}(M_C+M_D)\le4\)。这些恒等式使用完整根求和，未声称固定根条件下的同一个界。全程保留均值再平方；没有用 \(E_Q\|\mathsf B_C\|^2\) 替换 \(\|E_Q\mathsf B_C\|^2\)。

## 4. HM：先分清交叉矩与同组件二阶矩

平方上一节的张量恒等式，令 \(U_C=M_C\mathsf B_C+\mathsf B_C^2\)，得到
\[
 \begin{aligned}
 E_{\Pi_0}\!\left[
 M_CM_D+M_C\mathcal K(D,C)+M_D\mathcal K(C,D)
 +\frac{\langle\mathsf B_C^2,\mathsf B_D^2\rangle}{g_k(C,D)}
 \right]
 &=\frac{\|A^{(1)}\mathfrak a+\mathfrak b\|^2}{T_0}\\
 &\le(\rho+1)^2\le4 .
 \end{aligned}
\]
所有项逐项非负，因此交叉矩 \(E_{\Pi_0}M_CM_D\le4\)。该结论本身不推出 \(E_{\Pi_0}M_C^2\)；HM 的后半部为同一组件重复加权另作证明。

新前提是 Camia–Jiang–Newman，[Monotonicity of Ursell functions in the Ising model，arXiv:2207.12247v2，Theorem 1](https://arxiv.org/html/2207.12247v2) 的 \(k=2\) 情形：有限零场铁磁二体模型的 \(-\kappa_4\) 随各耦合不减，允许重复标记。这里没有采用正外场结论、广义自旋扩张或更高阶单调性。

该前提支付删图四阶差
\[
 D_C^{(4)}=-\kappa_{4,0}^{\Lambda}
             +\kappa_{4,0}^{\Lambda\setminus C}\ge0.
\]
若四个标记都在补图，将所有接触 \(C\) 的耦合降到零后使用该定理；若有标记在 \(C\)，补图零延拓累积量为零，使用旧完整模型四阶号。四次同一个被删除的加权自旋有 \(\kappa_4(s_i,s_i,s_i,s_i)=-2q_i^2\)。作者与独审明确不使用论文 Remark 1 中未限定重复标记的“零耦合归零”句子处理此情形。

对同一个原实场 identity，写 \(z_i=h_i/\sqrt{q_i}\)、\(d_C=\sqrt{D_q}\delta^C\)、\(\Delta_z=\sum_\ell\partial_{z_\ell}^2\)。完整的四次场导数展开利用 \(D_C^{(4)}\ge0\)，保留
\[
 \partial_i\partial_j\Delta_z
 [R_C^2(M_C-\|d_C\|^2)](0)
 \ge4M_C^2\mathsf B_C(i,j).
\]
所有被舍去的项均逐项非负，包括六种 \(2+2\) Leibniz 分配，重复物理标记保留其出现次数。

右侧仍为原 \(C(z)r(z)\)，其中 \(C(z)=\operatorname{Cov}_h(s)\)、\(r(z)=\operatorname{Cov}_h(X,s)\)。HM 从 \(s_\ell^2=q_\ell\) 直接证明重复六阶 identity，另引入仅供估计的第二源
\[
 X_2=\sum_iq_i[G(qF)]_i\sigma_i,\qquad
 0\le qG(qF)\le qF\le w.
\]
于是相应负四阶张量满足 \(0\le\mathfrak b_2\le\mathfrak b\le\mathfrak a\)。全部 \(0+4\)、\(4+0\) 和 \(2+2\) 项之和 \(\Gamma\) 有
\[
 \|\Gamma\|_{\rm HS}
 \le(4+8\rho+16\rho^2)\|\mathfrak a\|_{\rm HS}
 \le28\|\mathfrak a\|_{\rm HS}.
\]
每个协方差矩阵作用在张量的一条指标上；没有观察点数或未付协方差迹因子。

对 \(\mathfrak c_{2,k}=2f_kE_{Q_k}[M_C^2\mathsf B_C]\)，上述展开给出 \(\Gamma\ge2\mathfrak c_2\)。原 Gram 配对则恰为
\[
 E_{\Pi_0}M_C^2
  =\frac{\langle\mathfrak a,\mathfrak c_2\rangle}{T_0}
  \le2+4\rho+8\rho^2\le14.
\]
\(D\) 的同组件矩由对称性得到。因此
\[
 \boxed{\quad
 E_{\Pi_0}(M_C+M_D)^2
 \le6+12\rho+18\rho^2\le36 .
 \quad}
\]
HM 已明确给出 \(\|M_C+M_D\|_{L^2(\Pi_0)}\le6\) 与
\(\Pi_0(M_C+M_D\ge L)\le36/L^2\)。本报告只转述完整主稿的这些结论，不新增指数矩、全阶递推或无限体积的矩定理。

## 5. 尚未支付的实际正时间联合核

把 \(p_t\) 记为原实际输出密度，把 \(p^0_{C,t}\) 记为补图信号加删除坐标纯噪声的密度；两者都在同一个 \(\mathbb R^I\) Lebesgue 参考下。原 RP identity 仍是
\[
 \Psi_{k,C,D}(t)=\frac{e^{-t(M_C+M_D)}}{g_k(C,D)}
 \int_{\mathbb R^I}
 \frac{[p^0_{C,t}(y)]^2[p^0_{D,t}(y)]^2}{p_t(y)^3}
 \langle\mathsf H_C(h(t,y)),\mathsf H_D(h(t,y))\rangle_{\rm HS}\,dy,
\]
其中
\[
 \mathsf H_C(h)=\sqrt{D_q}
 (B_{C,h}-2\delta^C(h)(\delta^C(h))^{\mathsf T})\sqrt{D_q}.
\]
保持一个实际输出记录，不能把 \(C,D\) 替换成两个独立后验。积分中的 Hessian／score 收缩可能有符号，初始 \(\Pi_0\) 的正性不使整个核逐点非负。

本批矩界控制的是初始质量随机变量及所列非负矩阵费用，尚未控制联合密度商、初始 \(g_k^{-1}\) 与后验 Hessian 的共同变化。把有界一、二阶质量矩当作指数矩，或直接据此宣布 \(\mathcal Q_4(t)/J\) 在固定正强度范围内一致有界，均不是本批结论。

GM/HM 均为有限场导数论证。它们不依赖强度 \(t=0\) 的收敛 Taylor 级数；与 SB 的全部有限右导数存在而 Taylor 半径为零并不冲突。旧 PM 的初始耗散斜率仍是旧结果，不重新计作本批进展。第31批 ET 的方向范数、完整 HS 范数与原初始能量之间也仍需各自支付。

## 6. 来源、实际发布基线与读取边界

第32批已实际提交为 [632d3f605c360a20b414d7b67dc3151c57e766d4](https://github.com/TheorySwampland/ising-model/commit/632d3f605c360a20b414d7b67dc3151c57e766d4)，实际父提交为63307cc9e30dc2cd49854d19ecb8934f53028236。15个变更文件共1130110 bytes 已从该固定提交完整取回并逐字核对；实际本unit树为545 blobs、6 directories、551 entries。首次候选因 main 前进而在创建提交前放弃，随后一次提交和一次非强制 expected-parent 更新成功；完整实际收据将作为原文进入本批 source。

第33批初查于2026-10-09 08:08:14 UTC 观察到同一 main。13个unit的完整递归树均无截断取得，本unit全部551项与已发布32的清单一致。该 census 仅是目录与并发元数据；并非重新阅读全文证明。前面记录的完整跨unit证明调查仍按其原始范围保留，其他unit的地位平等且本批不修改它们。

root 已完整读取两份主稿、作者 source／freeze 与两份完整独审及其来源记录；GM 的既有完整读取在相同身份下复用，HM 三份作者件在本轮完整新读。root 对新官方 CJN 只采用定义／模型／Theorem 1 的41–70行，未声称独立复核全文组合证明。HM 作者与非作者审阅者的各自较宽定向范围另在原始 source 中保留。旧 PM 的 CJN 注记此前明确未采用该前提，本批不得将新 HM6 伪记成旧 PM 已支付。

数学对象冻结后只能原样复制。六份数学 JSON 原文按独立身份分别留存，不能用新摘要覆盖旧作者或审稿来源。报告、作者冻结清单、完整报告审稿来源、来源索引及实际32收据按无自哈希环顺序绑定。本文相对链接指向最终 canonical 位置；来源表记录实际冻结路径与身份。

本报告及两组采用边界已由非作者 batch32_report_review 完整审查并给出 PASS；第一阶段审稿为 19988 bytes / 130 LF，SHA256 de5c388923ab9bd9d00e1c7aa06cff9be8eb4ab91d70fe9a8e084f3d66335322。最终 source、导航与冻结复制另由同一报告审阅者复核，两阶段属于同一份报告审查，不增加 GM、HM 或祖先的数学票。

本批只更新本unit五份导航并新增两对完整数学正文、报告、报告独审、source和audit，预计8个新增、13个变更，保护540个旧非导航文件。完整清单与远端读回决定最终发布状态。旧后台终止和旧未发布内容恢复仍 UNKNOWN，不从树一致推出会话已终止。

## 7. 接续方向

一般有限观测集合下的原 \(\Pi_0\) 质量一、二阶矩现在有明确界。下一步要直接保留 RP 联合核中的初始配对结构、实际共同输出和有符号抵消，研究这些已付初始矩能参与支付哪些正时间项。更高矩或指数矩若需要，必须另给增长率证明，不能从本批阶数外推。

即使该一般后验相对预算进一步获证，原题的固定非高斯振幅、固定纯幂归一化、全实网格唯一场及完整共形协变仍须沿原量词各自完成。继续围绕这些实际缺口推进；原始问题不因辅助权重的矩估计而更名或降低要求。
