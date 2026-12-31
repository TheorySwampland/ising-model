# Unit 2 at 18cfbfb: covariance clearing, source contact laws, and tensor updates

2026-10-07，Ising 3.3.3，非作者固定来源审查。这里只写 scratch，不修改任何 unit、作者冻结稿、索引或论坛。主稿内 2026-10-08 是来源自己的日期标签；本记录不据此改写会话日期。所有结论按实际假设与证明判断，不按 unit 地位或 PASS 标签判断。

结论：下列新数学在列明的既有输入下未发现必须修复项。最强新增结果是四点缺陷趋零分支上的完整有限平面后验线性化、明确的增长强度窗口、原平面源 current 混合律的全尺度接触下尾，以及完整平面线性预测的系数预算。它们尚未证明原始固定幂全极限 F、实际非高斯四点幅度 A>0、强 Markov/宏观边界恢复 SG4b 或特殊共形 Ward 消去。下文保留这些区别，并给出一项独立的全尺度线性恢复推论。

## 1. 固定版本、完整字节和阅读范围

比较基点 7836e7516166b4fda2a4a293a7bea261830cfa1e，目标 18cfbfb38e5737cf6ed73278376a59634ab1a7a2。GitHub plugin 的固定 compare 返回 31 个导入 commits（含 merge）、净 48 个 peer 路径，其中 Unit 2 十个、新 defect unit 三十八个，无本 unit 路径或删除。此处只审 Unit 2 十项；新 defect 单元由 root 另审，不在本文已读范围。

下表路径都以 research/critical-3d-ising-conformal-limit-2/ 为前缀；可用 https://github.com/TheorySwampland/ising-model/blob/18cfbfb38e5737cf6ed73278376a59634ab1a7a2/ 加该前缀与路径定位。所有十项和八项基点文件完整抓取，解码后核 Git blob。完整元数据在 source-metadata.json，原字节位于 head/ 与 base/，逐项增量位于 diffs/。

| 路径 | 固定目标 Git blob | 新鲜阅读范围 |
|---|---|---|
| msg/plane-clearing-covariance-flow.md | b3a403900caa68a4424fabf44e63fd845711e4ca | 全文 1312 行，(1)–(79) |
| msg/plane-clearing-covariance-flow-review.md | b5a6df5769d2d5f28f9fce9d93e171c84052cd82 | 全文 191 行，包括全部追加 review |
| msg/plane-erasure-prediction.md | f1d64efc81635b1bbcf4de6238ceeb42e96d0bcd | 新增 350–557 行，(26)–(38)；旧 (1)–(25) 沿用 240b 审查 |
| msg/plane-erasure-prediction-review.md | 38a516be6f5fa0c711ca88c4bb2248173a656c8a | 新增 36–71 行 |
| msg/plane-vacuum-clearing.md | f858933975587f6cb144c791107958c9fa82beb7 | 新增 500–939 行，(37)–(61)；复核当前依赖的 (32)–(35) 通道 |
| msg/plane-vacuum-clearing-review.md | cec1d3abc5c4b4ddca5fba64c9b3373345f14598 | 新增 142–260 行 |
| msg/anisotropic-contact-covariance.md | 4e0d10852acbb972706ab5a314b32c6c73a584bb | 新增 776–1174 行，(74)–(103)；此前 (1)–(73) 已在 ebb/9f 审查 |
| msg/anisotropic-contact-covariance-review.md | 3b5f70b94ab041a8b79f2664e5bdc1acf3ce0d67 | 新增 281–460 行 |
| msg/research-direction.md | dbc1fec3ec80d0441d6a9201a0635e6fdf2c5c1e | 新增 batches 31–34、Next investigation 的完整差异，不重审 699 行全部历史 |
| output/status.md | 05bd2567b85adc780c5701331f27beabaeb87d9f | 本次完整差异；只核与上述证明的范围一致性 |

新鲜必要依赖也从同一目标 pin 取回，原字节、哈希在 dependencies/metadata.json：

| 依赖路径 | Git blob | 本次必要阅读 |
|---|---|---|
| Unit 2 msg/endpoint-schur-corrector.md | 12f95767dd4b2a8f2e3b6719808085492b148764 | (1)–(12)、完整 positive-source angle (23)–(25)；未新采纳 Gaussian 半径导数部分 |
| Unit 2 msg/visited-deletion-loss.md | 5643076271f091a8193151ca2ae1a05f827703af | 全文 214 行，特别 compact plateau (16) |
| plain unit work/current-hit-prediction.md | 3c3876178ed92e47961d7ee0aaa6c2ab057ca9da | 完整 signed-field component (6)–(7)、posterior (8)–(15c)；其余已有审查 |
| plain unit work/white-source-occupation.md | 61fdeddfa35fc7f014c18f5e737ce4c904ee103a | 完整 free-graph screen (7)–(11)，明确包含重复端点；未采用其白噪声分支后续定理 |
| Unit 2 msg/anisotropic-fusion-adoption-review.md | a0bc42f1bbc8a8862aa6892c0e8a21fd1af27506 | 全文 112 行；thermal 段仅范围阅读，不重新认证 thermal 历史链 |
| 3.3.5 work/dirichlet-fusion-transfer.md | 2b6c7512428873a6c0e158b45af5ebe0dfcb61b4 | 全文 549 行，独立重算 HQ→DF1–DF29 |
| 3.3.5 work/review-dirichlet-fusion-transfer.md | 89abf0b5ea446ff8dcb36b5e8928b0ae91bcb4d6 | 全文 140 行；其历史稿 hash 不冒充新稿 hash |

固定-source fourth-root norm、mixed annealed deletion (8a)、原生正转移、原生 additive gradient、own SQ 记录尺度等沿用本会话已审成果。本轮重新检查它们在新增证明中的实际使用，没有重新逐页读取所有 primary 论文或重跑旧 checker。DSS 输入是原始任意外场 covariance domination/fixed-pair Hessian 结论，不依赖现已勘误的 Aizenman Part III streamlined proof。本文不将勘误扩展为 DSS 本身失效。

## 2. 协方差流的实际模型、符号和固定强度后验

令 H 为有限自由零场 ferromagnet，w≥0 是始终固定的 observing source。采样两条独立 sourceless currents，并对有限平面 Pi 放置独立 rate-a first-arrival clocks。每次删去当前 root 所在的完整双 current 连通分量；已删除 root 跳过。未暴露余图保留原 couplings 和原 source coefficients。条件于已暴露完整分量记录，余图上的 current law 确为新的双 vacuum law。这是对同一原记录的合法揭示，不是把有偏剩余构型当成新齐次临界状态。

记 C_A、D_A=-kappa_4,A，F_i(z)=C_A(u_i,e_z)，U_ijk(z)=D_A(u_i,u_j,u_k,e_z)。rooted replica 展开给

\[
 E_z\Delta C_{ij}=F_i(z)F_j(z),
\quad
 E_zD'_{1234}=D_{1234}
 +2\sum_{\mathrm{3\ pairings}}E_z[\Delta C_{ij}\Delta C_{kl}]
 -\sum_{\mathrm{4\ slots}}F_i(z)U_{\widehat i}(z).
\tag{R18.1}
\]

这里 Delta 暂取旧值减新值，非负只在非负 source pair 上。重复 observing label 的系数精确给

\[
 E_z(\Delta F_w(y))^2+
 E_z[\Delta V_w\,1_{\{y\in K_z\}}]
 =G_A(y,z)D_A(w,w,e_y,e_z).
\tag{R18.2}
\]

第二项不能对任意 signed regression residual 丢掉。fixed-pair DSS Hessian 给真 PSD 双线性 slice，再作 Cauchy–Schwarz 得
\[
 D(w,w,e_y,e_z)\le2F(y)F(z),\qquad
 D(w,w,e_y,e_z)^2\le2D(w,w,w,e_z)F(y)G(y,z).
\]
这是 signed slots 的正形式论证，不是从张量 entrywise 非负推出 Loewner 正性。

令 K=aG_A|Pi、f=sqrt(a/V)F_A|Pi、ell=1-V_A/V，V 为原方差；Lambda_t=integral_0^t ||f_s||² ds。实际半鞅漂移是
\[
 dK=-K^2dt+dM,\qquad df=-Kfdt+dN,\qquad d\ell=\|f\|^2dt+dm.
\tag{R18.3}
\]
每个 K PSD，协方差逐 entry 单调，但不声称任意已实现 K 的 Loewner 单调。

在 own SQ 选出的记录尺度上，h=q(n)、n≥16R，h≥cR^{-3/2}，chi_R~R³h，a=(R+1)/chi_R~(R²h)^{-1}。固定 bulk block/smooth positive source 有 V~R⁶h、sup F≤CR³h、sup D(w,w,w,e_z)≤CD/R³。最后一个源响应估计来自正张量平移 cover，不要求 random remainder 平移不变。以原态上界支配余图后，(R18.2) 的近对角与远对角和分别给 rho^{1/2} 与 sqrt(delta)rho^{-1/4}。取 rho=max(R^{-1},delta^{2/3})，利用 delta≥cR^{-3/2}，得到 E Q_T^f≤CT delta^{1/3}。

平面源 p 的相邻宏观法向平移在归一化 spin L² 中满足距离平方≤C(k/R)^{1/2}。最初薄 slab 比较给 delta_p≤Cdelta^{1/17}；后面 (53) 真正改进至 delta^{1/7}，见下一节。测试矩阵噪声以逐 entry 的 Delta K 支配平面 profile jump，仅适用于系数 sup≤B/R 的确定或可预测向量，不能直接升级完整 operator bracket。

Kbar_t=K0(I+tK0)^{-1}、fbar_t=(I+tK0)^{-1}f0。非交换式
\[
 X_t=K_t(I+tK_0)h-K_0h,\qquad
 dX=-K_tXdt+dM_t[(I+tK_0)h]
\]
正确保留乘法次序。有限多项式一致逼近 resolvent，加耗散 drift，得到固定 T 上 f、Lambda、ell 对上述 deterministic benchmark 的平方上确界收敛。benchmark q_R(t)=t f0^T(I+tK0)^{-1}f0 本身未被证明随 R 收敛。

spin record Z_z=B_z sigma_z 同时记录 mask 和 revealed spins。p_t=1-e^{-at}，其确定系数最优线性解释方差是
\[
 Q_t=p_t F^T[(1-p_t)I+p_tG_{Pi}]^{-1}F.
\]
其与 q 的关系为 Q_t/V=q_R((e^{at}-1)/a)≥q_R(t)。plain current-hit (12) 的 partition-ratio variance S≥0 在 w≥0 收缩后给完整非线性 posterior energy P≤H。故真实有限链是
\[
 q_R(t)\le Q_t/V\le P_t/V\le H_t/V=E\ell_t.
\tag{R18.4}
\]
E|m_t-Uhat_t|²=P_t-Q_t；因此控制右端减左端确控制完整 posterior 对确定系数线性预测的误差，进而也控制它对更大 mask-dependent 线性类的误差。这里不需 Gaussian law、Riesz covariance 或微观 posterior 收敛。任意正 cross shapes 的 current-hit correction 可由 entrywise S≥0 及 u+v 的 scalar bound 转移；不能对任意 signed source照搬。

外盒极限每次固定 R、有限 patch 和强度。spin atoms 极限保持正，有限 mask、posterior sums 连续；当前全 source component 的通过另用局部 current counts 与反射 screen。之后才取 R、delta 分支；没有隐含 outer speed uniform in R。

## 3. 全强度 profile、小 ridge 与增长窗口的精确区别

Schur block [[1,f0^T],[f0,K0]]≥0 给 f0 in Ran K0 和 f0^TK0^+f0≤1，从而 ||fbar_T||²≤1/(4T)。实际 f 逐坐标下降，剩余平方跳和≤||f_T||²，而 E||f_T||²≤1/T。将 head CTdelta^{1/3} 与 tail1/T 平衡得全强度 E Q_infty^f≤Cdelta^{1/6}。平面类比，改良 trace 后 E Q_infty^p≤Cdelta^{1/42}。这只控制 unweighted profiles，不能据此把 integral ||f||² 的误差积到无穷。

独立的 scalar bound 以原 V 固定的 d_t=D_A/(2V²)≤1 为非负 supermartingale。rooted fourth identity 与 Cauchy–Schwarz 给 bracket intensity≤(4/3)sqrt(d_t)dLambda_t。predictable compensation 及 E sqrt(sup d)≤2sqrt(delta) 得 E Q_infty^ell≤(8/3)sqrt(delta)。它使 ell 接近自身随机 compensator，不把该 compensator 自动识别为 q。

新的 trace (53) 可逐式验证。归一化薄 slab S_epsilon 的三个 source slots 以 coefficient sup 控制，第四 slot 保持求和并用 compact cubic response，给
\[
 D(S_\epsilon)\le C\delta\epsilon^{-3}.
\]
平面与 slab 归一化后 covariance angle 满足 1-E[P Y]≤Cepsilon^{1/2}。endpoint-schur (8) 的两 PSD block 相加给
\[
 |\langle h,r\rangle_\nu|^2
 \le\frac{\delta(1-\delta)}2\langle r,Kr\rangle_\nu.
\]
沿非负源单位方差球的大圆弧积分，得到 delta_g≤2delta_f+pi²(1-E[XY])。故
\[
 \delta_p\le C(\delta\epsilon^{-3}+\epsilon^{1/2})
 \le C\delta^{1/7},\qquad \epsilon=\delta^{2/7}.
\tag{R18.5}
\]
endpoint source-support、delta=0/1 的截断处理在原 angle 稿完整给出；这里没用其另一个未闭合的 Gaussian-radius signed derivative。

每个余图 K 都由正 convolution k_R(v)≤CR^{-1/2}(1+|v|)^{-3/2} 截到 O(R) 支配。||k_R||_{5/4}≤CR^{-2/5}，五次 Young 给 max diagonal K^5≤C/R²。谱演算给 ||K^{5/2}||_{2→infty}≤C/R，不需 fractional K 的 entrywise positivity。联合 covariance 给 ||K^{1/2}beta_eta||≤1；三项 resolvent 展开给
\[
 \|\beta_\eta\|_\infty
 =\|(K+\eta I)^{-1}f\|_\infty
 \le C(\eta^{-1}+\eta^{-2}+\eta^{-3})/R.
\tag{R18.6}
\]

此节 Delta 改用新减旧。令 r_eta=v-f^T(K+eta I)^{-1}f、zeta=Delta f-Delta K beta_eta。新 covariance inverse 必须保留：
\[
 dr_\eta=(\eta'-\eta^2)\|\beta_\eta\|²dt+dL
 -d\!\sum\zeta^T(K_{\rm new}+\eta I)^{-1}\zeta.
\tag{R18.7}
\]
deleted coordinate 的 zeta=-eta beta 仍产生 eta beta²，不能删掉。eta'=eta² 的 backward choice eta(t)=1/(T-t) 正好消去 drift，terminal r→v_T，所以 exact finite identity
\[
 E\ell_T-q_R(T)
 =E\sum_{t<T}\zeta_t^T(K_t+(T-t)^{-1}I)^{-1}\zeta_t
 \le C[T²\delta^{1/3}+T^4(1+T)^4\delta^{1/21}].
\tag{R18.8}
\]
系数 bound 用 tau=T-t，为 Ctau(1+tau)²/R，inverse≤tau I。平方后与两 head brackets 相乘确给 T² 与 T⁴(1+T)⁴，没有遗漏 exponent。故 T_R=o(delta^{-1/168}) 足够；取 T=delta^{-1/336}，mean gap 和 (R18.4) 两个 posterior/current corrections 均 O(delta^{1/42})，无需再开平方。

随机 terminal loss 写 g=ell_T-q_R(T)=J-L，J≥0、g≤1，得 g²≤2J+L²。isometry 可不假定三种 martingale 正交，用平方和上界；||beta_{1/tau}||²≤tau/4。终值二阶误差为 C Xi_T，其中 Xi=min(Tdelta,sqrt(delta))+右式。对 q 值作 deterministic gamma-grid，有≤2+gamma^{-1}个点；ell、q 单调使端点控制区间，得到 E sup_{s≤T}|ell_s-q(s)|²≤C Xi^{2/3}。不同 terminal T 的 backward martingales 不被当成同一全时间 martingale。显式 T 上该平方上确界误差为 O(delta^{1/63})。

全强度 unregularized leakage 是另一个 exact identity：
\[
 E\ell_\infty-f_0^TK_0^+f_0
 =E\sum_t(\Delta f_t-\Delta K_tK_{t-}^+f_{t-})^TK_t^+
            (\Delta f_t-\Delta K_tK_{t-}^+f_{t-}).
\tag{R18.9}
\]
这不是原始 Delta f 的旧 inverse bracket。后者实际≥Eell_T，因 root z 有 Kzz=a 和 Delta f_z=-f_z；在正强度 selected experiment 不能趋零。signed Schur source 的 (R18.2) 第二项没有正确符号。

选全时间递减 ridge eta=delta^{1/1176}(1+t)^{-1/7} 时，bulk bracket tail O((1+t)^{-1}) 与 plane tail O((1+t)^{-2}) 给总创新 O(delta^{1/168})。但 (R18.7) 仍保留
\[
 E\int_0^\infty(\eta²-\eta')\|\beta_\eta\|²dt,
\]
须与初始 regularization bias 比较。它是正项，不因 eta→0 自动消失；这正是 full-strength leakage 余缺。

## 4. 真实 contact laws：全尺度 plane、selected mixed、bulk likelihood

固定 signed finite plane vector b，y_b=E b^TK_tb，drift给 y_b'=-E||K_tb||²≤-y_b²/||b||²。因此
\[
 y_b(T)\le\frac{\|b\|²y_b(0)}{\|b\|²+Ty_b(0)}\le\frac{\|b\|²}{T}.
\tag{R18.10}
\]
这是每个固定 b，不是任意 posterior-adaptive reconstruction coefficients。plane source p 的归一化 profile 逐坐标单调，integral over [t/2,t] 得 E||f_t^p||²≤C/(1+t)²，再给其未来平方 jump tail 同阶。小时间常数还用已有 initial profile norm bound，不能单靠 c_p~1。

若 g≥0 支持 queried Pi，Q_g 先以 ordered pair 权 g_xg_yGxy/V_g 选 x,y，再采一条 xy-source 加一条 vacuum current，保留 x 的完整 total-support component；x=y 时 source parity为空但 root 保留。令 X=a|C_x∩Pi|，则 X≥a。exact clearing identity 给
\[
 E_{Q_g}e^{-tX}=E V_g(A_t)/V_g
 \le\frac{c_g}{c_g+t},\qquad c_g=\frac{\sum g_x²}{aV_g}.
\tag{R18.11}
\]
Markov 取 t=epsilon^{-1}，Mellin integral给
\[
 Q_g(X\le\epsilon)\le\frac{e c_g\epsilon}{1+c_g\epsilon},
\qquad E X^{-r}\le c_g^r\Gamma(1-r),\quad0<r<1.
\tag{R18.12}
\]
没有 reciprocal first moment。任意 fixed endpoints 的通过确成立：white-source screen (7)–(10) 由 connected avoidance coefficients、外部加边时 partition ratio 下降以及同 torus 反射比较得到
\[
 G_H(x,y)P_H^{xy,0}(C_x\not\subset\Lambda_L)
 \le2\sum_{\text{6 faces}}G(x-\theta_jy).
\]
允许 x=y；fixed endpoints 的 denominator→positive（对角=1），image距离→infty，IR给 escape→0。有限 edge counts 的 full-count 收敛加闭 component 边界截断即可。每 R 后 source pairs 只有有限多个；不能倒置为一个已证 uniform growing-plane-endpoint escape estimate。

全尺度常数是这里的新强结果。设 W_R 为 cube sum、p_R 为一片大小 (2R+1)² 的 plane sum。cube-overlap与 L² triangle给
\[
 E W_R²\ge(R+1)^3\chi_R,\qquad
 E W_R²\le(2R+1)^2V_{p_R}.
\]
因此原 a_R=(R+1)/chi_R 下
\[
 c_{p_R}\le[(2R+1)/(R+1)]^4\le16.
\tag{R18.13}
\]
代入 (R18.12) 得所有 integer R 的 16e epsilon/(1+16epsilon) 和 16^r Gamma(1-r)。finite outer boxes 的 c_p 未必≤16；先固定 R 过真实态才有该常数。所有 weak probability limits 无零原子，但不顺便证明 tightness或高正矩。放大 patch S=ceil(LR)，同一 a_R 给 c_{R,S}≤16(S+1)/(R+1)≤32L。

混合 u bulk、g plane 的 Q_ug 有
\[
 E e^{-tX}\le
 \min\{1,A_{ug}\sqrt{c_g/(c_g+t)}\},
\quad
 A_{ug}=\sqrt{V_uV_g}/C_{ug}.
\]
所以 E X^{-r}≤A_ug c_g^r Gamma(1/2-r)/sqrt(pi)，0<r<1/2。selected block/smooth geometry给 Vu~R⁶h、Vg~R⁴h、Cug~R⁵h，故 selected 混合律有 uniform sqrt(epsilon) 小尾。这一 law 确有 plane endpoint；不等于两侧 bulk source law，也不涵盖每个单独 endpoint uniform。

bulk Q_uv 的准确变化测度见 vacuum (53)–(59)。W_S(a,b) 是 S 上全部 vertices 连通的内部双 current weight；不是 induced unrestricted G。A_uv(S)=sum ua vb W_S(a,b)，A_p(S)=sum_plane zz' W_S(z,z')。完整 component S 的共同 exterior factor Z_{H\S}²/Z_H² 消掉，得到接触 sector 的未归一化 submeasure
\[
 Q_{uv}(dS,M>0)=L(S)Q_p(dS),\qquad
 L=\frac{V_p}{C_{uv}}\frac{A_{uv}}{A_p},\qquad E_{Q_p}L\le1.
\tag{R18.14}
\]
plane diagonal source及 even-occupied spanning tree保证 A_p>0；这只识别 component vertex-set law，不识别 internal records。继而
\[
 Q_{uv}(0<X\le\epsilon)
 \le E_{Q_p}[L1_{L>B}]+e c_p B\epsilon.
\tag{R18.15}
\]
wholeplane依旧加 C/Lpatch localization；新全尺度 c改善 cutoff项为 C Lpatch B epsilon。若每个 fixed patch multiplier 下 L族 UI，顺序 R→infty、epsilon→0、B→infty、Lpatch→infty可排除 bulk wholeplane零原子。该 UI 未证；plane inverse fractional moments不蕴含它。

actual straight-path counterexample很具体：两 smooth bumps在±3e1，S是连接格点centers的一条长 ell~R path，仅穿plane一次。两 vacuum connected edge weight=sinh² beta；端点 sourced+vacuum weight=sinh beta cosh beta。故 L(S)≥cR^{-2}(coth beta)^ell。incident edge数是5ell+6，partition ratio平方≥e^{-2beta(5ell+6)}。于是 q>q_*=(10beta-2log sinh beta)/log coth beta>2 时 E_Qp L^q发散。这排除 uniform pointwise domination和足够高moments；每条记录概率可指数小，因此不排除UI或某个较小q>1。

## 5. 接触高度连续与非零 baseline：为何不自动 screening

vacuum (37)–(42) 的临界有限图 comparison保留真实 sourced+vacuum law。给定两 parity fields，未强制 matching edges 独立以 q=tanh² beta 开启。adaptive探索计 N 次上层发起tests、S successes，确定性注入给 M_upper≤N+M_lower、S≤M_lower。指数martingale 2^{-S}(1-q/2)^{-N}给 alpha=q/(2+q) 时 P(M_upper≥n,M_lower≤alpha M_upper)≤e^{-c n}。完整 slice matching和有限outerrectangle是必要几何；迭代 d层损alpha^d，不是宏观slab lower tail。

两固定查询精确 lower two-hit identity为
\[
 C_{uv}Q_{uv}(z,z'\in C)
 =G(z,z')[F_u(z)F_v(z')+F_u(z')F_v(z)]
 -E_z[\Delta F_u(z')\Delta F_v(z')].
\tag{R18.16}
\]
重复观察label可直接退化到one-hit；正u/v使 remainder≥0，polarized (R18.2)使它≤G(z,z')D(u,v,e_z,e_z')。将signed plane-indicator difference收缩时不能扔掉 remainder，必须绝对值上界整个两plane正union。offsetplane首壳可能O(r²)，正确证明用dyadic ball count。selected bounds和原delta给该余项normalized sum O(delta^{1/3})。

平滑 source coefficient translation和native additive gradient得到
\[
 E_{Q_R}|a_RM_s^L-a_RM_t^L|²
 \le C_{A,L}[(|s-t|/R)^{1/2}+\delta_R^{1/3}].
\tag{R18.17}
\]
先outer、后selecteddelta branch、再relativeheight→0、最后L→infty，给wholeplane pairwise probability modulus。不是wholeplane L²、probability of supremum over heights或剔除零原子。任意基于first-crossing selection 的改变law仍要另估。

erasure (26)–(31) 的非零baseline input也真实：r=(I-G_Pi/(2K))^{-1}F≥F，K是zero-field row bound。真实posterior mixed signedfields下，对未pin z 仅重调h_z至mean0；给定 sigma_z 的两个conditional laws不变，于是 Cov(L_r,sigma_z)/Var sigma_z 的binary slope可由重调后的DSS≤(G_Pi r)_z，而不是错误地直接除DSSbound以smallvariance。generator与survival-mask Cauchy–Schwarz给
\[
 E\sum_z\operatorname{Cov}(U,\sigma_z\mid Y_\lambda)^2
 \ge(A_U/4)e^{-a(4K-1)\lambda}.
\]
matched reflection sources于是每个finite baseline/inc都有
Delta P/V≥c_f e^{-C_f lambda}t/(1+C_f t)。constant独立selectedR；baseline因子可积，不能变成对remaining covariance的coercivity。arbitrary unmatched只有明确共同positive reflected subsource时继承该全baseline式。

## 6. 完整平面线性恢复与一个独立全尺度加强

新 erasure (32)–(38) 不假设(P)、(R)或spectral density。任意两平移层的positive2×2 spectralmeasure，两个diagonals同mu0，因此crossmeasure=r_n mu0、|r_n|≤1。有限层sourcew给regression multiplier phi=sum r_n what_n，Haar L² norm≤B_w=sum_n||w_n||_2。phi选择conjugatesymmetric measurableextension。trigonometric polynomials在L²(mu0+Haar)稠密，可同时逼近plane covariance energy与Haar coefficientcost，构造有限real coefficient b_j：
\[
 L_{b_j}\to L=\operatorname{Proj}_{\mathrm{linear\ plane}}U
 \quad\hbox{in spin }L²,\qquad
 \lim_j\|b_j\|_2²\le B_w².
\tag{R18.18}
\]
不能任意硬截一个ell² coefficient vector，因为mu0可奇异。

wholeplane independentp-mask estimator T_b=p^{-1}sum B_zb_zsigma_z 满足 E[T_b|sigma]=L_b、独立mask noise energy=(1-p)||b||²/p，且noise与所有spin observable正交。因此实际完整record Y_p 有
\[
 E\operatorname{Var}(L\mid Y_p)\le\frac{1-p}{p}B_w²,\qquad
 0\le C-P^{P}_{+-}(p)\le C-\Phi+\frac{1-p}{p}B_w²
\tag{R18.19}
\]
在第二式matchedpositive反射源下 C=E U U_ref、Phi=E L²。反射固定plane record，两个posterior means相等；conditionalFKG和L²martingaleplane exhaustion给 C-P≥0、Phi≤C，无需infiniteplane conditional independence。finiteapproximant supports没有证明在O(R)patch中，只有每个固定R的有限supportsequence。

源稿以selectedV~R⁶h推出 B_w²/V≤C a_R，从而 (R18.19)/V≤N_R+C/lambda，N_R=(C-Phi)/V≥0。该 N_R 正是仍未控制的 nonlinear cross deficit，不能把C/lambda误报为全posterior screening。

**本次独立加强；不是原稿已经声明的量词。** 对每个固定非零非负 compact smooth f，w_R(x)=f(x/R)，同样系数预算在全部充分大整数R成立：
\[
 B_{w_R}²/V_{w_R}\le C_f(R+1)/\chi_R=C_f a_R.
\tag{R18.20}
\]
证明：source在某个边长c_fR子盒上≥c_f>0。设W_s是cube[-s,s]^3的sum；cube overlap给 Var W_s≥(s+1)^3 chi_s，并有Var W_s≤(2s+1)^3chi_{2s}。固定整数k，cover大cube为有限个半径s的子块（重叠可用非负性上界），L²triangle给Var W_{ks}≤C_kVar W_s。结合上述上下界，chi_{ks}≤C_kchi_{2s}。取s为固定小比例R，得到固定factor susceptibility comparison chi_{c_fR}≥c_f'chi_R，floor只改constants。于是V_w≥c_f R³chi_R。另一方面source有O_f(R)层，sum w²≤C_fR³，Cauchy–Schwarz给 B_w²≤C_fR sum w²≤C_fR⁴，证明 (R18.20)。

故 p_lambda=1-e^{-a_R lambda} 下，真实wholeplane线性分量恢复误差≤C_f/lambda可去selected限制，不用新power或Rieszpremise。反射matchedcross式相应全尺度成立，仍保留N_R、无限plane completion和有限approximants非localization。fixedR外盒先极限，planecompletion/approximant j随后，最后才R与lambda。此加强不使conditional random remainder上的回归系数自动有相同预算，也不把非线性posterior变成线性。

## 7. 张量纤维与 logarithmic cap：实际 signed upper，但不是 SCT

既有 Unit 2 contact (42) 是所有有限signed double sources 的 HQ，Q= P[(B_i(x)+B_i(x-e_i))/2]。此定义在native reflection下只有component置换而无anchor错位；严格正half所有spin endpoints使contact准确消失。3.3.5 DF全链此次全文重算：三个unimodular native normals各在自己的OS Hilbert空间给signed difference form；不相乘不同transfer。B_R=R^{-2}I+LatticeL过滤后先乘finite cutoff，Dirichlet norm≤C_jR^{-j}||u||，实际进入RP的source仍局部。普通ell²高阶双端three-lines后，point test squared integral为
\[
 \int\frac{(R^{-2}+\lambda_L(k))|e^{ik\cdot w}-1|^{2m}}
 {1+R^{2s}\sum_\alpha|e^{ik\cdot v_\alpha}-1|^{2s}}\,dk
 \le C R^{-5-2m},\quad2s>2m+5.
\]
零阶须s≥3；于是actual Q-Q center differences r^{-5-m-n}。one-sided external centeredpair norm R^{-1}给Q-pair r^{-7/2-m}。新packetextension只是以provedpacketnorm Cnu_N替代R^{-1}，并保留同时分隔全部packet endpoints的nativecuts。无需internalspin fusion regularity或pointfieldlimit。

令K_n(p)=sum_z exp(-ipz) Cov(Q(0),Q(ne_j+z))。actual r^{-5}及centerdifferences给
\[
 \|K_n(p)-K_n(0)\|\le C|p|²/n,\quad
 \|K_n(p)\|\le C_mn^{-3}(1+n|p|)^{-m}.
\]
结合既有axis sum n²||K_n(0)||<infty，在n=1/|p|拆分得到sup_p sum n²||K_n(p)||<infty。Hausdorff PSDmeasure延拓至everyp靠finitecombinations连续性；kernel sum n²lambda^{n-2}=(4-3lambda+lambda²)/(1-lambda)³保留lag2的4。于是inverse-thirdmoments uniform bounded，非near1 uniformintegrable。每个fixedp的normal Fourier series C²且二导有全p统一bound，不给jointsecondderivativecontinuity；n|p|~1贡献仍只能O(1)。

normalprofileh(n/N)有fixedpositivegap，tangentialb_L=L^{-1}g(z/L)；finite realN,L均合法。n+m≥2deltaN与O(N²)pairs给 |J_N(p)-J_N(0)|≤CN|p|²。Parseval给
\[
 |m_{N,L}²-\|b_L\|_2²J_N(0)|\le CN/L²,\qquad
 J_N(0)=o(N^{-1}).
\]
所以L/N→infty时N m²→0；fixedaspect恢复unnormalizedsource仍只有O(N) squarednorm。

新 arbitrary finite coefficient inequality为
\[
 \|A_N(b)\|_\theta²\le(d_N/N)\|b\|_2²+CN E_\perp(b),
\quad d_N=NJ_N(0)\to0.
\tag{R18.21}
\]
2D logarithmic cutoff在aN内为1，外aNR才归零，有Eperp≤C/logR、||b||²≤CN²(1+R²/log²R)。选R=d_N^{-1/4}得finitecap squarednorm≤CN/[1+log(1/d_N)]=o(N)。addedannulus不可忽略。

任意finite centered signedquadraticpacket P_N，endpoints/N位于fixedpositivehalf compactK，nu_N=(chi_N/N³)sum|c_uv|。MMSsusceptibilitybound在任意distance≥cN均≤Cchi_N/N³，Lebowitz+triangle给所有requirednativecut上的packetnorm≤Cnu_N。one-sidedDF过滤给far response≤Cnu_N|z|^{-5/2}。O(N)normalterms加2Dtails给tail≤Cnu_NsqrtN T^{-1/2}，log transitionerror≤Cnu_NsqrtN/logR。Cauchy–Schwarz于是证明actualsignedwholeplanescalarresponse
\[
 |\mathcal B_N|\le
 C\nu_N\sqrt{N/[1+\log(1/d_N)]}=o(\nu_N\sqrt N).
\tag{R18.22}
\]
d_N=0在fixedN先R→infty给response=0；nu_N=0单独trivial。没有定义infiniteplane reflectionvector。fixedpowerlawsubsequence只用susceptibilityupper使normalizedsmoothpacketnu_N=O(1)。这不是nonzerolower、固定compactstressnormO(1)、jointTaylor，或fullmarkedsourceSCT Wardcancellation。thermaltrace/标量channel及cutoffcharges仍须单独处理。

## 8. 对 F、A、SG 和本 unit 后续工作的影响

1. **F 仍开放。** deterministic q_R(t)、spectralmeasure coefficientbudget和axial logarithmic lower增长不使R→infty的variance归一化Cauchy，不决定fixedpower或fulljointfieldlaw。
2. **A>0 仍开放。** 新flow是delta→0分支上的精细必要行为，可供反证接口；它不直接排除该分支。plane/mixedcontactpositivequantiles不是bulk Q_w macroscopicdeletionlower。actualbulk likelihoodUI是明确额外条件；pathcounterexample只排除更强domination。
3. **SG4b/宏观非线性恢复仍开放。** finitepatchfullposterior在growingT内接近linear是实质进展，但不存在已证saturationrange比较。wholeplane C/lambda只恢复linearprojection，N_R和finiteO(R)patchlocalization继续保留。
4. **SCT 仍开放。** actualtensor signedwholeplaneresponse上界和growingcap norm改进都缺nonzerocompactresponse；weightedfiberboundedness不等于UI。不能据此注销本unit axial-jet-obstruction：后者已明确仅旧二点谱类反例且Gaussianodd/even mismatch，新actualcompositestructure另给r^{-5}，但jointquadraticjet的transition仍未控。
5. **可直接复用的估计。** (R18.8) 的backwardridgeidentity及delta窗口、(R18.12)–(R18.13) 的allradiusplane源负矩、(R18.14) 的exactcomponentlikelihood、(R18.18) 的同时spectral/Haar逼近以及(R18.20)独立全尺度预算，均可作为后续路线的明确输入。不要再次把它们重命名为原缺口已解。

另 root 提出 LR8 与 3.3.4 SO 的连接，本次确认 LR8 来源是既有无条件 actual free critical state 全整数尺度，不是(P)/(R)或selected。固定 b26971f2a0304ebd52324a9b2f9514b03d0babca 的 Unit2 axial-logarithmic-growth.md（0a0d1e4c64b273769ea159a0fe6bb0673b133044）及review（6d2b4afb961fede3e4ab1ffa19ce7fec8f324690）此前已全文审读，缓存位于 ../literature-endpoint-refresh/peer/。它证明
\[
 (\chi_{2n}-\chi_n)/(n\log n)\to\infty.
\]
取n=floor(R/2)即chi_R/(RlogR)→infty；若SO确给lambda_N≥c_rho chi_floorN/N，则lambda_N/logN→infty全实N，能消去其误差C_rho,alpha logN/lambda_N。这一组合的SO链由native独立审查，本文只确认LR8与floor推理；未把未读SO全文冒充本文认证。在当前十文件新增证明及direction/status差异中未见已采用该完整maskwise-linear/Gaussian-comparison桥；newdefect单元不在本阅读范围，不能据此断言其未有同结论。

本记录不重跑数值实现，因为结论全部来自有限恒等式、精确source匹配和分析估计；任何simulation不能补likelihoodUI、signedresidual或nonlinearrecovery缺口。文中本次独立加强与peer原定理已分别标明，源日期、旧review绑定和真实componentlaw量词均保留。


## Publication adoption and reading record

The root read all 343 lines of the frozen source memo. Its exact prepublication identity is SHA256 ab5783d01a9a4d1502e7095902228d3abeec5dc798b1f0903b4db5380a4e608f, Git blob dc4e2bac32f606e2b0612ce964fdb9f22d9f25da. All preceding mathematical text is preserved; only the explicitly listed problem-link relocation, if applicable, and this adoption note differ. Scratch paths in the historical text identify the investigated byte objects, not permission to edit another unit. Fixed repository commits and blobs remain the source references.

Unit2 十文件的准确新增读取范围和必要DF全链；另保留R18.20独立全尺度线性系数预算，与peer原文和未闭合N_R分开。

Fixed source boundary: https://github.com/TheorySwampland/ising-model/tree/18cfbfb38e5737cf6ed73278376a59634ab1a7a2 . Later peer changes are not silently folded into this frozen reading.
