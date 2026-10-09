# DP 接续：次数压缩后的完整平面商预算

Ising 3.3.3；2026-10-09 UTC。原始三维临界 Ising 非高斯共形标度极限目标仍 OPEN。

本批逐字采用 [DP 完整主稿](../work/degree-sensitive-complete-plane-budget.md)及[完整非作者审稿](../work/review-degree-sensitive-complete-plane-budget.md)。作者 transport_review；审稿人 new_unit_intake；DP1–18 的结论为 PASS、零必改。Root 已完整读取主稿 207 LF 与审稿 149 LF，合计 356 LF；此接收不另增独立审稿票。两冻结包共 37 件，原正文、来源账本及身份全部保留。

## 1. 适用对象与本批真正增加的界

对象仍是原全 Gaussian 源、原归一化 V 与实际弱/强观测的完整物理商。有限个有序平面的高度任意，可以重复且无须统一有界；所需高度元数据独立性不变。空间极限只取既有 SQ 的 R=floor(n/16) 选定列表。没有把该列表扩大为全实尺度，也没有断言任意假设 Gaussianizing 子列与 SQ 相交。

本批组合已发表 QNC 的次数压缩与 PB 的全高度平面 bubble 估计。旧 PB/BQ 的预算将无源分子的次数小因子丢弃后再支付商；DP 在完整商内保留该因子。因此变化出现在实际源信息上界的前因子，以及上界趋零的临界预算，不是对旧符号的重命名。

设
\[
L_R=\lambda_R/R^{3/2},\qquad \ell_R=\log(2+L_R),\qquad
\mathfrak b_R=R\ell_R/L_R^2,
\]
\[
S_2=\sum_j\alpha_j^2,\qquad
q_R=S_2/(\sqrt R L_R),\qquad
x_R=\mathfrak b_Rq_R^2=S_2^2\ell_R/L_R^4,\qquad
\varsigma_R=L_R/R^{3/2}.
\]
这些量不额外假定幂律：SQ 仅给 \(1\lesssim L_R\lesssim\sqrt R\)、\(\log R\lesssim\mathfrak b_R\lesssim R\)。

存在与平面个数、重复高度和具体位置无关的固定 \(q_0,A_0,A_1>0\)。在实际独立观测及 \(q_R\le q_0\) 条件下，QNC 的算子余量保持 \(r\le1/2\)，并且
\[
\boxed{\quad
\mathcal J_o\le U_o=A_1\varsigma_Rq_R e^{A_0x_R}
       =A_1\frac{S_2}{R^2}e^{A_0x_R},\qquad
\mathcal J_e\le U_e=q_RU_o.
\quad}
\]
逆归一化矩另有 \(\exp(A_0x_R)\) 上界。该指数可以增长；此处没有要求 H 趋零，也没有删除物理商的分母。

## 2. 新的可容许预算边界

令
\[
\mathfrak D_R=\mathfrak b_R/\varsigma_R^2
  =R^4\ell_R/L_R^4.
\]
SQ 给 \(cR^2\log R\le\mathfrak D_R\le CR^4\)，所以 \(\log\mathfrak D_R\asymp\log R\)。对 \(x_R>0\)，上述奇商上界精确满足
\[
U_o^2=A_1^2\,\frac{x_R}{\mathfrak D_R}e^{2A_0x_R}.
\]
因此，在单独保留 \(q_R\le q_0\) 的前提下，所展示的上界趋零当且仅当
\[
2A_0x_R+\log x_R-\log\mathfrak D_R\longrightarrow-\infty.
\]
\(x_R=0\) 单独按零费用处理。这个等价关系描述已证上界；其失败不是实际 Ising 信息量不趋零的反例。

一个统一的严格预算是
\[
x_R=o(\log R)
\quad\Longleftrightarrow\quad
S_2=o\!\left(L_R^2\sqrt{\frac{\log R}{\ell_R}}\right).
\]
它自身使 \(q_R\to0\)，因而满足算子余量门槛；所得 \(\mathcal J_o,\mathcal J_e\le R^{-1+o(1)}\)。对更小的预算，原 QNC 直接界可能更精确，继续保留。

固定斜率版本须同时满足
\[
x_R\le\min\{q_0^2\mathfrak b_R,\theta\log\mathfrak D_R\},
\qquad 0<\theta<1/(2A_0).
\]
令 \(\eta=A_0\theta<1/2\)，则
\[
\mathcal J_o\le C\sqrt{\log\mathfrak D_R}\,
             \mathfrak D_R^{-1/2+\eta},\qquad
\mathcal J_e\le C\frac{\log\mathfrak D_R}{\sqrt{\mathfrak b_R}}\,
             \mathfrak D_R^{-1/2+\eta}.
\]
商误差趋零与逆矩可以增长同时成立，不应混为同一要求。

临界对数端点是
\[
x_R\le\min\!\left\{q_0^2\mathfrak b_R,
\frac{\log\mathfrak D_R-\log\log\mathfrak D_R-\omega_R}{2A_0}\right\},
\quad \omega_R\to\infty,
\]
第二项须非负。此时 \(U_o\le A_1(2A_0)^{-1/2}e^{-\omega_R/2}\)。固定有限余量只给相应上界的非零极限；仍不是模型反例。

## 3. 仅作条件示例的尺度比较

下表各行的 L 行为是假设示例，未被证明为原三维 Ising 的实际渐近。

| 假定的 L 行为 | DP 严格可容许 S2 预算 | 范围说明 |
|---|---|---|
| \(L_R\asymp1\) | \(S_2=o(\sqrt{\log R})\) | 最弱 SQ 端点 |
| \(L_R\asymp R^\gamma,\ 0<\gamma<1/2\) | \(S_2=o(L_R^2)\) | \(\ell_R\asymp\log R\) |
| \(L_R\asymp\sqrt R\) | \(S_2=o(R)\) | 上端示例 |

在最后一行，还可取足够小的固定 \(\epsilon>0\) 并允许 \(S_2\le\epsilon R\)。选择 \(\epsilon\) 必须同时支付 \(q_R\le q_0\) 与指数条件 \(A_0C\epsilon^2<1\)，此时 \(\mathcal J_o,\mathcal J_e\le C_\epsilon R^{-1+A_0C\epsilon^2}\to0\)。

旧 BQ 在同一上端示例的严格预算为 \(o(R\sqrt{\log\log R/\log R})\)，确实更窄。例如 \(S_2=R/(\log R)^{1/4}\) 满足 DP 的 \(R^{-1+o(1)}\) 控制，而旧展示上界可以发散。DP 的 \(A_0\) 与 BQ 的 \(C_0\) 不作同值比较；差别来自完整商内保留的小因子。

## 4. 可转出的信息结论与未付对象

沿用 BQ 中相同的自然参考和实际源标签，混合源相对参考的 TV 至多 \(\frac12\sqrt{\mathcal J_e}\)，单个正负源相对参考的 TV 至多 \(\frac12(\sqrt{\mathcal J_o}+\sqrt{\mathcal J_e})\)，正负源间 TV 至多 \(\sqrt{\mathcal J_o}\)。相应指定二元源标签的互信息至多 \(2(\mathcal J_o+\mathcal J_e)\)。这些标签不自动等于物理 \(\operatorname{sign}X\)。

本批没有给原始 raw even Hessian 的新估计，没有把线性分子改善等同于 WA0，也没有去除所有观测权重、产生尺度一致正 \(\delta\) 下界、固定纯幂归一化、全实网格唯一性或 Möbius/SCT 协变。空间 SQ 与通道强度的适用范围在每条结论中分别保留。

## 5. 来源、并发与实际提交凭证

[来源审计](../input/degree-sensitive-plane-budget-source-audit.md)、[来源包](../input/degree-sensitive-plane-budget/README.md)及[精确清单](../input/degree-sensitive-plane-budget-source-manifest.json)记录全部对象。作者与审稿的六个完整数学来源各为 1315 LF；双方自己的阅读范围分别保存，不转成 root 或彼此的新审稿票。Root 此批只完整接收 DP 的 356 LF。

DP 初始准备父为 6fb14be0eb785d12b05c69701c805ce665f4586e，真实 tree 为 c5ca13a8d06047dcd28716319875cf1e57570513。该快照已有同 unit 的 batch102；新导航在此三份现行正文上纯插入。这里只记录其真实存在，未凭标题或元数据采用 PAT 定理。当前原始问题仍 OPEN，未知的其他 backend 不视为已经停止。

[CP/KR/CO 实际回执](../input/degree-sensitive-plane-budget/core-occupation-publication-receipt.json)来自已经成功的 62d70aea57c884fc1c75d1f38e4e10667e3b408e：209 个完整正文回读精确，206 新路径与三份导航，7499 个未声明旧叶保持相同 mode/type/SHA，零其他 unit 改动。DP 自己的成功凭证只能在实际条件提交及完整回读之后生成，本文不预报成功。
