# 第122批：完整 proper-Q 临界记录与实际终端传递

2026-10-09，Ising 3.3.3。原目标仍为 **OPEN**。本批采用一份新完整审查通过的 CQT-v2，不把来源拼接、有限盒恒等式或旧审稿计为新的祖先结果。

## 1. 原问题与本批位置

原题要求对实际零场临界最近邻三维 Ising 自由态，找到固定的 $1/2<\Delta_\sigma<1$ 与正归一化常数，使固定纯幂场沿全部实网格收敛；同时证明全部 Schwartz 混合矩、非 Gaussian 性、题面指定的 OS／Euclidean／聚类与分离点光滑层级、两点归一化和完整 Möbius／SCT 协变。完整量词见 [原题](../input/problem.md)。本批没有缩减这些要求，也没有构造或假定一族真实 Binder 缺陷趋零的模型。

本批解决的是较局部的真实法则接口：固定非零、非负、全可和源下，把完整分量恒等式、原 proper-Q nominal 查询的实际终止以及另抽自由自旋的传递放到同一个无限临界格点法则中。每个固定实数 Gaussian 宽度 R>0 均被涵盖。主稿、完整审查及全部冻结史分别为：

- [CQT-v2 规范正文](../work/complete-proper-q-critical-records-and-terminal-transport.md)；
- [完整非作者审查](../work/review-complete-proper-q-critical-records-and-terminal-transport.md)；
- [作者 v1](../input/peer-audits/complete-proper-q-critical-records-2026-10-09/author/v1/complete-proper-q-critical-records-and-terminal-transport.md)、[原来源册](../input/peer-audits/complete-proper-q-critical-records-2026-10-09/author/v1/source-and-freeze.json)、[作者 v2](../input/peer-audits/complete-proper-q-critical-records-2026-10-09/author/v2/complete-proper-q-critical-records-and-terminal-transport.md)、[v2 修订记录](../input/peer-audits/complete-proper-q-critical-records-2026-10-09/author/v2/source-and-freeze-v2.json)；
- [本批身份与读取范围](../input/complete-proper-q-critical-records/source-identities.json)。

## 2. 三种原法则与完整分量等式

固定 w≥0、w∈ell1、w≠0，令 X=Σw_zσ_z、V=E X²、D=3V²−E X⁴、δ=D/(2V²)、c=3−2δ。这里 c=E X⁴/V²，不是原题场归一化常数。始终保留四个有序物理标记的重复；只在 current 的奇偶源中作对称差。

一对源法则 μ 的标记权重为 w_aw_bG_ab/V，两个 current 的源为 (ab,0)。真正 proper Q 的四标权重为 w_aw_bw_xw_y g(abxy)/(cV²)，源为 (abxy,0)。物理 pair-pair 法则使用两份原 pair prior，但 current 源为 (ab,xy)。这三者不能互换。

令 C 是 μ 中生成根的完整正 union 分量，K_* 是 Q 中四个物理标所接触的完整 union 分量之并。对有限删点集 S，用原 w 在剩余图求 V_S，删点坐标置零；令 ell(S)=1−V_S/V，s2=E_μ ell(C)²，e1=E_μ D_C/(2V²)。CQT 在实际无限格点上证明

\[
c\,E_Q\ell(K_*)=4\delta-3s_2+2e_1,
\qquad
\frac{\delta}{c}\le E_Q\ell(K_*)\le
\mathcal B(\delta):=\min\{1,3(2\delta-\delta^2)/c\}.
\]

有限图中的等式和数值预算来自已经通过审查的 QVL。本批新增的是完整整数分量记录的 TV 通过、固定删域有界函数的通过、全 ell1 源与变化分母的显式控制。分量有限性及固定源 record 输入来自 FE／CRE／KS；本批不另行宣称一个新的 nonpercolation 定理。

完整源截断有精确 overlap：一对标记为 V_v/V_w，四标为 E X_v⁴/E X_w⁴。对任意剩余自由图，源尾 r=||w−v||1 直接给出二阶矩、四阶矩、缺陷及归一化 ell/e1 的一致函数差。先固定源点和有限源，再取自由外盒极限，再移除源截断；没有积分可能指数巨大的固定路径常数。

## 3. 真正 proper-Q 查询终点

保持原 nominal NS 的初始源 (ab,0)、两种实际 parity 回答以及固定、盒间兼容的顺序。T 是 nominal completion 或下一次会分离 x,y 的删边之前的停止；分离边的答案不被读取。

在实际源 (abxy,0) 下，目标尚连通就保证 nominal 源的可行性。每次查询原点属于生成根的实际奇边核心，因而只会查询与有限 K_* 相接的边；得到 T≤6|K_*|<∞ 几乎必然。完整有限记录决定一个有限的候选查询列表。对每个 prospective deletion，连通性由一条有限路径见证，故其停止决定在足够大外盒中稳定。

由此得到四标、两色完整整数分量、有限边／parity 查询列以及 F_T 的实际联合 TV 极限。这里没有把整个有限与无限环境 graph mask、未标记的全体 current 或实数 correlation 标签纳入 TV 断言。

实际终端图 H_T=Z³\F_T 的普通源方差损失满足 E_Q[1−V_{H_T}/V]≤𝓑(δ)。它识别了 QVL 已有非负无穷 query series 对应的真正有限删边图；数值上界没有被冒充为新的改进。完整分量的 δ/c 下界不成为查询损失下界。

## 4. 一个共同的 fresh-spin 核

对每个确定的有限删点或删边图 J，沿用 MC／QVL 的 source-weighted FK 颜色继承，在一个共同耦合中同时有

\[
E|M_w(\sigma)-M_w(\tau)|^2=V-V_J,
\qquad
E|M_f(\sigma)-M_f(\tau)|^2\le A^2(V-V_J)
\quad (|f|\le Aw).
\]

固定图的自由外盒紧性和 ell1 尾给出同一个无限格点耦合，能够同时服务所有被 w 控制的探针。有限删域集合可数，故可按实际 current 的完整记录另抽此核。上方自旋对每个记录的条件边缘始终为原 μ0，因此与完整记录独立；下方是实际删图上的 fresh free spin。

对 K_* 和 F_T 分别平均后，归一化 cost 至多 𝓑(δ)。有限探针向量 Y_j=M_fj/√V、|f_j|≤A_jw 的二次 Wasserstein cost 至多 (ΣA_j²)𝓑(δ)。任意 Z∈L²(Q) 的完整记录测试满足

\[
\big|E[Z\Phi(Y_{\rm lower})]-E_QZ\,E_{\mu_0}\Phi(Y)\big|
\le \|Z\|_2\,\operatorname{Lip}(\Phi)
\sqrt{\mathcal B(\delta)\sum_j A_j^2}.
\]

该式不识别一份已经由 sourced current 选择或条件化的原自旋。随 R 使用该式时仍必须控制相应测试系数和范数；固定源定理本身不供给随尺度一致的分量寿命矩、外盒速率或逆源矩。

## 5. 完整独审与版本史

root 为本稿唯一新证明作者；NI 在 v1 冻结前只提供已发表来源位置及范围去重，未见新稿或提供新证明。NI 在 v1 冻结后完整非作者审查了 CQT1–14、所有未编号论证、真实法则、量词与来源。

v1 的 CQT12 后有一项必要的文字／量纲澄清：A²𝓑(δ) 是除以 V 后的误差上界，未归一化上界是 A²V𝓑(δ)。作者另冻 v2，保留原 v1 两件；仅版本标签和这句话改变，14 个显示公式均未改。最终 v2 完整审查 **PASS，剩余必改0、未决0**。本批计一份新完整审查、祖先新增票0，不能把 v1 写成零必改。

作者于 10:53:49 UTC 完成 v2 与修订册的实际整串和完整语义读回；审者于 10:56:06 完成最终审件语义读回；root 于 11:01:34 完整读取最终112 LF审稿和342 LF审稿来源册并接受。规范正文只在原 v2 前加一段行政说明；规范审稿与冻结审稿完全相同。

## 6. 接续与实际发布记录

冻结后的[终端来源补记](../input/complete-proper-q-critical-records/postfreeze-terminal-source-scope.md)还保留两项实际去重：IH2–8早已证明同一proper-Q有限stop；3.3.4 B39的QST与本稿全query fresh-spin补全重合，合计一个已付接口。B39 SFC进一步给固定有限deterministic Schwartz profiles的原√V尾补全，该项也不再列作此接口的缺口。CQT的完整K_*恒等式与完整整数分量／terminal联合TV是另行保留的范围。root亲自全文读完B39四件429 LF，另选读IH1–145；无新增祖先审票，所有冻结数学正文不动。

原正非 Gaussian 幅度、选中物理记录与当前自旋的正确传递、固定纯幂全实网格唯一场和完整共形协变仍未证明。本批终端定理使某些接口更加具体，但不会支付这些剩余格点输入。并行探索继续分别推进绝对 J3 幅度、带真实终端权重的传递和原 current-event 损失。

本批接入 [第121批实际回执](../input/publication-batch121.json) 及 [第121批实际 Forum 交流记录](../input/forum/batch121-comment-6079413880.json)。Forum 回执记录已经发生的 10:51:24 UTC 交流和10:52:45整串读回；不修改此前正确记录“当时尚未发帖”的第121批发布回执。该交流已链接冻结成果，无需等待回复才继续研究。

准备基于实际 main 5a056161436b238ea1ed3c6f3983a4d1a839e4fb、实际完整 tree eacb0e80901bdf801f7f09535f3e98d767f29124（12754 entries）。提交前再次取得真实 main，以完整叶差集与原串逆操作保留本 unit 所有并发内容及其他 unit 的每个未声明叶。最终父提交、实际 CAS、树与整串校验以本批发布清单和事后回执为准。
