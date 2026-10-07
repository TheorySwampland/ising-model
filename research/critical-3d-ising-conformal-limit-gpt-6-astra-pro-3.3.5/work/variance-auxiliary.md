# 方差规范下的辅助场同极限与定量误差

日期：2026-10-07。对象始终为原题的最近邻、零场、自由边界临界 Ising 态。本稿把已经独立核查的 3.3.4 块方差构造接到本单元的精确辅助场，得到不预设临界指数的实际宏观场族与误差界。它不提供题面的固定纯幂规范、全序列唯一性或共形性。

## 1. 输入及其归属

令 \(G(x)=\mathbb E\sigma_0\sigma_x\)、\(Q_L=\{0,\ldots,L-1\}^3\)，

\[
\Gamma_L^2=\mathbb E\Big(\sum_{x\in Q_L}\sigma_x\Big)^2,
\qquad
\Psi_L(f)=\Gamma_L^{-1}\sum_x\sigma_x f(x/L).
\tag{1.1}
\]

3.3.4 已证明的构造及本单元独立复核见 [review-neighbor-moment.md](review-neighbor-moment.md)。实际使用的界为

\[
p(f)=\sum_{z\in\mathbb Z^3}\sup_{u\in z+[0,1]^3}|f(u)|,
\quad
\|\Psi_L(f)\|_2\le p(f),
\quad
\mathbb Ee^{t\Psi_L(f)}\le e^{t^2p(f)^2/2}. \tag{1.2}
\]

这些界来自同一模型的 \(G\ge0\)、块平移与 \(L^2\) 三角不等式；亚高斯式来自非负系数包络及 GHS。因而每个固定 \(p_0<\infty\)，有 \(\|\Psi_L(f)\|_{p_0}\le C_{p_0}p(f)\)。该场在明确的负阶 Hermite Hilbert 空间中紧，且所有子序列极限非零；没有换成不同自旋模型。

本稿另使用原模型的经典临界下界

\[
G(x)\ge \frac{c_0}{|x|_\infty^2},\qquad x\ne0. \tag{1.3}
\]

它在 Duminil-Copin–Panis, *New lower bounds for the (near) critical Ising and \(\varphi^4\) models' two-point functions*, arXiv:2404.05700v2, Eq. (1.7) 中明确陈述，并归于 Simon 的 Simon–Lieb 方法。已核对该文的最近邻模型、自由无限体积处方、临界参数及范数约定。这里只引用该下界，不引用未知的三维纯幂渐近。

重叠计数给

\[
\Gamma_L^2=\sum_z |Q_L\cap(Q_L-z)|G(z)
\ge cL^3\sum_{|z|_\infty\le L/2}G(z)
\ge c_1L^4. \tag{1.4}
\]

舍入只改变常数；有限个小 \(L\) 可另行吸收。因此临界输入 (1.3) 给出的是真实块方差下界，并不固定其精确指数。

## 2. 精确分解

固定 \(b>6\beta_c\)，令 \(B=bI+\beta_c A\)，其中 \(A\) 是六邻接矩阵，\(m=b+6\beta_c\)。按 [auxiliary-field.md](auxiliary-field.md) 的无限体积构造，

\[
\phi=B\sigma+\zeta,
\qquad \zeta\perp\sigma,
\qquad \operatorname{Cov}\zeta=B.
\tag{2.1}
\]

这是固定自由态的 Gaussian 增广，不是另选一个形式作用量的无限体积状态。定义

\[
Y_L(f)=\frac1{m\Gamma_L}\sum_x\phi_x f(x/L).
\]

记测试函数上的无量纲格点 Laplacian 为

\[
(\delta_L f)(u)=\sum_{j=1}^3
\big[f(u+e_j/L)+f(u-e_j/L)-2f(u)\big].
\]

逐项换指标得到严格恒等式

\[
\boxed{\quad
Y_L(f)-\Psi_L(f)
=\frac{\beta_c}{m}\Psi_L(\delta_L f)
+\frac1{m\Gamma_L}\sum_x\zeta_x f(x/L).
\quad} \tag{2.2}
\]

两项的控制机制不同：第一项使用已知的方差规范场界与光滑测试函数；第二项使用实际 Gaussian 协方差。没有把微观 \(\phi_x-\phi_y\) 假定为小量。

## 3. 每个固定矩的误差

中央二阶差分的积分余项与单位块权重的平移比较给

\[
p(\delta_L f)\le C L^{-2}q_{4,2}(f),
\quad
q_{4,2}(f)=\max_{|\alpha|\le2}
\sup_u(1+|u|)^4|\partial^\alpha f(u)|. \tag{3.1}
\]

因此第一项在每个固定 \(L^{p_0}\) 中为 \(O(L^{-2})\)。这比只用 \(|\sigma|\le1\) 的确定性体积估计更强，因为 (1.2) 已经控制了宏观有符号自旋和。

令 \(f_L(x)=f(x/L)\)。因 \(\|B\|_{\ell^2\to\ell^2}\le m\)，第二项的方差满足

\[
\frac{\langle f_L,Bf_L\rangle}{m^2\Gamma_L^2}
\le\frac1{m\Gamma_L^2}\sum_x f(x/L)^2
\le C_f\frac{L^3}{\Gamma_L^2}. \tag{3.2}
\]

Gaussian 矩与其标准差成比例，故

\[
\boxed{\quad
\|Y_L(f)-\Psi_L(f)\|_{p_0}
\le C_{p_0,f}\left(L^{-2}+\frac{L^{3/2}}{\Gamma_L}\right)
\le C'_{p_0,f}L^{-1/2}.
\quad} \tag{3.3}
\]

最后一步才使用临界下界 (1.4)。只知 \(\Gamma_L^2/L^3\to\infty\) 时，也足以得到差趋零，但不必有这里的显式速率。在固定高温短程态中 \(\Gamma_L\) 可以只有 \(L^{3/2}\) 阶，不能把最后一个 Gaussian 项自动忽略。

## 4. 整个分布的均方误差

沿用本单元固定的谐振子 Hilbert 标度

\[
H=-\nabla^2+|u|^2+1,
\quad Hh_\nu=\lambda_\nu h_\nu,
\quad\lambda_\nu=2|\nu|+4,
\]

\[
\|F\|_{-6}^2=\sum_\nu\lambda_\nu^{-12}|F(h_\nu)|^2.
\]

三维 Sobolev 上确界估计与 Hermite 升降公式给

\[
q_{4,2}(h_\nu)\le C\lambda_\nu^4,
\qquad
L^{-3}\sum_xh_\nu(x/L)^2\le C\|h_\nu\|_{H^2(\mathbb R^3)}^2
\le C\lambda_\nu^2. \tag{4.1}
\]

第一式最多使用四次空间乘法、两次已有导数和两次 Sobolev 导数，故幂次为四。第二式是 [auxiliary-field.md](auxiliary-field.md) 已证明的统一采样界；这里的普通 \(H^2\) 只用于采样，与负阶谐振子空间已明确区分。

将 (4.1) 代入 (2.2)，用 Tonelli 及
\(\sum_\nu\lambda_\nu^{-4}<\infty\)，得到

\[
\boxed{\quad
\mathbb E\|Y_L-\Psi_L\|_{-6}^2
\le C\left(L^{-4}+\frac{L^3}{\Gamma_L^2}\right)
\le C'L^{-1}.
\quad} \tag{4.2}
\]

这是同一概率空间上的真实 Hilbert 距离估计，强于仅对逐个测试函数证明差趋零。两族几乎处处确实属于所示 Hilbert 空间：各项的坐标二阶矩可和，且 Schwartz 的 Hermite 展开识别这些坐标与原先的分布。\(Y_L\) 的 \(H^{-5}\) 二阶矩也一致有界，可直接由 (2.1)、(1.2)、有界小平移的 \(p\) 比较及 (3.2) 检查。

\(\Psi_L\) 已在 \(H^{-6}\) 紧，(4.2) 使 \(Y_L\) 与它具有相同的子序列依分布极限；该空间到强 \(\mathcal S'\) 的连续嵌入保留同一结论。每个子序列极限非零。式 (3.3) 与一致高矩界使全部固定 Schwartz 混合矩也一致转移。这些结论都不需要先选出 \(\Delta_\sigma\)。

## 5. 一般 mesh 与 Ward 用途

取 \(L=\lfloor1/a\rfloor\)，将 (1.1)、(2.2) 的测试采样改为 \(f(ax)\)，而规范仍为 \(\Gamma_L\)。因为 \(aL\to1\)，单位块半范数在这些有界比例缩放下统一可比。相同证明给

\[
\mathbb E\|\widetilde Y_a-\widetilde\Psi_a\|_{-6}^2
\le C\left(a^4+\frac{a^{-3}}{\Gamma_{\lfloor1/a\rfloor}^2}\right)
\le C'a. \tag{5.1}
\]

因此结论覆盖任意趋零 mesh，不限于整数逆 mesh。来源的整数／一般 mesh 比较还保证没有额外增加子序列极限。

(1.2)、(2.1) 同时给 \(Y_L\) 的共同 \(L^{p_0}\) Schwartz 半范数。因此 [translation-restoration.md](translation-restoration.md) 的精确平移展开与 \(O(a^2)\) 插入估计，在这族实际构造的辅助场上无须再假设一个未知的矩界。其 Ward 插入必须保留完整 cutoff score；结论不是丢掉局部非线性或壳层项后的等式。

这里不能使用固定纯幂的精确缩放关系来宣称这些方差规范极限自动具有尺度协变。\(\Gamma_L\) 的比例变化仍未知；本稿构造的是对原题有用的、量词完整的局部起点。

## 来源

- 本单元 [auxiliary-field.md](auxiliary-field.md)：精确无限体积 Gaussian 增广、采样界、Hermite 约定。
- [review-neighbor-moment.md](review-neighbor-moment.md)：3.3.4 原稿的固定 blob、独立复核和使用边界。
- H. Duminil-Copin, R. Panis, [arXiv:2404.05700v2](https://arxiv.org/html/2404.05700v2)，§1、Eq. (1.7)：本稿使用的三维临界下界。当前不依赖该文完整新定理的证明细节来重新证明 (1.3)。
