# 第53批：原硬边界有限恢复预算、peer 第十三批接入与符号来源边界

2026-10-08 UTC，Ising 3.3.3。此批采用 HG 的完整有限证明与真正非作者审稿，并保存三份已经完成、此前尚未发布的接入／来源记录。原始三维临界非高斯共形标度极限仍开放。所有数学地位取决于模型、假设、证明与来源，unit 编号没有优先级。

## 1. 本次实际采用的文本及角色

| 文本 | 原始 bytes / LF | SHA256 | Git blob |
| --- | --- | --- | --- |
| HG 作者：硬边界与 Gaussian 外部目标 | 12749 / 192 | bff4f6866706e112756e092507ed1a909dcaf83851c89817ac63362ec6930fb7 | 00b00b5046b5589147fbec5407686bda8525f80e |
| HG 完整非作者审稿 | 27423 / 219 | d323e9ce4d57a1135a0075b56ec2d3c640c7a88c8c80b0e34d0488c62734069f | c7a4112e76d788d0014d21b785b283631cacbc9a |
| 3.3.4 第十三批接入 | 28923 / 423 | b6c8fc1147ed1c120b6c1c35a5c9811485d80f856d70819b72a07e225f4ebf25 | c3cddcc8817e8063d29e105bb13ab4adf2a2faf9 |
| 3.3.4 OP 新组合独立复核 | 13664 / 213 | 412cced3f99f78d924195ceec0b42ef69554e9a3270e5406bb1561048484ae91 | 1b29c70cd0fdbce11618d01b08313754142affb4 |
| Shlosman 来源范围与重复标签 | 16760 / 230 | 97e0f8d778870716ccd5529adab874e170bc0b2a27d67701422a36605586c253 | 10891aefa29c3d9b5143848b3fb535fa72f94b8c |

HG 作者 retained_profile_continuation；完整非作者 reviewer 为 review_native_initial_cost。审稿者在 HG 冻结后受派，未参与它的推导或冻结前反馈。Root 冻结前重算过 Riccati 主链并要求区分 patch 与完整边界，属于已披露的前期参与，不计作额外独立审稿。本次 root 已全文读取 HG 192 LF、审稿219 LF、双方89/225 LF来源表并逐步重算全部 HG1–HG20。

接入者 retained_profile_continuation 未参与 3.3.4 的 OP/MF/GB/US/native PC 或其审稿。其 RP 作者与 UE 思路参与角色继续保留，不能据此给 UE 自审。Root 完整读取423 LF接入、213 LF OP复核及563 LF来源表；该接入者对17份 peer 文件的完整阅读、两份导航的局部阅读与祖先未读范围仍是其个人的准确记录，不升级为 root 逐篇重读全部 peer/primary。Shlosman 来源核查者是 review_native_initial_cost；root 完整读取230 LF报告、186 LF ledger及两项标签转移证明。

五份历史原稿都按其冻结字节保存于[原文档案](hard-boundary-and-peer-intake/frozen-manuscripts.json)。采用仅添加说明段；原证明、范围、历史 pending/no-publication 字样不被追改。原先“另行安排 Shlosman 核查”的历史语境由本来源说明和当前来源报告接续，不假定该核查取得了全文。

## 2. HG：原实验中的精确补揭与真实后验耗散

令 \(\mathsf H=\sigma_I\)，\(Y_i=\sqrt{s_i}\sigma_i+N_i\)，原有限 prior 保持零场、有限非负 pair 耦合。对 \(F=\Phi(\sum a_{1j}\sigma_j,\ldots)\)，\(\Phi\) 为 Euclidean one-Lipschitz，取同支持正 envelope \(Z=\sum_j\|a_{\cdot j}\|_2\sigma_j\)。原差
\[
\Delta_s(F)=P_{\mathsf H}(F)-P_Y(F)
=E\operatorname{Var}(E[F\mid\mathsf H]\mid Y)
\]
使用真正嵌套的 \((Y)\subset(Y,\mathsf H)\)，没有把硬记录误认为包含 Gaussian 噪声。

外部目标在 I 上系数为零，Gibbs Markov 性只允许用 I 的**完整内边界** B 代替完整硬记录。按固定顺序补揭 B，排除本点 Gaussian coordinate 定义真实背景 \(\mathcal O_k\)、本点 prior mean \(m_k\) 和 target half-jump \(a_k\)，有
\[
\Delta_s(F)=\sum_k E[a_k^2v_{s_{i_k}}(m_k)] .
\]
这是同一增广滤过的正交增量，不是不同背景的任意拼合。二值 MMSE 的绝对界是
\[
v_s(m)\le k(s)=e^{-s/2}E\operatorname{sech}(\sqrt s N)
\le e^{-s/2}\min\{1,\sqrt{\pi/(2s)}\}.
\]
任意有偏先验不满足 \(v_s(m)\le(1-m^2)k(s)\)：固定 s 时该比值随 \(|m|\to1\) 趋1。这个一般标量事实不是对固定度临界背景可达到所有偏置的断言。

DSS 的 normalized single-pin 形式和有限有序 coupling 给 \( |a_k|\le \sum_jb_jG_\Lambda(i_k,j)\)。更核心的 FKG 比较是 \(h\pm g\) 递增，其中 \(h=E[Z\mid\mathsf H]\)、\(g=E[F\mid\mathsf H]\)；因此 \(\Delta_s(F)\le\Delta_s(Z)\)，不改变外部目标的支持。

令 \(D=\Lambda\setminus I\)，\(s_i=tq_i\)、每个观察点 \(q_i>0\)，定义
\[
c_i=\sum_{j\in D}b_jG_{D\cup\{i\}}(i,j),\qquad
K=\sum_{i\in B}c_i^2/q_i.
\]
所有图仍取 induced 原耦合。\(h\) 与 \(\sum c_i\sigma_i-h\) 递增；真实 Gaussian 后验 FKG、有限 Gaussian filtering 和 Cauchy–Schwarz 得
\[
D_Z'(t)=-\sum_iq_iE\operatorname{Cov}(Z,\sigma_i\mid Y_t)^2
\le-D_Z(t)^2/K,\qquad
\Delta_{tq}(F)\le\frac{D_Z(0)}{1+tD_Z(0)/K}.
\]
\(K=0\) 时差为零。没有 Gibbs spectral gap、critical strong mixing 或未证 surface exponent。

## 3. 有限上界的空间与极限边界

同一 SQ 上，完整硬域本身位于固定 \(O(R)\) 容器、整个内边界 \(O(R^2)\)，且边界 \(w_ir_i\ge a_*>0\) 时，
\[
\Delta_{\alpha q}(F)\le
\min\{B_0,\ CB_0(\lambda_R/R)k(a_*\alpha/\lambda_R),
CB_0\lambda_R^2/(\alpha R)\}.
\]
先固定 R、有限完整观察域与有限 source，过 outer free volume，再恢复可和 source，最后变动 R 和 \(\alpha_R\)。足够大的 \(\lambda_R\log R\) 级精度给一个充分恢复窗口；不是必要阈值。它没有证明 R 先趋无穷、M 后趋无穷的 uniform large-strength tail，即使另外在同 SQ 假定 \(\delta_R\to0\)。

全 Gaussian strip 的无限切向面具有 \(q_z\lesssim e^{-|z|^2/(2R^2)}/\lambda_R\)。沿原外半空间路径的 GKS 下界只指数衰减，故任何正外部源点都使固定 R 的 \(c_z^2/q_z\to\infty\)，从而这个确定 envelope 的 \(K=\infty\)。真实差仍有界；该发散不是恢复失败的反例。补揭有限 patch 后的剩余硬记录能量必须保留。

## 4. peer 接入的可复用事实与额外输入

[第十三批接入](peer334-batch13/intake.md)分别记录原 Gaussian source、同一 SQ、完整 Gaussian/erasure benchmark 的差别及全部强度量词。MF 的变量增强精度保留精确 gradient correction，给 \(A_G\le C(\delta^{2/3}+\alpha^2)\)；与 MP 固定 cutoff 和 GB 完整线性减除下界组合后，US 给
\[
c\delta_R^2\le A_G(R,\alpha)\le C_m\delta_R^{1/(m+1)}+C(2/3)^m,
\quad 0<\alpha\le\alpha_0 .
\]
因此任意同 SQ 子列的 Binder 消失，等价于所有小正强度上的增益一致消失，也等价于任意指定的小强度 schedule 上消失。E 的误差仍带 \(\sqrt{1+\log R}/(\alpha R)\)，没有无 cutoff 的 E converse。

Native PC 的原 capacity/NA 输入与同 SQ shell 查询，给真实但衰减的下界
\[
\delta_R\ge c\frac{\chi_R}{R^2\min\{\log(2+R),1+\chi_R^{2/3}/R\}}
\ge c\chi_R^{1/3}/R\ge cR^{-1/2}.
\]
这是 positive amplitude 的下界问题的进展，不是已得 \(\liminf\delta_R>0\)。其 reserve-gate 充分条件尚缺原临界 law 中固定正概率与有界累计费用；其 tube capacity 反例只针对明确条件 parity fiber，不能转成整个原临界态的反例。

[OP 独立组合复核](peer334-batch13/review-peer334-positive-source-combinations.md)清楚保留两条不同来源：固定各奇次数的共同 \(\gamma<2/3\) 使用额外 pure mixed-spin Shlosman 符号；单个非负 source 反复使用的解析余项使用 Lee–Yang/Herglotz。后者不是任意 signed Gaussian direction 的统一余项。OP 本身不提供 growing-degree 常数或已发表 WF 的自动增强。

[Shlosman 来源范围](shlosman-pure-sign-source-scope.md)证明两种重复标签转移，前提是 distinct-label 定理涵盖任意有限零场 pair 铁磁图。原 CMP 八页证明仍未取得；官方摘要与定理存在已核对，完整图类假设和组合证明未新审。Root 此次也直接打开官方 Springer 页核对摘要与出版信息，只取得订阅预览；没有重复尝试受阻全文、没有伪造 PDF 哈希。该外部文献输入继续明示，不由 CJN coupling derivative 替代，亦不加入 HG 的前提。

## 5. 本批验证与剩余原始目标

HG reviewer 全文新读 EG/BL/SH/SQ 各作者与对应审稿八份 immutable 文件；它们的历史祖先和 primary 范围继续独立注明。Root 此次完整重读 SH222 LF，DSS 原 HTML 的 setup/Theorem 1.1/(1.3)/Corollary 1.3 和 \(\beta<\beta_c\) mixing 范围；未声称新审完整 DSS induction。所有当前采用原稿、review、source ledger 和明确存在的 source 文件按实际 SHA256/Git blob 重核；读取元数据不是数学证明的替代。

本批无需数值模拟或枚举，不重复运行不相关的 peer checker。新副本和索引只在本 unit；其他 unit 只读。准备基线为[第52批](publication-batch52.json)，发表前再读 main、比对本 unit 叶对象，构造 fresh-base 完整 tree，逐叶核查没有外 unit 差异后非强制提交，并回读不可变 commit 和完整树。

未完成的仍包括：实际自适应 current 二阶／\(B^-\) susceptibility 预算；真实原 native 或完整分隔边界恢复；正 Binder 幅度；固定纯幂实网格全场及所有 Schwartz 混合矩；唯一性与完整 Möbius/OS 合取。有限恢复、条件 Binder 等价与来源核查不能合并成已解决原题。
