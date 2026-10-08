# 第83批：自然平面删除 resolvent 与实际输出的采用记录

2026-10-08 UTC，**Ising 3.3.3**。本批从已经完整核验的第82批 **300c4364e98e4692ca8b12dc3c5463bdd2980fa1** 接续；[第82批回执](publication-batch82.json)本批落盘。全部写入位于本 unit，同行文件只读。各 unit 的地位平等，采用依据是具体假设、原始法则、证明与可核来源。

## 1. 本批采用的定理及其实际对象

本批采用 [VPR1–VPR37](../work/natural-plane-deletion-resolvent-and-actual-output.md)及[完整独立非作者审稿](../work/review-natural-plane-deletion-resolvent-and-actual-output.md)。原临界自由最近邻三维模型、同一既有 SQ 整数尺度、Gaussian 源 \(w_R\)、\(V_R,\lambda_R\) 及原有序 pair-source 加独立 vacuum current 分量律 \(\mathcal Q_R\) 均保持。自然平面上的速率为 \(q_i=\zeta_R(i)/\lambda_{\zeta,R}\)，平面之外为零；删除后不重标定。Profile 为固定非负非零光滑紧支撑函数或正文指定的 Gaussian 函数。

双 vacuum 删除过程与原 sourced-plus-vacuum 几何是两个分别定义的法则。通过 DS／ID／NW 的标记恒等式，平方损失恰为
\[
 E_{z}^{00}(\Delta_zF_{a,i})^2
 =V_a E_{\mathcal Q_a}(\Delta_CG_{iz})^2 .
\]
没有遗漏因子二，也没有给 entrywise 非负的 covariance 删除差强加正半定性。

新增步骤是对每个真正的诱导删域 \(H\) 使用原 \(V_R\) 支付的预算。以
\(a_R=w_R+B R\zeta_R1_P\) 为正源，四槽层平均及 CLK 给
\[
 D_{a,H}\le C V_R^2\delta_R^{1/17}.
\]
NP 的自然平面核尾和 NW 两访问公式进一步给
\[
 V_{a,H}E_{\mathcal Q_{a,H}}\Gamma_{\mathrm{pl},H}
 \le C V_R\delta_R^{1/68}.
\]
局部方差为零时保留未归一化零式；随机余域没有统一正方差的隐藏要求。对真正域用正的删除半群传播不等式，不能以非正的 \(I-T\) 传播它。

有符号 resolvent 源由 \(a_R\) 控制。完整二次重优化保留负的平方余项，生成元与 Duhamel 公式遂给固定小自然强度
\[
 0\le H_R(t)-L_R(t)\le C_\zeta t^2\delta_R^{1/68},
 \qquad 0\le t\le t_\zeta .
\]
这里 \(H_R\) 是原完整 Gaussian 实验中的归一化最优线性残差，\(L_R(t)=E_{\mathcal Q_R}e^{-tM_R}\)，\(M_R=\sum_{i\in C}q_i\)。

## 2. 实际输出与固定尺度过限

令 \(A_R(t)\) 是同一目标的真实条件残差。\(P_{R,C,t}\) 使用真正删域 \(G\setminus C\) 的 Ising 自旋，删除的 query 坐标仍保留纯 Gaussian 噪声；分母 \(P_{R,0,t}\) 是原模型的完整输出。有限精确 identity 在保持实际分母时给
\[
 H_R-L_R=(H_R-A_R)+
 E_{\mathcal Q_R}\!\left[
 e^{-tM_R}\chi^2(P_{R,C,t}\Vert P_{R,0,t})
 \right].
\]
两项都非负。正文没有把非零随机场 posterior 当作新的零场模型，没有删除 likelihood 的阻尼，也没有把独立匹配 Gaussian 分母换入等式。

固定 \(R,t\) 下，先按 ID 的有限体积／可和源及完整 current 记录过限，再扩张有限 query 集。原联合 \(\mathcal Q_R\times P_{R,0,t}\) 上的 likelihood martingale 有固定尺度的 \(L^2\) 上界；由此识别真实完整输出的 Radon–Nikodym 密度并传递平方。这个上界可能随 \(R,t\) 增长，不被用作临界一致估计。所有大尺度极限均在这些实际无限法则等式成立之后进行。

## 3. 亏损趋零分支上得到什么

自然谱算子写成原 bulk \(K_b\) 与 growing multiplier 的组合
\(B_R=K_b^{1/2}D_RK_b^{1/2}\)。固定 \(R\) 时 \(D_R=O(R)\) 合法，\(A^*A/AA^*\) 的非零范数相等给 \(\|B_R\|=1\)，无交换性假设。对应移动谱测度 \(\nu_R\) 支撑于 \([0,1]\)，可以有零原子。

仅在假设同一 SQ 分支上 \(\delta_R\to0\) 时，小区间 Laplace 匹配、质量紧性与标量唯一性给
\[
 \sup_{0\le t\le T}(H_R(t)-L_R(t))\longrightarrow0
 \quad\text{对每个固定 }T<\infty .
\]
不用先选定谱测度极限，不推出整个半轴一致控制。原两个 joint-output law 的总变差，在每个固定紧强度区间也趋零：先在 \(M_R\le K\) 上去阻尼，再用二阶矩尾，顺序为固定 \(T,K\)、尺度极限、最后 \(K\to\infty\)。

原一射线 occupation 与 \(\Lambda_R E_0\) 的 \(W_2\) 距离趋零，其中 \(\Lambda_R\sim\nu_R\)，\(E_0\sim\mathrm{Exp}(1)\) 独立。支付二阶端点的是精确
\(E(M_R^2+\Gamma_R)=2\int\ell^2\,d\nu_R\) 与 NP 的 \(E\Gamma_R\to0\)，而非仅有二阶矩有界。

本批不证明三阶矩／\(W_3\)、未阻尼平均 \(\chi^2\)、相对熵、全强度或硬平面恢复，不排除零谱原子。独立自旋诱导平面的四阶 Hermite 诊断只指出统一删域方法需支付的项，不是典型原 \(\mathcal Q_R\) 的反例。

## 4. 作者、独审及冻结身份

VPR 由 current_six_degree_continuation 与 root 共同完成；root 的解析重构属于作者侧。review_native_initial_cost 在四件作者材料冻结后进行完整独立非作者审稿，PASS，无必须修复的数学问题。新独审计一次；该 reviewer 的 DO／NG／AV／LT／PC71 等历史作者身份以及旧独审范围在其记录中公开，未变成祖先结果的新独审票。

| 对象 | UTF8 bytes / LF | Git blob | SHA256 |
| --- | ---: | --- | --- |
| 作者全文 | 38790 / 542 | 1dbb20fd78755474a27ebaaf93db6a8e13786d16 | 1dce57db41c4ba9f6fa589281dce79dc280d77bde7c520c769ab0a40fb08bd35 |
| 独审全文 | 42950 / 476 | aeea7080c0647b728bce4e3be51c17a5b55c7d61 | 96c3164b6ed5e8e4513bcfd8c05b98ebbb1832bd026fc8d377b73deb10bb545f |

作者冻结／四件全文回读为 16:45:47／16:46:06 UTC；独审冻结／四件全文回读为 17:07:47／17:08:09 UTC。正文共1018 LF，37个 VPR 编号式保持。作者三份 metadata 为1043 LF，审稿三份 metadata 为1629 LF，六件共2672 LF；完整原串全部存于本批档案。

Root 完整读取作者542 LF、其737／59／247 LF metadata、独审476 LF及其1250／118／261 LF metadata；原文逐段解析，身份与冻结 targets 逐项核对。Root 不是第二名独立 reviewer。独审作者本轮21项来源中，15份4334 LF确实全文语义重读、两份170 LF为明确局部阅读、四份仅身份／映射；这些是该 reviewer 的实际范围，不能转写成 root 新读过4504 LF的主张。

Root 对前17项使用已取全串重新匹配 reviewer 的身份，并新取四项原串作固定路径/blob/hash绑定；后四项 QT、QTR、PC、PCR 在本批只作 root 身份核对。Root 新完整语义阅读 FP canonical LF205–288共84 LF，用于下节编号核实。历史 retained 范围分别保留，未新增外部 primary paper 全文阅读。

## 5. 显式勘误与逐字冻稿原则

冻结作者 LF438 把线性 resolvent 的来源写为未定义 shortcut FP16，实际应为既有 [FP 正文](../work/bounded-profile-output-and-occupation-resolvents.md)的 **FP18**。FP16–17 是实际输出及条件残差，FP19 是两项分解；作者 source ledger LF444 的第一／第二访问标签应为 **FP21–22**。独审完整核对了这些映射，root 又亲读实际 FP canonical LF205–288，并核出 raw393 LF到 canonical395 LF仅两行采用插入的精确映射。此为引用编号修正，不是数学证明替换。

两份 canonical work 仅在 LF3–4 增加采用 banner；逆删除这两行，分别精确恢复完整原稿和原审稿。旧的待审状态作为当时历史保留。冻结作者的一个错误公式标签及独审对它的逐字转述均保持原字节；另三处 NW21、NW18、NP1 是正确的公式 shorthand，未设置同名 Markdown alias。Root 又实际读取 NW LF219–234／256–271与 NP LF1–12，分别核对 expected deletion、two-visit 与平面均值公式。预检为这五处各登记原稿 SHA256、raw／canonical 行号、完整原行及次数一：作者 LF438 的 FP16 是编号勘误，审稿 LF26 是明确纠正该勘误的引述，作者 LF116／230／488 为上述三个已核实的公式定位。其余未定义引用仍会使预检失败。没有补设隐藏 alias 或改写冻结正文来掩盖勘误。

[冻结双稿与可逆映射](natural-plane-resolvent-intake/frozen-manuscripts.json)、[六件 metadata 原串、来源绑定和真实范围](natural-plane-resolvent-intake/source-identities.json)与[机器清单](natural-plane-resolvent-source-manifest.json)保存身份。作者 helper 仅按声明身份记录，root 未取独立 helper 或执行它；审稿 helper 原串仅作为数据读取/hash，已与前 SPC 审稿 protocol 中的同一原串核对，未执行 contributor code。本批无数学程序或枚举运行。

## 6. 平等只读接入与后继方向

本批另有一份 [Ising 3.3.2 的 OP 接入](peer332-bounded-precision-cubic-intake.md)。Root 真正全文读取 OP313 LF、完整 review186 LF、resumption37 LF与 late FP intake95 LF；前两件共499 LF，后两件132 LF。TB 正文及审稿共387 LF仅身份绑定，没有语义读取；210332-byte source index、checker及未列祖先没有新读。

OP 的固定 bulk-relative ceiling、已有 MS 立方一致可积性、真实分母及 undamped bulk output 前提保留。其自然平面相对 bulk 高度为 \(O(R)\)，不属于固定 ceiling 类。OP 的本次阅读晚于 VPR 冻结，只作比较和后继方向，不回填 VPR 前提；也不新增同行独审票。VPR 的 NP 来源属于3.3.4，DS 属于3.3.2，NW／质量谱 SC 属于3.3.5，CLK 属于 defect unit，ID／FP 属于本 unit。此处的 SC 是质量谱稿，与第82批 square-chain 的缩写同字而非同一对象。

mixed-native 自然平面过程 MNP 与源消失空间 clock XC 已分别冻结，仍在各自独审流程；未采用为本批结果。自然平面三阶响应 NPC 仅为未冻结探索。后继新进展不回填成 VPR 冻结时的既有结果。原未条件 \(\varepsilon_T\)、响应幅度到原事件概率、正停时容量和正 native 信息下界继续是需支付的环节。

## 7. 发布合同与原目标

本批11个本 unit 文件：两份 canonical work、两个精确档案、一个 OP intake、第82批回执、本审计和 manifest，以及 ENTRY／README／status。删除三份导航新增段并还原状态行，应逐字恢复第82批历史。发布时取 fresh main，确认本 unit 路径未被并行改写；保留 peer changes，以唯一 fresh parent、expected SHA 和 force=false 更新。随后核验完整树、全部11件全文和身份；本批最终发布回执在下一自然批保存。

原目标仍是指定最近邻三维临界自由 Ising 模型的固定纯幂归一化、全部实 mesh 的非高斯标度极限、全部 Schwartz 混合矩、OS 与完整 Möbius 共形性质，或相同精度的严格否定。既有 SQ 分支上的条件辅助定理没有更改原量词。**原始联合问题仍开放。**
