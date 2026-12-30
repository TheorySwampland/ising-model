# 实际边界影响与稀疏信息的尺度

日期：2026-10-07。接续 [boundary-prediction.md](boundary-prediction.md) 的正宏观间距设置。本稿证明实际最近邻临界模型中，任意已钉边界之后的单自旋揭示界、逐步预测的平方和界及一个无须固定幂假设的 \(n/R\) 尺度结论。最后精确说明，把这个界直接用于整个平面为什么不足以证明 (BP)、(BA) 或 (BC)。

**状态。** 第 1–4 节使用实际有限盒、Ding–Song–Sun (DSS) 和三维临界二点的已知上下界；不假设连续极限。第 5 节另假设第五批的全尺度幂上界 (P)。第 6 节独立假设已有实际固定幂 law 子序列具有原题的单位 Riesz 二点核，所需的查询计数界可沿该子序列重新证明，不需要全尺度 (P)。这些额外前提均未在本稿证明。没有得到非高斯四阶下界，也没有证明宏观边界多项式的预测收益。

## 1. 有限图条件化保留的正确比较图

在有限图 \(V\) 上取铁磁 Ising 权重，耦合 \(K_e\ge0\)，允许任意有限、混号外场。令
\[
X=\sum_{x\in A}w_x\sigma_x,\qquad w_x\ge0,
\]
并令已揭示集 \(T\subset V\setminus A\)。记
\[
\mathcal F_T=\sigma(\sigma_z:z\in T),\qquad
D=V\setminus T.
\]
条件于 \(\sigma_T=\tau\) 后，未揭示自旋仍是图 \(D\) 上的铁磁 Ising 模型；从 \(T\) 进入的相互作用变成有限混号场。比较图是**删去已钉顶点及其相邻边、且把所有剩余外场设为零的自由图**，不是把已钉自旋留在图上。

令 \(z\in D\setminus A\)。DSS Theorem 1.1 允许在 \(z\) 施加 \(\pm\infty\) 场，并把背景场与零场比较，给
\[
0\le
\mathbb E[X\mid\mathcal F_T,\sigma_z=+1]
-\mathbb E[X\mid\mathcal F_T,\sigma_z=-1]
\le 2A_D(z),
\tag{1.1}
\]
其中
\[
A_D(z):=\sum_{x\in A}w_x\,G_D^0(x,z),\qquad
G_D^0(x,z)=\langle\sigma_x\sigma_z\rangle_{D,0}.
\tag{1.2}
\]
右侧不依赖已观察到的边界值 \(\tau\)。零场中钉住单个 \(z\) 的两种磁化之差恰为 \(2G_D^0(x,z)\)：由全局翻转，\(\langle\sigma_x\mid\sigma_z=\pm1\rangle_{D,0}=\pm G_D^0(x,z)\)。对 \(x\) 按正权相加即得 (1.1)。左侧由 FKG 单调性非负。

若 \(w_x\) 变号，仍有相应跳差绝对值上界，只需在 (1.2) 中用 \(|w_x|\)；不再声明跳差非负。以下平方及指数矩结论同样适用这个版本。

以下最近邻实际应用均取关于 \(x_1=0\) 对称的自由盒
\(\Lambda_N=[-N,N]^3\cap\mathbb Z^3\)、零场 \(\beta_c\)。Griffiths 单调性另给
\[
G^0_{\Lambda_N\setminus T}(x,z)
\le G^0_{\Lambda_N}(x,z)\le G(x-z),
\tag{1.3}
\]
其中 \(G\) 始终是固定完整临界自由态二点函数。后面的粗尺度估计使用 (1.3)，但保留 (1.2) 的删点图有实质意义：随着平面被揭示，这个图中的几何屏蔽可能强于完整空间估计。

## 2. 任意已钉背景上的平方和界

取与 \(T,A\) 不交的确定集合 \(S=\{z_1,\ldots,z_n\}\)，令
\[
T_i=T\cup\{z_1,\ldots,z_i\},\quad
M_i=\mathbb E[X\mid\mathcal F_{T_i}],\quad
D_i=V\setminus T_i.
\]
在给定 \(\mathcal F_{T_{i-1}}\) 后，记新自旋为正的条件概率为 \(p_i\)，两种条件均值之差为 \(d_i\)。精确地，
\[
\mathbb E[(M_i-M_{i-1})^2\mid\mathcal F_{T_{i-1}}]
=p_i(1-p_i)d_i^2
\le A_{D_{i-1}}(z_i)^2.
\tag{2.1}
\]
这里 \(p_i(1-p_i)\le1/4\) 抵消了 (1.1) 中的因子 \(2\)。没有引入随体积恶化的条件单自旋方差倒数。

Doob 增量正交，故对每个已钉构型都有
\[
\boxed{\quad
\mathbb E[(M_n-M_0)^2\mid\mathcal F_T]
\le
\sum_{i=1}^n A_{D_{i-1}}(z_i)^2.
\quad}
\tag{2.2}
\]
特别地，由 (1.3)，
\[
\boxed{\quad
\mathbb E\left|
\mathbb E[X\mid\mathcal F_{T\cup S}]
-\mathbb E[X\mid\mathcal F_T]
\right|^2
\le \sum_{z\in S}
\left(\sum_x |w_x|G(x-z)\right)^2.
\quad}
\tag{2.3}
\]
右侧中的二点函数来自原来的完整模型，而条件均值保留实际的任意已钉背景。这不是把条件协方差或已钉源的权重在不同模型间相乘。

### 2.1 指数矩与各阶误差

给定过去，\(M_i-M_{i-1}\) 的条件均值为零，取值区间长度不超过 \(2A_{D_{i-1}}(z_i)\)。对两点随机变量的 Hoeffding 引理给
\[
\mathbb E[e^{t(M_i-M_{i-1})}\mid\mathcal F_{T_{i-1}}]
\le
\exp\!\left(\frac{t^2}{2}A_{D_{i-1}}(z_i)^2\right).
\]
因此，在确定揭示顺序下，
\[
\boxed{\quad
\mathbb E[e^{t(M_n-M_0)}\mid\mathcal F_T]
\le\exp\!\left(\frac{t^2}{2}B_{T,S}\right),\qquad
B_{T,S}:=\sum_i A_{D_{i-1}}(z_i)^2.
\quad}
\tag{2.4}
\]
可独立核验所用初等引理：若随机变量取值于长度为 \(\ell\) 的区间，则其对数矩母函数的二阶导数是在指数倾斜后的方差，至多 \(\ell^2/4\)；在零点的一阶导数为零时积分两次得到 \(t^2\ell^2/8\)。此处 \(\ell\le2A\)。

从 (2.4) 得到，对每个固定 \(p\ge1\)，
\[
\mathbb E[|M_n-M_0|^p\mid\mathcal F_T]
\le C_p B_{T,S}^{p/2}.
\tag{2.5}
\]
这不使用有符号变量的 GHS 方差代入；\(M_i\) 是非线性条件均值，(2.4) 来自实际揭示鞅。

### 2.2 自适应查询

允许下一查询位置由此前查询位置和值决定，并可使用与 Ising 构型独立的辅助随机性；不得使用未揭示的自旋。给定查询历史，条件 law 仍只是已经钉住的自旋所定义的 Gibbs law，因为查询决策本身没有提供额外隐藏信息。于是 (2.1) 逐步成立。

若最多查询 \(n\) 个位置，且所有可查询位置满足
\(\sum_x|w_x|G(x-z)\le A_*\)，则整个查询记录产生的条件均值增量仍满足
\[
\mathbb E|M_{\rm final}-M_{\rm initial}|^2\le nA_*^2,
\qquad
\mathbb E e^{t(M_{\rm final}-M_{\rm initial})}
\le e^{t^2nA_*^2/2}.
\tag{2.6}
\]
不足 \(n\) 步时添加零增量即可。不能让查询位置预先依赖于没有计入记录的信息。

## 3. 无固定幂假设的实际临界 \(n/R\) 界

本节回到三维最近邻零场临界自由态。令
\[
Q_R=[-R,R]^3\cap\mathbb Z^3,\qquad
\chi_R=\sum_{x\in Q_R}G(x),\qquad
\Gamma_R^2=\sum_{x,y\in Q_R}G(x-y).
\tag{3.1}
\]
\(\Gamma_R\) 是实际块磁化的标准差，未设成某个尚未证明的幂。取正半空间中平移后的块
\[
A_R=3R e_1+Q_R,\qquad
X_{R,N}=\Gamma_R^{-1}\sum_{x\in A_R}\sigma_x,
\tag{3.2}
\]
并要求自由外盒 \(\Lambda_N\) 包含该块。块与分隔平面 \(x_1=0\) 的距离为 \(2R\)，所以缩放后有固定正间距。

MMS 的坐标中键反射说明 \(G\) 关于每个坐标为偶函数，并在该坐标的非负半轴非增。固定长度的中心区间求和最大，逐坐标应用即得
\[
\sum_{x\in A_R}G(x-z)\le\chi_R
\quad\text{对每个 }z\in\mathbb Z^3.
\tag{3.3}
\]
这一完整空间的滑动盒论证也已在 [deletion-response.md](deletion-response.md), §7 证明；这里只对完整 \(G\) 使用 MMS，不对删点图声称反射对称。

重叠计数则给
\[
\Gamma_R^2
=\sum_{u\in Q_{2R}}
\prod_{j=1}^3(2R+1-|u_j|)\,G(u)
\ge(R+1)^3\chi_R.
\tag{3.4}
\]
三维临界 IR–MMS 点态上界 \(G(u)\le C(1+|u|_\infty)^{-1}\) 产生
\(\chi_R\le C(R+1)^2\)。所以每一步揭示系数均满足
\[
\left(\Gamma_R^{-1}\sum_{x\in A_R}
G(x-z)\right)^2
\le\frac{\chi_R^2}{\Gamma_R^2}
\le\frac{\chi_R}{(R+1)^3}
\le\frac C{R+1}.
\tag{3.5}
\]

**实际尺度命题。** 令
\(B_N=\{(0,z)\in\Lambda_N\}\)。对任意不交的
\(T,S\subset B_N\)，在同一个实际有限自由盒 law 中有
\[
\boxed{\quad
\mathbb E\left|
\mathbb E[X_{R,N}\mid\mathcal F_{T\cup S}]
-\mathbb E[X_{R,N}\mid\mathcal F_T]
\right|^2
\le
|S|\frac{\chi_R^2}{\Gamma_R^2}
\le C\frac{|S|}{R+1}.
\quad}
\tag{3.6}
\]
所有常数独立于 \(N,T,S\) 及被钉住的取值。指数矩和固定 \(p\) 阶误差分别有代理
\(|S|\chi_R^2/\Gamma_R^2\) 与
\(C_p(|S|/(R+1))^{p/2}\)。相同结论适用于最多 \(n\) 步的自适应平面自旋查询。

因为 \(\mathbb E X_{R,N}=0\) 且
\(\mathbb E X_{R,N}^2\le1\)，取 \(T=\varnothing\) 可进一步写为
\[
\operatorname{Var}\!\left(
\mathbb E[X_{R,N}\mid\mathcal F_S]\right)
\le\min\{1,C|S|/(R+1)\}.
\tag{3.7}
\]
取 \(T=B_N\setminus S\)，(3.6) 给从完整微观平面信息中删去 \(S\) 后的预测损失。因此**确定集合中 \(o(R)\) 个平面自旋的信息删除，或只依赖已查询历史的 \(o(R)\) 步自适应揭示，都不能造成非消失的均方预测变化**。这里“删除”是删除条件信息，没有改变 Hamiltonian 的耦合。若删除位置由未计入的完整自旋信息选择，随机位置本身可能携带信息，不能仅凭删除个数调用本式。

这些结论不需要先有体场或平面迹极限。固定 \(R\) 后对外盒取 \(\limsup_{N\to\infty}\)，估计原样保留；对于随 \(N\) 改变的条件集合，本稿不额外声称条件均值 law 的外盒极限存在。若 \(S,T\) 固定有限，则条件均值只涉及有限个条件概率与矩，其有限能量分母为正，外盒极限可直接取。

### 3.1 平滑包与条件幂改进

对固定紧支撑 \(f\)，支撑离平面为正，定义
\[
X_{R,N}(f)=\Gamma_R^{-1}
\sum_{x\in\Lambda_N}\sigma_x f(x/R).
\]
将 \(\operatorname{supp}f\) 放入有限个半径 \(1\) 的平移盒，逐盒使用 (3.3)，可得 (3.6)–(3.7) 的相同阶数，常数依赖 \(f\)；(3.7) 中的方差上界 \(1\) 相应替换为 \(C_f\)。这对 [variance-auxiliary.md](variance-auxiliary.md) 的实际方差规范族适用。

若另外已有某个 \(0<\alpha<3\) 的全尺度上界
\[
G(x)\le C_\alpha(1+|x|_\infty)^{-\alpha},
\tag{3.8}
\]
则 \(\chi_R\le C_\alpha(R+1)^{3-\alpha}\)，所以
\[
\boxed{\quad
\mathbb E\left|
\mathbb E[X_{R,N}\mid\mathcal F_{T\cup S}]
-\mathbb E[X_{R,N}\mid\mathcal F_T]
\right|^2
\le C_\alpha |S|(R+1)^{-\alpha}.
\quad}
\tag{3.9}
\]
式 (3.9) 仍使用实际 \(\Gamma_R\)。它没有反过来识别 \(\Gamma_R\) 的精确幂或证明 (3.8)。

### 3.2 实际记录尺度上的严格预测残差

本节由根研究进程补出，并交独立进展复核分支重算。它将 (3.7) 接到一个无须 (P)、Riesz 核或预先已有场 law 的严格残差。另一 unit 的 [block-correlation.md](https://github.com/TheorySwampland/ising-model/blob/d61b33ea525c15c8392e678a069a67374d2029d7/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/block-correlation.md) 已有通过 ADC 共正则环带取得类似正块相关的路线，blob 为 `a59906e3f56502663c2157c22400f0e842b567c3`。下面不用其较长正则尺度链，直接给一个足够的记录点证明；不主张一般记录尺度技巧的文献首创性。

记 \(g(r)=G(re_1)\)，\(r\in\mathbb Z_{\ge0}\)。固定任意 \(q\in(2,3)\)，例如 \(q=5/2\)。实际临界 Simon 下界（来源 L19，式 (1.7)）给
\[
g(r)\ge c(r+1)^{-2}.
\]
所以 \((r+1)^qg(r)\) 无界。可取严格增加且趋于无穷的记录位置 \(n_j\)，满足
\[
(n_j+1)^qg(n_j)
=\max_{0\le r\le n_j}(r+1)^qg(r).
\tag{3.10}
\]
舍去有限初项后令 \(R_j=\lfloor n_j/16\rfloor\ge1\)。只需无界 \(R_j\)，必要时移去重复值。记录性质保留包括 \(r=0\) 的整个短程和：
\[
g(r)\le g(n_j)\left(\frac{n_j+1}{r+1}\right)^q,
\qquad 0\le r\le n_j.
\tag{3.11}
\]
MMS 给 \(G(u)\le g(|u|_\infty)\)，半径 \(r\) 的立方壳有至多 \(C(r+1)^2\) 个格点。由于 \(q<3\)，
\[
\begin{aligned}
\chi_{2R_j}
&\le Cg(n_j)(n_j+1)^q
\sum_{r=0}^{2R_j}(r+1)^{2-q}\\
&\le C_qg(n_j)(n_j+1)^q(R_j+1)^{3-q}
\le C_q(R_j+1)^3g(n_j).
\end{aligned}
\tag{3.12}
\]
最后一步只用 \((n_j+1)/(R_j+1)\le16\)。块方差因而满足
\[
\Gamma_{R_j}^2\le |Q_{R_j}|\chi_{2R_j}
\le C_q(R_j+1)^6g(n_j).
\tag{3.13}
\]

取镜像块 \(A_R^\pm=\pm3Re_1+Q_R\)。任何跨块位移均有
\(|x-y|_1\le12R\le n_j\)。MMS 的另一方向以及轴向单调性给
\[
G(x-y)\ge g(|x-y|_1)\ge g(n_j),
\quad x\in A_{R_j}^+,\ y\in A_{R_j}^-.
\]
从而存在只依赖所用固定常数与 \(q\) 的 \(c_q>0\)，使这些实际尺度上
\[
\boxed{\quad
\rho_{R_j}:=
\frac{\sum_{x\in A_{R_j}^+}\sum_{y\in A_{R_j}^-}G(x-y)}
{\Gamma_{R_j}^2}\ge c_q.
\quad}
\tag{3.14}
\]
普通 Cauchy–Schwarz 另给 \(\rho_{R_j}\le1\)。这里没有证明该有界标量沿全部记录位置收敛，也没有证明每个充分大尺度都满足同一正下界。

还可保留一个纯几何常数。立方壳计数至多 \(26(r+1)^2\)，且
\(\sum_{r=0}^{2R}(r+1)^{2-q}\le(2R+1)^{3-q}/(3-q)\)。直接比较分子与 \(|Q_R|\chi_{2R}\) 给
\[
\rho_{R_j}\ge\frac{3-q}{26}
\left(\frac{2R_j+1}{n_j+1}\right)^q
\ge\frac{3-q}{26\,16^q}.
\]
例如 \(q=5/2\) 可取 \(c_q=1/53248\)。常数来自记录尺度与壳计数，不是临界参数的数值估计。

在关于平面对称的有限自由外盒中，令
\(M_{R,N}=\mathbb E[X_{R,N}^+\mid\sigma_{B_N}]\)。给定平面的 DLR 因子化及反射对称给
\[
\mathbb E M_{R,N}^2=\mathbb E[X_{R,N}^+X_{R,N}^-].
\]
设 \(H_{j,N}\) 是从空查询记录开始、至多查询 \(k_j\) 个平面自旋的合规自适应记录，可含独立随机种子 \(U\)。由
\(H_{j,N}\subseteq\sigma(\sigma_{B_N},U)\) 及
\(\mathbb E[X_{R_j,N}^+\mid\sigma_{B_N},U]=M_{R_j,N}\)，投影正交准确给
\[
\mathbb E\left|M_{R_j,N}
-\mathbb E[X_{R_j,N}^+\mid H_{j,N}]\right|^2
=\mathbb E M_{R_j,N}^2
-\mathbb E\left|\mathbb E[X_{R_j,N}^+\mid H_{j,N}]\right|^2.
\]
后一项由 (3.7) 的自适应版本至多为 \(Ck_j/R_j\)。先固定 \(j\) 令外盒趋于无穷，反射二点矩收敛；不需要查询记录本身有外盒 law 极限。因此若 \(k_j=o(R_j)\)，
\[
\boxed{\quad
\liminf_{j\to\infty}\liminf_{N\to\infty}
\mathbb E\left|M_{R_j,N}
-\mathbb E[X_{R_j,N}^+\mid H_{j,N}]\right|^2
\ge c_q>0.
\quad}
\tag{3.15}
\]
这是实际模型上的信息预算限制，未假定任何连续候选。固定平滑平面磁化汇总 \(O(R_j^2)\) 个自旋，所以 (3.15) 不能排除 (BP) 所要求的固定宏观非线性预测器。

## 4. 完整平面条件均值的半空间影响

设 \(X=\sum_{x\in H_N^+}w_x\sigma_x\)，\(w_x\ge0\)，
\[
H_N^+=\Lambda_N\cap\{x_1\ge1\},\qquad
M_N(\tau)=\mathbb E[X\mid \sigma_{B_N}=\tau].
\]
有限盒 DLR 给 \(M_N(\tau)\) 为正半盒 Ising 磁化；边界 \(\tau_z\) 只通过一条法向边，在 \(z^\uparrow=(1,z)\) 产生外场 \(\beta_c\tau_z\)。平面内的能量在条件化后是常数。

只改变一位 \(\tau_z\) 时，对 \(H_N^+\) 使用 DSS Theorem 1.1，选 \(h=\beta_c\mathbf1_{\{z^\uparrow\}}\)，得到
\[
\boxed{\quad
0\le M_N(\tau^{z,+})-M_N(\tau^{z,-})
\le2\tanh(\beta_c)
\sum_x w_x G_{H_N^+}^0(x,z^\uparrow).
\quad}
\tag{4.1}
\]
常数 \(\tanh\beta_c\) 来自一个精确单外场公式：
\[
\langle\sigma_x\rangle_{H_N^+,\,h\mathbf1_y}
=\frac{\langle\sigma_x(1+\sigma_y\tanh h)\rangle_0}
{\langle1+\sigma_y\tanh h\rangle_0}
=\tanh h\,G_{H_N^+}^0(x,y).
\tag{4.2}
\]
本稿没有用粗的 \(2\beta_c\) 积分因子代替这一公式。

对一般的确定边界集合 \(D\subset B_N\)，固定其外部边界值，先用单调性把 \(D\) 上所有构型夹在全正与全负之间，再用 DSS 消去背景，得
\[
\boxed{\quad
\operatorname{osc}_{D}M_N
\le
2\sum_x w_x
\langle\sigma_x\rangle_{H_N^+,\,\beta_c\mathbf1_{D^\uparrow}}.
\quad}
\tag{4.3}
\]
这保留了整个表面场的非加性。逐点翻转可进一步给
\[
\operatorname{osc}_{D}M_N
\le
2\tanh(\beta_c)\sum_{z\in D}\sum_xw_x
G_{H_N^+}^0(x,z^\uparrow),
\tag{4.4}
\]
但当 \(D\) 很大时，(4.4) 可能损失 (4.3) 的饱和或几何信息。

式 (4.1) 与第 2 节没有混用不同条件量：第 2 节的第一步揭示是在几乎未钉的完整图上；(4.1) 的自旋翻转是已经给定完整其余平面后的条件均值。此时余图只通过待钉顶点连接两半盒，零场中其到正半盒的相关恰缩为 \(\tanh\beta_c\) 乘正半盒自由相关。以后若取得半空间边界到体的额外衰减，它应进入这里或 (2.2) 的删点图，不能从完整空间点态上界中凭空增加一个法向导数。

## 5. 固定幂规范下的尺度损失与远端估计

现在另外采用 [plane-trace.md](plane-trace.md) 的前提
\[
G(x)\le C_G(1+|x|_\infty)^{-2\Delta},
\qquad \tfrac12<\Delta<1.
\tag{P}
\]
取固定 \(f_+\in C_c^\infty(\mathbb R^3)\)，\(f_+\ge0\)、\(f_+\ne0\)，其支撑位于 \(x_1\ge d>0\)，并令
\[
X_{a,N}=c a^{3-\Delta}
\sum_{x\in\Lambda_N}\sigma_x f_+(ax).
\]
对平面格点 \(z\in\mathbb Z^2\)，(P) 和正间隔给
\[
A_a(z):=
c a^{3-\Delta}\sum_x f_+(ax)
G(x-(0,z))
\le C_f a^\Delta(1+|az|_\infty)^{-2\Delta}
\tag{5.1}
\]
（\(a\) 充分小；有限多余格距可吸收进常数）。证明只需把支撑上的和与其 \(O(a^{-3})\) 个单元数比较；正间隔排除体场点到平面点的对角奇异性，远切向距离产生所写尾因子。

所以第 2 节给实际固定幂条件均值的稀疏信息估计
\[
\boxed{\quad
\mathbb E\left|
\mathbb E[X_{a,N}\mid\mathcal F_{T\cup S}]
-\mathbb E[X_{a,N}\mid\mathcal F_T]
\right|^2
\le C_f a^{2\Delta}
\sum_{z\in S}(1+|az|_\infty)^{-4\Delta}.
\quad}
\tag{5.2}
\]
在任意位置，右侧至多 \(C_f a^{2\Delta}|S|\)。于是揭示或删去
\(o(a^{-2\Delta})\) 个微观平面自旋的影响在每个固定 \(L^p\) 中消失。自适应查询满足同一个计数阈值。

### 5.1 完整平面求和不产生消失误差

因为 \(4\Delta>2\)，二维格点平方和可积，故
\[
\sum_{z\in\mathbb Z^2}A_a(z)^2
\le C_f a^{2\Delta-2}.
\tag{5.3}
\]
但是 \(2\Delta-2<0\)。因此这个平方和的上界在 \(a\to0\) 时恶化，不能据此把全部微观信息的条件均值压到某个固定宏观预测器。

这不意味着真实误差发散：投影收缩性与 (P) 已给其共同 \(O(1)\) 上界。问题是 (5.3) 没有使误差趋零，也没有将其降到 [boundary-prediction.md](boundary-prediction.md) 的严格阈值 \(\mathfrak d_{\Delta,r,g}\) 以下。

### 5.2 可证明的远端截断，以及极限次序

令 \(L\) 大于 \(f_+\) 切向支撑的两倍，
\[
B_N(L)=\{(0,z)\in B_N:|az|_\infty\le L\},
\]
\[
M_{a,N}=\mathbb E[X_{a,N}\mid\mathcal F_{B_N}],
\quad
M_{a,N}^{(L)}
=\mathbb E[X_{a,N}\mid\mathcal F_{B_N(L)}].
\]
在第 2 节先钉住 \(B_N(L)\)，再揭示剩余平面，可得
\[
\boxed{\quad
\mathbb E|M_{a,N}-M_{a,N}^{(L)}|^2
\le C_f a^{2\Delta-2}L^{2-4\Delta}.
\quad}
\tag{5.4}
\]
此界独立于外盒大小。在固定 \(a,L\) 后，\(B_N(L)\) 最终为固定有限集。有限盒反射 DLR 恒等式给
\(\mathbb E M_{a,N}^2=\mathbb E[X_{a,N}X^-_{a,N}]\)，而投影给交叉项为 \(\mathbb E(M_{a,N}^{(L)})^2\)。两项各有外盒极限，因此本处 (5.4) 的左侧可先严格取 \(N\to\infty\)。

若允许 \(L=L(a)=a^{-q}\)，则 (5.4) 趋零所需的充分条件是
\[
q>\frac{1-\Delta}{2\Delta-1}.
\tag{5.5}
\]
这确实提供一种越来越大的真实边界窗口逼近。但该窗口在物理坐标中也趋于无穷；先固定 \(L\) 再令 \(a\to0\) 时，(5.4) 不给有用的趋零结论。更重要的是，即使窗口固定，它仍包含随格距增长的全部微观比特，并没有给固定连续或多项式解码器。

不能把 (5.5) 当作 (BA) 的宏观 cylinder 逼近。它记录的是现有完整空间二点上界在“外盒、格距、边界窗口”三个极限之间付出的精确代价。

## 6. 首个单比特的尺度不能凭二点信息再改善

以下只研究一个额外条件结论。设沿实际子序列 \(a_j\downarrow0\)，固定幂体场已有原题要求的单位 Riesz 二点核。由 [two-point-upgrade.md](two-point-upgrade.md) 的分离区域二点升级，
\[
c^2a_j^{-2\Delta}G(u_j)
\longrightarrow |v|^{-2\Delta}
\quad\text{当 }a_j u_j\to v\ne0,
\tag{6.1}
\]
并且在固定离原点紧集上一致。

取平面点 \(z_j\) 满足 \(a_jz_j\to z_0\in\mathbb R^2\)。零场下，一个微观自旋的均值为零、平方为 \(1\)，所以
\[
\mathbb E[X_{a_j}\mid\sigma_{(0,z_j)}]
=\mathbb E[X_{a_j}\sigma_{(0,z_j)}]\,\sigma_{(0,z_j)}.
\tag{6.2}
\]
由正间隔、(6.1) 和 Riemann 求和，
\[
a_j^{-\Delta}\mathbb E[X_{a_j}\sigma_{(0,z_j)}]
\longrightarrow
c^{-1}\int_{\mathbb R^3}
\frac{f_+(x)}{|x-(0,z_0)|^{2\Delta}}\,dx.
\]
因此
\[
\boxed{\quad
a_j^{-2\Delta}
\operatorname{Var}\!\left(
\mathbb E[X_{a_j}\mid\sigma_{(0,z_j)}]\right)
\longrightarrow
c^{-2}
\left(\int
\frac{f_+(x)}{|x-(0,z_0)|^{2\Delta}}\,dx\right)^2>0.
\quad}
\tag{6.3}
\]
这里只用零场翻转与实际二点渐近，不假设候选高斯。它说明 (5.2) 的首步每比特幂 \(a^{2\Delta}\) 已经正确；不存在在所有揭示阶段统一以 \(o(a^{2\Delta})\) 代替每步平方上界的二点推理。

它没有证明 \(n\) 位信息的总增益是 \(n a^{2\Delta}\)，也没有给出已经条件化完整其余平面后 (4.1) 的半空间影响下界。后续步骤的额外衰减恰可能来自越来越多已钉点造成的屏蔽。此处把首个查询与完整边界坐标翻转区分开，避免错误排除这一可能性。

### 6.1 查询计数只需要同子序列的环带控制

第 6 节的查询预算结论无需另行补入全尺度 (P)。对任意平面 \(z\) 与 \(a_jx\in\operatorname{supp}f_+\)，有
\(|x-(0,z)|_\infty\ge d/a_j\)。MMS 比较与轴向单调性给
\[
G(x-(0,z))
\le G\!\left(\left\lfloor d/a_j\right\rfloor e_1\right).
\]
同子序列的 (6.1) 在这一固定物理轴点提供
\(G(\lfloor d/a_j\rfloor e_1)\le C a_j^{2\Delta}\)，所以
\[
\sup_{z\in\mathbb Z^2}
c a_j^{3-\Delta}\sum_xf_+(a_jx)G(x-(0,z))
\le C_f a_j^\Delta.
\tag{6.3a}
\]
将 (6.3a) 直接代入第 2 节的有限图鞅界，即得到
\(C_f a_j^{2\Delta}n_j\) 的查询计数估计。这里没有获得第 5 节的任意远切向点幂尾，也没有把稀疏序列上的环带控制升级成全格距的 (P)。

在同一 Riesz 二点前提下，镜像包满足
\[
\lim_j\lim_N\mathbb E M_{a_j,N}^2
=\mathbb E[X^+X^-]>0.
\]
结合 (6.3a) 与 (2.6)，任何至多 \(n_j=o(a_j^{-2\Delta})\) 次微观自旋查询产生的记录 \(H_j\)，均有
\(\mathbb E|\mathbb E[X_{a_j,N}\mid H_j]|^2\to0\)。若查询使用独立辅助随机种子 \(U\)，则严格地
\(H_j\subset\sigma(\mathcal F_{B_N},U)\)，而不是必然属于平面自旋自身的 \(\sigma\)-代数。独立性给
\(\mathbb E[X_{a_j,N}\mid\mathcal F_{B_N},U]=M_{a_j,N}\)，因此仍有
\(\mathbb E[M_{a_j,N}\mid H_j]=\mathbb E[X_{a_j,N}\mid H_j]\)。投影正交给
\[
\lim_j\liminf_{N\to\infty}
\mathbb E\left|
M_{a_j,N}-\mathbb E[X_{a_j,N}\mid H_j]
\right|^2
=\lim_j\limsup_{N\to\infty}
\mathbb E\left|
M_{a_j,N}-\mathbb E[X_{a_j,N}\mid H_j]
\right|^2
=\mathbb E[X^+X^-]>0.
\tag{6.4}
\]
查询方案可随外盒改变，所以此处明确使用上下极限；夹逼来自反射矩的外盒极限和独立于 \(N\) 的 \(C_f a_j^{2\Delta}n_j\) 上界。这是一项实际信息预算限制，而不是宏观 smear 的限制：一个固定平滑平面磁化依然汇总了 \(O(a^{-2})\) 个自旋。

## 7. 对边界预测判据的影响与失败记录

| 方向 | 本稿已证明的内容 | 尚未补上的量 |
|---|---|---|
| 任意已钉背景上的逐点影响 | DSS 给 (1.1)，比较核属于删去已钉点后的自由图 | 这些删点图在宏观正间隔下的额外衰减 |
| 少量边界信息的增加或删除 | 实际方差规范有 \(C n/R\) 及各 \(L^p\) 稳定性；(P) 给相应幂改进 | \(O(R^2)\) 位到固定宏观 cylinder 的压缩 |
| 完整平面坐标翻转 | 精确 \(\tanh\beta_c\) 半空间因子 (4.1) 与整块表面场界 (4.3) | 半空间表面到体的可用尺度估计 |
| 直接相加完整空间影响平方 | 得 \(C a^{2\Delta-2}\)，再用投影只能截成 \(O(1)\) | 低于严格 Gaussian 残差的误差 |
| 固定物理边界窗口 | (5.4) 在先定 \(a\) 后增大窗口时有效 | 不能交换为先定窗口后令格距趋零 |
| 首个单比特的更快衰减 | 目标 Riesz 二点前提下 (6.3) 排除统一的更快每步幂 | 仍允许后续已钉几何产生衰减 |
| 用 DSS 条件于粗块总磁化 | 未得到合法比较 | 固定总磁化约束通常不再是原来的铁磁 pair Hamiltonian 加外场 |

最后一行是一个具体的适用范围问题：钉住若干自旋确实只产生局部外场，正是第 1 节的输入；条件于某个平滑磁化值、量化值或固定多项式值，会引入整体约束。没有额外证明时，不能把这种条件 law 当作同一图上的任意外场 Ising law，再套用 DSS。反过来，仅给出微观条件均值对平面自旋的可测性、单调性或少量自旋稳定性，也不能满足 (BP)/(BA) 的固定解码器量词。

本稿的具体后续方向是保留 (2.2) 的已钉图，或者保留 (4.3) 的非加性表面场，再利用真实半空间几何取得比完整二点替换更强的控制。若选择三次宏观预测修正，仍必须获得 [boundary-prediction.md](boundary-prediction.md), (BC) 中真实混合四阶量的非零定量收益；本稿没有由单调性推出它的符号或下界。

## 8. 来源与复核边界

1. **DSS.** J. Ding、J. Song、R. Sun，*A New Correlation Inequality for Ising Models with External Fields*，[arXiv:2107.09243v3](https://arxiv.org/html/2107.09243v3)，版本页日期 2022-03-28。已直接核读 Theorem 1.1、式 (1.3)、Corollary 1.3 及边界点移除说明。本稿使用前者的任意混号背景与单点/集合场比较。Corollary 1.6、1.8 的指数混合推论要求严格高温，本稿没有把其指数结论移到 \(\beta_c\)。网页的自动生成日期不当作文稿版本日期。
2. **ADC.** M. Aizenman、H. Duminil-Copin，*Marginal triviality of the scaling limits of critical 4D Ising and \(\varphi^4_4\) models*，[arXiv:1912.07973v4](https://arxiv.org/html/1912.07973v4)，已核读 §5.1、(5.2) 的坐标中键反射。此处使用维数无关的 MMS 结构，没有移用四维 Gaussian 结论。
3. **DCP.** H. Duminil-Copin、R. Panis，*New lower bounds for the (near) critical Ising and \(\varphi^4\) models’ two-point functions*，[arXiv:2404.05700v2](https://arxiv.org/html/2404.05700v2)，版本日期 2025-01-10，已核读 (1.6) 的 \(\beta\le\beta_c\)、\(d\ge3\) 范围。第 3 节只需要其总结的经典 IR–MMS 上界，不需要未知临界幂或四点结论。

检索中出现的高维半空间尖锐结果属于高维 percolation 或 weakly self-avoiding walk，未作为三维临界 Ising 的输入。本文所需的实际三维自由半空间强化没有在本轮来源核验中取得；这不是宣称该问题文献中没有其他结果。

证明中需独立检查的环节是：已钉顶点必须先从比较图移除；单点跳差的 \(2\) 与条件方差的 \(1/4\) 抵消；自适应查询不得暗含未计入的信息；\(\Gamma_R\) 始终由无限临界块方差固定；外盒和远端窗口次序；以及 (6.3) 只能限定首个查询，不能当成半空间坐标影响下界。公式均为解析推导，未用数值拟合替代临界估计。
