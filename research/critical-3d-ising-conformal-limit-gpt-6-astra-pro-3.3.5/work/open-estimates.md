# 接续所需的具体估计与原题缺口

更新：2026-10-09，第三十七批；各历史段保留其当时假设。完整目标仍是 [原题](../input/problem.md)。本文件记录可以继续攻击的命题及其逻辑位置；没有把这些命题写成已经得到的 Ising 性质。

## 第三十七批：已付移动 Hessian 的绝对积分，仍需原初始能量相对界

[NH](nonisolated-root-hessian-payment.md)／[独审](review-nonisolated-root-hessian-payment.md)与[AO](actual-source-order-obstruction.md)／[独审](review-actual-source-order-obstruction.md)按冻结原文采用；详见[报告](../output/batch-37.md)、[报告审查](review-batch-37.md)、[source](../input/batch37-source.json)及[绑定审计](../input/batch37-source-binding-audit.json)。

原非孤立均值后平方的 Hessian 积分现可用 \(F_k^2p_k^2\) 支付；完整四阶积分以原 \(V\) 归一化后不超过 \(4T+4T^{3/2}+4T^2\)。对 PM 的指定移动源，端点适配加平方凸性给出维数无关的绝对预算，小时间上界趋于 \(4\)。这些固定真实尺度的结论保留原全源、速率、实际记录及根均值。

下一步须把正时间完整预算控制为原 \(T_0=6VJ_3\) 的倍数，不能以 \(\sum qF^2\le V\) 代替这个缺口，也不能据绝对积分消去 CV 的加性 \(2t\)。AO 已否定原适配下无条件全时间源序，但截短源未单独适配、时间趋大；它不排除规定小时间中的另一带假设命题。后续发展50未由本批采用。原题的固定指数、全网格及全部矩极限、OS、非高斯正幅度和特殊共形协变继续按原量词要求。

## 第三十六批：已付条件漂移与得分积分，下一步需原四阶相对支付

[MS](nonisolated-root-score-payment.md)／[独审](review-nonisolated-root-score-payment.md)与[RM](root-mass-relative-propagation.md)／[独审](review-root-mass-relative-propagation.md)按冻结原文采用；详见[报告](../output/batch-36.md)、[报告审查](review-batch-36.md)、[source](../input/batch36-source.json)及[绑定审计](../input/batch36-source-binding-audit.json)。

原非孤立根质量的非负耗散、条件传播与正确方向的删根 \(\chi^2\) 费用已经付清。原实际观察下，保留单点补偿的三阶得分以完整 \(V\) 归一化后，其时间积分不超过 \(\min\{1-e^{-2T},4T^2\}\)。固定每个实尺度后的可数记录传递已证明；没有以 countable SDE 或尺度一致 TV 速度代替所需论证。

接下来要支付同一原流均值再次求导产生的 Hessian，或证明原预测残差的相对近似；必须保留同一源、实际共同输出、原概率权重、均值内平方与原初始四阶能量分母。当前 \(T^2\) 界不能直接降阶 CV 的不同加性余项，不能删除 singleton 补偿，也不自动推广到任意 marks。后续开发48未在本批采纳。固定指数、全实网格极限、全部矩、OS 条件、非高斯正幅度与完整 Möbius 协变均按原量词保留。

## 第三十五批：已付泡图平方与指定标记，仍需完整移动核

[GL](gram-likelihood-forest-payment.md)／[独审](review-gram-likelihood-forest-payment.md)与[RV](root-variance-bubble-square.md)／[独审](review-root-variance-bubble-square.md)按冻结原文采用；详见[报告](../output/batch-35.md)、[报告审查](review-batch-35.md)、[source](../input/batch35-source.json)及[绑定审计](../input/batch35-source-binding-audit.json)。

原初始能量现有 \(B_R^2\) 下界，允许 \(t_R\lambda_R^2/B_R^2\to0\) 的相对三次窗口；旧 Hardy 对数输入给出 \(t_RR^3/\log(2+R)\to0\) 的充分选择。这仍允许归一化初始能量趋零，也仍要求观察强度趋零。不能据此取得原尺度固定正强度的恢复或非高斯正幅度。

有限森林上的非负递增组件支配已支付原初始 Gram 似然和所述加权费用；一般有限图上的指定非孤立根标记亦有全实场上界和初始矩阵支付。一般有环图的矩阵标记漂移、带共同密度比的完整移动 Hessian 和全根四阶平方均值仍须一起控制。后续开发46尚未采用；原题要求的固定 \(\Delta\)、全实网格序列、全部矩、OS 条件、非高斯性与全 Möbius 协变均按原量词保留。

## 第三十四批：概率权重、删图影响与实际核必须共同处理

[DC](gram-deletion-covariance-fee.md)／[独审](review-gram-deletion-covariance-fee.md)与[KH](mass-truncation-kernel-obstruction.md)／[独审](review-mass-truncation-kernel-obstruction.md)按冻结原文采用；详见[报告](../output/batch-34.md)、[报告审查](review-batch-34.md)、[source](../input/batch34-source.json)及[绑定审计](../input/batch34-source-binding-audit.json)。

DC 的初始联合费用控制质量平方和删图协方差差 \(\tau_C+\tau_D\)，但尚不给正时间或指数矩控制。KH 排除在整个有限适配类中仅按 \(M_C+M_D\le L\) 取原单个核的一致有限上界：固定正时间下存在有支持、质量趋零的大核；该指定项的原概率加权贡献仍可趋零。不能由此推断原截断或完整均值发散。

接下来的明确对象仍是 RP5 的同一实际输出积分，必须同时保留 \(Q_k(C)Q_k(D)\)、初始 Gram 权重、带符号的移动 Hessian 内积和完整根求和。初始 \(\tau\) 费用能否进入这一联合控制仍待证明；森林候选和其他 unit 的后续新稿未被本批采用。原三维非高斯共形全标度极限继续 OPEN。

## 第三十三批：初始 Gram 二阶矩之后的实际联合核

[GM](initial-gram-component-mass.md)／[独审](review-initial-gram-component-mass.md)和[HM](gram-component-second-moment.md)／[独审](review-gram-component-second-moment.md)已按冻结原文采用；量词、来源和归属见[报告](../output/batch-33.md)、[source](../input/batch33-source.json)、[报告独审](review-batch-33.md)及[绑定审计](../input/batch33-source-binding-audit.json)。

1. **从初始质量矩到实际核。** 原 \(\Pi_0\) 下已经有 \(E(M_C+M_D)^2\le36\) 及相应尾界。需要继续支付 RP5 中同一个实际输出上的联合似然、完整后验 Hessian 与原 Gram 分母；初始二阶矩本身不构成正时间核上界。
2. **保留全根、原平方与完整记录。** GM 的配对在完整根求和后成立，不能降回固定根 Jensen 替代。HM 明确区分 \(E(M_CM_D)\) 与 \(E(M_C^2)\)，交叉矩上界不能充作同组件平方。完整 \(X,V,q,Q_k,\Pi_0\) 与所有实际输出继续固定。
3. **控制的阶数和适用域。** 本批只得到有限模型、零场初始 Gram 概率的二阶控制，没有指数矩、全阶控制或无限体积组件律。CJN 四阶耦合单调性用于零场删图差，不能直接搬到 Gaussian 后验的混号实场。
4. **与已知特殊记录结果衔接。** 第32批单点谱和全源平衡双点预算保留其“整个观测集恰为指定单点／双点”的条件；第31批 PM／RP 一般接口仍待实际平均支付。新初始矩没有取消这些量词。

固定正非高斯幅度、唯一全网格场、固定纯幂指数、全部混合矩与完整 Möbius/SCT 协变仍须逐项证明。预算路线的局部推进没有代替原题的任何一项。

## 第三十二批：保留完整记录，推进初始能量加权接口

[SB](single-observation-spectral-budget.md)／[独审](review-single-observation-spectral-budget.md)、[端点](single-observation-endpoint-corollaries.md)／[独审](review-single-observation-endpoint-corollaries.md)、[EQ](equal-pair-variance-payment.md)／[独审](review-equal-pair-variance-payment.md)已有完整原样采用。来源与量词见[报告](../output/batch-32.md)、[source](../input/batch32-source.json)、[报告独审](review-batch-32.md)和[绑定审计](../input/batch32-source-binding-audit.json)。

1. **增长记录相对预算。** 单点正谱和等率平衡双点的完整预算均已付，但它们要求整个实际观测集恰为指定单点／双点。背景坐标也被观测时，不可把相同公式逐点、逐对求和。需在原完整 \(X,V,q\) 和实际输出律上控制完整 HS 张量相对于原初始平方。
2. **RP5 的初始权重。** 继续使用零场 Gram 加权的 \(\Pi_0\)，寻找比旧逐根 \(Q_k\) 矩更直接的控制，再支付一个输出积分内的联合似然和后验 Hessian。开发40尚在探索，本批不列其未审恒等式为已证。
3. **PM28 的实际平均抵消。** SB13 已排除逐场齐次 \(\mathcal L\mathcal T\le C\mathcal T\) 捷径；该失败并不排除平均控制。正五阶平方和无定号项须共同保留。
4. **解析路线的参数与求和。** ET 场管仍有效，单点实际强度零端点却有零 Taylor 半径；所有有限右导数及固定阶余项不能替代收敛级数。EQ18 只否定一个原实场函数的直接 \(L^1\) 反演，不否定其他谱方法。

固定正非高斯幅度、纯幂指数、全网格唯一极限、全部混合矩与完整 Möbius/SCT 协变仍须逐项证明。上述预算若获一般化，也不自动解决原题。

## 第三十一批：保留初始平方与实际联合分母

本批 [ET](euclidean-tube-source-bounds.md)／[完整独审](review-euclidean-tube-source-bounds.md) 与 [RP](root-pair-posterior-budget.md)／[完整独审](review-root-pair-posterior-budget.md)已把两条路线的已付与未付接口分开；[报告](../output/batch-31.md)、[来源](../input/batch31-source.json)、[报告独审](review-batch-31.md)、[绑定审计](../input/batch31-source-binding-audit.json)保留完整记录。

1. **RP5 联合支付仍开放。** 在原 \(X,V,q\)、原根律及一个实际输出积分内控制 \(\mathcal Q_4/J=E_{\Pi_0}\Psi\)。必须保留或支付 \(p_C^2p_D^2/p^3\)、初始 \(g_k^{-1}\) 和后验 Hessian／score 收缩。RP7 的逐根质量矩及 RP8 的单分量原加权抵消不自动传给 \(\Pi_0\)。
2. **ET 的 HS／初始能量接口仍开放。** 欧氏虚部管与方向界已付，实际参数始终为实数；不能把位移项写作管外概率。泛函球范数不足以控制 HS 总和，粗 \(\rho^2\|f\|^2\) 支付也有失败例。需要使用更多初始张量／分子结构。
3. **指定 Jensen 捷径已排除。** RP 星图在同一中心根下有统一固定指数矩上界，却有至少 \(N/9\) 的 Jensen 损失。这只针对明确中间估计，未给实际总预算或原格点问题的反例。
4. **同行接口保留原条件。** NC/NQ/SWQ 支付近完整或受支持源的原实验结果；无条件全实重建界另行区分。受支持平方的高阶矩与真实反向通道结构有用，但均未支付上述删图联合分母。不能反转已有不等式或省略 SQ 分支。

固定非高斯幅度、纯幂指数、全实网格唯一极限、全部混合矩与完整 Möbius/SCT 协变仍未解决。即使当前预算获付，也需逐项核对后续桥接，不能自动宣告原题完成。开发37和任何后到 Brownian-flow 建议不在本批已采用对象内。

## 第三十批：原重复切片已付，完整尺度预算与正幅度仍缺

[SL](original-repeated-slice-response.md)与其[独审](review-original-repeated-slice-response.md)将原完整 Gaussian 初始能量推进到
\[
 J_R\ge\frac{2}{3\,5^{3/2}\min(\lambda_R^2,W_R)}.
\]
因此，已有完整 CV 相对响应和校准可观测预测在 \(t_R\min(\lambda_R^2,W_R)\to0\) 时成立，特别是 \(t_RR^3\to0\)。[本批报告](../output/batch-30.md)另审同一原噪声的相对三阶近似，以及用 CM23 重新计算的观测尾误差；指定立方体对数系数从 27 改为 24，仍是 \(R\sqrt{\log R}\) 阶。任意有限窗的 \(J_I\) 和完整 \(J\) 保持区别。

[CS](complex-strip-posterior-budget.md)与其[独审](review-complex-strip-posterior-budget.md)已经覆盖任意有限图、所有实场及真实 Gaussian 输出，但上界保留 \((441/4)n^2\)；适配小强度误差保留 \(n^2\sqrt{u+u^2}\)。固定四个有效观测点包括任意有限隐藏图。因此旧四环障碍仅针对二元树表示；原增长窗口的相对平方预算仍须另付。

尚需解决的具体环节是原源加权的实际后验分母与平方张量控制。零场原根分量矩本身不控制该分母；当前初始能量是均值的平方，不能用分量平方均值替代。SL 附节已证明其所展示的绝对 Hessian/场 \(\ell^1\) 候选证书不及现有 CV 上界，且完整极限传递仍是明确附加条件；这不是所有偶性方法的否定。

SL 下界主要来自微观重合指标，随尺度衰减，不能推出固定正非高斯幅度。原题的纯幂指数、全实网格同一场和混合 Schwartz 矩收敛、OS/聚类、分离核及完整共形协变继续 OPEN。[报告独审](review-batch-30.md)、[source](../input/batch30-source.json)、[绑定审计](../input/batch30-source-binding-audit.json)保存本批的精确作用域。后续 ET34/dev35 尚未在此采用。

## 第二十九批：观测三端口有环图已付，原一般多环预算仍开放

[UR](unicycle-source-reduction.md) / [独审](review-unicycle-source-reduction.md) 与 [CA](cactus-source-reduction.md) / [独审](review-cactus-source-reduction.md) 给出同一原始实验的有限图结论：零场、有限非负耦合与源率、原 \(qF\le w\)、确定性 \(0\le a\le w\) 下，若单环至多三活跃观测根，或cactus最小观测块树每个保留环至多三端口，则
\[
 E\mathcal T_{H,q}(h(Y(u));a)\le(1+6\sqrt u)^2\mathcal T_{H,q}(0;w),
 \qquad0\le u<\infty.
\]
单环零边情形直接是同一Ising树律。CA通过全局正条件源投影与精确边界权替代，整图只用一次TP；新潜在中心 \(q=W=0\) 但后验均值不必为零。含源的未观测枝与弧可以被投影。归一化始终是原 \(6V_w>0\)，不以较小约化方差代换。

[报告第6节](../output/batch-29.md) 将已发表B28.10–12精确迁移。在原 \(V>0,\rho\le1,0<t<1\) 下，
\[
 c(t)J\le\frac{N(t)}{t^3V}\le U(t)J,\qquad
 E|M_t-\widetilde X_t|^2\le[U(t)-c(t)]t^3VJ,
\]
其中 \(c(t)=(1-t)^2/((1+t)^3+2t^3)\)、\(U(t)=(1+6\sqrt t)^2/(1-t)^3\)。对 \(J>0,t\downarrow0\)，归一化响应比值趋于一且对上述整类图一致；原自旋/噪声联合律另有相对三阶Hermite比较。纯噪声 \(H_Z\) 不作为可观测估计器，且没有固定极限分布结论。零 \(J\) 与空观测均直接处理。

已读同行CT的端口集包括全部源支撑和观察者；本CA仅按观察者建骨架并正投影源。有限star/三端口forest表示与一般双端口源投影均有同行既有证明，本批明确归属，不作首次发现声明。UR的切环初始比较也是已有一般单调性的特例。全观测正四环的二值树表示障碍不是实际预算反例。

**仍需支付：** 一般多环块、原三维Gaussian源随尺度增长的观测窗、同一原模型的尺度一致相对预算与固定正非高斯幅度。没有从有限cactus取原格点极限。所有原题量词仍开放，详见 [本批来源](../input/batch29-source.json)。

## 第二十八批：一般有限树已付，原有环格点仍待迁移

[TM](posterior-tree-median-budget.md) / [独审](review-posterior-tree-median-budget.md) 的粗几何费用障碍由[TP](tree-path-source-payment.md) / [独审](review-tree-path-source-payment.md) 的局部观测平方相关和修复。任意有限铁磁树、非负源率、\(qF\le w\)、确定性 \(0\le a\le w\) 给

\[
 E\mathcal T_q(h(Y(u));a)\le(1+6\sqrt u)^2\mathcal T_q(0;w),
 \qquad0\le u<\infty.
\]

这是原真实输出律下的平均；无需谱条件，未声称所有实场逐点成立。核心是有序中位点和的精确初始量 \(\mathcal T_q(0;w)=4Z\)，及保留局部bubble后的 \(E_B\le Z\)。路径侧支不交性支付总源，重复标签、零耦合和零率均包含。源被缩小时仍以原w/q/V比较，不要求有效源自行适配。

再要求 \(\rho\le1,V>0\)，对任意有限观测限制，累计移动源预算满足

\[
 \overline{\mathcal Q}_4(T;I)\le
 \left(1+\frac{72}{7}\sqrt T+27T\right)J_{3,I},\qquad0<T<1.
\]

报告第7节与CV组合给

\[
 c(t)J_{3,I}\le\frac{N_I(t)}{t^3V}\le U(t)J_{3,I},\qquad
 c(t)=\frac{(1-t)^2}{(1+t)^3+2t^3},\quad
 U(t)=\frac{(1+6\sqrt t)^2}{(1-t)^3},\qquad0<t<1.
\]

当 \(J_{3,I}>0\) 时相对响应对该模型类一致趋于1，即使初始预算随图变化而趋零。实际校准立方估计器的后验均方误差至多 \([U(t)-c(t)]t^3VJ_{3,I}\)，去掉旧CV25的加性费用，但只在本批有限树范围。\(J=0\) 直接给零残差；时间零不作归一化。纯噪声比较不提供固定极限场。

原三维格点具有回路，树的精确中位点、唯一路径与不交侧支尚无已付替代。第27批完成了原模型预算定义和相对观测截断；同行PAT的绝对界及有条件趋零也未给出相对 \(C_\tau J_3(R)\) 上界。原PF18／PM22／CV28、固定正幅度及完整原题仍OPEN。

## 第二十七批：完整移动预算已定义，原格点大小仍待控制

[CM](complete-moving-posterior-budget.md) / [完整独审](review-complete-moving-posterior-budget.md) 在原Gaussian源、原无限体积自由态和原率下，将PM的窗口下极限识别为唯一完整累计移动源预算。对所有实 \(R\ge1\)、\(0<T<1\)，
\[
 \frac{N_R(T)}{T^3V_R}
 \le\frac{e^{T^2/2}}{(1-T)^2}
       \overline{\mathcal Q}^{\rm all}_{4,R}(T).
\]
完整固定源的PP转换为
\[
 \frac{N_R(t)}{t^3V_R}\le(1-t)^{-3}
       \mathcal Q^{\rm all}_{4,R}(t),\qquad0<t<1.
\]
预算的构造及近似到端点1成立，响应转换不包括该端点。

CM22–28给 \(6V_RJ_3(R)\ge4/\lambda_R\) 和
\[
 \frac{\left|\sqrt{\overline{\mathcal Q}_4(T;I)}
      -\sqrt{\overline{\mathcal Q}^{\rm all}_4(T)}\right|}
      {\sqrt{J_3(R)}}
 \le83W_R^4\sqrt{W_{\rm tail}(I)}.
\]
显式 \(L(R,\eta)=\lceil2R\sqrt{27\log(2+R)+2\log(C_*/\eta)}\rceil\)
使这一误差及固定源同类误差至多eta，其中 \(0<\eta\le1\)、
\(C_*=83(1+\sqrt{2\pi})^{12}(1+2\sqrt\pi)^{3/2}\)。
窗口只限制观测，未更换源、先验或lambda。

剩余关键仍是 \(\overline{\mathcal Q}^{\rm all}_{4,R}(T)\le C_\tau J_3(R)\)。
对固定 \(\tau\in(0,1)\)、\(\eta\in(0,1]\)，它与上述指定cube的
一致常数存在性等价；常数双向按 \((\sqrt C+\eta)^2\) 变换。
固定源的完整预算与指定cube准则也等价，但不能据此声称
控制PF18中所有有限小窗口的上确界。初始单项下界可随R趋零，
不提供固定正的临界非高斯幅度。原题仍OPEN。

## 第二十六批：有限星图完整支付，原格点预算仍待证明

[ST](posterior-star-budget.md) / [独审](review-posterior-star-budget.md) 与[SW](posterior-weighted-star-budget.md) / [独审](review-posterior-weighted-star-budget.md) 在有限铁磁星图、非负源下证明
\[
 \mathcal T_q(h)\le4024\mathcal T_q(0),\qquad
 \mathcal Q_4(u)\le4024J_3,\quad u\ge0\text{ 有限}.
\]
这里允许任意有限非负率与同一物理中心的正率观测；不需要适配或谱上界。共同叶率且不观测中心时ST给1030。不能把1030用于SW较广的任意率范围。

[报告B26.10–11](../output/batch-26.md) 另经非作者独立核算：有限星图满足rho≤1和qF≤a时，PM有效源系数在0与a之间；仅在零场比较精确三类条目，得到
\[
 \overline{\mathcal Q}_4(T;I)\le4024J_{3,I},\qquad
 \frac{N_I(T)}{T^3V}
 \le4024\frac{e^{T^2/2}}{(1-T)^2}J_{3,I}.
\]
所有预算保留原V、原率、原先验和真实输出；未假定后验源顺序。第25批的两自旋逐项失败与当前完整支付相容。

一般树／有环图及原三维Gaussian源的PF18、PM22、CV28上界仍OPEN。局部星图拼接的跨分支与深度费用需要新证；不能把常数迭代后隐藏规模。当前闭合不提供原临界固定正幅度、固定纯幂唯一全mesh law或同一场的完整共形结构。完整观测的另一研究包另行报告，不混入本批假设。

## 第二十五批：精确余项已有累计接口，完整正时间预算仍需相对支付

[PM／PP](posterior-martingale-budget.md) / [独审](review-posterior-martingale-budget.md) 在原单副本真实Gaussian观察给
\[
 \frac{N_R(T)}{T^3V_R}
 \le\frac{e^{T^2/2}}{(1-T)^2}
 \liminf_n\overline{\mathcal Q}_{4,R}(T;I_n),
 \qquad R\ge1,\quad0<T<1 .
\]
右边是终点和窗口依赖的确定性移动源族。PM22的统一相对预算仍OPEN，不能仅凭时间积分称为严格弱于原固定源PF18。向量均值已用operator界支付，没有残留trace常数。

对不变源，奇偶Poisson对偶将旧PF转换改进为
\[
 \frac{N_R(t)}{t^3V_R}
 \le(1-t)^{-3}\liminf_n\mathcal Q_{4,R}(t;I_n).
\]
常数转换已付，PF18本身未付。完整能量流保留正的第五阶平方与正时间尚未控号的收缩；−8J3≤Q4′(0)≤0只在固定有限窗及随后固定R,I的自由态限序成立，没有统一持续区间。

真实两自旋122条目相对初始值的增长排除普遍逐项比较，但111初始条目仍为正，故应研究不同条目共同支付的完整预算，不能把该例说成全张量或原三维反例。后续有限星图分析独立成批；本批没有把尚未审定的推广作为前提。即使CV28以后闭合，固定正非高斯幅度、BH无条件性、唯一全mesh law及完整共形结构仍须另证。

## 第二十四批：有界分支已刻画，无界分支仍需原缺陷与记录的联合机制

[DS](bounded-axial-amplitude-branch.md) / [独审](review-bounded-axial-amplitude-branch.md) 对原临界二点函数给
\[
 H(n)Q(n)\ge\kappa,\qquad \tfrac12H(n)\le Q(n)\le2M(n).
\]
全局有界假设BH：sup H<∞，推出全部实尺度的r^(−3/2)双边比较和端点非零子极限；BH是否成立仍OPEN。实际原单current正分量T的容量仅对R≥R0得到c/log³下界，因此Binder仍可趋零。结合第23批CV得到条件性的J_3≥c/log⁶和每个固定0<t<1的同阶归一化后验下界，未给固定正幅度。

BH内不再需要把坏尺度与旧SQ相交：对任意δ_Rj→0、任意t_j↓0，原N/(t_j³V)→0。固定正强度的加法2t仍未消失。BH内全部mesh端点紧性和a_j→0的非零子极限没有全序列唯一性、精确Riesz幅度或非Gaussian结论。

无BH时，整个区间H≤η只能控制绝对低幅度段的长度，保留起始M(m)。[DC](spectral-dcp-scale-obstruction.md) / [独审](review-spectral-dcp-scale-obstruction.md) 的增强固定协方差满足明列DCP临界必要式、MMS／谱／RP和定量bubble，真正轴向record仍留下GW两个充分窗口的缺口。其K按固定record常数后另选，非Ising四阶累积量，也不排除所有纯二点新输入。

下一步仍须实际后验四阶平方相对预算、原联合二／四点的坏尺度-记录命中、或原native正幅度机制。谱模型兼容性和带BH的完整空间推论均不替代这些输入。旧SF完整原文只归档于[来源](../input/batch24-source.json)，旧穷尽性范围不采用。

## 第二十三批：三次方差乘法闭合，实际后验相对预算仍缺

[CV](cubic-variance-cancellation.md) / [独审](review-cubic-variance-cancellation.md) 给原完整Gaussian观察、全部实R≥1和t≥0的
\[
 V_RJ_3(R)\le EH_{R,t}^2\le B(t)V_RJ_3(R),
 \qquad B(t)=(1+t)^3+2t^3.
\]
同一二值掩码界支付完整观察尾；每个固定0<t<1有
\[
 \frac{(1-t)^2}{B(t)}J_3(R)
 \le \frac{N_R(t)}{t^3V_R}\le J_3(R)+2t.
\]
旧FD上界仍带2t，不能由固定强度下J_3趋零推出整个后验余项趋零。已改善的(10/3)t能量误差及(16/3)t校准估计器平方误差也没有消去该固定强度成本。正J_3／Binder幅度仍未给出。

[PF](posterior-fourth-budget.md) / [独审](review-posterior-fourth-budget.md) 用DSS的已知曲率机制和三次Poincare，将整个N控制到原有限窗口的实际后验预算
\[
 \mathcal Q_{4,R}(t;I)
 =\frac1{6V_R}E\sum_{i,j,k\in I}
 |\kappa_4(X_R,s_i,s_j,s_k\mid Y_I)|^2,
 \qquad
 \frac{N_R(t)}{t^3V_R}
 \le\frac6{(1-t)^3}\liminf_n\mathcal Q_{4,R}(t;I_n).
\]
当前具体充分目标是对每个固定0<τ<1证明
\[
 \sup_{I\ {\rm finite}}\mathcal Q_{4,R}(t;I)
 \ \stackrel{?}{\le}\ C_\tau J_3(R)
 \quad(R\ge1,\ 0<t\le\tau).
\]
它足以给CV28所需相对上界，但尚未证明。只在全记录上逐项条件矩收敛和Fatou不能把上式liminf直接换成完整条件张量范数；零场四阶符号也不适用于随机混合场。PF的有限图上界无需正源，CV组合和此处全实应用仍保留原Gaussian正源。

尺度方向在本批未采用新定理。旧GW标量非蕴涵只限其明列输入；更强谱构造还须接受已有DCP／Hardy等实际二点约束审查，实际H有界分支及其与已有历史估计的关系另待独审。原固定SQ相交、正容量／正幅度、固定幂全mesh唯一场和完整特殊共形仍是实质缺口。

## 第二十二批：三阶窗口已付，正幅度与原尺度间隔仍缺

[FD](finite-strength-deletion-energy.md) / [独审](review-finite-strength-deletion-energy.md) 给全实尺度、全 t≥0 的 N/V≤t³J_3+2t⁴。[UC](uniform-cubic-posterior.md) / [独审](review-uniform-cubic-posterior.md) 另给 0<t≤1 的双侧误差≤11t，以及 covariance-normal-ordered 三次预测器归一化平方误差≤13t。两项保留原完整 Gaussian 源和真实全部观察；UC 不需原 SQ 或对数强度条件。固定正 t 的误差仍不消失，这本身没有正 J_3／Binder 见证。

[GW](growing-scale-defect-propagation.md) / [独审](review-growing-scale-defect-propagation.md) 给 δ_(bR)≤64δ_R^[1/(2b²−1)]、δ_r≤C(R/r)^7δ_R，以及 j=(3/2)J_3 的前向 2^(15/2) 比较和 J_3(r)≤C(R/r)^8J_3(R)。前向范围为 R≥1、b≥1，后向范围为 R≥r≥R_0。前向常数不随 b 增长；后向指数采用实际 CT 滑动磁化率界。原 SQ 上若 δ_s→0，令 L=log(1/δ_s)，便在 [max(R_0,s exp(-(L−ω)/12)), s sqrt(L/ω)]、ω→∞且ω<L 内一致有 J_3→0，且任意趋零强度的 cubic-normalized N 一致趋零。

另对任意坏尺度 R→∞、δ_R→0，重新记 ℓ=log(1/δ_R)。将缺陷趋零传到原 SQ 中 s→∞ 的充分间隔条件是：前侧 ℓ−7 log(R/s)→∞，后侧 ℓ(R/s)²→∞；这些不是相交的必要条件，尚未对原 SQ 支付。GW 的标量构造同时保留所列正 Laplace、滑动幂二、归一化 jets、严格记录正对数密度和导数控制，仍使两个窗口落空；该反例不实现 Ising law、原 H-SQ 或 J_3。不能把不同的 susceptibility 记录密度直接当作原 SQ 的所需间隔界。

容量方向的已证封闭记录见 [source](../input/batch22-source.json)：Q_w(i,j)≥2G_ij max(F_i²,F_j²)，故 L_ij=Q_w/(2V)≥U_ij/2。即使未证的 P(i,j∈T)≤L_ij 成立，逐点改用 min(U,L) 也不能减少旧确定性能量代理的 bubble 幂。仍值得攻击的是原随机 T 上的质量相关预算
\[
E I_K((w/\lambda)\mathbf1_T)
\ \stackrel{?}{\le}\
\frac{CR^3\mathcal B_R}{\lambda_R^2}E[(w/\lambda)(T)],
\]
或另一个真实正容量／正响应机制。这里没有从数值代理给实际随机能量下界，也没有把有限候选枚举当成定理。固定正非 Gaussian 幅度、固定指数全实 mesh law 和完整特殊共形条件仍未付；第 21 批可趋零的实际下界和更早条件性 OS／矩桥保留。

## 第二十一批：原 T 容量已付的下界与剩余损失

[SPC](single-positive-component-capacity.md) 及 [完整非作者独审](review-single-positive-component-capacity.md) 对第一份原 sourced current 的完整正分量 T 得到
\[
E\operatorname{Cap}_R^F(T)\ge c\frac{\lambda_R^2}{R^3\mathcal B_R^3},
\qquad
\mathcal B_R=\sum_z e^{-|z|_2^2/(4R^2)}G(z)^2,
\]
适用于全部大实尺度，且同一原 T 的预测能量至多 \(2\delta_R-\delta_R^2\)。CT 的实际整分量空间包含、PT 的精确补全／预测上界与旧 partition-supermodularity 是明确采用的输入。它们不是未经证明的 whole-current FKG 或任意删域几何比较。

在 RC/IB 已固定的同一 SQ 上，令 \(a_R=\lambda_R/R^{3/2}\)、\(L_R=1+\log_+(R/a_R^2)\)、\(D_R=1+\log(1+a_R)\)，新旧两界组合为
\[
\delta_R\ge c\max\{a_R^{-4}L_R^{-3},\,a_R/(\sqrt R D_R)\}
\ge cR^{-2/5}[\log(2+R)]^{-7/5}.
\]
这是已证明的趋零尺度下界，不是固定正 Binder 幅度。提交前核读的 3.3.3 SMC 已付同 SQ 上原 odd S 的可趋零容量阈值，并先行发表同一 Binder 幂率；本批 SPC 自身通过已有上界的 T 取得推论，保留无需 SQ 的完整 bubble 公式。原 S 的尺度一致固定正容量下界仍未证明；准确重合与来源范围见[第 21 批报告](../output/batch-21.md)第 5 节。

当前具体目标是减少真实 T 质量／能量链中形成的 \(\mathcal B_R^3\) 损失，或直接证明原 \(E\operatorname{Cap}_R^F(T)\) 的固定正下界。需要实际 T 的空间／能量／预测控制，不能把 C 的较好容量直接代入。另需解决任意坏尺度而非既有 SQ 的选择，以及原题固定纯幂全实 mesh law 与完整特殊共形输入。已有条件性矩／OS 结果不被撤销，但不替代这些缺口。

## 1. 当前最短的应力—非高斯接口

先只考虑一个候选标量极限的二阶和四阶涂抹矩，以及归一化二点函数

\[
S_2(x,y)=|x-y|^{-2\Delta},\qquad \tfrac12<\Delta<1.
\]

这里的指数、归一化与所需标量极限仍未从原模型证明。[指数障碍](exponent-obstruction.md) 已证明：原题这种固定纯幂全族若紧，其候选指数必满足 Δ≤3/4；下面的抽象证书在原来更大的范围内仍然正确。对实际铁磁场的 law 极限，[矩桥接复核](review-neighbor-moment.md) 已自动供给全部 Schwartz 混合矩，不再额外要求四阶一致可积性。下面的接口不先要求完整共形协变性、径向谱或应力场的联合概率极限。

固定反射平面 \(x_0=0\)、中心 \(y=(L,0,0)\)、空间坐标向量 \(e_1,e_2\)，以及小但固定的 \(s>0\)。令 \(f_{j,\pm}^{s,k}\) 是逼近 \(y\pm se_j\) 的实光滑单位质量包，四个支撑均留在正半空间。定义

\[
P_{a,s,k}=s^{2\Delta}\big[
\Phi_a(f_{1,+}^{s,k})\Phi_a(f_{1,-}^{s,k})
-\Phi_a(f_{2,+}^{s,k})\Phi_a(f_{2,-}^{s,k})\big].
\tag{1}
\]

中心化始终在基准临界态进行。对一个明确的真实正半空间自旋可观测量 \(A_a\)，写

\[
m_a^2=\mathbb E[\theta(A_a-\mathbb EA_a)(A_a-\mathbb EA_a)],
\]

\[
B_{a,s,k}=\mathbb E[\theta(A_a-\mathbb EA_a)
(P_{a,s,k}-\mathbb EP_{a,s,k})].
\tag{2}
\]

需要证明的两个格点估计是：

**N：分离反射范数。** 对同一候选，存在 \(0<M<\infty\)，使

\[
\limsup_{a\downarrow0}m_a^2\le M^2.
\tag{N}
\]

**F：局部两方向配对响应。** 存在 \(c>0,s_0>0\)，对每个固定 \(0<s\le s_0\) 及每个固定近似 \(k\)，有

\[
\liminf_{a\downarrow0}|B_{a,s,k}|
\ge(c s^3-\epsilon_{s,k})_+,
\qquad \epsilon_{s,k}\longrightarrow0\quad(k\to\infty).
\tag{F}
\]

若候选允许随 \(s,k\) 改变，(N) 中的同一个 \(M\) 和 (F) 中的同一个 \(c\) 仍须保持一致。固定候选 \(A_a\) 通常更便于实际研究。格距收敛阈值可以依赖固定的 \(s,k\)；本接口不要求不必要的三参数同时极限。

已有证明给出：在每个固定光滑包的二阶与四阶矩收敛条件下，(N)、(F) 推出某个实 Schwartz 测试函数的第四累积量非零。其精确 Wick 参考为

\[
N_W^{\rm diff}(s)=2(s/r)^{4\Delta}
\big[1+(1+4u)^{-2\Delta}-2(1+2u)^{-2\Delta}\big],
\quad r=2L,\ u=(s/r)^2,
\]

\[
N_W^{\rm diff}(s)\le16\Delta(2\Delta+1)(s/r)^{4\Delta+4}.
\tag{3}
\]

因 \(4\Delta+4>6\)，先选择使 \(c^2s^6/M^2>N_W^{\rm diff}(s)\) 的小 \(s\)，再选择足够精细但有限的 \(k\)，就有一个实际光滑包的连通四阶组合为正。随后用实极化公式取得单个测试函数。

这一最后步骤只让 **Wick 二点参考** 经过平滑极限，不需要真实四点函数的点态极限或离对角光滑性。原题要求的全部 \(S_n\) 离对角光滑性现已对任意已有实际 law 子列另行证明；它从来不是这条有限光滑非高斯接口的先决条件。完整证明见 [lattice-os-certificate.md](lattice-os-certificate.md) 第 4–5 节。

## 2. 把 N 与 F 写成物理各向异性响应

一个明确的起始候选是局域化的空间对角无迹键源，例如

\[
A_a=S_{h_a}=\sum_x\big[
h^a_{x,1}\sigma_x\sigma_{x+e_1}
-h^a_{x,2}\sigma_x\sigma_{x+e_2}\big],
\]

其端点都在距反射平面固定正距离的区域。源形状、系数以及可能的混合必须明示。这只是 \(E_g\) 候选，不是已识别的连续应力。

对仿射局部耦合源 \(t h_a+u\theta h_a\)，已有精确式

\[
m_a^2=\partial_t\partial_u\log Z_a(0,0),
\qquad
B_{a,s,k}=\partial_u\langle P_{a,s,k}\rangle_{0,u}\big|_{u=0}.
\tag{4}
\]

求导时保持测试函数、场归一化和基准中心化固定。若另行沿非线性临界面调节耦合，必须恢复第一批计算的 Hessian 接触项，不能继续套用零 Hessian 的仿射公式。

固定物理间隔的两源，在精确辅助场中产生的二阶表示接触现已被证明超代数小。令 \(H_h,H_k\) 为源矩阵、\(D\) 为其端点支撑距离、\(q=6\beta_c/b<1\)，则

\[
\|Q_{hk}\|_p\le L_hL_k\min(|V_h|,|V_k|)
\left[U_{2p}^2\frac{q^D}{b(1-q)}
+\frac12\left(\frac{q^D}{b(1-q)}\right)^2\right].
\tag{5}
\]

对多项式增长的源体积与系数、\(D\ge\delta/a\)，右侧比每个固定 \(a^N\) 都小。该估计控制的是辅助表示误差；它**没有**给出 (4) 中的临界物理响应大小。下一次投入应集中于 (N) 或 (F) 的一个真实格点估计，避免再用核的指数局部性替代临界关联估计。证明见 [separated-source-response.md](separated-source-response.md)。

若把 \(A_a\) 乘一个确定性非零系数，证书中的
\(|B_{a,s,k}|^2/m_a^2\) 不变。因此任意重标定不能改善证书，也不能把一个消失的相对配对变成非零 Ward 作用。应力归一化对物理识别仍重要，但不提供这个比值的下界。

## 3. 正探针与真实 current 的替代接口

对任何已经存在的实际 Ising 场 law 极限，[Lee–Yang 证书](lee-yang-certificate.md) 证明非高斯性等价于存在固定 g∈C_c^∞、g≥0，使 D_g:=−κ₄(Φ(g))>0。这个严格正数是 stress 与 current 两条路线的共同输出；在原模型中尚未取得。

对于该正探针的生成函数 M_a(z)=E exp(zΦ_a(g))，最近虚零点高度 ρ_{1,a} 若最终被固定 R 上界控制，则 D_g≥12/R⁴。反过来 D_g>0 也会给最近零点的统一有限上界。一般 Lee–Yang 定理仅把零点限制在虚轴；固定格距 D_{a,g}>0 不排除归一化零点逃向无穷。

[current-intersection.md](current-intersection.md) 已给真实平均概率的无误差式 −K_a=2C_{12,a}C_{34,a} q̄_a，并给正探针 D_{a,Σf_i}≥48C_{12,a}C_{34,a}q̄_a。两个二点极限为正且真实 q̄_a 有统一正下界，就足以闭合非高斯部分。

在全尺度两侧二点幂律下，Δ<3/4 已能证明增强簇的交叉概率下界。可是所用比较是 q_true≤q_aug，方向不足。尚未证明的单 current 占据条件 H 是一个可检查的充分输入；它不是非高斯性的必要条件，也没有被当作已知真实几何。全族紧性加上一对远隔正二点协方差的非零下界，会经 MMS 供给两侧幂律，而不是另行假定点态指数。

### 3.1 已证明的真实源簇响应及其宏观缺口

[single-current-occupancy.md](single-current-occupancy.md) 给出了有限零场铁磁图上的真实单 current 定理。对不同源点 \(a,b\)、\(G_{ab}>0\)、真实源簇 \(C\)，

\[
\mathbb P_G^{ab}(C\cap D\ne\varnothing)
\ge 1-\frac{G_{ab}^{G\setminus D}}{G_{ab}^{G}},
\qquad D\cap\{a,b\}=\varnothing.
\tag{6}
\]

对物理边 \(e=\{u,v\}\)，更有

\[
\mathbb P_G^{ab}(n_e>0,\ u,v\in C)
\ge d_{ab}(e)
:=1-\frac{G_{ab}^{G\setminus e}}{G_{ab}^{G}}
=\frac{\sinh K_e}{\cosh K_e-\sinh K_eG_{uv}}\,
\partial_{K_e}\log G_{ab}.
\tag{7}
\]

分母至少为 \(e^{-K_e}>0\)。这是原 Ising 耦合导数的实际证书；有限图证明不假设 current FKG。它尚未给出大距离上 \(\partial_{K_e}\log G_{ab}\) 的量级。

另取独立两源流，条件于第一个完整真实簇 \(C_1\)，便有

\[
q_{ab\mid cd}^{\mathrm{true}}
\ge\mathbb P(C_1\cap C_2\ne\varnothing)
\ge\mathbb E_G^{ab}[1-R_{cd}(C_1)].
\tag{8}
\]

这里 \(R_{cd}(S)=G_{cd}^{G\setminus S}/G_{cd}^{G}\)，若 \(S\) 含 \(c\) 或 \(d\)，定义为零。最后的 q 下界也可由既有增强删域恒等式推出；本批额外控制了中间的真实单簇相交事件。待证明的是其四个分离宏观正探针取样下的严格正平均：

\[
\liminf_{\varepsilon\downarrow0}\liminf_{N\to\infty}
\mathbb E_{\pi_{12,\varepsilon,N}\otimes\pi_{34,\varepsilon,N}}
\mathbb E_{G_N}^{x_1x_2}[1-R_{x_3x_4}^{G_N}(C_1)]>0.
\tag{D}
\]

\(\varepsilon\) 是格距；\(G_N\) 是先在固定格距下增大的自由外盒，取样权重使用同一外盒二点函数。这个顺序避免对随外盒变化的随机删域擅自交换期望与极限。若另有标量 law 极限及两个非零涂抹协方差，(D) 足以经真实 q 判据给非高斯性。**(D) 未证。**

若坚持 H 路线，选相接物理边 \(e(u)\) 后，
\(\sum_{u\in D_R}d_{ab}(e(u))d_{cd}(e(u))\ge cR^{3-4\Delta}\)
是一项更强的充分响应输入，同样未证。树枝已经排除一般图上的 \(h_{ab}(u)\ge\kappa G_{au}G_{ub}/G_{ab}\)；没有证据时不能预先指定真实单簇与增强簇拥有相同的占据指数。

### 3.2 第六批确定的响应结构与上界

[deletion-response.md](deletion-response.md) 把一条物理边减弱 \(s\in[0,K_e]\) 的全部路径消元为
\[
\delta_e(s)=\frac{\tanh s}{1-G_{uv}\tanh s}
\,\partial_{K_e}\log G_{ab}.
\]
完整删除与原模型的单边能量响应以只依赖 \(K_e\) 的常数可比。可是多边删除既不能从上、也不能从下普遍比较于基准单边损失总和；固定耦合长环与最大度三的递归双树分别给出精确反例。保留沿途模型的线性积分或带剩余二点权重的逐边和才是合法接口。

在实际完整临界 \(\mathbb Z^3\) 中，令
\(\pi_R(a,b)=1_{a\ne b}G_{ab}/(\Gamma_R^2-|Q_R|)\)，源点均在中心盒 \(Q_R\)。MMS、Lebowitz 与临界上下界给，对任意确定有限边集 \(F\)，
\[
\mathbb E_{\pi_R}\delta_{ab}(F)
\le\min\{1,C|F|/R\}.
\]
若另有 \(G(x)\le C(1+|x|)^{-\alpha}\)，加强为 \(\min\{1,C|F|R^{-\alpha}\}\)。这是**上界**，不是 (D) 所需的严格正幅度。目标源对独立的随机有限删集可以条件化使用；源对自适应的路径反例表明不能删掉独立性要求。四盒取样的分母也与该单块源律不同。

随机真实源簇的插值必须冻结原选择测度；重新抽 current 的导数另含 \(\operatorname{Cov}(A(C),\sum_e\dot K_en_e/K_e)\)。桥图例中该项贡献全部变化。单边下界仍需控制相邻 \(u,v\) 的短偶对余项
\(U_4(a,b,u,v)\) 与交叉二点配对之间的抵消，不能从固定分离四点的 Gaussian 参考推断其量级。

### 3.3 已有 FK 输运与实际小修改的稳定性

[review-magnetization-coupling.md](review-magnetization-coupling.md) 独立复核并明确复用 3.3.1 的源权 FK 继承构造。对真实零场降耦合及非负源衰减，在完整自旋配置的共同耦合下，正参考磁化满足
\[
\mathbb E(M\mid\mathcal F)=\widetilde M,\qquad
\mathbb E|M-\widetilde M|^2=V-\widetilde V.
\]
同一耦合控制由该参考权支配的全部有符号或复测试。第六批的确定删边上界因而给实际块方差规范下
\[
W_2^2\bigl(\mathcal L(X_{\mathbf f,R}),\mathcal L(\widetilde X_{\mathbf f,R})\bigr)
\le C_{\mathbf f}|F|\chi_R/R^3\le C_{\mathbf f}|F|/R.
\]
\(|F_R|=o(R)\) 的任意位置软弱化保持局部测试向量、所有固定混合矩及原方差平方尺度上的第四缺陷。随机域结论涉及选域后新取的真实弱化 Gibbs 样本，不控制原选择 current 与其自旋副本的条件联合律。

另一项已独立核准的 3.3.1 Lee–Yang resolvent 结果是
\[
\widetilde D\ge D\left(1-\sqrt{\frac{3T(V-\widetilde V)}{10D^2}}\right)_+^2,
\qquad D=-\kappa_4(M),\quad T=\kappa_6(M).
\]
它在比输运的双侧绝对误差更精细的相对尺度上阻止既有缺陷向下丢失，但仍允许原 \(D/V^2\) 趋零。小修改稳定性及相对保持均不能替代初始严格非高斯幅度，也不能反转为 (D) 的正删域下界。

## 4. 仍可独立推进的路线

| 路线 | 下一项应当产生的可检验结果 | 当前禁止跳过的步骤 |
| --- | --- | --- |
| 分离各向异性响应 | 在已证真实键差 \(r^{-3}\) 和形状敏感范数界上，取得 (N) 的有限尺度或 (F) 的正响应 | 普通方差可合法控制反射范数，但当前体源仍是 \(O(a^{-3})\)，不闭合 (N)；形式 Ward 作用不提供融合幅度 |
| 辅助场局部 Ward 余项 | 在已关闭共同平移后，证明局部旋转、迹或特殊共形所需的插入估计 | 全局 translation 已有 O(a²)；全序列 dilation 可继承，但二者不构造局部应力；接触和截断须保留 |
| 完整度量源与张量识别 | 给出包括 \(T_{2g}\) 的源族、算符混合规范与可复核的二阶响应匹配 | 三个轴耦合不能线性生成全部剪切；临界面 \(C^2\) 正则性尚未证明；改进项可能改变迹 |
| 真实 current / Lee–Yang | (D) 的平均删域响应、单簇适配的一二阶占据估计，或固定正探针的四阶缺陷下界 / 归一化零点上界 | 局部响应只有非负号；增强簇的常数下界不能倒置；零点位于虚轴不控制其尺度 |
| 平面边界的非线性预测 | 对正宏观距离的真实体场包证明 (BP)；可从固定三次边界修正的 (BC) 入手 | 迹与联合全矩收敛不传递条件独立；任何线性预测器都无法越过 Riesz Gaussian 残差 |
| 复合算符的融合控制 | 在全阶连通管 \(O(\epsilon^3)\)、孤立偶对 \(O(1)\) 及真实键源全部固定阶差分之上，取得额外消失阶或混合系数 | 这些上界未给应力尺度或正混合下界；字面重合余项为零不控制最近邻余项速率 |
| 固定幂二点与极限识别 | 对某个 Δ∈(1/2,3/4] 证明全尺度幂上界，继而取得非零极限、唯一性与精确规范核 | 紧性不保证非零；同一子序列的解析核不识别不同子序列 |

这些路线地位相同，应按能否获得新的估计调整投入。两方向非高斯证书允许先研究 \(E_g\) 通道，不意味着完整共形应力可以缺少其他张量分量。

### 4.1 已补齐的紧性、碰撞与二点升级接口

[power-tightness.md](power-tightness.md) 证明，固定 \(c>0\)、\(0<\alpha=2\Delta<3\) 时，下列全尺度条件等价：

1. 固定幂场在强 \(\mathcal S'\) 中紧；
2. 一个固定非负光滑探针 \(f_0\ge1\) 于单位盒，其全部格距的一维 law 紧；
3. \(\Gamma_R^2\le CR^{6-\alpha}\)，其中 \(\Gamma_R^2\) 是中心盒 \([-R,R]^3\) 的磁化方差；
4. \(G(x)\le C(1+|x|_\infty)^{-\alpha}\)。

因此此处的原模型输入可以直接聚焦于同幂次二点上界。正向充分性已有负阶 Hilbert 控制与紧嵌入证明；不只是一组有限维分布界。对 \(\Delta>1/2\) 尚未取得其中任何一个条件。红外界只给边界 \(\Delta=1/2\) 的实际紧性，不能给原题要求的非零开区间极限。

一旦这组条件成立，任一 law 子极限都有完整二点密度上界 \(C|u-v|^{-\alpha}\)，全部偶阶标量核受相应 Riesz–Wick 配对和支配。有限 mesh 的任意固定有界 \(2n\) 点区域中的碰撞质量满足

\[
S_{2n,a}\{\min_{i<j}|u_i-u_j|\le\epsilon\}
\le C_{R,n}(a+\epsilon)^{3-\alpha}.
\tag{9}
\]

这里的集合同时限制 \(u_1,\ldots,u_{2n}\in B_R\)。因而无额外标量对角测度、局部 \(L^p\) 控制以及完整标量聚类，都不再需要精确 Riesz 等式。这一加强不适用于仅有任意方差规范或仅有稀疏尺度局部界的场族。

[two-point-upgrade.md](two-point-upgrade.md) 另从实际最近邻 MMS 与正谱证明

\[
|G(x\pm e_i)-G(x)|
\le\frac{10}{|x|_\infty}
G(\lfloor |x|_\infty/4\rfloor e_1),\qquad |x|_\infty\ge3.
\tag{10}
\]

其正谱对象为轴向相关与相同横移相关之和。结合条件 4，\(c^2a^{-\alpha}G(u/a)\) 的多线性插值在离原点紧集上等度 Lipschitz。分离涂抹 Riesz 极限因此升级为局部一致点态极限与所有角向的格点渐近。任一已有 law 子序列也有被同一极限唯一识别的离对角局部 Lipschitz 二点代表。仅在任意稀疏序列上有方差界时，另有同尺度版本，但没有填补尺度间隙，亦不单凭它排除对角质量。

### 4.2 已补齐的法向解析与平面迹接口

[normal-regularity.md](normal-regularity.md) 从临界自由态的两种格点 RP 直接构造 \(0\le T\le I\)。在同一个全尺度二点幂上界下，两组组内保持正物理分离的归一化点插入满足所有阶法向差分界
\[
a^{-m}|\Delta_L^m C_a(L)|
\le\left(\frac{2m}{es}\right)^m
M_p(\min(\rho_F,s/4))M_q(\min(\rho_G,s/4)),
\quad s=aL,\ L\ge8.
\tag{11}
\]
第六批由此得到点组的解析子极限，以及被同一体场 law 唯一识别的完整光滑包法向相关。第七批已将点核的同序列识别和整个 \(\operatorname{Conf}_n\) 的解析性补齐，见 §4.4。光滑包可以保留微观标签碰撞，但上述结果不构造碰撞点复合算符，也不提供所需应力 (N)。

[plane-trace.md](plane-trace.md) 在 \(1<\alpha=2\Delta<2\) 给真实平面磁化
\(\Psi_a^m(g)=c a^{2-\Delta}\sum_z\sigma_{(m,z)}g(az)\) 的估计
\[
\mathbb E|\Psi_a^m(g)-\Psi_a^0(g)|^2
\le C_g|am|^{2-2\Delta},
\quad
\limsup_{a\to0}\mathbb E|\Psi_a^0(g)-\Phi_a(\rho_\epsilon\otimes g)|^2
\le C_g\epsilon^{2-2\Delta}.
\tag{12}
\]
因此沿每个已有体场 law 子序列，平面迹与体场联合收敛、全部固定联合矩收敛，且该迹是体场的可测均方限制。若体场二点核已是单位 Riesz 核，迹协方差就是二维的 \(|z-w|^{-2\Delta}\)。这没有把微观边界条件均值识别为仅由该迹决定的极限。

### 4.3 新的定量边界预测目标

固定关于平面镜像、且与平面保持正宏观距离的非负体场包 \(f_\pm\)。在有限对称自由盒中令
\(X^\pm_{a,N}=\Phi_{a,N}(f_\pm)\)，并令 \(M_{a,N}\) 为给定完整平面自旋的共同条件均值。对于固定边界多项式 \(P\)，DLR 给
\[
\mathbb E|M_{a,N}-P(\Psi_{a,N})|^2
=\mathbb E[X^+_{a,N}X^-_{a,N}]
-2\mathbb E[X^+_{a,N}P(\Psi_{a,N})]
+\mathbb E P(\Psi_{a,N})^2.
\tag{13}
\]
测试函数、次数与系数均须在取 mesh 极限前固定。先固定 mesh 令 \(N\to\infty\)，再沿候选体场子序列取极限，右侧由已证平面迹与联合矩定理传递。

[boundary-prediction.md](boundary-prediction.md) 对单位 Riesz Gaussian 场明确算出镜像包给定完整平面迹后的严格 Schur 残差 \(\mathfrak d_{\Delta,r,g}>0\)。因此下式是一个尚未证明的充分非高斯证书：
\[
\boxed{\quad
\limsup_{j\to\infty}\lim_{N\to\infty}
\mathbb E|M_{a_j,N}-P(\Psi_{a_j,N})|^2
<\mathfrak d_{\Delta,r,g}.
\quad}
\tag{BP}
\]
不必先证明完整连续 Markov 性或把误差全部压到零。对任意具有相同 Riesz 二点核的实际场，最佳**线性**边界预测也只能达到 \(\mathfrak d\)；需要非线性信息。

具体地，取 \(Y=\Psi(h)\)、\(Q=Y^3-3(\mathbb EY^2)Y\)、固定有限线性预测器 \(\ell\)，则
\[
\mathcal E_\Phi(\ell+uQ)
=\mathfrak d+\delta_\ell^2-2ub+u^2v,
\quad b=\kappa_4(X^+-\ell,Y,Y,Y),\quad v=\mathbb EQ^2.
\tag{14}
\]
这里 \(\delta_\ell\) 是 \(\ell\) 到最佳线性投影的 \(L^2\) 距离，由二点核计算。如果实际模型给 \(v>0\) 与 \(b^2>v\delta_\ell^2\)，则固定 \(u=b/v\) 可满足 (BP)。非零 \(b\) 本身仍是需要新证明的混合四阶见证；该重写不提供其正幅度。

[boundary-markov-audit.md](boundary-markov-audit.md) 的固定耦合 \(K_{2,3}\) 单元及 Riesz 原子扰动例排除了“DLR + 迹/全矩收敛自动继承条件独立”的形式推断；这些模型没有原题的固定三维临界几何。下一步需要的是正宏观间隔下真实边界条件均值的定量稳定性或固定非线性预测收益。

### 4.4 全部离对角核的正则性已经接通

[normal-extension.md](normal-extension.md) 及其 [独立复核](review-normal-extension.md) 给出：对原题的任意一个**已有实际固定幂场 law 子序列**，所有阶 \(n\) 都满足
\[
\boxed{S_n\in C^\omega(\operatorname{Conf}_n(\mathbb R^3)),}
\]
且原格点规范点核 \(c^n a^{-n\Delta}\langle\prod_i\sigma_{z_i}\rangle\) 在每个固定离对角紧集上沿同一子序列局部一致趋于 \(S_n\)。不用新增全尺度 (P)、Riesz 等式或连续旋转前提。

关键输入是该 law 子序列的固定物理环带二点界、全矩桥，以及原生坐标/对角反射商的正收缩。严格分隔一组标签给相应整组位移的全阶分布导数界 \(CA^m m!\)。一般坐标 chamber 的 suffix 与总平移组成基；随阶数变化的卷积 cutoff 将纯导数界转成混合阶乘界。

退化构型不能直接以满秩解决：非正方矩形四点的全部原生 cut 确为秩 \(11/12\)。但在每个退化点，原严格 cut 的张成空间含一条打破所有坐标投影相等的方向。该方向有共同横向参数上的解析半径；局部 Fourier 小量沿 Hilbert 值复条带经固定有限次三圆不等式传播，指数 \(\theta>0\) 与导数阶无关。因此从邻近 chamber 的联合解析性可传回退化点。原格点一阶 cut 差分再控制这条移动路径，消除点值识别的剩余缺口。

第八批 [contact-transfer.md](contact-transfer.md) 已去掉检测器额外的 (P)／无接触条件：任意已有固定幂 law 子列的高阶 connected 分布没有奇异接触，故若极限非 Gaussian，对任意四个固定非零非负 Schwartz 体场探针，其混合第四累积量均严格负。理由是 \(U_4\le0\)、完整 Conf 上解析且不恒零。该命题传播已有见证，不产生见证，不声称每个点值都严格负，也不给统一数值下界。

因此“已有 law 极限是否有全部离对角光滑核”不再列为独立缺口。第八批进一步完成稀疏子列的 Gaussian 配对接触分类与连续旋转转移。剩余正则性问题集中于复合插入的应力尺度归一化、微观有符号抵消及特殊共形响应。

### 4.5 真实边界信息预算及其不足

[boundary-response.md](boundary-response.md) 在实际有限对称自由盒中，用 DSS 的混号背景场比较证明：已揭示任意平面集合 \(T\) 后，再揭示 \(S\) 的条件预测增量满足
\[
\mathbb E\left|\mathbb E[X\mid\mathcal F_{T\cup S}]
-\mathbb E[X\mid\mathcal F_T]\right|^2
\le\sum_{z\in S}\left(\sum_x|w_x|G(x-z)\right)^2.
\]
更精确的逐步版本保留删去已钉点后的自由图二点核。条件 Doob 增量另有同一平方和作为 subGaussian 代理；允许至多 \(n\) 次仅根据已知记录作出的自适应查询。

对与平面保持正比例距离、用实际 \(\Gamma_R\) 规范的块，右侧至多 \(Cn/R\)。在实际无界记录尺度上，镜像块反射协方差有严格正下界，故 \(o(R)\) 次查询不能逼近完整微观平面预测。这个子序列论证只用临界 Simon 下界与 MMS，不要求 (P)、Riesz 或预先已有场极限。

在 (P) 下，固定幂场每一步的平方代价至多 \(C_fa^{2\Delta}(1+|az|)^{-4\Delta}\)；全部平面求和却给 \(Ca^{2\Delta-2}\)，不能满足 (BP)。若仅有一个 Riesz law 子序列，固定环带界仍给 \(o(a^{-2\Delta})\) 次查询的预测增量消失，并且首个单比特的 \(a^{2\Delta}\) 阶精确非零，排除所有揭示阶段统一更快的逐点幂。

这不限制一个固定光滑边界磁化，因为它汇总 \(O(a^{-2})\) 个自旋。要继续 (BP)，应保留已钉图的屏蔽或真实半空间的表面场响应；直接相加完整空间影响没有足够尺度。条件于粗磁化值会产生整体约束，不能未经证明继续按单纯外场 Ising law 使用 DSS。

### 4.6 完整接触与连续旋转已经转移

[contact-transfer.md](contact-transfer.md) 在任意给定实际固定幂 law 子列上证明
\[
S_2=dx\,[b\delta_0(d(y-x))+k(y-x)dy],\qquad
S_n=\sum_{\pi\ {\rm partial}}b^{|\pi|}\delta_\pi\otimes s_{R_\pi}.
\]
唯一可能的标量接触是 Gaussian 部分配对，三重碰撞没有质量；所有 \(n\ge3\) 的 \(U_n\) 全局绝对连续。对任意指定标签对，预极限总变差碰撞管有 \(C_{n,R}(\epsilon+a)^3\) 预算。有限图中独立推导的关键估计为
\[
|U_n|\le C_n\sum_{\pi:\{i,j\}\notin\pi}\prod_{rs\in\pi}G_{rs},
\qquad C_n\le n!2^{n-1}.
\]
仅指定偶对内部趋零、其余距离保持正间隔时，归一化 connected 点核保持 \(O(1)\)。尚未得到额外应力衰减阶。普通正规协方差正定与有限三角 Wick 的 OS 酉接口另经独审；没有宣称独立白噪声概率分解。

[rotation-transfer.md](rotation-transfer.md) 及 [独审](review-rotation-transfer.md) 已完成 peer 连续旋转长链的实际接入。实际块方差规范的每个 law 子极限，以及任意已有正幅度实际 law 子列，均 Euclidean 不变并有全部仿射平面多项式 RP。证明保留完整轨道谱、两支 Cauchy 延拓、坐标谱锥、点插入不变域、对小热余量一致的双指数实谱尾、有界 cutoff 和 \(3<4\) 角频归纳。该结论不识别不同子列的径向函数，也不产生原题固定幂非零极限。

### 4.7 实际融合点核与反射源形状

[fusion-response.md](fusion-response.md) 复用并独审 -2 unit 任意有符号源的普通 \(\ell^2\) 方差定理，结合三个共同分隔的原生整数法向，得到固定临界无限自由态的
\[
|\operatorname{Cov}(d_{ij}(x),d_{k\ell}(y))|\le C(1+|x-y|)^{-3},
\quad
|\operatorname{Cov}(d_{ij}(x),B_k(y))|\le C(1+|x-y|)^{-5/2}.
\]
每个固定阶的真实格点差分额外给相应距离负幂。它们没有场 law、(P) 或连续旋转前提。中心化外部两自旋后仅剩跨反射面的 Wick 配对，所以后一估计允许其内部也是最近邻。

已有 law 子列、共同三法向分隔的固定物理几何中，还有
\[
|c^2a^{-2\Delta}\operatorname{Cov}(d_{ij}(z),\sigma_u\sigma_v)|\le Ca^{3/2},
\]
及源侧固定 \(m\) 阶原始差分 \(O(a^{3/2+m})\)。外部两点分居源两侧时，不能直接使用这项共同分隔估计。

对距时间平面至少 \(\rho R\) 的空间键差源，
\[
0\le\|D_{12}(h)\|_\theta^2
\le C\min\{\|h\|_2^2,R^{-3}\|h\|_1^2\}.
\]
有界二维片源可降到 \(O(R)\)，三维体源仍为 \(O(R^3)\)。三维 \(r^{-3}\) 不能作绝对可和使用，也没有给 (N) 的有限上界。

### 4.8 实际热尺度的同迹响应

[thermal-trace-response.md](thermal-trace-response.md) 及 [独审](review-thermal-trace-response.md) 用实际 \(p=1\) 红外界和有限矩阵指数估计，控制
\[
K_{x,i}=\beta_c+\lambda N^{-2}b_{N,i}(x),
\]
其中 \(b\) 是固定 Schwartz profile 的共同 cell 平均，\(\lambda\) 是足够小固定有符号参数。相应自由穷竭存在，并准确等于原临界 law 上的绝对可和 Gibbs 指数密度。

任意逐点同迹剖面 \(\mathbf g,\mathbf h\) 满足
\[
\|\mu_{N,\lambda}^{\mathbf g}-\mu_{N,\lambda}^{\mathbf h}\|_{\rm TV}
\le C_{\lambda,\mathbf g,\mathbf h}N^{-1/2}.
\]
这个比较在完整微观配置空间上成立。统一 \(L^4\) observable 及所有固定阶能量混合响应也有相同误差，后者带明确 \(k!r^{-k}\) 常数。midpoint 与共同 cell 之间的 \(O(N^{-1})\) 余项已保留。无迹 profile 在这个窗口接近原态；非零共同迹可能有非平凡响应。没有据此扩大到 \(N^{-3/2}\) 窗口或构造应力张量。

### 4.9 原题的三项共同输入

[scalar-limit-reduction.md](scalar-limit-reduction.md) 及 [独审](review-scalar-limit-reduction.md) 证明：若存在固定 \(c_0>0,\Delta\in(1/2,1)\) 的非零**全部实格距**强 law 极限，则 (P)、全部 Schwartz 矩、完整标量 OS、完整 Conf 实解析、精确 dilation 和严格正振幅二点
\[
S_2(x,y)=A|x-y|^{-2\Delta},\qquad A>0
\]
均自动成立。一次固定选择 \(c=c_0/\sqrt A\) 即给单位规范。regularity 明确达到
\[
|S_n(F)|\le D^n\sqrt{n!}|F|_{12n}\le C(n!)^{3/2}|F|_{12n}.
\]
因此余下三项须针对同一个模型和同一个极限共同证明：非零固定纯幂 full law 存在、严格非 Gaussian 四阶幅度、全部合法高阶 Möbius 协变。二点与奇阶已自动满足对应共形式；高阶偶核的 inversion／特殊共形仍独立缺失。

### 4.10 中心接触余项与实际能量后裔已经接通

[symmetric-contact.md](symmetric-contact.md) 及 [root 独审](review-symmetric-contact.md) 已在实际临界自由态证明
\[
\|F_Q(k)-\kappa P\|\le C\sum_i(1-\cos k_i),\qquad
\kappa\ge\operatorname{sech}^4(6\beta_c)>0.
\]
因此 [Dirichlet 融合桥](dirichlet-fusion-transfer.md) 的条件输入已经关闭，中心 \(Q\)-\(Q\) 的 \(r^{-5}\)、\(Q\)-单键的 \(r^{-7/2}\) 及全固定差分是实际定理。先从论坛提纲与旧同步方差证明独立重建，后到达的完整 peer 源另在 [来源对照](review-symmetric-source.md) 记录，归属和时间顺序保留。

[energy-descendant.md](energy-descendant.md) 独立证明普通中心化能量的 \(r^{-2-m-n}\) 全差分层和完整 \(F_\epsilon\preceq C/\vartheta\) 谱界。有限逐配置展开给
\[
d_{ij}=H_{ij}+L_{ij}E,\qquad L_{ij}=\tfrac12(D_i^--D_j^-).
\]
于是前向 \(d\)-\(d\) 上界改进为 \(r^{-4}\)，\(d\)-单键为 \(r^{-3}\)；移去这个明确一阶标量后裔后的有限程 \(H\) 恢复中心指数，并保留同一个 \(\kappa\) 接触余项。各式是上界和受控分解，不宣称慢标量项非零或有精确幂律。

实际光滑体源的正间隙范数平方预算目前仍是前向 \(O(N^2)\)、中心或改进源 \(O(N)\)。进一步只乘一个规范常数不改善 N/F 的响应—范数比。可接续的实际目标是比这个 Dirichlet 预算更强的有符号抵消，且必须同时控制非零 packet 响应。

### 4.11 精确源实现的兼容性与接触噪声

[source-compatibility.md](source-compatibility.md) 证明：中心逐点无迹、精确前向实现也逐点无迹、消去指定中心标量 Hessian，这三个条件不能由非零 \(\ell^2\) 三方向 profile 同时满足。两个条件的有限解仍明确存在。准确实现 \(g_i=(h_i+\tau_i h_i)/2\) 保持原随机变量；再去迹则引入实际标量能量。对非零固定光滑 Hessian 消去形状，这个误差满足 \(|Ee^{itR_N}|\le e^{-ct^2N}\)，任意确定性中心化后均不紧。这个结论不排除完整张量或其他改进。

[contact-noise.md](contact-noise.md) 证明 \(\mathcal Q_N=N^{-3/2}\sum Q(x)\delta_{x/N}\) 强 \(\mathcal S'\) 紧；每个子极限 \(\mathcal Q\) 的 law 都有 \(\mathcal Q=Y+W\)，其中 \(W\) 是方差强度 \(e^{-24\beta_c}/(2\cdot12^3)>0\) 的无迹 Gaussian 白噪声，并与 \(Y\) 独立。沿任何已有 \(\Delta<3/2\) 的固定幂自旋 law 序列，\(W\) 还可与整个联合剩余场 \((\Phi,Y)\) 独立。故这种规范的键涨落不能由整个自旋极限确定可测地恢复。

核心噪声证明不需 HQ；有限周期区块的条件特征函数给有限维 Gaussian 协方差余量，再证明全场去卷积正定。它没有识别剩余 law，也不自动继承预极限的二阶矩等式。普通白噪声对严格分离反射支撑贡献零，所以它不是 N/F 的正幅度来源。

### 4.12 正源尺度路径的剩余结构

[review-endpoint-progress.md](review-endpoint-progress.md) 及两份独审给完整有限倾斜的正确中心算子、显式奇源数预算和任意粗糙远端非负 \(\ell^1\) 源的磁化比 \(O_{a,Z}(1/\log N)\)，根窗口 \(N^a\)、\(a<1/36\)。旧 pair/bridge/regular-annuli 输入、并行增长源数结果和更强 Gaussian-profile 旧定理的归属均明确，不把 static resolvent 当作尺度流。

对局部 \(C^1(\ell^1)\)、方差一的正源路径，还需 score \(a_\tau\in L^2(\nu_\tau)\) 及统一 \(EY_{a_\tau}^2\) 界。此时 \(|\partial_\tau\log M_\tau(z)|\le C_z\sqrt{B_\tau}\)，\(B_\tau=3-EX_\tau^4\)。绝对可积条件 \(\int\sqrt{B_\tau}<\infty\) 必把同一个 scalar 推向方差一 Gaussian。要兼顾非 Gaussian 正缺陷，应找中心 score forcing 的有符号 primitive、抵消，或相对于正极限 profile 的差。对正总缺陷直接寻求可积性不是所需路线。

### 4.13 原配置 Gaussian 接触减项与实际慢谱

[contact-law-response.md](contact-law-response.md) 已将接触减项实际构造为
\[
 R_N=P_{T_N}\mathcal Q_N,\qquad D_N=(I-P_{T_N})\mathcal Q_N,
 \qquad T_N\to\infty,\quad T_N\le\log(2+N).
\]
沿全部实尺度，D_N 强 S′ 收敛为独立白噪声，平方 UI；其强度 τ∞≥2τ>0，余下预极限二阶预算为 q∞=ν({0})。ν 是实际 heat-bath 生成元的涨落谱极限，κ_T=∫e⁻²ᵀλν(dλ)。对任何预先给定、N³λ_N²→0 的磁化规范还可共同选慢时间，保留每个已有联合 law 的完整独立性。

原场平方 UI 当且仅当 R_N 的平方 UI。q∞=0 足以闭合原偶键场 full Gaussian law 和二阶 UI；q∞>0 本身既不证明非 Gaussian，也不证明 UI 失败。固定 T 创新的全部矩不能直接传到趋无穷的 T_N。

当前需检查实际低动力谱质量的一致消失或 R_N 的尾。[独审 §8.1](review-contact-law-response.md) 给出具体充分入口：在局部动态松弛成立时，演化协方差的绝对 ℓ¹ 尾对 T 一致紧，或演化谱在原点的共同连续模。仅有 0≤F_T≤F_Q、有限能量和局部松弛还不够，抽象二阶校准已保存。DR47 是有限条件乘积 Poincaré，不是临界谱隙。

固定正间隙下，D_N 先作正侧 cylinder 局部化，其线性分离配对和平方 OS 范数才合法地超多项式消失。这保持给定幂次规范的分离线性数据，不改善原 Q 的 O(N) 平方 OS 预算。P_TQ 通常是非线性准局部量，指数化它不能直接当成原最近邻源变形。

### 4.14 非线性接触与固定实 tilt

[nonlinear-contact-response.md](nonlinear-contact-response.md) 在实际有限周期条件投影 X=M+Σξ 上给全阶条件累积量 C_m，确定界 ||C_m||∞≤C_mN^{3−3m/2}。真正外部有限 tilt 的 action 为 tM+Σ_{m≥2}C_m(t,...,t)/m!。二次随机截断 tM+V(t,t)/2 的 TV 误差 O(N⁻³ᐟ²)，三次截断 O(N⁻³)，均在固定实参数紧集一致。

外部 cumulant 的准确分拆保留全部局部接触。彼此正间隙的紧源各插一次时，混合接触块精确为零，全部多线性响应保持；同源重复插入不适用。二、三阶与纯 M tilt 的响应差已趋零，不因此假设每个原响应自身有极限。

第十批将四阶的 E[(F−EF)(V−EV)M_kM_l] 留作尾部目标；第十一批已由 [FC4](fourth-contact-response.md) 的全 Lp 接触界与 p≈log N 插值无条件关闭，误差 O(log N/N)，并未证明残余平方 UI 本身。旧 UI 与统一四阶矩仍是有效充分条件；一般第五阶及更高阶还需相应残余乘积尾，不能以高阶局部 C_m 的小量替代。参考 law 的 V 自平均也不允许在固定实 tilt 中将随机 V 换成常数；即使全部参考矩收敛仍失败的稀有事件校准已保存。

### 4.15 固定偶局部混合的新临界输入

[even-local-mixing.md](even-local-mixing.md) 从 Ott–Velenik 有限图 Lemma 2.3 的奇子集分割、四个 FKG 比较及 G≤Cr⁻¹，证明每个固定 bounded even cylinder 的协方差 O(r⁻²)。固定有限源的自由穷竭足以进入临界态，没有使用论文的次临界 OZ 结论。

双点条件协方差是十个外邻自旋的固定偶函数，因而
\[
 \|V_N(h,g)-\tau\langle Ph,Pg\rangle\|_2\le C_{h,g}N^{-1}.
\]
实际二、三阶响应差由此改进到 C||F||∞N⁻¹。第十批的四阶同率结论带额外统一四阶矩前提；第十一批 EM/FC 另给无该前提的 O(log N/N)，见 §4.18。固定局部常数仍不能无检查地传到宏观 M、增长支撑 Walsh 展开或整个 P_TQ 轨道。

### 4.16 张量滤波、实际 Gram 与扩大源

[tensor-spectral-response.md](tensor-spectral-response.md) 证明消去全部小动量 on-shell Hessian 的有限正向线性滤波必同时消去迹零零频源；保留零频而在 |p|≈N⁻¹ 作固定消除，至少需要一阶物理系数矩 cN。有界质量、o(N) 支撑的这类滤波被排除，一般增长支撑的实际 Gram 回归仍允许。

普通 Fourier 投影会将白接触变为非局部核；原生有界矩阵谱投影通常不收缩实际 Gram 范数。实际逆二阶自然截断虽在 OS 中收敛，普通方差却 ≍M³。对有界原生滤波，现有 trace 谱尾 O(ε⁵) 仍只给 O(N) 平方 OS 预算。

-2 最新纤维矩只给逆三阶谱的一致有界，AJ 显式纤维否定由此推出 UI。有限平滑窗误差 CN/L² 与 log cutoff 的 o(N) 有效，但后者支撑扩大到 NR_N。全平面 signed response 的改善是 o(ν_N√N)，不自动保持预定紧源的响应。下一步应估计特定偶通道的实际 Schur/Gram 残差和有限源成本，或直接证明投影移除部分对所需 scalar packet 的响应小量。

### 4.17 原接受历史的正四点证书

[positive-response-transfer.md](positive-response-transfer.md) 保持原根与 partner 源权。若 h 是独立增强完整簇的相交概率，r 是原两 current 响应，μ=1_disjW²P、μ(1)=1−r、J=∫logW dμ，则
\[
 r\ge[h-2J]_+,
\quad
 2J=(1-r)\left[D_{\rm KL}(\widehat P\Vert P(\cdot\mid\mathrm{disj}))
 +\log\frac{1-r}{1-h}\right].
\]
熵式只在 r<1 使用；r=h=1 的有限图情形直接处理。归一接受律与独立律的 TV 恰为 h；源平均实际两步删除律（含墓地）与独立完整簇律的 TV 也恰为 h。已有端点近独立不能提升为完整簇近独立。

同一个完整 Gaussian 源和固定热时间下，peer 的线性热证书已接为
\[
 \delta_N\ge c_\chi t^{3/2}b_N(t)
                      [h^-_{N,t}-2J^+_{N,t}]_+,
 \qquad b_N(t)\ge\mu_*-Ct.
\]
先固定有限源穷竭外部自由盒，再去源截断，最后尺度极限；h⁻、J⁺用该顺序的 liminf/limsup 定义，不假设无限簇配分商存在。可尝试在真实接受历史中用 PR9 的确定性 Green 相互作用界控制 J，或构造同一热根律下的原两电流正连接。两项目前均没有足够的实际尺度估计。

固定根增强 IIC 无限重叠不提供 O(N) 根距、原 Gaussian partner 的热交叠；plane-source 小接触尾转接到 bulk 源仍需似然尾 UI。这些来源是后续入口，不是上述正括号已成立的证据。


### 4.18 固定偶局部全矩与四阶接触已关闭

[even-moment-response.md](even-moment-response.md) 在原临界自由态证明：最高偶 Walsh 次数 d 的固定局部平均、系数 |a|≤LN⁻³(1+|z|/N)⁻⁸，满足
\[
\|Y_N-EY_N\|_p\le CL[p/N+p^{d/2}/N^{3/2}],\qquad p\ge2.
\]
双副本 allocation 与同一个 Gaussian 多项式比较使常数独立于 p；二次 chaos 给 N⁻¹，高次给 N⁻³ᐟ²。没有假定 Ising hypercontractivity。实际十外邻 V 用 d=10，取 p≈log N 并结合 ||M||₂≤C、||M||∞≤CN³ᐟ²，得到 E|V−EV||M_kM_l|=O(log N/N)。

[fourth-contact-response.md](fourth-contact-response.md) 的完整 6+3+4+1 五变量总累积量分拆因此给任意 bounded exterior F、任意固定重复或重合 Schwartz 源的四阶响应差 C||F||∞log N/N。这更新 §4.14–4.15 的旧尾部接续状态，并不证明原 M 的平方 UI 或四阶矩。第五阶含三个 residual，现有插值不再消失。

仅凭这些 norm，log 损失不能自动去掉：Gaussian 平方罕见事件有匹配抽象累积量。另一个 e⁻ᴺ 事件例子甚至满足全部 Cp/N 接触矩和参考态所有固定矩收敛，有限实 tilt 仍区分随机 V 与常数 V。两个例子均为非 Ising 校准，不是实际临界模型反例。有限 tilt 的随机 Hessian 仍需保留。

### 4.19 最大接触的局部 score 层次

[slow-spectrum-response.md](slow-spectrum-response.md) 以实际 Hψ 的局部积分分部证明固定偶局部 score 的有限程二点协方差、Gaussian 白噪声 full law、全部 Schwartz 矩与固定阶 N⁻¹ 误差。有限 Gram 投影的零交叉 Stein 系数给其与 residual 的联合独立性，不依赖 raw Q 高矩。

实际正谱矩
\[
m_n=\tfrac12E[r_0a_q a_{H^{n-1}q}]
=\int\lambda^n\nu(d\lambda)
\le7\|q\|_\infty^2\,14^n n!
\]
均是有限局部 Gibbs 期望；有序更新词控制支撑，额外高一阶矩处理弱谱收敛的尾。G_{ij}=m_{i+j}、v_i=m_i 给 τ_d=vᵀG†v，且 τ_d↑κ−q∞。所有有限偶局部 score 家族的最优预算不超过同一 τ∞。

充分慢 d_N≤log N 的 P_{d_N}(H)Q_N 抽出全部 τ∞，保留全部固定混合矩，紧支正间隙中逐尺度精确 OS-null 与线性响应。给定 N³λ_N²→0 规范后再进一步放慢，得到与已有(Φ,Y)联合极限独立。该选择不宣称适用于所有任意慢规范。

真正未证的量现可直接写成
\[
q_\infty\le\kappa-2\sum c_i m_i+\sum c_ic_jm_{i+j}.
\]
需要实际系数或区间数据使右端趋零。阶乘界和正耗散本身允许非零零原子；raw/residual 高矩仍未得，应力 OS 预算也未改善。

### 4.20 原接受相互作用的高分支剩余

[accepted-interaction-response.md](accepted-interaction-response.md) 直接在每个最大度六有限简单图证明低诱导分支比例完整分量的大小指数矩≤C||w||₂²/V_H。实际 d_H(v) 权同时控制边界 collar 与前向树槽位，循环 excess g≤2B+1 和 τ≤binom(n−1+g,g) 由小分支权吸收。先前同行的 activity 和低分支类别归属保留；有限图、任意源和原接受 J 的新量词分别重建。

接受边缘 μ_K≤Q_H 与 log W≤6β min(|K|,|L|) 给至少一个低分支分量的 J 成本≤C||w||₂²/V_H。原 Gaussian 下该比≤C/χ_floorN≤C/N，所以 §4.17 的热证书可在 O(N⁻¹) 下限制到两个诱导分支比例都大于固定 ε 的完整接受历史。该部分的严格正括号仍未证。

实际两点占据支配 μ_xy(z∈K,u∈L)≤p_x(z)p_y(u) 也成立；直接以原 G 覆盖全部删域 G 的 Green 平均却留下外半径 logarithmic loss。没有从这个增长上界推断 J 发散。未加接受权的两步概率只有 P₂(low)≤δ+C||w||₂²/V_H，δ 不能漏。

边界单边、P₃ 的根、K₄ 的诱导圈和度六根分别否定四种可能的简化，见明确标注为作者自查的 [accepted-graph-audit.md](accepted-graph-audit.md)。这些失败用于维护实际有限图量词，不是原定理或题面的反例。

### 4.21 零谱质量的真实边界实现

[spectral-coercivity-response.md](spectral-coercivity-response.md) 已证明
\[
v_R/R^3\to\tau_\infty,\qquad
q_\infty=\inf_R[\kappa-v_R/(R+1)^3]
=\lim_R R^{-3}\operatorname{Var}(E[A_R\mid\sigma_{B_R^c}]).
\]
同一密度等于原中心键块和 Q_R 的边界预测密度；半权跨边壳层的方差另有 CR²log R。固定块条件 Poincaré 只按先 N、后 T、最后 R 使用；固定内部局部 score 的最大性给反向夹逼。旧 SS60 的密度极限现已存在并识别，零值仍未证明。

真实单大块创新有条件特征函数 Gaussian 极限、平方 UI 和对任意已有外部 law 的渐近独立。不能由固定 score 的全矩通过 L² 逼近推真实创新全矩；边界预测自身也未得 square UI。两次棋盘条件方差给 τ∞≥sech⁴(6β_c)，不同快速预算只能取最大值。

当前准确剩余量是 SB49：
\[
\sum_{j=1}^{6R^2}E\operatorname{Cov}
(A_R,\sigma_{z_j}\mid\sigma_{z_1},\ldots,\sigma_{z_{j-1}})^2=o(R^3).
\]
有限能量使它与真实 Doob 预算、p_R=o(R³) 等价到常数。例如 O(R²log R) 足够。DSS 配合原 G≤C/r 只给 O(R⁶)，比已有 O(R³) 还弱；奇偶消去不能越过混号 pins，固定局部常数不能用于增长支撑的 m_R。

### 4.22 受支配实倾斜已经闭合的范围

[dominated-contact-response.md](dominated-contact-response.md) 用 defect 的规范化 C4 比较及一般偶 Walsh 的准确 Fourier majorant，将 EM 的全 Lp 两尺度界推广到有限自由 signed 耦合 |κ_e|≤β_c 及其自由体积极限，系数衰减可为任意固定 q>3。常数不依 p、N、耦合与有限选点集合，不假定 signed FKG。

当原物理 tilt 的全部边满足 |β_c+Σ_j t_j b_j(e)|≤β_c 时，实际倾斜 law 下的原条件 log action K_N(t) 方差为 O(N⁻²)。真实外部边际 P 与纯条件均值 tilt Q 的双向 KL 均为 O(N⁻²)、TV 为 O(N⁻¹)。原创新另有均值 v_{N,t}t、协方差 v_{N,t} 的条件 Gaussian 近似，所有固定条件混合矩误差 O(N⁻¹)。这由真实 tilted-law 输入支付；不是从参考全矩推出指数倾斜等价。

压力差准确为 E_tK−D(P||Q)。改用零倾斜确定接触时，现有漂移界仅给 O(N⁻¹ᐟ²)，但不降低归一化边际的 TV 率。纯无迹物理源的绝对系数总和为零，而该临界支配条件迫使每项非正，故非零纯无迹 tilt 不在区域内。一般张量实倾斜、任意高阶零点响应仍未闭合；单侧实估计不能直接任意求导。

### 4.23 原 native 完整非线性预测与恢复缺口

[nonlinear-prediction-response.md](nonlinear-prediction-response.md) 在同一真实自旋 reveal history 保留实际正线性增量，证明
\[
\|P_U f(X)-P_T f(X)\|_2^2
\le {\rm Lip}(f)^2\|P_U X-P_T X\|_2^2,\quad T\subset U,\quad X=\sum v_x\sigma_x,\ v\ge0.
\]
允许共同混号 pins、基于既见记录的适应性查询和独立几何选集。有符号 probe 必须保留正包络；任意线性 score 的 sigma 代数不享有此定理。

3.3.2 的原 native 预测输入现给完整 Lipschitz 磁化 posterior 预算 θ_N=2δ_N−δ_N²，一维平均 W1≤C[θ_Nlog(e/θ_N)]¹ᐟ⁴，固定 k 的 posterior 幂矩方差≤C_kθ_Nlog(e/θ_N)^{k−1}。native 是原 first-current odd-edge 带根完整分量；重复 marks 和孤立根保留，spin 样本与其几何独立。

一个实际一致正的非线性预测或决策收益足以给原 δ_N 正下界，其存在仍未证。实际 G 上界给独立选择的 o(N) 微观 spins 信息消失，且六顶点 NN 树的原最优线性 score 可完全恢复正 X 的均值，却损失 |X| posterior 256/24057。需要真正集体的 native witness 或严格的完整边界恢复差；单个均值恢复不能冒充 CP17 的非线性恢复。一般 Schwartz 源没有自动的固定 Gaussian 正包络。

### 4.24 局部删域消息与准确背景换测度

[accepted-domain-response.md](accepted-domain-response.md) 证明有限零场正耦合单调变化下的锐边缘界
\[
\|\mu_J^A-\mu_{J'}^A\|_{\rm TV}
\le\tfrac12\sum_{\{a,b\}\subset A}[G_J(a,b)-G_{J'}(a,b)].
\]
逐点插入把 log W 精确分成直接 K–L 的 log cosh 和至多六邻点偶消息比。后者由真实部分域 E_i 中的 Δ_i^L=G_{E_i}−G_{E_i\setminus L} 控制；森林上精确只有直接边成本，长圈保留 t^ℓ 衰减。

沿同一确定背景链，实际删边平方预算为 Σ_kΣ_pairings d_kC_ij d_kC_kl≤Q_initial−Q_final，四源相同给 Σ_k(d_kV)²≤(Q_initial−Q_final)/3。隔离被删顶点要保留 Σ_Lw² 和 2Σ_Lw⁴；平方和不提供无步数因子的总降幅。

同域时 E_{Q_D^y}[G_D(a,b)−G_{D\setminus L}(a,b)] 恰为 −κ4(M_D,σ_y,σ_a,σ_b)/(2F_y^D)，a≠b。原接受第二分量却按最终 D=H\K 抽取。转换到部分 E_i 的 Q 律会多出 1_{L∩A_i=∅}W_{E_i}(A_i,L)²，其中 A_i=K∩E_i。这是 AD45 的准确换测度，不可删去。所缺为该额外权的递归可积估计及局部 probe 到原四源的共同预算。

新的上界与低分支 O(N⁻¹) 剔除兼容，高分支接受平均仍未控制。条件互信息零而 W>1、域增加可使删域差增大或减小、相邻高分支立方体可有面积级逐记录成本，均已有有限反例。它们不决定原临界接受平均的尺度。

### 4.25 有限实得分响应与原键源的残余尾

[ST1–ST40](score-tilt-response.md) 已证明固定局部 Gram score 的 decorated 实/复 Laplace，
原题规范下有限个固定 residual/spin 测试的 C² 误差 O(N⁻¹)、BL O(N⁻³ᐟ⁴)；
充分慢局部层数保留全部快速谱的实响应，但不保留任意增长层的固定速率。
完整配置 TV 的 Gaussian 平移极限一般为正，完整格点场可解码全部自旋。

原键源 \(F_N=D_N+R_N\) 的明确待证输入为
\[
 \sup_N E\exp\{(S+\eta)|R_N(g)|\}<\infty
 \quad(S>0,\eta>0).
\]
若成立，ST31 给有限实压力 Gaussian 接触分离与粗测试比较，
固定层速率 \(N^{-\eta/(2S+\eta)}\)；当前无条件结论仅允许
\(M_N=o(\log N)\) 的增长 residual 截断。
二阶有界、所有 score 矩及弱独立均不证明上述指数尾。
三维绝对 IR 包络的算符范数增长如 N¹ᐟ²，故一维加权行机制不能未经补强直接移植。

### 4.26 真实相对边界恢复

[BR1–BR41](boundary-recovery-response.md) 给无 shell 误差的
\(v_{mL-w}=m^3v_{L-w}+\bar g_{L,m}^{(w)}\)。
完整 star 的隔层得分严格改进每个旧固定块证书；
一层尾项为
\(\operatorname{sech}^4(6\beta_c)[L^{-2}-11/(7L^3)]\)，L≥2。
三层隔网另有面积级增益，但分母不同，两式可取最大不能相加。

固定块的实际边界平均现有 free/wired 有限区间；
published critical uniqueness 只给固定 R 后外盒极限，不供同步增长速率。
写 \(r_L=\kappa-v_{L-w}/L^3\)、\(\theta_L=(r_L-r_{2L})/r_L\)，
除有限步归零外，
\[
 q_\infty=0\quad\Longleftrightarrow\quad
       \sum_{j\ge0}\theta_{2^jL}=\infty.
\]
新绝对增益沿倍增可和，尚未满足该相对判据。
下一步需要实际隔层预测中超出局部完整 star 的可观察方向及其可控制 Gram 代价，
或有限证书中尺度稳定的比例恢复；局部唯一性加协方差算子有界仍不足以控制集体预测。

### 4.27 原接受好历史中的奇图和短桥成本

[AC1–AC27](accepted-cost-response.md) 将扩充内部记录的原 W² 接受律
准确提升为两 sourced currents 不连接实验。
合法总奇偶图下的正偶支撑受原边 Bernoulli 3/16 支配；
固定点偶分量尾不损失逆接受概率。
对 \(0\le f\le C(K)\)，保留真实原源、partner 和接受因子，已有
\[
 \int f\,1_{G_\varepsilon^c}\,d\mu\le\varepsilon(1-r).
\]
\(G_\varepsilon\) 的阈值依赖 \(\log(1+C(K))\) 和位置；
未证明统一 O(log N)，也未依赖 E|K| 有界。

因此只需继续估计 \(J_{\rm good}=\int\log W\,1_{G_\varepsilon}d\mu\)，
使 \(h-2J_{\rm good}-2\varepsilon\) 有正余量。
ladder 精确反例说明偶分量全是单点仍能有线性 log W：
奇路径几何和潜在短桥总数必须在原接受平均中控制。
不能通过更好的单簇偶尾、固定根占据单调性、忽略 W² 或改变部分域实现来跳过。
晚到原 reserve 容量接口值得独立全文研究，但当前未合并为新的原四阶定理。

### 4.28 完整后验主信号与原 native 恢复

[PI1–PI30](posterior-information-response.md) 对完整 erasure 与全坐标匹配 Gaussian
记录给 C4 hybrid 及完整后验值的概率尾。
实际 Gaussian 自旋目标在所有实 N、
\(\alpha_N\to0,\alpha_NN\to\infty\) 上，有限 Lipschitz 后验向量经
\(\sqrt{\alpha_N}\) 归一后在任意固定 Wp 距离接近。
它没有给全统计实验 TV，也没有给 raw/Hermite 次数尾。

完整 Gaussian 通道有 \(q_{N,G}\ge c\alpha\)，原 native 坐标删除的真损失满足
\[
 \mathcal L_N\ge q_{N,G}-(2\delta_N-\delta_N^2).
\]
尚缺对 \(\mathcal L_N\) 的实际上恢复估计，或原 native 可测的集体非线性正见证。
完整 product 实验之间的比较本身不生成 Binder 正性。
零耦合稀疏例在所有 likelihood 矩趋一时仍有
compound-Poisson/Gaussian 的信号归一后验分歧，准确定位相对小跳条件。

本批仅控制 \(\sqrt\alpha\) 主阶；
对扣除完整最佳线性 score 后的 \(\alpha^{3/2}\) residual 需要另行估计。
晚到每个固定奇次数的 SQ Binder 预算常数依赖次数，
不能与 PI 自动交换次数、全实尺度和信号归一极限。

### 4.29 完整后验尾的两个已证窗口与原正见证

[PT1–PT31](posterior-tail-response.md) 给完整 Gaussian 后验的真实三次多项式
\[
 P_3=n_1+n_3-n_1\ell_2,\qquad
 E_{\rm actual}|M-P_3|^2\le CQT^2,\qquad T\le10^{-2}.
\]
任意固定 m 的次数 \(2m-1\) 近似仍使用同一阈值，但此处 \(C_m\) 未给增长界。
全线性消去后的三次 Schur 下界保留 \(1/3!\) 和全部重复标签。
同一 SQ、原正 Gaussian 源上
\[
 (P_G-q_{1,G})/\alpha^3\le C[\delta_R^{2/3}+\alpha^2L_R^2],
\]
完整 erasure 再加 \(C\sqrt{L_R}/(\alpha R)\)；其最佳 mask-adaptive 线性能量至少为
完整 Gaussian 的线性能量。取 \(\alpha=L_R^{-2}\) 得观测数发散的完整记录界。

晚到 peer matched-reference/strong-channel 链已另行完整核读，见
[batch14 late screen](../input/batch14-late-screen.md)。它以实际 Fisher 的线性消元和
\(\operatorname{Tr}K^3\le C\alpha^3\) 控制匹配参考，得到每个固定小正 α 的完整尾：
先固定次数 m，取同一 SQ 中 \(\delta_R\to0\) 的尺度子列极限，再令 m→∞。
这关闭了该固定强度的完整后验能量接口，未构造小缺陷序列或正下界。
§4.28 所留“完整次数尾”按这个已明确的范围更新，CP17 的原全部量词仍未得到。

下一步需在相同原记录和源规范中获得正 \(\alpha^3\) 非线性增益或等价的实际正响应。
继续改善完整记录上界本身不会产生所缺下界。晚到定性界也不自动替换为任意 α_R 日程。

### 4.30 可增长奇次数与 native 的主阶线性损失

[OP1–OP30](odd-prediction-response.md) 给
\[
 D_m/(\alpha^3V)\le e^{Cm^2\log(m+1)}
       [\delta_R^{1/(m+1)}+R^{-1}]
\]
及完整原 mask 基数余项
\(V(\alpha W/\lambda)^{2m+1}/(2m+1)!\)。
在同一 SQ 的小缺陷子列上，
\(m^3\log(m+1)=o(\log\delta_R^{-1})\)、
\(m^2\log(m+1)=o(\log R)\) 允许次数增长。
稀疏基数窗口与 PT 的稠密弱强度窗口分别保留。

原 native 硬记录仍有后验上界 \(2\delta_R-\delta_R^2\)，完整 erasure 的线性下界为
\(c\alpha/(1+\alpha)^2\)。二者耦合后，平均线性删除成本至少为其差。
当 δ_R=o(α) 时，此成本为主阶 α，远大于所需 α³。
相对各自最佳线性空间的非线性增益并不随删除单调，原四自旋星图已准确示范。
不能通过完整记录线性正交化而不检查 native 可测性。

待证对象应直接是原 current 独立选址、新鲜自旋实验中的 native 可测正见证，
连同正确线性基准下的协方差与范数预算；或可代替该见证的原几何平均。

### 4.31 原 reserve 已支付浅层，仍需深层和偶消息

[NR1–NR24](native-recovery-response.md) 在原两 sourced currents、不改源/partner/标记、
未归一 \(\mu\) 的 law 上证明
\[
 \int(e^{Y_\eta}-1)\,d\mu=r-r_\eta.
\]
原奇边取两色并集，双奇也强制开启；双偶边准确 OR 分解为 base/reserve。
目标完整 base 分量删去后，第一次进入的 cut 未读性给上述等式。
最终内部记录的独立 η 抽稀进一步给
\[
 \int T_D\,d\mu\le c_Dr,\quad c_0=\tfrac12,\quad
 c_D=(D+1)^{D+1}/(2D^D)\le e(D+1)/2.
\]
小偶分量本身不控制该距离；一般路径 law 也确需随深度增长的成本。

与原 AD 插入、AC 坏历史成本接合后，准确剩余为
\[
 r\ge\frac{[h-2\mathcal R_{D,\epsilon}-2\epsilon]_+}
              {1+2c_D-2\epsilon}.
\]
\(\mathcal R\) 是原好历史中深层直接接触加全部 AD 偶消息的非负平均。
D、ε 须先固定，再寻找分子严格正的实际尺度预算。
AC 原混合尾不能自动增强成任意固定奇偶纤维尾；浅层两侧取并需保留因子二。
完整 W² 和原部分域实现继续保留。

### 4.32 真实无迹压强：小 Gaussian 核与一次实际消去

[RR1–RR51](residual-recovery-response.md) 证明同原 G 的辅助有符号 Gaussian 核
\(\|K_N^G\|_{\rm op}=O(N^{-3/2})\)、Hilbert–Schmidt 平方 O(1)。
一般 Gaussian 梯度恒等式需要 \(d_x\varphi_x^2\) 对角补偿，不能照搬 σ²=1。
自由铁磁四环的原方差严格大于同协方差 Gaussian 方差，排除常数一压强支配。
原模型仍须两符号实际倾斜方差超额的加权积分预算；零倾斜的固定矩不足以给出。

原 Gibbs 条件于全部奇自旋，偶自旋独立，故
\[
 0\le\log Ee^{tF_N}-\log Ee^{tE[F_N\mid\sigma_{\rm odd}]}
 \le3t^2\sum_e b_{N,e}^2.
\]
这是每个相同实参数（含端点）的准确预算。零 star 和校正误差为 O(N⁻¹ᐟ²)，
六点 Walsh 展开留下原奇边缘的二次加四次源，四次系数为负。
该多体边缘不再是原近邻 pair 模型；下一次条件独立不能未经新证明重复使用。
待证原 ST residual 指数界可以沿倾斜方差或真实奇边缘源推进；
尚未由此消去热浴慢谱原子、得到非零应力幅度或完整 Ward 共形结论。

### 4.33 真实实倾斜的一层条件接触已闭合

[MT1–MT42](metric-pressure-response.md) 与 [完整非作者复核](metric-pressure-review.md)
在原临界无限自由态、全部实 N 下给
\[
 \log\mu e^{tF_N}-\log\mu e^{tM_N^0}
 =\tfrac12t^2\chi+o(1),\qquad \chi>0,
\]
固定实参数紧集上一致。未知预测权通过完整配置的弱多体 DLR 核处理，
含全部跨盒势；在真实混合倾斜下重新证明 V 自平均，未使用待证的 M 压强界。
全部奇记录的两个倾斜边缘 TV 趋零；完整配置 TV 在非零 t 时趋于正 Gaussian 平移值。

仍需控制真实奇边缘二次加四次源的两个符号实压强，或实际倾斜预测方差的累计预算。
J_N(t) 已在真实倾斜下趋于常数于 L2，但与未有界 M_N 的交叉协方差仍保留。
不能对实压强差极限未经控制求两次导数；局部规格趋于原态不推出全局源的压力有界。
MT 的同一原 law 线性磁化例准确排除后一推断，但不反驳无迹应力目标。

### 4.34 三点正幅度成为一个带完整接触控制的平方能量目标

[TE](three-pin-response.md) 采用 peer TP 的三针 observable 与 SB 的同 SQ 空间预算，证明
\[
 J_3-C(\delta_R^{1/3}R^{-1/2}+R^{-3/2})\le K_3\le J_3+C/R,
 \qquad J_3=\frac{\int Z_R^2\,d\nu_R^3}{6r_R}.
\]
三针回归的正系数来自实际两背景条件化及 DSS 半跃迁；非线性增益是两个完整背景类
半跃迁差的平方，不假定该差的符号。所有重复特征、隐藏源碰撞与尾部都有预算。
能量测度子极限绝对连续；连续平方核识别仍以 TE26 的局部一致核收敛为明示前提。

[NL 原端点极化连接](three-pin-native-link.md) 将有限图的单隐藏源第四核表达为原
sourced-plus-vacuum 固定端点删除协方差平均；实际无限态按 fixed R 的自由外盒先取极限。
它没有创建新的无限非局部分量 law，也没有替换成单 current odd native law。
待证的是在原模型上使 J_3 或等价 K_3 保持严格正的机制；
下界常数乘 δ_R² 及上界 δ_R^(2/3) 自身不产生正 δ_R。

### 4.35 原双电流二次删除预算仍缺真实似然权

[NW](native-witness-response.md) 与 [独审](native-witness-review.md) 给原 Q_X 上
\[
 E_{Q_X}B_C(i,j)=-\kappa_4(X,X,\sigma_i,\sigma_j)/(2V),
\]
\[
 E_{Q_X}[q(C)^2+\|\sqrt q B_C\sqrt q\|_{\rm HS}^2]
 =2F^{\mathsf T}qGqF/V.
\]
同 SQ 固定 N 后的原自由外盒 limsup HS 平均为
\(O(\min\{\sqrt\delta,(N^2/\lambda)\delta^{2/3}\})\)。
这控制明确 Gaussian covariance 参照的 KL；真实 Ising 输出需要其自身
\(D_C^2\) 似然权，删除分量内的 alternative 是纯噪声。
hard-minus-Gaussian 的避免集负平方项不能省略。

原 native 在完整 Gaussian 之后的额外信息，在有限原实验中被界为初始
\((2\delta-\delta^2)V\) 加真实指定命中子和的累计正漂移。
正漂移或受限曲率符号、实际 χ²、无限 native 定位后的所需统一界均未闭合。
原 Q_X 三次访问的链界只是后续候选；不同 double-vacuum root law 的结果不能直接移入。

### 4.36 固定稀释核的优化树成本替代裸深度，余项仍为原平均

[AG](accepted-depth-response.md) 保持 NR 的原未归一 W² 接受测度，
在固定 η 下可按最终记录自由优化门束树。令
\(\mathcal L_\eta=\min_\tau(T_{\rm all}-T_\tau+\Lambda_\eta(\tau)/a_\eta)\)，则
\[
 \int(e^{a_\eta(T_{\rm all}-\mathcal L_\eta)}-1)d\mu\le r-r_\eta.
\]
与全部 AD 部分域消息接合后的分母在 η=1/2 时固定为 3−2ε。
待证余项为原好历史中 \(\mathcal L_\eta+\mathsf C_H^\pi\) 的平均；
树成本、未捕获接触和每个真实部分域消息都保留。

看完记录后免费选 η 不合法：有限路径条件类的最优比值
\(1+\sum_{d=1}^{n-1}d^d/(d+1)^{d+1}=(1/e)\log n+O(1)\) 发散。
预先固定的离散先验可支付选择代价。并行门可使真实捕获大而细路径容量小，
故容量不能未经证明充当捕获的同阶必要量；实际临界原平均中的宏观质量仍待估。

### 4.37 原删除律的三次能量恒等式与正幅度门槛

[DE](deletion-energy-response.md) 和 [非作者复核](deletion-energy-review.md) 将 §4.35 的三次访问候选推进为原 Q_XY 上的精确恒等式：
\[
 E[m^3+3m\Gamma+6T]=(6\Phi_3+\mathcal U_3)/V_{XY},
 \quad \mathcal U_3=\sum_{ijk}q_iq_jq_k U_X(i,j,k)U_Y(i,j,k).
\]
全部有序重复标签、原端点权和物理标记根均保留。U_X 的树上界给 0≤𝒰3≤4Φ3；正剖面控制继而给所有实尺度、有限删孔及保留固定端点的前三阶质量矩界 (1,2,10)。实际无限非局部标记律按固定 R 的 ID 限序接入，没有把 finite-hole 收敛当作自动的连通分量连续性。

同一式把原删除质量与 Γ、T 的联合响应接到 J3，另给全实尺度 J3≤2/3；严格正下界仍需原模型机制。纯六链上界在本批既未证明，也未反驳。真实 Gaussian 的三次有限系数已识别；对 Xi 的 Taylor 余项没有新增尺度统一控制。

### 4.38 完整 Gaussian 增益的三次主项已识别，能量仍可能趋零

[PE](posterior-cubic-energy.md) 和 [独审](posterior-cubic-energy-review.md) 复用 PC/PT/SW/GLM，在同一 SQ、L=1+log R、α≤c/√L 时给
\[
 \left|\frac{A_G}{\alpha^3V}-J_3\right|
 +\frac{E|m-\ell_{\rm lin}-C|^2}{\alpha^3V}
 \le C_0[\alpha\sqrt L\,J_3+\alpha^2L^2].
\]
常数可合并；两个单独估计及 Hermite C 的精确定义见 PE8–9。任意预先指定 α_R L→0 因而保留系数一，并接到 TE 的同 SQ K3。这里是全部 Gaussian 坐标和实际输出均方，先保留 chaos 正交再改变似然权。

下一门槛是 J3 的严格正幅度或一个可测正见证。该定理没有固定正 α、所有实 R 或完整 native/erasure 非线性增益的等式；不能通过重选有利子列制造正能量。

### 4.39 真实 native 增益的漂移预算与已钉曲率

[GN](native-gain-response.md) 和 [独审](native-gain-review.md) 在原单 current odd 记录、全部 Gaussian 坐标下给
\[
 -2\rho J(t)\le J'(t)\le D(t)-I(t)\le\rho g(t),
 \qquad
 e^{-2t}j_R\le J_R(t)/V_R\le j_R+t-1+e^{-t}
\]
后式采用原 Gaussian 剖面的 ρ≤1，对全部实 R 和 t≥0 成立。初值上界仍为 j_R≤2δ_R−δ_R²；没有从上界推出正 j_R。零时曲率分解保留 hard 条件三阶 cumulant 的平方，单针也带附加的两点乘积项，不能直接替换成 TE/PE 的 unpinned J3。

实际原生 gain 的全局单调性、正初值及尺度统一第三导数／Taylor 余项仍未证明；固定 R 的粗余项随原源总质量增长。新上界改善旧 NG 最后一个标量式，不宣称压过旧的全部矩阵式。

### 4.40 两层真实度量接触后仍须控制剩余压强

[MX](metric-predictor-response.md) 和 [root 独审](metric-predictor-review.md) 把 MT 的真实接触识别扩展到任何 T_N=o(N^(3/2)) 的增长弱倾斜窗口，并在真实奇边缘再消去一个七色类，得到显式 χ2>0：
\[
 \log\mu e^{sF_N}=\log\mu e^{sM_{1,N}}
       +\tfrac12s^2(\chi_1+\chi_2)+o(1)
\]
对固定实 s。增长参数版是除以二次参数后的相对误差趋零，不能写成增长窗口中的绝对 o(1)。两层精确方差塔还给无条件 liminf Var(F_N)≥χ1+χ2；SS2 只用于识别残余方差密度，不用来先证明它消失。

原奇边缘的局部真实 FKG 核已检查，但源是非平凡偶函数，不能据此推出源的单调性或压强上界。残余 M1 的两个符号实压强／其慢谱预算仍待估。Fisher 交叉界是相对于残余方差的解耦，不是未证明的绝对小协方差，也不是全 Rényi 解耦。

### 4.41 固定剂量 likelihood 已付，过程接口的先有归属

此前4.35的真实输出成本在同一 SQ 的缺陷消失分支及固定小强度内，已由 peer332 GX 和 peer333 DX 支付；DX22 已有原 native 的固定剂量标量 gain。随后 peer332 ND 还控制原几何期望内部的任意子删除与小强度 supremum，但真正自由删域的输出不等于揭示原 spin 的 hard posterior。4.39中的通用全时间单调性已被本批 NM 有限反例排除；原 native 平均的专门符号仍是另一命题。

本批 [FNC](fixed-dose-native-collapse.md) 新增真实两 filtration 的平方漂移和完整过程估计，固定剂量能量本身明确采用 DX。完整的有限尺度过程 passage 不从单时刻收敛交换时间 supremum。

### 4.42 原 native 的全半轴上界已经关闭，正见证仍缺

[NPG](native-process-globalization.md) 及完整独审证明，在同一 SQ 的原缺陷消失分支上，记 \(\theta_R=2\delta_R-\delta_R^2\)、\(d_R=W_1(\operatorname{Law}_{\mathcal Q_R}M_R,\mathcal E_R)\)，则对明确归一化、具有 Gaussian envelope 常数 \(L_F\) 的目标，
\[
 E\sup_{t\ge0}|E(F\mid\mathcal K_t)-E(F\mid\mathcal G_t)|^2
 \le(42+36K_0)L_F^2(\theta_R^{1/3}+d_R^{1/4})\to0,
\]
\[
 \int_0^\infty E\sum_iq_i
 |\operatorname{Cov}(F,\sigma_i\mid\mathcal K_t)
       -\operatorname{Cov}(F,\sigma_i\mid\mathcal G_t)|^2dt
 \le(3+4K_0)L_F^2(\sqrt{\theta_R}+d_R^{1/3})\to0.
\]
完整 posterior 的所有固定 Wp、固定矩和相应联合探针也在时间 supremum 中趋零。AS 先有的全强度标量 gain 和 MMSE 尾与这里期望内的过程严格区分。积分无指数时间权；任意随机取时仅评估原过程，不免费增添选时信息。

真正的新下界目标是上述同一原实验中的正全过程 posterior 差或正无权积分。未取得该下界，因而不能宣布 Binder 正幅度。若以反证完成正幅度，仍须核对对任意坏尺度的同一 SQ 提取及缺陷保持链。

### 4.43 谱质量形状是原几何的必要条件

peer332 MS 先发表原 complete sourced-plus-vacuum 质量到 covariance-spectral 指数混合的 W3 识别；本轮 [SL](spectral-component-mass-law.md) 是同期独立重构。两者保留原 ordered source、重复标记、全部实际分量和 fixed-R 先行的限序。这里不是 odd native 或 collision-conditioned law。

由谱逆一阶矩，参照密度完全单调且统一有界，尾位于 \(e^{-x/r_R}\) 与 \(e^{-x}\) 之间；SL 给相应原 law 分布函数的一致必要条件。应寻找原质量尾或平移等长区间质量的固定违约，不能用有限原 law 的离散性与连续参照作 TV 矛盾。缺陷趋零本身也不够：独立自旋的 \(\delta=1/n\)、\(M=1\)、\(E\Gamma=1\)、\(J_3=2/3\) 明确缺少原临界 SQ 输入。

### 4.44 旧停止律下的冷却与 hard gain 单调性不能代用

[BC](baseline-cooling-nonmonotonicity.md) 在合法原四源停止下给 \(\overline D'(u)>0\) 的有限 induced-cubic 反例，保持 \(\zeta_0\) 并冷却无源窗口；改采 \(\zeta_u\) 属于另一量。[NM](hard-record-gain-nonmonotonicity.md) 在有限三点 pair-ferromagnet、原比例率下给 hard gain 的明确有限时间回升。两者各有完整非作者审查。

这些反例不否定原无限三维模型的特殊几何估计、所有平方损失或更弱相对导数界。后续应直接估计原接受/停止平均及全部部分域消息，不能用已失败的通用单调性删除该预算。

### 4.45 原 complete 空间容量已有正事件，native 传递与源核对数仍待付

[RC](original-component-riesz-capacity.md) 在既有同一 SQ 上、不假设缺陷趋零，给
\[
 P_Q\{\operatorname{Cap}_s(C\cap B_R)\ge c_sR^s\}\ge p>0,
 \qquad 0<s<3/2.
\]
核明确为 (1+|i-j|∞)^(-s)，包含有限对角。端点为 R^(3/2)/log R，
同一事件有所有介观尺度的覆盖数下界。完整原 source 未被截断。

实际磁化核 K_R^F(i,j)=VG(i-j)/(F_iF_j) 下，同一个原占据试测度的平均能量
恰留下 2λ^(-2)Σ_{B_R×B_R}w_iw_jG(i-j)^2≤C log R，因而当前下界为 c/log R。
需改进原试测度或取得新的几何/源估计；这不是最优容量的 log 上界。
此外 S⊂C 的容量单调方向向上，不能把 C 的正事件反用给原 odd native S。
也未支付任意坏尺度的同一 SQ 提取。完整定理、正质量/能量共事件及限序见 RC 和独审。

### 4.46 正质量谱律及增长熵仍不够

[MF](mean-field-native-mass-gap.md) 的明确完整图 pair-Ising 序列取
tanh K_n=(1−ε_n)/n、ε_n→0、nε_n³→∞，可取 ε_n=n^(-1/4)。
原 q(S_n)、q(C_n) 都在 W3 中趋于其精确 Exp(1) source 谱参照，
χ_n∼ε_n^(-1) 且 H(σ_{S_n}|U_n)∼χ_n 发散；但同一原 native 实验满足
E sup_{t≥0} W1²≤8/(nε_n³)，源 covariance 无权全积分也趋零。
3.3.4 SR 已有连通路径的正质量/小缺陷反例，MF 的新增强度和归属均明确。
本例没有三维最近邻 SQ 空间输入，不能否定该原模型的特殊空间机制；
它排除了只补正质量、谱形状或微观熵就取得原宏观见证的通用推断。

### 4.47 P22 正 extinction 必须保留其替代配对法则

[ES](source-extinction-pairing-separation.md) 沿用 SE/KS 原 nominal 查询。
在四标记 changed-source law Q4 中，K 为首次不可行 killing，B 为指定
ab|xy 配对不成立，A 为四标记在完整正支撑同分量，l=Eℓ≤δ。精确有
K=B不交并(K∩A)、Q4(K∩A)=l/(3−2δ)，以及 δ<1 时
TV(Q4|K,Q4|B)=Q4(A|K)=l/(2−2δ+l)。
所以 δ→0 时正 killing 概率趋于2/3，条件 law 却趋向两个替代配对扇区。
不可把这份正总质量当成原 native collision；损失加权两色放大比趋于无穷
也只在该明确加权 law 成立。无须 SQ 的 fixed-R critical passage 由 KS 按准确顺序支付。

### 4.48 微观全轨迹 trace 与原 source 积分不同

[TI](trajectory-information-source-gap.md) 在实际原 native 实验中证明
∫_0^∞EΣ_iq_i(m_i^+−m_i)^2dt=2H(σ_S|U)≥2log2，允许无穷。
这不是 NPG 的 ∫EΣq_i(Cov_K(F,σ_i)−Cov_G(F,σ_i))²dt。
固定 geometry 的 source-tilt Fisher 差是 J_F(t)，两边全轨迹恢复F后其差为0；
正确两 filtration 端点保留 −J_F(0) 和 drift cross term。
原 n 独立自旋 endpoint/current law 给前者2log2、后者1/n。
该有限例缺少质量谱律；MF另给满足质量谱律的强基准。新的正下界必须支付
原模型的 microscopic-to-source 传递，不能丢漂移、改 geometry tilt 或用免费终时边界项。

### 4.49 新到P23的源边缘归属与同SQ线性查询尺度

3.3.1 P23在4825e9提交先发表expected-extinction四标记边缘的cross-Wick
逼近及真实无限临界early-query界。ES一般替代配对解释有此同期重合，
其不同增量是同coloured完整记录的确定扇区分解和精确条件TV。
[晚期源记录](../input/batch18-late-source.json) 保留发现次序与实际读界。

完整读P23后新增 [SH](source-extinction-sq-horizon.md)：ME28加RC同SQ
局部包络给χ_{2n}/λ_R≤C((n+1)/R)^(3/2)（n≤R），所以任意n_R=o(R)
的原E X1^{≤n_R}/V_R→0。若另δ_R→0，则原归一化late响应趋2，
且按实际L1损失选中query j的j/R在先limsup_R、再u↓0意义下无近0质量。
这是同SQ范围内的强化，不替代P23全实尺度o(R^(2/3))窗口。
不许将selected-loss law去权成为原停止query count下界，不预设j/R有极限。
P23 whole-component/cut岛质量预算仍未提供正native容量或宏观source对齐。

### 4.50 同时使用红外与SQ包络改善两种原容量预算

[IB](mixed-envelope-capacity-bounds.md) 沿用既有NP/PC原native径向路径机制，
在求和之前逐点取 G≤min{C/(1+r), C a_R/(1+r)^(3/2)}，
a_R=λ_R/R^(3/2)，得到
δ_R≥cλ_R/[R²(1+log(1+a_R))]。
这改善PC先有的 min{log R,1+a_R^(2/3)} 分母；未产生固定正常数。

原complete μ=q1_{C∩B_R} 的三维G²成本则改善为
𝔅_R≤C[1+log₊(R⁴/λ_R²)]，故同概率实际源容量下界相应改善。
由SR已发表two-visit sandwich，实际同μ平均能量在𝔅_R/2与𝔅_R之间。
所以若真实bubble发散，仅调整该visit上界的系数不能支付同μ的有界能量；
仍可尝试其他依赖完整记录的试测度，未证明其最优容量只能有对数量级。

### 4.51 原critical晚尾的微观信息与磁化方向已定量分离

[NE](native-late-entropy-source-separation.md) 用既有原pair分离事件给
A_R=S∩B_{b₀R}（固定b₀>1）的 E|A_R|≥cR，再用真实Gibbs有限能量与每坐标
λ_R q_i≤1，证明 H(σ_A|𝒢_{λ_R})≥cR。
其实际微观information-trace在λ_R以后积分至少cR，
而相同过滤实验的磁化covariance差积分≤4K₀/λ_R，
后验差的期望内sup平方≤36K₀/λ_R。
晚尾主结论无须δ_R→0，没有把weighted查询数改成Gaussian时间。

这不排除早期宏观见证。下一步若从native熵或空间路径取得正源增益，
必须控制同一源方向及有用的时间窗口，不能用发散的微观全轨迹量直接代换。
PH的自然平面matched-output必要条件亦不能未经桥接改作
bulk δ_R→0 已迫使 λ_R/R^(3/2)→∞；本批不采用那条推断。

### 4.52 原 native 加权不确定性已付，恢复困难仍不产生 source 正幅度

[UP](native-record-uncertainty-profile.md) 对独立元数据给出的有限记录 A，
在原 Gibbs law 和全部实际 Gaussian 观测下证明
H(σ_A|G_T,U=u)≈Γ_u(T)，其中 Γ_u(T)=Σ_A exp(−Tq_i/2)/sqrt(1+Tq_i)；
平均最优完整恢复概率在 exp(−CΓ_u) 与 exp(−cΓ_u) 之间。
有界局部场、熵链、棋盘 genie 和实际符号 decoder 支付全部有限时间，
包括零速率。依赖新抽自旋或观测选择的记录不在该定理内。

沿 NE 自己的既有 SQ，原 native A_R 的正概率线性大小事件让
T_R=λ_R[2 log R−(1+ε)log log R] 时的微观熵仍发散，
而该时间之后两个磁化方向尾仍为 O(1/T_R)。恢复失败仅在该元数据
事件上趋于一，无条件结论为至少 η−o(1)。经典标量首项常数保留来源，
没有新增 native 维数或空间占据估计，也没有付清 sharp recovery threshold。
原 source 正下界仍需方向和时间上的实际联系，不能用 Γ 的发散代换。

### 4.53 平面支撑目标已经可全轴，未观测 bulk 与 matched-output 桥仍缺

[PG](plane-supported-native-globalization.md) 保留 3.3.3 MNP 原 native law、
自然平面 operator-norm 标定和 MNP 自己的同 SQ。对确定有限组 probes 的
标量 Lipschitz 函数，若系数振荡包络不超过 L Rζ_R，目标只用 q_i>0 的
坐标，实际线性风险预算 R²λ_ζW_ζ/(V_R T)≤K_ζ/T 得到统一尾界。
FKG 的 ±F 方差包络与各自 filtration 的 Itô/Doob 尾分别使用，故 MNP
已发表的固定 T 小缺陷 finite-head 可按先 R 后 T 闭合整个时间半轴。
没有新增完整 posterior-law 定理，亦未引入增长时间的定量 defect 率。

该 supported target 的有限谱测度满足 ∫s^(−1)dν_R≤K_ζ，
从而 ν_R([0,ε])≤K_ζε，排除了移动尺度零原子。其总质量为目标方差，
不是默认一。bulk／辅助目标含未观测的非零系数，不能套此估计器或逆矩。
完整 hard S 的平面外自旋也未必恢复；UP 的 q=0 不确定性与此相容。
原输出至自身 matched Gaussian 的 PH 桥、原 native 正 source 见证、
SQ 之外的坏尺度选择和完整原题量词仍待证明。

## 5. 与完整原题逐项对照

| 原题要求 | 本单元已经提供 | 尚未提供 |
| --- | --- | --- |
| 固定自由边界临界最近邻模型 | 精确自旋边缘、无限体积辅助构造、有限局部源响应 | 不需要也没有更换为猜测同普适类的模型 |
| Δσ∈(1/2,1)、固定幂和常数 c | 全族紧性已迫使 Δσ≤3/4；同幂二点上界等价于该紧性，无需预设点态指数 | 可行指数存在、所需上界与非零性、规范 c 的构造 |
| S′ 全序列概率极限 | 真实方差规范已有非零子序列场；辅助同极限均方 O(a)；固定幂强紧性有二点等价准则 | 方差规范识别为固定纯幂、该规范下非零紧性与全序列唯一性 |
| 所有 Schwartz 混合矩收敛 | 对实际 Ising 场 law 极限自动成立，且完整 Schwartz 核收敛与共同增长正则性成立 | 正确固定幂下的实际 law 全极限本身 |
| 标量 OS 公理 | 任意已有 law 极限的完整 Euclidean／全平面 RP；非零固定幂 full law 条件下全部 scalar OS 自动成立，含明确线性增长及完整 Schwartz 聚类 | 所需非零纯幂 full law 本身 |
| 非 Gaussian | N/F、真实 current 与 (D)、非线性边界预测 (BP) 证书，以及非负探针四阶缺陷 / Lee–Yang 零点的等价目标 | 固定模型中任一路线的统一严格正缺陷；确定删边上界不提供 (D) 正幅度 |
| 离对角光滑 S_n 和归一化二点核 | 任意已有固定幂 law 子列的全部分离解析和点核识别；非零 full law 条件下严格正 Riesz 幅度和一次固定归一化自动成立 | 非零 full law 本身；应力尺度复合插入仍须更强融合估计 |
| 所有有限 admissible Möbius 配置 | 含接触 Ward 到有限共形变换的条件桥梁，明确特殊共形截断尾项 | 重整化应力插入、迹/virial 消除、碰撞控制及无穷远尾界 |

## 6. 已关闭的错误捷径

已有反例、精确界或独立审阅排除了以下推断：从相同的一阶耦合切线忽略二阶热方向；从立方表示直接识别连续 spin two；从方差发散直接推断不紧；从辅助变量的光滑密度推断微观场光滑；丢掉二阶 Gaussian 条件协方差；从形式应力生成元推断有限 Hilbert 范数；从单独有限 \(TT\) 数值推断共同混合正性；从小范围的有限系数扫描失败推断没有正的四点投影；以及把负的混合下界平方。

各项的具体证明、失败例与修订已保存在对应主稿、复核文件和 [ledger.md](ledger.md)。这些障碍用于收紧后续证明要求，不能被解释为原始临界 Ising 共形命题的反证。

第四批新增的严格排除包括：最近邻 Eg 源的通用 signed Wick 上界（有限盒与无限 strip）；由共同平移或立方奇性推出 F 的正下界；由任意子序列尺度轨道推出其尺度不变；由 bubble 发散或增强簇交叉下界推出真实四阶缺陷；以及将高阶 Gaussian 误差右端的 Wick 因子写成原始剩余矩。各反例的适用范围均在主稿限定，未被外推成原模型的反证。

第五批还保留了三个量词或结构障碍：正谱只能对有正二次型依据的序列使用；稀疏尺度局部二点升级不提供全尺度或近对角预算；一般图上单 current 与增强 current 的占据概率不存在统一常数反向比较。两簇访问同一确定区域也不意味着两簇彼此相交，随机删域证书必须条件于另一簇本身。

第六批新增：多边损失与基准单边损失总和没有一般图上的双侧常数比较；重新选择 current 时不能丢弃 score 导数；确定源平均上界不能用于目标自适应的删除集合；完整边界场的联合全矩收敛不保持条件独立；有限个精确实数 smears 的 sigma 代数可能仍编码全部自旋，必须约束固定连续或多项式预测器；同 Riesz 二点条件下任何线性边界预测均不能满足 (BP)。法向谱解析的范围和点值唯一性也分别保留，未被扩写为全部离对角光滑性。

第七批补充：四点处全部原生 cut 可以秩亏，不能直接套满秩椭圆估计；本批通过另证一致解析传播解决该缺口，未删除秩反例。已钉图的逐点上界相加不能压缩整个微观平面；自适应查询的位置不得暗含未揭示自旋；随机化记录应包含独立种子后再用塔性质。FK 耦合与局部 Sobolev 输运属于已经提交的邻 unit 成果，已明确复用；新样本输运、缺陷绝对稳定和缺陷相对保持均不生成所缺非高斯正幅度。

第八批新增：两个分别成立而且交换的原生反射 RP 不能直接相乘，二十自旋偶方向键反例对全部正耦合给严格负号；有限计算不被外推成完整临界态受限切片断言的反例。坐标谱锥不等于圆锥，必须匹配两条 Cauchy 支；整个解析点向量不等于有界点算符；实谱尾不能直接用于移动复端点。上述旋转风险现以完整有界 cutoff 证明处理。热密度比较不能只依靠小方差，必须保留共同双侧指数邻域；Gaussian 配对接触分解也不提供独立随机场分解。

第九批新增的失败记录：不能在 a.e. 切向谱的零纤维直接赋值；两个 Fourier alias 不能只留低频支；从边界 \(r^{-5}\) 点界不能无检查地推出无对数二阶频率余项。以上风险已在实际接触证明中逐项处理。三个指定局域源约束的兼容性被严格排除；宏观前向迹的小系数不保证总可观测量为小概率误差。Gaussian 特征函数模包络本身不证明可去卷积，实际证明另有有限维正协方差余量。二阶有界与弱 law 收敛不保证二阶矩等式；正接触噪声不提供分离 OS 正幅度。正缺陷总量的尺度绝对可积性与同探针严格非 Gaussian 极限不兼容。

第十批新增：静态 HQ 加局部动态松弛不排除涨落慢原子；参考态任意多项式矩与更快 V 自平均不允许删除有限 tilt 的随机 Hessian；自然逆二阶 OS 截断没有普通 L² 极限；有界纤维矩和扩大支撑的范数增益分别缺少谱 UI 与原紧源响应。精确 TV=h 揭示完整簇近独立所缺的实际条件；正增强重叠仍可由接受历史相互作用完全支付，不能绕过原两电流响应缺口。

第十一批新增：全 Lp 接触矩仍不能删除固定倾斜的随机 Hessian；只用现有残余 L²/确定预算不能普遍去掉四阶 log 误差；有限正谱矩、指数谱尾和任意有限 score 层次仍允许零原子。图边界不能假装完整 collar，诱导分支不能换成所选树分支，根不能套用非根收缩。高分支主要质量仍须真实接受权下的模型估计。

第十二批新增：纯无迹物理形变不能进入临界逐边弱化锥；带符号中心矩不能直接被正 Ising 中心矩支配；固定块 Poincaré 不可与增长块极限交换；真实 spin 子记录的 Lipschitz 收缩不能替换为最优线性 score 的一般条件恢复；实际删域差没有通用的背景单调性，同域四阶平均转移到部分域必须保留额外 W²。上述失败及其准确模型范围随本批主稿和独审保存。

第十三批新增：宏观固定测试对实 score 倾斜不变不意味着完整配置或完整格点场 TV 趋零；原 residual 二阶预算不能删除实指数截断；绝对隔层正增益可和，不能替代相对恢复累计发散；偶电流分量小不控制奇路径间大量短桥的总成本；完整输出 likelihood 良好不推出信号归一后验 law 比较，固定奇次数预算也不能自动相加成完整非线性 residual。具体实际或有限模型区分见 ST、BR、AC、PI 及四份独审。

第十四批新增失败边界：相对各自线性基准的非线性增益没有坐标删除单调性；小偶装饰不逐点控制抽稀距离；实际 signed Gaussian 小核不推出常数一 Ising 压强支配；原奇子格边缘有多体相互作用，不能重复近邻 pair 的独立消去。晚到 matched-reference 固定强度完整尾已核读，后续需原可测正见证而非重复同类上界。

第十五批新增：事后免费选择稀释核在合法有限路径条件类中有无界对数损失；固定核下的树优化不受这个反例排除。被删 Gaussian 坐标的纯噪声不能换成公平 spin 信号，hard/Gaussian 的负平方不能省略，Gaussian 协方差 KL 不控制真实输出 χ²。完整两针背景与其乘积的条件方差不同，三针简写必须保留前者。真实弱多体 DLR 稳定不蕴含全局源压强有界；有限单 star 的 Walsh 范数也不能直接迭代到真实多体边缘。主稿、独审及冻结前报告修正分别保留准确范围。

第十六批继续保留以下边界：原 Q_XY 不能换成 double-vacuum root law，原 single-current odd native 也不是 Q_X；删除协方差差逐项非负不等于矩阵半正定；三次访问的正四阶能量不能从六链中无代价丢掉；finite-R 的似然 Taylor 不能未经一致性扩大到临界尺度；同一 SQ 的任意弱强度计划仍不是全实尺度定理；真实已钉三阶曲率不能换成 unpinned 四阶平方；局部 FKG、增长参数相对误差和两层正接触均不提供剩余多体压强上界。对应证明、未闭合尝试和有限校准见 DE/PE/GN/MX 及其独审。这些限制不构成原题反证。
