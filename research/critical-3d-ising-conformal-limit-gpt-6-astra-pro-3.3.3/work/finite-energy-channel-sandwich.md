# 有限能量下完整 Gaussian／erasure 能量夹逼与同尺度大强度尾

第55批经[完整非作者审稿](review-finite-energy-channel-sandwich.md)采用；下文待审等陈述为原冻结阶段。所有数学正文保持，root 的前置重算和 CS17 贡献计为作者侧参与。[当前来源与适用范围](../input/finite-energy-channel-source-audit.md)。

2026-10-08 UTC。Ising 3.3.3，作者 retained_profile_continuation。独立候选，待完整非作者复核；冻结前 root 快速重算过单点比较，并提出第 6 节的谱包络组合。这些交流属于作者侧参与，不计独立审稿。

本文保留每个真实 hybrid 背景中的随机目标半差，证明完整 Gaussian 预测能量介于两种完整独立 erasure 预测能量之间。下侧正好是原 rational erasure 的固定倍数强度；原最大单点 precision 趋零时，Gaussian 与该原 erasure 的 R-first 大强度 hard-record 能量尾相等。这个相等没有证明共同的尾为零。观察支持可以是整个无限 strip，目标可以在其外部；没有把 full erasure 换成 RP 的 retained mask。

## 1. 原有限实验与本点以外的背景

令 μ 为有限图 Λ 上零场 pair-ferromagnetic Ising，所有原耦合有限。对需要比较的观察点假设
\[
\sum_{j\ne i}J_{ij}\le J_*<\infty,\qquad
\nu=\operatorname{sech}^2 J_*>0.
\tag{CS1}
\]
取共同已知的辅助记录 C，独立于原 spin sample。共同初始 hard set K=K(C) 以及要比较的观察集 I=I(C) 可由 C 确定；置 O=(C,σ_K)。所有新增 flags 和 Gaussian noises 条件于 C 独立，且独立于 spins。目标 F 可为任意实 L² 函数 F(σ,C)，不能依赖新增 channel 的噪声或 flags。有限确定几何是 C 常数的特例。

对有限非负 precision s_i，新增 Gaussian 记录与 erasure 记录分别为
\[
\mathsf G_s=(\sqrt{s_i}\sigma_i+N_i)_{i\in I},\qquad
\mathsf E_\pi=(B_i,B_i\sigma_i)_{i\in I},\quad
B_i\sim{\rm Bernoulli}(\pi_i)\text{ 独立}.
\tag{CS2}
\]
N_i 条件于 C 独立标准正态，所有 failure flags 都保留。给定 C 后参数确定；不允许它们再依赖 spins。记
\(\mathcal P(\mathcal A;F)=E[E(F\mid\mathcal A)^2]\)。
共同最终 hard record 是 \(\mathsf H=(C,\sigma_{K\cup I})\)。

相邻 hybrid 只在一个站点 i 用不同 channel；令 A 包含 O 及其他各站点所选的完整 Gaussian 或 erasure 坐标，排除本点 channel。若 i 已在 K，新增两种 channel 的目标 gain 都为零。否则，给定所有其他 spins 后，本点新增 channel 尚未出现，故
\[
m=E[\sigma_i\mid A]
=E\!\left[\tanh\!\left(\sum_{j\ne i}J_{ij}\sigma_j\right)\middle|A\right],
\qquad v=1-m^2\ge\nu.
\tag{CS3}
\]
其他站点上任意大的已观测 Gaussian fields 不改变这一点：在给定其 spins 后，它们的 likelihood 不依赖 σ_i。邻点 hard pins 也只占原 CS1 中的耦合总量。这是实际条件背景的有限能量界；不是从 E m² 推出的随机分母界。

共同记录只能具有上面声明的结构。包含 σ_i 的额外非局部 spin 事件、在本点另加的未有界 field 或 channel，均不能未经检查放进 A 或 O。共同 hard set 若由 spin-dependent 选择产生，也不属于本定理声明的 K(C) 类。

## 2. 单点计算保留随机半差

在这个同一 A 下令
\[
a=\frac{E[F\mid A,\sigma_i=+1]-E[F\mid A,\sigma_i=-1]}2 .
\tag{CS4}
\]
a 可与 m、全部其他观测和 C 相关；不取其零场上包络。给定 σ_i 后，本点 channel 独立于 F 和 A，所以二值回归给两种新增条件预测能量
\[
{\cal J}_{G,i}(F\mid A)=a^2 M(s_i,m),\qquad
{\cal J}_{E,i}(F\mid A)=a^2\pi_i v,
\quad
M(s,m)=E\big(E[\sigma\mid\sqrt s\,\sigma+N]-m\big)^2.
\tag{CS5}
\]
这里 J 是条件于 A、再平均本点 channel 的 gain；无须 E F=0。令 v_s(m)=v-M(s,m)。标量最佳线性预测给
\[
M(s,m)\ge\frac{s v^2}{1+s v},
\qquad
\frac{M(s,m)}v\ge\frac{s\nu}{1+s\nu}.
\tag{CS6}
\]
例如把 σ−m 投影到 \(\sqrt s(\sigma-m)+N\)：协方差为 \(\sqrt s\,v\)，观测方差为 1+sv，即得第一式。

为得另一侧，直接计算 BPSK 的两个 Gaussian densities 并对标准正态 N 对称化，得到
\[
\frac{v_s(m)}v
=e^{-s/2}E
\frac{\cosh(\sqrt s\,N)}
{1+v\sinh^2(\sqrt s\,N)}
\ge k(s),\qquad
k(s):=e^{-s/2}E\operatorname{sech}(\sqrt s\,N)=v_s(0).
\tag{CS7}
\]
具体地，若 \(p_\pm=(1\pm m)/2\)、\(\varphi_\pm(y)=\varphi(y\mp\sqrt s)\)，则左边是
\(\int\varphi_+\varphi_-/(p_+\varphi_++p_-\varphi_-)\,dy\)。
分母写成 \(\varphi(y)e^{-s/2}(\cosh(\sqrt s y)+m\sinh(\sqrt s y))\) 后，对 y 与 −y 取平均即得等号。因 v≤1，分母至多 cosh²，得到不等号。s=0 时各式连续成立，k(0)=1。

因此定义
\[
\pi_i^-(s_i)=\frac{\nu s_i}{1+\nu s_i},\qquad
\pi_i^+(s_i)=1-k(s_i),
\]
就有逐背景、逐目标的夹逼
\[
a^2\pi_i^-(s_i)v
\le a^2M(s_i,m)
\le a^2\pi_i^+(s_i)v .
\tag{CS8}
\]
另有 \(0\le1-k(s)\le\min\{s,1\}\)：平衡先验的 innovation 公式
\(M(s,0)=\int_0^s E(1-m_t^2)^2dt\le s\) 即可，或直接微分上面的有限 Gaussian density。ν=1 只适用于 J_*=0 等确有相应方差下界的场景；不把下侧强度 να 改为 α。此夹逼是平方预测能量结论，不声称两个 channels 的 Blackwell 等价或输出 TV 接近。

## 3. 完整有限记录的精确夹逼

在全部 Gaussian 与全部 erasure 之间按任意确定顺序逐坐标替换。每一相邻对的其他观测背景 A 具有完全相同的 joint law；CS3—CS8 在其每个未 pinned 分支上成立，pinned 分支的差为零。共同的 \(\mathcal P(A;F)\) 消去，先平均 A，再 telescope，给
\[
\boxed{\quad
\mathcal P(O,\mathsf E_{\pi^-(s)};F)
\le\mathcal P(O,\mathsf G_s;F)
\le\mathcal P(O,\mathsf E_{\pi^+(s)};F).
\quad}
\tag{CS9}
\]
可以减去同一个 \(\mathcal P(O;F)\) 得到共同 hard record 后的新增能量比较。该证明从未拆开 E[a²M(s,m)] 中相关的两个随机因子，也没有使用条件 covariance 的 Loewner 上界、DSS、Gibbs spectral gap 或外部目标的确定 half-jump 包络。

各新增记录都是 H 所确定的 spins 经过独立单点 channel 的结果。因此
\(E[F\mid\mathsf H,\mathsf G_s]=E[F\mid\mathsf H]\)，erasure 同理。真正嵌套的是各记录与 H 的联合扩展；由条件投影收缩，CS9 的两侧和中间项均不大于 \(\mathcal P(\mathsf H;F)\)。

## 4. 原 rational family 与 R-first 高强度尾相等

本节 q_i≥0 是确定数；若观察子集由 C 选择，q_* 在全部候选站点上取确定的 supremum。取 \(s_i=\alpha q_i\)，并记原 rational family
\[
\mathsf E_\alpha:\quad
\pi_i(\alpha)=\frac{\alpha q_i}{1+\alpha q_i},
\qquad \mathsf G_\alpha=\mathsf G_{\alpha q}.
\tag{CS10}
\]
下侧 CS9 精确等于 E_{να}。若 \(\alpha q_*:=\alpha\sup_iq_i\le1/2\)，则
\(1-k(\alpha q_i)\le\alpha q_i\le2\alpha q_i/(1+2\alpha q_i)\)。
独立 thinning 给 erasure 的预测能量随各 inclusion probability 递增。定义
\(\Delta_\bullet(\alpha;F)=\mathcal P(\mathsf H;F)-\mathcal P(O,\mathsf\bullet_\alpha;F)\)，则
\[
\boxed{\quad
\Delta_E(2\alpha;F)\le\Delta_G(\alpha;F)
\le\Delta_E(\nu\alpha;F)\qquad(\alpha q_*\le1/2).
\quad}
\tag{CS11}
\]
右不等式对每个 α≥0 都成立。所有 gap 非负；原 Gaussian channel 的 degradation 和 erasure thinning 还分别给两家 gap 对 α 递减。

现在允许 R 变化，保留同一个模型的 uniform ν>0、同一个 R 上的原 spins、几何、目标 F_R、q_R 和最终 H_R。假设
\[
q_{R,*}\longrightarrow0,\qquad
\sup_R\operatorname{Var}(F_R)<\infty .
\tag{CS12}
\]
每个固定 M>0 上，CS11 的左不等式最终成立。故先取 R 的 limsup、随后令 M→∞，固定倍数 2 与 ν 只重参数化强度，得到
\[
\boxed{\quad
\lim_{M\to\infty}\limsup_R\sup_{\alpha\ge M}\Delta_G(\alpha;F_R)
=
\lim_{M\to\infty}\limsup_R\sup_{\alpha\ge M}\Delta_E(\alpha;F_R).
\quad}
\tag{CS13}
\]
形式上，两家 supremum 都等于其在 M 的值；这些 limsup 随 M 递减且介于 0 与统一 variance 界之间。CS11 于是从两个方向比较其极限。这只比较两家尾，没有排除其共同值非零。没有把固定 R 后 α→∞ 的事实交换成 CS13 的顺序。

## 5. 原 critical free state、完整 countable records 与 strip

在原三维均匀最近邻 critical free state 中，有限 free outer boxes 都有 J_*≤6β_c，统一取 \(\nu=\operatorname{sech}^2(6\beta_c)\)。每个固定 R，保持原 full Gaussian source、实际 λ_R、V_R 及
\[
w_i=e^{-|i|^2/(2R^2)},\qquad
q_{R,i}=\frac{w_i r_R(i)}{\lambda_R},\qquad
0\le r_R(i)\le L<\infty,\qquad
I_R=\{i:r_R(i)>0\}.
\tag{CS14}
\]
profile 可以是固定宏观 strip 的指示，也可有 Gaussian 小尾；这里不需要 r 的连续性、边界正下界或 I_R 有界。硬记录确实包含完整 I_R。CS14 未把 bulk λ_R 换成 plane normalization。

原有限式的 passage 如下。先固定 R、有限 added-channel set、有限 common hard-pin set、bounded local target，并保留全部 C。过真正的 free outer-volume limit；有限 spin joint atoms 收敛，施加同一个有限 channel kernel 使 joint TV 收敛。对 |F|≤A，
\(\mathcal P(\mathcal O;F)=\sup_{|g|\le A}E[2Fg(\mathcal O)-g(\mathcal O)^2]\)，
所以 bounded-target posterior energy 对这个 joint TV 连续。随机 spin-independent 几何可先给定 C，再用此有界性平均；这没有重采样或更换原 spin law。

在已经得到的无限态中，bounded local targets 对 L² 稠密，且任意 conditional expectation 都是 L² contraction，故比较扩展到每个固定 R 的任意 L² target。对通常的
\[
F_R=\Phi\!\left(
\frac{\sum_j w_j\phi_1(j/R)\sigma_j}{\sqrt{V_R}},\ldots,
\frac{\sum_j w_j\phi_m(j/R)\sigma_j}{\sqrt{V_R}}
\right)
\tag{CS15}
\]
可直接先去掉固定 R 的 source cutoff：bounded φ_a、Lipschitz Φ 和 w∈ℓ¹ 给一致于 spins 的 target tail。若 Φ one-Lipschitz，则独立副本和原 nonnegative covariance 给
\(\operatorname{Var}F_R\le\sum_a\operatorname{Var}A_{a,R}\le\sum_a\|\phi_a\|_\infty^2\)。
目标的系数可全部位于 I_R 外；这里没有要求 support 在观察域内。

随后增加共同 hard-pin 截断 K∩Λ_L；再穷尽 added observation coordinates。所有 flags/noises 预先耦合一次，递增 sigma-fields 的 conditional expectations 在 L² 收敛，所以 CS9—CS11 对完整记录成立。几何元数据 C 始终保留；有限 pin 集先取无限态后再增长。固定 R、α 时，
\(\sum_i\pi_i^\pm(\alpha q_i)\le\sum_i\alpha q_i\le\alpha L W_R/\lambda_R<\infty\)，
erasure retained sites 因而几乎处处有限，但所有 absence flags 仍属于记录；完整 Gaussian noise sequence 不要求落在 ℓ²。以上步骤全部先于改变 R。

同一 SQ list 上 λ_R≥cR^{3/2}，所以 \(q_{R,*}\le L/\lambda_R\to0\)。CS13 因此在这些真实 full records 上成立，也适用于其任何既有子列；不需要 δ_R→0，更没有断言这种 Binder-vanishing 子列存在。原问题所需的 hard-strip recovery 仍等价于证明 CS13 的共同值为零。

RP 的 actual retained rule 使用 off-diagonal row 阈值 1/2，其完整 noised finite-record pruning 只在 erasure 强度 γ 满足 γL≤1/4 时可用。CS9 下侧对应 γ=να；若另满足 RP 的固定 profile 类、同 SQ 上 δ_R→0 以及目标类等全部前提，γ=να 的 erasure 才在 ναL≤1/4 范围具备已证明的 retained 有限记录结论。这个受限结论不提供 α→∞ 的 erasure-to-hard recovery，也不能删掉强度条件。完整 erasure、retained erasure 与最终 hard record 仍为三个不同实验。

## 6. 有限正 envelope 的另一项谱上界

这一节是 root 提供的组合，独立于 CS9 的随机半差证明。限于无共同初始 pins 的有限原 zero-field 图；令 Z 为非负系数的外部线性目标，h=E[Z|σ_I]，D=Λ\I，B 为完整内边界。沿用 HG 的 free exterior coordinate envelope
\[
c_i=\sum_{j\in D}b_jG_{D\cup\{i\}}(i,j)\ (i\in B),\quad
c_i=0\ (i\in I\setminus B),\qquad
\ell=\sum_{i\in I}c_i\sigma_i.
\tag{CS16}
\]
HG 的 normalized DSS 推导给 h 与 ℓ−h 在 I 的 spin configurations 上都递增。给定全部 Y_I 后，实际 posterior 仍 ferromagnetic，故 FKG 给
\(\operatorname{Var}(\ell\mid Y)-\operatorname{Var}(h\mid Y)
=\operatorname{Var}(\ell-h\mid Y)+2\operatorname{Cov}(h,\ell-h\mid Y)\ge0\)。
对 HG 的 BL 外部目标 F，先用同支持的正 envelope Z 得 Δ(F)≤Δ(Z)。随后只对内部线性量 ℓ 用最佳 Gaussian-coordinate linear predictor，得到
\[
\boxed{\quad
\Delta_s(F)\le E\operatorname{Var}(\ell\mid Y)
\le c^{\mathsf T}\!\left[
G_I-G_I S^{1/2}(I+S^{1/2}G_I S^{1/2})^{-1}
S^{1/2}G_I\right]c=:\mathfrak S_s(c).
\quad}
\tag{CS17}
\]
其中 S=diag(s_i)。这只是用观测的实际 covariance 计算一个 linear trial，目标 law 仍为 Ising；I+S^{1/2}G_I S^{1/2} 总可逆，不要求先定义 G_I^{-1}。所有 I 内 Gaussian 坐标都保留。它界的是 h 的 posterior variance，避免把外部 Z 的总 MMSE 直接当作 hard/soft gap。

若 S=αQ、Q>0，置 A=Q^{1/2}G_IQ^{1/2}、u=Q^{-1/2}c，则
\(\mathfrak S_{\alpha Q}(c)=u^{\mathsf T}A(I+\alpha A)^{-1}u
\le\min\{c^{\mathsf T}G_Ic,\alpha^{-1}\sum_i c_i^2/q_i\}\)。
有限谱表达可以保留比最后的 inverse-precision 和更细的信息；它尚没有给尺度统一的谱质量控制。比如固定数目的 O(R) planar faces 上，置 \(B_0=\sum_a\|\phi_a\|_\infty^2\)，仅用 SQ 的 c_i²≤C B_0λ_R/R³ 与 planar covariance row sum≤Cλ_R/R，所得 cᵀG_Ic 上界仍为 C B_0λ_R²/R²。它没有证明真实谱预算发散，但不能给所需统一 bound。对于整个无限 Gaussian strip，HG 已证明这同一个确定 c 的 \(\sum c_i²/q_i\) 为∞；CS17 在未先证明 ℓ 的 L² 定义及相应谱预算前，不能直接取整面极限。CS9—CS15 的完整-record 比较不依赖这项确定 envelope。

## 来源、角色与仍缺的量

CS5—CS8 的二值计算继承 EG 的原 one-site regression / linear trial，以及 HG7 的精确 biased-BPSK formula；本稿在同一真实背景中重新写出其组合。HG 的完整 192 LF 再次读过；EG 此前读取的 published LF 1—122 及原 v3 LF 1—170 保留为实际基础读取范围。SQ 的同一个 245-LF blob 在本人 WF 独审时全文读取，这里只用既有 λ_R 下界与 declared calibration。

此次先读 NI 的 total-covariance / conditional-channel 段和 WF1—WF8，判断仅其 covariance 一阶预算不能直接替代 pin-conditioned 半差平方或倒方差。本稿未将这种替代作为任何一式的前提。NI / WF 的旧数学与完整审稿不修改。root 对 CS6—CS9 做过快速重算，并提供 CS17 的 FKG-to-linear-spectrum 组合；这些贡献明确保留，完整非作者审稿另做。作者也是 RP 作者及 UE 的 target-support 扩展贡献者，不是它们的独立审稿人；UE 不作 strip 外恢复的输入。

精确源身份、实际读取范围、冻结角色另存于随附 source-identities.json。没有新数值测试，其他 unit 或既有 frozen 文稿均不修改。此批次解决的是实际 random-half-jump channel comparison 与极限顺序；尚未控制 CS13 的共同 hard/soft 尾，也未给 microscopic-plane CP17、正 Binder 幅度或完整非高斯共形极限。
