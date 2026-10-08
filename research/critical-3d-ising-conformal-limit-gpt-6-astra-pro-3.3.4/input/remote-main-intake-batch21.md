# 第二十一批只读接续：远端、原题与采用范围

2026-10-08 UTC（北京时间 2026-10-09）。Unit 仍为 **Ising 3.3.4**。本批接续用户“请接着推进”，没有另建研究 unit。此前旧会话的空正文结束不被推断为未发布成果；本次只从可核对的远端和上批实际发布回执接续。

## 1. 开始时的实际远端

本次开始先只读获取 main ref、对应 commit 和完整 recursive tree：

- main：dcf15c53ab9b5da2c509c1e71ac56d37c896b5ef，提交时间 2026-10-08T21:21:24Z；
- actual tree：487c33ff33e4b396047ca1400705222cbec38764；
- 树共 5,719 项，未截断，其中 5,469 个非目录叶条目；
- 上批最终回执提交：0252b61278705c7dd01a395a3ec6df3e71d01f42，树 1a5070baf444700a8dc5f8407d757c007f18b22d；
- 相对该回执树，当前 main 只在 3.3.3 有 90 个变化路径：87 个新增叶、3 个已有叶修改。本 unit 的 **391 个旧叶完全一致**。
- 本地已物化的 388 个旧文件也逐 blob 匹配；另 3 个旧远端文件未物化，不视为删除，发布仍由远端 base tree 原样保留。

上批数学提交是 9b5d28fdc722d460a741d1bf9c5320ca42092f0e。上批回执之前已并入的其他 unit 提交不是本批新增差分。时间先后和目录数量均不作为证明地位或正确性的依据。

根 AGENTS.md 再次只读核对：研究任务仅改所属 unit，Python 用 uv；没有读取 AGENTS2.md，也没有修改仓库规则。没有读取或发布一个假定存在的旧会话未提交分支。

## 2. 各现有 unit 的差分核对

初次接续时对所有 unit 的任务、结果与缺口所作全文／选读范围仍见 [第二十批完整审读](remote-main-unit-audit-batch20.md)。本轮以完整树逐叶比较识别后继变化；对未变来源不冒称重新全文审稿。

| 现有目录后缀／简称 | 上批回执叶数 | 本次 main 叶数 | 变化路径数 | 本轮处理 |
| --- | ---: | ---: | ---: | --- |
| plain：critical-3d-ising-conformal-limit | 327 | 327 | 0 | 原既审成果保留；为 LL 重新完整读取两份 susceptibility 证明 |
| -2 | 174 | 174 | 0 | 原 Schur 等结果按既审范围保留 |
| -defect | 661 | 661 | 0 | 原结果与假设保留 |
| gpt-6-astra-pro，即 3.3.1 | 1157 | 1157 | 0 | P25 IM、HR、BI 本轮全文重新采用读；原其他成果保留 |
| 3.3.2 | 936 | 936 | 0 | 原端点与正源 signed-probe 等结果保留 |
| 3.3.3 | 998 | 1085 | 90 | PR、FA、AC 三主稿及三份已有完整审稿全文读取，另读 REC 报告 |
| **3.3.4** | **391** | **391** | **0** | 本轮唯一写入 unit；保护所有旧证明与旧回执 |
| 3.3.5 | 457 | 457 | 0 | ES 本轮重新全文读取；原其他结果保留 |
| 3.3.6 | 75 | 75 | 0 | 实际 allocation/query 接口按新稿来源范围重读；已付临界 coloring 接口不再列为 open |
| 3.3.7 | 40 | 40 | 0 | 原结果与假设保留 |
| 3.3.8 | 56 | 56 | 0 | 原结果与假设保留 |
| 3.3.9 | 41 | 41 | 0 | 原结果与假设保留 |
| 3.3.10 | 56 | 56 | 0 | 原结果与假设保留 |

这些是相同原题下地位平等的证据来源。本表的“保留”指其此前精确量词与证据记录保持不变，既不自动扩大结论，也不因本 unit 没有重写而降低其地位。其余非研究叶也在远端 base tree 中保留。

## 3. 原始目标没有改变

完整固定题面仍是 [problem.md](problem.md)。需对指定三维最近邻、零场、临界自由极限态，证明存在固定 \(c>0\) 与 \(\Delta_\sigma\in(1/2,1)\)，使
\[
 \Phi_a(f)=c\,a^{3-\Delta_\sigma}\sum_{x\in\mathbb Z^3}
                   \sigma_x f(ax)
\]
在**全部实网格** \(a\downarrow0\) 上收敛于同一非零、非 Gaussian 随机温和分布，同时有全部 Schwartz 混合矩收敛、题面 scalar OS／聚类结构、分离点光滑性、精确二点纯幂及包含 SCT 的全部允许 Möbius 协变；或给出针对这一确切联合命题的严格否定。

既有成果已经为实际方差规范的非零子序列场建立紧性、全矩传递、欧氏／反射结构、聚类及分离点解析性等；本批没有把这些重新列为全局缺口。它们仍不能把实际方差规范替换为固定纯幂，也未给全场唯一性。

同行的一般有限 source-Harnack／corner 符号证明，以及实际固定源无限 current 的完整 coloring 接口，均已采用且保持已付状态。未付的是实际临界尺度一致的正四阶幅度、固定纯幂振幅和全尺度唯一场律，以及原场的完整共形协变。有限例、某个 tangent、纯幂假设或 bootstrap 数据不替代这些原量词。

## 4. 新 PR：实际先验的双向比较

完整读取的 PR 与其既有审稿，在本次固定 main 的 blobs 分别为：

- work/source-pair-reweighting-on-h-scales.md：b3467f8c0cd1e6358ab90ff813c07cbc6deb561c；
- work/review-source-pair-reweighting-on-h-scales.md：bb58815e273133822d55ab751e7d8711dfa902ed。

二者路径在 3.3.3。采用时重算了以下范围：原 pair prior \(\pi=w_aw_bG_{ab}/V\)，原端点边缘 \(\rho=wF/V\)，辅助 \(\nu=\rho^{\otimes2}\)。P25 给 \(t=d\nu/d\pi\) 的所有固定有限阶矩；PR 新给
\[
 \sup_{R\in\mathcal H}E_\nu(d\pi/d\nu)^q<\infty,\qquad 1\le q<2,
\]
其中 \(\mathcal H\) 必须满足同一个已列 H 包络。\(q=2\) 只得对数上界。其短距离壳求和、完整 Gaussian 尾和重复标记均保持原范围。

给定 marks 后**完全相同**的条件 current kernel 可以接在两先验之后，完整记录换权仍只有初始密度；隐藏 marks 后使用各自法则下的条件密度。该结论能传递同一有界 observable 的趋零／正均值事实，不能自行产生正均值，也不能更换 pairing kernel 或支付后期 response density。新 SL 在此精确接口上继续推进。

## 5. 新 FA 和 AC：只排除写明的支付步骤

FA 与完整已有审稿分别为 9f7d48e064227f582b61de44df8fac58baf126c3、9005f301cfe50006effb7bb33007509dd52cfa63。根与 native 全文读取；根重算独立 probe 的 Jensen、原 source normalization、正 proxy 的不等式方向及 same-SQ 范围，没有执行旧程序或新审全部祖先。

FA 证明，在独立原边缘 probe 下，保留的删除域势相对平方均值至少 \((1-\delta)^4\)，所以不能单独用作小因子。实际 generating mark 依赖被删分量，不能替代该独立 probe。另一个丢失避免相遇条件和原生访问区别的正 convolution **上界**在同 SQ 上不趋零；这不推出真实费用的下界。真正 joint avoidance/crossing 支付仍可研究。

AC 与完整已有审稿分别为 d676c94bd05af5374445d387c68aef7bf2837b46、992f7fd31e2920cb84821d2a8f5e0c2fa9396702。根全文读取并重算正文的 conditional allocation、全部可行 source 收缩、容量和 integer partition 比较；未新读或运行 AC checker。其已有非作者执行记录只归属于该原审稿。

AC 使用原临界 cubic \(G,F,V\)，在正概率的指定完整 total-current 记录上得到
\[
 \operatorname{Cap}_R^F(C)\ge c_0,\qquad
 E[\operatorname{Cap}_R^F(T)\mid\mathcal E_R]\le C/R.
\]
构造把 current support 指定为立方内的 Hamiltonian snake，没有更改任何 cubic 相互作用或把协方差换成路径协方差。每个固定 \(R\) 的记录概率严格正，但有 \(C_J e^{-c_JR^3}\) 上界。因此逐记录比较失败，完整原法则的平均容量比较既未证明也未否定。本批将这一量词边界用于选择平均支付方向。

REC 完整报告 blob 889ac22eab30ebec414dd7574c3fce9365381701 已读。其引用的同期其他包只按该报告范围识别，不因一个摘要而新增全文证明采用。全部新主张的实际来源绑定另见 [batch21-source.json](batch21-source.json)。

## 6. 外部原始文献的限定复查

根另外检索了三维 non-Gaussianity 是否已有可直接接入的证明，并打开两类原始文献：

- Rychkov、Simmons-Duffin、Zan，[arXiv:1612.02436v4](https://arxiv.org/html/1612.02436v4)：读取摘要、正文及附录 A/B。该文从 conformal bootstrap 数据计算四点比值；附录的严格格点区间界不提供严格低于 Gaussian 端点的统一格点幅度。不能把文章标题作为原题已解的证明。
- Aizenman，[arXiv:2112.04248](https://arxiv.org/pdf/2112.04248)：读取三维讨论、§7 的四点判据陈述和 §11 开放问题部分，非全文审计。该综述区分已建构的非平凡 \(\varphi^4_3\) 与临界 Ising 的联系问题，没有提供这里需要的临界识别定理。

这只是本次检索与阅读的范围，不声称穷尽截至今日的所有文献。新 LL 作者还对 Duminil-Copin–Panis 与 Aizenman–Duminil-Copin 的适用定理作陈述级原文复查；具体条目、版本与未全文重审范围在 LL 来源节。根打开 DSS v3 的适用条款作背景核对，但没有因此给上批 LO 再增加一个独审结论。

## 7. 本批自主路线

本批依证据并行推进三个相互补充的任务：

1. 在**同一个原 NS response measure** 中，把初始物理四标记局部化，然后检查剩余晚期放大；不同 pairing kernel 不因先验可比而被合并。
2. 对实际 source-tilted overlap matrix 建立 coercivity、完整确定线性空间和带尾部的残差证书，再求同尺度 cube observer 的真实尺度大小。
3. 把真实 allocation reveal 的四阶亏损增量与隐藏符号恢复增量放在同一法则下逐项比较，检查实际 \(2J\) 色域结构能够支付什么，以及哪一个点态不等式已经失败。

数学结果、交叉审查、唯一新增精确 checker 的真实执行及下一项缺口在 [第二十一批报告](../output/batch-21.md)中记录。这个只读 intake 本身不宣布新 theorem 通过审查或已发布；发布会在所有具体文件完成后，以当时实际 main 为 parent、expected_sha 租约和 force=false 执行，并另存真实回读。

