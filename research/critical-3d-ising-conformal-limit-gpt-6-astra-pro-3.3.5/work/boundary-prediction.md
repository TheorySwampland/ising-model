# 平面条件预测与严格高斯残差

日期：2026-10-07。目标是把有限最近邻 DLR 的两侧条件独立性转化成一个可以从实际模型估计的非高斯判据。本稿证明有限格点恒等式、目标 Riesz 高斯场的严格残差和两者之间的条件证书；**没有证明所需的实际边界预测误差上界**。

## 1. 固定的体场包与微观边界

固定 \(\Delta\in(1/2,1)\)、\(c>0\)，并采用 [plane-trace.md](plane-trace.md) 的前提 (P)。取
\[
r\in C_c^\infty((d,L)),\quad r\ge0,\quad r\ne0,
\qquad g\in C_c^\infty(\mathbb R^2),\quad g\ge0,\quad g\ne0,
\tag{1.1}
\]
其中 \(0<d<L<\infty\)。令
\[
f_+(t,z)=r(t)g(z),\qquad f_-(t,z)=r(-t)g(z).
\]
两包与平面始终保持正的宏观距离 \(d\)。

在关于 \(x_1=0\) 对称的有限自由盒 \(\Lambda_N=[-N,N]^3\) 中，定义
\[
X^\pm_{a,N}=c a^{3-\Delta}\sum_{x\in\Lambda_N}\sigma_x f_\pm(ax),
\quad
\Psi_{a,N}(h)=c a^{2-\Delta}\sum_{(0,z)\in\Lambda_N}\sigma_{(0,z)}h(az),
\]
以及完整微观边界 \(\sigma\)-代数
\[
\mathcal B_N=\sigma(\sigma_{(0,z)}:(0,z)\in\Lambda_N).
\]
先固定 \(a\)，再取 \(N\to\infty\)。所有用于证书的测试函数紧支撑；这个顺序使相关有限组格点先进入盒内，再取实际无限自由态。

## 2. 精确有限盒恒等式

最近邻图删除 \(x_1=0\) 层后，正负两侧不再有相连边。因此给定 \(\mathcal B_N\)，两侧 Gibbs 权重精确因子化，故
\[
X^+_{a,N}\perp X^-_{a,N}\mid\mathcal B_N.
\tag{2.1}
\]
反射保持边界每个自旋不变并交换两包，给
\[
M_{a,N}:=\mathbb E[X^+_{a,N}\mid\mathcal B_N]
=\mathbb E[X^-_{a,N}\mid\mathcal B_N].
\tag{2.2}
\]
于是
\[
\mathbb E[X^+_{a,N}X^-_{a,N}]=\mathbb E M_{a,N}^2.
\tag{2.3}
\]

固定有限组 \(h_1,\ldots,h_k\in C_c^\infty(\mathbb R^2)\) 及实多项式 \(P\)，写
\[
P_{a,N}=P(\Psi_{a,N}(h_1),\ldots,\Psi_{a,N}(h_k)).
\]
测试函数、次数与系数均不依赖 \(a,N\)。条件期望的正交投影性质给精确恒等式
\[
\boxed{\begin{aligned}
\mathcal E_{a,N}(P)
&:=\mathbb E[X^+_{a,N}X^-_{a,N}]
-2\mathbb E[X^+_{a,N}P_{a,N}]+\mathbb E P_{a,N}^2\\
&=\mathbb E|M_{a,N}-P_{a,N}|^2\ge0.
\end{aligned}}
\tag{2.4}
\]
这个式子只含实际有限体积 Schwinger 矩。先令 \(N\to\infty\)，左侧有确定的无限自由态极限
\(\mathcal E_a(P)\)；无需先证明 \(M_{a,N}\) 作为无限半空间条件期望收敛，也无需交换远端尾事件与条件独立性。

由平面迹定理及实际全矩传递，沿任一 \(\Phi_{a_j}\Rightarrow\Phi\)，
\[
\mathcal E_{a_j}(P)\longrightarrow
\mathcal E_\Phi(P)
:=\mathbb E[X^+X^-]-2\mathbb E[X^+P(\Psi)]+
\mathbb E P(\Psi)^2\ge0,
\tag{2.5}
\]
其中 \(X^\pm=\Phi(f_\pm)\)，\(\Psi\) 是同一个 \(\Phi\) 的平面迹。注意 (2.5) 本身没有识别极限的 \(\mathbb E[X^+\mid\Psi]\) 与微观 \(M_{a,N}\)。

## 3. 单位 Riesz 高斯场的平面谱

本节暂作比较假设：\(\Phi\) 是中心高斯场，协方差为原题要求的
\[
C(t,z)=(t^2+|z|_2^2)^{-\Delta}.
\tag{3.1}
\]
设
\[
\nu=1-\Delta\in(0,1/2),\qquad s=3/2-\Delta=\nu+1/2\in(1/2,1).
\]
横向 Fourier 约定为 \(\widehat h(p)=\int e^{-ip\cdot z}h(z)\,dz\)，逆变换系数 \((2\pi)^{-2}\)。对 \(p=|p|_2>0\)，令 \(F_p(t)\) 为 \(C(t,\cdot)\) 的横向 Fourier 变换。它可按温和分布先定义，再由下式在 \(p>0\) 识别为函数。

从 Gamma 积分与二维 Gaussian Fourier 变换得到
\[
F_p(t)=\frac\pi{\Gamma(\Delta)}
\int_0^\infty u^{\Delta-2}
e^{-ut^2-p^2/(4u)}\,du,
\tag{3.2}
\]
从而
\[
F_p(0)=\frac{2^{2\nu}\pi\Gamma(\nu)}{\Gamma(\Delta)}p^{-2\nu},
\quad
\frac{F_p(t)}{F_p(0)}
=r_\nu(p|t|)
=\frac{2^{1-\nu}}{\Gamma(\nu)}(p|t|)^\nu K_\nu(p|t|).
\tag{3.3}
\]

为确定条件残差的严格符号，使用一个概率谱表达比仅列 Bessel 公式更直接。完整三维 Fourier 密度是
\[
\widehat C(q,p)=A_\Delta(q^2+p^2)^{-s},
\qquad A_\Delta=\frac{2^{2s}\pi^{3/2}\Gamma(s)}{\Gamma(\Delta)}.
\]
Stieltjes 恒等式
\[
y^{-s}=\frac{\sin(\pi s)}\pi\int_0^\infty
\frac{\lambda^{-s}}{y+\lambda}\,d\lambda
\quad(0<s<1)
\]
与一维逆 Fourier 变换
\((q^2+E^2)^{-1}\mapsto e^{-E|t|}/(2E)\) 给
\[
F_p(t)=A_\Delta\frac{\sin(\pi s)}\pi
\int_p^\infty(E^2-p^2)^{-s}e^{-E|t|}\,dE.
\tag{3.4}
\]
归一化后，
\[
\boxed{\quad
r_\nu(z)=\int_1^\infty e^{-zq}\,d\varpi_\nu(q),\qquad
d\varpi_\nu(q)=
\frac{2\sqrt\pi}{\Gamma(\nu)\Gamma(1/2-\nu)}
(q^2-1)^{-\nu-1/2}\,dq.
\quad}
\tag{3.5}
\]
这是 \((1,\infty)\) 上非退化的概率测度。其质量由
\[
\int_1^\infty(q^2-1)^{-\nu-1/2}\,dq
=\tfrac12 B(1/2-\nu,\nu)
=\frac{\Gamma(1/2-\nu)\Gamma(\nu)}{2\sqrt\pi}
\]
核实。所有常数与 (3.2)–(3.3) 一致。

## 4. 给定完整平面迹后两侧仍有正协方差

Gaussian 条件期望是投影到平面场的第一 Gaussian chaos。固定横向频率 \(p>0\) 时，位于 \(t>0\)、\(-u<0\) 两层之间，在给定平面迹后的 Schur 残差为
\[
\begin{aligned}
R_p(t,u)
&=F_p(t+u)-\frac{F_p(t)F_p(u)}{F_p(0)}\\
&=F_p(0)\operatorname{Cov}_{\varpi_\nu}
\bigl(e^{-ptq},e^{-puq}\bigr)>0.
\end{aligned}
\tag{4.1}
\]
严格正性不依赖数值拟合：两个函数在非退化分布上都严格递减，故
\[
2\operatorname{Cov}(A(Q),B(Q))
=\mathbb E[(A(Q)-A(Q'))(B(Q)-B(Q'))]>0.
\]
在端点 \(\Delta=1/2\)（\(s=1\)）才有 \(r_{1/2}(z)=e^{-z}\)，残差为零；本稿严格正的范围正是 \(\Delta>1/2\)。

把 (4.1) 用 (1.1) 的真正光滑包积分。定义
\[
a_p=\int r(t)F_p(t)\,dt,
\qquad b_p=\iint r(t)r(u)F_p(t+u)\,dt\,du.
\]
设 \(\mathcal B=\sigma(\Psi(h):h\in C_c^\infty(\mathbb R^2))\)，令
\(L_\partial=\mathbb E[X^+\mid\mathcal B]\)。则
\[
\mathbb E[X^+X^-]=(2\pi)^{-2}\int|\widehat g(p)|^2 b_p\,dp,
\]
\[
\mathbb E L_\partial^2=(2\pi)^{-2}\int|\widehat g(p)|^2
\frac{a_p^2}{F_p(0)}\,dp.
\]
因此确定的严格正数
\[
\boxed{\begin{aligned}
\mathfrak d_{\Delta,r,g}
&:=\mathbb E[X^+X^-]-\mathbb E L_\partial^2\\
&=(2\pi)^{-2}\int_{\mathbb R^2}|\widehat g(p)|^2F_p(0)
\operatorname{Var}_{\varpi_\nu}
\left(\int r(t)e^{-|p|tq}\,dt\right)\,dp>0
\end{aligned}}
\tag{4.2}
\]
就是完整平面条件协方差。\(r\ge0\) 非零且支撑于正时间，使括号中的函数对 \(q\) 严格递减；非零 \(g\) 的 Fourier 变换在正测度集上非零，保证严格性。有限性由 \(F_p(0)\asymp |p|^{-2\nu}\)、\(2\nu<1<2\)、\(g\) 的迅速衰减及 \(0\le r_\nu\le1\) 保证。

投影 \(L_\partial\) 的形式 Fourier 测试函数是
\(\widehat g(p)a_p/F_p(0)\)。它不必是 Schwartz 函数，尤其不能忽略 \(p=0\) 附近的分数幂。上述公式严格理解为平面 Gaussian 线性空间的闭包投影；先作远离零和无穷的频率截断，再在协方差加权 \(L^2(F_p(0)dp)\) 中逼近，便可用紧支撑光滑的平面测试函数逼近该投影。

## 5. 一个固定多项式即足够的非高斯证书

在比较用的 Gaussian Riesz 情形，对任意第 2 节固定的多项式 \(P\)，
\[
\mathbb E[X^+P(\Psi)]=\mathbb E[L_\partial P(\Psi)].
\]
由 (2.5)、(4.2)，
\[
\boxed{\quad
\mathcal E_\Phi(P)
=\mathfrak d_{\Delta,r,g}
+\mathbb E|P(\Psi)-L_\partial|^2
\ge\mathfrak d_{\Delta,r,g}>0.
\quad}
\tag{5.1}
\]
而且在所有固定有限线性组合的平面测试函数中取下确界已能达到 \(\mathfrak d\)；对 Gaussian 场增加非线性多项式并不能把它降到更低。

**条件证书。** 设实际体场沿 \(a_j\downarrow0\) 收敛，并已有原题的单位 Riesz 二点协方差。在前提 (P) 下，如果能为某个 (1.1) 的包找到一组固定边界测试函数和一个固定多项式，使
\[
\boxed{\quad
\limsup_{j\to\infty}\lim_{N\to\infty}
\mathbb E|M_{a_j,N}-P_{a_j,N}|^2
<\mathfrak d_{\Delta,r,g},
\quad}
\tag{BP}
\]
那么这个实际子序列极限必为非高斯。证明只是将 (2.4) 的左侧经全部联合矩传递到 (5.1)，两式矛盾。

更强但仍未证明的实际输入是：对每个 \(\eta>0\)，存在不依赖 \(a,N\) 的有限平面测试函数与多项式 \(P\)，使
\[
\limsup_{a\downarrow0}\lim_{N\to\infty}
\mathbb E|M_{a,N}-P_{a,N}|^2\le\eta.
\tag{BA}
\]
(BA) 会统一排除所有满足同一 \(\Delta\)、单位 Riesz 二点条件的 Gaussian 子极限；只需取 \(\eta<\mathfrak d\)。但 (BP) 已经足够，未必需要把全部微观条件均值误差压到零。

该证书不能单独给出固定幂二点渐近、非零全族极限、唯一性或共形性。若在实际极限上证明它，[lee-yang-certificate.md](lee-yang-certificate.md) 已把非高斯性等价转化为一个非负紧支撑体场探针的严格四阶缺陷；平面涂抹可先按 [plane-trace.md](plane-trace.md) 用体场薄层在任意固定矩中逼近。此处没有声称已经构造出那项正缺陷。

### 5.1 仅靠线性边界预测不能越过阈值

还可以确定这条路线下一步必须使用的信息阶数。对任何具有同一个 Riesz 二点核的实际候选极限，无论是否 Gaussian，令 \(L_{\rm lin}\) 是 \(X^+\) 到平面场闭线性空间的 \(L^2\) 投影。这个线性空间的内积完全由二点核确定，因此仍有
\[
\mathbb E[X^+X^-]-\mathbb E L_{\rm lin}^2=\mathfrak d.
\]
对每个线性平面预测器 \(\ell\)，
\[
\mathcal E_\Phi(\ell)
=\mathfrak d+\|\ell-L_{\rm lin}\|_2^2\ge\mathfrak d.
\tag{5.2}
\]
这里 \(L_{\rm lin}\) 不再被当作完整条件期望。式 (5.2) 表明，二点核无论求得多精确，都不能使线性预测器满足 (BP)。全局自旋翻转又使 \(X^+\) 为奇量；将任意 \(P\) 分成奇偶部分，交叉项消失，偶部分只增加 \(\mathbb E P_{\rm even}^2\)。所以最先可能有用的非线性修正是奇的三次边界多项式。

### 5.2 一个有限三次修正的四阶接口

固定 \(Y=\Psi(h)\)、\(V=\mathbb E Y^2\)，令
\[
Q=Y^3-3VY,\quad
v=\mathbb E Q^2
=\mathbb E Y^6-6V\mathbb E Y^4+9V^3,
\]
并取固定有限线性预测器 \(\ell\)。记
\[
\delta_\ell^2=\|\ell-L_{\rm lin}\|_2^2,
\qquad
b=\mathbb E[(X^+-\ell)Q]
=\kappa_4(X^+-\ell,Y,Y,Y).
\]
展开 (2.5) 得
\[
\mathcal E_\Phi(\ell+uQ)
=\mathfrak d+\delta_\ell^2-2ub+u^2v.
\tag{5.3}
\]
如果 \(v>0\) 且能从实际模型证明
\[
b^2>v\delta_\ell^2,
\tag{BC}
\]
则取固定系数 \(u=b/v\) 就满足 (BP)。\(\delta_\ell^2\) 由已指定的二点核计算，\(b\) 是真实混合四阶连通量，\(v\) 是同一平面探针的六阶矩组合。若 \(v=0\)，则 \(Q=0\) 于 \(L^2\)，同时 \(b=0\)，该修正不起作用。

这没有用 Gaussian Wick 公式代替实际高阶矩；在 Gaussian 情形才有 \(b=0\)、\(v=6V^3\)。非零的 \(b\) 本身已经是四阶非 Gaussian 见证，(BC) 的附加作用是定量确保它越过边界预测阈值，不能算作新获得的实际四阶下界。所有量都可由固定平面测试函数、再由薄层体场涂抹传递。当前并未证明 (BC)，其作用是把边界路线需要的新信息明确定位为非线性的混合响应，而非另一个二点估计。

## 6. 为什么宏观逼近必须写成这个量词

有限格点上，\(M_{a,N}\) 总是完整边界自旋的某个函数。这一点不等于 (BA)。仅写成“给定有限个精确实数线性边界涂抹”也不够：网格上若权重具适当有理无关性，一个精确实数甚至可能编码全部有限边界比特，随之产生极不连续且依赖 \(a,N\) 的解码函数。

(BP)/(BA) 要求测试函数及多项式在取极限前固定；高次或更多测试函数可以随目标误差 \(\eta\) 改变，却不能在同一次 \(a\to0\) 极限中不断变动。这样左侧才受已证明的实际全矩收敛控制。

[boundary-markov-audit.md](boundary-markov-audit.md) 给出有限局域铁磁微单元的精确反例：即使保留全部线性边界颜色场、FKG、单调条件均值及联合全矩收敛，微观非线性边界模也可在极限中留下未被边界场捕获的共同噪声。这些反例不属于题面的固定临界最近邻三维模型，也不处理正宏观间隔的两包；它们限定的是继承论证的逻辑有效范围。

## 7. 来源与失败记录

Riesz Gaussian 场的分数谱和非局部 Markov 障碍是经典内容，不作新颖性声明。[Lodhia–Sheffield–Sun–Watson, §§5、7](https://arxiv.org/pdf/1407.5598) 分别说明完整外部条件的分数调和分解与平面限制；该文在正整数 \(s\) 时进一步得到边界 germ 的局部决定性。本文 (3.2)–(4.2) 重新推导本题规范下的常数与严格正的平面 Schur 残差，并将它放入实际有限盒 DLR 恒等式。

[Aru–Powell, Definition 2、Theorem 3](https://jep.centre-mersenne.org/item/10.5802/jep.201.pdf) 的 Gaussian free field 刻画包含 Laplace 调和边界扩张与特定缩放律等假设。题面的 Ising DLR 并未提供这些前提，因此不能把该文标题中的域 Markov 性直接用作三维 Ising 非高斯性的证明。

本批真正新增的是平面迹到有限盒边界预测误差的可接续接口。最关键的未证式是 (BP)，其左侧必须由实际模型中的宏观正间隔、边界条件影响或局部混合估计控制。形式 DLR、弱收敛或迹存在本身都没有提供这个上界。
