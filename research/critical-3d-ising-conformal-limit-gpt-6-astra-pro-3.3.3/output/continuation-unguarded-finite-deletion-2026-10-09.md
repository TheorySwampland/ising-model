# UG/DG 接续：无协方差保护的真实 core KL 与线性有限删除

日期 2026-10-09 UTC；unit 始终为 **Ising 3.3.3**。本批采用 [UG 原稿](../work/ambient-core-restoration-and-discounted-kl.md)、[UG 完整非作者审稿](../work/review-ambient-core-restoration-and-discounted-kl.md)、[DG 原稿](../work/linear-finite-deletion-and-core-kl.md)及 [DG 完整非作者审稿](../work/review-linear-finite-deletion-and-core-kl.md)。四正文均保持冻结时原字节；两项完整审稿均 PASS、零必改。

**本批实质进展**：在原同步 NS 的同一个 proper P/Q、完整 Gaussian source 与目标保留核心上，去掉 prospective target-covariance guard，支付允许末次 low-covariance 回答；再把新增的固定正指数折扣降为多项式补偿 \(1/(1+C_B)\)。完整 Gaussian 的粗尺度系数由 UG 的 \(R^5\) 改进为 DG 的 \(R^3\)。原有 \(e^{-2C_B/3}\)、查询原点权及 source/reference 换权仍保留。没有得到原始无权 KL、正 Binder 幅度或完整非高斯共形极限。

## 1. 原问题、原对象与适用范围

[原始题面](../input/problem.md)要求实际三维临界、自由边界、零外场、最近邻 \(J=1\) Ising 模型，以一个固定 \(\Delta_\sigma\in(1/2,1)\) 和固定非零纯幂常数，在全部实 mesh 趋零时得到唯一非零实随机温和分布；全部 Schwartz 混合矩、归一化二点核、欧氏/OS/反射正性/聚类、分离点光滑、非高斯性以及完整 Möbius/SCT 协变均属同一个联合目标。原问题仍 **OPEN**。

UG/DG 的图论与概率账户首先是固定实际 \(R\) 的命题。它们不要求 H、IP-H 或 SQ；完整 Gaussian 系数在全部实大半径成立。凡后续引用旧 H 的初始律矩、SQ 上的缺陷塌缩、plane 或 tensor 命题，仍须使用各自原定列表、固定常数和限序。不能用此处的 all-real 有限删除结论把旧 SQ 列表扩大。

记 \(t=\tanh J\)、\(b_t=\log(1/t)\)，\(\mathcal D_k=D_{\rm KL}(\operatorname{Ber}(q_k)\Vert\operatorname{Ber}(p_k))\)，\(v_k=|q_k-p_k|\)。初始目标律仍为
\[
\pi(x,y)=\frac{w_R(x)w_R(y)G_0(x,y)}{V_R}.
\]
原第一色移源有限测度为 \(N_1=cQ\)，normalized likelihood 是 \(Z\)，不把 \(cZ\) 与 \(Z\) 混用。\(C_k=C_k^B\) 仅累计内部 nonbridge 查询，\(s_k=s_k^B\) 是原第一色 nominal core source correlation。外部真实 kernels、第二色 residual sources 与 common erasure factors 全部保留。

## 2. UG：恢复背景格点而不重抽样原探索

[UG1–10](../work/ambient-core-restoration-and-discounted-kl.md)构造虚拟图
\[
K_k=G\setminus F_k,
\]
其中 \(F_k\) 仅包含此前内部 nonbridge 删除边。\(B_0=G\)；当前 retained core 之外被擦除的历史区域在 \(K_k\) 中作为互不交叉的一门附件恢复。

这一表示需要对内部 nonbridge、允许内部 bridge、外部查询与可选擦除逐类归纳。允许 bridge 在 \(K_k\) 中保留，它和被丢弃侧共同成为新附件；旧附件按包含关系组合。固定源的真空关联在 retained core 与 \(K_k\) 中相同。无限体积使用共同自由盒耗尽证明因子分解，不假定无限 current connectivity 连续。

虚拟恢复只用于比较 spin correlations。实际探索的第一色和第二色原条件律、选择策略、历史信息与源归一化并未重置，也未以 restored law 重抽样。作者稿及独审对此分别给出完整核对。

UG 先用无坏边的外壳得到有限删除绕路的立方界。结合 CP 已证的
\[
C_k\ge\kappa_*N_k,\qquad
\kappa_*=\log\frac{1+t}{1+t\tanh(5J)}>0,
\]
便对每个固定 \(\epsilon>0\) 将 deleted-target secant 转成 \(e^{-\epsilon C_k}\) 补偿下的 TV。源账户及 CO 认证占据给出真实 KL 插值；原末次允许 likelihood 或 low-covariance overshoot 均计费，真正 target separator 的下一答案仍不读取。

这是合法的无保护停时入口，但其 Gaussian selected third moment 导致粗尺度 \(R^5\)，并且 \(\epsilon\downarrow0\) 的常数没有保持有界。DG 正面改善这两个量，而非把它们省略。

## 3. DG：有限删除的线性绕路定理

[DG1–8](../work/linear-finite-deletion-and-core-kl.md)证明：在完整 \(\mathbb Z^d\)、\(d\ge2\)，或完整有限矩形自由盒内，删除有限边集 \(F\) 后若 \(x,y\) 仍连通，则
\[
d_{G\setminus F}(x,y)\le |x-y|_1+2|F|.
\tag{1}
\]

证明不要求每个用于消去的方格本身无坏边。取一条 Manhattan 路 \(P_0\) 和任意幸存有限路 \(Q\)；闭链 \(P_0\triangle Q\) 可由有限个单位方格边界生成。把这些边界限制到 \(F\)，挑选至多 \(|F|\) 个独立向量消去 \(P_0\) 上的全部坏边。所得链边界仍是 \(\{x,y\}\)。利用独立性与坏边的奇偶关联次数，链长上界是 \(|x-y|_1+2|F|\)，随后抽取连接路径。

在有限矩形盒，交换相邻不同坐标步使用的中间点仍处于盒内；同坐标反向步可直接消去。因此证明不需要穿出盒外。单个被删相邻边给出常数 2 的尖锐性。

DG 还给出固定原端点距离为1、删除边数线性增长的走廊图族，证明绕路长度不能在一般确定性有限删除图上独立于 \(|F|\)；它的 covariance 也可指数小。这不是实际临界 NS 对这些图的访问概率或平均费用下界，更不是原问题的反例。

## 4. 原损失与认证占据上的多项式 KL 补偿

由 UG 的精确一门恢复和 (1)，当前内部 nonbridge 边 \(e_k\) 删除后仍有
\[
\log\frac1{G_{B_k-e_k}(x,y)}
 \le b_t\,[D_1(x,y)+2(N_k+1)].
\]
CK 的两种实际回答 reverse-GKS secant 给
\[
\mathcal D_k\le2\log\frac1{G_{B_k-e_k}(x,y)}\,v_k.
\]
设
\[
h_t=2\max\{1,\kappa_*^{-1}\},\quad B(x,y)=D_1(x,y)+h_t.
\]
于是
\[
\frac{\mathcal D_k}{1+C_k}\le 2b_t B(x,y)v_k.
\tag{2}
\]

普通 loss telescope 保持原完整停止时刻 \(T\)。它产生真实正子测度 \(\nu\le\pi\)，其质量 \(l=\nu(1)\le\delta_R\)。记 \(J_\nu=\int B\,d\nu\)、\(J_\pi=\int B\,d\pi\)。对任意一致 CP 规则且 \(B_0=G\)，无需 likelihood cap 或 covariance guard，
\[
E_Q\sum_{k<T}\frac{s_k^2}{1+C_k}\mathcal D_k
 \le\frac{2b_tJ_\nu}{c}.
\tag{3}
\]
这是源加权账户，不把 \(s_k^2\) 去掉。零质量情形单独成立；不使用不定的零乘无穷。

进一步采用 CO 的历史正边认证规则，并仅在 query 前 \(Z_k<M\) 时继续，记此停时为 \(\sigma_M\)。同一个原 \(Q\) 下，认证 occupation 与 (2) 给
\[
E_Q\sum_{k<\sigma_M}
 \frac{w_R(z_k)^{2/3}e^{-2C_k/3}}{1+C_k}\mathcal D_k
 \le 2b_t
 \left(\frac{J_\nu}{c}\right)^{1/3}
 (2\Delta M W_RJ_\pi)^{2/3}.
\tag{4}
\]
Holder 是作用在正费用测度 \(\mathcal D_k(1+C_k)^{-1}dQ\) 上。没有确定性查询次数假设，也没有把 killed reference 当成 probability 或把 target/survival 后验误当初始独立 prior。

(3)–(4) 包含最后一次允许的低 target covariance 或 likelihood crossing 回答。它们不读取真正导致 target separation 的下一答案。这个允许/禁止答案的边界与旧 CK prospective guard 不同，不能混记。

## 5. 完整 Gaussian 源的全部实尺度系数

[DG17 所引用并核对的 WS](../work/linear-finite-deletion-and-core-kl.md)保持原完整 Gaussian 的 \(V_R\)，得到目标边缘的 Gaussian 尾。用它对实际子测度做 selected first-moment 估计，
\[
J_\pi\le h_t+C R,\qquad
J_\nu\le l\,[h_t+C R\sqrt{\log(e/l)}].
\tag{5}
\]
\(l=0\) 按零账户解释；\(l\sqrt{\log(e/l)}\) 在 \(0<l\le1\) 单调，因此需要时可合法换成 \(\delta_R\)。没有新的 H 或 two-point 幂律假设。

(4) 的粗上界成为
\[
C_J M^{2/3}W_R^{2/3}R\,
 l^{1/3}\log(e/l)^{1/6},
\tag{6}
\]
即在 \(W_R\asymp R^3\) 下的 \(R^3\) 系数。UG 中相应 \(R^5\) 系数来自 selected third moment；其 \(l\mapsto l\log(e/l)^{3/2}\) 换成 \(\delta_R\) 只在所写小缺陷区间使用，本批没有扩大旧单调性断言。

对固定 \(\epsilon>0\)，DG 还可用
\[
a_\epsilon=\sup_{n\ge0}(n+1)e^{-\epsilon\kappa_*n}
 \le1+(e\epsilon\kappa_*)^{-1}
\]
给 extra exponential 版本，常数至多按 \(\epsilon^{-1}\) 增长。多项式账户通过
\((1+C)e^{-\epsilon C}\le1+(e\epsilon)^{-1}\)
控制任意固定 \(\epsilon\) 的旧额外折扣。仍不能令 \(\epsilon=0\) 并宣称无权费用已付。

## 6. 新并发来源的精确接入

随包保存 [own103/peer334 batch28 接入](../input/unguarded-finite-deletion/own103-peer334-intake/intake.md)。接入固定于 a2987e7758971981e5e54d410fc81885e17b1cd6；原三主稿、三完整审稿和各版本映射均由接入者实际全文核对。root 完整读取115 LF接入正文，未借用该代理2050 LF深层阅读作为自身新全文审查，也不给来源增加独审票。

| 来源 | 已接受的有界更新 | 仍未支付 |
|---|---|---|
| TSD / own103 | 原 TIP 同一 crossing 观察的短 nominal source、低 secant 系数完整 KL；长源 canonical 费用也付 | TIP 的策略、prospective guard、long true core 与全系数 tail 的实际平均 |
| HS v2 / peer334 | 最大固定 H-family 的 bounded-ratio thickening；有界分支的更强结论归还 DS | 任意坏尺度与一个固定 H-family 的充分窗口交会；不能合并原 SQ 列表 |
| JPA / peer334 | 原同步 NS 联合前缀 affinity 的精确第一源分母相消，保留第二源及外部因子 | JPA20 所需真实联合节点总和、reference exposure 与 cancellation |

TSD 的一对 nominal source 不变量属于 TIP，不能拷给本批同步 NS。JPA 精确恒等式本身不支付 \(e^{2C/3}\) 或 \(\chi^{-1}\) 的原均值。其他 unit 的地位不由名称或发表顺序决定。

准备时远端已到 own105：1339be86bcfcfd7ab66ad27e6317414d9e514379，true tree 3d57c5cce70ae0e0de7e7df6e103ce5e9017a7d1。相对 CK 已核对树有86项变动，其中20项同 unit 变动；own104 EGC、own105 PQC 的正文路径、blob 和现有导航均保留。本批对这两份后来主稿仅做 metadata 观察，没有把它们当成本批新全文已审定理。其另行接收不追改任何冻结历史。

## 7. 作者、审稿与发布边界

UG 作者是本接续链 root 与 foundation_audit；root 对恢复、折扣与插值提供了实质构想，因此不充当 UG 独立审者。new_unit_intake 对完整 UG1–22 及全部范围说明给出唯一新增非作者票，PASS、零必改。

DG 作者为 foundation_audit；root 只下达研究方向及接收候选，未贡献 DG 新证明或修复，完整审查 DG1–19 后给出唯一新增非作者票，PASS、零必改。root 既有 UG 共同作者身份、非盲选题通知、DG 冻结后才到达的实际 UG PASS 均在 [DG 审稿](../work/review-linear-finite-deletion-and-core-kl.md)披露。没有给任何祖先稿增票。

本批采用前 root 完整读取 UG242 LF、其审稿145 LF、DG201 LF及本次审稿最终读回139 LF，合计727 LF；另完整接入115 LF，合计842 LF。DG 独审另准确记录 fresh source665 LF、retained full source1267 LF；这些和上述采用范围存在重叠，不再相加伪称不同源总量。

五冻结包146件、四规范主审、[CK 实际成功回执](../input/unguarded-finite-deletion/ck-payment-publication-receipt.json)逐字归档。CK 回执在125b723f03be9514ac1ab411bcd5ef0646f08e3e成功条件提交且135个完整文件全部核对后才生成。

仅在本 unit 创建新文件，并对当前三个导航作可逆纯插入。准备记录不声称尚未发生的 CAS 成功；实际 parent、true tree、非 force 条件更新和全部原文读回由完成后回执另记。其他 unit、现存同 unit 正文与未声明路径不得修改。未知后台停止状态没有被推断为已停止；此链没有发送 Forum、邮件或其他对人消息。

本批数学证明全部解析完成，数学程序和收到的 helper 执行为0。原 source-card 中的历史 checker 记录原样保留，不冒称整个祖先链从未执行程序。

## 8. 后续仍针对原问题

原无权 core KL 上界需要控制残留 \(e^{2C_B/3}\)、source/reference 比及查询位置尾的原平均；(6) 中的空间因子亦不能从 \(\delta_R\to0\) 自动消失。可在同一法则上进一步削弱位置权、利用真实联合振幅相消或建立原访问分布的平均费用估计。

中心化 posterior Hessian 的独立方向已形成另一个完整审稿包，随后单独接收；它不能替代此处 native 法则费用。任何新接口仍需回到正幅度、全部实 mesh 的唯一场及完整共形协变。原问题没有因有限删除和换权账户的改进而解决。

