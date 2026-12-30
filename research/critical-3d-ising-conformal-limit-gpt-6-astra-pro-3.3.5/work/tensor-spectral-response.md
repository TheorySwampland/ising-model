# 张量谱滤波、实际源与接触减除的接口

2026-10-07，Batch10。本文是独立推导稿；固定远端
[713d2ff2239603eeda2f7e7d6db992c04ad1352b](https://github.com/TheorySwampland/ising-model/commit/713d2ff2239603eeda2f7e7d6db992c04ad1352b)。
完整来源与读取范围见 [来源记录](../input/source-pins-batch10-tensor.json)。TS1–TS27 已通过 root 的[独立复核](review-tensor-spectral-response.md)，其中新证明、既有输入和同行结果的使用范围分别列出。

本次得到两个可直接使用的实际/代数结论：有限正向滤波若消去全部小动量的 Hessian 极化，必同时消去原源的零频迹零分量；自然逆二阶 OS 原函数的有限键截断虽在 OS 中收敛，其普通方差却按截断长度三次增长。它们说明一种具体投影方案的代价，均不否定一般有增长支撑的有限键近似。实际紧支撑三维源的已证反射平方范数仍为 O(N)；最新同行的 o(N) 对数截断扩大了物理源，本稿保留这个区别。

## 1. 实际输入及归属

在临界零场最近邻自由态中记
\[
 B_i(x)=\sigma_x\sigma_{x+e_i},\quad
 K_i(x)=\tfrac12[B_i(x)+B_i(x-e_i)],\quad
 P=I-\tfrac13\mathbf1\mathbf1^{\mathsf T},\quad Q=PK.                 \tag{TS1}
\]
其均值为零。HQ 表示已证明的普通协方差估计
\[
 |\operatorname{Cov}(Q(h),Q(g))-\kappa\langle Ph,Pg\rangle_{\ell^2}|
 \le C\mathcal D(Ph)^{1/2}\mathcal D(Pg)^{1/2},
 \qquad\kappa>0.                                                  \tag{TS2}
\]
本 unit 的 [symmetric-contact](symmetric-contact.md) 独立重建了该事实；
晚到的 -2 完整主稿有独立出处，比较见
[review-symmetric-source](review-symmetric-source.md)。
本文不把 HQ 当作 Gaussian 全场分解。

使用本 unit [Dirichlet 转移](dirichlet-fusion-transfer.md) 的实际结论
\[
 |\nabla^m_x\nabla^\ell_y\operatorname{Cov}(Q_i(x),Q_j(y))|
 \le C_{m,\ell}(1+|x-y|)^{-5-m-\ell}.                              \tag{TS3}
\]
每个差分阶固定后才选大距离阈值；没有共同解析半径。所有原生 RP 和正转移均在各自实际反射空间中使用。

同行 3.3.3 的 ES、GR 已完成下列分析：实际偶子空间的逆二阶向量；
第五幂谱质量与所缺第六幂质量的区别；带物理系数预算的充分条件；
实际三通道 Gram/Schur 余量的必要窗口；切向交换的精确正负子空间。
本文不重复宣称这些为新结果。其 ES 中有限 Ising 反例只否定系数一的方向 Wick 比较；本文不把它升级为任何常数的比较都不可能。

3.3.3 的 AJ 主稿及 review 已全文读取并重建其主要公式。其 GFF Hessian 起点归属 3.3.4；AJ 给出修正的独立边 Gaussian 接触实现、矩阵余项及迁移纤维。它是输入性质的反例，不是实际 Ising 偶复合场。

## 2. 精确复合恒等式不等于谱 Hessian

取 \(\Delta_i\sigma_x=\sigma_{x+e_i}+\sigma_{x-e_i}-2\sigma_x\)。
由于 \(\sigma_x^2=1\)，逐配置有
\[
 K_i(x)=1+\tfrac12\sigma_x\Delta_i\sigma_x,\qquad
 Q_i(x)=\tfrac12\sigma_x(\Delta_i-\tfrac13\Delta)\sigma_x.           \tag{TS4}
\]
离散乘积公式给
\[
 0=\Delta_i(\sigma^2)_x
 =2\sigma_x\Delta_i\sigma_x+
   (\sigma_{x+e_i}-\sigma_x)^2+(\sigma_{x-e_i}-\sigma_x)^2.          \tag{TS5}
\]
故 Q 也确实是梯度平方的迹零组合。此式保留了乘法因子 \(\sigma_x\)；
它不允许以线性 Hessian 向量 \(P\Delta\sigma\) 代替 Q，也不允许将谱函数穿过该乘法。

特别地，Q 是全局翻转的偶可观测量，磁化是奇可观测量；
其 OS 循环子空间正交。这个正交排除奇磁性通道，但不能排除偶的低能标量后裔。
相同自旋二点函数的 Gaussian Wick 双线性复合也不是 TS4 的恒等替身：
其乘积与接触重整化需要另证。下节的 Hessian 过滤是检验一种谱方案，未先认定实际 Q 的低能部分就是 Hessian。

## 3. 有限滤波消除 Hessian 与保留源的不相容

固定法向 \(e_0\)，切向 \(e_1,e_2\)，记
\[
 w_i(p)=2(1-\cos p_i),\quad \Lambda=w_1+w_2,\quad
 \cosh E(p)=1+\Lambda/2,\quad \lambda(p)=e^{-E(p)}.
\]
于是 \((1-\lambda)^2=\lambda\Lambda\)。AJ 的远距离正纤维是秩一方向
\[
 d(p)=(-\Lambda,w_1,w_2)\in\mathbf1^\perp.                         \tag{TS6}
\]
具体地其大于等于一阶 Fourier 系数为
\(d(p)d(p)^{\mathsf T}e^{-nE}/(2\sinh E)\)。
这正是需要消去的 on-shell Hessian 极化；不能用实三维动量的
\(P(w_0,w_1,w_2)\) 直接代替这个法向延拓。

**命题 TS-A。** 设有限正向/切向矩阵滤波
\[
 H(\lambda,p)=\sum_{n\ge0,z\in\mathbb Z^2}A_{n,z}\lambda^n e^{ip\cdot z},
 \qquad A_{n,z}:\mathbf1^\perp\longrightarrow\mathbf1^\perp.        \tag{TS7}
\]
若所有充分小的非零 p 满足
\(H(\lambda(p),p)d(p)=0\)，则
\[
                         H(1,0)P=0.                             \tag{TS8}
\]
因此不可能同时满足恒等零频传递 \(H(1,0)=P\)。

证明：沿 \(p=(t,0)\)，\(d=w_1(e_1-e_0)\) 且 \(w_1>0\)。
除去 \(w_1\)，令 \(t\to0\)，有限多项式的连续性给
\(H(1,0)(e_1-e_0)=0\)。沿 \(p=(0,t)\) 同理。
两向量张成迹零平面，故 TS8。若作用在源系数而非场分量上，使用转置/伴随滤波，结论相同。对单一行滤波 h，条件 \(h(\lambda(p),p)^*d(p)=0\) 则给 \(Ph(1,0)=0\)。证毕。

这个结论只需要坐标轴趋近的两条极化，不需要分类所有二阶角向余量，
不使用连续旋转或不可约 SO(3) 假设。

**命题 TS-B：增长代价。** 允许滤波随 N 变，但仍有限，且
\(H_N(1,0)=P\)。设对 \(p_N=(c/N,0)\)，其中 c>0 固定，
\[
 \|H_N(\lambda(p_N),p_N)(e_1-e_0)\|
 \le\varepsilon\|e_1-e_0\|,\qquad\varepsilon<1.                   \tag{TS9}
\]
定义物理一阶系数矩
\[
 M_1(H_N)=\sum_{n,z}(n+|z|)\|A^{(N)}_{n,z}\|.
\]
则对大 N，
\[
 M_1(H_N)\ge c_{\varepsilon,c}N.                                 \tag{TS10}
\]
事实上 \(0\le\lambda\le1\) 时
\[
 \|H_N(\lambda,p)-H_N(1,0)\|
 \le\sum_{n,z}\|A^{(N)}_{n,z}\|
       [n(1-\lambda)+|z||p|].
\]
on-shell 的 \(1-\lambda\le\sqrt\Lambda\le|p|\)，右端至多
\(|p|M_1\)，左端在单位化的 \(e_1-e_0\) 上至少 \(1-\varepsilon\)。
这即 TS10。若支撑半径为 R_N、总系数算子范数和为 M_0，则
\(R_NM_0\gtrsim N\)。对保留任意固定非零迹零行向量的方案，
两个轴向量中总有一个与它的内积绝对值为固定比例，证明相同。

所以具有有界系数质量、支撑为 o(N) 的这类滤波不能兼得两项要求。
允许宏观距离正向移动、增长系数或改变零频源的方案未被排除。
特别是这不是 GR 一般有限键逼近条件的反证。

## 4. 普通 Fourier 投影会移动接触

若只在普通平稳协方差空间考虑，令 \(\omega_i=2(1-\cos k_i)\)，
\(v=P\omega\)，可定义几乎处处的 Euclidean 投影
\[
 \Pi_H(k)=P-\frac{v(k)v(k)^{\mathsf T}}{|v(k)|^2}.                 \tag{TS11}
\]
在 \(v=0\) 集任取有界值；该集不只有原点，亦含对角方向，不能忽略这一几何事实。
它确实消去 GFF Hessian 乘子 \(v v^{\mathsf T}/\sum_i\omega_i\)。

但是独立白接触 \(\kappa P\) 经过这个场滤波后成为
\[
                  \kappa\Pi_H(k),                              \tag{TS12}
\]
而非原来的局部接触。沿不同坐标轴趋近原点，
\(\Pi_H\) 分别趋于 \(P-R_i\)，
\(R_i=(3/2)(Pe_i)(Pe_i)^{\mathsf T}\)，彼此不同。
故 \(\Pi_H\) 不能几乎处处等于连续三角多项式：
在每个 \(v\ne0\) 的开区间上连续代表应相等，随即产生互异原点极限。
因此 TS12 不是有限程接触核，不能继续使用“正负支撑分离，接触严格为零”的原证明。

普通 Fourier 滤波还不保留原来的有限正半空间源支撑。
先减去 \(\kappa P\) 再投影也无补救：HQ 余量本来可以不正定，
不能据此声称存在普通随机场，或把所投影的核当作反射空间中的场。
本节不从角向不连续臆推某个点态衰减幂；只作上面已经证明的非局部判断。

## 5. 原生谱投影合法，但不自动收缩实际范数

在同一个实际原生 OS 空间中，把三分量种子放到 \(2e_0\)，
确保所有原始自旋端点在严格正半空间。记 \(\mathbf q=(q_0,q_1,q_2)\)，
正常向正转移 \(0\le T\le I\)，切向酉平移 \(U_1,U_2\)。
其共同谱矩阵测度
\[
 M_{ij}(A)=\langle q_i,\mathcal E(A)q_j\rangle,\qquad
 \tau=\operatorname{tr}M,\quad M\preceq\tau I                    \tag{TS13}
\]
在 \([0,1]\times\mathbb T^2\) 上定义，且湮灭 \(\mathbf1\)。

一个真正可用的有界谱 Hessian 候选为
\[
 r(\lambda,p)=P(-(1-\lambda)^2,\lambda w_1,\lambda w_2),\qquad
 \Pi_r=P-\frac{rr^{\mathsf T}}{|r|^2}.                            \tag{TS14}
\]
除了 \((1,0)\)，r 不为零：投影为零要求三个原分量相等，
其第一项非正、其余非负，只有三项全零可能；
\(\lambda=0\) 时第一项为 -1，故不是额外例外。
在 GFF shell 上 r=\(\lambda d\)。
原点任意赋有界值即可，实际谱原点也没有 q 质量。

每个矩阵分量是共同谱的有界 Borel 函数，作用后确实得到 OS 完成空间的向量。
有限正向 T 多项式和切向 Laurent 多项式在相应有限谱测度的 L² 中稠密；
因此可强逼近各个有界分量。该存在性不给近似阶数、正向距离、物理系数预算，
也不给原始随机变量在普通 L² 中的收敛。

更重要的是，Euclidean 投影一般不是实际 Gram 范数的收缩。
在二维例子
\[
 M=\begin{pmatrix}1&1\\1&1\end{pmatrix},\quad
 a=(1,-1)^{\mathsf T},\quad \Pi=\operatorname{diag}(1,0),
\]
有 \(a^*Ma=0\)，但 \((\Pi a)^*M(\Pi a)=1\)。
所以不能从 \(\|\Pi_r\|\le1\) 推出被滤掉的实际场范数减小；
也不能把这类按种子分量定义的操作无条件降为所有场向量上的商空间算子。

本稿实际可以证明的上界如下。TS3 和正转移给
\[
 \|T^nq_i\|^2\le C(1+n)^{-5},\qquad
 \tau\{1-\lambda\le\epsilon\}\le C\epsilon^5.                    \tag{TS15}
\]
后一式取 \(n\asymp\epsilon^{-1}\)，在所述区间上
\(\lambda^{2n}\ge c>0\)，再用谱定理；大 \(\epsilon\) 用总质量。
令固定紧支撑正间隙光滑源的谱系数向量为 \(f_N(\lambda,p)\)。
共有 O(N³) 格点，正向次数至少 \(\delta N-O(1)\)，故
\[
 |f_N(\lambda,p)|\le C N^3 e^{-cN(1-\lambda)}.                   \tag{TS16}
\]
若 H 为任意一致有界矩阵 Borel 滤波，则
\[
 \left\|\sum_i (H f_N)_i(T,U)q_i\right\|^2
 \le \|H\|_\infty^2\int|f_N|^2d\tau
 \le C_H N^6\int e^{-cN(1-\lambda)}d\tau
 \le C_H N.                                                     \tag{TS17}
\]
最后一步由 TS15 分部积分或二进壳求和，零原子为零。
H=Π_r 和 H=P−Π_r 都包括。这里无需交换纤维加权矩，
也无需把不同法向的转移组成共同谱。
TS17 保留了已有 O(N)，没有得到 O(1) 或 o(N)。

实际 Hilbert 空间中的正交回归当然收缩，但其对象是实际 Gram 密度，
不是先验 Euclidean 极化。同行 GR 的 Schur 测度恰好刻画这个差别。
当前没有证明它的低能改进或其有限源代价。若复用 GR，
须保留其“残差为零仍不保证有限源预算”的边界。

## 6. 实际逆二阶向量的普通方差发散

本节给一个不靠辅助 Gaussian 的补充。取 ES 的种子
\(q=k_1-k_2\)，中心在 \(e_0\)，定义其实际有限键截断
\[
 a_M=\sum_{n=0}^{M}(n+1)T^nq.                                   \tag{TS18}
\]
这里 T^nq 对有限柱可观测量就是向前 n 层平移，先作为真实自旋多项式。

每个法向层有四条互异切向物理边，系数为
\((n+1)/2,(n+1)/2,-(n+1)/2,-(n+1)/2\)。
不同法向层不复用边，故收集后的物理边系数满足
\[
                         \sum_e c_e^2=\sum_{n=0}^M(n+1)^2.       \tag{TS19}
\]
HQ 已证明的有限能量下界对任意有限物理边系数成立：
\(\operatorname{Var}\sum_ec_e\sigma_e\ge s^2\sum_ec_e^2\)，
\(s=\operatorname{sech}^2(6\beta_c)>0\)。
AV 的实际方向差 ℓ² 方差上界应用于各中心的迹零系数，
给反向常数上界。因此
\[
       c(M+1)^3\le\operatorname{Var}(a_M)\le C(M+1)^3.             \tag{TS20}
\]
q 的均值为零，未引入额外常数项。

另一方面 TS3 给 \(\|T^nq\|_{\rm OS}\le C(n+1)^{-5/2}\)，于是
\[
 \sum_{n\ge0}(n+1)\|T^nq\|_{\rm OS}<\infty,\quad
 a_M\longrightarrow a_N^{\rm inv}=(1-T)^{-2}q
 \quad\hbox{于 OS 完成空间},                                    \tag{TS21}
\]
且尾误差 \(O(M^{-1/2})\)。记号 \(a_N^{\rm inv}\) 中 N 表示 normal，
不是尺度；可与 ES 的 a_N 对照。

所以不能将这个完成空间向量直接认作截断 a_M 的普通 L² 极限。
若要把它用于有限实 tilt 或随机 action，必须另造有普通矩控制的实现。
本节没有证明不存在其他普通随机变量与它代表同一个 OS 向量，
也没有否定 ES/GR 的一般有限源近似。OS 零空间完全可能吞掉大量普通噪声。

## 7. 最新均匀纤维矩能给什么响应

最新 -2 HQ 主稿 (74)–(103) 已读取。其采用本 unit TS3，
对轴 j 的切向 Fourier 核 \(K_n(p)\) 得
\[
 \|K_n(p)-K_n(0)\|\le C|p|^2/n,\qquad
 \|K_n(p)\|\le C_m n^{-3}(1+n|p|)^{-m},\qquad
 \sup_p\sum_{n\ge2}n^2\|K_n(p)\|<\infty.                          \tag{TS22}
\]
前两式分别来自切向二阶矩与固定阶求和分部积分；
第三式在 \(n\sim|p|^{-1}\) 分割，用轴向加权可和性。
该切换区域贡献只被控制为 O(1)，未证趋零。

AJ 的明确纤维 \(c_n(t)=\epsilon^2e^{-nE}/(2\sinh E)\)，
\(\epsilon=2(1-\cos t)\)，\(\cosh E=1+\epsilon/2\)，给出
\[
 c_n(t)\to0\text{ 对每个固定 }n,\quad
 \sum_{n\ge2}n^2c_n(t)\to1.
\]
所以 TS22 与全正常向密度的一致收敛都不能代替加权矩一致可积。
此检验是在准确保留 AJ 的 lag 和极化之后完成，未用 review 标签作推断。

固定正法向间隙 h，定义实际有限源
\(A_N(b)=\sum_{n,z}h(n/N)^{\mathsf T}Q(ne_j+z)b(z)\)。
HQ 最新结论可写为
\[
 0\le\|A_N(b)\|_{\rm OS}^2
 \le \frac{d_N}{N}\|b\|_2^2+C_hN\mathcal D_\perp(b),
 \qquad d_N\ge0,\quad d_N\to0.                                  \tag{TS23}
\]
对宽度 L、幅度 L^{-1} 的平滑切向窗口，误差为 CN/L²；
当 L/N→∞，N 倍反射平方范数趋零。还原切向原幅度、取 L≍N 时仍仅 O(N)。

对在半径 aN 内为一、在 aNR 外为零的对数截断 \(b_{N,R}\)，
\[
 \mathcal D_\perp(b_{N,R})\le C/\log R,\quad
 \|b_{N,R}\|_2^2\le CN^2(1+R^2/\log^2R),
\]
故
\[
 \|A_N(b_{N,R})\|_{\rm OS}^2
 \le CN[d_N(1+R^2/\log^2R)+1/\log R].                             \tag{TS24}
\]
可取 R_N→∞、d_NR_N²→0 得 o(N)。中心系数保持不变，
但外加环带直到距离 NR_N，因而不是固定紧源的估计。

为了量化响应，设实际中心化二自旋 packet
\(P_N=\sum c_{uv}(\sigma_u\sigma_v-G(u-v))\)，端点在固定缩放正间隙紧集，
\[
 \nu_N=(\chi_N/N^3)\sum|c_{uv}|,\qquad\|P_N\|_{\rm OS}\le C\nu_N. \tag{TS25}
\]
这是 MMS 加 Lebowitz 的实际估计，允许实有符号系数及接近的内部端点。
任意 TS17 的有界滤波，其被移除部分只给
\[
       |\Delta\langle A_N,P_N\rangle_{\rm OS}|
       \le C\nu_N\sqrt N.                                       \tag{TS26}
\]
真正 Hilbert 正交投影也只有同一现有上界；不存在自动响应保持。

HQ 的更具体 whole-plane signed response 用一侧 DF 得
\[
 |\operatorname{Cov}(Q_i(ne_j+z),\theta P_N)|
 \le C\nu_N|z|^{-5/2}\quad (|z|\ge a_0N,\ n\asymp N).
\]
二维切向求和与 O(N) 法向个数给远尾
\(C\nu_N\sqrt N\,T^{-1/2}\)，并使全平面响应绝对可和。
对数截断与全平面响应之差至多
\(C\nu_N\sqrt N/\log R\)。
结合 TS24，\(0<d_N\ll1\) 时取 \(R=d_N^{-1/4}\)，得到
\[
 |\mathcal B_N|
 \le C\nu_N\sqrt{\frac{N}{1+\log(1/d_N)}}
 =o(\nu_N\sqrt N).                                               \tag{TS27}
\]
\(d_N=0\) 时固定 N 再令 R→∞，结论是 \(\mathcal B_N=0\)。
这些是 -2 新主稿的结果，本稿只核查用途；并非本文首创。

TS27 比 TS26 强，但对象是全平面有符号响应。
已加环带与一个原有固定紧源的差仍可为 \(O(\nu_N\sqrt N)\)；
上面衰减尾无法把最初几倍 N 的环带变成 o(1)。
即使已有固定幂 law 子列且相应 \(\nu_N=O(1)\)，
也仅给本对象的 o(√N)，不是有限非零应力响应。

## 8. 本次保留的开放入口

局部性、真正源系数、普通矩与 OS 谱的界面现在可明确区分：

1. TS-A、TS-B 排除有界质量的短程 Hessian 消除同时保持任意原宏观源；
   不排除经证明的增长支撑回归。
2. TS11 消去辅助 Hessian 却将白接触变为非局部核；
   TS14 在原生 OS 中合法却不是实际 Gram 正交投影。
3. TS20 排除自然逆二阶截断的普通 L² 收敛；
   不排除代表同一 OS 向量的其他随机实现。
4. TS22 是均匀有界矩，不能提升为一致可积；
   TS24 的 o(N) 与 TS27 的 o(ν√N) 均保留其扩展源/全平面量词。

可行的下一项实际估计是控制特定偶通道的 Gram 残差及其可实现源成本，
或者证明投影所移除部分对所需标量 packet 的响应趋零。
只知道所有原生 RP、坐标 Loewner、对角奇性和立方对称，
本文尚未分类全部二阶 blowup；尤其没有证明它们全是单一标量 Hessian 加局部二次接触。
不得先验输入连续 SO(3) 张量分解来填这个缺口。

没有新证固定紧支撑应力源 O(1) 范数、非零应力响应、Gaussian 全场法则、
固定幂非零全极限或特殊共形 Ward 恒等式。原始非 Gaussian 共形标度极限问题仍开放。

