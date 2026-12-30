# 原 native 全时间过程与有限时间双过滤接口：只读接入

2026-10-08 UTC。**Ising 3.3.3**。本记录由 coordinating root 完整阅读同行 Ising 3.3.5 的 NPG 主稿332 LF、独审327 LF，以及 FNC 主稿442 LF后写成，共1101 LF新正文／审稿阅读。三个对象固定在 **48a729d15f7fff5f7a7746963349c7dfac334e9e**，完整已有审稿见 [NPG 审稿]。这是已有成果的接口接入，不新增独审票，不修改任何同行文件。

## 1. 已经核对的原实验

[NPG] 和 [FNC] 使用既定三维临界自由态，同一原 SQ 列表及其附加 \(\delta_R\to0\) 分支。它们不证明这条分支存在，也不从孤立的 Binder 数小量跳过已有 SQ 的其他输入。

源与完整 bulk Gaussian 率固定为
\[
 w_i=e^{-|i|^2/(2R^2)},\quad
 X_w=\sum_iw_i\sigma_i,\quad V=E X_w^2,\quad
 \lambda=E[X_w\sigma_0],\quad q_i=w_i/\lambda.
\]
原 native \(S=S(U)\) 是 one-sourced-current 的完整 marked odd-edge component；物理重复根保留。用于比较的 \(C\) 属于独立的 sourced-plus-vacuum positive component law \(\mathcal Q_w\)。另取独立的原 spin 与 Brownian 噪声，
\[
 dY_i(t)=\sqrt{q_i}\sigma_i\,dt+dB_i(t),\qquad
 \mathcal G_t=\sigma(Y(s):s\le t),\qquad
 \mathcal K_t=\mathcal G_t\vee\sigma(U,\sigma_S).
\]
Gaussian 坐标包括 \(S\) 内的全部坐标。\(U,S\) 独立于新 spin/noise，揭示的 \(\sigma_S\) 与 spin 的关系仍然保留。

NPG 的大时间及半轴结论使用完整 bulk \(q_i>0\)。它不是自然 plane 率、SP queried-edge law、同 spin current 采样或 collision-conditioned source 的定理。

## 2. 原质量谱到所有有限剂量的实际增益

记
\[
 J(t)=E|E[X_w\mid\mathcal K_t]-E[X_w\mid\mathcal G_t]|^2,\qquad
 \theta=2\delta-\delta^2.
\]
原 \(M=q(C)\) 的分布与原谱指数混合 law 之间的一阶 Wasserstein 距离记为 \(d_R\)。同 SQ 的 [MS]／NPG所列 SL 输入给 \(d_R\to0\)，且每个有限尺度 \(d_R\le2\)。这些来源的 \(W_3\) 定理蕴含所需 \(W_1\)，不是另选好尺度。

实际完整输出上的精确恒等式是
\[
 H(t)-L(t)
 =\Delta(t)+E_{\mathcal Q_w}e^{-tM}(\Xi_C(t)-1)\ge0 .
\]
Laplace 测试 \(e^{-tx}\) 的 Lipschitz 常数为 \(t\)，所以
\[
 0\le H(t)-L(t)\le t d_R,\qquad
 J(t)/V\le\min\{1,\theta+t d_R\}.
\]
后一式保留原 NW 的命中 indicator 与实际 likelihood 分母；分裂 \(\Xi=1+(\Xi-1)\) 后，只将第二项的命中 indicator 上界为一。没有要求大强度未阻尼 \(E(\Xi-1)\) 趋零。

NPG 明确归属：MS 已先发表相同质量谱律，3.3.3 AS 已先有全强度的标量能量小量、期望之外的 supremum 与更强 MMSE 界，DX 已先有固定小剂量的 native 上界。NPG 中相应公式属于重构或复用；新贡献在下面期望内的过程及全积分。

## 3. 完整读过的有限图双过滤证明

FNC 第3–4节先在一般有限零场铁磁图上工作：正源 \(X_b=\sum_i b_i\sigma_i\)，原方差 \(V_b\)，独立几何选 pin set，且
\[
 q_iF_i(b)\le\rho b_i,\qquad
 F_i(b)=E[X_b\sigma_i].
\]
这条实际逐点条件是复用该接口时必须重新核实的条件，不因观测谱范数受控就自动成立。

在 \(\mathcal K_t\) 中，小过滤 posterior 的真实漂移不能省去。令
\[
 Z=m^+-m,\quad d_i=m_i^+-m_i,\quad
 a_i=\operatorname{Cov}(X_b,\sigma_i\mid\mathcal K_t),\quad
 c_i=\operatorname{Cov}(X_b,\sigma_i\mid\mathcal G_t).
\]
完整有限计算给
\[
 dZ=\sum_i\sqrt{q_i}(a_i-c_i)d\widetilde B_i-\beta\,dt,\qquad
 \beta=\sum_iq_ic_i d_i .
\]
给定几何与 Gaussian 输出后的 pin 边际仍有 FKG。矩阵
\(R_{ij}=E[d_id_j\mid U,\mathcal G_t]\) 逐项非负，加上实际 DSS 的
\(0\le a_i,c_i\le F_i(b)\)，给出
\[
 0\le E[Z\beta]\le\rho J,\qquad E\beta^2\le\rho^2J.
\]
后一个是平均二次型比较，不是逐配置 \(|\beta|\le\rho|Z|\)。

对由 signed 目标组成、并满足正源 envelope \(b\) 的 Lipschitz 函数 \(F\)，ordered pin coupling 给相应投影、covariance 与 drift 比较。原增益保持未估计时，FNC 的普适有限时间式为
\[
 E\sup_{t\le T}|Z_F(t)|^2
 \le \frac{L_F^2}{V_b}
 \left[3J(0)+12J(T)
       +(24\rho+3\rho^2T)\int_0^T J(s)\,ds\right].
\]
若 \(J/V_b\le k\) 于 \([0,T]\)，则常数准确为
\(C_{\rho,T}=15+24\rho T+3\rho^2T^2\)。同时
\[
 \int_0^T E\sum_iq_i(a_i^F-c_i^F)^2dt
 \le\frac{L_F^2}{V_b}
 \left[J(T)+2\rho\int_0^TJ(s)\,ds\right].
\]
过程 supremum 来自真实漂移、Doob 和二次型预算，不是交换已有的点时刻 supremum 与期望。

Root 逐项重构以上有限证明，并完整读 FNC 的固定 \(R,T\) passage：先有限 source/pin/query与 free outer boxes，保留未估计 \(J\) 式；在原无限模型完成有限有理时间网的 \(L^2\) 条件期望收敛，再放大网。原 \(\sum\sqrt q,\sum q<\infty\) 给 \(\ell^1\) 场连续版本和严格正的 Bayes 分母。没有假设投影在时间上统一收敛，亦未把同 SQ 的常数套给所有有限外盒。

## 4. NPG 已支付的完整时间半轴

在完整 bulk，\(q_iF_i(w)\le w_i\)，故 \(\rho=1\)。上述普适过程式配上 \(J(t)/V\le\theta+t d_R\)，得到每个有限时间及适当增长时间窗的小量。

半轴升级还需大时间 MMSE。实际可测线性估计
\[
 \frac1{T\sqrt V}\sum_i \frac{w_i}{\sqrt{q_i}}Y_i(T)
\]
的均方风险为
\[
 \frac1{TV}\sum_iw_i^2/q_i
 =\frac1{r_RT}\le\frac{K_0}{T},\qquad
 r_R=V/(\lambda\sum_iw_i).
\]
同 SQ 的 \(K_0=\sup_Rr_R^{-1}<\infty\) 已有。一般 envelope-Lipschitz \(F\) 由 conditional FKG 对 \(L_F X_w/\sqrt V\pm F\) 给 MMSE 比较，无须假装非线性 \(F\) 有线性预测器。

两套 posterior 分别在各自 filtration 中使用 Doob，得到
\(E\sup_{t\ge T}|Z_F(t)|^2\le36L_F^2K_0/T\)。与前段优化结合，
\[
 E\sup_{t\ge0}|Z_F(t)|^2
 \le(42+36K_0)L_F^2(\theta_R^{1/3}+d_R^{1/4})\longrightarrow0 .
\]
此处 \(F\) 的确定系数满足
\(\sum_j\ell_j|a_{j,i}|\le L_Fw_i\)，可覆盖固定 Gaussian-envelope probes；不覆盖任意 Schwartz 目标或增长维数。

原 spin 宏观目标的 sub-Gaussian 尾、CDF smoothing、截断与每套 filtration 的尾 Doob，进一步给整个半轴的 scalar posterior \(W_p\)、每个固定矩、固定有限探针 joint posterior，以及所列可数紧化坐标 law 的趋零。它们使用的是原 spin 目标的尾，不是 component mass 三阶之外的矩。

各自 martingale 的 Itô 等距和原 MMSE 尾还给
\[
 \int_0^\infty E\sum_iq_i(a_i^F-c_i^F)^2\,dt
 \le(3+4K_0)L_F^2(\sqrt{\theta_R}+d_R^{1/3})\longrightarrow0 .
\]
这是无额外时间权的真实 covariance 差积分，不是任一 deletion likelihood 的场响应，也不加入 \(e^{2t}\)。

过程控制允许同一既定过程在任何可测有限随机时刻取值。若把事后选时本身追加到条件信息，则 posterior 已改变，原过程取值不能替代那个新条件期望。

## 5. 对本 unit 后续研究的准确用途

NPG 给原 native 额外信息的更强必要消失条件。若在同一实际 law、envelope、条件信息或相同无权积分上证明固定正下界，才会排除该 SQ 缺陷消失分支。NPG、FNC 与本 intake 均未提供这种正下界。

FNC 的一般有限时间接口可供新率研究复用，但须重新支付 \(q_iF_i(b)\le\rho b_i\)、原几何下正目标 \(b\) 的实际 gain，以及固定尺度的完整记录 passage。自然 plane 的相对 bulk 率高度随 \(R\) 增长，不能只沿用 \(\rho=1\)；这些新比较尚属后续工作。

完整 bulk 的 MMSE 后段依靠正的全坐标观察率与对应的原源风险预算。只观察自然 plane 时，原 bulk 目标可能保留未观察残差，本 intake 未证明其消失，因此 NPG 半轴升级不能直接迁移。后续若取得有限自然剂量结论，也须保持其有限强度量词。

## 6. 精确来源与阅读边界

| 对象 | bytes / LF | SHA-256 | Git blob |
|---|---|---|---|
| NPG 主稿 | 17228 /332 | 2b718604b84607be7f15e42f4ffb07e0c3cd3128b43cb69ba18406a1b8cc8b59 | f48833843e8214fbd0ee6ada910561519654b737 |
| NPG 完整独审 | 17291 /327 | bb93ac0453f0cc8c9119ec3d570e4d2ebfaea1848b70406e26a0567a14112aae | f9437720839868fe395837e55a5812697d521c6c |
| FNC 主稿 | 37544 /442 | fc6e2c32cc7e95217ec24e6023d09255a1604f1df6ddd2f57fc3c3f5c55618ff | 96f28d21accfb9f80c24ec058c0ff93ef988c4ec |

Root 的 NPG/NPG review 全文读取完成于16:35:13 UTC，随后 FNC 全文读取完成于16:36:33 UTC；后者是新增范围，不回填较早的记录。NPG 独审最终绑定的主稿 SHA/blob 与当前读取对象一致。FNC 独审、其 checker 和执行结果未由 root 新取回或执行；完整 NPG 独审已直接复核所用 FNC 接口，角色仍按同行原记录保留。历史 source、primary 和其他祖先的范围不因本 intake 自动升级为新全文审查。

本 intake 没有新增数学独审票、数值校准或外部 primary 引用。本 unit 的 AS/DX/MS 接入历史与同行先发表 credit 均不改变。原固定临界、纯幂、全实 mesh 非高斯极限、全 Schwartz 混合矩、OS 与完整共形联合目标仍开放。

[NPG]: https://github.com/TheorySwampland/ising-model/blob/48a729d15f7fff5f7a7746963349c7dfac334e9e/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/native-process-globalization.md
[FNC]: https://github.com/TheorySwampland/ising-model/blob/48a729d15f7fff5f7a7746963349c7dfac334e9e/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/fixed-dose-native-collapse.md
[MS]: https://github.com/TheorySwampland/ising-model/blob/387d31403691ad471cde07debffd4647b82b4ed1/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/original-component-mass-spectral-mixture.md
[NPG 审稿]: https://github.com/TheorySwampland/ising-model/blob/48a729d15f7fff5f7a7746963349c7dfac334e9e/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/review-native-process-globalization.md
