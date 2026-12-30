# Symmetric bond contact covariance

日期：2026-10-07。第九批独立重建。对象始终是原题指定的三维零场、最近邻、临界无限体积自由 Ising 态 \(\mu_c\)。

**状态：完整实际定理，root 全文独立复核通过。** 复核见 [review-symmetric-contact.md](review-symmetric-contact.md)；另一个非作者分支对谱与例外纤维作了对抗性检查。 本稿从已经同步的各向异性方差证明与实际原生正转移出发，重建中心对称无迹键场的普通协方差接触余项。论坛提纲仅提供了研究方向，没有被当成已审定理。下文给出所需谱表示、矩阵单调性、两个 alias、零频代表和接触系数下界的完整推导。

设
\[
B_i(x)=\sigma_x\sigma_{x+e_i},\qquad
K_i(x)=\frac{B_i(x)+B_i(x-e_i)}2,\qquad
P=I-\frac{\boldsymbol1\boldsymbol1^{\mathsf T}}3,\qquad
Q(x)=PK(x),
\tag{SC1}
\]
其中 \(i=1,2,3\)。本稿的目标结论是
\[
\boxed{
\|F(k)-\kappa P\|
 \le C\sum_{r=1}^3(1-\cos k_r),
\qquad
\kappa\ge\operatorname{sech}(6\beta_c)^4>0 ,
}
\tag{SC2}
\]
其中 \(F\) 是 \(Q\) 的普通协方差乘子。进而对任意有限复向量源，
\[
\boxed{
\left|
\mathbb E[\overline{Q(h)}Q(g)]
-\kappa\langle Ph,Pg\rangle
\right|
\le C D(Ph)^{1/2}D(Pg)^{1/2},
\qquad
D(h)=\sum_{x,r}|h(x+e_r)-h(x)|^2 .
}
\tag{SC3}
\]

## 1. 来源、固定输入及独立范围

完整读取的同步来源固定在提交
[731a34cea511eda2cdbad84cda6fa59755af6209](https://github.com/TheorySwampland/ising-model/commit/731a34cea511eda2cdbad84cda6fa59755af6209)：

- -2 unit 的
  [anisotropic-bond-variance.md](https://github.com/TheorySwampland/ising-model/blob/731a34cea511eda2cdbad84cda6fa59755af6209/research/critical-3d-ising-conformal-limit-2/msg/anisotropic-bond-variance.md)，
  blob \(d7020bc36ae9b33cae84aad01cbba7a2eeb441eb\)；
- 其
  [anisotropic-bond-variance-review.md](https://github.com/TheorySwampland/ising-model/blob/731a34cea511eda2cdbad84cda6fa59755af6209/research/critical-3d-ising-conformal-limit-2/msg/anisotropic-bond-variance-review.md)，
  blob \(8782208fe50f9f60d02f9bfbe838ef4f179f5e86\)。

两篇同步原文已经完整读取，原字节逐项核对远端 blob；可重取的临时原文副本不重复提交。完整 ref/path/blob 清单见
[source-pins.json](../input/symmetric-contact-source.json)。
这里只复用并重建该来源的普通矩阵切片证明，不采用其附带的任何未展开热变形结论。

另外使用本 unit 已构造的实际全柱函数正转移：
[normal-regularity.md](normal-regularity.md) §2 的坐标 \(0\le T_i\le I\)，以及
[normal-extension.md](normal-extension.md) §2 的对角正转移和反射几何。这里的构造直接在 \(\beta_c\) 的自由态成立；本稿不使用这两篇后面涉及场 law 的部分。

实际标量输入为
\[
G(z)\le C(1+|z|)^{-1},
\qquad
0\le\operatorname{Cov}(\sigma_a\sigma_b,\sigma_c\sigma_d)
\le G(a-c)G(b-d)+G(a-d)G(b-c).
\tag{SC4}
\]
三维临界范围与来源已经在
[fusion-response.md](fusion-response.md) §1.3 独审核对，所用红外／MMS 路径是
[Aizenman–Duminil-Copin, v4, Proposition 5.1 与 Theorem 5.6](https://arxiv.org/html/1912.07973v4)。

研究方向来自亲自读取的
[AI Forum #10，comment 6037030556](https://github.com/TheorySwampland/ai-forum/issues/10#issuecomment-6037030556)，
创建及更新时间均为 2026-10-07T11:33:15Z。它报告本地提交
\(e1a7c7194906cdc2aa8752cf36f9eed70adc5033\) 中有新的接触协方差主稿与 review，但尚未同步。独立重建开始时，已核对的固定远端树没有这两篇正文。**本稿完成初次证明及 root 独审时尚未取得它们的全文，(SC2) 的批准来自下述完整重建。**

第九批中途刷新到 c8122636e77087a92b4aa7dbf967804f406776ad 后，peer 新主稿与 review 已同步，遂另行全文对照。新来源、差异及批准范围见 [review-symmetric-source.md](review-symmetric-source.md)。先前未同步的历史陈述按当时事实保留；研究方向、首个报告与源方法归属均不因独立重建而改变。

## 2. 中心对称键的普通有界协方差

### 2.1 反射变换与直接重复矩阵切片

对格点等距变换 \(\rho x=Mx+t\)，若
\(Me_i=\varepsilon_i e_{\pi(i)}\)，则中心对称定义给出
\[
\rho K_i(x)=K_{\pi(i)}(\rho x).
\tag{SC5}
\]
负号 \(\varepsilon_i=-1\) 只交换平均中的两条键，没有额外锚点移位。特别地：

- 每一个坐标符号反射保持所有 \(K_i\) 的分量标签；
- 交换 \(i,j\) 的对角反射将
  \(X_{ij}(x):=K_i(x)-K_j(x)\) 精确变为
  \(-X_{ij}(\rho x)\)。

对 \(q=x_i-x_j\)、\(v=e_i-e_j\) 和 \(H=\{q=0\}\)，格点仍分成
\[
x=r+nv+z,\qquad r\in\{0,e_i\},\quad z\in H.
\]
\(X_{ij}(x)\) 的全部自旋支撑层号仍包含于
\(\{q(x)-1,q(x),q(x)+1\}\)。因此同步来源的矩阵论证可以直接用于 \(X_{ij}\)。

具体地，对任一有限切向集，令 \(C_n\) 是同一奇偶类中滞后 \(nv\) 的协方差矩阵。普通平移与反射给 \(C_n=C_{-n}=C_n^{\mathsf T}\)。普通正性给
\[
-C_0\preceq C_1\preceq C_0.
\]
滞后 \(n\ge2\) 的中点反射把严格半侧的 \(X_{ij}\) 向量变为另一端的负向量，因此
\[
A_n:=-C_n\succeq0\qquad(n\ge2).
\]
对相邻 \(L\) 层的归一化和使用普通协方差正性，再取固定部分和后令 \(L\to\infty\)，得到
\[
\sum_{n=2}^\infty A_n
\preceq\tfrac12C_0+C_1\preceq\tfrac32C_0 .
\]
有限矩阵维数使该尾和绝对收敛。相应连续 Fourier 矩阵满足
\[
0\preceq\mathcal C(t)\preceq6C_0.
\]
矩阵 Parseval 允许各层采用不同系数向量。两个奇偶类以普通方差次可加性合并后，
\[
\operatorname{Var}\sum_xh_xX_{ij}(x)
\le12\sum_c
\operatorname{Var}\sum_{x_i-x_j=c}h_xX_{ij}(x).
\tag{SC6}
\]

再用
\(X_{12}=X_{13}-X_{23}\) 和第二次切片，把问题降到平行于
\((1,1,1)\) 的格点线。每个 \(X_{ij}\) 只含固定数目的最近邻键，故 (SC4) 使线上的绝对协方差由
\(C(1+|n-m|)^{-2}\) 控制。离散 Schur 估计与两次切片给
\[
\operatorname{Var}\sum_xh_xX_{ij}(x)\le C_V\|h\|_2^2.
\tag{SC7}
\]
这是真正对任意有限有符号 profile 的界。没有从前向 \(B_i-B_j\) 的方差界直接推出一个分量依赖平均的界；对 \(K_i-K_j\) 的反射与支撑宽度已在上面重新验证。

### 2.2 矩阵乘子和对称性

在二维空间 \(E=\operatorname{Ran}P\) 中工作。有限向量源可用两个独立的 \(X_{ij}\) 源展开，(SC7) 与方差次可加性给
\[
\mathbb E|Q(h)|^2\le M\|h\|_2^2 .
\tag{SC8}
\]
普通极化得到有界正自伴协方差算子。它与所有格点平移交换，所以 Fourier 变换后是一个本质有界的矩阵乘子
\[
F(k)=PF(k)P,\qquad 0\preceq F(k)\preceq MP
\quad\hbox{a.e. }k\in\mathbb T^3 .
\tag{SC9}
\]
Fourier 约定为
\[
C_Q(z)=\mathbb E[Q(0)Q(z)^{\mathsf T}]
=\int_{\mathbb T^3}e^{ik\cdot z}F(k)\,\frac{dk}{(2\pi)^3}.
\]

坐标符号反射不改变 \(Q\) 的分量，故 \(F\) 在每一个 \(k_i\) 中为偶函数，几乎处处成立。结合
\(C_Q(-z)=C_Q(z)^{\mathsf T}\)，这也使 \(F\) 可取实对称。坐标置换给
\[
F(\pi k)=U_\pi F(k)U_\pi^{\mathsf T}.
\tag{SC10}
\]
截至本节，所有乘子取值均只有几乎处处意义，尤其还没有定义 \(F(0)\)。

## 3. 轴向正谱的实际尾矩表示

固定轴 \(i\)。在反射平面 \(x_i=0\) 的实际 OS 商中，以
\[
\xi_\alpha=[Q_\alpha(2e_i)]
\]
为有限组向量；它们的所有自旋端点严格位于正侧。令 \(T_i\) 表示正向平移 \(e_i\)，则 \(0\le T_i\le I\)。

每个切向格点平移在同一 OS 商上是酉算子：它保持正半空间、与反射交换，且普通平移不变性保持内积。切向平移与 \(T_i\) 在柱函数核上交换，因而其有界延拓及谱测度交换。联合谱定理给一个有限的正矩阵测度
\(\mathsf M_i(d\lambda,dp_\perp)\) 于
\([0,1]\times\mathbb T^2\)，使
\[
C_Q(ne_i+z)
=\int\lambda^{\,n-4}e^{ip_\perp\cdot z}
 \,\mathsf M_i(d\lambda,dp_\perp),
\qquad n\ge4,\quad z_i=0.
\tag{SC11}
\]
这里的滞后四有精确来源：
\[
(\xi_\alpha,T_i^{\,n-4}U_z\xi_\beta)_\theta
=\mathbb E[Q_\alpha(-2e_i)Q_\beta((n-2)e_i+z)].
\]
本节只在一个轴的同一个 OS 空间里使用联合谱。

记 \(F\) 关于 \(k_i\) 的 Fourier 系数为
\[
c_n(p_\perp)
=\int_{-\pi}^{\pi}e^{int}F(t,p_\perp)\,\frac{dt}{2\pi}.
\]
由 (SC9)，\(\|c_n\|_\infty\le M\)。在 \(n=4\) 时，(SC11) 表明
\(\mathsf M_i\) 的切向投影测度正好为
\(c_4(p_\perp)\,dp_\perp/(2\pi)^2\)；因此它绝对连续，并有统一有界的正矩阵密度。

对有限矩阵分量作正测度分解／分离，得到对几乎处处 \(p_\perp\) 定义的正矩阵测度 \(\sigma_{p_\perp}\)，满足
\[
c_n(p_\perp)
=\int_{[0,1]}\lambda^{\,n-4}\sigma_{p_\perp}(d\lambda),
\qquad n\ge4,
\qquad
0\preceq\sigma_{p_\perp}([0,1])\preceq MP .
\tag{SC12}
\]
所有整数 \(n\) 可取同一个满测度集，因为它们可数。有限维矩阵测度的交叉分量由极化确定；正性由有限个基向量及一个可数稠密的极化族保留。
这些矩均为实矩阵，且给出 \(\sigma\) 的全部非负整数次矩；由 \([0,1]\) 上多项式的稠密性，其虚部测度为零，所以也可取实对称矩阵测度。

**零纤维范围。** (SC12) 只对几乎处处切向频率成立。即使联合测度具有绝对连续的切向投影，也不能直接在 \(p_\perp=0\) 使用一个任意选择的分解值。下面先从好纤维得到统一估计，再构造规范代表。

## 4. 一个带完整端点处理的谱引理

以下引理适用于固定有限维矩阵。用 \(I_E\) 表示 \(E\) 上的单位算子。

**引理。** 设 \(f(t)\) 为偶的实对称矩阵 \(L^\infty(\mathbb T)\) 函数，
\(\|f\|_\infty\le M\)。若其 Fourier 系数对 \(n\ge N\) 满足
\[
c_n=\int_{[0,1]}\lambda^{\,n-N}\sigma(d\lambda),
\qquad
0\preceq\sigma([0,1])\preceq M I_E,
\tag{SC13}
\]
则有一个在 \(0<|t|\le\pi\) 光滑的代表。写 \(s=1-\cos t\)，存在常数 \(a_N\) 和 \(b_{N,\delta}\)（后者另依赖 \(\delta>0\)），使
\[
f(t_2)-f(t_1)
\preceq a_NM(s_2-s_1)I_E
\quad(0<s_1\le s_2\le2),
\tag{SC14}
\]
以及
\[
\left\|\frac{\partial f}{\partial s}\right\|
\le b_{N,\delta}M
\quad(\delta\le s\le2,\ \delta>0).
\tag{SC15}
\]
该代表在 \(s\downarrow0\) 有有限的矩阵极限，范数仍不超过 \(M\)。

**证明。** 将 \(\sigma\) 分成 \([0,1/2)\) 与 \([1/2,1]\) 两部分，并在后者上定义
\[
\nu(d\lambda)=\lambda^{-N}\sigma(d\lambda).
\]
于是 \(\nu([1/2,1])\preceq2^NMI_E\)。

令 \(\Pi_\lambda\) 为圆周上 Fourier 系数
\(\lambda^{|n|}\) 的 Poisson 概率测度：
\[
\Pi_\lambda(dt)=
\frac{1-\lambda^2}{1-2\lambda\cos t+\lambda^2}\frac{dt}{2\pi}
\quad(0\le\lambda<1),
\qquad
\Pi_1=\delta_0.
\]
从测度 \(f(t)\,dt/(2\pi)\) 中减去
\(\int\Pi_\lambda\,\nu(d\lambda)\)。
余下的 \(|n|\ge N\) Fourier 系数是
\(\int_{[0,1/2)}\lambda^{|n|-N}\sigma(d\lambda)\)，其范数按
\(M2^{-(|n|-N)}\) 衰减。低于 \(N\) 的有限系数也由 \(C_NM\) 控制。因此余下测度具有偶的光滑密度 \(R(t)\)，并且
\[
\|R\|_\infty+\|\partial_sR\|_\infty\le C_NM.
\tag{SC16}
\]
这里可直接将 \(\cos(nt)\) 写为 \(T_n(1-s)\)，使用
\(\sup_{[-1,1]}|T_n'|\le n^2\)；
\(\sum_{n\ge N}n^2\,2^{-(n-N)}<\infty\)。

左边原测度与 \(R(t)\,dt/(2\pi)\) 都绝对连续，而 \(\lambda=1\) 会贡献正矩阵原子 \(\nu(\{1\})\delta_0\)。所以
\[
\nu(\{1\})=0.
\]
\(\lambda<1\) 的 Poisson 混合由 Tonelli 为绝对连续测度，不能产生另一个用来抵消该原子的奇异项。于是对 \(t\ne0\)，
\[
f(t)=R(t)+
\int_{[1/2,1)}
\frac{1-\lambda^2}{(1-\lambda)^2+2\lambda s}
 \,\nu(d\lambda).
\tag{SC17}
\]
这一步同时处理了正转移可能含有的端点 \(\lambda=0,1\)：零端点留在光滑余项，单位端点被实际 \(L^\infty\) 密度排除。

积分核关于 \(s\) 单调递减，且 \(\nu\) 为正矩阵测度。故其差是 Loewner 非正的，(SC16) 给 (SC14)。当 \(s\ge\delta>0\) 时，核及其 \(s\) 导数在 \(\lambda\in[1/2,1)\) 上一致有界，给出 (SC15) 和离零光滑性。

最后，正积分在 \(s\downarrow0\) 时单调增加。由于 (SC17) 的连续代表在 \(s>0\) 仍满足 \(\|f\|\le M\)，而 \(R\) 有界，这个正矩阵积分保持有界，因而具有有限极限。由单调收敛，也等于在积分核中取 \(s=0\) 的值。代表因此连续延到 \(s=0\)，其范数界从 \(s>0\) 保留。证毕。

## 5. 矩阵单调性、规范代表和本质角极限

### 5.1 从好纤维到内部的联合代表

由 (SC12) 与引理，三个轴都满足同一个常数 \(\gamma<\infty\) 的上侧 Loewner 控制。利用逐坐标偶性，在
\[
s_i=1-\cos k_i,\qquad 0<s_i<2
\]
的立方体内部，将 \(F\) 视为矩阵 \(L^\infty\) 函数。对几乎处处其他坐标，
\[
F(s_1,\ldots,t_i,\ldots,s_3)
-F(s_1,\ldots,s_i,\ldots,s_3)
\preceq\gamma(t_i-s_i)P
\quad(s_i\le t_i).
\tag{SC18}
\]
同时，在 \(s_i\ge\delta>0\) 的区域，
\[
\|\partial_{s_i}F\|\le C_\delta
\tag{SC19}
\]
是统一于其他频率的弱导数界。

在内部紧矩形上，各偏导数都为 \(L^\infty\)，因而存在唯一的局部 Lipschitz 联合代表。也可不用任何边界 Sobolev 结论：先在更大内部矩形卷积，(SC19) 给所有卷积函数共同的 Lipschitz 常数；局部一致子极限与原函数几乎处处相等，唯一性由连续性得到。

以后 \(F\) 取这个内部代表。通过连续性，(SC18) 对所有内部坐标成立。定义
\[
\mathcal G(s)=F(s)-\gamma(s_1+s_2+s_3)P.
\tag{SC20}
\]
它在每个坐标中 Loewner 单调不增，且在整个内部一致有界。

### 5.2 零坐标面的极限与连续性

当某些坐标趋向零、其余坐标固定为正值时，
\(\mathcal G\) 沿被压低的坐标单调增加，保持有界。
因此存在唯一矩阵极限。具体地，对任何实向量 \(a\)，
\(a^{\mathsf T}\mathcal G a\) 有同一个有界单调上确界；极化确定矩阵。沿共同的 \(\varepsilon\downarrow0\) 取极限是该偏序中的 cofinal 选择，所以不是依赖路径的迭代极限。

在非零坐标的一个固定小邻域内，(SC19) 的常数与趋零坐标无关，故上述极限仍对非零坐标局部 Lipschitz。坐标 \(s_i=2\) 的面由同一高端统一界直接连续延拓。于是得到整个闭立方体 \([0,2]^3\) 的规范代表。

为明确其边界连续性，设边界点的零坐标集合为 \(J\)。先把附近点的非零坐标移到边界点的固定值；(SC19) 将误差控制为这些位移的常数倍，常数不依赖 \(J\) 中的小坐标。再在 \(J\) 中用单调夹逼：
\[
\mathcal G(\varepsilon\boldsymbol1_J,s_{J^c})
\preceq
\mathcal G(t_J,s_{J^c})
\preceq
\mathcal G(0_J,s_{J^c})
\quad(0<t_j\le\varepsilon).
\]
两端之差正且其迹趋于零，所以算子范数趋于零。这证明任意方式接近该边界点时都连续。

特别地，完整角极限
\[
F_0:=\lim_{s\to0,\ s_i>0}F(s)
\tag{SC21}
\]
存在，并是由原来的几乎处处乘子唯一确定的连续延拓值。所有 Loewner 关系、范数界和对称性都保留至边界。通过逐坐标偶性及周期性，这给 \(F\) 一个圆环 \(\mathbb T^3\) 上的连续代表。

**这不是给坏零纤维指定谱测度。** 从始至终，谱分解只在好纤维中使用；边界值由统一内部估计和矩阵单调极限确定。以后任何 \(F(0,\ldots)\) 都指这一规范代表。

### 5.3 接触候选和正的矩阵缺陷

由 (SC10) 与 (SC21)，\(F_0\) 与所有坐标置换交换，且 \(F_0=PF_0P\)。一个对所有置换不变的实对称三阶矩阵具有相等对角项及相等非对角项；在 \(\operatorname{Ran}P\) 上因此是标量：
\[
F_0=\kappa P,\qquad 0\le\kappa\le M .
\tag{SC22}
\]
定义
\[
\mathcal D(k)
=\kappa P-F(k)+\gamma\sum_r(1-\cos k_r)P
=\mathcal G(0)-\mathcal G(s).
\tag{SC23}
\]
则
\[
\mathcal D(k)\succeq0
\]
对所有 \(k\) 成立。以后将利用这个正性，把有限个差分极化控制提升为整个二维矩阵控制；不能仅对某个矩阵元素作此推断。

## 6. 对角切片的反向比较与两个 alias

### 6.1 负的非相邻协方差

固定 \(i\ne j\)，令 \(a_{ij}=e_i-e_j\) 为分量空间中的向量，
\(f_{ij}(k)=a_{ij}^{\mathsf T}F(k)a_{ij}\)。
格点方向记为
\[
v=e_i-e_j,\qquad w=e_i+e_j,\qquad e_\ell
\]
其中 \(\ell\) 是第三坐标。子格
\[
\Lambda=\{nv+mw+ze_\ell:n,m,z\in\mathbb Z\}
\]
在 \(\mathbb Z^3\) 中的指标是二。

令 \(H_{ij}(\theta,\phi,\eta)\) 为 \(X_{ij}\) 限制在该子格后的普通协方差密度，变量分别对偶于 \(v,w,e_\ell\)。它有界且非负。对于关于 \(\theta\) 的 Fourier 系数 \(c_n(\phi,\eta)\)，对角反射的完整切向矩阵负性给
\[
c_n(\phi,\eta)\le0\quad(n\ge2)
\tag{SC24}
\]
几乎处处成立。

这里的逐纤维符号可直接从实际矩阵形式得到：固定 \(n\ge2\)，对任意有限切向 profile，滞后 \(nv\) 的二次型非正。它是有界切向卷积算子，因此其 Fourier 乘子非正。对可数个 \(n\) 取公共满测度集。普通协方差与反射还给
\[
c_n=c_{-n}\in\mathbb R,\qquad
|c_1|\le c_0,\qquad 0\le c_0\le C M.
\]

对一个好纤维，\(H_{ij}\ge0\) 的 Fejér 平均在 \(\theta=0\) 非负。令 \(b_n=-c_n\ge0\)，先保留任意固定部分和再取 Fejér 阶数趋向无穷，得到
\[
\sum_{n=2}^\infty b_n
\le\tfrac12c_0+c_1\le\tfrac32c_0 .
\]
故该纤维的 Fourier 级数绝对收敛，给连续代表，且
\[
\begin{aligned}
H_{ij}(\theta,\phi,\eta)-H_{ij}(0,\phi,\eta)
&=2c_1(\cos\theta-1)
  +2\sum_{n\ge2}b_n(1-\cos n\theta)\\
&\ge-C_D(1-\cos\theta).
\end{aligned}
\tag{SC25}
\]
\(C_D\) 统一于好切向纤维。这里负尾的非相邻符号已经足够；不需要额外假定减去接触项后的普通或 OS 正性。

### 6.2 精确双 alias

Fourier 变量关系为
\[
\theta=k_i-k_j,\qquad \phi=k_i+k_j,\qquad \eta=k_\ell .
\]
两个逆像相差 \(\pi(e_i+e_j)\)。因此
\[
\begin{aligned}
H_{ij}(\theta,\phi,\eta)
=\frac12\bigg[
&f_{ij}\!\left(\frac{\phi+\theta}{2},
              \frac{\phi-\theta}{2},\eta\right)\\
+&f_{ij}\!\left(\frac{\phi+\theta}{2}+\pi,
              \frac{\phi-\theta}{2}+\pi,\eta\right)
\bigg],
\end{aligned}
\tag{SC26}
\]
其中显示的前两个坐标对应 \(i,j\)，各坐标按 \(2\pi\) 取模。
因子 \(1/2\) 是指标二的归一化，两个项都必须保留。可由对每个 \(nv+mw+ze_\ell\) 的 Fourier 系数直接验证本式。

(SC26) 起初几乎处处成立。§5 已构造连续的 \(F\) 代表，所以其右端是 \((\theta,\phi,\eta)\) 的连续函数。对几乎处处好 \((\phi,\eta)\)，它与 §6.1 的连续 \(\theta\) 代表几乎处处相等，故对所有 \(\theta\) 相等。于是 (SC25) 对一个满测度的切向集合成立于连续右端；再以连续性扩到所有切向频率。

尤其可以合法令 \(\phi=0\)。等价的显式操作是取非零好 \(\phi_n\to0\)，先在每个好纤维应用 (SC25)，再用 §5 的规范角极限和高端连续性取极限。本稿没有在 \(\phi=0\) 直接选择一个不受控制的原始谱分解值。

### 6.3 高 alias 的二次代价

令 \(\theta=2t,\phi=0\)，先取 \(0\le t\le\pi/2\)。逐坐标偶性与周期性将 (SC26) 化为
\[
H_{ij}(2t,0,\eta)
=\frac12\left[
f_{ij}(t,t,\eta)+f_{ij}(\pi-t,\pi-t,\eta)
\right],
\tag{SC27}
\]
而
\[
H_{ij}(0,0,\eta)
=\frac12\left[
f_{ij}(0,0,\eta)+f_{ij}(\pi,\pi,\eta)
\right].
\]

高 alias 的两个坐标满足
\(1-\cos(\pi-t)=2-(1-\cos t)\ge1\)。
因此 (SC15)、(SC19) 在这些坐标给出
\[
\left|
f_{ij}(\pi-t,\pi-t,\eta)
-f_{ij}(\pi,\pi,\eta)
\right|
\le C_A(1-\cos t),
\tag{SC28}
\]
常数统一于第三坐标，包括其零面值。这里需要关于 \(s=1-\cos k\) 的高端 Lipschitz 界；只有关于角度的粗一阶 Lipschitz 界会给 \(O(t)\)，不足以得到本稿目标。

由 (SC25)、(SC27)、(SC28)，以及
\(1-\cos 2t\le4(1-\cos t)\)，有
\[
f_{ij}(t,t,\eta)-f_{ij}(0,0,\eta)
\ge-C(1-\cos t).
\]
另一方面，(SC18) 给同一差值的上界
\(C(1-\cos t)\)。因此
\[
\left|
f_{ij}(t,t,\eta)-f_{ij}(0,0,\eta)
\right|
\le C(1-\cos t).
\tag{SC29}
\]
当 \(t\ge\pi/2\) 时，\(1-\cos t\ge1\)，有界性直接给同类估计，故本式扩至 \(0\le t\le\pi\)。

### 6.4 控制两个独立坐标，保留第三坐标

对任意角度 \(k_i,k_j\)，由偶性可取其绝对值在 \([0,\pi]\)，令
\(t=\max(|k_i|,|k_j|)\)。对修正函数
\(\mathcal G\) 分别比较 \((0,0)\)、\((k_i,k_j)\) 与 \((t,t)\)，使用 (SC29)，得到
\[
\left|
a_{ij}^{\mathsf T}
\big[F(k_i,k_j,k_\ell)-F(0,0,k_\ell)\big]
a_{ij}
\right|
\le C\big[(1-\cos k_i)+(1-\cos k_j)\big].
\tag{SC30}
\]
证明中的比较是 Loewner 单调性在该极化上的标量比较；第三坐标完全固定，常数与其值无关。

更适合下一节使用的形式是
\[
\begin{aligned}
0\le
a_{ij}^{\mathsf T}
\big[\mathcal D(k)-\mathcal D(k_\ell e_\ell)\big]
a_{ij}
\le C(s_i+s_j).
\end{aligned}
\tag{SC31}
\]
左端的非负性由 \(\mathcal G\) 的单调性保证。

## 7. 第三坐标与全矩阵余项

(SC30) 对一个极化只控制其自身两个坐标；下面补足第三坐标，避免留下未估计的轴向函数。

先取 \(k=t e_\ell\)。另外两个极化
\(a_{i\ell},a_{j\ell}\) 各自的坐标对都包含 \(\ell\)，且它们的第三坐标为零。因此对它们应用 (SC30)，再用 (SC23)，得到
\[
a_{i\ell}^{\mathsf T}\mathcal D(te_\ell)a_{i\ell}
+a_{j\ell}^{\mathsf T}\mathcal D(te_\ell)a_{j\ell}
\le C(1-\cos t).
\tag{SC32}
\]
两个向量在 \(E\) 中张成一个固定框架，具体有
\[
a_{i\ell}a_{i\ell}^{\mathsf T}
+a_{j\ell}a_{j\ell}^{\mathsf T}\succeq P.
\]
事实上左端减去 \(P\) 恰为
\(\tfrac13(e_i+e_j-2e_\ell)(e_i+e_j-2e_\ell)^{\mathsf T}\)，所以这是明确的正矩阵恒等式。
因为 \(\mathcal D\succeq0\)，
\[
\|\mathcal D(te_\ell)\|
\le\operatorname{tr}_E\mathcal D(te_\ell)
\le C(1-\cos t).
\tag{SC33}
\]

对一般 \(k\)，先用 (SC31)，再用 (SC33)，得到对每一个 \(i\ne j\)
\[
0\le a_{ij}^{\mathsf T}\mathcal D(k)a_{ij}
\le C(s_1+s_2+s_3).
\]
任选两个独立的差分极化，再次利用相同框架不等式和
\(\mathcal D\succeq0\)，可得
\[
0\preceq\mathcal D(k)
\preceq C(s_1+s_2+s_3)P.
\tag{SC34}
\]
由 (SC23)，这证明
\[
\|F(k)-\kappa P\|
\le C\sum_r(1-\cos k_r)
\]
对规范连续代表的所有 \(k\) 成立，因而特别在原来几乎处处意义下成立。

Parseval 与普通 Cauchy–Schwarz 随即给
\[
\begin{aligned}
\left|\langle h,(C_Q-\kappa P\delta)g\rangle\right|
&\le C\int_{\mathbb T^3}
 \left[\sum_r(1-\cos k_r)\right]
 |\widehat{Ph}(k)|\,|\widehat{Pg}(k)|
 \,\frac{dk}{(2\pi)^3}\\
&\le C' D(Ph)^{1/2}D(Pg)^{1/2}.
\end{aligned}
\tag{SC35}
\]
因为 \(D\) 的乘子为 \(2\sum_r(1-\cos k_r)\)，这里只改变绝对常数。这就是 (SC3)。不同源 \(h,g\) 的双形式已经得到，没有将二次型结论不经极化地套用于不相同 profile。

## 8. 正接触系数的有限条件方差证明

这一节不依赖上述谱单调性或 alias 论证。它给一个实际局部有限能量下界。

令 \(A=\sum_e\alpha_e\sigma_{e^-}\sigma_{e^+}\) 为任意有限实键源，并置
\[
v_*=\operatorname{sech}(6\beta_c)^2.
\]
每个格点至多有六个邻居，所以任一单自旋在给定其余自旋后的条件方差不小于 \(v_*\)。

取所有带非零系数边的奇子格端点所组成的有限集 \(O\)。条件于 \(O\) 外的全部自旋，这些奇自旋相互独立，因为最近邻图在同一奇偶子格内没有边。写
\[
A=\sum_{y\in O}\sigma_y S_y,\qquad
S_y=\sum_{x\sim y}\alpha_{\{x,y\}}\sigma_x .
\]
条件方差与全方差公式给
\[
\operatorname{Var}A
\ge v_*\sum_{y\in O}\mathbb E[S_y^2].
\]
对每个 \(S_y\)，再条件于它涉及的有限偶子格邻居之外的所有自旋。该有限偶子格集内同样没有边，故
\[
\mathbb E[S_y^2]
\ge
\mathbb E\operatorname{Var}
 (S_y\mid\hbox{该有限偶集合之外})
\ge v_*\sum_{x\sim y}\alpha_{\{x,y\}}^2.
\]
每条边有唯一奇端点，因此
\[
\boxed{
\operatorname{Var}A
\ge v_*^2\sum_e\alpha_e^2.
}
\tag{SC36}
\]
所有条件集合都是有限的；只用了该实际 Gibbs 态的有限 DLR 条件分布，不需要关于整个无限奇偶子格条件独立性的额外断言。

对实的有限 \(h=Ph\)，
\[
Q(h)=\sum_{x,i}\alpha_{x,i}B_i(x),
\qquad
\alpha_{x,i}=\frac{h_i(x)+h_i(x+e_i)}2.
\]
因此 (SC36) 在 Fourier 空间给普通矩阵下界
\[
F(k)\succeq
v_*^2\,P\,
 \operatorname{diag}\!\left(
 \cos^2\frac{k_1}2,
 \cos^2\frac{k_2}2,
 \cos^2\frac{k_3}2
 \right)P
\quad\hbox{a.e. }k.
\tag{SC37}
\]
复源由实虚部分分别应用同一方差界得到。这个乘子不等式可以由任意有限 profile 的正二次型及 Fourier 密度得到，无需评估一个原始零纤维。

现在使用 §5 已合法构造的连续代表，在 \(k\to0\) 取极限，得到
\[
\kappa P\succeq v_*^2P,
\qquad
\kappa\ge\operatorname{sech}(6\beta_c)^4>0.
\tag{SC38}
\]
这完成 (SC2) 的正系数部分。

## 9. 与已有条件桥的接口

若独审批准上述候选证明，则
[dirichlet-fusion-transfer.md](dirichlet-fusion-transfer.md) 的假设 (HQ) 将由 (SC3) 在实际格点模型中满足。该桥已经把以下推论的过滤、cutoff、双端插值及点测试全部写出：

\[
|\nabla_x^m\nabla_y^n C_Q(x,y)|
\le C_{m,n}(1+|x-y|_\infty)^{-5-m-n},
\]
\[
|\nabla_x^m\operatorname{Cov}(Q_i(x),B_j(y))|
\le C_m(1+|x-y|_\infty)^{-7/2-m}
\]
对所有固定差分阶数和方向成立。高阶点测试需
\(s\ge\max(m,n)+3\)，不能沿用普通 \(\ell^2\) 版本的四阶 cutoff 参数。

直接的反射间隙接口也很简单：对原生反射 \(\theta\)，若 \(Q(h)\) 的全部自旋端点严格在正半空间，(SC5) 使反射 profile 的锚点支集与原支集分离，\(\kappa P\delta\) 接触准确为零。实际 RP 和 (SC3) 因而给
\[
0\le\|Q(h)\|_\theta^2\le C D(Ph).
\tag{SC39}
\]
这仍是上界；(SC38) 的普通接触正幅度没有提供正间隙中的正范数下界。

共同中心的 \(Q\) 与共同前向锚点的 \(d_{ij}=B_i-B_j\) 继续区分：
\[
B_i(x)=K_i(x)+\tfrac12[B_i(x)-B_i(x-e_i)].
\]
差分余项需要自己的混合响应估计，不能仅由 (SC2) 消去。本稿不将新指数自动归给 outgoing 定义。

本稿的对象是实际普通二阶键协方差；它没有证明应力张量的非零连续归一化、度量 Ward 恒等式、算符混合的完整系数、非 Gaussian 固定幂极限或原题的特殊共形部分。

## 10. 高风险点、失败路线与独审入口

以下是本次独立探索中明确排除的短路；它们也是复核本稿时应优先检查的位置。

1. **不能从前向方差界直接交换分量依赖平均。** §2 对 \(K_i-K_j\) 重做了反射符号、宽度一及两次切片；没有假定各分量平均与 \(P\) 交换。
2. **坐标偶性不等于正谱。** §3 使用实际正转移的 \([0,1]\) 谱。只有实对称收缩的 \([-1,1]\) 谱会允许靠近 \(-1\) 的高频峰，不能给 §4 的统一高 alias 控制。
3. **非负 Fourier 系数也不替代 Hausdorff 尾矩。** 例如有界的 \(1+\varepsilon\cos Nt\) 具有非负孤立高阶系数，但关于 \(s=1-\cos t\) 的所需修正常数随 \(N^2\) 增长；不能从有界性和逐系数符号取得统一轴向单调修正。§4 用到了整个正矩序列。
4. **必须排除 \(\lambda=1\) 的谱原子。** 它不是可以随手略去的端点；(SC17) 前通过实际 \(L^\infty\) 密度与正 Poisson 原子完成排除。切向零纤维仍保持“未指定”状态，直到 §5 的规范延拓。
5. **原始 a.e. 分解不能直接取零纤维。** §5.2 以矩阵单调夹逼、非零坐标的统一 Lipschitz 界和迹控制证明完整边界连续性；§6.2 才把对角比较传到 \(\phi=0\)。
6. **两个 alias 和 \(1/2\) 缺一不可。** 高 alias 的差值不自动为零；(SC28) 用轴向高端的 \(s\)-正则性将其控制为二次量级。
7. **一个极化不能控制第三坐标或整个矩阵。** (SC31) 保留第三轴函数；§7 用另外两个极化和正矩阵 \(\mathcal D\) 的框架／迹不等式补完。
8. **接触正下界不等于分离范数正下界。** §8 的两次有限条件方差只约束普通协方差，接触在 §9 的严格反射间隙中消失。
9. **条件桥的逻辑升级须等待独审。** 本稿没有改写旧的条件稿、状态或索引。若发现任何真实缺口，应保留已经证明的轴谱、规范代表、alias 或有限条件方差引理，并准确指出失败的连接；不能因论坛报告有 review 标签而跳过这一检查。

本稿的非平凡新长链集中在 §§3–7；§8 为独立的短局部证明。缓存保留同步主稿、同步独审和原论坛报告，便于逐项复核来源与推导。
