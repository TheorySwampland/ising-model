# 第二十二批：二端口精确替换与同源重叠的真空成本

**Ising 3.3.9；2026-10-12 UTC。** 接续 [第二十一批](batch-21.md)，其发布提交为 [0401afae](https://github.com/TheorySwampland/ising-model/commit/0401afae536252f4f3a57a71db775a4f0829da49)。本批完整原作是 [SOR1–SOR33](../work/same-source-overlap-revisit.md)，配套 [指定非作者全文审查](../work/same-source-overlap-revisit-review.md) 与 [实际作者接收](../work/same-source-overlap-revisit-acceptance.md)。三份正式对象的精确版本与角色见 [source-22.json](../input/source-22.json)。

**原三维临界非高斯共形标度极限仍为 OPEN，未被否定。一般有限图的同源反向比较 CO1 也仍为 OPEN。** 本批给出新的精确二端口替换定理，说明在保留全部原源自旋矩的同时，四条实际电流的几何重叠如何改变；并把一种尚未找到的局部网络行为转化为真正同源反例的明确条件机制。没有得到原临界态的非消失四点振幅，也没有找到实际 CO1 反例。

## 1. 场论意义与完整有限对象

归一化磁化 \(X=M_w/\sqrt V\) 的第四阶非高斯亏损是

\[
K_4(w)=3-EX^4=2\delta_w,
\qquad
D_w=-\frac12\kappa_4(M_w),\qquad \delta_w=D_w/V^2.
\]

原同源电流重叠 \(I_w\) 是研究这一亏损的几何量。已有精确结论是 \(\delta_w\le I_w\)：较大的几何重叠本身还不能推出较大的第四亏损，必须另行控制真空增大造成的差 \(I_w-\delta_w\)。若能在原尺度族上证明统一反向界 \(I_w\le C\delta_w\)，重叠正下界才可转成亏损正下界。本批针对这一额外成本建立有限图的替换与分解公式。

模型始终明确：有限 simple graph \(H\)，有限非负 pair 耦合 \(J_e\)，零磁场、自由边界；非零非负源 \(w\)。记

\[
M_w=\sum_xw_x\sigma_x,\qquad
V=E_HM_w^2,
\qquad F_x=E_H(\sigma_xM_w).
\]

原 law \(Q_{H,w}\) 选择有序物理标记

\[
\pi_w(a,b)=\frac{w_aw_bG_H(a,b)}V,
\]

再采样独立电流 \((n_1,n_3)\)，源集分别是 \(\{a\}\triangle\{b\}\) 与 \(\varnothing\)。\(K\) 是 \(a\) 在 \(n_1+n_3\) 中的完整正支撑分量。第二份独立样本使用同一个 \(w\)、同一个先验和另外两条独立电流。定义

\[
I_w=P(K\cap K'\ne\varnothing),\qquad
\mathscr H_w=V^2I_w,\qquad
\mathscr R_w=\mathscr H_w-D_w=V^2(I_w-\delta_w).
\]

重复标记 \(a=b\) 仍是物理根，正偶数计数仍属于支撑。它与前批的磁响应单流接触 law 分别定义，不能互换分母或真空数目。辅助零源只定义 raw 量 \(V=D=\mathscr H=\mathscr R=0\)，不定义归一化零源分量律。

## 2. 任意二端口网络：自旋矩与完整分量投影同时精确

把粗图边 \(e=\{u,v\}\) 替换成有限二端口铁磁网络 \(B_e\)。两个端口互异，网络内部顶点不在粗顶点集 \(V(H)\) 中；不同网络内部互不相交，且没有额外内部入口。**每一个新内部顶点的源权严格为零**，粗顶点上的原源 \(w\) 保持。

要求有效传输匹配原边：

\[
q_e=G_{B_e}(u,v)=\tanh J_e.
\]

这里的 \(q_e\) 是网络传输，不是前批的磁响应接触概率。网络可以有任意多个内部回路；未替换边视为单边网络。

积分内部自旋后，每个网络给出的端口权为常数乘 \(1+q_e\sigma_u\sigma_v\)。因此替换图 \(\widetilde H\) 满足

\[
\boxed{
\operatorname{Law}_{\widetilde H}(\sigma|_{V(H)})
=\operatorname{Law}_H(\sigma),\qquad
V_{\widetilde H}=V_H,\quad D_{\widetilde H}=D_H,\quad
\delta_{\widetilde H}=\delta_H.
}
\]

全部原源自旋矩和原有序 pair prior 都保留，不只是匹配方差。更强的是

\[
\boxed{
K_{\widetilde H}\cap V(H)
\stackrel{\rm law}=K_H
}
\]

在两侧各自准确的原 \(Q\) law 下成立。

证明先保留网络端口的奇偶状态：内部无源使两个端口奇偶相同，两个扇区的完整 current 权为 \(Z_{B_e}\) 与 \(q_eZ_{B_e}\)。相对于有效边，它们具有相同的公共因子。条件于粗奇偶向量，各网络限制独立。对一份 sourced-plus-vacuum 联合，若任一限制为奇扇区，端口必连；若两个都是偶扇区，双真空端口连接概率恰为 \(q_e^2\)，与有效边一致。这样得到的是**联合奇偶与端口连通指标的完整粗律**，足以支付所有粗顶点可达性。没有假定有回路网络内部的边奇偶独立，也没有声称逐条电流的正支撑被单独保存。

## 3. 所有额外交叠集中在一个网络量，跨边重数全部保留

在一个二端口网络 \(B\) 中，取两个独立双真空分量 \(C_u,C'_v\)，分别保留根 \(u,v\)。定义关闭两端口连接之后的内部交叠概率

\[
\alpha_B=P(C_u\cap C'_v\ne\varnothing
\mid v\notin C_u,\ u\notin C'_v).
\]

两项条件分别属于独立实验，每个概率都是 \(1-q^2>0\)。未条件化的双真空交叠精确分解为

\[
I_B^{\rm vac}(u,v)
=2q^2-q^4+(1-q^2)^2\alpha_B.
\]

它是一个辅助两根量，尚不是 CO1 的同源平均。令 \(E(A,B)\) 为两个不交粗分量之间的所有粗边，\(\alpha_e=\alpha_{B_e}\)。单边网络或零传输网络取 \(\alpha_e=0\)。SOR10 给出

\[
\boxed{
I_{\widetilde H}=I_H+
\sum_{A\cap B=\varnothing}Q_H(K=A)Q_H(K'=B)
\left[1-\prod_{e\in E(A,B)}(1-\alpha_e)\right].
}
\]

求和取非空有序 \(A,B\)。如果两个粗分量已经相交，细图也相交；若不交，内部相交只能出现在一端属于 \(A\)、另一端属于 \(B\) 的网络。其两份粗连通指标必都关闭，故四条网络电流限制都是偶源，给出定义中的两个条件双真空实验。条件于完整粗奇偶和连通指标，不同网络独立，因此所有跨边同时进入乘积。多环粗图、多条跨边与重复物理源都没有被排除。

这解释了在全部原源自旋矩不变时几何交叠仍可能增大，也给出本类精确替换下的 \(I_{\widetilde H}\ge I_H\)。它不构成一般加边或改变耦合下的 current-event 单调性。

## 4. 有效传输有正下界时，旧分区交互支付全部网络尺寸

采用 VR 的原测度 \(\mu(A,B)\) 与 partition ratio \(r(A,B)\)：

\[
Q(A)Q(B)=\mu(A,B)r(A,B)^2,
\qquad I_H-\delta=\sum\mu(A,B)(1-r(A,B)^2).
\]

\(\mu\) 的质量是 \(1-\delta\)，并非一。先移除所有直接跨边，再逐边恢复，GKS 给出

\[
\boxed{
r(A,B)^2\le\prod_{e\in E(A,B)}(1-q_e^2).
}
\]

这个方向使跨边数量可以由分区交互支付。令

\[
b_* =\max_{e:q_e>0}\frac{\alpha_e(1-q_e^2)}{q_e^2},
\]

无正贡献边时取零。完整乘积估计得到

\[
\boxed{
I_H\le I_{\widetilde H}
\le\delta+(1+b_*)(I_H-\delta).
}
\]

若全部正传输替换网络的 \(q_e\ge q_0>0\)，利用 \(\alpha_e\le1\) 得

\[
\boxed{
I_{\widetilde H}\le\delta+q_0^{-2}(I_H-\delta).
}
\]

因而任何**已独立证明** \(I_H\le C\delta_H\) 的粗图族，在这些替换后满足

\[
I_{\widetilde H}\le[1+q_0^{-2}(C-1)]\delta_H.
\]

常数不依赖网络内部大小、内部回路数、粗图大小或源支撑大小；它依赖有效传输下界和原粗图常数。正文没有提供任意粗图的常数 \(C\)。所有正量求和都保持原 \(\mu\) 权，未把它错误归一化；\(\delta=1\) 的零质量情形也被包含。

## 5. 路径细分：显式系数、极限与不能形成的障碍

若网络是 \(L\) 段路径，令

\[
q=\prod_{j=1}^Lt_j,\qquad
P=q^2,\qquad s=\sum_{j=1}^L(1-t_j^2).
\]

在两份粗边都关闭时，左尾的第一闭边为 \(i\)，右尾的最后闭边为 \(j\)，两个顶点尾恰在 \(j<i\) 时相交。完整计数给出

\[
\boxed{
\alpha_{\rm path}
=\frac{P[s-(1-P)]}{(1-P)^2}.
}
\]

一段路径的值为零；没有为不存在的内部顶点制造交叠。由 \(1-P\le s\le-\log P\)，

\[
0\le\alpha_{\rm path}\le
\alpha_\infty(q)
=\frac{q^2[-2\log q-1+q^2]}{(1-q^2)^2}
\le\frac q{1+q}<\frac12.
\]

因此

\[
\boxed{\alpha_{\rm path}/q\le1.}
\]

固定 \(q\) 并取等段 \(t_j=q^{1/L}\)，上式的 \(\alpha_\infty(q)\) 被有限细分序列逼近。在固定有限粗图上，把 SOR10 的每个路径系数换成这一极限，即得到交叠的精确标量极限。这只是固定粗源律下的有限求和极限。

路径的比较常数可改进为

\[
a_0=\frac{-\log(q_0^2)}{1-q_0^2},\qquad
\boxed{
I_{\rm sub}\le\delta+a_0(I_H-\delta).
}
\]

若粗图已有 \(I_H\le C\delta\)，则细分后常数为 \(1+a_0(C-1)\)。这一公式适用于任意粗环边，不限于桥。旧 VR/CY 在森林、单环类上的统一常数仍按原归属保留；本批没有重复宣称那些常数为新结果。

## 6. 一个真正同源的条件构造，尚无满足前提的网络

假如存在有限二端口网络族满足

\[
\alpha_{B_k}/q_{B_k}\longrightarrow\infty,
\]

则必有弱传输 \(q_{B_k}\to0\)。SOR20–SOR24 给出把这个前提变成真正同源 CO1 失败的具体构造。

对 \(0<q\le1/8\)，取

\[
m=\lfloor(4q)^{-1}\rfloor+1,\qquad
H_m=K_m,\qquad J=\operatorname{arctanh}q,\qquad w_i=1.
\]

高温简单路径和给 \(F_i\le4/3\)、\(m\le V\le4m/3\)。再用旧 \(\delta\le I\)、重叠 union bound 和精确占据恒等式，可得

\[
0<\delta_{H_m}\le\frac{(4/3)^4}{m}
\le\frac{1024}{81}q.
\]

真实单点分量活动给出

\[
Q_{H_m,w}(K=\{i\})
=\frac{Z_{H_m\setminus\{i\}}^2}{VZ_{H_m}^2}
\ge\frac{3}{4m}\operatorname{sech}^2(1/3).
\]

用待定网络 \(B\) 的独立拷贝替换每条完整图边，保留全部粗顶点源一、所有内部源零。两个不同 singleton 投影只有一条跨边；在原同源 law 下对它们的 \(m(m-1)\) 个有序选择求和，得到

\[
I_{\widetilde H_m,w}
\ge\frac9{32}\operatorname{sech}^4(1/3)\alpha_B,
\qquad \delta_{\widetilde H_m,w}=\delta_{H_m,w}.
\]

因此

\[
\boxed{
\frac{I_{\widetilde H_m,w}}{\delta_{\widetilde H_m,w}}
\ge\frac{729}{32768}\operatorname{sech}^4(1/3)
\frac{\alpha_B}{q}.
}
\]

所有 pair 扇区都保留；singleton 仅是用于下界的合法事件，不是重新定义的源律。原方差下还满足 \(\max_xw_x/\sqrt V\le m^{-1/2}\to0\)。所以若局部前提实现，它会造成真正同源的发散比，连同 \(K_4=2\delta\) 的系数一起否定普适有限图 CO1。

**本批没有找到这样的网络族，也没有证明它不存在。** 路径及其单端口无源装饰不能满足该前提。构造使用增长度数、变化耦合和无源内部顶点，即使将来前提实现，也不会直接否定原固定 \(\beta_c\) 三维格子命题。

## 7. 割点处的 raw 余项相加，以及不能省去的根项

令有限图 \(H_i\) 只交于一个顶点 \(v\)，各分支内部可以任意多环。原非负源拆为 \(w_i\)，公共点的原权重只分配一次。记

\[
F_i=E_{H_i}(\sigma_vM_{w_i}),\qquad
F=\sum_iF_i,\qquad
\widetilde w_i=w_i+(F-F_i)\delta_v.
\]

精确投影先把外分支原源转成 \(v\) 上的有效源，包含双内部标记、跨侧标记和双外侧标记三类。它们的 raw 权分别产生原源项、两种次序的有效交叉项和 \((F-F_i)^2\) 的有效对角项。SOR30 随后给出

\[
\boxed{
\begin{aligned}
\mathscr H_H&=\sum_i\mathscr H_i(\widetilde w_i)-(m-1)F^4,\\
D_H&=\sum_iD_i(\widetilde w_i)-(m-1)F^4,\\
\mathscr R_H&=\sum_i\mathscr R_i(\widetilde w_i).
\end{aligned}
}
\]

两份完整分量若同时在两个分支相交，就都含割点；这支付 overlap 的 \((m-1)F^4\) 减项。第四累积量的重复标记代数给出相同减项，故 raw 余项相加。源在公共点的不同合法分配不改变最终有效源。

任意单端口无源附着因此保留 \(V,D,I\) 及原分量在保留图上的投影律：它可以延伸各自的分量，但在附着内部交叠已经强迫两份分量在唯一割点相交。这个结论也适用于分别固定两端根的双真空实验，故路径的单端口无源装饰保留 \(q,\alpha\)。有效源为零时使用 raw-zero 约定，不定义归一化分量律。

然而，若每个有源有效分支只给 \(I_i\le C\delta_i\)，直接后果仍是

\[
I_H\le C\delta_H+(C-1)(m-1)\frac{F^4}{V_H^2}.
\]

不能删去最后一项。希望用 \(D_i-F_i(v)^4\) 支付各分支余项的自然强化在单边上已经失败：对根 \(v\)、另一端 \(u\)、传输 \(t\in(0,1)\) 和源 \(\alpha\delta_v+\beta\delta_u\)，

\[
\mathscr R=2t^2(1-t^2)\alpha^2\beta^2,
\qquad
D-F_v^4=4t(1-t^2)\alpha\beta^3+(1-t^4)\beta^4.
\]

固定 \(t,\beta>0\) 而 \(\alpha/\beta\to\infty\)，其比发散。失败的是这个根余量强化，原单边同源比较仍满足已证明的森林界。

## 8. 新旧边界与原题尚未支付的内容

| 结果 | 本批的准确状态 | 不能据此声称 |
| --- | --- | --- |
| CO/VR 原余项 \(I-\delta\) | 用同一 \(\mu,r\) 衡量网络替换的增量 | 任意图已有普适反向界 |
| 任意二端口无源网络 | 自旋边缘律、原分量投影及交叠增量精确 | 可以删去原正源的内部权重 |
| 传输 \(q_e\ge q_0>0\) | 传递已付的粗图比较，常数显式 | 任意弱传输网络均有同一常数 |
| 路径细分 | 显式 \(\alpha\)、标量极限和较强常数；\(\alpha/q\le1\) | 旧固定标记长路径放大已经成为同源反例 |
| \(\alpha/q\) 发散假设 | 转成保持全部源扇区的完整图反例机制 | 已存在满足假设的网络 |
| 割点拼接 | raw \(\mathscr R\) 精确相加，单端口无源附着不变 | 有源拼接无代价地保留反向常数 |

当前路线选择的完整 Gaussian 是一个非负 Schwartz 探针，在每个原晶格点有正权；原模型使用固定 \(\beta_c\) 和完整最近邻几何。因此无源内部的替换假设不能自动应用于这个原探针，没有已付的源删除与返回完整源步骤。Gaussian 只是路线的固定探针，原题仍要求**全部实 Schwartz 混合矩**。

所有新结果都是有限图命题。SOR18 只对固定有限粗图作辅助细分极限；SOR24 只给一个尚缺前提的有限图反例机制。没有交换原外盒极限与源尺度，没有构造原题的无限双 current 非局部极限，也没有从几何标量推出场的完整收敛。

原题仍缺：原临界自由态的不消失非高斯幅度；固定 \(c>0\)、\(\Delta_\sigma\in(1/2,1)\) 的纯幂归一化；全部实网格、无子列的唯一场极限及全部实 Schwartz 混合矩；同一场的完整 scalar OS 与聚类；离对角光滑核及包含 SCT 在内的全部有限像 Möbius 协变。新稿没有证明或否定这些联合要求。

## 9. 形成、全文审查、作者接收与实际读深

原作者为 `/root/repeated_sector_bounds`。Lacia `/root` 指定方向并接收进展；作者冻结记录明确根没有提供新二端口、路径、完整图条件构造或割点推导的步骤。指定审者 `/root/overlap_subdivision_review` 在精确冻结前未打开新稿或参与形成，收到完整身份后全文重建 SOR1–SOR33，给出非作者、非盲审 PASS。

实际作者随后全文读取审票第 1–13 节并作出接收，明确接受两个采用解释：Gaussian 是路线探针而不缩减 all-Schwartz 目标；有效单点源的 normalized overlap-one 用于 \(F>0\)，\(F=0\) 使用已有 raw-zero 约定。数学正文无需修改。主稿保留冻结时的“待审”历史状态句，实际状态由独审和接收文件记录，不回写形成历史。

| 正式对象 | Bytes / LF | Git blob |
| --- | --- | --- |
| `work/same-source-overlap-revisit.md` | 33,577 / 528 | `79851db16751bad231740225e0c1405f0baaf86b` |
| `work/same-source-overlap-revisit-review.md` | 28,793 / 307 | `7682b7200faa8dae713b7f199523344eee3ad9b6` |
| `work/same-source-overlap-revisit-acceptance.md` | 3,647 / 29 | `77f340b75f73d9eff8bcec983af39f5ed3fce64a` |

来源读深分列如下，不把别人的来源记录换成自己的全文核读：

- 作者在冻结稿中记录：CO、DG、VR、CY 正文及其所列完整审查均已全文读取；没有从公共搜索采用新定理。
- 指定审者实际全文读完 CO、VR、CY 及对应三份完整审查；DG 实际采用阅读为 DG1–DG14 所需接口及其证明，不声称全文重审 DG 或它的完整审票。全部旧外部祖先也没有重新全文核读。
- 当前包装者就是该指定审者：已全文审查冻结 SOR，形成其独审票，并在作者接收冻结后全文读取接收稿、核对身份。此次包装核读不增加独审票数。第二十一批报告草稿只用于上下文与报告结构，不被当作新数学证明来源。
- Lacia `/root` 的采用阅读与发布工作另列，不替代指定独审，也不代替实际作者接收。`two-port-overlap-bound-attempt.md` 已另行冻结送审，未进入此 SOR PASS、作者接收或本批采用；本批不采用其未完成审查的结论。

本批没有运行数学程序、current 枚举、模拟、浮点扫描、符号 checker 或旧数学 checker。审查为一般参数下的解析重建；字节、哈希、文本和预定链接检查是管理核验，不计数学测试。原题、规则、前驱文件和其他 unit 保持只读；正式发布由 root 在完整读取后另行完成。
