# 正转移谱给出的高阶法向正则性

日期：2026-10-07。固定原题的三维最近邻、零场、临界自由态。本文只使用实际自旋函数与实际格点反射，不预设连续 CFT、旋转不变性、应力张量或 OPE。

## 1. 输入、定量结论及适用几何

记

\[
G(x)=\langle\sigma_0\sigma_x\rangle,\qquad
\Phi_a(f)=c a^{3-\Delta}\sum_x\sigma_x f(ax),\qquad
\alpha=2\Delta\in(0,3).
\]

假设存在全尺度二点上界

\[
G(x)\le C_G(1+|x|_\infty)^{-2\Delta}.
\tag{N1}
\]

[power-tightness.md](power-tightness.md) 已独立证明：在该模型及固定纯幂规范下，(N1) 与全族强 \(\mathcal S'\) 紧性等价。这里仍未证明原题某个 \(\Delta\in(1/2,1)\) 的非零纯幂全极限存在。

本稿得到以下实际估计。令正法向为 \(e_1\)，\(F_a,G_a\) 分别是正半空间中 \(p,q\) 个归一化点自旋的乘积，组内物理点距分别至少为 \(\rho_F,\rho_G>0\)。两组先关于坐标平面反射相对，再向外增加 \(L\) 个格距；所得真实相关记为 \(C_a(L)\)。若 \(L\ge8\)、\(s=aL\)，则任意整数 \(m\ge1\) 满足

\[
\boxed{
a^{-m}|\Delta_L^m C_a(L)|
\le
\left(\frac{2m}{es}\right)^m
M_p\!\left(\min(\rho_F,s/4)\right)
M_q\!\left(\min(\rho_G,s/4)\right),
}
\tag{N2}
\]

其中 \(\Delta_L C(L)=C(L+1)-C(L)\)，且

\[
M_p(d)=\sqrt{(2p-1)!!}\,(c\sqrt{C_G})^p d^{-p\Delta}.
\tag{N3}
\]

对单点组约定 \(\rho=\infty\)；真空组可另取 \(M_0=1\)。在 \(s\) 留于一个正紧区间、\(\rho_F,\rho_G\) 固定时，右侧至多为常数乘 \(m!(2/s)^m\)，与 mesh 无关。

这是一组整体相对另一组沿同一坐标法向刚性移动的估计。它尚不控制组内相对位移或任意横向微分。对固定光滑多项式包，无需组内点距假设；已有场 law 极限能够唯一识别相应的解析法向相关，详见第 5 节。

## 2. 在临界自由态上直接构造 \(0\le T\le I\)

### 2.1 两种有限格点反射正性

令

\[
\vartheta(x_1,x_2,x_3)=(-x_1,x_2,x_3),\qquad
H_+=\{x:x_1\ge0\}.
\]

对支撑在 \(H_+\) 的复有界柱函数 \(F\)，定义反线性反射
\(\Theta F(\sigma)=\overline{F(\vartheta\sigma)}\)。

先在关于 \(x_1=0\) 对称的有限自由盒中条件于该平面的全部自旋。最近邻几何使两个严格半空间条件独立，而且两边条件分布互为镜像。允许 \(F\) 使用平面上的自旋，因为这些自旋已固定；于是

\[
\langle(\Theta F)F\rangle
=\mathbb E_{\rm plane}
\left|\mathbb E(F\mid\sigma_{\rm plane})\right|^2\ge0.
\tag{N4}
\]

还需要关于中键面 \(x_1=1/2\) 的反射正性。取相应对称自由盒，正半边为 \(x_1\ge1\)。跨面的最近邻边逐一配对正、负边界顶点。逐边展开

\[
e^{\beta\sigma_-\sigma_+}
=\cosh\beta\,[1+\tanh\beta\,\sigma_-\sigma_+].
\]

把盒内两边的 Gibbs 因子分别归到各半边。对任意正半边函数 \(H\)，未归一化反射型成为跨面边子集 \(A\) 上的有限和；每项形如

\[
(\cosh\beta)^{N_\partial}(\tanh\beta)^{|A|}
\left|
\sum_{\sigma_+}H(\sigma_+)e^{\mathcal H_+(\sigma_+)}
\prod_{e\in A}\sigma_{e,+}
\right|^2.
\tag{N5}
\]

系数非负，除以正配分函数仍非负。这里 \(\mathcal H_+\) 是正半边 Boltzmann 指数，不包含跨面边。

固定一个柱函数，沿上述自由盒取体积极限即可分别得到临界自由态的 (N4)、(N5)。这里不同对称盒族给同一个自由态：固定自旋单项式的期望随自由体积增加由 GKS 单调，且有界，所以其极限是所有包含该支撑的有限体积之上的上确界。格点平移和上述反射只是重新排列这些有限体积；因而所有极限单项式矩不变，自旋 Fourier 展开再给全部柱函数的不变性与极限唯一性。因而本段在 \(\beta=\beta_c\) 直接成立；不从仅对 \(\beta<\beta_c\) 陈述的谱定理猜测临界版本，也不交换两个没有控制的极限。

### 2.2 平移在反射 Hilbert 商上的收缩性

在正半空间柱函数上设

\[
(F,G)_\vartheta=\mathbb E[(\Theta F)G].
\]

取零范数商并完备化为 \(\mathcal H_\vartheta\)。令 \(U_nF\) 表示将 \(F\) 的全部支撑点沿 \(+e_1\) 移动 \(n\) 格。平移不变性与
\(\Theta U_n=U_{-n}\Theta\) 给

\[
(U_1F,G)_\vartheta=(F,U_1G)_\vartheta,
\qquad
\|U_nF\|_\vartheta^2=(F,U_{2n}F)_\vartheta.
\tag{N6}
\]

普通概率空间 Cauchy–Schwarz 还给

\[
0\le\|U_nF\|_\vartheta^2\le\mathbb E|F|^2
\quad(n\ge0).
\tag{N7}
\]

反射 Cauchy–Schwarz 应用于 (N6)，得到

\[
\|U_1F\|_\vartheta^2
\le\|F\|_\vartheta\|U_2F\|_\vartheta.
\]

若 \(\|F\|_\vartheta=0\)，右侧为零，故平移保持零空间。若不为零，重复把 \(2\) 换成 \(4,8,\ldots\)，则

\[
\|U_1F\|_\vartheta
\le
\|F\|_\vartheta^{\,1-2^{-j}}
\|U_{2^j}F\|_\vartheta^{\,2^{-j}}
\le
\|F\|_\vartheta^{\,1-2^{-j}}
(\mathbb E|F|^2)^{2^{-j}/2}.
\]

令 \(j\to\infty\)，得到
\(\|U_1F\|_\vartheta\le\|F\|_\vartheta\)。因此
\(T[F]=[U_1F]\) 在商上有定义，并延拓为有界自伴收缩算子。

最后，

\[
(F,TF)_\vartheta=\mathbb E[(\Theta F)U_1F]\ge0,
\tag{N8}
\]

因为这是中键面反射作用于 \(U_1F\) 的型：该反射把点 \(x+e_1\) 送到 \(\vartheta x\)。由 (N5)，

\[
\boxed{\qquad 0\le T\le I,\qquad \operatorname{spec}T\subset[0,1].\qquad}
\tag{N9}
\]

这是定义在实际自旋函数反射商上的格点转移算子。它不依赖 \(a\)；mesh 只进入观测量及后面的物理时间 \(aL\)。无需谱隙，也无需证明 \(T\) 单射。固定 \(a\) 的归一化点自旋虽有很大的普通方差，仍是有限有界柱函数，故没有定义域问题。

固定 mesh 下绝对可和的 Schwartz 自旋和及其有限次乘积，也由截断的确定性尾界加入该 Hilbert 空间。下面先对有限支撑证明，以免把延拓误认成形式插入。

## 3. 谱乘子与所有阶的实际差分

对 \(r>0\)、整数 \(m\ge1\)，有

\[
\sup_{0\le\lambda\le1}(1-\lambda)^m\lambda^r
\le
\sup_{u\ge0}u^m e^{-ru}
=\left(\frac{m}{er}\right)^m.
\tag{N10}
\]

这里用 \(u=-\log\lambda\) 及 \(1-\lambda\le-\log\lambda\)；端点 \(\lambda=0\) 按连续极限解释。因此，例如

\[
\|(I-T)^mT^L F\|_\vartheta
\le
\left(\frac{2m}{eL}\right)^m
\|T^{L/2}F\|_\vartheta,
\qquad L>0.
\tag{N11}
\]

该谱不等式允许分数次幂。要用真实格点 Wick 界，以下则保持内移次数为整数。

对正半空间实际函数 \(F_a,G_a\)，定义

\[
C_a(L)=(F_a,T^L G_a)_\vartheta
=\mathbb E[(\Theta F_a)U_LG_a],
\qquad L\in\mathbb Z_{\ge0}.
\tag{N12}
\]

取 \(L\ge8\)、\(k=\lfloor L/4\rfloor\)、\(R=L-2k\ge L/2\)。因为各谱乘子可交换，

\[
\begin{aligned}
\Delta_L^m C_a(L)
&=(T^kF_a,T^R(T-I)^m T^kG_a)_\vartheta,\\
|\Delta_L^m C_a(L)|
&\le
\left(\frac{2m}{eL}\right)^m
\|T^kF_a\|_\vartheta\|T^kG_a\|_\vartheta.
\end{aligned}
\tag{N13}
\]

这是对真实有限差分的界，任意 \(m\) 都成立；前向平移使间隔增加，因此不要求 \(ma\ll aL\)。当 \(m=0\) 时相应因子取一。

## 4. 点插入：归一化抵消与法向解析子极限

### 4.1 分离点组的反射范数

令

\[
F_a=(c a^{-\Delta})^p\prod_{i=1}^p\sigma_{x_i},
\qquad x_i\in H_+,\qquad
a|x_i-x_j|_\infty\ge\rho_F>0\quad(i\ne j).
\tag{N14}
\]

这里归一化是点核的 \(c a^{-\Delta}\)，而不是涂抹场每个求和项的
\(c a^{3-\Delta}\)。

对整数 \(k\ge1\)，\(\|T^kF_a\|_\vartheta^2\) 是 \(2p\) 个真实自旋的相关。正侧点为 \(x_i+ke_1\)，负侧点为 \(\vartheta x_i-ke_1\)。同一侧的物理距离至少为 \(\rho_F\)，异侧点距至少为 \(2ka\)。因而全部不同标签之间的物理距离至少为

\[
d_{F,k}=\min(\rho_F,2ka)>0.
\]

实际铁磁 Gaussian 上界给

\[
0\le\Big\langle\prod_{j=1}^{2p}\sigma_{z_j}\Big\rangle
\le\sum_{\pi\ {\rm pairing}}\prod_{\{i,j\}\in\pi}G(z_i-z_j).
\tag{N15}
\]

包括重复标签的一般证明在 [scalar-contact.md](scalar-contact.md) §2；本次分离点态应用没有重复标签。(N1) 对每个配对因子给
\(G(z_i-z_j)\le C_G a^{2\Delta}d_{F,k}^{-2\Delta}\)。共有 \((2p-1)!!\) 个配对，所以

\[
\boxed{
\|T^kF_a\|_\vartheta^2
\le
(2p-1)!!(c^2 C_G)^p d_{F,k}^{-2p\Delta}.
}
\tag{N16}
\]

点规范的 \(a^{-2p\Delta}\) 与 \(p\) 个二点因子的 \(a^{2\Delta}\) 全部抵消。并未用普通方差界替代反射范数。

当 \(L\ge8\)、\(k=\lfloor L/4\rfloor\) 时 \(2ka\ge aL/4=s/4\)。把 (N16) 分别用于两组，再乘 (N13) 的 \(a^{-m}\)，正得 (N2)。由
\((m/e)^m\le m!\)，亦得明确的阶乘界。

两组的组内点距可以不同；所有常数只通过 (N3) 使用其各自下界。形状和横向位置允许依赖 \(a\)，只要这些下界保持。若组内有趋近点，(N16) 仍有其带实际 \(d_{F,k}\) 的版本，但不能删去其中发散的内距因子。

### 4.2 正半平面上的真正谱延拓

对每个固定 \(a\) 定义

\[
A_a(z)=(F_a,T^{z/a}G_a)_\vartheta,\qquad \operatorname{Re}z>0.
\tag{N17}
\]

用谱定义 \(\lambda^{z/a}\)；在 \(\lambda=0\) 处取零。这在开右半平面上是全纯算子族。其各阶导数来自
\(a^{-m}(\log T)^mT^{z/a}\)，按相应有界谱函数理解，不要求 \(F_a,G_a\) 在无界 \(\log T\) 的定义域。也不声称 \(z\to0\) 时在 \(\ker T\) 上恢复恒等。

设 \(s=\operatorname{Re}z>0\)，且 \(a\le s/8\)。仍取
\(k=\lfloor s/(4a)\rfloor\)，在两边提出 \(T^k\)。剩余谱乘子的物理实部至少为 \(s/2\)。优化
\(E^m e^{-(s-2ka)E}\)，得到

\[
\boxed{
|A_a^{(m)}(z)|
\le
\left(\frac{2m}{es}\right)^m
M_p\!\left(\min(\rho_F,s/4)\right)
M_q\!\left(\min(\rho_G,s/4)\right),
}
\tag{N18}
\]

\(m=0\) 的因子仍取一。特别是，对任何 \(a_j\to0\) 且组内分离一致的点形状族，\(\{A_{a_j}\}\) 在 \(\operatorname{Re}z>0\) 上局部一致有界。Montel 定理给局部一致收敛的解析子列，全部固定阶导数也局部一致收敛。

在正实格点 \(z=aL\)，(N17) 与 (N12) 完全一致。有限差分的积分恒等式还说明，在一个这样的解析收敛子列中，若 \(aL_a\to s>0\)，则

\[
a^{-m}\Delta_L^m C_a(L_a)\longrightarrow A^{(m)}(s).
\tag{N19}
\]

确实，对任意全纯函数限制到实轴，
\(a^{-m}\Delta_a^m A_a(s)\) 是 \(A_a^{(m)}\) 在
\(s+a(t_1+\cdots+t_m)\)、\(t_i\in[0,1]\) 上的平均；局部一致导数收敛足够。

**量词边界。** 点形状固定时的上述解析子极限，未因场的分布 law 极限自动获得唯一性。完整分布收敛只识别对全部变量涂抹的核；没有横向和组内变量控制时，不能直接把未涂抹的固定形状值等同于某个 \(S_{p+q}\) 点代表。第 5 节给可以唯一识别的光滑包版本。

## 5. 完整光滑包：已有极限中的解析法向相关

### 5.1 实际多项式包与一致范数

令 \(F\in C_c^\infty((\mathbb R^3)^p)\)，支撑中的每个坐标点都满足
\(x_{i,1}\ge0\)。定义真实有限自旋多项式

\[
P_{F,a}
=(c a^{3-\Delta})^p
\sum_{x_1,\ldots,x_p}
F(ax_1,\ldots,ax_p)\prod_{i=1}^p\sigma_{x_i}.
\tag{N20}
\]

\(F\) 不必是纯张量；取 \(F=\prod_i f_i\) 恰好给
\(\prod_i\Phi_a(f_i)\)。各格点标签可以碰撞，这里不定义点复合场，也不删去碰撞项。

设 \(\operatorname{supp}F\subset B_R^p\)、\(\|F\|_\infty=K_F\)。
[power-tightness.md](power-tightness.md) 的单元积分证明和 (N15) 给

\[
\sup_{0<a\le1}\mathbb E|P_{F,a}|^2
\le
K_F^2(2p-1)!!\,[c^2C_G C_\alpha I_{R+2}]^p
=:\mathcal M_F^2<\infty,
\tag{N21}
\]

其中

\[
I_R=\int_{B_R^2}|u-v|^{-2\Delta}\,du\,dv,
\]

\(C_\alpha\) 是把 \(\ell^\infty\) 格点距离转换为欧氏单元积分的常数。具体地，在单元
\(a(x+[0,1)^3)\times a(y+[0,1)^3)\) 上，

\[
a^{-2\Delta}(1+|x-y|_\infty)^{-2\Delta}
\le C_\alpha |u-v|^{-2\Delta}
\]

几乎处处成立，包括 \(x=y\)。每个配对作用于互不重复的变量标签，故可逐对积分；\(2\Delta<3\) 保证 \(I_R<\infty\)。这是 (N21) 保留所有微观碰撞的原因。

普通 Cauchy–Schwarz 给
\(\|P_{F,a}\|_\vartheta\le\|P_{F,a}\|_{L^2}\le\mathcal M_F\)。
有限个不同次数包的线性组合可用三角不等式。若需要 Schwartz 包，可先以光滑 cutoff 截断；共同 Schwartz 核半范数控制 \(L^2\) 尾，再通过 Hilbert 完备化保留以下结果。

### 5.2 法向解析界不损失任何 mesh 幂

对两个包 \(F,G\)，设

\[
\mathcal A_a(z)
=(P_{F,a},T^{z/a}P_{G,a})_\vartheta,\qquad
\operatorname{Re}z>0.
\tag{N22}
\]

这次无需先以间隔正则化两侧状态，因为 (N21) 已一致控制其范数。因此

\[
\boxed{
|\mathcal A_a(z)|\le\mathcal M_F\mathcal M_G,\qquad
|\mathcal A_a^{(m)}(z)|
\le
\left(\frac{m}{e\operatorname{Re}z}\right)^m
\mathcal M_F\mathcal M_G.
}
\tag{N23}
\]

在整数正间隔 \(s=aL\)，对应的实际前向差分也满足

\[
a^{-m}|\Delta_L^m
\mathbb E[(\Theta P_{F,a})U_LP_{G,a}]|
\le
\left(\frac{m}{es}\right)^m\mathcal M_F\mathcal M_G.
\tag{N24}
\]

### 5.3 沿指定场 law 极限唯一识别

假定实际场沿一个指定索引范围 \(\mathcal I\) 收敛于 \(\mathcal S'\) 中的 law \(\Phi\)。在 (N1) 下可取某个紧性子列；若全 law 极限已经另行证明，也可取全范围。由 [review-neighbor-moment.md](review-neighbor-moment.md) §2–4，沿同一 \(\mathcal I\) 有全部矩及完整 Schwartz 核的收敛。

写

\[
(\Theta_p F)(u_1,\ldots,u_p)
=\overline{F(\vartheta u_1,\ldots,\vartheta u_p)},
\]

\[
(\tau_tG)(v_1,\ldots,v_q)
=G(v_1-te_1,\ldots,v_q-te_1).
\]

实际极限的完整涂抹相关为

\[
\mathcal C(t)
=S_{p+q}\big((\Theta_pF)\otimes(\tau_tG)\big),
\qquad t>0.
\tag{N25}
\]

对于每个固定 \(t>0\)，取 \(t_a=a\lfloor t/a\rfloor\)。格点平移给

\[
\mathcal A_a(t_a)
=S_{p+q,a}\big((\Theta_pF)\otimes(\tau_{t_a}G)\big)
\longrightarrow\mathcal C(t).
\tag{N26}
\]

这里移动测试函数的代入有实际控制：\(\tau_{t_a}G-\tau_tG=O(a)\) 于每个固定 Schwartz 半范数，预极限完整核有共同半范数界。对当前紧支撑情形，也可只用共同紧集上 \(S_{p+q,a}\) 的一致总质量及核的 \(O(a)\) 一致差。

由 (N23) 的一阶界，
\(\mathcal A_a(t)-\mathcal A_a(t_a)\to0\)。
所以每个 Montel 子极限在全部正实 \(t\) 上等于 \(\mathcal C(t)\)。恒等定理使全纯延拓唯一，继而 \(\mathcal A_a\) 沿同一 \(\mathcal I\) 在右半平面局部一致收敛，其各阶导数也如此。

因此 \(\mathcal C(t)\) 是正实轴上的实解析函数，并满足 (N23) 的极限界。对固定 \(s>0\) 的各阶物理有限差分，和 (N19) 相同的积分证明给它们收敛到 \(\mathcal C^{(m)}(s)\)。结论使用完整多变量包，不只使用纯张量上的形式等式。

### 5.4 已有正间隔可包含相对位移零点

若 \(F,G\) 的每个正侧点分别离反射平面至少为 \(h_F,h_G>0\)，则原来的两组已有物理间隔至少 \(h_F+h_G\)。相对位移为零时也应落在解析区内部。

格点上令 \(j_F=\lfloor h_F/a\rfloor\)、\(j_G=\lfloor h_G/a\rfloor\)，把两包分别向内移至 \(F'_a,G'_a\)，使
\(P_{F,a}=U_{j_F}F'_a\)、\(P_{G,a}=U_{j_G}G'_a\)。
平移不变性给精确公式

\[
\mathbb E[(\Theta P_{F,a})U_LP_{G,a}]
=(F'_a,T^{L+j_F+j_G}G'_a)_\vartheta
\tag{N27}
\]

对所有整数 \(L\) 只要 \(L+j_F+j_G\ge0\) 成立；此式也可直接把普通相关整体平移 \(j_F\) 格验证。内移不改变各包的普通 \(L^2\) 范数。

故复相对位移 \(z\) 的解析域扩大到
\(\operatorname{Re}z>-a(j_F+j_G)\)；每个固定
\(\operatorname{Re}z>-(h_F+h_G)\) 最终属于该域。用 (N26) 同样的移动包论证识别极限，得到该更大半平面的唯一全纯延拓。式 (N23) 中的实间隔可相应换为
\(\operatorname{Re}z+h_F+h_G\)。若不希望使用最大支撑间隔，任取更小的正 \(h_F,h_G\) 即可。

点组也可如此重设总间隔参数，但仍保留第 4 节关于未涂抹值唯一性的限制。

## 6. 未覆盖的正则性及失败边界

1. **法向整体位移。** (N2)、(N18) 控制同一组所有插入的法向刚性平移，不直接控制组内单点相对位移、横向差分或混合法向—横向导数。不能只把不同分组的估计形式相乘就宣称这些导数存在。
2. **分离坐标平面。** 反射面是实际晶格坐标面；它们的坐标置换版本同样成立。没有在任意方向的连续平面上假设反射正性，也未恢复全部连续旋转。
3. **未涂抹高阶核。** 全部法向解析子列的存在不独自给固定横向形状的唯一点态值。第 5 节识别的是完整固定光滑包的相关，不能据此删去其余变量的涂抹。与二点 [two-point-upgrade.md](two-point-upgrade.md) 使用 MMS 得到所有坐标的一阶夹逼不同，目前没有相应高阶几何夹逼。
4. **碰撞和应力。** 未归一化最近邻键对的内部物理距离为 \(a\)。把它当作第 4 节的二点组只给含 \(a^{-2\Delta}\) 的范数上界，不能得到应力证书所需的有限 (N)，也不能控制标量、后裔混合或 Ward 接触项。
5. **全部 \(\operatorname{Conf}_n\)。** 现有结论不等于全部离对角高阶核的 \(C^\infty\) 或实解析性。尤其多个点具有相同法向坐标时，按该方向切开的不同组之间可有零间隔；不能把正间隔常数延伸到这个退化位置。
6. **原题仍在前提外。** 本文未证正确非零纯幂紧性、精确 Riesz 二点等式、全子列唯一性、非高斯性或完整 Möbius 协变。新增的是在已有 (N1) 下、从真实最近邻格点得到的全部阶法向估计及可识别的光滑包解析性。

本批采用闭合的反射—谱乘子—Wick 证明，不以数值拟合替代任何界，也没有添加仅镜像公式的数值测试。重要定义域和极限顺序保留于正文，已通过 [独立复核](review-normal-regularity.md)。

## 7. 来源与本稿证明的关系

- Aizenman–Duminil-Copin, *Marginal triviality of the scaling limits of critical 4D Ising and \(\phi^4_4\) models*, [arXiv:1912.07973v4](https://arxiv.org/pdf/1912.07973v4)，Lemma 3.3 / Eq. (3.6) 供给有限图 switching；本单元 [scalar-contact.md](scalar-contact.md) 据此完整证明 (N15)，包括重复标签。这里不使用该文四维平凡性结论。
- 同文 §5.3 与 Appendix A.3 展示实际最近邻转移谱及中键面正性的作用。本文第 2 节另外直接在指定临界自由态的反射 Hilbert 商上证明 \(0\le T\le I\)，故不把线性二点谱表示未经证明地扩充为所有多项式。
- 全尺度二点上界、完整多项式核范数及场 law 到全矩的接口分别来自本单元 [power-tightness.md](power-tightness.md)、[scalar-contact.md](scalar-contact.md)、[review-neighbor-moment.md](review-neighbor-moment.md)。本文第 3–5 节把这些已复核输入用于真实高阶法向差分和解析延拓；其范围由第 6 节限定。
