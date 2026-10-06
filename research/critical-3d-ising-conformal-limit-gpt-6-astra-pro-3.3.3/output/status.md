# 当前状态

更新：2026-10-06。**原始联合问题尚未解决。** 完整题面见 [input/problem.md](../input/problem.md)。本 unit 已形成两组可检查的进展：实际格点中的源路径/删域响应，以及局域极向量和接触项的控制范围。有限恒等式、条件极限和未证的共形抵消在下文分开列出。

## 1. 当前最具体的共形关口

固定另一对源 \(B=\{s,t\}\)，在同一个参考双电流分布 \(\mathbb P^{\varnothing,B}\) 下令 \(C_s\) 为源簇。对第一对源 \(A\) 定义

\[
h_A(C)=\mathbf1_{\{C\cap A=\varnothing\}}\frac{g_A(G\setminus C)}{g_A(G)}\in[0,1].
\]

这里 \(g_A\) 是有限铁磁图上的自旋两点函数，\(p_A\) 是 \((A,B)\) 双电流中的跨源对连接概率。已证明精确身份

\[
1-p_A=\mathbb E^{\varnothing,B}h_A(C_s),\qquad
p_{A'}-p_A=\mathbb E^{\varnothing,B}[h_A(C_s)-h_{A'}(C_s)].
\]

在明确的分离两点/四点极限、Riesz 两点函数和相似协变假设下，分离四点共形协变等价于：对每个固定 \(s,t\) 的许可 Möbius 变换 \(M\)，

\[
\lim_{a\downarrow0}\lim_{\Lambda\uparrow\mathbb Z^3}
\mathbb E_{\Lambda}^{\varnothing,B_a}[h_{A_a}(C_s)-h_{(MA)_a}(C_s)]=0.
\tag{C}
\]

任意许可变换可在后面复合一个相似变换，使另一对源回到原位，故这一固定源对约化完整覆盖分离四点问题。**(C) 仍未证明。** 它是有界、具体的等价目标，不是独立衰减结论；全四点分布的对角延拓与更高阶协变另有义务。完整推导与两份复核见 [bounded-domain-conformal-response.md](../work/bounded-domain-conformal-response.md)。

## 2. 源路径中已可去除的项

### 有限图的精确比较

若第一电流源由 \(A\) 通过确定性路径移到 \(A'\)，用重复边数 \(k_e\) 定义下降阶乘倾斜

\[
L=\frac{Z_A}{Z_{A'}}\prod_e\frac{(n_e)_{k_e}}{J_e^{k_e}},\qquad\mathbb EL=1.
\]

已证明

\[
p_{A'}-p_A=\operatorname{Cov}(L,\mathbf1_E)-R_\Gamma,
\qquad
0\le R_\Gamma\le\sum_{z\in\Gamma\setminus A'}\frac{G_{zs}G_{zt}}{G_{st}}.
\]

依据是删除连通分量的精确配分函数因子与 GKS，而非源条件电流的随机单调性。单边删除枢轴概率因此有更强的 \(J_e\coth J_e\,G_{us}G_{ut}/G_{st}\) 上界。

两组源路径同时移动时，新增连接还可经由无源簇桥接。完整上界除了各路径命中对方源簇的两项，还必须包含

\[
\sum_{u\in\Gamma_1,v\in\Gamma_2}G_{uv}^2.
\]

### 条件临界结论

若宏观分离的两点函数满足所列上、下界 \(G\asymp a^{2\Delta}\)，且路径顶点数为 \(O(a^{-1})\)，则单路径几何增益为 \(O(a^{2\Delta-1})\)，两组分离路径总增益为 \(O(a^{2\Delta-1}+a^{4\Delta-2})\)。在 \(\Delta>1/2\) 时均消失。该两点输入尚未由本 unit 在实际模型中证明。所有全局事件的结论都采用先自由盒穷尽、再网格极限的有序 limsup，没有预设无限体积枢轴事件的独立收敛。

详见 [current-endpoint-response.md](../work/current-endpoint-response.md)、[simultaneous-current-paths.md](../work/simultaneous-current-paths.md)和[复核](../work/review-current-paths.md)。旧 unit 的一边倾斜身份不作为新结果；新内容是误差界、整条路径、同时桥接和下述失败机制。

## 3. 哪些抵消路线已被排除或收紧

* **整体似然接近性不可用。** 对宏观移动 \(u\to v\) 的任何非负路径平均，倾斜密度均支撑在第一电流已命中 \(v\) 的事件上。其原概率不超过 \(q=G_{uv}G_{vr}/G_{ur}\)。故总变差至少 \(1-q\)，二阶矩至少 \(q^{-1}\)，相对熵至少 \(-\log q\)。在所列宏观两点界下 \(q=O(a^{2\Delta})\)。平均可以改变单条路径的指数代价，却不能消除这个共同终点限制。此结论不排除特定连接观测量的协方差消失，也不把宏观界误用于一步微小位移。
* **曲线不相交不意味着删域响应小。** 对包含 \(A\) 的确定性曲线，随机参考簇命中概率可以趋零；若四点连接缺陷趋于 \(p_*>0\)，删域两点亏损在避开整条曲线的事件上仍保留 \(p_*\)。这是精确夹逼的条件推论，不是实际非高斯性的证明。
* **现有绝对混合界缺少相对分母。** 对确定性删域 \(C\)，\(h_A(C)=\mathbb P^A(F_C)/\mathbb P^{\varnothing}(F_C)\)，其中 \(F_C\) 要求所有接触 \(C\) 的电流边为零。已证明分母不超过 \(\prod_{e\sim C}\operatorname{sech}J_e\)。参考簇连接宏观两源时，该上界为 \(e^{-c/a}\)。Panis 固定窗口定理给出绝对误差；直接相除不会得到所需相对控制。这不证明真实响应大，只说明该套用尚不成立。
* **任意源运动的统一去相关过强。** 若对所有分离端点运动都要求倾斜与连接事件去相关，则 \(p\) 在配置空间恒定；结合其他配对的连接上界与远离的两源对极限，这个常数只能为零。所需估计必须保留一般形状/交比依赖，只消除共形方向的响应。

因此当前最值得推进的是 (C) 的带符号平均，或足以推出它的相对删域响应估计。新的对称性、随机删域比较或可控的局域 Ward 融合仍需真正的临界模型输入。

## 4. 局域向量路线的已证范围

对随网格改变的任意有限双线性差分表示

\[
V_a=\sum_j\gamma_{a,j}(I-\tau_{-t_{a,j}})(\sigma_{r_{a,j}}\sigma_{s_{a,j}}),\qquad L_a=\sum_j|\gamma_{a,j}|\,|t_{a,j}|_1,
\]

直接证明实际临界模型中的无条件不等式

\[
\operatorname{Var}\!\left(a\sum_x f(ax)\tau_xV_a\right)\le C_f aL_a^2B_{\lceil R/a\rceil},\qquad B_N=\sum_{|x|_\infty\le N}G(x)^2.
\]

支撑的位置、直径与项数均可增长；预算通过 \(L_a\) 进入，Schwartz 版本也已证明。MMS 还给出

\[
B_N=o(N)\iff\chi_N=o(N^2)\iff NG(Ne_1)\to0.
\]

这些小量输入尚未建立。在假定严格幂上界且 \(1/2<\Delta<3/4\) 时，方差不超过 \(C_fL_a^2a^{4\Delta-2}\)；临界端点 \(\Delta=3/4\) 有 \(a\log(e/a)\) 界。\(\Delta>3/4\) 的上界会与实际临界泡图发散矛盾，不能作为实际模型可实现的分支。参见[证明](../work/running-bilinear-vector-bound.md)及[独立复核](../work/review-running-bilinear.md)。

有限自旋多项式模平移散度的商中，偶自旋极向量的首个非零扇区含四个不同自旋。明确见证为

\[
V_i=\sigma_0(\sigma_{e_i}-\sigma_{-e_i})\prod_{j\ne i}(\sigma_{e_j}+\sigma_{-e_j}).
\]

其三个分量独立且不为散度。对应的带符号八自旋相关与假想维数二匹配系数说明，朴素光滑 Taylor 计数和普通分离点解析性不足以排除四次扇区。这不是实际维数二算符的构造，也不排除它可能是连续改进导数。参见 [virial-source-audit.md](../work/virial-source-audit.md)与[复核](../work/review-virial-sector.md)。

## 5. 局域接触不能由积分消失替代

令 \(b_i(x)=\sigma_x(\sigma_{x+e_i}-\sigma_{x-e_i})\)。即使其维数二积分在所列泡图条件下趋零，仍有样本逐点身份

\[
c a^{2-\Delta}\sum_x f(ax)\sigma_xb_i(x)=2\Phi_a(D^-_{a,i}f).
\]

在明确的统一 Schwartz 二阶矩控制与场收敛假设下，它趋于 \(-2\Phi(\partial_i f)\)。同网格误差为 \(O(a^2)\) 的 \(L^2\) 估计；对未耦合极限只主张分布收敛。这个额外归一化的共位乘积可以保留导数接触。

更直接地，\(E_i=\sigma_0\sigma_{e_i}\) 满足 \(E_i b_i=1-\sigma_{e_i}\sigma_{-e_i}\)，其平移商非零且均值严格正；平移散度子空间不是局域乘法下的理想。因此不能把积分向量的商当作共位算符乘积的代数。参见[完整计算](../work/contact-product-check.md)和[复核](../work/review-contact-product.md)。

并行 3.3.2 的固定局域奇场投影经过固定提交、原文量词及证明核查后，补充了实际模型中的结论：对固定偶自旋、反演奇的 \(V_i\)，\(\sigma_0V_i\) 的领先标量自旋幅度为零。这是普通自旋方差归一化下的定性消失，仍不提供 \(a^{-1}\) 增强接触需要的速率。完整来源与适用范围见 [concurrent-unit-audit.md](../input/concurrent-unit-audit.md)。

## 6. 引用与验证

DTW 的非微扰离散化匹配、后续论文保留的假设，以及局域应力张量的构造义务均已分开核查。有限 switching/GKS/MMS 输入只在其正确模型与维数范围内使用，没有借用四维高斯平凡性来证明三维结论。源文献版本、公式和旧 unit blob 保存在各证明及[阅读记录](../input/repository-audit.md)中。

三组精确检查通过：四面体的八个轨道和 48 个对称操作；单路径、重复边、闭路、路径平均与删域比值；最近邻八边形上的同时路径和严格正的纯无源桥接见证。电流计数按零/正偶/奇类别解析求和，不作 Poisson 截断；等式比较使用整数或有理数。结果见 [四面体](../checks/virial-tetrahedra.json)、[单路径](current-path-checks.json)、[同时路径](simultaneous-current-path-checks.json)。这些检查不证明任何未给出的临界尺度估计。

## 7. 原题义务与当前限制

| 义务 | 本 unit 状态 |
|---|---|
| O1：固定常数、固定纯幂归一化与严格指数区间 | 未解决 |
| O2：全序列随机分布极限及全部 Schwartz 混合矩 | 未解决 |
| O3：同一指定极限的非高斯性 | 未解决 |
| O4：指定最终场的全部 OS 公理 | 未解决 |
| O5：全部阶数、全部许可 Möbius 变换的完整协变性 | 未解决 |

当前限制是证明层面的：现有已核对输入不能给出 (C) 的共形专属带符号抵消，也没有给出所需纯幂全极限及非高斯下界。本批保留了可复用的不等式、精确接触项和失败边界；没有把条件机制记作原题已解。
