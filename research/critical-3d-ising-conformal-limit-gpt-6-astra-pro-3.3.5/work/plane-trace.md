# 实际平面迹与法向薄层误差

日期：2026-10-07。固定题面的三维最近邻、零场、临界自由态。本稿证明一个条件定理：第五批的全尺度二点幂上界已经足以构造与实际体场同时收敛的平面迹，不需要先有高斯性、旋转不变性、Markov 极限或精确 Riesz 核。

## 1. 前提与结论

写格点为 \((m,z)\in\mathbb Z\times\mathbb Z^2\)，固定
\[
\tfrac12<\Delta<1,\qquad \alpha=2\Delta\in(1,2),\qquad c>0,
\]
并假定
\[
G(x)=\mathbb E\sigma_0\sigma_x
\le C_G(1+|x|_\infty)^{-\alpha}.
\tag{P}
\]
[power-tightness.md](power-tightness.md) 证明 (P) 等价于这种固定幂规范的全族强紧性。该前提仍未从实际临界模型证明；这里只研究它的严格后果。

定义体场与第 \(m\) 个平面上的原子场
\[
\Phi_a(f)=c a^{3-\Delta}\sum_{x\in\mathbb Z^3}\sigma_x f(ax),
\qquad
\Psi_a^m(g)=c a^{2-\Delta}\sum_{z\in\mathbb Z^2}
\sigma_{(m,z)}g(az).
\tag{1.1}
\]
实 Schwartz 函数的和在每个固定 \(a>0\) 绝对收敛。

**定理。** 在 (P) 下，对 \(g\in\mathcal S(\mathbb R^2)\)，存在连续 Schwartz 半范数控制的常数 \(C_g\)，使
\[
\sup_{0<a\le1,\,m\in\mathbb Z}\mathbb E|\Psi_a^m(g)|^2\le C_g,
\tag{1.2}
\]
\[
\boxed{\quad
\mathbb E|\Psi_a^m(g)-\Psi_a^0(g)|^2
\le C_g|am|^{2-2\Delta}.
\quad}
\tag{1.3}
\]
取 \(\rho\in C_c^\infty((-1,1))\)、\(\rho\ge0\)、\(\int\rho=1\)，令 \(\rho_\epsilon(t)=\epsilon^{-1}\rho(t/\epsilon)\)。则
\[
\boxed{\quad
\limsup_{a\downarrow0}
\mathbb E\left|\Psi_a^0(g)-\Phi_a(\rho_\epsilon\otimes g)\right|^2
\le C_g\epsilon^{2-2\Delta}.
\quad}
\tag{1.4}
\]

沿任何已有实际体场 law 收敛序列 \(\Phi_{a_j}\Rightarrow\Phi\)，平面场无需另取子序列就满足
\[
(\Phi_{a_j},\Psi_{a_j}^0)\Rightarrow(\Phi,\Psi)
\quad\text{于 }\mathcal S'(\mathbb R^3)\times\mathcal S'(\mathbb R^2),
\tag{1.5}
\]
其中
\[
\Psi(g)=L^2\!\!\lim_{\epsilon\downarrow0}
\Phi(\rho_\epsilon\otimes g).
\tag{1.6}
\]
两空间均可用强拓扑；所有固定有限组体场与平面场涂抹的联合矩也收敛。\(\Psi\) 是 \(\Phi\) 的可测函数，且不依赖这类法向 mollifier 的选择。

这里是二维测试函数意义的平面迹，不是单个自旋或体场的逐点极限；也没有证明给定平面迹后两侧条件独立。

## 2. 平面方差、共同矩界与强紧性

记
\[
p_3(g)=\sup_z(1+|z|)^3|g(z)|.
\]
由 (P)，
\[
\mathbb E|\Psi_a^m(g)|^2
\le c^2 C_G a^{4-\alpha}
\sum_{z,w}|g(az)g(aw)|(1+|z-w|_\infty)^{-\alpha}.
\tag{2.1}
\]
在二维格点单元上平均 \(|u-v|_2^{-\alpha}\)，并使用
\(|g(az)|\le C p_3(g)(1+|u|)^{-3}\)（\(u\) 在对应单元、\(a\le1\)），可将 (2.1) 控制为
\[
C p_3(g)^2\iint
\frac{(1+|u|)^{-3}(1+|v|)^{-3}}{|u-v|_2^\alpha}\,du\,dv
\le C' p_3(g)^2.
\tag{2.2}
\]
同一单元也包含在此比较中：其平均奇异核为有限的 \(O(a^{-\alpha})\)，因为 \(\alpha<2\)。近对角局部可积性与远处两个 \(L^1\) 权重证明最后的有限性。

对有限正权磁化使用铁磁 Wick/GHS 界，再以单调截断处理无限和；对有符号 \(g\)，用绝对值权重包络展开偶次矩。因此，对每个固定整数 \(k\ge1\)，
\[
\mathbb E|\Psi_a^m(g)|^{2k}
\le(2k-1)!!\,[C p_3(g)^2]^k.
\tag{2.3}
\]
这里没有把有符号差 \(\Psi_a^m-\Psi_a^0\) 的真实方差直接代入 GHS；后面的差收敛使用 (1.3) 与共同高阶矩插值。

为明确强紧性，取二维 Hermite 基 \(h_\eta\)，令
\(H=-\nabla^2+|z|^2+1\)、\(Hh_\eta=\lambda_\eta h_\eta\)、\(\lambda_\eta=2|\eta|+3\)，并定义
\[
\|u\|_{-r}^2=\sum_\eta\lambda_\eta^{-2r}|u(h_\eta)|^2.
\]
二维 Sobolev 嵌入与 Hermite 递推给
\(p_3(h_\eta)\le C\lambda_\eta^{5/2}\)：三次位置权重加两阶 Sobolev 导数至多增加五个升降算子。因此
\[
\sup_a\mathbb E\|\Psi_a^0\|_{-4}^2
\le C\sum_\eta\lambda_\eta^{-3}<\infty.
\tag{2.4}
\]
二维谱重数为 \(O(\lambda)\)，上述级数收敛。\(H^{-4}\) 球在 \(H^{-5}\) 紧，后者连续嵌入强 \(\mathcal S'\)，故平面场强紧。

## 3. 实际格点法向差分

[two-point-upgrade.md](two-point-upgrade.md), §3 已逐一核查最近邻模型的坐标及对角 MMS 反射，证明在 (P) 下
\[
|G(x+e_i)-G(x)|\le C(1+|x|_\infty)^{-\alpha-1}.
\tag{3.1}
\]
有限个靠近原点的格点吸收进常数即可。所依赖的原始输入是 [ADC, §5.1](https://arxiv.org/pdf/1912.07973v4) 的 MMS 几何及 [DCP, 式 (1.17)](https://arxiv.org/pdf/2404.05700v2) 的反射差分。

坐标 MMS 单调性还给，对 \(m\ge1\)、\(r\in\mathbb Z^2\)，
\[
0\le D_m(r):=G((0,r))-G((m,r)).
\]
分别用 (P) 和沿法向的 \(m\) 次 (3.1) 望远镜求和，得到
\[
D_m(r)\le C\min\left\{
(1+|r|_\infty)^{-\alpha},\quad
m(1+|r|_\infty)^{-\alpha-1}\right\}.
\tag{3.2}
\]
平移及反射不变性给精确方差式
\[
\mathbb E|\Psi_a^m(g)-\Psi_a^0(g)|^2
=2c^2a^{4-\alpha}\sum_{z,w}g(az)g(aw)D_m(z-w).
\tag{3.3}
\]
即使 \(g\) 变号，因 \(D_m\ge0\)，仍可用绝对值权重作上界。并且
\[
\sum_w|g(a(w+r))g(aw)|
\le\|g\|_\infty\sum_w|g(aw)|
\le C p_3(g)^2a^{-2}.
\tag{3.4}
\]
二维壳层求和给
\[
\sum_r D_m(r)
\le C\left(\sum_{n\le m}(1+n)^{1-\alpha}
+m\sum_{n>m}n^{-\alpha}\right)
\le C'm^{2-\alpha}.
\tag{3.5}
\]
第一部分用 \(\alpha<2\)，第二部分用 \(\alpha>1\)。将 (3.4)–(3.5) 代入 (3.3) 即得 (1.3)。\(m<0\) 由反射处理，\(m=0\) 为零。

## 4. 从薄层到同一个实际极限

精确地，
\[
\Phi_a(\rho_\epsilon\otimes g)
=a\sum_m\rho_\epsilon(am)\Psi_a^m(g).
\tag{4.1}
\]
令 \(L_{a,\epsilon}=a\sum_m\rho_\epsilon(am)\)。固定 \(\epsilon\) 时 \(L_{a,\epsilon}\to1\)，且 \(a\le\epsilon\) 时它一致有界。Minkowski 不等式与 (1.2)–(1.3) 给
\[
\begin{aligned}
\|\Psi_a^0(g)-\Phi_a(\rho_\epsilon\otimes g)\|_2
&\le |1-L_{a,\epsilon}|\,C p_3(g)\\
&\quad+C p_3(g)a\sum_m\rho_\epsilon(am)|am|^{1-\Delta}\\
&\le C p_3(g)\bigl(|1-L_{a,\epsilon}|+
L_{a,\epsilon}\epsilon^{1-\Delta}\bigr).
\end{aligned}
\tag{4.2}
\]
这证明 (1.4)，也明确了先 \(a\to0\)、再 \(\epsilon\to0\) 的顺序。

沿 \(\Phi_{a_j}\Rightarrow\Phi\)，已有的实际全矩传递定理使任意固定 \(\epsilon,\epsilon'>0\) 的体场薄层二次矩收敛。用同一个 \(\Psi_{a_j}^0\) 作中间项及 (4.2)，得到
\[
\|\Phi(\rho_\epsilon\otimes g)-
\Phi(\rho_{\epsilon'}\otimes g)\|_2
\le C p_3(g)(\epsilon^{1-\Delta}+\epsilon'^{1-\Delta}).
\tag{4.3}
\]
所以 (1.6) 存在。换用另一个非负单位质量的法向 mollifier 时，完全相同的共同格点比较证明两个极限相同。

对 Hermite 系数求和，(4.3) 还给 \(L^2(\Omega;H^{-4}(\mathbb R^2))\) 中的 Cauchy 性；因此可以直接选取一个可测的随机温和分布版本。它是体场可测线性涂抹的均方极限，故可取为 \(\Phi\) 的可测函数。

由体场和平面场的联合紧性，任意联合子极限均可先用固定 \(\epsilon\) 的连续体场涂抹识别，再令 \(\epsilon\downarrow0\)，(4.2) 迫使其等于 (1.5)。这排除了额外选择平面子序列的需要，但没有排除不同体场子序列本身产生不同的 \(\Phi\)。

最后，(2.3) 及 (4.1) 的正包络使平面场、固定有限组体场和薄层涂抹具有共同的任意阶矩界。\(L^2\) 薄层误差与共同 \(L^q\) 界插值得到每个有限 \(L^p\) 的薄层误差趋零；联合 law 收敛再配合一致可积性，证明所述全部有限组联合矩收敛。

## 5. 协方差识别与接触预算

在 (P) 下，沿实际体场 law 子序列，[two-point-upgrade.md](two-point-upgrade.md) 的等度 Lipschitz 与分布识别证明
\[
c^2a_j^{-\alpha}G(x)\to H(a_jx)
\]
在离原点的格点紧集局部一致，其中 \(H\) 是该子序列二点分布核离原点的连续版本。唯一识别可由所有分离体场涂抹完成；这里没有预设 \(H\) 旋转对称。

平面二点测度在有界二维区域内的对角质量满足
\[
c^2a^{4-\alpha}
\sum_{\substack{az,aw\in[-R,R]^2\\|a(z-w)|_\infty\le\epsilon}}
G((0,z-w))
\le C_R(a+\epsilon)^{2-\alpha}.
\tag{5.1}
\]
这是含 \(z=w\) 的直接二维壳层和。先去掉对角 \(\epsilon\) 邻域，再用局部一致收敛，最后应用 (5.1)，得到
\[
\mathbb E\Psi(g)\Psi(h)
=\iint g(z)h(w)H(0,z-w)\,dz\,dw.
\tag{5.2}
\]
Schwartz 尾项由 (2.2) 控制。若体场另已具有原题的单位 Riesz 协方差，便有
\[
\mathbb E\Psi(g)\Psi(h)
=\iint g(z)h(w)|z-w|_2^{-2\Delta}\,dz\,dw.
\tag{5.3}
\]
混合体场—平面场协方差由 (1.6) 识别。若体场是高斯的，其可测均方线性迹也与体场联合高斯。

## 6. 来源、范围与接续

高斯分数场的降维限制是已有结果；[Lodhia–Sheffield–Sun–Watson, Theorem 7.1](https://arxiv.org/pdf/1407.5598) 在 \(s>1/2\) 构造 \(\mathrm{FGF}_s(\mathbb R^d)\) 到 \(\mathrm{FGF}_{s-1/2}(\mathbb R^{d-1})\) 的可测限制，两者相差该文式 (7.1) 中依赖 \(d,s\) 的确定性归一化常数。此处 \(s=3/2-\Delta>1/2\)，与 (5.3) 独立确定的单位 Riesz 规范一致。本稿的证明不把实际 Ising 场替换为分数高斯场；(1.3)–(1.5) 是由实际格点二点差分及铁磁矩界得到的条件升级。

所保留的缺口是 (P) 本身，以及微观边界条件均值的宏观可预测性。[boundary-prediction.md](boundary-prediction.md) 给出后一项的精确定量接口；[boundary-markov-audit.md](boundary-markov-audit.md) 记录为什么有限格点 DLR、迹收敛和全矩收敛不能形式地拼成极限 Markov 性。
