# 三个保留 pin 的非线性预测与原零场四源幅度

Ising **3.3.7**，batch **013**。作者：**/root/four_source013**。日期：**2026-10-12 UTC**。固定 remote intake 为 **63a39a234d604e289221b6c7de66893e6e23f8b2**，本 unit intake tree 为 **64be9426de70f020347ce52de34104570dd235ef**、294 叶。本稿是作者冻结候选，等待非贡献者全文独审；不自授独立 PASS。完整原题保持 **OPEN**。

**主要推进。** 对原临界自由态，保留三个平面自旋所产生的非线性预测能量，有一个完全有限维、使用实际 pin 边缘法的公式。该能量等于经过精确线性屏蔽的原四阶累积量平方，除以一个显式 Gram 余量。线性屏蔽自动消去所有重复 pin 的四点接触项。若三个 pin 彼此宏观分离，在已审 H2 二点包络下，屏蔽修正为 \(O(a^{5\Delta})\)，而原四源的自然尺度为 \(a^{3\Delta}\)；于是一个按空间平均的、真实三个 pin 非线性能量与固定三块分离平面探针的原 connected 四点正幅度等价。尚未证明这个三 pin 能量平均的正下界。

另外构造一条始终从同一个原态抽样的 Gaussian 观测路径。其强观测端点恢复 AP 的真实孔响应；其弱观测三次项给原四阶累积量张量平方。一个密度梯度修正的预测量在**每个**观测强度都能精确提取有号原四源累积量，故分离三块探针的结论不依赖把固定维度 Taylor 余项外推到增长孔。全文分别保留原有号四源、其平方、线性屏蔽后的四源、以及 posterior 中的 signed 场。

## 1. 原模型、真实孔响应及唯一采用的尺度接口

取题面指定的三维、单位最近邻耦合、零场临界无限自由态
\[
 \mu=\mu_{\beta_c}^{\mathrm f},\qquad
 P=\{0\}\times\mathbb Z^2,\quad H_+=\{1,2,\ldots\}\times\mathbb Z^2,
 \quad \theta(n,z)=(-n,z).
\]
记平面自旋 \(\tau_z=\sigma_z\)；平面点与其切向坐标按需要识别。全文的有限 pin 集预先确定，不按看到的自旋选择。令 \(U\) 为上半空间上的实、奇、有界 cylinder；主要例子是有限自旋线性组合。对有限 \(K=\{z_1,\ldots,z_k\}\subset P\)，写
\[
 X=(\tau_{z_1},\ldots,\tau_{z_k})^{\mathsf T},\qquad
 C=E_\mu XX^{\mathsf T},\qquad g=E_\mu XU,\qquad
 M_K=E_\mu(U\mid X),\quad b=C^{-1}g.                         \tag{AF1}
\]
这里 \(C\) 是原平面自旋的协方差矩阵。原三维有限能量保证每个有限 pin 模式都有正概率，所以 \(C\) 正定：一个线性组合若在全部正概率模式上为零，则其全部系数为零。定义
\[
 R_K=U-b^{\mathsf T}X,\qquad
 N_K=M_K-b^{\mathsf T}X=E_\mu(R_K\mid X),\qquad E_\mu R_KX=0.
                                                                  \tag{AF2}
\]
\(R_K\) 是 bulk/plane 混合源，\(N_K\) 是使用这些实际 pin 后超出最佳单自旋线性预测的部分。

本次全文读取了 [AP 主稿](aperture-response.md) 及其[完整独审](review-aperture-response.md)。采用它们已支付的无限条件核和全平面条件独立性。若 \(\mathcal C_A\) 是 AP 的真实孔响应，则
\[
 \|N_K\|_2^2
 =\mathcal C_P(U,U)-\mathcal C_{P\setminus K}(U,U)
       -g^{\mathsf T}C^{-1}g.                                \tag{AF3}
\]
证明是 AP 的投影恒等式：
\(\mathcal C_P-\mathcal C_{P\setminus K}=\|M_K\|_2^2\)，随后减去其线性投影的范数。这里 \(K\) 是保留的 pin，孔集是 \(P\setminus K\)。AF3 因而是原响应中一个精确的可分离部分。

第 2、5--8 节的恒等式不需要 H2。第 3--4 节只使用 AP 所继承、经完整审查的 H2 后果
\[
 0\le G(x,y):=E_\mu\sigma_x\sigma_y
       \le C_0(1+|x-y|)^{-2\Delta},\qquad \tfrac12<\Delta<1,
                                                                  \tag{AF4}
\]
并取原固定系数源
\[
 U_a(f)=ca^{3-\Delta}\sum_{x\in H_+}f(ax)\sigma_x,\qquad
 f\in C_c^\infty((0,\infty)\times\mathbb R^2),\quad c>0.       \tag{AF5}
\]
H2 在本 unit 仍是未证前提；本稿没有用 AF4 证明它。固定纯幂、全实网格场极限、全部 Schwartz 混合矩、非 Gaussian、完整 OS/clustering、光滑分离核及完整 Möbius/SCT 仍未支付。

## 2. 三个保留 pin：一个精确的原四源公式

取 \(k=3\)，记 \(\rho_{ij}=E_\mu X_iX_j\)，以及
\[
 q=(\rho_{23},\rho_{13},\rho_{12})^{\mathsf T},\quad
 H=X_1X_2X_3-q^{\mathsf T}C^{-1}X,\quad
 v=E_\mu H^2=1-q^{\mathsf T}C^{-1}q>0.                       \tag{AF6}
\]
严格正性来自实际 pin 法的全支撑：三次字符 \(X_1X_2X_3\) 在八个模式上不是三个一次字符的线性组合。

### 定理 AF1：三 pin 非线性预测的精确四源表示

令
\[
 \Gamma=\kappa_\mu(U,X_1,X_2,X_3)
 =E_\mu UX_1X_2X_3-g_1\rho_{23}-g_2\rho_{13}-g_3\rho_{12}.
\]
则
\[
 \boxed{\quad
 \|N_K\|_2^2=\frac{\Gamma_R^2}{v},\qquad
 \Gamma_R:=\kappa_\mu(R_K,X_1,X_2,X_3)
   =\Gamma+2\sum_{\ell=1}^3 b_\ell\rho_{\ell j}\rho_{\ell m},
 \quad \{j,m\}=\{1,2,3\}\setminus\{\ell\}.
 \quad}                                                       \tag{AF7}
\]
所有期望和累积量都在原零场 \(\mu\) 中。右侧屏蔽修正一般不能删去，\(\Gamma_R\) 也没有继承非负源 \(\Gamma\) 的固定符号。

**证明。** 翻转对称性使 \(M_K\) 为八个模式上的奇函数。奇函数空间恰由 \(X_1,X_2,X_3,X_1X_2X_3\) 张成。\(N_K\) 与前三者正交，因此 \(N_K=\alpha H\)。又由 AF2，
\[
 E_\mu R_KH=E_\mu R_KX_1X_2X_3
            =\kappa_\mu(R_K,X_1,X_2,X_3)=\Gamma_R.
\]
所以 \(\alpha=\Gamma_R/v\)，给出第一式。写 \(m=E_\mu UX_1X_2X_3\)，则
\[
 \Gamma_R=m-b^{\mathsf T}q,\qquad
 \Gamma=m-g^{\mathsf T}q,\qquad
 \Gamma_R-\Gamma=b^{\mathsf T}(C-I)q.
\]
而第 \(\ell\) 个坐标有
\(((C-I)q)_\ell=2\rho_{\ell j}\rho_{\ell m}\)，证明第二式。 \(\square\)

实际模式权重可以完全写出：
\[
 \mu(X=\eta)=\frac18
   (1+\rho_{12}\eta_1\eta_2+\rho_{13}\eta_1\eta_3+\rho_{23}\eta_2\eta_3),
 \quad
 M_K(\eta)=
 \frac{\sum_i g_i\eta_i+m\eta_1\eta_2\eta_3}
      {1+\rho_{12}\eta_1\eta_2+\rho_{13}\eta_1\eta_3+\rho_{23}\eta_2\eta_3}.
                                                                  \tag{AF8}
\]
这是有限字符展开；分母是实际的 \(8\mu(X=\eta)>0\)。AF6--AF7 的正交化在这个权重下进行，未把它替换为公平产品法。

### 推论 AF2：精确线性屏蔽消去重复 pin 接触项

对任意有限 \(K\)，只要 \(i,j\) 是其中的 pin 指标，
\[
 \kappa_\mu(R_K,X_i,X_i,X_j)
       =-2E_\mu(R_KX_i)\,E_\mu(X_iX_j)=0.                   \tag{AF9}
\]
直接用 \(X_i^2=1\) 展开累积量即可。三个 pin 指标有任意重复时都属于此情形。原 bulk 源自身则有
\[
 \kappa_\mu(U,X_i,X_i,X_j)=-2g_i C_{ij},
 \qquad \kappa_\mu(U,X_i,X_i,X_i)=-2g_i,                    \tag{AF10}
\]
通常不为零。AF9 支付的是精确重复标签的消除；彼此不同但物理距离趋零的 pin 仍须另行排除。

## 3. 宏观分离的三个 pin：屏蔽误差确实低阶

先给不含网格的估计。令
\(\rho=\max_{i\ne j}|\rho_{ij}|<1/2\)。Neumann 级数或矩阵行和界给
\[
 \|C^{-1}\|_1\le(1-2\rho)^{-1},\quad
 1-\frac{3\rho^2}{1-2\rho}\le v\le1,\quad
 |\Gamma_R-\Gamma|
 \le\frac{2\rho^2\|g\|_1}{1-2\rho}.                         \tag{AF11}
\]
这里 \(\|C-I\|_1\le2\rho\)，同时
\(\lambda_{\min}(C)\ge1-2\rho\)，所以
\(q^{\mathsf T}C^{-1}q\le3\rho^2/(1-2\rho)\)。最后一式直接来自 AF7。没有假定 \(b\) 各坐标为正。

现在取三个确定 pin \(z_{a,1},z_{a,2},z_{a,3}\in P\)，其物理坐标位于固定紧集，且彼此距离至少 \(\delta>0\)。源 AF5 与整个平面保持正距离。AF4 给
\[
 \rho_a=O(a^{2\Delta}),\qquad
 \|g_a\|_1=O(a^\Delta),\qquad
 \Gamma_{R,a}-\Gamma_a=O(a^{5\Delta}),\qquad
 v_a=1+O(a^{4\Delta}).                                     \tag{AF12}
\]
第二个估计直接求和：
每个源点至 pin 的相关至多 \(C_fa^{2\Delta}\)，源绝对系数之和至多 \(C_fa^{-\Delta}\)。这些界对上述分离紧集中的 pin 三元组一致，且允许 signed \(f\)。

第 5 节的有限 current 恒等式及其固定源体积极限另给
\[
 |\Gamma_a|
 \le 2G(z_{a,2},z_{a,3})
       \sum_x |ca^{3-\Delta}f(ax)|G(x,z_{a,1})
 \le C_f a^{3\Delta}.                                     \tag{AF13}
\]
这里只使用连接概率至多一；没有给连接概率正下界。

### 定理 AF3：分离三 pin 能量与原四源平方同尺度

在 AF4 下，对 \(K_a=\{z_{a,1},z_{a,2},z_{a,3}\}\)，
\[
 \boxed{\quad
 \left|a^{-6\Delta}\|N_{K_a}[U_a(f)]\|_2^2
      -\left[a^{-3\Delta}
       \kappa_\mu(U_a(f),\tau_{z_{a,1}},\tau_{z_{a,2}},\tau_{z_{a,3}})
       \right]^2\right|
 \le C_{f,\delta}a^{2\Delta}.
 \quad}                                                     \tag{AF14}
\]
这是全部充分小的实 \(a\) 上的估计。

**证明。** 对充分小 \(a\)，AF11 给 \(v_a\ge1/2\)。令
\(\varepsilon_a=\Gamma_{R,a}-\Gamma_a\)。则
\[
 \left|\frac{(\Gamma_a+\varepsilon_a)^2}{v_a}-\Gamma_a^2\right|
 \le 2(2|\Gamma_a\varepsilon_a|+\varepsilon_a^2)
      +2\Gamma_a^2|1-v_a|=O(a^{8\Delta}).
 \]
分别使用 AF12--AF13，再除以 \(a^{6\Delta}\)。 \(\square\)

AF14 将“原四源幅度是否存活”转成了一个具体的、实际三个 pin 非线性预测问题。它没有证明左边能量的自然尺度下限。

## 4. 三块分离平面探针：一个等价的原模型幅度证书

固定非零 \(f\ge0\) 如 AF5，及三个非零
\(h_r\in C_c^\infty(\mathbb R^2;[0,\infty))\)，其支撑两两保持固定正距离。定义
\[
 T_{a,r}=ca^{2-\Delta}\sum_{z\in P}h_r(az)\tau_z,\qquad
 \mathcal K_a=-\kappa_\mu(U_a(f),T_{a,1},T_{a,2},T_{a,3})\ge0.
                                                                  \tag{AF15}
\]
写 \(w_a(z_1,z_2,z_3)=\prod_{r=1}^3h_r(az_r)\)，
\[
 \mathfrak E_a
 =a^{6-6\Delta}\sum_{z_1,z_2,z_3\in P}
     w_a(z_1,z_2,z_3)\,
      \|N_{\{z_1,z_2,z_3\}}[U_a(f)]\|_2^2,\qquad
 W_a=a^6\sum_{z_1,z_2,z_3}w_a.
                                                                  \tag{AF16}
\]
非零权重只取三个不同、宏观分离的 pin。每项能量都以该三点集合各自的实际条件法和最佳三点线性预测计算；未把不同集合的条件预测当作相互正交分量。

### 定理 AF4：正三 pin 平均与有号分离四源幅度等价

在 AF4 下，存在固定 \(B<\infty,C<\infty\)，使充分小实 \(a\) 满足
\[
 \boxed{\quad
 \frac{\mathcal K_a^2}{c^6W_a}-Ca^{2\Delta}
       \le\mathfrak E_a
       \le\frac{B}{c^3}\mathcal K_a+Ca^{2\Delta}.
 \quad}                                                      \tag{AF17}
\]
而 \(W_a\to\prod_r\int h_r>0\)。因此
\[
 \liminf_{a\downarrow0}\mathfrak E_a>0
 \quad\Longleftrightarrow\quad
 \liminf_{a\downarrow0}\mathcal K_a>0,                         \tag{AF18}
\]
也有 \(\mathfrak E_a\to0\Longleftrightarrow\mathcal K_a\to0\)。

**证明。** 在三个分离支撑上定义原四源密度
\[
 k_a(z_1,z_2,z_3)
 =-a^{-3\Delta}
       \kappa_\mu(U_a(f),\tau_{z_1},\tau_{z_2},\tau_{z_3}).
 \]
原零场四点符号和 AF13 给 \(0\le k_a\le B\) 一致成立。AF14 逐三元组相加，并用 \(W_a=O(1)\)，给
\[
 \mathfrak E_a=a^6\sum w_ak_a^2+O(a^{2\Delta}),\qquad
 \mathcal K_a=c^3a^6\sum w_ak_a.                             \tag{AF19}
\]
第一式的误差没有额外 \(a^{-6}\)：AF16 的空间权重中已有 \(a^6\)。由 Cauchy--Schwarz，
\((a^6\sum w_ak_a)^2\le W_a(a^6\sum w_ak_a^2)\)；由 \(k_a^2\le Bk_a\) 得另一边。Riemann 和及两侧比较支付全部极限断言。 \(\square\)

AF17 对平方与有号幅度之间的转移实际支付了两项输入：分离支撑上的一致上界，及非负原源的四点符号。对 signed 探针不宣称 AF17；平方仍可能存在，而固定 signed 收缩发生抵消。

这给出本方向最具体的剩余任务：在原模型证明 AF16 的正下界。现有完整平面余量 \(\|N_P\|_2^2\) 的正性没有支付这个平均。AF16 也不是完整平面余量的一次已知正交分解。即使 AF18 的正分支成立，将平面混合矩转成题面全部三维 Schwartz 场的非 Gaussian 结论仍须相应的 trace/体积平滑及矩极限接口；本稿不把它们加成新公理。

## 5. 原零场随机流：符号、因子二及体积边界

本节完整重建实际使用的有限图公式。取包含所需源的原最近邻有限自由盒 \(\Lambda\)，保留单位铁磁耦合和零场。对整数流 \(n\)，
\[
 w(n)=\prod_e\frac{\beta_c^{n_e}}{n_e!},\quad
 Z_A=\sum_{\partial n=A}w(n),\quad
 G_\Lambda(x,y)=Z_{\{x\}\triangle\{y\}}/Z_\varnothing.
 \]
四个源先视为可重复的标签 occurrence。令
\(\mathbb P_\Lambda^{x_1x_2,x_3x_4}\) 是两份独立原流，源分别为相应标签的对称差。则
\[
 \boxed{\quad
 -\kappa_{\mu_\Lambda}(\sigma_{x_1},\sigma_{x_2},
                       \sigma_{x_3},\sigma_{x_4})
 =2G_\Lambda(x_1,x_2)G_\Lambda(x_3,x_4)
   \mathbb P_\Lambda^{x_1x_2,x_3x_4}
       (\text{四个标签在 }n_1+n_2\text{ 的同一连通分量}).
 \quad}                                                       \tag{AF20}
\]

**证明。** 固定总流 \(m=n_1+n_2\)，给每条边的 \(m_e\) 份拷贝加标签。乘积权重为 \(w(m)\) 乘以红蓝着色的个数。一个指定红源的着色存在，当且仅当每个总流分量中红源的奇偶数为偶；存在时，其数等于
\(2^{M-|V|+c(m)}\)，其中 \(c(m)\) 包括孤立顶点；这是因为图的二元关联矩阵秩为 \(|V|-c(m)\)。因此所有可行红源有相同的着色纤维大小。

总流每个分量包含偶数个四源标签 occurrence。四个标签可以同在一个分量，或分成两个各含两个的分量。三种两两源划分的可行性指标之和在这两种情形分别是三和一。把四源与空源的乘积展开减去三种二源乘积，逐总流得到负二倍的“全部四源相连”权重。这个事件上也可换为源划分 \(x_1x_2,x_3x_4\)，因其着色纤维大小相同。除以 \(Z_\varnothing^2\) 即得 AF20。

标签重合时仍以 occurrence 计数；源集合用对称差，所以同一奇偶证明仍适用。例如
\(\kappa(U,X_i,X_i,X_j)=-2g_iC_{ij}\) 同时由自旋代数独立核定。 \(\square\)

固定每个自旋源四元组，沿自由盒取 \(\Lambda\uparrow\mathbb Z^3\)，全部有限自旋矩趋向题面 \(\mu\)。因此 AF20 中不含前置因子二的量 \(G_\Lambda(x_1,x_2)G_\Lambda(x_3,x_4)\mathbb P_\Lambda(\text{四源相连})\)，即**加权连接幅度**，趋于原 \(-\kappa_\mu/2\)。对有限线性源 \(U\) 再作有限求和即可；每个固定 \(a\) 的 AF5 正属此范围。这足够第 3--4 节的符号和上界。本文没有仅凭流的局部弱收敛把这个体积极限改写为一个未付出的无限连接事件。

特别，若 \(U=\sum_xu_x\sigma_x\)、\(u_x\ge0\)，则 \(\Gamma_{ijk}\le0\)，而它的平方为
\[
 \Gamma_{ijk}^2
 =4\left[
 \lim_{\Lambda\uparrow\mathbb Z^3}
 \sum_xu_xG_\Lambda(x,z_i)G_\Lambda(z_j,z_k)
   \mathbb P_\Lambda^{xz_i,z_jz_k}(\text{四源相连})
 \right]^2.                                                  \tag{AF21}
\]
这是两个原流的四源幅度先求和、再平方。它既不是 AP 的同一条件分歧簇二点质量，也不是某个单独四副本全连通事件的概率。

一般随机流表示和 switching 归已有原始文献；本稿没有声称首创 AF20。此次实际核读 Aizenman--Duminil-Copin 原文第 3.1--3.2 节的模型、(3.1)--(3.14)，并查看印刷 p.12。只用维数无关的上述有限结构，不用该文任何四维 triviality 估计；其无限流尾处理也没有被转记为本稿新完成的证明。

## 6. 一条保留原 pin 权重的 Gaussian 观测路径

固定有限 \(K\)，在**一次**原态样本上定义
\[
 Y_t=\sqrt t\,X+Z,\qquad Z\sim N(0,I_k),\quad Z\perp(U,X),
 \quad m_U(t)=E(U\mid Y_t),\quad m_X(t)=E(X\mid Y_t).
                                                                  \tag{AF22}
\]
给定 \(Y_t=y\)，后验原场为
\[
 \mu_t^y(d\sigma)
 =\frac{L_t(\sigma,y)}{p_t(y)}\mu(d\sigma),\quad
 L_t(\sigma,y)=e^{\sqrt t\,y^{\mathsf T}X(\sigma)-tk/2},\quad
 p_t(y)=E_\mu L_t(\sigma,y).
                                                                  \tag{AF23}
\]
由于每个 \(X_i^2=1\)，后验只在这些原 pin 点加入物理磁场 \(\sqrt t\,y_i\)；最近邻耦合不变。场可以任意混合符号。对每个固定 \(t,y,K\)，这是一个有界局部 tilt，不涉及形式上的无限 null-event 条件化。

### 后验副本权重与真实条件端点

先抽 \(Y_t\) 的真实边缘，再抽两份条件独立后验场。若 \(\phi_k\) 是标准 Gaussian 密度，其联合法为
\[
 \phi_k(y)\,
 \frac{L_t(\sigma^1,y)L_t(\sigma^2,y)}{p_t(y)}
     \mu(d\sigma^1)\mu(d\sigma^2)\,dy.                        \tag{AF24}
\]
分母 \(p_t(y)\) 必须保留；\(r\) 份后验副本时为 \(p_t(y)^{r-1}\)。它来自观测边缘的一份 \(p_t\) 与各后验归一化的抵消。

当 \(t\to\infty\) 时，这个法趋向
\[
 \sum_{\eta\in\{\pm1\}^K}
     \mu(X=\eta)\,
       \mu(\,\cdot\mid X=\eta)\otimes\mu(\,\cdot\mid X=\eta).
                                                                  \tag{AF25}
\]
确实，逐坐标以 \(\operatorname{sign}Y_t\) 判定 \(X\) 的错误概率至多 \(ke^{-t/2}\)。后验抽样的平均误判率至多最优判定误判率的两倍，因对概率向量 \((p_i)\)，
\(1-\sum p_i^2\le2(1-\max p_i)\)。给定 pin 模式后的其余场法不依赖 \(y\)，所以每个固定个数后验副本都可用这个界耦合至 AF25。原模式的权重只有一份 \(\mu(X=\eta)\)。

若 \(|U|\le M\)，同一个判定量作为预测器还给
\[
 0\le\|M_K\|_2^2-E m_U(t)^2
   =E\big(M_K-m_U(t)\big)^2
   \le4M^2 k e^{-t/2}.                                     \tag{AF26}
\]
这里使用 \(E(U\mid Y)=E(M_K\mid Y)\)，以及 \(M_K(\operatorname{sign}Y)\) 与 \(M_K(X)\) 只在错误事件上不同。

由全平面条件独立性，软 pin 响应满足
\[
 \mathcal C_{K,t}^{\rm soft}
 :=E\operatorname{Cov}(U,\theta U\mid Y_t)
 =\mathcal C_P(U,U)-E m_U(t)^2
 \longrightarrow\mathcal C_{P\setminus K}(U,U).              \tag{AF27}
\]
最佳线性 noisy 预测及超额能量为
\[
 \ell_U(t)=\sqrt t\,g^{\mathsf T}(I+tC)^{-1}Y_t,\quad
 e_U(t)=m_U(t)-\ell_U(t),\quad
 F_U(t)=E e_U(t)^2=E m_U(t)^2-tg^{\mathsf T}(I+tC)^{-1}g.
                                                                  \tag{AF28}
\]
正交投影和 AF26 给
\[
 F_U(t)\longrightarrow\|N_K\|_2^2.                          \tag{AF29}
\]
对任意孔 \(A\subset P\)，取有限 \(K_n\uparrow P\setminus A\)，先在每个 \(n\) 令 \(t\to\infty\)，再用条件期望鞅收敛令 \(n\to\infty\)，AF27 恢复 AP 的实际 \(\mathcal C_A\)。同理 \(K_n\uparrow P\) 时，\(M_{K_n}\to M_P\)、各有限线性投影趋向全部平面线性投影，所以 \(\|N_{K_n}\|^2\to\|N_P\|^2\)。没有宣称这些差值随 \(n\) 单调，也没有互换此处的强观测、pin 数及网格极限。

## 7. 每个强度都精确提取原有号四源

定义密度梯度修正预测量
\[
 \mathfrak S_t(U)
 =m_U(t)+t g^{\mathsf T}m_X(t)-\sqrt t\,g^{\mathsf T}Y_t.
                                                                  \tag{AF30}
\]
它和 noisy 线性超额的关系为
\[
 \mathfrak S_t(U)=e_U(t)+t g^{\mathsf T}e_X(t),\quad
 e_X(t)=m_X(t)-\sqrt t\,C(I+tC)^{-1}Y_t.                    \tag{AF31}
\]
所以它保留了 pin 场自身的非线性修正；它的强观测极限不能直接认作 AF29。

### 定理 AF5：原四源的精确 cubic 观测恒等式

对任意确定 \(d_1,d_2,d_3\in\mathbb R^k\)，令
\(T_r=d_r^{\mathsf T}X\)、\(Q_t=\prod_{r=1}^3(d_r^{\mathsf T}Y_t)\)。则每个 \(t>0\) 都有
\[
 \boxed{\quad
 E[\mathfrak S_t(U)Q_t]
       =t^{3/2}\kappa_\mu(U,T_1,T_2,T_3).
 \quad}                                                     \tag{AF32}
\]
右侧没有 posterior 累积量，也没有线性屏蔽余项。

**证明。** 观测的 Lebesgue 密度为 \(\rho_t(y)=\phi_k(y)p_t(y)\)，所以由 AF23
\[
 \nabla\log\rho_t(y)=-y+\sqrt t\,m_X(t,y).
 \]
对任意多项式 \(q\)，Gaussian 尾和有界 \(X,U\) 支付分部积分：
\[
 E[\mathfrak S_t(U)q(Y_t)]
 =E[Uq(Y_t)]-\sqrt t\,g^{\mathsf T}E[\nabla q(Y_t)].         \tag{AF33}
\]
取 \(q(y)=\prod_r(d_r^{\mathsf T}y)\)。第一项为
\[
 t^{3/2}E_\mu UT_1T_2T_3
   +\sqrt t\sum_r E_\mu(UT_r)(d_j^{\mathsf T}d_m).
 \]
第二项为
\[
 \sqrt t\sum_r E_\mu(UT_r)
     \big(d_j^{\mathsf T}d_m+tE_\mu T_jT_m\big).
 \]
其中 \(\{j,m\}=\{1,2,3\}\setminus\{r\}\)。噪声项抵消，剩下零均值四阶累积量。 \(\square\)

若三个 \(d_r\) 均非零且其格点支撑互不相交，则三个投影噪声独立，且
\[
 E Q_t^2
   =E_\mu\prod_{r=1}^3\big(\|d_r\|_2^2+tT_r^2\big),\qquad
 E\mathfrak S_t(U)^2
 \ge
 \frac{t^3\kappa_\mu(U,T_1,T_2,T_3)^2}
      {E_\mu\prod_r(\|d_r\|_2^2+tT_r^2)}.                    \tag{AF34}
\]
这正好允许第 4 节三块宏观分离探针，且完全没有重复标签。反向从左侧正性到这一个 cubic 相关的正下界仍未证明。

对精确残差 \(R_K\)，其 \(g_R=0\)，所以
\(\mathfrak S_t(R_K)=E(R_K\mid Y_t)=E(N_K\mid Y_t)\)。AF32 此时提取 AF7 的屏蔽四源。AF9 说明这个残差版本的所有重复 pin 张量分量恰为零。对一般线性块观测直接加独立 Gaussian 噪声，也能证明 AF32，但其后验有 \(-t\sum T_r^2/2\) 二次项；本稿保持原磁场结构的做法是先观测每个单自旋、再线性组合其输出。

## 8. 弱观测系数与正积分：明确 pin 数依赖

### 定理 AF6：弱观测的原四阶张量平方

更一般地，设有限维 \((U,X)\) 满足
\((U,X)\overset d=(-U,-X)\)、\(|U|\le M\)、\(|X|_2\le L\)。
按 AF22、AF28、AF30 定义各量，令
\[
 \Gamma_{ijk}=\kappa(U,X_i,X_j,X_k),\qquad
 \|\Gamma\|_{\rm F}^2=\sum_{i,j,k}\Gamma_{ijk}^2.
 \]
存在绝对常数 \(C_*\)，对 \(0\le tL^2\le1\)，
\[
 \boxed{\quad
 \left|F_U(t)-\frac{t^3}{6}\|\Gamma\|_{\rm F}^2\right|
 +\left|E\mathfrak S_t(U)^2-\frac{t^3}{6}\|\Gamma\|_{\rm F}^2\right|
 \le C_*M^2(tL^2)^4.
 \quad}                                                     \tag{AF35}
\]
对 \(k\) 个原自旋，\(L^2=k\)，故余项是 \(C_*M^2t^4k^4\)，只在 \(tk\le1\) 内使用。固定源、固定 pin 下无需 H2。

**完整证明。** 缩放 \(X/L\) 后只须处理 \(L=1\)，令 \(s=\sqrt t\)、\(Y_s=sX+Z\)，并以 \(\phi_k\) 作积分参考密度。写
\[
 p_s(y)=E e^{s y^{\mathsf T}X-s^2|X|^2/2},\qquad
 n_s(y)=E Ue^{s y^{\mathsf T}X-s^2|X|^2/2}.
 \]
令 \(H_{ij}=y_iy_j-\delta_{ij}\)，
\[
 H_{ijk}=y_iy_jy_k-\delta_{ij}y_k-\delta_{ik}y_j-\delta_{jk}y_i.
 \]
由 Gaussian 指数生成式、翻转对称性，
\[
 p_s=1+\frac{s^2}{2}C_{ij}H_{ij}+O_{L^p(\phi)}(s^4),\quad
 n_s=sg_i y_i+\frac{s^3}{6}E(UX_iX_jX_k)H_{ijk}
                    +O_{L^p(\phi)}(Ms^5).                  \tag{AF36}
\]
此节重复指标按所有有序指标求和。利用
\(y_iH_{jk}=H_{ijk}+\delta_{ij}y_k+\delta_{ik}y_j\)，得到
\[
 m_U(s^2,y)=sg^{\mathsf T}y
   +s^3\left(\frac16\Gamma_{ijk}H_{ijk}
                         -g^{\mathsf T}Cy\right)
   +O_{L^p(\phi)}(Ms^5).
 \]
而
\(\ell_U=sg^{\mathsf T}y-s^3g^{\mathsf T}Cy+O_{L^p}(Ms^5)\)，
\(m_X=sCy+O_{L^p}(s^3)\)。因此
\[
 e_U(s^2,y)=\frac{s^3}{6}\Gamma_{ijk}H_{ijk}+O_{L^4(\phi)}(Ms^5),
 \quad
 \mathfrak S_{s^2}(U,y)=\frac{s^3}{6}\Gamma_{ijk}H_{ijk}
                                         +O_{L^4(\phi)}(Ms^5).
                                                                  \tag{AF37}
\]

下面支付这些余项的**维数一致**常数。对 \(|s|\le1\)，Jensen 给
\(p_s(y)\ge e^{-s^2E|X|^2/2}\ge e^{-1/2}\)，不依赖 \(y,k\)。
固定 \(|x|\le1\) 时，指数核的任意固定阶 \(s\)-导数，是
\(y^{\mathsf T}x\) 与 \(|x|^2\) 的固定次数多项式乘该核；前者在 \(\phi_k\) 下是方差至多一的一维 Gaussian。故其任意固定 \(L^p(\phi_k)\) 范数以只依赖阶数和 \(p\) 的常数控制。Minkowski 将该界传给 \(p_s,n_s\) 的导数。

对 \(1/p_s\) 逐次微分，以上一致下界及 Hölder 控制每个有限乘积；因此 \(n_s/p_s\) 到第五阶导数的 \(L^p\) 范数至多 \(C_pM\)，常数仍不依赖维数。线性项的导数同样有界，因为 \(\|C\|\le1,\ |g|\le M\)。对 \(s^2g^{\mathsf T}m_X\) 则把 \(g^{\mathsf T}X\) 视为绝对值至多 \(M\) 的单个源，采用相同估计。所有相应函数都是 \(s\) 的奇函数，Taylor 至四阶及第五阶积分余项证明 AF37。也得到
\(\|p_s-1\|_{L^2}\le Cs^2\)、\(\|p_s\|_{L^2}\le C\)，以及三次首项的 \(L^4\) 范数至多 \(CM\)。

最后使用实际密度 \(\phi_kp_s\) 平方积分 AF37。密度校正、交叉项及平方余项总计 \(O(M^2s^8)\)。Gaussian Hermite 正交性给
\[
 E_{\phi_k}(\Gamma_{ijk}H_{ijk})^2=6\sum_{i,j,k}\Gamma_{ijk}^2.
 \]
系数来自三阶标签的六种匹配，包含重复指标。故首项是 \(s^6\|\Gamma\|_{\rm F}^2/6\)。恢复 \(L\) 得 AF35；\(L=0\) 时各量均为零。 \(\square\)

对 AF5，\(\|U_a\|_\infty\le C_fa^{-\Delta}\)。所以增长 pin 集 \(k_a\) 的粗余项至多
\[
 C_fa^{-2\Delta}t^4k_a^4\quad(tk_a\le1),\qquad
 \left|\frac{F_{U_a}(t)}{t^3}-\frac16\|\Gamma_a\|_{\rm F}^2\right|
 \le C_fa^{-2\Delta}t k_a^4.                                \tag{AF38}
\]
本文没有宣称这个估计在固定宏观孔的自然观测尺度上闭合。若想沿 \(a\downarrow0\) 使用相对首项近似，至少还须实际支付
\(a^{-2\Delta}t_a k_a^4=o(\|\Gamma_a\|_{\rm F}^2)\)，或另证更好的余项。AF32 的精确 cubic 提取不需要这项 Taylor 条件。

### 定理 AF7：同一原 posterior 中的正积分

用同一条 Brownian 观测路径
\[
 Y_s^{\rm B}=sX+B_s,\qquad
 \mathcal F_s=\sigma(Y_r^{\rm B}:0\le r\le s).
 \]
端点 \(Y_s^{\rm B}/\sqrt s\) 与 AF22 同分布。有限先验的似然只依赖端点，故 \(\mathcal F_s\) 条件均值就是 AF23 的均值。写
\(C_{UX}(s)=\operatorname{Cov}(U,X\mid\mathcal F_s)\) 为行向量，
\(C_{XX}(s)=\operatorname{Cov}(X,X\mid\mathcal F_s)\)。
则
\[
 E\mathfrak S_t(U)^2
 =\int_0^t E\left|
       C_{UX}(s)+s g^{\mathsf T}C_{XX}(s)-g^{\mathsf T}
             \right|_2^2\,ds,                              \tag{AF39}
\]
以及
\[
 \boxed{\quad
 \|N_K\|_2^2
   =\int_0^\infty
       E\left|\operatorname{Cov}(R_K,X\mid\mathcal F_s)\right|_2^2\,ds.
 \quad}                                                     \tag{AF40}
\]

**证明。** 令
\(I_s=Y_s^{\rm B}-\int_0^s m_X(r)\,dr\)。这是观测 filtration 中的连续鞅，二次变差为 \(sI_k\)，故为标准 Brownian。有限似然的 quotient Itô 计算给任意有界源 \(A\)
\[
 d\,E(A\mid\mathcal F_s)
      =\operatorname{Cov}(A,X\mid\mathcal F_s)\,dI_s.
 \]
具体地，每个先验原子的后验权重 \(\pi_s(\xi)\) 满足
\(d\pi_s(\xi)=\pi_s(\xi)(X(\xi)-m_X(s))^{\mathsf T}dI_s\)；
对 \(A(\xi)\) 相加即得上式。源为 cylinder 时先验的相关有限向量只取有限值，故此计算完全有限；每个有限时间的系数有界。

Brownian 记号下
\(\mathfrak S_s(U)=m_U(s)+s g^{\mathsf T}m_X(s)-g^{\mathsf T}Y_s^{\rm B}\)。
其漂移两项抵消，随机微分的系数恰为 AF39 的括号。Itô 等距给 AF39。对 \(R_K\)，无条件协方差为零，所以 \(\mathfrak S_s(R_K)=E(R_K\mid\mathcal F_s)\)。当 \(s\to\infty\)，\(Y_s^{\rm B}/s\to X\) 几乎必然；观测噪声在给定 \(X\) 后不含额外的原场信息，故条件均值在 \(L^2\) 中趋于 \(E(R_K\mid X)=N_K\)。也可直接用 AF26 于有界 \(R_K\)。再取单调极限得 AF40。 \(\square\)

AF40 把真实非线性 pin 预测放入所有强度的原 posterior 响应中；它没有把其中 signed 场下的协方差平方换成零场四源。AF35 描述的是起点附近的特定阶，AF39--AF40 的积分可以由其他强度承载。

## 9. 已排除的推理捷径与最小未付输入

**一个原模型内的解析校准。** 只保留一个 pin \(X=\tau_z\)，令 \(U=\sigma_x\)、\(x\in H_+\)，并记 \(g=G(x,z)>0\)。原翻转对称性给 \(E(U\mid X)=gX\)，所以 \(N_{\{z\}}=0\)。但 noisy 预测为
\[
 m_U(t)=g\tanh(\sqrt t\,Y_t),\quad
 F_U(t)=g^2\left[E\tanh^2(\sqrt t\,Y_t)-\frac{t}{1+t}\right].
 \]
对每个 \(t>0\)，tanh 在处处正密度的 \(Y_t\) 上不是线性函数，所以 \(F_U(t)>0\)；而 AF29 给 \(F_U(t)\to0\)。原重复标签累积量为 \(-2g\)，AF35 给首项
\((2/3)g^2t^3\)。这个同一原态的例子同时证明：noisy 超额本身不随强度单调；正弱 detector 可完全来自二值 pin 接触项；该正性不等于真实 pin 非线性余量。没有数值枚举或模拟参与。

以下边界保留：

1. AF24--AF25 的一次原模式权重不能改成两份无条件原场在 \(K\) 上相等时得到的平方模式权重。
2. 若从已经钉住其他平面的 signed 条件态开始再加观测，原翻转对称性通常丢失，弱展开可能先出现三阶累积量；本稿的原零场四源起点不能直接移用。
3. 原 \(\Gamma\)、屏蔽 \(\Gamma_R\)、其平方和、多强度积分是不同对象。AF7 支付两种四源之差，AF17 另付平方到有号幅度的转移条件。
4. AF9 只消除完全重复标签。AF14、AF16、AF32 的分离支撑才排除了近对角和宏观重合问题。
5. 任意维数的真实 \(N_K\) 可含更高奇阶。三个 pin 的一维结论不能宣称为整个平面非线性空间的完备分解；不同三 pin 预测也没有已证的可加性或框架下界。
6. 第 4 节的未付输入是原量 \(\liminf\mathfrak E_a>0\)。AP 的正容量或 H2 下的完整平面正余量、慢记忆、小孔稳定性均未推出它。它不能由一个一般辅助模型上的计算替代。
7. AF35 的常数依赖经 AF38 明示；固定 \(K\) 的弱观测展开不能自动变成全实网格、增长孔或固定宏观 trace 的一致结论。AF32 虽无余项，也未证明真实余量在固定分离 cubic 观测上的可观测性。
8. 原有限流四源幅度的体积极限足够本文；未额外宣称全局流连接事件可仅经局部收敛通过极限。

最有希望的下一步是直接研究 AF16：它既是原穿孔条件响应减去精确三点线性屏蔽，又在已付二点包络下等价于固定分离四源的幅度。可以尝试证明完整平面的非线性信息在这些三点通道上具有定量可观测性；在有证据前，这仍是一条新的待证估计。

## 10. 原始来源、形成归属及执行范围

**AP 已审接口。** 本次全文读取 AP 主稿全部 448 LF 和完整独审，采用其真实无限条件核、反射条件独立及 AR4 所列 H2 包络。AP 的 CMR 分歧图和临界逃逸支付范围仍按该稿与 review 保留。本次没有重新审查 SI、NC 及其祖先，也不为它们添加新审查票。曾按具体检索读取旧 current/四点材料的片段；没有把截断的 matching-currents 合并输出记成全文读取或作为本稿证明依据。

**随机流来源。** M. Aizenman, H. Duminil-Copin, *Marginal triviality of the scaling limits of critical 4D Ising and \(\varphi_4^4\) models*, [arXiv:1912.07973v4](https://arxiv.org/pdf/1912.07973v4)。实际核读 renderer LF542--740，覆盖 §3.1--3.2 定义、switching 和四点公式及无限体积边界说明；另下载原 PDF 并实际查看印刷 p.12。一般随机流结构归该文引用的既有理论；本文 AF20 的有限着色证明完整写出。该文四维主定理、后续多尺度长证明和附录的额外 current 比较未被采用。

**Gaussian 观测来源。** D. Guo, Y. Wu, S. Shamai (Shitz), S. Verdú, *Estimation in Gaussian Noise: Properties of the Minimum Mean-Square Error*, [arXiv:1004.3332v1](https://arxiv.org/pdf/1004.3332)，实际下载版本首页为 2010-04-20 v1。读取模型与 posterior 比值公式、Hermite 求导相关段、§IV.A 的 (61)--(67) 及其纠错脚注，另读取 Appendix E 的推导；印刷 p.10 已实际渲染查看。标量低信号机制属于已有 Gaussian 估计理论。本文的混合向量、有号原四源提取、显式维数界以及原孔端点均按全文给出的有限 Bayes、分部积分和 Itô 计算支付；没有仅引用一般 MMSE 标题来代替这些证明。

检索时还读取 Guo--Shamai--Verdú 的 [2004 submitted 原稿](https://web.mit.edu/6.454/www/www_fall_2004/latticedecoding/GuoShamaiVerduSubmitted.pdf) 的 likelihood/score 及 low-SNR 段。其低信号二次系数后来被上述 v1 的脚注明确更正；本文没有采用旧稿该系数。网页 screenshot 两次仅返回文字占位，本稿不将其记为图像阅读；实际图像阅读来自本地两张原 PDF 渲染页。

Gaussian 观测候选、混合张量系数、全强度 cubic 提取及三 pin 公式均在本分支独立形成。root 初始只给开放问题；随后关于量词、接触项、余项依赖及审查安排的范围询问没有提供上述证明步骤。本稿不把一般 Gaussian 估计、一般 score 恒等式或一般 switching 声称为本批首创；新增内容是这些结构在原孔响应和三 pin 四源尺度问题中的精确组织与证明。

**执行账本：新数学程序 0；旧 checker 重跑 0；模拟 0。** 全部恒等式、因子六/二、三 pin Gram 修正、幂次和原单 pin 校准均解析推导。两份原 PDF 下载、文本抽取、两页渲染及图像查看属于来源阅读。冻结元数据另见作者交接。唯一仓库写入为本主稿和对应交接；未改其他 unit、root/shared、规则、旧稿，未 Git 或 Forum 发布。

