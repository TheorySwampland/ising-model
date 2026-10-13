# 原计数 Palm 与 switching：有限查重／形成记录

2026-10-13 UTC。/root/overlap_subdivision_review 独立记录；尚未终稿冻结、未交付、0 票。此件不修改 ET/NHF/NGL/NCP 或其他冻结对象，不预选审者。Parent 只给研究目标及 Palm/switching 方向，没有提供下列推导。

## 1. 原量与本轮去重结论

原 complete native record 是 omega=(a,b,S,xi)，来自 full Gaussian ordered physical pair prior 和一条原 sourced integer current。原事件 A_R、临界 G_c、所有 ordered/onsite、随机 N=|S| 及 N^-2 保持。

从同一个 S 条件独立均匀抽 u,v 是合法的辅助 probability kernel。其空间 law 为

\[
\mathsf U_R(dS,d\xi,du,dv)
=\overline Q_R(dS,d\xi)\frac{\mathbf1_{\{u,v\in S\}}}{N^2}.
\]

这不是新的表述：旧 NCP6–7 已明确给出，NCP5、8–13 精确给出其与原 physical marks 的条件 law、密度、全实尺度 TV 分离和合法化代价；NCP15–19 已处理原事件中的支持障碍与最优一致密度费用。

本轮完整回读旧 NCP 的 311 LF，初次 9446b9 在 §7 有一处输出截断，随后 258–311（028dae）完整补齐，不能把初次截断说成单次完整。旧 NCP 结论不重计成新障碍或本轮新增定理。

## 2. 固定总 current 的 switching 到底保留什么

在有限原图中仅作分析用地加入独立原 vacuum n_2，保持 n_1 的 native S。记 m=n_1+n_2。经典 switching 的带标签边颜色翻转固定 m，并按它的路径把两个颜色的源集同时改变。若把第一色的 a triangle b 换成 u triangle v，则第二色从空集变为

\[
(a\triangle b)\triangle(u\triangle v).
\]

因此只有两个源集相等时，第二色仍是真 vacuum。对一般从 S 均匀抽出的 u,v，这个条件不成立。保留同一个完整总记录再拒绝非法源，本质上回到旧 NCP13 的逆质量偏置，没有新的付款。

若允许第二色变成多源，合法的经典切换仍不能把原单色分量直接换成新单色分量。把整个带标签多重图的颜色交换沿路径进行，改变的是两条 individual currents；只有它们的总和不变。由第一色 odd 图定义的 S、N、xi 和原 A_R 指示都不是总 current 的函数。原 N^-2 必须按逆变换后的第一色记录保留；丢掉这个依赖，或代成新第一色／正并集的分母，均不是已证步骤。

一个手工检查：总多重图取一条每边恰一份的路径。在第一色源为两端、第二色空源时，唯一第一色奇图是整条路径；交换整条路径后，第一色空图、第二色两端源。固定第一色标记根时，旧 N 是路径顶点数，新 N=1。两色总图相同，但 inverse mass 与完整单色 shape 不同。这个例子只说明经典函数域不能擅自扩大，不声称原临界均值反例；在有限真实正耦合图中这些整数配置有正权，但全无限配置的正概率没有在这里宣称。

这次检查没有产生比旧 NCP 更强的尺度费用或新普遍不可能性结论。不能把经典 switching 的函数域限制再次列作新定理。

## 3. 公开原文核对的真实范围

1. Aizenman–Duminil-Copin–Sidoravicius，Random Currents and Continuity of Ising Model's Spontaneous Magnetization，作者站点 https://unige.ch/~duminil/publi/Ising3d.pdf 。本轮亲读 Lemma 2.2 与完整带标签边证明，连续可见 L662–791，通过 turn290view0 与 turn291view0；其测试函数明确是 F(n_1+n_2)。后者还返回其他内容，但不将整篇论文计作新全文阅读。没有保存外部论文宽响应。

2. Collevecchio–Garoni–Hyndman–Tokarev，The worm process for the Ising model is rapidly mixing，https://arxiv.org/pdf/1509.03201 。本轮实际连续看 §2.1–2.3 定义／证明范围可见 L232–529（turn291view1），并看到 Theorem 1.3 陈述，未读完整 mixing 证明。其 PS law 在 zero-source whole graph sector 有 |V| multiplicity，在 two-source sector 有 2 multiplicity；它不是原 S 中归一化计数对的 Palm law。有限图 mixing 常数含图尺寸，不支付本题无限体积后全实尺度均值。这里只查 law，不运行 worm 算法。

检索 turn286/turn287 的其他命中仅为导航，没有采用搜索摘要作数学前提。公开查重范围有限，不声称不存在其他适用先行。

## 4. 本阶段处置

保留两项准确区分：完整原计数 Palm 是旧 NCP；允许颜色切换后的正确单色测试需保留 inverse-image 原完整记录。未获得控制该测试的联合几何估计。

不把这种剩余项换名成新接口定理，也不另开支付审查队列。有限查重到此停止，下一尝试应真正利用原 shape law 的额外空间几何或热权，不再重做任意概率电荷的谱帽。

本阶段另实际回读 NRK70–128（5f458e）与 NSM210–280（975751），用于核对现有 Gaussian 尺度与 inverse-mass 边界；没有从弱输入推出比旧 NRK9 更强的增长。此前在分析中考虑过改进 deterministic two-point running sums，但未证成，不保留作结果。

数学为手工推理，0 数学程序／枚举／CAS。仅新 scratch；旧件、repo、remote 和其他 unit 不动，不读 AGENTS2。此保存节点不是正式 theorem handoff，也不预签未来 self-read、review、root adoption 或发布。
