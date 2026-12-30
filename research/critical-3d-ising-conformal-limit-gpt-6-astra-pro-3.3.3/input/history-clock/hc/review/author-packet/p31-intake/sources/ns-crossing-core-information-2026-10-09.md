# P31：相对协方差时钟与首次似然跨越阶段

**Ising 3.3.1。原始三维临界 Ising 非高斯共形标度极限仍未解决，O1–O5 全部开放。** 本批证明一个新的累计成本支付，并构造一个保留对数信息义务的原 NS 观察阶段。该阶段内的实际源似然和普通两点相关都有明确控制，附件源权重的放大成本可以支付；核心区域的累计信息和特定查询尾项仍待控制。

## 发布状态

<!-- P31_PUBLICATION_START -->
完整数学稿和独立非作者审稿已完成，当前内容待发布。实际提交和逐文件回读在发生后记录。
<!-- P31_PUBLICATION_END -->

## 1. 原目标及本批的准确位置

原始题面要求固定三维临界最近邻模型，用同一个固定纯幂和正幅度得到沿全部实数细网格的唯一实温和场及所有 Schwartz 混合矩，并同时证明非高斯性、完整 OS 与聚类、光滑分离点相关函数和包含特殊共形变换的完整协变。[研究计划](../../../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro/input/research-plan.json)继续将这些分别记为 O1–O5。本批只推进 O3 的原 NS 信息路线；既有归一化切向场、条件推论及必要指数限制仍不足以完成该联合命题。

P30 的[内容 ddeaa1d](https://github.com/TheorySwampland/ising-model/commit/ddeaa1d4e58e4f43676a6be3272ab8557f7742b1)与[回执 64e28ba](https://github.com/TheorySwampland/ising-model/commit/64e28baf0c56d2c56039a506192f3edc57d2a3a2)均已发布并逐文件回读。本批初始只读 main 恰为该回执，tree 为 `ab87f253e52ea94f8c899535559aa4026790f30c`，本 unit tree 为 `c4aa591d78cbbd04f7ba710b492605501f275ee1`；全部 1,242 个本 unit 文件完全匹配，没有预设任何未发布旧会话成果。

[十三 unit 地图](../../../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/continuation-frontier-p26-2026-10-08.md)和 [P30 有界更新导航](../../../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro/input/peer-audits/p30-bounded-peer-intake.md.txt)继续提供平等地位的成果与缺口判断。本批只新增两份直接相关 peer 全文的精确采用：固定 `866213b` 的似然屏障 LB，以及固定 `a001459` 的附件放大 RB。各自有限机制被完整阅读、重构并保留署名；未重读的祖先和下界定理没有随引用自动采用。其他 unit 始终只读。

## 2. AC：用真正的源测度支付相对协方差下降

[AC 完整证明](../../../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/ns-retained-amplification-clock.md)保留原 Gaussian 源和目标律、原查询规则及既有的任意合法停止观察 \(\sigma\le T\)。定义
\[
R_{1,k}=\frac{r_{1,k}}{G_0(x,y)},\qquad
\kappa_k=\frac{G_{H_k}(x,y)}{G_0(x,y)},\qquad
\Delta\kappa_k=\kappa_k-\kappa_{k+1}.
\]
\(H_k\) 是此前真实查询删边后的图；\(\kappa_0=1\)，且沿每条记录不增加。IH与 [KS](../../../../../../minimum-lift-source-budget/review/preparation/source-copies/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/killed-source-critical-passage.md)给出真正的第一色有限测度 \(N_1\)，其总质量 \(c=3-2\delta\)，前缀密度正是 \(R_{1,k}\)。所以对非负、查询前已知的量 \(a_k\)，有
\[
E_P\sum_{k<\sigma}R_{1,k}a_k
=\int\sum_{k<\sigma}a_k\,dN_1.
\]

固定 \(0<\rho<1\)，每条路径都满足
\[
\sum_{k<\sigma}\mathbf1_{\{\kappa_k\ge\rho\}}
\frac{\Delta\kappa_k}{\kappa_k}
\le 1+\log(1/\rho).
\]
尚未跌破 \(\rho\) 的各步由对数望远镜和支付；唯一可能跨过阈值的最后一步贡献至多一。因此
\[
\boxed{E_P\sum_{k<\sigma}\mathbf1_{\{\kappa_k\ge\rho\}}
R_{1,k}\frac{\Delta\kappa_k}{\kappa_k}
\le c[1+\log(1/\rho)].}
\]
这个界不要求第一色似然有统一上限，也不要求有限平均查询次数。它是原模型中一个已经有限的累计量。

对实际单顶点附件分解，源目标因子 \(\mathcal R_{xy}\) 与普通目标因子 \(v_{xy}\) 不同。已完整阅读并重构的 [RB](../../../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro/input/peer-audits/p31-peer334-retained-articulation-source.md.txt)给出
\[
1\le\frac{\mathcal R_{xy}}{v_{xy}}
\le\frac{R_{1,k}}{\kappa_k}.
\]
AC 将该式与上面的源测度时钟组合，支付附件放大造成的实际变分余差；进一步按局部 min/正部将实际 KL 精确分为三个非负部分，得到在真实绕行长度至多 \(D\) 时
\[
\boxed{\mathcal C_{\rm branch}(D,\rho)
\le2D\log(1/t)\,c t^{-2}[1+\log(1/\rho)],
\qquad t=\tanh\beta_c.}
\]
这里的分支成本是实际 KL 的一个非负分配项。固定 \(\rho\) 并取 \(D=o(J_R)\)、\(J_R=\log(1/\delta_R)\)，它是次对数成本。剩余核心项、\(\kappa<\rho\) 区域和更长绕行尚未支付；AC 没有改变原成功事件，也没有证明丢弃这些区域会保留成功质量。

## 3. CR：另造一个可观察的首次跨越响应

[CR 完整证明](../../../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/ns-likelihood-crossing-information.md)构造新的停止观察 \(\nu\le T\)，并重新证明其信息下界。P29 的 MC 停止时刻及 P30 文件均未修改。

先固定 \(\Lambda>1\)、\(0<\rho<1\)。每到一个原记录前缀，按以下次序处理：

1. 若第一色似然 \(R_{1,k}>\Lambda\)，以“跨越”旗标 \(C\) 停止；允许初始命中或恰在原终点 \(T\) 命中。
2. 若已到 \(T\)，按原终止类型停止。
3. 否则查询边已经确定。如果删除该边后的普通相关比将满足 \(\kappa_{k+1}<\rho\)，在答案前以保护旗标 \(B\) 停止。
4. 其余情形读取原来的两色答案，保留它，进入下一前缀。

删除哪条边在答案前就已确定，因此保护规则可预测。真正造成首次似然越界的最后一个答案完整保留。所有被观察的查询都满足
\[
\boxed{R_{1,k}\le\Lambda,\qquad
\kappa_k\ge\rho,\qquad\kappa_{k+1}\ge\rho.}
\]
跨越后的终止似然仍可能任意大；证明没有给它一个错误的上界。

## 4. 支付整个保护分支，并保留正跨越质量

原 SP 损失恒等式给 \(E_P(1-\kappa_\tau)=l\le\delta\)。发生保护旗标意味着在原来已有的完整继续记录中，普通相关最终低于 \(\rho\)。因此
\[
P(B)\le\frac{l}{1-\rho}.
\]
保护时刻尚未越过第一色阈值；真正的停止密度遂给
\[
\boxed{N_1^\nu(B)\le\frac{\Lambda l}{1-\rho}.}
\]
这是整个被保护规则截去的第一色源质量，无须观察它未来是否成功。

原分离事件为 \(E\)，其第一色质量 \(m=2-2\delta+l\)，原概率至多 \(\delta\)。在没有遇到跨越或保护旗标的原成功记录上，终止密度至多 \(\Lambda\)，所以这一部分源质量至多 \(\Lambda\delta\)。新跨越质量 \(n=N_1^\nu(C)\) 满足
\[
\boxed{n\ge2-2\delta-\Lambda\delta
\left(1+\frac1{1-\rho}\right).}
\]
固定 \(0<\theta<1\)，令 \(\Lambda_R=\delta_R^{-\theta}\)，则 \(n\ge2-o(1)\)。原本有固定正响应质量的初始四标记区域也有对应的保留质量界。

新响应是可观察的 \(C\)，其中可以包含未来不分离的记录。质量比较借用了已构成的完整 \(E\) 测度，却没有将未来 \(E\) 信息泄露给新停止观察。固定上界下保留旧 \(E\) 只能有 \(O(\Lambda\delta)\) 质量；本构造重新选择响应并重新证明信息下界。

## 5. 初始源密度与新的对数信息下界

设 \(g\) 为原成功响应的四标记密度，\(\xi=d\Gamma/dP_U\) 为整个第一色有限测度的初始密度。[UF](../../../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/ns-normal-completion-information-budget.md)的正常完成分支在原律下有密度至多一，故精确地
\[
\boxed{\xi=mg+f,\qquad0\le f\le1.}
\]
在 [IP](../../../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/ns-conditional-prefix-information.md) 的**同一明确 H 假设族**上，原有每个 \(1<p<2\) 的 \(g\) 矩界给 \(\|\xi\|_p\le2L_p+1\)。这是初始密度的界，没有推成晚时或越界后密度的矩界。

将 \(N_1^\nu|_C\) 归一化得到新跨越响应，其初始密度至多 \(\xi/n\)，所以初始相对熵一致有界。另一方面，在跨越事件上停止密度大于 \(\Lambda\)，给
\[
P(C)\le n/\Lambda.
\]
支持在该可观察事件上的响应，其联合相对熵至少 \(\log(\Lambda/n)\)。减去已经有限的初始熵，得到新的条件历史下界 \(I^C\ge\log\Lambda-O(1)\)。

CR 对这个新停止观察完整重建原 Bernoulli 熵链。分解跨越与非跨越时，新失败包含主动保护分支；证明仅用其非负熵，未调用 UF 正常完成的失败熵上界。最终的实际原权重成本满足
\[
\boxed{\mathcal C_A^{\nu_R}
\ge\theta n_A\log(1/\delta_R)-O(1).}
\]
这里 \(A\) 是任何原响应质量固定为正的初始区域。下界只在上述 H 族上使用；固定尺度的源质量和局部上界不需要 H 前提。整个论证没有把旧 KL 尾判为小量。

## 6. 在该阶段支付普通部分和附件放大

CR 将 AC 的实际三项分配明确推广到 [TK](../../../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/ns-transverse-query-information.md) 的共同系数
\[
\alpha_k=\min\{2\ell_{e_k}\log(1/t),C(p_k)\}.
\]
真实查询图与其单顶点附件分解后的核心有相同的原奇偶核 \(p_k\)，也有相同的实际替代路径长度，故可使用同一个 \(\alpha_k\)。逐项恒等式为
\[
I_H=C_H^\alpha+\mathcal R_{xy}L_B^\alpha+D_H^\alpha,
\quad C_H^\alpha,\ L_B^\alpha,\ D_H^\alpha\ge0.
\]
核心源权重 \(\mathcal R_{xy}\) 和目标依赖的历史限制都保留。原目标点求和后，在 \(k<\nu\)、\(\alpha_k\le K\) 上
\[
\mathcal C_{\rm del}\le Kt^{-2}l,
\qquad
\mathcal C_{\rm branch}\le Kt^{-2}(\Lambda/\rho-1)l.
\]
取
\[
\Lambda_R=\delta_R^{-\theta},\qquad
K_R=\delta_R^{-(1-\theta)}
\]
便有一个不随尺度增长的真实累计支付：
\[
\boxed{\mathcal C_{\rm del}+\mathcal C_{\rm branch}
\le t^{-2}/\rho.}
\]
这里没有额外的 \(c\) 因子：这条较强的上界直接使用原 \(P\) 下的删边损失和已经制造出的 \(R_1/\kappa\le\Lambda/\rho\) 区域；AC 无第一色上限的时钟估计是另一条具有不同范围和速率的结论。

## 7. 剩余的确切原模型估计

将超出 \(K_R\) 的查询保留为完整实际成本，CR 给出四个非负部分的精确分解。前两项已付，因而同一 H 族上
\[
\boxed{
\mathcal C_{A,\rm core}^{\nu_R,\le K_R}
+\mathcal C_{A,\rm tail}^{\nu_R,>K_R}
\ge\theta n_A\log(1/\delta_R)-O(1).
}
\]
这时核心成本发生在实际 \(R_{1,k}\le\delta_R^{-\theta}\)、\(\kappa_k\ge\rho\) 的观察阶段。低协方差或高查询前似然没有作为未计入的第五项藏在等式中；其处理依靠前面的保护质量支付和新的跨越响应。终止越界答案仍被计入。

尾项中的每个查询还须同时满足
\[
\ell_{e_k}>\frac{K_R}{2\log(1/t)},\qquad
\min(p_k,1-p_k)<e^{-K_R/2}.
\]
两条件的交集仍没有成本上界。核心项则保留实际源、实际核心图、附件源权重和目标依赖的矩阵；没有用普通协方差势的局部上界替代其时间平均。

例如固定 \(\theta=\rho=1/2\)，则 \(\Lambda_R=K_R=\delta_R^{-1/2}\)，跨越质量至少 \(2-2\delta_R-3\sqrt{\delta_R}\)，两项已付成本合计至多 \(2t^{-2}\)。剩余核心加尾项仍须承担 \(\tfrac12 n_A\log(1/\delta_R)-O(1)\)。取得与这个必要增长相反的原模型平均上界，才会排除该明确 H 族上的高斯化；本批尚未取得它。

核心可以等于整个查询分量，当前没有保证存在有用的非平凡附件删除。第一色响应上限不等于局部源分母下界，也不控制查询次数。原始纯幂、全尺度完整场与矩、OS 合取及特殊共形协变仍分别开放。不同挑战者仍是固定 \(L\)、原无条件平面参考 \(q\) 下的加权细分箱 KL，包含溢出箱；其 [CB](../../../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/plane-count-coarse-entropy.md)、[SM](../../../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/plane-count-source-move-audit.md)、[RP](../../../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/plane-count-reflection-gluing-audit.md) 边界未变。

## 8. 审稿、来源和限序

[完整独立审稿](../../../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/review-p31-amplification-and-crossing.md)与[机器身份记录](../../../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro/input/peer-audits/p31-proof-review.json)绑定 AC 和 CR 的完整最终稿。AC 由 p26_native 推导；CR 由 root 推导，native 的后续检查属于作者侧核查。p26_review 未贡献这些新定理或扩展，分别重构了全部证明。CR 审稿期间仅将二元非跨越失败熵的记号改为 `fail`，以免与原终止旗标同名；数学内容未变。

[AC 来源](../../../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro/input/sources/ns-retained-amplification-clock.json)、[CR 来源](../../../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro/input/sources/ns-likelihood-crossing-information.json)和[本批总记录](../../../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro/input/sources/p31-crossing-core-information.json)列出精确来源与限序。peer [LB 全文](../../../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro/input/peer-audits/p31-peer334-likelihood-band-source.md.txt)的首次屏障和保留 overshoot、RB 的普通/源附件权重区别及其区域内删边支付都保留原作者署名。新证明重新建立 prospective guard 和 KL 下界，未把 peer 的 TV 下界跨概率、跨停止规则搬用。

[本批有界 source intake](../../../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro/input/peer-audits/p31-batch25-source-intake.md.txt)与[范围记录](../../../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro/input/peer-audits/p31-batch25-source-intake.json)区分完整新读和未采用的祖先。GS 局部上界虽由作者及审稿者完整阅读，未提供本批所需核心平均支付；未采用新的 DSS 或未审完整祖先的幅度定理。root 完整读取了 AC、CR、LB、RB 和总审稿，不把他人的源码阅读范围说成自己的。

临界通过始终先固定原物理标记、有限已揭示前缀和实际有限附件集合，再取自由外盒极限。停止旗标在已经构成的真实临界律上定义；随后进行完整固定实数 \(R\) 的 Gaussian 与查询非负求和，最后才选择尺度阈值并使用 H 族。没有假设有限平均寿命、统一源分母或阈值指示函数在弱极限中稳定。无需数值、枚举或模拟程序；装配检查与数学独立审稿分别记录。

<!-- P31_VALIDATION_START -->
实际装配检查已通过：1,255 个本 unit 文件、110 条当前研究记录、227 项声明、64 项来源；检查了 733 条来源路径与其中 728 个 blob pin、2,950 条本地 Markdown 链接、490 份 Markdown 文件、628 条声明依赖边和 810 处路径引用。13 个负控制以及 10 组、46 件既有恢复材料的身份检查均通过。检查器未修改；这些结果负责文件、依赖和冻结字节的一致性，不替代上面的完整独立数学审稿。
<!-- P31_VALIDATION_END -->
