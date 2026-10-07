# 指数障碍与 current 非高斯路线的独立复核

日期：2026-10-07。对象：[exponent-obstruction.md](exponent-obstruction.md)、[current-intersection.md](current-intersection.md)。复核者：本单元整合路线；条件二阶矩和长桥另有 Ward 路线的独立复核。

**结论：两稿所述证明及其前提边界通过。** 固定幂紧性所要求的 \(\Delta\le3/4\) 是固定最近邻模型的严格必要条件；增强簇的正交叉概率则仍是条件结论，不能作为真实四阶缺陷的已证下界。

## 1. 指数障碍没有偷用矩收敛或点态幂律

对非负权重，有限 Ising 的四阶 Lebowitz 界给 \(EX^4\le3(EX^2)^2\)。Paley–Zygmund 用于 \(X^2\) 得到固定常数 \(1/12\) 的大于半方差事件。故一个正探针的 law 紧性足够控制其方差，不需要先假定 law→moments。

在 \(a=1/R\) 代入 \(f\ge1\) 于单位盒，所有二点相关与权重非负，因而

\[
\Gamma_R^2\le CR^{6-2\Delta},\qquad
\chi_R\le(R+1)^{-3}\Gamma_R^2\le CR^{3-2\Delta}.
\]

\(\Gamma_R\) 和 \(\chi_R\) 必须在同一个无限自由态下计算。主稿的重叠因子
\(\prod_j(2R+1-|u_j|)\)
是正确的；没有用有限盒的相关替代无限态相关。

对 \(r=|x|_\infty\) 和 \(|v|_\infty\le\lfloor r/3\rfloor\)，MMS 与轴上单调性依次给

\[
G(v)\ge G(|v|_1e_1)\ge G(re_1)\ge G(x).
\]

把 \(cr^3\) 个这样的 \(v\) 放入 \(\chi_r\)，得到全尺度
\(G(x)\le C(1+r)^{-2\Delta}\)。再对 dyadic 壳层平方求和，只有当 \(4\Delta>3\) 才收敛，遂与 Duminil-Copin–Panis 的临界 bubble 发散矛盾。

已重新打开 [arXiv:2404.05700v2 全文](https://arxiv.org/html/2404.05700v2)，核对固定最近邻自由体积模型、MMS 脚注与 Theorem 1.8。使用的是无需 \(\eta\) 存在的 bubble 定理，未误用需要指数存在的 Theorem 1.5。

端点 \(\Delta=3/4\) 只给 bubble 的对数上界，与其发散相容。任意稀疏尺度子序列的紧性不保证全尺度上界；有界相邻尺度比时才可由块方差单调性插值。主稿已保留两者区别。

## 2. 精确四点概率及非负见证的系数

已直接核对 [Panis arXiv:2309.05797v2](https://arxiv.org/html/2309.05797v2)，Proposition 4.8、(4.17)–(4.18)：

\[
-U_4(a,b,c,d)=2G_{ab}G_{cd}\,q_{ab\mid cd},
\qquad q_{\rm true}\le q_{\rm aug}.
\]

真实事件是两份 source current 总支持中的连接。两个各自的 source cluster 相交足以触发它，但一般不等价；总支持也可交替经过其他连通分量。

以两个源对的二点权重分别归一化后，逐项求和直接得到

\[
-K_a=2C_{12,a}C_{34,a}\overline q_a.
\]

该式不需要点态标度收敛。\(f=f_1+\cdots+f_4\ge0\) 的四阶展开中，四个标签各一次有 \(4!=24\) 项，全部等于 \(K_a\)；其他项同样非正。因此正磁化见证的系数是

\[
-\kappa_4(\Phi_a(f))\ge48C_{12,a}C_{34,a}\overline q_a.
\]

原式和常数均正确。已有场 law 极限时，独立核过的矩桥接会自动提供二阶、四阶传递；交叉概率的严格宏观下界仍需另外证明。

## 3. 删簇公式与 star 下界没有给常数缺口

直接读取 [ADC arXiv:1912.07973v4](https://arxiv.org/html/1912.07973v4) Appendix A，Lemma A.1、Corollary A.2 及 (A.7)。对两个无交叉源对，确有

\[
1-q_{ab\mid cd}
=E^{ab,\varnothing}\!\left[
1_{\{c,d\notin C\}}\frac{G^{\Lambda\setminus C}_{cd}}{G^\Lambda_{cd}}
\right].
\]

删除簇后相关不增，故 \(q\ge P^{ab,\varnothing}(c\in C)\)。用 (A.10) 得
\(-U_4\ge2G_{ac}G_{bc}G_{cd}\)。它是真下界，但在宏观四点彼此相距 \(R\) 的两侧幂律下只有 \(R^{-6\Delta}\)，比 Wick 的 \(R^{-4\Delta}\) 低一个 \(R^{-2\Delta}\)。固定微观严格性不能补成标度严格性。

核查中将主稿的 “Proposition A.2” 名称修正为原文实际的 “Corollary A.2”。数学使用范围不受此文字修正影响。

## 4. 增强访问的一阶、二阶矩及全部尺度量词

已直接核对 ADC Proposition A.3、(A.10)–(A.11)。这些公式在任意有限零场铁磁图成立，其证明不以维数四为前提。对增强簇：

\[
A_{ab}(u)=G_{au}G_{ub}/G_{ab},
\]

\[
A_{ab}(u,v)\le
(G_{au}G_{uv}G_{vb}+G_{av}G_{vu}G_{ub})/G_{ab}.
\]

对固定四盒和中央区域，源点到访问点距离均为 \(R\) 量级。两侧幂律使单访问为 \(R^{-2\Delta}\)，两访问至多 \(CR^{-2\Delta}G(u-v)\)。两个增强簇独立，遂给

\[
EI_R\asymp R^{3-4\Delta},\qquad
EI_R^2\le CR^{3-4\Delta}B_{CR}.
\]

\(u=v\) 项已由 \(G(0)=1\) 包含，没有丢掉。若 \(\Delta<3/4\)，bubble 上界为 \(CR^{3-4\Delta}\)，Paley–Zygmund 得常数交叉下界；端点只剩 \(c/\log R\)。

外盒顺序正确：先固定 \(R\)，当外盒充分大时，对有限多个需要下界的格点对同时逼近其无限态值；上界由铁磁单调性控制。因而每个尺度下常数对所有充分大的外盒一致。没有通过弱收敛盲目传递无限范围连通事件。

但 \(q_{\rm true}\le q_{\rm aug}\) 的方向使这个正结果不足以给真实 \(-U_4\) 下界。主稿没有倒置它。

## 5. 从 smeared 数据到两侧幂律的 MMS 桥梁

上界由第 1 节得到。对下界，取固定非负 \(f,g\)，两支撑的 \(\ell^\infty\) 距离至少为 3，且其重标度协方差最终有正下界。

给定 \(|x|_\infty=R\)，若 \(f(u/R)g(v/R)>0\)，则 \(|u-v|_\infty\ge3R\ge|x|_1\)。MMS 的完整比较链为

\[
G(u-v)\le G(|u-v|_\infty e_1)
\le G(|x|_1e_1)\le G(x).
\]

每个采样和为 \(O(R^3)\)，因此
\(E\Phi_{1/R}(f)\Phi_{1/R}(g)\le CR^{2\Delta}G(x)\)，给出所需 \(G(x)\ge cR^{-2\Delta}\)。常数 3 的来源清楚，任意方向均覆盖。

这是从全族 smeared 信息推出的两侧比较，不是未经证明的点态指数假设，也没有给 \(G(x)|x|^{2\Delta}\) 的精确极限。

## 6. 长桥反例与单簇条件 H

树上 current 奇偶性由源唯一确定；桥上每份 current 都为偶，零概率是 \(\operatorname{sech}K\)。两份 current 的总支持在每条桥边上的开率为 \(q=\tanh^2K\)，各边独立。因此真实概率为 \(q^m\)。

增强的左右簇独立，若左端恰开 \(\ell<m\) 条边，需要右端至少开 \(m-\ell\) 条边；对截断几何长度求和得到

\[
q_{\rm aug}=q^m+\sum_{\ell=0}^{m-1}(1-q)q^\ell q^{m-\ell}
=q^m[1+m(1-q)].
\]

故不能存在图无关的有限乘法反向常数。两概率都趋零，因此没有据此排除所有非线性逆比较，更没有外推成完整三维临界模型的反例。

对不增强的单簇交集 \(J_R\)，自然耦合确有 \(0\le J_R\le I_R\)，而 \(J_R>0\) 蕴含真实事件。因此一旦未证输入 H 给 \(EJ_R\ge c_HR^{3-4\Delta}\)，同一二阶矩上界就会给真实概率正下界。H 是有效的充分条件，仍未证明，也不保证它是正确或必要的实际单簇维数描述。

## 7. 与完整目标的距离

本轮确实缩小了可行指数范围，并给出一个直接作用于原始磁化探针的概率判据及可复用二阶矩估计。缺口仍有两个：固定幂的非零标量全极限，以及真实 source-conditioned 几何中的统一非高斯缺陷。

三维 Riesz Gaussian 场的反射正性、Wick/GHS 等号和 IR bubble 发散可以同时成立；主稿的 Stieltjes 正质量积分直接核对了这一点。四维最近邻 Gaussian 定理和三维长程端点定理各有自己的模型前提；均不能移用为本题正反任一结论。

以上独立复核已完成。后续若获得新的单簇或反向比较估计，应再次核查其是否作用于 (3) 的真实事件，以及是否对四盒源取样和格距具有统一常数。
