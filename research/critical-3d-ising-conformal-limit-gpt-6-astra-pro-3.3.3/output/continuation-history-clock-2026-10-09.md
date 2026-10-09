# DH/THP/HC 接续：原始源倒数、实际核心与时钟费用

2026-10-09 UTC。Unit：**Ising 3.3.3**。本批采用三个经过完整非作者审查的结果：[DH](../work/reciprocal-source-potentials-and-history-cost.md)、[THP](../work/transverse-feasibility-and-history-obstruction.md)、[HC](../work/core-source-and-clock-history-comparison.md)。原始问题仍 **OPEN**。本报告中的 HC 专指本包的 core-source/clock 比较，来源判断以完整文件身份为准。

本批的具体推进是：在原始标记与两色 NS 查询法则下，构造补偿的源倒数过程，分清局部横向比较的真实障碍，再用可预测时钟把已付源平方费用转为一个完整的带权历史上界。时钟比较已经证明；去掉其剩余有效源因子所需的实际模型估计仍未证明。

## 1. 已完成与尚未完成的边界

| 对象 | 本批已证明并通过完整独审 | 保留的缺口 |
|---|---|---|
| DH | 原 P/Q 下的全局源倒数超鞅、精确初始质量、共同被杀参考、固定查询次数的实际 TV 上界 | 原始历史下的逆源费用及指数补偿成本 |
| THP | SFN 可行横向差异的精确恒等式；固定耦合有限圈图中逐点横向/删除比较失败 | 实际临界三维历史的平均费用；圈图不提供该模型的反例 |
| HC | 实际核心源平方支付、有界可预测时钟的带权 TV 定理、明确无权子扇区及核心剩余费用定位 | 有效因子与时钟支出之比、互补费用、KL secant 和实际有用剥离频率 |

三份主稿和三份完整审稿均按冻结原字节采用；主稿里原有“待独审”是冻结时的历史状态，其后来 PASS 由本报告及[采用审计](../input/history-clock-source-audit.md)说明。不会为了更新状态改写已审证明。

## 2. DH：源倒数必须连同实际补偿和原始质量使用

固定原非负可和源 \(w\)，令 \(X=\sum_xw_x\sigma_x\)、\(V=EX^2\)、\(W_0=\sum_xw_x\)、\(\alpha_w=W_0^2/V\)。P、Q 是原四标记实验中的两种实际前缀律，Q 的四源先验不同于 P 的两个独立配对；\(c=3-2\delta\)，普通协方差损失 \(l\le\delta\)。Q 不是终点成功条件法则，P31 的 proper 测度为 \(N_1=cQ\)。这些定义均不随观察窗口、删域或 core 改变。

写当前全局源相关为 \(v_k\)，加上索引目标对后的源相关为 \(v'_k\)，\(b_0=G_G(x,y)\)。DH 定义真实非桥补偿
\[
C_k=\sum_{\substack{j<k\\e_j\ {\rm nonbridge}}}
\log\frac{1+t}{1+t\gamma_j},
\qquad t=\tanh\beta_c,
\]
并证明
\[
K_k=\frac{e^{-C_k}}{v_k},\qquad
K'_k=\frac{cb_0e^{-C_k}}{v'_k},\qquad
Z_kK'_k=K_k.
\]
前两者分别是原 P/Q 非负超鞅。非桥转换为等式，允许的 odd bridge 会产生真实的 \(t\) killing；不能删掉这一损失后声称终止时质量守恒。精确原先验求和给
\[
E_PK_0=E_QK'_0=\alpha_w.
\]
共同被杀参考的初始标记与第一颜色核可以显式写出，但该参考不是原 P/Q，不能把它的次概率质量界直接当作原历史费用界。

在原 LB 停止之前，第 j 个非桥查询的逆源估计保留 \(M\alpha_w(1+t)^{j-1}\)。与已付 SFN 源平方式结合，固定前 N 次的实际 TV 费用满足
\[
J_N\le
\min\left\{N,\ 
(\delta/c)^{1/3}
\left[M\alpha_w\,\frac{(1+t)^N-1}{t}\right]^{2/3}\right\}.
\]
这是实际法则上的有限历史定理。它没有支付任意长历史：实际三维模型中 DH 同时得到 \(C_k\ge\kappa_*n_{\rm nb}(k)\)，\(\kappa_*>0\)，而原尺度族上 \(\alpha_R\asymp R^3/\lambda_R\)。这两个成本在后续使用中必须保留。[完整 DH 审稿](../work/review-reciprocal-source-potentials-and-history-cost.md)核查了桥、原先验、被杀参考和限序。

## 3. THP：局部横向缺陷不能逐点用删除损失支付

[THP 及其完整审稿](../work/review-transverse-feasibility-and-history-obstruction.md)用两种实际 total-current 可行律重建横向 minor，将横向费用写为删除损失乘一个源与比较框架因子。SFN 的源平方权重可直接支付该项；删除这项权重则需要新输入。逐步更新 canonical core 的比较中心会产生重置项，不能把绝对横向变化量直接望远镜求和。

为校准这个边界，THP 在固定 \(0<t<1\) 的 \(C_{4L}\) 圈图、实际第一次 NS 查询、四个指定真实源位置上给出完全解析的可行例子。其横向费用与删除损失之比随 \(L\) 增大如 \(t^{-2L}\) 发散；查询前 source-to-vacuum 比值仍在固定区间内，末次回答的 likelihood overshoot 保留在费用中。因此一个对所有有限铁磁图一致的逐点比较不能成立。

圈图只有一个真实核心，不抵触 RB 已支付的外部附件路由项。该例子不等于临界立方格上发生这些历史的频率下界，也不否定实际三维平均比较。本批没有以有限图障碍宣告原问题被否定。

## 4. HC：通过真实核心与可预测时钟支付带权历史

HC 保留原 LB/RB 停止 \(\sigma\)：查询前 \(Z_k<M\)、目标协方差比 \(\kappa_k\ge\rho>0\)，末次导致退出的回答仍计入。回答前选择 RB 允许的真实 one-vertex 附件分解，core 的选择独立于索引目标。可选平凡核心；不假设更新后的核心源是鞅。

令 \(s_{B,k}\) 为真实核心投影源相关，写全局源为
\[
v_k=\chi_ks_{B,k},\qquad 0<\chi_k\le1,\qquad
\Xi_k=e^{C_k}\chi_k,\qquad L_*=\frac{3M}{\rho}.
\]
这里 \(\chi\) 保留其他源分量和所有实际附件源因子。将 SFN 应用于核心，并用 RB 已付的实际 source/vacuum 路由比，得到
\[
B_{\rm core}:=E_Q\sum_{k<\sigma,\ {\rm nb}}s_{B,k}^2d_k
\le L_*l/c,\qquad d_k=|q_k-p_k|.
\]
目标依赖的 mask 直到局部非负比较后才求和；RB 的一般非乘积目标矩阵没有被改成独立先验。

HC 的支出引理适用于任意非负超鞅 K：若可预测 \(a_k\ge0\) 逐路径满足 \(\sum a_k\le L\)，则
\[
E\sum a_kK_k\le L\,EK_0.
\]
证明用剩余预算 \(U_k=L-\sum_{j<k}a_j\) 与有限时限的超鞅乘积不等式，再作非负单调极限；不需要有限期望查询次数、一致可积或被杀过程终值质量守恒。

由 DH 的精确关系，
\[
\Xi_kK'_k=\frac1{Z_ks_{B,k}},
\qquad
E_Q\sum\frac{a_kd_k}{\Xi_ks_{B,k}}\le M\alpha_wL.
\]
在真实费用测度上用 Hölder，便有
\[
\boxed{
E_Q\sum_{k<\sigma,\ {\rm nb}}
\left(\frac{a_k}{\Xi_k}\right)^{2/3}d_k
\le (L_*l/c)^{1/3}(M\alpha_wL)^{2/3}.
}
\]
这一步去掉了显式的固定查询次数参数，仍明确保留 \(\Xi/a\)。它是 TV 定理；\(d\le1\) 不能控制 KL 的 entropy secant。

## 5. 已付的真实时钟、未付的有效因子与费用定位

两个可以直接代入的时钟为：

1. 原 prospective Gaussian origin clock：\(a_k=w_R(z_k)\)，总量 \(L=s_{\rm clk}\lambda_R\)，只在保留非桥查询支出。每个正费用查询都有正支出，末次准许回答计入后仍符合预算。
2. P31 AC 已证明的相对协方差时钟：\(a_k=\Delta\kappa_k/\kappa_k\)，总量 \(L=1+\log(1/\rho)\)。末次可能跨过 \(\rho\)，因此 +1 不能去掉。核心局部式 \(s_B^2d\le\Delta\kappa/[\kappa(1+t\gamma)]\) 保证零支出不遗漏正费用。该时钟和 proper-law 转移保留 P31 的原归属。

对确定性 \(A>0\)，定义可预测子扇区 \(\mathcal G_A=\{\Xi_k\le Aa_k\}\)（仍限于原保留非桥项）。以 \(\widetilde a=\Xi1_{\mathcal G_A}\) 支出，总量不超过 \(AL\)，于是
\[
\boxed{
J_{\mathcal G_A}:=E_Q\sum_{\mathcal G_A}d_k
\le(L_*l/c)^{1/3}(M\alpha_wAL)^{2/3}.
}
\]
这是已证明的无权上界，但只对这个明确扇区成立。还需要实际模型定理说明它覆盖所需费用，或支付其互补项。固定 \(M,\rho\) 时，条件 \(\delta_R\alpha_R^2A_R^2L_R^2\to0\) 足以使右侧趋零；Gaussian 时钟留下 \(\delta_RR^6A_R^2\)，协方差时钟留下 \(\delta_R(R^3/\lambda_R)^2A_R^2\)。不能从任意未指定速度的 \(\delta_R\to0\) 推出这些条件。

RB 的实际核心剩余费用在原 H 上有 \(\mathfrak U_{\rm core}\ge\beta_H/2-C_{\rm RB}\delta\)，其中
\[
C_{\rm RB}=L_*t^{-2}+3(M-1)+\frac{3(M-1)}{1-\rho}.
\]
用 \(\mathfrak U_{\rm core}(\mathcal G_A)\le cJ_{\mathcal G_A}\)，HC 因而定位
\[
\mathfrak U_{\rm core}(\mathcal G_A^c)
\ge\beta_H/2-C_{\rm RB}\delta
-c(L_*l/c)^{1/3}(M\alpha_wAL)^{2/3}.
\]
这定位的是原费用，不是互补扇区的概率。P31 CR 的不同 growing-likelihood crossing 相还留下真实核心和共同 long-and-extreme KL 尾部的对数级义务；其 proof/stop/source 与此固定带 TV 陈述不可互换。

HC 最后定义被杀时钟次概率 \(\Omega_a\)，并精确核实
\[
\int\frac{\Xi_kd_k}{a_k}\,d\Omega_a
=\frac1{\alpha_wL}E_Q\sum_{a_k>0}\frac{d_k}{Z_ks_{B,k}}.
\]
右边就是逆核心源费用的另一种权重表达。次概率总质量不超过一，不能支付这个无界被积函数。若核心等于唯一含源分量，\(\chi=1\)，旧指数补偿仍完整出现；实际附件是否经常出现并足够抵消它，仍是待证输入。[完整 HC 审稿](../work/review-core-source-and-clock-history-comparison.md)核查了 HC1–18，包括这一循环边界。

## 6. 限序、独审和并发记录

所有局部式先在真实有限图证明；固定标记与有限揭示前缀后，通过临界自由盒相关极限进入实际三维律。非桥由有限替代路径见证；附件只用有限个实际因子。不存在无限图配分函数归一化假设。随机历史先取有界确定性时限，再用非负极限。每个固定 R 保留原完整可和 Gaussian、原 V 与原标记和；最后才取原 H/SQ/IP-H 中相应尺度极限。SQ 仍是原 \(R=\lfloor n/16\rfloor\) 那一列，不是所有实数尺度或任意缺陷坍缩序列。

| 主稿作者 | 本批完整非作者审稿 | 结果 |
|---|---|---|
| DH：foundation_audit | new_unit_intake | PASS，0 必改 |
| THP：transport_review | foundation_audit | PASS，0 必改 |
| HC：new_unit_intake | root | PASS，0 数学/范围/归属必改 |

六个冻结包共 121 件；六份规范主稿/审稿逐字采用。Root 对 DH、THP 的主稿和完整审稿均实际全文阅读；HC 本次完整审稿新增来源阅读 1,958 LF、保留此前完整阅读 1,690 LF，范围逐项见冻结包。此类采用不重复增加祖先审稿票。P31 的 AC、CR 与完整组合审稿本次实际全文读入，报告和 intake 不冒称为 root 本次全读。

准备时只读固定 main 为 1234c931550c853691e306f335d25ef4360f3d4b、真树 21388647015c1a4a3ca0147616c6c7c677d0d123。它包含同 unit 并发第 100 批 PFT，以及各 peer 新叶。Root 本批完整读取 PFT 报告与采用审计，没有以它们替代主证明审查，也不将 PFT 作为 HC 输入；Gaussian 分支对其主稿和审稿的完整接收另行记录。三份导航基于实际父正文作纯插入，所有其他叶和并发原串完整保留，最终以非强制 expected-parent CAS、完整真树及不可变正文回读核验。

[BP 实际成功回执](../input/history-clock/budget-prior-publication-receipt.json)记录已发生的 375e19dd9031500eeb6a04f8664e849e6321e24d 提交、实际父 59a19812091cadd7a1271cf4684dc5d2b54e2bd5、真树 c37f5f1eab8b18b4e320d541b64aacaa80411f62 和全部 123 完整正文一致。本批回执将在真正提交及回读之后生成，不预填成功。这里不新增 Forum 或其他对外通信；并发旧通信归档只作为既有叶保留。

## 7. 原始目标与后续可检验工作

[完整题面](../input/problem.md)仍要求固定临界零场自由最近邻 Ising 模型、固定非零纯幂归一化、一个固定 \(\Delta_\sigma\in(1/2,1)\)、所有实网格趋零上的唯一随机分布律、全部 Schwartz 混合矩、非高斯性、指定 OS/Euclidean/反射正性/聚类、分离点光滑性与完整允许 Möbius/SCT 协变，或针对这些确切量词的严格否定。本批没有支付这些联合结论。

后续优先核查真实、嵌套、保留目标的核心过程能否减少已剥离外部查询继续累计的补偿，随后直接研究内部核心费用；该后续稿在本报告装配期间已冻结但尚待完整审查，不计入本批定理。Gaussian 分支的 RG/BS 已有独立审稿，新的 Hessian 稿正在按新 PFT 前沿审查，将按其各自证明范围另成自然批。继续判断实际已付的量，而非用参考律、局部有限图或来源公告替代原模型。
