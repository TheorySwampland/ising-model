# 固定幂紧性的二点等价条件及无需精确 Riesz 核的传递

日期：2026-10-07。固定题面的 \(\mathbb Z^3\) 最近邻临界自由态，令

\[
G(x)=\langle\sigma_0\sigma_x\rangle,\qquad
\Phi_a(f)=c a^{3-\Delta}\sum_x\sigma_xf(ax),\quad c>0.
\]

本稿在 \(0<\alpha:=2\Delta<3\) 的范围给出等价条件；对原题只使用 \(1/2<\Delta<1\)。**没有证明存在满足原题区间的非零纯幂全极限。** 这里把所需紧性严格压缩成一个格点二点上界，并说明若这个上界成立，若干标量正则性与聚类工作无需再等待精确 Riesz 核的识别。

## 1. 一个正探针、块方差、二点上界与场紧性等价

固定 \(f_0\in C_c^\infty\)、\(f_0\ge0\)，且 \(f_0\ge1\) 于 \([-1,1]^3\)。记 \(\Lambda_R=[-R,R]^3\cap\mathbb Z^3\)，以及

\[
\Gamma_R^2=\operatorname{Var}\!\left(\sum_{x\in\Lambda_R}\sigma_x\right).
\]

下列条件等价；所有常数允许依赖固定 \(c,\Delta,f_0\)，不依赖 \(a\) 或 \(R\)：

1. \(\{\Phi_a:0<a\le1\}\) 在强 \(\mathcal S'\) 中紧。
2. \(\{\Phi_a(f_0):0<a\le1\}\) 在 \(\mathbb R\) 中紧。
3. 对所有整数 \(R\ge1\)，\(\Gamma_R^2\le C R^{6-\alpha}\)。
4. 对所有格点 \(x\)，\(G(x)\le C(1+|x|_\infty)^{-\alpha}\)。

“\(a\downarrow0\) 时紧”与这里的全区间写法等价：固定纯幂系数及 Schwartz 采样在远离零的 mesh 区间上有确定性有界性。

### 1.1 正探针紧性控制方差

1 推出 2 因为测试函数求值连续。对非负探针 \(M=\Phi_a(f_0)\)，零场 Lebowitz 界给

\[
\mathbb EM^4\le3(\mathbb EM^2)^2,
\quad
\mathbb P\bigl(|M|\ge\sqrt{\mathbb EM^2/2}\bigr)\ge1/12
\]

（方差为零时无需第二式）。故 2 使 \(\sup_a\mathbb E\Phi_a(f_0)^2<\infty\)。在 \(a=1/R\) 下，由 \(G\ge0\) 及 \(f_0\ge1\) 于单位盒，

\[
\mathbb E\Phi_{1/R}(f_0)^2
\ge c^2R^{\alpha-6}\Gamma_R^2.
\tag{1.1}
\]

这给 3。不能对任意有符号探针照搬 Paley–Zygmund 的这项方差结论。

### 1.2 从块上界到所有格点的二点上界

重叠计数给

\[
\Gamma_R^2
=\sum_{u\in\Lambda_{2R}}\prod_{j=1}^3(2R+1-|u_j|)G(u)
\ge(R+1)^3\chi_R,
\tag{1.2}
\]

其中 \(\chi_R=\sum_{u\in\Lambda_R}G(u)\)。所以 3 推出
\(\chi_R\le C R^{3-\alpha}\)。

MMS 比较给轴上相关非增，并有

\[
G(|x|_1e_1)\le G(x)\le G(|x|_\infty e_1).
\tag{1.3}
\]

令 \(r=|x|_\infty\)。对每个 \(u\in\Lambda_{\lfloor r/3\rfloor}\)，
\(G(u)\ge G(re_1)\ge G(x)\)。因此 \(r\ge3\) 时

\[
c r^3G(x)\le\chi_r\le C r^{3-\alpha},
\]

而有限小距离可调整常数，得到 4。反向 4 推出 3 也直接成立：
\(\Gamma_R^2\le|\Lambda_R|\chi_{2R}\le C R^{6-\alpha}\)。

该段已在 [exponent-obstruction.md](exponent-obstruction.md) 的必要性证明中出现；本稿接着补足充分紧性及其连续核接口。MMS 的固定模型范围已核对 Duminil-Copin–Panis, arXiv:2404.05700v2 的模型定义与引言脚注 1。

### 1.3 二点上界确实给强随机分布紧性

以下证明同时控制全部实 mesh，避免只有有限维紧性。把空间划分为半开立方体
\(Q_{a,x}=a(x+[0,1)^3)\)。若 \(u\in Q_{a,x},v\in Q_{a,y}\)，則

\[
|u-v|\le C a(1+|x-y|_\infty),
\quad
a^{-\alpha}(1+|x-y|_\infty)^{-\alpha}
\le C_\alpha |u-v|^{-\alpha}.
\tag{1.4}
\]

后式几乎处处成立，且对 \(x=y\) 同样成立。设
\(p_4(f)=\sup_u(1+|u|)^4|f(u)|\)。当 \(0<a\le1\)、\(u\in Q_{a,x}\) 时，
\(|f(ax)|\le C p_4(f)(1+|u|)^{-4}\)。以 (1.4) 积分每对立方体可得

\[
\begin{aligned}
\mathbb E\Phi_a(f)^2
&\le C c^2 a^{6-\alpha}
\sum_{x,y}|f(ax)f(ay)|(1+|x-y|_\infty)^{-\alpha}\\
&\le C' p_4(f)^2
\iint\frac{du\,dv}{(1+|u|)^4(1+|v|)^4|u-v|^\alpha}
\le C''p_4(f)^2.
\end{aligned}
\tag{1.5}
\]

最后的积分有限：在 \(|u-v|<1\) 使用 \(\alpha<3\)，在其补集使用两个可积尾权。没有删去相同格点项。

取 \(H=-\Delta_u+|u|^2+1\) 的三维实 Hermite 基 \(h_\nu\)，\(Hh_\nu=\lambda_\nu h_\nu\)、\(\lambda_\nu=2|\nu|+4\)。升降公式与三维 \(H^2\) Sobolev 嵌入给

\[
p_4(h_\nu)\le C\lambda_\nu^3.
\tag{1.6}
\]

例如用有限个四次以内坐标单项式控制权重，再对相应乘积取至多两次导数；每个升降因子只需 \(\lambda^{1/2}\)，总共至多六个。因此 (1.5) 给

\[
\sup_a\mathbb E\|\Phi_a\|_{-5}^2
\le C\sum_\nu\lambda_\nu^{-10+6}
=C\sum_\nu\lambda_\nu^{-4}<\infty,
\tag{1.7}
\]

其中 \(\|F\|_{-s}^2=\sum_\nu\lambda_\nu^{-2s}|F(h_\nu)|^2\)。Hermite 系数的这一随机级数与原采样随机分布一致：在 Schwartz 测试上用 Hermite 收敛和逐个 \(a\) 的连续性识别。

\(H^{-5}\) 有界闭球在 \(H^{-6}\) 中相对紧，且 \(H^{-6}\) 连续嵌入强 \(\mathcal S'\)。Markov 不等式于是给出一个共同的紧容纳集族，证明 1。该结论不只有抽象的 Minlos 有限维构造。等价性证毕。

## 2. 任一子极限的二点核有 Riesz 上界，无需先识别精确二点核

假定以上等价条件成立，沿任意收敛子序列 \(a_k\to0\) 取实际场极限 \(\Phi\)。[review-neighbor-moment.md](review-neighbor-moment.md) 给全部混合矩与完整 Schwartz 核的收敛。

预极限的二点正原子测度为

\[
S_{2,a}=c^2a^{6-\alpha}\sum_{x,y}G(x-y)\,
\delta_{(ax,ay)}.
\]

固定 \(F\in C_c^\infty(\mathbb R^6)\)、\(F\ge0\)。在每个 \(Q_{a,x}\times Q_{a,y}\) 上定义 \(F_a(u,v)=F(ax,ay)\)。由 (1.4)，

\[
0\le S_{2,a}(F)
\le C\iint F_a(u,v)|u-v|^{-\alpha}\,du\,dv.
\tag{2.1}
\]

\(F_a\to F\) 一致，支撑留在共同紧集，Riesz 核在其上可积。支配收敛与二点矩极限因此给

\[
\boxed{\quad
0\le S_2(du,dv)\le C|u-v|^{-\alpha}\,du\,dv.
\quad}
\tag{2.2}
\]

特别地，任何这样的子极限的二点分布已有绝对连续密度；没有额外支持在 \(u=v\) 上的正接触测度。它未必等于精确 Riesz 核，也未必非零。

这里的对角控制没有遗漏格点自相关。单独的相同格点贡献在固定紧集上为 \(O(a^{3-\alpha})\to0\)。更强的有限 mesh 碰撞预算是

\[
S_{2,a}\{(u,v)\in B_R^2:|u-v|\le\varepsilon\}
\le C_R(a+\varepsilon)^{3-\alpha}.
\tag{2.3}
\]

这是因为满足格点距离条件的立方体对只覆盖 \(|u-v|\le\varepsilon+2\sqrt3a\)；再用 (2.1) 的单元估计积分。故该加强前提下连同时缩小的碰撞窗也有实际速率。只从核弱收敛出发则不能得到这个同步速率。

## 3. 全阶标量核与聚类的推论

### 3.1 所有标量 Schwinger 核的 Riesz–Wick 支配

有限图的逐标签 Gaussian 上界（包括重复点）给 \(0\le S_{2n,a}\le W_{2n}[S_{2,a}]\)。每个配对的 \(n\) 组变量互不重叠，可以在各组分别使用 (1.4)；不存在对同一个分布作未经定义的乘法。因此对子极限有

\[
\boxed{\quad
0\le S_{2n}(x_1,\ldots,x_{2n})
\le C^n\sum_{\pi\text{ 配对}}
\prod_{\{i,j\}\in\pi}|x_i-x_j|^{-\alpha}
\quad\text{几乎处处}.
\quad}
\tag{3.1}
\]

奇数核因自旋翻转而为零。所有偶数核因而属于 \(L^p_{\rm loc}\)，对每个 \(1\le p<3/\alpha\)；并在离所有对角线的紧集上本质有界。这没有证明它们连续或光滑。

对固定 \(B_R^{2n}\) 中任意一对点的碰撞并集，逐配对积分与 [scalar-contact.md](scalar-contact.md) 第 4 节相同，还给有限 mesh 的一致上界

\[
S_{2n,a}\bigl(B_R^{2n}\cap\{\min_{i<j}|x_i-x_j|\le\varepsilon\}\bigr)
\le C_{R,n}(a+\varepsilon)^{3-\alpha},
\quad 0<a,\varepsilon\le1.
\tag{3.2}
\]

若碰撞的两个标签恰成一对，积分带出 \((a+\varepsilon)^{3-\alpha}\)；若不成一对，先分别积分其伙伴，得到 \((a+\varepsilon)^3\)，它被前一量级控制。有限个配对和标签对只改变常数。这里是标量自旋矩测度的接触控制，不是含应力插入的 Ward 接触重整化。

### 3.2 无需精确 Riesz 等式的完整标量聚类

该子极限由格点平移恢复而连续平移不变。本节沿用聚类稿的约定 \(\tau_tk(v)=k(v-t)\)。对任意非负 Schwartz 包络 \(h,k\)，(2.2) 给

\[
0\le\mathbb E\Phi(h)\Phi(\tau_tk)
\le C\iint h(u)k(v-t)|u-v|^{-\alpha}\,du\,dv
\le C_{h,k}(1+|t|)^{-\alpha}.
\tag{3.3}
\]

FKG 的四个单调协方差论证于是可直接应用：[cluster-transfer.md](cluster-transfer.md) 第 2 节的 Lipschitz 柱函数协方差被 (3.3) 控制。借一致亚 Gaussian 尾作截断，对次数 \(p,q\ge1\) 的固定多项式柱函数，

\[
|\operatorname{Cov}(P,Q\circ\tau_t)|
\le C_{P,Q}(1+|t|)^{-\alpha}
[\log(2+|t|)]^{(p+q-2)/2}.
\tag{3.4}
\]

完整 Schwartz 张量的聚类由 Hilbert \(L^2\) 多项式逼近及酉平移继承。这一补充使“聚类需先识别精确 Riesz 二点函数”从逻辑链中移除；**全固定幂族紧性仍是未证前提**。不能把任意方差归一化的子序列场直接代入这个结论。

## 4. 与原题以及新指数障碍的关系

对原题的固定模型，已发表的三维临界 bubble 发散定理与条件 4 合用，排除 \(\alpha>3/2\)。所以任何满足上述等价条件、且 \(\Delta\in(1/2,1)\) 的候选必须有

\[
\frac12<\Delta\le\frac34.
\tag{4.1}
\]

完整证明及端点边界见 [exponent-obstruction.md](exponent-obstruction.md)。这里没有借助“\(\eta\) 已经存在”的额外假设。

由标准临界实空间红外上界 \(G(x)\le C(1+|x|)^{-1}\)，本稿也给 \(\Delta=1/2\) 规范下的实际场紧性。**该边界规范可能只有零极限，且不在原题要求的开区间；不能用它完成目标。** 获得任意严格大于 \(1/2\) 的可行固定指数，仍需真正优于这一红外上界的全尺度信息。

若未来取得精确的离对角 \(S_2(x,y)=|x-y|^{-2\Delta}\)，(2.2) 已排除了额外对角测度，所以这一等式自动是整个二点分布的等式。若又有某一固定远隔正二点极限为正，[current-intersection.md](current-intersection.md) 第 5.2 节把 MMS 反向应用，给出两侧全尺度幂律。紧性本身没有给这个下界，也没有给规范振幅、全序列唯一性或非高斯性。

## 5. 归属、依赖与复核要点

- 条件 2→3→4 来自本轮 [exponent-obstruction.md](exponent-obstruction.md) 的推导，本稿明确补上 4→强 \(\mathcal S'\) 紧性的方向。
- 场依分布收敛→全矩及完整核、真实方差规范紧性在 3.3.4 单元已有完整证明。本单元的独立复核、来源快照与预极限共同半范数加强见 [review-neighbor-moment.md](review-neighbor-moment.md)。本稿的纯幂等价条件不将其方差规范误认成纯幂。
- 有限图 Gaussian 支配、碰撞积分、四个 FKG 协方差的严格证明分别在 [scalar-contact.md](scalar-contact.md)、[cluster-transfer.md](cluster-transfer.md)。这里新增的是把精确 Riesz 前提降为可从全固定幂紧性推出的上界，并跟踪有限 mesh 的同步碰撞速率。
- 所用固定最近邻 MMS、红外上界与临界 bubble 发散，原始来源是 H. Duminil-Copin、R. Panis，[arXiv:2404.05700v2](https://arxiv.org/html/2404.05700v2)，脚注 1、式 (1.6)、Theorem 1.8。取整、自由体积极限和 \(\ell^\infty\) 范数约定均已在配套指数稿核验。

独立复核应特别检查 (1.4) 的方向及同点情况、\(\alpha<3\) 的可积性、Hermite 负阶的真实紧嵌入、(3.2) 中格点碰撞窗的 \(O(a)\) 扩张，以及全纯幂族紧性与任意稀疏子序列紧性之间的区别。
