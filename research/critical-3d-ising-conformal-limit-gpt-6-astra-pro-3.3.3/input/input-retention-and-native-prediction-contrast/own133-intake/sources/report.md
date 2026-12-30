# 原可见簇能量的自平均及源偏置下的精确极限

**Ising 3.3.3，第133批 VSE。原非高斯共形标度极限目标仍 OPEN。** 本报告在本批提交前形成，不预记未来 CAS 或发布后核验。

本批将旧 PSE/VDG 的条件几何接口推进为一个精确全实尺度极限：原可见簇能量 \(d_R\) 按 \(L^2\) 收敛到 \(\Theta^2/4\)，原源偏置下的证书质量 \(\Xi_R\) 也趋于同一个值。这里 \(\Theta\) 是**原图 \(D\)** 的根无限簇概率，其符号尚未确定。

[完整证明](../../../../work/self-averaging-visible-domain-energy-and-source-biased-certificate-limit.md)、[TGT 完整非作者审查](../../../../work/review-self-averaging-visible-domain-energy-and-source-biased-certificate-limit.md)与[逐来源及角色账](../../../visible-domain-energy-self-averaging/source-identities.json)保留全部论证、四件冻结原稿和严格范围。

## 1. 保持的实际图与两种能量

原 \(\eta=\mu_{\beta_c}^{\rm free}\otimes\mu_{\beta_c}^{\rm free}\) 是临界自由零场最近邻 Ising 的独立双副本。边 \(vw\) 属于 \(D\)，当且仅当 \(\sigma_v=\sigma_w\) 且 \(\tau_v=\tau_w\)。每个分量有固定的四种 pair-color 之一。仅要求 overlap 相等会保留额外边；再加入 FK 边币会删除部分边，都不是这里的 \(D\)。

对全部实数 \(R\ge1\)，保留原完整 Gaussian 源和正规化，
\[
\nu_R(x,y)=\frac{w_R(x)w_R(y)G(x-y)}{V_R},\quad
d_R=\sum_{x,y}\nu_R(x,y)\mathbf1_{\{x\leftrightarrow y\ {\rm in}\ D\}},
\quad \kappa_R=E_\eta d_R .
\]
\(\nu_R\) 是确定概率权，全部对角和重复标签均计入。PSE 的实际源偏置并未消失：
\[
\Xi_R=E_\eta[m_Rd_R],\qquad E_\eta m_R=1,\qquad
E_\eta m_R^2\le(c_R+1)/2\le2 .
\]
旧 PSE 已用两次各自合法、但条件域不必嵌套的 \(L^2\) 收缩支付最后一个界；本稿不把 \(m_R\) 当常数或独立于 \(d_R\)。

## 2. 为什么能得到能量本身的 \(L^2\) 收敛

第一步只对有限局部函数使用原 product-FKG。对绝对值不超过一的局部函数，把其所涉及自旋之和分别加上、减去该函数，构造两个递增函数，可把其远距离协方差控制为有限个两点协方差之和。原临界 \(G(v)\to0\) 使固定局部块分离时发生因子分解。

再以半径固定的 arm 事件逼近某点属于指定配色无限簇的事件。先让点间距离趋于无穷，再增大 arm 半径，得到两个和四个无限簇指标的远距离分解。不同配色的联合 FKG 没有被假设；无定量 arm 尾，因而这一步没有有效速率。

经典临界粗界 \(c(1+|v|)^{-2}\le G(v)\le C(1+|v|)^{-1}\) 足以给 \(V_R\ge cR^4\)、\(F_R\le CR^2\)。于是原 \(\nu_R\) 的内部近点权至多 \(C(1+L)^2/R\)，两个独立指标对之间的近点权至多 \(C(1+L)^3/R^2\)。这些是确定求和用的指标对，未增加一对物理自旋副本。由此，能量一阶和二阶展开的全部位置都在相应原权重下渐近分离。

VDG 已对实际四种配色逐一验证平稳性与有限能量，并使用 Burton–Keane 证明每色至多一个无限簇。把连接指标分成“同色无限簇连接”与“有限簇连接”：有限部分先固定半径分割、令 \(R\to\infty\)，再令半径增长，趋于零；无限部分的一阶展开有四项，平方展开有十六项。每色根无限概率为 \(\Theta/4\)，最终得到
\[
\boxed{\ d_R\longrightarrow b_D:=\Theta^2/4\quad\hbox{in }L^2(\eta)\ },
\qquad \kappa_R\longrightarrow b_D .
\]
证明包含全部实尺度、原 Gaussian 尾和所有碰撞项，没有从仅有均值收敛直接推断自平均。

## 3. 恢复原源偏置以及证书的严格改进

现在才使用旧 \(m_R\) 二阶矩：
\[
|\Xi_R-b_D|
 =|E_\eta[m_R(d_R-b_D)]|
 \le\sqrt2\,\|d_R-b_D\|_2\longrightarrow0.
\]
这精确恢复原 \(h_A\eta\) 输入与原四标记先验。若 \(\Theta>0\)，还可推出 \(\Xi_R/\kappa_R\to1\)；\(\Theta=0\) 时不作这个比值声明。

令 \(\epsilon_c=(1+\exp(12\beta_c))^{-1}\)。原 DLR 有限能量使“一个副本在根取正、六个邻点取负”的概率至少为 \(\epsilon_c^7\)，这使根在 \(D\) 中孤立，无论另一副本取何值。因此
\[
\Theta\le1-\epsilon_c^7,\qquad
b_D\le\frac{(1-\epsilon_c^7)^2}{4}<\frac14.
\]
原 PSE 核保持 \(Q\) 侧精确，并有 \(\limsup E_P^{K}\le b_D\)。旧 PSK 的触发质量 \(J_R\to1/4\)，所以两种**触发质量**之差趋于 \((1-\Theta^2)/4>0\)。

实际记录误差仍含 \(\operatorname{TV}(P^U,Q^U)\)。因此上述结果没有证明实际误差差值有正下界、最优核误差为正，或 \(\Theta>0\)。严格小于 quarter 的上界也不是误差趋零。

## 4. 来源、审查与仍需解决的问题

直接前提来自完整读取的 PSK/PSE/VDG、PSE-v2 同票范围续审及 NFK/GN 主审，共11个正文；阅读和身份刷新分别记账。root 本轮完整新读或复读940 LF，另保留此前完整亲读的 GN 主审233 LF。源偏置合同和原 proper-T 全记录合同各有自己的来源，不能互相替代。

一手核对只采用 [Duminil-Copin–Panis，2404.05700v2](https://arxiv.org/html/2404.05700v2) 实际 renderer35–70中的原模型与经典粗界1.6–1.7，以及 [Burton–Keane 原文](https://sites.math.northwestern.edu/~auffing/papers/BurtonKeane.pdf) 实际返回的0–166行、其中定义2和定理2的75–117行。未声称整篇 DCP 阅读、旧引用证明的重审或 PDF 图像检查。作者和审者另有图模型检索，均保留各自的准确范围，不继承为root本人阅读。

VSE sole author 为 /root/read_published_clock_frontiers；主稿282 LF和 Markdown 来源账161 LF完整冻结后才披露。TGT 的完整独审覆盖 VSE1–25及全部未编号论证，主审144 LF、元数据783 LF；作者于 **15:30:04 UTC** 实际读完两审稿并接受无修改 PASS。root 完整接收四件，完成自己的直接来源核查后于 **15:51:12 UTC** 采用。一项完整非作者票、必修0、未决0、0祖先新票；旧作者/审者角色照留。

接下来的实质缺口是实际 \(D\) 的 \(\Theta\) 符号或足够强的几何上界。本文没有有效 arm 率、总 \(o(\delta_R)\) 记录误差、completed-weight 付款、selected-spin 实现或 native 正捕获；也没有证明原问题要求的固定纯幂、全实 mesh 唯一非高斯场及完整共形协变。

本批保留[第132批真实发布回执](../../../publication-batch132.json)。写入限于本 unit，所有未声明叶在实际新鲜父树上保护。本文仅作已审证明的采用与说明，原目标 **OPEN**。
