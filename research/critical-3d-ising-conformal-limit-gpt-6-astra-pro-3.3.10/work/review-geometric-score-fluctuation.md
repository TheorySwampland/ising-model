# 非作者独审：实际几何得分涨落与弱不可见噪声分量

日期：2026-10-09。Unit Ising 3.3.10。
审查者：/root/trace_conformal；作者：root / Lacia。
完整审查 [geometric-score-fluctuation.md](geometric-score-fluctuation.md)
GS1–GS26、全部范围限定、失败记录及来源说明。

**结论：通过，无数学必改项。**
下述记录独立重建新投影、条件方差、finite-action 二阶恒等式和特征源
配对；没有把此前共享的 CW 定义或 M stencil 当成一次盲独立发现。
本审查者是 CW 作者，但未参与 GS 的新证明构造。

## 1. 依赖范围与原模型

GS 使用的始终是原临界自由 NN 自旋律 μ 的准确 HS coupling。
本次全文读 GS；又完整读回 AC §3 的 AC19 高 Hermite 残差方法、
AC20 的完整条件作用量与 disintegration 证明、D §4 的 D8–D11
实际 tracefree 普通方差接口，以及 CW 的 strain/trace 矩阵和完整
score 定义。此前这些输入的主稿及相应独审已按原批次读过。
没有为了 GS 重做全部旧定理或重跑有限检查。

新增 mixed-site 投影仅使用当前稿内给出的独立 Gaussian 分解，
并不引入另一种 posterior、连续临界 Gibbs 态或待证标度极限。
AC19 的 onsite 残差方法归属明确；GS 把它用于 ordered pairs，
并新增对整条自旋配置统一的下界。

## 2. 独立噪声分解及正确的统一正下界

对 0<ρ<λ−6β，给每条 NN 边一个方差 β 的独立 Gaussian，
给每个顶点方差 λ−ρ−6β 的独立 Gaussian，其和恰有 covariance
B−ρI。再加独立 √ρ G 即恢复原 covariance B。
这既给出了构造，也核对了 ζ_x 的方差是 λ−ρ。

条件于 B=(σ,ζ) 后 φ_x=A_x+√ρ G_x，所有 G_x 独立。
R_A 是 tanh(A+√ρ G) 到 span{1,G} 正交投影后的残差，所以
E R_A=E(GR_A)=0，且 ||R_A||₂≤1。
若其范数为零，连续性把 Gaussian 几乎处处的 affine 等式提升为
所有实数的等式；有界性迫使 affine 斜率为零，又与 tanh 非常数
矛盾。因此每个有限 A 都有 v_ρ(A)>0。

这里不能断言 inf_A v_ρ(A)>0，主稿也没有这样做。
它先在 ζ_x 上平均，再对有界区间 |(Bσ)_x|≤λ+6β 取最小值。
被积函数有界、连续、处处正，得到 GS5 的 q_*>0。
这一步对原自旋配置完全统一，不需要任何临界相关衰减。

## 3. 有向对正交性与投影系数

记 e_xy=R_{A_x}(G_x)G_y，x≠y。
其平方范数是 v_ρ(A_x)。两个不同有向对的内积可直接分情况：

- 四个端点不同，独立性留下中心变量；
- 同起点或同终点，另两个端点仍提供一个零均值因子；
- 首尾交叉但并非反向，提供 E(R_AG)=0 或另一个中心因子；
- 反向 (y,x) 的内积准确为
  E(R_{A_x}G_x) E(R_{A_y}G_y)=0。

所以 skew M 的正反边不会被错误地当作同一个投影方向。
对 V_M 的单项 tanh φ_u·φ_v 而言，只有 (u,v)=(x,y) 能与 e_xy
非零配对；其值是
M_xy·E[tanh φ_x R_{A_x}]·E[φ_yG_y]
=√ρ M_xy v_ρ(A_x)。反向项含 E[φ_xR_{A_x}]=0。
因此 GS7 的系数确实是 √ρ M_xy，投影就是 GS6 的 P_M。

条件于背景，R_{A_x} 的 Hermite degree 至少为二，再乘独立 G_y，
总 degree 至少为三。所有确定性二次多项式 Q 都在 degree≤2 的
闭 Gaussian chaos 中。非局部 ψ=Cφ 不破坏这点：C 的行在 ℓ1∩ℓ2，
其 Gaussian 线性和可由有限和在全部固定 Gaussian Lp 中逼近，
有限个线性和的二次乘积遂在 L2 中逼近。
条件背景均值是常数，不改变 Gaussian degree。

任一 onsite 函数也正交：在 x 处时留下 E G_y=0，在 y 处时留下
E R_{A_x}=0，其余位置同样由独立性归零。
故整个 Q+U 类都不改变这个条件投影。

条件方差先给 ρΣ|M_xy|²v_ρ(A_x)，再用
Var(F|σ)=E_ζ Var_G(F|σ,ζ)+Var_ζ E_G(F|σ,ζ)
及 GS5 得 ρq_*||M||HS²。这核对了 GS8 的 conditioning 顺序。
虽然 v_ρ(A) 不具有全 A 统一下界，条件正交投影仍是 L2 收缩；
有限正交族逐背景构造后形成全局收缩，故取全局 L2 closure 时的
距离下界也成立。没有依靠一个未经控制的 1/v_ρ(A) 系数界。

## 4. 对真实 A_K、J 的应用与反项范围

独立展开 K=M−κD：
\[
 \mathcal A_K
 =\psi^{\mathsf T}M\phi-\kappa\psi^{\mathsf T}D\phi
       -V_M+\kappa\sum_x\omega_x\phi_x\tanh\phi_x
       -\operatorname{Tr}K.
\]
因此 offsite nonlinear 项是 −V_M；其余属于允许的二次、常数或
onsite 类。J=ZQ_tf−A_K 中则为 +V_M。条件投影分别为 −P_M 和 +P_M，
GS12 的两条方差下界及其与 Z 无关性成立。

这里的反项类别是确定性二次多项式与 onsite 函数之和，允许固定
有限 mesh 上的任意有限确定性 Z。它不排除 offsite nonlinear
反项，不把背景依赖的分析投影 P_M 宣布成 φ-only 可观测量。

对 corrected NN stencil，每条无向边的两个矩阵方向各贡献
|u_i|²/(4a²)，所以
\[
 a^5\|M\|_{\rm HS}^2
 =\tfrac12 a^3\sum_{x,i}|u_{a,i}(a(x+e_i/2))|^2
 \longrightarrow\tfrac12\int|v|^2.
\]
系数 1/2 准确，非零 v 给严格正极限；uniform compact smooth
修正 u_a=v+O(a²) 支付全实网格 Riemann 极限。D 的系数是 O(1)，
其 HS² 仅 O(a^-3)，因此实际 K 的 HS² 为 O(a^-5)。

## 5. finite-action 二阶 IBP 的 trace 符号

AC20 的条件作用量确实保留无限 C 的 restriction 和外部线性项。
C_II≥(λ+6β)^-1 I，log cosh 只有线性增长，所以固定外部配置时
具有足够的 quadratic confinement；这里不要求 Hessian 为正。

令 δh=S_i h_i−∂_i h_i。第一次分部积分给
E(δh)²=E h_i∂_i(δh)。除了 h_i S_ij h_j 外，余项为
E[S_j h_i∂_i h_j−h_i∂_ij h_j]。
对前一项在 j 上再次分部积分，得到
E[(∂_j h_i)(∂_i h_j)+h_i∂_ji h_j]；最后一项准确抵消。
这独立核对 GS15。

令 h=Kφ 后，导数乘积是 Σ_ij K_ij K_ji=Tr(K²)，而不是 ||K||HS²。
Hessian 为 C_II−diag sech²φ，给 GS16 的确切公式。
条件 mean score 为零，故无条件 mean 也为零。

上界使用 Hessian≼C、|Tr(K²)|≤||K||HS² 与
Eφ_y²≤(λ+6β)²+λ。每行 K 至多七项，故
E||Kφ||²≤CΣ_x(Σ_y|K_xy|)²≤7C||K||HS²。
这证明 GS17 的 O(a^-5) 上界；不能将它的推导解释成 log-concavity。

## 6. Q_tf 的较小方差及匹配的两个尺度

L_tf=[M,B]−H_ω 的系数 O(1)、固定程、O(a^-3) 个活动行。
commutator 中的常向量 a^-1 部分准确抵消，H_ω 也只含有界 ω。
CW 的 spin-square 常数与实际 trace 矩阵保留后，
\(\tfrac12\sigma^{\mathsf T}L_{\rm tf}\sigma=T^0(E^a)\)，
其中 E^a 在每个顶点准确无迹。
因此 D11 给 E S_tf²≤Ca^-3；原立方对称与平移对称给 mean S_tf=0。
这里没有采用 scalar susceptibility。

用 ψ=σ+η、η 独立且 covariance C 展开 Q_tf，得到 spin 项、
Gaussian linear 项与 centered quadratic 项。条件于 σ 后，后二者
均中心且由奇偶性正交；与 spin 项也正交。因此二阶矩恰为 GS19
的三个项，quadratic 方差系数是 1/2。
中项可用 ||C||Σ_x(Σ_y|L_xy|)² 控制，末项用
||C||²||L||HS²/2 控制，均为 O(a^-3)。

由条件方差下界和上述上界，EA_K² 与 E J² 都为 Θ(a^-5)，其中
J 的上界明确要求 |Z_a|≤Z0。J+A_K=Z_a Q_tf 是准确等式，故其
乘 a^(5/2) 后的 L2 norm 为 O(|Z_a|a)。GS20 的三个幂次均正确。
固定 mesh 的第一项可称实际 pushforward 的 Fisher information；
该名称不提供 finite-time entropy、TV 或密度 Lq 控制。

## 7. 源指数配对与消失幂次

P_M 条件于 B 的 mean 为零，故它与所有 bounded original-spin
或 B-measurable 记录准确正交。这个陈述不涉及完整 J。

条件于背景，源的 Gaussian 部分是 Σt_xG_x，
t_x=b√ρ(Cf_a)_x。独立分解给
\[
 E_G[e_{xy}e^{iY}\mid\mathcal B]
 =e^{iY_{\mathcal B}}i t_y
       e^{-\frac12\sum_{z\ne x}t_z^2}
          E[R_{A_x}(G_x)e^{it_xG_x}].
\]
正号 i t_y 与排除 x 的指数求和范围均已重算；y 的 Gaussian
factor 已包含在该指数中。Cf 的 ℓ1/ℓ2 控制和固定 mesh 的 Gaussian
逼近使无限源合法。

R_A 消去常数与线性项，且
|e^(itG)−1−itG|≤t²G²/2，因此
|E R_Ae^(itG)|≤t²||R_A||₂(EG⁴)^(1/2)/2≤√3 t²/2。
于是每项为 O(|t_x|²|t_y|)，再乘投影的 √ρ M_xy。
Cf_a 的 sup norm 由 C 的 ℓ1 kernel 统一控制，实际
Σ|M_xy|≤Ca^-4，给 GS25–GS26 的
O(|b|³a^-4)=O(a^(5−3Δ))。
条件中 |H(B)|≤1 可直接保留；无需 M。
准确 Gaussian deconvolution 因子在目标区间趋一且有界，故保持该率。

## 8. 结论边界与审查处置

批准 GS1–GS26 的原模型结论及指定反项范围。
它同时展示普通方差的发散与一个明确投影的弱源响应消失，两者并不
矛盾。关键限制在主稿中均已保留：

- 条件辅助投影不是 φ-only 物理修正；
- GS26 不估计 J−P_M，也不支付完整 Ward cancellation；
- 二次/onsite 类的 ordinary L2 障碍不排除 offsite nonlinear 改进；
- 发散二阶矩本身不证明不紧、TV 分离或 finite-time 密度障碍；
- microscopic score 方差不是临界自旋或应力 mass gap；
- 同一有限非零 Z_T、实际 signed conformal 连接区及完整原题仍未证。

没有数值 checker：上述审查的证据是条件正交、闭 chaos、准确 IBP
和源配对的独立解析重建。无需改动 GS 正文中的数学结论。
