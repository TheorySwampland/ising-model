# CAP 接续：正边质量、实际容量与共同流费用的采用范围

2026-10-08 UTC。Unit **Ising 3.3.3**。本批接续[完整题面](problem.md)，采用五份明确范围的研究稿及四份完整非作者审稿，并保留同期第90批的全部成果。原始固定纯幂、全实网格、全部 Schwartz 混合矩、非高斯 OS 与完整 Möbius 协变的联合命题仍开放。

## 1. 采用对象与实质结论

| 对象 | 采用版本与完整审查 | 数学作用及边界 |
|---|---|---|
| PL，[旧树族上的正边叶质量](../work/positive-leaf-mass-on-the-old-tree-family.md) | 原冻结 v1；与 CI 合并于[完整非作者审查](../work/review-positive-leaf-mass-and-capacity-interface.md) | 原 ordered source law 下，单流正边组件 T 的平均叶质量趋于 \(2+2\sqrt{1-1/b}\)，增广 C 的平均叶质量为 \(1+(1-1/b)L\)。这是旧 NT/TB 树族上的质量校准。 |
| CI，[单流正边实际容量接口](../work/single-positive-capacity-interface.md) | 原冻结 v1；同一完整 PL/CI 审查 | 保留实际 G 核和真正的单流两访能量；给出完整 total-record 下二色 binomial allocation 的准确条件律及低费用质量接口。PT、SCO、RC、IB、NB 的既有方法完整归属。 |
| PC，[正边组件的完整预测](../work/positive-tree-full-prediction.md) | 修订 v2；[完整独审](../work/review-positive-tree-full-prediction.md) | 在旧树族上计算 T、C 的实际 covariance 容量与完整非线性预测。平均叶质量比例趋零，但平均容量比例有严格正极限。 |
| PF，[森林共同流费用校准](../work/forest-shared-current-fee-calibration.md) | 修订 v2；[完整独审](../work/review-forest-shared-current-fee-calibration.md) | 均匀耦合森林上 \(\mathcal D_C=(1-\operatorname{sech}J)\varepsilon_C\)，并用旧 cavity 公式独立核对树族 \(\delta,A\) 及费用的常数。 |
| TH，[热响应容量路线的失败步骤](../work/thermal-capacity-attempt.md) | 原冻结 v1；[完整独审](../work/review-thermal-capacity-attempt.md) | 两次既有源 Harnack 的绝对界不能为原临界 Gaussian 源提供所尝试的正局部热响应下界；其误差比由已知原 mark 预算强制发散。没有得到新的正临界容量。 |

PL、PC、PF 始终使用旧 NT/TB 的指数增长树、叶源及 \(\tanh J=b^{-1/2}\)。它们提供有限法则和解析渐近的校准；没有把该树族当成指定三维立方临界态或其随机支配对象。CI 的有限与固定尺度推理保留全部采用输入，TH 的临界诊断只用明示的原态 Gaussian／infrared 估计。

## 2. 质量与容量必须分别计算

旧树族记 \(x=1/b\)、\(c=1-x\)、\(\chi=1+cL\)、\(V=b^L\chi\)。原第一电流的奇分量、正分量与增广分量依次记 \(S\subset T\subset C\)。

PL 证明
\[
E|T\cap I_L|\longrightarrow 2+2\sqrt c,\qquad
E|C\cap I_L|=\chi.
\]
PC 对每个连通观察集先在独立的新原 spin 样本中求完整条件期望。树的唯一 gate 使这个条件期望恰为非负线性组合，故
\[
\operatorname{Cap}_w(A)=\mathscr P_w(A)/V.
\]
这个一般 Markov／投影机制已在 TB12，PC 的新计算是正边填充后的实际加权占据与两组容量系数：
\[
\chi^2E\operatorname{Cap}_w(T)\to
 K_T=1+3x+3x^2+3x\sqrt{1-x},
\]
\[
\chi^2E\operatorname{Cap}_w(C)\to
 K_C=1+7x+3x^2.
\]
所以二叉树上平均容量比例趋于 \((13+3\sqrt2)/21>0\)。叶质量比例趋零与这个结论相容。该例不能用来否定 T 与 C 的平均实际容量比较。

原 odd-path 系数 \(K_S=1+5x+x^2\) 归属旧 TB15。PF 用旧 source-averaged-current-transfer 的有限 cavity 公式直接得到
\[
\chi^2\delta_L\to K_S,\qquad
\chi^2(A_L-\delta_L)\to2x(1+x).
\]
PF 的独审还把该有限 \(\delta_L\) 式与旧 TB14 作逐 L 解析核对，不依靠 PC 来倒推 \(A\) 的系数。二叉树上 \(A_L/\delta_L\to7/5\)，\(\varepsilon_C/\delta_L\) 与 \(\mathcal D_C/\delta_L\) 也有正极限；保留平方费用项有实际意义。

## 3. 两处单句修订与原对象保存

PC v1 的结尾把预测量的归一化省略了。唯一改动将 “vanishing averaged full prediction” 改成 “vanishing averaged normalized full prediction E[𝒫(T)/V]”。按其原定义，未归一化的 \(E\mathscr P(T)\sim K_Tb^L/\chi\) 增长，归一化均值才按 \(\chi^{-2}\) 衰减。PC1–PC20 的公式与证明全部不变。

PF v1 在 PF13 后把 \(\chi^3x^L\) 称作 “diagonal/source” 项。v2 的唯一改动说明它来自局部 cavity 项 \(\sum_iw_iF_i^3\)；原第一对 marks 的孤立重复事件对 \(\chi^2\delta_L\) 的贡献为 \(\chi^2x^L\)。PF1–PF17 全部不变。

两稿的 v1、v2、两份 freeze 与完整一行 diff 都保存。采用的是明确经过完整审查的 v2；冻结审稿不会被默默重定向到其他正文。PL、CI、TH 没有正文修订。作者较早 source-manifest 的 commit/tree 字段误标另有独立的 correction 文件，原字段和源 blob 均保留。

## 4. 第90批带来的实际模型后继

准备时最初基底为 0ca839d1。后续 fresh-main 检查捕获同 unit [第90批 74cbd4b4](https://github.com/TheorySwampland/ising-model/commit/74cbd4b46942c393345d1d760e64bcfbc5b38af8)，随后读到的 main 为 78f6b73a。Root 完整读 SMC、ZA、两份完整审稿和来源采用审计；[本轮接入](concurrent-batch90-capacity-intake.md)记录具体公式、原法则与阅读边界，新增独审票为零。

SMC 已在既有同一 SQ 上给原 S 本身正概率的质量与实际容量下界，并结合旧 IB 得
\[
\delta_R\ge cR^{-2/5}[\log(2+R)]^{-7/5}.
\]
这一结果完整归回已经发表的 SMC。其容量阈值仍可衰减，固定正下界继续开放。CI 冻结时的历史阅读范围不能用来否认这项后继。

窗口也保持原定义：SMC 的 whole-T containment 是固定放大窗 \(B_{LR}\)，源仍为 \(w_R\)。它直接支付该放大窗的较弱加权质量门槛；没有自动支付 CI 原 \(B_R\) 内的同量级一访下界，也没有把源换成 \(w_{LR}\)。

ZA 保留独立目标组件避开 T 的指示，给零穿越记录下的准确可达边核及 clipped 原四流预算。其 \(\varepsilon_{\rm ZA}=A-\theta_T\) 与 SC 的 \(\varepsilon_C=\rho-\delta\) 各有定义。由旧 NA/PT 和包含关系，
\[
A-\delta=2\varepsilon_C-\mathcal D_C
=\varepsilon_{\rm ZA}+(\theta_T-\delta),\qquad
0\le\theta_T-\delta\le\delta-\delta^2.
\]
这是已发表恒等式的标量接入关系，没有识别两个逐记录事件。两种总费用的 \(O(\delta)\) 控制可以相互使用，ZA18? 的核心平均仍缺估计。

## 5. 实际临界热响应支线为何停止

TH 把旧 SCO 的原 source-averaged deletion/edge-response 下界 \(r_i\le P(i\in T)\) 代入旧 NB 非负 observer 机制，得到真实容量的有限证书
\[
E\operatorname{Cap}_w(T)\ge
\sup_{\alpha\ge0,\ \alpha\ne0}
\frac{(\alpha\cdot r)^2}
 {2\alpha^{\mathsf T}(G\circ G)\alpha}.
\]
这只是把已证输入组合为明确优化问题，未证明该值在临界尺度保持正。

设 \(g_{uv}^{\rm src}=F_uF_v/V\)。两次既有物理源 Harnack 仅给
\[
\partial_{J_{uv}}\log V
\ge2g_{uv}^{\rm src}
\left(1-\frac{\delta}{(g_{uv}^{\rm src})^2}\right).
\]
在原 Gaussian 中央边上 \(g_{uv}^{\rm src}\asymp u_R=\lambda/R^3\to0\)。原第一 mark 的单点预测已经给 \(\delta_R\ge c u_R\)，从而
\[
\delta_R/(g_{uv}^{\rm src})^2\ge c/u_R\to\infty.
\]
该候选下界最终为负，和 GKS 的零下界合用只能返回零。这是这一具体绝对 Harnack 使用方式的失败；真正局部热响应、相对响应估计和匹配两访能量仍可研究。全体导数先在有限图使用，临界式通过既有固定源／完整源极限解释，没有微分无限临界 susceptibility。

## 6. 审查与检查的实际范围

五稿共同作者为 foundation_audit。PL+CI 与 PC 的完整非作者审查由 new_unit_intake 分别完成；PF 由 transport_review 完成；TH 由本次协调 root 完成。四个审查任务涉及三位不同审查者。共同祖先的旧审查、接入阅读、代码身份检查都不加票。

PL/CI 独立 checker 用图路径的精确二次扩域计算完成 13 个树 fixture，共 7201 个有序源对、339941 个叶观察路径；另有 6 个固定总流分配 fixture。PC 的另一个独立 checker 覆盖 7 图、21 个 law/graph fixture，其中 4 图直接枚举完整 spin 条件期望，共 91 个连通观察集、1344 个条件 spin 组；保留 1365 次原有序源对检查和 2154 个 off-path 支撑模式。没有调用作者 helper 或把前一个 checker 当成后一项的独立实现。

这些 exact 数值检查均已由对应非作者实际执行，冻结报告与代码一并保存。PF、TH 没有新数值数学测试，其证据是完整解析证明和独审。渐近常数的证明是收敛级数与支配界，未由有限拟合得出。

Root 全文读了五稿及四份完整审稿；另外完整读了 CMG 接入稿和 manifest、第90批五份正文，以及五个新 unit 的 ENTRY/README。各源 archive 的完整身份绑定与来源正文的语义阅读分开记载。Root 没有把所有嵌入祖先和外部原文都重新全文审查，也没有因为迁移文件而重复运行数学 checker。

## 7. 数据包、来源与后续发布

[数据包说明](capacity-calibration/README.md)记录历史绝对路径、实际迁入路径与重放行为。两套 PL/PC packet 各九件原样保留；重放会写报告，应在 disposable copy 上执行。迁入文件的身份由本批新 manifest 及实际发布后完整回读负责，不依靠历史路径恰好仍存在。

同步保存[CMG／自然平面接入](peer332-resolvent-intake/positive-potential-resolvents-and-markov-boundary-intake.md)。其有限 Markov 判别、原完整组件平面的 \(0<s<1/2\) Riesz 容量和 PB 预测费用分解保持各自范围。这个只读接入没有为 SC/CP 提供新的平均真空费用估计。五个新 unit 的[当前入口接入](new-unit-current-navigation-2026-10-08.md)也只采用其明确的导航范围，未凭 README 接受未贯通的长证明。

[CP 的实际发布回读](continuation-cp-publication-readback.json)随本批保存。当前批次仅在本 unit 添加文件，并向三个已有入口作可逆插入；第90批及此前86–89、TC/SC/CP完整保留。每次发布前重新读 actual main，完整逐叶及目录检查，使用 expected_sha、force=false；实际 commit/tree 与全部文件读回完成后才另记回执。本文件不预填未来发布成功。

研究继续面向原模型的平均费用、匹配能量或固定正 native/stopped 容量，以及原目标的固定纯幂振幅、全序列极限、全部混合矩、OS 与特殊共形协变。有限校准、条件接口和本批的失败路线记录不改变完整联合命题仍开放的状态。
