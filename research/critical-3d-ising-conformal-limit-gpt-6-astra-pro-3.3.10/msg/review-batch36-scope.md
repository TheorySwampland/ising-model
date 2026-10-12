# 第三十六批采用范围：自适应普通障碍窗口与计数比较

Unit **Ising 3.3.10**。日期：2026-10-12 UTC。**双方完整接收唯一独审，主稿与导航已整合；最终三文档和交接记录已由 root 全文接收；B36 发布待实际执行。** 本文件记录完整主稿、独审确定范围和已经发生的逐人阅读；它不是独立数学审票。原始非高斯共形全标度极限问题 **OPEN**。

## 1. 精确受审对象与采用

受审对象是 [APW 主稿](../work/adaptive-protected-windows.md) 的全部 **Sections 1–10、APW1–APW28 和未编号证明**：初冻 **33,120 B / 403 LF**，blob **1c8c0aeb5ef1b1e398323bd6194bcc664cd2b1bc**，SHA256 **a292f476422f6109cd1c87628db082f2180bce8961b4d7376eb646bac54842ff**。初冻时原始镜像与主稿逐字节相等，独审期间二者不变。审后 root 仅改 canonical LF3、403 状态，现为 **33,764 B / 403 LF**，blob **2e5274385581813f9e18c10f268e58405f786ab3**，SHA256 **e276a0a005034a77150f30b92e8f1009c15cbb285f21088a897f4b4c80cf6025**；两个状态段逆替精确恢复初冻，数学零改动。原始镜像与审票保持原字节，其中的 pending 标签保留其实际冻结时点含义。

两位数学形成贡献者是 **/root** 与 **/root/protected_patterns_continuation**。唯一非贡献者 reviewer **/root/native_response_continuation** 的完成审票为 **scoped PASS，零数学 R1**，B36 新独审票数为 **1**。Root 与本作者均实际全文接收全部201-LF 审票和251-LF handoff，完成钟分别为 **21:35:55 UTC**、**21:36:00 UTC**，接受下列全部范围。不得把 root 的作者侧读回、既有 POP 独审、审后接收或本文档整合算作新 B36 审票。

## 2. 精确实际 law 与四种共同内窗

采用实际 ordinary directed-rate-one Green 核 \(g=(-\Delta)^{-1}\)，按非负概率 charge 定义容量，及
\[
 P(\mathcal O^u\cap F=\varnothing)=e^{-u\operatorname{cap}_g(F)}.
\]
固定 \(\alpha>0\)、\(0<\delta<T<\infty\)，\(u=\alpha/R\)，沿所有充分大的实数 \(R\) 趋于无穷。固定非空有限 \(B\subset\mathbb Z^3\setminus\{0\}\)，要求严格增量
\[
 \kappa_B=\operatorname{cap}_g(B\cup\{0\})-\operatorname{cap}_g(B)>0,
 \qquad d_B=g(0)\kappa_B\in(0,1].
\]
占据点 \(Y_x\) 与保护锚点 \(X_x^B\) 来自同一个实际障碍；保护图样的空缺是全局空缺。不存在 iid 替代、改变 out-flux 强度或新增 Ising 方差幅度前提。

| 比例／增长的允许窗口族 | 条件化的确定内窗命中事件 | 最大值费用 |
|---|---|---|
| 所有轴平行矩形 \(Q_{\delta R}\subseteq J\subseteq Q_{TR}\) | \(Y_{Q_{\delta R}}>0\) | \(C[R^3\log^6(2+R)+R^2]\) |
| 固定中心 \(Q_t\)，\(\delta R\le t\le TR\) | \(Y_{Q_{\delta R}}>0\) | \(C[R^3\log^2(2+R)+R^2]\) |
| 固定中心 \(B_t\)，\(\delta R\le t\le TR\) | \(Y_{B_{\delta R}}>0\) | 同上 |
| 两族 \(Q_t,B_t\) 同时，\(\delta R\le t\le TR\) | \(Y_{B_{\delta R}}>0\) | 同上 |

表内费用是**样本最大值的二阶矩**；平方位于期望之内。共同内球包含于两族的全部允许窗，内立方窗命中不能替代这一共同内球事件。各条件事件的概率由容量下界统一下界于 \(1-e^{-c\alpha\delta}>0\)。参数固定；没有额外宣称 \(\alpha,\delta\downarrow0\) 的一致性。

在表内正确条件下，审查接受的结论是 \(\max_J|X_J^B/Y_J-d_B|\to0\) 依概率成立，最大值位于概率内部。任意障碍可测规则须在条件事件上取值于允许族，可在条件事件外按一个固定允许窗口补全；规则可依赖整个障碍。没有将“以高概率允许”替换为确定的条件事件上允许，也没有把所选窗口仅仅非空作为新条件。

## 3. 必须保留的证明接口与额外推论

APW7–11 使用 POP 的精确 capacity-weighted 抵消和实际相关协方差界。外立方窗上的绝对协方差行和给任意**确定**实系数的 \(L^2\) 界；不得用观察障碍后选出的随机系数直接代入。中心化、原均值 \(O(R)\) 和补零变量分别记账。

APW12–17 的 dyadic 前缀／一般区间覆盖及每层的完整分割控制共同最大值。矩形证明分别支付三个坐标的覆盖块数和三个层指标的分割数，从而得到对数六次幂。每个确定子集的方差估计不能自行升级为任意子集的样本最大值界。

APW18 只在一个确定内窗使用 POP 的正而小 trace 概率
\[
 \beta_R=P(0<Y_{K_R}<(\delta R)^s)\to0,\qquad 3/2<s<2.
\]
它与最大值界给出 \(\beta_R+C[R^{3-2s}\log^\lambda(2+R)+R^{2-2s}]\to0\)。随机分母保留为随机变量；没有换成均值，没有假定内窗事件和误差独立，没有声称 \(\beta_R\) 有某个多项式速率。

APW19–21 包括对全部可测允许规则的统一错误概率、固定非空有限严格图样族的联合选择，以及任意 \(0<r<2,c_0>0\) 下全部允许窗口同时 \(X_J^B\ge c_0R^r\) 的条件高概率结论。图样及其族均固定，不能随 \(R\) 增长。

APW22–24 的 \(B_{\rm mix}=\{e_1,e_1+e_2\}\) 严格增量由实际 Green Schur complement 支付。全局空缺给每个保护锚点一个注入的混合 plaquette；计数为整个格点内全部方向的 \(M(\mathcal O^u\cap J)\)，而非只数窗口内部。采用 \(X_J^{B_{\rm mix}}\le M\)、共同条件下 \(M/Y\) 的下界和增长；不采用 \(M/Y\) 收敛到 \(d_{\rm mix}\) 或 \(M\) 的删除集合单调性。

APW25–28 单独证明实际双点占据协方差及 \(E Y_{Q_{TR}}^2\le CR^4\)，支付 \(d(u)\) 到固定 \(d_B\) 的修正。**无需内窗条件**即可在 \(Q_{TR}\) 内全部矩形或全部 \(0\le t\le TR\) 的居中立方窗／球窗上得到
\[
 R^{-2}\max_J|X_J^B-d_BY_J|\to0\quad\text{in }L^2,
\]
平方误差至多 \(C[R^{-1}\log^\lambda(2+R)+R^{-2}]\)。这一不作除法的计数结论不扩大前述比例／增长定理的条件，也不建立任意子集上的 total variation 或两个计数测度本身的极限律。

## 4. 实际逐人阅读与来源深度

主文写作者 /root/protected_patterns_continuation 实际一次完整读回精确 APW 初冻 LF1–403，完成钟 **21:19:02 UTC**；另实际全文读回193-LF 初始来源记录和108-LF 冻结记录。Root 的完整作者侧接收记录为 **2,574 B / 56 LF**，blob **ca631acc709e46c5dbfe57e8d7d2b88774623960**，SHA256 **32a62c8df61591875399b00b4e4b0095c0d99c7bfe4a4be4460136ede250337e**：其实际读域为主稿1–205、206–403、来源记录全部193 LF及冻结记录全部108 LF，完成钟 **21:24:11 UTC**。文档作者也已实际完整读过该56-LF receipt，不能将其作者侧性质改称独审。

直接来源 POP35 初冻 **32,480 B / 417 LF**，blob **5d15c7e849f7b81e7a7d6b2fb128aeb8924d2205**，SHA256 **0bd9c05e14e01092cbea1f048bf1af49cb86789527fca50774e92e39fc4635ac**，已被本作者在 B35 完整读过，B36 又在明确的五组无缺口读域中实际完整新读417 LF。采用其实际 ordinary law、Green／非负平衡式、严格图样、残差均值与协方差、确定内窗 trace 小尾及混合注入。其 RWM 范围论证通过 POP 的完整重构采用，不引入 RWM 匹配应用的额外方差幅度。NCO/MCD 的祖先证明没有被改记为本批新的全文审计。

POP 的唯一180-LF 独审及293-LF handoff 已由本作者实际全文接收并接受，完成钟 **21:13:49 UTC**；来源审票并不审查 APW 的新最大值和自适应结论。POP canonical 后来只有 LF3、417 两处状态更新为 **33,141 B / 417 LF**，blob **1749623bf86b0bf5f66ba081333f0117eec577f5**，SHA256 **2a5c1399373ed7aada9fe7c810b407c413bd1893074d273bd15b3441d9209567**。本作者实际完整读了44-LF exact diff 和两个新段，并验证逆替逐字节恢复旧417-LF 初冻；不声称一次新读 final POP 的全部417 LF。

Root 的59-LF B36 checkpoint 已实际全文读过，其后对共同内窗、可测允许规则和实际 occupied 第二矩的贡献亦属形成。B36 reviewer 自己实际全文读域为 APW403、直接 POP417、POP 独审180、checkpoint59 和来源／冻结记录193／108；POP 审票的一次显示省略已通过完整1–90、91–180 两段实际补读修复。审者没有新读单独 B35 handoff293、B35 作者 receipt，也没有新做 RWM32／NCO22／MCD30 的完整祖先审计。审者的实际阅读不能转记为本文档作者的新阅读。

完整必要记录以一次内容保存在 [batch36-source](../input/batch36-source.json)，现有主稿、唯一审票和镜像的正文不另行重复嵌入。B32 旧报告／scope 只用于文档格式参照，不成为新的 APW 数学前提或 peer 证明摄取。

## 5. 完整接收、状态采用与发布边界

唯一 [B36 独审](batch36-adaptive-protected-windows-review.md) 为 **29,910 B / 201 LF**，blob **f75c5e71644ad5f35a9b4e5337aad61db974ada4**，SHA256 **85e6e7447d3a65d5aacfbeab0f1043e16ac4c8e63234d438b61e8c29a821b5b3**。审票及完整251-LF handoff 已由本作者实际全文接收；接受全部 Sections 1–12、全部 APW1–28 与局部范围限制，没有数学 R1。Root 的候选完整阅读、完整审票接收和最终三文档全文接收分别登记为不同动作，均不另增加独审票。

本作者在 **21:47:29 UTC** 前实际全文接收 root 的73-LF 审后 receipt、44-LF APW 状态映射和89-LF NAV 映射，并实际读取 canonical 两个新状态段。Root 的 receipt 确认其全部201-LF／251-LF 接收、全范围接受及零加票；其另已实际全文读取本作者131-LF receipt。主稿逆替恢复初冻的验证与三个导航文件逆替恢复已发布 B35 所记录身份的验证均通过。这里完整读过的是变化文本与记录，未声称新读 ENTRY812、README1153 或 open-estimate4730 LF 全文。本文件作者没有修改这些文件。

B35 [实际发布回执](../output/publication-batch-35.json) 的全部18 LF 已由本作者实际读取：commit **9ddfb129d5ff93f3c217e2757c9c1e8d7ab7ea83**，root 提交21:34:11 UTC、精确 main 回读21:34:24 UTC，来源注册完成于21:36:00 UTC。此处登记 root 的实际远端证据，不声称本文档作者另做远端核验。APW 原始镜像与唯一审票保留原字节，canonical 状态段仅由 root 处理。本作者完成三件最终文档并实际全文读回，完成钟 **21:50:57 UTC**；171-LF 文档交接记录也已实际全文读回。Root 在 **21:52:47 UTC** 前实际全文接收报告149 LF、scope79 LF、source1881 LF和handoff171 LF，接受完整范围；当前仅同步状态与真实接收记录，数学零改动、零新票。B36 发布及回执仍按实际后续完成登记。

## 6. 原题边界

全部陈述仅涉及实际普通障碍局部组成、几何窗口最大值和计数比较。没有 first-hit 无内窗条件的比例定理、任意形状的样本最大值、跨尺度概率一共同事件、Ising 宏观 retained response、实际 covariance-loss 上界或 Gaussian-normalized floor。原 vacuum、current、fresh FK 与删图 normalizer 均未改变。固定纯幂的全部实网格非子序列场／Schwartz 混合矩极限、非高斯、完整 scalar OS／聚类和完整 Möbius／SCT 协变仍 **OPEN**。
