# 高阶法向估计的联合解析扩展

**第八批接续。** [contact-transfer.md](contact-transfer.md) 已独立证明任意既有固定幂 law 子列的全部高阶 connected 接触消去，因此本稿 §10 的任意正四探针检测现可移除额外 (P)／无接触前提。完整有限代数及碰撞管预算见 [review-pair-fusion.md](review-pair-fusion.md)。本稿原来的条件证明和历史量词保留。

日期：2026-10-07。固定原题的三维最近邻、零场、临界自由态。本文从实际格点反射出发，不输入连续旋转、CFT、应力张量或点态 OPE。

**状态。** 已由 [独立复核](review-normal-extension.md) 批准：沿任一已有实际固定幂场 law 子序列，各阶 Schwinger 核在整个 \(\operatorname{Conf}_n\) 上有唯一实解析代表；实际归一化格点点核也沿同一序列在全部离对角紧集上局部一致收敛。证明先处理原生 cut 满秩开集，再以保持正解析半径的三圆传播处理所有投影重合构型。所需输入是已有实际 law 子序列，不必先证明全尺度 (P)。原题的非零固定幂全序列极限、非高斯性、旋转及特殊共形部分仍未解决。

## 1. 输入只需已有实际 law 子序列

记
\[
\Phi_a(f)=c\,a^{3-\Delta}\sum_{z\in\mathbb Z^3}\sigma_z f(az),
\qquad
s_{n,a}(az_1,\ldots,az_n)
=c^n a^{-n\Delta}\left\langle\prod_{\ell=1}^n\sigma_{z_\ell}\right\rangle.
\tag{E1}
\]
固定 \(c>0\)、\(\Delta\)，设在某个指定序列 \(a_j\downarrow0\) 上，
\(\Phi_{a_j}\Rightarrow\Phi\) 于 \(\mathcal S'(\mathbb R^3)\)。
所有结论沿同一个序列；不重选指数、幅度或待识别的点态子列。

[review-neighbor-moment.md](review-neighbor-moment.md) 的实际 GHS／方差桥给全部 Schwartz 混合矩及完整 Schwinger 分布的收敛：
\[
S_{n,a}(F)=a^{3n}\sum_Zs_{n,a}(aZ)F(aZ)
\longrightarrow S_n(F).
\tag{E2}
\]
[two-point-upgrade.md](two-point-upgrade.md) §7 从同一个 law 序列的固定探针方差界、块重叠计数和 MMS 得到：对每个固定 \(0<\rho<R<\infty\)，存在 \(B_{\rho,R}<\infty\)，使充分小的该序列 mesh 满足
\[
\boxed{\quad
c^2a^{-2\Delta}G(z)\le B_{\rho,R},
\qquad \rho\le |az|_\infty\le R.
\quad}
\tag{E3}
\]
这里没有把任意稀疏序列的方差界插值到未受控尺度。

因此本文甚至不必先假定全尺度幂上界
\[
G(z)\le C_G(1+|z|_\infty)^{-2\Delta}.
\tag{P}
\]
(P) 仍是本单元已经研究的强紧性充分输入，且给以下常数的显式幂律形式；但对固定分离几何的正则性，(E3) 已足够。

对任意 \(K\Subset\operatorname{Conf}_n(\mathbb R^3)\)，真实 Wick 上界和 (E3) 给
\[
\sup_{\substack{a=a_j\text{ sufficiently small}\\aZ\in K}}
|s_{n,a}(aZ)|\le C_K.
\tag{E4}
\]
偶数阶的 Wick 证明包括重复标签，见 [scalar-contact.md](scalar-contact.md) §2；这里只在 \(K\) 上使用，故不同外标签的物理距离有正下界。奇数阶为零。
将 (E4) 对紧支撑测试求和，并用 (E2)，得到每个 \(S_n\) 在 \(\operatorname{Conf}_n\) 上的 \(L^\infty_{\rm loc}\) 代表。这个局部结论不需要先排除稀疏序列可能存在的碰撞对角质量。

## 2. 全柱函数的原生对角正收缩

取不计整体正负的九个原生法向
\[
\mathcal V=
\{e_1,e_2,e_3,\ e_1\pm e_2,\ e_1\pm e_3,\ e_2\pm e_3\}.
\tag{E5}
\]
正负取向均可使用。坐标法向的全柱函数正收缩已经在
[normal-regularity.md](normal-regularity.md) §2 证明。这里独立补上对角法向；其有限几何也见已提交邻 unit 的
[tangent-constraint.md §2](https://github.com/TheorySwampland/ising-model/blob/d61b33ea525c15c8392e678a069a67374d2029d7/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/tangent-constraint.md)，blob 为 \(895db6a7534b8cf2d905f2a48ba454969a0796b2\)。

令 \(v=e_i+\varepsilon e_j\)，\(\varepsilon=\pm1\)。对每个整数 \(h\)，
\[
B_h=\{z:v\cdot z=h\},\qquad
\theta_hz=z+(h-v\cdot z)v
\tag{E6}
\]
是保持 \(\mathbb Z^3\) 与最近邻边的欧氏反射。准确地说，\(|v|^2=2\)，平移 \(z\mapsto z+v\) 使层号 \(v\cdot z\) 增加二。

在关于 \(B_h\) 对称的有限自由域中，最近邻边使层号至多变化一，所以两个严格半侧间没有直接边。给定 \(B_h\) 的全部自旋后两侧独立，且条件分布互为镜像。对闭正半侧的任意复柱函数 \(F\)，
\[
\langle(\Theta_hF)F\rangle
=\mathbb E\left|\mathbb E(F\mid\sigma_{B_h})\right|^2\ge0.
\tag{E7}
\]
选对称自由域穷尽全格点，有限自旋偶矩的 GKS 体积单调性及奇矩为零使极限是同一个临界自由态。这里只有固定柱函数矩的 passage，没有推断无限半空间的条件独立性。

在 \(B_0\) 的正反射商上，令 \(U_v\) 平移全部支撑点一个 \(v\)。反射与平移给
\[
(U_vF,G)_\theta=(F,U_vG)_\theta,\qquad
\|U_v^kF\|_\theta^2=(F,U_v^{2k}F)_\theta,\qquad
\|U_v^kF\|_\theta\le\|F\|_{L^2}.
\tag{E8}
\]
由反射 Cauchy–Schwarz 的反复加倍，
\[
\|U_vF\|_\theta
\le\|F\|_\theta^{1-2^{-r}}
\|F\|_{L^2}^{2^{-r}}
\longrightarrow\|F\|_\theta.
\]
零范数情形先由一次 Cauchy–Schwarz 得 \(U_vF\) 仍为零范数。因此 \(U_v\) 下降到商并延拓为有界自伴收缩。

其正性来自另一个**穿点**平面 \(B_1\)：
\[
\theta_1(z+v)=\theta_0z,
\qquad z\cdot v\ge0.
\]
\(U_vF\) 的支撑层号至少为二，确在 \(B_1\) 的闭正半侧。因此
\[
(F,U_vF)_\theta
=\langle(\Theta_1U_vF)(U_vF)\rangle\ge0,
\qquad
\boxed{0\le T_v\le I.}
\tag{E9}
\]
不需要对角中键面的未知反射正性。

这个算子作用于全部半空间柱函数，而不是只作用于单个离轴二点数列。下面可容纳反射后不落在同一层的任意分离点组，因而不出现把奇层截面误当偶层的问题。

## 3. 严格 cut 给出分布意义的全阶纯方向界

对 \(X=(x_1,\ldots,x_n)\in\operatorname{Conf}_n\)，若存在非空真子集 \(B\subset\{1,\ldots,n\}\) 及 \(v\in\pm\mathcal V\)，使
\[
\gamma_{v,B}(X):=
\min_{j\in B}v\cdot x_j-\max_{i\notin B}v\cdot x_i>0,
\tag{E10}
\]
称 \((v,B)\) 为严格 cut。定义常向量
\[
q_{v,B}=(\mathbf1_{\{j\in B\}}v)_{j=1}^n
\in\mathbb R^{3n}.
\tag{E11}
\]
沿 \(+q_{v,B}\) 平移就是将高投影块向外移。

固定一个小邻域 \(U\Subset\operatorname{Conf}_n\)，使 (E10) 在其上至少为 \(\gamma>0\)，且所有组内物理点距至少为 \(\rho>0\)。取任何 \(aZ\in U\)。令
\[
h=\max_{i\notin B}v\cdot z_i,\quad
L=\left\lfloor
\frac{\min_{j\in B}v\cdot z_j-h}{d_v}
\right\rfloor,\qquad d_v=|v|^2\in\{1,2\}.
\tag{E12}
\]
平移反射面到层零，将低块反射成正半空间点态 \(F_a\)，将高块减去 \(Lv\) 成为 \(G_a\)。此时真实相关精确为
\[
s_{n,a}(aZ)=(F_a,T_v^LG_a)_\theta.
\tag{E13}
\]
对角 \(v\) 是 primitive，故整数 \(h\) 可由格点平移实现；(E12) 的余层可以是零或一，两者都在闭正半侧。

充分小 mesh 时 \(aL\ge\gamma/(2d_v)\) 且 \(L\ge8\)。置
\(k=\lfloor L/4\rfloor\)。正谱给任意整数 \(m\ge1\)
\[
\left|a^{-m}\Delta_{a q_{v,B}}^m s_{n,a}(aZ)\right|
\le
\left(\frac{2m}{eaL}\right)^m
\|T_v^kF_a\|_\theta\|T_v^kG_a\|_\theta.
\tag{E14}
\]
这是精确谱差分，不要求 \(ma\ll\gamma\)。

反射范数中的同侧标签距至少为 \(\rho\)，异侧距至少为 \(2ka\)。
后者对对角法向也成立，因为反射两侧的层号差至少 \(2kd_v\)，而
\(|v|_1=d_v\)。
所有这些反射点还落在依 \(U\) 的一个固定有界物理区域中，与 \(m\) 无关。
因此 (E3) 与 \(2ka\ge aL/4\) 给
\[
\|T_v^kF_a\|_\theta^2
\le(2p-1)!!\,B_{\delta,R_U}^{p},\qquad
\|T_v^kG_a\|_\theta^2
\le(2q-1)!!\,B_{\delta,R_U}^{q},
\tag{E15}
\]
其中 \(p+q=n\)、\(\delta=\min\{\rho,\gamma/(8d_v)\}>0\)。
点规范 \(a^{-2p\Delta}\) 已在 (E3) 的二点因子中精确抵消。
故有常数 \(C_U,A_U<\infty\)，不依赖 \(a,m\)，使
\[
\boxed{\quad
\left|a^{-m}\Delta_{a q_{v,B}}^m s_{n,a}(aZ)\right|
\le C_U A_U^m m!.
\quad}
\tag{E16}
\]

现在才把它传到分布。对 \(\varphi\in C_c^\infty(U)\)，格点分部求和精确给
\[
S_{n,a}\!\left(a^{-m}\Delta_{-a q_{v,B}}^m\varphi\right)
=a^{3n}\sum_Z\varphi(aZ)
\,a^{-m}\Delta_{a q_{v,B}}^m s_{n,a}(aZ).
\tag{E17}
\]
左侧测试函数趋于 \((-1)^mD_{q_{v,B}}^m\varphi\) 于 Schwartz 拓扑；完整核的共同半范数界使移动测试可以代入 (E2)。右侧由 (E16) 控制，Riemann 和趋于 \(\|\varphi\|_{L^1}\)。因此
\[
\boxed{\quad
D_{q_{v,B}}^mS_n\in L^\infty(U),\qquad
\|D_{q_{v,B}}^mS_n\|_{L^\infty(U)}
\le C_UA_U^m m!.
\quad}
\tag{E18}
\]
这里确实先得到弱导数；没有事先选择未涂抹高阶核的连续代表。

令 \(t_i=(e_i,\ldots,e_i)\) 为总平移方向。格点总平移不变性及 (E2) 给
\[
D_{t_i}S_n=0,
\quad\text{从而 }D_{t_i}^mS_n=0\quad(m\ge1).
\tag{E19}
\]

## 4. 纯方向阶乘界如何严格控制混合导数

下面给初等 Fourier 引理。它也说明本次结论强于把不同分组的估计形式相乘。

**引理 4.1。** 设 \(f\in L^\infty(V)\)，\(V\subset\mathbb R^d\) 开。若在 \(V\) 上，对某个常向量基 \(b_1,\ldots,b_d\) 有
\[
\|D_{b_i}^m f\|_{L^\infty(V)}
\le C A^m m!,\qquad i=1,\ldots,d,\quad m\ge0,
\tag{E20}
\]
导数按分布理解，则 \(f\) 在 \(V\) 上有唯一实解析代表。
在较小紧盒上存在 \(C',A'\)，使全部混合经典导数满足
\[
\|\partial^\beta f\|_\infty
\le C'(A')^{|\beta|}|\beta|!.
\tag{E21}
\]

**证明。** 线性换坐标，把 \(D_{b_i}\) 化为坐标纯导数。选嵌套盒 \(Q\Subset Q'\Subset V\)。
对每个 \(N\ge1\)，可选 \(0\le\chi_N\le1\)，等于一于 \(Q\)、支撑于 \(Q'\)，并使
\[
\|\partial^\eta\chi_N\|_\infty
\le (C_\chi N)^{|\eta|},\qquad |\eta|\le N.
\tag{E22}
\]
一个完整构造是：把较大中间盒的示性函数与 \(N\) 个支撑半径为 \(\delta/N\) 的同一个非负单位质量光滑核卷积。总扩散半径为 \(\delta\)，保证上述支撑和等于一区域；将每一次导数放到不同的卷积因子上，恰给 (E22)。这个 cutoff 随 \(N\) 变化，未假设存在紧支撑解析 cutoff。

置 \(u_N=\chi_Nf\)。沿单个坐标的 Leibniz 公式只使用已经受控的纯导数，因此
\[
\|\partial_i^N u_N\|_{L^1}
\le C_0\sum_{r=0}^N {N\choose r}
(C_\chi N)^{N-r}A^r r!
\le C_1(C_2N)^N.
\tag{E23}
\]
同时 \(\|u_N\|_{L^1}\le C_1\)。Fourier 分部积分及
\(\max_i|\xi_i|\ge|\xi|/\sqrt d\) 给
\[
|\widehat u_N(\xi)|
\le C_1\min\left\{1,
\left(\frac{C_3N}{|\xi|}\right)^N\right\}.
\tag{E24}
\]
给定 \(|\beta|=m\)，取 \(N=m+d+1\)。在半径 \(C_3N\) 内外分别积分 (E24)，得到
\[
\int_{\mathbb R^d}|\xi|^m|\widehat u_N(\xi)|\,d\xi
\le C_4(C_5N)^{m+d}.
\tag{E25}
\]
Fourier 反演于是给 \(Q\) 上的全部 \(m\) 阶连续经典导数。
不同 \(N\) 的代表在 \(Q\) 上均等于同一个分布，故彼此一致。
由于 \(d\) 固定，
\[
(C_5(m+d+1))^{m+d}\le C_6C_7^m m!,
\]
得到 (E21)。这也是通常实解析性的 Taylor 余项判据。∎

**部分变量版本。** 如果只控制一个 \(k\) 维常子空间的基，在其余变量作参数的乘积盒上，以上证明可按 Fubini 对几乎处处参数切片使用，所有常数保持统一。因此在任何该子空间向量 \(w\) 上仍有
\[
\|D_w^m f\|_{L^\infty(Q)}
\le C_w A_w^m m!.
\tag{E26}
\]
这里只在受控子空间内生成混合导数，没有创造缺失的横向导数。

若只要求 \(C^\infty\)，固定一个 cutoff 后用
\[
(1+|\xi|^2)^m
\le C_m\left(1+\sum_i|b_i\cdot\xi|^{2m}\right)
\]
及 Plancherel 也可完成；等价地，纯方向的偶阶和给椭圆算子。
但固定 cutoff 的任意高阶导数没有解析控制，所以要得到 (E21)，不能省略 (E22) 的 \(N\)-依赖构造。

## 5. 高阶核的开稠密解析域

定义
\[
\Omega_n^{\rm coord}
=\{X:\ x_j^{(i)}\ne x_k^{(i)}
\text{ 对每个 }i=1,2,3\text{ 及 }j\ne k\}.
\tag{E27}
\]
它是 \(\operatorname{Conf}_n\) 中的开稠密集。

**定理 5.1。** 在第 1 节的实际 law 子序列前提下，\(S_n\) 在
\(\Omega_n^{\rm coord}\) 上有唯一实解析代表。全部混合导数的局部阶乘界沿同一 law 子序列识别，不要求预先存在点态高阶极限。

**证明。** 固定一个 chamber，各坐标的严格次序写为
\[
x_{\pi_i(1)}^{(i)}<\cdots<x_{\pi_i(n)}^{(i)}.
\]
对 \(k=1,\ldots,n-1\)，取 suffix
\[
B_{i,k}=\{\pi_i(k+1),\ldots,\pi_i(n)\}.
\]
方向 \(q_{e_i,B_{i,k}}\) 都来自严格 cut，因而在 chamber 的任意紧邻域上满足 (E18)。
对固定 \(i\)，这 \(n-1\) 个嵌套 suffix 方向和 \(t_i\) 组成 \(i\)-坐标标签空间的一个基：相邻 suffix 相减得到一个单标签方向，最末 suffix 已是单标签，首个缺失方向由总平移减去最初 suffix 得到。
三个坐标合起来是 \(\mathbb R^{3n}\) 的基。
应用引理 4.1。∎

更一般地，定义
\[
V(X)=\operatorname{span}\left(
\{t_1,t_2,t_3\}\cup
\{q_{v,B}:(v,B)\text{ 在 }X\text{ 是严格 cut}\}
\right),
\tag{E28}
\]
\[
\Omega_n^{\rm rank}=\{X\in\operatorname{Conf}_n:\dim V(X)=3n\}.
\tag{E29}
\]
只有有限个 \((v,B)\)，且每个严格 gap 在小邻域保持正，所以
\(\Omega_n^{\rm rank}\) 是开集并包含 \(\Omega_n^{\rm coord}\)。
同一个证明给 \(S_n\) 在 \(\Omega_n^{\rm rank}\) 上实解析。

对 \(n=2\)，\(\Omega_2^{\rm rank}=\operatorname{Conf}_2\)：
若差向量 \(z\ne0\)，选最大绝对坐标 \(i\)，再取
\[
e_i,\qquad e_i+\varepsilon_je_j,\qquad e_i+\varepsilon_ke_k
\]
使三个投影均非零。它们线性独立，连同总平移给六维基。
这与上述 pinned 邻稿的全部离零二点 \(C^\infty\) 结论一致；实解析提升在此依靠引理 4.1 的额外 cutoff 论证，不能反称邻稿曾经证明它。

## 6. 四点秩缺陷是实质几何，不是漏掉一个原生法向

令
\[
x_{\sigma\tau}=(\sigma a,\tau b,0),\qquad
\sigma,\tau\in\{-1,1\},\quad a>b>0.
\tag{E30}
\]
对全部九个原生法向、全部严格阈值 cut 及总平移，恰有
\[
\boxed{\dim V(X)=11<12.}
\tag{E31}
\]

一个不依赖数值实验的证明如下。法向 \(e_1+e_2\) 及 \(e_1-e_2\) 各自有四个互异投影，其全部 suffix 和总平移可生成每个单标签沿该法向的向量。两个法向张成整个 \(xy\) 平面，所以八个标签 \(x,y\) 方向全部生成。

含 \(e_3\) 的法向中，\(e_3\) 本身没有严格 cut。
\(e_1\pm e_3\) 的投影只依赖 \(\sigma\)，而
\(e_2\pm e_3\) 的投影只依赖 \(\tau\)。
因此所有可生成的垂直标签速度仅属于
\[
\operatorname{span}\{1,\sigma,\tau\},
\]
这三个方向也确实可由对角 cut 与已有水平向量分离得到。
缺失的协向量可取
\[
w^\perp_{\sigma\tau}=\sigma\tau\,e_3.
\tag{E32}
\]
故准确秩为 \(8+3=11\)。

九个法向已穷尽保持最近邻立方格点的欧氏镜面反射法向。线性部分必须是 signed permutation 且具有一个 \(-1\) 特征值、其余为 \(+1\)：或者翻转一个坐标，或者交换两个带相容符号的坐标。因此只有坐标法向及 \(e_i\pm e_j\)；平移镜面不改变法向。

所以“在每点直接挑出 \(3n\) 个严格 cut 方向”的路线在四点已失败。不同开放 chamber 的导数常数随 gap 缩小而恶化，不能不加论证地在投影碰撞处粘接。

精确有限几何检查已保存于
[normal_extension.py](../check/normal_extension.py) 和
[normal_extension.json](../check/normal_extension.json)。
以标准库有理数消元运行后，矩形秩为 11；显式可用速度
\[
w_{\sigma\tau}=(\tau,\sigma,\sigma+2\tau)
\]
属于该十一维空间，而在 \(a=2,b=1\)、位移量 \(1/10\) 后，全部坐标投影互异且 cut 秩变为 12。
立方体八顶点的全部 70 个四点子集给秩分布
\(10:6,\ 11:6,\ 12:58\)；另核了 124 个有限非零二点位移的秩均为 6。
这些检查只验证给定矩阵与实例；不将有限样本当作所有构型的分类定理。

## 7. 一致法向解析性的横向传播

本节及第 8 节曾单独隔离为候选，由另一研究分支逐项重建后获得
[独立批准](review-normal-extension.md)。以下保留完整的复条带与量词检查。

下述引理比“分别实解析”强得多：它要求一个方向的阶乘常数在全部横向参数上统一。证明保留解析半径的正值，代价是一个可能极小、但固定为正的三圆指数。

**引理 7.1。** 设 \(I\) 是实开区间，\(T\subset\mathbb R^d\) 为有界开盒，
\(f\in L^\infty(I\times T)\)。假设在一个包含闭线段
\([s_0,s_1]\times T\) 的乘积邻域上有
\[
\|\partial_s^m f\|_\infty\le C A^m m!,
\qquad m=0,1,\ldots.
\tag{E33}
\]
若 \(f\) 在 \((s_1,t_0)\) 的某个全维实邻域上实解析，\(t_0\in T\)，则 \(f\) 在 \((s_0,t_0)\) 的某个全维实邻域上也实解析。

### 7.1 一致的 Hilbert 值复条带

先把 \(T\) 缩成以 \(t_0\) 为中心的小盒。由于 \(L^2(T)\) 是可分 Hilbert 空间，(E33) 使
\(s\mapsto f(s,\cdot)\) 有 \(C^\infty(I;L^2(T))\) 代表，而且
\[
\|\partial_s^m f(s,\cdot)\|_{L^2(T)}
\le C|T|^{1/2}A^m m!
\tag{E34}
\]
对所有内部 \(s\) 成立。这个结论可先用一维 Hilbert 值 Sobolev 基本定理逐阶取得，再以连续代表保留本质上界。

在每个实中心作 Taylor 展开，余项由 (E34) 控制，因而得到同一个 \(L^2(T)\)-值全纯函数 \(H(z)\)。它定义在包含整条 \([s_0,s_1]\) 的固定正宽度复条带 \(D\) 上，且
\[
\sup_{z\in D'}\|H(z)\|_{L^2(T)}\le M
\tag{E35}
\]
对一个仍包含该线段的稍小条带 \(D'\) 成立。宽度例如可取
\(\min\{1/(4A),\text{实区间边距的固定比例}\}\)。
重叠 Taylor 圆盘在实轴上一致，故由 Banach 值恒等定理粘接。无需点态选择所有横向参数的共同解析代表。

在 \(s_1\) 的联合解析邻域中，\(H\) 与真正的多复变量解析延拓一致：先在实 \(s\) 上作为 \(L^2(T)\) 元素相等，再用恒等定理。因此可选 \(r>0\) 和以 \(t_0\) 为中心的嵌套盒 \(T_0\Subset T_1\Subset T\)，使
\[
\sup_{|z-s_1|\le r,\ t\in T_1}
|\partial_{t_i}^mH(z,t)|
\le C_0A_0^m m!
\tag{E36}
\]
对每个横向坐标成立。

### 7.2 局部 Fourier 小量沿复条带传播

取第 4 节构造的横向 cutoff \(\chi_N\)，等于一于 \(T_0\)、支撑于 \(T_1\)，
\(\|\partial^\eta\chi_N\|_\infty\le(C_\chi N)^{|\eta|}\) 对
\(|\eta|\le N\) 成立。定义标量全纯函数
\[
F_N(z,\eta)=\int_T\chi_N(t)H(z,t)e^{-i\eta\cdot t}\,dt.
\tag{E37}
\]
由 (E35) 和 \(0\le\chi_N\le1\)，在整个条带上有
\[
|F_N(z,\eta)|\le M_1,
\tag{E38}
\]
其中 \(M_1\) 不依赖 \(N,\eta\)。
在 \(s_1\) 的好圆盘上，(E36) 和纯导数 Leibniz 公式进一步给
\[
|F_N(z,\eta)|
\le M_2\min\left\{1,
\left(\frac{C_2N}{|\eta|}\right)^N\right\}.
\tag{E39}
\]
将 \(M_1\) 放大以覆盖 \(M_2\)。

缩小 \(r\)，使沿实线段的一系列半径 \(4r\) 圆盘都包含在 \(D'\)，并使初始半径 \(r\) 圆盘落在 (E36) 的好区域中。
若某一步在半径 \(r\) 圆盘有上界 \(\varepsilon\)，而半径 \(4r\) 圆盘有上界 \(M_1\)，Hadamard 三圆不等式给半径 \(2r\) 圆盘上界
\[
\varepsilon^{1/2}M_1^{1/2}.
\tag{E40}
\]
此处的三圆式可直接由最大值原理验证：在半径 \(r\) 到 \(4r\) 的圆环上，以两端边界值 \(\log\varepsilon,\log M_1\) 的
\(\log|z|\)-仿射函数控制次调和函数 \(\log|F_N|\)；在半径 \(2r\) 处两权重各为 \(1/2\)。内圆盘由原 \(\varepsilon\) 界控制。零点处取 \(-\infty\) 不影响不等式。
将中心沿实轴移动不超过 \(r\)，新半径 \(r\) 圆盘被旧半径 \(2r\) 圆盘包含。有限 \(J\) 步可从 \(s_1\) 到 \(s_0\)。
因此在 \(s_0\) 的一个固定复圆盘内，
\[
\boxed{\quad
|F_N(z,\eta)|
\le M_1\min\left\{1,
\left(\frac{C_2N}{|\eta|}\right)^{\theta N}\right\},
\qquad \theta=2^{-J}>0.
\quad}
\tag{E41}
\]
这里 \(J\) 依赖初始好圆盘与条带，但不依赖 \(N,\eta\) 或待估计的导数阶。正是这个量词保证传播后仍有正解析半径。

### 7.3 恢复横向及全部混合阶乘界

给定横向阶数 \(m\)，选
\[
N=\left\lceil\frac{m+d+1}{\theta}\right\rceil.
\]
在半径 \(C_2N\) 内外积分 (E41)，和 (E25) 相同，得到
\[
\int|\eta|^m|F_N(z,\eta)|\,d\eta
\le C_3(C_4N)^{m+d}
\le C_5A_5^m m!.
\tag{E42}
\]
因此 \(H(z,t)\) 在 \(T_0\) 上有全部横向连续导数及统一阶乘界，且对 \(z\) 在 \(s_0\) 的固定圆盘内一致。
Fourier 反演在每个固定阶下由可积上界支配，也保留 \(z\) 的全纯性。
不同 \(N\) 反演所得代表在 \(T_0\) 上等于同一个 \(L^2(T)\) 元素，故连续代表一致。

最后对 \(z\) 用 Cauchy 估计，在较小圆盘和盒上得到
\[
|\partial_s^k\partial_t^\beta f|
\le C_6A_6^{k+|\beta|}\,k!\,|\beta|!
\le C_6A_6^{k+|\beta|}(k+|\beta|)!.
\tag{E43}
\]
这就是联合实解析。∎

**必要区别。** 一般分别实解析、沿每条线单独存在无统一半径的延拓，或者只有 \(C^\infty\) 方向界，都不供给 (E35) 的共同复条带。引理没有断言这些较弱前提可以传播联合解析性。它也没有使用“解析波前沿任意线传播”这样的未经证明命题。

## 8. 全域几何：从每个退化点走向 generic chamber

固定 \(X_0\in\operatorname{Conf}_n\)，令 \(V_0=V(X_0)\)。
有限个在 \(X_0\) 严格的 cut 均在一个共同小邻域保持正 gap，故 (E18) 对其一组基向量统一成立。引理 4.1 的部分变量版本给每个固定 \(w\in V_0\) 的一致阶乘界 (E26)。

**几何引理 8.1。** \(V_0\) 中存在 \(w\)，使每个充分小的非零 \(s\) 都有
\[
X_0+sw\in\Omega_n^{\rm coord}.
\tag{E44}
\]

**证明。** 对每个在 \(X_0\) 满足
\(x_j^{(i)}=x_k^{(i)}\) 的标签对及坐标 \(i\)，考虑速度泛函
\[
\ell_{ijk}(w)=w_j^{(i)}-w_k^{(i)}.
\]
因 \(x_j\ne x_k\)，存在另一坐标 \(r\ne i\) 满足
\(x_j^{(r)}\ne x_k^{(r)}\)。
取 \(v=e_i+e_r\)（必要时整体改号）；两点的 \(v\)-投影不同，故可在它们之间选择一个不等于任何标签投影的阈值。对应严格 cut 的两标签分居两侧，于是
\[
\ell_{ijk}(q_{v,B})=\pm1\ne0.
\]
所以每个 \(\ell_{ijk}\) 在 \(V_0\) 上都不是零泛函。
有限个真线性超平面的并不能覆盖实向量空间 \(V_0\)，可取
\(w\) 使全部这些泛函均非零。
原本不同的坐标投影在充分小 \(s\) 下仍不同，原本相同的投影则由非零相对速度分离。这给 (E44)。∎

**定理 8.2。** 在第 1 节的实际 law 子序列前提下，每个 Schwinger 核在整个 \(\operatorname{Conf}_n\) 上有唯一实解析代表。

**证明。** 对 \(w\) 取线性坐标 \(s\)，以其余变量为 \(t\)。在 \(X_0\) 邻域，(E26) 给 (E33)。
选一个足够小的 \(s_1\ne0\)，(E44) 与定理 5.1 给 \(X_0+s_1w\) 的联合解析邻域。
引理 7.1 将该解析性传回 \(X_0\)。

因此
\[
\boxed{\quad
S_n\in C^\omega(\operatorname{Conf}_n(\mathbb R^3))
\quad\text{沿任一已有实际固定幂 law 子序列。}
\quad}
\tag{E45}
\]
局部连续代表在重叠区域代表同一个分布，因而处处一致；它们给出唯一全域代表。∎

这一证明绕过的是“退化点本身的 cut 秩必须满”这一不必要条件；没有声称 (E31) 的秩计算错误，也没有通过乘上发散 gap 常数来伪造缺失方向的估计。

## 9. 实际离对角点核沿同一序列一致收敛

本节由根研究进程提出接续接口，并由本支及另一研究分支分别核验。它使用第 7–8 节已经证明的全域连续性，再次调用真实格点 cut 差分；不从“有分布代表”直接宣布格点点值收敛。

**推论 9.1。** 在第 1 节的实际 law 子序列前提下，对每个
\(K\Subset\operatorname{Conf}_n\)，有
\[
\boxed{\quad
\sup_{aZ\in K}|s_{n,a}(aZ)-S_n(aZ)|\longrightarrow0
\quad\text{沿原来的 }a=a_j.
\quad}
\tag{E46}
\]
空格点集合的上确界取零。这里没有声称任意混合格点高阶差商的点值收敛。

### 9.1 Generic chamber 的整数路径

在一个固定坐标 chamber 的紧邻域中，第 5 节的 suffix 与总平移不仅在实数上线性独立，而且构成格点标签空间的整数基：每个单标签坐标单位向量是至多两个相邻 suffix 的差，或总平移与第一个 suffix 的差。
因此一个单坐标格点邻步可用固定有限个正负 cut／总平移步实现。
充分小 mesh 时，这些中间点仍在略大的同一 chamber 邻域中。

由 (E16) 取 \(m=1\)，每个正 cut 步的差至多为 \(C a\)。
负步用较低邻端点作正差分的起点，得到同一个界。
总平移差严格为零。故全部单坐标格点邻差也至多为 \(C'a\)。

以立方网格多线性插值，得到 generic chamber 内的共同局部有界及等 Lipschitz 族。
每个局部一致插值子极限由 (E2) 和普通 Riemann 和代表同一个 \(S_n\)；
定理 5.1 的连续代表使其唯一。
Arzelà–Ascoli 的子序列反证遂给沿同一个 law 序列、在每个 generic chamber 紧集上的局部一致点核收敛。

### 9.2 退化构型到 generic 构型的实际格点路径

任取实际格点构型 \(X_a=aZ_a\to X_0\in\operatorname{Conf}_n\)。
固定 \(X_0\) 的一组严格 cut 向量及总平移，记为
\(q_1,\ldots,q_M\)，并按几何引理选
\[
w=\sum_{\ell=1}^M c_\ell q_\ell
\]
使 \(X_0+\epsilon w\) 对充分小非零 \(\epsilon\) 属于
\(\Omega_n^{\rm coord}\)。
这里所有 \(q_\ell,c_\ell,w\) 在选择 mesh 前固定。

选共同邻域 \(U\)，使这些原有 cut 的 gap 都有正下界。
先固定足够小的 \(\epsilon>0\)，保证
\[
\epsilon\sum_\ell|c_\ell|\,|q_\ell|
\]
小于 \(X_0\) 到 \(U\) 边界距离的固定比例。
沿第 \(\ell\) 段依次作
\[
N_{\ell,a}=\left\lfloor\frac{\epsilon c_\ell}{a}\right\rfloor
\]
个有符号 \(q_\ell\) 格点步。每一段及其每一个中间格点都留在 \(U\)，对充分小 \(a\) 成立。末点为
\[
Y_a=X_a+a\sum_\ell N_{\ell,a}q_\ell
\longrightarrow X_0+\epsilon w.
\tag{E47}
\]

各段用 \(m=1\) 差分逐步望远镜求和，给
\[
|s_{n,a}(X_a)-s_{n,a}(Y_a)|
\le a\sum_\ell C_\ell|N_{\ell,a}|
\le C_w\epsilon+O(a).
\tag{E48}
\]
负 cut 步如 §9.1 处理；总平移项为零。
常数只使用同一个 \(U\) 的严格 cut gap，不随这一步的 mesh 改变。

先固定 \(\epsilon\) 令 \(a\to0\)。§9.1 给
\(s_{n,a}(Y_a)\to S_n(X_0+\epsilon w)\)。
再令 \(\epsilon\downarrow0\)，由全域连续性及 (E48)，得到
\[
s_{n,a}(X_a)\longrightarrow S_n(X_0).
\tag{E49}
\]
若 (E46) 在某个紧集失败，可选误差有正下界的格点构型，再由该紧集紧性抽出 \(X_a\to X_0\)；(E49) 与 \(S_n\) 的连续性矛盾。这证明局部一致收敛。

因此投影 tie 上的格点尖峰不能只凭分布收敛被忽略；上述实际 cut 路径正是排除它们的新增估计。

## 10. 条件推论：一个非高斯见证传到任意正探针

本节额外假定 (P)，或另一项已经证明 \(S_2,S_4\) 及 Wick 四点核均有局部可积密度、且无额外对角质量的输入。对 (P)，取原题范围 \(1/2<\Delta<1\) 即满足所需 \(2\Delta<3\)。
以下使用已经独立核验的定理 8.2。

定义
\[
U_4(X)=S_4(X)-
\big[S_2(x_1,x_2)S_2(x_3,x_4)
 +S_2(x_1,x_3)S_2(x_2,x_4)
 +S_2(x_1,x_4)S_2(x_2,x_3)\big].
\tag{E50}
\]
[scalar-contact.md](scalar-contact.md) 与
[power-tightness.md](power-tightness.md) 给完整核的局部可积密度及无额外标量对角质量。
有限模型 Lebowitz 符号传到完整分布，得到 \(U_4\le0\) 几乎处处；全域连续代表使
\[
U_4(X)\le0
\quad\text{对每个 }X\in\operatorname{Conf}_4.
\tag{E51}
\]
本批二点与四点解析性又使 \(U_4\) 在 \(\operatorname{Conf}_4\) 实解析。

**条件推论 10.1。** 在上述输入下，若实际候选场 \(\Phi\) 非高斯，则对任意四个预先固定、非零、非负的
\(f_1,f_2,f_3,f_4\in C_c^\infty(\mathbb R^3)\)，有
\[
\boxed{\quad
\kappa_4\big(\Phi(f_1),\Phi(f_2),\Phi(f_3),\Phi(f_4)\big)<0.
\quad}
\tag{E52}
\]
探针可以分离，也可以有重叠支撑。特别地，对任何一个预先固定的非零非负 \(h\in C_c^\infty\)，
\[
\boxed{\quad
\Phi\text{ 非高斯}
\quad\Longleftrightarrow\quad
D_h=-\kappa_4(\Phi(h))>0.
\quad}
\tag{E53}
\]

**证明。** [lee-yang-certificate.md](lee-yang-certificate.md) §4 的实际 Ising 等价判据给某个非负紧支撑光滑 \(g\) 满足
\[
D_g=-\int U_4(X)\prod_{j=1}^4g(x_j)\,dX>0.
\]
无额外对角质量保证这个正数不能全部藏在碰撞对角上，故 \(U_4\) 在 \(\operatorname{Conf}_4\) 不恒为零。

有标签构型空间 \(\operatorname{Conf}_4(\mathbb R^3)\) 连通：可先选与所有初末点不同的四个中间点，再逐点沿避开有限个其他占据点的路径移动。三维空间删去有限点仍道路连通。
由实解析恒等定理，非恒零的 \(U_4\) 不会在任何非空开子集上恒为零。

令 \(O_j=\{x:f_j(x)>0\}\)。每个 \(O_j\) 是非空开集，而
\[
(O_1\times O_2\times O_3\times O_4)\cap\operatorname{Conf}_4
\]
也非空且开；即使探针支撑相交，也能在这些开集中依次选取四个不同点。
该开集中存在 \(U_4\ne0\) 的点，由 (E51) 必有 \(U_4<0\)。连续性再给一个 \(U_4\) 严格负、所有探针严格正的小开集。其积分严格负，其他部分非正，故得到 (E52)。
取四个探针都为 \(h\)，得 (E53) 的必要方向；充分方向由任何 Gaussian 场的四阶累积量为零直接成立。∎

这个推论没有证明任何 \(D_g>0\)，没有给独立于探针、构型或候选 law 的正幅度，也没有断言所有分离四点的点值都严格为负。
它只把已经取得的非高斯性转成任意正探针上的可选择证书。
若只知道稀疏 law 子序列且仍允许未控制的对角质量，不能省略本节的额外无接触输入。
本节的探针是三维体场测试函数。锐平面支撑在三维中没有内点，不能未经额外估计把 (E52) 传到平面迹；一族法向薄层的严格负四阶数在厚度趋零时仍可能趋于零。

## 11. 仍然保留的边界与来源

定理 8.2 和推论 9.1 没有证明以下原题输入：

- 原题某个固定 \(\Delta\in(1/2,1)\)、固定 \(c>0\) 的非零全序列 law 极限；
- 精确单位 Riesz 二点核、子序列唯一性或连续旋转不变性；
- 非高斯正四点缺陷；
- 近邻复合场的有限重整化反射范数、应力张量、Ward 接触或特殊共形协变。

所有导数常数是固定离对角局部常数；没有给接近真实点碰撞时足以构造应力/OPE 的统一估计。稀疏 law 序列的对角接触问题也不能靠离对角解析性解决。

来源及归属：

1. 本 unit [normal-regularity.md](normal-regularity.md) 与 [review-normal-regularity.md](review-normal-regularity.md)：实际全柱函数坐标正收缩、整数四分之一内移、点归一化的 Wick 抵消和全阶差分。
2. 本 unit [two-point-upgrade.md](two-point-upgrade.md) §7 与 [review-neighbor-moment.md](review-neighbor-moment.md)：已有 law 子序列的局部二点界，以及完整核／全矩 passage。
3. 邻 unit 3.3.4 的上述 pinned tangent 稿：穿点对角正谱与自适应法向的二点 \(C^\infty\) 结果。本文独立重建对角几何，并将算子作用域扩到全柱函数后用于高阶 cut；未把邻稿二点成果重新计为本单元新证明。
4. M. Aizenman、H. Duminil-Copin，[arXiv:1912.07973v4](https://arxiv.org/html/1912.07973v4#S5.SS1)，§5.1：坐标及对角格点反射、MMS 的原始技术来源。本文所需反射正性与差分到分布的步骤均在正文闭合。
5. 第 4 节的 \(N\)-fold cutoff／Fourier 证明与第 7 节的三圆传播证明在本文逐步给出；没有引用一个名称相近但量词不符的“分别实解析定理”替代它们。

独立复核已逐项检查：全柱函数对角 \(T_v\) 的正性；(E12) 的层步长与余层；(E17) 的符号和移动测试；(E22) 的真实 cutoff 构造；传播中 \(L^2(T)\)-值条带、初始好圆盘与整个传播条带的共同横向盒；三圆指数 \(\theta>0\) 与 \(N,m\) 无关；以及实际点核路径中先取格距极限再令 escape 位移趋零的顺序。
