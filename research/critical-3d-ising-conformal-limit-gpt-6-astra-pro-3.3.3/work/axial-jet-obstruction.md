# 轴向二阶数据不足以给出联合 Taylor 展开

日期：2026-10-07。Unit：**Ising 3.3.3**。本稿给出一个辅助 Gaussian 比较场及完全显式的谱计算，不是实际 Ising 模型的反例。

**来源与新增范围。** 最近邻格点 GFF 的方向 Hessian 比较，及其普通方差／反射范数区别，已由 unit 3.3.4 的 [bond-reflection.md §§3–5](https://github.com/TheorySwampland/ising-model/blob/ebb004c0d9f62e2e27cd89c79249941493201241/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/bond-reflection.md) 给出；本次直接读取了该固定版本并独立复算所用部分，Git blob 为 `73ad69adb4c941fdcd623bc95f6d8df875e08a27`。不得把该构造重新认领为本 unit 的原创。

主研究会话提出从该比较的完整 Fourier 式检验联合二阶展开。本稿作者 audit_old_unit 推导下面的联合余项恒等式、显式切向谱聚集，以及无向边 Gaussian 的有限程接触补法。主研究会话另行重算了主要代数和接触补法；本文完成后的独立审查另行记录。作为对照的实际 Ising 定理是 unit 2 的 [anisotropic-contact-covariance.md (1)–(60)](https://github.com/TheorySwampland/ising-model/blob/ebb004c0d9f62e2e27cd89c79249941493201241/research/critical-3d-ising-conformal-limit-2/msg/anisotropic-contact-covariance.md)，Git blob `b40f98171767a6d13992d307873b901de4184b8b`。其在本 unit 的独立审查为 [review-peer-anisotropic-contact.md](review-peer-anisotropic-contact.md)。

本稿的结论只限制从所列二点谱与反射条件推出新结论的逻辑接口。原题的固定幂次、全尺度、非高斯共形极限目标没有因本稿而解决。

## 1. 结论

存在一个中心化、平移不变的三分量 Gaussian 格点场 \(Q\)，满足 \(\sum_iQ_i=0\)，其协方差乘子 \(\mathsf F\) 有以下性质：

1. 底层标量顶点场和无向边场在全部原生坐标站点面、坐标中键面和整数对角面反射正。局部 \(Q\) 使用的每个顶点和边端点都在相应半侧时，继承此正型；没有把跨镜面的局部 stencil 当作半侧点变量。
2. 坐标轴反射固定方向标签，坐标置换相应置换标签；\(Q_i-Q_j\) 在交换 \(i,j\) 的对角反射下为奇。各轴的正转移及相应对角正转移均可在底层反射商中构造。
3. 对任意有限确定性向量系数，普通协方差给一致的 \(\ell^2\) 界。事实上
   \[
   0\preceq\mathsf F(k)\preceq4P,\qquad
   \|\mathsf F(k)-4P\|\le C\sum_i(1-\cos k_i),
   \quad P=I-\frac{\mathbf1\mathbf1^{\mathsf T}}3 .
   \tag{AJ1}
   \]
4. 每条完整坐标轴上都**精确**
   \[
   \mathsf F(te_j)=4P\qquad(-\pi\le t\le\pi).
   \tag{AJ2}
   \]
   因此每条轴线的全部非零 Fourier 系数为零，所有轴向加权谱尾条件都成立。由轴线决定的规范二阶有限程接触项只有 \(\mathsf J=4P\)。
5. 然而
   \[
   \mathsf F(k)-\mathsf J(k)\ne o(|k|^2).
   \tag{AJ3}
   \]
   沿 \(k=(t,t,t)\)，该商的矩阵极限为 \(-P/3\)。

更具体地，切向动量趋零时，普通法向 Fourier 密度一致趋于其轴线密度，但二次加权正谱矩不连续；其质量聚集到转移特征值 \(1\)。这精确实现了上述 Ising 来源仍然缺少的一致可积性，而不是破坏它已经证明的任何结论。

## 2. 已发表的 GFF 比较与其真实反射条件

坐标编号为 \(0,1,2\)，设
\[
\omega_i(k)=2(1-\cos k_i),\qquad
\Omega(k)=\sum_i\omega_i(k),\qquad v_i=Pe_i .
\tag{AJ4}
\]
取 \(\mathbb Z^3\) 上的中心化最近邻无质量 GFF \(\phi\)，其协方差为
\[
\mathbb E\phi_0\phi_x=
\int_{[-\pi,\pi]^3}\frac{e^{ik\cdot x}}{\Omega(k)}
\frac{dk}{(2\pi)^3}.
\tag{AJ5}
\]
三维的原点奇性可积，故局部变量及其有限次多项式均有有限矩。定义
\[
E_i(x)=-\Delta_i\phi(x)
=2\phi_x-\phi_{x+e_i}-\phi_{x-e_i},
\qquad Q^{(0)}=PE .
\tag{AJ6}
\]
这只是 peer 使用的 Hessian 比较的整体符号选择，协方差与反射结论相同。其乘子为
\[
\mathsf F_0(k)=\frac{P\omega(k)\omega(k)^{\mathsf T}P}{\Omega(k)}
=\frac{(\sum_i\omega_i v_i)(\sum_i\omega_i v_i)^{\mathsf T}}
{\Omega(k)} .
\tag{AJ7}
\]
在 \(k=0\) 取连续延拓 \(\mathsf F_0(0)=0\)。因为
\(\|P\omega\|^2\le\Omega^2\)，有
\(0\preceq\mathsf F_0\preceq\Omega P\preceq12P\)。
这给任意有限有符号系数的普通 \(\ell^2\) 协方差界。

### 2.1 底层反射正性及极限次序

先在有限反射对称自由图上加入严格正质量。坐标站点面及
\(x_i-x_j=c\) 的整数对角面把最近邻图分成两个严格半侧和固定平面；一条最近邻边不能跳过该平面。条件于平面上的标量 \(\phi\)，两个半侧的 Gaussian 密度分解成反射对应的因子，故闭半侧代数反射正。

其余 \(x_i+x_j=c\) 型原生对角面由坐标反射共轭得到；底层协方差及无向边集合具有完整立方对称。

坐标中键面的穿越项为正系数的
\(\exp(\phi_-\phi_+)\) 型正核；其幂级数是非负的反射平方和。先固定质量取无限体积极限，再取质量趋零，(AJ5) 的局部协方差和 Gaussian 多项式矩收敛，把这些正型传到同一个平移不变无质量态。这里不把有限自由无质量图的常数零模当作概率分布。

每个 \(E_i\) 在坐标反射下为偶标量；交换 \(i,j\) 的反射交换 \(E_i,E_j\)，故其差为奇。沿任一坐标法向以及 \(x_i-x_j\) 法向，stencil 都只使用中心和相邻两层。反射继承要求**全部 stencil** 在闭半侧；对位于镜面中心且横跨镜面的差场不作正型声明。

### 2.2 真正需要的正转移与两种谱号

在底层闭半侧反射商中，正向平移 \(U\) 对称。平移不变的普通 \(L^2\) 界和二进制反射 Cauchy–Schwarz 给
\[
\|UF\|_\theta\le
\|F\|_\theta^{1-2^{-m}}
(\mathbb E|F|^2)^{2^{-m}/2}.
\tag{AJ8}
\]
先处理零向量，再令 \(m\to\infty\)，得到收缩 \(T\)。坐标中键面正性给 \(T\ge0\)，所以 \(0\le T\le I\)。

对任意有限切向组合，把偶场 \(X_a=a^{\mathsf T}Q^{(0)}\) 的中心放在 \(e_j\)，其法向支撑为 \([0,2]\)。具体取
\[
F_b=\sum_{z:\,z_j=0}b_zX_a(z+e_j),\qquad
c_m[b]=\sum_{z,w}\overline b_zb_w
\mathbb E[X_a(z)X_a(w+me_j)] .
\]
反射作用于复系数时取共轭，因此
\[
c_{n+2}[b]=(F_b,T^nF_b)_\theta,\qquad n\ge0,
\tag{AJ9}
\]
以及全部 \(T^n(I-T)^m\) 正型成立。谱起始滞后为二，没有擅自补入短滞后。

对角面取 \(q=x_i-x_j\)、\(v=e_i-e_j\)。一步 \(U_v\) 使 \(q\) 增加二。该一步的正性由真实整数平面 \(q=1\) 给出：反射 \(\theta_1\) 满足 \(\theta_1U_v=\theta_0\)，从而
\((F,U_vF)_{\theta_0}\ge0\)。同样得到正收缩。将奇场 \(Q_i^{(0)}-Q_j^{(0)}\) 中心放在 \(v\)，支撑最低层为 \(q=1\)，得到
\[
-c_{n+2}^{\,ij}[b]=(F_b,T_v^nF_b)_{\theta_0}.
\tag{AJ10}
\]
这里 \(F_b=\sum_{q(z)=0}b_z(Q_i^{(0)}-Q_j^{(0)})(z+v)\)，
\(c_m^{\,ij}[b]\) 按同一切向组合定义，但法向位移为 \(mv\)。
另一法向奇偶类取基点 \(e_i\)、镜面 \(q=1\)，用平移后的相同论证。
所以来源所用的轴向正 Hausdorff 谱、对角奇场负 Hausdorff 谱及矩阵切片符号全部保留。该推导使用原生整数对角反射，没有假设半格对角平移。

各方向协方差在远处满足 \(O((1+|x|)^{-5})\)。这也可直接重算：\(\omega_i\omega_j/\Omega\) 在零外光滑，近零的 \(\gamma\) 阶导数为 \(O(|k|^{2-|\gamma|})\)；频率半径 \(2^{-r}\) 的光滑环带贡献不超过
\(C_N2^{-5r}(1+2^{-r}|x|)^{-N}\)。取 \(N>5\) 并求和即得该界。因此 peer 的线协方差可和条件、普通方差切片条件也全部适用。这里仍是其 Gaussian 比较，未保留 Ising 的乘积恒等式或 current 结构。

## 3. 轴向 jet 与联合残差的精确代数

定义有限程乘子
\[
\mathsf J_0(k)=\sum_i\omega_i(k)v_iv_i^{\mathsf T}.
\tag{AJ11}
\]
沿任一轴线，(AJ7) 精确给
\[
\mathsf F_0(te_j)=\omega_j(t)v_jv_j^{\mathsf T}
=t^2v_jv_j^{\mathsf T}+O(t^4).
\tag{AJ12}
\]
故轴向二阶系数为 \(B_j^{(0)}=v_jv_j^{\mathsf T}\)，其规范格点二阶接触项正是 \(\mathsf J_0\)。该轴线的系数为
\[
C_0^{(j)}=2v_jv_j^{\mathsf T},\quad
C_{\pm1}^{(j)}=-v_jv_j^{\mathsf T},\quad
C_n^{(j)}=0\quad(|n|\ge2).
\tag{AJ13}
\]
它们是**横向零频密度**的 Fourier 系数，不能误写成未求横向 Fourier 的点对协方差。

展开加权方差恒等式可得，在 \(\Omega>0\) 时
\[
\boxed{\quad
\mathsf R(k):=\mathsf F_0(k)-\mathsf J_0(k)
=-\frac1{\Omega(k)}
\sum_{i<j}\omega_i(k)\omega_j(k)
(e_i-e_j)(e_i-e_j)^{\mathsf T}.
\quad}
\tag{AJ14}
\]
这里用了 \(v_i-v_j=e_i-e_j\)。因此 \(\mathsf R\preceq0\)，
\(\|\mathsf R\|\le C\Omega\)，并且 \(\mathsf R\) 在每条坐标轴上精确为零。但沿体对角线，\(\omega_i(t,t,t)=\omega(t)\)、\(P\mathbf1=0\)、\(\sum_i v_iv_i^{\mathsf T}=P\)，所以
\[
\mathsf F_0(t,t,t)=0,\quad
\mathsf J_0(t,t,t)=\omega(t)P,\quad
\frac{\mathsf R(t,t,t)}{|(t,t,t)|^2}
\longrightarrow-\frac13P.
\tag{AJ15}
\]
这已经反驳由上述零接触比较的轴向二阶数据推出联合 little-\(o\) 的尝试。

而且这里不存在另一个未被发现的联合二次 Taylor 多项式。若该多项式存在，每个坐标的偶性都禁止混合单项式 \(k_ik_j\)；轴线 (AJ12) 又唯一确定所有 \(k_j^2\) 的系数。所得多项式在体对角线上为 \(t^2P\)，与 (AJ15) 矛盾。

下面把严格正接触、Gaussian 性以及底层完整原生 RP 同时加入，避免把 \(\kappa=0\) 当作某个必要边界例外。

## 4. 正接触的两种补法必须区分

### 4.1 点向量白噪声只给缓冲后的反射结论

若直接加入独立的迹零点向量白噪声 \(W_x\)，协方差为
\(\kappa P\,1_{x=y}\)，则乘子增加 \(\kappa P\)。
分离的反射支撑间，这一项精确为零；所有滞后至少二的正、负谱号不变。

但若规定方向标签随对角反射交换，就不能宣称这个点向量白噪声在含镜面的整个代数上 RP。对固定在 \(x_i=x_j\) 镜面上的点和 \(u=e_i-e_j\)，反射把 \(u^{\mathsf T}W_x\) 变为其负值，于是
\[
\mathbb E[(\Theta u^{\mathsf T}W_x)(u^{\mathsf T}W_x)]
=-\kappa|u|^2<0.
\tag{AJ16}
\]
因此下面不用这种未缓冲的点向量 RP 声明。只知道白接触在分离支撑反射商中为零，不足以把它当作含镜面奇向量的底层正模型。

### 4.2 无向边标量 Gaussian 给合法的有限程补法

在每条无向最近邻边 \(e\) 上取独立标准实 Gaussian \(\eta_e\)，与 \(\phi\) 独立，并令
\[
H_i(x)=\frac{\eta_{\{x,x+e_i\}}+\eta_{\{x-e_i,x\}}}{2},
\qquad
Q^{(\kappa)}=P(E+\sqrt\kappa\,H),\qquad \kappa>0 .
\tag{AJ17}
\]
该场仍然联合 Gaussian。

边变量在反射下作为**无向边标量**变换。半侧边代数只使用两个端点均在相应闭半侧的边。站点面或整数对角面上，两侧边集合的交集恰为完全落在固定平面内的边；这些边逐点固定。条件于它们，独立边 Gaussian 的两侧分解给 RP。坐标中键面两侧可用的边集合不交，也直接给 RP；穿过该面的边不被误算进任一端点完全在半侧的代数。

因此底层 \((\phi,\eta)\) 的乘积态在前述所有原生面 RP，包含其合法镜面变量。\(H_i\) 与 \(E_i\) 的方向变换和三层支撑相同，(AJ8)–(AJ10) 对 \(Q^{(\kappa)}\) 继续成立。这里没有 (AJ16) 的镜面奇向量问题：位于镜面中心的奇方向差的 stencil 跨镜面，本来就不属于该半侧代数；完全落在固定平面内的无向边各自反射为正标量。

直接利用同一无向边的重合，得到
\[
\mathbb E[H_i(x)H_j(y)]
=1_{i=j}\left[
\frac12\,1_{x=y}
+\frac14\,1_{y=x+e_i}
+\frac14\,1_{y=x-e_i}\right].
\tag{AJ18}
\]
因而 \(H\) 的对角乘子为
\(\operatorname{diag}((1+\cos k_i)/2)
=I-\operatorname{diag}(\omega_i)/4\)。
由独立性，
\[
\boxed{\quad
\mathsf F_\kappa
=\mathsf F_0+\kappa P-\frac\kappa4\mathsf J_0.
\quad}
\tag{AJ19}
\]
其接触系数严格为 \(\kappa P\)，轴向系数及规范有限程接触项为
\[
B_j^{(\kappa)}=(1-\kappa/4)v_jv_j^{\mathsf T},\qquad
\mathsf J_\kappa=\kappa P+(1-\kappa/4)\mathsf J_0 .
\tag{AJ20}
\]
最关键的是
\[
\mathsf F_\kappa-\mathsf J_\kappa
=\mathsf F_0-\mathsf J_0=\mathsf R.
\tag{AJ21}
\]
这不是加入一个不合法的点向量反射模型，而是加入由真正原生 RP 的底层标量边变量产生的有限程接触及二阶修正。

特别取 \(\kappa=4\)。此时
\[
\mathsf F_4=4P+\mathsf R,\quad
\mathsf F_4(te_j)=4P,\quad B_j^{(4)}=0,\quad
\mathsf J_4=4P.
\tag{AJ22}
\]
正性直接来自 (AJ17) 的协方差构造；(AJ14) 又给
\(\mathsf F_4\preceq4P\)，故 (AJ1)–(AJ3) 全部成立。
三个轴线的全部非零 Fourier 系数精确消失，仍未阻止 (AJ15)。

有限程边补项不改变远处的 \(O(|x|^{-5})\) 界。对于固定正物理反射间距的光滑源，边补项的反射配对在足够大尺度精确为零。因此 peer 在上述 GFF 比较中已证明的某些正 profile 的平方反射范数 \(\sim c_hN\)，对这一正接触补法仍成立；这个范数结论的来源仍是 peer 的 §§4–5，不是本文重新提出的构造。

## 5. 显式纤维：轴线谱尾为零而附近加权质量不一致可积

固定法向 \(j\)，另两轴记为 \(i,l\)。令
\[
u=e_i-e_l,\quad k_j=s,\quad k_i=t,\quad k_l=0,\quad
\varepsilon=2(1-\cos t)>0,\quad
\cosh E=1+\frac\varepsilon2,\quad \lambda=e^{-E}.
\tag{AJ23}
\]
\(u\perp\mathbf1\)、\(u\cdot v_j=0\)、\(u\cdot v_i=1\)。
所以在 \(\kappa=4\) 的合法模型中，完整标量法向纤维精确为
\[
f_t(s):=u^{\mathsf T}\mathsf F_4(s e_j+t e_i)u
=8-\varepsilon+\frac{\varepsilon^2}{2(1-\cos s)+\varepsilon}.
\tag{AJ24}
\]
轴线上 \(f_0(s)=8\)。并且
\[
\sup_{-\pi\le s\le\pi}|f_t(s)-8|
\le\varepsilon=O(t^2)\longrightarrow0.
\tag{AJ25}
\]
这是**整个法向周期上的一致密度收敛**，不是只沿一条法向射线取极限。

当 \(t\ne0\)，几何 Poisson 级数给
\[
\frac1{2(1-\cos s)+\varepsilon}
=\frac1{2\sinh E}
\sum_{n\in\mathbb Z}\lambda^{|n|}e^{ins}.
\tag{AJ26}
\]
故对所有 \(n\ge1\)，尤其来源所需的 \(n\ge2\)，
\[
c_n(t)=\frac{\varepsilon^2e^{-nE}}{2\sinh E}>0.
\tag{AJ27}
\]
该式符合实际正转移构造；其从滞后二起始的 Hausdorff 测度为
\[
\mu_t=c_2(t)\,\delta_\lambda,\qquad
c_{n+2}(t)=\int r^n\,d\mu_t(r),\qquad n\ge0.
\tag{AJ28}
\]
当 \(t=0\)，完整轴线密度恒定，故 \(\mu_0=0\)。
由于 \(\varepsilon\sim E^2\)，\(\mu_t\) 的总质量
\(c_2(t)\sim E^3/2\to0\)，无权谱测度确实弱收敛到零。

然而来源轴向二阶公式中的精确正加权矩为
\[
\begin{aligned}
S(t)&:=\sum_{n\ge2}n^2c_n(t)\\
&=\frac{\varepsilon^2}{2\sinh E}
\left[\frac{\lambda(1+\lambda)}{(1-\lambda)^3}-\lambda\right]\\
&=\int\frac{4-3r+r^2}{(1-r)^3}\,d\mu_t(r)
\longrightarrow1 .
\end{aligned}
\tag{AJ29}
\]
证明最后极限只需
\(\varepsilon^2\sim E^4\)、\(2\sinh E\sim2E\)、
\(\lambda(1+\lambda)/(1-\lambda)^3\sim2/E^3\)。
而 \(S(0)=0\)。

为避免归一化歧义，裸逆三阶矩和来源 Poisson 逆三阶核分别为
\[
\int(1-r)^{-3}\,d\mu_t(r)\longrightarrow\frac12,\qquad
\int\frac{1+r}{r(1-r)^3}\,d\mu_t(r)\longrightarrow1.
\tag{AJ30}
\]
第二式在本例单原子支撑上无 \(r=0\) 问题；足够小 \(t\) 时其支撑还落在来源所用的高谱区 \(r\ge1/2\)。两种核同阶，但不能把它们的极限常数混同。

对每个固定 \(M\)，由 (AJ27) 可得有限和
\(\sum_{2\le n\le M}n^2c_n(t)\to0\)。结合 (AJ29)，
\[
\lim_{t\to0,\ t\ne0}\sum_{n>M}n^2c_n(t)=1
\qquad(M\ge2).
\tag{AJ31}
\]
因此任意切向零频邻域内，二次谱尾都不一致小。
在测度形式中，几乎为零的无权质量聚集到 \(r=1\)，乘上逆三阶核后留下正的有限质量。这正是从轴线到邻近纤维缺失的一致可积性。

这里没有把底层 GFF 在切向零频上的发散一维积分当作有限量使用：轴线密度始终先从已抵消的完整乘子 (AJ19) 取连续限制。对 \(t\ne0\) 才用 (AJ26)，而 \(\mu_0=0\) 单独由 (AJ22) 确定。

## 6. 全矩阵纤维与来源条件的额外核对

对一般切向频率 \(p\)，写
\[
\Lambda=\sum_{r\ne j}\omega_r,\quad
b=\sum_{r\ne j}\omega_rv_r,\quad d=b-\Lambda v_j.
\]
在 \(\Lambda>0\) 时，多项式除法给
\[
\mathsf F_0
=\omega_jv_jv_j^{\mathsf T}
+v_jb^{\mathsf T}+bv_j^{\mathsf T}
-\Lambda v_jv_j^{\mathsf T}
+\frac{dd^{\mathsf T}}{\omega_j+\Lambda}.
\tag{AJ32}
\]
因此 \(\mathsf F_4\) 中的 \(\omega_jv_jv_j^{\mathsf T}\) 与有限程补项精确抵消。在固定 \(p\) 下，它是一个与 \(s\) 无关的矩阵加上最后一个正 Poisson 矩阵。于是全部 \(n\ge1\) 的矩阵系数是
\[
C_n(p)=\frac{dd^{\mathsf T}}{2\sinh E}\,e^{-nE},
\qquad \cosh E=1+\Lambda/2.
\tag{AJ33}
\]
不只是选定 \(u\) 的标量纤维碰巧为正。

此外 \(\|b\|+\|d\|\le C\Lambda\)，(AJ32) 给从一般切向 \(p\to0\) 到对应完整轴线的法向密度一致收敛，误差为 \(O(\Lambda)\)。在正坐标频率中，这个例子甚至无需短滞后修正就具有 Loewner 单调性：
\[
\frac{\partial\mathsf F_4}{\partial\omega_j}
=-\frac{dd^{\mathsf T}}{(\omega_j+\Lambda)^2}\preceq0
\qquad(\Lambda>0).
\tag{AJ34}
\]
轴向偶性把它解释为 \(0<s<\pi\) 上的法向单调性。与来源一致的短滞后校正、原点本质一致极限、轴线加权尾有限以及全矩阵 \(O(|k|^2)\) 控制，均不能排除此例的联合二阶非多项式项。

| 所核条件 | 本例中的精确实现 |
|---|---|
| 实平移不变、全立方方向标签 | 底层 GFF 与无向边标量 Gaussian；(AJ6)、(AJ17) |
| 原生闭半側 RP 及正转移 | 全部 stencil／边端点的真实支撑；(AJ8)–(AJ10)、§4.2 |
| 对角差的奇性与负尾谱号 | 标签交换及对角整数正转移；(AJ10) |
| 一致普通 \(\ell^2\) 协方差界 | \(0\preceq\mathsf F_4\preceq4P\) |
| 严格正的常数接触 | \(\mathsf F_4(0)=4P\) |
| 联合二阶上界 | (AJ14)、(AJ22) |
| 每轴二阶展开及全部轴向谱尾 | 每条轴线精确常数，(AJ22) |
| 无权纤维密度一致收敛 | (AJ25)、(AJ32) |
| 邻近纤维二次谱矩一致可积 | **失败**，(AJ29)–(AJ31) |
| 联合 Taylor little-\(o\) | **失败**，(AJ15)、(AJ21) |

## 7. 与实际 Ising 目标的边界

本例没有反驳 unit 2 的实际 Ising 定理；其各条已证结论与本例完全相容。它证明的是：即使把轴线结论加强到精确有限程乃至精确常数，也不能只用上述协方差界、方向对称、真实原生 RP、正转移和符号信息补出联合 little-\(o\)。需要额外的实际模型输入，或者一个确实控制切向谱质量的独立论证。

最直接的不匹配是全局符号翻转。辅助底层 Gaussian 系统的自然全局翻转为
\((\phi,\eta)\mapsto(-\phi,-\eta)\)，在其下 \(Q^{(4)}\) 为奇；原始 Ising 的方向键在 \(\sigma\mapsto-\sigma\) 下为偶。这里的局部量也是无界的 Gaussian 线性量，而非同一序参量的有界 Ising 自旋乘积。仅有二点级反射和衰减条件不能恢复这些偶扇区／复合算符限制。

本例也不提供 Ising 特殊共形 Ward 余项的任何非消失下界，不证明其非高斯性失败，不决定实际模型是否最终有联合二阶展开。对实际 Ising 的任何加强仍必须按该模型的假设、完整证明和来源判断；各 unit 没有优先裁决地位。

本文所有比较计算都是精确格点代数、Gaussian 反射和显式几何级数，没有使用数值拟合、数值物理模拟、假定的三维临界指数或连续应力张量。
