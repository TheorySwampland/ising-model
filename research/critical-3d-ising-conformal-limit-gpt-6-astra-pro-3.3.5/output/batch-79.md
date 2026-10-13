# 第七十九批：零观察率链细分保留原 current 与原 Gram

**Unit：Ising 3.3.5。日期：2026-10-13 UTC。原问题：OPEN。**

本批采用已完成完整新非作者审查并由 root 实际接收的 ZS79。
数学共同作者为 `/root/batch59_adoption_resume` 与 `/root`，作者独立票均0。
`/root/resume_cdf_reception` 对全部§§1–6及未编号有限声明完成1张新非作者非盲票，
数学、来源和范围必修均0；其 BSR/DTH 等旧作者与相关审者关系已经披露。
实际接收人仅 root；本次发表采用新增0数学票，旧票转移0。

本批的有限结论是：将一个简单 core 的边替换为内部顶点互不相交的链，
若所有插入顶点的观察率恰为0，则原完整源、source-plus-vacuum current
组件律、每个实际固定删除矩阵标签与一次 Gram 律都能精确投影回 core。
内部源权可以全部严格为正；消去的是零率纯噪声观察坐标，不是这些源。

## 1. 非负源转移与正确的删点分区函数

所有图有限、耦合有限非负，完整源 X=Σw_xσ_x，w_x≥0。
原适配仍为 q_xF_x≤w_x。对替换边 uv 的链设 p_e=tanh J_e，
有效边满足 tanh J'_{uv}=∏_{e:u→v}p_e，仍有限非负。
场只作用在保留的 core 顶点时，链内部自旋精确求和给原 core 自旋边缘。

内部点 x 的两段乘积记 A、B，则

\[
E[\sigma_x\mid\sigma_{V_0}]
=\frac{A(1-B^2)}{1-A^2B^2}\sigma_u
+\frac{B(1-A^2)}{1-A^2B^2}\sigma_v.
\]

两系数非负且与 core 场无关，因此完整条件源为 X'=Σw'_vσ_v，w'_v≥w_v。
每个保留根有 F'_k=F_k，原率 q'_v=q_v，故 q'F'≤w'。
零边耦合也包含在公式中；没有删除内部源端点的贡献。

对根在 core 的原完整组件 C，设 D=C∩V₀。组件连通性保证：
两端都不在 D 的链完全不被 C 碰到；遇到 D 的链在删 C 后只留下
单端悬接的零场链段或零场孤段。它们的常数在归一化分区函数中消去，
故 ζ_{V\C}(h)=ζ'_{V₀\D}(h)、R_C(h)=R'_D(h)，D 为含根的连通 core 集。
观察坐标上的 B_C⁰=B_D'⁰，内部行因 q=0 恒为0。
静态自旋场 h 与观察坐标 z 的关系始终是 h_i=√q_i z_i。

## 2. 原 current 推前的识别，不以自旋边缘代替

ν_k 表示原 Q_k(C) 在 C↦D 下的推前，Q'_k 是保留全部转移源的
reduced 原 source-plus-vacuum current 律。已接受的原协方差恒等式给

\[
F_k\sum_D\nu_k(D)R'_D(h)^2
=\operatorname{Cov}_h(X,\sigma_k)
=\operatorname{Cov}'_h(X',\sigma_k)
=F_k\sum_DQ'_k(D)R'_D(h)^2.
\]

F_k>0 时，乘归一化分母后用所有实 core 场识别有限系数。
ζ'_S(h)² 是 x_v=e^{h_v} 的 Laurent 多项式；任一非零线性关系中
选包含极大的 S，单项式 ∏_{v∈S}x_v² 的正系数只能来自包含 S 的项，
从而不能消去。这证明所有 ζ'_S² 线性无关，故 ν_k=Q'_k 精确成立。
静态识别本身不依赖 q，也不改变原物理观察实验。
F_k=0 使用原 raw 零通道，不人为归一化。

识别的是完整顶点组件律，并未声称逐条边整数 current 配置一一相同。
正偶 current 占据、重复物理源端点和完整源混合均保留。

## 3. 固定标签、一次 Gram 与整个原输出过程

对原有序标签 ℓ=(k,i,j)，Ξ_ℓ(h)=2f_k E_Qk[B_C⁰(i,j)R_C(h)²]
精确等于 reduced 的 Ξ'_ℓ(h)。f、初始标记阵 P、T₀=||P||²_HS 与
g(C,Ĉ)=〈B_C⁰,B_Ĉ⁰〉_HS 也相同，因而 T₀>0 时原 Π₀ 精确推前为 Π'₀。
所有重合标签保留；无活跃根用 raw 零量，不构造归一化 Gram 记录。

内部原观察为独立纯 Brownian 噪声，core 的完整路径边缘就是 reduced
原输出 O_t=t√q'σ+B_t。M_C=Σ_{v∈D}q_v=M'_D，R、d 与 Δ 都是
同一 core 输出的相同函数。因此任意有限 0≤v≤t，原量逐时满足

\[
\overline U(t)=\overline U'(t),\qquad
E_{\Pi_0}E[K_t(\|\Delta_C(O_v)\|_{HS}^2+
\|\Delta_{\widehat C}(O_v)\|_{HS}^2)]=\mathcal H'(t,v).
\]

v<t 时仍保留未来权 K_t；这些是原费用的恒等式，不是移动费用的上界。
只积分掉原有的 q=0 纯噪声坐标，没有新造 posterior 或观察依赖源。

## 4. 较长环上的已付范围与严格边界

旧 TG/FC 已接受的 edge/triangle/chordless-C4 单顶点拼接 core 比较可精确转移。
特别是长度至少5的任意简单环，只要正观察率顶点至多4个，保留包含这些
顶点的3或4个 core 点后，reduced core 为三角形或无弦四环。
故每个实际固定 B 标签满足 Ξ_ℓ(h)≤Ξ_ℓ(0)，原点态 Gram 比较也转移，
从而该受限图类所有有限 t 满足 Ubar(t)≤1。
对 f_k>0，零点 Hessian
∇²_zΞ_ℓ(0)=−4f_k E_Qk[B_C⁰(i,j)B_C⁰]
给该标记平均矩阵半正定；不声称每个 B_C⁰ 本身半正定。

这是旧 core 比较的零率链细分扩展，不重计旧三角形/四环证明或审票。
插入观察率必须恰为0，内部源仍可全部严格正。一般至少5个正率顶点的环、
原问题的严格正 Gaussian 空间率及统一正率邻域均未覆盖。
有限模型连续性不能给统一全场正率窗口；移动 HS、高阶生产、无限体积极限
及三维非高斯共形全标度极限仍OPEN。

## 5. 实际七件、来源与发表范围

七件原包按原字节复制，总计 67528 B / 519 LF：

| 原包文件 | B | LF |
|---|---:|---:|
| [original-current-zero-rate-series-subdivision.md](../work/original-current-zero-rate-series-subdivision.md) | 12532 | 164 |
| [original-current-zero-rate-series-subdivision-source.json](../work/original-current-zero-rate-series-subdivision-source.json) | 8878 | 22 |
| [original-current-zero-rate-series-subdivision-author-freeze.json](../work/original-current-zero-rate-series-subdivision-author-freeze.json) | 1510 | 19 |
| [review-original-current-zero-rate-series-subdivision.md](../work/review-original-current-zero-rate-series-subdivision.md) | 12497 | 203 |
| [review-original-current-zero-rate-series-subdivision-evidence.json](../work/review-original-current-zero-rate-series-subdivision-evidence.json) | 13457 | 21 |
| [original-current-zero-rate-series-subdivision-author-acceptance.md](../work/original-current-zero-rate-series-subdivision-author-acceptance.md) | 4149 | 71 |
| [original-current-zero-rate-series-subdivision-author-acceptance-evidence.json](../work/original-current-zero-rate-series-subdivision-author-acceptance-evidence.json) | 14505 | 19 |

root 在07:41:23.786530 UTC保存真实作者门后实际全文读回。
本整理者实际FULL接收正文71及接受EV19长行：4caf71；作者门119和审者门142：fb20ed；
完整新审203及审查EV21长行：b16ee5。本次读取不增加作者独立票。
[本批来源](../input/batch79-source.json)保留九直接对象、三原JSON节点与精确发表映射，
嵌入三真实外门供核实；原 scratch 地址和历史 pending 逐字保留，不假称旧href自动有效。
原来源中的两条 BSR route 复用 FC path-note 仅是非操作注释，真实字段和路径均一致。
历史工作稿及 working-to-candidate 差异仅作已绑定形成来源，不声称它们另外发表；
最终 canonical 正文与新审完整包含本批采用证明。
直接数学前提为 [BSR](../work/original-gram-bridge-score-reduction.md) 保留的原有限
协方差/current 表示和 [FC](../work/four-cycle-current-domination.md) 的完整源及固定B比较；
旧 TG 闭包由已接受 FC 采用，不重新计票或重审巨大祖先。

[第78批真实回执](../input/batch78-publication-receipt.json)确认
970bc1c57b855e9285662b861ce295ec32c7dd1d，14件449864 B固定 raw于07:26:50 UTC全等。
本批严格14路径=七件原包+前批回执+report/source/[0票采用](../work/review-batch-79.md)+3导航，
即11新文件及ENTRY.md、README.md、input/README.md三既有导航修改。
1214 blobs/19目录/1233项变为1225 blobs/19目录/1244项，1211旧非导航继承。
其他unit及并发main更新由 root 在实际非force发表时核对保留；本地准备不预签79 CAS/raw。
原三维全题仍OPEN，完整题面见 [problem](../input/problem.md)。
