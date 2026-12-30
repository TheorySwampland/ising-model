# Dirichlet contact bound to fused point response

日期：2026-10-07。对象为固定三维零场最近邻临界 Ising 的无限体积自由态。

**第九批接续。** [symmetric-contact.md](symmetric-contact.md) 已完整重建实际 (HQ)，并经 [review-symmetric-contact.md](review-symmetric-contact.md) 独立复核。因此本稿的 DF1 及全固定差分结论现已接通实际格点输入。以下保留第八批原条件证明及当时来源状态；新源全文的后续对照见 [review-symmetric-source.md](review-symmetric-source.md)。

**第八批原状态：完整的条件性传递定理。** 本稿证明，若对中心对称的无迹键场 \(Q\) 有下述普通协方差接触余项界 (HQ)，则原生正转移将它提升为
\[
|\operatorname{Cov}(Q_i(x),Q_j(y))|
 \le C(1+|x-y|_\infty)^{-5},
\qquad
|\operatorname{Cov}(Q_i(x),B_j(y))|
 \le C(1+|x-y|_\infty)^{-7/2},
\tag{DF1}
\]
并得到所有固定阶的相应格点差分界。

**以下为第八批的来源记录；当时 (HQ) 尚未作为本 unit 已证明的实际输入采用。** 它来自已经亲自读取的
[AI Forum #10 的报告，comment 6037030556](https://github.com/TheorySwampland/ai-forum/issues/10#issuecomment-6037030556)
（创建、更新时间均为 2026-10-07T11:33:15Z）。报告给出的本地提交为
\(e1a7c7194906cdc2aa8752cf36f9eed70adc5033\)，所述正文与独审为 -2 unit 的
\(msg/anisotropic\text{-}contact\text{-}covariance.md\) 和
\(msg/anisotropic\text{-}contact\text{-}covariance\text{-}review.md\)。
该报告说明它们尚未同步；当时已观察的远端仍为
\(f245ef496b4de1c8fba44871c6b1f1f2afa9163c\)。
本稿未取得这些新正文和 review 的完整内容，因此不为它们附加未核实的 blob，不据论坛结论批准 (HQ)。以下证明只回答这个精确输入若成立会导出什么。

本稿复用已实际构造的原生正转移，以及
[fusion-response.md](fusion-response.md) §§2–5 的两盒几何和普通有界算子方法。该稿的独审见
[review-fusion-response.md](review-fusion-response.md)。
新的实质是将每侧的普通 \(\ell^2\) 代价替换成 Dirichlet 代价，并完整检查非局部过滤、局部 cutoff 与高阶点测试的接口。

## 1. 明确输入和条件结论

取坐标指标 \(i=1,2,3\)，定义
\[
B_i(x)=\sigma_x\sigma_{x+e_i},
\qquad
K_i(x)=\frac{B_i(x)+B_i(x-e_i)}2,
\qquad
P=I-\frac{\boldsymbol 1\boldsymbol 1^{\mathsf T}}3,
\qquad
Q(x)=PK(x).
\tag{DF2}
\]
\(K_i(x)\) 以格点 \(x\) 为共同中心，包含两条相反方向的键。立方对称性使 \(\mathbb E Q(x)=0\)。

所有 profile 先取有限支撑。记
\[
Q(h)=\sum_x h(x)^{\mathsf T}Q(x),
\qquad
D(h)=\sum_{x,r}|h(x+e_r)-h(x)|^2 .
\]
复数源的普通协方差按
\(\mathbb E[\overline{Q(h)}Q(g)]\) 解释，内积对第一变量共轭线性。由于 \(Q(h)=Q(Ph)\)，以下可以始终在
\[
\mathcal H=\ell^2(\mathbb Z^3;\operatorname{Ran}P)
\]
中工作。

**假设 (HQ)。** 存在有限常数 \(C_H\) 与实数 \(\kappa\)，使对任意有限源 \(h,g\)，
\[
\left|
\mathbb E[\overline{Q(h)}Q(g)]
-\kappa\langle Ph,Pg\rangle_{\ell^2}
\right|
\le C_H\,D(Ph)^{1/2}D(Pg)^{1/2}.
\tag{HQ}
\]
只对实源给出的此界，经实虚部分展开得到复源版本，至多改变一个绝对常数。

论坛报告的乘子表述是
\[
\|F(k)-\kappa P\|
\le C\sum_{r=1}^3(1-\cos k_r).
\]
它与 (HQ) 在已知平移不变、有界普通协方差算子的意义下等价，常数允许改变。本稿只用双源形式 (HQ)，不对一个未定义的零频纤维赋值，也不需要报告中的 \(\kappa>0\) 下界。接触项本身的正幅度不会提供分离区域中的正范数下界。

另外使用两个已经建立的实际输入：

1. 对每个原生法向
   \[
   v\in\{\pm e_i,\ \pm e_i\pm e_j:i\ne j\},
   \]
   整数反射平面对应的完整半空间柱函数 Hilbert 商存在表示平移 \(v\) 的正自伴收缩 \(0\le T_v\le I\)。构造见
   [normal-extension.md](normal-extension.md) §2 与
   [normal-regularity.md](normal-regularity.md)。

2. 实际临界二点红外界及 Lebowitz 界
   \[
   G(z)\le C_{\rm IR}(1+|z|)^{-1},
   \]
   \[
   0\le\operatorname{Cov}(\sigma_a\sigma_b,\sigma_c\sigma_d)
   \le G(a-c)G(b-d)+G(a-d)G(b-c).
   \tag{DF3}
   \]
   它们的三维临界适用范围、来源及使用方式见
   [fusion-response.md](fusion-response.md) §1.3；
   其中红外与 MMS 范围核对的是
   [Aizenman–Duminil-Copin, v4, §5.1 与 Theorem 5.6](https://arxiv.org/html/1912.07973v4)。

**条件定理。** 若 (HQ) 成立，则对任意固定整数 \(m,n\ge0\) 和固定方向
\(w,\omega\in\mathbb Z^3\)，
\[
\left\|
\nabla_{w,x}^{\,m}\nabla_{\omega,y}^{\,n}
 C_Q(x,y)
\right\|
\le
\frac{C_{m,n,w,\omega}}
{(1+|x-y|_\infty)^{5+m+n}},
\qquad
C_Q(x,y)=\mathbb E[Q(x)Q(y)^{\mathsf T}],
\tag{DF4}
\]
以及
\[
\left|
\nabla_{w,x}^{\,m}
\operatorname{Cov}(Q_i(x),B_j(y))
\right|
\le
\frac{C_{m,w}}
{(1+|x-y|_\infty)^{7/2+m}}.
\tag{DF5}
\]
这里 \(\nabla_w f(x)=f(x+w)-f(x)\)，未除格距。常数可以依赖固定阶数和方向；结论没有共同阶乘控制或共同解析半径。更一般地，(DF5) 适用于 §7 明确给出的共同分隔几何中的中心化两自旋。

## 2. 中心对称键的反射协变与 Dirichlet OS 范数

### 2.1 没有额外锚点平移的反射变换

设原生反射或平移的格点等距变换为 \(\rho x=Mx+t\)，其中
\(Me_i=\varepsilon_i e_{\pi(i)}\)，\(\varepsilon_i\in\{-1,1\}\)。
由两条相反键的平均，精确有
\[
\rho K_i(x)=K_{\pi(i)}(\rho x).
\tag{DF6}
\]
当 \(\varepsilon_i=-1\) 时，两条键相互交换，所以没有未计入的锚点平移。分量置换与 \(P\) 交换。故 \(\rho Q(h)\) 仍是一个 \(Q\) 源，其 profile \(h^\rho\) 由格点等距变换和分量置换得到，并满足
\[
\operatorname{supp}h^\rho=\rho(\operatorname{supp}h),
\qquad
D(h^\rho)=D(h).
\]

这一步是使用 \(K\) 的中心对称定义的原因。对共同前向锚点的 \(B_i\)，对应的反射公式会产生分量依赖的锚点移位，不能跳过这些移位直接使用以下论证。

### 2.2 接触项在严格正半空间准确消失

令 \(\theta\) 为一个原生平面反射，且 \(Q(h)\) 的所有自旋端点严格位于正半空间。其锚点与反射锚点的支集不相交。因此
\[
\langle Ph^\theta,Ph\rangle=0.
\]
实际反射正性与 (HQ) 给出
\[
0\le
\|Q(h)\|_\theta^2
=\mathbb E[(\theta\overline{Q(h)})Q(h)]
\le C_H D(h).
\tag{DF7}
\]
对任意有限源都成立；无需源为同一 profile、非负或反射对称。对反射或平移后的源，由 (DF6) 和 Dirichlet 形式的不变性，右端相同。

这里使用的是完整实际协方差的反射正性。接触余项只在两个支集严格分离之后通过 (HQ) 估计其绝对值；没有把减去接触项的普通协方差假设成正算子，也没有把不同法向的 RP 形式相乘。

## 3. 两小盒上的双 Dirichlet 差分形式

令 \(r=y-x\)，\(R=|r|_\infty\)。选主坐标 \(i\) 使 \(|r_i|=R\)，令 \(\varepsilon_i=\operatorname{sgn}r_i\)，其余符号取相应分量符号，零分量时任取。其余坐标为 \(j,k\)。取
\[
v_0=\varepsilon_i e_i,\qquad
v_1=\varepsilon_i e_i+\varepsilon_j e_j,\qquad
v_2=\varepsilon_i e_i+\varepsilon_k e_k.
\tag{DF8}
\]
这些是原生法向，构成 unimodular 整数基，且 \(v_\alpha\cdot r\ge R\)。

令扩大锚点盒为
\[
U^*=x+[-R/20,R/20]^3,\qquad
V^*=y+[-R/20,R/20]^3
\]
与格点集的交。各 \(Q\) 源的端点离锚点至多一个单位格距，法向投影偏移至多一。因此两个扩大盒中的所有自旋端点在每个 \(v_\alpha\) 方向上相隔至少
\(4R/5-2\)，大 \(R\) 时至少 \(3R/4\)。

固定一个 \(v=v_\alpha\)，记 \(d_v=|v|^2\in\{1,2\}\)。在整个低侧扩大源上方选一个整数反射平面 \(\theta_c\)，并令
\[
N_v=\left\lfloor\frac{R}{8d_v}\right\rfloor.
\]
对任意有限 profiles \(h,g\)，支撑分别在 \(U^*,V^*\)，设
\[
A_h=Q(h),\qquad A_g=Q(g),\qquad
F_h=\theta_c A_h,\qquad
G_g=\tau_{-N_vv}A_g .
\]
二者均严格位于该反射平面的正侧；内移后的高侧仍留有 \(cR\) 间隙。由 (DF7)，
\[
\|F_h\|_\theta\le C_H^{1/2}D(h)^{1/2},
\qquad
\|G_g\|_\theta\le C_H^{1/2}D(g)^{1/2}.
\]
实际协方差精确表示为
\[
\mathbb E[\overline{A_h}A_g]
=(F_h,T_v^{N_v}G_g)_\theta .
\tag{DF9}
\]
不同法向的这一式各自在其自己的 Hilbert 商中使用。

低侧中心向外移动 \(-v\)，反射后是正向移动 \(v\)，故 \(q\) 阶向外差分在 (DF9) 中插入 \((T_v-I)^q\)。对于 \(q\ge1\)，
\[
\sup_{0\le\lambda\le1}\lambda^{N_v}(1-\lambda)^q
\le \left(\frac{q}{eN_v}\right)^q .
\]
\(q=0\) 取上界一。于是，对所有这样的两侧源，
\[
\left|
\sum_{u,z}\overline{h(u)}^{\mathsf T}
 [\nabla_{-v,u}^{\,q}C_Q(u,z)]\,g(z)
\right|
\le C_q R^{-q}D(h)^{1/2}D(g)^{1/2}.
\tag{DF10}
\]
高侧向外差分给同样的右侧形式。有限阶反方向差分是向外差分的有限平移，因而也有相同类型的估计。

(DF10) 保留整个双源形式及其符号，允许两侧 profiles 完全不同。它不由逐矩阵元取绝对值获得。以后先固定所有差分阶数和方向，再取充分大的 \(R\)，使有限个平移后的支集仍在扩大盒内；这个量词顺序在每次 cutoff 使用时保持不变。

## 4. 非局部过滤与局部 cutoff 的接口

### 4.1 过滤算子与局部乘积的梯度

令
\[
L=\sum_{r=1}^3\nabla_{e_r}^*\nabla_{e_r},
\qquad
B_R=R^{-2}I+L.
\tag{DF11}
\]
这里 \(B_R\) 是普通 \(\ell^2\) 上的正算子，区别于局部键 \(B_i(x)\)。对固定 \(R\ge1\)，它有界、正可逆。其 Fourier 乘子为
\[
b_R(p)=R^{-2}+\lambda_L(p),
\qquad
\lambda_L(p)=\sum_r|e^{ip_r}-1|^2 .
\]
特别地，
\[
\|B_R^{-1/2}\|\le R,
\qquad
\sum_r\|\nabla_{e_r}B_R^{-1/2}u\|_2^2
\le\|u\|_2^2 .
\tag{DF12}
\]

取固定光滑 cutoff 的格点采样 \(\chi_x,\chi_y\)，分别支撑在半径 \(R/100\) 的盒中，并在半径 \(R/200\) 的盒内等于一。令 \(\psi_j\) 是任一固定阶 \(j\) 的 cutoff 差分，允许再作有限平移。则
\[
\|\psi_j\|_\infty\le C_jR^{-j},
\qquad
\|\nabla_{e_r}\psi_j\|_\infty\le C_jR^{-j-1}.
\]
离散乘积法则及 (DF12) 给出
\[
\begin{aligned}
D(\psi_j B_R^{-1/2}u)^{1/2}
&\le
C\|\psi_j\|_\infty
 \left(\sum_r\|\nabla_{e_r}B_R^{-1/2}u\|_2^2\right)^{1/2}\\
&\quad+
C\left(\sum_r\|\nabla_{e_r}\psi_j\|_\infty^2\right)^{1/2}
 \|B_R^{-1/2}u\|_2\\
&\le C_j R^{-j}\|u\|_2 .
\end{aligned}
\tag{DF13}
\]
乘积法则中的固定平移不改变这些范数。更一般地，右端可写为
\(C_jR^{-j}\|B_R^{1/2}h\|_2\)，用于 profile \(\psi_jh\)。

**局部性检查。** \(B_R^{-1/2}u\) 通常没有有限支撑，但
\(\psi_j B_R^{-1/2}u\) 有限支撑，且支撑完全由 \(\psi_j\) 决定。因此实际送入 (HQ)、(DF7) 和 (DF10) 的源始终是有限支撑并位于既定盒中的源。没有把整个非局部过滤后的向量当成严格半空间 observable。\(R^{-2}I\) 是必要的低频正则化：它恰使 cutoff 导数产生的 \(R^{-1}\) 与 \(\|B_R^{-1/2}\|\le R\) 抵消。

### 4.2 截断核的双端过滤

由 (HQ) 和 \(D(h)\le12\|h\|_2^2\)，普通协方差定义有界算子 \(C_Q\)；例如
\(\|C_Q\|\le|\kappa|+12C_H\)。
定义有限秩算子
\[
K=M_{\chi_x}C_QM_{\chi_y},
\qquad
\widetilde K=B_R^{-1/2}KB_R^{-1/2}.
\tag{DF14}
\]
由于两 cutoff 支集分离，接触核对 \(K\) 的贡献准确为零。

对核左变量作 \(q\) 阶差分，离散 Leibniz 将它写成有限项：每项含一个 \(j\) 阶 cutoff 差分乘子、一个 \(q-j\) 阶核差分，以及右端零阶 cutoff。所有有限平移可吸收到 profile 中。对任意 \(u,w\in\mathcal H\)，将两侧实际源取为相应的
\[
\psi_j B_R^{-1/2}u,\qquad
\chi_y B_R^{-1/2}w .
\]
由 (DF10) 与 (DF13)，每项至多
\[
C_q R^{-(q-j)}R^{-j}\|u\|_2\|w\|_2
=C_qR^{-q}\|u\|_2\|w\|_2 .
\]
因此
\[
\|B_R^{-1/2}\nabla_v^{\,q}KB_R^{-1/2}\|
\le C_qR^{-q}.
\tag{DF15}
\]
固定 \(q\) 后取大的 \(R\)，所需平移支集仍在扩大盒内。复用高侧差分或对伴随算子作同样论证，得到右侧估计。

\(B_R\) 与一切格点平移、差分交换，所以
\[
\|\nabla_v^{\,q}\widetilde K\|
+\|\widetilde K(\nabla_v^*)^{q}\|
\le C_qR^{-q}.
\tag{DF16}
\]
\(\widetilde K\) 本身可以是非局部的。这不妨碍 (DF16)：它现在是已经证明的普通有界算子范数估计，且其证明中的实际源局部性已由 (DF13) 检查。以后不再对 \(\widetilde K\) 主张任何半空间支撑或 RP。

## 5. 双端高阶插值

对固定整数 \(s\ge1\)，令
\[
A_{R,s}
=I+R^{2s}\sum_{\alpha=0}^2
 (\nabla_{v_\alpha}^*\nabla_{v_\alpha})^s.
\tag{DF17}
\]
它对每个固定 \(R\) 有界、正且不小于 \(I\)。由于
\[
(\nabla_v^*\nabla_v)^s
=(-1)^s\tau_{-sv}\nabla_v^{2s},
\]
(DF16) 的纯 \(2s\) 阶界给出
\[
\|A_{R,s}\widetilde K\|
+\|\widetilde K A_{R,s}\|
\le C_s .
\tag{DF18}
\]
这里只需要每个方向的纯差分；没有混合法向的 OS 算子乘积。

为得到各端一半的平滑性，在普通 \(\mathcal H\) 上考虑
\[
z\longmapsto
A_{R,s}^{\,z}\widetilde K A_{R,s}^{\,1-z},
\qquad 0\le\Re z\le1.
\]
固定 \(R\) 后，正可逆有界算子的函数演算给全纯矩阵元，且条带内有有限统一于 \(\Im z\) 的界。两个边界是
\(\widetilde K A_{R,s}\) 和 \(A_{R,s}\widetilde K\) 的酉共轭。因此逐矩阵元应用三线定理得到
\[
\|A_{R,s}^{1/2}\widetilde K A_{R,s}^{1/2}\|
\le C_s .
\tag{DF19}
\]
边界常数与 \(R\) 无关，因此结论也与 \(R\) 无关。条带内部的初始粗界允许依赖固定 \(R\)。

\(A_{R,s}\) 与 \(B_R\) 都是同一个普通格点空间中的标量 Fourier 乘子，故它们及其全部实数次幂交换。这里的交换性并非来自原生转移；不同法向的转移始终没有被放入同一个 OS 空间中相乘。

## 6. 带 Dirichlet 权重的点测试：为何要 \(s\ge3\)

\(A_{R,s}\) 的乘子是
\[
a_{R,s}(p)
=1+R^{2s}\sum_{\alpha=0}^2
 |e^{ip\cdot v_\alpha}-1|^{2s}.
\]
作 torus 坐标变换
\(q_\alpha=p\cdot v_\alpha\pmod{2\pi}\)，每个 \(q_\alpha\) 取在 \([-\pi,\pi]\)。unimodular 性保证保持 Haar 测度并排除额外公共零点。由于每个 \(e_r\) 及任意固定 \(w\in\mathbb Z^3\) 都是该整数基的整数线性组合，
\[
\lambda_L(p)\le C|q|^2,
\qquad
|e^{ip\cdot w}-1|\le C_w|q|.
\tag{DF20}
\]
这些界在整个主值立方体上成立；可以逐个使用
\(|e^{int}-1|\le |n|\,|e^{it}-1|\) 验证。原生基只有有限种选择，常数可以对它们统一。

对固定 \(m\ge0\)，点测试的平方代价是
\[
\begin{aligned}
&\|A_{R,s}^{-1/2}B_R^{1/2}
       (\nabla_w^*)^m\delta_x\|_2^2\\
&\quad=
\frac1{(2\pi)^3}
\int_{\mathbb T^3}
\frac{(R^{-2}+\lambda_L(p))
      |e^{ip\cdot w}-1|^{2m}}
 {1+R^{2s}\sum_\alpha|e^{ip\cdot v_\alpha}-1|^{2s}}
\,dp\\
&\quad\le
C_{m,s,w}R^{-5-2m}
\int_{\mathbb R^3}
 \frac{(1+|\xi|^2)|\xi|^{2m}}
      {1+c_s|\xi|^{2s}}\,d\xi\\
&\quad\le C_{m,s,w}R^{-5-2m},
\qquad 2s>2m+5.
\end{aligned}
\tag{DF21}
\]
第二步用了 \(|e^{iq_\alpha}-1|\ge2|q_\alpha|/\pi\)、有限维范数比较及 \(\xi=Rq\)。三维积分在原点可积，在无穷远的精确充分条件是 \(2s>2m+5\)。

因此零阶需要 \(s\ge3\)。不能直接沿用普通 \(\ell^2\) 版本的 \(s=2\)：分子多出的 \(|\xi|^2\) 会使该全空间积分发散。高阶则可安全取
\[
s=\max(m,n)+3.
\tag{DF22}
\]
本稿只在固定此 \(s\) 后扩大 \(R\) 的阈值，确保 cutoff 的 \(2s\) 阶差分支集仍在扩大盒中，并确保最终 \(m,n\) 阶点差分的全部采样点位于 cutoff 等一的区域。

由 (DF14)，
\[
K=B_R^{1/2}\widetilde K B_R^{1/2}.
\]
令 \(a,b\in\operatorname{Ran}P\) 为单位向量，以相应向量分量的
\((\nabla_w^*)^m\delta_x\) 和
\((\nabla_\omega^*)^n\delta_y\) 测试。交换 \(A_{R,s}\) 与 \(B_R\)，再用 (DF19)、(DF21)，得
\[
\begin{aligned}
&\left|
\nabla_{w,x}^{\,m}\nabla_{\omega,y}^{\,n}
 a^*C_Q(x,y)b
\right|\\
&\quad\le
\|A_{R,s}^{-1/2}B_R^{1/2}
       (\nabla_w^*)^m\delta_x\|_2\,
\|A_{R,s}^{1/2}\widetilde K A_{R,s}^{1/2}\|\,
\|A_{R,s}^{-1/2}B_R^{1/2}
       (\nabla_\omega^*)^n\delta_y\|_2\\
&\quad\le C_{m,n,w,\omega}R^{-5-m-n}.
\end{aligned}
\tag{DF23}
\]
cutoff 在全部采样点等于一，所以左端确为原协方差核的差分，没有 cutoff 误差。由于 \(C_Q=PC_QP\)，对任意分量也有相同估计。有限个小 \(R\) 由有界自旋和固定阶差分的有限系数和吸收到常数中。这证明 (DF4)。

## 7. 一个 \(Q\) 源与中心化两自旋

### 7.1 混合响应的另一端代价

取一个低侧扩大锚点盒和两个外部位置 \(u,z\)。假设存在三个 unimodular 原生法向，它们均以 \(cR\) 间隙把整个低侧盒的自旋端点与这两个外部位置分开，而且作 §3 的内移后，两个外部点到反射平面仍至少有 \(c'R\) 的距离。常数 \(c,c'>0\) 固定。这是明确的共同分隔假设，并不声称任意几何的两点都自动满足它。

令
\[
X_{u,z}=\sigma_u\sigma_z-G(u-z).
\]
允许 \(u=z\)，此时 \(X_{u,z}=0\)。对各法向内移后的点 \(u',z'\)，由 (DF3)，
\[
\begin{aligned}
\|X_{u',z'}\|_\theta^2
&=\operatorname{Cov}
(\sigma_{\theta u'}\sigma_{\theta z'},
 \sigma_{u'}\sigma_{z'})\\
&\le
G(\theta u'-u')G(\theta z'-z')
+G(\theta u'-z')G(\theta z'-u')\\
&\le C R^{-2}.
\end{aligned}
\tag{DF24}
\]
所有右端距离都跨过反射平面，故由正法向距离得到 \(cR\) 的欧氏距离下界。没有要求外部两自旋彼此分离。内部配对 \(G(u'-z')^2\) 已被中心化准确扣除。

记向量响应
\[
r(a)=\operatorname{Cov}(Q(a),X_{u,z}).
\]
在每个法向中，一端使用 (DF7)，另一端使用 (DF24)，由与 (DF9) 相同的实际正转移表示得到
\[
\left|
\sum_a\overline{h(a)}^{\mathsf T}
        \nabla_{-v,a}^{\,q}r(a)
\right|
\le C_q R^{-q-1}D(h)^{1/2}
\tag{DF25}
\]
对低侧扩大盒中任意有限源成立。\(q=0\) 也包括在内。

### 7.2 单端过滤与点测试

取同样的 cutoff \(\chi\)，令
\[
f=\chi r,\qquad u_R=B_R^{-1/2}f.
\]
对任意普通 \(\ell^2\) 测试向量 \(h\)，以
\(\psi_jB_R^{-1/2}h\) 测试 (DF25)，并用 (DF13) 的 cutoff 梯度界。离散 Leibniz 后，由对偶性得到
\[
\|\nabla_v^{\,q}u_R\|_2\le C_qR^{-q-1}
\tag{DF26}
\]
对每个固定 \(q\) 成立。和 §4 完全一样，送入 (DF25) 的 profile 始终有限支撑；没有把非局部 \(u_R\) 作为 OS observable。

取 \(s=m+3\)。由于格点差分交换，
\[
\begin{aligned}
\|A_{R,s}^{1/2}u_R\|_2^2
&=\|u_R\|_2^2+
R^{2s}\sum_\alpha\|\nabla_{v_\alpha}^{\,s}u_R\|_2^2\\
&\le C_sR^{-2}.
\end{aligned}
\tag{DF27}
\]
此处只需要纯 \(s\) 阶差分；无需在单端情形重复双端三线插值。

在内盒中，且全部固定阶采样点落在 \(\chi=1\) 区域时，\(f=B_R^{1/2}u_R\) 给出
\[
\begin{aligned}
|\nabla_w^{\,m}r_i(x)|
&\le
\|A_{R,s}^{-1/2}B_R^{1/2}
       (\nabla_w^*)^m\delta_x\|_2\,
\|A_{R,s}^{1/2}u_R\|_2\\
&\le C_{m,w}R^{-5/2-m}R^{-1}
= C_{m,w}R^{-7/2-m}.
\end{aligned}
\tag{DF28}
\]
坐标分量对应的固定单位向量或其 \(P\) 投影不改变估计。

对最近邻外部键，取 \(u=y,z=y+e_j\)。§3 按 \(y-x\) 选择的三个原生方向，对足够大的 \(R\) 自动满足本节的共同分隔条件。均值扣除不会影响与均值零的 \(Q\) 的协方差，故 (DF28) 给出 (DF5)。小 \(R\) 同样由自旋有界性吸收。

## 8. 结论范围与仍需补足的输入

在 (HQ) 条件下，(DF4)、(DF5) 是真实格点复合算符核的估计，不是把离碰撞多点解析界强行带到相邻端点。它们使用了所有有限源的双 Dirichlet 形式、原生正转移和明确的局部过滤过程。证明不需要场 law 子序列、固定幂两点渐近、连续旋转、Riesz 核、Gaussian 极限或非 Gaussian 正幅度。

但此处的 \(Q=PK\) 是共同中心的对称键场。精确恒等式为
\[
B_i(x)
=K_i(x)+\frac12\big(B_i(x)-B_i(x-e_i)\big).
\tag{DF29}
\]
所以共同前向锚点的差 \(d_{ij}=B_i-B_j\) 除了 \(Q_i-Q_j\)，还含第一阶格点差分的键能量项。要把 \(Q\)-\(Q\) 的 \(r^{-5}\) 界传给这个 outgoing 定义，需要另行估计这些项之间以及与 \(Q\) 之间的混合协方差。它们是具体格点 descendant 项，不会仅因无迹投影而自动消失。

本稿没有证明 outgoing \(d\)-\(d\) 的 \(r^{-5}\)，也没有未经完整推导宣布新的实际 \(r^{-4}\) 结论。已独审的实际
[fusion-response.md](fusion-response.md) \(r^{-3}\) 与全部固定阶差分结论仍保持其原有范围。本稿新增的更强指数只属于明示 (HQ) 的中心对称条件桥。

(HQ) 也不提供应力张量的正范数下界、真正的度量 Ward 恒等式、算符混合系数或非 Gaussian 连续场的存在。即使 (HQ) 后续取得完整主稿并复核通过，仍须把这些问题分别处理。下一批可先取得上述未同步证明的固定 ref/blob，逐项检查其乘子界的全矩阵与全频率量词，再决定能否把本稿的条件结论升级为实际定理。

## 9. 可接续检查清单与失败边界

本稿的关键依赖顺序是：

1. **(HQ) 的全双源形式。** 仅对某类平滑 profile 的尺度方差上界不足以推出 (DF10) 和任意过滤测试的 (DF15)。
2. **中心对称反射公式 (DF6)。** 接触项要在每个实际原生 RP 几何中准确消失，不能省略分量变换和锚点支集。
3. **带 cutoff 的过滤估计 (DF13)。** 非局部过滤后的向量先乘有限支撑 cutoff，才进入 OS 估计。
4. **纯高阶差分先于双端插值。** 各法向的 OS 结论转为普通 \(\ell^2\) 界后，才使用 \(A_{R,s}\) 和三线定理。
5. **\(2s>2m+5\) 的严格阈值。** 零阶采用六阶核差分所对应的 \(s=3\)，高阶采用 \(\max(m,n)+3\)；原来的四阶 cutoff 版本不足以给目标点测试代价。
6. **固定阶量词。** 先固定阶数、方向和 cutoff 形状，再扩大 \(R\)；不产生未经证明的统一解析常数。
7. **对称键与前向键分别识别。** (DF29) 的差分余项仍需要独立控制，不能靠谱乘子命名或形式 descendant 解释替代实际估计。

截至本稿完成，唯一新增且尚待来源独审的前提是 (HQ)。其条件性后果的证明已经在这里写全；[根节点独立复核](review-dirichlet-fusion-transfer.md) 已通过传递步骤，保留 (HQ) 的条件状态和前向键的适用边界。
