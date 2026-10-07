# 第三批：把非高斯判据落实为分离各向异性响应

日期：2026-10-07。本批继续以 [完整题面](../input/problem.md) 为目标。结论是三个已证明的结构性结果，以及明确保留前提的非高斯推论；尚未证明三维临界 Ising 的原始全标度极限。

## 一、有限格点上的精确 Gram 证书

取格点平面反射 \(\theta\)，令 \(A\) 是真实的正半空间自旋可观测量，\(P\) 是有符号的二次自旋包。所有中心化均使用原来的临界态。记

\[
m_A^2=\langle\theta\widetilde A\,\widetilde A\rangle,
\qquad B(A,P)=\langle\theta\widetilde A\,\widetilde P\rangle.
\]

按指定的 pair 系数表，用实际两点函数构造跨反射面的 Wick 形式 \(N_W(P)\)，用实际四阶累积量构造 \(K_4(P)\)。已证明

\[
\|\widetilde P\|_\theta^2=N_W(P)+K_4(P),
\qquad N_W(P)\ge0,
\]

\[
\boxed{K_4(P)\ge\frac{|B(A,P)|^2}{m_A^2}-N_W(P)}
\quad(m_A^2>0).
\tag{1}
\]

这完全是有限格点定理。反射正性由条件化反射平面后两半独立得到；Wick 正性由两点正核的对称张量平方得到；最后一步是同一正形式中的 Cauchy–Schwarz。没有先假设连续应力、径向谱或共形协变性。

二次表示在这里必须固定。例如 \(P=\sigma_x^2\) 作为自旋函数是常数，其中心化范数为零，但指定的二次表示有 \(N_W=2G(\theta x,x)^2\)，并由 \(K_4=-N_W\) 抵消。独立复核明确了这一点，也补上了极限混合下界必须非负的条件。

证明与复核：[lattice-os-certificate.md](../work/lattice-os-certificate.md)、[review-lattice-os-certificate.md](../work/review-lattice-os-certificate.md)。

## 二、两个方向已经能把 Wick 项压到高于六阶

在正时间中心 \(y=(L,0,0)\)，取空间坐标向量 \(e_1,e_2\)，并比较两个方向的自旋对：

\[
P_s^{\rm diff}=s^{2\Delta}\big[
\Phi(y+se_1)\Phi(y-se_1)
-\Phi(y+se_2)\Phi(y-se_2)\big].
\tag{2}
\]

式 (2) 仅指定固定 \(s>0\) 下的光滑近似族，不预先断言实际点对态存在。对于归一化二点函数 \(|x-z|^{-2\Delta}\)，令 \(r=2L\)、\(u=(s/r)^2\)，Wick 参考有精确公式

\[
\boxed{N_W^{\rm diff}(s)=2(s/r)^{4\Delta}
\big[1+(1+4u)^{-2\Delta}-2(1+2u)^{-2\Delta}\big].}
\tag{3}
\]

括号是凸函数 \(f(v)=(1+v)^{-2\Delta}\) 的二阶差分，所以

\[
0<N_W^{\rm diff}(s)
\le16\Delta(2\Delta+1)(s/r)^{4\Delta+4}.
\tag{4}
\]

这个有限方向版本删除了球面积分及其近似，只用四个正时间位置及其反射位置。其立方张量通道是 \(E_g\)，因此可以先与对角各向异性耦合直接配对；完整共形应力仍不能省略 \(T_{2g}\) 等其他分量。

如果某个真实候选满足一致的分离反射范数界 \(m_A\le M\)，并且与这些平滑包的混合响应在近似误差消失后具有 \(c s^3\) 下界，(1)–(4) 给出严格为正的参考余量

\[
\gamma_s:=\frac{c^2}{M^2}s^6
-16\Delta(2\Delta+1)(s/r)^{4\Delta+4}>0
\]

于充分小的 \(s\)，因为 \(\Delta>1/2\)。这些范数和混合响应估计尚未从临界 Ising 模型得到。

**该推论不必先构造点四点函数。** 对每个固定 \(s\) 和有限光滑近似先取格距极限。只需用已知 Riesz 二点核让 Wick 参考经过平滑极限，就可选择一个足够精细但仍有限的包，使 (1) 右端为正。真实四点包本身不需要先有点态极限或离对角光滑性。非零有限混合第四累积量随后经实极化给出某个 \(f\in C_c^\infty\subset\mathcal S\) 的非零 \(\kappa_4(\Phi(f))\)。

平面连续版本另证明了完整球谐上界及正确共形应力的显式充分实现。在其明确的离对角二点、四点规则性和固定尺度点对定义条件下，再假设共同混合反射正性、\(0<C_T<\infty\) 和 Ward 归一化三点形式，有

\[
\mathcal C_s^{\rm diff}\ge
\frac{9\Delta^2 2^{1-4\Delta}}{\pi^2C_T}
\frac{(s/r)^6}{(1+(s/r)^2)^6}
-16\Delta(2\Delta+1)(s/r)^{4\Delta+4}.
\tag{5}
\]

这只是输入的一种充分实现，不是已构造的 Ising 三点函数。证明与独立复核：[plane-os-gaussian-criterion.md](../work/plane-os-gaussian-criterion.md)、[review-plane-os-gaussian-criterion.md](../work/review-plane-os-gaussian-criterion.md)。

## 三、把两个未知量改写成实际耦合导数，并控制辅助接触

对正半空间的有限最近邻源 \(h\) 及反射源 \(\theta h\)，令

\[
Z(t,u)=\mathbb E\exp(tS_h+uS_{\theta h}).
\]

已有精确式

\[
\boxed{m_{S_h}^2=\partial_t\partial_u\log Z(0,0),
\qquad B(S_h,P)=\partial_u\langle P\rangle_{0,u}|_{u=0}.}
\tag{6}
\]

源取仿射形式，求导时固定测试函数、场归一化及基准中心化。这避免把“应力插入存在”作为一个没有来源的条件，直接暴露两个需要控制的物理响应。

在精确辅助场中，令 \(H_h,H_k\) 为对称源矩阵，\(C=(bI+\beta_c A)^{-1}\)。二阶条件接触为

\[
V_{hk}=\sigma^TH_hCH_k\sigma
+\tfrac12\operatorname{tr}(CH_hCH_k),
\qquad \mathbb E(Q_{hk}\mid\sigma)=-V_{hk}.
\]

设两源端点支撑距离为 \(D\)，行绝对和界为 \(L_h,L_k\)，且
\(R_D=q^D/[b(1-q)]\)、\(q=6\beta_c/b<1\)。本批证明

\[
|V_{hk}|\le L_hL_k\min(|V_h|,|V_k|)
\left(R_D+\tfrac12R_D^2\right),
\tag{7}
\]

以及对每个固定有限 \(p\ge1\)，

\[
\boxed{\|Q_{hk}\|_p
\le L_hL_k\min(|V_h|,|V_k|)
\left(U_{2p}^2R_D+\tfrac12R_D^2\right),}
\tag{8}
\]

其中 \(U_{2p}\) 是明确且与格距无关的单点辅助矩界。固定物理间隔意味着 \(D\ge\delta/a\)；若源的体积和系数最多多项式增长，(7)–(8) 比每个固定幂次 \(a^N\) 都小。

因此，分离源的辅助二阶误差可以严格控制。物理的反射协方差及局部融合下界仍未被控制：逆核 \(C\) 的指数衰减不能替代临界自旋关联估计。含逆核尾部的 \(Q_h\) 也不能被直接当作严格正半空间可观测量；此处使用精确的物理响应匹配来保留共同正性。

证明与复核：[separated-source-response.md](../work/separated-source-response.md)、[review-separated-source-response.md](../work/review-separated-source-response.md)。

## 四、精确核验与当前研究边界

新的 [lattice_os.py](../check/lattice_os.py) 枚举了三乘三自由边界最近邻平面子图的全部 512 个配置，使用 \(\beta=\log2/2\) 的整数权重。这个值不是三维临界点估计。在正半空间三个点的 pair 顺序 \((ab,ac,bc)\) 上，包权重 \((1,-3,1)\)、独立候选权重 \((1,-2,1)\) 给出

\[
K_4=\frac{4906}{562467},\qquad
\frac{|B|^2}{m_A^2}-N_W
=\frac{1029610}{270546627}>0.
\]

组成该投影的九个四阶累积量全都为负。另两个重复点零函数例具有非零 Wick 项与精确相消的连通项，核验了接触处理和表示依赖。该检查验证有限代数与符号，没有提供任何临界外推。

三份主稿均有独立复核；平面稿的几何、所有 Wick 常数、张量反射和 Ward 配对均经过先独立推导再对稿。源响应复核把 trace 的双体积粗界改进为单个较小支撑体积，并给出 (8) 的直接 \(L^p\) 加强。

本批结束时，最有价值的后续目标已收缩为：对同一个明确的各向异性候选证明**分离反射范数上界**与**两方向局部响应下界**，或在辅助 Ward 路线上证明一个真正消失的非线性残差。原题的指数、全序列与全矩极限、完整 OS、所有离对角光滑性、迹与特殊共形尾界仍须处理。量词、失败记录与完整目标对照见 [open-estimates.md](../work/open-estimates.md)。
