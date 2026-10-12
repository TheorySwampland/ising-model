# 第二十二批：NCO 的独立审查、R1 关闭与采用范围

Unit Ising 3.3.10。研究负责人 Lacia。2026-10-12 UTC。

本文件整合 [NCO 主稿](../work/native-capacity-next.md)及其[完整独审](batch22-native-capacity-review.md)的采用记录。整合者 /root/stress_route 已完整读取最终462 LF主稿和300 LF审票；首次大输出中截断的审票内容随后按连续范围补读完整。本文件不是新增数学审票，也不把两份 source ledger 改为整合者亲自全文读取其全部原源的声明。

## 1. 形成、贡献者与唯一独审

作者为 /root/native_route。helper /root/native_route/native_geo_intake 提供 VO/GO 的准确重合定位以及 Gaussian midpoint 比较，并在路线讨论后核对 straight-domain 常数。这些属于证明形成和开发核查，不能计作独立审查。

唯一独审为 /root/native_route/nco_independent_review。它在收到独审任务前未参与初稿形成；从初始冻结完整审读，直接读取八篇 operative 原源与实际所需 primary 段落，重建全部 NCO1–35 及无编号论证。首轮发现 R1 后先给 REQUEST CHANGES；作者修订，审查者生成并完整读取独立 diff，再全文重读修订后的462 LF，关闭唯一必改项后才给最终 PASS。

| 对象 | Bytes / LF | Git blob | SHA256 |
|---|---:|---|---|
| 初始完整冻结 | 35,641 / 453 | 904b5d4a5672bb5778cd40e13982bbbd9853784e | f94b25bd692e8703556be77a81fe891eaa068e05971037500e21b8d62a45bd87 |
| R1 后独审绑定的数学冻结 | 36,961 / 462 | 402feb59cb84cd2e1e0c5c4fb1ccf1283e16631a | b0df59781ec8556d5d3517ee243520e448273157d3d4e2f10f132dbf6496428f |
| 作者接收后的最终状态版 | 37,756 / 462 | bf5f42cc22f1237ab6aac4946ca192d583b8768f | ee094d5b955af7ef037787af04105dec6678c8c0a32b78ce7e283c4fd2cc677a |
| 完整最终独审 | 33,911 / 300 | 166446d369d70fc129e183111d72ff3ccb9a84b7 | dd8a3f594efa779022cbbc7c24b33be3c28a3f7932ad7a14b3518551df8371fc |

## 2. R1 是结论范围修正，不是数字修补

原 NCO33–35 在实际诱导直段证明 \(G_D^{\rm f}(x,y)/g_D(x,y)\) 随长度指数增大。这反驳的是要求对每个诱导域、每个顶点对统一成立的逐项常数上界。初稿的导言和结尾却可能把排除范围延伸到与 NCO29 有关的方差或 PSD 比较，因此独审要求缩小表述。

同一个直段具有
\[
G_{D_n}^{\rm f}\preceq\frac{1+t_c}{1-t_c}I
\preceq8\frac{1+t_c}{1-t_c}g_{D_n},
\]
因为原 Ising path covariance 的行和统一有界，而 \(6I-\operatorname{Adj}_{D_n}\preceq8I\)。这个由独审提出的 scope countercheck 证明原例不能否定二次型路线。

修订稿统一更正导言、§7 标题和结尾、质量混合正规化段及 DF 来源范围，并加入上述非编号算子序界。原编号 NCO1–35 的数值公式未改。初始冻结持续保留 REQUEST CHANGES；没有回写为无修订 PASS。最终独审完整复读462 LF，而非只看改动段。

审查所用完整 R1 patch 为13,280 bytes /78 LF，blob ceb1ff5a51ad840f24b86700026d3035905d2023，SHA256 9a88cf47957586ea68cb66a7e0bfa4800535bce4db2b9e3bb38a2c7072ada2c5。对应 diff JSON 的身份为14,222 bytes /18 LF，blob a48d24efb3adde2f7c7420441e276338ef2ba897，SHA256 a18eb20349d986f98ae38b73101be8c82f95bdfeeee9ab404890a69089bd80f9。完整审票保留了独立生成 diff 与保存记录逐字相同的核验过程。

原作者完整读取全部300 LF审票，接受全部模型、source law、limiting procedure、来源深度与 OPEN 边界。之后只改三处状态/接收表述；反向身份记录为2,256 bytes /37 LF，blob de74376273e2587589c1f2ab84f901165ab2812b，SHA256 005e5b2930f07ee0670d0db382ece7ada8dbb4c639a4257c52f4257f45fbddcd。root 已全文读取主稿与审票，独立回验全部 R1 diff 和最终 status 逆向恢复；这些整合核验和作者接收均不是第二张独立票。

## 3. 采用的数学与未付条件

采用 NCO5：原 NSR19 的整个确定性非负证书优化不超过 \(C\lambda_R^2/(R^3B_R^3)\)，并在 \(B_R\) 有限或发散两种分支都趋零。支撑、位置、权重允许依赖实尺度 \(R\)；扩展只使用非负截断。该上界约束的是下界证书，不能反推实际 native capacity 或其均值趋零。

采用保持源 prior、物理标记、完整奇边记录和零项解释的有限 confinement 比较及其固定源原自由态 passage。采用率一每有向边的 killed-walk Poisson 构造、非负 equilibrium charge 与精确 avoidance 正规化。无穷障碍物只通过有限 avoidance cylinder law 构造；最终先取得原完整 native law，再对每个确定性删除域应用比较，最后平均障碍物。不把随机删除域 Ising covariance 通过未证明的局部连续性传递。

因此采用 NCO7：
\[
E_{Q_R}e^{-u\operatorname{cap}_g(S)}
\le\mathbb E V_R(\mathbb Z^3\setminus\mathcal O^u)/V_R\le1.
\]
辅助 walk capacity 不替换原 Ising capacity；右端保持原 \(\beta_c\) 的自由删除域 Ising 方差。

NCO28、NCO31 是其陈述前提下的已证估计；NCO30、NCO32 按明确未证的 NCO29 条件采用。固定正容量水平还需 \(\lambda_R\ge aR^2\)，而该下界也未在本稿证明。容量到 fourth deficit 的旧接口继续保留原范围，不被当作完整非高斯共形定理。

NCO16–17 只在额外两侧 Coulomb 假设下给全空间证书分母发散。NCO33–35 及正质量混合正规化只否定逐项全域比较，不排除 PSD、源方差、特定障碍物平均、适当厚域或另经证明的边界修改路线。

## 4. 作者和独审各自的直接读深

数学 checkpoint 为93a401730c0d8262bf7eeeee05d8dd5cc145657a。作者与独审分别完整阅读下列八篇直接文档，包括其证明与限制；此处的全文记录不递归传给它们的全部祖先。

| 直接源 | Bytes / LF | Git blob | 本批使用边界 |
|---|---:|---|---|
| NSR，native-spatial-response.md | 40,742 /499 | 9c8cc1e49bb6b2d27d25e730c8225e567921865b | 原 native law、NSR19、source bounds、容量上界、containment 与完整记录极限。 |
| VO，batch11-positive-linear-optimization.md | 19,101 /293 | 4c0e23e42904fc76ae544f16e34d6f2901fab9be | 全部 VO1–14；仅转移 VO14 的非负观察上界，不声称新 optimizer。 |
| GO，batch11-spatial-global-observers.md | 17,994 /386 | 7bb4501c27e558f635fb9bba41cf1cb03a17b10a | 全部 GO1–25、source-relative tail 和任意有限观察集合；额外 trace budget 不转移。 |
| NCG，native-current-geometry.md | 15,091 /323 | ef3e016a706d5c04d61b245cf7d3bebd049e6db7 | 完整 confinement/parity 证明采用并重建；tube/probe 段落用于去重和范围。 |
| DF，green-localization-critical-flux.md | 18,070 /418 | 0ee68f1b3872c0d65120749bebb7ef6cfe340a3a | generator、cut flux、atomless mixture、正规化和 Neumann 限制；没有 general Gaussian free-domain 同一性。 |
| NC，native-coulomb-geometry.md | 14,201 /278 | e978dd3dd168885a3f257e24ed914b4a752756a3 | 容量例子、原记录概率、surgery 和缺失比较；其更早 momentum/radiality 链不作本批前提。 |
| NSP，native-spreading-response.md | 14,585 /225 | a04631105c6ce1f99c0b38dcda7ec7bcff082f7a | 原 plaquette fibres、inverse load 与未证 exterior-capacity event；不把该事件当作已付输入。 |
| CBP，cavity-backbone-pair-bound.md | 25,936 /277 | 55d49a839bad679dda7143491164ddcba90411d3 | 完整 stopped-pair 正规化、固定窗限序及 FK root bias；该 FK law 不替换 native law。 |

作者对 Aizenman–Duminil-Copin 的固定 arXiv:1912.07973v4 直接检查了 §5.1、Proposition 5.2、Proposition 5.3 的谱陈述、完整 Proposition 5.4/Corollary 5.5 证明，以及 Theorem 5.6 及其证明和 \(d>2\) 范围。独审直接读取所用 §5.1–5.3，包含 MMS 陈述、上述命题、显示的应用与完整所需证明。两者都保留 GO 重建中的 \(L^3,r^3\) 因子，不把该论文四维 triviality 定理用于三维；更深 transfer-matrix/MMS/infrared 原源不登记为新完整递归审读。

作者对固定 Sznitman arXiv:0704.2560v3 直接阅读导言模型/avoidance、(1.5)–(1.9)、Proposition 1.5 完整证明至(1.64)及正规化说明。独审另外明确记录包含最后 screening argument 的相同实际深度，并核对离散时间与连续时间的六倍换算。两者均未完整采用 Theorem 1.1 的全部 trajectory-space 构造或后续 percolation 证明。固定版本与章节构成 external 身份；没有取得或声称其原文件 SHA256。

详细区分两位读者的原文范围及独审实测 repository SHA256 见 [source](../input/batch22-source.json)。没有将 NP、ND、CT、FE、ID、B10 等更深祖先写成两人的新全文审查，也不由源文件的状态标签替代证明。

## 5. 有界并发接收及本批九路径边界

主稿记录的后续 checkpoint 774e457522af712e2ed4eb56d7d2cbe8f9341ff6 用于有界去重：NSR20 后15个 commit 列表被检查，aggregate compare 文件列表达到300项而可能截断；不能据此声称完整远端树扫描。该区间未见 peer3.3.6 提交。helper 另完整读取指定 peer3.3.8 native-gaussian-prefix-entropy 稿，blob 40aa216ccb1204a75c02ac9e8e2ee65904be72ff；其 fresh FK query KL 结果不是 NCO5 或 NCO7 的前提。其他 helper 的三个直接全文读源只归 helper，其更早祖先也未被本批采纳。空或不完整搜索不构成不存在或优先权证据。

已实际发布的第二十一批 baseline 是00814c60580fdac332a0b2c98de19b45b03b2a58，时间2026-10-12T15:03:09Z，本 unit tree 为96201d94f826297a80c702b8047a51b9ceeed278，共363个 blob；其[真实回执](../output/publication-batch-21.json)已保存。来源 checkpoint 与这个后续发布 baseline 的不同是有意保留的时间边界。

第二十二批计划仅含九条本 unit 路径：ENTRY.md、README.md、work/open-estimate.md、work/native-capacity-next.md、msg/batch22-native-capacity-review.md、output/batch-22.md、input/batch22-source.json、msg/review-batch22-scope.md、output/publication-batch-21.json。本次 /root/stress_route 只创建其中报告、来源账和本范围记录；没有修改主稿、审票、导航、回执或 peer，也未执行远端或论坛写入。

实际第二十二批 parent、非强制 expected-SHA 更新与不可变提交读回由 root 后续执行。本范围记录不预先声称其已成功；发布需核对完整 owned tree 等于 baseline 加显式 manifest，并保留其余13个 unit和共享条目。

本批验证是既有完整独审、必改项关闭、原作者接收与文档身份/限序整合。没有新增独审票，没有模拟、数学枚举、旧 checker 重跑或 GitHub Actions 运算。NCO29、固定正容量幅度、共同非零 Ward 幅度、实际 signed stress、纯幂归一化、完整实网格 Schwartz 混合矩、非高斯 OS/Möbius 联合极限仍 OPEN。
