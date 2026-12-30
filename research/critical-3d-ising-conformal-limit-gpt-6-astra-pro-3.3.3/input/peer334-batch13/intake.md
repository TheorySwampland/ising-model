# Ising 3.3.4 第十三批只读接入：全小强度 Binder 判据、native capacity 与边界路线

第53批采用本423-LF冻结接入稿；下文各项“本次／本目录”指原接入阶段，证明与阅读范围不追改。随后完成的 [Shlosman 来源范围审计](../shlosman-pure-sign-source-scope.md)仍保留原始完整证明访问缺口。Root 已完整读取本报告和 OP 复核，不继承接入者对所有 peer/primary 的个人阅读声明。[当前来源与角色](../hard-boundary-and-peer-source-audit.md)。

2026-10-08 UTC。接入者：Ising 3.3.3 的 retained_profile_continuation。固定远端 checkpoint：eaa097c55dd58a7e816dc00b03f20746e1cd0bad。没有修改其他 unit、repo、已冻结作者或审稿文件。结论按原始模型、证明输入、量词与实际 source 判断，unit 编号不构成优先级。

**接入结论：本批有可直接复用的实质进展，但没有解决原模型的正 Binder 幅度，也没有提供 RP 微观平面或 CP17 的边界恢复。** US 把原完整 Gaussian 预测增益的 Binder-collapse 判据扩展到全部任意小的正强度；MF 给不含旧 logarithmic tail 成本的定量 cubic reduction；GB 给相同原始 source 的完整 Gaussian 线性减除下界。Native PC 在同一 SQ 上给 \(\delta_R\ge cR^{-1/2}\)，并把原 native gate 条件与一个条件化 capacity 反例分清。OP 给全部固定奇次数可共用的 Binder 指数与单个正方向的解析余项，其新组合另列独立非作者审稿。

这份稿的数学复核深度是：四个指定核心文件全文；MF、GB、OP 与其专门审稿全文；native floor 的第二份专门审稿全文；必要 batch intake 与整合审稿全文。不是对本批全部 32 个更动路径或所有历史 primary 证明的重做。详细范围在 §10 与 source-identities.json。

## 1. 原始问题与固定身份

原任务仍要求三维临界 Ising 的非高斯共形标度极限：需要实际非高斯幅度，完整实网格尺度及固定纯幂归一化、唯一性、Schwartz 混合矩与 OS / 完整 Möbius 协变等原始合取目标。此前关于方差归一化子列场的已有性质保留其原范围；本批没有把这些不同义务合并成一个已完成结论。此边界与 peer 的 US §4、OP §7、native PC §9 及本批状态一致。

独立 GitHub API 读取确认：

| 记录 | Commit / tree | 内容边界 |
|---|---|---|
| 本批数学首发 | 382b3989a70285297ff94b973c20ebdf05b0f181 / 7fe419cb86e9f6428225dbd776c7e989cdb8bea2 | 2026-10-08 04:57:55 UTC；32 个路径，全部在 3.3.4 unit；parent cdccb7d953e866b9c2e93f71f8224f2a642c731f。 |
| 本次固定 checkpoint | eaa097c55dd58a7e816dc00b03f20746e1cd0bad / 46ca1edafb7d44ef5b601bd2180fd35a11dd3053 | 2026-10-08 05:03:44 UTC；直接 parent 是上行数学提交；仅增加发表与论坛两份收据，没有数学文本变化。 |

这里核对的是 API 返回的 commit / path / blob 与本次取得的完整文件字节；没有声称重跑 peer 自己的全树发表校验。19 份已读取或导航筛读的 peer 文件均重新计算 bytes、LF、SHA256 和 Git blob，逐项匹配 retrieval-identities.json。四个核心的 immutable 来源为：

| 核心文件 | Bytes / LF | Git blob |
|---|---:|---|
| [US](https://github.com/TheorySwampland/ising-model/blob/eaa097c55dd58a7e816dc00b03f20746e1cd0bad/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/uniform-strength-binder-characterization.md) | 7101 / 119 | 279fcbcc2cec65ca7370cda9f2b8e26e1876ffbd |
| [US review](https://github.com/TheorySwampland/ising-model/blob/eaa097c55dd58a7e816dc00b03f20746e1cd0bad/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/review-uniform-strength-binder-characterization.md) | 13434 / 140 | aeecdb68003131abeae13bdbb63064bfd8b67b61 |
| [Native PC](https://github.com/TheorySwampland/ising-model/blob/eaa097c55dd58a7e816dc00b03f20746e1cd0bad/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/native-capacity-progress.md) | 29024 / 472 | 84a716901fed75343f73772d5a6297ea49f769b0 |
| [Native PC review](https://github.com/TheorySwampland/ising-model/blob/eaa097c55dd58a7e816dc00b03f20746e1cd0bad/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/review-native-capacity-progress.md) | 14552 / 143 | 604dddbf90598adc924a10432563b40395985c37 |

作者头部“pending review”是被原样保存的历史字节；本次同时全文读取已发表的专门审稿和整合记录，不据一个旧头部忽略后续真实审查。

## 2. 实验、source 与 benchmark 必须保持一致

US / MF / GB 采用与 3.3.3 已有 bulk Gaussian 路线一致的原始临界 free、零场、最近邻 Ising、同一已选 SQ 尺度，以及
\[
w_i=e^{-|i|_2^2/(2R^2)},\quad W=\sum_iw_i,\quad
X=\sum_iw_i\sigma_i,\quad F_i=E[X\sigma_i],\quad\lambda=F_0,
\]
\[
V=EX^2,\quad D=-\kappa_4(X),\quad\delta=D/(2V^2),\quad
s_i=\alpha w_i/\lambda,\quad \pi_i=s_i/(1+s_i).
\tag{IN1}
\]
Gaussian record 是所有 \(Y_i=\sqrt{s_i}\sigma_i+Z_i\)。Erasure record 是原独立 rational mask 的完整 flags 与已观测自旋。\(P_G,P_E\) 是完整 posterior prediction energies；\(q_G\) 是完整 Gaussian 线性闭空间最优能量；\(Q_{1,E}\) 允许任意 mask-adaptive 线性系数。定义
\[
A_G=\frac{P_G-q_G}{\alpha^3V},\qquad
A_E=\frac{P_E-Q_{1,E}}{\alpha^3V}.
\tag{IN2}
\]
比较所需的是 \(Q_{1,E}\ge q_G\)，不是二者相等。这些是同 source 的磁化目标 X；它们不是对任意有界 Lipschitz target 或边界 profile 的全部结论。来源：BF1—BF2、MF1、GB1—GB6、US1，相关全文均已读。

## 3. MF：变量增强精度确实控制了完整高次尾

[MF](https://github.com/TheorySwampland/ising-model/blob/eaa097c55dd58a7e816dc00b03f20746e1cd0bad/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/matched-cubic-complete-response.md) 与其 256 LF 专门审稿已完整读取。我的独立重建未发现新的必修步骤；所需 MG / MP、SB、DSS 等旧输入仍保持其来源地位。

其有限 matched 记号为
\[
u=\sqrt S\sigma,\quad A=Euu^\mathsf T,\quad
f=EXu,\quad C=I+A,\quad b=C^{-1}f,\quad z=C^{-1/2}Y,
\]
\[
r(z)=\nu(z)\{E[X\mid z]-(C^{-1/2}f)\cdot z\},\qquad
P_G-q_G=\int r^2/\nu\,d\gamma.
\tag{IN3}
\]
同一 SQ 的 MG 输入给 \(\|A\|\le\alpha\)、\(\operatorname{Tr}A^3\le K\alpha^3\)，并在足够小固定强度给 matched likelihood 的四阶及逆二阶矩。不是用旧 pure-noise reference 的平方迹代替 triangle。

固定 \(\eta\le1/64\)，限制
\(0<\alpha\le\eta/[6(1+\eta)]\)，令 \(\rho=\eta/\alpha\)。增强的是同一 prior 的原精度 \(\rho S\)。其精确矩阵 Gaussian transfer 为
\[
r=\Gamma_M B_\rho,\quad
B_\rho=r_\rho+a_\rho\cdot\nabla\nu_\rho,\quad
M^2=\frac{I+\rho A}{\rho(I+A)},\quad
a_\rho=(I-M^2)\sqrt\rho C_\rho^{-1/2}f.
\tag{IN4}
\]
不能删去梯度修正项。所有矩阵因 A 而交换，
\(\|M\|^2\le(1+\eta)\alpha/\eta\le1/6\)。

协方差 block positivity 给 \(|f|^2\le\alpha V\)。DSS 与 whitening 给 stronger residual \(g_\rho\) 的 Lipschitz 范数至多 \(C\sqrt{\eta V}\)。它是奇函数，Gaussian Poincaré 分别作用于 \(g_\rho,g_\rho^2\)，得二阶与四阶矩预算。MG 在 stronger norm \(\rho\|A\|\le\eta\) 给
\[
E\nu_\rho^4\le C,\quad
E|\nabla\log\nu_\rho|^2\le C\eta^3,\quad
\|\nabla^2\log\nu_\rho\|\le\eta.
\]
对 gradient norm 的 Poincaré 继而给四阶预算 \(C(\eta^6+\eta^5)\)。由于
\(|a_\rho|^2\le\eta V\)，精确得到
\[
\|B_\rho\|_2^2\le C\eta V.
\tag{IN5}
\]
因此没有藏进随 \(\rho=\eta/\alpha\) 发散的常数。

奇性与精确线性正交使 r 的零次、一次与所有偶 chaos 消失。对完整第五次及以上投影，先用 \(\Gamma_{\sqrt3M}\) 的 chaos contraction，再用 \(\Gamma_{I/\sqrt3}\) 的 \(L^2\to L^4\) hypercontractivity：
\[
\|r-\mathsf H_3r\|_4^2
\le (3\|M\|^2)^5\|B_\rho\|_2^2
\le C_\eta\alpha^5V.
\tag{IN6}
\]
逆二阶 likelihood 矩把它转为实际 weighted residual energy。这里第五次以上是整个闭尾，不是逐个固定次数的上界后未经证明地求和。

第三 Hermite tensor 精确为
\[
T_{ijk}=\kappa_4(X-b\cdot u,(C^{-1/2}u)_i,
(C^{-1/2}u)_j,(C^{-1/2}u)_k).
\tag{IN7}
\]
检查时从真实 residual \(X-b\cdot Y\) 出发，其与每个 z 坐标正交，第三 Wick moment 因而等于联合四阶 cumulant；所有相关 Gaussian noise 的四阶 cumulant 为零。物理重复指标也在和中。加权 Neumann 证明 residual spin source 满足
\((1-\alpha)w\le w^\circ\le w\)，再用 contraction \(\|C^{-1/2}\|\le1\) 和同一 SB cubic source bound 得 \(C\alpha^3V\delta^{2/3}\)。

所以 MF1 的准确结论是
\[
0\le A_G\le C(\delta^{2/3}+\alpha^2),\qquad
0\le A_E\le C\left(\delta^{2/3}+\alpha^2+
\frac{\sqrt{1+\log R}}{\alpha R}\right).
\tag{IN8}
\]
固定 R、固定 \(\alpha\) 时，\(\rho\) 也固定；先有限 outer free volume、再恢复 summable source、再 observation exhaustion。最后才对 R 与强度 schedule 取渐近。常数在整个固定小正强度区间一致。这一 quantitative 证明只需四阶符号及 cubic budget，不需 OP1 的所有高阶 pure-spin sign。

## 4. GB：完整线性减除后的同源下界

[GB](https://github.com/TheorySwampland/ising-model/blob/eaa097c55dd58a7e816dc00b03f20746e1cd0bad/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/gaussian-binder-gain-sandwich.md) 311 LF、专门审稿 142 LF 已完整读取和重建。有限 positive source / 完整观察支撑下，令
\[
v=(I+SG)^{-1}w,\qquad b=\sqrt S\,Gv.
\]
加权范数 \(\|SG\|_{w\to w}\le\alpha<1\)。配对 Neumann 项
\(\sum_{k\ge0}(SG)^{2k}(I-SG)w\) 为非负，并给
\((1-\alpha)w\le v\)；再由 \(v=w-SGv\) 给 \(v\le w\)。这不要求 inverse matrix 逐项为正。真实完整线性 residual 是 \(X-b\cdot Y=M_v-b\cdot Z\)。

取
\[
U=\sum_i\frac{w_i}{\sqrt{s_i}}Y_i=X+\eta,\qquad
\operatorname{Var}\eta=N=\lambda W/\alpha .
\]
Residual 与 U 正交，因此
\[
E[(X-b\cdot Y)U^3]=\kappa_4(M_v,X,X,X).
\tag{IN9}
\]
\(-b\cdot Z\) 与 \(\eta\) 虽然相关，却构成联合 Gaussian，联合四阶 cumulant 为零。不能因它们相关而删掉或新增一个 spin-noise 四阶项。四阶 pure-spin 弱负性与 \(v\ge(1-\alpha)w\) 给绝对值至少 \((1-\alpha)D\)。

把 \(U^3\) 投影掉完整线性闭空间，得到可用的完整 cubic witness。Ordinary Wick 四、六矩控制与 Gaussian noise 给
\(EU^6\le15(V+N)^3\)。Cauchy–Schwarz 后
\[
P_G-q_G\ge \Delta_{G,3}\ge
\frac{(1-\alpha)^2D^2}{15(V+\lambda W/\alpha)^3}.
\tag{IN10}
\]
对 countable record，\(w\in\ell^1\)、\((w_i/\sqrt{s_i})\in\ell^2\)、实际线性 predictor 的 b 也在 \(\ell^2\)。\(U_J\to U\) 于 \(L^6\)，故 cubes 于 \(L^2\) 收敛；这是真正减掉完整线性空间后的下界，不是有限窗口的 weaker benchmark。

同一 SQ 给 \(\theta_R=V/(\lambda W)\ge c_0>0\)。由 IN10，
\[
A_G\ge
\frac{4(1-\alpha_0)^2c_0^3}{15(1+\alpha_0)^3}\,\delta_R^2
\qquad(0<\alpha\le\alpha_0<1).
\tag{IN11}
\]
下界不需正强度下截点，也不需 native floor。它只用于 Gaussian：例如单个自旋被 erasure 观察时，完整 posterior 已在线性类中，仍有正 Binder defect，故不能把 IN11 移植为 E 的同型下界。

## 5. US：全部小正强度上的准确量词

US2—US7 将 MF 的 IN8 与既有 MP 固定 cutoff 预算组合。对每个固定 \(m\ge2\)，后者在同一实验给
\[
A_G\le K_m\delta^{1/(m+1)}
+C_2\alpha^{-2}q_{\mathrm{OU}}^{2m},
\qquad q_{\mathrm{OU}}=2/3 .
\tag{IN12}
\]
与 \(A_G\le C_0\delta^{2/3}+C_1\alpha^2\) 同取最小。非负数的
\(\min(a+x,b+y)\le a+b+\sqrt{xy}\)
先取消 \(\alpha\)，再用 \(0\le\delta\le1\)：
\[
c\delta_R^2\le A_G(R,\alpha)
\le C_m\delta_R^{1/(m+1)}+Cq_{\mathrm{OU}}^m,
\qquad 0<\alpha\le\alpha_0 .
\tag{IN13}
\]
固定 \(\alpha_0\) 足够小，C 不依赖 \(m,\alpha,R\)；\(C_m\) 可以依赖 m，SQ tail 阈值也可依赖固定 m，但不能依赖所选 \(\alpha\) 或实际 \(\delta\)。

于是对同一 SQ 上任意 \(R_k\to\infty\)，
\[
\delta_{R_k}\to0
\Longleftrightarrow
\sup_{0<\alpha\le\alpha_0}A_G(R_k,\alpha)\to0.
\tag{IN14}
\]
进一步，对任意预先给定的 schedule \(0<\alpha_k\le\alpha_0\)，包括任意快衰减或振荡的 schedule，
\[
\delta_{R_k}\to0\Longleftrightarrow A_G(R_k,\alpha_k)\to0.
\tag{IN15}
\]
正向先取 strength supremum，再固定 m 令 R 趋∞，最后令 m 趋∞；反向直接来自统一下界 IN11。没有把未经定量的 \(C_m\) 插进随 R 增长的次数。

**这里的 uniform strength 范围是全部小正强度，不是所有 \(\alpha>0\)。** 同样，Gaussian 的结论不能无损传到任意小的 E 强度，因为
\[
0\le A_E\le A_G+C\frac{\sqrt{1+\log R}}{\alpha R}.
\tag{IN16}
\]
所以 E 的充分条件还要求 \(\alpha_RR/\sqrt{1+\log R}\to\infty\)。在窗口 \([a_R,\alpha_0]\) 上可一致取 supremum，只要 \(a_RR/\sqrt{1+\log R}\to\infty\)。没有已证明的 E 对称 characterization 或无 cutoff 的下界。

US 的证明需要 MP 的既有固定阶 cumulant 机制。MF 单独的“不用高阶 pure-spin sign”不能被当成对整个 US 历史输入的统一来源说明。这里继续按 MP 原稿的实际来源采用；没有使用 CJN coupling-derivative assertion 或已撤回的 actual-spectator 公式。

## 6. Native PC 的第一项：原始保留储备上的 gate 条件

Native PC 的原始有限定律为 source pair
\[
p_w(a,b)=w_aw_bG(a,b)/V
\]
独立抽两次，再抽两条各自具有对应 pair source 的原始 currents；全部物理重复 marks 保留。原 meeting event 的概率是 \(\delta\)。完整条件于两条 currents 的各自 parity \((\eta_1,\eta_2)\) 后，奇边并集 O 强制存在，双偶边是否被至少一条 current 使用互相独立，概率为
\[
p_e=\tanh^2\beta_e.
\]
分成 first layer 与未读取 reserve：
\[
p_{0,e}=p_e/2,\quad q_e=p_e/(2-p_e),\quad
(1-p_{0,e})(1-q_e)=1-p_e.
\tag{IN17}
\]
Base 为 \(O\cup B_0\) 的所有连通分量，包括未标记的分量。这里两条完整 parity 已知，而 reserve 仍独立；这与只固定 total parity 的另一条件定律不同。

在 base contraction 上，把某对分量间全部平行 reserve 边先聚为一个 gate，
\[
s_g=1-\prod_{e\in g}(1-q_e).
\]
在原 base 法中的可测事件 \(\mathcal A\) 上，于读取 reserve 前选择一条连接分别包含原 \((a,b)\) 与 \((c,d)\) 的两个标记分量的简单 contracted path。其所用 gate 边集互不相交，故全开概率为 \(\prod_gs_g=e^{-\Lambda}\)，\(\Lambda=\sum_g-\log s_g\)。对这样具有合法 path 的 \(\mathcal A\)，Jensen 给
\[
\delta\ge P(\mathcal A)\exp\{-E[\Lambda\mid\mathcal A]\}.
\tag{IN18}
\]
若 \(\max_g(1-s_g)\le\rho<1\) 且 \(\sum_g(1-s_g)\le K\)，右侧可用 \(P(\mathcal A)e^{-K/(1-\rho)}\) 下界。路径为空、base 已连接的情形对应 \(\Lambda=0\)。这是容许 gate 数增长的充分条件，因为每个 gate 可有越来越多平行边。

**欠缺的实际输入没有被这一公式补上：** 未在原临界 cubic law 上构造 \(P(\mathcal A)\) 有固定正下界、且累计 gate failure 有界的事件。不能把碰撞条件法或外加采样的正概率换成原 base 概率。与 RP 中 spin-independent sampled mask 及 CR 的几何 retention 规则也没有现成可测识别。

## 7. Native PC 的第二项：capacity 反例有明确条件化范围

本批精确分析 k 个串联 gate，每 gate m 条平行独立 q 边。Fine certificate 是 \(c\in\{1,\ldots,m\}^k\)。对任意可以相关的 certificate 分布 \(\nu\)，overlap energy 为
\[
I(\nu)=\sum_{J\subset[k]}(q^{-1}-1)^{|J|}
\sum_a\nu_J(a)^2
\ge\left(1+\frac{q^{-1}-1}{m}\right)^k.
\tag{IN19}
\]
Cauchy–Schwarz 给每个 marginal collision probability 至少 \(m^{-|J|}\)，均匀 product 分布同时取等号。因此最优 capacity 和真实连接概率分别为
\[
\operatorname{Cap}=r_m^k,\quad
r_m=\frac{mq}{1+(m-1)q},\qquad
h=s_m^k,\quad s_m=1-(1-q)^m .
\tag{IN20}
\]
这不是只否定某个未优化的选择；它计算了全部 \(\nu\) 的 optimum。

First layer 平均后 \(K\sim\operatorname{Bin}(n,u_m)\)，\(u_m=(1-p_0)^m\)，所以
\[
E[\operatorname{Cap}]=(1-u_m+u_mr_m)^n,\qquad
P(\mathrm{connect})=(1-(1-p)^m)^n.
\tag{IN21}
\]
令 \(a=-\log(1-p)\)、\(a_0=-\log(1-p_0)<a\)，取
\(m_n=2\lceil\log n/(2a)\rceil+8\)。真实连接概率有固定正下界，而 capacity 平均被
\(\exp[-c n^{1-a_0/a}/(1+\log n)]\) 控制并趋零。典型条件 base 上也同时有 \(h\ge e^{-4}\) 与 capacity 趋零；不能靠只先看 first-layer average 消除此差异。

Peer 将该结构实现为合法 induced cubic tube \(C_m\times\mathrm{path}_n\)，degree 至多四，可用统一 \(\beta_c\)。但它是特殊 induced 子图和指定 parity fiber；不是原完整临界 free cube 的典型事件。两个端点内 marks 的距离为 \(O(\log n)\)，也不是四点均宏观分离。

指定 parity 迫使横截面 cycles 存在且 rungs 缺席。\(J=(m/2)\lfloor n/2\rfloor\) 个不交 plaquette toggles 给 \(2^J\) 个等权 first-current parity alternatives，所以该 fiber 的原始概率至多 \(2^{-J}\)。因此这是精确的条件化比较反例，不能宣称实际三维临界 \(\delta_R\) 反例或 positive native mass 的否定。

我读了其解析证明及两份相关审稿，没有运行其 checker。Peer 报告的有限 graph / Bernoulli 枚举不被本文改写为一次新的整数 current 模拟，也不被用来证明临界概率量词。

## 8. Native PC 的第三项：同一 SQ 的无条件衰减下界

此项与特殊 fiber 分开。令
\[
\chi_R=\sum_{|x|_\infty\le R}G(x),\qquad
\mathcal A_R=\chi_R/R^{3/2}.
\]
同一 Gaussian source 与 SQ 输入给
\[
\lambda_R\asymp\chi_R,\quad V_R\asymp R^3\chi_R,\quad
cR^{3/2}\le\chi_R\le CR^2,
\]
\[
G(x)\le C\frac{\chi_R}{R^3}
\max\{1,(R/(1+|x|_\infty))^{3/2}\},\qquad
G(x)\le\min\{1,C/(1+|x|_\infty)\}.
\tag{IN22}
\]

Native PC20 的既有原 path capacity（明确归于 3.3.2）在有限 free graph 给
\[
\delta_H\ge\frac1{4V_H}E_{\mathrm{native}}\!
\left[\sup_{\substack{v\ge0\\\operatorname{supp}v\subset S}}
\frac{(F_H\cdot v)^2}{v^\mathsf TG_Hv}\right],
\tag{IN23}
\]
其中 S 是第一条原始 sourced current 的 native odd component。原稿与两份 floor 审稿完整重建了该公式的适用：独立 source+vacuum object 的一、二点访问预算贡献一个因子二，finite NA comparison 贡献另一个因子二。我本次没有新开旧 path capacity / NA 的全部原文，因此保留这项历史依赖；不能把新 floor 审稿写成对所有祖先来源的又一次完整审查。

新的同尺度几何输入可直接重算。IN22 给
\(\chi_d\le C\chi_R((d+1)/R)^{3/2}\)，取固定足够小 \(\varepsilon>0\)、\(d=\lfloor\varepsilon R\rfloor\)，则 \(\chi_d\le\chi_R/2\)。原 source pair 有固定正概率满足
\(a\in\Lambda_R\)、\(d<|b-a|_\infty\le R\)；在 \(\Lambda_{2R}\) 上 \(F(x)\ge c\chi_R\)。固定 R 后先取 sufficiently large outer free graph，即可对这些有限 source queries 保留正概率与 F 下界。

第一条原 odd path 从 a 到 b 必经过以 a 为中心每一个 integer shell。取各 shell 的首次查询点 \(x_j\)，则 \(x_j\in\Lambda_{2R}\)、\(|x_i-x_j|_\infty\ge|i-j|\)。即使整条 path 曾离开大盒，所选 first-shell queries 的这两项性质仍成立。于是 row energy 满足
\[
\sup_i\sum_jG(x_i-x_j)\le C D_R,\qquad
D_R=\min\{\log(2+R),\,1+\mathcal A_R^{2/3}\}.
\tag{IN24}
\]
第二项由
\(\sum_{j\le cR}\min(1,C\mathcal A_R(1+j)^{-3/2})\)
在 \(j\asymp\mathcal A_R^{2/3}\) 分割得到；第一项来自 ordinary infrared \(1/(1+j)\) 求和。所有相同 query 与小距离项由 1 控制，没有误用连续零距离 kernel。

取 v 为 \(O(R)\) 个 shell queries 的 indicator，代入 IN23：
\[
\boxed{\quad
\delta_R\ge c\frac{\chi_R}{R^2D_R}
\ge c\frac{\chi_R^{1/3}}R
\ge cR^{-1/2}.
\quad}
\tag{IN25}
\]
中间一步用 \(\mathcal A_R\ge c\)，所以
\(D_R\le C\mathcal A_R^{2/3}\)。整个推导先固定 R、再 outer free volume 的局部 moment passage；不需要为完整无穷 native current law 新造一个非局部极限，也没有从另一个 regular-variation selector 抽尺度。

这是原 same-source / same-SQ 的真实无条件输入，能够用于
\(R^{-1}\le C\delta_R^2\le C\delta_R^{2/3}\)。它随 R 衰减，不能冒充非高斯正幅度。与 MF 联用，在明确非空的窗口
\[
\sqrt{L_R}R^{-2/3}\le\alpha\le R^{-1/6},
\qquad L_R=1+\log R,
\tag{IN26}
\]
得
\[
c\delta_R^2\le A_G\le C\delta_R^{2/3},\qquad
0\le A_E\le C\delta_R^{2/3}.
\tag{IN27}
\]
因为两个 MF errors 均至多 \(R^{-1/3}\)。平衡 schedule
\(\alpha_R=R^{-1/3}L_R^{1/6}\)
使二者均为 \(R^{-2/3}L_R^{1/3}=o(\delta_R^{2/3})\)。本批 BF 较窄旧窗口仍有效，MF / US 后来的上端更强；读取整批后应保留这种时间关系。

## 9. 与 OP、SO 和 retained-boundary 路线的关系

### 9.1 可采纳的 OP 输入与额外假设

OP394 LF 及 review178 LF 已完整读取，并另写 [OP 独立审稿](review-peer334-positive-source-combinations.md)。在明确的 pure zero-field mixed sign OP1 下，正源 absolute mass 为
\[
T_m\le\frac{(2m)!}{m}(D/12)^{m/2}.
\]
与 FO 的 strict fractional diagram 积分相接，给每个固定 \(m\ge2\) 与固定 \(0<\gamma<2/3\)，
\[
\mathcal D_m/(\alpha^3V)\le C_{m,\gamma}(\delta^\gamma+R^{-1}),
\qquad 0<\alpha\le\alpha_0 .
\tag{IN28}
\]
Native floor 还允许在同 SQ 上把右侧的 \(R^{-1}\) 吸收进 \(C\delta^\gamma\)。没有 growing-degree 常数声明。OP1 来自明确指出的 Shlosman pure-spin sign；本文不先行完成 root 另行委派的原始主源检查，也不把它混成 CJN coupling monotonicity。

OP 的另一路正 root / 单个非负 source Herglotz 预算给
\[
|\widehat m_Z-T_K\widehat m_Z|
\le \widehat c\,
\frac{(\sqrt{\delta_H/6})^K|z|^{2K+1}}
{1-\sqrt{\delta_H/6}|z|^2},
\quad |z|<(6/\delta_H)^{1/4}.
\tag{IN29}
\]
这确有所有阶可求和的 scalar remainder；它不对任意 signed Gaussian observation direction 自动成立。另稿审查了完整 prefactor、Taylor 首项、pole multiplicity、无 poles 退化情形及固定源极限。

新 absolute mass 可能与已冻结 WF 的 unfurled tensor / 显式阶数成本作进一步组合，这是一个应独立成稿和审查的后继机会。本文没有将该机会改写为 OP 已经证明的 growing-strength TV，也没有修改 WF 原稿。

### 9.2 SO 的晚期接入没有填补原 native 事件

本次完整读了 peer 的 batch-13-native-intake.md；没有新开其所审 3.3.3 SO 主稿与审稿全文。该 intake 对象是 compact positive profile f、碰撞条件下的两-current law、complete joined component K 的 total XOR odd 集。它不同于第一条 current 的 native odd component S，也不同于固定两条完整 parity 后的 odd union O。附着到 K 的 vacuum odd cycles 可以由 even edges 接上；component 的选择依赖 reserve。

其条件一阶量 \(E[Z\mid E_4]\gtrsim\chi/\log R\) 与局部 even attachment 信息，没有给这里所需的无条件 positive native base event。去条件仅得到 \(\delta E[Z\mid E_4]\)；即使再用 \(Z\le CR^3\)，得到的条件 quantile 也只到 \(\chi/(R^3\log R)\) 量级，不能凭均值声称固定正概率。Source f 与 full Gaussian w 的 D / V 也未由同源定理识别。因此它可以启发新构造，不能直接替换 IN18 的 \(P(\mathcal A)\) 或 IN23 的 native S。

### 9.3 固定 macroscopic strip 和 microscopic plane 的规范差距仍在

本 unit RP 已证明的 profile theorem 固定 \(0\le r\le L<\infty\)；完整 G / E 的 smooth finite-record sufficiency 在每个固定 bounded strength interval 成立，而实际原 CR retained rule 保留 \(q_0=1/2\) 并要求 \(\alpha L\le1/4\)。这里的 \(q_0\) 与 US 的 \(q_{\mathrm{OU}}=2/3\)、native 的 \(q_e\) 是三种不同参数。

RP 的有限个 noised records 用固定额外 \(\varepsilon>0\) 比较；它的 smoothing 步骤不是无噪完整实验 TV。硬固定厚度 strip 的 sliver / weak-\(L^2\) 估计不会自动推广到厚度 \(1/R\) 且高度发散的 profile。嵌入原 plane normalization 时，profile 的典型高度为 \(\lambda_{\rm bulk}/\lambda_{\rm plane}\)。同一 SQ 的 \(\lambda_{\rm bulk}\gtrsim R^{3/2}\) 与 plane infrared 上界 \(\lambda_{\rm plane}\lesssim R\) 已使该高度至少 \(c\sqrt R\)。因此固定 L 的 RP theorem 不能以“取更薄的 strip”直接涵盖原微观平面。

US 涵盖全部任意小的 bulk \(\alpha\)，不涵盖支配固定 plane 强度所需的发散 stronger-bulk \(\alpha\)。Native gate construction 的条件 law 与原 spin-independent retained mask 也不同，未提供两者之间的 measurable degradation 或 smooth sufficiency。

作为准确的量级检查，IN25 给
\[
\log(\delta_R^{-1})\le\tfrac12\log R+C.
\tag{IN30}
\]
故当前独立审过的 WF 示例 \(M_R=\log(\delta_R^{-1})^{1/12}\) 至多是 \((\log R)^{1/12}\) 量级，不能通过该支配渠道吸收 \(c\sqrt R\) 的 profile 高度。这是现有证明范围的差距；不是 plane TV 或 plane posterior sufficiency 的反例。

先前考虑的 plane 四阶 Hermite diagnostic 若要形成实际 obstruction，仍需证明实际尺度上的 \(\lambda_{\rm plane}^2/R=O(1)\) 或另一个足够规范条件。IN25 只给 \(\delta\) 的下界，没有给这个 plane 上界。一个有条件的校准是：若将来在同一 SQ 子列额外证明 \(\delta_R\le CR^{-1/2}\)，IN25 会给 \(\chi_R\lesssim R^{3/2}\)；对固定有界紧支撑非负 plane profile 的 potential normalization，IN22 的二维加权 kernel 和因 \(3/2<2\) 可积给 \(\lambda_{\rm plane}\lesssim\chi_R/R\)，于是才有 \(\lambda_{\rm plane}^2/R\lesssim1\)。该额外 \(\delta\) 上界及其实际子列的存在本次均未证明，本文未据此宣称原 plane obstruction。

原目标后续依然需要实际非高斯幅度，或足以迫使该幅度的原 law 事件。IN14—IN15 的等价式与 IN27 的 sandwich 将这个需求表达得更精确，未提供其正性前提。

## 10. 实际阅读、参与及验证范围

完整新读的 17 个 peer 文件如下；每项读完其全部 LF，而不只看标题或摘要：

| 文件 | LF | 读取与用途 |
|---|---:|---|
| ENTRY.md | 65 | 当前批导航及原任务边界。 |
| batch-13-matched-intake.md | 154 | MG / MP 的来源与参与者边界。 |
| batch-13-native-intake.md | 143 | SO / native 的 source、conditioning 与 observable 区别。 |
| review-batch-13-integration.md | 133 | 本批整合与发表边界。 |
| matched-cubic-complete-response.md | 211 | MF1—MF13 完整数学重建。 |
| review-matched-cubic-complete-response.md | 256 | 完整非作者重建与常数、极限核对。 |
| gaussian-binder-gain-sandwich.md | 311 | GB1—GB24 完整下界与 countable scope。 |
| review-gaussian-binder-gain-sandwich.md | 142 | 独立来源、完整线性减除核对。 |
| binder-only-complete-response.md | 118 | 较早 BF 窗口与后来的 MF / US 关系。 |
| review-batch-13.md | 253 | 完整本批数学整合记录；不继承它对未读祖先的阅读声明。 |
| fixed-odd-positive-source-audit.md | 394 | OP 原稿完整；新 §§4、6 另列独审。 |
| review-positive-source-combinations.md | 178 | peer 非作者新组合复核的实际范围。 |
| review-native-binder-floor.md | 248 | IN23—IN25、finite law 与固定 R 极限核对。 |
| uniform-strength-binder-characterization.md | 119 | US1—US9、全小强度 supremum / schedule 量词。 |
| review-uniform-strength-binder-characterization.md | 140 | 完整非作者复核与来源角色。 |
| native-capacity-progress.md | 472 | PC1—PC30 三项结果全文。 |
| review-native-capacity-progress.md | 143 | Gate、optimal capacity 与 floor 的完整审查。 |

README.md 的完整 283 LF snapshot 已验身份，实际只读 1—43 LF 的当前批导航；status.md 的完整 1538 LF snapshot 已验身份，实际读 1—33、1449—1538 LF，后段是全部本批 §§48—54。没有把两份导航的全字节保存误写为全文数学阅读。

本次没有完整重读其余旧 pure-noise posterior PC / PT / SW 原稿、工具审稿、所有祖先 BQ / NA / native path 文件或 SO 作者原稿；没有运行任何 peer checker。WF 审稿中此前已完整读的 FO、MG 与相关必要 review 保留那次准确记录，不把过往阅读改成本批 fresh reading。新增 OP 审稿明确列出外部 primary 输入与未重读范围。

RP 作者与 UE target-support 思路参与者是我的真实角色；不以此身份提供独立 UE 审查。我未参与被接入的 3.3.4 本批数学或专门审稿。Root 于本次工作期间报告本 unit batch 49 已发布到 be8662c23dbeedba636d306c348553edc22e64d7，parent 为本次 peer checkpoint；本文只将这作为 root-reported publication context，没有自行复核该 49 全树。所有本文使用的 RP / WF frozen 原稿身份另在 source ledger 绑定，UE 不是本文前提。

本次新写仅是本目录的 intake、OP 独立审稿与身份元数据。源文件在读取后逐字保持不变，GitHub 调用为只读。本批结果据此可被 unit 3.3.3 按准确范围接续，而不是把 peer 的名字、文章标题、接受状态或条件结论作为原问题已经解决的证据。
