# 第126批：原 Gaussian 初始重叠在正密度尺度上的无条件余量

Unit 仍为 **Ising 3.3.3**。本批采用 [SIE](../../../component-small-ball-response/review/quantitative/preparation/source-copies/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/selected-original-gaussian-scales-and-positive-initial-overlap.md) 及其[完整非作者审查](../../../../work/review-selected-original-gaussian-scales-and-positive-initial-overlap.md)。结论是在真实临界模型、原始完整 Gaussian 四物理标记先验下，构造具有固定正初始重叠余量的实际尺度集。**不假设 H/IP-H，也不假设四点亏损趋零；原非高斯共形标度极限仍为 OPEN。**

## 1. 已付结论与尺度

令原始 \(\pi_R(a,b)=w_R(a)w_R(b)G_{ab}/V_R\)，\(P_{U,R}=\pi_R^{\otimes2}\)，
\[
 \xi_R=\frac{g_4(a,b,x,y)}{G_{ab}G_{xy}},\qquad
 c_R=E_{P_U}\xi_R=\frac{EX_R^4}{V_R^2}=3-2\delta_R,\qquad
 Q_{0,R}=\frac{\xi_R}{c_R}P_{U,R}.
\]
所有源和归一化均为原完整 Gaussian；四个位置是有序物理出现次数，重复标记首先保留，再在需要时支付其质量。

第一项是全实尺度的平方磁化方差下界：
\[
 c_R-1=\frac{\operatorname{Var}(X_R^2)}{V_R^2}\ge\kappa>0
 \qquad(R\ge2).
\]
它给的是 \(\delta_R\le1-\kappa/2\)，并非 \(\delta_R\) 的正下界。因此这一步不证明非高斯性。

第二项使用 3.3.7 已证明的**同一个** \(\mathcal E_{1/2}\)，其对数下密度至少 \(1/5\)。存在固定 \(u,\theta,d,K_\xi>0\)，使每个足够大的 \(R\in\mathcal E_{1/2}\) 上，
\[
 \Omega_R=\{a,b,x,y\in Q_{uR}:\min_{i<j}|z_i-z_j|_\infty>\theta R\},
 \quad
 E_{P_U}[(\xi_R-1)1_{\Omega_R}]\ge d,\quad
 1\le\xi_R\le K_\xi\ \hbox{在 }\Omega_R.
\]
因而对 3.3.4 TV 已定义的原初始余量，
\[
 B_R=E_{P_U}\min\{c_R-1,\xi_R-1\}\ge b>0,
 \qquad
 1-\operatorname{TV}(Q_{0,R},P_{U,R})=\frac{1+B_R}{c_R}
 \ge\frac{1+b}{c_R}.
\]
重叠恒等式本身归 TV；本批新增的是在这组无条件实际尺度上的正余量。

## 2. 为什么证明保留了原法则

证明先在同一原临界自旋态中放置两个较窄 Gaussian 探针。MMS 加已发表的**相对尺度红外界**使某个平移位置的互协方差至多为自身方差的一半。GKS 的非负二次协方差张量把探针乘积的方差下界转回原宽度的平方磁化。这里不能以两个独立采样的自旋态替代，也不能仅由绝对红外上界推出相对比较。

随后截去较窄探针的 Gaussian 尾部，以四阶矩上界显式支付误差，获得原四标记超额 \(\Gamma-P_U\) 在小中心立方体内的正质量。原方差 \(V_R^2\) 一直保留，较窄探针只用于下界。

SD 的原尺度比界保证中心立方体内的六个二点函数都有同阶下界。Lebowitz 将原有限测度 \(\Gamma\) 上任一近标记事件控制为三个真正的两对先验之和；每一物理对分别按配对或两个独立边缘计算。六对的总近碰撞费用趋于零，选定固定小 \(\theta\) 后仍留下正超额。最后在该区域同时上下控制二点函数，得到有界 \(\xi_R\)。此过程没有先改成“标记互异”的条件法则。

有限源到完整 Gaussian 的步骤仅需固定 \(R\) 的有界自旋、\(\ell^1\) 源和正项求和。不引入新的全电流记录极限、删图比较或查询策略。

## 3. 已有工作与一次出处修订

| 已有来源 | 原来已付的内容 | 本批的使用边界 |
|---|---|---|
| 3.3.2 FVR | 正紧支撑探针的平移方差比较、远距协方差衰减、GKS 混合平方比较 | 这些工具无条件；其后续相对方差反演才需要非高斯锚。SIE 不能将整篇工具误归为条件结论 |
| 3.3.7 SD | 精确实尺度记录集合、\(1/5\) 下密度和 \(\Xi(t)/\Xi(R)\) 界 | 原样使用选择器，不声称新选择定理或任意子列相交 |
| 3.3.4 TV | 精确初始重叠公式；H 条件下的正余量 | 本批在指定实际尺度集上去掉该 H 前提，未去掉后续历史费用 |
| 本 unit RA、旧 unit IM、3.3.4 SL | MMS/相对红外接口、完整 Gaussian 归一化和初始四标记法则 | 不将其祖先或已读审稿计作新独审票 |
| 3.3.2 NMS | 另一负四阶核归一化概率下，至少一对标记宏观扩散 | 其概率除以未知 \(3-c_R\)，与 \(\Gamma-P_U\) 不同；不识别两个尺度集，也不声称六对全分离已由它支付 |

TGT 是本稿唯一证明作者。Root 在作者双件真正冻结后才首次取得新证明，并完整重建 SIE1–38 及未编号限序/范围段。审查提出一次**出处修订 A1**：明确 FVR 的无条件先驱工具，区分 NMS 的概率与尺度集。另冻 v2 仅实施可逆文字补充；全部公式、常数和策略不变，v1 两件保留。Root 逐字核对五项正反替换和完整 447 LF 数学保护区后，给出一份完整非作者 **PASS**：必改归属1项已解决，数学修订0、未决0、祖先新票0；作者完整读回审稿双件并接受。

实际读取、四项身份、原件及修订映射见[来源账](../../../selected-initial-excess-margin/source-identities.json)。本批 root 亲读十四项直接主稿/审稿 3280 LF，另完整亲读 FVR/NMS 四项 768 LF；没有继承子代理的阅读范围。Primary 只采用 ADC v4 Theorem 5.6 (5.24) 的真实相对界，未把四维主定理用于三维，也未声称整篇重新审查。

## 4. 并行接续、剩余缺口和下一步

本批最初核对 main f5aa2cacc2449ef140ef65afbbece5e847924a1b，组装时刷新到实际 main 943d419ec70e758dc5f242df1253c98b0af39d6c、完整 tree 13d6364e4ec88771ff85ded72313ab92acdc1c86（14506 项，无截断）；发布时还会按当时实际新父核准所有非本批叶。新 FKM/GN 导航增量已完整读取，尚不作为亲读其全部证明；NA/HR 等同 unit 并行接续与其他 unit 均保持原样，三个导航仅加一段可逆文字。

Root 已完整接收新 NA 主稿/审稿，记录其局部自然输入误差只有 \(R^3/V_R^2\) 的量级、固定直径标记扇区未加权误差为 \(o(\delta_R)\) 的明确范围；这不是 SIE 的证明前提，也没有新审稿票。较早的 HR、3.3.5 MS/RP 和 3.3.4 HM/TCM/DCI 已读范围另有实际记录，未将其后段未付量并入本结论。

本批不能给出所有实尺度的 \(B_R\) 正下界；不能保证任意指定的 \(\delta_R\to0\) 子列与 \(\mathcal E_{1/2}\) 相交；也没有整个 \(\xi_R\) 的一致可积性结论。初始有界正超额还须通过保留原先验、归一化、条件核和策略的历史比较才能用于查询响应。第125批已付的初段消失继续有效，晚期完成 \(\chi\)、剩余源倒数、原生正捕获和四点正幅度仍未付。

随后方向是检查整个初始似然在这些实际尺度上的矩控制，以及已经完整独审的原 proper-Q 根簇高阶矩候选能支付哪些真实历史成本。两者都不自动支付上述倒数，也不替代原问题的固定纯幂、唯一全网格分布/Schwartz 矩极限及 Möbius/SCT 协变。

本批无数学程序、模拟、枚举、收到 helper 执行或其他 unit 写入；实际发布和全量不可变正文回读事件由[发布清单](../../../../output/continuation-selected-initial-excess-margin-publication-2026-10-09.json)与后续真实回执记录。上批真实回执安装于 [publication-batch125.json](../../../publication-batch125.json)。

