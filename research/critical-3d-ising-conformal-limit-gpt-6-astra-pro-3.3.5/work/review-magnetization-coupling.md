# 磁化 martingale 耦合的复核与实际删边接口

日期：2026-10-07。第七批独立复核。根节点从第四缺陷保持推导出一个 FK 颜色继承候选；本分支独立验证后，回查发现 3.3.1 在 2026-10-03 已有同一删除构造。因此本稿保留原成果归属，复核其有限证明，仅把软降耦合、源衰减、显式矩常数及本 unit 第六批删边上界的接口写出。没有以重证包装为新基础结果。

## 1. 固定归属与通过范围

以下文件均通过 GitHub plugin 在
\[
\texttt{d61b33ea525c15c8392e678a069a67374d2029d7}
\]
读取，路径相对 TheorySwampland/ising-model 根：

| 来源路径 | Git blob SHA | 已有结果 |
| --- | --- | --- |
| research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/source-martingale-deletion-coupling.md | b42f0c22c4b6c89911e4382364681171455fc7df | 源权 FK 继承；完整自旋边际；正源 martingale 和精确均方成本；同一耦合控制全部被支配的实或复测试；随机域的 fresh-field 区分。 |
| research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/random-deleted-field-transport.md | a7321cc4a1cb7562aead0779d5f9ba0e0737c156 | 正误差核的局部负 Sobolev 输运、随机域几何与新样本的渐近独立、全部固定混合矩传递。 |
| research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/review-fk-deletion-transport.md | b504b465b02cf861b7b03446d91f15ad262c88c2 | 原稿自我复核与独立组织的精确计算范围；不当作本次独立核验的替代。 |

三份均已完整读取。第一稿的有限构造在下文逐步重建。第二稿的误差核、正 Bessel 核和近远区积分也重新核算：若上协方差的局部包络为 \(|x-y|^{a-3}\)，则 \(s\in((3-a)/2,3/2)\) 时，平方 \(H^{-s}\) 误差为 \(O(\ell^{(a+2s-3)/a})\)；\(s=3/2\) 为 \(O(\ell\log(e/\ell))\)；\(s>3/2\) 为 \(O(\ell)\)，最后一项不需空间幂包络。这些 Sobolev 与全矩传递已属于旧成果，不另列为本批发明。

GitHub 内容搜索对 Wasserstein、convex order、martingale 均返回空结果，但固定完整树中的文件名直接找到了上述原稿。负搜索结果没有被解释为文献或仓库范围的不存在证明。

## 2. 有限图上的完整配置边际

设有限自由零场二体铁磁图使用 \(K_e\ge0\)，弱化后
\[
0\le\widetilde K_e\le K_e<\infty.
\]
取 \(p_e=1-e^{-2K_e}\)。FK 权重
\[
2^{k(\omega)}\prod_ep_e^{\omega_e}(1-p_e)^{1-\omega_e}
\]
配合每簇独立公平颜色，给精确的 Ising 边际。因为对固定自旋求和键变量，边因子为
\[
(1-p_e)+p_e\mathbf1_{\{\sigma_x=\sigma_y\}}
=e^{-K_e}e^{K_e\sigma_x\sigma_y}.
\tag{2.1}
\]
常数 \(e^{-\sum_eK_e}\) 被配分函数消去。

用共同单边 heat-bath 更新，可以耦合成
\[
\widetilde\omega\subseteq\omega.
\tag{2.2}
\]
给定其他边，一条边的条件开概率在端点已连通时为 \(p_e\)，否则为 \(p_e/(2-p_e)\)。二者随 \(p_e\) 增加，连通情况的概率也较大；故共同均匀变量保持序。有限有序联合链的 Cesàro 极限有正确平稳边际。\(p_e<1\) 使每个允许状态与空图连通，零耦合边强制关闭，所以各边际的平稳律唯一。无需任何临界混合时间估计。

固定一个非负参考权 \(w\)，并允许逐点源衰减 \(m_x\in[0,1]\)。比较
\[
M=\sum_xw_x\sigma_x,\qquad
\widetilde M=\sum_xm_xw_x\widetilde\sigma_x.
\]
给定 FK 对，每个上簇 \(D\) 被若干下簇 \(C\) 分割。写
\[
W_D=\sum_{x\in D}w_x,\qquad
\widetilde W_C=\sum_{x\in C}m_xw_x.
\]
下簇给独立公平颜色 \(\varepsilon_C\)。若 \(W_D>0\)，以概率
\[
p_C=\widetilde W_C/W_D
\]
选择下簇 \(C\subset D\)，并继承颜色 \(\eta_D=\varepsilon_C\)。余下概率 \(1-\sum_{C\subset D}p_C\) 使用新的独立公平色。若 \(W_D=0\)，也取新的公平色。不同上簇的选择和新颜色彼此独立。

**边际核查。** 条件 FK 对，每个上簇的色为公平色；不同上簇用到互不相交的下簇颜色池和独立选择变量，所以其颜色独立。因此上模型的完整自旋配置确实具有原 Ising 律，下模型的完整配置具有弱化 Ising 律。此处的公平性是在给定几何、平均下簇颜色后成立；没有错误地要求给定全部下簇颜色后仍公平。

令 \(\mathcal F\) 包含 FK 对与所有下簇颜色，但不含继承选择及新上色，则
\[
\mathbb E(M\mid\mathcal F)
=\sum_DW_D\sum_{C\subset D}p_C\varepsilon_C
=\widetilde M.
\tag{2.3}
\]
零质量上簇贡献零。一般的 \(0\le\widetilde w_x\le w_x\) 可取 \(m_x=\widetilde w_x/w_x\)，\(w_x=0\) 时任取 \(m_x\)，因为此时 \(\widetilde w_x=0\)。

顶点删除是特殊情形：关闭所删顶点的全部 incident edges，再令这些顶点 \(m_x=0\)。下配置中的隔离公平色保留为辅助变量；被观察的下场在那里乘零。下场并非原上配置的简单遮罩。

## 3. Martingale、凸序和同一耦合的有符号控制

记
\[
V=\mathbb EM^2,\quad \widetilde V=\mathbb E\widetilde M^2,\quad
L=V-\widetilde V\ge0.
\]
由 (2.3)，\(\mathbb E(M\widetilde M)=\widetilde V\)，所以
\[
\boxed{\mathbb E(M-\widetilde M)^2=L,\qquad
W_2(\mathcal L(M),\mathcal L(\widetilde M))\le\sqrt L.}
\tag{3.1}
\]
条件 Jensen 还给 \(\widetilde M\preceq_{\rm cx}M\)。这是标量正源的凸序，不是全部自旋坐标的向量 martingale，也没有宣布本耦合为最优 Wasserstein 耦合。

更强的共同测试控制来自误差协方差
\[
E_{xy}=\mathbb E[(\sigma_x-m_x\widetilde\sigma_x)
(\sigma_y-m_y\widetilde\sigma_y)].
\]
条件 FK 对，若 \(x,y\) 不在同一上簇，误差交叉期望为零；若在同一上簇，
\[
e_{xy}
=1+m_xm_y\mathbf1_{\{C_x=C_y\}}
-m_xp_{C_x}-m_yp_{C_y}.
\tag{3.2}
\]
若两下簇不同，\(e_{xy}\ge1-p_{C_x}-p_{C_y}\ge0\)；若相同，\(e_{xy}\ge1+m_xm_y-m_x-m_y=(1-m_x)(1-m_y)\ge0\)。同时 \(e_{xy}\le2\)。于是
\[
\boxed{0\le E_{xy}\le2G_K(x,y).}
\tag{3.3}
\]
这个 \(E\) 是耦合差的正半定协方差，也是逐项非负矩阵；它不能替换成 \(G_K-G_{\widetilde K}\)。

对同一耦合、任意实或复权 \(v\) 满足 \(|v_x|\le Cw_x\)，
\[
\boxed{
\mathbb E\left|\sum_xv_x\sigma_x-\sum_xm_xv_x\widetilde\sigma_x\right|^2
\le C^2L.
}
\tag{3.4}
\]
证明是按 (3.3) 逐项绝对值支配，并用 \(w^{\mathsf T}Ew=L\)。因此有限家族 \(|v_i|\le C_iw\) 在同一个完整配置耦合下满足向量 \(W_2^2\le(\sum_iC_i^2)L\)。不是每个测试各自选择一个不相容的耦合，也没有断言测试族上确界的均方界。

## 4. 显式矩误差与两侧第四缺陷预算

有限零场 Ising Wick 支配给
\[
\mathbb EM^{2r}\le(2r-1)!!\,V^r.
\tag{4.1}
\]
对任意 \(|v|\le Cw\) 的有符号测试也有同样上界乘 \(C^{2r}\)：将展开项系数取绝对值，再用非负偶自旋相关即可。下模型用自己的方差，而 \(\widetilde V\le V\)。

对 \(k\ge2\)，差幂分解及逐项 Cauchy–Schwarz、Hölder 给
\[
\begin{aligned}
|\mathbb EM^k-\mathbb E\widetilde M^k|
&\le\sum_{j=0}^{k-1}
\|M-\widetilde M\|_2
\bigl(\mathbb E|M|^{2(k-1-j)}
|\widetilde M|^{2j}\bigr)^{1/2}\\
&\le k\sqrt{(2k-3)!!}\,V^{(k-1)/2}\sqrt L.
\end{aligned}
\tag{4.2}
\]
常数不需额外 \(\sqrt2\)，因为每一个混合幂用 Hölder 分别估计。对 \(k\) 个被同一 \(w\) 支配的不同测试，telescoping 产品得到
\[
\boxed{
\left|\mathbb E\prod_{i=1}^kM(v_i)
-\mathbb E\prod_{i=1}^k\widetilde M(mv_i)\right|
\le k\sqrt{(2k-3)!!}\left(\prod_iC_i\right)
V^{(k-1)/2}\sqrt L.
}
\tag{4.3}
\]
这是旧稿全部固定混合矩传递的显式有限预算。

置
\[
D=3V^2-\mathbb EM^4,\quad
\widetilde D=3\widetilde V^2-\mathbb E\widetilde M^4,\quad
\ell=L/V,\quad V>0.
\]
凸序给 \(\mathbb EM^4-\mathbb E\widetilde M^4\ge0\)。因此
\[
|D-\widetilde D|
\le\max\{3(V^2-\widetilde V^2),
\mathbb EM^4-\mathbb E\widetilde M^4\}.
\]
用 \(0\le\ell\le1\) 和 (4.2)，得到
\[
\boxed{\frac{|D-\widetilde D|}{V^2}\le4\sqrt{15\ell}.}
\tag{4.4}
\]
根节点初始候选 \(6\ell+4\sqrt{15\ell}\) 也正确；保留凸序能省去相加的 \(6\ell\) 项。

若 \(\widetilde V>0\)，本耦合还准确给
\[
\mathbb E\left|
\frac M{\sqrt V}-\frac{\widetilde M}{\sqrt{\widetilde V}}
\right|^2
=2(1-\sqrt{1-\ell}).
\tag{4.5}
\]
这是耦合的成本，不是最优成本等式。对各自规范缺陷
\(\delta=D/(2V^2)\)、\(\widetilde\delta=\widetilde D/(2\widetilde V^2)\)，使用 \(0\le\widetilde\delta\le1\) 得
\[
|\delta-\widetilde\delta|
\le2\sqrt{15\ell}+2\ell.
\tag{4.6}
\]
灭绝时不构造方差一随机变量；若为了记账将归一化缺陷定义为零，应另用其平凡界处理。

**与相对保持的区别。** (4.4) 是在原 \(V^2\) 尺度的双侧绝对误差。若 \(\delta\) 很小，它不自动给 \(\widetilde D/D\to1\)。相对误差从此式只在 \(\sqrt\ell=o(\delta)\) 时趋零。相比之下，[review-peer-progress.md](review-peer-progress.md) §5 的 Lee–Yang resolvent 只需 \(\ell=o(\sqrt\delta)\) 便阻止既有 \(D\) 向下损失固定比例，但不给上行控制。这两个结论的方向和尺度不同，应同时保留。

## 5. 接到实际三维临界的确定删边上界

令
\[
Q_R=[-R,R]^3\cap\mathbb Z^3,\qquad
B_R=\sum_{x\in Q_R}\sigma_x,\qquad
A_R=\mathbb EB_R^2=\Gamma_R^2.
\]
任取有限物理边集 \(F\)，在这些边上软降低耦合，其余仍为 \(\beta_c\)。记下模型块方差 \(A_R^F\)，并设
\[
\ell_R(F)=1-A_R^F/A_R.
\]
本 unit [deletion-response.md](deletion-response.md) §7 已证明的是不同源对平均。由于纯耦合变化不改 \(G(x,x)=1\)，可准确写成
\[
A_R-A_R^F
=(A_R-|Q_R|)
\mathbb E_{\pi_R}
\left[1-\frac{G_{ab}^{F}}{G_{ab}}\right].
\tag{5.1}
\]
软弱化的损失不超过完全删除同一 \(F\)，由 GKS 即得。因此第六批的 \(\chi_R\) 版本给
\[
\boxed{
\ell_R(F)\le
\min\{1,C|F|\chi_R/R^3\}
\le\min\{1,C|F|/R\}.
}
\tag{5.2}
\]
这里 \(F\) 可位于源块内或外。若另有全尺度 \(G(x)\le C(1+|x|)^{-\alpha}\)，同一式加强为 \(C|F|R^{-\alpha}\)。没有对已删边图使用 MMS；MMS 只用于原始完整态的 \(W_R(u)\le\chi_R\)。

用参考权 \(w_x=\mathbf1_{Q_R}(x)/\Gamma_R\) 构造 §2 的耦合，此时 \(V=1\)。对固定有限家族有界实测试 \(f_i\) 支持于 \([-1,1]^3\)，置
\[
X_{i,R}=\Gamma_R^{-1}\sum_xf_i(x/R)\sigma_x,\qquad
\widetilde X_{i,R}=\Gamma_R^{-1}\sum_xf_i(x/R)\widetilde\sigma_x.
\]
两边保留同一个原始 \(\Gamma_R\)。由 (3.4)、(4.3) 和 (5.2)，
\[
W_2^2\bigl(\mathcal L((X_{i,R})_i),
\mathcal L((\widetilde X_{i,R})_i)\bigr)
\le C_{\mathbf f}|F|\chi_R/R^3.
\tag{5.3}
\]
全部固定混合矩误差为同一右侧的小参数的平方根乘固定常数。对于块本身的四阶缺陷，(4.4) 给
\[
\boxed{
\Gamma_R^{-4}|D_R-D_R^F|
\le C\sqrt{|F|\chi_R/R^3}.
}
\tag{5.4}
\]
于是 \(|F_R|=o(R)\) 时，实际块方差规范的有限测试向量、全部固定混合矩和第四缺陷在这些软弱化下稳定。这个推论不需要已有场 law 极限或固定纯幂指数。

若另外已有一个固定幂场 law 子序列，任一固定紧观察区可放进某个固定大参考块。正探针的同序列方差界控制该块在固定幂规范下的 \(V\)；于是同样的局部测试输运沿该序列成立。没有据此给所有 Schwartz 尾部或完整随机域增加未经证明的一致控制。

固定有限顶点集 \(S\) 的真实删除也可由 incident edges 后的源置零处理；除 \(O(|S|)\) 边损失外，隔离顶点仅移去 \(|S\cap Q_R|\) 个对角方差。若需要使用它，应明确加上该项，再用 \(\Gamma_R^2\gtrsim R^4\) 控制。不能把保留隔离自旋与补零下场混为同一随机变量。

## 6. 随机域、外盒顺序和原始缺口

对给定的随机弱化 law，先选择弱化，再按上述构造取一对新自旋配置。对每次选择，上边际都是同一个原始 Gibbs 律，因此上配置独立于选择；下边际是在真实弱化图上的新 Gibbs 样本。可对 (3.1)–(5.4) 平均，使用原选择 law 的 \(\mathbb E\ell\)、\(\mathbb E|F|\) 预算。

这不要求选择随机变量与随后新采样的某个源对作额外假设：式 (5.1) 中的源对平均已作为每个固定图的方差定义全部完成。但若需要控制的是原选择 current 内部那个已经标记的 \((a,b)\)，不能用新方差平均替换它。第六批关于 \(F(a,b)\) 的选择偏差警告继续有效。

实际临界使用有限自由外盒：先固定 \(R\)、有限 \(F\) 及测试，构造有限耦合。原模型与固定弱化模型的有限局部自旋矩各有自由体积极限；对联合配置取紧子序列，或只对有限源向量取紧子序列，成本和边际随之传递。之后才让 \(R\to\infty\)。若随机 \(F\) 随外盒变化，保留外盒期望的 limsup 和相应统一 \(\mathbb E|F|\) 预算，不从逐个确定 \(F\) 的极限交换随机域平均。

旧稿的 random-deleted-field-transport 已利用同样区分，在另有空间包络和紧性时证明局部函数空间输运及与几何的渐近独立。它不能把新下场识别为原始 source-biased replica 的条件场，也不能把删除当作 Gaussian 条件化或 Dirichlet 边界效应。

因此本次复核与 (5.2) 的新接口仅表明小的真实物理修改不会大幅改变已有局部磁化律。它不提供初始 \(D_R/\Gamma_R^4\) 的正下界，不证明宏观 source cluster 满足小边数预算，不给四个指定分离源盒的正删域响应，也不证明 (BP)、应力 \(N/F\)、纯幂幅度或共形协变。

## 7. 来源与审查方式

标准 FK/自旋关联归于 Edwards–Sokal，[Phys. Rev. D 38 (1988), 2009](https://journals.aps.org/prd/abstract/10.1103/PhysRevD.38.2009)。本次可直接读取出版方摘要和元数据；正文有访问限制，未声称读到受限内容。尝试作者 Grimmett 的完整书稿链接时超时，也未将搜索摘要作为证明。本文所需的有限关联式、单调 FK 耦合、完整颜色边际和所有误差恒等式均在 §2–4 自含重建。

一级 Ising Wick 与临界二点输入保持本 unit 已有 [scalar-contact.md](scalar-contact.md)、[deletion-response.md](deletion-response.md) 的来源和独立复核范围。同行具体构造及其函数空间扩展的固定归属见 §1。

本次没有复跑旧 checker，也没有用原稿自评替代独立推导。根节点候选中没有发现有限模型边际或 martingale 漏洞；核验要求的实质修正是明确旧成果归属、保留 fresh-field 的联合律限制，并区分双侧绝对四阶稳定与 tiny 缺陷的单侧相对保持。
