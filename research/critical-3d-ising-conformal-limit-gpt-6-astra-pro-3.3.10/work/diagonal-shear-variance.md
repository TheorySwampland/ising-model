# Actual diagonal traceless variance and unconditional strain consistency

日期：2026-10-09，Ising 3.3.10，第三批。
Author: /root/reflection_stress, following a concrete geometry proposed by /root.
Status: independently reviewed and approved by /root/weyl_contact; see [review-diagonal-shear-variance.md](review-diagonal-shear-variance.md). This note does not extend any OS Dirichlet conclusion.

在原题指定的三维零场临界最近邻 Ising 自由态中，令
\[
R_i(x)=\sigma_{x-e_i}\sigma_{x+e_i},\qquad
Z_{ij}(x)=R_i(x)-R_j(x).
\tag{D1}
\]
两自旋距离为二；这是原模型 observable，不改变耦合。下面证明任意有限有符号源的实际普通方差界
\[
\boxed{\quad
\mathbb E\left|\sum_xh_xZ_{ij}(x)\right|^2
\le C_Z\|h\|_2^2 .
\quad}
\tag{D2}
\]
与本批 plaquette shear 的普通方差界合并后，(D2) 供给真实 energy-linearized tensor 的全部 pointwise-traceless signed sources。特别是离散应变到连续应变的误差变成无条件 \(O(\sqrt a)\)，无需预设一个规范化 spin bump 有界。

## 1. 两个反射、支撑宽度和两个 cosets

由坐标对称只需 \(i=1,j=2\)。取
\[
v=e_1-e_2,\qquad w=e_1+e_2,\qquad
\Lambda=\mathbb Zv+\mathbb Zw+\mathbb Ze_3.
\]
\(\Lambda\) 指标为二，且
\(\mathbb Z^3=\Lambda\sqcup(e_1+\Lambda)\)。
两族原生 site 反射为
\[
\theta_{v,c}x=x+(c-v\cdot x)v,\qquad
\theta_{w,c}x=x+(c-w\cdot x)w,\qquad c\in\mathbb Z.
\]
前者交换 \(e_1,e_2\)，后者将 \(e_1,e_2\) 变成 \(-e_2,-e_1\)。因为 \(R_i\) 的两端对称，
\[
\theta_{v,c} Z_{12}(x)=-Z_{12}(\theta_{v,c}x),\qquad
\theta_{w,c} Z_{12}(x)=-Z_{12}(\theta_{w,c}x).
\tag{D3}
\]
没有分量依赖的额外 anchor shift。两个投影方向下的自旋支撑均包含于 anchor 层号加 \(\{-1,+1\}\)。

先固定 \(r=0\) 或 \(r=e_1\)，只处理 \(r+\Lambda\) 上的源。任意 anchor 唯一写为
\[
x=r+nv+mw+\ell e_3.
\]
对法向 \(v\)，切向数组是 \((m,\ell)\)。令 \(X_n\) 为任意有限切向集合上的 \(Z_{12}(r+nv+mw+\ell e_3)\) 向量。其 covariance lag 矩阵记为 \(C_n\)。

基平面 \(v\cdot x=v\cdot r\) 的反射给 \(C_{-n}=C_n\)，普通平移给 \(C_{-n}=C_n^{\mathsf T}\)，故 \(C_n\) 实对称。对 \(n\ge1\)，选择中面
\[
v\cdot x=v\cdot r+n.
\]
它把整层 \(X_n\) 变成 \(-X_0\)。第 \(n\) 层所有自旋端点的最低投影是
\[
v\cdot r+2n-1\ge v\cdot r+n.
\]
所以包括 \(n=1\) 在内，完整闭半空间 site RP 给
\[
C_n\preceq0,\qquad n\ge1.
\tag{D4}
\]
当 \(n=1\) 时有端点落在反射平面上；条件于有限平面自旋的 RP 证明照常适用。无需删掉接触端点或假定严格半空间。两种 \(r\) 的中面均为合法整数 site 平面。

法向 \(w\) 完全相同：固定相同 coset，令 \(m\) 为层号，切向数组为 \((n,\ell)\)，取中面 \(w\cdot x=w\cdot r+m\)。反射不改变 \(v\) 坐标，也保持此 coset。故同样具有全部 \(m\ge1\) 的矩阵负性。

## 2. 两次 ordinary matrix slicing

这里仅使用 [shear-spectral-estimate.md](shear-spectral-estimate.md) §2 已完整写出的普通 covariance 引理：

如果平稳有限向量序列有 \(C_n=C_{-n}=C_n^{\mathsf T}\)、\(C_n\preceq0\) 对所有 \(n\ge1\)，则 Toeplitz/Fejér 正性给
\[
\sum_{n\ge1}(-C_n)\preceq C_0/2,
\qquad 0\preceq\mathcal C(t)\preceq2C_0.
\]
矩阵 Parseval 因而将任意、可逐层不同的系数数组的方差控制为单层方差和的两倍。该引理是普通概率协方差命题，不再插入另一反射形式。

对固定 \(r+\Lambda\)，先沿 \(v\) 使用它，再对每个 single-\(v\)-layer 的源沿 \(w\) 使用它，得到
\[
\mathbb E\left|\sum_{x\in r+\Lambda}h_xZ_{12}(x)\right|^2
\le4\sum_{n,m}
\mathbb E\left|
\sum_{\ell}h_{r+nv+mw+\ell e_3}
 Z_{12}(r+nv+mw+\ell e_3)
\right|^2.
\tag{D5}
\]
第二次应用允许源已经限制在某个 \(n\)；它只是任意有限切向 profile 的一个特例。没有要求该 profile 对第二反射不变。也没有引入两个 RP 形式的乘积或跨 coset 的 joint RP。

## 3. 线核、全格合并及常数

每个 \(Z_{12}\) 是两个中心化后均值相消的二自旋量之差。实际 Lebowitz 不等式与临界
\(G(x)\le C(1+|x|)^{-1}\) 给
\[
|\mathbb E[Z_{12}(0)Z_{12}(ne_3)]|
\le C(1+|n|)^{-2}.
\]
两个源内部的端点偏移至多一；短距离及重叠端点用 bounded spins 处理。因此
\[
M_Z=\sum_{n\in\mathbb Z}
|\mathbb E[Z_{12}(0)Z_{12}(ne_3)]|<\infty .
\tag{D6}
\]
输入范围、原始 IR/MMS 来源及临界 passage 与 shear-spectral-estimate §1 相同；无需新增幂律假设。

一维 Schur 界把 (D5) 右端控制为
\(4M_Z\sum_{x\in r+\Lambda}|h_x|^2\)。最后只用普通 Hilbert 不等式
\[
\mathbb E|U+V|^2\le2\mathbb E|U|^2+2\mathbb E|V|^2
\]
合并两个 cosets，得到
\[
\boxed{C_Z=8M_Z}
\tag{D7}
\]
作为 (D2) 的一个合法常数。复数源由同一 covariance 矩阵形式处理，常数不变。坐标置换给全部 \(Z_{ij}\) 的统一常数。

## 4. 实际候选的完整 traceless signed 方差

[loop-action-response.md](loop-action-response.md) (L17) 的实际候选为
\[
Q^0_{ii}(x)=\frac{\beta_c}{2}[1-R_i(x)],\qquad
Q^0_{ij}\!\left(x+\frac{e_i+e_j}{2}\right)
=-\frac{\beta_c}{2}Q_{ij}(x)\quad(i<j),
\tag{D8}
\]
其中 \(Q_{ij}\) 是本批已处理的 plaquette shear。
特别地
\[
Q^0_{ii}-Q^0_{jj}=-\frac{\beta_c}{2}Z_{ij}.
\]
此系数、anchor 与真实 plaquette 中心已经与该稿 (L17)、(L22) 直接核对。

令 \(E\) 是任意有限支撑的对称张量 profile：对角系数在顶点，非对角系数在各自 plaquette 中心。假设每个顶点都满足
\[
E_{11}(x)+E_{22}(x)+E_{33}(x)=0.
\tag{D9}
\]
按完整对称张量收缩定义 \(T^0(E)\)，所以 \(i<j\) 项计两次。逐配置有
\[
\begin{aligned}
T^0(E)
={}&-\frac{\beta_c}{2}
\sum_x[E_{11}(x)Z_{13}(x)+E_{22}(x)Z_{23}(x)]\\
&-\beta_c\sum_{i<j,x}
E_{ij}\!\left(x+\frac{e_i+e_j}{2}\right)Q_{ij}(x).
\end{aligned}
\tag{D10}
\]
常数部分由 (D9) 在每个顶点准确消失。对这五个真实随机源分别用 (D2) 和 shear-spectral-estimate 的普通方差 (S3)，再用五项的普通 Cauchy–Schwarz，得到
\[
\boxed{\quad
\mathbb E|T^0(E)|^2
\le C\sum_x\left[
\sum_i|E_{ii}(x)|^2
 +2\sum_{i<j}\left|
 E_{ij}\!\left(x+\frac{e_i+e_j}{2}\right)\right|^2
\right].
\quad}
\tag{D11}
\]
由立方对称 \(R_i\) 均值相同，而每个 plaquette shear 均值为零，故 \(T^0(E)\) 准确中心化。没有把某个固定有界微观 source 的常数重复用于增长体源；(D11) 本身允许任意有限 signed arrays。

## 5. 离散应变误差现在无条件为 \(O(\sqrt a)\)

loop-action-response (L18) 的 \(e^a[h]\) 与连续测试 \(e(v_h)\) 按各分量真实位置取值。前者的 trace 是离散流散度，准确为零；后者的 trace 是
\(\operatorname{div}v_h=\partial_i\partial_jh-\partial_j\partial_ih=0\)，也准确为零。因此
\[
\delta E_a=e^a[h]-e(v_h)
\]
满足逐顶点 (D9)，而非仅积分 trace 为零。

该稿已证明的中央差分一致性 (L20) 给
\(\delta E_a=O_{\mathcal S}(a^2)\)。对固定紧支撑 smooth \(h\)，全部相关 stencils 在一个固定扩大物理紧集内，故
\[
\sum_x|\delta E_a(ax)|^2\le C_h a^4a^{-3}=C_h a.
\]
这里非对角分量使用其真实半格中心；常数对这些有限个固定平移统一。将 (D11) 用于这个完整 difference tensor，得到
\[
\boxed{\quad
\|T_a^0(e^a[h])-T_a^0(e(v_h))\|_{L^2(\mu_c)}
\le C_h\sqrt a .
\quad}
\tag{D12}
\]
**(D12) 不要求 spin normalization、one-bump bound 或 bubble 小量。** 与任意外部变量 \(F_a\) 配对时则准确保留
\[
|\mathbb E[(T_a^0(e^a[h])-T_a^0(e(v_h)))F_a]|
\le C_h\sqrt a\,\|F_a\|_2.
\]
固定归一化场乘积要获得统一混合常数，仍需已有相应矩界；本稿不由普通二阶 covariance 自动产生它。

该改进只关闭离散应变一致性这一步。非线性 RN remainder、裸 tensor 的连续归一化和非零性、完整 Ward/SCT 及全序列非高斯场仍未解决。本稿没有声明新的 OS Dirichlet 界，也没有把 diagonal ordinary variance 自动提升为任意法向反射收益。

