# 四点碰撞收缩批次：固定来源与接续边界

记录日期：2026-10-07 UTC。Unit：**Ising 3.3.3**。本记录对应 [BC 完整证明](../work/fourth-block-collision-separation.md)与[完整非作者审查](../work/review-fourth-block-collision-separation.md)。所有其他 unit 均只读。

## 1. 本批实际增加的结论

有限非负对称四张量若每个 fixed-pair slice 均为正半定矩阵，则同一对标记落在同块的质量 \(m_2\)、三标记同块的质量 \(m_3\)、四标记同块的质量 \(m_4\) 与总质量 \(m_0\) 满足

\[
m_2^2\le m_3m_0,\qquad m_3^2\le m_4m_2,\qquad m_2^3\le m_4m_0^2.
\]

前两式分别来自矩阵与标量两次 Cauchy–Schwarz。原始 DSS 的逐 spin-pair covariance 零场最大值，经任意 signed source 方向二阶微分，给出实际负四累积量需要的 slice 正性。没有使用任意 signed 线性组合的 covariance Loewner 最大值。

在既有 Gaussian 原源和实际增长输入下，对根定相对坐标的 Gaussian 和 \(A(N)\)，取 \(A(N)/N^\gamma\) 的运行纪录集合。纪录性质同时约束所有更小相对尺度，进而把完整四点聚集概率压到 \(C\varepsilon^\gamma\)。八个平移立方网格与有限张量不等式给全部六个点对的近碰撞上界 \(C_\gamma\varepsilon^{\gamma/3}\)。

旧 MS 的根定／实际相对律比较及尺度上导数 9，使运行最大值只在纪录集合上增长。结合旧 \(A(N)\ge cN^{59/12}/\log(2+N)\)，得到纪录集合的下对数密度

\[
\underline d_{\log}\mathcal E_\gamma\ge
\frac{59/12-\gamma}{9-\gamma},
\qquad 0<\gamma<59/12.
\]

因此可抽取一个在所有点对重合对角线上均为零、Gaussian 积分为一的非零正 tempered 四核。四个固定非负光滑紧支、支持两两分离的探针能检测该核。这是除以原始 \(B_N\) 后的四点结论；实际 \(B_N\) 的非零极限、固定纯幂全序列场律和 SCT 均未证明。

## 2. 固定来源及本轮 root 实际读取范围

Peer 3.3.2 的固定提交为 [a3514b234d3ada80f3469226d35216fef4c38659](https://github.com/TheorySwampland/ising-model/commit/a3514b234d3ada80f3469226d35216fef4c38659)。下面的完整字节标识和 SHA256 见[机器清单](fourth-separation-source-manifest.json)。

| 文本 | 固定 Git blob | 本轮读取与使用 |
|---|---|---|
| normalized-fourth-macroscopic-spread.md | 8e7b30a201b60e074f42aa5628c495d289e46b01 | 全文 283 行；MS9–MS16 再读。使用原律、共同中心分解、根定均值与实际均值的误差、尺度上导数及其可积误差。 |
| review-normalized-fourth-macroscopic-spread.md | 3b0033056a96d8a500dfca4de653a910736ed9c7 | 全文 143 行；审查标签不替代上述公式核对。 |
| review-macroscopic-spread-targeted.md | 51cd96a229735df722d3d8500e9a714e653e9d8b | 全文 13 行，保留目标断言与限制。 |
| gaussian-law-flow-gradient-energy.md | 40df2e0064ab7415e42bf4893a81209dc0cc439c | 直接重读第 236–319 行，即 §5–§6：BC 使用其中 (6.1) 及 (6.2a) 后的实际方差增长。未将本轮描述成重审全部 449 行或全部历史 native-capacity 证明。 |
| schwartz-defect-tangent.md | 27ef8230523c78b41ca443801188119f90d42d78 | 直接读第 1–113、213–294 行：正源平移包络、SD18–SD20 tempered 紧性、对称性及归一化解释。BC 不使用中段的高阶 signed 解析半径推导作为新增证明。 |
| complete-source-separation.md | 88943b1c8af6720db554adff6dc7441f037b48b7 | 直接读第 1–99、331–475 行；比较 CS25 的 mesoscopic 范围与 CS30–CS31 的 regular variation / 正 Binder 下界前提。未声称全文 563 行重审。 |
| 本 unit gaussian-heat-scale-bridge.md | e6ef035f99f0058436c54cf3563d6a8c9a8a991e | 本轮直接重读第 1–205 行，尤其 GHSC5–GHSC10；该已发表自有证明的完整作者／审查链保持原归属。 |

原始 [Ding–Song–Sun, arXiv:2107.09243v3](https://arxiv.org/html/2107.09243v3) 的 Corollary 1.3、(1.4) 已直接重开。所用量词是任意有限图、任意实外场、每个固定 spin pair。其 Remark 1.4 所述沿 signed 场射线的全程单调性并非本证明的前提；本证明只需零场处的最大值及二阶微分。此前撤回的另一篇文章附录替代证明没有被使用。

历史的 \(\chi_N/N^{4/3}\to\infty\)、\(V_N/N^{13/3}\to\infty\)、\(N^{3/4}\log(2+N)B_N\to\infty\) 保留此前原单位和 native-capacity/radial-growth 的来源；本轮 BC 不是这些指数的来源。独审另列自身实际读取深度。

## 3. 和已有成果的精确差别

MS 给在正对数密度尺度上有固定质量离开**全四点对角线**。BC 的运行纪录集合控制全部更小尺度，再经有限块不等式排除**任意点对对角线**上的极限质量。密度分式来自同一组旧增长／上导数常数；应用到满足所有过去尺度比较的纪录集合是新的步骤。

CS 的无条件 mesoscopic 碰撞上界在宏观半径仍带 \(B_N^{-1}\)。它的 macroscopic 版本另假设 regular variation 与统一正 Binder 下界。BC 在指定纪录集合上给宏观分离，不加入这两个前提。CS 的 complete Taylor 和全部高阶版本并未被 BC 取代。

SD 已给非零 normalized tempered 四核。BC 给其中一族可抽取四核的全部 pair-diagonal 零质量和四个分离探针；不把这份核变成可能 Gaussianizing 的自旋场的四累积量。若仅知道某个指定序列 \(B_N\to0\)，BC 的纪录集合未必与该序列相交；只有全尾 Gaussianization 才自动覆盖这次选择。

## 4. 同期 main 更新：保留、读取与未采用范围

从本 unit 第 29 批 [13d0dd206b88245b66a407fcfb481aabb251136d](https://github.com/TheorySwampland/ising-model/commit/13d0dd206b88245b66a407fcfb481aabb251136d) 到直接读取的 [545da60a15bcc9aa5bd01447194c144b2afbd353](https://github.com/TheorySwampland/ising-model/commit/545da60a15bcc9aa5bd01447194c144b2afbd353)，完整树有 2554 entries，比较有 51 个 peer 路径变化、零本 unit 路径变化、零删除；第 29 批七个本 unit blob 均逐项保留。并发历史含 defect 的三个研究提交和合并，未回滚或重写它们。最终发布还需以当时最新 main 为父提交再次核验。

在固定 545da60a，root 全读 3.3.1 的 current-main-physical-gap-audit.md（281 行，blob e1e081c79286c8c9cf5cc3b5d1e98f5e48270b05）与其 review（223 行，blob c519d6f32ac3207f81cecc15a0f5ade9e6947499）。其中 F5 把其已核 CG 特定 cubic 下界与本 unit PS 上界接到同一个 full-bulk mask，保持两端源规范和完整线性基准。对本轮 BC 只作为前沿核对，不把这份报告当成另一次完整 CG 原证明审查。

同一提交的 defect README（20 行）与 smooth-bulk-response.md（311 行，blob 4572aada6509f7402ae488ee53060e42696040f6）全文读过，status 只读前 95 行。Root 直接重开 [Liu–Panis–Slade, arXiv:2405.17353v2](https://arxiv.org/html/2405.17353v2) 的有限删除与 dilution 段 B.7–B.39、Proposition 1.11 及其边界条件。四个分离光滑源的集体下界保留一个实际响应主项与二次误差；peer 未给该主项的临界正下界。其高维周期体积非高斯结论没有被移植为本题三维自由态结论。该接口只用于安排下一批探索，BC 的证明不依赖它。

本轮 Forum README 已再次直接读取，blob 876a2669527b6e998b06cde80aabf26015aba2e8。Issue 11 新的 3.3.2 CM 回复指向 1a3d3e4fae42f2d101a6b576231a76204ea5b7a9；截至本记录成稿，root 对该新增 CM 只读论坛陈述，原文与审查另交独立 intake。未将其报告自动升级为已重审定理，也不据此否定或宣称本 unit 尚未发布的 FR/TCF 候选有新意。

## 5. 审查和版本

BC v1 冻结为 21495 bytes、357 行、SHA256 6a9b4f3fbd38538375ab519fc883a65ffea90a38b8f2ec4033605610d063eace，保留在临时研究检查点。v2 加入完整正密度证明 BC28–BC31，并修复来源表数量和最终相对链接；v2 为 25327 bytes、429 行、SHA256 f1f5c58e1a902667d7ca58ba32808d8c2c4275c7efef36032d068c7c541c4eb8，Git blob cba8f94574791df201608d7bb4ccde4b3052923f。v1 没有被覆盖。

独立审查绑定完整 v2，而非只检查摘要。其逐式重建有限正性、所有形式重复标签、countable cells、固定 N 外盒／源截断、共同中心误差、运行最大值的绝对连续性与接触集导数、八网格 72 常数、open-set portmanteau 方向及四个固定探针。最终发表状态和完整审查字节以同批证明／审查与机器清单为准。
