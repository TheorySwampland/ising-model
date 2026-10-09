# Ising 3.3.7 — 第五批：空间符号约束、条件高斯噪声与精确记忆

研究日期：2026-10-08–09 UTC。起始远端 main：6ac696c7e1ecafc6ddc04e4adf7816524c38bdde。本文是本 unit 的研究总结；完整证明、独立审阅、来源与失败记录分别保存在对应文件中。

## 1. 结论与原题地位

本批在原三维临界自由态中推进了三个具体问题：普通 FK 簇如何抵偿四阶缺陷；条件中心化的局部力如何与宏观自旋源分离；正确的格点平移接触项能否由有限程流产生。新的共同认识是，领先的条件高斯噪声可以严格识别，但它不控制自旋的非高斯幅度。空间上多个正源之间的相容性则给出了此前没有的普通 FK 限制。

**完整原题仍然开放。** 本批没有证明 \(D_N\) 的严格正下界，没有确定一个固定 \(c\) 和 \(\Delta_\sigma\)，也没有建立题面的共形标度极限。

已经完整重读 [ENTRY.md](../ENTRY.md)、[input/problem.md](../input/problem.md) 和 [input/README.md](../input/README.md)。目标始终是单位最近邻耦合、零场、无限体积临界自由 Ising 态 \(\mu_{\beta_c}^{\mathrm f}\)，以及
\[
 \Phi_a(f)=c\,a^{3-\Delta_\sigma}
             \sum_{x\in\mathbb Z^3}\sigma_x f(ax),
 \qquad c>0,\quad \tfrac12<\Delta_\sigma<1.
\]
其中 \(c,\Delta_\sigma\) 必须固定，极限覆盖全部实网格 \(a\downarrow0\)、\(\mathcal S'\) 中的律与全部 Schwartz 混合矩；还须有非高斯性、完整 OS 条件及 clustering、离对角光滑 Schwinger 函数、归一化二点幂律和全部 Möbius 协变性，包括特殊共形变换。辅助场的白噪声极限不替代这些要求。

| 本批结果 | 已证明的范围 | 尚未得到的结论 |
| --- | --- | --- |
| 普通 FK 四阶质量和条件方差的严格绝对上界 | 原临界自由态，所有足够大的实尺度；固定数量最大簇的尾方差二择下界 | \(D_N\ge c>0\)、\(ES_4\to0\)、无限多簇抵偿的排除 |
| 任意有界局部观察的平均具有 \(N^{-1/2}\) 的 \(L^2\) 误差 | 有符号、充分衰减的实尺度权；有限族 Schwartz cylinder | 漂移、半群或 Mosco 极限 |
| 局部 heat-bath 力的强 \(\mathcal S'\) 白噪声极限 | 全实网格、全部 Schwartz 混合矩；与系数平方和消失的慢自旋源渐近因子化 | 原自旋场的存在、唯一性或高斯性 |
| 原动力学的正记忆与严格 screening 份额 | 原无限态中的闭二次型压缩；并排除裸时钟下单位速率指数二点极限 | 动态临界指数、另一时钟的极限、一般高斯过程的排除 |
| 正确平移接触和局部散度障碍 | 原题纯幂归一化下误差 \(O(a^{2-2\Delta_\sigma})\)；任意有限 affine 乘子的逐配置 no-go | 局部重整化应力、trace/improvement、完整共形 Ward 恒等式 |
| 精确非局部 Hodge 流及其 Gaussian 极限 | 原概率空间上的唯一最小 \(L^2\) 解、不可避免的纵向谱；全部有限 Schwartz 测试及混合矩 | 局部应力或原自旋场的共形极限 |

本批主证明为 [cluster-compensation](../work/cluster-compensation.md)、[local-noise](../work/local-noise.md)、[effective-memory](../work/effective-memory.md) 和 [lattice-ward](../work/lattice-ward.md)，另有已完成独审的 [contact-hodge 补充](../work/contact-hodge.md)。以下把关键推导与适用边界保留在总结中，详细常数和无限体积通道见主稿。

## 2. 普通 FK：空间结构排除单簇型高斯抵偿

### 2.1 原模型上的明确命题

沿用方差归一化高斯探针
\[
 w_N(x)=e^{-|x|^2/(2N^2)},\qquad
 V_N=E\Big(\sum_xw_N(x)\sigma_x\Big)^2,\qquad
 a_N(x)=w_N(x)/\sqrt{V_N},\qquad
 Y_N=\sum_xa_N(x)\sigma_x .
\]
每个 \(N\ge1\) 都允许是实数。定义 \(D_N=3-EY_N^4\in[0,2]\)。这是一个精确诊断源，未被当作题面的固定纯幂归一化。

在原耦合的普通单副本 Edwards–Sokal/FK 配置上，令
\[
 W_C=\sum_{x\in C}a_N(x),\quad
 S_2=\sum_CW_C^2,\quad S_4=\sum_CW_C^4,
\]
并把簇质量降序排列为 \(W_{(1)},W_{(2)},\ldots\)。写
\[
 R_{m,N}=S_2-\sum_{j=1}^mW_{(j)}^2,\qquad
 r_{m,N}=E_\phi R_{m,N}.
\]
先前已审的精确恒等式是
\[
 ES_2=1,\qquad D_N=2ES_4-3\operatorname{Var}S_2.
\]
本批证明存在固定 \(K,N_0<\infty\)，使所有实 \(N\ge N_0\) 满足
\[
 \boxed{
 6K D_N^{1/4}+2\sqrt2K\sqrt{r_{1,N}}
 \ge g_0,\qquad
 g_0=\sqrt{\frac2\pi}(2-\sqrt3)>0.}
 \tag{B5.1}
\]
由此可取 \(\delta=(g_0/(12K))^4>0\)，得到
\[
 \boxed{ES_4\le3-\delta,\qquad
        \operatorname{Var}S_2\le2-\delta.}
 \tag{B5.2}
\]
更一般地，对每个固定整数 \(m\ge1\)，存在 \(c_m>0,N_m<\infty\)，使
\[
 \boxed{D_N+r_{m,N}\ge c_m,\qquad N\ge N_m.}
 \tag{B5.3}
\]
这里没有关于 \(m\to\infty\) 的一致性承诺。若沿某列尺度 \(D_N\to0\)，任意固定数量的最大簇之外仍须保留正的期望二次质量。对于每个固定 \(k\ge2\)，\(ES_2^k\) 和 \(E\sum_CW_C^{2k}\) 也与各自的高斯绝对上限 \((2k-1)!!\) 保持固定间隙。

### 2.2 为什么空间位置产生额外约束

第一步是在同一个正高斯包络内放置多个较窄、相距足够远的单位方差探针。经典 MMS 比较和滑动尺度红外界给出
\[
 E X_{n,0}X_{n,z}
 \le C\{L^{-1}+e^{-L^2/32}\},\qquad |z|_\infty\ge Ln.
 \tag{B5.4}
\]
这是原模型、全部实尺度的估计。先固定有限数量探针，再选择足够大的分离常数和尺度比，就使每个探针的正权重都被同一个固定 \(K\) 倍的 \(a_N\) 支配。没有假定精确临界二点幂律。

第二步用 Lee–Yang 乘积把小四阶缺陷转成绝对值的高斯近似。对任意正源 \(X\)，令 \(F=3(EX^2)^2-EX^4\)，主稿直接证明
\[
 \left|E|X|-\sqrt{2/\pi}\sqrt{EX^2}\right|
 \le2F^{1/4}.
 \tag{B5.5}
\]
逐项四点 Lebowitz 符号保证：被 \(K a_N\) 支配的正源，其原始四阶缺陷至多为 \(K^4D_N\)。于是两个弱相关探针的绝对值三角缺口
\[
 E(|X|+|Z|-|X+Z|)
\]
至少为 \(g_0-6KD_N^{1/4}\)。

第三步利用普通 FK 的条件着色。一个选定簇只向两个正探针提供同一个随机符号，故这个簇本身的三角缺口为零。所有其余簇的贡献，经条件二次矩与 Lipschitz 估计，至多为 \(2\sqrt2K\sqrt{r_{1,N}}\)。这就证明 B5.1。

严格上界 B5.2 还需要点态质量代数，不能仅从上述二择式直接读出。主稿证明
\[
 r_{1,N}^2\le E R_{1,N}^2
 \le E(S_2^2-S_4)=1-\frac{ES_4+D_N}{3}.
\]
把这条式子与 B5.1 联用，分别讨论缺陷项和剩余质量项，得到固定 \(\delta\)。

对 B5.3，取 \(p=m+2\) 个弱相关正探针。若 \(D_N\to0\)，所有正线性组合趋于高斯；正源一致指数矩和正锥上的多项式恒等式进一步确定所有混合矩，从而得到联合高斯极限。足够弱的相关性使其正象限概率小于 \(2^{-m}/2\)。但若前 \(m\) 簇耗尽方差，它们全部着正色的事件至少有 \(2^{-m}\) 的概率，其余源贡献在 \(L^2\) 中消失，产生矛盾。误差在原始无条件联合着色律中支付，没有把未加权方差错误地用到一个稀有条件事件之下。

### 2.3 这一结论改变了什么

第三批的 Curie–Weiss 例子说明，在某些真实二体铁磁图序列上，可以同时有 \(D_N\to0\)、\(ES_4\to3\) 和 \(\operatorname{Var}S_2\to2\)，其主簇承担全部质量。本批在原 \(\mathbb Z^3\) 临界模型中排除了这个机制的直接重现。

这仍不足以证明非高斯性。\(D_N\to0\) 与两项严格低于绝对上限完全相容；B5.3 也允许无穷多簇参与抵偿。下一步所需的是实际空间簇族的更强限制，或对两项之间的相对差额给出正界。不能把“有限个簇不够”写成“所有簇都很小”。

## 3. 任意有界局部观察的定量平均

对有界局部函数 \(B\)，记其平移为 \(B_x\)。若实权重满足
\[
 |q_{N,x}|\le A N^{-3}(1+|x|_\infty/N)^{-M},
 \qquad M>3,
\]
则 [local-noise](../work/local-noise.md) 证明
\[
 \boxed{\left\|\sum_xq_{N,x}(B_x-EB)\right\|_2
        \le C N^{-1/2},\qquad N\ge1.}
 \tag{B5.6}
\]
该结论允许有符号权、固定有限个平移后的 Schwartz 乘积，以及任意实尺度。

证明只需要经典红外输入、FKG 与显式求和。令 \(\ell_i(F)=\sup|\delta_iF|\)。把四个作用于
\[
 \sum_i\ell_i(F)\sigma_i\pm F,\qquad
 \sum_j\ell_j(H)\sigma_j\pm H
\]
的 FKG 协方差不等式相加，交叉项消去，得到
\[
 |\operatorname{Cov}(F,H)|
 \le\sum_{i,j}\ell_i(F)\ell_j(H)G(i-j).
 \tag{B5.7}
\]
这里 \(F,H\) 本身不必单调或具有固定自旋奇偶性。经典 signed 红外二次型界结合高斯卷积给出 \(\chi_R\le CR^2\)。把 B5.7 代入局部平均的方差，按距离 \(N,2N,4N,\ldots\) 分层，得到 \(O(N^{-1})\)，即 B5.6。

边界通道已单独核查：先在亚临界的唯一无限态中从周期红外界得到任意有符号有限向量的二次型界，再把温度递增到规定的临界自由态。没有把有限体积的逐项相关比较误当作有符号二次型比较，也没有无理由丢弃临界零模。

### 3.1 对原 heat-bath 微分计算的作用

令 \(H=-L\) 为每站点速率一的热浴生成元的负值，
\[
 m_x=\tanh(\beta_c\sum_{y\sim x}\sigma_y),\quad
 \nu=E(1-m_x^2),\quad
 b_x=1-\sigma_xm_x.
\]
真正的逐配置 carré du champ 使用 \(b_x\)。B5.6 给出
\[
 \left\|\frac{\Gamma(Y_N,Y_N)}
                 {E\Gamma(Y_N,Y_N)}-1\right\|_2
 \le CN^{-1/2}.
\]
这把旧的弱 Stein 和三阶 Hermite 投影恒等式的误差升级为 \(O(N^{-1/2})\)。与第四批晚时间、远源标记定位联用时，保留的联合误差为
\[
 O(N^{-1/2})+O((\log N)^{-\eta/4})
\]
在旧的 \(\mathcal E_\eta\) 上成立。被定位的有符号期望仍然没有正负幅度结论。

对共享 \(V_N\) 归一化的有限 Schwartz 源族 \(X_N(f)\)，选取
\[
 \theta_N=\frac{V_N}{\nu N^3}.
\]
则
\[
 \theta_N\Gamma(X_N(f_i),X_N(f_j))
 \longrightarrow\int_{\mathbb R^3}f_i f_j
\]
具有 \(O(N^{-1/2})\) 的 \(L^2\) 误差。\(C_b^2\) cylinder 的跳跃乘积链式法则另有逐配置 \(O(N^{-2})\) Taylor 误差；\(C_b^3\) cylinder 的生成元展开得到同一 Hessian 系数，但漂移项保留为原始 \(LX_N\)。

这给出了一个可使用的确定性 \(L^2(\mathbb R^3)\) 噪声度量。它不保证极限漂移存在，也不建立二次型闭性或半群收敛。即使某个未来极限拥有这个局部噪声度量，其稳态是否高斯仍取决于漂移和物理协方差。

## 4. 条件中心化的局部力确实成为高斯白噪声

定义原模型中的局部力
\[
 \eta_x=\sigma_x-m_x=H\sigma_x.
\]
它是已有自旋配置的函数，没有增加外部独立随机性。先前全立方格证明给出其精确二点函数
\[
 E\eta_x\eta_y=\nu\mathbf1_{x=y}
                  -q\mathbf1_{x\sim y},\qquad
 \kappa=\nu-6q\ge k_*>0.
 \tag{B5.8}
\]
本批证明
\[
 \boxed{
 \mathscr F_a(\varphi)
 =a^{3/2}\sum_x\varphi(ax)\eta_x
 \ \Longrightarrow\ \sqrt\kappa\,\mathscr W(\varphi).}
 \tag{B5.9}
\]
这是全实网格、强 \(\mathcal S'\) 律和全部 Schwartz 混合矩的结论；\(\mathscr W\) 为标准白噪声。关键的 Lévy 连续性定理已从 primary 文献核对，不能以一维 Cramér–Wold 结论单独代替分布空间紧性。

### 4.1 证明依靠条件中心化，不依靠错误的独立性

对任意实 \(\ell^1\) 系数 \(b_x\)，奇偶子格分别条件化后，自旋在未固定子格上条件独立。条件 Hoeffding 界加无条件 Cauchy–Schwarz 给出
\[
 E\exp\!\left(t\sum_xb_x\eta_x\right)
 \le\exp\!\left(t^2\sum_xb_x^2\right),\qquad t\in\mathbb R.
 \tag{B5.10}
\]
两个子格的力没有被宣称相互独立。这个统一指数矩保证全部阶数所需的一致可积性。

设 \(A_b=\sum b_x\sigma_x\)、\(X_b=HA_b\)。精确分部积分为
\[
 E[X_bF]=E\Gamma(A_b,F).
\]
其 Stein 系数 \(J_b=\Gamma(A_b,X_b)\) 是有限族局部函数的加权和，均值等于 \(EX_b^2\)。对方差归一化、\(\|b\|_\infty\to0\) 的任意实 \(\ell^1\) diffuse 源，临界态 tail triviality 已足以给出 \(J_b-1\to0\) 的 \(L^2\) 收敛。真实两端点的 chord 余项趋零，故特征函数满足渐近高斯微分方程。光滑源可再使用 B5.6 得到 \(N^{-1/2}\) 率。

这个 \(J_b\) 一般有符号。本批保存了六叶星上的精确配置
\[
 \Gamma(A,HA)=-149/205<0
\]
作为点态正密度捷径的反例。证明从未要求这一符号。该有限配置也不是临界全格定理的反例。

### 4.2 与慢自旋源的分离

若 \(Z_{N,j}=\sum_xa_{N,j,x}\sigma_x\) 的系数在每个固定 \(N\) 均属于实 \(\ell^1\)，并满足
\(\sum_xa_{N,j,x}^2\to0\)，则归一化局部力与这些源的联合特征函数渐近因子化。这个特征函数结论不要求 \(Z_{N,j}\) 自身已有极限；任何存在的联合弱极限都把领先高斯力与慢自旋向量分离。

若慢自旋源另有全部阶数的一致矩界，则全部受控混合矩也因子化。不能从系数平方和趋零单独推出自旋源的矩界。对旧的 \(Y_N\)，Lee–Yang 已给出所需一致矩，因而对每个固定 \(k,\ell\)，
\[
 E[X_N^kY_N^\ell]-\gamma_k EY_N^\ell\to0,
\]
其中 \(X_N=HF_N/\sqrt{E(HF_N)^2}\)、\(F_N=\sum w_N\sigma\)，\(\gamma_k\) 是标准高斯矩。结论甚至允许两个源使用任意无关但都发散的实尺度。

题面的纯幂源系数满足
\[
 \sum_x[c\,a^{3-\Delta_\sigma}f(ax)]^2
 =O(a^{3-2\Delta_\sigma})\to0.
\]
因此任何最终存在的题面自旋场极限都与这份辅助力白噪声独立。这里没有证明题面自旋场本身收敛。

## 5. 精确记忆：领先高斯力不能支持裸时钟的指数闭合

在原 Hilbert 空间 \(L^2_0(\mu)\) 上，把 \(Y=Y_N\) 的方向记为 \(P=|Y\rangle\langle Y|\)，\(Q=I-P\)，并令
\[
 d=\langle Y,HY\rangle,\qquad r=QHY.
\]
\(K\) 是在 \(Q L^2_0(\mu)\) 上限制原闭二次型得到的非负自伴算子。这个定义处理了无界 \(H\) 的域；没有假定 \(K^{-1}r\) 为 \(L^2\) 向量。完整谱矩采用
\[
 m_j=\|H^{j/2}Y\|_2^2,\qquad j=1,2,3,
\]
而非无理由写出 \(H^3Y\) 向量。独立审阅特别修正并核对了这处记号。

原始源自相关与正交记忆分别为
\[
 \rho_N(t)=\langle Y_N,e^{-tH}Y_N\rangle,\qquad
 k_N(t)=\langle r_N,e^{-tK_N}r_N\rangle\ge0.
\]
精确块分解给出
\[
 \boxed{\rho_N'(t)=-d_N\rho_N(t)
                 +\int_0^t k_N(t-s)\rho_N(s)\,ds.}
 \tag{B5.11}
\]
正号来自这里的可逆耗散约定。\(k_N\) 完全单调，但正交半群没有被称作 Markov 半群。

令 \(M_N(s)=\int_0^\infty e^{-st}k_N(t)\,dt\)。Schur 补恒等式是
\[
 R_N(s)=\int_0^\infty e^{-st}\rho_N(t)\,dt
       =\frac1{s+d_N-M_N(s)},\qquad 0\le M_N(s)\le d_N.
 \tag{B5.12}
\]
沿全部足够大的实尺度，存在与 \(N\) 无关的正数 \(T_*,c_*^{\rm mem},p_*\)，使
\[
 \int_0^{T_*}k_N(t)\,dt\ge c_*^{\rm mem}d_N,\qquad
 M_N(0)\ge p_*d_N,\qquad
 \int_0^\infty\rho_N(t)\,dt\ge\frac1{(1-p_*)d_N}.
 \tag{B5.13}
\]
可取 \(p_*=k_*^2/(4\nu C_3)\le1/4\)，其中
\(C_3=(1+6\tanh\beta_c)^2\)。主稿给出固定微观时间的常数及对每个 \(s\ge0\) 一致成立的 resolvent 下界。

### 5.1 一个比强本征函数失败更直接的二点后果

利用对 \(s\) 的一致下界，在 \(s=zd_N\) 处取值，任意固定 \(z>0\) 都有
\[
 \boxed{
 \liminf_{N\to\infty}
 \int_0^\infty e^{-z\tau}\rho_N(\tau/d_N)\,d\tau
 \ge\frac1{z+1-p_*}>\frac1{z+1}.}
 \tag{B5.14}
\]
因为 \(0\le\rho_N\le1\)，主导收敛排除了任何子列上几乎处处趋于 \(e^{-\tau}\)。原静态四阶矩界还给出两时间乘积的一致可积性，故原平稳源过程在此裸时钟下也不能有单位方差、单位速率 OU 的有限维极限。

这个结论的范围很窄而明确：它排除指定时钟和指定速率的标量指数闭合。另一个速率、另一个时钟、修正后的观测或具有记忆的高斯过程都未被排除。对空间高斯场的一般线性动力学，宽源的自相关本来也可以是多个指数的叠加，故 B5.14 不是一个静态非高斯证书。

### 5.2 真正缺失的量处在更小阶

归一化正交力 \(\widehat R_N=r_N/\|r_N\|_2\) 与上节的 \(X_N\) 在 \(L^2\) 中渐近相同，因而也趋于独立的标准高斯。可是非高斯缺陷位于更小的耦合阶：
\[
 \frac{E[\widehat R_N(Y_N^3-3Y_N)]}{\alpha_N}
 =D_N+O(N^{-1/2}),\qquad
 \alpha_N=\frac{d_N}{\|r_N\|_2}\asymp\sqrt{d_N}\to0.
 \tag{B5.15}
\]
这来自已审的精确旧恒等式与本批局部平均率。领先的独立性只令分子趋零；除以 \(\alpha_N\) 后的符号和幅度仍然未知。研究下一步应针对这个剩余阶，而不是再次把原始力范数大当作非高斯性的证据。

## 6. Ward 接触：原题幂次范围内的显式误差与有限程 no-go

为得到正确空间位移接触，定义
\[
 s_x=\frac{\sigma_x-m_x}{1-m_x^2},\qquad
 A_j(x)=\frac{\sigma_{x+e_j}-\sigma_{x-e_j}}2,\qquad
 \rho_j(x)=s_xA_j(x).
\]
精确条件恒等式为
\[
 \boxed{E[\rho_j(x)F]=E[A_j(x)\delta_xF].}
 \tag{B5.16}
\]
未除以 \(1-m_x^2\) 的原始力乘子会产生另一个局部接触因子，不能直接替换。

令
\[
 Q_{a,j}(g)=a^{-1}\sum_xg(ax)\rho_j(x).
\]
对题面的任意固定 \(c>0,\Delta_\sigma\in(1/2,1)\)，任意固定实 Schwartz \(g,f_1,\ldots,f_n\) 及 \(F\in C_b^2(\mathbb R^n)\)，本批证明
\[
 \begin{aligned}
 E[Q_{a,j}(g)F(\Phi_a(f_1),\ldots,\Phi_a(f_n))]
 ={}&-\sum_k E[
       \Phi_a(D_j^a(gf_k))
       \partial_kF(\Phi_a(f_1),\ldots,\Phi_a(f_n))]
 \\ &+O(a^{2-2\Delta_\sigma}),
 \end{aligned}
 \tag{B5.17}
\]
其中 \(D_j^a h(u)=[h(u+ae_j)-h(u-ae_j)]/(2a)\)。

证明是实际单自旋端点处的二阶 chord 估计和格点求和分部。余项幂次恰由
\[
 a^{-1}\,a^{6-2\Delta_\sigma}\,a^{-3}
 =a^{2-2\Delta_\sigma}
\]
产生，不需要先假设自旋标度极限。题面的 \(\Delta_\sigma<1\) 正好使其消失。这里只得到 scalar pullback 的局部平移作用，尚无异常维数项、trace/improvement、dilation 或特殊共形恒等式。

### 6.1 为什么逐配置有限程流不能实现这个方程

局部 Ising 函数有唯一有限 Walsh 展开
\(q=\sum_B q_B\sigma_B\)。主稿证明：\(q\) 是某些有限程局部流的空间散度，当且仅当每个有限点集平移轨道上的系数和均为零，包括常数轨道。

把 \(s_0\) 的完整七点展开代入该判据，可证明对每个有限 affine 乘子
\[
 A=b+\sum_{z\in K}c_z\sigma_z
\]
和每个 \(0<\beta<\infty\)，
\[
 \boxed{
 s_0 A\in\sum_i(\tau_{e_i}-I)\mathcal A_{\rm loc}
 \quad\Longleftrightarrow\quad A=0.}
 \tag{B5.18}
\]
候选流允许任意非线性和任意固定有限程，\(K\) 也没有预先固定半径。七次、八次和六次项所在的平移轨道依次消去所有系数。有限能量把固定局部函数的几乎处处恒等式提升为逐配置恒等式。

一个简短周期见证是只翻转 \(e_1,e_2,-e_2\) 三个自旋：
\[
 \sum_x\rho_1(x)
 =-\tfrac12(1-e^{-4\beta})^2<0,
\]
而周期散度的总和必须为零。有限矩阵秩检查只校准了这个通用证明，没有用有限半径枚举代替所有有限支撑的命题。

该 no-go 不排除连续极限中的应力张量。在忽略接触、只保留远处相关函数的 null-field 商空间中，\(\rho_j\) 本身已经等于零；不能将这个商空间与逐配置空间散度商混同。

### 6.2 接触项有独立的发散高斯部分

\(\rho_j(x)\) 与 \(\rho_k(y)\) 在 \(|x-y|_1>1\) 时严格正交，虽不独立。条件奇偶子格上的五次 Walsh 分量给出
\[
 \operatorname{Var}\sum_xh_x\rho_j(x)
 \ge\kappa_\rho\sum_xh_x^2,\qquad
 \kappa_\rho=\frac{\sinh^8(2\beta)}{16}
                    \operatorname{sech}^{10}(6\beta)>0.
\]
原临界自由态的晶格对称性和条件中心化 CLT 进而给出
\[
 a^{3/2}\sum_xg(ax)\rho_j(x)
 \Longrightarrow N(0,\lambda_\rho\|g\|_2^2),\qquad
 \lambda_\rho\ge\kappa_\rho.
 \tag{B5.19}
\]
Ward 主稿的结论覆盖任意有限 Schwartz 家族、三个向量分量和全部混合矩。该接触白噪声也与任何存在的题面自旋极限独立，矩因子化仍需对应自旋矩的统一控制。

因此 \(a^{5/2}Q_{a,j}(g)\) 有非退化高斯极限，而非零 \(g\) 的 \(Q_{a,j}(g)\) 本身不紧。非紧性由 CLT 的缩小区间概率推出，未从方差发散单独推断。B5.17 的正确接触作用与这个大噪声可以同时存在，故接触恒等式本身还不能给出可收敛的应力散度。

### 6.3 Hodge 修复：存在精确非局部流，但其领先部分仍是高斯接触变换

局部 no-go 后的一个正向补充来自空间平移的 Hodge 分解。令 \(U_i\) 是原 \(L^2(\mu)\) 上的坐标平移，定义
\[
 DK=\sum_i(U_i-I)K_i,\qquad
 D^*F=((U_i^{-1}-I)F)_i,\qquad
 \mathsf E=DD^*.
\]
这里 \(\mathsf E\) 是空间平移 Laplacian，与上节热浴生成元 \(H\) 不同。对每个 \(j\)，[contact-hodge](../work/contact-hodge.md) 完整证明
\[
 \boxed{
 J_{\cdot j}=\lim_{\delta\downarrow0}
    D^*(\mathsf E+\delta I)^{-1}\rho_j
 \ \text{在 }L^2(\mu)^3\text{ 中存在},\qquad DJ_{\cdot j}=\rho_j.}
 \tag{B5.20}
\]
Ward 场有限程协方差产生有界谱密度 \(P_j(k)\ge\kappa_\rho>0\)，且无零频原子。于是
\[
 \sum_i\|J_{ij}\|_2^2
 =\int_{[-\pi,\pi]^3}\frac{P_j(k)}{\varepsilon(k)}
                  \frac{dk}{(2\pi)^3}<\infty,
 \qquad \varepsilon(k)=2\sum_i(1-\cos k_i).
\]
关键是三维低频积分 \(\int |k|^{-2}dk\) 有限。标量势本身涉及 \(\int |k|^{-4}dk\)，并不属于 \(L^2\)；构造没有先引入这个不存在的随机变量。

这个 \(J\) 是全部 \(L^2(\mu)^3\) 解中的唯一最小范数者。其他任何解都等于 \(J\) 加一个与之正交的无散度流，而且这份正交分解在每个共同谱投影上成立。故纵向谱代价
\[
 \frac{P_j(k)}{\varepsilon(k)}
 \sim\frac{\lambda_\rho}{|k|^2}
\]
不能通过增加横向流消去。对小球 \(B_r\)，每个解至少承担
\[
 \sum_i\|\mathsf P(B_r)K_i\|_2^2
 \ge\frac{\lambda_\rho}{2\pi^2}r+o(r).
\]
特别地，三个流分量不可能都具有绝对可和的中心化自协方差。这个谱结论与逐配置有限程 no-go 的适用条件不同，不能互相替代。

补充还严格控制了非 Schwartz 核尾：先用 Ward 的一致指数界把 score 求和扩展至 \(\ell^2\)，再通过 Poisson 求和核算实际测试系数。对 \(a^{5/2}\sum g_{ij}(ax)U_xJ_{ij}\)，对应的 score 系数满足
\[
 \|h_a\|_2\le C_g,\qquad \|h_a\|_\infty\le C_ga^{3/2}.
\]
非零 aliases 和低频 \(|k|^{-1}\) 奇性都被显式控制。因此在全实网格上，任意有限 Schwartz 测试家族及全部混合矩收敛到
\[
 \mathcal J_{ij}=-\partial_i(-\Delta)^{-1}\mathcal W_j,
 \qquad \sum_i\partial_i\mathcal J_{ij}=\mathcal W_j,
 \tag{B5.21}
\]
其中 \(\mathcal W_j\) 是强度 \(\lambda_\rho\) 的独立白噪声。该补充只声明有限测试家族结论，没有额外宣称强 \(\mathcal S'\) 收敛。

这给出了原配置上的精确非局部修复，未构造局部应力张量。其领先高斯极限仍与任何存在的目标自旋极限独立。若希望从该修复得到原共形理论所需的张量，必须说明应该保留什么接触信息、如何产生适当的局部性与紧性，以及非高斯自旋在何种次领先关联中进入。

## 7. 研究组织、来源与失败保留

本批由 root 负责定量局部平均及综合，cluster_compensation 负责空间簇符号，effective_memory 负责条件高斯力与闭型记忆，lattice_ward 负责接触与局部代数。初始候选包括概率信息投影、条件 score、Mori 正交动力学与 Boolean 平移商；按可落到原模型的证据调整投入，未假设 Swendsen–Wang 临界谱隙或直接采用形式随机 PDE。

所有四份主证明均完成非作者全文审阅：

- [FK 审阅](../msg/cluster-compensation-review.md)：root；包括 primary 空间输入、正锥联合矩和无条件符号误差。
- [局部平均审阅](../msg/local-noise-review.md)：lattice_ward；包括 signed 红外通道、全实尺度权和与翻转率因子。
- [高斯力与记忆审阅](../msg/effective-memory-review.md)：cluster_compensation；包括强 \(\mathcal S'\) 的连续性定理、无界压缩域，以及新增裸时钟推论。
- [Ward 审阅](../msg/lattice-ward-review.md)：effective_memory；包括全有限支撑 no-go、条件 Bessel 常数、原题余项幂次和 CLT 非紧通道。

另有 [Hodge 补充审阅](../msg/contact-hodge-review.md)，由 root 重建全部静态谱、每个谱集的最小代价、\(\ell^2\) 扩展、aliases、矩控制和 continuum 符号。作者在冻结期间补入候选流先中心化和慢自旋源固定网格 \(\ell^1\) 的两处范围说明；已纳入最终审阅，不需要数值检验。

root 对两个条件中心化分支提供了奇偶子格 Hoeffding 简化；分支间也讨论了通用 Stein 结构。这些协作在审阅中公开记录，没有被包装成互不知情的独立发现。Ward 特有的代数和接触证明、原始力特有的谱和记忆证明均由非作者重建。主稿 PASS 状态后的纯链接修改有 [精确字节运输记录](../msg/status-005.md)。

### 7.1 文献采用范围

- Aizenman–Duminil-Copin–Sidoravicius，arXiv:1311.1937v3：重新核对 §1.4 与 §3.3 的红外二次型、零模和自由态通道；原临界连续性等输入的完整历史审阅保留在旧批次。
- Aizenman–Duminil-Copin，arXiv:1912.07973v4：采用 §5 的维数无关 MMS 和滑动尺度红外估计，未采用四维高斯性。作者与 root 分别阅读 Theorem 5.6 的推导，并在主稿与审阅中保留 Gaussian 积分及尺度换元因子的核算。截图工具只返回文本标记，未宣称视觉核查。
- Lebowitz 1972 的作者存档：读取 §I Lemma 1，作为 FKG 坐标振荡比较的来源；所需完整消项证明在本批主稿中。
- Comets–Janžura 1998 与 Deb 2025：用于条件中心化 CLT 的先例与范围核对。前者只读出版社摘要与元数据，后者读取相关定理和假设；都未作为本批 CLT 黑箱。
- Biermé–Durieu–Wang，arXiv:1706.09326v1：采用广义随机场的 Lévy 连续性定理。Theorem 2.3、等价的 5.1、所需 Borel/拓扑条件及 §5 证明经过独立核对。
- Mori 1965：出版社记录与摘要用于投影记忆的来源归属。这里的闭型域、正号与 Schur 计算全部写出，不从 Hamiltonian 约定移植符号。
- Hongler–Kytölä–Viklund 2022：核对 Definition 3.1、Remark 3.2、Definition 3.3 的局部场/null-field 区别，没有移植二维 Virasoro 或应力定理。Dantchev–Krech 的 Casimir 文章只作有限范围的物理构造比较，不作证明前提。

确切版本、链接、阅读者、读取区间、旧依赖和文件摘要见 [source-005](../input/source-005.json)。本批只读了平等 unit 3.3.8 batch04、3.3.9 batch04 和 3.3.4 batch23 的完整总结作方向协调；没有采用这些总结中的新定理，也没有把总结阅读写成底层证明审计。

### 7.2 不再追加无证据的检验

三份新增精确 checker 各运行一次，结果均保存；非作者静态审阅程序和输出，没有重复运行旧扫描：

| 检查 | 一次运行范围 | 保存结果 |
| --- | --- | --- |
| [cluster_compensation.py](../check/cluster_compensation.py) | 972 个 FK 分区、20,478 个条件颜色配置、3,888 个秩尾、1,944 个三角、2,916 个条件高阶矩检查；另有正包络和正锥字典 | [JSON](../check/cluster_compensation.json) |
| [effective_memory.py](../check/effective_memory.py) | 80 个 score 多项式、3,520 个端点展开、12 个 Schur 值及界、20 个记忆 Taylor 恒等式、一个有符号系数反例 | [JSON](../check/effective_memory.json) |
| [lattice_ward.py](../check/lattice_ward.py) | 384 个七点 score、1,152 个方向缩减、26 列/1,086 轨道行的精确秩、三翻转见证、二维 raw 候选消项 | [JSON](../check/lattice_ward.json) |

参数是明确的有理 \(\tanh J\)，没有把它们称作 \(\beta_c\) 的数值。无穷体积和全实尺度命题依赖书面证明。局部平均只需分析证明，没有为它添加重复实现的数值测试。

保留的失败包括：用高力范数推出非高斯性；把 signed Stein 系数当正密度；由有限簇符号尾推出 \(ES_4\to0\)；由 leading Gaussian force 推出无记忆动力学；用 ordinary Leibniz 导子替代 Boolean 差分；忽略 score 的条件方差修正；把 null-field 与逐配置散度混同。更强的偶局部观察 \(G^2\) 比较没有完成，也未被误报为反例。

## 8. 下一步的具体数学对象

对非高斯性，优先级最高的两个接口是：

1. **空间簇尾的进一步约束。** B5.3 已证明 Gaussian 分支不能由任何固定数量的簇颜色耗尽方差；每个固定秩之外须保留正的集体尾方差，单个簇权重仍可能全部趋零。接下来要证明真实三维 FK 几何不允许相应的质量/方差抵偿，或给出有定量内容的相对差额。单纯增加固定探针数而没有统一常数，不会自动完成这一步。
2. **去掉 leading force 后的三次投影。** B5.15 把精确 \(D_N\) 放在 \(\alpha_N\asymp\sqrt{d_N}\) 阶的条件相关中。需要控制这一阶的符号和振幅，或把它与已经可用的固定磁脉冲缺口连接起来。领先白噪声极限和固定正记忆份额都不能独自支付这个量。

对共形性，正确接触已给出一个无需先验临界幂律的微观起点。剩余工作要同时处理接触噪声、可接受的流或张量代表、紧性、旋转极限和 trace/improvement。局部散度 no-go 规定了一个具体构造类的边界；不能把它提升为对所有连续应力构造的否定。

Hodge 补充进一步给出可实际使用的非局部代表，并证明其不可消去的纵向高斯谱成本。下一步不能只对它再做一次形式 inverse Laplacian：需要从原模型证明一个保留正确接触、又满足目标局部张量要求的修正或商空间结构。

工作保存采用自身目录中的新增文件和当前索引，旧批次的证明、审阅、实验以及未提交缓存均保留。发布只在新读取的远端树上覆盖声明过的 unit 文件，并使用非 force 的 expected-parent 更新；若出现并发前移，保留并检查新树后再接续。实际提交和论坛动作在独立 publication receipt 中记录。
