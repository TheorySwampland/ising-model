# Lattice Ward handoff

Unit: Ising 3.3.7. Batch: 005. Author: lattice_ward.

## 当前状态

已完整阅读本 unit 的 ENTRY、input/problem、input/README 及根 AGENTS。其他 unit 与共享文件没有改动；没有读 AGENTS2，没有推送或论坛发言。

主稿 [lattice-ward.md](../work/lattice-ward.md) 完成 LW1--LW35。数学冻结版本经 effective_memory 非作者逐式核查，正式审阅记录由该分支保存。此前围绕条件中心化 CLT、自平均和 UI 有明确方法交流，不能描述成完全未交流的盲审。root 后来提供的 parity/Hoeffding UI 简化已在正文署明。

当前主稿：23,661 bytes，SHA256
b7f4ce9fd884c37f6df0d2bd09548b72aaeaaa3dcd3a456ecdcbd5c26a183dc3。

上一数学冻结稿：23,639 bytes，SHA256
f08c21f4cc5491b528630d43b4012613115bead8977633d465c09eb15616ec54。
唯一改动是来源标签从 “Definitions 3.1--3.3” 改为 “Definition 3.1, Remark 3.2, Definition 3.3”。逐字反向替换恢复上一稿完整哈希；数学无变动。

## 最强结果

正确接触 score 为
\[
 s_x=(\sigma_x-m_x)/(1-m_x^2),\quad
 A_j(x)=(\sigma_{x+e_j}-\sigma_{x-e_j})/2,\quad
 \rho_j(x)=s_xA_j(x).
\]
精确恒等式 \(E[\rho_j(x)F]=E[A_j(x)\delta_xF]\) 直接来自两点 Gibbs 条件律。对互异自旋插入，接触右端正是中心格点空间差分，包含移位碰撞的 \(\sigma^2=1\) 规则。

局部 Walsh 函数是有限程空间散度，当且仅当每个有限点集平移轨道上的系数和为零。利用闭七点星交集至多二点，score 的最高七次、外部乘子的八次和剩余六次轨道系数给出：
\[
 s_0\left(b+\sum_{z\in K}c_z\sigma_z\right)
 \in\sum_i(\tau_{e_i}-I)\mathcal A_{\rm loc}
 \ \Longrightarrow\ b=0,\ c_z=0.
\]
流允许任意固定有限程、任意非线性；结论仅针对该逐配置方程，不是格点或连续应力张量不存在定理。

一个短见证是在大周期立方格上，只翻转 \(e_1,e_2,-e_2\)：
\[
 \sum_x\rho_1(x)=-\tfrac12(1-e^{-4\beta})^2<0.
\]
任何周期散度总和为零。

此外 \(\rho\) 的二点函数在一格以外严格为零。条件 parity 五次 Walsh/Bessel 部分给出
\[
 \operatorname{Var}\sum_xh_x\rho_j(x)\ge
 \kappa_\rho\sum_xh_x^2,\qquad
 \kappa_\rho=\sinh^8(2\beta)\operatorname{sech}^{10}(6\beta)/16.
\]
这里 \(\operatorname{sech}^{10}(6\beta)=v_*^5\)。临界自由态立方对称性使接触谱零动量矩阵等于 \(\lambda_\rho I\)，且
\(\kappa_\rho\le\lambda_\rho\le7/v_*\)。

以 \(a^{3/2}\) 测试该 score 场，全部有限 Schwartz 家族沿全实网格收敛到三分量白噪声，全部混合矩也收敛。证明只用条件中心化、局部系数的 tail-trivial 自平均与 parity Hoeffding 界。对任意系数 \(\ell^2\) 范数趋零的线性自旋源，联合特征函数渐近因子化，故任何存在的慢源极限与接触白噪声独立。正文没有额外宣称辅助场的强 \(\mathcal S'\) 拓扑定理。

最直接对原题的公式为 \(Q_{a,j}(g)=a^{-1}\sum_xg(ax)\rho_j(x)\)，并且
\[
 E[Q_{a,j}(g)F(\Phi_a)]
 =-\sum_kE[\Phi_a(D_j^a(gf_k))\,\partial_kF(\Phi_a)]
       +O(a^{2-2\Delta}).
\]
这适用于题面任意候选 \(c>0,\Delta\in(1/2,1)\)，不假定临界标度律。误差是二阶 Boolean chord 缺陷。它是 scalar pullback 的局部位移接触，并非带异常维数的 conformal-primary Ward 恒等式。

同一 \(Q_a\) 的 \(a^{5/2}\) 倍趋于非退化 Gaussian，故 \(Q_a\) 不紧。此处用 CLT 证明非紧，不只用方差发散。巨大的接触噪声与自旋极限独立，不能提供自旋非高斯幅度。

## 校准

[check/lattice_ward.py](../check/lattice_ward.py)，6,042 bytes，SHA256
3f6a0e7033b34dcd88304a76eaf5b17a1c8bb07b071ca78ce73988597225ee05。

[check/lattice_ward.json](../check/lattice_ward.json)，1,711 bytes，SHA256
e5c5e635dcf296a24e5bc17449811c7ff99f1f712e785d6ab2409b93d0e541be。

一次正式 Fraction 运行 PASS：384 个完整七点 score 配置、1,152 个方向/横向缩减配置、26 列与 1,086 轨道行的 rank 26、三个 rational \(\tanh\beta\) 与两周期尺寸的见证、二维 raw force 的轨道消去。通用 no-go 由正文证明，有限 rank 仅校准。没有 Monte Carlo 或参数拟合。先前两次小型周期配置探索用于发现封闭式，正式 checker 检验扩展参数和精确公式；未重复大规模扫描。

## 失败与区别

初始设想邻边自旋交换作为坐标变换，但离散排列没有非零连续 Leibniz 导子。Boolean 关系直接迫使任何导子为零。没有把有限排列误认成连续对称。

最初的 \(f_xA_j\) 也有非散度障碍，但产生额外 \(v_x\) 接触。本批转为 inverse-conditional-variance score 以得到正确接触。raw force 在二维的局部散度抵消被保留作为维数边界校准；它不否定三维 corrected score 的结论。

Hongler--Kytölä--Viklund 的局部场 null quotient 把 \(\rho\) 识别为零。因而逐配置 no-go 不能升级成 quotient 守恒 no-go；在该 quotient 中零流已给零散度。尚需能识别接触和归一化的真实应力构造。

## 来源范围

主稿 Section 9 给出完整 URL 与用途。新主来源阅读范围为：

- Hongler--Kytölä--Viklund，CMP 2022，Definition 3.1、Remark 3.2、Definition 3.3，印刷 pp.16--17 及 null-field 引言；没有采用二维 Virasoro 定理。
- Comets--Janžura，JAP 35 (1998) 608--621：出版社摘要/metadata，未取得或采用全文证明。
- Deb，arXiv:2510.04972v1：摘要与 Section 1 的 Theorems 2.1--2.2 介绍、参考项；只作条件中心化统计学先例，不调用一般网络定理。
- Dantchev--Krech，cond-mat/0402238v1，Section II 2.1--2.15 与范围讨论；周期 slab 与 correlation-length scaling 前提不能替代本题应力证明，未采用它们。
- 旧已审 semigroup-stein Section 5 的临界唯一性/tail triviality 是唯一非局部概率输入；本批没有重审旧全部证明。

## 完成的交叉审阅

[local-noise-review.md](local-noise-review.md) 对 root 的 17,136-byte 冻结稿
435a60daaa7f7b75bf698a81fe01321d4df98d6faeeb35037f936e1c280cf15a
给出 LN1--LN17 PASS，无数学修订。

审阅文件 11,003 bytes，SHA256
fa59ee0fef76533015281e2085549ee8e6ea33e1ef3bd3315e4d43e7aab7aecf。

另读 arXiv:1311.1937v3 Section 1.4 与 Section 3.3 的 3.13--3.19、Lebowitz 1972 Lemma 1 原 PDF，复核 signed IR 边界转移、全实尺度权和、翻转率/Hessian 因子、固定源生成元闭图通道与无 Mosco 偷渡。没有为这些纯解析结论做数值测试。

## 下一批可接续的 Hodge 候选

以下为本作者已形成的证明草图，尚未独立审阅、未纳入本批主稿或已采用结论。

由 LW16、LW19，固定分量 \(\rho_j\) 的平移谱是连续有限 Fourier 多项式密度 \(P_j(k)\)，满足 \(P_j(k)\ge\kappa_\rho\)。令 \(U_i\) 为 \(L^2(\mu)\) 上的平移酉算子，\(\mathsf E=\sum_i(2-U_i-U_i^{-1})\)，其符号为 \(\varepsilon(k)=2\sum_i(1-\cos k_i)\)。考虑
\[
 J_{ij}^{(\epsilon)}
  =(U_i^{-1}-I)(\mathsf E+\epsilon I)^{-1}\rho_j.
\]
其平方范数的极限被
\[
 \int_{[-\pi,\pi]^3}
       \frac{|e^{-ik_i}-1|^2}{\varepsilon(k)^2}P_j(k)\,
       \frac{dk}{(2\pi)^3}
 \le C\int\varepsilon(k)^{-1}\,dk<\infty
\]
控制。故在三维预计得到平稳 \(L^2\) 非局部流 \(J_{ij}\)。同时
\[
 \sum_i(U_i-I)J_{ij}^{(\epsilon)}
     =\mathsf E(\mathsf E+\epsilon I)^{-1}\rho_j
       \longrightarrow\rho_j
\]
因为谱密度没有零动量原子。这样可精确修复散度，但修复必然非局部；纵向谱应带 \(1/|k|^2\) 奇性。任意协方差绝对可和的平稳流会给零动量处为零的散度谱，无法产生 \(P_j(0)>0\)。

该候选可能把“局部代表不存在”推进到“非局部 Hodge 代表及最低谱代价”的完整定理。它不会自动生成应力张量，尤其无法用非局部流绕过原题要求的局部性与 conformal trace/improvement 问题。若继续，应先审功能演算、最小范数/纵向投影表述及与 Ward 插入的分布缩放，再决定是否有真正新的桥。

