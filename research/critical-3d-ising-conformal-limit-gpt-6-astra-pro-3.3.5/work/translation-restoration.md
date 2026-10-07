# 连续平移的恢复与辅助 Ward 插入的定量消失

状态：2026-10-07，第四批独立推导。本文证明一个真正的预极限估计：在逐测试函数的一致涂抹矩界下，辅助中央差分平移 Ward 量插入任意固定多项式宏观包为 \(O(a^2)\)。这个结论来自精确共同格点平移和离散乘法法则，不假设连续共形性，不要求微观辅助场相邻差变小。

另有两个逻辑转移结论：任何标量概率子极限都继承连续平移；固定幂归一化的**全序列**标量极限还自动继承连续尺度协变性。本文没有证明这种极限存在，也没有把这些全局恒等式升级为局部应力、旋转或特殊共形 Ward 恒等式。

依赖与接口：[auxiliary-ward.md](auxiliary-ward.md)、[open-estimates.md](open-estimates.md)。本文所有离散代数与转移证明均在下文给出。

## 1. 设置与一致半范数

记 \(\tau_hf(x)=f(x+h)\)。考虑一族实随机线性泛函
\[
X_a:\mathcal S(\mathbb R^3)\longrightarrow L^0(\mathbb P_a),
\qquad a\in\mathcal A\subset(0,1],\quad 0\in\overline{\mathcal A}.
\]
概率空间可以随 \(a\) 改变。对固定整数 \(n\ge1\)，写
\[
\Gamma_{a,n}(f_1,\ldots,f_n)
=\mathbb E\prod_{r=1}^nX_a(f_r).
\tag{1.1}
\]

本文的定量假设是：

- 每个 \(X_a:\mathcal S\to L^n(\mathbb P_a)\) 连续；
- 对每个固定 \(f\in\mathcal S\)，
  \[
  \sup_{a\in\mathcal A}\|X_a(f)\|_n<\infty;
  \tag{1.2}
  \]
- 共同格点平移保持联合分布：
  \[
  \bigl(X_a(\tau_{ak}f_r)\bigr)_{r=1}^n
  \overset d=\bigl(X_a(f_r)\bigr)_{r=1}^n,
  \qquad k\in\mathbb Z^3.
  \tag{1.3}
  \]

原题的自旋场 \(\Phi_a\) 与无限体积辅助场 \(Y_a\) 都满足逐个 \(a\) 的连续性；自旋有界、辅助场每个固定阶的单点矩一致有界，结合 Schwartz 格点绝对和即可核对。原题若已有所有涂抹矩收敛，(1.2) 随即成立；使用一个不小于 \(n\) 的偶阶矩即可控制 \(L^n\)。

无限自由态的共同格点平移不需要新的临界估计。有限图自由态的局部自旋乘积相关对新增铁磁键单调；因此沿有限图的有向极限不依赖盒耗尽方式。平移盒族与原盒族共尾，故极限平移不变。这里的单调性是 GKS 二阶不等式；第 8 节给出所需形式的短证明和原始出处。**有限自由盒本身通常不平移不变**，所以本稿在每个固定 \(a\) 先使用已取无限体积的自由态，不交换盒极限与格距极限。

### 1.1 逐点矩界确实给出共同连续半范数

**引理 1.1。** (1.2) 蕴含存在一个连续 Schwartz 半范数 \(q_n\)，使
\[
\|X_a(f)\|_n\le q_n(f)\qquad(a\in\mathcal A,\ f\in\mathcal S).
\tag{1.4}
\]
特别可取某个有限 \(M\) 和常数 \(C\)，使
\[
q_n(f)\le C p_M(f),\qquad
p_M(f)=\max_{|\alpha|\le M}
\sup_x(1+|x|)^M|\partial^\alpha f(x)|.
\tag{1.5}
\]

**证明。** 令 \(q(f)=\sup_a\|X_a(f)\|_n\)。它逐点有限，是半范数。集合
\[
E_m=\{f:q(f)\le m\}
\]
是各连续半范数闭球的交，故闭，且 \(\bigcup_{m\ge1}E_m=\mathcal S\)。Schwartz 空间是 Fréchet 空间，Baire 定理给出某个 \(E_m\) 有内点。若 \(f_0+U\subset E_m\)，其中 \(U\) 是含零对称邻域，则对 \(u\in U\)，\(q(u)\le q(f_0+u)+q(f_0)\le2m\)。齐次性给出连续性，再用 Schwartz 拓扑的定义得到 (1.5)。可直接令 \(q_n=q\)。证明不要求把各 \(L^n(\mathbb P_a)\) 放在同一概率空间。\(\square\)

由 Hölder，
\[
|\Gamma_{a,n}(g_1,\ldots,g_n)|
\le\prod_r q_n(g_r).
\tag{1.6}
\]
因此 \(g_{r,a}\to g_r\) 于 \(\mathcal S\) 时，移动测试函数的误差受同一个半范数控制。不能把这一步替换成“每个固定测试的矩收敛，故可以直接代入随 \(a\) 变化的测试”。

对任意固定测试列表、整数 \(m\) 和有限 \(R\)，
\[
K_r^{(m,R)}
=\max_{0\le k\le m}\ \sup_{|t|\le R}
q_n(\tau_{te_j}\partial_j^kf_r)<\infty,
\tag{1.7}
\]
因为 \([-R,R]\) 上的平移轨道在 \(\mathcal S\) 中紧。后文的所有常数都只依赖这种明确的有限量。

## 2. 任何概率子极限都恢复连续平移

**命题 2.1。** 若 \(\operatorname{Law}(X_{a_\ell})\) 在 \(\mathcal S'\) 中紧且弱收敛到 \(\operatorname{Law}(X)\)，\(a_\ell\to0\)，并满足 (1.3)，则 \(X\) 对所有 \(h\in\mathbb R^3\) 平移不变。这个结论不需要矩收敛。

**证明。** 取 \(k_\ell\in\mathbb Z^3\)，使 \(a_\ell k_\ell\to h\)。任意紧集 \(K\subset\mathcal S'\) 都是逐测试有界的，故由一致有界原理等度连续。于是对 \(f_\ell\to f\) 于 \(\mathcal S\)，
\[
\sup_{\omega\in K}|\omega(f_\ell-f)|\longrightarrow0.
\]
紧性继而给
\[
X_{a_\ell}(f_\ell)-X_{a_\ell}(f)\longrightarrow0
\quad\text{于概率}.
\tag{2.1}
\]
对每个有限测试列表使用 \(f_\ell=\tau_{a_\ell k_\ell}f\)，结合精确分布恒等式 (1.3) 和弱收敛，得到
\((X(\tau_hf_r))_r\overset d=(X(f_r))_r\)。有限测试分布确定随机 tempered distribution 的分布。\(\square\)

如果再有相应矩收敛，连续多线性泛函 \(\Gamma_n\) 满足
\[
\sum_{r=1}^n
\Gamma_n(f_1,\ldots,\partial_jf_r,\ldots,f_n)=0.
\tag{2.2}
\]
这是对共同平移参数求导；(1.4) 的极限版本使求导合法。

**须区分的两个步骤。** (2.1) 是有限位移的极限恢复，并未把一个 \(o(1)\) 误差除以 \(a\)。一般的 \(g_a(t)=a\sin(2\pi t/a)\) 同时满足 \(g_a(t+a)=g_a(t)\) 和一致趋零，但 \(g_a'(0)=2\pi\)。所以“精确有限位移加零阶收敛”本身不是导数估计。下一节利用共同涂抹矩半范数证明真正的一阶 Ward 插入界。

## 3. 中央差分平移 Ward 插入的 \(O(a^2)\) 界

固定坐标 \(j\)，令
\[
D_a=\frac{\tau_{ae_j}-\tau_{-ae_j}}{2a},\qquad
C_a=\frac{\tau_{ae_j}+\tau_{-ae_j}}2,\qquad
E_a=\frac{C_a-I}{a^2}.
\tag{3.1}
\]
定义单因子差分之和
\[
R_{a,n}
=\sum_{r=1}^n\Gamma_{a,n}(f_1,\ldots,D_af_r,\ldots,f_n).
\tag{3.2}
\]
置 \(K_r=K_r^{(2,1)}\)。积分差分公式给出
\[
q_n(C_af_r)\le K_r,\quad q_n(D_af_r)\le K_r,\quad
q_n(E_af_r)\le\tfrac12K_r.
\tag{3.3}
\]
最后一个因子 \(1/2\) 来自
\[
E_af(x)=\tfrac12\int_{-1}^1(1-|s|)
\,\partial_j^2f(x+ase_j)\,ds.
\]

**定理 3.1（精确缺陷式及其界）。** 使用记号
\(\Gamma(D_I,C_{\bar I})\) 表示在索引 \(I\) 上作用 \(D_a\)、在其余索引上作用 \(C_a\)。则有精确恒等式
\[
\begin{split}
R_{a,n}={}&-
\sum_{\substack{I\subset[n]\\|I|\ge3,\ |I|\ {\rm odd}}}
a^{|I|-1}\Gamma_{a,n}(D_I,C_{\bar I})\\
&-\sum_{r=1}^n
\sum_{\varnothing\ne J\subset[n]\setminus\{r\}}
a^{2|J|}\,
\Gamma_{a,n}(D_{\{r\}},E_J,I_{[n]\setminus(J\cup\{r\})}).
\end{split}
\tag{3.4}
\]
因而对 \(0<a\le1\)，
\[
\boxed{
|R_{a,n}|\le
a^2 b_n\prod_{r=1}^nK_r,\qquad
b_n=2^{n-1}-n+
\frac{n(n-1)}2\left(\frac32\right)^{n-2}.
}
\tag{3.5}
\]
\(n=1\) 时 \(b_1=0\)。此常数没有声称最优。

**证明。** 共同正、负格点平移的矩均等于原矩。因为
\(\tau_{\pm ae_j}=C_a\pm aD_a\)，多线性展开给出
\[
0=\sum_{\substack{I\subset[n]\\|I|\ {\rm odd}}}
a^{|I|-1}\Gamma_{a,n}(D_I,C_{\bar I}).
\tag{3.6}
\]
从 \(|I|=1\) 各项中把其余 \(C_a=I+a^2E_a\) 展开，得到 (3.4)。由 (3.3)，第一行绝对值不超过
\[
a^2\bigl(2^{n-1}-n\bigr)\prod_rK_r.
\]
第二行不超过
\[
n\bigl[(1+a^2/2)^{n-1}-1\bigr]\prod_rK_r
\le
a^2\frac{n(n-1)}2(3/2)^{n-2}\prod_rK_r.
\]
这里没有对 \(\phi_{x+e_j}-\phi_x\) 作 Taylor 展开；所有差分都已严格移到光滑外部测试函数。\(\square\)

### 3.1 低阶精确消失

对于 \(n=1\)，共同平移不变性直接给 \(R_{a,1}=0\)。

对于 \(n=2\)，双线性形式满足
\[
\Gamma_{a,2}(\tau_hf,g)=\Gamma_{a,2}(f,\tau_{-h}g),
\quad h\in a\mathbb Z^3.
\]
因此
\[
\Gamma_{a,2}(D_af,g)=-\Gamma_{a,2}(f,D_ag),
\qquad
\boxed{R_{a,2}=0\ \text{精确成立}.}
\tag{3.7}
\]
这不要求二点函数已经是连续纯幂。

若整个场的分布在 \(X_a\mapsto-X_a\) 下不变，则每个奇数 \(n\) 的 \(\Gamma_{a,n}\) 与 \(R_{a,n}\) 都为零。零场自旋与本单元的辅助场都有这一对称性。因此本题的第一个可能非零平移差分缺陷出现在四阶，而其插入已受 (3.5) 控制。

### 3.2 对辅助 Ward 量的直接应用

取 [auxiliary-ward.md](auxiliary-ward.md) 的无限体积辅助场与归一化 \(Y_a\)。对紧支撑测试，选一个紧支撑函数 \(\chi\)，在全部测试支撑及其差分邻域上恒为一，定义
\[
M_{\chi,a}=\tfrac12(\chi D_a+D_a\chi).
\]
它是斜对称有限支撑矩阵，并且
\(M_{\chi,a}^{\,T}f_r=-D_af_r\)。由该稿的精确积分分部恒等式，
\[
\boxed{
\mathbb E\!\left[
W_{M_{\chi,a}}\prod_rY_a(f_r)\right]
=-R_{a,n}=O(a^2).
}
\tag{3.8}
\]
这个估计沿任何满足 (1.2) 的网格集合成立；不需要先选出共形极限，甚至不需要这组矩已经收敛。

有两个不可省略的限定。

1. \(W_{M_{\chi,a}}=Q_{H_{M_{\chi,a}}}
-\sum_x(M_{\chi,a}\phi)_x\tanh\phi_x\) 是**完整** Ward 量。截断产生的耦合部分 \(Q_H\) 不能凭空丢掉。对不同合适的 \(\chi\)，完整量的这些插入精确相同。
2. 在平移不变周期盒的无截断中央差分中，\(H_M=0\)，此时它确实就是负的全盒非线性势残差。无限体积中这个全空间和未必定义为随机变量；(3.8) 定义的是其带正确截断的宏观插入，不是其 \(L^p\) 范数或概率紧性。

对一般 Schwartz 测试，定理 3.1 本身仍直接成立。若要求以有限支撑 \(M\) 表示插入，可先取 \(\chi_R\to1\)。共同半范数给
\[
q_n(M_{\chi_R,a}^{\,T}f+D_af)\longrightarrow0
\]
对 \(0<a\le1\) 一致成立，因为 Schwartz 尾部及有限差分尾部统一趋零。于是可把全局插入定义为 \(R\to\infty\) 的极限。固定有限 \(R\) 并不使非紧支撑测试的截断误差自动成为 \(O(a^2)\)；若要保留该速率，需选择使尾误差至多 \(a^2\) 的 \(R(a)\)，或直接使用上述插入极限定义。

### 3.3 一个无需未知指数或未知矩界的实际应用

[variance-auxiliary.md](variance-auxiliary.md) 已接上经独立复核的块方差规范。令
\[
\Gamma_L^2=\mathbb E\left(\sum_{x\in\{0,\ldots,L-1\}^3}\sigma_x\right)^2,
\quad
\Psi_L(f)=\Gamma_L^{-1}\sum_x\sigma_x f(x/L),
\quad
Y_L(f)=(m\Gamma_L)^{-1}\sum_x\phi_x f(x/L).
\tag{3.9}
\]
该族已知的亚 Gaussian 涂抹界给
\[
\|\Psi_L(f)\|_n\le C_n p(f),\qquad
p(f)=\sum_{z\in\mathbb Z^3}
\sup_{u\in z+[0,1]^3}|f(u)|.
\tag{3.10}
\]
这些是同一自由 Ising 态的实际界，不是目标纯幂标度的假设。

单为证明 \(Y_L\) 的一致矩界，甚至不需要预先知道 Gaussian 增广误差趋零。由 \(G\ge0\) 与对角项，\(\Gamma_L^2\ge L^3\)。精确表示 \(\phi=B\sigma+\zeta\) 给一个有限个小平移的 \(\Psi_L\) 线性组合，再加 Gaussian 项；后者的方差不超过
\[
\frac{1}{m\Gamma_L^2}\sum_xf(x/L)^2
\le\frac{L^3}{m\Gamma_L^2}p(f)^2
\le m^{-1}p(f)^2.
\tag{3.11}
\]
沿单坐标平移不超过一时，\(p(\tau_hf)\le2p(f)\)，故有限卷积部分也受 \(C_n p(f)\) 控制。于是
\[
\|Y_L(f)\|_n\le C'_np(f)
\quad\text{对所有 }L\ge1.
\tag{3.12}
\]
将 \(a=1/L\) 代入 (3.8)，对真实辅助模型及任意固定紧支撑光滑包，得到无需新临界估计的结论
\[
\boxed{
\left|\mathbb E\left[
W_{M_{\chi,1/L}}\prod_rY_L(f_r)\right]\right|
\le C_{n,f_1,\ldots,f_n}L^{-2}.
}
\tag{3.13}
\]
常数可由 (3.5)、(3.12) 和前两阶测试导数的 \(p\) 值明示。该插入估计本身对任意有限 \(\beta\) 的同类方差规范自由场成立；临界输入在另一处发挥作用：上述配套稿用 \(\Gamma_L^2\ge cL^4\) 证明 \(Y_L-\Psi_L\to0\) 及相同的非零子极限。不能把 (3.13) 的规范写成未知的 \(cL^{\Delta-3}\)，也不能对它直接套用第 5 节的固定纯幂尺度关系。

## 4. 更高阶差分、光滑柱函数与速率的实际含义

### 4.1 周期平滑函数引理

设
\[
G_a(t)=\Gamma_{a,n}(\tau_{te_j}f_1,\ldots,\tau_{te_j}f_n).
\]
它光滑且以 \(a\) 为周期。对每个固定 \(m\)，(1.4) 保证
\[
\sup_{|t|\le1}|G_a^{(m)}(t)|
\le n^m\prod_rK_r^{(m,1)}.
\tag{4.1}
\]
所有正阶导数在一周期上的积分为零。由
\[
G_a^{(k)}(t)=a^{-1}\int_0^a
[G_a^{(k)}(t)-G_a^{(k)}(s)]\,ds
\]
逐次得到
\[
\|G_a'\|_\infty\le
a^{m-1}\|G_a^{(m)}\|_\infty.
\tag{4.2}
\]
因此共同**连续**平移导数 \(G_a'(0)\) 比任何预定的 \(a^N\) 都小。它与 \(R_{a,n}\) 不相同：后者对每个因子分别使用一个离散差分，不具备精确乘法法则。

中央差分的测试函数展开结合 (4.2) 给
\[
R_{a,n}=
\frac{a^2}{6}
\sum_r\Gamma_{a,n}(f_1,\ldots,\partial_j^3f_r,\ldots,f_n)
+O(a^4).
\tag{4.3}
\]
这里及下文的展开常数由明确的固定高阶测试半范数控制，不用格点点值相关函数收敛。若相应固定测试矩收敛，除以 \(a^2\) 后的极限就是 (4.3) 中第三导数插入的极限乘 \(1/6\)。

### 4.2 任意预定偶数阶的差分方案

对 \(K\ge1\)，定义
\[
D_a^{[K]}=
\frac1a\sum_{r=1}^K d_{K,r}
(\tau_{rae_j}-\tau_{-rae_j}),\qquad
d_{K,r}=\frac{(-1)^{r+1}}r
\frac{\binom{2K}{K-r}}{\binom{2K}{K}}.
\tag{4.4}
\]
这些系数是节点 \(0,\pm1,\ldots,\pm K\) 的 Lagrange 插值多项式在零点的导数权重，故
\[
2\sum_rd_{K,r}r=1,\quad
2\sum_rd_{K,r}r^{2\ell+1}=0\ (1\le\ell<K).
\]
置
\[
L_K=\frac{2}{(2K+1)!}
\sum_{r=1}^K|d_{K,r}|r^{2K+1}.
\tag{4.5}
\]
Taylor 积分余项和 (4.2) 给出显式界
\[
\boxed{
\left|\sum_i\Gamma_{a,n}
(f_1,\ldots,D_a^{[K]}f_i,\ldots,f_n)\right|
\le
a^{2K}\bigl(n^{2K+1}+nL_K\bigr)
\prod_iK_i^{(2K+1,K)}.
}
\tag{4.6}
\]
这些差分仍斜对称，且与辅助卷积矩阵 \(B\) 对易，所以同样适用于对应的辅助 Ward 插入。

其首个误差系数是
\[
c_K=\frac{(-1)^{K+1}(K!)^2}{(2K+1)!},
\]
更精确地，
\[
\sum_i\Gamma_{a,n}(\ldots,D_a^{[K]}f_i,\ldots)
=
c_Ka^{2K}\sum_i\Gamma_{a,n}
(\ldots,\partial_j^{2K+1}f_i,\ldots)
+O(a^{2K+2}).
\tag{4.7}
\]
可用节点多项式 \(x\prod_{r=1}^K(x^2-r^2)\) 的零点导数检验 \(c_K\)。例如 \(K=1\) 时 \(c_1=1/6\)，\(K=2\) 时 \(c_2=-1/30\)。

这证明更高阶平移残差可以按需要压低；并不构造一个更好的临界应力归一化，也不提供迹或混合三点下界。

### 4.3 有界光滑柱函数

令
\[
F_a=F(Y_a(f_1),\ldots,Y_a(f_m)),\qquad F\in C_b^3(\mathbb R^m).
\]
若这些测试及其前三阶平移导数有共同 \(L^3\) 半范数界，设
\[
G_a(t)=\mathbb EF(Y_a(\tau_tf_1),\ldots,Y_a(\tau_tf_m)).
\]
它仍是 \(a\)-周期的。三次求导只出现 \(F\) 的至多三阶导数和至多三个场因子的乘积。故 \(G_a'''\) 一致有界，而
\[
|G_a'(0)|\le a^2\sup|G_a'''|/6.
\]
把 \(D_af_r-\partial_jf_r\) 的 \(L^1\) 误差计入，精确辅助积分分部给
\[
\mathbb E[W_{M_{\chi,a}}F_a]=O(a^2).
\tag{4.8}
\]
特别适用于特征函数 \(F(z)=e^{it\cdot z}\)，对实部和虚部分别使用此式。由此残差消失并不限于形式的固定阶矩恒等式；但仍只是指定宏观柱函数上的插入估计。

### 4.4 \(O(a^2)\) 一般不能自动改成 \(o(a^2)\)

给一个只用于检验对称性推理强度的反例，不把它视为 Ising 模型。令 \(\Theta\) 在圆上均匀，
\[
Z(x)=2\cos(\kappa x_1+\Theta)
+2\cos(3\kappa x_1+3\Theta),\qquad \kappa\ne0.
\]
这是平滑、连续平移不变、整体变号对称的实随机场，所有涂抹矩都有限。可选择复 Schwartz 测试 \(f,g\)，分别只保留其有限傅里叶模式中的 \(+\kappa\) 与 \(-3\kappa\) 模式，使
\[
Z(f)=e^{i\Theta},\qquad Z(g)=e^{-3i\Theta}.
\]
于是 \(\Gamma_4(f,f,f,g)=1\)，而
\[
R_{a,4}(f,f,f,g)
=\frac{i}{a}[\sin(3\kappa a)-3\sin(\kappa a)]
=-\frac{4i}{a}\sin^3(\kappa a)
=-4i\kappa^3a^2+O(a^4).
\tag{4.9}
\]
多线性展开为实部、虚部测试，至少一个实测试列表同样给出非零首项。这个例子说明 (4.3) 的误差是实际的离散生成元效应，即使限制律已经有精确连续平移也可能存在。它没有平面 OS 或 Ising 性质的主张。

## 5. 全序列极限自动给出尺度协变性；子序列的精确范围

对于固定底层场、固定 \(c,\Delta\) 的本题归一化，逐配置精确成立
\[
\Phi_{ta}(f)=t^{3-\Delta}\Phi_a(f(t\cdot)),
\qquad t>0.
\tag{5.1}
\]
同一式对 \(Y_a\) 成立，因为辅助场与 \(m=b+6\beta_c\) 本身不依赖 \(a\)。

定义分布上的连续作用
\[
(\mathfrak d_tX)(f)=t^{3-\Delta}X(f(t\cdot)).
\tag{5.2}
\]
若 \(\Phi_a\Rightarrow\Phi\) 沿全部 \(a\downarrow0\) 成立，(5.1) 两侧分别取极限，得到
\[
\mathfrak d_t\Phi\overset d=\Phi,\qquad t>0.
\tag{5.3}
\]
存在相应矩时，这就是所需的涂抹尺度协变性。记
\[
L_\Delta f=(3-\Delta)f+x\cdot\nabla f,
\]
其无穷小式为
\[
\sum_r\Gamma_n(f_1,\ldots,L_\Delta f_r,\ldots,f_n)=0.
\tag{5.4}
\]
[auxiliary-ward.md](auxiliary-ward.md) 的 \(v(x)=x\) 生成元在测试上的连续作用是 \(-L_\Delta\)。因此在全序列标量矩极限下，正确截断的辅助 dilation Ward 插入趋零。其测试离散化误差用本稿共同半范数可取 \(O(a^2)\)，但 (5.4) 的预极限矩收敛一般没有给定速率，所以这里**不声称整个 dilation 插入有 \(O(a^2)\) 速率**。

### 5.1 子序列只给出尺度轨道

如果只有 \(\Phi_{a_\ell}\Rightarrow\Phi\)，则精确可推的是
\[
\Phi_{t a_\ell}\Rightarrow\mathfrak d_t\Phi.
\tag{5.5}
\]
这不说明 \(\mathfrak d_t\Phi\) 与 \(\Phi\) 同分布。它给出极限点集合上的尺度轨道，而不是每个极限点的固定性。

有一个可直接利用的充分条件。若 \(a_\ell\downarrow0\)，
\[
a_{\ell+1}/a_\ell\longrightarrow1,
\tag{5.6}
\]
并且沿这一**整个序列**已收敛，则实际上全序列收敛。对任意
\(a_{\ell+1}<a\le a_\ell\)，令 \(t=a/a_\ell\to1\)，用
\(\Phi_a=\mathfrak d_t\Phi_{a_\ell}\)、紧集上的移动测试一致性以及 (5.2) 的连续性即可。这一条件不能施加给任意抽取的稀疏子序列而不加证明。

### 5.2 一个保留反射正性的对数周期反例

下例只检验“尺度轨道加子序列收敛”的运动学逻辑，不是原 Ising 模型的反例。取
\[
\alpha=\tfrac32-\Delta\in(\tfrac12,1),\quad
0<\eta<1,\quad \omega\ne0.
\]
定义平移和旋转不变 Gaussian 场的傅里叶协方差
\[
\widehat C_\vartheta(k)=
\int_0^\infty
\frac{s^{-\alpha}[1+\eta\cos(\omega\log s+\vartheta)]}
{|k|^2+s}\,ds.
\tag{5.7}
\]
它由正的质量测度叠加 massive free covariances。其大小上下由正的常数乘 \(|k|^{-2\alpha}\) 控制，因此定义了 tempered Gaussian 场，所有涂抹矩有限。每个 massive covariance 的平面反射二次型，在对空间坐标作 Fourier 变换后为
\[
\int_{\mathbb R^2}
\frac{1}{2\sqrt{|p|^2+s}}
\left|\int_0^\infty
e^{-t\sqrt{|p|^2+s}}\widehat f(t,p)\,dt\right|^2\,dp
\ge0
\]
（Fourier 常数随约定整体为正）。正质量叠加与 Gaussian Wick Gram 构造因此保留平面反射正性。

令 \(q=|k|^2\)，把 \(s=qv\) 代入，得到
\[
\widehat C_\vartheta(k)
=q^{-\alpha}
\left[
\frac{\pi}{\sin(\pi\alpha)}
+\eta\operatorname{Re}
\left(
\frac{\pi e^{i\vartheta}q^{i\omega}}
{\sin(\pi\alpha-i\pi\omega)}
\right)
\right].
\tag{5.8}
\]
使用的是积分
\(\int_0^\infty v^{-\alpha+i\omega}(1+v)^{-1}dv
=\pi/\sin(\pi\alpha-i\pi\omega)\)；系数非零。因此该场不是连续尺度不变的，但尺度作用精确发送
\[
\mathfrak d_t\mu_\vartheta
=\mu_{\vartheta+2\omega\log t}.
\tag{5.9}
\]
取 \(\mu_a=\mathfrak d_a\mu_0\)，便有 (5.1) 对应的精确尺度族、紧的子极限、连续平移和旋转、Gaussian 反射正性及全部矩；仍只有对数周期尺度固定点，没有全序列尺度极限。相位趋同的子序列有良好极限。该例不具有原题的归一化纯幂二点函数，恰好说明这个结论不能从子序列运动学中免费获得。

## 6. 固定立方对称不提供旋转残差或 F 下界

尺度变换的 (5.1) 使用的是全部格距之间的精确关系。平移恢复使用的是 \(a\mathbb Z^3\) 趋于稠密。固定立方点群没有相应机制：它与 \(a\) 无关，没有趋于单位的非平凡小角度子群。

例如取三个互不相同的正数 \(\lambda_i\)，令
\[
C(x)=\sum_{\pi\in S_3}
\left(\lambda_{\pi(0)}x_0^2+
\lambda_{\pi(1)}x_1^2+
\lambda_{\pi(2)}x_2^2\right)^{-\Delta},
\qquad \tfrac12<\Delta<1.
\tag{6.1}
\]
每项是各向异性线性拉回的 Riesz covariance；沿坐标时间反射仍正，正和定义一个 Gaussian 反射正性场。它连续平移不变、固定幂齐次、立方不变，但一般不连续旋转不变。非径向性也可在固定 \(r^2=\sum x_i^2\) 下用严格凸性检查：沿坐标轴与沿等分量对角线时，\(\sum_\pi(\sum_i\lambda_{\pi(i)}x_i^2)^{-\Delta}\) 不同。该例不满足题面的径向 \(S_2\)，不构成原目标反例；它证明精确立方对称和上述已继承性质不足以消去 rotation Ward 残差。

更具体地，对原题两方向包 \(P=P_{1}-P_{2}\) 与各向异性键源 \(A=S_{h_1-h_2}\)，交换轴 \(e_1,e_2\) 同时把 \(A,P\) 变号。仿射源
\(d\mu_t\propto e^{tA}d\mu_0\) 的精确有限对称性只给
\[
\langle P\rangle_t=-\langle P\rangle_{-t},\qquad
\partial_t\langle P\rangle_{0}
=\operatorname{Cov}_0(A,P).
\tag{6.2}
\]
奇性允许导数为零；它不提供其绝对值的正下界、融合阶 \(s^3\) 或统一反射范数。两个非零同表示的可观测量也可能正交：取两个独立交换对称子系统，\(A\) 属于第一个的反对称通道，\(P\) 属于第二个的反对称通道，则二者方差非零，但 (6.2) 的响应恒为零。

在铁磁 Ising 中，单个非负键源对单个非负自旋乘积的 GKS 相关非负，也不能跨过这个障碍。\(E_g\) 响应是带正负号的不同几何相关之差；各项的非负性没有给这个差一个正下界。因此第 3 节关闭的是**共同平移残差**，不是 [open-estimates.md](open-estimates.md) 的局部 \(F\) 估计。

## 7. 对原题下一步投入的影响

| 待证对象 | 本文得到的结论 | 尚不能推出的结论 |
| --- | --- | --- |
| 连续平移不变性 | 任何紧概率子极限自动继承 | 极限存在、唯一性或非平凡性 |
| 中央差分 translation 辅助残差 | 一致涂抹矩界下，固定宏观插入 \(O(a^2)\)；一、二阶精确为零 | 原始残差的概率紧性或 \(L^p\) 消失 |
| 更高阶 translation 差分 | 任意预定 \(O(a^{2K})\) 插入界 | 改进迹、应力归一化或物理混合下界 |
| 全局 dilation 残差 | 已有固定幂全序列标量极限时插入趋零 | 子序列自行尺度不变；局部迹为零 |
| 局部 \(v(x)\) 的 Ward 插入 | 仍只有精确变元恒等式 | 局部应力守恒及正确接触项 |
| 连续旋转、特殊共形 | 未关闭 | 不能由立方对称或全局尺度关系代替 |
| 非 Gaussian 证书 N、F | 仍需真实分离范数与各向异性混合响应估计 | 全局 translation Ward 不提供 \(F\) 的三次融合主项 |

尤其需要保留局部与全局之间的逻辑区别。对任何常量平移和所有完整宏观包，生成元作用之和趋零，完全可能由一系列非局部或截断依赖的插入实现。要从中抽取一个对局部测试张量连续的 \(T_{ij}\)，仍须应力混合、接触重整化和局部紧性估计。全局尺度不变同样允许 virial 机制；它没有证明局部无迹应力或特殊共形协变性。

因此下一项有效研究不宜继续把共同平移残差消失列作与旋转同等的未知临界估计。应投入尚未由运动学关闭的旋转/局部 Ward 余项，或直接攻击物理 \(E_g\) 源的 (N)、(F)。

## 8. 来源、短证明与失败记录

### 8.1 自由态平移不变性所用的 GKS 形式

所需原始定理出处是 D. G. Kelly、S. Sherman，
*General Griffiths' Inequalities on Correlations in Ising Ferromagnets*,
J. Math. Phys. **9** (1968), 466–484，
[DOI:10.1063/1.1664600](https://doi.org/10.1063/1.1664600)。
本次访问出版社全文入口和 DOI 重定向均被工具返回不可获取；故未把未取得的正文当成已经逐页核验的来源。以下补全本稿所需的有限零场两体版本，数学依赖不建立在网页摘要上。

取独立同分布的两套有限图 Ising 自旋 \(\sigma,\tau\)，
\[
\operatorname{Cov}(\sigma_A,\sigma_B)
=\tfrac12\mathbb E[(\sigma_A-\tau_A)(\sigma_B-\tau_B)].
\]
令 \(s_i=(\sigma_i+\tau_i)/2\)、\(t_i=(\sigma_i-\tau_i)/2\)。乘积基础测度在每站均匀取
\((s_i,t_i)=(1,0),(-1,0),(0,1),(0,-1)\)。重复系统的铁磁 Boltzmann 因子为
\[
\exp\!\left(2\sum_{\{i,j\}}J_{ij}
(s_is_j+t_it_j)\right).
\]
\(\sigma_A-\tau_A\) 展开为所有含奇数个 \(t\) 因子的项之和，系数皆为 \(2\)。展开指数幂级数后，协方差分子的每项系数非负；基础测度下每个单项式的期望不是零，就是非负数，因为任一奇指数或同时出现正次 \(s_i,t_i\) 都使期望为零，其余偶指数给非负数。故协方差非负。对新增键 \(e\) 求导，
\[
\partial_{J_e}\langle\sigma_A\rangle
=\operatorname{Cov}(\sigma_A,\sigma_e)\ge0.
\]
相关有界，因而有向自由图极限存在；平移耗尽族共尾，给第 1 节所用平移不变性。

### 8.2 审计与范围

- (3.4) 是精确有限多线性代数，不依赖外部场论事实；(3.5) 只用共同涂抹矩半范数。
- 微观辅助场相邻差的正下界与本估计相容：没有对微观场作光滑展开。
- “先把平移误差除以 \(a\)”与“只把一阶 source 切线当完整 Ward”均未采用。
- (3.8) 保留截断耦合项；没有从无截断形式的 \(H_D=0\) 推出任意局部 cutoff 也无耦合项。
- Gaussian 例 (5.7)、(6.1) 仅反驳过强的运动学推断，不是固定临界 Ising 目标的反例，也不能替代 Ising 来源。
- (6.2) 给出有限立方交换对称与 \(F\) 下界之间的严格缺口；没有声称对真实临界源的响应为零。
