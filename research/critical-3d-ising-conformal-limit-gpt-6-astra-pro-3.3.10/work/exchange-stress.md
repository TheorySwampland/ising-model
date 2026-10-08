# 相邻交换、定向环流与实际 Ward 响应

日期：2026-10-09。分支作者：/root/exchange_stress。本文只使用题面指定的零场最近邻自由 Gibbs 态；有限恒等式对任意固定有限 \(\beta\) 成立。原始推导、自旋条件分布和新 stencil 的有理核验均在本文件及 [检查程序](../check/exchange_stress.py)、[检查结果](../check/exchange_stress.json) 中。这里没有假设连续作用量、应力存在或共形性。

## 结论与对上一批的增量

实际最近邻自旋转置的密度响应是十二点支撑的明确局域函数。光滑确定性边权下，其精确单自旋源作用是对称加权格点 Laplacian。在旧平移得分 \(a^{-1}\sum P_j\) 的归一化下，转置响应的固定混合插入为

\[
O\!\left(a+\frac{b_a^2}{a^2}\right),
\tag{E1}
\]

自然非零归一化 \(a^{-2}\sum\) 给二阶算符 \(\partial_i(c_i\partial_i)\)。因此用一串光滑加权相邻转置的无穷小混合响应来替换旧平移得分，是一个归一化和生成元都不匹配的捷径。

有向四点 plaquette 循环与逆循环的密度响应之差则给出不同结果。以 \((2a^2)^{-1}\sum h\) 涂抹其二十点支撑得分，在全部固定自旋混合插入中产生无散度的一阶平流

\[
v_h=(\partial_jh)e_i-(\partial_i h)e_j,
\qquad
v_h\cdot\nabla ,
\tag{E2}
\]

误差为

\[
O\!\left(a^2+\frac{b_a^2}{a^3}\right).
\tag{E3}
\]

该结果提供一个来自实际局域格点重排的定向响应。它没有证明此响应消失，也没有把它识别为对称应力。总自旋守恒还使此构造无法提供特殊共形所需的压缩/Weyl 乘法项。此最后障碍是上一批有限置换密度障碍的无穷小对应；不把它计作新的普遍非共形定理。

对题面 \(b_a=c_\Phi a^{3-\Delta}\)、\(1/2<\Delta<1\)，(E1) 为 \(O(a)\)，(E3) 为 \(O(a^2+a^{3-2\Delta})\)。这些速率保留本 unit 上一批明确的归一化矩前提。尚未证明该前提。

## 1. 模型、取极限和唯一的概率预算

令

\[
K(\sigma)=\beta\sum_{\{x,y\}:x\sim y}\sigma_x\sigma_y,\qquad
\Phi_a(f)=b_a\sum_x\sigma_x f(ax).
\]

首先在足够大的自由边界有限盒中工作，使下述局域重排及全部最近邻都处在盒内。对每个固定 \(a\)，Schwartz 源的格点和绝对收敛，故可先截断源、取自由盒无限体积极限，再移去源截断。所有恒等式因此适用于题面的 \(\mu_{\beta_c}^{\mathrm f}\)。这里不存在同时令盒尺度和 \(a^{-1}\) 增长的交换。

混合插入估计使用以下预算：

\[
\|\Phi_a(f)\|_{L^p(\mu_{\beta_c}^{\mathrm f})}
\le C_p\,\mathfrak p(f)
\quad (p<\infty),
\tag{M}
\]

其中 \(\mathfrak p\) 是固定的连续 Schwartz 半范数，常数在所考虑的网格集合上一致。只需每次证明涉及的有限多个 \(p\)。上一批 [一个 bump 到 Schwartz 矩的传递](moment-transfer.md) 从一个固定非负 bump 的归一化二阶矩界给出 (M)，可以取其中的立方体覆盖半范数 \(W_r\)。故这里没有新添一组独立的高阶矩假设，也没有把给定形式指数当成已经证明的矩界。

涂抹系数 \(c_i,h\) 均为固定实 \(C_c^\infty\) 函数，外源 \(f_1,\ldots,f_n\) 为固定 Schwartz 函数，支集允许重叠。记 \(F_a=\prod_{r=1}^n\Phi_a(f_r)\)。假设 \(a\le1\) 且 \(|b_a|\le1\)，于是 \(|b_a|a\le1\)；题面及上一批的归一化窗口均满足它。常数可依赖固定测试函数、\(n,p,\beta\)，不依赖 \(a\)。恒等式本身不需要 (M)。

## 2. 一个相邻转置的精确密度响应

取 \(y=x+e_i\)，令 \(\tau_e\) 交换 \(x,y\) 两个自旋。外局域场为

\[
A_e=\sum_{\substack{z\sim x\\z\ne y}}\sigma_z,\qquad
B_e=\sum_{\substack{z\sim y\\z\ne x}}\sigma_z.
\]

边 \(\{x,y\}\) 的内部乘积在交换下不变。因此

\[
R_e(\sigma)=\frac{\mu(\tau_e\sigma)}{\mu(\sigma)}
=\exp\{\beta(\sigma_y-\sigma_x)(A_e-B_e)\},
\qquad S_e=R_e-1.
\tag{E4}
\]

这十二点支撑的函数在固定有限 \(\beta\) 下一致有界。对任意可积 \(F\)，有限变量换元给出

\[
\boxed{\quad \langle S_eF\rangle
=\langle F(\tau_e\sigma)-F(\sigma)\rangle.\quad}
\tag{E5}
\]

特别地，若 \(F\) 不依赖 \(x,y\)，右端逐配置为零。这是二点条件接触得分，不能据其分离配对为零推断任意奇异涂抹归一化下的作用。

还可将 (E4) 写成真正的二点条件 Gibbs 余项。令

\[
m_e=\tanh\!\bigl(\beta(A_e-B_e)\bigr),\qquad
E_e=
\mathbf1_{\{\sigma_x+\sigma_y=0\}}\,
\frac{\sigma_x-m_e}{1-m_e^2}.
\]

在总自旋为零的二点纤维上，条件权重是
\(\exp\{\beta(A_e-B_e)\sigma_x\}\)，所以 \(E_e\) 在给定外自旋和二点总自旋后条件均值为零，并且

\[
S_e=-2m_e E_e.
\tag{E6}
\]

验证 (E6) 只需 \(\sigma_x=\pm1,\sigma_y=-\sigma_x\)，此时
\(R_e=(1-\sigma_xm_e)/(1+\sigma_xm_e)\)；相同自旋时两边都为零。\(m_e=0\) 的纤维上 \(S_e=0\)，不能在此除以 \(m_e\) 来制造一个不存在的交换响应。

## 3. 为什么确定性相邻交换产生二阶作用

令边权在物理中点取值：

\[
c_{x,i}=c_i\!\left(a(x+e_i/2)\right),\qquad
\mathcal S_a^{(s)}(c)=a^{-s}\sum_{x,i}c_{x,i}S_{\{x,x+e_i\}}.
\tag{E7}
\]

允许有符号 \(c_i\)；此时 (E7) 是有符号响应之和，不称为 Markov 生成元。

一次交换对线性源的作用为

\[
\delta_e\Phi_a(f)
=b_a(\sigma_{x+e_i}-\sigma_x)
\,[f(ax)-f(a(x+e_i))].
\tag{E8}
\]

定义物理格点上的差分算符

\[
\begin{split}
(L_{c,a}f)(z)
=\sum_i\bigl[
&c_i(z+ae_i/2)(f(z+ae_i)-f(z))\\
&+c_i(z-ae_i/2)(f(z-ae_i)-f(z))
\bigr].
\end{split}
\tag{E9}
\]

重排有限格点和即得精确恒等式

\[
\sum_{x,i}c_{x,i}\delta_e\Phi_a(f)
=\Phi_a(L_{c,a}f).
\tag{E10}
\]

这是对称边权图 Laplacian；两种边方向使用同一个转置，不能以给同一转置反向命名来获得有向平流。Taylor 展开在任意固定 Schwartz 半范数中给

\[
a^{-2}L_{c,a}f
=L_cf+O_{\mathcal S}(a^2),\qquad
L_cf=\sum_i\partial_i(c_i\partial_i f).
\tag{E11}
\]

边中点约定消除了奇数阶误差。

对乘积源使用准确的有限差分展开

\[
F_a(\tau_e\sigma)-F_a(\sigma)
=\sum_{\varnothing\ne I\subset\{1,\ldots,n\}}
\prod_{r\in I}\delta_e\Phi_a(f_r)
\prod_{r\notin I}\Phi_a(f_r).
\tag{E12}
\]

单源项由 (E10) 合并。每个 \(|I|\ge2\) 项满足
\(|\delta_e\Phi_a(f_r)|\le C|b_a|a\)，有 \(O(a^{-3})\) 条带权边，其余源用 (M) 和 Hölder 控制。因此

\[
\begin{split}
\langle \mathcal S_a^{(s)}(c)F_a\rangle
={}&a^{2-s}\sum_r
\left\langle\Phi_a(L_cf_r)
\prod_{t\ne r}\Phi_a(f_t)\right\rangle\\
&+O(a^{4-s})+
O(b_a^2 a^{-s-1}).
\end{split}
\tag{E13}
\]

高阶 \(k\)-重源接触的预算为
\(C a^{-s-3}(|b_a|a)^k\)；在 \(|b_a|a\le1\) 下总余项由 \(k=2\) 控制。这个论证没有假定源支集分离。

取 \(s=1\)，得到 (E1)。取 \(s=2\)，得到

\[
\langle \mathcal S_a^{(2)}(c)F_a\rangle
=\sum_r\left\langle\Phi_a(L_cf_r)
\prod_{t\ne r}\Phi_a(f_t)\right\rangle
+O(a^2+b_a^2/a^3).
\tag{E14}
\]

相反，旧得分

\[
P_j(x)=\frac{\sigma_x-m_x}{1-m_x^2}
\frac{\sigma_{x+e_j}-\sigma_{x-e_j}}2,\qquad
\mathcal P_a(\xi)=a^{-1}\sum_{x,j}\xi_j(ax)P_j(x)
\]

在适当分离源上给出一阶源作用
\(-\sum_r\langle\Phi_a(\partial_j(\xi_jf_r))\prod_{t\ne r}\Phi_a(f_t)\rangle\)
及差分误差，参见本 unit 的 [归一化审计](../msg/ward-normalization-audit.md)。式 (E13) 证明相邻转置之和不是它在相同归一化下的替代物。这里没有排除带非光滑或发散系数、宏观长循环、或另加源重整化的构造；它们不属于 (E7) 的假设。

## 4. Gibbs 平稳交换也不能直接充当空间 Ward 恒等式

取真正的详细平衡交换率

\[
k_e(\sigma)=\frac{R_e(\sigma)}{1+R_e(\sigma)},\qquad
(\mathcal L_{\rm ex}F)(\sigma)
=\sum_e k_e(\sigma)[F(\tau_e\sigma)-F(\sigma)].
\tag{E15}
\]

由于 \(\mu(\sigma)k_e(\sigma)=\mu(\tau_e\sigma)k_e(\tau_e\sigma)\)，

\[
\langle\mathcal L_{\rm ex}F\rangle=0,
\qquad
-\langle F\mathcal L_{\rm ex}G\rangle
=\frac12\sum_e
\langle k_e(F\circ\tau_e-F)(G\circ\tau_e-G)\rangle.
\tag{E16}
\]

此外，总自旋 \(M=\sum_x\sigma_x\) 满足 \(\mathcal L_{\rm ex}M=0\) 逐配置成立。这是一个对称、守恒的平稳生成元。它的自旋源作用含配置依赖的交换率，不能从 (E16) 删除该率，再把剩余式子解释成确定性空间平流。本文不宣称临界交换动力学的任何流体或扩散标度极限；所证明的二阶结果是 (E9)–(E14) 中的精确静态响应。平稳性 (E16) 单独没有建立平移应力或完整共形 Ward。

## 5. 定向 plaquette 重排补入无散度平流

固定 \(i<j\)，取

\[
p_0=x,\quad p_1=x+e_i,\quad
p_2=x+e_i+e_j,\quad p_3=x+e_j.
\]

令 \(\pi\) 为 \(p_k\mapsto p_{k+1}\) 的四循环，指标模四；作用 \(T_\pi\) 把旧自旋移到新顶点，即
\((T_\pi\sigma)_{p_k}=\sigma_{p_{k-1}}\)。为固定换元方向，定义

\[
R_{\pi}(\sigma)=
\frac{\mu(T_{\pi}^{-1}\sigma)}{\mu(\sigma)},\qquad
S_{ij,x}=R_\pi-R_{\pi^{-1}}.
\tag{E17}
\]

给定 plaquette 外的自旋，令

\[
A_k=\sum_{\substack{z\sim p_k\\z\notin\{p_0,p_1,p_2,p_3\}}}\sigma_z.
\]

plaquette 的四条内部边在循环下整体保持，故

\[
R_\pi
=\exp\left\{\beta\sum_{k=0}^3
A_k(\sigma_{p_{k+1}}-\sigma_{p_k})\right\},
\quad
R_{\pi^{-1}}
=\exp\left\{\beta\sum_{k=0}^3
A_k(\sigma_{p_{k-1}}-\sigma_{p_k})\right\}.
\tag{E18}
\]

这是四个顶点及其十六个不同外邻点上的二十点支撑函数。它们都是实际有限自旋置换的 Gibbs 密度响应，在固定 \(\beta\) 下有界。再次直接换元，

\[
\boxed{\quad
\langle S_{ij,x}F\rangle
=\langle F(T_\pi\sigma)-F(T_{\pi^{-1}}\sigma)\rangle.
\quad}
\tag{E19}
\]

它在给定 plaquette 外自旋后条件均值为零。式 (E19) 不是原 Gibbs 态对非均匀循环的对称性声明。

以 plaquette 物理中心 \(c_x=a(x+(e_i+e_j)/2)\) 涂抹：

\[
\mathcal A_{ij,a}(h)=
\frac1{2a^2}\sum_xh(c_x)S_{ij,x}.
\tag{E20}
\]

### 5.1 精确有向边流与系数 \(1/2\)

对一个线性源，正、逆循环之差为

\[
b_a\sum_{k=0}^3\sigma_{p_k}
[f(ap_{k+1})-f(ap_{k-1})].
\tag{E21}
\]

合并 plaquette 后，它等于 \(\Phi_a(A_{h,a}f)\)，其中
\((A_{h,a}f)(z)=\sum_wJ_{z,w}f(w)\)。正向最近邻系数为

\[
\begin{split}
J_{z,z+ae_i}
&=h(z+a(e_i+e_j)/2)-h(z+a(e_i-e_j)/2),\\
J_{z,z+ae_j}
&=-h(z+a(e_i+e_j)/2)+h(z+a(-e_i+e_j)/2).
\end{split}
\tag{E22}
\]

反向系数由 \(J_{w,z}=-J_{z,w}\) 决定，其他方向为零。每个循环在每个顶点恰有一条入边和一条出边，故

\[
\sum_wJ_{z,w}=0,\qquad
A_{h,a}1=0,\qquad
\sum_z g(z)A_{h,a}f(z)=-\sum_z f(z)A_{h,a}g(z).
\tag{E23}
\]

这些是精确离散守恒与反对称性，不依赖 Gibbs 态。

在方向 \(i\) 上，(E22) 的两个相反边各产生
\(a^2(\partial_jh)(\partial_i f)\)；在方向 \(j\) 上对应产生负号。混合导数乘 \(f\) 的两项互相抵消。因此

\[
\frac{A_{h,a}f}{2a^2}
=(\partial_jh)\partial_i f-(\partial_i h)\partial_j f
+O_{\mathcal S}(a^2).
\tag{E24}
\]

例如 \(h(z)=z_j,\ f(z)=z_i\) 在相应 stencil 附近时，左边准确等于 \(1\)，这固定了式 (E20) 的 \(1/2\)。另取 \(h=z_i z_j,\ f=z_i^2\)，左边准确为 \(2z_i^2+a^2/2\)；这里的 \(O(a^2)\) 误差通常不为零。

### 5.2 全部固定混合源的界

每次四循环移动距离都是 \(a\)，所以
\(\left|\Phi_a(f)(T_{\pi^{\pm1}}\sigma)-\Phi_a(f)(\sigma)\right|
\le C|b_a|a\)。
分别展开正、逆循环下的源乘积，单源项由 (E21)–(E24) 合并；两个以上源同时变化的项用 (M) 控制。与 (E12) 相同的计数给

\[
\boxed{
\begin{split}
\langle\mathcal A_{ij,a}(h)F_a\rangle
={}&\sum_r\left\langle
\Phi_a(v_h\cdot\nabla f_r)
\prod_{t\ne r}\Phi_a(f_t)\right\rangle\\
&+O(a^2+b_a^2/a^3).
\end{split}}
\tag{E25}
\]

高阶接触预算准确为
\(C a^{-5}(|b_a|a)^k\)、\(k\ge2\)；没有使用外源的分离。因为 \(h\) 固定紧支，\(v_h\) 也是紧支且
\(\nabla\cdot v_h=0\)。可以对三种平面 \(i<j\) 的独立 \(h_{ij}\) 求和，得到对应的任意有限和无散度场；本文无需额外声称每个无散度场都有某种带指定支撑的势表示。

在一块源区域内取 \(h=-(z_i^2+z_j^2)/2\)，便得到该区域内的旋转向量场
\(-z_j e_i+z_i e_j\)；取 \(h\) 为线性函数则得到局部常平流。紧支截断区的向量场仍须保留，不能把它的 Ward 响应默认为零。

## 6. 与旧平移得分的实际匹配，以及尚未构造的应力

这里有一个对任意固定重叠 Schwartz 源都成立的匹配关系。先说明旧平移公式的重叠接触预算，避免把成对分离公式直接扩大范围。令
\[
(A\sigma)_x=\sum_j
v_j(ax)\frac{\sigma_{x+e_j}-\sigma_{x-e_j}}{2a}.
\]
从其精确翻转作用
\(\sum_x\sigma_x(A\sigma)_x[F(\sigma)-F(\sigma^x)]/2\)
展开，\(k\ge2\) 重源接触的系数为
\((-1)^{k+1}2^{k-1}b_a^k\)，其局域和为
\(\sum_xg(ax)\sigma_x^{k+1}(A\sigma)_x\)，其中 \(g\) 是选中探针的乘积。偶数 \(k\) 时，把两个边方向配对，系数变成
\[
\frac{(gv_j)(ax)-(gv_j)(a(x+e_j))}{2a}
\]
乘 \(\sigma_x\sigma_{x+e_j}\)；奇数 \(k\) 时，把差分移到 \(gv_j\)。两种和均逐配置为 \(O(a^{-3})\)，总接触为 \(O(b_a^2/a^3)\)。此推导也见本批已独立复核的 [Weyl 稿第 6 节](weyl-contact.md)。

单源中心差分误差在 (M) 的连续半范数下为 \(O(a^2)\)。结合 \(\nabla\cdot v_h=0\) 与 (E25)，得到

\[
\left\langle
[\mathcal A_{ij,a}(h)+\mathcal P_a(v_h)]F_a
\right\rangle
=O(a^2+b_a^2/a^3).
\tag{E26}
\]

式 (E26) 固定了符号和归一化。它识别的是两种接触得分对相同源输运的作用；没有证明二者任一消失。其局域内容对应于 \(P\) 的 curl 型响应，仍不是 \(P+\operatorname{div}_{\rm lat}Q\) 的对称张量 primitive。

若要接到本 unit 的实际应力接口，候选仍须是

\[
T_a(k)=\sum_{x,i,j}k_{ij}(ax)Q^a_{ij}(x),\qquad
Q^a_{ij}=Q^a_{ji},
\]

并需在正确混合插入归一化下控制

\[
\mathcal R_a(\xi)
=a^{-1}\sum_{x,j}\xi_j(ax)
\left[P_j(x)+
\sum_i(Q^a_{ij}(x)-Q^a_{ij}(x-e_i))\right].
\tag{E27}
\]

代入 \(\xi=v_h\) 并作真实格点分部求和，(E26) 将该义务转写为

\[
\left\langle
\left[\mathcal A_{ij,a}(h)
+\sum_{x,k,\ell}
(\partial^+_{k,a}v_{h,\ell})(ax)Q^a_{k\ell}(x)\right]F_a
\right\rangle\longrightarrow0,
\tag{E28}
\]

其中 \(\partial^+_{k,a}v(z)=[v(z+ae_k)-v(z)]/a\)。式 (E28) 仍是未证明估计。它现在涉及完全指定的局域重排得分 (E18)，但没有产生 \(Q^a\)。如果进一步把差分换成连续导数，还需 \(T_a\) 的相应统一控制；不能只用光滑系数的 \(O(a)\) 误差删除一个未受控应力插入。

尤其不能对 (E18) 中的指数作未经证明的“小形变”线性化。每次微观循环的能量差在 \(a\downarrow0\) 时仍为 \(O(1)\)，不会逐配置趋零。把 \(e^{\Delta K}-1\) 换成 \(\Delta K\)，或把其复合自旋函数宣布为某个裸键能量的微扰，都需要新的 Gibbs 插入估计。这里的连续小参数来自稀释重排的响应权重与平滑源，而非单个临界自旋配置的平滑性。

## 7. 总自旋守恒不能产生 SCT 的 Weyl 乘法项

任何有限自旋置换 \(T_\pi\) 都逐配置保持总自旋。更局部地，若 \(f\) 在该置换的移动顶点上为同一常数，则

\[
\Phi_a(f)(T_\pi\sigma)-\Phi_a(f)(\sigma)=0.
\tag{E29}
\]

所以任何有限线性组合的这种源变化，在该常数区域的源作用也严格为零；奇异的整体归一化不会改变这个零值。对当前确定性平滑 stencil，(E23) 进一步保留计数测度，极限一阶项必须是无散度输运。

题面标量主场对 SCT 的测试函数生成元却是

\[
L^\Delta_{K_b}f
=K_b\cdot\nabla f+
2(3-\Delta)(b\cdot z)f,
\qquad
K_b=2(b\cdot z)z-|z|^2b.
\tag{E30}
\]

在 \(f=1\) 的区域，乘法项通常不为零。故只靠 (E29) 类型的固定自旋数重排，不能在测试函数层面实现整个 (E30)。要从无散度响应继续到 SCT，需要明确加入局部体积/场强响应或受控增删、粗粒化自由度等非置换机制，并证明其系数和接触项匹配；既有单点得分本身可以编码所需源作用，但那仍需实际应力/迹的响应控制。

这没有证明题面失败。它只说明当前交换或环流构造所缺的部分不能由一句“局域重排保持 Gibbs 规范化”补出。其有限几何对应已由 [实际形变主稿第 8 节](geometric-deformation.md) 的同密度置换障碍处理；本文的新证据是 (E13)、(E25) 的实际 Gibbs 得分及正确归一化。

## 8. 核验、来源与下一项可证伪义务

有限计算选择 \(\beta=(\log2)/2\)，所有条件 Gibbs 权重与 RN 比率均为有理数。十二点交换遍历全部 \(2^{10}\) 个外自旋配置；二十点循环遍历全部 \(5^4\) 个可实现的外场四元组，并对每个内自旋单项式检验条件恒等式。结果：

| 对象 | 精确核验次数 |
|---|---:|
| 相邻转置条件 Ward | 4096 |
| 归一化二点条件得分 (E6) | 4096 |
| plaquette 条件 Ward | 10000 |
| plaquette RN 正、逆方向公式 | 20000 |
| 多项式 stencil、因子及非零二阶误差 | 144 |

另外核对了有限带权环流矩阵的全部行和、反对称性与十二/二十点支撑大小。这些程序只检验有限代数、支撑及 stencil 系数；任意 \(\beta\)、无限体积与矩估计的证明来自正文。没有用有限计算代替临界极限。

采用的已证明输入只有本 unit 上一批的 Schwartz 矩传递，以及旧平移得分的精确源恒等式；后者已在本 unit 的归一化审计中独立核对，其固定外部版本和来源链接均保留在那里。重叠源的较细预算同时出现在本批 Weyl 稿第 6 节，并在本稿重新推导。本文其余有限 Gibbs 结论均自足推导，没有借用未经核查的动力学流体极限或连续应力假设。

本分支已关闭“光滑加权相邻转置在 \(a^{-1}\) 下给平流”的尝试，并给出定向环流的可继续替代。下一项有内容的义务是：为明确 \(Q^a\) 证明 (E28)，或证明某一已指定的局部压缩响应与 (E30) 的乘法项及 trace contact 匹配。仅把 (E25) 的右端改称 Ward 残差、或重新验证环流矩阵反对称性，不会推动原题。
