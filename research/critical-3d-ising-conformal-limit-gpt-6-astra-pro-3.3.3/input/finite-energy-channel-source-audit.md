# 第55批：原 Gaussian／erasure 能量夹逼与大强度尾等价

日期：2026-10-08 UTC。Unit **Ising 3.3.3**。本批接续[第54批](https://github.com/TheorySwampland/ising-model/commit/8f224bdb474b61cb67d1ef64da091dfe60484c4c)，其完整树653a2d728a42488e627ffbb90365983d1ce3835d有3756项。准备时最新远端main为776efecaab913a37712fe218a3aef00c39abf666，比第54批新增3.3.2的第43批及回执，共13条peer路径，本unit无变化。发布采用当时最新父树并逐项保留peer；此处仅记准备时已核实的快照。

## 冻结对象与独立审稿

| 对象 | Bytes / LF | SHA-256 | Git blob |
| --- | ---: | --- | --- |
| CS作者全文 | 15032 / 218 | 69a2521b3e1810cc30c49fc9dc98446e8e4a0a737f882be84daa4029f7b754a7 | 5395307bc118a258c21fda145e1f36de8c2d6ad9 |
| CS完整非作者审稿 | 32684 / 344 | c6331b40c22e8018aed04fe78aa1894b9b3dbae7a26c18611fe19182b56ad0cd | c979d487196cdb2a045bf8e795f7b9eb627c450d |
| HG发布文本双向绑定 | 2932 / 54 | 599f5f495eee25031df50248a59a0f842a45dce179d577b0a2c792f984122c0a | 7bd3453ccd42251a88d8b16b4b2e64c71d681b92 |

[作者](../work/finite-energy-channel-sandwich.md)为retained_profile_continuation。[完整独审](../work/review-finite-energy-channel-sandwich.md)由review_native_initial_cost在未参与CS推导、预检或编辑的条件下完成，冻结于2026-10-08T06:36:44.148221+00:00，结论PASS，无必修数学修改。Root冻结前重算过单点比较，并提出CS17的FKG到有限谱包络组合；这些是作者侧数学贡献，不能计作独立审稿。

Root全文读取218-LF作者、344-LF审稿、111-LF作者账本、245-LF审稿账本、全部冻结及54-LF双向绑定，逐式重构CS1–CS17。采用只插入历史阶段／角色说明banner，原数学正文零修改；原文及可逆对应见[冻结全文](finite-energy-channel-intake/frozen-manuscripts.json)。历史“待审”“尚未发布”等句子不重写成当前状态。[HG绑定](finite-energy-channel-intake/hg-publication-binding.json)中的sources路径属于原审稿目录；精确原对象和发布对象的身份仍分别保存，并不声称这些相对缓存路径全部部署在本input目录。

## 实际有限背景中的两侧比较

原有限零场pair-ferromagnet在每个观察点满足\(\sum_jJ_{ij}\le J_*\)，令\(\nu=\operatorname{sech}^2J_*>0\)。共同辅助\(C\)独立于spins，初始hard集\(K(C)\)、新增观察集\(I(C)\)和参数由它决定；\(O=(C,\sigma_K)\)，最终hard记录为\(\mathsf H=(C,\sigma_{K\cup I})\)。目标\(F=F(\sigma,C)\in L^2\)不依赖新增noises或flags。

每步hybrid的背景排除本点channel。若本点未被初始pin，则
\[
m_i=E[\sigma_i\mid A]
=E[\tanh(\sum_jJ_{ij}\sigma_j)\mid A],
\qquad v_i=1-m_i^2\ge\nu .
\]
其他站点的Gaussian fields再大，也不改变给定其他spins后的这条本点specification。已pin分支两种增量均零，不除零方差。不允许额外含本点的非局部spin事件、未有界本点field或spin-dependent选点混入共同记录。

保持每个真实背景中的目标半差\(a_i\)，两种增量为\(a_i^2M(s_i,m_i)\)与\(a_i^2\pi_iv_i\)，且\(a_i^2v_i\le\operatorname{Var}(F\mid A)\)保证可积。标量线性trial与精确biased-BPSK积分给
\[
\frac{\nu s}{1+\nu s}
\le\frac{M(s,m)}{1-m^2}
\le1-k(s),\qquad
k(s)=e^{-s/2}E\operatorname{sech}(\sqrt{s}N).
\]
对同一个\(a_i^2v_i\)乘上两侧、平均真实背景并逐坐标替换，得到
\[
\boxed{
\mathcal P(O,\mathsf E_{\pi^-};F)
\le\mathcal P(O,\mathsf G_s;F)
\le\mathcal P(O,\mathsf E_{\pi^+};F),\quad
\pi^-=\frac{\nu s}{1+\nu s},\quad\pi^+=1-k(s).
}
\]
没有拆开相关随机因子，没有DSS包络误差，也不需要Binder消失。结论是平方预测能量比较，不是Blackwell等价、输出TV或相同强度下的三次归一化差。

## 先尺度、后大强度的同一个缺口

保持原rational erasure概率\(\pi_i(\alpha)=\alpha q_i/(1+\alpha q_i)\)，Gaussian precision为\(\alpha q_i\)，且两家使用同一\(\mathsf H\)。令\(\Delta_\bullet(\alpha)=\mathcal P(\mathsf H;F)-\mathcal P(O,\mathsf\bullet_\alpha;F)\)。当\(\alpha q_*\le1/2\)时
\[
\Delta_E(2\alpha)\le\Delta_G(\alpha)\le\Delta_E(\nu\alpha);
\]
右侧比较不受小precision限制。各家gap对强度递减，所以\(\sup_{\alpha\ge M}\Delta_\bullet(\alpha)=\Delta_\bullet(M)\)。

若确定上界\(q_{R,*}\to0\)、同一\(\nu>0\)且\(\sup_R\operatorname{Var}F_R<\infty\)，先固定\(M\)使用上式，再取尺度limsup，最后增大\(M\)，严格得到
\[
\boxed{
\lim_{M\to\infty}\limsup_R\sup_{\alpha\ge M}\Delta_G(\alpha;F_R)
=
\lim_{M\to\infty}\limsup_R\sup_{\alpha\ge M}\Delta_E(\alpha;F_R).
}
\]
没有要求小precision条件对所有\(\alpha\ge M\)同时成立，也没有交换固定尺度无限强度与尺度极限。共同值可能正；**本批没有证明hard恢复**。

固定R先取真正free外体积极限：有限spin原子与同一channel核给joint TV，bounded目标的投影能量用有界变分式传递。进入原无限态后再扩展L²目标、增加共同hard pins、穷尽全部新增coordinates；预先耦合一次的flags/noises与递增sigma-fields给L²极限。完整noise不需属于ℓ²，所有absence flags保留。

实际最近邻临界取\(\nu=\operatorname{sech}^2(6\beta_c)\)。同一SQ、原Gaussian源和bulk\(\lambda_R\)下，\(q_{R,i}=w_i r_R(i)/\lambda_R\)、\(0\le r_R\le L\)给\(q_*\le L/\lambda_R\to0\)。观察集可以是完整无限strip，目标可全部在其外，无边界profile正下界要求。对有限维one-Lipschitz smear目标，原非负covariance与独立副本给统一方差界。既不需要\(\delta_R\to0\)，也不创造这样的子列。

原RP retained规则的阈值仍为1/2，原定理仍要求erasure强度\(\gamma L\le1/4\)及其全部profile／target／同SQ Binder-smallness前提。这里\(\gamma=\nu\alpha\)只能在相应有限范围引用RP；不能把完整erasure的大强度尾替换成retained实验。

## 单独的有限谱包络

无共同初始pins的原有限图中，对外部正目标\(Z\)，设\(h=E[Z\mid\sigma_I]\)。HG的归一化DSS界给正系数\(c_i\)，使\(\ell=\sum_{i\in I}c_i\sigma_i\)满足\(h,\ell-h\)均递增。后验FKG给
\[
\operatorname{Var}(h\mid Y)\le\operatorname{Var}(\ell\mid Y).
\]
配合同支持的BL正包络，再仅对内部线性变量\(\ell\)选最佳线性trial，得到
\[
\Delta_s(F)\le
c^\mathsf T
[G_I-G_IS^{1/2}(I+S^{1/2}G_IS^{1/2})^{-1}S^{1/2}G_I]c .
\]
这是实际Ising的trial风险，未假定spin为Gaussian；无需定义\(G_I^{-1}\)。所有I内coordinates保留，包括边界之外的内部观察点。原矩阵式允许零precision；\(Q^{-1/2}\)的谱简化另要求\(Q>0\)，逆强度界要求\(\alpha>0\)。

有限谱式可能保留被\(\sum c_i^2/q_i\)丢失的信息，但尚无统一谱预算。整个无限strip要先证明\(\ell\)的L²定义才可传递。HG整面\(K=\infty\)保留完整平直面、正耦合、正外部系数及有界正profile等原条件；它不反驳真实恢复。

## 来源深度与未完成目标

审稿人本次全读HG192 LF、EG321 LF、SQ245 LF；HG旧完整独审与RP558-LF旧完整阅读保留，分别准确注明此次92–178和1–160复读。NI/WF只作作者列明的背景并核对身份，不作为CS1–CS17的证明前提。Root保留第53批HG作者／独审完整阅读，CS中的二值与极限步骤已逐式重算；不把审稿人的本次EG／SQ全读声明自动改为root新全读。

DSS仅用于CS16–CS17的原归一化signed-field／pin界。Root在第53批直接核对了该primary的定理适用范围；本次独审再次打开[arXiv:2107.09243v3](https://arxiv.org/html/2107.09243v3)，实际使用48–81、89–109范围，明确高温mixing推论不用于临界点。均未冒称重新完整审核全部归纳证明。CS1–CS13不依赖该primary、Gibbs谱隙或高阶Ursell符号。

第43批peer新文件在本批仅通过main/compare识别与保留，尚不把另一调查者的接入结论当作CS前提。Laplace质量分位和条件current命中等正在研究的候选也不并入本批结论。原hard恢复共同尾、native恢复、实际current平均二阶预算、正Binder幅度、固定纯幂全场／全部Schwartz矩、唯一性、完整Möbius/SCT与OS合取仍未完成。**原始问题尚未解决。**
