# 平面 OS 正性中的非 Gaussian 应力证书

状态：2026-10-07 的条件定理。本稿不用径向量子化、膨胀生成元本征态或完整 OPE 收敛定理。它证明：在平面反射正性的 Hilbert 范数中，一个具有一致有界配对范数、且能以 \(\varepsilon^3\) 阶检测二次自旋包的插入，排除 \(\Delta_\sigma>1/2\) 的 Gaussian 标度极限。应力插入的存在、有界性及所需三点融合仍是待证输入。

这里的关键比较是 **平方范数**
\[
\|\psi_\varepsilon\|_{\rm Wick}^2
=O(\varepsilon^{4\Delta_\sigma+4}),
\]
对应范数本身为 \(O(\varepsilon^{2\Delta_\sigma+2})\)。不能把两个指数混用。

## 1. 最小连续设置

设已有一个中心化实随机分布 \(\Phi\)，其二点、四点 Schwinger 分布满足平面 OS 反射正性；在互异点配置空间上有光滑代表，并且
\[
S_2(x,z)=C(x-z)=|x-z|^{-2\Delta},\qquad
\frac12<\Delta<1.
\tag{1.1}
\]
这些是条件假设，不是本稿对固定 Ising 模型已经证明的结论。这里只需二阶与四阶数据及相应正性；其他 OS 公理不参与以下不等式。

写
\[
x=(x_0,x_1,x_2),\qquad
\theta=\operatorname{diag}(-1,1,1),\qquad
y=(L,0,0),\quad L>0.
\]
正时间多项式的 OS 半内积为
\[
(F,G)_{\rm OS}=\mathbb E[(\Theta F)G],
\tag{1.2}
\]
其中 \(\Theta\) 对复系数取共轭并反射每个测试函数。除去零范数向量后完成得到相应 Hilbert 空间；仅二次多项式及真空张成的子空间已经足够。

取实对称无迹矩阵 \(Q\ne0\)，并令
\[
Y_Q(n)=n^{\mathsf T}Qn,\qquad n\in S^2.
\]
采用总面积为 \(4\pi\) 的球面积分。球面矩给出
\[
\int Y_Q\,d\Omega=0,\qquad
\int n_iY_Q\,d\Omega=0,
\tag{1.3}
\]
\[
\int Y_Q(n)n_in_j\,d\Omega=\frac{8\pi}{15}Q_{ij},
\qquad
\int Y_Q^2\,d\Omega=\frac{8\pi}{15}\|Q\|_F^2.
\tag{1.4}
\]

形式上定义
\[
\psi_\varepsilon=
\varepsilon^{2\Delta}\int_{S^2}
Y_Q(n)\,
\Phi(y+\varepsilon n)\Phi(y-\varepsilon n)\Omega\,d\Omega,
\qquad 0<\varepsilon\le L/2.
\tag{1.5}
\]
由 (1.1)、(1.3)，它与真空正交。式 (1.5) 只表示 OS 态；没有声称点场乘积是一个有有限普通概率方差的随机变量。

### 1.1 点态记号的合法定义

固定 \(\varepsilon>0\)，取实紧支光滑单位质量 mollifier \(\rho_\delta\)，并把每个点场换成 \(\Phi(\rho_\delta(\,\cdot-x))\)。令
\[
\delta<\tfrac14\min(\varepsilon,L-\varepsilon).
\]
同一自旋对的两个支撑，以及正时间对与反射后负时间对的支撑，均保持严格分离。OS 内积只用到这些互异点邻域上的 \(S_2,S_4\)，故其光滑性使 mollifier 态在 OS 范数中一致 Cauchy，得到每个方向 \(n\) 的点对态。

所得态依 \(n\) 在 OS 范数中连续：两态之差的平方范数由连续的四点核之差表达。于是 (1.5) 是紧球面上的 Hilbert 值积分，也可由角向求积和得到。在所有有限近似中先减去各自自旋对的期望，可以避免求积规则未精确消去 \(Y_Q\) 时的真空残项。

这一步只使用固定 \(\varepsilon\) 下的连续极限光滑性。它不假设重标度格点点值相关函数收敛。与题面全矩收敛相容的格点迁移顺序见第 6 节。

## 2. Wick 参考核与显式上界

令 \(p=2\Delta\)、\(r=2L\)、\(R=\theta\)。在 (1.5) 的 OS 平方范数中，把 \(S_4\) 替换成由 \(C\) 构成的三项 Wick 和，定义 \(N_{\rm W}(\varepsilon)\)。同一正时间对与同一负时间对的内部收缩均为 \((2\varepsilon)^{-p}\)，所以其乘积被 \(\int Y_Q=0\) 精确消去。

剩下的两项为
\[
N_{\rm W}(\varepsilon)
=\varepsilon^{2p}\iint
Y_Q(n)Y_Q(m)\,\mathcal K(\varepsilon n,\varepsilon m)
\,d\Omega_n\,d\Omega_m,
\tag{2.1}
\]
其中
\[
g(z)=C(re_0+z)C(re_0-z),\qquad
\mathcal K(u,v)=g(Ru-v)+g(Ru+v).
\tag{2.2}
\]
反射把左侧方向变成 \(Rn\)；遗漏这一点会改变某些四阶张量系数。Wick 平方范数非负：\(C(\theta x-z)\) 已是由二阶 OS 正性给出的正核，其两粒子 Wick 核继承正性。

### 命题 2.1：显式有限常数

定义
\[
\begin{aligned}
b_0&=1,& b_1&=p,\\
b_2&=p(p+3),&
b_3&=p(p+2)(p+7),\\
b_4&=p(p+2)(p^2+16p+51),&
A_p&=2b_4+8b_1b_3+6b_2^2.
\end{aligned}
\tag{2.3}
\]
则对 \(0<\varepsilon\le L/2\)，
\[
\boxed{
0\le N_{\rm W}(\varepsilon)
\le
 B_{\Delta,L,Q}\,\varepsilon^{4\Delta+4},\qquad
B_{\Delta,L,Q}=
\frac{16\pi^2}{15}\,
A_{2\Delta}\,\|Q\|_F^2 L^{-4\Delta-4}.
}
\tag{2.4}
\]
常数没有优化。由于 \(1<p<2\)，还可使用 \(A_p\le A_2=3144\) 的统一粗界。

**证明。** 对 \(k=0,\ldots,4\)，直接微分径向函数得到多线性导数界
\[
\|D^k|x|^{-p}\|_{\rm op}\le b_k|x|^{-p-k}.
\tag{2.5}
\]
例如四阶导数由一个 \(n^{\otimes4}\) 项、六个 \(\delta\otimes n\otimes n\) 项和三个 \(\delta\otimes\delta\) 项组成；分别取绝对值正好给出 (2.3) 的 \(b_4\)。

对 \(|u|,|v|\le\varepsilon\le L/2\)，有 \(|Ru\pm v|\le L\)，所以 \(re_0\pm(Ru\pm v)\) 与原点的距离至少为 \(L\)。Leibniz 公式给出
\[
\|D^4g\|_{\rm op}\le A_p L^{-2p-4},
\quad
\|D_u^2D_v^2\mathcal K\|_{\rm op}
\le2A_pL^{-2p-4}.
\tag{2.6}
\]

先在 \(u=0\) 作带积分余项的二阶 Taylor 展开，再对余项在 \(v=0\) 作同样展开。(1.3) 分别消去两个球面上的零次与一次项。留下
\[
\begin{aligned}
&\iint Y_Q(n)Y_Q(m)\mathcal K(\varepsilon n,\varepsilon m)
\,d\Omega_n\,d\Omega_m\\
&=\varepsilon^4\iint Y_Q(n)Y_Q(m)
\int_0^1\!\!\int_0^1(1-s)(1-t)\,
D_u^2D_v^2\mathcal K(s\varepsilon n,t\varepsilon m)
[n,n,m,m]\,ds\,dt\,d\Omega_n\,d\Omega_m.
\end{aligned}
\tag{2.7}
\]
积分权重为 \(1/4\)。再用
\[
\left(\int|Y_Q|\,d\Omega\right)^2
\le4\pi\int Y_Q^2\,d\Omega
=\frac{32\pi^2}{15}\|Q\|_F^2
\]
和 (2.6)，得到 (2.4)。\(\square\)

### 2.2 首项的独立代数核对

若 \(Qe_0=0\)，亦即 \(Q\) 只在两个空间方向上取无迹分量，例如 \(Q=\operatorname{diag}(0,1,-1)\)，则 Taylor 展开更精确地给出
\[
\boxed{
N_{\rm W}(\varepsilon)
=8\Delta(2\Delta+1)
\left(\frac{8\pi}{15}\right)^2
\|Q\|_F^2 r^{-4\Delta-4}
\varepsilon^{4\Delta+4}
+O(\varepsilon^{4\Delta+6}).
}
\tag{2.8}
\]

可直接用
\[
g(z)=r^{-4\Delta}
\left[
1-\frac{2\Delta}{r^2}z^{\mathsf T}Rz
+\frac{-\Delta|z|^4+2\Delta(\Delta+1)(z^{\mathsf T}Rz)^2}{r^4}
+O(|z|^6/r^6)
\right]
\tag{2.9}
\]
核验。两球面投影后，四阶部分的系数为
\(-8\Delta+16\Delta(\Delta+1)=8\Delta(2\Delta+1)\)，同时使用 \(RQR=Q\)、\(\operatorname{tr}(QR)=0\) 与 (1.4)。这确认上界的首个允许阶确实是四阶，而不是二阶。

## 3. 有界插入推出非 Gaussian 性

### 定理 3.1：平面 OS 证书

除第 1 节条件外，设二次正时间态子空间上存在一个有界线性泛函 \(\ell\)，
\[
|\ell(F)|\le M\|F\|_{\rm OS},\qquad 0<M<\infty,
\tag{3.1}
\]
并且存在 \(c>0\)、\(\varepsilon_0>0\)，使
\[
|\ell(\psi_\varepsilon)|\ge c\varepsilon^3
\quad(0<\varepsilon\le\varepsilon_0).
\tag{3.2}
\]
则 \(\Phi\) 非 Gaussian。更具体地，写
\[
U_4=S_4-C_{12}C_{34}-C_{13}C_{24}-C_{14}C_{23},
\]
并令
\[
\begin{aligned}
\mathcal C_\varepsilon
=\varepsilon^{4\Delta}\iint
Y_Q(n)Y_Q(m)\,
U_4(&\theta(y+\varepsilon n),\theta(y-\varepsilon n),\\
&y+\varepsilon m,y-\varepsilon m)
\,d\Omega_n\,d\Omega_m .
\end{aligned}
\tag{3.3}
\]
则
\[
\boxed{
\mathcal C_\varepsilon
\ge\frac{c^2}{M^2}\varepsilon^6
-B_{\Delta,L,Q}\varepsilon^{4\Delta+4}.}
\tag{3.4}
\]
因此当
\[
0<\varepsilon\le
\min\!\left[
\varepsilon_0,\frac L2,
\left(\frac{c^2}{2M^2B_{\Delta,L,Q}}\right)^{1/(4\Delta-2)}
\right]
\tag{3.5}
\]
时，\(\mathcal C_\varepsilon\ge(c^2/2M^2)\varepsilon^6>0\)。

**证明。** (3.1)–(3.2) 给出
\[
\|\psi_\varepsilon\|_{\rm OS}^2
\ge c^2M^{-2}\varepsilon^6.
\]
另一方面，逐项分解四点函数得到
\(\|\psi_\varepsilon\|_{\rm OS}^2=N_{\rm W}(\varepsilon)+\mathcal C_\varepsilon\)。
应用命题 2.1 即得 (3.4)。因为 \(4\Delta+4>6\)，Gaussian 情形的 \(U_4\equiv0\) 与此矛盾。\(\square\)

这也得到题面中“至少一个实 Schwartz 涂抹非 Gaussian”的精确形式。固定满足 (3.5) 的 \(\varepsilon\)，积分中的四点配置始终互异；\(\mathcal C_\varepsilon>0\) 说明 \(U_4\) 不为零。局部光滑性允许选择四个实紧支光滑涂抹，使混合四阶累积量非零。实对称四线性形式的极化恒等式随后给出某个实 \(f\in C_c^\infty\subset\mathcal S\)，使
\(\kappa_4(\Phi(f))\ne0\)。

### 3.2 精确需要怎样的 stress 正性

一个固定有限范数态 \(\chi\) 通过 \(\ell(F)=(\chi,F)_{\rm OS}\) 提供 (3.1)，其中 \(M=\|\chi\|\)。但不必先证明完整 stress Hilbert 扇区：对每个相关二次态 \(F\)，存在同一有限 \(N\) 的二乘二 Gram 正性
\[
\begin{pmatrix}
N&\ell(F)\\
\overline{\ell(F)}&\|F\|_{\rm OS}^2
\end{pmatrix}\succeq0
\tag{3.6}
\]
已经足够，取 \(M=\sqrt N\)。甚至可允许随 \(\varepsilon\) 变化的泛函，只要相应范数界一致且 (3.2) 的常数一致。

**不能删除 (3.6) 的混合正性。** 自旋场本身的 OS 正性与某个独立指定的有限 \(TT\) 数值，并不会自动给出 \(T\Phi\Phi\) 配对的有界性。把一个任意三点函数另行命名为“应力插入”，不能据此使用 Cauchy–Schwarz。格点上对真实可观测量的共同反射正性可以提供这一步；如何保留其有限而非发散的分离范数，仍需要估计。

## 4. 正确的共形 \(T\Phi\Phi\) 形式提供非零三次项

本节是定理 3.1 的一个明确充分输入，**不把该三点形式视为固定临界 Ising 模型中已知的事实**。

采用 \(S_2=|x-z|^{-2\Delta}\) 和 Ward 归一化的应力约定。若 \(\Phi\) 是标量 primary，且所构造的应力具有正确的共形三点函数，则离对角处
\[
\langle T_{ij}(z)\Phi(x_+)\Phi(x_-)\rangle
=\lambda_\Delta\,
\frac{X_iX_j-\delta_{ij}X^2/3}
{|x_+-x_-|^{2\Delta-1}|z-x_+||z-x_-|},
\tag{4.1}
\]
\[
X=\frac{x_+-z}{|x_+-z|^2}
-\frac{x_--z}{|x_--z|^2},\qquad
\lambda_\Delta=-\frac{3\Delta}{8\pi}.
\tag{4.2}
\]
这与 Osborn–Petkou 的 (3.1)–(3.2)、(6.20) 相同：其记号中的
\(S_d(d-1)a=-d\Delta N\)，这里 \(d=3\)、\(S_d=4\pi\)、\(N=1\)。整体应力符号约定改变 \(\lambda_\Delta\) 的符号，对证书无影响。[S1]

选择 \(Qe_0=0\)，并令候选态
\[
\chi_Q=Q_{ij}T_{ij}(y)\Omega.
\tag{4.3}
\]
一般张量的 OS 反射要把 \(Q\) 换成 \(RQR\)；这里 \(RQR=Q\)，所以左侧插入就是 \(\langle Q:T(\theta y)\cdots\rangle\)，没有时间指标的额外负号。

### 命题 4.1：符号确定的精确球面表达

设 \(\chi_Q\) 在 (3.1) 或 (3.6) 的意义下存在。令
\[
t=\frac{\varepsilon}{r},\qquad r=2L,\qquad
D_t(n)=(1+t^2)^2-4t^2n_0^2.
\]
从 (4.1) 直接得到
\[
\boxed{
(\chi_Q,\psi_\varepsilon)_{\rm OS}
=\lambda_\Delta\,2^{3-2\Delta}\varepsilon^3 r^{-6}
(1+t^2)^2
\int_{S^2}Y_Q(n)^2D_t(n)^{-5/2}\,d\Omega.}
\tag{4.4}
\]
因此不仅其首项非零，而且对 \(0<\varepsilon\le L/2\) 有显式下界
\[
\boxed{
|(\chi_Q,\psi_\varepsilon)_{\rm OS}|
\ge
\frac{\Delta}{5}\,2^{3-2\Delta}r^{-6}
\left(\frac{16}{17}\right)^3
\|Q\|_F^2\,\varepsilon^3.}
\tag{4.5}
\]

**证明。** 取 \(z=\theta y\)、\(x_\pm=y\pm\varepsilon n\)。记
\[
d_\pm=1+t^2\pm2tn_0,\qquad
|x_\pm-z|^2=r^2d_\pm,\qquad d_+d_-=D_t(n).
\]
对空间指标 \(\alpha=1,2\)，
\[
X_\alpha=\frac{2\varepsilon}{r^2}\,
\frac{1+t^2}{D_t(n)}n_\alpha.
\]
因 \(Q\) 无迹且没有时间分量，迹项消失，得到
\[
Q_{ij}X_iX_j
=\frac{4\varepsilon^2}{r^4}
\frac{(1+t^2)^2}{D_t(n)^2}Y_Q(n).
\]
代回 (4.1) 并乘上 (1.5) 的球谐权重即得 (4.4)。又
\[
(1-t^2)^2\le D_t(n)\le(1+t^2)^2
\]
意味着
\[
(1+t^2)^2D_t(n)^{-5/2}\ge(1+t^2)^{-3}.
\]
当 \(t\le1/4\) 时，右侧至少为 \((16/17)^3\)。再用
\(\int Y_Q^2=(8\pi/15)\|Q\|_F^2\) 与 (4.2)，得到 (4.5)。\(\square\)

特别地，局部展开是
\[
(\chi_Q,\psi_\varepsilon)_{\rm OS}
=-\frac{\Delta}{5}\,2^{3-2\Delta}r^{-6}
\|Q\|_F^2\,\varepsilon^3
+O(\varepsilon^5).
\tag{4.6}
\]
证明直接使用一个分离三点函数，不需要预先证明球面 OPE 的 Hilbert 范数收敛，也不需要把 \(\chi_Q\) 识别成膨胀算符的本征态。

### 4.2 有限分离 \(TT\) 范数的确切角色

如果另外构造了满足混合 OS 正性的应力，并且其分离二点函数为
\[
\langle T_{ij}(x)T_{kl}(z)\rangle
=C_T|x-z|^{-6}\,
\left[\tfrac12(I_{ik}I_{jl}+I_{il}I_{jk})
-\tfrac13\delta_{ij}\delta_{kl}\right],
\quad
I_{ij}=\delta_{ij}-2\widehat{x-z}_i\widehat{x-z}_j,
\tag{4.7}
\]
其中 \(0<C_T<\infty\)，则 [S1]
\[
\|\chi_Q\|_{\rm OS}^2=C_T r^{-6}\|Q\|_F^2.
\tag{4.8}
\]
可由 stress mollifier 的 OS Cauchy 极限定义这个点态；两点始终分离 \(2L\)，所以没有 \(TT\) 自重合接触。

结合 (4.5)、(4.8)，定理 3.1 中可取
\[
\frac{c^2}{M^2}
=
\frac{\Delta^2\,2^{6-4\Delta}}{25C_T}\,
r^{-6}\left(\frac{16}{17}\right)^6
\|Q\|_F^2.
\tag{4.9}
\]
无须知道 \(C_T\) 的数值，只需正且有限并有共同的混合正性。单独写出 (4.7) 的形式不会构造这样的应力；这仍是条件输入。

## 5. 为何这与原始应力的紫外不紧性相容

[ward-bridge.md](ward-bridge.md) 与 [bulk-improvement.md](bulk-improvement.md) 排除的是原始应力在普通概率空间中的某些紧性要求，涉及其涂抹与自身在同一空间区域的重合涨落。本稿需要的是
\[
\langle\Theta A_a\,A_a\rangle
\]
的统一界，其中 \(A_a\) 的支撑留在严格正时间区域；反射支撑在严格负时间区域。纯接触白噪声没有跨这个间隔的贡献。

因此“原始应力普通方差发散”和“一个分离 OS 态的范数有限”可以同时成立。平面 OS 版本确实删除了此前过强的原始随机应力紧性要求。不过，分离 \(TT\) 界及混合三点下界都仍须在固定格点模型上证明；不能由接触噪声不贡献便推断它们成立。

## 6. 与原题全矩收敛相容的格点接口

下面的顺序避免悄悄加强题面为格点点值相关函数收敛。

1. 固定 \(L,\varepsilon>0\)、mollifier 半径 \(\delta>0\) 和有限角向求积。用真实格点自旋涂抹 \(\Phi_a(f)\) 构造中心化二次包 \(P_{a,\varepsilon,\delta,N}\)。所有测试都属于 \(C_c^\infty\)，支撑在正半空间。
2. 在有限 \(a\) 上，对真实正时间应力候选 \(A_a\) 与这个包使用同一格点反射正性。需要证明一个与 \(a,\varepsilon\) 无关的分离范数上界，以及取极限后保留的三次融合下界。根节点的 [lattice-os-certificate.md](lattice-os-certificate.md) 把这一步写成有限格点的 Gram 不等式。
3. 对固定 \(\varepsilon,\delta,N\) 先取 \(a\to0\)。原题所要求的涂抹二阶与四阶矩收敛足以处理包的 OS 范数和 Wick 参考部分。涉及 \(A_a\) 的混合响应与分离范数需要另证，不能从纯自旋矩收敛自动得到。
4. 随后令 \(\delta\to0\)、角向求积趋于球面积分。这只使用已经得到的连续分离核。为固定 \(\varepsilon\) 保住下界，可让有限近似的误差小于其 \(\varepsilon^3\) 配对主项的固定比例。
5. 最后令 \(\varepsilon\to0\)，应用 (2.4) 与 (3.4)。任何同时令 \(a,\delta,\varepsilon\) 变化的结论，都需要额外的一致估计；本稿没有使用这种交换。

可更弱地保留有限格点 Gram 结论到每个固定 \(\varepsilon\) 的极限，而不先构造一个共同 stress Hilbert 态。只要它为这些包保留同一个有限上界 \(M\) 与同一个下界常数 \(c\)，定理 3.1 的不等式证明仍然适用。这两个常数也必须在移除 mollifier 和有限包近似后保持统一；若候选 \(A_a\) 随 \(\delta\) 改变，仅对每个固定 \(\delta\) 有一个可能发散的 \(M_\delta\) 并不足够。

### 6.1 两个空间方向已经足够

完整球谐投影并非阶数比较的必要条件。这个简化更接近有限格点证书，也删除了角向求积极限。

取两个纯空间坐标单位向量 \(e_1=(0,1,0)\)、\(e_2=(0,0,1)\)，令
\[
\psi_\varepsilon^{\rm diff}
=\varepsilon^{2\Delta}
\left[
\Phi(y+\varepsilon e_1)\Phi(y-\varepsilon e_1)
-\Phi(y+\varepsilon e_2)\Phi(y-\varepsilon e_2)
\right]\Omega.
\tag{6.1}
\]
两个内部收缩完全相同，故这个态也与真空正交。它不是纯球谐态，含有更高偶角分量；本论证不需要排除这些分量。

**精确 Wick 范数。** 令 \(u=(\varepsilon/r)^2\)，\(r=2L\)。因两个方向都与 \(e_0\) 正交，(2.2) 中
\(g(z)=(r^2+|z|^2)^{-2\Delta}\)。直接列出两种对角及两种交叉配对，得到
\[
\boxed{
N_{\rm W}^{\rm diff}(\varepsilon)
=2(\varepsilon/r)^{4\Delta}
\left[1+(1+4u)^{-2\Delta}-2(1+2u)^{-2\Delta}\right].
}
\tag{6.2}
\]
若 \(f(s)=(1+s)^{-2\Delta}\)，则方括号等于
\[
\int_0^{2u}\!\int_0^{2u}f''(s+t)\,ds\,dt.
\]
由 \(0<f''(s)\le2\Delta(2\Delta+1)\)，取得更简单的显式界
\[
\boxed{
0<N_{\rm W}^{\rm diff}(\varepsilon)
\le16\Delta(2\Delta+1)(\varepsilon/r)^{4\Delta+4}
\quad(\varepsilon>0).
}
\tag{6.3}
\]
其首项恰等于右侧，修正为 \(O((\varepsilon/r)^{4\Delta+6})\)。

**精确 stress 配对。** 在第 4 节的条件设置下，取
\(Q=\operatorname{diag}(0,1,-1)\) 与同一个 \(\chi_Q\)。两个方向满足
\(Y_Q(e_1)=1\)、\(Y_Q(e_2)=-1\)、\(n_0=0\)，所以
\[
\boxed{
(\chi_Q,\psi_\varepsilon^{\rm diff})_{\rm OS}
=\lambda_\Delta\,2^{4-2\Delta}
\varepsilon^3r^{-6}(1+u)^{-3},\qquad
\|\chi_Q\|_{\rm OS}^2=2C_Tr^{-6}.
}
\tag{6.4}
\]
Cauchy–Schwarz 因而给出有限方向连通四点投影的下界
\[
\boxed{
\mathcal C_\varepsilon^{\rm diff}
\ge
\frac{9\Delta^2\,2^{1-4\Delta}}{\pi^2C_T}
(\varepsilon/r)^6(1+u)^{-6}
-16\Delta(2\Delta+1)(\varepsilon/r)^{4\Delta+4}.
}
\tag{6.5}
\]
当 \(\Delta>1/2\) 且 \(\varepsilon/r\) 足够小时，右侧严格为正。这里
\(\mathcal C_\varepsilon^{\rm diff}\) 是四个取向选择的 \(U_4\) 按 (6.1) 的正负系数求和，再乘 \(\varepsilon^{4\Delta}\)。

这个版本只需要四个正时间自旋位置及其反射位置。格点迁移仍先用固定半径的光滑涂抹，先取 \(a\to0\)，再移除 mollifier，最后令 \(\varepsilon\to0\)；无需任何角积分。所选应力分量属于对角无迹 \(E_g\)，所以非 Gaussian 证书本身可先只探索这个通道。完整共形应力张量的构造仍需解决其他分量，不能由此忽略 \(T_{2g}\)。


## 7. 与径向版本的比较和未证任务

| 输入 | 平面版本是否需要 | 具体说明 |
|---|---|---|
| 以反演定义的径向 Hilbert 空间 | 否 | 使用题面已有的平面 OS 反射 |
| 膨胀算符自伴性或谱分解 | 否 | 阶数比较直接在分离相关函数中进行 |
| 应力为维数 3 的 Hilbert 本征态 | 否 | 一个有界配对泛函或统一二乘二 Gram 界已经足够 |
| 完整 Hilbert OPE 收敛 | 否 | 正确分离三点式直接产生 (4.4) |
| 全部格点点值相关函数收敛 | 否 | 固定涂抹、先取格距极限；点态仅在连续 OS 范数中定义 |
| 自旋二点纯幂次及 \(\Delta>1/2\) | 是 | 它决定 Wick 参考阶高于六阶 |
| 分离应力范数或等价 Gram 上界 | 是，尚未证明 | 原始普通概率不紧性不排除该界 |
| 非零 \(\varepsilon^3\) 混合下界 | 是，尚未证明 | (4.1) 是一个明确充分来源，但不能当作已构造的 Ising 三点函数 |
| 场存在、全序列唯一性、全部矩和其他 OS 性质 | 不由本证书得到 | 仍是原题独立任务 |

因此这个版本在逻辑上严格删除了一批径向和谱假设，并更接近可在格点直接测试的分离 Gram 数据。它没有把非 Gaussian 性无条件化：真正的新分析目标是有限且非零的分离应力响应，以及它对偶通道自旋对的定量融合。

## 8. 来源与核验边界

- **[S1]** H. Osborn and A. C. Petkou, *Implications of Conformal Invariance in Field Theories for General Dimensions*, Annals of Physics 231 (1994), 311–362, [arXiv:hep-th/9307010](https://arxiv.org/abs/hep-th/9307010)。2026-10-07 核对原始 PDF 的 (2.23)、(3.1)–(3.2)、(6.20)：分别为应力二点形式、标量应力三点形式和 Ward 归一化。此文的共形与应力前提在本稿均显式列为条件输入。
- **[S2]** K. Osterwalder and R. Schrader, *Axioms for Euclidean Green's Functions*, Communications in Mathematical Physics 31 (1973), 83–112, [原始论文](https://projecteuclid.org/journals/communications-in-mathematical-physics/volume-31/issue-2/Axioms-for-Euclidean-Greens-functions/cmp/1103858969.pdf)，[DOI](https://doi.org/10.1007/BF01645738)。本稿只使用平面反射半内积的商空间与 Cauchy–Schwarz，不援引完整重构定理以填补不存在的格点估计。

球面矩、Taylor 常数、Wick 首项与精确三点积分均在本文中给出可复核推导。其用途是检查证书的逻辑与系数，不是提供临界指数、应力存在性或格点连续极限的数值证据。
