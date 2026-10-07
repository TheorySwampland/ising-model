# 辅助磁化场全法律转移的独立复核

日期：2026-10-07。审阅对象：[`auxiliary-field.md`](auxiliary-field.md)。复核者：`anisotropic_response` 子任务。原稿的有限 Gaussian 增广、自由边界极限、条件自旋法则、无限体积积分分部及两项磁化差界均已逐式独立核对。未发现系数、边界或尺度指数错误。

本稿重点补足 Hermite 论证与 $\mathcal S'$ 法律收敛之间的拓扑说明。结论仅传递某一方已得到的极限，不证明这样的极限存在。

## 1. 有限图与无限体积核验

联合密度中的相互作用抵消是精确的：

$$
-\frac12(\phi-B\sigma)^{\mathsf T}B^{-1}(\phi-B\sigma)
+\beta\sum_e\sigma_x\sigma_y
=-\frac12\phi^{\mathsf T}B^{-1}\phi+\phi^{\mathsf T}\sigma-\frac b2|\Lambda|.
$$

因此给定 $\phi$ 后的自旋条件分布为乘积 logistic 法则。对自由边界体积极限，有限坐标上的 $B\sigma$ 只使用一层邻点，Gaussian 协方差在固定内部坐标上最终精确一致。把有限体积条件恒等式与有界连续柱函数相乘再取极限，然后用单调类扩展，足以得到对全部 $\phi$ 的无限体积条件法则。重复自旋点必须先按 $\sigma_x^2=1$ 约化，原稿正确保留了这一限制。

逆核行尾界也正确：距离至少 $R$ 的矩阵元只接收路径长度 $n\ge R$ 的贡献，每行的长度 $n$ 路径数至多 $6^n$，因此行尾而非仅逐点尾同样被几何级数控制。

无限体积积分分部用的是显式 Gaussian 场和绝对可和的 $C=B^{-1}$ 核。$F$ 的坐标导数只有有限支集，Gaussian 矩界与核尾保证换序；无需定义无限维 Lebesgue 密度，也没有对形式无限作用量求导。

## 2. Hermite 阶数足够

采用原稿三维振子

$$
\mathcal H=-\Delta+|x|^2+1,\qquad
\mathcal Hh_n=\lambda_nh_n,\qquad
\lambda_n=2|n|+4,
$$

以及

$$
\|F\|_{-6}^2=\sum_n\lambda_n^{-12}|F(h_n)|^2.
$$

对于总长度为 $r$ 的坐标乘法或一阶微分算符乘积 $T_r$，逐次使用 Hermite 升降关系给出

$$
\|T_rh_n\|_2\le C_r\lambda_n^{r/2}.
\tag{H1}
$$

固定 $r$ 时每一步只移动有限个相邻指标，系数至多为 $C_r\sqrt{1+|n|}$；对至多 $2^r$ 个分量用三角不等式即得此界。

三维 $H^2$ 到 $L^\infty$ 的嵌入施于 $x^\gamma\partial^\alpha h_n$，其中 $|\gamma|\le4$、$|\alpha|\le2$。再求至多二阶导数后，每一项的乘法／微分总长度至多 $4+2+2=8$。由 (H1)

$$
q_{4,2}(h_n)\le C\lambda_n^4,
\qquad
\|h_n\|_{H^2}^2\le C\lambda_n^2.
\tag{H2}
$$

原稿的采样估计也可逐个网格立方体检查：在边长 $a$ 的立方体上缩放点值 Sobolev 界，然后相加得到

$$
a^3\sum_{x\in\mathbb Z^3}|f(ax)|^2
\le C\sum_{|\alpha|\le2}a^{2|\alpha|}\|\partial^\alpha f\|_2^2.
$$

因此确定性自旋误差 $D_a$ 和独立 Gaussian 误差 $N_a$ 分别满足

$$
\|D_a\|_{-6}^2\le C a^{4-2\Delta}\sum_n\lambda_n^{-4},
\qquad
\mathbb E\|N_a\|_{-6}^2\le C a^{3-2\Delta}\sum_n\lambda_n^{-10}.
$$

第 $|n|=N$ 层恰有 $\binom{N+2}{2}=O(N^2)$ 个指标，两个级数分别比较于 $\sum N^{-2}$ 与 $\sum N^{-8}$，均收敛。所以

$$
\mathbb E\|Y_a-\Phi_a\|_{-6}^2
\le C\big(a^{4-2\Delta}+a^{3-2\Delta}\big)
\longrightarrow0
\quad(\Delta<3/2).
\tag{H3}
$$

这是一个固定可分 Hilbert 空间中的真 $L^2$ 收敛，而不只是逐个测试函数的形式记号。有限期望的 Hermite 平方和给出几乎处处的 Hilbert 空间成员资格；坐标可测性和可分性给出随机元素的可测性。

## 3. 强温和分布拓扑的连续嵌入

由 Cauchy–Schwarz，

$$
|F(f)|\le\|F\|_{-6}
\left(\sum_n\lambda_n^{12}|\langle f,h_n\rangle|^2\right)^{1/2}
=\|F\|_{-6}\|\mathcal H^6f\|_2.
\tag{H4}
$$

若 $B\subset\mathcal S$ 有界，右侧的 $\sup_{f\in B}\|\mathcal H^6f\|_2$ 有限。因此该嵌入对 $\mathcal S'$ 的强对偶拓扑连续；(H3) 确实推出差在强温和分布拓扑中趋零于概率。

## 4. 全法律转移的明确证明

为避免在非可度量的强 $\mathcal S'$ 上只用一个未注明版本的 “Slutsky” 名称，可以直接用特征泛函证明。记

$$
\chi_{Y_a}(f)=\mathbb E e^{iY_a(f)},\qquad
\chi_{\Phi_a}(f)=\mathbb E e^{i\Phi_a(f)}.
$$

则原稿的固定测试函数差界已经给出

$$
|\chi_{Y_a}(f)-\chi_{\Phi_a}(f)|
\le\mathbb E|Y_a(f)-\Phi_a(f)|\longrightarrow0.
\tag{H5}
$$

若 $\Phi_a\Rightarrow\Phi$ 于 $\mathcal S'$，则 $\chi_{\Phi_a}(f)\to\chi_\Phi(f)$。$\chi_\Phi$ 在 $0$ 连续：对 $f_n\to0$ 于 $\mathcal S$，每个温和分布样本均有 $\Phi(f_n)\to0$，再用有界收敛处理指数。由 (H5)，$\chi_{Y_a}(f)$ 有同样的逐点极限。

Biermé–Durieu–Wang 的定理 2.3 与推论 2.4，专门针对温和分布的 Lévy 连续性定理，遂给出 $Y_a\Rightarrow\Phi$，并且是强对偶拓扑下的法律收敛；弱拓扑下的法律收敛与之等价。反向完全相同。对任意 $a_n\downarrow0$ 应用序列版本，得到全族或任意候选子序列的对应结论。该步骤不要求 $Y_a-\Phi_a$ 与 $\Phi_a$ 独立。

**外部定理来源。** H. Biermé, O. Durieu, Y. Wang, *Generalized random fields and Lévy's continuity theorem on the space of tempered distributions*, [arXiv:1706.09326](https://arxiv.org/abs/1706.09326)，实际核对 [PDF](https://arxiv.org/pdf/1706.09326) 第 4 页的定理 2.3、推论 2.4；检索日期 2026-10-07。这里仅援引其关于特征泛函连续极限与温和分布法律收敛的定理，未从该文引入任何 Ising 临界事实。

## 5. 范围与后续风险

原稿正确指出全部矩转移需要一方的相应绝对矩一致有界。目标中的全部有限矩收敛提供足够高偶数阶的此类界，再由乘积望远镜展开、Hölder 和误差的全部有限 $L^p$ 收敛转移。不能仅靠法律相同就自动声称所有矩序列收敛。

自由边界有限盒的行和不同于无限体积的 $m=b+6\beta_c$；原稿只在源及其一层邻域位于盒内部时直接使用差式，其余情况保留边界项，处理正确。先固定题面无限体积自由态再研究 $a\downarrow0$，避免了未证明的交换极限。

最后，辅助相邻场增量含不随 $a$ 变小的 Gaussian 方差 $2(b-\beta_c)$。磁化场转移使用测试函数光滑性；它没有给微观 $\phi$ 场的 Taylor 展开或局部链式法则近似提供依据。全法律桥成立与局部应力 Ward 余项仍未知，可以同时为真。
