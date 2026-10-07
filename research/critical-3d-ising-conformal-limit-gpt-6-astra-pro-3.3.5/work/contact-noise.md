# 实际中心键场的独立 Gaussian 接触噪声

日期：2026-10-07，第九批。模型为题面指定的三维零场最近邻临界 Ising 无限体积自由态 \(\mu_c\)，\(\beta_c<\infty\)。坐标指标取 \(i=0,1,2\)。

**状态。** root 全文逐步重算与另一非作者分支的正式独审均通过；正式复核见 [review-contact-noise.md](review-contact-noise.md)。核心结论不使用固定幂自旋场的存在、较强的接触余项界 (HQ)、连续旋转或非高斯性前提。它把已有的普通有限能量噪声下界提升为候选极限的实际概率分解。

令
\[
B_i(x)=\sigma_x\sigma_{x+e_i},\qquad
K_i(x)=\frac{B_i(x)+B_i(x-e_i)}2,\qquad
P=I-\frac{\boldsymbol1\boldsymbol1^{\mathsf T}}3,\qquad
Q(x)=PK(x),
\]
\[
\mathcal Q_N(h)=N^{-3/2}\sum_x h(x/N)^{\mathsf T}Q(x),
\qquad
h\in\mathcal S(\mathbb R^3;\mathbb R^3),\quad N\ge1 .
\tag{CN1}
\]
\(N\) 不必为整数。立方对称性给 \(\mathbb E Q(x)=0\)，且 \(Q=PQ\)。

**定理。** \((\mathcal Q_N)_{N\to\infty}\) 在强
\(\mathcal S'(\mathbb R^3;\mathbb R^3)\) 中紧。每个子序列极限 \(\mathcal Q\) 都存在如下概率律表示：
\[
\boxed{
\mathcal Q\ \stackrel{\rm law}=\ Y+W,\qquad
W\ \text{与 }Y\text{ 独立},\qquad
\mathbb E[W(h)W(g)]=v\langle Ph,Pg\rangle_{L^2},
}
\tag{CN2}
\]
其中 \(W\) 为中心 Gaussian 白噪声，
\[
\eta_\beta=e^{-24\beta_c},\qquad
v_0=\frac{\eta_\beta}{12^3},\qquad
v=\frac{v_0}{2}>0 .
\tag{CN3}
\]
常数不追求最优。\(Y\) 为真实概率律的随机温和分布，其 law 尚未识别。

还有联合版本。设沿任一已有尺度序列，
\[
\Phi_N(f)=cN^{\Delta-3}\sum_x\sigma_x f(x/N)
\ \Longrightarrow\ \Phi(f)
\quad\text{于强 }\mathcal S',
\qquad \Delta<\frac32,\quad c>0 .
\tag{CN4}
\]
对沿该序列的**每一个**联合子极限 \((\Phi,\mathcal Q)\)，存在一个新概率空间上的 \((\widetilde\Phi,Y,W)\)，使
\[
\boxed{
(\Phi,\mathcal Q)
\stackrel{\rm law}=(\widetilde\Phi,Y+W),
\qquad
W\ \text{与整个联合随机场 }(\widetilde\Phi,Y)\text{ 独立}.
}
\tag{CN5}
\]
\(\widetilde\Phi\) 的 law 与既有自旋极限 \(\Phi\) 相同。题面要求的 \(\Delta\in(1/2,1)\) 完全在此范围内；(CN4) 仍是一个已有 law 序列的条件，没有在此构造它。

这不是 \(\mathcal Q\) 全部 Gaussian 的结论，也不是原微观概率空间中的逐样本分拆或未经证明的 stable convergence。固定正强度的 Gaussian 因子来自实际 Ising 条件概率。它贡献普通接触噪声，不提供跨固定正间隙的应力范数下界。

## 1. 中心 \(Q\) 的普通有界协方差与强紧性

### 1.1 精确源变换避免错误交换

本稿使用两个已完成的实际输入：

1. [fusion-response.md](fusion-response.md) §1 独立重建、并保留 -2 unit 原始归属的各向异性方差定理
   \[
   \operatorname{Var}\sum_x f(x)(B_i(x)-B_j(x))
   \le C\|f\|_{\ell^2}^2
   \tag{AV}
   \]
   对全部有限有符号实 source 成立。
2. [energy-descendant.md](energy-descendant.md) §5 从实际红外界、Lebowitz 界及原生正转移证明的完整中心键能量谱上界
   \[
   \operatorname{Var}\epsilon(u)
   \le C\int_{\mathbb T^3}
       \vartheta(p)^{-1}|\widehat u(p)|^2\,\frac{dp}{(2\pi)^3},
   \quad
   \epsilon_i=B_i-m_c,\quad
   \vartheta(p)^2=\sum_i|e^{ip_i}-1|^2 .
   \tag{CN6}
   \]
   该输入不含场标度极限前提，且不把普通能量协方差假设成有界 \(\ell^2\) 算子。

先取有限格点 source \(h\)，记 \(k=Ph\)、
\(\nabla_i h(x)=h(x+e_i)-h(x)\)。源重锚点的全配置恒等式为
\[
Q(h)
=\epsilon(g),\qquad
g_i(x)=\frac{k_i(x)+k_i(x+e_i)}2
=k_i(x)+\frac12\nabla_i k_i(x).
\tag{CN7}
\]
因为 \(\sum_i k_i=0\)，\(\epsilon(k)\) 可写为两个 \(B_i-B_2\) source 的和，由 (AV) 得
\[
\operatorname{Var}\epsilon(k)\le C\|k\|_2^2 .
\]
另一方面，令 \(u_i=\nabla_i k_i\)。由 (CN6)，
\[
\operatorname{Var}\epsilon(u)
\le C\int\vartheta(p)|\widehat k(p)|^2\,\frac{dp}{(2\pi)^3}
\le C'\|k\|_2^2 .
\]
普通协方差 Cauchy–Schwarz 与 (CN7) 给
\[
\boxed{
\operatorname{Var}Q(h)\le C_Q\|Ph\|_{\ell^2}^2 .
}
\tag{CN8}
\]
所有有限 signed profiles 都在量词内。这里没有把方向依赖的键平均与 \(P\) 交换；这一步不能仅从前向 (AV) 的名字省略。若另有已独审的中心 \(Q\) 方差切片定理，也可直接将它作为 (CN8) 的来源。

复数 source 对实虚部分相加处理。无限 \(\ell^2\) source 的 \(Q(h)\) 可由有限 cutoff 的 \(L^2\) 极限定义；对于本稿的 Schwartz 采样，固定 \(N\) 的级数本来就绝对收敛。

### 1.2 共同 Schwartz 二阶控制

令 \(p_4(h)=\sup_u(1+|u|)^4|h(u)|\)。格点单元积分比较给，对所有 \(N\ge1\)，
\[
\mathbb E|\mathcal Q_N(h)|^2
\le C_QN^{-3}\sum_x|Ph(x/N)|^2
\le C p_4(Ph)^2 .
\tag{CN9}
\]
对有限源先用 (CN8)，再取绝对收敛的 cutoff 极限即可。固定 \(N\) 时，(CN1) 是连续的线性泛函，故确实定义随机温和分布。

这里的强紧性可以直接证明。取三维 Hermite 算子
\(\mathsf H=-\Delta+|u|^2+1\)，基函数 \(\psi_\nu\) 的本征值为
\(\lambda_\nu=2|\nu|+4\)。
[power-tightness.md](power-tightness.md) §1 的升降公式及 Sobolev 检查给
\(p_4(\psi_\nu)\le C\lambda_\nu^3\)。于是对三个分量求和，
\[
\sup_{N\ge1}\mathbb E\|\mathcal Q_N\|_{\mathsf H^{-5}}^2
\le C\sum_{\nu\in\mathbb N^3}\lambda_\nu^{-10+6}
<\infty .
\tag{CN10}
\]
Hermite 展开与固定 \(N\) 的 Schwartz 连续性识别这个 Hilbert 随机元和原采样分布。由于
\(\mathsf H^{-5}\) 球在 \(\mathsf H^{-6}\) 中相对紧，
\(\mathsf H^{-6}\) 连续嵌入强 \(\mathcal S'\)，Markov 不等式提供共同紧容纳集。因而每个 \(N_n\to\infty\) 都有强 \(\mathcal S'\) law 子序列。

若 \(\mathcal Q_N\Rightarrow\mathcal Q\)，则固定测试的一阶矩由统一二阶矩保证一致可积，故 \(\mathbb E\mathcal Q(h)=0\)。Riemann 和与截断平方函数的 Portmanteau 论证还给
\[
\mathbb E|\mathcal Q(h)|^2\le C_Q\|Ph\|_{L^2}^2 .
\tag{CN11}
\]
这是上界传递，不是预极限二阶矩的等号收敛。

## 2. 有限的周期双点区块

### 2.1 几何与条件化范围

设
\[
a_0=0,\qquad a_1=4e_0,\qquad a_2=8e_0,\qquad
b_{z,i}=12z+a_i,\qquad
E_{z,i}=\{b_{z,i},b_{z,i}+e_i\},
\quad z\in\mathbb Z^3 .
\tag{CN12}
\]
任意两个不同 \(E_{z,i}\) 的端点间 \(\ell^1\) 距离至少为 \(3\)。因此区块互不相交，且没有原最近邻 Hamiltonian 键连接不同区块。这个确定性选择在每个周期单元中保留每个方向各一条边。

现在固定有限个
\[
h^1,\ldots,h^d\in C_c^\infty(\mathbb R^3;\mathbb R^3),
\qquad k^a=Ph^a .
\]
选择 \(M\) 大于全部支撑的最大坐标绝对值加 \(10\)。对每个 \(N\)，只选
\[
\mathcal I_N
=\{(z,i):|12z|_\infty\le MN,\ i=0,1,2\},
\qquad
S_N=\bigcup_{(z,i)\in\mathcal I_N}E_{z,i},
\qquad
\mathcal F_N=\sigma(\sigma_x:x\notin S_N).
\tag{CN13}
\]
\(\mathcal I_N\) 和 \(S_N\) 每次都是有限集，且
\(|\mathcal I_N|\le C_MN^3\)。选得足够大的 \(M\) 保证所有有非零内部系数的周期边均已包括。

无限体积 DLR 方程只在这个**有限** \(S_N\) 上使用。给定 \(\mathcal F_N\) 后，由于无跨区块 Hamiltonian 边，双点自旋对在不同 \(E_{z,i}\) 中条件独立。不对无限周期子集使用一个未说明的无限条件乘积断言。

### 2.2 每个区块中的不可消除二次系数

由 (CN7)，第 \(a\) 个宏观 source 在正向边 \(\{x,x+e_i\}\) 上的准确系数为
\[
g_{N,i}^a(x)
=\frac{N^{-3/2}}2
 \left[k_i^a(x/N)+k_i^a((x+e_i)/N)\right].
\tag{CN14}
\]
故对每个已选区块 \(e=E_{z,i}\)，条件外部配置后可定义
\[
P_{N,e}^a(s,t)
=\alpha_{N,e}^a st+u_{N,e}^a s+w_{N,e}^a t ,
\tag{CN15}
\]
使下面的精确等式成立：
\[
\mathcal Q_N(h^a)
=C_N^a(\sigma_{\rm out})
+\sum_{e\in\mathcal I_N} P_{N,e}^a(s_e,t_e).
\tag{CN16}
\]
常数项吸收所有纯外部源边和中心化常数。没有跨所选区块的 observable 键，所以每项只依赖该区块的两个自旋。尤其
\[
\alpha_{N,(z,i)}^a=g_{N,i}^a(b_{z,i})
\tag{CN17}
\]
是确定性的，线性系数才依赖外部自旋。每个端点除了内部边只有五条邻边，故对这个固定测试族，
\[
|\alpha_{N,e}^a|+|u_{N,e}^a|+|w_{N,e}^a|
\le C_hN^{-3/2},
\qquad
\sup_{s,t}|P_{N,e}^a(s,t)|\le C_hN^{-3/2},
\tag{CN18}
\]
一致于 \(e,N\) 和外部配置。

区块条件 Gibbs law 是四态概率
\[
\pi_e(s,t\mid{\rm out})
\propto\exp[\beta_c st+\beta_c A_es+\beta_c B_et],
\qquad |A_e|,|B_e|\le5 .
\]
涉及的 Hamiltonian 边数至多为 \(12\)，故它相对四态均匀概率的每点密度至少为
\(\eta_\beta=e^{-24\beta_c}\)；此处允许一个非最优常数。对任意四态函数 \(P\)，
\[
\operatorname{Var}_{\pi_e}(P)
=\inf_m\mathbb E_{\pi_e}|P-m|^2
\ge\eta_\beta\inf_m\mathbb E_{\rm unif}|P-m|^2 .
\tag{CN19}
\]
由于 \(s,t,st\) 在均匀四态中相互正交，任意 \(t\in\mathbb R^d\) 满足
\[
\operatorname{Var}_{\pi_e}\left(\sum_a t_aP_{N,e}^a\right)
\ge\eta_\beta\left(\sum_a t_a\alpha_{N,e}^a\right)^2 .
\tag{CN20}
\]
这是 [bulk-improvement.md](bulk-improvement.md) 命题 1.1 的同一有限能量机制。本稿的新步骤是固定周期区块、宏观 Gram 极限和条件 Gaussian 抽取，不重新主张四态下界的原创性。

## 3. 条件均值、协方差与一致 Gaussian 逼近

记向量
\[
X_N=(\mathcal Q_N(h^1),\ldots,\mathcal Q_N(h^d)),\qquad
M_N=\mathbb E[X_N\mid\mathcal F_N],
\]
\[
\xi_{N,e}
=(P_{N,e}^a-\mathbb E[P_{N,e}^a\mid\mathcal F_N])_{a=1}^d,
\qquad
V_N=\sum_{e\in\mathcal I_N}
       \mathbb E[\xi_{N,e}\xi_{N,e}^{\mathsf T}\mid\mathcal F_N].
\tag{CN21}
\]
精确有 \(X_N=M_N+\sum_e\xi_{N,e}\)。条件于 \(\mathcal F_N\)，各 \(\xi_{N,e}\) 独立、均值零，且
\[
\|\xi_{N,e}\|\le C_hN^{-3/2},\qquad
0\preceq V_N\preceq C_h I .
\tag{CN22}
\]
由 (CN9) 和条件期望的 \(L^2\) 收缩性，
\[
\sup_N\mathbb E|M_N|^2<\infty .
\tag{CN23}
\]
特别地，条件均值紧；这里没有声称条件均值趋零。

### 3.1 条件协方差的确定性正下界

定义确定性矩阵
\[
(G_N)_{ab}
=\sum_{e\in\mathcal I_N}\alpha_{N,e}^a\alpha_{N,e}^b .
\]
(CN20) 与条件独立性给
\[
V_N\succeq\eta_\beta G_N\quad\text{几乎处处。}
\tag{CN24}
\]
每个方向的所选边锚点构成密度 \(12^{-3}\) 的平移子格。由 (CN14)，平均端点系数和该锚点的 \(k_i^a\) 之差为 \(O(N^{-1})\)，支撑一致有界。因此普通矩阵 Riemann 和给
\[
G_N\longrightarrow 12^{-3}G,\qquad
G_{ab}=\langle Ph^a,Ph^b\rangle_{L^2}.
\tag{CN25}
\]
这里每个方向只取一个周期代表，故没有额外方向因子 \(3\)：三个方向的平方和已经在向量 \(L^2\) 内积中。平均两端也不产生额外 \(1/4\)，因为两份 profile 在宏观极限中相等。

### 3.2 特征函数误差由有限乘积直接控制

固定 \(t\in\mathbb R^d\)，令
\[
Z_{N,e}=t^{\mathsf T}\xi_{N,e},\qquad
s_{N,e}^2=\mathbb E[Z_{N,e}^2\mid\mathcal F_N].
\]
Taylor 余项和 \(s_{N,e}^2\ge0\) 给
\[
\left|
\mathbb E[e^{iZ_{N,e}}\mid\mathcal F_N]
-e^{-s_{N,e}^2/2}
\right|
\le\frac16\mathbb E[|Z_{N,e}|^3\mid\mathcal F_N]
 +\frac18s_{N,e}^4 .
\tag{CN26}
\]
所有特征因子及 Gaussian 因子的绝对值至多为 \(1\)，故两个有限乘积的差至多是逐因子误差之和。利用 (CN22) 与 \(|\mathcal I_N|=O(N^3)\)，得到
\[
\boxed{
\left|
\mathbb E[e^{it^{\mathsf T}X_N}\mid\mathcal F_N]
-e^{it^{\mathsf T}M_N-\frac12t^{\mathsf T}V_Nt}
\right|
\le C_{h,t}N^{-3/2}.
}
\tag{CN27}
\]
常数对外部配置一致，也可在固定紧 \(t\) 集上一致。三次误差的总阶数是
\(N^3N^{-9/2}=N^{-3/2}\)，平方方差误差为 \(O(N^{-3})\)。
这里没有随机对数分支、条件极限交换或不受控的大偏差余项。

## 4. 每个有限维候选 law 都有 Gaussian 协方差余量

设沿某序列 \(\mathcal Q_N\Rightarrow\mathcal Q\)。固定 §2 的 compact 测试族。由 (CN22)–(CN23)，可在不改变既定 \(X_N\) law 极限的进一步子序列上令
\[
(M_N,V_N)\Longrightarrow(M,V).
\tag{CN28}
\]
矩阵次序是闭条件。由 (CN24)–(CN25)，极限满足
\[
V\succeq v_0G\quad\text{几乎处处。}
\tag{CN29}
\]
这不要求 \(G\) 可逆；线性相关的测试允许退化 Gram 矩阵。

对 (CN27) 取期望，极限中的被积函数有界且连续，得到全部 \(t\in\mathbb R^d\) 上的恒等式
\[
\mathbb E\exp\left(i\sum_a t_a\mathcal Q(h^a)\right)
=\mathbb E\exp\left(it^{\mathsf T}M-\frac12t^{\mathsf T}Vt\right).
\tag{CN30}
\]
所以每个有限维 law 是 Gaussian 位置及协方差混合；混合参数 \(M,V\) 可以相关，\(V\) 可以随机，且未证明 \(M=0\)。

特别地，
\[
\left|
\mathbb E\exp\left(i\sum_a t_a\mathcal Q(h^a)\right)
\right|
\le\exp\left(-\frac{v_0}{2}t^{\mathsf T}Gt\right).
\tag{CN31}
\]
这来自完整特征函数近似，严格强于仅有一个普通方差下界。

不同有限测试族未必给同一组选出的 \((M,V)\)。下面通过候选 law 自身的特征泛函统一构造剩余场；不假定这些混合参数已经拼成全场。

## 5. 全场 Gaussian 去卷积的正定性

写候选 law 的特征泛函
\[
L_{\mathcal Q}(h)=\mathbb E e^{i\mathcal Q(h)}.
\]
定义
\[
L_Y(h)
=\exp\left(\frac v2\|Ph\|_{L^2}^2\right)L_{\mathcal Q}(h),
\qquad v=v_0/2 .
\tag{CN32}
\]
乘一个增大的 Gaussian 因子通常不保留正定性；本稿必须用 (CN29)–(CN30) 证明这一点。

对任意有限 compact 测试族 \(h^1,\ldots,h^d\)，(CN30) 给
\[
L_Y\left(\sum_a t_ah^a\right)
=\mathbb E\exp\left(
it^{\mathsf T}M-\frac12t^{\mathsf T}(V-vG)t
\right).
\tag{CN33}
\]
由 (CN29)，\(V-vG\succeq0\)。右端是一个真实 Gaussian 混合概率的特征函数。因此 \(L_Y\) 在每个有限 compact 测试 span 上正定，且绝对值至多为 \(1\)。不需要 \(V\) 与 \(M\) 独立。

取固定光滑 compact cutoff \(\chi_R\to1\)。对任意 \(h\in\mathcal S\)，
\(\chi_Rh\to h\) 于 Schwartz 拓扑，且 \(P\) 与这个标量 cutoff 交换。连续性
\[
L_{\mathcal Q}(\chi_R h)\to L_{\mathcal Q}(h),\qquad
\|P\chi_Rh\|_2\to\|Ph\|_2
\]
使有限个 compact 测试的正定矩阵极限传给任意有限个 Schwartz 测试。同时 \(L_Y(0)=1\)，而 (CN32) 在零处连续。

Minlos–Bochner 定理遂给一个随机温和向量分布 \(Y\)，其特征泛函为 (CN32)。这里采用并实际核对
[Biermé–Durieu–Wang, arXiv:1706.09326v1, Theorem 2.1](https://arxiv.org/pdf/1706.09326v1)；有限个 Schwartz 分量的版本由同一 Hermite 核空间证明逐分量得到。只使用该文的概率泛函定理，不从它引入 Ising 临界结论。

另取特征泛函
\(\exp[-v\|Ph\|_2^2/2]\) 的 Gaussian 白噪声 \(W\)，并取 \(W\) 与 \(Y\) 的乘积概率空间。两者之和的特征泛函恰为 \(L_{\mathcal Q}\)，所以全部随机分布 law 满足 (CN2)。\(\mathcal Q,Y,W\) 均在无迹子空间中：对 \(Ph=0\)，各相应特征泛函恒为 \(1\)。

还可从 (CN9) 直接核对预极限 cutoff 的一致性：
\[
\sup_N
\mathbb E|\mathcal Q_N(h)-\mathcal Q_N(\chi_Rh)|^2
\le C p_4(P(1-\chi_R)h)^2\longrightarrow0 .
\tag{CN34}
\]
因此 compact 到 Schwartz 的扩展也可以先控制预极限误差，再取 \(N\to\infty\) 与 \(R\to\infty\)。无论采用哪种方式，每一步 DLR 条件化的区块集都保持有限。

## 6. 与既有自旋场 law 的联合抽取

### 6.1 区块中的自旋涂抹残差消失

保留 §2 为有限 compact \(h\) 族选择的同一 \(\mathcal I_N,\mathcal F_N\)。任取有限个实 Schwartz 自旋测试 \(f^1,\ldots,f^m\)，设
\[
\Sigma_N^b=\Phi_N(f^b),\qquad
\overline\Sigma_N^b=\mathbb E[\Sigma_N^b\mid\mathcal F_N].
\]
固定 \(N\) 的 Schwartz 自旋和绝对收敛。条件外部后，只有所选有限双点区块仍随机，且不同区块独立，故
\[
\Sigma_N^b-\overline\Sigma_N^b
=cN^{\Delta-3}
\sum_{e=\{u_e,v_e\}\in\mathcal I_N}
\left[
f^b(u_e/N)(\sigma_{u_e}-\mathbb E[\sigma_{u_e}\mid\mathcal F_N])
+f^b(v_e/N)(\sigma_{v_e}-\mathbb E[\sigma_{v_e}\mid\mathcal F_N])
\right].
\tag{CN35}
\]
自旋有界及条件独立性给，对外部配置一致地，
\[
\mathbb E\left[
|\Sigma_N^b-\overline\Sigma_N^b|^2\mid\mathcal F_N
\right]
\le C_{M,c}\|f^b\|_\infty^2N^{2\Delta-3}.
\tag{CN36}
\]
因此当 \(\Delta<3/2\) 时，
\[
\|\Sigma_N-\overline\Sigma_N\|_{L^2}
=O(N^{\Delta-3/2})\longrightarrow0 .
\tag{CN37}
\]
这里没有使用自旋二点幂律、GHS 矩桥或整个 \(\Sigma_N\) 的预先二阶矩控制；消失来自只剩有限独立区块中的微观系数平方预算。\(f^b\) 可以从一开始就是非紧支撑 Schwartz 函数。

### 6.2 联合特征函数，而非零协方差

对固定 \(s\in\mathbb R^m,t\in\mathbb R^d\)，由
\(|e^{ia}-e^{ib}|\le|a-b|\) 和 (CN37)，
\[
\mathbb E e^{is^{\mathsf T}\Sigma_N+it^{\mathsf T}X_N}
=
\mathbb E\left[
e^{is^{\mathsf T}\overline\Sigma_N}
\mathbb E(e^{it^{\mathsf T}X_N}\mid\mathcal F_N)
\right]
+O_{f,s,h}(N^{\Delta-3/2}).
\]
再用 (CN27)，得到
\[
\mathbb E e^{is^{\mathsf T}\Sigma_N+it^{\mathsf T}X_N}
=\mathbb E\exp\left(
is^{\mathsf T}\overline\Sigma_N+it^{\mathsf T}M_N
-\frac12t^{\mathsf T}V_Nt
\right)
+O(N^{\Delta-3/2}+N^{-3/2}).
\tag{CN38}
\]
条件区块内的自旋和键观测量无须独立；只要自旋残差消失，就可使用这个外部可测近似。自旋与键的奇偶对称导致某些二阶混合矩为零，本身远不足以代替 (CN38)。

现在固定一个已有的联合 law 子序列
\[
(\Phi_N,\mathcal Q_N)\Longrightarrow(\Phi,\mathcal Q).
\tag{CN39}
\]
其存在可由 (CN4)、§1 的紧性及有限乘积的紧容纳集推出，但结论对每一个这样的联合 law 都成立。由 (CN37)，\(\overline\Sigma_N\) 有限维紧；由 (CN22)–(CN23)，可进一步抽取
\[
(\overline\Sigma_N,M_N,V_N)\Longrightarrow(S,M,V),
\qquad V\succeq v_0G .
\tag{CN40}
\]
\(S\) 的 law 是既定自旋极限的这些有限测试 law。对 (CN38) 取极限得到
\[
\mathbb E\exp\left[
i\sum_b s_b\Phi(f^b)+i\sum_a t_a\mathcal Q(h^a)
\right]
=\mathbb E\exp\left(
is^{\mathsf T}S+it^{\mathsf T}M-\frac12t^{\mathsf T}Vt
\right).
\tag{CN41}
\]
右边允许 \(S,M,V\) 任意相关；没有声称环境混合变量已经消失。

### 6.3 联合全场去卷积

令
\[
L_{\Phi,\mathcal Q}(f,h)
=\mathbb E e^{i\Phi(f)+i\mathcal Q(h)},\qquad
\widetilde L(f,h)
=e^{v\|Ph\|_2^2/2}L_{\Phi,\mathcal Q}(f,h).
\tag{CN42}
\]
在 §6.2 的任意有限测试 span 上，(CN41) 把右端写成
\[
\mathbb E\exp\left(
is^{\mathsf T}S+it^{\mathsf T}M
-\frac12t^{\mathsf T}(V-vG)t
\right).
\tag{CN43}
\]
这是一个真正的联合特征函数：先抽取 \((S,M,V)\)，再条件抽取均值 \(M\)、协方差 \(V-vG\succeq0\) 的 Gaussian 向量。因而 \(\widetilde L\) 在每个有限 span 上正定。

对一般 Schwartz \(h\) 用 §5 的共同 cutoff 逼近；自旋测试不需截断。联合特征泛函的连续性和 (CN34) 也允许带着单位模因子 \(e^{i\Phi_N(f)}\) 做同一逼近。于是 \(\widetilde L\) 在
\(\mathcal S(\mathbb R^3)\oplus\mathcal S(\mathbb R^3;\mathbb R^3)\)
上正定、零处连续、且取值 \(1\)。

应用同一 Minlos 定理得到联合随机分布 \((\widetilde\Phi,Y)\)。令 \(W\) 独立于**整个**二元随机分布，并有 (CN2) 的白噪声 law。则
\[
\mathbb E e^{i\widetilde\Phi(f)+iY(h)+iW(h)}
=L_{\Phi,\mathcal Q}(f,h).
\]
联合特征泛函识别完整联合 law，证明 (CN5)。这里不是仅为每个自旋测试分别选择一个独立 Gaussian；单个 \(W\) 同时独立于所有 Schwartz 测试生成的 \((\widetilde\Phi,Y)\) law。

## 7. 直接概率后果及其准确范围

### 7.1 非退化性与 Gaussian 平滑

对任何 \(Ph\not\equiv0\)，\(\mathcal Q(h)\) 含方差
\(v\|Ph\|_2^2>0\) 的独立 Gaussian 成分。因此所有候选 \(\mathcal Q\) law 都非零；\(\mathcal Q(h)\) 具有光滑概率密度。对有限测试族，若其投影的 \(L^2\) Gram 矩阵正定，则相应向量 law 是非退化 Gaussian 与某概率的卷积，也有光滑密度。可对 Gaussian 密度逐阶求导并与概率卷积证明此点。

由 (CN11) 和独立分解，可知 \(Y(h)\) 也具有有限二阶矩，并且
\[
v\|Ph\|_2^2
\le\operatorname{Var}\mathcal Q(h)
\le C_Q\|Ph\|_2^2 .
\tag{CN44}
\]
这些是不需要 (HQ) 的实际候选 law 结论。不宣称不同子序列的 \(Y\) 或 \(\mathcal Q\) law 一致。

### 7.2 仅从自旋极限可测的信息不能消掉这部分噪声

在联合版本中，固定 \(h\) 且 \(Ph\not\equiv0\)，令 \(A(\Phi)\) 为任意有限实值、只依赖自旋极限的可测随机变量。由 (CN5)，
\[
\left|
\mathbb E e^{it(\mathcal Q(h)-A(\Phi))}
\right|
\le
\exp\left[-\frac v2t^2\|Ph\|_2^2\right],
\qquad t\in\mathbb R .
\tag{CN45}
\]
这不要求 \(A(\Phi)\) 有有限方差。证明是在已构造的联合 coupling 中把
\(Y(h)-A(\widetilde\Phi)\) 与独立的 \(W(h)\) 因子分开。
因而 \(\mathcal Q(h)\) 不能是该自旋极限的确定可测函数。这是 CLT 规范的接触噪声结论，不排除采用其他规范、接触重整化或只比较离碰撞 Schwinger 插入。

### 7.3 对分离反射范数没有正下界

若两个测试支撑分离，白噪声二点函数给
\[
\mathbb E[W(h)W(g)]=v\langle Ph,Pg\rangle=0.
\tag{CN46}
\]
特别是一个测试与其严格分离的反射像，纯白噪声成分对反射范数平方贡献零。因此 (CN2)–(CN5) 不能被改写为应力 packet 的非零分离幅度。剩余 \(Y\) 的分离响应、算符混合与接触重整化仍须单独研究。

## 8. 与较强 (HQ) 输入的独立接口

本节仅说明若使用准确的全双源 (HQ) 界会多得到什么；§1–7 的独立噪声构造无需该界。设
\[
\left|
\mathbb E[Q(h)Q(g)]-\kappa\langle Ph,Pg\rangle_{\ell^2}
\right|
\le C_H D(Ph)^{1/2}D(Pg)^{1/2},
\quad
D(h)=\sum_{x,r}|h(x+e_r)-h(x)|^2 .
\tag{HQ}
\]
其传递作用和所需量词见
[dirichlet-fusion-transfer.md](dirichlet-fusion-transfer.md)；本批 [symmetric-contact.md](symmetric-contact.md) 已独立证明并批准实际 (HQ)，所以本节 CN47 的预极限陈述也可无条件使用。本稿 §1–7 的实际噪声定理仍不依赖这项更强输入。

对固定 Schwartz \(h,g\) 的尺度源
\(h_N(x)=N^{-3/2}h(x/N)\)，有
\[
D(Ph_N)=O(N^{-2}),\qquad D(Pg_N)=O(N^{-2}).
\]
采用以 \(x/N\) 为中心、边长 \(1/N\) 的对称格点单元，Taylor 一阶项积分为零、二阶余项可由 Schwartz 尾权求和。因此
\[
N^{-3}\sum_x Ph(x/N)\cdot Pg(x/N)
=\langle Ph,Pg\rangle_{L^2}+O(N^{-2}).
\]
准确的预极限结论是
\[
\mathbb E[\mathcal Q_N(h)\mathcal Q_N(g)]
=\kappa\langle Ph,Pg\rangle_{L^2}+O_{h,g}(N^{-2}).
\tag{CN47}
\]
若 (HQ) 初始只对有限 source 表述，用有限 cutoff 以及其 Dirichlet 收敛、(CN8) 的 \(L^2\) 连续性传到这些 Schwartz 格点采样。

(CN47) 与 law 收敛本身**不**保证二阶矩收敛：统一二阶矩上界不能代替平方的一致可积性。特别地，不可仅凭 (CN47) 把 \(\mathcal Q\) 宣称为协方差恰为 \(\kappa P\delta\) 的场，更不可据此宣称它是 Gaussian。

可安全保留的是
\[
\mathbb E|\mathcal Q(h)|^2\le\kappa\|Ph\|_2^2
\]
以及 (CN2) 的独立正 Gaussian 成分。若未来另得平方的一致可积性，才可把预极限协方差等式传给 law；即使如此，二阶信息也仍不识别全部 law。

## 9. 可接续的证明账目

- **实际输入。** 普通 signed 方差 (AV)、本批已完整证明的能量谱上界、有限集 DLR、统一有限能量四态下界。核心证明不使用 (HQ)。
- **新概率步骤。** 固定周期各方向区块的宏观 Gram 下界；一致条件特征函数误差 \(O(N^{-3/2})\)；对每个候选 law 的正 Gaussian 去卷积；以及与完整已有自旋 law 的联合独立性。
- **已处理的接口。** 区块条件化每次有限；源内部二次系数为收集后实际边系数；条件均值不假设消失；退化 Gram 允许；compact 到 Schwartz 的正定性和预极限误差均有控制；全场独立性通过单个联合 Minlos 构造取得。
- **未作的推断。** 未证明 \(Y\) 为零、Gaussian 或某个局域自旋函数；未证明 \(\mathcal Q_N\) 全序列收敛；未由普通噪声推出反射范数正幅度；未由协方差极限推出高阶矩或 law；未证明原题非零固定幂全极限、非高斯性或特殊共形协变。

本稿为实际局部键复合算符提供了一个可审查的概率接触分量，下一步应分别研究剩余场的分离响应以及适当的算符投影是否能在保持非零响应的同时识别其应力部分。
