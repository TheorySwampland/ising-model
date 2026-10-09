# Third-normal shear: the cubic tail already closes the OS Dirichlet interface

日期：2026-10-09。Ising 3.3.10，第六批。作者：/root/spectral_boundary。  
状态：SB1–SB26 已由 /root/retained_transport 完整独立重建并批准，见 [非作者独审](review-shear-spectral-boundary.md)；作者已全文读回独审，无未解决的数学修正。本文在题面指定的三维最近邻临界自由态上，证明原 plaquette shear 对第三坐标法向的**任意严格正侧有符号源**具有真正的 OS Dirichlet 界。无需纯幂矩前提 (M)，也无需尚未证明的逆三次谱矩有限。

新增机制是正半轴 Hankel 核的 Schur–Hardy 界。第五批已证的三次谱质量足够；普通 Fourier multiplier 的二次模连续性仍可能有 logarithm。此前把有限逆三次矩作为 OS 界的充分接口是正确的，但它不是必要条件；本稿不修改旧证明。

## 1. 原对象、输入与新结论

始终取原自由临界态 \(\mu_c\)，并令
\[
q(x)=\sigma_x\sigma_{x+e_1+e_2}
-\sigma_{x+e_1}\sigma_{x+e_2},
\qquad q(g)=\sum_xg_xq(x).
\tag{SB1}
\]
真实应力候选是相同 plaquette 中心的
\(Q^0_{12}=-\beta_cq/2\)。没有改变模型、耦合或局部 observable。

记
\[
D_j(g)=\sum_x|g_{x+e_j}-g_x|^2,\qquad
D_{12}=D_1+D_2,\qquad D=D_1+D_2+D_3.
\tag{SB2}
\]
第三批 [shear-spectral-estimate.md](shear-spectral-estimate.md) S4–S5 给一个普通有界卷积算子 \(K\)：其乘子仅依赖第三频率，并且
\[
0\le F(p,t)\le C,\qquad K(p,t)=\kappa(t),
\]
\[
\left|
\mathbb E[\overline{q(f)}q(g)]-\langle f,Kg\rangle_{\ell^2}
\right|
\le C D_{12}(f)^{1/2}D_{12}(g)^{1/2}.
\tag{SB3}
\]
\(K\) 在前两坐标准确为恒等，不是一个待构造的零动量 OS 向量。

第四批 [shear-contact-spectrum.md](shear-contact-spectrum.md) C7 建立规范正尾测度
\[
c_n:=\widehat\kappa_n
=\int_{[0,1]}\lambda^{n-4}\sigma_0(d\lambda),
\qquad n\ge4.
\tag{SB4}
\]
第五批 [shear-transverse-response.md](shear-transverse-response.md) ST5、ST39 已在原态证明
\[
\sigma_0([1-\varepsilon,1])\le C\varepsilon^3,\qquad
0\le c_n\le C n^{-3}\quad(n\ge8).
\tag{SB5}
\]
因为 \(\kappa\) 有界且实偶，有限个短系数也有界。扩大一次常数便得
\[
\boxed{\quad |c_n|\le C n^{-3},\qquad n\ge1. \quad}
\tag{SB6}
\]
本稿不会给短 lag 擅加正性，也不会把它们删掉。

令
\[
\theta_c(x_1,x_2,x_3)=(x_1,x_2,c-x_3),\qquad c\in\mathbb Z.
\tag{SB7}
\]
偶数 \(c\) 是 site plane，奇数 \(c\) 是 bond plane。若有限 profile \(g\) 所有非零项的完整自旋支撑严格处于 \(x_3>c/2\)，则新结论为
\[
\boxed{\quad
0\le \|q(g)\|_{\theta_c}^2
:=\mathbb E[(\theta_c\overline{q(g)})q(g)]
\le C D(g).
\quad}
\tag{SB8}
\]
常数独立于反射面位置、支撑大小和 profile，系数可任意变号或为复数。这里给实际 OS 范数，不只是 vacuum expectation 或普通 covariance modulus。

更精确的边界加权估计是：写 \(m_c=\lfloor c/2\rfloor\)，有
\[
\boxed{\quad
\|q(g)\|_{\theta_c}^2
\le C\left[
D_{12}(g)+
\sum_{\substack{x_\perp\in\mathbb Z^2\\ n\ge1}}
\frac{|g(x_\perp,m_c+n)|^2}{n^2}
\right].
\quad}
\tag{SB9}
\]
正常距离的权重来自反射后源之间的 \(n+m\) 距离。它不要求固定光滑形状或固定正物理间隙。

## 2. 正半轴上的 Schur–Hardy 引理

以下引理只用确定性序列。

**引理。** 设实序列 \(b_\ell\) 满足
\[
|b_\ell|\le A\ell^{-3},\qquad \ell\ge1,
\]
且 \(\tau\in\{0,1\}\)。对任意有限复序列 \(u_n\)、\(n\ge1\)，令 \(u_0=0\)，则
\[
\left|
\sum_{n,m\ge1}\overline{u_n}u_m b_{n+m-\tau}
\right|
\le C A\sum_{n\ge1}\frac{|u_n|^2}{n^2}
\le C' A\sum_{n\ge1}|u_n-u_{n-1}|^2.
\tag{SB10}
\]
右侧最后的和包含源最靠近边界的跳跃，也包含有限源终点处的跳跃。不能先把源延拓为非零常数再使用这个式子。

**第一步：Hankel 核与距离权重。** 先取绝对值，再用
\(2|u_nu_m|\le |u_n|^2+|u_m|^2\)。因为
\[
\sum_{m\ge1}(n+m-\tau)^{-3}
\le\sum_{\ell\ge n}\ell^{-3}
\le\frac{3}{2n^2},
\tag{SB11}
\]
对称性给出 (SB10) 的第一项。不需要 \(b_\ell\ge0\)，所以有限短 lag 自动包含；复数或有符号系数也没有额外问题。

**第二步：离散 Hardy。** 令
\(d_j=u_j-u_{j-1}\)，则
\[
\frac{u_n}{n}=\sum_{j\ge1}H_{nj}d_j,\qquad
H_{nj}=\frac{\mathbf1_{\{j\le n\}}}{n}.
\]
对权重 \(w_j=j^{-1/2}\)，
\[
\sum_jH_{nj}w_j
=\frac1n\sum_{j\le n}j^{-1/2}\le2w_n,
\]
\[
\sum_nH_{nj}w_n
=\sum_{n\ge j}n^{-3/2}\le3w_j.
\]
加权 Schur 检验给 \(\|H\|_{\ell^2\to\ell^2}^2\le6\)，因而
\[
\sum_{n\ge1}\frac{|u_n|^2}{n^2}
\le6\sum_{j\ge1}|d_j|^2.
\tag{SB12}
\]
这个非最优常数足够，且推导本身已给出。有限 \(u\) 的差分 \(d\) 仍有限；在源终点之后，部分和准确回到零。

引理的要点是 Hankel 距离 \(n+m-\tau\)。若换成普通卷积的 \(|n-m|\)，(SB11) 不会给边界距离 \(n^{-2}\)，也不能由此删去普通 Fourier logarithm。

## 3. 精确应用于原第三法向，包括 bond 半层

\(q_{12}\) 的四个端点具有相同的第三坐标，第三坐标反射保持它的符号。因此 (SB7) 的严格正侧条件准确等于
\[
g(x_\perp,x_3)=0\quad\text{unless}\quad x_3\ge m_c+1.
\]
这里没有以 plaquette 中心代替不满足条件的自旋端点；对本分量两者在第三方向恰好相同。

令
\[
\tau_c=c-2m_c\in\{0,1\},\qquad
u_{x_\perp}(n)=g(x_\perp,m_c+n),\quad n\ge1,
\tag{SB13}
\]
并令 \(u_{x_\perp}(n)=0\) 对所有 \(n\le0\)。反射后的负侧 profile 是
\[
(R_cg)(x_\perp,x_3)=g(x_\perp,c-x_3),
\]
且 \(\theta_c\overline{q(g)}=\overline{q(R_cg)}\)。反射保持 \(D_{12}\)。

原 source 第三层 \(m_c+m\) 与反射后的第三层
\(c-(m_c+n)\) 之差，准确为
\[
(m_c+m)-[c-(m_c+n)]
=n+m-\tau_c.
\tag{SB14}
\]
site plane 给 \(n+m\)，bond plane 给 \(n+m-1\)。最小距离分别是二和一，均严格大于零。因而常数 contact \(c_0\) 不出现，而 \(c_1,c_2,c_3\) 必须保留。

由于 \(K\) 在前两坐标为恒等，它的 reflected cross form 正好是
\[
\langle R_cg,Kg\rangle
=
\sum_{x_\perp}\sum_{n,m\ge1}
\overline{u_{x_\perp}(n)}u_{x_\perp}(m)
c_{n+m-\tau_c}.
\tag{SB15}
\]
采用何种 Fourier 指数约定只会先产生 \(c_{-(n+m-\tau_c)}\)；实偶性使它等于此处的 \(c_{n+m-\tau_c}\)。

将 (SB3) 用于 \(R_cg,g\)，并在 (SB15) 的每条法向半线上用 (SB6)、(SB10)，得到
\[
\begin{split}
\|q(g)\|_{\theta_c}^2
&\le
|\langle R_cg,Kg\rangle|+C D_{12}(g)\\
&\le C D_{12}(g)
+C\sum_{x_\perp,n\ge1}\frac{|u_{x_\perp}(n)|^2}{n^2}.
\end{split}
\tag{SB16}
\]
原 Ising RP 给左侧非负；没有为差算子 \(F-\kappa\) 假设正性。横向误差使用的是普通 cross-form Cauchy–Schwarz，反射前后 \(D_{12}\) 相等。

最后零延拓给准确恒等式
\[
\sum_{x_\perp,n\ge1}
|u_{x_\perp}(n)-u_{x_\perp}(n-1)|^2
=D_3(g).
\tag{SB17}
\]
有限 profile 的终端跳跃包含在左侧无限求和中。将 (SB12) 代入 (SB16) 即证明 (SB8)–(SB9)。

所以不存在没有支付的短 lag、半层 shift 或最靠近反射面的 source。法向平面可任意作合法的 site/bond 平移，常数统一。

## 4. 任意外态、一般深度源及完整 off-diagonal sector

对同一个实际 \(\theta_c\)-OS Hilbert 空间中的任意外态 \(P\)，Cauchy–Schwarz 给
\[
\boxed{\quad
|(q(g),P)_{\theta_c}|
\le C^{1/2}D(g)^{1/2}\|P\|_{\theta_c}.
\quad}
\tag{SB18}
\]
\(P\) 可以是柱函数、其有限线性组合，或其 OS 完成中的向量。归一化场乘积的范数没有被设为一；如需其统一矩或范数，仍须另行证明相应前提。

若 \(g\) 的第一层满足 \(x_3-m_c\ge L\ge1\)，(SB9) 还给
\[
\|q(g)\|_{\theta_c}^2
\le C\bigl[D_{12}(g)+L^{-2}\|g\|_2^2\bigr].
\tag{SB19}
\]
这允许法向系数任意不规则，常数不依赖 profile 形状。第五批固定 smooth body、正物理间隙的 \(O(R)\) 预算是其一个直接特例：
\(L\asymp R\)、\(\|g\|_2^2=O(R^3)\)、\(D_{12}(g)=O(R)\)。

对法向 \(e_1,e_2\)，旧 S6 已有更强的 \(C D_{12}(g)\) 界。因此，同一个原 \(q_{12}\) 现在对三个坐标法向都满足 \(C D(g)\)，并保留每个 source 完整 endpoint 的严格正侧条件。立方对称给 \(q_{13},q_{23}\) 同样结论。

进一步，对某个固定坐标反射面，设三个 profile \(E_{ij}\) 的各自完整 plaquette 支撑均严格在正侧。完整对称张量收缩中的非对角部分为
\[
T_{\rm off}^0(E)
=2\sum_{i<j}Q^0_{ij}(E_{ij})
=-\beta_c\sum_{i<j}q_{ij}(E_{ij}).
\]
在这一个 OS Hilbert 空间内用三项 Cauchy–Schwarz，得到
\[
\boxed{\quad
\|T_{\rm off}^0(E)\|_\theta^2
\le C\sum_{i<j}D(E_{ij}).
\quad}
\tag{SB20}
\]
这里每个 profile 的单位差分按它自己的真实 plaquette 锚格定义。半格物理中心是固定平移，不改变单位差分和反射支撑的检查。

(SB20) 是同一 \(Q^0\) 的整个 off-diagonal sector。它没有自动包含对角 \(E_g\) 分量：
[diagonal-shear-variance.md](diagonal-shear-variance.md) 仅建立那些分量的普通 signed 方差，不能把它的结果当作任意坐标法向 OS Dirichlet 输入。

由 (SB8)，有限正侧 profiles 到 OS 向量的线性映射，也连续延拓到这些 profiles 在 \(D^{1/2}\) 范数下的完成。这个说法仅在 OS 空间中解释延拓；不额外断言不在 \(\ell^2\) 中的无限自旋和具有普通 \(L^2(\mu_c)\) 意义。

## 5. 三次质量是这个 OS 接口的准确门槛

在本稿已经具有的普通 transverse cross-form (SB3) 与规范尾表示 (SB4) 下，以下两个存在统一常数的命题等价：

1. \(\sigma_0([1-\varepsilon,1])\le C\varepsilon^3\)；
2. 对第三法向原 site plane、全部有限严格正侧 profiles，
   \(\|q(g)\|_{\theta_0}^2\le C'D(g)\)。

第一项推出第二项已由 §§2–3 证明。以下给反向，说明没有把新的充分条件又误称成无法检验的门槛。

固定非负非零 \(u\in C_c^\infty((1,2))\)。对所有足够大的整数 \(R\ge R_u\ge4\) 定义
\[
a_R(n)=u(n/R),\qquad n\ge1.
\]
其有限采样满足
\[
\sum_n a_R(n)\ge cR,\qquad
\sum_n|a_R(n)-a_R(n-1)|^2\le C R^{-1}.
\tag{SB21}
\]
取任意标准有限 transverse product bump \(v_L(x_\perp)\)，使
\(\|v_L\|_2=1\)、\(D_{12}(v_L)=O(L^{-2})\)，并令
\(g_{R,L}(x_\perp,n)=v_L(x_\perp)a_R(n)\)。

先固定 \(R\)，再令 \(L\to\infty\)。由 (SB3)，
\[
\|q(g_{R,L})\|_{\theta_0}^2
-\sum_{n,m}\!a_R(n)a_R(m)c_{n+m}
=O(RL^{-2}).
\]
假设第二项，且
\(D(g_{R,L})=O(RL^{-2}+R^{-1})\)，得到
\[
\sum_{n,m}a_R(n)a_R(m)c_{n+m}\le C R^{-1}.
\tag{SB22}
\]
这个次序没有同时送 \(R,L\) 到无穷，也没有使用 sharp transverse plane wave。

此时 \(n,m\) 均在 \((R,2R)\)，所以全部 lag 已超过安全尾起点四。由 (SB4)，左侧准确为
\[
\int \lambda^{-4}
\left(\sum_n a_R(n)\lambda^n\right)^2\,\sigma_0(d\lambda),
\]
其中总式按有限非负幂多项式解释 \(\lambda=0\)。只限制
\(\lambda\in[1-R^{-1},1]\) 时，无负幂端点问题；而
\(\lambda^n\ge c>0\) 对 \(n\le2R\) 统一成立。因此
\[
\sum_{n,m}a_R(n)a_R(m)c_{n+m}
\ge cR^2\sigma_0([1-R^{-1},1]).
\]
与 (SB22) 合并，得
\[
\sigma_0([1-R^{-1},1])\le C R^{-3}.
\tag{SB23}
\]
单调性及 \(R=\lfloor\varepsilon^{-1}\rfloor\) 把它扩到所有小实 \(\varepsilon>0\)，有限总质量吸收其余范围。

所以三次质量准确对应这个全 profile 的正侧 OS Dirichlet 接口。第五批已经证明其一，本稿完成另一方向的实际使用；不需要更强的 Dini 型逆三次可积性。

## 6. 为什么普通 Fourier logarithm 可以保留

旧 C12 的准确等价是
\[
|\kappa(t)-\kappa(0)|\le C(1-\cos t)
\quad\Longleftrightarrow\quad
\int_{[1/2,1)}(1-\lambda)^{-3}\sigma_0(d\lambda)<\infty.
\tag{SB24}
\]
本稿不改变这一等价。它关乎普通 translation-invariant Fourier multiplier，而 (SB8) 关乎正半空间上的 reflected Hankel form；后者可以有更小的算子范数。

一个明确标量校准说明二者确实有区别。令
\[
\nu(d\lambda)=
\mathbf1_{[1/2,1)}(1-\lambda)^2\,d\lambda,\qquad
\sigma_0(d\lambda)=\lambda^4\nu(d\lambda),
\]
\[
\kappa(t)=\int_{[1/2,1)}
\frac{1-\lambda^2}{(1-\lambda)^2+2\lambda(1-\cos t)}
\,\nu(d\lambda).
\tag{SB25}
\]
它是有界非负的 Poisson mixture，且所有 Fourier coefficients 都是正矩。其尾测度满足
\[
\sigma_0([1-\varepsilon,1])\asymp\varepsilon^3,\qquad
\int(1-\lambda)^{-3}d\sigma_0=\infty.
\]
写 \(s=1-\cos t\)、\(\delta=1-\lambda\)，直接相减得
\[
\kappa(0)-\kappa(t)
=s\int_{1/2}^1
\frac{2\lambda(1+\lambda)\delta}{\delta^2+2\lambda s}\,d\lambda
\asymp s\log(1/s)
\quad(s\downarrow0).
\tag{SB26}
\]
然而其 \(c_n=O(n^{-3})\)，故所有正半轴 Hankel forms 仍满足 (SB10) 的无 logarithm Dirichlet 界。

这个例子只是标量正尾与半轴算子关系的校准。没有构造原临界 Ising 的 \(\sigma_0\)，没有声称它满足三种 shear 的全部 native reflection 字符或张量混合 RP，亦没有给原题的反例。

**旧稿措辞的接续更正。** C12–C14 的“有限逆三次矩 \(\Rightarrow\) ordinary 二次余项 \(\Rightarrow\) OS Dirichlet”链条完全有效。ST §9 第一点的“Dirichlet multiplier 接口”可以明确限定为 ordinary Fourier multiplier；在这一范围内，有限逆三次矩仍是实际未闭合条件。

但 [open-estimate.md](open-estimate.md) 第 11.1 节确有未作这个限定的原句：“要获得无对数的任意 profile 第三法向 Dirichlet 界，需要越过这个边界”。该句把 ordinary Fourier 路线的充分条件列成了全 profile OS Dirichlet 界的必要前置，**这个接续判断确实过强**，不能只归因于一种可能的读者理解。本稿 (SB8)–(SB17) 已用 Hankel–Hardy 机制证明无需越过该边界；(SB21)–(SB23) 进一步给出正确的三次质量门槛。这里明确保留原文字、错误范围和更正依据，供第六批接续索引直接修订；旧 C/ST 的数学证明与已审结论保持不变。

## 7. 对应力与完整共形问题的贡献和边界

本稿把第五批的固定 smooth positive-gap body estimate 提升为全有限源、合法 site/bond 面、实际 OS 完成与任意外态的统一接口。它特别允许形状、支撑和符号随网格变化，只需支付明确的 \(D(g)\) 或 (SB9) 边界权重；不再需要每次先把源归入一个固定 smooth profile 家族。

但 raw body source 仍有
\[
D(g_R)=O(R),\qquad
\|q(g_R)\|_\theta^2=O(R),
\]
所以没有得到维数三应力所期待的 raw \(O(1)\) 平方范数。六次 joint low mass、四次轴质量以及更强 transverse suppression 仍未证明。三次上界本身也不是实际范数发散下界。

同一个有限非零 Ward 幅度 \(Z_T\)、原保留态的一致源响应、完整对角应力 sector、trace/Weyl、canonical contacts 和 SCT 连接区域仍有独立义务。本稿不从 Sobolev source bound 推出这些 Ward 关系。原题固定纯幂归一化、全实网格非零非高斯场及完整 Möbius 协变均未解决。

## 8. 探测记录与来源范围

本批先探测了两类继续压低谱阶的路径：将 ST20 的单个 translate 改为多尺度半轴 source，以及利用三种 cube-centered shear 的混合极化。仅重复标量 cubic bootstrap 不会支付 \(\int\delta^{-3}d\sigma_0\)；native cubic 符号也不能直接作为连续自旋二 unitarity 输入。没有把未经证明的 mixed Fourier derivative 或连续旋转匹配写入本稿的实际结论。

随后发现真正可直接闭合的是上述 Hankel–Hardy 接口。它利用的是已有临界证据的新算子后果，既不需要再次跑有限 plaquette 检查，也不依赖某个未读 peer 的新结论。新的风险集中在短 lag、bond 半层和 source 零延拓；§§2–3 已逐项给出可独立检查的解析证明。

已完整阅读本 unit 的 ENTRY.md、input/problem.md、input/README.md 和仓库 AGENTS.md；未读 AGENTS2.md。采用文件均位于本 unit。固定阅读基线为 commit
b30254c00b4bf9e5e6e52951ba0e11b69f0fa8d9；root 已核对本 unit 的 133 个文件与第五批发布后内容一致。以下采用/核查范围和本地 Git blob hashes 可供接续核验：

| 文件 | blob | 本稿用途 |
|---|---|---|
| shear-transverse-response.md | 12893bf6d604f50a27b4e1c8ba760129756e5738 | 全文读取；采用 ST5、ST39，不重做其 bootstrap |
| review-shear-transverse-response.md | 0a4d8e7238dfa8a2fa1932dd8a8ed0aa368b3600 | 全文读取；核对实际原态、尾起点与已有结论边界 |
| shear-contact-spectrum.md | fabd8bf072be5479eeabdb5d68085a65bdaaa313 | 全文读取；采用规范 C7 与 ordinary 等价 C12，核查旧 OS 充分路线 |
| review-shear-contact-spectrum.md | 2922389035e00173af932277a7d0ec8a941965ef | 全文读取；核对 C12 的必要性仅针对 ordinary modulus |
| shear-spectral-estimate.md | 83cc85d04ecdae260ff672ad86c1664e783db807 | 读取实际谱/正转移/OS 推导，采用 S4–S7 的 cross form 与两个坐标法向 |
| diagonal-shear-variance.md | 251805bf719fb5d9de50b1a25a3329df548dafd7 | 全文读取；只核清同一 \(Q^0\) 的系数与对角范围，不采用不存在的 diagonal OS 界 |

另做了一次 native tensor RP / lattice spectral condition 的公开检索筛查；未找到可以直接采用的新原始定理，未把搜索摘要、二手场论叙述或未经核验的全模型主张作为证明输入。本文实际推导只依赖上述已审原格点结论和 §2 的完整确定性引理。

