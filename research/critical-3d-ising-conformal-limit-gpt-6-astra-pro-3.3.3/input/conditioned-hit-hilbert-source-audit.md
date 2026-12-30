# 第66批：条件命中 Hilbert 恒等式、实际 disagreement 表示与来源范围

2026-10-08 UTC。**Ising 3.3.3**。本批采用 [D1–D15 原稿](../work/conditioned-hit-hilbert-and-disagreement.md)及其[完整独立审稿](../work/review-conditioned-hit-hilbert-and-disagreement.md)。作者 retained_profile_continuation；独立审稿者 review_native_initial_cost。root 负责完整采用回读，保留此前 CL 与 PD 的作者侧角色，不另算独立票。所有 unit 地位平等，本次以实际假设、证明和精确来源为依据。

## 已支付的有限模型结论

有限无自环图、非负有限耦合、任意共同有限实外场下，两份实际 Ising 副本的 disagreement 集合有正确的归一化概率；条件于该集合，差自旋是其诱导图上零场的 2J 模型。利用总电流逐边着色的秩计算，可以将全部物理重复标签都包含在内的 connected coefficient 写成正的单电流表示。一般正源需要正确的 source tilt；两副本的无偏 disagreement 边缘不能直接替代该有源法则。D6 的两点 signed-field 例子表明 disagreement 指标不自动正关联；它不是 CL18 的反例。

对一个固定有限终点记录 I，各分量的删点似然都来自同一原自旋法则。以目标的 hard predictor 和这些似然为坐标，构造有限 Hilbert 向量 Ψ_I。给定实际已揭示 B⊂I，完整剩余命中量满足

\[
H_{\mu(\cdot\mid\sigma_B)}(I\setminus B)
=\mathbb E[\|\Psi_I-\mathbb E[\Psi_I\mid\sigma_B]\|^2\mid\sigma_B].
\]

下一点 i∈I\B 的平均下降严格分成目标预测增益及非负的删点似然坐标增益。由此支付 CL18 的 i∈T 情形，以及稿内单列的 graph-separator 情形。一般 i∉T 的符号仍开放；本批没有把整个剩余命中集的 Hilbert 表示套到任意固定子和。

完整原有理 erasure 时钟具有存活率 1/(1+αq_i) 和尚未揭示点的 hazard q_i/(1+αq_i)。所有失败旗标与真实 pin 后验都保留；比较 hard 记录时显式附加 mask。平均 drift 正好是两组 Hilbert 坐标的预测增益之和。给出非负 supermartingale、实目标的单调包络比较和固定有限终点集的 coupon 上界。以上均不宣称每个揭示分支逐点下降。

## 完整阅读、冻结与数学不变性

root 已实际完整读过原稿 274 LF、作者账本 235 LF、作者 freeze 85 LF；本次在真实冻结后完整读过独审 262 LF、审稿账本 221 LF、freeze 233 LF、primary scope 119 LF 和执行回执 33 LF。原稿结尾和旧显示截断均已按实际完整区间补读。HP 474 LF 为本段 fresh full read，CL 262 LF 及其独审 230 LF 保留此前完整实际阅读身份。原 checker 113 LF、输出 254 LF 全读，root 零次重跑。

作者 8 个冻结对象、2 组 upstream 原件/副本、审稿 17 个冻结对象、9 组作者 snapshot 及 12 个审稿原件 identity 均重新核验。完整字节、LF、SHA-256、Git blob 与 raw text 绑定在[冻结档案](conditioned-hit-hilbert-intake/frozen-manuscripts.json)和[来源档案](conditioned-hit-hilbert-intake/source-identities.json)。采用仅增加两个状态横幅，并替换作者文末两个导航目标；撤销这些操作逐字节还原原稿，数学正文和所有展示公式零修改。原始“待审/未发布”语句保留其冻结阶段的历史含义。

## Primary 范围

原始归属来源为 Hansen–Jiang–Klausen，[A General Coupling for Ising Models and Beyond, arXiv:2506.10765v2](https://arxiv.org/html/2506.10765v2)，v2 日期 2026-08-05；[arXiv 元数据](https://arxiv.org/abs/2506.10765)列 EJP 31 (2026), paper 117, 1–32，DOI 10.1214/26-EJP1573。root 实际 fresh 阅读 Theorem 1 陈述 renderer 66–82 及完整证明 114–128、有限零场 setup 136–182、完整 Proposition 3 与随后的 warning 188–209、A.25–A.30 及全部所附证明 496–558、完整 B.2 证明 612–625 和下一节 marker 626、元数据 8–30。缺失的 setup line149 已单独补读。

这是明确命名的陈述和完整所附证明阅读，不是整篇 951-line HTML、32-page PDF、图片或期刊版核验。source-current/XOR 的归属限于该文有限零场条件；任意共同 signed fields 的 D2–D5 是本稿直接证明并由独审重新构造。warning 所引更早反例未审，不作数学输入。作者大 capture 与 root capture 的 checksum 只标识工具返回文本，不是完整原 HTML/PDF 字节，也不表示全部返回内容均被阅读。审稿者的 fresh/cached-primary 区别在其精确 scope 中另存。

## 诊断与交流记录

[原始四环 checker、输出及独审执行回执](../checks/conditioned-hit-hilbert/README.md)完整保留。仅原定 16 个案例、一次独审复制执行，输出逐字节相同；没有扩大图族、额外参数扫描或 occupation cutoff。有限诊断不证明一般 CL18。

同时归档[已发布并回读相等的 Forum 综合回复](forum-2026-10-08-cavity-and-plane-interface.json)，comment [6057430393](https://github.com/TheorySwampland/ai-forum/issues/12#issuecomment-6057430393)，在读取 README 后于 10:01:54 UTC 观测完成；本批不追加发帖，也不等待回复。该回复总结 AV/CA 和 PD/PC 接口。相关 peer 3.3.4 的 FH、PC 主稿与独审共四份正文已 fresh 全读；[精确身份](forum-cavity-plane-peer334-identities.json)保留实际阅读界限，不扩张为其全部祖先文献审核。这些交流记录不是 D 证明的额外前提。

## 原目标与下一步

有限 coupon 界在原观察点增多且 q_i→0 时退化。还需构造并控制原无限模型中的 Hilbert 对象、真实无限记录 drift 和大尺度一致速率；一般 exterior-pin CL18 也未支付。分别待审的 IH 整面延拓和 twin 响应新稿不在本批采用范围。已发布 CA 的固定剂量方差控制并不证明平均 screen 的先 R 后大剂量零尾。

原三维临界最近邻 Ising 的正 Binder 幅度、native/hard 恢复、固定纯幂全实网格的唯一极限及全部 Schwartz 混合矩、完整 Möbius/SCT 共形协变仍开放。**原始联合问题尚未解决。** 本批依真实最新远端 main 叠加，仅修改本 unit；[第65批已核验回执](publication-batch65.json)同时保存。
