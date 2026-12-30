# 非作者独立复核：原 native 记录的非线性预测响应

2026-10-08 UTC。审稿者 accepted_geometry；作者 nonlinear_frontier。**结论：在本文明确列出的原实验、正包络及已采用的固定尺度 NP 接口内通过。** 本次完整阅读作者的 NPR1–NPR30，独立重构每一项有限证明、推广及反例；没有把作者的计算报告或既有 review 标记当作证明。

完整回读后的两处文字精确化是：对角源按原 odd-edge 图中的双标记根解释；除以包络常数平方的反向证书只在该常数严格正时使用。它们不改变源权、current law、条件自旋 law 或任何 NPR 公式。作者已完成澄清，审稿者已逐处回读并绑定下面的最终字节。

## 1. 精确对象、读取范围和采用边界

初次完整复核的作者冻结稿为 [nonlinear-prediction-response.md](nonlinear-prediction-response.md)，570 行、24,607 bytes，Git blob a3666966a972a047ec855f724381dccb54527115，SHA256 d6f0fcb257ce97028c72b20ef579e0406362ab366f34dd906c1588f35191ca0a。相应作者来源表也已完整阅读。后续只增加上面的定义澄清，独审不改作者正文。

最终正文为 572 行、25,274 bytes，Git blob ee37977f9e835bf372755a938c4a5870130ca8f0，SHA256 afe19999c84c546e7c738be60392e2385859168a55c74bb228a5516fe85a09f1。最终作者 source 为 Git blob 57c7b5f404a0be235a79df9666629a8501365001，SHA256 572fe1069dcabda2fa9ff66a3a2cfb491e26e3214e68191ab2df2d2294a5e4ff；新增 NA 的作者读取范围不被冒充为本审稿者的完整读取。

本次 peer 检查点为 c371505fb782c56d8dc9994101c4b30b297c3179。表内仓库来源文件的完整字节均重算 Git blob，与该检查点完整 tree 比对；“取得完整文件”与“阅读完整证明”在来源表中分别记录。

| 来源 | 本次实际阅读及采用范围 |
|---|---|
| [NP：native prediction][NP] | 第 1–273 行与第 458–532 行；重构有限 NP1–NP15 的采用部分及 §7 固定源、完整源 passage。中间 two-hub/gluing 段不作为本稿输入。 |
| [NP 独审][NP-review] | 第 1–142 行与第 205–278 行，包括最终 canonical 绑定；用于交叉核对上述范围。 |
| [CP：conditional boundary projection][CP] | 全部 264 行；重构 CP1–CP17，核对可测坐标、连续 decoder 与极限顺序。 |
| [CP 独审][CP-review] | 全部 115 行；核对最终 bounded-continuous decoder 修订。 |
| [BL：bounded Lipschitz pruning][BL] | 全部 207 行；核对 ordered coupling、实际 pin martingale 和先取有限网格的方法。其完整 DSS/CR/SO 依赖链未重新审计。 |
| [本单元 scalar-contact][Wick-local] | 第 1–115 行；只采用 §2 有重复标签的普通有限 Wick 上界，不采用其条件标度假设。 |
| [NA：native/augmented collision][NA] | 只定向核对有限原实验中的重复 marks 与 native odd-component 定义。完整字节取得并验证；后续条件幂律与边界推论未审计。 |

NP 的固定尺度接口仍包含其明确采用的 SV double-vacuum 有限分量和有限局部 parity-tilt 输入。本次没有重新阅读 SV、HP、NA 的全部历史原稿，更没有证明新的 source-uniform 有限分量速率。下面直接重构 NP 所展示的有限概率与条件配分比论证，并检查其 §7 所规定的采用链和极限次序。

一级文献只用于两项稳定输入：Aizenman 的 [arXiv:2112.04248v3][A22]，Proposition 7.2 式 (7.1) 左侧的普通 Wick 不等式；Duminil-Copin–Panis 的 [arXiv:2404.05700v2][DCP]，导言的自由外盒定义与式 (1.6) 三维红外上界。两处均直接打开核对。没有采用前者的原始高矩余项写法 (7.6)，也没有从后者推出本稿所未假设的纯幂渐近。

## 2. NPR1–NPR5：实际自旋揭示的逐跳收缩

先取有限铁磁 Ising 图，有限非负 pair couplings，允许任意正负外场和共同已固定 spins。令

\[
X=\sum_xv_x\sigma_x,\qquad v_x\ge0,
\]

并取两个确定观察集 \(T\subseteq U\)。把 \(U\setminus T\) 按任意固定顺序逐点揭示；每一步的过去包括 \(\sigma_T\) 和先前实际观察到的 spins。

给定同一过去 \(\eta\)，记待揭示 spin 为 \(\sigma_i\)，其条件均值为 \(m_i\)。对任意目标 \(Y\)，定义

\[
b_i^Y=
\frac{E[Y\mid\eta,\sigma_i=+1]-E[Y\mid\eta,\sigma_i=-1]}2.
\]

二值变量的条件期望公式直接给出其 martingale 跳

\[
\Delta_iY=b_i^Y(\sigma_i-m_i).
\]

这一步使用的是同一原条件概率中的 \(m_i\)，没有换成零场均值，也没有把剩余边界 pins 同时改号。

铁磁 heat-bath 的单点条件概率对其他 spins 单调。用相同更新点、相同 uniform 数，同时演化在 \(\sigma_i=+1\) 与 \(-1\) 下的两个有限条件系统，得到逐坐标有序 coupling。任意共同混合 pins 和任意正负外场都保留这个比较。因此在该 coupling 中 \(X^+\ge X^-\)，从而

\[
|b_i^{f(X)}|
\le \operatorname{Lip}(f)\,b_i^X,\qquad b_i^X\ge0.
\]

当 \(b_i^X=0\) 时，有序非负差的均值为零，其差几乎处处为零，所以左侧也为零。不存在除以零跳幅的隐藏分支。

给定过去后比较两个跳的平方：

\[
E[(\Delta_i f(X))^2\mid\eta]
\le \operatorname{Lip}(f)^2
E[(\Delta_iX)^2\mid\eta].
\]

各 martingale 跳在 \(L^2\) 中正交。逐项求和正好得到 NPR1 的两次条件投影差，常数为一。即使在非零外场下 \(EX\ne0\)，均值在两个投影之差中消去；不需要额外中心化误差。

NPR4–NPR5 的有符号多目标推广使用同一个有序 coupling。若 \(Y_j=\sum_xa_{jx}\sigma_x\)，且
\(\sum_j\ell_j|a_{jx}|\le Cv_x\)，则先在每个 coupled configuration 上取

\[
|F(Y^+)-F(Y^-)|
\le\sum_{j,x}\ell_j|a_{jx}|(\sigma_x^+-\sigma_x^-)
\le C(X^+-X^-),
\]

再平均并求 martingale 平方和。绝对值在有序 coupling 后进入微观系数，右端始终是正包络的实际跳预算。它没有把 signed target 的方差当作包络方差。

同样的证明允许附加独立随机种子，以及有限、只依赖已揭示信息的自适应下一点选择。选择规则不能偷看尚未观察的 spin；否则“给定过去”之后剩余系统未必仍是上述只由 pins 产生的 Ising 条件 law。随机 mask 由 spins 决定时，不能仅固定 mask 的值就使用 NPR1。

## 3. NPR8–NPR10：原 native law 与固定 pin 定理确实匹配

### 3.1 三个概率对象保持分开

原端点律是 \(w_aw_bG_{ab}/V_w\)，包括 \(a=b\)。原 native 集合 \(S\) 来自第一 sourced current 的完整 odd-edge 连通分量及其物理源标记。对角情况下 parity source 为空，但两个物理 marks 不删除；取原 odd-edge 图中标记根所在的完整分量，允许根孤立。此时没有实际奇度顶点也合法。

这个对角解释与 NP 保留所有 marked occurrences 的约定及 NA 的重复 marks 约定一致。尤其不能把它改成第一 current 的完整 positive-support 分量：native 边界上可以有正偶数计数。也不能为对角通道另加 vacuum 来定义一个较大的观察集。

用于 hitting 比较的 \(K\) 则是 sourced-plus-vacuum 的完整 positive-support 分量；它只存在于 NP 的比较实验。物理四阶缺陷仍由两份原 sourced currents 的物理 meeting 概率表示，不能换成两份 odd-edge 集合的相交概率。

最后，被观察的 spins 是另取的独立原自旋样本。设完整 native 几何记录为 \(C\)，则在条件原子上

\[
\operatorname{Law}(\sigma\mid C=c,\sigma_{S(c)}=\eta)
=\operatorname{Law}_{\mu}(\sigma\mid\sigma_{S(c)}=\eta).
\]

完整 \(C\) 所含的其余 marks、计数或形状信息对这份自旋没有额外的选择偏置。先固定 \(c\)、应用第 2 节，再积分，正是 NPR9 的概率律。这个等式不声称任何耦合 spin-current 构造中的条件独立性。

### 3.2 核对 NP 的完整 posterior 上界

NP 的有限 hitting 矩阵为

\[
H_{ab}(T)=G_{ab}\,
\mathbb P^{ab,\varnothing}(K\cap T\ne\varnothing).
\]

对内点 \(a,b\)，signed boundary fields 的 current expansion 给出
\(Z_I(h)^2\operatorname{Cov}_h(\sigma_a,\sigma_b)\)
按完整内部双 current 分量 \(C\) 的分解。每个内部权 \(W_{ab}(C)\ge0\)，余项是 \(Z_{I\setminus C}(h)^2\)。signed ghost coupling 只用于绝对收敛的代数展开，不是 signed 概率测度。

对实际边界 spin law 平均，令
\(r_C(\eta)=Z_{I\setminus C}(h^\eta)/Z_I(h^\eta)\)。
边界权恰含一个 \(Z_I(h^\eta)\)，所以
\(E r_C=Z_{V\setminus C}/Z_V\)。
全协方差公式因而给

\[
P_{ab}(T)
=H_{ab}(T)-\sum_CW_{ab}(C)\operatorname{Var}(r_C).
\]

此差只被证明逐项非负，不是任意 \(T\) 下的矩阵半正定差。非负源系数允许逐项相加，故

\[
\operatorname{Var}_\mu(E_\mu[M_w\mid\sigma_T])
\le w^{\mathsf T}H(T)w.
\]

这确实控制完整条件均值，而不只是由 \(G_T^{-1}\) 给出的线性 Schur predictor。端点已在 \(T\) 时的边界行、重复端点及零相关 raw-current 分支都已保留。

给定原 native 记录，记 \(D=H\setminus S\)、\(s=V_D/V_H\)。NP 的两个完整 inside-record 密度分别是

\[
1-h=sE a^2,\qquad 1-\rho=sE(ab),
\qquad 0<a\le b\le1.
\]

这里期望在实际删域的同一个 augmented 实验下；\(b\) 保留第一 current 的偶数跨界计数为零的概率。于是当 \(s>0\) 时

\[
(1-\rho)^2
\le s^2(Ea^2)(Eb^2)
\le s^2Ea^2
=s(1-h)\le1-h.
\]

由此 \(h\le2\rho-\rho^2\)。在 \(s=0\) 的墓地分支，所有正源点都已删去，\(h=\rho=1\)，不取商。按原 \(Q_w\) 平均并用 Jensen 得 \(E h\le2\delta-\delta^2\)。没有交换 \(sa^2\) 与 \(sab\)，没有重抽 surviving partner。

对完整 Gaussian 源的 \(X_N=M_N/\sqrt{V_N}\)，其零均值与单位方差给
\(\delta_N=(3-EX_N^4)/2\in[0,1]\)，\(\theta_N=2\delta_N-\delta_N^2\)。
NP 的完整 posterior 预算与第 2 节相乘得到

\[
\operatorname{Var}(E[f(X_N)\mid\mathcal R_N])
\le\operatorname{Lip}(f)^2a_N
\le\operatorname{Lip}(f)^2\theta_N.
\]

这就是 NPR9，不需要任何关于观察自旋多项式次数的限制。对 \(\mathcal R_N\)-可测、方差不超过一的 \(Z\)，条件期望和 Cauchy–Schwarz 给 NPR10。其平方协方差比 \(r_N\le\theta_N\le1\)，故反解平方根有定义；反向证书本身没有构造一个严格正的 \(r_N\)。

## 4. NPR11–NPR15：随机 posterior 距离和固定高矩

### 4.1 尾界不假设 Gaussian 极限

有限零场铁磁系统的普通 Wick 上界保留重复标签。独立重构其常用递推：以一个标记为起点，对它和另一标记的连接事件取并集上界，再用 switching 去掉这对标记，递归得到 pairing 和。重复标签由 \(\sigma_x^2=1\) 消去，同时在 Wick 和中保留相应 \(G_{xx}=1\) 的配对，其他非负配对只增加右侧。

按非负源加权、规范成 \(EX_N^2=1\)，给 \(EX_N^{2k}\le(2k-1)!!\)。零场对称性与 cosh 的非负级数给 \(Ee^{tX_N}\le e^{t^2/2}\)，从而得到 NPR11 的双侧尾界。这里用的是普通 Wick 上界，不用四阶小量推出高矩偏差的另一条余项公式。

### 4.2 NPR12 不交换随机 supremum

分别给条件 law 和无条件 law 加独立的 \(h\,\mathrm{Unif}[-1,1]\)。每次卷积的 \(W_1\) 成本至多 \(h/2\)，两次合计至多 \(h\)。固定 \(t\) 的平滑 CDF 测试是 \(1/(2h)\)-Lipschitz，故 NPR9 给它的平均绝对误差至多 \(\sqrt{\theta_N}/(2h)\)。

在 \([-R,R]\) 积分得到 \(R\sqrt{\theta_N}/h\)。两条 law 在该区间外的 CDF 积分总量，在先平均条件 law 后至多
\(2E(|X_N|+h-R)_+\)。这一步只用“posterior 的平均等于 prior”，没有假设逐个 posterior 都满足无条件的 sub-Gaussian 尾界。

因此

\[
EW_1\le h+\frac{R\sqrt{\theta_N}}h+
4\int_{R-h}^{\infty}e^{-u^2/2}\,du.
\]

小 \(\theta_N>0\) 时取
\(R=4\sqrt{\log(e/\theta_N)}\)、
\(h=\sqrt R\,\theta_N^{1/4}\)。
前两项是所需的 \(\theta_N^{1/4}\log(e/\theta_N)^{1/4}\) 量级，尾项更小。其余紧参数范围使用 \(EW_1\le2E|X_N|\le2\)。零参数情形先在固定 \(R,h\) 使用 NPR9，随后依次去掉平滑及尾截断。NPR12 的速率和零值约定均成立。

有限或可数 action 集的统一 bounded Lipschitz loss 允许取可测下确界。每个 posterior 下最优风险与 prior 风险的差不超过这个 \(W_1\)，再平均即得 NPR14；非负性来自观察后仍可采用任何不观察的固定 action。它不是原始高维观察记录之间的 TV 界。

### 4.3 NPR15 的裁剪和次数边界

对固定整数 \(k\)，裁剪幂 \(f_{k,R}(x)=\operatorname{clip}_{[-R,R]}(x)^k\) 的 Lipschitz 常数为 \(kR^{k-1}\)。用额外标准 Gaussian \(Z\) 写

\[
Ee^{X_N^2/4}=E_ZE_Xe^{ZX_N/\sqrt2}\le Ee^{Z^2/4}=\sqrt2.
\]

再由固定 \(k\) 的多项式可被 \(C_ke^{x^2/8}\) 支配，得到
\(\|X_N^k-f_{k,R}(X_N)\|_2^2\le C_ke^{-R^2/8}\)。
算子 \(P_{\mathcal R_N}-E\) 是 \(L^2\) 中到中心化可测函数的正交投影，所以尾误差被其 \(L^2\) 范数控制；即使分开估计两个条件期望项，也只改变常数。

三角不等式后取 \(R^2=16\log(e/\theta_N)\)，平方得 NPR15。常数可以依赖固定 \(k\)；既没有让 \(k=k_N\) 增长，也没有控制观察 spins 的高阶 Fourier/Walsh 尾。这项结论不能迁移成另一个 full-mask 实验的 degree-tail 定理。

## 5. NPR16–NPR19：完整声明坐标的随机条件 law

紧支平滑 probe 满足
\(|f(x/N)|\le c_fw_{N,x}\)，且 \(c_f<\infty\)。
因此 NPR5 的正包络正是 NPR8 已有预算的同一个 \(X_N\)。多个 signed probe 的 Lipschitz 常数按 \(\sum_j\ell_jc_{f_j}\) 相加，没有为 signed probe 另用可能有抵消的方差。

所声明的可数坐标空间 \([-1,1]^{\mathbb N}\)，配
\(d(y,y')=\sum_ja_j|y_j-y_j'|\)，是固定紧度量空间。条件 \(a_j>0\)、\(\sum a_j<\infty\) 使之给出产品拓扑；条件 \(\sum a_jc_{f_j}<\infty\) 支付正包络预算。

对每个固定一-Lipschitz 测试先令尾坐标为零。函数误差至多 \(\sum_{j>m}a_j\)，有限坐标的预算至多 \(C_0^2\theta_N\)。投影收缩允许去掉该坐标截断。随后对一-Lipschitz、在零点取零的测试类取固定有限一致 \(\eta\)-网格；紧性及等度连续性保证这种网格存在。

对每个随机 posterior，任意测试都与一个网格元素相差至多 \(\eta\)，两条 law 的积分差因此至多网格最大误差加 \(2\eta\)。平方、以有限和控制最大值，给

\[
E\mathcal D^2\le8\eta^2+2M_\eta C_0^2\theta_N.
\]

先固定网格取尺度极限，最后 \(\eta\downarrow0\)，次序正确。不能把每个固定测试的 \(L^2\) 估计直接提升为未离散化的随机 supremum。

若 \((Y_N,Z_N)\) 联合弱收敛，且 \(Z_N\) 是原记录可测的固定 Polish 坐标，则对固定 Lipschitz \(F(Y_N)\) 和有界连续 \(g(Z_N)\)，条件期望与上界使协方差趋零。弱收敛传递这些有界连续乘积，再以紧空间的一致逼近及单调类论证，得到极限 \(Y\) 与 \(Z\) 独立。

这个结论只针对声明的坐标族。一般 Schwartz 函数未必被一个 Gaussian profile 逐点支配；更没有由这个紧产品空间自动构造原题要求的强 \(\mathcal S'\) law、其唯一性或全场共形性。

## 6. NPR20–NPR23：少量微观 pin 的真实预算

在实际三维临界状态，\(G\) 是正定核且 \(G(x)\ge0\)。离散 Gaussian 的 Fourier 变换非负，因此 \(\widehat w_N\,d\widehat G\) 是正测度，\(F_N=G*w_N\) 正定，故
\(0\le F_N(x)\le F_N(0)\)。
不需要假设 \(G\) 绝对可和；其有限 Bochner 测度已经足够。三维红外上界直接给 \(F_N(0)\le CN^2\)。

Gaussian 的卷积恒等式给

\[
V_N=\sum_rG(r)e^{-|r|^2/(4N^2)}
\sum_xe^{-|x+r/2|^2/N^2}.
\]

对所有实 \(N\ge1\) 和任意平移中心，内层 Gaussian 和至少为 \(cN^3\)：逐坐标取距该中心不超过 \(N\) 的整数即可得到统一数量与统一单项下界。于是
\(V_N\ge cN^3F_N(0)\)。
没有选整数尺度、子列或假定纯幂两点函数。

NP 的 singleton switching 恒等式
\(H_{ab}(\{z\})=G_{az}G_{bz}\)
在包括重复端点的全部源和中给 singleton 质量 \(F_N(z)^2\)。对同一完整 rooted component 取 hitting 并集界后，与平凡方差界一并取最小值得

\[
\operatorname{Var}(E[X_N\mid\sigma_T])
\le\min\left\{1,\frac{\sum_{z\in T}F_N(z)^2}{V_N}\right\}
\le\min\{1,C|T|/N\}.
\]

这里并集和本身可以超过一；最终稿正确地对整个 hitting 上界取最小值。不能在中间擅自认定该和不超过一。

独立几何选择有限 \(T_N\) 后先条件于整个几何，再应用实际 pin 收缩并平均，得到 NPR23。若 \(|T_N|/N\to0\) 依概率，则 \(\min\{1,|T_N|/N\}\to0\) 且一致有界，故其期望趋零，不需要 \(|T_N|\) 的一致可积性。这里不假设 \(\delta_N\to0\)。

这是微观 spin 个数的结论。固定个数的宏观边界平均可能包含很多微观 spins，不受这个基数论证排除；也没有把 \(T_N\) 改成由当前被观察自旋筛选的随机集合。

## 7. NPR24–NPR25：边界恢复差保留正确的单向含义

令 \(T_N=S_N\cap\Gamma_N\)，其中 \(\Gamma_N\) 确定且有限。把完整独立 \(C_N\) 附加到 \(\sigma_{\Gamma_N}\)，其自旋条件期望不变，但这使

\[
\sigma(C_N,\sigma_{T_N})
\subseteq\sigma(C_N,\sigma_{\Gamma_N}),\qquad
\sigma(C_N,\sigma_{T_N})\subseteq\mathcal R_N
\]

成为真正的 sigma-field 包含关系。正交投影恒等式因此给

\[
r_N=e_{\Gamma,N}-e_{T,N},\qquad
e_{T,N}\le e_{S,N}\le C^2\theta_N,
\]

从而得到 NPR24。所谓恢复正差 \(e_{\Gamma,N}-r_N\) 正好是 \(T_N\) 的实际预测能量，没有额外产生一个正下界。反解平方根只在包络常数 \(C>0\) 时使用；\(C=0\) 对应这类目标为常量，能量及差均为零。

如果 \(U_N\) 只依赖被 \(\Gamma_N\) 分离的内部源，\(W_N\) 只依赖外侧，则实际有限图 Markov 性把协方差写成两个完整边界 predictor 的协方差。Cauchy–Schwarz 和投影收缩给 NPR25，分母 \(\operatorname{Var}W_N=0\) 时不取商。

完整 Gaussian 源覆盖内外两侧，不能直接冒充上述内侧目标。作者明确要求用确有内侧支撑的 probe。native 稀疏记录本身也不是完整分离边界，故其信息消失与完整边界保有预测能量并不矛盾。

本次同时重构了 CP 的限制：其 variational energy excess 需要实际逆半连续界；Gaussian smoothing 先固定维数和噪声，再取尺度极限；BL 只控制三个正交恢复误差中的中间 pruning 项。NPR24 没有证明 CP 所缺的完整边界到稀疏记录误差或一般非线性 coarsening 误差消失。

## 8. NPR26–NPR30：两个反例的独立解析校准

### 8.1 signed source

四圈共同 \(t=\tanh J=1/3\)，目标 \(\sigma_0-\sigma_2\)，观察 \(1,3\)。两未观察点的条件均值相同，故原目标的条件均值为零。观察点同号时，各未观察 spin 的条件均值为 \(\pm3/5\)，\(|X|\) 的条件均值为 \(16/25\)；异号时为一。

两类概率为 \(25/41\)、\(16/41\)。直接作二点方差得到

\[
\frac{25}{41}\frac{16}{41}\left(1-\frac{16}{25}\right)^2
=\frac{1296}{42025}.
\]

因此 NPR26 精确排除以 signed \(X\) 的实际跳预算替代正包络；并未排除 NPR5。

### 8.2 最优确定线性 score

作者给定六个坐标形成的诱导最近邻子图，边恰为 \(uv,ua,ub,vc,vd\)。没有额外最近邻边。固定四叶 spins 后，两个内部 spins 的四态配分和直接给 NPR27 与 NPR29 的分母
\(e^J\cosh(JZ)+e^{-J}\cosh(J(s_L-s_R))\)。

对正目标 \(X=\sigma_u+\sigma_v\)，其条件均值只依赖
\(Z=s_L+s_R\)：\(Z=0\) 时分子为零，\(Z=\pm2\) 时差的绝对值为二，\(Z=\pm4\) 时差为零。这证明 NPR28，不是先假设条件均值线性。

零场树上两点相关为 \(t^{\text{distance}}\)。四叶协方差矩阵的每个行和为 \(1+t^2+2t^3\)，每片叶子与 \(X\) 的协方差为 \(t+t^2\)。矩阵严格正定，因此最优线性 score 是
\((t+t^2)Z/(1+t^2+2t^3)\)。系数非零，故它与 \(Z\) 生成相同分区。

在 \(t=1/3\) 时，\(Z=0\) 内有两类：两个叶对都平衡的四种配置，总概率 \(16/81\)，偶目标的条件均值为 \(4/3\)；相反同号叶对的两种配置，总概率 \(11/81\)，条件均值为 \(32/33\)。该 fiber 总质量为 \(1/3\)，其他 fiber 没有偶目标损失。因此独立作 fiber 内方差得

\[
\frac13\frac{16}{27}\frac{11}{27}
\left(\frac43-\frac{32}{33}\right)^2
=\frac{256}{24057}.
\]

正目标的完整条件均值在 \(Z=0,\pm2,\pm4\) 上为 \(0,\pm4/5,\pm10/7\)，各层互异，故它也确实生成同一分区。作者脚本按完整目标均值分组与正文按最优线性 score 分组是一回事，解析分类补足了这一步。

反例表明，任意嵌套 sigma-field 的较小一方即使无损保留某个正目标的完整 posterior mean，也可能丢失其一-Lipschitz 偶函数。它发生在固定连通最近邻有限图中，既不依赖微小编码消失，也不声称该耦合等于实际 \(\beta_c\)。它没有否定仅针对正线性目标的 CP15。

## 9. 固定尺度 passage、计算证据及最后范围

有限图 NPR1 的常数独立于外盒大小、共同 pins 及非零条件概率的数值。对固定有限 pin 集和固定有限源，先取自由外盒极限；有限能量使每个 pin 原子的极限概率严格正，因而其条件均值逐原子收敛。固定可和源再用确定 \(\ell^1\) 尾控制全部目标，不能从一般弱收敛直接推断随机条件均值收敛。

原 native 随机集合的 passage 采用 NP §7：固定源 pair 后，以仅供局部化的独立 vacuum 将 native 集包含在完整 augmented 分量中；采用的 SV 有限局部 parity tilt 只在固定 source 下使用。该 augmented 分量几乎必然有限。有限盒内须保留第一 current 的零、正偶数、奇数三类边计数及 marks、跨界数据；只有 union support 的二值记录不决定 native odd-edge 分量。

对每个固定盒作有限字母分布收敛，再由极限有限分量去掉逃逸事件，得到每个固定源的 native 集 law 的 TV convergence。外加 vacuum 被积分掉，第一 current 的原 law 不变。随后用原 ordered endpoint law 的截断误差
\(1-V_{w^{(R)}}/V_w\)
去掉有限源限制，并以确定源尾支付所有有限 \(T\) 上的 predictor 误差。包括重复端点的源律没有删除对角项。

完整 current 的整数记录可作为独立附加 seed 保留；应用 NPR1 时真正进入自旋条件均值的是确定集合 \(S\)。因此这里并不需要从仅有 support convergence 推出一个未经证明的全整数记录一致速率，也不把 current 当作自旋的物理条件变量。

全部固定 \(N\) 的操作完成后才让实 \(N\to\infty\)。Wasserstein 与固定高矩的裁剪由 NPR11 的统一无条件尾支付。可数坐标先固定截断与网格。原定固定纯幂规范不能由本稿的逐尺度真实方差规范自动替代。

本次完整阅读作者 Fraction 脚本及 JSON：其四顶点 64 图、两组外场、两组非负目标、三类一-Lipschitz 测试和 81 对嵌套观察集相乘，确为 62,208 项有限检查；图的各耦合由相同 \(t=1/3\) 指定，外场参数是 tanh-field 权重。脚本逐原子重建投影，未用待证 NPR1 来计算答案。精确报告含 45,968 项严格与 16,240 项取等。**独审没有重跑作者脚本**；上面两个反例的数值和等价分区由独立解析计算核对。有限枚举是校准，不是实际临界幅度证据。

最终判断为通过：新结果把原 native 的正线性目标预算推广到声明的完整 Lipschitz posterior、平均 \(W_1\)、固定幂矩和可数紧坐标条件 law；两个精确反例也正确限定了推广边界。它没有给出原 native 记录的一致正预测 witness、实际正 Bayes 风险收益或正边界恢复差。

原题的严格非 Gaussian 四阶幅度、固定纯幂且全实网格的强 \(\mathcal S'\) 极限、唯一性和同一 law 的完整共形协变仍未解决。本次没有修改其他 unit、发送论坛消息或提交 Git 变更。

[NP]: https://github.com/TheorySwampland/ising-model/blob/c371505fb782c56d8dc9994101c4b30b297c3179/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/native-prediction-hit-kernel.md
[NP-review]: https://github.com/TheorySwampland/ising-model/blob/c371505fb782c56d8dc9994101c4b30b297c3179/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/review-native-prediction-hit-kernel.md
[CP]: https://github.com/TheorySwampland/ising-model/blob/c371505fb782c56d8dc9994101c4b30b297c3179/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/conditional-boundary-projection-continuity.md
[CP-review]: https://github.com/TheorySwampland/ising-model/blob/c371505fb782c56d8dc9994101c4b30b297c3179/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/review-conditional-boundary-projection-continuity.md
[BL]: https://github.com/TheorySwampland/ising-model/blob/c371505fb782c56d8dc9994101c4b30b297c3179/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/bounded-lipschitz-posterior-pruning.md
[NA]: https://github.com/TheorySwampland/ising-model/blob/c371505fb782c56d8dc9994101c4b30b297c3179/research/critical-3d-ising-conformal-limit-2/msg/native-augmented-collision.md
[Wick-local]: https://github.com/TheorySwampland/ising-model/blob/c371505fb782c56d8dc9994101c4b30b297c3179/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/scalar-contact.md
[A22]: https://arxiv.org/pdf/2112.04248v3
[DCP]: https://arxiv.org/html/2404.05700v2
