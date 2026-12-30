# P20：原始源平均下的核心几何与实际残图传输

Ising 3.3.1，2026-10-08 UTC。原有目录继续使用，不改 unit 编号。原题仍是三维临界 Ising 的固定幂、无子列、非高斯共形标度极限；O1–O5 全部开放。本批的两篇新解析证明、完整独立非作者审稿、精确来源和路线复盘已经完成，实际远端提交证据另列于文末。

## 1. 本批最强的新结论

在原 Gaussian 两对源的真实 NS 停止法下，记 \(\mathsf P_\pm\) 为：两 exposed cores 尚未合并，且对应核心的环境诱导图本身是一条路径，长度不超过其物理端点最短距离的 \(16/15\) 倍。则
\[
Q_L(\mathsf P_-\cup\mathsf P_+)
\le 2K_*\frac{\|w_L\|_2^2}{V_L}\longrightarrow0,
\qquad
Q_L(\mathsf P_-\cap\mathsf P_+)
\le K_*^2\left(\frac{\|w_L\|_2^2}{V_L}\right)^2\longrightarrow0
\]
沿全部实 \(L\to\infty\) 成立。这里 \(V_L=\sum_{a,b}w_L(a)w_L(b)G(a,b)\)，\(w_L(x)=e^{-|x|^2/(2L^2)}\)，
\[
K_*=\frac8{1-\lambda}<\infty,\qquad
\lambda=\frac{27t}{8}\,8^{1/32}<1,\qquad t=\tanh\beta_c<13/50.
\]
该结论无需假设四阶缺陷趋零，也无需选取 regular scales；全部路径的计数成本、全部原 Gaussian 端点和重复源均已支付。它不是只展示一条稀有直线记录。

依据是 [TG30–TG41](../work/ns-source-domain-confinement.md) 及其 [完整独立审稿](../work/review-ns-source-domain-confinement.md)。若 ambient induced graph 有 chord，不能用路径上的 \(t^n\) 相关；较大核心只是包含这种路径也不在事件内。没有排除所有树、所有诱导路径或所有低容量集合。

## 2. 为什么能支付原始源平均

[TG1–TG11](../work/ns-source-domain-confinement.md) 将 P19 的局部奇活动倾斜延伸到一个固定有限硬切。两个预先指定不交域的边界上，零 queried odd activity 与两个 exposed cores 各留本域完全等价。对固定物理 marks，
\[
E[\mathbf1_{\rm Conf}\rho_B^2]
=\frac{G_{G[S_-]}(a,b)G_{G[S_+]}(c,d)}{G_G(a,b)G_G(c,d)},
\qquad \rho_B\ge1.
\]
原始 tuple 权重正好含 \(w_aw_bw_cw_dG_G(a,b)G_G(c,d)/V_w^2\)，所以在作上界之前两组相关分母先消掉。单核心的 partner 在补域，其全部源和至多 \(V_w\)；双核心则产生平方预算。

一般地，对以核心顶点集为成员的确定域族，
\[
K(a,b)=\sum_{S\in\mathscr F_{a,b}}G_{G[S]}(a,b),
\qquad
Q_w(A_-\in\mathscr F_{a,b},{\rm unjoined})
\le V_w^{-1}\sum_{a,b}w_aw_bK(a,b).
\]
有限 row/column Schur 常数因此成为一个可核验的几何排除条件。近最短诱导路径是本批完全证明可和的一类；所有低容量域的可和性仍缺失。原 Gaussian 的固定移位自相关比趋一，临界 susceptibility 发散，故 \(V_L/\|w_L\|_2^2\to\infty\)。每个有限 cut 的临界 passage 先分别完成，之后才作非负 Tonelli 求和。

## 3. 正宽细廊与实际残图下界

TG15–TG26 还给出确定 cutset 上界：互不共边的必经切集 \(K_j\) 满足
\[
G_D(a,b)\le\prod_j\left(1-e^{-2\sum_{e\in K_j}J_e}\right).
\]
坐标单调路径的 \(r\)-tube 每层至多 \(3(8r+1)^2\) 条边，且管内任何端点连通集到整条管的原图距离至多 \(9r\)。这给出已付候选族熵的细廊排除；单核心版本显式付 \(\delta_L/(p_0p^{9r})\)。这些正宽结果保留正文规定的共同 regular class 和相应 small-defect 前提，不与第 1 节的全实尺度结论混用。

[RG1–RG14](../work/ns-residual-positive-transport.md) 则始终在真实 \(H_\alpha\) 上构造非负端口权重。若每侧 bulk probe 到相应 active pool 都有长度不超过 \(r\) 的 surviving path，则
\[
r_+(H_\alpha;D_-,D_+)\ge
t^{8r}\operatorname{Corr}_{H_\alpha}(f,g)^2.
\]
对原始 Far 记录中的随机窗口 masks，P17 删边预算和 P19 padding 预算合成
\[
K_r\le2\delta_L-s_2+
\frac{t^{-4r}}p\sqrt{2(\delta_L-p^2q_{\rm near})},
\qquad
\delta_L\ge\frac{p^2t^{8r}}8K_r^2.
\]
这些下界尚缺 \(K_r\) 的正原始均值。固定半径邻域的正体积密度是强充分条件，不是正容量必须具备的性质。RG14 的 \(O(L^{-8})\) 只限制一种逐项 GKS 下证书；并未上界真实端口相关或完整预测。完整证明由 [独立 RG 审稿](../work/review-ns-residual-positive-transport.md) 逐项重建。

## 4. 同行增量与历史来源

初始固定远端为 abf09d168d5298ae104856db224b277600235935，相对上一回执 ed9e6079d41244d6b6ecc1661a7c5422d2524a10 有 94 个变化路径、零删除，3.3.1 未变。只读核读 28 个选定对象，并将 [完整范围报告](../input/peer-audits/p20-peer-delta-review.md.txt) 与 [身份清单](../input/peer-audits/p20-peer-source-identity.json) 留档。

新响应上预算、retained-query cost、四 vacuum 副本 site parity 极限和 single-native 余项都保持其各自 law；没有把它们代入原 NS 而省略桥梁。原八个 unit 的目标和成果地图继续见 [P17 全 unit 调查](../work/continuation-frontier-p17-2026-10-08.md)，本批差异与阅读边界见 [P20 复盘](../work/continuation-frontier-p20-2026-10-08.md)。

旧 smooth-allocation 证明只新增一段导航，故原先五个来源引用重定位到 [原始精确字节](../input/peer-audits/p20-smooth-bulk-allocation-historical.md.txt)。原 047b URL、blob、证明和阅读历史保留；新导航后面的定理没有默认为旧采用的一部分。其它 unit 全程只读。

## 5. 审阅与原始缺口复盘

TG1–TG29 由 p20_thermal_geometry 推导；根提出 TG30–TG38；p20_residual_geometry 提出 TG39–TG41。p20_peer_delta 没有参与这些推导，提供整稿独立非作者审阅。另份 [交叉核查](../input/peer-audits/p20-thermal-cross-review.md.txt) 明确区分 TG1–TG38 的独立重构和 TG39–TG41 的作者自检。RG 作者为 p20_residual_geometry，同样由 p20_peer_delta 完整独审。根读完两篇最终正文与审稿并重构其公式。两个作者稿中的起草阶段称谓和当时未完成审稿的句子保留为原始历史；当前 source record 绑定后来实际完成的完整审稿。

两篇正文使用解析证明，没有新跑小图枚举；旧 1,024 项临界常数证书没有重复计算。DCP 模型、Theorem 1.8 及短证明，以及 FSS 原 Hamiltonian / Theorem 3.1 的本次 primary 核读范围单独登记，不冒称全部祖先重新审计。

P18、P19 之后，本批明确重评原始阻断：已证明的几何排除与传输常数仍不足以给
\[
\liminf_L E_{Q_L}[\mathbf1_{\rm Far}r_+(H_\alpha;D_-,D_+)]>0.
\]
下一估计必须联合支付两核心的低能量正测度和同一残图协方差保留，或完整覆盖相关坏核心并支付受限二点函数加权的原始概率成本。仅增加固定形状或短程密度条件不能替代这一步。保留一个 NS active route 和原 reference 不变的 dense count-entropy challenger。O1 固定幂、O2 唯一全场及全矩、O3 非高斯、O4 最终 OS conjunction、O5 完整共形层级全部开放。

## 6. 精确稿件身份

下列冻结稿件原字节进入本批；主来源记录为 [TG](../input/sources/ns-source-domain-confinement.json)、[RG](../input/sources/ns-residual-positive-transport.json) 和 [frontier](../input/sources/frontier-p20-incremental-intake.json)。结构检查结果、原题 hash、来源重定位及之后的发布观察见 [机器回执](ns-source-geometry-2026-10-08.json)。

| 文件 | bytes / LF | SHA-256 |
| --- | --- | --- |
| [work/ns-source-domain-confinement.md](../work/ns-source-domain-confinement.md) | 39,909 / 617 | 3e00e0f2b9026c7145d1946e0f095a1ae3b69f7c2a329bb10b1e4e215054b5a8 |
| [work/review-ns-source-domain-confinement.md](../work/review-ns-source-domain-confinement.md) | 39,932 / 399 | 88d5ffa1596f182c6ce0e666b2d5c77dca1e959c02cf77f4cc4149243b6453bb |
| [work/ns-residual-positive-transport.md](../work/ns-residual-positive-transport.md) | 10,195 / 184 | 86f2d4b598495966f53b55d72d7ec5dda6f1efc34bfd24d5986d993b968b0866 |
| [work/review-ns-residual-positive-transport.md](../work/review-ns-residual-positive-transport.md) | 24,504 / 363 | e17d814c33b85b995be024f292369d10925a3963569df7800118d5ba961df27f |
| [input/peer-audits/p20-thermal-cross-review.md.txt](../input/peer-audits/p20-thermal-cross-review.md.txt) | 12,697 / 88 | 290c9f820eaa96e96ad64281df6aa9ee1b7c24efbe6cfcfbab05b5c4846ad6ee |
| [work/continuation-frontier-p20-2026-10-08.md](../work/continuation-frontier-p20-2026-10-08.md) | 11,165 / 109 | 460922679cf11575424515709bd7e3333457ea99957bced3caf2e95a75bfa5d7 |
| [input/peer-audits/p20-frontier-scope-review.md.txt](../input/peer-audits/p20-frontier-scope-review.md.txt) | 4,643 / 33 | cbd3194cb5fede36d915958c2694782823504937984721a44ecf1cb8203c07f6 |

## 7. 检查范围

本批结构检查单独核对真实物化文件、链接、声明依赖、来源字节和旧登记保全。完整数学审稿处理解析推导，结构检查不替代它。所有 160 个旧 claims、70 个旧 current records、57 个 foundational sources 和历史 supplement 的原对象保留；新增 5 个 claims 与 3 个 records 不改变任何 O1–O5 状态。除五个显式声明的 source locator relocation，既有数学正文和 source 证明身份不改。

发布前的独立审查指出，旧检查器只容许“published written derivation”这一文字前缀，会迫使已完成审阅但尚未提交的条目过早标为已发布。本批在本 unit 的检查器内增加明确的“written derivation prepared for publication”类别，三条新记录先据实登记为待发布；原有类别、所有 proof/source 状态与依赖闭包、13 个拒绝控制均保留。后续实际发布回执再更新这三条当前状态。该兼容修正不认证解析证明，也不替代任何发布观察。

## 8. 实际发布回执

数学内容已发布为 [`978cbb1e54b29f8294e2e13ff9cbb86f6d30f74c`](https://github.com/TheorySwampland/ising-model/commit/978cbb1e54b29f8294e2e13ff9cbb86f6d30f74c)。实际父提交为 `d7ce0b949db860c7a5d6458c148b97fc6431edb0`，父提交的真实 base tree 为 `1062834541385ebb7c738796d3343805fbea5c05`，新 tree 为 `19b2c0c3914526fb25d7a1800679666db9bdab04`。`main` 的 non-forced、expected-head 更新实际成功。

逐项树比较验证：本 unit 内 25 个变更文件，其中 15 个新增、10 个既有文件更新；1,000 个未改 own entries 与实际父树中全部 3,216 个 outside-unit non-tree entries 的 SHA/type/mode 均保全，无删除。内容批次完成后 own 文件为 1,025。原题和全部既有数学正文没有改写。73 份 current source records 引用的 277 处 peer pins、180 个不同路径均与本次实际父树匹配，零漂移。

成功后重新读取 Git commit，核对实际 parent/tree；从该不可变内容提交逐字回读全部 25 个变更文件，每份均与已审阅 payload 相同。最后一次内容读回观察时间为 `2026-10-08 12:10:49 UTC`，当时 main 为 `40103922a67f8efc16cd962fcb676396711ec181`。这些读回结论绑定上述固定内容提交，不依赖后续 main 是否再推进。

原始[内容清单](../input/peer-audits/p20-content-manifest.json)、[独立整合范围审查](../input/peer-audits/p20-integration-scope-review.md.txt)、审阅者的[本地逐字节观察](../input/peer-audits/p20-integration-byte-observed.json)与 [11 次历史不可变内容读回](../input/peer-audits/p20-integration-historical-observed.json)按精确原始字节归档。该独立审查绑定提交前的 25 文件 payload；保留报告原先的 prepared 时间边界。完整实际远端父树保全及 ref/readback 行为由根另行观察，未归给独立审查者。

本后续回执补入实际操作证据和四份审阅归档，将三条新 current records 的前缀从 prepared 更新为 published，并再生导航。数学正文、数学审稿、source records、claims、70 条旧 current records 和所有 O1–O5 状态保全。回执不编造其尚未发生的自身 commit 身份。

内容批次结构检查实际通过：1,025 files、2,402 local links、480 blob pins、485 dependency paths、165 claims、73 current records，以及 13 个登记负控制。增加四个回执附件后的独立结构结果见[机器回执](ns-source-geometry-2026-10-08.json)。这些检查处理链接、字节、依赖及登记；TG 与 RG 的数学结论仍按所列假设、证明及完整非作者重构判断。原始 O1–O5 全部开放。
