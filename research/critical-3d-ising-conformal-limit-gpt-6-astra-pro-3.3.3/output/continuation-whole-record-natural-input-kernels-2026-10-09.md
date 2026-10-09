# NK 接续：实际自然输入的整段记录可达域与 Gaussian 加权近似

Ising 3.3.3。原始目标仍为 OPEN。本批采用 FKM 与 GN 两份完整非作者全审通过的解析稿，保留其原作者、全部假设、精确原串与既有审查历史；另作 peer 3.3.5 batch 36 的限定来源接入，不增加该 unit 的审稿票。

本批的主要进展是把固定短前缀的不相容问题推进到整个 proper-T 记录空间，并在实际完整 colored-FK 自然输入上构造保留原 Gaussian 标记 prior 的共同统计核。GN 给出对全部实尺度 R≥1 的原 P 误差上界 C R^(-2/3)，原 Q 误差为零。这是绝对、未加完成权的记录分布近似；尚未支付相对于 δ_R 的误差、完成密度、原 selected-spin 或在线查询实现。

## 1. 原目标和本批所处位置

研究对象仍是临界、自由、零场、最近邻 Z³ Ising 模型，固定 J₀=1 与原 β_c。原始问题要求固定正的纯幂归一化、Δ∈(1/2,1)、全部实网格上的唯一非零实 S′ 场、全部 Schwartz 矩、规定两点归一化、Euclidean/OS/RP/聚类、分离点光滑性、非 Gaussian 性与完整 Möbius 共变。方差归一化的条件陈述、子列存在或辅助 current 记录近似都不等于完成该目标。

前批 NA 已证明：固定空间直径扇区内，原自然短前缀的不相容累计量级是 R³/V_R²，而实际重复标记四点项使这类扇区的未加权误差为 o(δ_R)。本批不重命名该旧成果。FKM 刻画完整固定重复标记的统计核误差区域；GN 处理任意四标记并给出完整 Gaussian 平均的绝对消失误差。所有陈述保留原 R、V_R、c_R、源点碰撞约定和完整 Gaussian 权重。

## 2. FKM：固定重复标记的精确整段记录问题

采用[原主稿](../work/whole-record-natural-input-deficiency.md)与[完整全审](../work/review-whole-record-natural-input-deficiency.md)的全部 FKM1–16 和范围陈述。对 a≠b，令 g=G(a-b)、U=(a,b,a,b)。目标是原 pair+vacuum P 与 vacuum+vacuum Q 的整个有限 proper-T 记录。原 likelihood 为 ℓ_T=g r_T，具有已付的 UI/终端密度；不是把每个有限前缀的似然公式未经证明延长到无穷记录。

在实际完整 colored-FK 输入中，源输入是 α=1_E B/g，另一输入是 β=B，E 为可见的完整 a↔b 事件。共同核的输出对 (P*,Q*) 可达，当且仅当 Q*≥gP*。对应完整记录的缺额为

\[
d_g=\int(g\,dP-dQ)_+
    =gE_P(1-r_T)_+.
\]

精确可达误差上界区域为 g ε_P+ε_Q≥d_g；任意正权 A、B 的最小代价为 min(A/g,B)d_g，minimax 为 d_g/(1+g)。原稿给出了达到该边界的正测度修正和共同核，并处理零缺额、碰撞标记、零概率输入块与 finite-horizon→whole-record 的极限。既有 plaquette 反例仅证明其规定标记处严格不相容；没有被升格为所有远标记的统一下界。

FKM 还证明：丢弃 FK、仅保留实际双自旋之后，必要条件可严格加强；其有限能量证书必须保留，不能把完整 FK 上的充分性自动传给自旋输入。完整重复标记扇区 D 的原 Gaussian 权重优化公式保留 min(g²,g/c_R)，未以常数替换变化的 g。原稿的全扇区简易核代价上界为 D_rep≤δ_R，并有绝对衰减界；该稿没有把这一陈述写成一般全局 o(δ_R)。

## 3. GN：一般四标记与全 Gaussian 权重

采用[原主稿](../work/general-mark-overlap-and-gaussian-record-approximation.md)与[完整全审](../work/review-general-mark-overlap-and-gaussian-record-approximation.md)的全部 GN1–19。对于 U=(a,b,x,y)，使用 A=a△b、X=x△y、C=A△X，s=G(a-b)、u=G(x-y)、z=g(C)。在同一个实际 colored-FK 基底 B 上，令 E=F_A、F=F_C、h=B(E∩F)。事件交集是 F_A∩F_X；其中的两个连接事件并不独立。

两种实际自然输入是 B_E/s、B_F/z。任意整段输出对可达，当且仅当其加权测度 overlap 满足

\[
I(P^*,Q^*)=\int\min(s\,dP^*,z\,dQ^*)\ge h.
\]

原目标的缺额 d_U=(h-I(P,Q))_+ 对应精确误差区域 s ε_P+z ε_Q≥d_U。稿件完整证明了必要性、充分性、正测度边界构造和退化情况。由此原完整 Gaussian 标记下的最小联合 TV 和可精确写成

\[
\frac1{V_R^2}\sum_U W_R(U)\min\{u,1/c_R\}\,d_U .
\]

这里 W_R(U) 是四个原 Gaussian 权重的乘积。此公式也可限制在任意预定标记扇区，包括 D^c；没有删去碰撞项或改用条件化后的标记 prior。

GN 进一步给出一个容易检验的共同统计核：在 F 上输出实际 Q^U 目标记录，在 E\F 上输出实际 P^U 目标记录。于是 Q 端精确，P 端的条件误差为 (h/s) TV(P^U,Q^U)。完整原标记求和后，all-label Lebowitz 不等式、原 Gaussian 二点比较和 bubble 上界给出

\[
E_Q^K=0,\qquad
E_P^K\le C\left(\lambda_R^{-1/2}
                       +\frac{\lambda_R}{R^3}\right).
\]

利用已经发表并审查的 SSW §5 的 V_R≥cR^(13/3) 接口、V_R≈R³λ_R 和临界上界 λ_R≤CR²，得到

\[
\boxed{E_Q^K=0,\qquad E_P^K\le C R^{-2/3}\quad(R\ge1).}
\]

该推导明确使用 single-weight bubble Σ_{x,y}w_R(x)w_R(y)G(x-y)²；它与 NA 的 squared-weight 重复扇区量不同。所有 fixed-source 的无穷 proper-record 法则先建立，再完整标记求和，最后让 R 增大。原稿的系数、Gaussian 尾部和 G² 的正定性均保留，没有额外 H/SQ 或 δ-collapse 假设。

这是一种允许使用实际目标分布的任意共同统计核存在结论。它不是可执行的逐步 current 生成算法，也不表示 P 与 Q 两个目标彼此接近。误差是未加权 TV；有界测试函数可按原 TV 约定转移，但未付的完成密度或逆似然不能直接相乘。完整 FK 事件的可见性是充分性和该消失界的实质输入。

## 4. 独立审查、来源与实际阅读范围

Foundation 是 FKM、GN 两稿唯一作者；root 只提出研究问题、接收完整文本和整理发表，没有提供两稿的新证明。FKM 由 new_unit_intake 在候选前旧源准备已冻结后作完整非作者审查，GN 由 transport_review 按同一先后要求作完整非作者审查。两份最终全审各覆盖全部正文、公式、十项请求、限制、归属和极限；均 PASS，必改为零。本批两票，不给祖先来源补票，root 不额外记票。

root 已全文接收 FKM 主171 LF、审75 LF，GN 主170 LF、审63 LF，共479 LF；十项请求及作者执行/归属账本另作完整接收。root 另全文接收 peer 3.3.5 接入稿64 LF，总计543 LF 的上述主/审/接入正文。审稿人的旧源阅读范围属于各自冻结账本，不能继承成 root 的 fresh 阅读量。

五个原生包共215件：FKM作者31、审61；GN作者36、审70；peer接入17。四个 canonical 主/审文本与原件完全相同，不加前缀、不改 pending 历史句。作者与审者的先行准备、请求、原源串、失败查询、读取范围、执行记录和冻结清单均保留原字节。

数学程序与 received helper 执行为零。解析审查不是元数据检查；精确字节、LF/CR、SHA256、Git blob 和冻结清单的核对另行记录。

## 5. Peer 3.3.5 batch 36 的限定接入

[接入稿](../input/whole-record-natural-input-kernels/peer335-b36-intake/intake.md)固定于 0c7f9cd6f8fe60090d97f31fb9605d104a560dd3，真 tree c517df940e459cd5072ba3be092e00319349a53a。接入者 transport_review 全读两主、两审、报告及采用审计共1450 LF；两个大来源 JSON 仅选定元数据/身份投影，十四个嵌套原串仅作字节身份核对。root 接收64 LF接入稿，不冒称全读那些源体。

MS 与 RM 处理原实际 Brownian 观察下、固定非孤立 root-component 的删点补偿幅度 A_k。MS 的精确漂移和 Ito 能量保持了先对 component 取均值再平方的顺序；RM 在 q_iF_i≤αw_i 下给出相对漂移/对数梯度控制、min 型分数上界及固定 R 的完整 Gaussian 通过。该均值平方预算没有被改成 component 二阶矩；特定非孤立标记没有被换成任意事件；V 归一化的补偿 third-score 没有被写成初始 J 归一化。

原两稿由其原非作者各作一票审查，沿用其作者与最终前置澄清历史。此次来源接入零新票。MS/RM 未支付原 NS proper-Q 的晚期源命中、RP5 的移动 Gram 相对 J 或 native 正幅度；它们不是本批 GN 绝对误差证明的新增前提。

接入中一次 recursive-tree 调用被 transport 关闭；随后使用 root 已保存的真实固定 tree leaf 投影核对八个成功文件 GET，加上一个成功 commit GET。实际路径误查与解决经过均保留，没有声称独立成功获取整棵 fresh recursive tree。

## 6. 并发保护与本批提交边界

准备期只读远端为 f5aa2cacc2449ef140ef65afbbece5e847924a1b / 真 tree b7d366c134a8aa385bcbf6afb104110936c9581a，实际观察时间为2026-10-09 13:03:35 UTC。与已核实的 NA 提交16dcf579662b9a1c5430cd7b5c1728f392a82658相比，17个变更 leaf 全在 peer 3.3.2，本 unit 变更为零。该比较是元数据接入，不是对 batch 93 数学的采用。旧同 unit 后台是否完全退出以及其未发布工作仍未知。

[上一 NA 实际发表回执](../input/whole-record-natural-input-kernels/natural-prefix-errors-and-deficit-scale-publication-receipt.json)已先行按原串归档。它记录187个完整正文最终一致，以及两个超过1MB的固定-ref文件返回空内容后的不可变 blob 恢复：189次真实内容 GET、一次 batch 验证失败、两次恢复，最终零未解决差异。本批不把这个真实历史改写为零错误或零重试。

本批准备225个新路径及三个导航纯插入，共228个 leaf 变更。发表前须重新核对真实 commit.tree.sha、全部目标 baseline 和所有未声明 mode/type/blob leaf。只允许非 force、expected_sha 条件 CAS；发生导航并发时仅可保留实际远端原文重新插入，不能覆盖同 unit 未发布或其他 unit 文件。实际提交和逐完整正文回读完成前，本报告不预先声称 CAS 成功。

完整范围见[来源审计](../input/whole-record-natural-input-kernels-source-audit.md)、[清单](../input/whole-record-natural-input-kernels-source-manifest.json)和[原件目录](../input/whole-record-natural-input-kernels/README.md)。

## 7. 剩余直接缺口

本批把完整 FK 自然输入到整个 proper-T 记录的未加权绝对误差推进到显式消失界。下一直接问题仍是实际双自旋可见信息、相对于原 δ_R 的误差及完成权，而不是重新排列已审定理。物理四点亏损的正幅度、原晚期 χ、IIC/增广碰撞到物理碰撞的转移、纯幂全网格唯一性和共形 Ward 闭合均未由本批支付。各 unit 的结论继续按假设、证明和真实来源判断。
