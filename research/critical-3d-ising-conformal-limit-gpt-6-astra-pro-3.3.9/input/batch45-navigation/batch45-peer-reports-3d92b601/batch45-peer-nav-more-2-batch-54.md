# 第五十四批：承载原方差量级主项的单条 RI 轨迹

Unit **Ising 3.3.10**。原非高斯共形标度极限仍 **OPEN**。

## 1. 新的已证概率事件

[完整证明](../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.10/work/isolated-ri-trajectory-leading-witness.md)强化第51批的条件采样事件。设 D 是由整个过去确定的真实存活域，完整 Gaussian 方差为 V_R，损失 L_D≤ε0V_R；独立新增量 I 的 level 为 θ/R。

沿用第51批高势点集合 A_D、固定保留邻点 b_v，以及在加入 I 之前的真实 D 上计算的标记
\[
 h_D(v)=1_{A_D}(v)w_R(v)F_D^{(v)}(v)F_D^{(v)}(b_v).
\]
当每个实数 R≥R0 时，存在事件 E_iso，使
\[
 \mathbb P(E_{\rm iso}\mid\mathcal F_{\rm past})
 \ge\delta_\theta:=\frac{e^{-56\theta}}{8B_\theta}>0,
 \tag{1}
\]
且在该事件上，**恰有一条完整 RI 轨迹进入原尺度盒 J_floor(R)**，该轨迹 ω* 满足
\[
 X_D(\omega^*):=\sum_{v\in A_D\cap\operatorname{range}(\omega^*)}h_D(v)
 \ge\kappa_\theta V_R,\qquad
 \kappa_\theta=\frac{ca^4}{344064\gamma C_wB_\theta}>0.
 \tag{2}
\]
这里 a=e^(−3/2)、c=3/4、Cw=(1+√(2π))³、Cg=3π/16、γ=g(0)，
Bθ=1+8Cg/(θc^(1/3))+2γ/(θc)，
R0=max(2,θ/γ,48/a²)。
常数可很小，但对固定 θ>0 不随 R 衰减。

轨迹可反复出入盒子；盒内轨迹迹集未必连通，邻点 b_v 未必在轨迹上。未进入盒子的其他 RI 轨迹依然存在。该结论没有把完整轨迹替换为一次 excursion 或预先指定的有限路径。

## 2. 有限强度 Poisson 抽取

原规约的 capacity 采用每条有向边跳率一。盒上等于1、盒外作线性下降的 ℓ∞ tent 函数给确切 Dirichlet 能量
\[
 \operatorname{cap}_g(J_n)\le
 \frac6{n^2}\sum_{j=n}^{2n-1}(2j+1)^2
 =56n-2/n.
\]
所以进入盒子的轨迹数为 Poisson(λ_R)，其中 λ_R≤56θ=:λ*。

第51批已给并集标记超过 kθV_R 的概率至少 p0=1/(4Bθ)，其中 kθ=θca⁴/(768γCw)。并集标记不超过各轨迹标记之和。Campbell 公式因此给
\[
 p_0\le u\int\min\!\left(\frac{X_D}{k_\theta V_R},1\right)d\nu.
\]
取 r=p0/(2λ*)，定义成功轨迹型 T_D={X_D≥rkθV_R}。小标记部分贡献至多 rλ_R≤p0/2，故成功型强度 μ_D=uν(T_D)≥p0/2。独立 Poisson 分类随即给
\[
 \mathbb P(E_{\rm iso}\mid\mathcal F_{\rm past})
 =e^{-\lambda_R}\mu_D\ge e^{-56\theta}/(8B_\theta),
\]
并得到(2)。整个证明保留原 RI 轨迹律与整个过去的独立性。

## 3. 可用于真实损失的单轨迹积分

记轨迹的有限盒内迹为 K_R(ω*)，在实际 D 上的完整方差损失增量为
\[
 J_R(D,\omega^*)=V_D-V_{D-K_R(\omega^*)}\ge0.
\]
在 E_iso 上，K_R⊂I，所以真实新增量的完整损失至少 J_R。即使保留全部盒外轨迹，此比较也成立，因为这里只用完整方差的域单调性。

单点 Poisson 积分精确给
\[
 \mathbb E[1_{E_{\rm iso}}J_R\mid\mathcal F_{\rm past}]
 =e^{-\lambda_R}u\int_{T_D}J_R(D,\omega^*)\nu(d\omega^*).
 \tag{3}
\]
对于原 level α/R 的两段独立分割 θ=α/2，令 H={L_D≤ε0V_R}，原总保留源响应满足
\[
 \frac{\mathbb E d_{\rm fin}}{V_R}\ge
 \varepsilon_0\mathbb P(H^c)
 +\mathbb E\!\left[
 1_H e^{-\lambda_R}\frac{u}{V_R}
 \int_{T_D}J_R(D,\omega^*)\nu(d\omega^*)\right]
 -2\left(1-e^{-\alpha/(\gamma R)}\right).
 \tag{4}
\]
端点费用在原未条件化总期望中控制；没有把条件于成功事件后的端点占据概率误写成原单点概率。

## 4. 进展的准确边界

新支付的是(1)–(2)：多轨迹并集事件能以固定概率集中到一条原 RI 轨迹，并排除其他进入同一盒子的轨迹。式(3)–(4)则提供对应的真实 full-loss 积分。

**尚未证明该积分达到 V_R 量级。**成功标记 X_D 是预增量二点势乘积，并不自动下界 J_R；四点抵消和单条轨迹内的实际图更新仍须控制。已有有限 restoration-path 证书也不能未经论证替代这里可能不连通的盒内迹。

完整[独审](../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.10/msg/isolated-ri-trajectory-leading-witness-independent-review.md)、来源、[scope](../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.10/msg/review-batch54-scope.md)保持这一边界。新方向首先由本稿作者提出，root随后讨论提取与适用范围，作者最终采用Campbell精化；形成者均不贡献独审票。
