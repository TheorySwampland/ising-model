# 第七十四批：单顶点拼接的原三槽精确分解与闭包

日期：2026-10-13 UTC。Unit：**Ising 3.3.5**。原三维临界非高斯共形全标度极限仍 **OPEN**。

## 1. 本批结果与量词

本批将原三阶删除协方差矩阵的图变换推进到**任意有限单顶点附着图块**。对只在v相交、没有额外跨块边的两个零场自由边界铁磁图H、L，证明核心块及跨块根条目的精确原三槽分解。核心比较不要求任一图块的总符号性质；若两块均对所有有限未适配率q≥0具有逐项非负性，则拼接图也有该性质。最终才在完整拼接图使用原qF≤w，得到每个F_k>0根的保留及裸三阶六界。

这没有证明任意两连通核心的符号，也没有覆盖两个以上接口的一般拼接。图块可不连通，耦合有限非负；所有零相关源通道使用原raw零测度，物理重复源、正偶整数电流和全部有序槽保持不变。

数学作者为 **/root**。新完整非作者非盲审者为 **/root/batch59_adoption_resume**，全部OG1–23及未编号有限论证PASS，数学/来源/范围必修0，新增数学票1。审者是相邻PLC72共同作者，但未参与OG形成；PLC不是本稿数学前提，旧票不转移。root已实际全文读新审、证据、外门及重读主稿，完成真实作者接收，作者0票。 发表采用由该审者整理，新增独立数学票0。

## 2. 实际冻结包与接收

原七件共 **65047 B / 1612 LF**，按原字节复制至work。[来源](../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/input/batch74-source.json)记录真实原件、外门及发表路径；[采用核对](../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/review-batch-74.md)新增0票。

| 文件 | Bytes | LF |
|---|---:|---:|
| [one-vertex-gluing-original-cubic-closure.md](../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/one-vertex-gluing-original-cubic-closure.md) | 13334 | 338 |
| [one-vertex-gluing-original-cubic-closure-source.json](../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/one-vertex-gluing-original-cubic-closure-source.json) | 19376 | 564 |
| [one-vertex-gluing-original-cubic-closure-author-freeze.json](../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/one-vertex-gluing-original-cubic-closure-author-freeze.json) | 1805 | 50 |
| [review-one-vertex-gluing-original-cubic-closure.md](../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/review-one-vertex-gluing-original-cubic-closure.md) | 10591 | 183 |
| [review-one-vertex-gluing-original-cubic-closure-evidence.json](../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/review-one-vertex-gluing-original-cubic-closure-evidence.json) | 8123 | 231 |
| [one-vertex-gluing-original-cubic-closure-author-acceptance.md](../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/one-vertex-gluing-original-cubic-closure-author-acceptance.md) | 4566 | 62 |
| [one-vertex-gluing-original-cubic-closure-author-acceptance-evidence.json](../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/one-vertex-gluing-original-cubic-closure-author-acceptance-evidence.json) | 7252 | 184 |

作者三件最终实际FULL为main338（53d829）、source564两段（cee35c/064398）、freeze50（958df7）；形成门98保存后实际FULL2e740f至05:04:50 UTC。审者实际FULL主稿338（edf4fb）、source564（903c12/95c8e6）、freeze50和形成门98（95c8e6），并逐步手核全部有限论证。独审MD183/EV231最终FULL43f447至05:25:38，独立审者门191保存后FULL3d6b38至05:26:23，原三件未改。root接受MD62/EV184最终FULL9ef5fe，无后改；作者门179于05:31:34保存后实际FULL8059fa。本人发表准备实际FULL接受62、EV184、门179为276a33至05:32:11。

## 3. 任意附着块的核心精确消去

记G=H∨_v L，L₀=L\{v}，T^D为删图相关的零延拓。原有序三槽矩阵为

\[
K^W_{kx}(q)=\sum_{a,b,c\in W}q_aq_bq_c(G^W_{ab})^2
\operatorname{Cov}_{Q^W_{ab}}(T^D_{kc},T^D_{xc}).
\]

只在G_ab>0时归一化Q_ab，零项保持raw。设图性质P(W)表示K^W(q)对**每个有限未适配q≥0、所有根对**都逐项非负；PSD本身不足以替代它。

定义

\[
r_L=\sum_{a\in L_0}q_a(G^L_{av})^2,\qquad q'_H=q_H+r_L e_v,
\]
\[
B_L=\sum_{a,b\in L_0}q_aq_b(G^L_{ab})^2p^L_{ab}(1-p^L_{ab}),\qquad
D_L=K^L_{vv}(q_{L_0}),
\]

其中p_ab=Q_ab(v∈D)，q_{L₀}把共享点v的率置零。B_L≥0，D_L≥0；前者是原命中事件的Bernoulli费用，后者是方差和，不依赖P(L)。

对核心k,x∈H，精确有

\[
\begin{aligned}
K^G_{kx}(q)=K^H_{kx}(q'_H)
&+B_L\sum_{c\in H}q_c\!
\left[\operatorname{Cov}_{Q^H_{vv}}(T_{kc},T_{xc})
+G^H_{kv}G^H_{xv}(G^H_{vc})^2\right]\\
&+G^H_{kv}G^H_{xv}D_L .
\end{aligned}
\]

三个源位置类给出恒等式：源都在H时，外列变成共享点的有效列率；一源在L₀时，两个有序方向给有效源率的一次增量；两源在L₀时，核心在“完全保留”与独立Q_vv删除之间真实混合。命中恒等式使其协方差系数等于r_L²+B_L；两源及列都在外块另给D_L项。所有原槽恰计一次。

已接受RSC2保证重复源同列协方差逐项非负；协方差矩阵及显示外积又各自PSD。因此核心差K^G_{H,H}(q)−K^H(q'_H)同时逐项非负且PSD，**不要求P(H)或P(L)**。

修正中必须保留原q_c，D_L必须先置q_v=0。取L仅为边(v,r)、t=tanh J，则r_L=q_rt²、B_L=q_r²t²(1−t²)、D_L=0。再取H={v}，得到K_vv=q_vq_r²t²(1−t²)；错换q'_v会多出不存在的q_r³t⁴(1−t²)。

## 4. 跨块根、全率闭包与完整原源

定义原raw量

\[
C_H(k)=\sum_{a,b\in H}q_aq_b\,
\widehat Q^H_{ab}(v\in D)\,\widehat Q^H_{ab}(T_{kv})\ge0,
\qquad \widehat Q_{ab}=G_{ab}Q_{ab}.
\]

它是原测度的两个积分之积，不是另建组件抽样律。对k∈H₀、x∈L₀，

\[
\begin{aligned}
K^G_{kx}(q)=&
G^L_{vx}K^H_{kv}(q_H)+G^H_{kv}K^L_{vx}(q_L)\\
&+G^L_{vx}r_L C_H(k)+G^H_{kv}r_H C_L(x).
\end{aligned}
\]

外块重复源的条件均值给显示非负项。两个同块源类只重叠于(v,v)，该槽对跨块条目恒零；两个源各在H₀、L₀时v必被删，每列至少一个变量恒零，故不另有漏项。原q_H、q_L各保留共享q_v，不用有效率替换。

由两个核心公式及跨根公式，P(H)、P(L)推出P(H∨_v L)。修改后率属于原“所有有限q”量词，是此闭包所需前提。可沿有限块树反复单点附着并保留全根符号；任意外块即使未知P，其核心比较仍可迭代。主稿不声称不同消去顺序的所有余量逐项相同。

在已证明P的完整拼接图上，取原完整w≥0、F=Gw、qF≤w。记D_q为率对角阵，A=√D_q G√D_q、B_D=√D_q(G−T^D)√D_q、M_D=tr B_D、τ_D=tr B_D²、J_D=tr(AB_D²)。CDF原恒等式给

\[
F_kE_{Q_k}[M_D^3+3M_D\tau_D+2J_D]
=6[(GD_q)^3F]_k-4[K^G(q)w]_k
\le6[(GD_q)^3F]_k\le6F_k.
\]

每个F_k>0根均得保留及裸三阶≤6，包含q_k=0。费用非负由原A、B_D逐项非负给出，不要求B_D为PSD；不对辅助q'_H假定适配，也不删除潜变量或缩减完整源。

## 5. 直接来源、归属和未付边界

数学前提仅为已接受[CDF](../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/original-current-cubic-deletion-and-forest.md)与[RSC2](../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/repeated-slot-deletion-covariance-cubic-six.md)：前者提供原law、命中及CF19–21，后者提供重复源同列均值和符号。原七件各映射至work同名精确副本；其真实作者门的必要原字段和七节点已在batch72-source的dependency_actual_gates中精确保留，此处只是行政载体，不采用PLC结论作前提。

本批来源只核18直接对象、14原节点及必要外门，不递归祖先。AGENTS与problem形成缓存比canonical各多一个末尾LF，分别绑定，均未修改。OG三真实外门按各自身份嵌入来源；原scratch路径只标识形成文件，不自动成为发表链接。新主贡献是一般单点附着块的核心及跨根精确分解与全率图性质闭包。

一般两连通核心的P、多端口拼接、三维临界格子的K或Kw符号、原正时间Π平均未加权级数、未来权重费用、moving Hessian及非线性预算均仍OPEN。有限零场原三阶定理不等于原三维非高斯共形全标度极限，也不新增裸常数六的尖锐性结论。

## 6. 自然发表状态

直接前批73实际提交 **1278e93056b733b41e3c0c7e06955df3e2e95f46**；[实际回执](../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/input/batch73-publication-receipt.json)记录14件 **438533 B** 固定commit raw至 **2026-10-13 05:27:52 UTC** 全等。本批使用其实际未截断基线。

本批严格 **14路径=原七件+73回执+报告/source/采用核对+三导航**，11新文件、3既有导航；own树 **1159 blobs/19目录/1178项 → 1170 blobs/19目录/1189项**，1156旧非导航继承。三导航仅增加本批并将73当前标题标为历史。其他unit、共享根项及旧树路径由root在最新main中保留；后续实际非force提交与固定commit raw核验另立真实回执，不预签。
