# 第六批：一般应变与 Weyl 桥、有限共形输运、原保留循环及半轴 OS 界

日期：2026-10-09（Asia/Shanghai；第六批接续请求 UTC 01:27:02，研究读取 01:30:54 起）。  
Unit：**Ising 3.3.10**。负责人：Lacia。  
固定阅读基线：b30254c00b4bf9e5e6e52951ba0e11b69f0fa8d9；实际 tree：9e6564fb10e018b73b90f17b88705840a6631f0d。

**完整三维临界非 Gaussian 共形标度极限仍未证明。本批把同一实际应力的源接口从无散度环流扩展到任意紧支向量场，支付完整应变及 Weyl 接触误差；构造含正确标量权重的有限几何辅助变换；建立原保留自旋的真实循环输运；并关闭第三法向全部正侧 profile 的 OS Dirichlet 界。四份主稿均有不同作者的完整复核。**

本批最有影响的方向调整是：**有限逆三次谱矩不是一般第三法向 OS Dirichlet 界的必要前置。** 第五批已经证明的三次轴质量足以通过半轴 Hankel–Hardy 机制支付该 OS 界。普通 Fourier 二次模连续性的对数边界仍未排除，不能把两个接口混为一谈。

## 1. 完整题面与这一批的实际位置

研究对象始终是指定零场、单位最近邻耦合、临界自由边界极限态 μ。仍写
\[
 \Phi_a(f)=b_a\sum_x\sigma_x f(ax),\qquad
 b_a=c a^{3-\Delta},\quad c>0,\quad \tfrac12<\Delta<1 .
\]
这里的 c 和 Δ 是题面待证明存在的常数；本批没有选出使原场非退化的固定归一化。

| 本批分支 | 已证新内容 | 仍然缺少 |
|---|---|---|
| 一般应变与 Weyl | 同一 Q⁰ 的完整应变误差 O(√a)；actual trace 小源腿；准确辅助 dilation 得分接回原 W；完整 compressible Ward 桥 | 同一个非零 Z 的实际 Ward 消失；canonical divergence；SCT 有符号连接区 |
| 有限共形输运 | finite matrix source 在全部固定 Schwartz seminorm中二阶一致；完整正 RN；有限 SCT 可容许域内的准确标量权重 | 共形情况下该正密度的弱响应趋零 |
| 原保留循环 | Ψ 与线性原奇场 Ξ 的实际误差及严格 L² 阶；真实二十星循环 RN；scalar Ward 输运及分离 shear 相位误差 | 原 log-cosh 循环得分与同一个预测应力的非零幅度匹配 |
| 第三法向 OS | 任意正侧 finite signed/complex profile、所有合法 coordinate site/bond 面的 Dirichlet 与边界加权界 | 对角 sector 同级 OS；raw O(1) 应力预算；更强 joint 低能抑制 |

M 仍指原场一个固定正 bump 的纯幂归一化二阶矩统一界，前批已证明它足以传递全部固定 Schwartz moments。本批特征源、源差和谱结果不需要 M；一般固定多项式比较明确保留 M。误差趋零不证明 M 本身。

## 2. 同一 Q⁰ 现在能够处理一般紧支向量场

### 2.1 真正的 NN 反对称矩阵与非零散度

原实际张量仍是
\[
 Q^0_{ii}(x)=\frac{\beta_c}{2}
    (1-\sigma_{x-e_i}\sigma_{x+e_i}),\qquad
 Q^0_{ij}\!\left(x+\frac{e_i+e_j}{2}\right)
 =\frac{\beta_c}{2}
    (\sigma_{x+e_i}\sigma_{x+e_j}-\sigma_x\sigma_{x+e_i+e_j}).
\]
完整对称收缩计入非对角因子二，并保留真实半格中心，没有额外 a³。

对 v∈Cc∞(R³;R³)，取
\[
 u_{a,i}=v_i-\frac{a^2}{24}\partial_i^2v_i,\qquad
 M_{x,x+e_i}=\frac{u_{a,i}(a(x+e_i/2))}{2a},
 \quad M_{x+e_i,x}=-M_{x,x+e_i}.
 \tag{B6.1}
\]
M 在每个固定网格只作用于有限个点，但其行和通常非零。令 B=λI+β_cN、C=B⁻¹、λ>6β_c，则逐配置准确有
\[
 \boxed{\quad
 \frac12\sigma^{\mathsf T}[M,B]\sigma=T_a^0(e^a[v]).
 \quad}
 \tag{B6.2}
\]
局部矩阵对角项是 2β_c(M1)_x，必须保留。它与 Q⁰ 的 spin-square 常数准确匹配，整体有限迹才因边反对称性消失。

源作用为
\[
 M f_a=\left(v\cdot\nabla f+\frac12(\operatorname{div}v)f\right)_a
        +O_{\mathcal S}(a^2).
 \tag{B6.3}
\]
这给出 half-density 系数；对可压缩 v 不能沿用原环流的 row-zero 假设。

### 2.2 原先未付的标量应变误差已支付

校正后的对角误差为 O(a⁴)，非对角为 O(a²)，都在实际 component centers 上成立。把完整误差分为逐点无迹部分与标量部分：前者由已证 signed tensor variance 给 O(√a) 的 L²；后者直接由 bounded spins 给确定性
\[
 O(a^{-3})\cdot O(a^4)=O(a).
\]
因此
\[
 \boxed{\quad
 \|T_a^0(e^a[v])-T_a^0(e(v))\|_2\le C_v\sqrt a
 \quad}
 \tag{B6.4}
\]
对任意紧支 v 成立，不需 scalar susceptibility 或 M。

对 \(\omega=(\operatorname{div}v)/3\)、
\(\mathcal C(v)=e(v)-\omega\delta\)，离散无迹应变 Eᵃ=eᵃ−ω_aδ 还直接满足
\[
 \|T_a^0(E^a[v])-T_a^0(\mathcal C(v))\|_2\le C_v\sqrt a.
\]
原无散度环流的应变一致性是其特殊情形。

### 2.3 Actual trace 的 Gaussian 接触也有 a² 收益

同一张量的 trace 有准确平方差表示
\[
 \Theta_a(w)=T_a^0(w\delta)
 =\frac{\beta_c}{4}\sum_{x,i}w(ax)
     (\sigma_{x+e_i}-\sigma_{x-e_i})^2.
\]
令未除以 a 的中央差分为 D_i^ℓ，则
\[
 H_w=\frac{\beta_c}{2}\sum_i(D_i^\ell)^{\mathsf T}
               \operatorname{diag}(w)D_i^\ell,
 \qquad \tfrac12\sigma^{\mathsf T}H_w\sigma=\Theta_a(w).
\]
对平滑确定性源，
\[
 H_wCf_a=a^2(g_a)_a.
\]
两次差分各贡献一个 a；这不涉及对随机自旋或 tanhφ 作 Taylor 展开。原 HS 场 \(\psi=C\phi=\sigma+\eta\)、\(\eta\sim N(0,C)\) 与 σ 独立，故其准确 Gaussian-centered quadratic 与原 Θ 的 raw 特征响应之差为
\[
 O(|b_a|a^{-1/2}+b_a^2a^{-1}),
 \tag{B6.5}
\]
保留确定性的 \(e^{q_a^G/2}\)。这条比较不等于 Θ 的响应已经有界。

## 3. Weyl 联系与完整同幅度 Ward 接口

令 \(D=\operatorname{diag}(\omega_a)\)，使用实际辅助 dilation score
\[
 \mathcal A_D=
 \left[\tfrac12\psi^{\mathsf T}(DB+BD)\psi-\operatorname{Tr}D\right]
 -\sum_x\omega_{a,x}\phi_x\tanh\phi_x .
\]
准确 Gaussian conditioning 给
\[
 e^{q_a^G/2}E[\mathcal A_D e^{iY_a(f)}]
 =\mu[(i\Phi_a(BDCf)-b_a^2f_a^{\mathsf T}DCf_a)e^{i\Phi_a(f)}].
\]
\([B,D]Cf=a^2g\) 支付第一源腿误差；原 spin-flip Weyl score W 满足
\[
 \mu[\mathcal W_a(w)e^{i\Phi_a(f)}]
 =i\mu[\Phi_a(wf)e^{i\Phi_a(f)}]+O(b_a^2a^{-3}).
\]
所以 \(\mathcal A_D\) 与原 \(\mathcal W_a(\omega_a)\) 的响应之差为
\[
 O(|b_a|a^{-1/2}+b_a^2a^{-3}).
 \tag{B6.6}
\]
NN thermal insertion、距离二 trace 和 W 是不同局部函数；这里比较的是完整得分，未把热算符删除。

现在令
\[
 \kappa=\tfrac32-\Delta,\quad K=M-\kappa D,\quad
 L_v^\Delta=v\cdot\nabla+(3-\Delta)\omega .
\]
K 的真实辅助概率得分记为 \(\mathcal A_K\)。以同一张量的两个准确 quadratic representatives 定义
\[
 \mathcal J_a^{Z,\Delta}(v)
 =Z(\mathcal Q_M-\mathcal Q_\Theta)-\mathcal A_K .
\]
本批证明
\[
 \boxed{
 \begin{aligned}
 e^{q_a^G/2}E[\mathcal J_a^{Z,\Delta}(v)e^{iY_a(f)}]
 ={}&\mu[\{ZT_a^0(\mathcal C(v))
             +i\Phi_a(L_v^\Delta f)\}e^{i\Phi_a(f)}]\\
 &+O(\sqrt a+|b_a|a^{-1/2}+b_a^2a^{-3}).
 \end{aligned}}
 \tag{B6.7}
\]
全部误差在目标窗口消失，无需 M。前批 retained noise/tensor innovation 比较再把它接到
\[
 \boxed{\quad
 \nu[\{Z\widehat T_a^0(\mathcal C(v))
       +i\Psi_a(L_v^\Delta f)\}e^{i\Psi_a(f)}].
 \quad}
 \tag{B6.8}
\]
Gaussian \(q_a^G\) 和 Bernoulli 平均 \(\bar q_a\) 两个确定因子分别保留。一般 fixed polynomial hierarchy 也已接通，但使用指定 Gaussian subtraction，保留 M 和全部二次接触。

B6.8 是当前更完整的实际 Ward 目标：需要同一个有限非零 Z 对全部 v、f 统一，并证明整项趋零。过去的 divergence-free RW30 是它的限制。**本批建立了比较，没有证明 B6.8 消失。**

当 v 在探针邻域准确等于 SCT 二次生成元时，B6.1 的校正只是常向量 \(-a^2b/12\)，所以完整 stencil 在该邻域内满足 \(E^a[v]=0\) 精确成立。应力因此确实留在连接区；它的有符号混合仍未估计。定义 trace 为 −ΔW 的局部 representative 也不自动使其 divergence canonical。

完整 [CW1–CW33](../work/trace-conformal-response.md) 与 [root 非作者逐式复核](../work/review-trace-conformal-response.md)。

## 4. 有限几何变换：正确权重已实现，正密度完整保留

本批进一步取真正的有限辅助矩阵
\[
 L_{a,s}=e^{sK_a},\qquad
 P_{a,s}=B L_{a,s}^{\mathsf T}C
        =B e^{-s(M_a+\kappa D_a)}C .
\]
因为 \(\sum_x\omega_{a,x}=0\)，有限 active set 上 \(\det L_{a,s}=1\)。这不表示 Gibbs law 不变。

设 F_s 为 v 的实际连续流，对测试函数使用
\[
 U_{s,\Delta}f
 =J_{F_{-s}}^{\,1-\Delta/3} f\circ F_{-s}.
\]
根作者证明的关键有限时间估计是
\[
 \boxed{\quad P_{a,s}f_a=(U_{s,\Delta}f)_a+O_{\mathcal S,T}(a^2),
        \qquad |s|\le T .\quad}
 \tag{B6.9}
\]
所有固定 Schwartz seminorm 和一次时间导数都统一。证明用 physical-shift extension 的 skew L² 结构、无导数损失的 weighted Sobolev commutators 与 Duhamel；不会产生粗矩阵界的 \(e^{CT/a}\)。

原态 signed-source estimate 因此给
\[
 \|\Phi_a(P_{a,s}f)-\Phi_a(U_{s,\Delta}f)\|_p
 \le C|b_a|a^{-1/2},
\]
以及同一原 HS 耦合中的
\[
 \left\|\sup_{|s|\le T}
 |Y_a(f;L_{a,s}\phi)-\Phi_a(U_{s,\Delta}f)|\right\|_p
 \le C|b_a|a^{-3/2}.
 \tag{B6.10}
\]
均不需 M。

完整有限 conditional action 使用原无限核 C 的 restriction 和外部 linear coefficient：
\[
 S_I(z)=\tfrac12z^{\mathsf T}C_{II}z+(c^{\rm out})^{\mathsf T}z
             -\sum_{x\in I}\log(2\cosh z_x).
\]
由此定义真正正 RN
\[
 R_{a,s}(\phi)=
 \exp\{S_I(\phi_I)-S_I((L_{a,-s}\phi)_I)\},\qquad
 E[R_{a,s}\mid\phi_{I^c}]=1 .
\]
先准确换元、再对原独立 Gaussian 条件化，得到
\[
 E[R_{a,s}e^{iY_a(f)}]
 =e^{-q_{a,s}/2}\mu[e^{i\Phi_a(P_{a,s}f)}],
 \quad
 q_{a,s}=b_a^2(P_{a,s}f_a)^{\mathsf T}C(P_{a,s}f_a).
\]
因此在 \(b_a^2a^{-3}\le C_0\) 下，
\[
 \boxed{
 \begin{aligned}
 \mu[e^{i\Phi_a(U_{s,\Delta}f)}]-\mu[e^{i\Phi_a(f)}]
 ={}&e^{q_{a,s}/2}E[(R_{a,s}-1)e^{iY_a(f)}]\\
 &+O(|b_a|a^{-1/2}+b_a^2a^{-3}).
 \end{aligned}}
 \tag{B6.11}
\]

B6.11 对一般紧支 v 是响应比较。**只有当 v 或有限复合在探针的全部轨迹邻域实现题面 similarity/SCT 时，右侧主项趋零才是所求共形不变性条件。** 一般 compact diffeomorphism 的无补偿不变性不是原题要求；其 Ward 式含 B6.7 的应力。

对于任意 finite-admissible SCT 点组，参数极点集合为有限的 \(\{x_j/|x_j|^2:x_j\ne0\}\)。选两段路径 \(0\to c\to b\) 避开该集合，就能以 \(K_b=K_{b-c}K_c\) 实现两段有限轨迹，即使直线 \(tb\) 经过无穷点。每段取在轨迹邻域为一的 cutoff；有限矩阵复合按转置规定的相反源顺序，B6.9–B6.11 继续成立。既有 peer 的一般有限 Möbius 域论证保持归属，本批没有把这个几何步骤说成物理协变证明。

完整 [FT1–FT29](../work/finite-conformal-transport.md) 与 [非作者独审](../work/review-finite-conformal-transport.md)。独审促成两项已修订范围：Gaussian-factor 误差需明确 normalization bound；FT29 只在上述共形范围提出。

## 5. 原保留态的真实输运已构造

### 5.1 可用的线性奇场与真实非零接触误差

在原奇子格 marginal ν 中定义
\[
 \Xi_a(f)=2b_a\sum_{x\in O}\sigma_xf(ax),\qquad
 r_x=\tanh(\beta_cH_x)-H_x/6,\quad x\in E .
\]
因子二只补偿子格密度。对有限 g_E，
\[
 r(g)=\Pi\big[\sigma\cdot(6I-N)g_E/6\big].
\]
原 signed-source Gaussian domination 给任意 signed ℓ² 系数的固定 Lp 界。另一方面，实际 retained action 的条件独立三点块与唯一三次 Walsh 系数给
\[
 \boxed{\quad
 \kappa_\beta\|g\|_2^2
 \le\operatorname{Var}_\nu r(g)
 \le(6\beta_c)^{-1}\|g\|_2^2,\quad \kappa_\beta>0 .
 \quad}
 \tag{B6.12}
\]
下界把中心分为 108 个模 6Z³ 的偶 cosets；每个中心的三个正向奇邻点组成独立条件块，非零三次系数是
\[
 \gamma_\beta=
 \frac{\tanh4\beta-2\tanh2\beta}{8}\ne0.
\]
原有限能量支付每个所需三符号事件，不需要任何临界幅度假设。

于是
\[
 \|\Psi_a(f)-\Xi_a(f)\|_p+
 \|\Phi_a(f)-\Xi_a(f)\|_p
 \le C|b_a|a^{-3/2}.
 \tag{B6.13}
\]
非零 f 的第一个差还有同阶 L² 下界。这个特定 local residue 的非零协方差不是临界场质量隙、stress gap 或目标非 Gaussian 结论。

对所有重叠 scalar characteristic sources，
\[
 |\nu[\Psi_a(g)e^{i\Psi_a(f)}
        -\Xi_a(g)e^{i\Xi_a(f)}]|
 \le C(|b_a|a^{-3/2}+b_a^2a^{-4})\to0 .
 \tag{B6.14}
\]
对同一非对角 Q⁰，若 stress 与全部外源由一个坐标面有正物理间隙地分离，真正 OS 范数再给
\[
 |\nu[\widehat S_a H_a(e^{i\Psi_a(f)}-e^{i\Xi_a(f)})]|
 \le C|b_a|a^{-2}=O(a^{1-\Delta})\to0,
 \tag{B6.15}
\]
其中 \(|H_a|\le1\) 只依赖外源同一半空间内的奇自旋。这不覆盖重叠 raw stress 或未获同级 OS 的对角部分。

### 5.2 二十星 RN 与正确的 8a²

在每个奇子格的 \(2\mathbb Z^3\) coset 上循环置换步长二 square 的四个原奇自旋。完整作用量变化涉及准确的二十个偶中心 log cosh，以及五十三个奇自旋 halo。保留完整正密度比 \(\rho_x^\pm\) 后定义
\[
 \mathcal A_a^O(h)=\frac1{8a^2}\sum_{x\in O}
     h(a(x+e_i+e_j))(\rho_x^+-\rho_x^-).
\]
真实换元和 scalar conservation 给
\[
 \boxed{\quad
 \nu[\mathcal A_a^O(h)e^{i\Xi_a(f)}]
 =i\nu[\Xi_a(v_h\cdot\nabla f)e^{i\Xi_a(f)}]
 +O(b_a^2a^{-3}+|b_a|a^{-1/2}).
 \quad}
 \tag{B6.16}
\]
分母 \(8a^2=2(2a)^2\) 是真实步长二源矩阵的系数。它是两个正 RN 的有符号差，没有被叫作正率 Markov 流。与前批原两色 loop 比较后，二者产生同一宏观 scalar characteristic transport，全部转换误差已付。

直接把非线性 Ψ 当作这个循环的保守 scalar 会失败：一个两缺陷原记录在平坦 f 上给准确变化
\[
 b_a[2\tanh4\beta-\tanh2\beta-\tanh6\beta]\ne0 .
\]
其局部事件有固定正有限能量概率。这个反例针对逐循环 O(|b|a) 捷径；不能据此否定整个宏观有符号 Ward 抵消。新路线先使用 B6.13–B6.14 的实际估计，再做线性 Ξ 的准确循环。

完整 [RT1–RT32](../work/retained-transport-response.md) 与 [非作者独审](../work/review-retained-transport-response.md)。

## 6. 第三法向：三次尾已经够支付全部正侧 OS 源

对同一个 \(q_{12}\)，前批已有
\[
 |c_n|=|\widehat\kappa_n|\le Cn^{-3},\quad n\ge1,
\]
有限短 lag 由有界 multiplier 单独吸收。对第三坐标反射面 \(x_3=c/2\)，正侧源层写成 n≥1，反射后的准确距离为
\[
 n+m-\tau,\qquad \tau=0\text{（site）或 }1\text{（bond）}.
\]
其轴向部分是半轴 Hankel form。取绝对值、Schur 和离散 Hardy 得
\[
 \left|\sum_{n,m\ge1}\bar u_nu_m c_{n+m-\tau}\right|
 \le C\sum_{n\ge1}\frac{|u_n|^2}{n^2}
 \le C'\sum_{n\ge1}|u_n-u_{n-1}|^2 .
 \tag{B6.17}
\]
源以零延拓到非正半轴，边界和末端跳跃均保留。普通 transverse cross-form 余项由 \(D_1+D_2\) 支付，因此
\[
 \boxed{\quad
 0\le\|q_{12}(g)\|_\theta^2
 \le C\sum_{j=1}^3\sum_x|g_{x+e_j}-g_x|^2 .
 \quad}
 \tag{B6.18}
\]
它对所有有限 signed/complex profile、所有合法 site/bond 平移面统一，条件是完整四自旋支撑严格在正侧。原 OS 外态范数保持原样；还有边界权重和任意最小层深 L 的
\[
 \|q(g)\|_\theta^2\le C[D_{12}(g)+L^{-2}\|g\|_2^2].
\]
与旧两个法向及 cubic symmetry 合并，整个实际 off-diagonal tensor sector 在每个固定 coordinate OS 空间中都有相应 Dirichlet 界。没有推出对角 \(E_g\) sector 的同级界。

本批还证明：在既有 ordinary transverse cross-form 和规范正尾结构下，B6.18 与三次轴质量等价。反向先固定法向 R，再送横向宽度到无穷；法向成本 R⁻¹ 和正尾贡献 \(R^2\sigma_0([1-R^{-1},1])\) 使门槛恰为三次。没有构造 sharp p=0 OS 向量。

**明确更正第五批的接续要求。** [open-estimate.md §11.1](../work/open-estimate.md) 曾把排除逆三次对数边界列为任意 profile 第三法向 Dirichlet 的前置，这一要求过强。本批纠正该导航判断。旧 C12 的
\[
 |\kappa(t)-\kappa(0)|=O(1-\cos t)
 \quad\Longleftrightarrow\quad
 \int(1-\lambda)^{-3}d\sigma_0<\infty
\]
仍是关于普通 Fourier multiplier 的正确等价；它不是 B6.18 的必要条件。正 Poisson mixture 的完整标量校准展示了普通 \(t^2\log(1/|t|)\) 与半轴无对数 Dirichlet 共存，未被当作原 Ising 谱反例。

Raw smooth body 的平方 OS 上界仍为 O(R)。本批扩大了可用源的范围，没有把 O(R) 变成 O(1)。四次轴质量、更强 joint 六次预算和连续 spin-2 匹配仍开放。

完整 [SB1–SB26](../work/shear-spectral-boundary.md) 与 [非作者独审](../work/review-shear-spectral-boundary.md)。

## 7. 复核、来源与失败记录

四项主稿的新增证明均由不同作者完整复核：root 审 CW；trace_conformal 审 root 的 FT；retained_transport 审 SB；spectral_boundary 审 RT。CW/FT 共享 stencil 与 K 的约定，审查准确标作 nonblind nonauthor，未声称盲审式重发现。RT 主稿的分离 shear 估计采用第五批 ST，避免它与本批 SB 形成相互前提；两稿合用的更一般 profile 推论仅作为整合结果。

新增检查仅覆盖此次新风险：

| 检查 | 新覆盖对象 | 一次执行结果 |
|---|---|---|
| trace_conformal_response | 76 matrix coefficients；17 trace coefficients；48 scalar/source polynomial checks；720 actual-center conformal stencils；768 Gaussian score normal products，含非零 TrD witness | PASS |
| retained_transport_response | 真正二十满度偶星/五十三奇 halo，四种外壳与十六 core states；1564 RN/transport identities；195 source matrix/geometry checks，含非零 flat Ψ 缺陷 | PASS |

这些是有限准确代数核验。第二项使用 β=log2 的真正有限 retained conditional kernel；两项均不提供 β_c 的数值信息、critical extrapolation 或未证幅度。没有重跑旧 checker。FT 的 uniform-time 稳定性与 SB 的无限半轴预算采用完整解析独审。

完整题面、owned ENTRY 和 input README 已重读；本单元原 133 个文件与最新基线全部逐 blob 相符。相对上一批元数据提交，基线新增或修改的 377 个 blob 全部在其他单元，没有删除。外部 unit 的近期材料按实际用途有界读取：peer 3.3.5 的 CV/PF 由 RT 作者全文读，但其 Gaussian-record 概率律不支付当前 signed tensor，未采用；peer 3.3.9/3.3.7 的所提稿件仅初始段筛查，未当作定理输入。旧 HS、signed-source 和已采用 even-moment 来源保留先前的固定审查链。

详细来源、读范围与复核角色见 [batch06-source.json](../input/batch06-source.json)；整体模型与量词装配核对见 [review-batch06-scope.md](../msg/review-batch06-scope.md)。两份原题输入保持原 blob，不改模型、固定纯幂或全网格量词。

## 8. 下一项最值得投入的实际估计

现在最直接的主目标是 B6.8：在原保留态中，对同一个有限非零 Z 证明完整 compressible Ward response 消失。无散度部分可以采用 B6.16 的真实奇循环，检查其完整 log-cosh 得分与同一预测 tensor 的混合；一般向量场则已有 B6.7 的准确辅助 score。已支付的条件相位、Gaussian 接触和完整 strain 误差不应再作为主要卡点重做。

SCT 还要求同一张量的 signed gluing / 三个 normal-stress dipole 估计。B6.18 现在允许更一般的半空间源与深度 profile，可用于有实际几何依据的分区；它没有给所有对角应力或一个包围探针的 shell 自动增添消失因子。继续投入应指向这个有符号响应或更强的 joint 低能抑制。仅为取得 OS Dirichlet 而追逐 inverse-third logarithm 的优先级应下降。

有限形变可以直接对 B6.11 中已经完整给出的正 RN 研究弱共形中性，也可在足够的实际 Ward 和积分控制后取得它。正确的 scalar conformal weight 和有限 SCT 参数域已处理；一般 diffeomorphism invariance 不作为额外目标。

全部原题义务仍保留：存在同一固定 c、Δ；全实网格 S′ law 与全部 Schwartz mixed moments；非零非 Gaussian；标量 OS 含聚类；分离点光滑核；规范 S₂；所有有限可容许 Möbius 尤其 SCT。第六批的源估计和精确得分没有替代这个联合命题。

