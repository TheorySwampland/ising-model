# 有孔界面的真实 bulk 响应与分歧簇容量

Ising **3.3.7**，batch **012**。作者：`/root/aperture012`。日期：**2026-10-12 UTC**。源 head 由 root 固定为 **f6a7a55ef8675b83486f9123b1b1ed530279616f**；本地是无 `.git` 的逐字节快照。本稿待非贡献者全文独审。完整原题保持 **OPEN**。

**本稿的原模型内容。** 把平面上一整块孔洞同时按实际条件法重采样，其预测能量损失，精确等于只钉住剩余平面后上下 bulk 的 connected 二点响应。这个响应又精确等于两份条件独立原 Ising 副本中、穿过孔洞的分歧 FK 簇质量乘积。借助临界 plus 磁化消失，可以排除该图形表示中的逃逸至无穷，故等式真正成立于题目指定的无限临界自由态。

另外得到两种已支付的尺度信息：在 H2 下，一次同时擦除任意 \(k_a=o(a^{-\Delta})\) 个平面自旋，对既有非线性预测余量的 \(L^2\) 损失趋零；每块面积最多对数增长的整块热浴仍有严格的慢记忆窗口。第一条采用任意形状孔的磁化势上界，第二条采用明确的有限能量比较。二者都远未控制固定宏观孔洞，也不把小孔稳定性升级为 smooth trace 充分性。

## 1. 原模型、采用的旧输入及记号

始终取题目中的三维、单位最近邻耦合、零场临界无限自由态
\[
 \mu=\mu_{\beta_c}^{\mathrm f},\qquad
 P=\{0\}\times\mathbb Z^2,\quad
 H_+=\{1,2,\ldots\}\times\mathbb Z^2,\quad
 \theta(n,z)=(-n,z),\quad H_-=\theta H_+ .                 \tag{AR1}
\]
令 \(\tau_z=\sigma_{(0,z)}\)，并将平面点与其切向坐标按需要识别。一个孔集 \(A\subset P\) 可以有限或无限，已钉住的部分是 \(K=P\setminus A\)。写
\[
 \mathcal B=\sigma(\sigma_P),\quad
 \mathcal B_A=\sigma(\sigma_K),\quad
 Q_AF=E[F\mid\mathcal B_A],\quad
 M_U=E[U\mid\mathcal B].                                   \tag{AR2}
\]
所有孔集、开孔顺序和分块可依赖网格，但预先确定，不按当前自旋自适应选择。上半观测 \(U,V\) 起初为实有界 cylinder；\(\theta V\) 是其下半反射。条件期望视为同一个 \(L^2(\mu)\) 上的正交投影。对平面可测 \(F\)，\(I-Q_A\) 是一次**整块**条件重采样的方差算子；它不是 \(A\) 内依次单点更新的组合。

第 2--6 节的有限/无限图恒等式不使用 H2；网格归一化在那里只是一组固定有限系数。第 7--8 节的尺度后果另按下文采用 H2。涉及网格时固定
\[
 U_a(f)=ca^{3-\Delta}\sum_{x\in H_+} f(ax)\sigma_x,
 \quad f\in C_c^\infty((0,\infty)\times\mathbb R^2;\mathbb R),
 \quad c>0,\quad \tfrac12<\Delta<1.                          \tag{AR3}
\]
源与平面保持固定正距离。H2 是旧稿的**未证前提**：全部实网格上、每对实光滑紧支撑 bulk 测试的二点协方差收敛到归一化 Riesz 核。

本次全文核读了 [SI 主稿](surface-influence.md) 及其[完整独审](review-surface-influence.md)，采用其 SI4、SI17--SI22、SI1：
\[
 G(x)\le C(1+|x|)^{-2\Delta},\qquad
 E|D_zM_{U_a(f)}|^2
 \le C_f a^{2\Delta+1}(1+|az|)^{-4\Delta},\quad
 D_zF=F(\tau^{z,+})-F(\tau^{z,-}).                           \tag{AR4}
\]
同样全文核读了 [NC 主稿](nonlinear-channel.md) 及其[完整独审](review-nonlinear-channel.md)。仅在第 8 节使用其已经核清的 LS 接口和显式近似：
\[
 \begin{gathered}
 L_a=P_{\mathcal L}U_a(f),\quad N_a=M_{U_a(f)}-L_a,\quad
 \|N_a\|_2^2\longrightarrow R_\Delta(f)>0\quad(f\ne0),\\
 Z_a=ca^{2-\Delta}\sum_z p_f(az)\tau_z,\qquad
 \varepsilon_a=\|L_a-Z_a\|_2\longrightarrow0,\qquad
 p_f(z)=O((1+|z|)^{-(4-2\Delta)}).
 \end{gathered}                                               \tag{AR5}
\]

这里 \(\mathcal L\) 是**全部**平面单自旋的实闭线性包，\(p_f\) 为 NC5 的光滑核；没有给 \(\varepsilon_a\) 添加速率。SI/NC 的旧审查范围不扩展为其全部祖先的新审查票，也不把 NC 两个辅助有限模型当作原题反例。

## 2. 任意有孔平面的条件 Gibbs 核

先说明所有无限条件法确实指向原态。给定 \(A\) 及任意确定的 \(\eta\in\{\pm1\}^K\)，删去已钉住的点 \(K\)，剩余图
\[
 \Omega_A=\mathbb Z^3\setminus K=H_+\cup A\cup H_-
\]
仍只有原最近邻边。钉住的自旋产生共同场
\[
 h_x^\eta=\beta_c\sum_{z\in K:\,z\sim x}\eta_z,
 \qquad x\in\Omega_A,\qquad |h_x^\eta|\le6\beta_c.           \tag{AR6}
\]
这不是把孔内平面边缘法另设为二维最近邻模型；其两侧 bulk 一直保留。

### 引理 AR1：一致的局部核极限

在有限立方体 \(\Lambda\) 的 \(\Omega_A\cap\Lambda\) 上保留 AR6，对未钉住的外部自旋给任意边界模式。若 \(x\in\Omega_A\cap\Lambda\)，任意两种外部模式的磁化差，绝对值不超过
\[
 m^{+,h^\eta}_{\Omega_A\cap\Lambda}(x)
   -m^{-,h^\eta}_{\Omega_A\cap\Lambda}(x)
 \le 2m^+_\Lambda(x),
 \qquad m^+_\Lambda(x)=\langle\sigma_x\rangle^+_{\Lambda,\beta_c,0}.
                                                                  \tag{AR7}
\]
这个上界不依赖 \(A,\eta\)。对固定有限目标，所有局部边缘法统一 Cauchy。因此存在唯一可测 Gibbs 核 \(\nu_A^\eta\)；对原平面边缘法几乎处处的 \(\eta\)，它正是 \(\mu(\,\cdot\mid\sigma_K=\eta)\) 在未钉住点上的条件法。

**证明。** FKG 的单调耦合先把任意外部模式夹在 plus 与 minus 之间。有限 Ding--Song--Sun 定理在同一个删点图上移去任意 signed 共同场 \(h^\eta\)，而保留非负的外边界增量。此后场非负，才用 GKS 添回缺失的点和边，比较至完整盒的 plus 磁化，得到 AR7。有限目标的总变差以各点 plus/minus 不匹配概率之和控制；原三维最近邻临界连续性给 \(m^+_\Lambda(x)\to0\)。比较更大体积时先条件于其外部，遂得到统一局部 Cauchy 性和唯一性，完全沿 SI6 的已核逻辑，只把固定删点图写出。

任意别的 \(\Omega_A\) Gibbs 法通过有限 DLR 也受同一界控制，所以唯一。对原 \(\mu\) 条件化 \(\sigma_K\)，有限 DLR 的塔式期望说明其条件法是这个删点图上的 Gibbs 法；一个可数 cylinder 族足以同时识别核。有限核可测，其局部极限也可测。反射保持 \(A,K,\eta,h^\eta\)，所以唯一核反射不变。

当 \(A=\varnothing\) 时，上下图分离。两个半空间的唯一核之积是全删点图上的 Gibbs 法，因此它就是 \(\nu_\varnothing^\eta\)。这重新支付所需的全平面条件独立性，而没有把一个形式上的无限 null-event 条件当作证明。所有随后涉及 \(a\) 的极限，先在固定 \(a\) 完成此无限体积步骤。\(\square\)

## 3. 整块孔响应与逐次开孔的精确恒等式

### 定理 AR2：孔响应就是整块重采样方差

定义实双线性响应
\[
 \mathcal C_A(U,V)
 :=E_\mu\operatorname{Cov}_\mu(U,\theta V\mid\mathcal B_A).
\]
则
\[
 \boxed{\quad
 \mathcal C_A(U,V)
 =\langle(I-Q_A)M_U,(I-Q_A)M_V\rangle.
 \quad}                                                       \tag{AR8}
\]
特别 \(\mathcal C_A(U,U)\ge0\)，随 \(A\) 的包含关系单调增加，\(\mathcal C_\varnothing=0\)。在原翻转对称态中 \(EU=0\) 时，\(\mathcal C_P(U,U)=E[U\theta U]=\|M_U\|_2^2\)。

**证明。** 给定全部平面，上下独立，而且反射条件均值分别为 \(M_U,M_V\)。全协方差公式给
\[
 \operatorname{Cov}(U,\theta V\mid\mathcal B_A)
 =\operatorname{Cov}(M_U,M_V\mid\mathcal B_A).
\]
平均即 AR8。投影范围随已观测部分减少而缩小，给同源的单调性。如果 \(\tau^{(A)}\) 在给定 \(\tau_K\) 后按原实际边缘法独立重采样整个 \(A\)，则
\[
 E\big[M_U(\tau)-M_U(\tau^{(A)})\big]^2
 =2\mathcal C_A(U,U).                                        \tag{AR9}
\]
这也固定了重采样时钟的因子。\(\square\)

对任意平面可测 \(B,C\in L^2\)，同一证明给一个有用的残差版本：
\[
 E\operatorname{Cov}(U-B,\theta V-C\mid\mathcal B_A)
 =\langle(I-Q_A)(M_U-B),(I-Q_A)(M_V-C)\rangle.                 \tag{AR10}
\]
它明确连接 bulk 与 plane 的混合观测；不能把 \(U-B\) 误说成纯 bulk 源。

### 定理 AR3：新增一个孔口的响应平方

取 \(z\in P\setminus A\)，令 \(A'=A\cup\{z\}\)。以下随机量均在较少观测的 \(\mathcal B_{A'}\) 下定义：
\[
 r_z^{A'}(U)=\operatorname{Cov}(U,\tau_z\mid\mathcal B_{A'}),
 \quad m_z^{A'}=E[\tau_z\mid\mathcal B_{A'}],\quad
 v_z^{A'}=1-(m_z^{A'})^2\ge\kappa,
 \quad\kappa=\operatorname{sech}^2(6\beta_c)>0.                \tag{AR11}
\]
则
\[
 \boxed{\quad
 \mathcal C_{A'}(U,V)-\mathcal C_A(U,V)
 =E\frac{r_z^{A'}(U)\,r_z^{A'}(V)}{v_z^{A'}}.
 \quad}                                                       \tag{AR12}
\]

**证明。** 一个二值变量的完整回归式为
\[
 Q_AU-Q_{A'}U
 =\frac{r_z^{A'}(U)}{v_z^{A'}}(\tau_z-m_z^{A'}).              \tag{AR13}
\]
反射使 \(r_z^{A'}(\theta V)=r_z^{A'}(V)\)。把嵌套条件投影之间的正交增量平方或极化，就得到 AR12。原三维单点 DLR 的条件均值绝对值至多 \(\tanh(6\beta_c)\)；再条件到 \(\mathcal B_{A'}\) 仍保留此界，支付 \(v\ge\kappa\)。没有把 plane 边缘法假设为产品法。

对固定 \(\eta\)，向真实删点图在孔口 \(z\) 加上物理场 \(s\sigma_z\)，有界局部 tilt 及 AR1 的唯一性给
\[
 r_z^{A'}(U)(\eta)
 =\left.\frac{d}{ds}\nu_{A'}^{\eta,s\delta_z}(U)\right|_{s=0}.
                                                                  \tag{AR14}
\]
所以 AR12 中的是原 bulk 对孔口场的 connected 响应，并非另造 decoder 的导数。所有微分都在固定 \(a\)、有界 cylinder 下完成。\(\square\)

对一个有限孔的任何逐点开孔顺序，AR12 精确相加；终值与顺序无关。单项的条件态随已开孔几何改变，不能用旧的满平面单点响应替代，也没有证明这些单项对孔集单调，或孔容量为 submodular/supermodular。

## 4. 有限最近邻图上的分歧 FK 表示

本节先在任意**原最近邻有限子图**及任意共同 signed 场下作完全有限的计算。固定已钉住的自旋，取两份条件独立同分布副本 \(\sigma^1,\sigma^2\)，令
\[
 D=\{x:\sigma_x^1\ne\sigma_x^2\},\qquad
 D_+=\{x:(\sigma_x^1,\sigma_x^2)=(+,-)\},\quad D_-=D\setminus D_+.
                                                                  \tag{AR15}
\]
已钉住的点不在 \(D\)。给定 \(D\) 和其补集上的共同自旋，写 \(s_x=\sigma_x^1=-\sigma_x^2\) 于 \(D\)。两份 Gibbs 能量相加时，跨 \(D,D^c\) 的边和 \(D\) 上的共同场全都抵消；\(D\) 内的能量恰为
\[
                   2\beta_c\sum_{\{x,y\}\subset D,\ x\sim y}s_xs_y.
                                                                  \tag{AR16}
\]
因此这些方向自旋是**随机诱导子图 \(D\)** 上、耦合 \(2\beta_c\) 的无场自由 Ising。这个条件表示不改变原副本的温度或模型。

令 \(p_*=1-e^{-4\beta_c}\)。给定副本，在每条两端同属 \(D_+\) 或同属 \(D_-\) 的原最近邻边上，以概率 \(p_*\) 独立开边，其余边关闭，得到 \(\omega\)。恒等式
\[
 e^{2\beta_c s_xs_y}
 =e^{2\beta_c}\big[(1-p_*)+p_*\mathbf1_{s_x=s_y}\big]        \tag{AR17}
\]
说明：给定 \(D\)，\(\omega\) 的边缘法是 \(q=2,p_*\) 的自由 FK 法；给定这些边后，各簇方向独立公平。由两份副本独立，
\[
 \begin{split}
 2\operatorname{Cov}(\sigma_x,\sigma_y)
 &=E[(\sigma_x^1-\sigma_x^2)(\sigma_y^1-\sigma_y^2)]\\
 &=4\mathbb P(x\stackrel\omega\longleftrightarrow y),
 \end{split}
\]
即
\[
 \boxed{\operatorname{Cov}(\sigma_x,\sigma_y)
       =2\mathbb P(x\stackrel\omega\longleftrightarrow y).}   \tag{AR18}
\]
连接只在 \(D\) 上定义：特别 \(x\leftrightarrow x\) 表示 \(x\in D\)，其概率为 \(2p_x(1-p_x)\)。这与 \(1-(2p_x-1)^2=4p_x(1-p_x)\) 相符。

这个图形机制是 Chayes--Machta--Redner 的 light-blue 表示的对应部分，并非本稿首创一般 duplication 表示。本稿先独立形成 AR16--AR18，再检索原始来源；无限逃逸问题的处置采用其有向连接比较思想，在下一节针对原有孔临界图完整重建。原 PDF p.28 的最后一句确实把 AR18 的系数写成了相反的 \(1/2\)；本稿不沿用该句的算术。它前面的副本等式和同簇贡献四已经直接给系数二，且本稿的对角检验和第 9 节三点链同时核定二。该处原页已实际渲染查看。

## 5. 无限体积合法性：分歧簇不会逃逸

仅有局部弱收敛，不能把有限图连接概率换成无限图连接概率。也不能因为原 \(\beta_c\) 态唯一，就直接宣布随机图 \(D\) 上 \(2\beta_c\) 的无限 Ising 自由态唯一。下面支付的是另一个、足够强且正确的事实。

### 引理 AR4：一致的分歧出盒界

在 \(\nu_A^\eta\otimes\nu_A^\eta\) 上按 AR17 的局部开边规则定义 \(\omega\)。对任意包含 \(x\) 的有限盒 \(\Lambda\)，
\[
 \mathbb P_A^\eta\big(x\stackrel\omega\longleftrightarrow
                 \mathbb Z^3\setminus\Lambda\big)
 \le m^{+,h^\eta}_{\Omega_A\cap\Lambda}(x)
       -m^{-,h^\eta}_{\Omega_A\cap\Lambda}(x)
 \le2m^+_\Lambda(x).                                         \tag{AR19}
\]
同一界对更大有限体积中的任意两份外部边界条件成立。因而每个固定 \(A,\eta\) 下，\(\omega\) 几乎必然没有无限簇。

**证明。** 先在盒内条件于两份副本各自的外部自旋。将连接事件分为完全位于 \(D_+\) 和完全位于 \(D_-\) 的两个互斥事件。对固定独立开边随机数，前一种事件在第一份自旋上递增、第二份上递减。FKG 边界单调耦合把其概率上界为“第一份外部全 plus、第二份外部全 minus”的概率；增加可用边界目标到全部未钉住外边界，只会增大事件。

在这个 plus/minus 副本对中，所有可达外边界的分歧方向都是 \(+,-\)。有限簇展开 AR17 给：连接到该外边界的簇方向固定；没有连接到它的分歧簇方向公平。因此
\[
 \mathbb P^{+,-}\big(x\stackrel\omega\longleftrightarrow\partial\Lambda\big)
 =\tfrac12E^{+,-}(\sigma_x^1-\sigma_x^2)
 =\tfrac12\big(m^{+,h^\eta}_{\Omega_A\cap\Lambda}(x)
                  -m^{-,h^\eta}_{\Omega_A\cap\Lambda}(x)\big).
                                                                  \tag{AR20}
\]
共同场在分歧点抵消，即使它任意 signed，未触边簇仍公平。对 \(D_-\) 互换副本重复同一步，两个上界相加即 AR19 第一式。再用 AR7。对原无限副本，有限 DLR 条件化各自的外部后应用这个一致界并平均即可。

固定 \(x\)，临界 plus 磁化随盒增大趋零，使 \(x\) 属于无限簇的概率为零；对可数格点取并，排除所有无限簇。这没有给临界出盒概率的幂速率，也没有将 \(2\beta_c\) 与原临界点混淆。\(\square\)

### 定理 AR5：原无限条件态中的 connected 二点表示

对每个确定 \(A,\eta\) 和 \(x,y\in\Omega_A\)，
\[
 \operatorname{Cov}_{\nu_A^\eta}(\sigma_x,\sigma_y)
 =2\mathbb P_A^\eta(x\stackrel\omega\longleftrightarrow y).
                                                                  \tag{AR21}
\]
因而 AR18 的几何不是一个未支付的有限体积替代。

**证明。** 在更大盒中保留固定已钉住模式，外部先取自由边界。AR1 给副本的全部局部边缘收敛；独立局部开边规则给有限边事件的收敛。固定一个同时包含 \(x,y\) 的盒 \(\Lambda_R\)，事件“在 \(\Lambda_R\) 内连接”是有限事件。完整连接却不能在该盒内实现的概率，至多是 \(x\) 连接到盒外的概率，依 AR19 统一不超过 \(2m^+_{\Lambda_R}(x)\)。先取大体积极限，再令 \(R\to\infty\)，连接事件两边都由此逼近。有限 AR18 的协方差侧由局部收敛直接收敛，所以得到 AR21。

固定 \(a\) 的源只涉及有限点，故可有限相加；再对原平面边缘法的 \(\eta\) 平均合法。没有把“独立原副本条件为在 \(K\) 上相等”误用作当前副本法：当前法先按**一次**原边缘法抽 \(\eta\)，再抽两份条件独立副本。两种抽样的 \(\eta\) 权重一般不同。\(\square\)

## 6. 穿孔簇的容量与真实孔口导数

对固定 \(a\)，写 \(u_x=ca^{3-\Delta}f(ax)\)，\(v_x=ca^{3-\Delta}g(ax)\)。对每个有限 \(\omega\) 簇 \(C\subset D\)，令
\[
 q_f^+(C)=\sum_{x\in H_+\cap C}u_x,\qquad
 q_g^-(C)=\sum_{y\in H_-\cap C}v_{\theta y}.
\]
由 AR8、AR21 和有限相加，
\[
 \boxed{\quad
 \mathcal C_A(U_a(f),U_a(g))
 =2\,E_{\eta}\mathbb E_A^\eta
              \sum_C q_f^+(C)q_g^-(C).
 \quad}                                                       \tag{AR22}
\]
对非负 \(f,g\)，每项非负，且非零项必须来自同时触及上下 bulk 源的同一簇。**最近邻几何**现在发挥不可替代的作用：任何这样的路径都要经过平面，而 \(D\cap K=\varnothing\)，所以簇必穿过实际孔集 \(A\)。

每个簇有限，令 \(n_A(C)=|C\cap A|\)。把一个跨面簇的贡献均分到其孔口，可以进一步精确写成
\[
 \mathcal C_A(U_a(f),U_a(g))
 =2\sum_{z\in A}E_\eta\mathbb E_A^\eta
 \left[\mathbf1_{z\in D}\,
 \frac{q_f^+(C_z)q_g^-(C_z)}{n_A(C_z)}\right].              \tag{AR23}
\]
在括号内，若两源质量乘积为零就取零；非零时分母至少一。非负源用 Tonelli，signed 源用有限总源质量的绝对上界。这个分母保留“一个簇经过很多孔口仍只计一次”，因此不能把容量直接认作孔的面积。

同样，在 AR12 的较少观测条件态 \(\nu_{A'}^\eta\) 中，约定 \(z\notin D\) 时 \(q_f^+(C_z)=0\)，则
\[
 r_z^{A'}(U_a(f))(\eta)=2\mathbb E_{A'}^\eta q_f^+(C_z),
 \quad v_z^{A'}(\eta)=2\mathbb P_{A'}^\eta(z\in D),
\]
于是
\[
 \mathcal C_{A'}(U_a(f),U_a(f))-\mathcal C_A(U_a(f),U_a(f))
 =4E_\eta\frac{(\mathbb E_{A'}^\eta q_f^+(C_z))^2}{v_z^{A'}(\eta)}.
                                                                  \tag{AR24}
\]
AR22 是穿孔簇的**质量乘积的均值**；AR24 是改变观测集合后、bulk 至孔口**平均质量的平方**。它们在不同条件图中计算，不能假定簇质量独立后互换这两个对象。AR14 使这里的平均质量同时成为真实局部场导数。

若减去平面线性观测 \(B=\sum_zb_z\tau_z\)、\(\sum_z|b_z|<\infty\)，则 AR10 的同源响应还有精确式
\[
 E\operatorname{Cov}(U_a(f)-B,\theta U_a(f)-B\mid\mathcal B_A)
 =2E_\eta\mathbb E_A^\eta\sum_C
   (q_f^+(C)-b_A(C))(q_f^-(C)-b_A(C)),
 \quad b_A(C)=\sum_{z\in A\cap C}b_z.                        \tag{AR25}
\]
已钉住的 \(K\) 上的 \(B\) 部分是常数，不进入连通响应。绝对可和系数通过截断及统一的总质量积界支付 AR25；特别可取 \(B=Z_a\)。单个簇的残差乘积可以有负号，总响应的非负性来自 AR10 的反射条件结构，不能逐簇强行取正。

## 7. 一个真正的孔磁化势上界及其尺度

这里的“容量”是依赖源的 \(\operatorname{Cap}_{a,f}(A)=\mathcal C_A(U_a(f),U_a(f))\)，不预设任何 Laplace 方程、电阻网络或一般集合容量公理。

取固定非负光滑离面包络 \(F\ge|f|\)。在零场自由上半空间，只在孔口正上方 \(v_z=(1,z)\)、\(z\in A\) 加正场 \(\beta_c\)，定义其实际磁化势
\[
 m_{H,A}^+(x)=\nu_H^{\beta_c\mathbf1_{v_A}}(\sigma_x),\qquad
 V_{a,F}(A)=ca^{3-\Delta}\sum_{x\in H_+}F(ax)m_{H,A}^+(x).
                                                                  \tag{AR26}
\]
这里 \(\nu_H\) 的唯一性包含于 AR1/SI6。下面先取有限 \(A\)。

### 定理 AR6：孔势与任意形状的小孔稳定性

对所有有限孔 \(A\)，无须 H2 就有
\[
 \operatorname{Cap}_{a,f}(A)\le V_{a,F}(A)^2.                \tag{AR27}
\]
在 H2 下，若 \(k=|A|\)，则
\[
 V_{a,F}(A)
 \le C_f a^\Delta\sum_{z\in A}(1+|az|)^{-2\Delta}
 \le C_f k a^\Delta,
 \qquad
 \operatorname{Cap}_{a,f}(A)\le C_f k^2a^{2\Delta}.          \tag{AR28}
\]

**证明。** 固定外部平面模式 \(\eta\)。上半条件磁化对孔内各自旋单调，故 \(M_{U_a(F)}\) 的区间宽度为全孔 plus 与全孔 minus 之差。对 signed \(f\)，任意两种孔内模式之间 \(M_{U_a(f)}\) 的差的绝对值，也不超过这个正包络区间宽度。

在半空间上以 \(\beta_c\eta\mathbf1_K\) 为共同 signed 底场、以 \(\beta_c\mathbf1_A\) 为非负增量，DSS 给这个区间宽度至多 \(2V_{a,F}(A)\)。有界区间上任何随机变量的方差至多区间宽度平方的四分之一，平均后即 AR27。

逐次给有限 \(A\) 添加正场。若当前底场 \(b\ge0\)，单场 tilt 给
\[
 \nu_H^{b+\beta_c\delta_v}(\sigma_x)-\nu_H^b(\sigma_x)
 =\frac{\tanh\beta_c\ \operatorname{Cov}_{\nu_H^b}(\sigma_x,\sigma_v)}
         {1+\tanh\beta_c\ \nu_H^b(\sigma_v)}
 \le \tanh\beta_c\ G_H^{\mathrm f}(x,v).
\]
分母至少一由非负场 GKS 支付，协方差比较由 DSS Corollary 1.3 支付。起点无场磁化为零，所以
\[
 0\le m_{H,A}^+(x)
 \le\tanh\beta_c\sum_{z\in A}G_H^{\mathrm f}(x,v_z)
 \le\tanh\beta_c\sum_{z\in A}G(x-v_z).                     \tag{AR29}
\]
对每个 \(z\) 用 SI17 的真实 bulk 包络求和，即得 AR28。没有采用错误的半空间 method of images，也没有假定普通表面磁化指数。\(\square\)

因此一次同时擦除 \(k_a=o(a^{-\Delta})\) 个平面自旋，其预测损失趋零，对孔形状和位置一致。若孔为切向格点圆盘、格点半径 \(L_a\)，充分条件是 \(L_a=o(a^{-\Delta/2})\)；孔可以包含趋于无穷多个格点，但物理半径 \(aL_a\) 仍趋零。AR26--AR27 保留了孔的实际几何磁化势，AR28 只是丢弃形状后的显式面积上界。

## 8. 利用 SI 平均增益：对数块的慢记忆

以下比较为有限能量直接支付，不假定宏观谱隙。

### 引理 AR7：有限孔的明确形式比较

对任意平面 \(F\in L^2(\pi)\) 和有限 \(A\)、\(k=|A|\ge1\)，
\[
 E\operatorname{Var}(F\mid\mathcal B_A)
 \le\frac{e^{12\beta_c k}}4\sum_{z\in A}E|D_zF|^2.         \tag{AR30}
\]
**证明。** 给定 \(\tau_K=\eta\)，孔内实际法 \(\pi_A^\eta\) 的每点条件 odds 落在 \([e^{-12\beta_c},e^{12\beta_c}]\)，由原三维有限能量及塔式期望得到。任何两个孔内模式最多相差 \(k\) 次翻转，所以其概率最大值与最小值之比至多 \(e^{12\beta_c k}\)。令 \(u_A\) 为公平产品法，\(m,M\) 为 \(d\pi_A^\eta/du_A\) 的最小、最大值。于是
\[
 \operatorname{Var}_{\pi_A^\eta}(F)
 \le M\operatorname{Var}_{u_A}(F)
 \le\frac M4\sum_{z\in A}E_{u_A}|D_zF|^2
 \le\frac{M}{4m}\sum_{z\in A}E_{\pi_A^\eta}|D_zF|^2.
\]
中间产品法不等式可直接以有限 Walsh 展开核对：每个非恒定项在左侧计一次，在右侧按其非空支撑大小计数。实际法的全支撑保证所有条件取值合法；平均即 AR30。产品法只作为明确密度比较的参考，没有冒充实际平面法。\(\square\)

SI 的逐点平均界因此另外给
\[
 \operatorname{Cap}_{a,f}(A)
 \le C_f e^{12\beta_c k}a^{2\Delta+1}
          \sum_{z\in A}(1+|az|)^{-4\Delta}.                  \tag{AR31}
\]
单个大孔宜用 AR28；有许多小块时 AR31 的额外 \(a\) 可以相加，二者不能彼此替换。

令 \(W_a=M_{U_a(f)}-Z_a\)，\(\gamma=\min(2\Delta-1,2-2\Delta)>0\)。由 AR4 及 \(D_zZ_a=2ca^{2-\Delta}p_f(az)\)，
\[
 \sum_z E|D_zW_a|^2\le C_f a^\gamma,
 \qquad \|N_a-W_a\|_2=\varepsilon_a\to0.                   \tag{AR32}
\]
任取一族互不相交的有限孔块 \(\mathscr A_a\)，不必覆盖平面，且每块面积至多 \(k_a<\infty\)。每块以速率一按**整块实际条件法**重采样，定义
\[
 \mathcal E_{\mathscr A_a}(F)
 =\sum_{A\in\mathscr A_a}\|(I-Q_A)F\|_2^2.
\]
每个有限 cylinder 只遇到有限多个块，因此和形式稠密；投影有界性、逐项 Fatou 与条件独立副本的收缩证明其闭性和 Markov 性，常数能量为零。其保守自伴半群记为 \(P_t^{\mathscr A_a}\)。这是 NC1 的投影形式证明逐项应用于整块投影，没有假定新过程的谱隙或路径性质。AR30--AR32 给
\[
 \mathcal E_{\mathscr A_a}(W_a)
 \le C_f e^{12\beta_c k_a}a^\gamma.                         \tag{AR33}
\]
因此，只要
\[
 t_a e^{12\beta_c k_a}a^\gamma\longrightarrow0,
\]
用 \((I-P_t^{\mathscr A_a})^{1/2}\) 的 \(L^2\) 收缩先比较 \(N_a,W_a\)，得到
\[
 \begin{split}
 \langle N_a,(I-P_{t_a}^{\mathscr A_a})N_a\rangle^{1/2}
 &\le\varepsilon_a+
       \sqrt{C_f t_a e^{12\beta_c k_a}a^\gamma}\to0,\\
 \boxed{\ \langle N_a,P_{t_a}^{\mathscr A_a}N_a\rangle
          \longrightarrow R_\Delta(f)>0.\ }
 \end{split}                                                   \tag{AR34}
\]
特别 \(k_a\le b\log(1/a)\)、\(0<b<\gamma/(12\beta_c)\) 时，可取

\[
 t_a=o\big(a^{-(\gamma-12\beta_c b)}\big).                  \tag{AR35}
\]
这个结论允许每次更新的格点数趋于无穷，没有把时钟另除以块面积。它仍是辅助平面平衡重采样时间，不能认作 Euclidean 法向时间或原三维 Glauber 动态。

**无速率限制。** 当 \(k_a\to\infty\) 时，本文没有证明 \(\mathcal E_{\mathscr A_a}(N_a)\to0\)。直接比较此能量会遇到 \(e^{12\beta_c k_a}\varepsilon_a^2\)，现有 LS 没有支付其趋零。AR34 刻意采用 \(L^2\) 收缩，所以不需要这个额外速率。

一次孔重采样的非线性结论更强且更简单：\(p_f\) 有界，故 \(Z_a\) 在 \(k\) 个孔点上的区间宽度至多 \(C_fk a^{2-\Delta}\)。AR28、投影收缩和 AR5 给
\[
 \|(I-Q_A)N_a\|_2
 \le\varepsilon_a+C_fk(a^\Delta+a^{2-\Delta}).              \tag{AR36}
\]
所以 \(k_a=o(a^{-\Delta})\) 时，非线性余量本身也抵抗一次整块孔更新，且不需要 \(\varepsilon_a\) 的速率。这个正余量的小孔稳定性是原模型的条件结论，不是通用可观测性假设。

## 9. 一个原最近邻三点链的解析校准

仅为固定系数和抽样法，在原诱导自由域 \(\{-e_1,0,e_1\}\) 取任意有限 \(\beta>0\)，令 \(t=\tanh\beta\)、\(U=\sigma_{e_1}\)。平面仅含原点，\(M_U=t\sigma_0\)，完整开孔后
\[
 \mathcal C_{\{0\}}(U,U)=t^2,\qquad
 r_0(U)=t,\qquad v_0=1.                                    \tag{AR37}
\]
这直接校准 AR8、AR12。两副本的 light-blue 连接必须两份都在三点上恒定且相反，再把两条边打开。三点链配分函数为 \(8\cosh^2\beta\)，故连接概率精确为
\[
 2\left(\frac{e^{2\beta}}{8\cosh^2\beta}\right)^2
      (1-e^{-4\beta})^2
 =\tfrac12\tanh^2\beta.
\]
乘 AR18 的二，恢复 \(t^2\)。这是对一个具体归一化风险的解析核查；没有运行枚举程序，也没有把有限域当成无限临界题面的反例。

## 10. 未能关闭的接口与保留的失败候选

1. **删点后的场不能忽略。** 给定任意混合符号平面后仍有 AR6。直接改用零场穿孔图，会更换实际响应；本稿只在注明 DSS 上界的地方移去场。
2. **两副本的条件权重不能错换。** 先抽一次 \(\eta\sim\mu_K\)、再抽条件独立副本，与两份无条件原副本再条件于在 \(K\) 上相等，具有不同的边缘权重。AR22--AR24 全部使用前者。
3. **局部收敛不足以处理无穷连接。** 随机分歧图的耦合为 \(2\beta_c\)，所以不能直接继承原临界唯一性。本稿用有向事件比较及 AR19 排除了逃逸；没有由此取得其随宏观尺度的幂界。
4. **孔势不是已知 Newton 容量。** AR27 保留真实半空间磁化势；AR28 的面积估计只控制 \(o(a^{-\Delta})\) 个点。固定宏观圆孔通常含 \(O(a^{-2})\) 个点，此处上界不闭合。要改善这一尺度，需证明原最近邻孔磁化势或穿孔簇质量的形状依赖估计，不能插入普通表面指数或 Gaussian Dirichlet 边值公式。
5. **单孔稳定性不等于相加的谱界。** 大量孔同时按全条件法更新的能量，需要控制依赖；AR30 明确付出指数面积代价。AR36 不可对所有孔直接累加，AR34 也没有支付 \(N_a\) 的无速率增长块能量。
6. **二点穿孔响应尚不是 connected 四点。** AR22、AR25 和已知的 \(R_\Delta(f)>0\) 把预测缺口放进了原模型的几何簇质量，但它们仍可只反映二点条件信息。企图由“正穿孔容量”直接给原 bulk 四阶累积量严格下界，尚缺把这些单簇质量送入四源连通几何、并防止其在宏观观测下碎裂或抵消的估计。本文没有证明这样的转移。
7. **慢信息也可以持续隐藏。** NC 的完整审查已经限定 Gaussian 分支只对固定有限 smooth trace、固定响应函数给渐近正交。AR34--AR36 新增了集体小孔稳定性，却没有把这类信息逼近为任何固定 smooth 观测的函数；不能把 decoder 允许随 \(a\) 变化后继续调用旧正交量词。

最具体的后续对象是 AR26 的原最近邻孔磁化势、AR23 的按实际孔口数归一化的穿孔簇质量，以及 AR25 的减去 smooth 线性屏蔽后的簇电荷。它们都是已定义且可直接研究的原模型对象。要排除 Gaussian 分支，仍需一个新的四源连通转移或固定宏观可观测性估计；本稿没有把它作为公理。

## 11. 原始来源、形成归属和执行范围

**已核旧输入。** SI 全文和完整正式 review 支付有限 DSS 的准确 signed 场范围、原临界 plus 磁化消失、固定网格条件核及 H2 包络/影响界。NC 全文和完整正式 review 支付 AR5 的完整线性最优性、正余量、无速率近似及 Gaussian 分支的限定量词。本稿没有重新运行旧 checker，也不新增 LS/BS/IF 或更远祖先的审查票。

**CMR 原始来源。** L. Chayes, J. Machta, O. Redner, *Graphical Representations for Ising Systems in External Fields*, Journal of Statistical Physics **93**, 17--32 (1998)，[作者原 PDF](https://www.math.ucla.edu/~lchayes/lchayes_website_folder/old_publications_folder/cmr_ising.pdf)。新鲜读取了原 PDF 的全部 renderer 文本 LF0--506；另下载原 PDF，用 Poppler 渲染并实际查看印刷 pp.27--30，完整核对 Theorem 2、其证明、p.28 相关函数 remark、Theorem 3 及证明末尾式 (21)。模型和 light-blue 建图说明在原文本中读取。一般 duplication 归该文；AR19 的有向比较是其 Theorem 3 的思想，在本稿中为带随机已钉平面、统一临界出盒界和连接极限重建。网页 screenshot 工具只返回文字占位符，未把该回执计为实际图像阅读；实际图像核读由本地原 PDF 的四张渲染页完成。

**DSS 原始来源。** J. Ding, J. Song, R. Sun, *A New Correlation Inequality for Ising Models with External Fields*, [arXiv:2107.09243v3 原 PDF](https://arxiv.org/pdf/2107.09243)，2022-03-28。此次新鲜核对有限图/场规范、Theorem 1.1、Corollary 1.3、Remarks 1.2/1.4（renderer LF38--141）。另读到了后续介绍及 §2 开头至 LF406，但没有将其计为新的完整双归纳审查。采用的是已完整读过 SI 及其正式独审所绑定的定理；任意孔图的延拓、实际无限连接和容量比较在本稿给出。

**临界连续性来源。** Aizenman--Duminil-Copin--Sidoravicius 的原三维最近邻临界 plus 磁化消失，按本次完整读取的 SI 与正式独审明确范围继承。此次没有重新声称读其全部随机流长证明；没有给它另授审查票。

AR8 的整块孔候选、AR12 的开孔回归和 AR16 的条件分歧图是在检索 CMR 之前独立形成的。root 未提供本稿证明公式；其安排与进度询问不构成形成贡献。一般图形表示已有原始来源，因此这里只主张上述原问题中的新组织、应用和尺度后果，不主张重新发现一般 CMR 定理。

**执行：新数学程序 0；旧 checker 重跑 0；模拟 0。** 未创建 `check/aperture_response.py` 或 JSON。三点链、因子二、有限密度比较和幂次均解析核查。原 PDF 下载及四页 Poppler 渲染是来源阅读，不是数学数值实验。元数据及冻结身份另记于交接，全部 Python 只通过指定 uv/runtime 运行，旧 bytecode 保留。

本稿及其交接是本分支唯一的仓库写入；没有改旧稿、其他 unit、共享汇总、Git 或 Forum。即使全文独审通过，H2、本原场固定纯幂的全实网格法则及全部 Schwartz 混合矩、非 Gaussian 性、完整 OS/clustering、分离点光滑和完整 Möbius/SCT 协变仍未由本稿解决。
