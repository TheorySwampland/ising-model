# 第61批：原临界态反射平面与真实随机删除上界的采用范围

2026-10-08 UTC。Unit：**Ising 3.3.3**。本批采用 [PD](../work/reflection-plane-erasure-deletion-bound.md) 与 [完整非作者审稿](../work/review-reflection-plane-erasure-deletion-bound.md)。原始非高斯共形标度极限尚未解决。

## 1. 对象、作者与采用

作者 retained_profile_continuation；root 在冻结前参与来源指引、有限反射/BL、半空间边界和校准核对，属于作者侧。current_six_degree_continuation 收到冻结对象后完成完整独立非作者审查，未参与 PD 冻结前推导。root 本批承担作者侧核对和采用，不另算独立审稿。

| 原始冻结对象 | Bytes / LF | SHA256 / Git blob |
| --- | ---: | --- |
| PD v1 | 21075 / 234 | 21009f2eaedaeb0dfb1f776bfa6b8f773dbf5118d13d4128b0e51cb32be8136a / da63455f3854053f7fbf344552f9f33e4a5aaa62 |
| 完整非作者审稿 | 22734 / 285 | 2a2d61c36d93495fd0b07a37b68e93c7762abc94a34bf9549d00f03c07810b28 / ac2fc2c20dc3c3a53e7b473828ca4fe122d62f36 |
| 作者 peer intake | 13131 / 75 | 4a21767831362dce12503393641fcca47a6e92f8d6b9715cf34c2983fb20eb10 / 1f61a2fbfa004a73369064146b262aa171ae34f3 |

原作者于 08:21:09.638875 UTC 冻结；独立审稿于 08:42:47.421426 UTC 冻结。两篇主文只加历史阶段说明，正文、公式与导航目标保持。原文的待审/未发布声明保存为当时状态。精确原文和可逆采用操作见 [冻结档案](reflection-plane-intake/frozen-manuscripts.json)；[intake](reflection-plane-intake/peer-plane-scope-intake.md) 是作者的只读背景核对，未作为另一项独立定理采用。

## 2. 已证明的结构与观察界

有限反射图 \(V=D\sqcup P\sqcup\theta D\) 中，\(\theta\) 逐点固定 \(P\)，两开放半边无直接边。真实 pin pattern 下的 FKG 正包络和 DSS 均保持原条件 spin law；DSS 的比较态是删除**同一已观察顶点集**后的零场自由态。非中心化预测能量满足
\[
0\le P_P(F)-P_B(F)
\le P_P(Z)-P_B(Z)
\le G^{\rm f}_{V\setminus B}(Z,\theta Z),
\qquad Z\pm F\ \hbox{递增}.
\]
HP 的完整双无源 component clearing 给另一侧有限下界；该随机域与只删除 B 的诱导图不同，本文没有把前者的整个无限 component 极限作为既得结果。

给定任意整面图样 \(\tau\)，有限半盒的任意外边界和零外边界之间，在固定 K 上的 TV 距离不超过
\[
d_N(K)=\sum_{x\in K}m^+_{Q_N,\beta_c}(x)\longrightarrow0.
\]
四核共同 heat-bath 耦合夹住两个不必彼此有序的中间场；DSS 先去掉任意 signed plane background，再在非负场下用 GKS 恢复全盒耦合。平面边与外部 plus 边分别计入，角点不会重复。此误差统一于 \(\tau\) 和两侧可能相关的外边界。

先支付确定的 TV 误差，再按原 DLR law 对外部条件平均，得到原临界态中
\[
\mu(d\sigma_D,d\sigma_{\theta D}\mid\sigma_P=\tau)
=\nu^\tau\otimes\theta\nu^\tau
\quad(\mu_P\text{-a.e. }\tau).
\]
核 \(\nu^\tau\) 对任意 \(\tau\) 可测定义；原条件恒等式只在其应有的 a.e. 范围声明。固定 scale 的 cylinder/L² 逼近给完整微观平面上的反射预测恒等式。

对可和确定 precision \(q_i\)、原独立 flags \(\pi_i=\alpha q_i/(1+\alpha q_i)\)，同一完整 erasure 记录的 gap 由
\(\mathcal D_q(\alpha;Z)=E_B G^{\rm f}_{\mathbb Z^3\setminus B}(Z,\theta Z)\)
控制。以 \(\nu=\operatorname{sech}^2(6\beta_c)\) 保留 CS 的真实随机半差，完整 Gaussian gap 由 \(\mathcal D_q(\nu\alpha;Z)\) 控制。每个固定 scale 先过外盒/有限 pins，再去 source cutoff 和 observation window；所有 failure flags 保留，不需要先把噪声视为 \(\ell^2\) 向量。

## 3. 同一 SQ 校准与明确留下的速率

完整 Gaussian 平面算子是正 trace-class 核。QT 的两段二点包络、正 patch 的 Rayleigh 下界与新完整 Gaussian Schur 和，在原同一 SQ 上给
\[
\lambda_R^{\rm pl,G}\asymp\lambda_R/R,\qquad
q_R^*\le CR^{-1/2},\qquad
\sum_{i\in P}q_{R,i}\asymp R^3/\lambda_R.
\]
这是 bulk 单位下高度 \(\Theta(R)\)、质量 \(\Theta(1)\) 的自然平面实验。bulk 高度一的单层仅有 \(\Theta(R^{-1})\) 质量；两者不能交换，原有有界 RP profile 范围也未自动扩大。

仍需证明的充分预算是原同一 SQ 上
\[
\lim_{M\to\infty}\limsup_{R\to\infty,\ R\in{\rm SQ}}\mathcal D_R(M)=0
\qquad\text{(PD19?，开放)}.
\]
原 DSS 单 pin 与逐次删除给的是**删除损失上界**。适用的 Gaussian 系数包络下，总损失至多 \(C\alpha\)；这不能反向支付所需的剩余协方差小界。固定 R 后让 \(\alpha\to\infty\) 也不交换成这里的先 R 后强度极限。微观条件乘积不推出宏观 trace 条件乘积。

## 4. 实际阅读、来源和历史边界

root 完整读取了作者 234 LF、intake 75 LF、作者 ledger 192 LF/freeze 161 LF、检索记录 36/46 LF，以及独立审稿 285 LF、ledger 323 LF/freeze 201 LF。一次聚合输出中 ledger/freeze 被截断，已按完整范围重新打开；最终阅读声明来自补齐后的实际输出。root 已有 QT 374 LF 及其审稿 300 LF 的完整读取和独立公式复核；其他旧输入的本次/历史读取以各精确记录为准，不把核身份自动称为新全文审计。

root 直接读取 [DSS v3](https://arxiv.org/html/2107.09243v3) 的假设/推论 rendered LF45–82、完整有限主定理及 Lemma 2.1 LF115–262、两种 Corollary 1.3 证明 LF263–286。[ADS](https://arxiv.org/pdf/1311.1937) 实际读取主定理陈述 LF310–319、完整 §1.4 应用 LF363–478、Appendix B 命题及证明 LF1872–1937；临界连续性保持为已建立输入，没有声称新审完其 33 页主证明。DSS v3 日期为 2022-03-28，渲染模板日期不作为新版本。捕获身份指 tool-returned excerpts，并非完整原 HTML/PDF 字节。

独立审稿全文读取 HP 474 LF、reflected-current 375 LF、QT 374 LF及审稿 300 LF、CS 220 LF、HG 192 LF；另实际重开上述原始接口，并从精确绑定返回记录读完整所需 DSS 证明及 ADS 应用/Appendix B。作者 intake 的六篇 defect 文稿，这次 root 与审稿人只核身份并读作者 intake，均不借用作者的完整正文读取身份；它们不是 PD 的数学前提。原作者读取与当前审稿读取逐人分列。

21 个作者绑定输入和 23 个审稿绑定输入、各冻结原件重新核验；无数值试验、无 metadata builder 执行。完整身份、角色与逐项读取范围见 [来源档案](reflection-plane-intake/source-identities.json) 和 [manifest](reflection-plane-source-manifest.json)。后续 plane-screen 研究、peer49 三 pin 稿及未闭合二阶探索均不是本批前提。[第60批发布回执](publication-batch60.json) 作为上一自然批次历史保存。

本批只写本 unit，其他 unit 地位平等且只读。原无条件 Binder 幅度、完整二阶/native/hard 与 retained CP17 恢复、固定纯幂全网格全部矩及完整共形极限继续开放。
