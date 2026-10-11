# TL：任意边界的条件温度似然与真正无限上侧态的场窗口

Unit：Ising 3.3.7；batch011；作者：thermal_localization011。日期：2026-10-11 UTC。

**状态：作者完整证明，待非贡献者独立审查；完整题面仍 OPEN。** 输入快照为 `10ca00b79a25321da9d5e850f9a72963e11e7dde`。本稿使用 batch010 的 TG/TW 及其完整指定审查，但不把自由边界 TG 的零场配对直接套到固定边界。

## 1. 结果、真实对象及代价

本稿把温度变化写进真正无限体积 Gibbs 态的 DLR 条件核。先保留上侧态已经形成的外部自旋分布，再只把一个大盒内的真实最近邻能量降回临界温度。新的统一条件似然界允许外侧自旋任意混合正负。

记原临界无限自由态为 \(\mu_c\)，原临界有限自由盒为 \(\mu_{R,c}^{\rm f}\)，并设
\[
\Lambda_R=[-R,R]^3\cap\mathbb Z^3,\quad
S_R=\mu_{R,c}^{\rm f}\Big(\sum_{x\in\Lambda_R}\sigma_x\Big)^2,
\quad a_r=\mu^{+}_{\Lambda_r,\beta_c}(\sigma_0).
\tag{TL1}
\]
正边界指所有**外侧**最近邻自旋固定为 \(+1\)，不是把盒内最外层删掉。\(a_r\downarrow0\) 来自已知原模型临界磁化连续性；本稿不赋予它一个未知幂率。

对任意真实无限体积 Gibbs 态 \(\nu\)（逆温 \(\beta_c+\delta\)、零磁场），本稿证明存在一个有限盒概率律 \(\lambda\)，满足
\[
\chi^2(\nu\!\restriction_{\Lambda_R}\Vert\lambda)
 \le e^{72\delta^2 S_R}-1,
\qquad 0\le\delta\sqrt{S_R}\le1/100.
\tag{TL2}
\]
\(\lambda\) 是使用 \(\nu\) 的实际外部环境分布混合而成的**临界条件核**，通常不是临界自由盒或 \(\mu_c\) 的边缘。它与 \(\mu_c\) 的局部差异由 \(a_r\) 明确支付。

取与 TW 相同的固定非负非零 \(\psi\in C_c^\infty\) 和真实参考方差
\[
\Gamma_N^2=\mu_c\Big(\sum_x\psi(x/N)\sigma_x\Big)^2,
\quad
X_N=\Gamma_N^{-1}\sum_x\sigma_x\delta_{x/N}\quad(\mu_c),
\quad
Z_N=\Gamma_N^{-1}\sum_x\sigma_x\delta_{x/N}\quad(\nu_N).
\tag{TL3}
\]
所有充分大**实数** \(N\) 都纳入。\(\nu_N\) 可以是 \(\beta_c+\delta_N\) 的无限自由态、正态、负态，或该温度下任一 Gibbs 态；每个 \(N\) 的热力学极限已经完成。

本稿的场窗口是
\[
\boxed{
 R_N/N\longrightarrow\infty,\qquad
 \delta_N\sqrt{S_{R_N}}\longrightarrow0,\qquad
 \kappa_N:=\frac{N^3}{\Gamma_N}a_{\lfloor R_N/2\rfloor}\longrightarrow0.}
\tag{TL4}
\]
在此窗口，\(X_N,Z_N\) 的整个场律渐近相同，所有固定阶、全部实 Schwartz 混合矩之差趋零；同一固定纯幂规范也可双向继承。第 6–8 节给出完整证明。红外界给 \(S_R\le CR^5\)，所以一个较易读的充分热条件是 \(\delta_NR_N^{5/2}\to0\)。

相较 batch010，这里确实覆盖先取无限体积的上侧态；代价是更窄的温度预算和明确的临界正边界模量。它没有把 \(\delta_NN^2\to0\) 升格为无限上侧态定理，也没有证明完整原题所需的纯幂、非 Gaussian 幅度或共形性。

## 2. 外场比较输入及一个 FKG 方差引理

### 2.1 实际采用的外部定理

Ding–Song–Sun，*A New Correlation Inequality for Ising Models with External Fields*，arXiv:2107.09243v3（2022-03-28），Corollary 1.3，公式 (1.4)，对任意有限铁磁图、任意实外场 \(h\) 给
\[
0\le C_h(x,y):=\operatorname{Cov}_h(\sigma_x,\sigma_y)
 \le G_0(x,y):=\mu_0(\sigma_x\sigma_y).
\tag{TL5}
\]
左侧是 FKG，右侧是该文的定理；零场比较态使用**同一个有限顶点集及内部耦合**。固定边界造成的场可以混合正负。可读原始来源为 [arXiv PDF](https://arxiv.org/pdf/2107.09243v3)。本分支实际成功打开的是不带版本后缀的 [PDF URL](https://arxiv.org/pdf/2107.09243)，页首确认 v3，13 页；HTML 请求失败。

已完整读取模型 (1.1)、Theorem 1.1、Corollary 1.3，§2 主定理证明（含 Lemma 2.1 的完整证明），以及 §3 中 Corollary 1.3 的两个证明。该定理是已发表输入，不算本批新定理。这里不采用其只适用于 \(\beta<\beta_c\) 的指数混合推论。

不能把 TL5 理解为以 \(G_0\) 为所有带符号方向代理的 Loewner 次序。后文带符号源均先取正包络。

### 2.2 FKG 把坐标振幅转成一个线性磁化方差

**引理 TL-A。** 设 \(\mu_h\) 是有限铁磁 Ising 律，外场任意。若实函数 \(F\) 满足每个坐标的振幅
\[
\sup_{\sigma_{V\setminus\{x\}}}
 |F(\sigma_x=1)-F(\sigma_x=-1)|\le2\ell_x,
\qquad \ell_x\ge0,
\]
则
\[
\operatorname{Var}_{\mu_h}F
\le\operatorname{Var}_{\mu_h}\Big(\sum_x\ell_x\sigma_x\Big)
\le\ell^{\mathsf T}G_0\ell.
\tag{TL6}
\]

**证明。** 令 \(L=\sum_x\ell_x\sigma_x\)。坐标翻转的振幅条件保证 \(L+F,L-F\) 都递增。FKG 给
\[
0\le\operatorname{Cov}(L+F,L-F)=\operatorname{Var}L-\operatorname{Var}F.
\]
再因 \(\ell\ge0\)，逐项使用 TL5 得第二步。这里不涉及谱隙或对一般函数的平均梯度 Poincaré 常数。\(\square\)

同一个 TL5 还给任意实源 \(b\) 的**中心化**指数界
\[
\mu_h\exp\{t(M_b-\mu_hM_b)\}
\le\exp\{t^2|b|^{\mathsf T}G_0|b|/2\},
\qquad M_b=\sum_x b_x\sigma_x,\quad t\in\mathbb R.
\tag{TL7}
\]
证明只需沿外场 \(h+tb\) 微分 \(\log Z\)：二阶导数是
\(b^{\mathsf T}C_{h+tb}b\le |b|^{\mathsf T}G_0|b|\)。TL5 允许这个路径上的所有混合符号场。两次积分并扣掉零点切线即得 TL7；并未对一个函数上界求导。

## 3. 有限图上统一于外场的正耦合插入

在有限顶点集 \(V\) 上取对称耦合矩阵 \(J,R\)，非对角元非负。对角元只给常数，以下置零。任意 \(h,u\in\mathbb R^V\)，定义
\[
\mu_s^{h,u}(\sigma)\propto
 \exp\{\tfrac12\sigma^{\mathsf T}(J+sR)\sigma+(h+su)\cdot\sigma\},
\quad F=\tfrac12\sigma^{\mathsf T}R\sigma+u\cdot\sigma,
\quad\ell_x=\sum_{y\ne x}R_{xy}+|u_x|.
\tag{TL8}
\]
所有耦合与场有限。另记同耦合的零场自由律为 \(\varphi_s\)，其基准二点矩阵为 \(G\)。与 TG 完全相同，
\[
K=G^{1/2}RG^{1/2},\quad b=\|K\|_{\rm op},\quad
T=\operatorname{Tr}(K^2),\quad V_\ell=\ell^{\mathsf T}G\ell.
\tag{TL9}
\]
\(R,K\) 可以不定；使用的是非负原边系数，不是半正定性。

给定 \(\delta\ge0\)，若 \(4\delta b<1\)，设
\[
e_\delta=
\sqrt{\exp\!\left(\frac{4\delta^2T}{1-4\delta b}\right)-1},
\qquad A_\delta=1+\sqrt2\,e_\delta.
\tag{TL10}
\]
TG-B/C 在零场族 \(\varphi_s\) 上适用，故正源方差的单调性及 TG20 给
\[
\varphi_s(M_\ell^2)
\le\varphi_{2\delta}(M_\ell^2)
\le A_\delta V_\ell,
\qquad 0\le s\le2\delta.
\tag{TL11}
\]
\(4\delta b\) 不是排版多出的因子：为支付任意场条件似然的两倍倾斜，先要在自由族的 \(2\delta\) 端点使用 TG 的两倍似然估计。

**命题 TL-B。** 在 TL8–TL10 下，统一于所有 \(h\)，
\[
\begin{split}
\log\big(1+\chi^2(\mu_\delta^{h,u}\Vert\mu_0^{h,u})\big)
 &\le A_\delta V_\ell\delta^2,\\
D(\mu_0^{h,u}\Vert\mu_\delta^{h,u}),\quad
D(\mu_\delta^{h,u}\Vert\mu_0^{h,u})
 &\le\tfrac12 A_\delta V_\ell\delta^2.
\end{split}
\tag{TL12}
\]

**证明。** \(F\) 的半振幅至多 \(\ell_x\)。在每个 \(s\in[0,2\delta]\)，TL-A 和 TL11 给真实条件评分的 Fisher 信息
\[
I_s=\operatorname{Var}_{\mu_s^{h,u}}F\le A_\delta V_\ell.
\]
令 \(g(s)=\log\mu_0^{h,u}e^{s(F-\mu_0^{h,u}F)}\)。有限和微分给 \(g''(s)=I_s\)、\(g(0)=g'(0)=0\)。精确似然身份为
\[
\log(1+\chi^2)=g(2\delta)-2g(\delta)
 =\int_0^\delta sI_s\,ds+
   \int_\delta^{2\delta}(2\delta-s)I_s\,ds.
\tag{TL13}
\]
两个三角权重总质量为 \(\delta^2\)。反向熵是
\(g(\delta)=\int_0^\delta(\delta-s)I_sds\)，正向熵是
\(\delta g'(\delta)-g(\delta)=\int_0^\delta sI_sds\)。这就证明全部常数和方向。\(\square\)

这是用已支付的**自由**有限温度比较控制**任意场**的条件温度路径，而不是把基准 Fisher 界无依据地沿温度延伸。

## 4. 原最近邻盒：包括所有外侧自旋

对外侧配置 \(\eta\in\{-1,1\}^{\partial^{\rm out}\Lambda_R}\)，令
\[
k_x^\eta=\sum_{y\notin\Lambda_R:\ |x-y|_1=1}\eta_y,
\quad
F_R^\eta(\sigma)=
 \sum_{\{x,y\}\subset\Lambda_R:\ |x-y|_1=1}\sigma_x\sigma_y
 +\sum_{x\in\Lambda_R}k_x^\eta\sigma_x.
\tag{TL14}
\]
每条内部无向边、每条跨边界边均只计一次。条件律
\(\gamma_{R,\beta}^{\eta}\propto e^{\beta F_R^\eta}\)
恰是原模型的 DLR 核。对 TL8 取
\(J=\beta_c A_R,R=A_R,h=\beta_ck^\eta,u=k^\eta\)，则
\[
\ell_x=\deg_{\Lambda_R}(x)+|k_x^\eta|\le6,
\qquad V_\ell\le36S_R.
\tag{TL15}
\]

这里只用 \(0\le G_{xy}\le1\) 和 \(\|A_R\|_{\rm op}\le6\)，已有
\[
\|G\|_{\rm op}\le\|G\|_{\rm HS}\le\sqrt{S_R},\quad
b\le6\sqrt{S_R},\quad
T\le36\operatorname{Tr}G^2\le36S_R.
\tag{TL16}
\]
中间的迹界为 Hilbert–Schmidt Cauchy–Schwarz，与 TG/TW 相同，不要求邻接矩阵半正定。若 \(\delta\sqrt{S_R}\le1/100\)，则
\[
4\delta b\le24/100,\qquad
\frac{4\delta^2T}{1-4\delta b}
\le\frac{144/10000}{1-24/100}<1/3.
\]
利用 \(e^q-1\le q/(1-q)\)（\(0\le q<1\)），得 \(e_\delta^2\le1/2\)，所以 \(A_\delta\le2\)。TL12 因此给
\[
\sup_\eta\chi^2(
 \gamma_{R,\beta_c+\delta}^{\eta}\Vert
 \gamma_{R,\beta_c}^{\eta})
\le e^{72\delta^2S_R}-1=:\varepsilon_{R,\delta}^2.
\tag{TL17}
\]
相应双向相对熵至多 \(36\delta^2S_R\)，条件 TV 至多 \(\varepsilon_{R,\delta}/2\)。这里的 \(\eta\) 可以来自任一高于临界点的无限态；没有预先限制其分布。

采用 TG 已核对的原临界红外点态界，以及其 TG24 壳层和计数，
\[
S_R\le |\Lambda_R|\max_x\sum_yG_{xy}
\le2133 C_{\rm IR}R^5\qquad(R\ge1).
\tag{TL18}
\]
故 \(\delta R^{5/2}\to0\) 足以使 TL17 误差趋零。\(R^{5/2}\) 是这个统一边界论证的预算，不是热临界指数。原模型更精细的有限自由 \(S_R\) 可以原样留在 TL17。

## 5. 先取无限体积：环境混合必须保留

**命题 TL-C（局部配置版本）。** 取任意 \(\nu\in\mathcal G(\beta_c+\delta,0)\)，其在有限外边界上的分布记作 \(\pi_\nu\)。定义
\[
\lambda_{R,\nu}=\int\gamma_{R,\beta_c}^{\eta}\,\pi_\nu(d\eta).
\tag{TL19}
\]
则 TL2 成立。并且对 \(S\subset\Lambda_R\)，
\[
\operatorname{TV}(\nu\!\restriction_S,\mu_c\!\restriction_S)
\le\frac12\varepsilon_{R,\delta}
 +\sum_{x\in S}\mu^+_{\Lambda_R,\beta_c}(\sigma_x).
\tag{TL20}
\]
右侧可截为 1。

**证明。** DLR 给
\(\nu\!\restriction_{\Lambda_R}=\int\gamma_{R,\beta_c+\delta}^{\eta}\pi_\nu(d\eta)\)。先在 \((\eta,\sigma)\) 的联合空间比较同一个 \(\pi_\nu\) 下的两个条件核，再删除环境变量。\(\chi^2\) 的条件 Jensen/数据处理给
\[
\chi^2\!\left(\int P_\eta\pi(d\eta)\,\middle\Vert\,
                 \int Q_\eta\pi(d\eta)\right)
\le\int\chi^2(P_\eta\Vert Q_\eta)\pi(d\eta).
\tag{TL21}
\]
由 TL17 得 TL2。

临界条件核与原 \(\mu_c\) 的条件核可在同一单调热浴构造中共同夹在 \(\gamma_{R,c}^{-},\gamma_{R,c}^{+}\) 之间。先分别抽取 \(\pi_\nu\) 与 \(\mu_c\) 的外边界，再使用这个共同有限耦合。若两个中间配置在 \(x\) 不同，则极端配置也不同，其概率恰为临界正边界磁化。因此
\[
\mathbb E|\tau_x-\sigma_x|
\le2\mu^+_{\Lambda_R,\beta_c}(\sigma_x),
\qquad \tau\sim\lambda_{R,\nu},\quad
\sigma\sim\mu_c\!\restriction_{\Lambda_R}.
\tag{TL22}
\]
并集界与温度 TV 预算给 TL20。\(\square\)

只要固定局部集 \(S\)，任选 \(R=R(\delta)\to\infty\)、\(\delta R^{5/2}\to0\)，TL20 即给所有上侧 Gibbs 态的统一局部连续性。这种定性连续性已有先例，本稿不把它宣称为首次证明。新增接口是 TL17 的统一条件 \(L^2\) 似然及下文增长场的完整预算。

## 6. 全部 Schwartz 源：均值、固定高矩和真实尾部

以下 \(N\ge1\) 为实数，\(R\) 为整数且 \(R\ge8N\)。写
\[
r=\lfloor R/2\rfloor,\quad
\kappa=\frac{N^3}{\Gamma_N}a_r,\quad
\varepsilon=\varepsilon_{R,\delta},\quad
p_m(f)=\sup_u(1+|u|_\infty)^m|f(u)|,\qquad m>3.
\tag{TL23}
\]
假定 TL17 的小性条件以及 \(\kappa,\varepsilon\le1\)。所有常数可依赖固定 \(\psi,m\)，不依赖 \(N,R,\delta\)、外部环境或 Gibbs 态的选择。

### 6.1 只需一个既有临界块方差输入

取一个固定非负 \(\varphi\in C_c^\infty\)，在 \([-3,3]^3\) 上至少为 1。TW7 给
\[
\mu_c\Big(\sum_x\varphi(x/N)\sigma_x\Big)^2\le C\Gamma_N^2.
\tag{TL24}
\]
这是已发表、已独审的临界参考源预算，不是本批新结论。

把格点按 \(x/N\in j+[0,1)^3\)，\(j\in\mathbb Z^3\)，分成块 \(Q_{j,N}\)。取整一个格点平移后，每块包含在一个 \(O(N)\) 小盒中。平移不变性、GKS 非负二点及 TL24 给：对块上 \(|b_x|\le w\)，
\[
|b|^{\mathsf T}G_c|b|\le Cw^2\Gamma_N^2.
\tag{TL25}
\]
这里 \(G_c\) 表示原无限临界二点。用临界 \(L^2\) 三角不等式对块求和，\(\sum_j(1+|j|)^{-m}<\infty\) 给
\[
|b|^{\mathsf T}G_c|b|
\le C_m p_m(f)^2\Gamma_N^2
\quad\text{若 }|b_x|\le |f(x/N)|,
\tag{TL26}
\]
也适用于任意截断源。\(|f|\) 不需光滑。这里采用 \(m>3\) 以便绝对块和；全部 Schwartz 探针都满足此条件。

### 6.2 临界条件核的非零均值也有明确预算

对 \(x\in\Lambda_r\)，\(x+\Lambda_r\subset\Lambda_R\)。正边界域单调性给
\[
|\gamma_{R,c}^{\eta}(\sigma_x)|
\le\mu^+_{\Lambda_R,c}(\sigma_x)\le a_r.
\tag{TL27}
\]
若 \(b\) 支撑在 \(\Lambda_r\) 且 \(|b_x|\le|f(x/N)|\)，则
\[
\left|\gamma_{R,c}^{\eta}\Big(\frac{M_b}{\Gamma_N}\Big)\right|
\le C_m\kappa p_m(f),
\quad
\gamma_{R,c}^{\eta}
e^{t(M_b-\gamma_{R,c}^{\eta}M_b)/\Gamma_N}
\le e^{C_m t^2p_m(f)^2/2}.
\tag{TL28}
\]
第一式用 \(\sum_x|f(x/N)|\le C_mN^3p_m(f)\)，第二式用 TL7、有限自由域比较和 TL26。

Gaussian 尾积分于是给所有 \(p\ge2\) 的
\[
\|M_b/\Gamma_N\|_{L^p(\gamma_{R,c}^{\eta})}
\le C_m\sqrt p\,p_m(f)
\qquad(\kappa\le1).
\tag{TL29}
\]
它统一于 \(\eta\)，所以混合律 \(\lambda\) 也满足。由 TL2 的密度 \(D=d(\nu|_{\Lambda_R})/d\lambda\)，
\[
\nu|M_b/\Gamma_N|^p
\le\|D\|_{2,\lambda}
 [\lambda|M_b/\Gamma_N|^{2p}]^{1/2},
\qquad\|D\|_2\le\sqrt{1+\varepsilon^2}.
\tag{TL30}
\]
故上侧态同样有 \(C_m\sqrt p\,p_m(f)\) 的固定源 \(L^p\) 界。这个步骤保留了任意 Gibbs 态的可能非零均值，没有输入超临界二点或磁化幂律。

### 6.3 在所有平移块上重用同一个条件预算

对每个 \(Q_{j,N}\)，在其附近取一个半径 \(R\) 的平移盒作 DLR 条件化。因为 \(R\ge8N\)，该块在内半盒中；同一 \(S_R,a_r,\Gamma_N\) 适用。TL25、TL27–TL30 因而给
\[
\left\|\Gamma_N^{-1}\sum_{x\in Q_{j,N}}b_x\sigma_x\right\|_{p,\nu}
\le C\sqrt p\,\sup_{x\in Q_{j,N}}|b_x|.
\tag{TL31}
\]
这一式不要求 \(\nu\) 平移不变。不同块无需共同独立性或协方差上界；Minkowski 已足够。

对所有实 Schwartz \(f\)，格点源在固定 \(N\) 绝对可和，故由块和得到
\[
\|Z_N(f)\|_{p,\nu},\quad\|X_N(f)\|_{p,\mu_c}
\le C_m\sqrt p\,p_m(f),
\tag{TL32}
\]
以及真正无限态的尾部界
\[
\left\|\Gamma_N^{-1}\sum_{x\notin\Lambda_r}
 f(x/N)\sigma_x\right\|_{p,\nu}
\le C_m\sqrt p\,p_m(f)(N/R)^{m-3}.
\tag{TL33}
\]
临界边缘满足同一界。与原子逐点的确定性尾不同，TL33 在 \(N\) 上一致，因此不会遗留一个发散的 \(N^3/\Gamma_N\) 系数。

## 7. 整个场律、混合矩及整个变换

取
\[
\rho(u)=(1+|u|_2^2)^{-2},\quad
\mathcal H_s=\{T:\rho T\in H^{-s}(\mathbb R^3)\},\quad s>3/2.
\tag{TL34}
\]

**命题 TL-D。** 在第 6 节的条件下，对 \(\mathcal H_s\) 上任意有界 Lipschitz \(F\)，
\[
|\nu F(Z_N)-\mu_cF(X_N)|
\le\varepsilon\|F\|_\infty
 +C_s(\kappa+N/R)\operatorname{Lip}(F).
\tag{TL35}
\]
对全部固定 \(k\ge1\)、全部实 Schwartz \(f_1,\ldots,f_k\)，
\[
\left|\nu\prod_{i=1}^kZ_N(f_i)-\mu_c\prod_{i=1}^kX_N(f_i)\right|
\le C_{k,m}
 \left[\varepsilon+\kappa^{1/3}+(N/R)^{m-3}\right]
 \prod_i p_m(f_i).
\tag{TL36}
\]

**证明场律。** 先截到 \(\Lambda_r\)。TL2 经同一确定场映射的数据处理给温度误差 \(\varepsilon\|F\|_\infty\)。再使用 TL22 的一个共同自旋耦合。因为 \(\|\delta_u\|_{H^{-s}}\) 不依赖 \(u\)，
\[
\mathbb E\left\|\Gamma_N^{-1}
 \sum_{x\in\Lambda_r}(\tau_x-\sigma_x)\delta_{x/N}\right\|_{\mathcal H_s}
\le \frac{C_s a_r}{\Gamma_N}\sum_x\rho(x/N)
\le C_s\kappa.
\tag{TL37}
\]
这对所有 Fourier 频率和所有探针使用同一个配置耦合。

对尾部，先在每个物理单位块上把 \(\rho(x/N)e^{-i\xi\cdot x/N}\) 的实部、虚部分开使用 TL31 的二阶界，再积分 \((1+|\xi|^2)^{-s}\)。每块的 \(L^2(\nu;\mathcal H_s)\) 范数至多 \(C_s(1+|j|)^{-4}\)。Hilbert 空间的 Minkowski 不等式给
\[
\big\|Z_N\mathbf1_{\mathbb R^3\setminus N^{-1}\Lambda_r}\big\|_{L^2(\nu;\mathcal H_s)}
\le C_s N/R.
\tag{TL38}
\]
这也适用于临界边缘；非对齐块用源截断处理。温度、边界和两个真实无限尾部相加即得 TL35。

**证明混合矩。** 在内半盒，温度差由 TL2 的 \(L^2\) 密度和 TL29 控制为
\(C_k\varepsilon\prod_i p_m(f_i)\)。临界边界耦合下，源差 \(D_i\) 满足
\[
\|D_i\|_1\le C\kappa p_m(f_i),\qquad
\|D_i\|_4\le C p_m(f_i).
\]
实插值给
\(\|D_i\|_2\le\|D_i\|_1^{1/3}\|D_i\|_4^{2/3}
\le C\kappa^{1/3}p_m(f_i)\)。对两个乘积作望远镜分解，每一项以 Cauchy–Schwarz 控制这个源差，其余因子用 Hölder 及已付出的固定高矩。因此边界误差为 \(C_k\kappa^{1/3}\prod_i p_m(f_i)\)。最后 TL33 对两边的乘积尾再作同样分解，得到 TL36。\(\square\)

第 6 节的全块和还给 \(X_N,Z_N\) 在 \(\mathcal H_s\) 的一致二阶界。与 TW 及其完整审查相同，令
\[
\mathcal K_s=\{T:(1+|u|^2)^{-3}T\in H^{-s-1}\}.
\]
\(\mathcal H_s\to\mathcal K_s\) 是紧嵌入：转成非加权坐标后，它是乘以 \((1+|u|^2)^{-1}\)，随后降低一个 Sobolev 阶；紧支撑截断由局部 Rellich 的对偶给紧性，尾乘子及有限阶导数的范数趋零。\(\mathcal K_s\to\mathcal S'\) 对强对偶拓扑连续，因为每个 Schwartz 有界集都统一控制 \(\|(1+|u|^2)^3f\|_{H^{s+1}}\)。因此场律在 \(\mathcal K_s\) 中紧；TL35 在该更弱 Hilbert 空间仍成立，TL4 下两族拥有同一组子序列极限及同一强 \(\mathcal S'\) 场极限（若其中一族收敛）。没有从一个 Hilbert 空间内的有界二阶矩直接断言在自身范数内紧性。

所有固定有限探针的整个变换也在复紧集上一致接近。固定 \(N\) 的绝对可和格点源保证变换 entire。TL32 的 \(C\sqrt p\) 增长给统一平方指数可积性，从而给每个复紧集的一致指数可积控制；结合 TL36 的各阶 Taylor 系数比较，可统一截去指数级数尾并通过极限。Cauchy 公式再给固定阶导数比较。这没有使用零点空缺或有符号的 GKS 单调性。

## 8. 窗口确实非空，但没有无条件纯幂宽度

临界磁化连续性采用 Aizenman–Duminil-Copin–Sidoravicius，*Random Currents and Continuity of Ising Model's Spontaneous Magnetization*，arXiv:1311.1937v3（2014-06-29；CMP 334, 2015），[原始 PDF](https://arxiv.org/pdf/1311.1937)。本分支核对模型/free/plus 约定、C1–C4、主定理语境及 §1.4 Corollaries 1.4–1.5 的三维最近邻应用；采用的是 \(m^+(\beta_c)=0\) 这个已发表定理，不声称重新证明其无限随机流论证。正边界盒单调极限因此给 \(a_r\downarrow0\)。

另一方面，GKS 和 \(\psi\) 的非零正区域给
\[
\Gamma_N^2\ge\sum_x\psi(x/N)^2\ge c_\psi N^3.
\tag{TL39}
\]
故可对每个充分大实数 \(N\) 定义
\[
R_N=\min\{R\in\mathbb N:
 R\ge\lceil N^2+8N\rceil,\quad
 a_{\lfloor R/2\rfloor}\le N^{-2}\}.
\tag{TL40}
\]
集合非空，而且 \(\kappa_N\le C_\psi N^{-1/2}\)、\(R_N/N\to\infty\)。任取满足 \(\delta_NR_N^{5/2}\to0\) 的非负偏移，例如
\(0\le\delta_N\le N^{-1}R_N^{-5/2}\)，TL4 就成立。这是由原模型有限临界磁化定义的确定窗口，涉及所有实尺度；未作温度或尺度子序列选择。

TL40 不提供一个已知的 \(R_N\) 多项式上界。因此不能据此给 \(\delta_N\) 写一个无条件 \(N^{-q}\) 宽度，更不能删除 TL4 的边界条件。这一点也区分了实际推进与仅凭临界唯一性得到的抽象对角化：本文给了统一于外部环境的显式条件似然和完整增长源/拓扑预算，但没有补出临界一臂的定量幂率。

恢复题面固定 \(c>0,\Delta\in(1/2,1)\)，令
\[
b_N=cN^{\Delta-3}\Gamma_N,\qquad
\Phi_{1/N}=b_NX_N,\qquad \widehat\Phi_N=b_NZ_N.
\tag{TL41}
\]
若原题一侧的二阶矩有规定的非零有限 \(\psi\) 极限，则 \(b_N^2\) 收敛到该极限，因为 \(\mathbb EX_N(\psi)^2=1\)。反向如 \(\widehat\Phi_N\) 在同一个固定 \(c,\Delta\) 下有全部混合矩收敛及非零有限参考方差，TL36 给 \(\mathbb E Z_N(\psi)^2=1+o(1)\)，也迫使 \(b_N^2\) 有同一正极限。乘以这个有界正系数后，场律和全部固定混合矩双向转移。非 Gaussian、OS/聚类、分离点光滑性及全部有限像 Möbius 协变若已在某侧确立，则属于同一个极限而被继承；它们没有由 TL 自行产生。

## 9. 候选取舍与可检查的障碍

### 9.1 Ghost 精确，但直接配对会付出磁化的相干模式

对非负边界计数 \(k\)，加一个自由 ghost 自旋 \(\sigma_g\)，把物理自旋写为 \(\tau_x=\sigma_x\sigma_g\)。零场图上的耦合为内部邻接与 ghost 边 \(k_x\)，推前恰是正边界场律；这一步无需极限。

记物理均值为 \(m\)、截断协方差为 \(C\)。ghost 的原始二点矩阵为
\[
\widetilde G=\begin{pmatrix}C&0\\0&0\end{pmatrix}
 +vv^{\mathsf T},\qquad v=(m,1),\qquad
\widetilde R=\begin{pmatrix}A&k\\k^{\mathsf T}&0\end{pmatrix}.
\]
直接展开 TG 的迹预算，得
\[
\operatorname{Tr}(\widetilde G\widetilde R\widetilde G\widetilde R)
=\operatorname{Tr}(CACA)
 +2(Am+k)^{\mathsf T}C(Am+k)
 +(m^{\mathsf T}Am+2k^{\mathsf T}m)^2.
\tag{TL42}
\]
最后一项即使真实能量已经中心化也存在于 Gaussian 代理中。不能把它无说明地删去。举例：\(n\) 个独立自旋、共同正场、均值 \(m\in(0,1)\)，只扰动同一个场，\(A=0,k=\mathbf1\)。实际 Fisher 信息是 \(n(1-m^2)\)，ghost 迹却包含 \(4n^2m^2\)。这是代理产生的相干均值成本，TL-A 的方差包络在这个例子只有 \(n\)。因此本稿采用 DSS 截断比较处理边界，不把 ghost 秩一代价当作必要临界物理发散。

### 9.2 删除环境混合不是局部化

TL21 只比较同一个 \(\pi\) 的条件混合。若在 \(\delta=0\) 时把正边界条件核直接替为自由边界核，一颗内部自旋已有非零差异：外部六邻自旋为正时，均值是 \(\tanh(6\beta)\)，自由单点均值为 0。因此温度似然为零不代表边界误差为零。此有限核例子不是对原临界唯一性的反例。

### 9.3 固定支持能量插入不能自动变成均匀上侧温度

直接在 \(\mu_c\) 上插入有限支持非负边能量，TG 可通过有限域极限控制其似然；得到的是外部仍临界的非均匀耦合 Gibbs 律。把外部也改为 \(\beta_c+\delta\) 恰会重新引入环境响应。该候选本轮只作结构分析，没有另写一个重复的有限支持 TG 定理或重跑其旧程序。

局部边缘评分 \(\mathbb E(E-\mathbb EE\mid\sigma_S)\) 的 Fisher 收缩同样不能单凭形式保证在上侧热力学极限中可积。本稿明确通过有限条件核和 TL5 支付路径，避免这个未证交换。

## 10. 来源、读取、执行及冻结范围

本分支全文读：当轮 `/tmp/ising337-batch011-current-AGENTS.md`、own `ENTRY.md`、own `input/problem.md`、own `input/README.md`；没有读 `AGENTS2.md`。全文读 own `work/thermal-geometry.md`、`work/thermal-window.md` 及 `work/review-thermal-geometry.md`、`work/review-thermal-window.md`。本轮没有读取或修改其他 unit，也未把摘要标签当作新证明。TL24 采用的 TW7 临界输入范围在第 6.1 节明确写出，其祖先证明已在本轮完整读取的 TW 独审中重建；本分支未重复声称读完那些祖先文件。

外部实际读取范围见第 2.1、8 节。DSS 原始 PDF 的完整主证明已读；ADS 原始 PDF 只核对列出的定义、条件与应用范围，不声称全文读完 33 页。DSS HTML `.../html/2107.09243v2` 返回 DisabledError；之后使用成功的原始 PDF。搜索命中但未采用的评论、机构摘要、数值有限尺寸论文，不作为数学证据。初次尝试 repo 根的 `input/problem.md`、`input/README.md` 各失败一次，随后改为 own 路径全文读取。一次合并输出发生总预算截断；TG、TW、TG-review 已分别全文补读，TW-review 在合并输出中完整显示。

新程序为 [check/thermal_localization.py](../check/thermal_localization.py)，完整执行回执为 [check/thermal_localization.json](../check/thermal_localization.json)。它只用有理数有限图枚举核对混合符号外场截断协方差、\(L\pm F\) 单调性、方差包络、两倍场/边倾斜、统一条件 \(\chi^2\)、环境混合与观察的数据处理，以及 ghost 的精确推前和 TL42。没有数值 \(\beta_c\)、原三维临界模拟、指数估计或无限体积数值认证。

本轮该新程序只执行 **1 次**，以 `uv run` 运行，PASS，40146 个 exact assertions；检查数包含逐配置支持和振幅核对，不是 40146 个一般数学定理。没有重跑任何旧检查，没有删除旧 `.pyc`。源码 SHA256、执行时间、主稿冻结身份和真实输入文件身份保存在作者交接。重要命题的非贡献者独审由 root 另行安排，本稿没有自签独立 PASS。

## 11. 剩余可推进问题

TL 给出真正原模型的上侧无限态接口，并把缺口缩成两个可辨认的量：统一边界条件评分的能量尺度，以及临界正边界在场规范下的磁化模量。当前代价 \(\sqrt{S_R}\lesssim R^{5/2}\) 来自一般坐标振幅包络，预计有大量松弛，但不能凭物理预期删掉；\(a_r\) 也只使用已知趋零，未输入有用幂率。

若后续能在真实混合边界条件下把评分方差改善到 \(O(R^4)\) 或更小，TL13–TL38 可以直接复用；若能证明 \((N^3/\Gamma_N)a_{R/2}\) 在可控制的 \(R/N\) 上小，也会把窗口转成更明确的尺度条件。两者都仍是原模型问题。完整题面的固定纯幂、唯一全实标度极限、严格非 Gaussian、OS/聚类及完整 Möbius 协变继续 OPEN。
