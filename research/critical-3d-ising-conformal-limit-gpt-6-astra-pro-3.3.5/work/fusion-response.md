# Fused anisotropic response

日期：2026-10-07。研究对象始终为固定三维零场最近邻临界 Ising 的无限体积自由态。这里采用轴标记 \(e_0,e_1,e_2\)。

**状态。** 下述实际点核估计已有完整证明，并经 root 与另一研究分支独立复核通过，见 [review-fusion-response.md](review-fusion-response.md)。关键新增输入是另一个平等 unit 已证明的各向异性源 \(\ell^2\) 方差界；这里不把该输入重新归为原创。主结论没有场 law、(P)、连续旋转或非高斯前提：

\[
\boxed{
\left|\operatorname{Cov}(d_{ij}(x),d_{k\ell}(y))\right|
 \le \frac{C}{(1+|x-y|_\infty)^3},
}
\tag{F1}
\]

\[
\boxed{
\left|\operatorname{Cov}(d_{ij}(x),B_k(y))\right|
 \le \frac{C}{(1+|x-y|_\infty)^{5/2}}.
}
\tag{F2}
\]

其中

\[
B_i(x)=\sigma_x\sigma_{x+e_i},
\qquad
d_{ij}(x)=B_i(x)-B_j(x),
\qquad
D_{ij}(h)=\sum_xh_xd_{ij}(x).
\]

指数 \(3\) 是边界可积指数，不能把 (F1) 称为三维绝对可求和性。固定正物理反射间隙内的有界三维体源仍只得到 \(O(a^{-3})\) 范数平方上界。这里也不宣称应力维数、Ward 恒等式或正的非高斯幅度已经建立。

## 1. 输入、来源与独立重建

### 1.1 已有各向异性方差定理

在固定提交
[f245ef496b4de1c8fba44871c6b1f1f2afa9163c](https://github.com/TheorySwampland/ising-model/commit/f245ef496b4de1c8fba44871c6b1f1f2afa9163c)
完整读取并重建了 -2 unit 的：

- [Anisotropic bond variance](https://github.com/TheorySwampland/ising-model/blob/f245ef496b4de1c8fba44871c6b1f1f2afa9163c/research/critical-3d-ising-conformal-limit-2/msg/anisotropic-bond-variance.md)，blob \(d7020bc36ae9b33cae84aad01cbba7a2eeb441eb\)；
- [Review of anisotropic bond variance](https://github.com/TheorySwampland/ising-model/blob/f245ef496b4de1c8fba44871c6b1f1f2afa9163c/research/critical-3d-ising-conformal-limit-2/msg/anisotropic-bond-variance-review.md)，blob \(8782208fe50f9f60d02f9bfbe838ef4f179f5e86\)。

被本稿采用的是

\[
\operatorname{Var}D_{ij}(h)\le C_0\|h\|_{\ell^2}^2
\tag{F3}
\]

对任意有限实源成立，常数与支集位置、直径、形状和符号无关。复数源由实虚部分或复化得到同一类型界。所有 \(d_{ij}\) 的均值均为零。

复核的要点如下。对 \(q=x_i-x_j\) 分成两个奇偶层，反射中点把前向差 \(d_{ij}\) 精确变号；源宽度为三个整数层，所以滞后 \(n\ge2\) 的整个有限切向协方差矩阵 \(C_n\) 非正。令 \(A_n=-C_n\succeq0\)，普通 Toeplitz 协方差的 Fejér 正性给出

\[
\sum_{n\ge2}A_n\preceq\tfrac12C_0+C_1,
\qquad
0\preceq\mathcal C(t)\preceq6C_0.
\]

矩阵 Parseval 因而允许各层采用不同切向系数，不要求共同 profile。两个奇偶类后得到因子 \(12\) 的切片界；再用 \(d_{12}=d_{10}-d_{20}\) 做第二次切片，降到体对角线。实际红外界和普通 Lebowitz 界使该线上的绝对协方差被 \((1+|n|)^{-2}\) 控制，给出 (F3)。全过程保留的都是普通协方差形式。

本稿不重复采用该来源的热变形附录；新的实际红外端点及其真实 Gibbs 识别另由 root 处理。

### 1.2 原生正转移

[normal-extension.md](normal-extension.md) §2 及
[normal-regularity.md](normal-regularity.md) 已在完整半空间柱函数空间构造如下算子。对任一原生法向

\[
v\in\{\pm e_i,\ \pm e_i\pm e_j:i\ne j\},
\qquad d_v=|v|^2\in\{1,2\},
\]

整数平面 \(v\cdot x=c\) 的反射商具有正自伴收缩

\[
0\le T_v\le I.
\tag{F4}
\]

算子表示正向平移 \(v\)，不是把层号一概增加一。对角法向平移一次使 \(v\cdot x\) 增加二。

本稿只使用实际柱函数、有限平移和这个已构造的 Hilbert 商。无需无限半空间条件独立性的额外命题，也不把不同法向的转移算子放在同一个 Hilbert 空间中相乘。

### 1.3 标量输入

实际临界态满足

\[
G(z)\le C_{\rm IR}(1+|z|)^{-1},
\tag{F5}
\]

以及

\[
0\le\operatorname{Cov}(\sigma_a\sigma_b,\sigma_c\sigma_d)
\le G(a-c)G(b-d)+G(a-d)G(b-c).
\tag{F6}
\]

红外与 MMS 的具体范围核对
[Aizenman–Duminil-Copin, v4, §5.1 与 Theorem 5.6](https://arxiv.org/html/1912.07973v4)：
先由尺度一的滑动 susceptibility 界得到 \(\chi_R\le CR^2\)，再用 MMS 平均得到 (F5)。这些输入包括三维临界点。

(F1) 的新增平滑步骤只使用 (F3)、(F4)；(F5) 已包含在 (F3) 的来源证明中。(F2) 另外使用 (F5)、(F6)。

## 2. 同时分隔两小盒的原生整数基

令 \(r=y-x\ne0\)，\(R=|r|_\infty\)。取主坐标 \(i\) 使 \(|r_i|=R\)，并令 \(\varepsilon_i=\operatorname{sgn}r_i\)。其余坐标 \(j,k\) 的符号 \(\varepsilon_j,\varepsilon_k\) 取相应非零分量的符号；分量为零时任取。

定义

\[
v_0=\varepsilon_i e_i,\qquad
v_1=\varepsilon_i e_i+\varepsilon_j e_j,\qquad
v_2=\varepsilon_i e_i+\varepsilon_k e_k.
\tag{F7}
\]

这三个向量都是原生反射法向，组成一个 unimodular 整数基，并且

\[
v_\alpha\cdot r\ge R\qquad(\alpha=0,1,2).
\tag{F8}
\]

取两扩大锚点盒

\[
U^*=x+Q_{R/20},\qquad V^*=y+Q_{R/20}.
\]

只取其中的格点。任意 \(u\in U^*,w\in V^*\) 满足

\[
v_\alpha\cdot(w-u)\ge 4R/5.
\]

每个 \(d\) 的各自旋端点在法向投影上最多偏离锚点一层。因此，当 \(R\) 足够大时，这三个平面方向都以至少 \(3R/4\) 的间隙，严格分隔两个盒中任意源的所有自旋端点。

后续源 profile 完全任意，可以随 \(R\) 改变，也不要求相同、非负或反射对称。几何只依赖两扩大盒。有限个小 \(R\) 最后由自旋有界性并入常数。

## 3. 保留符号的局部算子差分界

固定上述一个 \(v\)，取整数反射平面 \(q=c\) 刚好位于整个低侧扩大源的上方。平面选择与具体系数无关。记 \(\theta_c\) 为该反射。

先取任意有限源

\[
A_h=D_{ij}(h),\quad \operatorname{supp}h\subset U^*,
\qquad
B_g=D_{k\ell}(g),\quad \operatorname{supp}g\subset V^*.
\]

令

\[
L=\left\lfloor\frac{R}{8d_v}\right\rfloor,\quad
F_h=\theta_c A_h,\quad
G_g=\tau_{-Lv}B_g,
\]

其中 \(\tau_w\) 表示将 observable 的全部自旋端点平移 \(w\)。高侧 observable 内移 \(Lv\) 以后仍与平面保持 \(cR\) 距离。两个 observable 都在对应反射 Hilbert 空间的正侧。

反射不改变普通方差，故普通 Cauchy–Schwarz 与 (F3) 给出

\[
\|F_h\|_\theta\le\sqrt{C_0}\|h\|_2,\qquad
\|G_g\|_\theta\le\sqrt{C_0}\|g\|_2.
\tag{F9}
\]

另一方面，实际协方差有精确表达

\[
\operatorname{Cov}(A_h,B_g)
=(F_h,T_v^L G_g)_\theta.
\tag{F10}
\]

所有源均值为零。这里没有使用带额外反射的切片不等式。

令 \(\nabla_v f(z)=f(z+v)-f(z)\)。把低侧源向外平移 \(-v\)，反射后变为 \(T_v\)；因而低侧中心的 \(m\) 阶向外差分在 (F10) 中插入 \((T_v-I)^m\)。对 \(0\le\lambda\le1\)，

\[
\lambda^L(1-\lambda)^m
\le
\left(\frac{m}{eL}\right)^m
\tag{F11}
\]

在 \(m\ge1\) 时成立；\(m=0\) 用上界一。

记平移不变的实际混合协方差核

\[
C_{ij,k\ell}(u,w)=\operatorname{Cov}(d_{ij}(u),d_{k\ell}(w)).
\]

于是

\[
\left|
\sum_{u,w}h_u g_w
 \nabla_{-v,u}^{\,m}C_{ij,k\ell}(u,w)
\right|
\le
C_0\left(\frac{C m}{R}\right)^m\|h\|_2\|g\|_2.
\tag{F12}
\]

这是对任意不同两侧源的算子范数估计。高侧中心向外平移给同样的右侧差分界。有限阶相反方向的差分，可把差分基点平移 \(mv\) 后写成向外差分。核心点核 (F1) 只需 \(0\le m\le4\)，窄 cutoff 的四步扩张始终留在扩大盒中。§4.5 的固定高阶加强则先固定所需阶数，再扩大 \(R\) 的下阈值，使对应有限步扩张仍留在同一扩大盒；不要求对任意增长阶数有共同阈值。

变换一个法向时，只在该法向自己的反射 Hilbert 空间中使用 (F10)–(F12)。三个方向的结论随后作为普通 \(\ell^2\) 算子估计使用；没有混用不同的 OS 内积。

## 4. 截断、四阶差分与两侧插值

### 4.1 截断后的普通协方差算子

由 (F3) 和普通协方差 Cauchy–Schwarz，核 \(C_{ij,k\ell}\) 在有限源上定义一个有界算子

\[
C:\ell^2(\mathbb Z^3)\longrightarrow\ell^2(\mathbb Z^3),
\qquad \|C\|\le C_0.
\]

取固定光滑 cutoff 的格点采样 \(\chi_x,\chi_y\)，分别支撑在半径 \(R/100\) 的两盒中，在半径 \(R/200\) 的盒上等于一。所有后续固定阶点差分的采样点，都须包含在各自的等一区域内；这由固定阶数及方向后增大 \(R\) 保证。定义

\[
K=M_{\chi_x}\,C\,M_{\chi_y}.
\tag{F13}
\]

这是有限秩普通 \(\ell^2\) 算子。所有 \(j\le4\) 的 cutoff 差分满足

\[
\|\nabla_v^j\chi_x\|_\infty+
\|\nabla_v^j\chi_y\|_\infty\le C_jR^{-j}.
\]

以 \(\nabla_v^4(\chi_x f)\) 为例，离散 Leibniz 公式将它写成五项之和；每项是适当平移后的 \(j\) 阶 cutoff 差分乘以 \((4-j)\) 阶 \(f\) 差分，系数为 \(\binom4j\)。所有被平移的锚点仍在 \(U^*\)。因此 (F12) 给出

\[
\|\nabla_v^mK\|_{\ell^2\to\ell^2}\le C_mR^{-m},
\qquad 0\le m\le4.
\tag{F14}
\]

对 \(K^*\) 重复相同论证，得到右侧差分界。该步骤确实允许任意输入向量；没有先把两侧 source 固定成同一个 profile，也没有把切向矩阵元素逐项取绝对值。

### 4.2 四阶正算子

在同一个普通格点 \(\ell^2\) 空间中令

\[
A_R
=
I+R^4\sum_{\alpha=0}^2
 \big(\nabla_{v_\alpha}^*\nabla_{v_\alpha}\big)^2.
\tag{F15}
\]

对于每个固定 \(R\)，\(A_R\) 有界、自伴、正且 \(A_R\ge I\)。它的算子范数允许随 \(R\) 增长；逆算子始终存在。

因为 \((\nabla_v^*\nabla_v)^2\) 是一个平移后的纯四阶差分，(F14) 给出

\[
\|A_RK\|\le C,\qquad \|KA_R\|\le C.
\tag{F16}
\]

这里没有出现未经证明的不同法向混合差分估计。

### 4.3 只插值普通有界算子

考虑条带 \(0\le\Re z\le1\) 中的

\[
F(z)=A_R^z K A_R^{1-z}.
\]

由于 \(A_R\) 在每个固定 \(R\) 下有界且正可逆，标量矩阵元都是全纯的。虚幂是酉算子，故

\[
\|F(it)\|=\|K A_R\|\le C,
\qquad
\|F(1+it)\|=\|A_R K\|\le C.
\]

逐矩阵元应用三线定理，得到

\[
\boxed{\|A_R^{1/2}K A_R^{1/2}\|\le C.}
\tag{F17}
\]

这个插值位于普通 \(\ell^2\) 中；(F17) 不是一个新假设的 OS 正性结论。

### 4.4 格点点值的成本

\(A_R\) 的 Fourier 符号为

\[
a_R(p)=
1+R^4\sum_{\alpha=0}^2
 |e^{ip\cdot v_\alpha}-1|^4.
\]

(F7) 的 unimodular 性使

\[
p\longmapsto
(p\cdot v_0,p\cdot v_1,p\cdot v_2)\pmod{2\pi}
\]

为保持 Haar 测度的 torus 自同构，没有额外零点。利用
\(|e^{it}-1|\ge2|t|/\pi\) 对 \(|t|\le\pi\) 的界，

\[
\begin{aligned}
\|A_R^{-1/2}\delta_x\|_2^2
&=
\frac1{(2\pi)^3}
\int_{[-\pi,\pi]^3}\frac{dp}{a_R(p)}\\
&\le
C\int_{[-\pi,\pi]^3}
 \frac{dp}{1+cR^4|p|^4}
\le CR^{-3}.
\end{aligned}
\tag{F18}
\]

最后一个积分在三维有限。故当 cutoff 在 \(x,y\) 等于一时，

\[
\begin{aligned}
|C_{ij,k\ell}(x,y)|
&=|\langle\delta_x,K\delta_y\rangle|\\
&\le
\|A_R^{-1/2}\delta_x\|_2\,
\|A_R^{1/2}KA_R^{1/2}\|\,
\|A_R^{-1/2}\delta_y\|_2\\
&\le CR^{-3}.
\end{aligned}
\]

这证明 (F1)。所有主坐标与符号只有有限种选择，常数统一。小距离用 \(|d_{ij}|\le2\) 吸收。

### 4.5 全部固定阶实际格点差分

这个方法还给出真正的融合核差分控制。令 \(m,n\ge0\) 为固定整数，\(w,\omega\in\mathbb Z^3\) 为固定方向。则

\[
\boxed{
\left|
\nabla_{w,x}^{\,m}\nabla_{\omega,y}^{\,n}
\operatorname{Cov}(d_{ij}(x),d_{k\ell}(y))
\right|
\le
\frac{C_{m,n,w,\omega}}
{(1+|x-y|_\infty)^{3+m+n}}.
}
\tag{F31}
\]

这里未除以格距；\(\nabla_w\) 是原始整数格点差分。

证明时先固定 \(m,n,w,\omega\)，取
\(s=\max(m,n)+2\)。将 (F15) 改为

\[
A_{R,s}
=I+R^{2s}\sum_{\alpha=0}^2
(\nabla_{v_\alpha}^*\nabla_{v_\alpha})^s.
\tag{F32}
\]

对每个固定 \(s\)，(F12) 和 \(2s\) 阶离散 cutoff Leibniz 给
\[
\|A_{R,s}K\|+\|KA_{R,s}\|\le C_s.
\]
每个求和项仍是一个平移后的纯 \(2s\) 阶差分。取 \(R\) 大于依赖 \(s,m,n,w,\omega\) 的有限阈值，使 cutoff 的全部差分支集留在扩大盒中，且最终点差分的采样位置留在等一区域。§4.3 的固定 \(R\) 三线论证原样给出
\[
\|A_{R,s}^{1/2}K A_{R,s}^{1/2}\|\le C_s.
\]

写 \(u_\alpha=p\cdot v_\alpha\pmod{2\pi}\)，并取
\(u_\alpha\in[-\pi,\pi]\)。因为 \(w\) 是整数基 \(v_\alpha\) 的固定整数线性组合，
\[
|e^{ip\cdot w}-1|
\le C_w|u|.
\]
故带 \(m\) 阶点差分的 delta 代价满足
\[
\begin{aligned}
\|A_{R,s}^{-1/2}(\nabla_w^*)^m\delta_x\|_2^2
&=
\frac1{(2\pi)^3}
\int
\frac{|e^{ip\cdot w}-1|^{2m}}
{1+R^{2s}\sum_\alpha|e^{ip\cdot v_\alpha}-1|^{2s}}\,dp\\
&\le
C_{m,s,w}R^{-3-2m}
\int_{\mathbb R^3}
\frac{|\xi|^{2m}}{1+c_s|\xi|^{2s}}\,d\xi\\
&\le C_{m,s,w}R^{-3-2m}.
\end{aligned}
\tag{F33}
\]
三维积分有限恰需 \(2s>3+2m\)，所选 \(s\) 同时满足 \(m,n\) 的要求。两侧分别用 (F33)，再用两侧算子界，即得到 \(R^{-3-m-n}\)。有限的较小 \(R\) 由有界自旋和有限阶差分的有限系数和吸收。

常数允许依赖固定阶数和固定方向。本节没有证明这些常数具有共同阶乘控制或共同解析半径，也没有把阶数与 \(R\) 同时增长的情形包含在结论内。

## 5. 一侧融合源与任意中心化两自旋

这一节不把两自旋的内部距离当成正尺度条件。

取一个低侧锚点盒和两个高侧自旋位置 \(u,v\)，假设对某三个 unimodular 原生法向，低侧扩大盒与两个外部位置均有 \(cR\) 严格分隔。对各法向做上一节同样的内移，且内移后外部两点仍距平面至少 \(c'R\)。

令

\[
X_{u,v}=\sigma_u\sigma_v-G(u-v).
\]

它可以是最近邻键的中心化版本，甚至允许 \(u=v\)，后者恒为零。对内移后的两个位置 \(u',v'\)，有

\[
\begin{aligned}
\|X_{u',v'}\|_\theta^2
&=
\operatorname{Cov}
(\sigma_{\theta u'}\sigma_{\theta v'},\sigma_{u'}\sigma_{v'})\\
&\le
G(\theta u'-u')G(\theta v'-v')
+
G(\theta u'-v')G(\theta v'-u').
\end{aligned}
\tag{F19}
\]

内部配对 \(G(u'-v')^2\) 已经被中心化准确减去。所有右侧距离都是跨面的 \(cR\) 量级下界。因此实际红外界给出

\[
\|X_{u',v'}\|_\theta\le CR^{-1}.
\tag{F20}
\]

重复 (F10)–(F12)，但仅对融合源使用 (F3)，可得响应函数

\[
r(z)=\operatorname{Cov}(d_{ij}(z),\sigma_u\sigma_v)
\]

的局部估计

\[
\|\nabla_{-v_\alpha}^{\,m}r\|_{\ell^2(U^*)}
\le
C\left(\frac{Cm}{R}\right)^m R^{-1}.
\tag{F21}
\]

零阶仍取括号为一。只用二阶 cutoff Leibniz，令 \(f=\chi r\)，便有

\[
\|f\|_2^2+
R^4\sum_\alpha\|\nabla_{v_\alpha}^2 f\|_2^2
\le CR^{-2}.
\]

Fourier Cauchy–Schwarz 与 (F18) 给

\[
|r(z)|\le CR^{-5/2}
\tag{F22}
\]

于内盒。取外部位置 \(u=y,v=y+e_k\)，第二节的三个法向同时分隔两个小簇，便得到全方向的 (F2)。

因此，内部键长一并不妨碍 (F2)。被控制的是一个真实局部复合算符的混合响应。该估计并非把四点核的离对角解析常数直接取到碰撞处。

### 5.1 强幂上界或已有 law 子序列

若另外有 \(G(z)\le C(1+|z|)^{-p}\)，(F20) 改为 \(CR^{-p}\)，从而

\[
|\operatorname{Cov}(d_{ij}(z),\sigma_u\sigma_v)|
\le CR^{-3/2-p}
\tag{F23}
\]

在同一几何下成立。

更弱地，只取一个已有的固定幂场 law 子序列

\[
\Phi_{a_j}\Rightarrow\Phi,
\qquad
\Phi_a(f)=c\,a^{3-\Delta}\sum_z\sigma_zf(az).
\]

本 unit 的同子序列固定环带二点界使 \(c^2a^{-2\Delta}G\) 在所有相关跨面环带上有界。只要物理源区域与这三个反射后的外部点保持固定正间隙，且相关物理位置落在固定紧集内，(F19) 给归一化外部两自旋的统一 OS 范数。于是沿原子序列

\[
\boxed{
\left|
c^2a^{-2\Delta}
\operatorname{Cov}(d_{ij}(z),\sigma_u\sigma_v)
\right|
\le C a^{3/2}.
}
\tag{F24}
\]

这条结论不添加全尺度 (P)，也不要求外部两点彼此离对角。若它们是一个键，先在临界态中心化再应用 (F19)。物理几何、法向基与紧集固定以后，常数才固定。

(F24) 没有推广到任意三点构型：外部两点若分居融合中心两侧，共同三法向分隔条件可能失败。全 \(\operatorname{Conf}_n\) 上已有的解析延拓并不自动补上这里额外需要的源侧 \(\ell^2\) 范数。

### 5.2 单侧固定阶差分

对固定 \(m\ge0\)、固定 \(w\in\mathbb Z^3\)，(F2) 加强为
\[
\boxed{
\left|
\nabla_{w,x}^{\,m}
\operatorname{Cov}(d_{ij}(x),B_k(y))
\right|
\le
\frac{C_{m,w}}{(1+|x-y|_\infty)^{5/2+m}}.
}
\tag{F34}
\]

具体地，取 \(s=m+2\)、\(f=\chi r\)。由 (F21) 的所有固定纯阶差分及 \(s\) 阶 cutoff Leibniz，
\[
\|A_{R,s}^{1/2}f\|_2^2
=
\|f\|_2^2+
R^{2s}\sum_\alpha\|\nabla_{v_\alpha}^{\,s}f\|_2^2
\le C_s R^{-2}.
\]
用 (F33) 的单侧 delta 代价，得到
\(|\nabla_w^m r(x)|\le C_{m,w}R^{-5/2-m}\)。
所有点差分采样位置必须位于 cutoff 的等一区域内；固定阶数与方向后增大 \(R\) 即可保证。小距离仍由有界自旋吸收。

在 (F23) 的强幂前提下，同样得到 \(R^{-3/2-p-m}\)。在 (F24) 的固定 law 子序列及固定共同分隔几何下，归一化混合响应的原始 \(m\) 阶整数差分被 \(C_{m,w}a^{3/2+m}\) 控制。因而对应的 \(a^{-m}\) 物理差分仍为 \(O(a^{3/2})\)。这仍只是每阶固定的上界；没有得到一个非零重整化融合极限。

## 6. 真实局部耦合响应与反射源的形状

对固定有限支集的耦合扰动，可以直接使用实际 Gibbs 密度的有限指数倾斜。特别地，在一个锚点 \(x\) 将 \(i\) 方向键耦合增加 \(\lambda\)、\(j\) 方向减少 \(\lambda\)，对充分小的有符号 \(\lambda\) 耦合仍非负，且

\[
\left.\frac{d}{d\lambda}\langle O\rangle_\lambda\right|_{\lambda=0}
=
\operatorname{Cov}(O,d_{ij}(x)).
\tag{F25}
\]

因此 (F1)、(F2) 分别给真实远端各向异性键差响应和方向键能量响应的全方向上界。对有限支集 \(O\)，微分与无限自由耗尽的交换仅涉及一个固定有界局部密度；不需要形式 Ward 作用。

令时间反射为 \(\theta(x_0,x_1,x_2)=(-x_0,x_1,x_2)\)，取空间分量 \(d_{12}\)。若所有源端点严格位于 \(x_0>0\)，源锚点离平面至少 \(\rho R\)，则

\[
\begin{aligned}
0\le \|D_{12}(h)\|_\theta^2
&=
\sum_{x,y}h_xh_y
 \operatorname{Cov}(d_{12}(\theta x),d_{12}(y))\\
&\le
CR^{-3}\|h\|_{\ell^1}^2.
\end{aligned}
\]

结合已有普通方差界：

\[
\boxed{
\|D_{12}(h)\|_\theta^2
\le C\min\{\|h\|_2^2,\ R^{-3}\|h\|_1^2\}.
}
\tag{F26}
\]

系数可任意变号。这个分离上界保留物理反射间隙，且有真实的支集大小收益。例如有界系数的二维格点片含 \(O(R^2)\) 个锚点时，得到 \(O(R)\)，比直接方差的 \(O(R^2)\) 更小；三维体源含 \(O(R^3)\) 个锚点时，仍为 \(O(R^3)\)。

因此固定物理体源、\(R\asymp a^{-1}\) 时，(F26) 仍为 \(O(a^{-3})\)。这是一个上界，不证明发散，也不证明证书的归一化无关比值为正。

## 7. 两个反射的正性不能直接相乘

### 7.1 切片的额外需求

已有方差切片中，空间对角反射 \(\tau\) 将对应 \(d_{ij}\) 变号。若在协方差中再插入时间反射 \(\theta\)，原来滞后矩阵的负性会要求一种形如

\[
\mathbb E[(\theta\tau F)F]\ge0
\tag{F27}
\]

的乘积反射正性。即使 \(\theta,\tau\) 交换，分别的反射正性也不推出 (F27)。

本稿的正转移证明避开了这个附加假设：所有方向差分先在各自合法的 OS 空间证明，然后只在普通 \(\ell^2\) 算子上插值。

### 7.2 一个精确的有限 Ising 失败证书

下面是三维格点中的有限自由最近邻域，不是 Gaussian/Wick 替代模型。

取

\[
\Lambda=
\{(t,\max(s,0),\max(-s,0)):
t=-1,0,1,2,\ s=-2,-1,0,1,2\}.
\]

它有 20 个顶点、31 条诱导最近邻边，图同构于 \(P_4\times P_5\)。所有存在的边采用同一个铁磁耦合 \(\beta>0\)。

考虑

\[
\theta(t,s)=(1-t,s),
\qquad
\tau(t,s)=(t,-s).
\]

在三维坐标中，\(\theta\) 是时间键平面 \(x_0=1/2\) 的反射，\(\tau\) 是交换 \(x_1,x_2\) 的对角站点平面反射。它们交换且保持全部诱导边。前者具有通常的铁磁跨键展开正性；后者可在固定平面自旋后使用两侧条件独立。因此各自都具有完整有限域 RP。

令

\[
F=
\sigma_{(1,1)}
\big(\sigma_{(1,2)}-\sigma_{(2,1)}\big).
\tag{F28}
\]

这里下标用 \((t,s)\) 参数。它正是锚点 \((1,1,0)\) 的方向键差 \(d_{10}\)，所有端点严格位于两个反射的正半侧；它还属于全局自旋翻转的偶子空间。

置 \(q=e^{2\beta}\)。对全部 \(2^{20}\) 个自旋配置逐一精确计数，按相同自旋端点边的数目收集权重，可写

\[
\mathbb E_\Lambda[(\theta\tau F)F]=\frac{N(q)}{Z(q)},
\qquad Z(q)>0,
\]

并得到整数多项式恒等式

\[
N(q)=-32q^7(q-1)^8P(q),
\tag{F29}
\]

其中

\[
\begin{aligned}
P(q)={}&
2+15q+51q^2+105q^3+147q^4\\
&+147q^5+105q^6+51q^7+15q^8+2q^9.
\end{aligned}
\]

所以对每一个 \(\beta>0\)，包括把耦合常数取为三维 \(\beta_c\) 的这个有限域，

\[
\boxed{\mathbb E_\Lambda[(\theta\tau F)F]<0.}
\tag{F30}
\]

[精确检查](../check/fusion_response.py) 与
[完整整数记录](../check/fusion_response.json)
核对了诱导边、两个反射、严格支集、所有配置、归一化多项式和因式分解。程序只用标准库，以 Gray code 枚举；没有采样误差、临界温度小数或符号近似。

这个反例只排除“两个原生 RP 可以直接相乘”的一般推理，即使限制到偶的方向键 observable 也不行。它没有证明固定无限临界态中某个进一步受限的 \(d_{12}\) 切片断言为假；那个更专门的断言仍须单独证明或反驳。本失败记录也不复用已有 signed-Wick strip 反例，它检验的是不同的正性假设。

## 8. 与完整离对角解析定理的接口

[normal-extension.md](normal-extension.md) 已解决任一已有固定幂 law 子序列的全部离对角 Schwinger 核实解析性与同子序列格点点核局部一致收敛。然而，它的常数先固定一个正的最小物理点距。

键源的两个自旋距离是 \(a\)。把这一对直接代入 \(S_4\) 的离对角解析界，会让常数依赖 \(a\)，从而失去原先固定常数的量词。本稿没有作这种代入。

新接口是直接在未缩放实际键差上使用 (F3)，以任意 \(\ell^2\) source 的形式保留其符号抵消。反射转移仅移动整个小簇；内部键长一始终不变。由此获得：

1. 全方向实际键差–键差点核 \(r^{-3}\)；
2. 全方向实际键差–方向键能量点核 \(r^{-5/2}\)；
3. 指定共同分隔几何中，已有 law 子列上的归一化两自旋混合响应 \(a^{3/2}\)，允许外部两点也微观融合；
4. 支集大小敏感的分离反射上界 (F26)；
5. 实际键差双侧全部固定阶格点差分 (F31)，及单侧键能量响应差分 (F34)。

这些结果仍不足以构造维数三的重整化应力张量、识别其各向异性源系数或排除混合和接触项。下一处实质缺口是：能否在实际核中获得更强的低频消失或额外有符号融合抵消，使固定物理体源的反射范数进入有限尺度，并同时保留一个非零混合响应。当前 \(r^{-3}\) 不能被提升为 \(r^{-3-\epsilon}\) 或可积协方差，除非另有真实输入。

## 9. 复核清单与失败边界

- 被采用的 peer 方差定理是任意有限实 profile 的普通协方差结果；其完整矩阵证明已独立重建。
- 三个原生法向随两盒相对位置选择，但只有有限种整数基，所有常数统一；两侧 profile 可独立变化。
- 核心四阶截断只用纯方向差分和离散 Leibniz；固定高阶加强同样只需相应的纯 \(2s\) 阶。两侧正算子插值没有假定混合 OS 转移可交换。
- \(A_R\) 对每个固定 \(R\) 有界且可逆；三线定理先固定 \(R\)，最后保留统一端点常数。
- torus 的唯一零点由 unimodular 性保证；没有把实线 Fourier 积分直接当作格点积分。
- (F2) 的中心化准确消掉内部 Wick 配对，因而不偷偷要求外部两自旋保持宏观分离。
- (F1)、(F2) 只对固定无限临界自由态宣称；没有赋予有限自由盒平移不变性，也没有额外宣称同样的有限盒常数。
- 有限枚举证明的是 (F29) 这个具体多项式恒等式，不证明无限体积估计；无限体积估计由前面的算子论证完成。
- 绝对 \(r^{-3}\) 上界在三维处于对数可积边界，不给绝对总和有限。固定体源 \(O(a^{-3})\) 的反射范数平方界仍会随格距上界发散。
- 本稿没有给非高斯正幅度，也没有把形式局部响应 (F25) 替换成尚未构造的应力 Ward 恒等式。
