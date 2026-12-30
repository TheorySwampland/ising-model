# LM/IT 接续：原 IIC 的局部相遇、唯一无限分量与无限交集

Unit 仍为 **Ising 3.3.3**。本批采用两篇已完成独立全文审查的证明，原始“三维临界 Ising 模型的非高斯共形标度极限”仍为 **OPEN**。所有 unit 按实际假设、证明和来源判断，未赋予任何 unit 优先地位。

## 1. 本批实际推进

[LM 主稿](../work/gaussian-mixed-local-iic-meeting.md)及其[完整独审](../work/review-gaussian-mixed-local-iic-meeting.md)给出了原 Gaussian 标记混合下、固定倍数源尺度窗口内的 IIC 相遇下界。新步骤保留了命中强度的相对量级，避免把一个趋零的一点命中概率与仅有绝对小的回返误差相减。

[IT 主稿](../work/unique-infinite-iic-component-and-almost-sure-intersections.md)及其[完整独审](../work/review-unique-infinite-iic-component-and-almost-sure-intersections.md)证明：原 pair-plus-vacuum IIC 有唯一无限分量；每对固定根的两个独立此类 IIC 有无限交集，概率为一。这里用到了上一批 DV 的任意删除图双真空分量有限性，以及已经成立的 CK/EH 实际外部条件核。

两个结果支付不同的问题。LM 有原源尺度窗口，但下界含尚未证明非退化的 \(\vartheta_R\)。IT 的全空间结论更强，但没有原源尺度的相遇半径一致性。两者均不允许交换原来未支付的极限顺序。

## 2. 原模型、原法则及归一化

本批仍在原三维最近邻、临界、零外场、自由极限的 Ising 模型工作。记
\[
 G(x)=\langle\sigma_0\sigma_x\rangle_{\beta_c},\quad
 w_R(x)=e^{-|x|^2/(2R^2)},\quad
 \lambda_R=\sum_xw_R(x)G(x),\quad b_R=\sum_xw_R(x)G(x)^2.
\]
沿用旧 \(F_R=G*w_R\)、\(V_R=\sum_xw_R(x)F_R(x)\) 及
\[
 \pi_R(a,b)=\frac{w_R(a)w_R(b)G(a-b)}{V_R},\qquad
 \rho_R(a)=\sum_b\pi_R(a,b)=\frac{w_R(a)F_R(a)}{V_R}.
\]
IIC 参考保留原完整 \(\pi_R^{\otimes2}\) 四标记，包括未作为 IIC 根使用的 \(b,d\)。条件于标记，根 \(a,c\) 的两个实验分别是一个 sourced IIC 加一个独立真空流；两个真空彼此独立。不得合并真空、丢失有源颜色或改成只有两条 bare sourced IIC。

本批的 \(\delta_R\) 是 MI/CS 的物理两流相遇归一化，即 \((3-c_R)/2\)。旧 RM/LG 采用两倍的 deficit，不能直接抄其系数。所有量沿原全实数 \(R\) 家族；没有另选有利子列。原 SQ 所固定的 \(R=\lfloor n/16\rfloor\) 与同一 collapse 家族也未改动。

## 3. LM：支付与命中强度同量级的局部误差

LM 先核对 Gaussian 混合尺度：
\[
 \vartheta_R=\frac{\lambda_R^2}{R^3b_R},\qquad
 p_R(y)=\sum_a\rho_R(a)G(y-a).
\]
在 \(\Lambda_R\) 内 \(p_R(y)\asymp\lambda_R/R^3\)，全空间也有相同量级的上界。远根的贡献由其实际加权命中强度估计，不能仅用根落在远处的概率代替。

令 \(p^{\rm loc}_{R,M}(y)\) 是要求根到 \(y\) 的路径完全位于 \(\Lambda_{MR}\) 时的一点命中混合。LM11 的新相对误差为
\[
 0\le p_R(y)-p^{\rm loc}_{R,M}(y)
 \le C\frac{\lambda_R}{R^3}
       \left(M^{-1}+e^{-cM^2}\right),\qquad y\in\Lambda_R,\ M\ge32.
\]
它保留 AR17 六个反射点的精确信息，再用 CT3 的内尺度估计；先在根混合下支付远根与回返，之后才对观察点求和。由此可选择一个与 \(R\) 无关的固定 \(M_0\)，使局部一点命中仍有正的相对下界。

两实验之间独立，单个实验内部则使用旧 BI2 两点命中核，未假定 current FKG。对共同命中 \(\Lambda_R\) 内顶点的计数 \(J\)，证明给出
\[
 E J\ge c\frac{\lambda_R^2}{R^3},\qquad
 E J^2\le C\frac{\lambda_R^2b_R}{R^3}.
\]
二阶矩论证得到原 \(\pi_R^{\otimes2}\) 平均的内部路径相遇下界
\[
 \overline q_{R,M_0}\ge c\vartheta_R.
\]
路径约束分别施于两个原实验，事件是实际内部路径的共同见证，不是事后删去颜色或重置源的事件。

这没有新造一个已付的标量条件。LM10 明确核对旧 SCC 的有限源四流分量碰撞比值：其 Gaussian 专门化与 \(\vartheta_R\) 可比。SCC 的原成果保留归属，\(\liminf\vartheta_R>0\) 仍不是本批的结论，单独的 bubble 发散也没有被升级成该下界。

## 4. IT：先识别真实外部，再建立尾事件

CK17 已识别给定原 IIC 完整根分量 mask 后的原两色外部流；EH2 把合法条件信息扩展到完整 mask 加两色内部整数计数。它们提供的是已抽样原流的 Borel 条件核 \(K_H\)，不是另抽 fresh spin 后宣称相同，也不是对无限多个零边事件作无定义的条件化。

DV 对每个确定保留图 \(H\) 证明 \(K_H\) 下所有双真空分量几乎必然有限。因该事件及条件核均可测，这个逐图恒等式可沿实际随机 \(H=\mathbb Z^3\setminus C_a\) 积分；不需要构造对不可数个图同时成立的一次概率一耦合。根 sourced IIC 的 singleton parity 排除有限根分量，所以 \(C_a\) 无限，其他分量均在已识别的有限外部中。由此得到唯一无限分量。

IT 对尾事件另给证明。采用 [Panis 固定版本 arXiv:2406.15243v2](https://arxiv.org/html/2406.15243v2) 的 Theorem 2.5(2.8) 与 Theorem 3.1：先固定有限内部事件与误差，选择外部尺度，再对有限外部柱事件取原远源极限；随后只在已经构造的 IIC 测度中近似任意外部事件。这样得到有限颜色 IIC 产品的 raw spatial tail triviality。这里没有使用 Proposition 3.3 的高维一端性，也不声称混合定理提供随内尺度的一致比值。

仅有无限分量存活不足以把“根分量有无限交集”宣布为尾事件。IT10–12 为此给出确定图论步骤：删除任意有限顶点集后，保留剩余图的**全部**无限分支。局部有限性保证原唯一无限分量与这些无限分支的并只差有限个顶点。因此两个原无限分量的无限交集事件，与每个外部图的无限分支并之交集事件几乎处处相同。对这些外部事件取 liminf，得到实际 raw tail 代表。证明不选择某一条末端，不假设一端性，也不混淆分别完成的外部 sigma 场之交与 raw tail 的完成。

旧 BI16 在完全相同的两实验四颜色法则下已给每个固定根位移无限交集概率至少 \(1/4\)。IT 的尾零一律及上述事件代表将其提升为
\[
 \mathsf I^a\otimes\mathsf I^c
    \bigl(|C_a\cap C'_c|=\infty\bigr)=1
 \quad\text{对每个固定 }a,c\in\mathbb Z^3.
\]
即使 \(a=c\)，实验与两个真空仍独立，结论是无限多个共同顶点。对同一概率空间的任何子 sigma 场，该概率一事件的条件期望也是一；这不提供零概率历史上的逐点保证、有限半径的一致条件命中概率，或新重抽样恒等式。

## 5. 两条结果怎样接回原物理缺口

固定实数 \(R\) 后，原四标记是可数概率混合。IT 对每对确定 \(a,c\) 的概率一结论可直接求和，故 MI 的全局 IIC 参考值 \(I_R=1\)。仍使用 MI 原定义：
\[
 \Omega_R(M)=E(q_\infty-q_{R,M}),\quad
 E_R(M)=E[(q_{R,M}-p_{R,M})_+],\quad
 \Gamma_R=A_R-\delta_R\ge0.
\]
这里只简写与旧定义一致的条件概率及原 mark 平均；\(A_R\) 是物理四流增广相遇概率。IT16 因而把旧减法改进为
\[
 \delta_R\ge1-\Omega_R(M)-E_R(M)-\Gamma_R.
\]
另一方面 LM 的内部路径下界直接给
\[
 \delta_R\ge c\vartheta_R-E_R(M_0)-\Gamma_R.
\]
这两式有不同的未付输入，不能把各自最好的一部分拼接成一个无条件正下界。

| 已付步骤 | 尚不能推出的结论 |
| --- | --- |
| 固定 \(M_0\) 的内部 IIC 相遇至少 \(c\vartheta_R\) | \(\vartheta_R\) 的非退化下界 |
| 每对固定根的全空间无限交集概率一 | 原 \(R\) 先趋大的相遇半径一致性 |
| 每个固定 \(R\) 下 \(\Omega_R(M)\to0\) | \(\lim_{M\to\infty}\limsup_R\Omega_R(M)=0\) |
| 已识别 IIC 外部与有限可预测历史核 | 原有限源四流到 IIC 的单向事件费用 \(E_R\) 消失 |
| 原物理 \(\delta_R\le A_R\) | 增广费用 \(\Gamma_R\) 消失 |
| 原 mark 混合保留全部标签 | MI 中宏观含标记 TV 障碍被消除 |

因此不会把概率一的非定量结论当成原 Binder 缺口已解决，也不会用 proper-Q 占用费用替换不同四流实验的 \(\Gamma_R\)。

## 6. 审查、来源和并发状态

LM 的唯一新作者是 transport_review，foundation_audit 在独立旧源准备先冻后全文审查 LM1–17 和全部非编号论证，187 LF 主稿及 106 LF 完整审稿，PASS、必改 0。IT 的唯一新作者是 foundation_audit，transport_review 在另一个独立旧源准备先冻后全文审查 IT1–16 和全部非编号论证，160 LF 主稿及 104 LF 完整审稿，PASS、必改 0。两次审查各增加一张本稿完整非作者审查票，祖先票不增。

两人的先前作者及审稿角色均披露。Root 只提供问题和协调，没有提供两篇新证明步骤或修复；本批完整接收上述 557 LF，不新增 root 审稿票。Root 另实际核读 Panis v2 采用的 327 renderer 行，其中包括完整第 5 节；与作者、审稿者的独立阅读次数分别记账，不声称完整论文或深层引用文献已重证。

原生 LM 作者 21 件、完整审稿 40 件；IT 作者 25 件、完整审稿 44 件，总计 130 件全部按其 freeze 逐对象核验并保留。四份 canonical 数学正文和审稿是原串复制，没有改写原冻结稿。数学程序、枚举、模拟、received helper 均为 0。自写 uv 元数据、有限读文件错误及原审查日志保留实际分类，不计作数学检验。

本批准备时固定 main 为 4ee34ccc3c695d7bc0393f943d43f3b81b48608a，真实 commit.tree 为 5969feb1a47cfcc2eb7556e68bd3a2d2fed74152；相对于已完整回读的 DV/EH 提交有 59 个 peer 叶变化、0 个同 unit 叶变化。此观察不证明旧后台已全部停止。发布仍需刷新真实父提交和每个计划路径的 baseline，以非 force expected-SHA CAS 提交；任何未声明叶的 mode/type/blob 都必须原样保留。这里不预写发布成功。

上一 DV/EH 实际提交为 [1a31f479](https://github.com/TheorySwampland/ising-model/commit/1a31f4795a14620871a13422cc9085e5d9da12f8)，162 个完整正文已经逐字节回读，实际回执已在下一次导航修改前归档：[回执](../input/iic-local-infinite-meetings/deleted-domain-iic-histories-publication-receipt.json)。本批完整来源记录见[审计](../input/iic-local-infinite-meetings-source-audit.md)、[清单](../input/iic-local-infinite-meetings-source-manifest.json)及[原生包说明](../input/iic-local-infinite-meetings/README.md)。

## 7. 下一自然研究问题与原始目标

后续研究直接检查如何从实际内部路径与有限历史取得随源尺度的相遇控制，不把 fixed-\(R\) 对角选半径或 qualitative mixing 包装成已付的一致率。MC 多证书稿正在另一个完整非作者审查流程中处理必要范围修订，当前不作为本批前提。新接入的并发 CQT 只按其另行冻结的限定阅读范围处理，不继承未读祖先正文。

最初要求仍是原临界三维模型、固定 \(\Delta\in(1/2,1)\) 与固定正纯幂常数、全实网格上的唯一非零实 \(\mathcal S'\) 场、全部 Schwartz 矩、规范化二点函数、Euclidean/OS/反射正性/聚类、分离点光滑性、非 Gaussian 性与完整 Möbius 共形协变。\(V_R\) 归一化、条件化结论、IIC 的拓扑改善或一个辅助随机场均不能替代这些量词。此原始目标仍 OPEN。

## 上传后的并发核对与导航重建

本批 52 个 blob 已实际创建后，发布尝试 1 的新父树检查发现三份导航改变；它在创建任何树、commit 或更新 ref 之前停止，没有一次失败 CAS 被误记为成功。随后重新取得 main 2a681a4494ab5998af53f098089fd44e6938eaac、真实 tree b5de58f9dc4706d468550140f8a1f8aec5a3022d（12258 叶）。相对于上一 DV/EH 已验证提交的实际叶变化为 145，其中同 unit 14。新数学正文路径无冲突。

导航已出现 natural-FK original-prefix 的并发批次。Root 在本批只按实际路径观察其存在，已安排固定-head 主稿、完整审稿及后冻 B38 scope 卡的另行只读接入；未把未读正文当作 LM/IT 前提。130 件原生文件和四份 canonical 完全不改，原本三项导航插入重新加入三份新远端全文，插入逆操作恢复全部远端原字节。报告、远端观察、清单同时记录真实新基线；其他正文不改。

旧准备的六个行政/导航正文版本、完整最终路径身份、上传清单和 52 条实际创建记录先保存在本地历史档，再写新版本。已创建但不再用于最终路径的六个 blob 将逐个列入实际回执，不为使它们被引用而向仓库增加废弃稿，也不把既有上传伪称为零。新的实际上传只追加所需对象；最终成功仍以非 force expected-SHA 更新与全部固定提交完整回读为准。原目标及未付数学量不变。
