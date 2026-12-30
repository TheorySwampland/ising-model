# 固定 8f / 240 来源接续：真实揭示、清理变差与整平面接触

日期：2026-10-07。Unit：Ising 3.3.3。性质：只读来源审核及研究状态接续；不将其他 unit 的成果改列为本 unit 新定理。其他 unit、根规则和其文件均未修改。

## 1. 固定版本、读取范围和历史差异

本记录固定两个已经在本轮实际发布父树中保留的来源版本：

| 来源版本 | 树 | 在本 unit 发布链中的保留方式 |
|---|---|---|
| `8f1c8991fef2bbb57c8de0a54c35ba5771723568` | `8714c8217609c50793dc5271f9b3fd2a5db3dcc8` | 本 unit `3fcde578ed988459cad986d5bfa0fb95203f5531` 以它为实际父提交，保留全部并行变更。 |
| `240b360649f468716071ad53cf954038372e038c` | `60d87bac28f60e200ad411f4d2e266ce4e7ed1ec` | 本 unit `ee66c395f0f2814f653a010b1c26c87420a006c7` 以它为实际父提交，保留该批八个 Unit 2 文件。 |

Unit 2 的准确目录是 `research/critical-3d-ising-conformal-limit-2/`，区别于目录结尾为 `gpt-6-astra-pro-3.3.2` 的另一个 unit。所有来源按路径、固定 blob、假设和完整论证判断。

两份完整非作者源审已原样归档：

* [固定 8f 清理与 retained-cover 审查](review-peer-clearing-8f1c8991.md)：27,481 bytes / 369 lines，SHA-256 `b57229e81255b0eedb9e988ae82b0bdce4ed51abfc69ab1748de73be1a809e94`，Git blob `35ec95de919c021396f93233f5c606b942d05ba0`。
* [固定 240 清理变差、揭示基线与整平面审查](review-peer-clearing-240b3606.md)：37,323 bytes / 449 lines，SHA-256 `cc7f0d0eeaab145ba35a350fdbc3ff21a57338ab5aca332d6b315f0f7f5885a5`，Git blob `fbf54ea012aa9d6a99517725ba4dd82611cca80d`。

两份 memo 分别由不同的非作者调查分支完成；根代理全文读回了两份 memo，并重算其中本记录所用的有限代数、尺度预算和量词。根代理还已直接全文阅读 8f 的 `plane-erasure-prediction.md` 及其 review。240 的三份正文、三份 review 和完整旧新差异由源审分支直接逐式重建；根代理不冒称本次又全文打开了其全部原稿和全部历史 primary 证明。精确的逐来源读取边界、依赖 pin 和原始不等式位置保留在两份 memo 中。

[机器可读来源清单](concurrent-refresh-8f-240-manifest.json)保存 240 八个完整对象、源审直接读取的依赖清单和上述两份冻结审核的身份。读取 status / research-direction 的范围是相对 8f 的完整精确差异，不是再次通读二十余万字节的全部历史。

旧 [272 固定记录](concurrent-refresh-272d7a69.md)和 [52 固定记录](concurrent-refresh-52d694c8.md)保持其历史含义。**当前不能继续概括为“真实后验修正项完全没有控制”。** 8f 的独立揭示预测定理已经给出正比例控制；240 又增加非零基线后的局部增益。8f 清理/retained-cover memo 末尾关于“这些来源不控制修正项”的文字，专指其审核的清理和 cover 文件，不能覆盖同时存在、已单独审核的 erasure 定理。以下给出当前准确边界。

## 2. 三种概率实验及其不同目标

令有限自由零场源为 \(M_w=\sum_xw_x\sigma_x\)，\(w\ge0\)，记 \(V_w=E M_w^2\)、\(D_w=-\kappa_4(M_w)\)、\(\delta_w=D_w/(2V_w^2)\)。本文此处的 \(\delta_w\) 是原源第四缺陷；它不同于 GP 中表示 \(\chi_R/R^3\) 的局部记号。

| 实验 | 真实法则与目前可用结论 |
|---|---|
| 原源 \(Q_w\) 删除 | 用 \(w_xw_yG(x,y)/V_w\) 抽取有序端点，抽一条 sourced current 与一条 vacuum current，删除完整源组件；原方差损失的期望恰为 \(\delta_w\)。重复端点保留标记。 |
| 标记 double-vacuum 清理 | 一次抽两条 vacuum current，再在平面独立放标记/指数时钟；清除被标记命中的完整组件。顺次条件法则是剩余诱导图上的 rooted 重复源查询 \(Q_{e_z}\)，不是 \(Q_w\)。该实验已有选定尺度上的正累计损失。 |
| 原自旋的 erasure 预测 | 观测独立 mask 和其真实自旋值，保留全部旧 pin、诱导的 signed field 与真实条件分母。这是真正的非线性 spin posterior；它与 clearing 有精确修正关系，但两个实验不能混同。 |

所有删除量保持同一原源权及原 \(V_w\) 分母，不在每个余域重新归一化目标。整平面局部化另涉及固定对侧端点的 sourced-plus-vacuum 总组件，或其真实 cross-source 混合。

## 3. 8f 已经给出的后验控制与比较限制

### 3.1 真实 posterior 的正比例控制已经成立

来源：[Unit 2 的 8f erasure 正文](https://github.com/TheorySwampland/ising-model/blob/8f1c8991fef2bbb57c8de0a54c35ba5771723568/research/critical-3d-ising-conformal-limit-2/msg/plane-erasure-prediction.md)，blob `d1e40c252d13799ff195ee4cc7b4b3605e201708`；review blob `bfc3983b36f57c13284ab5d98d9182a5d635d7e5`。其旧 (1)–(16) 在 240 原样保留。

对非负体源 \(U\)、有限平面集合 \(\Pi\) 和均匀独立概率 \(p\)，设 \(F_z=E(U\sigma_z)\)、\(A_U=\sum_\Pi F_z^2\)、\(\kappa_\Pi=\max_z\sum_{v\ne z}G(z,v)\)。真实预测解释方差、对应 clearing 和修正分别为 \(\overline P_U,\overline H_U,\overline S_U\)，有

\[
\frac{pA_U}{1+p\kappa_\Pi}\le\overline P_U
\le\overline H_U\le pA_U,
\qquad
0\le\overline S_U\le
\frac{p^2\kappa_\Pi A_U}{1+p\kappa_\Pi}.
\]

证明保留真实 signed-field 组件分解与后验分母，用可观测线性统计 \(\sum_{z\in B}F_z\sigma_z\) 给投影下界。对 SQ 选定半径上的两块指标源或固定非零非负 smooth 源形状，修正核逐项非负与小强度 clearing 下界相配，再用真实 binary reveal 的非负交叉增益，给每个强度

\[
\overline P_{+-}(\lambda)\ge\eta_f\overline H_{+-}(\lambda),
\qquad \eta_f>0.
\]

这些统一正比例常数针对上述固定源形状，不对随尺度任意变化的非负数组声称一致成立；一般有限源仍有前面的有限投影式。这是实际后验的结果，应该采用。固定正比例尚不迫使大强度残余趋零，亦未证明全部记录可被固定平滑迹多项式逼近。本 unit 后继 [SL](../work/sparse-plane-linear-observation.md)保留其来源，并独立推出非均匀 mask 的显式线性误差与条件 Riesz 分支的连续记录。

### 3.2 两种直接 original-source 传递仍被排除

[8f clearing 正文](https://github.com/TheorySwampland/ising-model/blob/8f1c8991fef2bbb57c8de0a54c35ba5771723568/research/critical-3d-ising-conformal-limit-2/msg/plane-vacuum-clearing.md)，blob `73624e6caee7c389581f01465b7cc80b629e201b`，新增 (17)–(30) 经完整审核：

* 若每一步在给定完整历史和独立保留标记 seed 后，仍必须具有真实原源 \(Q_w\) 条件法则，则在 \(m_R\delta_R\to0\) 的确定查询预算内，覆盖固定比例标记的概率趋零。关键是补足为确定长度的完整查询序列后，它与保留的 seed 独立；这一点不是任意 coupling 都有的性质。
* 对 cross-source 总组件，contact-size bias 或“命中独立稀疏标记”的条件化仍使原源损失平均至多 \(C\delta_R\)，后一界对所有正标记强度一致。证明用联合 loss/contact 上界及同一外盒尾上的固定接触分位数；没有交换仅点态成立的强度极限。

这些排除的只是明确的比较机制。它们没有排除任意重耦合、依损失选择的 tilt、一个较小而有正确原源代价的组件并集，或其他直接原 current 估计。

### 3.3 retained-cover 逐项常数失败，全局补偿仍可能成立

[8f retained-cover 正文](https://github.com/TheorySwampland/ising-model/blob/8f1c8991fef2bbb57c8de0a54c35ba5771723568/research/critical-3d-ising-conformal-limit-2/msg/retained-cover-growth.md)，blob `cd477d2c2d086f8e88d25ea2d458739b6aa86c3b`，给出固定正耦合、最大度三、连通、处处正源且原缺陷任意小的有限树族，排除所有普适逐项上界 \(\Lambda_U\le C B_{4,w}(U)\)。

二叉树的 exact cover ratio 满足 \(r_h=(r_{h-1}/4+3/2)^2\)、\(r_h-r_{h-1}\ge2\)；单边接入完整图带来精确保留的因子 \(3/4\)。多个拷贝经长茎接到一条骨架后，根自旋趋于独立，原 \(\delta\to1/m\)；最后才对固定图加入小正源。

同一构造仍服从已有同源森林全局比较 \(A_w\le(1+t_{\max})\delta_w=3\delta_w/2\)。因此逐项 ratio 发散不能被称为全局比较的反例，更不是实际三维临界模型的反例。

## 4. 240 的三项真实新进展

固定 [240 的 Unit 2 目录](https://github.com/TheorySwampland/ising-model/tree/240b360649f468716071ad53cf954038372e038c/research/critical-3d-ising-conformal-limit-2/msg)；正文与 review 的六个 blob、全部字节元数据见来源清单。

### 4.1 清理过程的平方变差预算

`plane-clearing-variation.md`，blob `35959933d88594eedba15bcfaa181e128930151d`，(1)–(14)。对 SQ 选定半径上的两块指标源或固定非零非负 smooth 源形状，在同一个静态 double-vacuum 样本和独立指数标记时钟下，原源损失为 \(\ell_t\)，精确 predictable compensator 为

\[
\Lambda_t=\frac{a_R}{V_w}\int_0^t
\sum_{z\in A_{s-}\cap\Pi_R}F_{A_{s-}}(z)^2\,ds.
\]

\(\mathcal M_t=\ell_t-\Lambda_t\) 是 martingale，且在先外盒、后选定尺度的准确意义下

\[
E\mathcal Q_\lambda=E\mathcal M_\lambda^2
\le C\lambda\delta_R,
\qquad \mathcal Q_\lambda=\sum_{t\le\lambda}(\Delta\ell_t)^2.
\]

关键 rooted 四阶系数为
\(ED_w(A\setminus K)=D_w(A)+6E(\Delta V)^2-4F_A(z)U_A(z)\)。真实正 mixed-current activity 的 annealed 收缩给 \(E(\Delta V)^2\le2F_A(z)U_A(z)/3\)，再用空间响应界完成原尺度预算。它不依赖四阶量的确定域单调性。

任意事后选取、系数平方和至多 \(m\) 的实际历史跳跃，其期望绝对和至多 \(C\sqrt{\lambda m\delta_R}\)。实际总清理损失中，直接删除源端点的贡献消失，而双端仍存活的协方差损失保持正均值。

\(\Lambda\) 仍随机；许多小跳跃能产生正累计损失。选择某些历史增量求和不等于把相应组件并集从原图重新删除的损失。该结果没有改变 original \(Q_w\) 法则，也没有产生原 \(\delta_R\) 的正下界。

### 4.2 非零 baseline 后的真实预测增益

`plane-erasure-prediction.md`，blob `c3d27434ab2d4ad7bb91d3eaa2633e26bb521464`，新增 (17)–(25)。对实际旧记录 \(Y\)，令 \(c_z=\operatorname{Cov}(U,\sigma_z\mid Y)\)、\(v_z=\operatorname{Var}(\sigma_z\mid Y)\)、\(K=1+\kappa_\Pi\)。保留旧 signed pinning 后有

\[
E\sum_zc_z^2\ge(1-pK)_+^2\sum_zF_z^2.
\]

对双正源，写 \(J=\sum F_z^+F_z^-\)、\(Q=(F^+)^{\mathsf T}G_\Pi F^-\)，得到 \(E\sum c_z^+c_z^-\ge[J-2pQ]_+\)。准确 generator 是

\[
\frac d{d\lambda}\mathcal P_{+-}(p_\lambda)
=a_RE\sum_{z:v_z>0}\frac{c_z^+c_z^-}{v_z}.
\]

这里外面没有额外 survival factor；pinned 项已经为零。对同一 SQ 选定半径上的两块指标源或固定非零非负 smooth 源形状，积分给

\[
\mathcal P_{+-}(\lambda_2)-\mathcal P_{+-}(\lambda_1)
\ge c_f(\lambda_2-\lambda_1)V_R,
\qquad0\le\lambda_1\le\lambda_2\le\lambda_f^*.
\]

\(\lambda_f^*>0\) 是一个固定的小**总强度**区间。不能在任意大基线后把原 \(F,G,K\) 替换成随机条件对象，并声称同一比较自动重启。剩余关键量仍是全强度 conditional response 能否控制尚未解释的交叉协方差。

### 4.3 整平面接触的统一局部化

`plane-vacuum-clearing.md`，blob `e39f83ea54d14ea2c8072afc47f96e87500d5aed`，新增 (31)–(36)。保留完整整数 sourced-plus-vacuum current，实际 free-graph screen 与三维临界滑动 susceptibility 界给

\[
\mathbb P^{xy,0}(C_x\not\subset\Lambda_{LR})\le C/L
\]

对原选定半径及对侧源端点一致。证明先在有限边 cylinder 上用准确 count 概率、原 \(G_H(x,y)\) 分母和计数一阶矩紧性取得 TV passage，再过 first-exit；没有预先假设组件有限。有限屏障的六个反射面使用同一个 even torus，保留 exterior ratio 的平方。原文 white-source 文件中被采用的这段屏障证明不依赖其另一个白切线前提。

固定 \(a_R=(R+1)/\chi_R\)，有限 patch 和整平面接触量 \(a_RM_{R,L}\)、\(a_RM_{R,\infty}\) 的分布 TV 差至多 \(C/L\)。同阈值 CDF 与全部强度的 Laplace 差同时受此界控制。归一化不随 patch \(L\) 变化。

尚未证明 \(a_RM_{R,\infty}\) 在 \(R\to\infty\) 后远离零。每个固定 \(R\) 的组件有限且至少触面一次，只说明 \(M_{R,\infty}\ge1\)；由于 \(a_R\to0\)，不能据此交换大尺度与大观测强度极限。新的局部化消去了空间 patch 尾，没有消去小正接触量的概率尾。

## 5. 对本 unit 当前路线的影响

可继续采用的加强是：真实 posterior 的全强度正比例控制、小总强度区间的真实预测继续增长（残余条件交叉协方差下降）、同一 marked-current 清理历史的变差预算，以及强度一致的整平面局部化。四者的原法则、原源分母和取极限顺序均需保留。

这些结果不把总组件接触点变成一个条件单 current 的奇源集合；当前 source-cardinality mixing 定理的输入仍须另行核准。它们没有使全部宏观平滑迹观测充分，没有直接关闭 SG4b，也没有把原 \(Q_w\) 的第四缺陷变成正的宏观常数。

对 [ES](../work/even-sector-spectral-certificate.md)/[GP](../work/green-source-budget.md) 路线，没有新增实际 Q–Q 六次谱质量、低成本有限键源或正分离响应。对 [GH](../work/gaussian-heat-scale-bridge.md)，没有新增有符号尺度积分的累计下界。对 [CP](../work/cubic-boundary-extension.md)/[WN](../work/weak-noise-cubic-certificate.md)，仍须在同一个实际标度律分支上取得非零第四振幅。

原始目标中的固定幂、全实数格距强场律 F，实际非高斯性，以及同一律的完整高偶阶 SCT/Möbius 协变均未由本次来源更新关闭。该结论来自上述具体证明边界，不依据 unit 名称、编号或 status 标签的优先级。

## 6. 本记录的复核

240 源审者全文读取本统一记录，核准其负责的固定来源、概率法则、原分母与极限次序，并要求明确上述三个临界统一估计只作用于 SQ 选定半径上的两块指标源或固定正 smooth 源形状，及将含糊的 residual 增长改为预测增长／残余下降。根代理已逐处采纳这两项范围和措辞修正。实际父树元数据与本 unit 新稿的复核依各自发布检查及独立审查，不在这次范围复核中重复认领。
