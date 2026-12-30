# 临界上侧增长自由盒的原场窗口

Unit：Ising 3.3.7，batch010。作者：root。日期：2026-10-09 UTC。

**状态：待独立审查的解析稿。** 本稿结合本批 [温度信息几何](thermal-geometry.md) 的有限配置法则比较与已发表、已核对的 Ising 3.3.9 自由边界场比较。新增应用是原最近邻 Ising 在 \(\beta_c+\delta_N\) 的真实增长自由盒与原无限临界场之间的显式窗口。完整非高斯共形标度极限仍 OPEN。

## 1. 场论含义与准确对象

温度变化插入原边能量
\[
E_R(\sigma)=\sum_{\{x,y\}\subset\Lambda_R,\ |x-y|_1=1}\sigma_x\sigma_y,
\qquad \Lambda_R=[-R,R]^3\cap\mathbb Z^3.
\tag{TW1}
\]
这里每条无序边只计一次。研究的是零外场有限自由 Gibbs 密度
\[
d\nu_{R,\delta}
=\frac{e^{\delta E_R}}{\mu_{R,c}(e^{\delta E_R})}\,d\mu_{R,c},
\qquad
\mu_{R,c}=\mu^{\mathrm f}_{\Lambda_R,\beta_c},
\quad\delta\ge0.
\tag{TW2}
\]
因此 \(\nu_{R,\delta}\) 正是同一原格点图在耦合 \(\beta_c+\delta\) 的自由态。没有增加长边、场平方作用量或径向辅助变量。

先固定一个非负、非零 \(\psi\in C_c^\infty(\mathbb R^3)\)，例如在一个小立方体上至少为一。对所有充分大的实数 \(N\)，保持原临界无限自由态的参考方差
\[
\Gamma_N^2
=E_{\mu_c}\left(\sum_x\psi(x/N)\sigma_x\right)^2,
\qquad \mu_c=\mu_{\beta_c}^{\mathrm f}.
\tag{TW3}
\]
定义三个随机分布
\[
X_N=\Gamma_N^{-1}\sum_{x\in\mathbb Z^3}\sigma_x\delta_{x/N},
\quad
Y_{N,R}=\Gamma_N^{-1}\sum_{x\in\Lambda_R}\sigma_x\delta_{x/N}
 \quad(\mu_{R,c}),
\]
\[
Z_{N,R,\delta}=\Gamma_N^{-1}
 \sum_{x\in\Lambda_R}\sigma_x\delta_{x/N}
 \quad(\nu_{R,\delta}).
\tag{TW4}
\]
三者使用同一 \(\Gamma_N\)。原题的固定纯幂规范在第 6 节单独处理。

## 2. 采用的完整边界接口与来源范围

所有同伴读取固定于提交
[bc175f5bff3d515466877fba44e8a886c1953bf3](https://github.com/TheorySwampland/ising-model/commit/bc175f5bff3d515466877fba44e8a886c1953bf3)，其他 unit 保持只读。

root 完整读取 Ising 3.3.9 的
[joint-boundary-response.md](https://github.com/TheorySwampland/ising-model/blob/bc175f5bff3d515466877fba44e8a886c1953bf3/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.9/work/joint-boundary-response.md)
及其
[完整指定审查](https://github.com/TheorySwampland/ising-model/blob/bc175f5bff3d515466877fba44e8a886c1953bf3/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.9/msg/review-joint-boundary-response.md)，
分别为 blob c5bb078f6fbbb7f38f7c58fb556e2b76d6d52894、419152d67bab74519cb260a0116dc22ec054d248。

其真实输入另经以下读取核对：

- boundary-scale.md 第 1–4 节（BS1–BS19，行 1–274），blob 8b43886278ba9d2129945e87e7a6e660b38796e9；指定 review-boundary-scale.md 全文，blob a57abdf2db754fbf4f0104c331bc743d75d37eca。
- infrared-source-reconstruction.md 全文，blob 74be3e4f0ebe1d3653678ce21c3c92c391a4ee83。该文保留安全频率截断、精确 Poisson 因子、两个 Fourier 体积因子和临界自由态极限，修正原始滑动红外证明的书写问题；本稿只采用其已证明的 \(\chi_L/L^2\le C\chi_\ell/\ell^2\)。
- 原始 Aizenman–Duminil-Copin [arXiv:1912.07973v4](https://arxiv.org/html/1912.07973v4)，第 5.1 节及第 5.3 节的采用语境、谱单调性与 Theorem 5.6 证明已核。其空间显示式 (5.36) 中不适用的方向未被采用；空间上界使用上述同伴证明的内立方体 MMS 平均。
- Camia–Jiang–Newman 的反射像来源 (58) 已核对，其高维幂律假设在随后 (59) 才使用。root 的完整有限前缀与反射证明读取来自 boundary-scale 的修正推导；本次未声称再次全文审查原始论文。获取 arXiv HTML/PDF 未成功后，另核对 [作者论文的学术机构副本](https://archive.ymsc.tsinghua.edu.cn/pacm_download/649/12316-HighDIsing021221.pdf) 的模型定义、Proposition 1–2 语境和 (58)–(59)；后续全文页面请求超时如实保留在交接中。

令
\[
\rho(u)=(1+|u|_2^2)^{-2},\qquad
\mathcal H_s=\{T:\rho T\in H^{-s}(\mathbb R^3)\},\quad s>3/2.
\tag{TW5}
\]
采用的 JB4、JB18、JB20–21 是：对所有充分大的实数 \(N\)、整数 \(R\ge4N\)，存在同一个场耦合使
\[
E\|X_N-Y_{N,R}\|_{\mathcal H_s}^2\le C_s N/R.
\tag{TW6}
\]
取固定 \(m>5/2\)，记
\[
p_m(f)=\sup_u(1+|u|_\infty)^m|f(u)|,\qquad
q(f)=p_m(f)+\|f/\rho\|_{H^s}.
\]
对全部实 Schwartz \(f\)，两个临界边缘都满足
\[
E|X_N(f)|^{2k},\ E|Y_{N,R}(f)|^{2k}
\le(2k-1)!![C_m p_m(f)^2]^k.
\tag{TW7}
\]
共同耦合因此给全部固定实 Schwartz 混合矩的误差
\[
\left|E\prod_{j=1}^k X_N(f_j)-E\prod_{j=1}^kY_{N,R}(f_j)\right|
\le C_{k,m,s}\sqrt{N/R}\prod_jq(f_j).
\tag{TW8}
\]
相应整个变换也在固定复紧集上一致接近。其证明保留一个可积正包络选择 FK 簇颜色、全部频率的同一耦合、实际源尾及无限自由态的有序极限；没有从逐项 covariance 次序推断 Loewner 次序。

这些是同伴既有结论，不计作本批新增。

## 3. 本批有限温度预算及不定能量矩阵

记 \(G_R=(E_{\mu_{R,c}}\sigma_x\sigma_y)_{x,y\in\Lambda_R}\)，令 \(A_R\) 是内部最近邻邻接矩阵，故 \(E_R=\sigma^{\mathsf T}A_R\sigma/2\)。设
\[
B_R=G_R^{1/2}A_RG_R^{1/2},\qquad
r_R=\|B_R\|_{\mathrm{op}},\qquad
t_R=\operatorname{Tr}(B_R^2).
\tag{TW9}
\]
本批 TG 的正二次能量比较给出，在 \(2\delta r_R<1\) 时，
\[
\chi^2(\nu_{R,\delta}\|\mu_{R,c})
\le \exp\!\left(\frac{\delta^2t_R}{1-2\delta r_R}\right)-1.
\tag{TW10}
\]
\(A_R\) 和 \(B_R\) 可有负特征值；此处没有要求它们正半定。比较使用非负的原边系数和 Ising 的完整 Gaussian 配对上界，以及 \(I-2\delta B_R>0\) 的实际可积条件。

为核对规范，设 \(\xi\) 为协方差 \(G_R\) 的实中心 Gaussian 向量，\(Q=\xi^{\mathsf T}A_R\xi/2\)。TG 的比较和均值相等给
\[
E_{\mu_{R,c}}e^{u(E_R-EE_R)}
\le e^{-\frac u2\operatorname{Tr}B_R}
       \det(I-uB_R)^{-1/2}.
\]
对 \(ur_R<1\)，右侧对数由
\[
\sum_{j\ge2}\frac{u^j}{2j}\operatorname{Tr}(B_R^j)
\le\frac{u^2t_R}{4(1-ur_R)}
\]
控制。分母 \(E e^{\delta(E_R-EE_R)}\ge1\)，在分子取 \(u=2\delta\)，即得 TW10。这里仅重列从 TG 到本稿所需的规范，TG 的完整配对证明及其独立审查另行保存。

原临界空间红外上界、自由域比较和 \(\|A_R\|_{\rm op}\le6\) 给
\[
r_R\le C(R+1)^2,\qquad t_R\le C(R+1)^4.
\tag{TW11}
\]
具体地，\(G_R(x,y)\le C/(1+|x-y|_\infty)\) 蕴含
\(\|G_R\|_{\rm op}\le C(R+1)^2\) 和
\(\operatorname{Tr}G_R^2\le C(R+1)^4\)。
又
\(\operatorname{Tr}(G_RA_RG_RA_R)\le
\|A_R\|_{\rm op}^2\operatorname{Tr}G_R^2\)，可由 Hilbert–Schmidt Cauchy–Schwarz 得到。

固定足够小的绝对 \(\varepsilon_0>0\)。当
\[
\delta(R+1)^2\le\varepsilon_0,
\]
TW10–TW11 推出
\[
\eta_{R,\delta}:=
\sqrt{\chi^2(\nu_{R,\delta}\|\mu_{R,c})}
\le C\delta(R+1)^2,
\qquad
d_{\rm TV}(\nu_{R,\delta},\mu_{R,c})\le\eta_{R,\delta}/2.
\tag{TW12}
\]
总变差取 \(\sup_A|\nu(A)-\mu(A)|\)。这是同一有限配置空间上、温度向临界上侧变化的法则预算；临界上侧的无限体积 covariance 没有作为输入。

## 4. 原场与全部实 Schwartz 混合矩

**命题 TW-A。** 在以上条件下，对 \(\mathcal H_s\) 上每个有界 Lipschitz 函数 \(F\)，
\[
\left|E F(Z_{N,R,\delta})-E F(X_N)\right|
\le \eta_{R,\delta}\|F\|_\infty
 + C_s\sqrt{N/R}\operatorname{Lip}(F).
\tag{TW13}
\]
对全部固定 \(k\ge1\) 与实 Schwartz \(f_1,\ldots,f_k\)，
\[
\left|E\prod_j Z_{N,R,\delta}(f_j)
       -E\prod_j X_N(f_j)\right|
\le C_{k,m,s}
\left[\delta(R+1)^2+\sqrt{N/R}\right]\prod_jq(f_j).
\tag{TW14}
\]

**证明。** 将误差在 \(Y_{N,R}\) 处分开。有限温度法则经确定映射到分布空间，总变差不增，给 TW13 的第一项；TW6 与 Cauchy–Schwarz 给第二项。

设 \(\ell=d\nu_{R,\delta}/d\mu_{R,c}\)。任意临界有限盒平方可积观测 \(H\) 满足
\[
|E_{\nu}H-E_{\mu}H|
\le \|\ell-1\|_{2,\mu}\|H\|_{2,\mu}
=\eta_{R,\delta}\|H\|_{2,\mu}.
\tag{TW15}
\]
取 \(H=\prod_jY_{N,R}(f_j)\)。Hölder 与 TW7 给
\[
\|H\|_{2,\mu}
\le[(2k-1)!!]^{1/2}C_m^{k/2}\prod_jp_m(f_j).
\]
结合 TW8、TW12 即证 TW14。该证明保留带符号源，不用正场单调性。奇数总阶在两个零场边缘均为零。 \(\square\)

上侧边缘的全部固定高矩也一致有界：
\[
E_\nu|Y_{N,R}(f)|^{2k}
\le (1+\eta_{R,\delta}^2)^{1/2}
 [(4k-1)!!]^{1/2}[C_mp_m(f)^2]^k.
\tag{TW16}
\]
这直接来自 \(\|\ell\|_2^2=1+\eta^2\) 和 TW7，而非假设上侧协方差仍被临界协方差控制。

相同方法用于 \(H=e^{\sum_jz_jY(f_j)}\)，得到
\[
|E_\nu H-E_\mu H|
\le\eta_{R,\delta}
\exp\!\left[C_m\Big(\sum_j|\operatorname{Re}z_j|p_m(f_j)\Big)^2\right].
\tag{TW17}
\]
再接 JB21，全部固定复紧集的整个变换一致接近；Cauchy 公式给固定阶导数的比较。无需先指定零点空缺区间。

## 5. 全实尺度上的显式安排

设 \(\delta_N\ge0\) 是所有充分大实数 \(N\) 上的函数。如果
\[
\boxed{\delta_N N^2\longrightarrow0,}
\tag{TW18}
\]
便能选择整数 \(R_N\) 使
\[
R_N/N\to\infty,\qquad \delta_N(R_N+1)^2\to0.
\]
因而 TW13–TW17 的误差全部趋零。

一个无需未知模量的显式选择是
\[
\theta_N=\delta_NN^2,\quad
u_N=\theta_N+N^{-1},\quad
R_N=\left\lceil N u_N^{-2/5}\right\rceil.
\tag{TW19}
\]
对全部充分大实数 \(N\)，有 \(R_N\ge4N\)，且
\[
\sqrt{N/R_N}\le u_N^{1/5},\qquad
\delta_N(R_N+1)^2\le C u_N^{1/5}.
\tag{TW20}
\]
例如后者由 \(R_N+1\le Nu_N^{-2/5}+2\) 和
\(\theta_N\le u_N\) 得到。TW14 因此有 \(O(u_N^{1/5})\) 的固定探针误差。指数 \(1/5\) 是平衡本稿两个已证预算的选择，不是新的热临界指数或最优性声明。

若上一批径向比较给出一个非负上侧偏移 \(\delta_N\le C/t_N\)，则 \(t_N/N^2\to\infty\) 足以在这个增长自由盒安排中支付原边温度偏移。径向场到这些盒内原自旋法则的其余比较仍须由相应径向定理支付；本稿不替代那一步。

## 6. 固定纯幂规范与原题的继承关系

令 \(a=1/N\)，固定原题候选 \(c>0\)、\(\Delta\in(1/2,1)\)，并记
\[
b_N=cN^{\Delta-3}\Gamma_N,\qquad
\Phi_{1/N}=b_N X_N,\qquad
\widetilde\Phi_N=b_NZ_{N,R_N,\delta_N}.
\tag{TW21}
\]
这仍是题面的同一个固定纯幂系数；有限盒只截去盒外源。

若原场在题面规范下收敛，且其二点函数为规定的 Riesz 核，则
\[
b_N^2=E[\Phi_{1/N}(\psi)^2]
\longrightarrow
\iint\psi(x)\psi(y)|x-y|^{-2\Delta}\,dx\,dy\in(0,\infty).
\tag{TW22}
\]
于是乘以有界 \(b_N\) 后，TW13–TW17 仍趋零，有限上侧盒具有相同场律和全部固定实 Schwartz 混合矩极限。

反过来，如该有限盒族在同一 \(c,\Delta\) 下已证明题面所需的场律及混合矩收敛，并有非零有限 \(\psi\) 方差极限，TW14 在 \(k=2,f_1=f_2=\psi\) 给
\[
E[Z_{N,R_N,\delta_N}(\psi)^2]=1+o(1).
\]
因此有限盒的纯幂方差同样迫使 \(b_N^2\) 收敛到该正极限。TW13–TW17 将场律与全部混合矩转回原临界无限自由态。

场拓扑的使用有具体支撑：JB16 给 \(X_N,Y_{N,R_N}\) 在 \(\mathcal H_s\) 的一致二阶界。乘以 \((1+|u|^2)^{-1}\) 并降低一个 Sobolev 阶给紧嵌入到一个更弱的加权 Hilbert 空间；其到强对偶 \(\mathcal S'\) 的映射连续。有限温度总变差趋零将紧性和所有有界连续观测的极限从 \(Y\) 转给 \(Z\)。TW6 支付 \(X-Y\) 的强 \(\mathcal S'\) 误差；紧性与有限维分布的唯一性给同一法则极限。这里不会从同一 Hilbert 空间内的有界二阶矩直接断言该空间内紧性。

相同极限法则具有相同的非高斯性和 Schwinger 函数。因此，如果某一侧确实完成原题全部性质，另一侧继承它们。TW22 中的纯幂二点极限、固定正四阶幅度、OS/聚类及 Möbius 协变，均没有由温度窗口本身得到证明。

## 7. 剩余问题

此窗口比较的是同时增长的真实自由盒。对于每个固定正 \(\delta_N\) 先令外盒趋无限的另一种次序，TW12 的 \(\delta_NR^2\) 成本会失控；本稿没有给出该无限上侧态的原源一致近似。

本批也没有证明此窗口中存在一个非高斯的有限盒极限。若要用它推进完整原题，新的输入仍需提供窗口内原图的非高斯幅度、有限物理区域的极限构造，或能够控制相应边界信息的真实格点机制。窗口把返回原场的成本写清楚，使这些候选可以在一个确定的概率族和尺度顺序上检验。
