# 第65批来源与适用范围：原独立删点模型的方差传递

2026-10-08 UTC，Ising 3.3.3。采用 [CA1–CA20](../work/cavity-calibrated-independent-vacancies.md) 和[完整非作者审稿](../work/review-cavity-calibrated-independent-vacancies.md)。原始“三维临界 Ising 模型的非高斯共形标度极限”联合问题仍未解决。

## 已采用的结果

固定实际临界零场自由态、原 SQ 高斯体源和完整平面精度，CA 构造原单洞 cavity 常数 \(\rho\in[\operatorname{sech}(6\beta_c),1]\)。\(\rho_L\downarrow\rho\) 来自有限自由盒局部插入期望，未使用无限体积配分函数。局部无其他洞时，真实 cavity ratio 位于 \([\rho,\rho_L]\)。

原独立有理 mask 在剂量 \(\rho\alpha\) 与 AV 退火 mask 在剂量 \(\alpha\) 可在完整可数 flags 上顺序耦合，前者包含于后者。固定 \(R\) 两个 mask 均有限几乎处处；耦合中保留全部缺席 flags。用实际删点图上的 DSS 单点上界支付不匹配点，得到对正高斯包络源
\[
0\le \mathcal D_{\rho\alpha,R}(c,d)-\mathcal A_{\alpha,R}(c,d)
\le C_cC_d\,\eta_R(A),\qquad 0\le\alpha\le A,
\]
其中
\[
\eta_R(A)=C_0A\{\epsilon_{L_R}+A n_{L_R}q_R^*\}\longrightarrow0,\quad
\epsilon_L=\rho_L-\rho.
\]
可取整数 \(L_R=\max\{1,\lfloor(q_R^*)^{-1/4}\rfloor\}\)。\(n_L=(2L+1)^2-1\) 在整数半径时为精确计数；实数半径时仍为上界，审稿指出的这一区分不改变任何估计。没有宣称 \(\epsilon_L\) 或 \(\eta_R\) 的幂次速率。

在假设的同一 SQ \(\delta_R\to0\) 分支上，原独立 mask 的协方差集中现在成立。特别地，\(\delta_R=D_\varnothing(w_R)/(2V_R^2)\)、\(v_B=V_B(w_R)/V_R\)，有
\[
\sup_{0\le s\le M}\sqrt{\operatorname{Var}_{\Pi_{s,R}}v_B}
\le\sqrt{2\delta_R/3}+\sqrt{\eta_R(M/\rho)}.
\]
严格半空间反射正源的标准差上界为
\(C^2\{\sqrt{3\delta_R/2}+\sqrt{\eta_R(M/\rho)}\}\)。
有界耦合差先给二阶控制；然后正负部分和极化覆盖固定有限个实高斯包络源。原独立 mask 加真实零场自由删点 spin kernel 的混合模型，全部这类混合四阶 cumulant 趋零；三个条件协方差涨落项被明确保留并支付。该混合模型不是实际 pin 后验。

## 来源及角色

Root 是本批 CA 的唯一作者；review_native_initial_cost 在作者冻结前未提供 CA 数学步骤，完成了对全部 CA1–CA20 的独立非作者审稿。Root 的完整回读是作者核验，不增加独立票数。

AV 是审稿人的先行工作，因此 CA 审稿不是 AV 的另一次独立审稿。[第64批 AV](../work/annealed-vacancy-comparison-and-variance-collapse.md) 已由 current_six_degree_continuation 完整独立审查；本批明确绑定其原始作者、审稿、两套来源账与冻结记录。CA 原稿中“AV 待审”的文字保留其开发时的真实历史。

| 对象 | Root 实际阅读及采用范围 |
| --- | --- |
| CA 作者348 LF、来源215 LF、冻结132 LF | 此前已完整自读并逐式推导；当前精确身份重新核验 |
| CA 非作者审稿320 LF、来源588 LF、冻结209 LF | 本批完整阅读；CA1–20 和审稿全部重建、来源范围及量词均检查 |
| AV 作者284/来源366/冻结162，独立审稿148/来源476/冻结274 LF | 第64批完整阅读及采用；当前精确对象与全部37项独立审稿绑定重新核验 |
| CLK303/审稿163 LF | 第64批新完整阅读；有限任意非负 pair 耦合与全部物理重标号的四阶比较 |
| PD234/审稿285、LQ265/审稿357、QT374/审稿300 LF | 保留此前完整实际阅读；CA 作者账逐项注明新增局部回读，未重记为本批新的完整上游审查 |
| DSS 原始来源 | Root 先前实际阅读有限 Theorem 1.1/Lemma 2.1 全证明及 Corollary 1.3 两个证明；没有本批新取整篇原论文之声明 |

精确记录在[来源档案](cavity-calibration-intake/source-identities.json)与[冻结全文](cavity-calibration-intake/frozen-manuscripts.json)。作者16项、13组原件/副本，审稿23项、21份来源快照及独立 AV 审稿37项均逐一按字节数、LF、SHA-256、Git blob 检查。历史读者专属 scope 未借用为 Root 的新阅读。原始来源 tool-return capture 仅绑定实际捕获字节，不等同整篇 HTML/PDF 哈希。

## 限制与下一步

这些是每个固定剂量区间上的结论，先支付固定 \(R\) 的自由图、绝对可和源与完整可数 mask，再沿同一 SQ 取 \(R\to\infty\)。没有对全剂量过程的路径 supremum 估计，没有全 mask TV 接近，也没有无权不匹配点数趋零的结论。对任意 Schwartz 函数的高斯包络不可自动假设。

CA 识别两个模型的平均 screen 在固定剂量下的常数重标度关系，并控制随机环境的中心化波动；它仍允许确定性的正残留。PD19?/AV23? 所需的 \(R\)-first 大剂量平均零尾仍开放，PS 的真实删点响应下界也未被方差估计替代。未证明 Binder 消失分支存在、正 Binder 下界、全部阶 Gaussian 性、原生 current 二阶预算、hard recovery、固定纯幂全实网格收敛或完整共形协变。

本批没有数值扫描。采用只增加两条状态横幅，数学正文与导航均保持；全部修改限定在本 unit。随批保存[第64批发布回执](publication-batch64.json)。
