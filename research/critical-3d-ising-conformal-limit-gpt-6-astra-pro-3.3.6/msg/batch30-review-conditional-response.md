# SR：实际选取 Gaussian 池的条件响应余项，完整非作者独立审查

Reviewer：**/root/peer_survey_early**，Ising 3.3.6。对象是 /root/conformal_os_bridge 与 /root 共同开发后冻结的 selected-response-residual-investigation/conditional-mean-response-residual.md，**283 LF / 20325 bytes**，SHA256 **6c816ace61ecb4ff1e62ac36f9cd472308a0b80bfc03ace7aacc5dab4074cc90**，Git blob **874e7120f2d7c6465745dfea6a516b601c1e4434**。审查覆盖全部 SR1–25、未编号推导、实际源律与信息域、零端点、无限计数构造、量词、来源和明确非结论。

## RSR1. 结论、身份和精确对象

**PASS within the stated scope。必改 0，阻塞 0，未解决审查异议 0，reviewer proof repairs 0。** 无需修改这份作者冻结正文。这是本人对 SR 的一份完整非作者审查；作者侧 root 的复核不计入独审。

我未参与 SR 开发，未收到或阅读其 live 稿；冻结交付后才审查新公式。我是上游 PN 的独立审者，其旧报告是本文采用的一份来源；该旧票不替代或增加本次 SR 票。本人另为 CE/CM 作者，收到 CM 独审的后续作者接收属于另一流程，不是 SR 开发或审稿票。本报告的逐式重建均为核验冻结稿已给出的证明，没有向作者提供补证或要求数学修补。

其余三件作者冻结身份为：source-ledger.md，78 LF / 12772 bytes，SHA256 cced4b1d1e40df5b6768af16cd6638f30d3787199b03d9cf5731f01701963356；source-manifest.json，632 LF / 29184 bytes，SHA256 330d84c0ca1525ea2e2678aecdb113112dbad84e16ad87d2aeb6856c3f38fa16；author-freeze.json，302 LF / 11340 bytes，SHA256 6fb3225551920d85ca13d82a82583de20539be4d0e308fd29810612ebfa92b35。四件均已亲自完整阅读并核字节。历史 checkpoint 的 42 LF 也已全读；它保留早期未闭合措辞及较松的二元 bound，未被倒写为最终结论。

成立的中心结论是：原 pre-color 有界选取、原 Gaussian 剂量、原普通完成池中，**literal full tanh probe 的 canonical 条件投影**满足
\[
 |\mathcal R_{\rm pool}|\le C_1\alpha^{3/2}+C_2\alpha\sqrt{s},
 \qquad
 \mathcal D=\kappa^2\alpha vK+o(\alpha),
 \quad K=\int(U-E[U\mid\mathcal O])^2d\nu,
\]
其中 \(s=\lambda/W\to0\)，\(c_G\le v\le1\)，任意已经指定的固定 B、全实 \(R\to\infty\)、正 \(\alpha_R\to0\) 联合极限均适用，不要求 \(s_R/\alpha_R\to0\)。更强的 norm 近似另保留其充分条件 \(s_R=o(\alpha_R)\)。这不是任意池 probe 的响应消失定理，也没有构造正质量 collapse family、支付正原池幅度或证明 Binder floor。原非高斯共形标度极限仍 OPEN。

## RSR2. 原律、归一化及来源合同（SR1–5）

每个固定实 \(R\ge1\) 先使用已构造的无限临界自由零场最近邻态和完整 \(\ell^1\) Gaussian；\(V,W,\lambda\) 均是原态、原源的量。\(w_0=1\)、\(G(0,0)=1\) 保证 \(\lambda>0\)，而非负相关与对角项保证 \(V>0\)。\(G\le1\) 给 \(0<s\le1\)。PN7–8 的原 Gaussian/IR 计算给 \(s\le C/R\)，原正谱卷积上界给 \(v\le1\)，SSG31 的逐项 Gaussian 卷积下界给 \(v\ge c_G>0\)。这些是原 homogeneous critical 状态上的估计，没有搬到任意有限删图。

两份 generating/target ordered prior 都保留 \(\pi(a,b)=w_aw_bG(a,b)/V\) 及所有重复 marks；两整数 currents 的源是 \(a\triangle b,\varnothing\)。\(\beta\) 是原普通完成的完整记录，E 是其原 site pool，包含 queried-zero endpoints。本文没有用四源 Q 或 fresh terminal physical pair 替换原 joint，也没有重新定义池。

实际 \(j\) 在 coloring 之前可测、\(0\le j\le B\)，但不必 \(\beta\)-可测。所有投影用同一 \(\nu/m\)，所有 norm 和 energy 用未归一 \(\nu=j\overline P\)；条件 Jensen、Hölder 和正交性因此没有额外 m 因子。零质量仅形成零未归一量，不构造条件概率。

WPV25–26 / OPP21 的未选原池矩为 \(E W_E^2\le2\lambda^2/p_{\rm D}^2\)，其中 \(p_{\rm D}=\tanh^2\beta_c\)。先支付该未选矩，再乘 \(j\le B\)，才得到 \(\int W_E^2d\nu\le A_B\lambda^2\) 和 \(\int r^2d\nu\le A_Bs^2\)。没有在完整 integer selection 之后重新假设 queried-even bits 随机或独立。

SSG/SAC 给真实 physical marginal 的密度 \(h\) 相对独立参考 \(\eta=\mu\otimes\mu\)，以及 \(g_\nu\le Bh,\ \|h\|_2^2\le2\)。参考 \(\eta\) 的独立性只用于 Cauchy 的参考矩：
\[
 \int X_i^4d\nu\le B\sqrt{2E_\mu X^8}\le\sqrt{210}B=K_B,
 \qquad
 \int U^4d\nu\le B\sqrt{2E_\eta U^8}
 \le105\sqrt2B=Q_B.
\]
所用原非负源 Wick ceiling 为 \(E_\mu X^8\le105\)。旧 SSG29 的 \(u_2\le3\sqrt3B\)、\(u_6\le3\sqrt{105}B=H_B\) 也保持原密度和原 V。没有把实际选取后的两个 physical replicas 假定独立。最后，\(\mathcal H\supset\mathcal O\) 包含完整 physical pair，故 U 为 \(\mathcal H\)-可测，\(K=u_2-I\) 是同一 Hilbert 空间的严格正交恒等式。

## RSR3. 实际全局相位及唯一 site 剂量（SR6–8）

我直接重读 SSG2 的 kernel 后复核了所用 involution。给定所有原 pre-color 数据，先为每个完整 raw component 取独立公平 q；原 coins 只在 equal-q 边使用，最后取独立公平 augmented-component first signs。把全部 q 反号并把全部 first signs 反号，equal-color eligibility 和 augmented graph 均不变，物理第一副本反号、第二副本不变；只反号全部 q 则只反号第二副本。原数据、E、\(\beta\)、j 固定，两种变换保测度。因此 \(\int U\,d\nu=0\)。

这一点需要 pre-color 选择，不能仅写“噪声前选择”而允许任意 spin-dependent j。作者已明确排除后者。即使 j 不在 \(\beta\) 内，变换仍保持 j；无需把其未来 Bayes 因子删去。

对
\[
 \mathcal A=\sigma\{\beta,j,(\sigma_z^1\sigma_0^1)_z,(\sigma_z^2)_z\},
 \quad \epsilon=\sigma_0^1,\quad U=\epsilon U_*,
\]
每个 \(\mathcal A\) 事件都在第一翻转下不变，而 \(\epsilon=\pm1\) 被互换，故两个事件的选取概率相等。这直接证明 \(E[\epsilon\mid\mathcal A]=0\)，不是把一个概率为零的无限 spin configuration 当作条件事件。可数坐标和有限群作用均可测。\(U_*\)、E 和 \(W_E\) 由 \(\mathcal A\) 决定。

给定 \(\mathcal A\)，第二副本的全部信号已知，其独立噪声不提供 \(\epsilon\) 信息。第一副本在原有限 E 上有系数 \(c_z=\sqrt{\alpha w_z/\lambda}(\sigma_z^1\sigma_0^1)\)；高斯 likelihood ratio 的对数是 \(2\sum c_zY_z^1\)。所以
\[
 L=t\epsilon+\sqrt tZ,\qquad t=\sum_{z\in E}c_z^2=\alpha W_E/\lambda,
 \qquad E[U\mid\mathcal A,Y_E^1,Y_E^2]=U_*\tanh L.
\]
此处没有 OPP9 的 factor two，因为那是另一 enlargement 下仍未知的共同 component sign 由两通道观察；本处第二 replica 已全揭示。E 为 site set，反复出现的 marks/edges 不重复计入 dose，原 repeated-label 概率仍保留。

二元 posterior 恒等式给 \(Q(t)=E_+\tanh^2L=E_+\tanh L\)。利用 centered Gaussian 的奇函数均值为零及 tanh 一阶 Lipschitz，\(0\le Q(t)\le\min(t,1)\)，含 \(Q(0)=0\)。条件投影增大、再 Cauchy 得
\[
 I\le\int U_*^2Q(t)d\nu=\int U^2Q(t)d\nu
 \le\frac{\alpha}{\lambda}
       \sqrt{\int U^4d\nu\int W_E^2d\nu}
 \le\sqrt{A_BQ_B}\alpha=D_B\alpha.
\]
全部是未归一范数；不需要 mass floor、Binder collapse 或 colored-variance collapse，也没有给实际观察者增加 oracle。

## RSR4. 可观察 baseline 和它的响应（SR9–11）

固定完整 pre-noise 变量后，\(\zeta_i\) 为独立 \(N(0,r)\)，池外 noise sums 为独立 \(N(0,1-r)\)。由 PN16，作者的 \(F^{\mathcal H}\) 正好是池外噪声条件积分。固定 j 只改变 pre-noise law，不改变这些高斯核。

\(T_{E,i}=\sum_{z\in E}\sqrt{w_z/W}Y_z^i\) 和 r 均 \(\mathcal O\)-可测，所以 \(H_0=\frac12[1+\gamma_{1-r}(T_{E,1})\gamma_{1-r}(T_{E,2})]\) 是合法 bounded baseline。它没有减去未知 \(\mu_{E,i}\)。对 pre-noise 数据积分后的均值将 r 与 \(1-r\) 相加为 1，恰得 \(\frac12[1+g(\mu_{E,1})g(\mu_{E,2})]\)。

我复算 Hölder 的幂和系数：
\[
 |2\int UH_0d\nu|
 \le\frac{\alpha}{s}\int |U|r^2d\nu
 \le\frac{\alpha}{s}Q_B^{1/4}
       \left(\int r^{8/3}d\nu\right)^{3/4}
 \le Q_B^{1/4}A_B^{3/4}\alpha\sqrt{s}.
\]
用的是 \(r^{8/3}\le r^2\) 而不是未知高阶池矩。\(s>0\) 的除法后只剩 \(\sqrt s\)，没有除以 \(\alpha\) 或 mass。常数部分由 \(\int U=0\) 精确消去。

## RSR5. Baseline 差的全部 signal/noise 成本（SR12–14）

令 \(d_i=\mu_i-\mu_{E,i}\)。对两 \(\gamma\) 因子只作一次乘积拆分，其 Lipschitz 性给
\[
 2|F^{\mathcal H}-H_0|
 \le |d_1|(|\mu_2|+|\zeta_2|)
    +|d_2|(|\mu_{E,1}|+|\zeta_1|).
\]
原 \(v\le1\) 给 \(\|\mu_i\|_4\le\sqrt\alpha K_B^{1/4}\)。又 \(W_E^4\le W^2W_E^2\)，故 \(\|\mu_{E,i}\|_4\le\sqrt\alpha A_B^{1/4}\)。Minkowski/Hölder 对两个 signal products，保留 half factor 后，给 \(a_B\alpha\)，其中 \(a_B=\frac12(K_B^{1/4}+A_B^{1/4})^2\)。

对每个 noise product，\(d_i\) 是 pre-noise 可测，条件 noise 独立，因此
\[
 \int d_i^2\zeta_{3-i}^2d\nu=\int r d_i^2d\nu.
\]
分别有 \(\int r\mu_i^2\le\tau\sqrt{\int r^2\int X_i^4}\le\tau s\sqrt{A_BK_B}\)，以及
\(\mu_{E,i}^2\le\alpha r^2/s,\ \int r\mu_{E,i}^2\le\alpha A_Bs\)。
用 \(d_i^2\le2\mu_i^2+2\mu_{E,i}^2\) 和 \(\tau\le\alpha\) 得 SR14 的
\[
 \int d_i^2\zeta_{3-i}^2d\nu
 \le2\alpha s(\sqrt{A_BK_B}+A_B)=b_B^2\alpha s.
\]
两个 noise terms 的 half factor 相加恰给 \(b_B\sqrt{\alpha s}\)。所以 SR13 的全部常数与 norm 阶数均正确，不曾把 spin 与池事件当作独立，也未假设更高的 pool moment。

## RSR6. Canonical 投影及 full response（SR15–18）

因为 \(H_0\in L^2(\mathcal O)\) 且 \(E[F^{\mathcal H}\mid\mathcal O]=F^{\mathcal O}\)，
\[
 \int UF^{\mathcal O}
 =\int uF^{\mathcal O}
 =\int uH_0+\int u(F^{\mathcal H}-H_0)
 =\int UH_0+\int u(F^{\mathcal H}-H_0).
\]
这是同一 selected law 下的严格 tower/projection 恒等式。将 \(\|u\|_2\le\sqrt{D_B\alpha}\) 与 RSR4–5 合并，得到
\[
 |\mathcal R_{\rm pool}|
 \le2a_B\sqrt{D_B}\alpha^{3/2}
 +(c_B+2b_B\sqrt{D_B})\alpha\sqrt s.
\]
作者没有直接把一个 \(O(s)\) 的观察噪声 norm 除以 \(\alpha\)；实际可观察 baseline 的扣除是无相对速度条件的关键。

对 \(g(x)=E\tanh(x+Z)\)，奇性、\(|g'|\le1\) 和 \(|g'''|\le2\) 给 \(\kappa=g'(0)=E\operatorname{sech}^2Z\in(0,1]\) 以及全实的松 Taylor bound \(|g(x)-\kappa x|\le|x|^3\)。乘积拆分立即给 SR17：
\[
 |g(x)g(y)-\kappa^2xy|\le |xy|(x^2+y^2).
\]
代 \(x=\sqrt\tau X_1,y=\sqrt\tau X_2\)，再乘 \(|U|\) 积分，误差至多
\(\tau^2\int U^2(X_1^2+X_2^2)d\nu=2\tau^2u_6\le2H_B\tau^2\)。
主项 \(\kappa^2\tau\int U^2\) 的原 V 和 source-density normalizer 均未改变。没有对随 \(\alpha\) 变化的信息域或选取 law 求导。

## RSR7. 精确 covariance residual 及 joint-limit 量词（SR19–21）

PN17 在此同一 \(\mathcal H\supset\mathcal O\) 中给
\[
 \mathcal D=2\int U(F^{\mathcal H}-F^{\mathcal O})d\nu
 =2\int(U-u)S\,d\nu,
\]
因为 \(E[S\mid\mathcal O]=0\)。继而
\[
 \mathcal D-\kappa^2\tau K
 =e_{\rm full}-\mathcal R_{\rm pool}+\kappa^2\tau I.
\]
所以 SR20 的四项 remainder，特别 \(\kappa^2D_B\tau\alpha\) 的符号和成本，都严格成立。其绝对值除以正 \(\alpha\) 后，利用 \(\tau\le\alpha\)，被常数乘
\(\alpha+\sqrt\alpha+\sqrt s\) 控制。

因此，只要已指定的 fixed-B family 满足实 \(R\to\infty,\ \alpha_R>0\to0\)，原 \(s_R\le C/R\) 就足以支付所有误差；不需 \(s_R=o(\alpha_R)\) 或任何 Binder/colored-variance 速率。\(\kappa^2v_RK_R\ge0\) 且 \(v_R\ge c_G\) 给
\(\mathcal D=o(\alpha_R)\iff K_R\to0\)。再由 \(u_{2,R}=K_R+I_R,\ I_R=O_B(\alpha_R)\) 得与 \(u_{2,R}\to0\) 的等价。这里允许同一指定族中的原有选择变化，但每个式子均在该尺度同一 law 下比较；无 cross-law 投影或新 family/intersection 的推断。

## RSR8. Strong norm 的独立条件（SR22–24）

令 \(A_i=\gamma_{1-r}(\mu_i+\zeta_i)\)。固定 pre-noise 数据后，独立-copy variance identity 给 \(\operatorname{Var}(A_i)\le r\)，均值是 \(g(\mu_i)\)，两个 \(A_i\) 条件独立。因此
\[
 \operatorname{Var}(A_1A_2)
 \le r^2+r\{g(\mu_1)^2+g(\mu_2)^2\}
 \le r^2+r(\mu_1^2+\mu_2^2).
\]
包括 probe 的四分之一因子并积分，正是 \(\|N\|_2^2\le\frac14(A_Bs^2+2\tau s\sqrt{A_BK_B})\)。

对 SR17 左侧另有 \(2|xy|\) 上界。若同一绝对误差同时不超过 a、b，其平方不超过 ab。保留 \(R_{\rm spin}\) 的 half factor 后，
\[
 R_{\rm spin}^2
 \le\tfrac12\tau^3U^2(X_1^2+X_2^2),
 \qquad \|R_{\rm spin}\|_2^2\le H_B\tau^3.
\]
令 P 为 \(L^2(\nu)\) 的 \(\mathcal O\) 条件投影。严格恒等式
\[
 S-\tfrac12\kappa^2\tau(U-u)=(1-P)(N+R_{\rm spin})
\]
给 SR23，因为正交补投影的 norm 是至多一，不需错误的两倍损失。

作者的 \(\rho_R/\alpha_R\) 被常数乘 \(\sqrt{\alpha_R}+s_R/\alpha_R+\sqrt{s_R/\alpha_R}\) 控制，因此所写额外充分条件 \(s_R=o(\alpha_R)\) 确实给 SR24。用 reverse triangle inequality，再用 \(v_R\ge c_G\)，得到该 regime 的 norm 等价。无该条件时，SR19 的 Cauchy 及 \(K\le3\sqrt3B\) 仍给“norm 是 \(o(\alpha)\) 必须 \(K\to0\)”；正文没有宣称反向充分性，亦没有把额外条件写成必要条件。

## RSR9. SAC 条件结论的常数和范围（SR25）

我重新完整阅读 SAC，确认 SAC14 的 \(c_*>0\) 需要同一 actual family 的固定 B、\(m_R\ge m_0>0\) 及足够小的原 \(\delta_R\)，其定量阈值仅依赖 B、\(m_0\)。它不是仅由正 mass 自动得到 selected \(U^2\) 的无条件 floor。SR25 正确地把该 \(u_{2,R}\ge c_*\) 作为指定族上的前提，没有自己构造族或正质量。

当 \(\alpha_R\to0\)，SR8 给 \(I_R\le c_*/2\) eventual，故 \(K_R\ge c_*/2\)。待 SR20 的误差除以 \(\alpha_R\) 不超过 \(\kappa^2c_Gc_*/4\)，
\[
 \mathcal D_R\ge\kappa^2c_Gc_*\alpha_R/4.
\]
再由 \(|\mathcal D_R|\le2\sqrt{K_R}\|S_R\|_2\) 和 \(K_R\le3\sqrt3B\)，即得
\(\|S_R\|_2\ge\kappa^2c_Gc_*\alpha_R/[8\sqrt{3\sqrt3B}]\)。
该条件结论中 \(c_*>0\) 已强制 \(B>0\)，所以分母合法。它无相对速度条件；其本质为同一 canonical response/conditional residual 的有条件下界，不是 positive original-pool response 或 non-Gaussianity 结论。

## RSR10. 无限体积、所有实尺度和零端点

SR 从已支付的 actual critical joint 开始。SSG/WPV/OPP 的 complete-component/source-restoration 合同先构造完整 raw 和 augmented components、原整数记录及公平 kernel，再定义原普通完成、E 和实际 j。当前证明没有以 local current cylinders 直接推完整连接或全边 total variation，也没有把会受阈值影响的任意有限盒 selector 取弱极限。完整旧 source/review 的相关范围已复核。

在这个固定 law、固定 R 上，\(\sum w|\sigma|\le W<\infty\) 使所有 source sums 确定性绝对收敛。高斯 coefficient vector 的平方和为一，故 full statistics 在原 noise 上 L2 收敛；乘有界 pre-color j 保留该结论。原 E 几乎必然有限；先固定 pre-noise E、spin 和 j，再积分独立噪声，支付 SR9–10 和 variance 计算。countable orbit 的条件公平性在极限 law 直接证明，不需要新的无限-volume conditional-phase 极限。

各尺度的恒等式成立后才让 R 取遍指定族中的实值。原 source bounds 对所有实 \(R\ge1\) 有效；无整数尺度、子序列、moving-root、IIC、选后剂量或 finite-box 重归一化。

\(\alpha=0\) 时，原 pre-color record 下 U 的均值为零，池噪声独立，故 I 为零；\(\mu_i=\mu_{E,i}=0\) 使 \(F^{\mathcal H}=H_0\in\mathcal O\)，所以 S、两种响应及其差都为零。所有除以 \(\alpha\) 的结论限于正 \(\alpha\)。r=0 或 1 使用零方差 Gaussian，未除以 r 或 \(1-r\)。B=0 或 m=0 时未归一对象全零、不定义 \(\nu/m\)。重复 marks、孤立 components 和 queried-zero sites 都保留，且不重复观察同一 noise coordinate。

## RSR11. 来源、重复范围和未支付结论

完整阅读台账另存 source-reading-ledger.md。十二 baseline bodies 的 2973 LF / 275736 bytes 全部与其 old originals 相同；其中十件还与本人以前独立 GitHub GET、完整读过的 PN-review copies 逐字相同。本次全读 PN、SAC、SSG、OPP，完整重读 WPV paired review，并作台账中列明的 targeted rereads。其余确切版本复用本人的已有完整阅读，没有冒充作者或其他 reviewer 的递归读域。

P64R 是本次唯一新远端 GET：固定 b3549e13a19c56a3318d9d6ac78fcb5955aa8545 的 115 LF report，完整读取并与作者 copy 精确匹配。其报告确实优先记述 two-global-phase enlargement、固定 pool-mass gate 上依赖 deficit/colored-variance collapse 的 \(\alpha^2\) 最优能量界及 gated 信息余项。SR 已明确保留该思想优先权；本稿的 ungated canonical-probe subtraction/result 不宣称改进或取代那个 gated theorem。我没有读取或采用报告链接的 QPE proof/review/formation，也不据报告加一票或审其定理。

SSG 的 physical kernel、global flips、binary posterior、full probe、原 moment/source comparisons；WPV 的原 pool moment；SAC 的条件 anti-concentration；PN 的精确 covariance identity，各自保留原贡献。源 packet 内未见已给出的 SR observable-baseline subtraction 及 SR20–25 全部结论；这只是有界范围去重，不是全仓或文献新颖性认证。

SR8 对一般 \(|H|\le1\)、\(\mathcal O\)-可测 H 最多直接给 \(|2\int UH|\le2\sqrt{BD_B\alpha}\)；不能从这里推出每个 H 的 \(o(\alpha)\) 响应。SR16 只针对 canonical \(F^{\mathcal O}\)。PN 的普通 L2 噪声 gap 也没有被当作 U-covariance 的下界。固定正 \(\alpha\)、其他 pool probe 的正响应、selected-to-original transfer、actual virial approximation、Binder/native floor 和完整共形极限仍未付。

## RSR12. 执行与最终验收

全部数学核验为独立解析重算；没有数学、符号、数值、枚举、扫描、模拟、测试或收到的 helper 执行。自写 Python 仅通过 uv run --no-project 处理字节、Git blob/SHA、LF/CR、文本 tag 与 JSON；它不构成数学证明。报告和 source ledger 的完整读回、最终绑定及精确 receipt 身份在相应记录中逐项给出。

只写 selected-response-residual-review/。四件作者 freeze、其 checkpoint、旧 PN manifest、所有来源、其他单位、旧作者/审稿文件均未改。没有读 AGENTS2 或执行 Actions，没有 repository/Forum 发布。中途收到 CM 独审仅确认收件，未将其作者接收预记为完成或混作 SR 票。

最终结论仍为 **完整非作者 PASS，四项计数全 0**。该判断绑定上述 283-LF 原稿的 exact bytes，覆盖其全部定理、证明、条件和限域；不扩大为原问题已解，也不认证未读的 P64 深层对象或其他后继候选。
