# SP 接续：真实稀疏揭示的三阶预算与森林广源比较

2026-10-08 UTC。Unit **Ising 3.3.3**。本批采用三份已完成完整审查的证明：实际临界模型可用的硬揭示三阶系数 T3、森林单边源的全强度预算 FSR、森林广源的平方根缺陷比较 FD。它们支付的量不同；[原始联合问题](../input/problem.md)仍未解决。

本次准备以只读核验的 main 3a3508a4335e81173eb42b3517cce6b2e4fddad2、真实树 6eac18262bf57f0fddcd11dc8c8d52ff0ca294d4 为基准。该快照已包含本 unit 并发第92批与多个其他 unit 新批次。本批使用新文件及三个导航的纯插入，保留全部并发文件；最终发布仍须刷新真实 main。旧后台是否退出不作为安全前提。

## 1. 同一物理源与三个不同上界

T3 使用原零场两副本 σ、τ 和未改变的非负源：

\[
 X=\sum_xw_x\sigma_x,\quad Y=\sum_xw_x\tau_x,\quad
 V=EX^2,\quad q_x=\sigma_x\tau_x,\quad
 m=E[(X^2+Y^2)/(2V)\mid q].
\]

令 G_ij=Eσ_iσ_j、c_ij=G_ij²、F_i=E(Xσ_i)、s_i=F_i²/V。有限观测窗 I 上取 u_i≥0，使 M=D_ucD_u≤Id，并设

\[
 A=\sum_{i\in I}u_i^2s_i^2,\qquad
 \Pr(i\in J)=t u_i^2,\qquad
 \mathcal E(t)=E_J\operatorname{Var}E[m\mid q_J].
\]

J 独立于原自旋，记录包含全部揭示与未揭示标记。条件方差使用真实 allocation 原子概率；没有改成均匀符号先验。

| 结果 | 已证明的量 | 限制 |
| --- | --- | --- |
| T3 | 二阶与三阶揭示系数均为 O_B(A)，常数不含 I 的大小或 Σu_i² | 高阶余项仍只对固定实验成立；不推出任何固定正 t 的统一上界。 |
| FSR | 全部 t∈[0,1] 有 \(\mathcal E(t)\le t^2A/8\) | 任意有限自由森林，但源仅在一条边的两个端点；δ≥1/2。 |
| FD | 任意非负森林源有 \(\operatorname{Var}(m)\le2(\sqrt\delta-\delta)\) | 完整 allocation 的定性抑制；没有 t² 或 A 因子，不能移植到有环的临界 cubic。 |

## 2. T3：第三个观测坐标由协方差预算支付

[T3 正文](../work/third-order-sparse-revelation-budget.md)和[完整根审](../work/review-third-order-sparse-revelation-budget.md)证明：若每个顶点的 incident coupling 总量不超过 B，设

\[
 \eta=\frac{1-\tanh B}{2},\qquad d_*=1-\tanh^4B,
 \qquad
 \ell_{ij}=E[(m-1)q_iq_j],
\]

则真实有限掩码平均有

\[
 \mathcal E(t)=t^2L_{\rm er}+t^3T_3+O_I(t^4),\qquad
 0\le L_{\rm er}\le\frac{2A}{d_*},\qquad
 -\frac{4A}{d_*^2}\le T_3\le\frac{A}{\eta^3d_*^2}.
\]

二阶项保留 \(\ell_{ij}^2/(1-c_{ij}^2)\) 的真实分母。三阶项是三点条件方差减其三对条件方差的完整 inclusion-exclusion 和。三点 even 函数空间恰由常数及三个 pair characters 张成，实际 Gram 逆因此完整保留。

有限能量给每个 q 三点原子至少 η³，故 Gram 矩阵至少为 8η³Id。其非对角项由原 GKS 控制；resolvent 分解分成一个非负负项和一个非负正项。前者用 M≤Id 收缩，后者用

\[
 \sum_{k\in I}u_k^2c_{ik}^2\le1
\]

消去第三个坐标。这个式子来自真实协方差 Cauchy–Schwarz，含的是 G_ik⁴；它允许 i 不在观测窗。由此没有引入观测点计数。

对原临界三维最近邻模型取 B=6β_c。先固定每个实 R、有限 I 和最终 u，作自由外盒极限，再恢复完整 Gaussian 源；最后才变动 R、I。有限盒到最终 M 的 admissibility 用非负条目与绝对测试向量证明，没有从 entrywise ordering 错推 Loewner ordering。因此二、三阶常数对 R、I 一致；余项没有取得这种一致性。

同行 [CH 的后冻结接入](../input/sparse-observation/t3/postfreeze-ch/postfreeze-connected-hierarchy-attribution.md)必须同时保留：CH 已有直接 Gaussian/BSC 三阶公式及非正三阶修正。T3 不主张首次弱观测三阶控制，其新增对象是更强的真实硬揭示实验、pair 分母和三点 Gram 逆的两侧预算。TP 的有限能量 Gram 方法、WA 的物理 source contraction 也保持既有归属。

## 3. FSR：连通枝杈上的全强度预算

[FSR 正文](../work/forest-edge-source-sparse-revelation.md)和[完整非作者审稿](../work/review-forest-edge-source-sparse-revelation.md)保留任意有限自由森林、有限非负耦合及任意观测窗。源为 X=ασ_a+βσ_b，αβ≥0，a、b 为同一条边端点。

切开该边后，两半树的根 posterior messages 为 U、W；两半参考输出的实际联合密度是 1+rUW，其中 r=G_ab²。没有把两半输出在真实法则下误当独立。方差计算保留该密度后，树上的二元对称消息合成给平方信息次可加，每条边的收缩因子是 G_e⁴。算子预算分别控制两半的源端响应，再用原 F_a、F_b 和 V 归一化给

\[
 \mathcal E(t)\le\frac18t^2A,\qquad 0\le t\le1.
\]

已有 EG/LG 的条件二元比较及 ER 的实际 q 应用给对应 BSC/Gaussian 推论。旧机制的来源在[ER 后冻结归属](../input/sparse-observation/er/postfreeze-attribution/attribution-to-prior-channel-mechanisms.md)保留，ER 本身作为探索档案保存，未另计一项新增独审定理。

FSR 的定理不是缺陷趋零分支的估计：该两端点非负源满足 δ≥1/2。它支付连通枝杈的真实观测合成，却尚未支付广源路径混合的二阶平均。树 allocation、条件 2J、原 source-path 和 common-edge/connector 公式均已有 peer336 T3–T15，相关[作者接入](../input/sparse-observation/fsr/postfreeze-author-tree-intake/intake-and-fsr-attribution.md)与[reviewer 补记](../input/sparse-observation/fsr/postfreeze-review-attribution/attribution-adoption.md)独立保存。

## 4. FD：完整四源平均得到平方根缺陷界

[FD 正文](../work/forest-even-variance-defect.md)及[完整根审](../work/review-forest-even-variance-defect.md)允许森林上的任意非零非负源，包括全部叶源。沿用旧 T14 的原有序 pair prior

\[
 \pi(a,b)=w_aw_bG_{ab}/V,\qquad
 \operatorname{Var}(m)=E_{\pi\otimes\pi}(B-1),\qquad
 \delta=E_{\pi\otimes\pi}H_r .
\]

B 是两路径共同边的完整乘积，H_r 是其 connector 的 g_e² 乘积。逐条记录上 B−1 可以很大，不能直接用 H_r 控制。新计算保留四个原 source marks，对同一 quadruple 的三种配对先作精确恒等式，再在全部有序四源和中对称化，包括重复标记、空中央路径、零耦合及不同分量。

设 s_e=2g_e²/(1+g_e²)，δ_s 为同一个 π⊗π 下的 s-connector 平均，得到

\[
 \operatorname{Var}(m)=2(\delta_s-\delta),\qquad
 H_r\le H_s\le\sqrt{H_r}.
\]

Jensen 只在此时用于仍未改变的原概率，故 δ_s≤√δ，得到

\[
 \operatorname{Var}(m)\le2(\sqrt\delta-\delta),\qquad
 \operatorname{Var}(f)=\operatorname{Var}(g^{\rm col})
 \le4\sqrt\delta-3\delta .
\]

因此任意这样的森林序列只要 δ→0，完整 even 和两个 color likelihood 都在原法则的 L² 中趋于一。δ_s 是辅助 connector 平均，不是改变耦合后另一个 Ising 模型的缺陷。该结果不证明统一线性常数、不含弱强度因子，也没有将临界 cubic 换成树。

## 5. 同期远端前沿的实际含义

| 完整接入 | 已支付的原对象或兼容结构 | 仍不能代付的量 |
| --- | --- | --- |
| [peer332 第77批 TDC/OCL/SMR](../input/sparse-observation/peer332-batch77-intake/read-only-intake.md) | 所有实际 SQ 核的 Dirichlet/共同辅助占据 law 兼容；分离源反射减线性残差的谱质量方差，除单质量外严格正 | 辅助 law 与实际 occupation 的识别仍需同 SQ δ→0；未排除实际单质量核，未付 nonlinear CP6/CP14。 |
| [本 unit 并发第92批](../input/sparse-observation/concurrent-plane-families-intake/read-only-intake.md) | FUV 原完整源及原 pair+vac 法则的固定有限平面族联合比较；原法则二阶预算；UPF/FPG 的连续线性残差与 RFG 的扩充边界比较 | 固定 M,K,T 不能换成增长族或 hard nonlinear recovery；UPF 与更早 HPC 定性残差重叠已归属。 |
| [peer338 CQ](../input/sparse-observation/peer338339-batch03-intake/read-only-intake.md) | 原单副本 grid 的 joint predictor/conditional-variance ceiling 预算 | 非全源 Gaussian q-allocation；未付内部波动、自平均或 Var(m) 上界。 |
| [peer339 GR](../input/sparse-observation/peer338339-batch03-intake/read-only-intake.md) | 原单正电流 deletion-pressure excess 身份；原零场 marks 的正场 ghost 参照误差 O(δ) | 裸 ghost 附着有可与高斯化兼容的正基线，仍需 excess 或实际删除损失；正场 kernel 不能作为 PRW 的共同 kernel。 |
| [peer336 CH/TD](../input/sparse-observation/t3/postfreeze-ch/postfreeze-connected-hierarchy-attribution.md) | 已有弱 channel cubic、第四 connected tensor 分解、pair-response chain 预算 | 正热响应部分及正时间 hierarchy 仍开放；三阶展开不推出固定 t。 |

FUV 的原输出与真正删除输出的小强度误差为 O(t²δ^{1/68})，另有原 pair+vac 法则下 O(δ^{1/36}) 的平方预算；缺陷消失时可到每个固定强度盒的联合 TV 和占据向量 W₂ 结论。这是可用的原法则成果，但其完整正并组件 C、独立观察自旋和固定有限平面实验，均不能不加证明地替换 native 单流 T/S 或双副本 q 的观测。

HPC 已支付的完整微观单平面最优线性能量连续性及 HPS 的分离确定源扩展保持现有地位。TDC/OCL 又说明仅测试 Dirichlet 性或共同 Laplace law 不能排除实际 SQ 核；后续必须增加原 current 几何或真正的非线性 trace 信息。

## 6. 审查与继续推进

三稿均采用未修改的冻结版本：T3 的作者为 transport_review，完整非作者审查为 root；FSR 作者为 foundation_audit，完整非作者审查为 new_unit_intake；FD 作者为 foundation_audit，完整非作者审查为 root。FSR 的幅度常数有作者侧讨论；T3、FD 的根审均明确披露提前收到公式公告，以及旧来源/路径线索，没有把接触历史改写为纯冻结后首次接触。

完整角色、精确身份及读取边界见[来源审计](../input/sparse-observation-source-audit.md)和[原包导航](../input/sparse-observation/README.md)。本批三个新证明零数学程序、零图扫描、零 checker replay。旧来源里的执行归其原作者；文件身份和发布回读不是数学验证票。

下一步仍围绕实际原法则的定量预算：继续高阶 connected source tensor 与真实 posterior 的平均控制，同时研究森林广源中保留双路径平均的消息收缩。当前没有将尚未证明的六点 matching 候选、M4 热单调性或增长平面后继纳入结论。外部 M4 来源的[限定核对](../input/sparse-observation/primary-source-status-note.md)也保留了“辅助断言失败”与“主定理被否定”的区别。

原目标尚需固定正的实际非高斯幅度、同一个固定纯幂归一化与指数、全实 mesh 的唯一随机分布极限及全部 Schwartz 混合矩，并共同满足指定 OS、光滑分离关联和完整 Möbius/SCT 协变。三项新上界和同期条件结构均没有代替这些量词。[VAR 的真实65件回读](../input/sparse-observation/variance-publication-receipt.json)随批归档；本批自己的发布回执只在真实成功并全文回读后生成。
