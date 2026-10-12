# 孔的非线性饱和、条件影响核与稀疏几何稳定性

Ising **3.3.7**，batch **013**。作者：`/root/hole_geometry013`。日期：**2026-10-12 UTC**。固定 intake main：**63a39a234d604e289221b6c7de66893e6e23f8b2**；own tree：**64be9426de70f020347ce52de34104570dd235ef**，294 叶。本文是待非贡献者全文独审的作者稿，不能自签 PASS。完整原题保持 **OPEN**。

**本批推进。** 真实正孔磁化势确有 GHS 意义的递减增量，但这种饱和不能直接授予孔预测方差一个次模容量公理。本稿找到另一个可支付的几何机制：原平面孔之间的单点条件影响，由一个明确的“只保留两孔”的原最近邻相关核支配；当该核在孔集上的行和小于一时，整块真实条件重采样的代价可按实际单孔代价相加，且不付出指数孔数常数。

在未证 H2 下，这使固定宏观区域内、格点间距约为 \(a^{-(1-\Delta)}\) 的稀疏孔网格，可同时擦除 \(\asymp a^{-2\Delta}\) 个点而保留全部既有非线性预测能量。还得到适当固定稀疏的一整条无限孔线，以及增长维数小于 \(2\Delta\) 的孔集的稳定性。它们均来自指定原临界态；仍不控制含 \(O(a^{-2})\) 点的连片宏观孔，也不证明非 Gaussian 或共形极限。

## 1. 对象、量词与已审输入

沿用题面及 [AP](aperture-response.md) 的原模型与记号：
\[
 \mu=\mu_{\beta_c}^{\mathrm f},\quad
 P=\{0\}\times\mathbb Z^2,\quad H_+=\{1,2,\ldots\}\times\mathbb Z^2,
 \quad\theta(n,z)=(-n,z),\quad H_-=\theta H_+,
 \quad\tau_z=\sigma_{(0,z)}.                                  \tag{HG1}
\]
孔集 \(A\subset P\) 是确定的，允许随网格变化；不根据当前自旋选择。写
\[
 \mathcal B=\sigma(\tau_P),\quad K=P\setminus A,\quad
 \mathcal B_A=\sigma(\tau_K),\quad Q_AY=E[Y\mid\mathcal B_A],
 \quad e_A(Y)=\|(I-Q_A)Y\|_2^2\quad(Y\in L^2(\mathcal B)).       \tag{HG2}
\]
起初允许有限 \(A\)；第 5 节支付无限孔的极限。对固定离面源
\[
 U_a(f)=ca^{3-\Delta}\sum_{x\in H_+}f(ax)\sigma_x,
 \quad f\in C_c^\infty((0,\infty)\times\mathbb R^2;\mathbb R),
 \quad c>0,\quad\tfrac12<\Delta<1,
 \quad M_a=E[U_a(f)\mid\mathcal B],                            \tag{HG3}
\]
定义 \(\operatorname{Cap}_{a,f}(A)=e_A(M_a)\)。AP 的真实条件反射结构给
\[
 e_A(M_a)=E\operatorname{Cov}(U_a(f),\theta U_a(f)\mid\mathcal B_A).
                                                                  \tag{HG4}
\]
因此本文估计的是原 bulk 跨面 connected 响应，不是另设二维模型的容量。

本次完整读取 AP 正文、[AP 完整独审](review-aperture-response.md)，采用其 AR1 的任意确定孔与任意已钉模式的唯一条件 Gibbs 核、AR8 的 HG4、AR26--AR27 的孔势比较以及 AR5/AR36 所绑定的 LS/NC 接口。另完整读取 [SI 正文](surface-influence.md) 和 [SI 完整独审](review-surface-influence.md)，采用 SI4、SI22、SI26--SI27：
\[
 \begin{split}
 &0\le G(x):=E_\mu\sigma_0\sigma_x\le C_G(1+|x|)^{-2\Delta},\\
 &E|D_zM_a|^2\le C_f a^{2\Delta+1}(1+|az|)^{-4\Delta},
 \quad D_zY=Y(\tau^{z,+})-Y(\tau^{z,-}),\\
 &e_{\{z\}}(Y)=\tfrac14E[v_z(D_zY)^2],\quad
 v_z=1-E[\tau_z\mid\tau_{P\setminus\{z\}}]^2\le1.             \tag{HG5}
 \end{split}
\]
前两项在本稿按 H2 采用。H2 指固定 \(c,\Delta\) 下，全部实网格 \(a\downarrow0\)、每对实光滑紧支撑 bulk 测试的二点协方差收敛到归一化 Riesz 核；它仍是原题中未证明的内容。幂包络、单孔平均增益不是原始临界模型的已知无条件指数定理。

AP 已核的非线性接口为
\[
 \begin{gathered}
 L_a=P_{\mathcal L}U_a(f),\quad N_a=M_a-L_a,\quad
 \|N_a\|_2^2\longrightarrow R_\Delta(f)>0\quad(f\ne0),\\
 Z_a=ca^{2-\Delta}\sum_zp_f(az)\tau_z,\quad
 \varepsilon_a=\|L_a-Z_a\|_2\longrightarrow0,\qquad
 |p_f(z)|\le C_f(1+|z|)^{-(4-2\Delta)}.                       \tag{HG6}
 \end{gathered}
\]
\(\mathcal L\) 是全部平面单自旋的实闭线性包。只在第 6--7 节的 \(N_a\) 结论使用 HG6；没有给 \(\varepsilon_a\) 添加速率。此次另定位读取 NC 正文 LF1--95 的定义和核公式，并未将它写成新一轮 NC/LS 祖先全文审查。

第 2--5 节的原图恒等式、影响比较、有限谱隙及孔的连续性均不需要 H2。原三维临界 plus 磁化消失及由它支付的条件核唯一性，按上述完整读取的 AP/SI 与正式审查继承。

## 2. 真正正孔势的饱和：成立的部分与它的限度

取固定非负光滑离面包络 \(F\ge|f|\)，\(v_z=(1,z)\)，\(t=\tanh\beta_c\)。在原零场自由半空间上给 \(v_A\) 加场 \(\beta_c\)，令
\[
 m_A(x)=\nu_{H_+}^{\beta_c\mathbf1_{v_A}}(\sigma_x),\qquad
 V(A)=ca^{3-\Delta}\sum_xF(ax)m_A(x),
 \qquad \operatorname{Cap}_{a,f}(A)\le V(A)^2.                 \tag{HG7}
\]
最后一式是已审 AP AR27。\(V\) 在本节固定 \(a,F\)，不是 Newton 容量的定义。

### 命题 HG1：正场势的递减增量与精确两孔公式

对有限 \(A\subset B\subset P\)、\(z\notin B\)，有
\[
 0\le V(B\cup\{z\})-V(B)
 \le V(A\cup\{z\})-V(A).                                   \tag{HG8}
\]
所以 \(V\) 单调、次模且次可加。对任意两个不同孔口 \(z,w\)，设
\[
 S_H(w-z)=\nu_{H_+}^{0}(\sigma_{v_z}\sigma_{v_w}),\qquad
 b(w-z)=t^2S_H(w-z).
\]
则
\[
 \boxed{\quad V(\{z,w\})=
 \frac{V(\{z\})+V(\{w\})}{1+b(w-z)}.\quad}                  \tag{HG9}
\]

**证明。** 先在有限自由半盒中考虑任意非负场 \(h\)。GHS 给
\(\partial_{h_{v_w}}\partial_{h_{v_z}}m_h(x)=u_3^h(x,v_z,v_w)\le0\)，所以固定单点增量的积分 \(\int_0^{\beta_c}\partial_{h_{v_z}}m_{h+s\delta_{v_z}}(x)\,ds\) 随其余非负场的增加而下降。FKG 给该增量非负。对 \(F\ge0\) 加权相加，得到有限体积 HG8；AP/SI 的固定目标核极限支付无限半空间版本。这里只使用非负场 GHS，未对原随机 signed 钉场声称协方差单调。

零场半空间翻转对称。有限局部 tilt
\(e^{\beta_c(\sigma_{v_z}+\sigma_{v_w})}=\cosh^2\beta_c(1+t\sigma_{v_z})(1+t\sigma_{v_w})\)
的归一化因子除去 \(\cosh^2\beta_c\) 后为 \(1+t^2S_H(w-z)\)。其 \(\sigma_x\) 分子中的奇矩消失，恰为
\(t[G_H^\mathrm f(x,v_z)+G_H^\mathrm f(x,v_w)]\)。逐点公式加权即 HG9。唯一核或有界局部 tilt 的有限体积极限，都识别同一实际磁化。\(\square\)

GHS 来源为 Griffiths--Hurst--Sherman 的不等式，本文采用 Lebowitz 原始证明中式 (1.8)、(2.3)、(2.5a)，不是把一般 GHS 归为本稿发现。若将有限 \(A\) 分成配对与单点块，HG8--HG9 给
\[
 V(A)\le
 \sum_{\{z,w\}\text{ 配对}}\frac{V(\{z\})+V(\{w\})}{1+b(w-z)}
 +\sum_{z\text{ 未配对}}V(\{z\}).                            \tag{HG10}
\]
这是保持孔间距的严格改进。但 \(0\le b\le t^2<1\)，每对分母介于 \(1\) 和 \(1+t^2\) 之间；**仅靠固定大小配对覆盖不能改变面积上界的网格幂次**。更大连片正场的饱和仍需新的尺度估计。第 8 节还会严格否定从 HG8 直接推出 \(\operatorname{Cap}\) 次模的通用机制。

## 3. 两孔比较核：同一半空间二点函数的另一作用

对 \(r\in\mathbb Z^2\setminus\{0\}\)，令 \(\Gamma_r\) 是从原 \(\mathbb Z^3\) 删去除 \((0,0),(0,r)\) 外全部平面点后的诱导图，耦合仍为 \(\beta_c\)；定义其零场唯一自由态的
\[
 \Xi(r)=\langle\tau_0\tau_r\rangle_{\Gamma_r,0}.
                                                                  \tag{HG11}
\]
这个核是在指定原最近邻图上删点得到的比较对象，只用于以下 DSS 上界。\(\Xi(r)=\Xi(-r)\ge0\)，且零场 GKS 给 \(\Xi(r)\le G((0,r))\)。

### 命题 HG2：精确核与实际平面的统一条件影响

令 \(\epsilon(r)=\mathbf1_{\{|r|_1=1\}}\)。则
\[
 \boxed{\quad
 \Xi(r)=\tanh\!\left(\beta_c\epsilon(r)
                 +2\operatorname{arctanh}b(r)\right).
 \quad}                                                       \tag{HG12}
\]
特别当 \(|r|_1>1\)，
\[
 \Xi(r)=\frac{2b(r)}{1+b(r)^2}
 \le2t^2S_H(r)\le2t^2G((0,r)).                              \tag{HG13}
\]
取实际平面边缘法 \(\pi\)。固定除 \(i,j\) 外的任意确定平面模式 \(\eta\)，则
\[
 \left\|\pi(\tau_i\in\cdot\mid\eta,\tau_j=+)
          -\pi(\tau_i\in\cdot\mid\eta,\tau_j=-)\right\|_{\rm TV}
 \le\Xi(j-i).                                                \tag{HG14}
\]
条件概率使用 AP 的 canonical 核；\(\pi\)-几乎处处即为原态的条件概率。界对所有模式一致，不假定平面边缘为两体 Gibbs 法。

**证明。** 在 \(\Gamma_r\) 中先给定两孔自旋 \(s_0,s_r\)。每个半空间是原自由半空间的两个有限局部场 tilt，其配分因子为
\[
 \cosh^2\beta_c\,[1+b(r)s_0s_r].
\]
上下反射相同，条件独立。两孔间仅当 \(\epsilon(r)=1\) 时还有一条原平面边。因此两孔边缘权重正比于
\[
 e^{\beta_c\epsilon(r)s_0s_r}[1+b(r)s_0s_r]^2.                \tag{HG15}
\]
同号型与异号型权重比为
\(e^{2\beta_c\epsilon(r)}[(1+b)/(1-b)]^2\)，给 HG12。可以先在反射对称的有限半盒计算；AP 唯一核极限支付无限图，或将两个唯一自由半空间与两颗公平自旋作有限有界耦合 tilt，得到同一唯一 Gibbs 态。该论证从未把 \(\Gamma_r\) 当成原条件态本身。

对 HG14，删去固定模式 \(\eta\) 的其余平面点。它们在 \(\Gamma_{j-i}\) 上诱导共同 signed 场，绝对值有原度数给出的统一有限界。固定 \(\tau_j=\pm\) 是在同一图上给 \(j\) 施加 \(\pm\infty\) 增量。有限 DSS Theorem 1.1 移去共同场而保留此非负增量；无限极限按 AP 的统一核构造完成。二值边缘的总变差是均值差的一半，而零场翻转对称及 \(P(\tau_j=\pm)=1/2\) 给
\[
 \tfrac12\big(\langle\tau_i\mid\tau_j=+\rangle_{\Gamma,0}
              -\langle\tau_i\mid\tau_j=-\rangle_{\Gamma,0}\big)
 =\langle\tau_i\tau_j\rangle_{\Gamma,0}=\Xi(j-i).
\]
这里的比较确实先移去 signed 场，再在零场下添回格点使用 GKS；没有反序使用负场 GKS。\(\square\)

HG9 与 HG12 把正场饱和和孔内条件影响连到同一个 \(S_H\)。本稿并未证明 \(S_H\) 的普通表面指数、可和性或 Gaussian 镜像上界；显式尺度后果只使用已审的 bulk 幂包络。

## 4. 有限孔的真实条件谱隙：不付出指数孔数

对任意确定有限非空 \(A\)，记
\[
 \rho(A)=\sup_{i\in A}\sum_{j\in A\setminus\{i\}}\Xi(j-i).
                                                                  \tag{HG16}
\]
本节只在 \(\rho(A)<1\) 时使用它。这是一个充分几何条件，不是所有孔都满足的假设。

### 定理 HG3：整块条件方差的几何比较

若 \(\rho(A)<1\)，对每个实 \(Y\in L^2(\mathcal B)\)，
\[
 \boxed{\quad
 e_A(Y)\le\frac1{1-\rho(A)}
               \sum_{i\in A}e_{\{i\}}(Y).
 \quad}                                                       \tag{HG17}
\]
右侧仍按原平面法平均，且每个单孔都条件于其余**全部**平面。它没有把任意孔的开孔回归增量换成满平面单孔增量；比较由真实条件热浴的谱隙另行支付。

**证明。** 固定 \(\tau_K=\eta\)。原单点有限能量及塔式期望给每次条件指定一个孔自旋的概率至少 \((1+e^{12\beta_c})^{-1}>0\)；逐点指定后，孔内法 \(\pi_A^\eta\) 的每个配置都有正概率。令 \(k=|A|\)，\(P_i\) 是该有限法中重采样 \(\tau_i\) 的条件期望，\(P=k^{-1}\sum_iP_i\)。这是 \(L^2(\pi_A^\eta)\) 上自伴、非负的 Markov 矩阵；全支撑使其不可约，常数是唯一的不变函数。

对任意有限状态函数 \(Y\)，记其坐标振幅
\(\delta_iY=\sup_{\tau,\tau':\tau_{A\setminus\{i\}}=\tau'_{A\setminus\{i\}}}|Y(\tau)-Y(\tau')|\)。
当 \(i\ne j\)，耦合两个只在 \(i\) 不同的配置所触发的 \(j\) 更新：最大耦合的不匹配概率至多 HG14 的 \(\Xi(i-j)\)。匹配时函数差至多 \(\delta_iY\)，不匹配时至多 \(\delta_iY+\delta_jY\)。故
\[
 \delta_i(P_jY)\le\delta_iY+\Xi(i-j)\delta_jY,
 \qquad\delta_i(P_iY)=0.                                    \tag{HG18}
\]
取 \(P\) 的任意非常数实特征函数 \(Y\)，特征值 \(\lambda\in[0,1)\)。选 \(i\) 使 \(\delta_iY=\max_j\delta_jY>0\)。对 HG18 求平均，利用 \(\Xi\) 对称，得到
\[
 \lambda\delta_iY=\delta_i(PY)
 \le\left(1-\frac1k\right)\delta_iY
      +\frac1k\sum_{j\ne i}\Xi(i-j)\delta_jY
 \le\left(1-\frac{1-\rho(A)}k\right)\delta_iY.                \tag{HG19}
\]
因此每点速率一的生成元 \(\sum_i(P_i-I)\) 谱隙至少 \(1-\rho(A)\)。有限维谱分解给
\[
 \operatorname{Var}_{\pi_A^\eta}Y
 \le\frac1{1-\rho(A)}
      \sum_{i\in A}E_{\pi_A^\eta}
       \operatorname{Var}_{\pi_A^\eta}(Y\mid\tau_{A\setminus\{i\}}).
                                                                  \tag{HG20}
\]
这是完整的有限谱论证明，不需要援引一个未核常数的近似张量化定理。因 \(K\) 固定，右侧每个条件 sigma-field 正是整个 \(P\setminus\{i\}\)。对原 \(\eta\) 法平均即 HG17。条件 \(Y\in L^2\) 足以使这些有限状态计算对几乎处处 \(\eta\) 合法；非负方差项允许积分。\(\square\)

这个谱隙只属于**保留其余平面为原随机钉模式的稀疏有限孔法**。它不是完整平面或三维临界热浴的统一谱隙。\(\rho(A)\) 接近一时，HG17 明确保留其损失。

## 5. 无限孔的条件投影极限，先固定网格完成

### 引理 HG4：孔集增加时不存在额外未支付的尾信息

设任意确定 \(A\subset P\)，\(A_n\uparrow A\) 是有限穷竭。则每个 \(Y\in L^2(\mathcal B)\) 满足
\[
 Q_{A_n}Y\longrightarrow Q_AY\quad\text{in }L^2(\mu),
 \qquad e_{A_n}(Y)\uparrow e_A(Y).                            \tag{HG21}
\]
此结论不需要 H2 或 \(\rho(A)<1\)。

**证明。** 固定 \(K=P\setminus A\) 的模式 \(\eta\)。AP AR1 给 \(\Omega_A=H_+\cup A\cup H_-\) 上唯一 Gibbs 态 \(\nu_A^\eta\)，其孔自旋边缘为原条件法 \(\pi_A^\eta\)。\(A\) 自旋的尾事件属于 \(\Omega_A\) 全自旋的尾 sigma-field：对任何有限空间域，足够大的 \(A_n\) 包含该域中全部孔点，故该事件可仅由域外自旋测量。

唯一 Gibbs 态的这个尾平凡性在此可直接证明。若一个尾事件 \(T\) 有概率严格介于零和一，条件法 \(\nu_A^\eta(\cdot\mid T)\) 仍满足每个有限 DLR 方程，因为 \(T\) 对该域外部可测；它将是同一规范的另一个 Gibbs 态，与唯一性矛盾。因此 \(\pi_A^\eta\) 的孔尾平凡。

在给定 \(\eta\) 后，\(Q_{A_n}\) 对应保留 \(\tau_{A\setminus A_n}\) 的条件期望。反向鞅收敛到孔尾条件期望，因尾平凡而等于 \(\pi_A^\eta(Y)\)。先对有界 \(Y\) 用支配收敛对 \(\eta\) 平均，再以条件期望的 \(L^2\) 收缩逼近任意 \(Y\in L^2\)，得到第一式。正交投影及孔增加的单调性给第二式。这个论证支付了条件化后的尾，而没有形式地把递减 sigma-field 的交直接写成 \(\sigma(\tau_K)\)。\(\square\)

若无限 \(A\) 满足
\[
 \rho(A):=\sup_{i\in A}\sum_{j\in A\setminus\{i\}}\Xi(j-i)<1,
\]
则各 \(A_n\) 的行和不超过 \(\rho(A)\)。由 HG17、HG21 和非负项的单调收敛，得到同一个无限孔比较
\[
 e_A(Y)\le\frac1{1-\rho(A)}\sum_{i\in A}e_{\{i\}}(Y).        \tag{HG22}
\]
右侧为无穷时允许平凡上界；后面的源估计明确证明所用右侧有限。所有这些步骤在每个固定 \(a\) 完成，之后才取全部实网格极限。

## 6. H2 下的源依赖估计与非线性余量

以下采用第 1 节明确的 H2、SI/AP 输入。对任何有限或无限孔，定义非负权重和
\[
 T_{a,p}(A)=\sum_{z\in A}(1+|az|)^{-p}.
                                                                  \tag{HG23}
\]

### 定理 HG5：几何稳定性及无速率的 \(N_a\) 比较

若 \(\rho(A)<1\)，则
\[
 \boxed{\quad
 \operatorname{Cap}_{a,f}(A)
 \le \frac{C_f}{1-\rho(A)}a^{2\Delta+1}T_{a,4\Delta}(A).
 \quad}                                                       \tag{HG24}
\]
若再使用 HG6 的已审 LS/NC 接口，则
\[
 \boxed{\quad
 \|(I-Q_A)N_a\|_2
 \le\varepsilon_a+
 \frac{C_f}{\sqrt{1-\rho(A)}}
 \left[
 a^{\Delta+1/2}T_{a,4\Delta}(A)^{1/2}
 +a^{2-\Delta}T_{a,8-4\Delta}(A)^{1/2}
 \right].
 \quad}                                                       \tag{HG25}
\]
常数与 \(A,a\) 无关；依赖固定源、\(c,\Delta,\beta_c\) 和已审包络常数。空孔取左侧零。

**证明。** 单孔二值方差 HG5 给
\[
 e_{\{z\}}(M_a)
 \le\tfrac14E|D_zM_a|^2
 \le C_fa^{2\Delta+1}(1+|az|)^{-4\Delta}.
\]
代入 HG17 或 HG22 得 HG24。该单孔平均增益的依据是 SI22、其完整独审 §4--5，以及 AP AR31 在单孔情形的同一接口；没有把条件 signed 场下的点态协方差偷偷换成全态二点。

对 \(Z_a\)，系数绝对可和，且
\(D_zZ_a=2ca^{2-\Delta}p_f(az)\)。有限截断后用 \(\ell^1\) 收敛即可应用单孔二值方差和 HG22，得到
\[
 e_A(Z_a)\le\frac{c^2a^{4-2\Delta}}{1-\rho(A)}
                  \sum_{z\in A}p_f(az)^2
 \le\frac{C_fa^{4-2\Delta}}{1-\rho(A)}T_{a,8-4\Delta}(A).
                                                                  \tag{HG26}
\]
写 \(N_a=(M_a-Z_a)-(L_a-Z_a)\)，用 \(I-Q_A\) 的 \(L^2\) 收缩及三角不等式：
\[
 \|(I-Q_A)N_a\|_2
 \le\varepsilon_a+e_A(M_a)^{1/2}+e_A(Z_a)^{1/2}.
\]
这给 HG25，没有将 \(\varepsilon_a\) 乘以孔数、谱隙常数或未知网格幂次。\(\square\)

若 \(A=A_a\)、\(\rho(A_a)\le\rho_0<1\)，且 HG25 的两个显式项都趋零，则
\[
 \|Q_{A_a}N_a\|_2^2
 =\|N_a\|_2^2-\|(I-Q_{A_a})N_a\|_2^2
 \longrightarrow R_\Delta(f)>0.                            \tag{HG27}
\]
因而是全部既有非线性预测能量的保留。给定剩余平面后独立重采样整个孔的均方差为 \(2e_{A_a}(N_a)\)，因子二遵循 AP AR9。

## 7. 可核验的几何类、尺度及常数

### 7.1 固定宏观区域内 \(\asymp a^{-2\Delta}\) 个稀疏孔

固定 \(R>0\)、\(0<\rho_0<1\)。取足够大的固定常数 \(L\)，对所有足够小实 \(a>0\)，令
\[
 \ell_a=\left\lceil L a^{-(1-\Delta)}\right\rceil,
 \quad
 A_a=\{(0,\ell_an_1,\ell_an_2):n\in\mathbb Z^2,
                  \ |a\ell_an|_\infty\le R\}.                 \tag{HG28}
\]
这些是一批同时擦除的原平面自旋；不同孔之间的物理间距为 \(a\ell_a\asymp L a^\Delta\)，趋零。孔的空间分布铺满固定宏观方块，但每个连通孔分量仍是一个格点。

**行和。** 用 \(\Xi\le G\) 及 HG5，在以孔为中心的格点环带求和。半径 \(q\) 的二维 \(\ell^\infty\) 环带至多 \(8q\) 点，故对 \(M\ge1\)，
\[
 \sum_{0<|n|_\infty\le M}|n|^{-2\Delta}
 \le C_\Delta M^{2-2\Delta}.                                \tag{HG29}
\]
因为 \(\ell_a\asymp a^{-(1-\Delta)}\)，\(R/(a\ell_a)\to\infty\)。对充分小的 \(a\)，有
\[
 \begin{split}
 \rho(A_a)
 &\le C_GC_\Delta\ell_a^{-2\Delta}
              \left(\frac{2R}{a\ell_a}\right)^{2-2\Delta}\\
 &\le C_GC_\Delta(2R)^{2-2\Delta}L^{-2}.
 \end{split}                                                   \tag{HG30}
\]
因此可以在不知道任何表面指数的情况下，选定 \(L\) 使最后一项 \(\le\rho_0\)。\(L\) 一旦选定就不再随网格调整。

**孔数与代价。** 对这个完整方格阵列，
\[
 |A_a|\asymp R^2L^{-2}a^{-2\Delta},\qquad
 T_{a,p}(A_a)\le|A_a|\quad(p>0).
\]
HG24--HG25 因而给
\[
 \boxed{\quad
 \operatorname{Cap}_{a,f}(A_a)\le C_f a,
 \qquad
 \|(I-Q_{A_a})N_a\|_2
 \le\varepsilon_a+C_f\big(a^{1/2}+a^{2-2\Delta}\big)\to0.
 \quad}                                                       \tag{HG31}
\]
所有比较对全部充分小实 \(a\) 成立。\(\Delta<1\) 支付第二个幂严格为正。这比 AP 任意形状的 \(k_a=o(a^{-\Delta})\) 充分条件容纳更多同时孔口；新增能力由明确的间距而来。它不覆盖相同孔数的任意聚集形状。

HG31 中的常数还依赖本小节固定的 \(R,L,\rho_0\)；这些量选定后不随 \(a\) 改变。

仅将 AP 逐点正孔势面积上界代入这个阵列会得到 \(V(A_a)\le C a^\Delta|A_a|\asymp a^{-\Delta}\)，没有稳定性信息。HG31 的增益用到了真实随机钉场下的平均单孔响应及已支付的条件谱隙；并没有证明实际 \(V(A_a)\) 趋零。

### 7.2 一条固定稀疏的无限孔线

令
\[
 A^{\rm line}_\ell=\{(0,\ell n,0):n\in\mathbb Z\},
 \qquad\ell\in\mathbb N.
\]
由 \(2\Delta>1\)，
\[
 \rho(A^{\rm line}_\ell)
 \le2C_G\ell^{-2\Delta}\sum_{n\ge1}n^{-2\Delta}.
                                                                  \tag{HG32}
\]
可以选一个与网格无关的有限 \(\ell\) 使行和 \(\le\rho_0<1\)。对 \(p>1\)，单调积分比较给
\[
 \sum_{n\in\mathbb Z}(1+a\ell|n|)^{-p}
 \le1+\frac{2}{a\ell(p-1)}.
\]
因此 HG24--HG25 与第 5 节已付出的无限孔极限给
\[
 \boxed{\quad
 \operatorname{Cap}_{a,f}(A^{\rm line}_\ell)\le C_{f,\ell}a^{2\Delta},
 \quad
 \|(I-Q_{A^{\rm line}_\ell})N_a\|_2
 \le\varepsilon_a+C_{f,\ell}
       (a^\Delta+a^{3/2-\Delta})\to0.
 \quad}                                                       \tag{HG33}
\]
此处实际擦除的是整条无穷集合，而非先固定一个有限物理窗口。固定窗口内有 \(\asymp a^{-1}\) 个孔，已超过 \(a^{-\Delta}\) 的旧尺度；源权重的可和尾支付窗口外所有孔。\(3/2-\Delta>0\) 在目标区间成立。

### 7.3 增长维数小于 \(2\Delta\) 的分散孔与尺度分布

下面给一个可验证的更一般版本，不把“维数”当作未经定义的几何形容。设 \(0<s<2\Delta\)，\(A\subset\{0\}\times\mathbb Z^2\) 的不同点相距至少 \(\ell\ge1\)，并对所有平面中心 \(u\) 及 \(r>0\) 有计数界
\[
 |A\cap B(u,r)|\le C_0(1+r/\ell)^s.                         \tag{HG34}
\]
对固定 \(z\in A\)，将其余孔按 \([2^n\ell,2^{n+1}\ell)\) 分组。HG5、HG34 给
\[
 \rho(A)\le
 C_GC_0C_s\ell^{-2\Delta}
       \sum_{n\ge0}2^{n(s-2\Delta)}
 =\frac{C_GC_0C_s\ell^{-2\Delta}}{1-2^{s-2\Delta}}.          \tag{HG35}
\]
只要右侧小于固定 \(\rho_0<1\)，便支付所有不同距离尺度上的总影响。该条件适用于有限或无限集合。

同样以原点为中心，对 \(r\le a^{-1}\) 先整体计数，再对 \([2^na^{-1},2^{n+1}a^{-1})\) 求和。对 \(p>s\)、\(a\ell\le1\)，得到
\[
 T_{a,p}(A)\le C_{s,p}C_0(a\ell)^{-s}.                       \tag{HG36}
\]
这同时支付 \(p=4\Delta\) 和 \(p=8-4\Delta\)：前者大于 \(2\Delta>s\)，后者大于四，而 \(s<2\)。若 \(\ell,C_0,s\) 固定且 HG35 成立，则
\[
 \begin{split}
 \operatorname{Cap}_{a,f}(A)&\le C a^{2\Delta+1-s},\\
 \|(I-Q_A)N_a\|_2
 &\le\varepsilon_a+C
       \big(a^{\Delta+1/2-s/2}+a^{2-\Delta-s/2}\big)\to0.
 \end{split}                                                   \tag{HG37}
\]
第一幂的平方指数 \(2\Delta+1-s\) 大于一；第二幂大于 \(2-2\Delta>0\)。允许 \(s\) 超过 \(\Delta\)，故这类几何也能超过任意形状的小孔面积门槛。

**边界。** HG35 是充分条件。对固定间距的整个二维孔格，bulk 包络产生的环带和 \(\sum 2^{n(2-2\Delta)}\) 发散；本稿由此只能说该包络不能验证行和条件，不能说实际 \(\sum\Xi\) 发散。实际 \(S_H\) 可能更小，但此处没有支付足以利用的表面可和性。对连片宏观孔，本文也没有证明 HG16 小于一，不能将本节改写为宏观孔容量定理。

## 8. 正孔势的次模性不能直接转移到预测容量

下面不是原无限临界命题的反例；它严格排除一个想从一般最近邻铁磁结构推出孔容量次模的中间机制。

取原 \(\mathbb Z^3\) 的诱导自由域
\[
 \Lambda=\{(n,j,0):n\in\{-1,0,1\},\ j\in\{0,1\}\},
\]
保留所有原最近邻边、单位耦合，取任意有限 \(\beta>0\)，可以代入 \(\beta_c\)。以 \(n=0\) 的两点为平面孔 \(1,2\)，以 \(n\mapsto-n\) 为反射，令
\(U=\sigma_{(1,0,0)}+\sigma_{(1,1,0)}\)。给定两平面自旋，上下独立且反射相同。

列交换对称和全翻转对称使
\[
 M=E[U\mid\tau_1,\tau_2]=b_\beta(\tau_1+\tau_2),
 \qquad b_\beta=\frac{e^{4\beta}-1}{e^{4\beta}+3}>0.           \tag{HG38}
\]
系数可直接由上半两自旋配分函数核定：平面为 \(++\) 时四个上半模式的权重分别为 \(e^{3\beta},e^{-\beta},e^{-\beta},e^{-\beta}\)，其自旋和均值为 \(2b_\beta\)；平面为混合号时其均值因上述对称性为零。

原六点零场平面边缘写成
\[
 \pi(\tau_1,\tau_2)=\tfrac14(1+r_\beta\tau_1\tau_2),
 \qquad 0<r_\beta<1.                                        \tag{HG39}
\]
严格正性由保留直接平面边再添非负耦合的 GKS 得 \(r_\beta\ge\tanh\beta>0\)；有限图全支撑给 \(r_\beta<1\)。二值回归给 \(E[\tau_1\mid\tau_2]=r_\beta\tau_2\)。故
\[
 \begin{gathered}
 e_{\{1\}}(M)=e_{\{2\}}(M)=b_\beta^2(1-r_\beta^2),\\
 e_{\{1,2\}}(M)=2b_\beta^2(1+r_\beta),\qquad e_\varnothing(M)=0,\\
 \boxed{\quad
 e_{\{1,2\}}(M)-e_{\{1\}}(M)-e_{\{2\}}(M)
 =2b_\beta^2r_\beta(1+r_\beta)>0.
 \quad}                                                       \tag{HG40}
 \end{gathered}
\]
这与次模所要求的相反方向严格冲突。例子中的响应确有 AP 的跨面条件协方差解释，没有造一个非 Ising 的 decoder。它说明：正场磁化 \(V\) 的 GHS 次模性、以及 \(e_A(M)\le V(A)^2\)，不能独自提供容量的次模公理或无常数单孔相加。HG17 的额外谱隙因子支付了真实相关性，因而不与 HG40 冲突。

实际上，这个两变量边缘的精确条件影响就是 \(r_\beta\)，且 \(e_{\{1,2\}}(M)/(e_{\{1\}}(M)+e_{\{2\}}(M))=(1-r_\beta)^{-1}\)。因此 HG17 型谱隙常数在两变量情形已可取等，不能一般性地去掉。

此六点图只作上述通用推论的解析证伪，未声称原无限临界态自身必有同一反例，也没有将有限域序列冒作 H2 或原题反例。没有运行有限图枚举程序。

## 9. 形成、取舍与对原题的实际贡献

初始候选是把真实正孔势组织为某种非线性几何容量。HG8--HG10 确认了正场递减增量及精确的两孔饱和，但固定大小覆盖只改善常数。将相关矩阵的逆或 Newton 平衡电荷直接认作 Ising 电荷，没有获得可采用的比较定理；该候选未进入任何证明。

随后自主形成了 HG14 的真实条件影响比较以及 HG18--HG20 的有限谱隙证明。HG12 的精确两孔核把它与最初的正场势联系起来。关键变化是：几何用来控制原随机钉条件法的相关依赖，随后使用 SI 的**原态平均**单孔增益。这允许 HG31 的稀疏 \(a^{-2\Delta}\) 孔数；全程没有替换原 NN 图、随机场抽样法或 full-mesh 量词。

保留的可靠结论分层如下：

| 内容 | 依赖 | 实际推进 |
| --- | --- | --- |
| 正场 \(V\) 次模、两孔饱和 HG8--HG10 | 原半空间核、非负场 GHS | 给严格非线性公式；固定配对仅改常数 |
| 两孔核 HG12 与真实影响 HG14 | 原图几何、有限 DSS、已审的核极限 | 提供可直接研究的条件相关核 |
| 孔方差 HG17/HG22 | 明确的 \(\rho(A)<1\) | 将实际单孔成本提升为整块成本 |
| 无限孔连续性 HG21 | AP 任意孔条件 Gibbs 唯一性 | 排除额外条件尾信息，不用 H2 |
| HG31、HG33、HG37 | H2/SI，\(N_a\) 另用 HG6 | 原态中更多分散孔的一次集体稳定性 |
| 次模转移失败 HG40 | 原诱导六点自由 NN 域 | 排除通用错误接口，不否定原题 |

尚未得到的关键桥梁仍明确：连片宏观孔的 \(S_H\)、\(\Xi\) 或真实孔势尺度；从几何稳定的微观余量到固定宏观 smooth trace 可测函数的近似；以及原 connected 四点的严格非退化转移。行和谱隙也不能在删去大量额外钉点后自动复用，因为当前孔的条件观测集合会改变。

因此，本稿不证明 H2，不决定 \(c,\Delta\)，不证明固定纯幂归一化的全实网格强 \(\mathcal S'\) 法则与全部实 Schwartz 混合矩，不排除 Gaussian 分支，不建立完整 OS/clustering、分离点光滑核、精确 Riesz 二点或完整 Möbius/SCT 协变。原题的模型、测试函数量词与结论没有为适配本稿而改窄；本文只是一项注明前提的阶段推进。

## 10. 来源、实际读取范围与执行记录

**已核仓库输入。** 本地 `AGENTS.md`、unit `ENTRY.md`、`input/problem.md`、`input/README.md` 均全文读取；另全文读取 root 固定 `/tmp/ising337-batch013-inputs.json` 内的远端 guide 和 inputs。本地 guide 与远端措辞差异保留且均只读；没有读取 `AGENTS2.md`。AP 正文及完整独审均全文读取，首轮合并输出在正文中段截断后补读 LF260--448，覆盖全部缺段。SI 正文按 LF1--120、121--159、160--245、246--322 完整读取，SI 正式独审全文读取。另对 SI/NC 作过关键词定位；NC 正文仅新读 LF1--95。AP 已审 AR5 接口是 HG6 的采用入口，没有给未重新阅读全文的 NC/LS/BS/IF 祖先新增审票。

**DSS 原始来源。** J. Ding, J. Song, R. Sun, *A New Correlation Inequality for Ising Models with External Fields*, [arXiv:2107.09243v3 原 PDF](https://arxiv.org/pdf/2107.09243)，版本 2022-03-28。本次新鲜核对模型与场规范、Theorem 1.1、Corollary 1.3、Remarks 1.2/1.4（web renderer LF38--141），并读到 LF195 的后续说明。未宣称本批重审其完整双归纳证明；采用的 signed 场定理另由本次全文读过的 SI/AP 完整正式审查绑定。HG14 的删点、二值归一化与原无限核连接在本稿证明。

**GHS 原始来源。** J. L. Lebowitz, *GHS and other Inequalities*, Communications in Mathematical Physics **35**, 87--92 (1974)，[作者 PDF](https://sites.math.rutgers.edu/~lebowitz/PUBLIST/jll.pub_101.pdf)。本次读取全部 renderer LF0--201；因 OCR 丢失关键公式，下载原 PDF 并实际查看印刷 pp.87--91 的五张 Poppler 渲染页。核清 (1.8) 的非负场三阶 cumulant 符号，以及 (2.3)、(2.5a) 和完整证明至 (2.17)。网页 screenshot 只回文字占位，本稿没有把它计作图像阅读。GHS 归 Griffiths--Hurst--Sherman；Lebowitz 的原始证明是此处实际核读来源。本文新推导是它在正孔集合上的应用、HG9/HG12 的原图联系及后续几何比较。

**检索取舍。** 对 Ising 容量、相关矩阵逆、Gaussian 比较，以及原三维自由表面临界可和性作了定向检索；结果中的均场、级数、数值和高维论文未提供本稿可以采用的对应定理，未将这些摘要设为前提。这里记录的是本次没有获取所需原始定理，不声称文献中绝不存在这种结果。没有继续为类比凑一个替代模型结论。

**形成归属。** 初始候选、HG8--HG40 的组织与证明由本作者形成。root 给了研究方向、既有已审对象、来源定位和无限投影/常数的审查要求，没有提供本稿公式或证明步骤。一般 GHS 与条件影响谱隙方法是既有理论；此处不主张首创这些一般方法。SI 的镜像平均增益及 AP 的孔条件核/响应机制归其原作者与相应已审工作。后续独审须由未参与形成者完成。

**执行：新数学程序 0；旧 checker 重跑 0；模拟 0。** 六点反例、两孔系数、振幅谱隙及环带幂次均解析推导。一次 PDF 下载及一次五页 Poppler 渲染属于来源读取；字节、SHA-256、普通 Git blob 元数据使用指定的 `uv run --no-project --python "$CODEX_PRIMARY_RUNTIME_PYTHON" python ...`，不计为数学实验。没有清理或覆盖旧 cache。

本稿和 `msg/hole-geometry.md` 是本分支唯一的仓库写入。没有修改 root/shared、其他 unit、规则文件、旧正文或旧 review；没有 Git 或 Forum 发布。冻结身份与作者交接另记于交接文件，本稿自身不写自指哈希。
