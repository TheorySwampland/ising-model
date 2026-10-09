# 第十批 magnetic-scale-10 非作者全文审查

Unit：Ising 3.3.9。审查者：cycle_scale。作者：patch_response。日期：2026-10-09 UTC。

## 1. 判定、对象与读取范围

**判定：数学 PASS，无修订请求。**

已在作者正式冻结后全文阅读正文与 handoff，独立重构全部新证明，特别核对了原方差与 patch 自方差之间的换元、逆 crossing 的上下界、完整加权零点谱的两个尾积分端点，以及真实有限高耦合链的复场校准。没有修改作者的两个文件；没有复跑任何旧探针，也没有运行新的数值或有限图枚举。只用 uv run 做了文件身份核对。

被审对象的实际本地身份与作者交接完全相符：

| 文件 | 字节 / LF | SHA256 | Git blob |
|---|---:|---|---|
| work/magnetic-scale-10.md | 24,059 / 384 | da9b0fb8d5d3b24b631ff8999ac02b56c591203ebde1bf9f92a325c2a9cc4445 | 6ea0035516a3711a4d1861556b1c0709b2a3ad57 |
| msg/magnetic-scale-10.md | 13,675 / 88 | 6ebc7a955f2a8442f139ad5e3fb258b3070dcef10e0afeb923e789b610d774b5 | 2d0fab3d727656793e0a7a44592a166223161e3f |

本审票认可的是上述版本中的数学结论及其限定范围。原 critical continuity、正源 Lee–Yang、GKS/GHS 和既有原源方差比较作为本 unit 已保留的接口使用；没有把本票写成这些经典原始论文的再次全篇审计。正文中的 3.3.6 / 3.3.8 归属由作者交接记录其实际读取范围；新公式在被审正文中自含推导，审查不依赖那些 peer 稿未读部分的结论。没有新增其他 unit 的数学采用。

## 2. 固定实际源、整个函数与零点规范

正文先固定非负非零 \(\ell^1\) 源，令
\[
W=\sum_xw_x,\quad A=\|w\|_\infty,\quad
V=E_{\mu_{\beta_c}^{\mathrm f}}M^2,\quad
q=V/W^2,\quad a=AW/V.
\]
整体乘正数不改变 \(q,a\)，这一规范不变性正确。\(V>0\) 由正源与 GKS 得到，\(V\le W^2\) 由确定界得到。实际 patch 源是同一权重限制，且只在 \(r=v_S/V\ge\eta>0\) 的类中作结论；GKS 给 \(r\le1\)。

完整核查 MS10.8–MS10.12：

1. 有限图的零权 spectator 先用正权逼近。正源 Lee–Yang 在开半平面无零，实轴正值排除 Hurwitz 的恒零分支。随后保持源固定作 free outer-volume 极限，再作 \(\ell^1\) 源尾截断；每一步均局部一致收敛整个函数。
2. 最终固定源满足 \(|M|\le W\)，所以 raw 整个函数仍是指数型至多 \(W\)。在 Hadamard 分解中成对合并 \(\pm i y_j\) 的一次规范因子，不能留下二次 Gaussian 因子；偶性去掉一次指数因子，原点处取值一固定常数。这里确实是在固定源极限后利用类型界，没有把这个结论越过 growing-source 极限。
3. 若整个函数没有零，则相同分解与偶性使它恒为一，与正方差冲突。零点不在原点且无有限聚点，故首个正虚零存在。所有乘积按重数计，\(\sum y_j^{-2}<\infty\) 支付所用展开。

关键换元必须保留 \(r\)：
\[
\lambda_j=\frac1{Vy_j^2}=\frac r{\rho_j^2},
\qquad \rho_j=\sqrt{v_S}\,y_j.
\]
因此
\[
\sum_j\lambda_j=r/2,\qquad
6\sum_j\lambda_j^2=r^2\delta_S,
\qquad
\mu_S=2\sum_j\rho_j^{-2}\delta_{\rho_j}
\]
确是概率测度，且
\[
\int\rho^{-2}\,d\mu_S=\delta_S/3,\qquad
\frac{\mathcal M_S(u)}{r u}
=\int\frac1{1+r u^2\rho^{-2}}\,d\mu_S.
\]
我从 \(\log L_S=\sum_j\log(1+\lambda_j u^2)\) 独立展开，得到四阶系数
\(-\frac12\sum_j\lambda_j^2\)，与定义
\(\delta_S=-\kappa_4(M_S)/(2v_S^2)\) 一致。

对最后的积分用凸函数 \(x\mapsto(1+r u^2x)^{-1}\) 作 Jensen，即得
\[
\mathcal M_S(u)/u\ge
r/(1+r u^2\delta_S/3).
\]
\(\delta_S>0\) 来自非空正零谱；\(\delta_S\le1\) 来自 \(E M_S^4\ge v_S^2\)。因而 MS10.8–MS10.12 全部规范与符号正确。它们是旧接口的正确使用，不应再计为新一般 Jensen 定理。

## 3. 真实 homogeneous-field 比较与 critical crossing 前提

MS10.13 比较的是实际 tilted 自旋均值。对 \(u>0\)，每个源场不超过 \(Au/\sqrt V\)；将场升到该值，再加入缺失顶点、正耦合和非负场，用 GKS 作单调比较，并改成 plus boundary 后在固定正场下穷尽。每个原有源点均值遂不超过 \(m(Au/\sqrt V)\)。求和用完整 \(W\)，允许 patch 丢失源点：
\[
0\le\mathcal M_S(u)
\le \frac W{\sqrt V}m(Au/\sqrt V).
\]
固定源的 outer-volume 与源尾极限可在此比较之后进行，故没有对有序压力上界求导的问题，也没有改变随机 patch 的生成法则。

有限 plus boundary 在零场或正场下均可看成非负有效边界场。GHS 对 center mean 关于共同场的二阶导数非正，逐点极限保留凹性；critical continuity 补足 \(h=0\)。故 \(m\) 的递增、凹性以及 \(m(h)/h\) 非增正确。

MS10.19 无需假定无限体积在零处可微。固定 free box 的 center mean 零场值为零，除以 \(h\) 后送 \(h\downarrow0\) 得该 box 的有限 susceptibility；它被 \(m(h)/h\) 支配。随后 GKS 单调穷尽，得到已知发散的无限 critical susceptibility。于是
\(\lim_{h\downarrow0}m(h)/h=\infty\) 的使用合法。

这一步只得到 qualitative divergence / continuity。没有产生三维磁化上 Hölder 指数，也没有从有限体积导数偷换出 joint field/volume 速率。

## 4. 逆 crossing、首零及 quarter-mass

置 \(E=a m(h)/h\)、\(u=h\sqrt V/A\)。结合前两节，在 \(E<r\) 时直接整理得
\[
\delta_S\ge\frac{3(r-E)}{r E u^2}.
\]
另一方面，响应积分的核关于 \(\rho\) 递增，所以
\[
\frac{\rho_1^2}{\rho_1^2+r u^2}
\le\frac{\mathcal M_S(u)}{r u}
\le E/r,
\]
等价于
\[
\rho_1^2\le\frac{r E u^2}{r-E}.
\]
这重构了 MS10.15 的两式。另一个一致性检查是
\(\delta_S/3=\int\rho^{-2}d\mu_S\le\rho_1^{-2}\)，故 deficit 下界本身也给同一首零上界。

对固定 \(E<\eta\)，\(r/(r-E)\) 随 \(r\) 严格递减。因此用 \(\eta\) 代 \(r\) 在整个 retained-patch 类中统一是正确方向。各 \(h\) 的界都成立，取 inf 得 MS10.16–MS10.17，不要求场的极小值实际取得。由任何保留 patch 的 \(\delta_S\le1\) 得每个该上界至少三，故 \(\mathcal B_\eta^2\ge3\)；非空 admissible set 由 \(m(h)\le1\) 支付。

函数 \(a m(h)/h\) 在正半轴连续非增，零端发散、无穷端趋零。因而 MS10.20 定义的首 crossing 是严格正且有限的 bare field，并在该点满足等号。可能的平区不破坏这个结论。

在 \(E=\eta/2\) 处，
\[
\mathcal B_\eta^2\le \eta u^2=\Lambda_\eta.
\]
由响应积分核得到的一般尾界为
\[
\mu_S((R,\infty))
\le (1+r u^2/R^2)\,\mathcal M_S(u)/(r u).
\]
选 \(R^2=2\eta u^2\) 后，其右侧不超过
\(\eta/(2r)+1/4\le3/4\)。所以至少四分之一的完整加权零谱落在半径 \(\sqrt{2\Lambda_\eta}\) 内；这不是仅控制首零的同义改写。

若 \(m_0=m(a)\le\eta/2\)，试探场 \(h_*=2a m_0/\eta\le a\) 给
\(E(h_*)\le\eta/2\)。重新代入后
\[
\Lambda_\eta\le
\eta V A^{-2}(2a m_0/\eta)^2
=4m_0^2/(\eta q),
\]
与 MS10.24 全部常数一致。

最后，
\[
h_\eta\le2a/\eta,\qquad
h_\eta/a=2m(h_\eta)/\eta\longrightarrow0,\qquad
q\Lambda_\eta=\eta(h_\eta/a)^2\longrightarrow0
\]
在 \(a\to0\) 下均有实际依据。由此得到的 \(\delta_S/q\to\infty\) 与
\(\sqrt q\,\rho_1\to0\) 是统一于保留类的结论，不等于 \(\delta_S\) 有固定正下界。

## 5. 完整加权零谱的尾与分数矩

独立重构 MS10.26 时，必须在尾界中选
\[
R=s/\sqrt q,\qquad u=R/\sqrt r.
\]
核的乘数此时恰为二，且
\[
\mu_S((R,\infty))
\le\frac{2W}{R\sqrt{v_S}}m(AR/\sqrt{v_S})
=\frac2{s\sqrt r}m(as/\sqrt r).
\]
递增性及 \(r\ge\eta\) 给正文右侧，再与概率上界一取小值。若误选 \(u=R\)，会丢失正确的 \(r\) 因子；冻结稿没有此问题。

当 \(a\to0\)，每个固定 \(s>0\) 的上界趋零，而统一 domination 是
\(\min\{1,2/(s\sqrt\eta)\}\)。对 \(p s^{p-1}\,ds\)：

- 零端由 \(p>0\) 支付；
- 无穷端由 \(p<1\) 支付。

因此被积尾界本身在该范围可积，且不依赖 patch；用 dominated convergence 得 MS10.27 的 supremum 结论。没有用 thermodynamic Mellin 积分、center average 或 joint-limit 密度定理来替代端点控制。

MS10.28 的显式常数也已完整核算。记
\[
\ell=2m_0/\sqrt\eta,\quad
M_0=2m_0/\eta,\quad C_0=2/\sqrt\eta.
\]
在 \((0,\sqrt\eta]\) 上用 \(\min\{1,\ell/s\}\)，并且 \(\ell\le\sqrt\eta\)，得到
\[
p\int_0^{\sqrt\eta}s^{p-1}\min\{1,\ell/s\}\,ds
=\frac{\ell^p-p\ell(\sqrt\eta)^{p-1}}{1-p}
\le \frac{\ell^p}{1-p}.
\]
在另一端由凹性 \(m(cs)\le c m(s)\) 的相应换元及 \(m\le1\)，尾界为
\(\min\{M_0,C_0/s\}\)。把其积分向零延伸只会增加结果，且
\[
p\int_0^\infty s^{p-1}\min\{M_0,C_0/s\}\,ds
=\frac{C_0^pM_0^{1-p}}{1-p}.
\]
代入两个常数恰给
\[
\frac{2^p\eta^{-p/2}m_0^p+
2\eta^{-1+p/2}m_0^{1-p}}{1-p}.
\]
端点 \(p=1\) 未被这一证明覆盖，冻结稿也没有宣称覆盖。测度始终是以 multiplicity 计的 variance-weighted 零谱，而非无权零点计数。

## 6. 原实尺度与 conditional power 算式

对于固定非零 \(f\ge0\) 的原 compact smooth 源，既有方差与 susceptibility 比较给
\[
A_N\asymp1,\quad W_N\asymp N^3,\quad
V_N\asymp N^3\chi_N,\quad
a_N\asymp\chi_N^{-1},\quad q_N\asymp\chi_N/N^3.
\]
实 \(N\) 的 \(\chi_N\) 与既有 \(\chi_{\lceil N\rceil}\) 版本通过单调性和已审固定比比较相容；不需要只取整数或子序列。原 \(V_N\) 在所有 patch 中保持同一确定分母，保留比例是假设而非 shape/depth 结论。

MS10.31 在固定 normalized amplitude \(t_0\) 处恰是
\(E(A_Nt_0/\sqrt{V_N})\le\eta/2\)，所以确实给
\(\delta_{S,N}\ge3/(\eta t_0^2)\) 与 \(\rho_{1,S,N}^2\le\eta t_0^2\)。
这里的 bare field 随 \(N\) 消失；只知道 \(m(h)\to0\) 不能删去外面的 \(W_N/\sqrt{V_N}\)。

条件假设 \(m(h)\le C h^\alpha\)、\(0<\alpha<1\) 下，解
\(C a h^{\alpha-1}=\eta/2\) 并代回 \(\eta Vh^2/A^2\)，得到
\[
\Lambda_\eta\le
\left[
2C\eta^{-(1+\alpha)/2}
A^\alpha W/V^{(1+\alpha)/2}
\right]^{2/(1-\alpha)}.
\]
MS10.32 的 \(A,V,\eta\) 幂次无误。该式需要独立 magnetic upper input 和 source variance input 两者，不能只用指数名称。

对正文明确标成 hypothetical 的匹配幂，
\[
a_N\asymp N^{-(3-2\Delta)},\quad
h_\eta(a_N)\asymp N^{-(3-\Delta)},\quad
\Lambda_\eta\asymp1,
\]
而 one-value proxy 的剩余幂是
\[
\Delta-\Delta(3-2\Delta)/(3-\Delta)
=\Delta^2/(3-\Delta)>0.
\]
所以 MS10.33 对真实优化与只看 \(m(a_N)\) 之间尺度损失的说明准确，并未证明任一原 critical exponent。

## 7. 真实有限高耦合链校准

这部分是本审票重点，以下证明直接由所给图重构。

### 7.1 图计数与有限耦合误差

\(B=L^2\) 条链，每条 \(k=L^2\) 个顶点、\(k-1\) 条边；另有
\(I=L^5\) 个孤立自旋。所有源权为一，所以
\[
W=Bk+I=L^4(L+1),\quad
V^*=Bk^2+I=L^5(L+1),\quad
a^*=1/L,\quad q^*=[L^3(L+1)]^{-1}.
\]
锁定法则是相互独立的 weighted Rademacher 之和，故
\[
\delta^*=(Bk^4+I)/(Bk^2+I)^2\asymp L^{-2}.
\]
冻结稿的 \(k\) 始终是顶点数，没有把边数当顶点数。

自由链的 root sign 为公平独立符号，各 bond product 相互独立，并有
\[
\mathbb P(\tau_e=-1)=(1-\tanh J)/2\le e^{-2J}.
\]
把每条真实链与其 root 全锁定版本耦合，坏事件是至少一条链有负 bond；其概率至多
\(B(k-1)e^{-2L^4}\le L^4e^{-2L^4}\)。坏事件外两个磁化完全相同，且两者绝对值均不超过 \(W\)。因此正文给的 \(2W^2p_L\)、\(2W^4p_L\) 矩误差是有效上界。

四阶 deficit 的差还包含 \(3(V^2-(V^*)^2)\)，同样由上述二阶误差与 \(V,V^*\le W^2\) 控制。所有误差在除以所需 \(V^2\) 以及与 \(L^{-2}\) 比较后仍是 superpolynomially small。因此真实有限耦合量满足 \(V/V^*\to1\)、\(a\sim L^{-1}\)、\(q\sim L^{-4}\)、\(\delta\sim L^{-2}\)，无需把 \(J=\infty\) 当成真正的有限模型。

### 7.2 同一个实际总响应 majorant

在 homogeneous \(h\ge0\) 下将所有链耦合增加到锁定极限，GKS 支付
\[
\langle M_L\rangle_h/W_L
\le [Bk\tanh(kh)+I\tanh h]/(Bk+I).
\]
链的源质量比例为 \(1/(L+1)\le1/L\)，所以右侧至多
\[
\tanh h+L^{-1}\min\{1,L^2h\}
\le\tanh h+\sqrt h.
\]
最后一步由 \(\min\{L^{-1},Lh\}\le\sqrt h\) 直接给出。总均值本来不超过一，故
\(F(h)=\min\{1,\tanh h+\sqrt h\}\) 是合法统一 majorant。它递增、连续、凹，且 \(F(h)/h\to\infty\)；截平后的导数从非负降到零，不破坏凹性。

任意 induced patch 的非负总响应由加顶点、边和场的 GKS 比较不超过完整图总响应，因此统一界使用完整 \(W_LF(h)\) 对所有 retained patches 仍成立。这个论证没有要求每个链顶点的均值不超过 \(F(h)\)：那种点态断言事实上远强于这里所证。冻结稿明确区分了两者，scalar 零谱证明需要的正是该实际总响应界。

### 7.3 Gaussian entire 极限与首零

在锁定法则中，各 normalized Rademacher 权重的最大值是
\(k/\sqrt{V^*}=O(L^{-1})\)，平方和一、四次方和 \(O(L^{-2})\)。在任意固定复盘内用 \(\log\cosh \zeta=\zeta^2/2+O(\zeta^4)\)，确得
\[
E e^{zM_L^*/\sqrt{V_L^*}}\longrightarrow e^{z^2/2}
\]
局部一致。没有只证明实轴 CLT 然后未经论证就声称 entire 收敛。

真实与锁定 mgf 的差在固定复盘内至多
\[
2p_L e^{C W_L/\sqrt{V_L^*}},
\qquad W_L/\sqrt{V_L^*}\asymp L^2.
\]
指数 \(-2L^4+O_C(L^2)\) 支付整盘误差；真实方差与锁定方差的差也由同一 exponentially small moment estimate 支付换元误差。因此 true own-variance entire convergence 成立，Hurwitz / compact zero exclusion 保证所有首零逃出固定盘。

首零的更精确尺度需要单独步骤，正文也给出了：
单链 \(M_{\mathrm{chain}}/k\) 的整个函数用同一耦合局部一致趋于 \(\cosh z\)。在任意小于 \(\pi/2\) 的闭盘中，\(\cosh\) 无零；在 \(i\pi/2\) 附近小圆上用 Rouché 得唯一零。正源 Lee–Yang 把它留在虚轴，故
\(k y_{1,\mathrm{chain}}\to\pi/2\)。
完整图是链因子和孤立 \(\cosh\) 因子的乘积，链 raw 首零远小于孤立首零 \(\pi/2\)，所以
\[
\rho_{1,L}=\sqrt{V_L}\,y_{1,\mathrm{chain}}
\sim(\pi/2)\sqrt{V_L}/k\sim\pi L/2.
\]
这与 \(\delta_L\sim L^{-2}\)、\(\delta_L/q_L\asymp L^2\to\infty\) 完全相容。

最后 \(F(h)\sim\sqrt h\) 给 crossover \(h_\eta\asymp a_L^2\asymp L^{-2}\)，于是
\(\Lambda_\eta\asymp V_L h_\eta^2\asymp L^2\)；one-value proxy 则为
\(F(a_L)/\sqrt{q_L}\asymp L^{3/2}\)。校准真实显示 scalar certificate 的 normalized 尺度可以发散，同时完整加权零谱在 \(\sqrt q\) 尺度的所有 \(0<p<1\) 分数矩仍收缩。

图族的耦合 \(J_L=L^4\) 明确随尺度增长。它不是原固定 \(\beta_c\) 最近邻三维模型的反例；审票仅认可其作为 scalar 推理边界的真实 finite pair-Ising 校准。

## 8. 最终采用范围

可以采用以下新结果：

- 对固定实际非负源及所有保留固定原方差比例的 genuine free patches，MS10-A 的 optimized / canonical magnetic crossing 证书；
- MS10-B 对完整 variance-weighted 零谱的统一尾界与 \(0<p<1\) 分数矩收缩，含 MS10.28 的显式 one-value modulus；
- 在原 compact smooth 源所有充分大实尺度上的相应结论，保持原确定方差分母和 patch 自身零点规范；
- 真实有限高耦合链的 entire Gaussian 校准与 \(\rho_1\sim\pi L/2\)，限定其图族及随尺度变大的耦合。

不能由这些结果声称原 \(\rho_{1,S,N}=O(1)\)、原 \(\delta_{S,N}\) 有固定正下界、原 full-sequence 纯幂场极限或 conformal covariance。bounded optimized crossover / MS10.31 仍是未付的独立 original-model 输入。

没有要求作者修订。上述两个作者文件保持其冻结身份；本票不替代 ADCS 全原文证明审计，也没有扩大作者 handoff 中未读取或未采用的外部来源范围。
