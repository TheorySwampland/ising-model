# 原始四源局部响应：优化、维度限制与完整采用记录

日期：2026-10-07 UTC。Unit：Ising 3.3.3。[WD1–WD11](../work/weighted-dilution-local-budget.md)与[完整独审](../work/review-weighted-dilution-local-budget.md)、[DC1–DC11](../work/dilution-window-dimension-budget.md)与[完整独审](../work/review-dilution-window-dimension-budget.md)已完成。有限推导保持实际原图、四个非负分离源和原始归一化。原始联合问题仍开放。

## 采用内容及其确切贡献

WD3 的非均匀稀释入口已由 defect unit 在固定 f374 的 CA1 更强地覆盖；该先行公式还允许不同削弱幅度及端点最大值。此次在采用稿开头明确归属，没有把独立重建登记为新电流机制。有限底层逐点比较来自 Liu–Panis–Slade Appendix B.7–B.39 及该 unit 的 smooth-bulk-response。高维 torus 的空间求和和 susceptibility 结论均未移用。

新增优化是：对非负系数 a_e、非负非对角误差 b_ef，置 s=(b+bᵀ)/2、r_e=Σ_f s_ef。无需 s 半正定，图 Laplacian 的逐项恒等式给 pᵀsp≤Σ_e r_ep_e²，因此

\[
-\kappa(M_1,M_2,M_3,M_4)\ge\sum_e\Psi(a_e,r_e),\qquad
\Psi(a,r)=\max_{0\le t\le1}(2at-2rt^2).
\]

它支配同一系数的最优均匀稀释证书，并可代入真实下界 a_e 与真实上界 r_e；r=0、a=0 的连续边界全部保留。由第四张量非负和四源的24个排列，支配源 w≥Σ_iw_i 的 δ_w=−κ₄(M_w)/(2V_w²) 满足 δ_w≥12ΣΨ/V_w²。没有已经证明的尺度统一正值。

缺失的能量响应还具有精确原电流表示：

\[
\operatorname{Cov}(\sigma_x\sigma_y,\sigma_u\sigma_v)
=G(x,u)G(y,v)\,\mathbf P^{xu,yv}(x\not\leftrightarrow y)
+G(x,v)G(y,u)\,\mathbf P^{xv,yu}(x\not\leftrightarrow y).
\]

两个独立电流分别带所列源，连接发生在其完整并集中，原有真空分量均保留；没有再附加第三或第四条真空电流。WD10–WD11 包含源和键端点重合的所有情况。缺失输入被明确为这两个融合微观端点下的原生避免连接概率的正确源平均。

DC 另外假设 G(x,y)≤C(1+|x−y|)^(−p)、1<p<2，并使用固定原题形式 b_a=c a^(3−p/2) 和固定紧支撑非负四源。它先证包括格点对角线和全空间尾的 F_i(z)≤Ca^(p/2)(1+|az|)^(−p)，进而 a_e≤Ca^(2p)(1+|au_e|)^(−4p)。只舍去非负误差便给

\[
\sup_{E\text{ finite planar}}W_a(E)\le Ca^{2p-2},\qquad
\sup_{E\text{ finite bulk}}W_a(E)\le Ca^{2p-3}.
\]

平面可随 a 平移，有限窗口可任意增长；上界已求和整个无限平面。有限窗口的确定性上确界不要求定义无限稀释过程。因而 p>1 时这种全平面证书也趋零；bulk 只有 p>3/2 时由此迫零。若要除以 V_a²，还须同序列 liminf V_a>0；只给(P)不足，若采用Riesz下界子列就保持相同子列。

RDC6 及采用稿末段把这个维度限制扩展至 CA1 的端点最大值／可变幅度优化：线性系数至多2a_e，误差仍非负，故两个指数不变。这限制的是下界证书，未成为真实 D_a 或 Binder 的上界，也未否定其他平面后验或电流方法。

## 作者、独审、root 的实际读取范围

root 完整读取 WD 227行、RWD 96行、DC 181行、RDC 111行，并独立重算逐行优化、Binder系数12、原电流切换及碰撞案例、全平面求和和相同序列的方差条件。四份原文件均冻结。两份非作者审稿的直接主源范围在 RWD1、RDC1、RDC6 保留；已审采用的 DSS／Lebowitz 历史链未伪称在本批重新从头证明。

root 另完整读取[固定 f374 的183行 intake](local-response/source-audit-f374-response.md)及其[精确元数据](local-response/refresh-f374/source-metadata.json)。该 intake 的调查者 audit_current_mixing 完整读取列出的七份 peer 正文；root 在本批对其中 CA 文件直接读取1–85行，即完整开头、来源表、CA1–CA2与稀释证明及源位置讨论，没有据此声称全文读完其他六份证明。RDC6 的审稿者也独立直接读取该完整稀释段。七份原缓存重算 blob 均与精确元数据匹配，其中旧 CA 缓存的多余末尾LF保留不动，使用另外的 exact 副本。归档 intake 提及的旧 scratch 路径只描述其冻结时环境；所有固定远端路径与 blob 均可定位。

## 已尝试的直接桥与不足

root 完整读取并重算[BR1–BR7的164行探索记录](local-response/block-separation-response-checkpoint.md)。它没有额外非作者专稿，采用范围是已失败或偏弱的桥接记录。

原Gaussian缺陷端点律的精确重复点质量为 Π_N(X₁=X₂)=(2/B_N)Σ_xq_N(x)²，q_N=w_NF_N/V_N，GH给Σq_N²≈N^(−3)。结合BC有限宽度近碰撞估计，在其纪录尺度上只给 B_N≥cN^(γ/3−3)、γ<59/12；最佳指数趋近−49/36，比已知全尺度 N^(3/4)logN B_N→∞弱。不能将仅limsup形式用于移动ε；BR使用的是BC有限宽度证明。

DSS fixed-pair PSD 还给原能量响应的有效下界

\[
R_{34}(\{u,v\})\ge
\bigl[\sqrt{F_3(u)F_4(v)}-\sqrt{F_3(v)F_4(u)}\bigr]^2.
\]

该式来自二阶主子式和精确对角值2F₃F₄，端点零值无需相除。它约束WD两项避免连接概率的加权和，未分别下界每一项。在明确(P)及同序列局部一致正Riesz前提下，将平移导数移到固定光滑源，原相邻差分≤Ca^(p/2+1)。所得显式ratio-gradient下界在有界宏观bulk总计最多Ca^(2p−1)→0。这里同样只上界一个具体下界见证，未上界真实响应。尚须控制其非梯度部分。

## 格式、并发与余下工作

WD/DC 采用只替换开头状态及准确来源，追加采用记录；DC末段还明示独审已证明的CA1常数倍推论。RWD增加后来的归属更新说明，原数学不改。RDC原冻结稿两处 CR 控制字符在采用副本中恢复为文字 TeX 命令 \rm；位置、原哈希和精确差异存入[manifest](local-response-source-manifest.json)。作者、审稿及同行原文件均未修改。

准备main为84cedfb2533e6e1cd77379dfbbae4afabcc02dd3，即上一批完整三次上界；[第32批完整发布回读](publication-batch32.json)随本批归档。实际发布前再次核对最新main，以其完整树为底仅更新本unit，expected head 非强推并完整回读。

后续仍需实际融合端点响应、全support接触的平均预算，或 retained record 到有限观测坐标的信息逼近。高次数商空间有限图下界尚在独立探索，不作为本批证明输入。原实际正B_N、固定纯幂全实格距场律F、全Schwartz混合矩及完整SCT均开放。
