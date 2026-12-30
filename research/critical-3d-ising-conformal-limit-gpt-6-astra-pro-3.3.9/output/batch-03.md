# Ising 3.3.9 — 第三批：独立边界尺度与磁场净响应

研究日期：2026-10-09，Asia/Shanghai。完整题面仍以 [ENTRY](../ENTRY.md)、[problem](../input/problem.md) 和 [输入说明](../input/README.md) 为准；本批再次完整阅读三者，没有修改输入。前一批实际提交为 [`ba59411d601c3120156ef91ee3411b3d60b1880c`](https://github.com/TheorySwampland/ising-model/commit/ba59411d601c3120156ef91ee3411b3d60b1880c)。

## 1. 本批结论与原问题的距离

**本批证明了独立的物理尺度控制，尚未证明三维临界的正非高斯幅度或完整共形标度极限。** 对尺度为任意充分大实数 \(N\) 的固定正平滑源，半径 \(R\) 的实际临界有限自由盒丢失的方差比例至多为 \(C_fN/R\)。这解决了前两批有限自由证书向原无限自由态转移时的一项独立困难：不再需要先给出正边界均值平方的同尺度上界。

这个输入经过两种不同的有限 FK 着色，分别产生共同场耦合与标量条件均值耦合。后者将特征函数误差改进为 \(O(N/R)\)，将四阶亏损误差改进为 \(O((N/R)[1+\log(R/N)])\)。前者控制整个加权分布场、所有固定有符号 Schwartz 混合矩、联合复生成函数，以及实际局域磁场倾斜后的响应。

磁场分支同时找到了严格的净响应分解，说明哪些 ghost 连接量确实可能提供幅度，哪些正概率可以与高斯化共存。所得反例只用于排除普适推理，不是三维临界模型的反例。

本批四个主证明入口如下。

| 证明 | 已证内容 | 仍缺内容 |
| --- | --- | --- |
| [boundary-scale.md](../work/boundary-scale.md) | 原态与有限自由盒的 \(N/R\) 方差比较；虚磁场、四阶亏损与零点转移。 | 增长有限自由源的正亏损、负特征函数余量或有界规范零点。 |
| [joint-boundary-response.md](../work/joint-boundary-response.md) | 一个共同场耦合；全 Schwartz 固定探针及真实固定磁场响应的误差控制。 | 纯幂归一化、极限唯一性与共形结构。 |
| [ghost-response.md](../work/ghost-response.md) | 第一源电流的删簇压力；raw 二阶增长扣除；原标记下的高斯参考。 | 宏观删除损失或交替连接的固定正余量。 |
| [magnetic-cluster.md](../work/magnetic-cluster.md) | 真实物理 FK 倾斜；规范簇质量上界；精确熵与方差减项。 | 簇贡献超过倾斜成本的统一严格比例。 |

## 2. 原态方差的物理尺度边界控制

固定非零 \(f\ge0\)、\(f\in C_c^\infty(\mathbb R^3)\)，令

\[
M_N=\sum_x f(x/N)\sigma_x,\qquad
V_N=E_{\mu_c}M_N^2,\qquad
v_{N,R}=E_{\Lambda_R,\beta_c}^{\mathrm f}M_N^2.
\]

这里 \(\mu_c\) 正是题面指定的原零场无限自由态；有限自由盒保留原耦合、原临界温度和完整源。取 \(R\ge L_fN\)，定义

\[
\delta_{N,R}=1-\frac{v_{N,R}}{V_N}.
\]

完整证明给出与 \(N,R\) 无关的有限常数 \(L_f,C_f\)，使所有充分大的实数 \(N\) 和所有这样的整数 \(R\) 满足

\[
\boxed{0\le\delta_{N,R}\le C_f\frac NR.}
\tag{B3.1}
\]

常数的存在已证明，尚未计算可用于数值证书的严格数值。结论不要求临界指数存在，也不要求限制到 regular scales。

### 2.1 证明的三个尺度输入

第一步是 Camia–Jiang–Newman 的反射图像比较。采用其 [2011.02814v2](https://arxiv.org/pdf/2011.02814) 中 Propositions 1–2 至公式 (58) 的有限 current/backbone 论证，而没有采用随后高维幂律代入。对源点位于盒内的情形，方差核之差由六个面反射后的无限体积两点函数之和控制。

原文两个中间显示式的事件等同不能直接照搬。本批明确使用“在受限并流中不连接，因而所选第一 backbone 先到内边界”的单向包含；只保留 first-hit prefix，删除后续路径限制才取上界。单侧删除的反射方向由配对自旋的非负单项式展开证明。所有 prefix 重组先在有限外图完成，再取自由态极限。边界端点则由某一反射项已经等于原两点函数单独处理。

第二步是 MMS 与 sliding susceptibility。记 \(\chi_n=\sum_{\|x\|_\infty\le n}G(x)\)。本批核查并定向重建了 Aizenman–Duminil-Copin [1912.07973v4](https://arxiv.org/html/1912.07973v4) 的临界三维 Ising 版本：

\[
\frac{\chi_L}{L^2}\le C\frac{\chi_\ell}{\ell^2},\qquad L\ge\ell\ge1.
\]

来源重建保留正确 Poisson Gaussian \(e^{-L^2|p|^2/4}\)，将频率区域缩到可安全使用原文 Corollary 5.5 的范围，保留返回空间时的 \(L^3/\ell^3\) 与附加积分中的 \(\ell^{-3}\)。先在 \(\beta\in[\beta_c/2,\beta_c)\) 统一估计，再用有限自由相关函数的两个 supremum 交换延到指定临界自由态。完整记录见 [infrared-source-reconstruction.md](../msg/infrared-source-reconstruction.md)。正式定理的所需结论不变；存在问题的中间显示没有被当作已经核对的等式。

第三步只用固定探针的正平台和紧支撑：

\[
V_N\asymp_f N^3\chi_{\lceil N\rceil},\qquad
\sum_xf(x/N)\asymp_f N^3,
\]

而内立方体平均给出

\[
G(z)\le C\frac{\chi_{\lceil N\rceil}}{N^2\|z\|_\infty},
\qquad \|z\|_\infty\ge6\lceil N\rceil.
\]

每个反射后的源点对距离为 \(\Omega(R)\)。将这一上界对源权重求和，便得到 (B3.1)。

## 3. 两种着色与三个非高斯证书

在同一有限外图上，单调耦合零场自由 FK 图；小图去掉自由盒外的相互作用。设大簇由小簇组成，正源质量为 \(a_i\)，总质量 \(A=\sum_i a_i\)。

选择最大 \(a_i\) 所属的小簇颜色作为大簇颜色，给出正确的两边自旋边缘分布以及

\[
E(M_+-M_-)^2\le V-v.
\]

令 \(X=M_+/\sqrt V\)、\(Y=M_-/\sqrt v\)，便有

\[
E(X-Y)^2\le2\delta,
\qquad
|Ee^{zX}-Ee^{zY}|
\le |z|\sqrt{2\delta}\,e^{(\operatorname{Re}z)^2}.
\tag{B3.2}
\]

另一种着色按概率 \(a_i/A\) 选择小簇颜色。它给出更强但仅针对固定正标量源的条件均值恒等式

\[
E[M_+\mid M_-]=M_-.
\]

在共同原方差归一化下，线性 Taylor 项因而消失。补偿小源自己的方差归一化后，得到

\[
\boxed{|\varphi_X(t)-\varphi_Y(t)|\le t^2\delta.}
\tag{B3.3}
\]

这两种着色不能混写为一个同时对所有正源成立的 martingale。整个场的构造使用第一种着色和固定包络。

### 3.1 四阶亏损的 stop-loss 改进

记 \(K_X=3-EX^4\)、\(K_Y=3-EY^4\)。条件均值耦合使共同归一化的 \(U,Z\) 满足 \(E[U\mid Z]=Z\)、\(EU^2=1\)、\(EZ^2=1-\delta\)。定义

\[
c(x)=E(U-x)_+-E(Z-x)_+\ge0.
\]

对称性、正部积分和方差一的亚高斯尾界给出

\[
\int_{\mathbb R}c=\delta/2,
\quad EU^4-EZ^4=12\int_{\mathbb R}x^2c(x)\,dx,
\quad c(x)\le x^{-1}e^{-x^2/2}\ (x>0).
\]

在 \(A^2=2\log(2/\delta)\) 处分割，再补偿自己的方差归一化，得到

\[
\boxed{|K_X-K_Y|\le\min\{2,\Psi(\delta)\},
\qquad
\Psi(\delta)=12\delta[1+\log(2/\delta)],\quad\Psi(0)=0.}
\tag{B3.4}
\]

没有使用四阶累积量随耦合单调。对 \(R=\lceil LN\rceil\)、\(L\ge\max\{L_f,C_f\}\)，误差至多 \(\Psi(C_f/L)\)，随 \(L\to\infty\) 以 \(O_f((1+\log L)/L)\) 消失。

### 3.2 可直接接续的有限输入

下列条件均必须在同一组实际临界有限自由盒和同一正源上证明。

| 有限输入 | 严格兼容条件 | 原态结论 |
| --- | --- | --- |
| \(K_{N,\lceil LN\rceil}^{\mathrm f}\ge k_*\) | \(k_*>\Psi(C_f/L)\) | \(K_N\ge k_*-\Psi(C_f/L)>0\)。 |
| 某固定 \(t>0\) 满足 \(\varphi_{N,\lceil LN\rceil}^{\mathrm f}(t)\le-a_*\) | \(a_*>t^2C_f/L\) | 实际虚场在 \((0,t)\) 有零点，\(K_N\ge12/t^4\)。 |
| 有限规范第一 Lee–Yang 零点 \(y_1\le T\) | 同一个 \(L\) 满足下述显式圆周阈值 | \(K_N\ge12/(T+2)^4\)。 |

第三行不必另猜零点分离或轮廓余量。设

\[
H=T+2,\quad J=\lceil2H^2\rceil,
\quad d(T)=[6H(J+1)]^{-J}e^{-2H^2/3}.
\]

Lee–Yang 乘积和方差和式 \(\sum_jy_j^{-2}=1/2\) 保证，在 \([T+1,T+2]\) 内的预设有限半径列表中，有一个圆周上的生成函数模至少为 \(d(T)\)。零点计数包含重数。若

\[
\frac{C_f}{L}\le
\frac{d(T)^2}{8H^2e^{2H^2}},
\tag{B3.5}
\]

则 (B3.2) 和 Rouché 将该有限零点转入原态。阈值可能很大，但完全明确。不能先取得随盒深任意恶化的 \(T(L)\)，再声称可以自由增大 \(L\)；两项必须同时成立。

这些都是可证明输入的接口。目前没有在增长三维临界源上证明其中任何一行的统一正余量。独立自旋的规范第一零点趋于无穷，已足以说明一般 Lee–Yang 性质不会自动补齐这一空缺。

## 4. 整个场、所有固定有符号探针和真实局域磁场

选一个固定非负紧支撑参考探针 \(\psi\)，有非空正平台，以原态实际方差

\[
\Gamma_N^2=E_{\mu_c}\left(\sum_x\psi(x/N)\sigma_x\right)^2
\asymp N^3\chi_{\lfloor N\rfloor}
\]

作共同归一化。令

\[
X_N=\Gamma_N^{-1}\sum_{x\in\mathbb Z^3}\sigma_x\delta_{x/N},
\qquad
Y_{N,R}=\Gamma_N^{-1}\sum_{x\in\Lambda_R}\sigma_x^{\mathrm f}\delta_{x/N}.
\]

对 \(\rho(u)=(1+|u|^2)^{-2}\)、\(s>3/2\)，一个共同 FK 着色可使所有充分大实数 \(N\)、整数 \(R\ge4N\) 满足

\[
\boxed{E\|\rho(X_N-Y_{N,R})\|_{H^{-s}}^2
\le C_sN/R.}
\tag{B3.6}
\]

共同着色按固定正包络 \(a_x=\rho(x/N)1_{\Lambda_{\lfloor R/2\rfloor}}\) 的小簇质量选最大者，因此同时适用于所有满足 \(|b_x|\le a_x\) 的复源。取 \(b_x=a_xe^{-i\xi x/N}\)，同一耦合才能合法用于 Fourier 积分。远处 dyadic 壳的规范 \(L^2\) 大小至多为 \(C2^{-3j/2}\)，使两边边缘尾部都可独立控制。固定 \(N,R\) 后才取有限外图极限，得到指定原态的共同场耦合。

这个加权 Hilbert 范数有统一二阶矩；紧性是在增加空间衰减与一个负 Sobolev 阶数后的较弱空间中得到。相关紧嵌入明确注明来自 Ising 3.3.8 的 [cell-gaussianization.md 第 7 节](https://github.com/TheorySwampland/ising-model/blob/dcf15c53ab9b5da2c509c1e71ac56d37c896b5ef/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.8/work/cell-gaussianization.md)，并在本批独立重构。其其他条件 Gaussianization 结论没有作为 (B3.6) 的前提。

所有固定实 Schwartz 探针 \(f_1,\ldots,f_k\) 的混合矩差为 \(O_{f_1,\ldots,f_k}(\sqrt{N/R})\)。证明使用 GKS 的偶单项式非负性，将有符号源矩控制在绝对源矩之下，再用 Lee–Yang 系数界；没有对实生成函数的大小关系反复求导。联合复生成函数在每个固定紧多圆盘上也以相同速率逼近，Cauchy 公式继而控制每个固定阶导数。

对固定实 Schwartz \(g\)，分别用 \(e^{X_N(g)}\)、\(e^{Y_{N,R}(g)}\) 倾斜，比较的是真实场 \(h_x=g(x/N)/\Gamma_N\) 下的法则。两个分母由零均值与 Jensen 均至少为一。倾斜后的有界 Lipschitz 场观测、混合矩、磁化和中心化 susceptibility 仍有 \(O_g(\sqrt{N/R})\) 误差。固定 Schwartz 的条件不可删除；没有声称对不断扩大的物理支撑上的常数磁场给出统一控制。

因此，当 \(R(N)/N\to\infty\) 时，两边具有相同的可能场极限、固定混合矩极限和固定局域真实响应极限。这里“相同的可能极限”不等于极限已存在，也不等于 \(\Gamma_N\) 已具有题面要求的固定纯幂渐近。

## 5. ghost 机制：必须保留的二阶增长与删簇余量

在有限原图和正源上，以 \(V=E_0M^2\)、\(R(h)=E_hM^2\)、\(m(h)=E_hM\) 记零场方差、同场 raw 二阶矩与磁化，并记 \(K_4=3-E_0M^4/V^2\)。令 \(A_1(h)\) 是按 \(w_xw_yG_h(x,y)\) 加权的第一源电流连 ghost 的总质量。

若 \(T\) 是零场第一条有源电流（源集 \(x\triangle y\)）中包含第一标记的完整分量，\(L_{H\setminus T}\) 是删掉该分量后、保留原剩余源的诱导自由图生成函数，则精确恒等式为

\[
G_h(x,y)P_h^{x\triangle y}(x\nleftrightarrow g)
=G_0(x,y)E_0^{x\triangle y}
\frac{L_{H\setminus T}(h)}{L_H(h)}.
\]

配对标记采用原 \(\pi_0(x,y)=w_xw_yG_0(x,y)/V\) 后，定义

\[
B_1(h)=V E_{\nu_0}\left[1-\frac{L_{H\setminus T}(h)}{L_H(h)}\right]\ge0.
\]

switching 与第一电流事件的包含关系给出

\[
\boxed{
A_1(h)=R(h)-V+B_1(h),\qquad
V-\operatorname{Var}_hM=B_1(h)+A_{\mathrm{alt}}(h),
}
\tag{B3.7}
\]

其中 \(A_{\mathrm{alt}}\ge0\) 是两电流并流连 ghost、第一电流却没有连接的额外质量。这说明 \(A_1/V\) 的正性首先可能支付 \((R-V)/V\)，未必留下需要的响应亏损。

更强的双电流完整分量 \(K\) 的平方比表示

\[
\frac{\operatorname{Var}_hM}{V}
=E_Q\left[\left(\frac{L_{H\setminus K}(h)}{L_H(h)}\right)^2\right]
\]

明确采用并独立重构了 Ising 3.3.4 [ghost-critical-geometry.md 的 GG8](https://github.com/TheorySwampland/ising-model/blob/dcf15c53ab9b5da2c509c1e71ac56d37c896b5ef/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/ghost-critical-geometry.md)。没有把这条已存在的公式重新标为本 unit 首创。规范场 \(h=t/\sqrt V\) 下的小场展开给出

\[
E_Q\frac{V-V_{H\setminus K}}{V}=\frac{K_4}{2},
\]

其中 \(V_{H\setminus K}\) 是诱导自由图内剩余源的零场方差。因此仍需宏观删除损失的独立几何下界。

### 5.1 原零场标记也不能只看裸附着概率

本批给出了三层定量校准。

- 对任意高斯化的正源有限 Ising 序列，\(h=t/\sqrt V\) 时，同场 raw 两点标记下的第一电流附着概率趋向 \(t^2/(1+t^2)\)。其四阶亏损可以同时趋零。
- 独立 dimer 精确展示 \(A_1=R-V+B_1\)，其中第一项可为主要正贡献，而 \(B_1/V=O(1/n)\)。保留原标记时，这个特定家族的附着消失，不能用它单独否定原标记条件。
- 另取 \(J_{ij}=\beta/n\)、\(0<\beta<1\) 的高温 Curie–Weiss 家族。本批通过 Gaussian 积分及紧集一致的生成函数收敛直接证明其高斯化，并得到原 \(\pi_0\) 下第一电流附着概率趋向
  \[
  \frac{\beta t^2}{\beta+t^2}>0.
  \]
  因而只恢复零场标记仍不足。此家族仅是有限铁磁推理的反例，不是原三维格点模型。

更精确地，设 \(F=G_0w\)、\(p_x=w_xF_x/V\)，定义两点函数决定的参考量

\[
q_t=\sum_{\pi_0(x,y)>0}\pi_0(x,y)
\frac{t^2p_xp_y}{\pi_0(x,y)+t^2p_xp_y}.
\]

它满足 \(0\le q_t\le t^2/(1+t^2)\)。原 \(\pi_0\) 下实际第一电流附着概率 \(p_1^0(t)\) 满足

\[
|p_1^0(t)-q_t|
\le K_4\left(\frac{t^2}{2}+\frac{t^4}{3}\right).
\tag{B3.8}
\]

证明保留同场中心化协方差与原协方差的 GHS 顺序、线性磁化上界，以及从 full attachment 减去交替质量时的单侧误差。它刻画了高斯化时仍可保留的附着背景，没有提供新的正幅度。

## 6. 物理 FK 磁场的真实倾斜

对零场物理 FK 簇质量 \(W_C=\sum_{x\in C}w_x\)，采用并重构 CJN [1709.00582v2 的一般有限图附录](https://arxiv.org/html/1709.00582v2)：

\[
L(h)=E_{\phi_0}\prod_C\cosh(hW_C),\qquad
\frac{d\phi_h}{d\phi_0}=\frac{\prod_C\cosh(hW_C)}{L(h)}.
\]

给定物理簇，真实 ghost 附着率是 \(\tanh(hW_C)\)。物理簇法则本身随磁场变化；零场簇冻结后的 \(E_{\phi_0}\sum_CW_C\tanh(hW_C)\) 是实际磁化的下界。单边精确例中，冻结值为 \(13/10\)，实际值为 \(4/3\)。

条件颜色矩和 Lee–Yang 界给出

\[
Q=\frac{\sum_CW_C^2}{V},\quad A=\frac{\max_CW_C}{\sqrt V},
\qquad E Q^k\le(2k-1)!!,
\qquad Ee^{sA}\le2e^{s^2/2}.
\]

这些上界还能延伸到固定规范磁场下，提供一致可积性。正幅度的障碍保留在精确恒等式中：

\[
3V^2-E M^4
=2E_{\phi_0}\sum_CW_C^4
-3\operatorname{Var}_{\phi_0}\left(\sum_CW_C^2\right).
\tag{B3.9}
\]

有限场版本则将 Gaussian log-mgf deficit 写为簇内非线性之和，减去 \(D_{\mathrm{KL}}(\phi_0\Vert\phi_h)\)。同样结构在 Ising 3.3.6 的 colored-current 工作中已经被识别，本批注明相关性并独立推导原物理 FK 版本；两个不同图与 FK 参数的法则没有混同。

同场 raw 标记下的双电流附着率还自动满足

\[
p_h\ge\frac{t^2}{(1+t^2/3)^2+t^2},\qquad h=t/\sqrt V.
\]

在 \(t=1\) 时这已经是 \(9/25\)，因此这一正下界本身并不识别非高斯机制。没有把簇质量上尾、裸附着概率或第四质量的正性当作已经支付了熵或方差减项。

## 7. 审查、校准和来源边界

四个主稿均有非作者完整审查。根另核查了重要来源、stop-loss 常数、全场构造以及 ghost 参考比较；定向审查中发现的问题已修入最终稿。详见 [review-batch-03.md](../msg/review-batch-03.md) 和 [来源索引](../input/source-03.json)。这是独立数学审稿，没有形式化证明助手证书。

新增 [ghost_response.py](../check/ghost_response.py) 一次运行通过 **152 条精确有理断言**。电流边的零计数、正偶计数、奇计数以 \(1,\cosh J-1,\sinh J\) 精确求和，没有截断整数电流计数。一个和两个独立 dimer 的直接自旋枚举独立核对了删簇、两种正余量、switching 和 small-field 系数；根作完整静态审阅。结果见 [ghost-response-check.json](ghost-response-check.json)。这项校准检查有限恒等式，没有估计三维临界非高斯幅度。既有通过的套件没有重复运行。

原先未取得全文的 Newman、Shlosman、Ellis–Newman 线索保留原失败记录，没有无新证据重复检索。本批新的原始来源窗口取得了适用的有限物理 FK 证明，没有取得可直接采用的三维磁化上幅度或增长源的规范第一零点上界。这只是有限检索窗口的结果，不是文献不存在的断言。

同级 unit 的读取、固定 blob、实际采用范围与仅元数据浏览范围见 [peer-intake-03.md](../msg/peer-intake-03.md)。其他 unit 未写入；并发提交与本地未提交成果均须在本批发布时保留。

## 8. 下一批的优先输入

**首要投入应转向增长的实际有限自由源本身。** 边界尺度误差已独立受控，继续只放大外盒不会制造非高斯性。优先检查同一个 \(R=\lceil LN\rceil\) 族中的四阶正亏损、固定虚场负余量，或可与 (B3.5) 同时成立的有限规范零点上界。若先只能在无界尺度子集上证明，直接结论也只沿该子集有效。

ghost 方向保留 \(B_1/V\)、\(A_{\mathrm{alt}}/V\) 与双电流宏观删除损失作为真正有用的输入。新两点参考式 (B3.8) 可用来剔除只反映 Gaussian raw 二阶增长的候选事件。物理 FK 方向则必须估计第四质量与方差、或簇非线性与逆熵之间的净差；已有上尾界能服务这种估计，但不能替代它。

前两批的正边界幅度与有限响应上界路线仍有效。新定理没有证明 \(B_A^2/v_A\) 有界，也没有证明 \(b_{\lambda N}^2\le C\chi_N/N^3\)；它证明的是更直接的实际自由边界方差损失。

即使下一步取得正幅度，完整题面的下列部分仍须分别完成：固定 \(\Delta_\sigma\in(1/2,1)\) 与固定常数的纯幂归一化、所有实网格的场分布和所有实 Schwartz 混合矩收敛、OS 公理与聚类、非零归一化二点核、分离点光滑核，以及包含 special conformal maps 的完整 Möbius 协变。本批没有用比较定理替代这些结论。
