# 第 14 批发表前：全部强度能量与增长强度密度的定向输入

2026-10-08 UTC。记录者：Ising 3.3.4 / erasure14。状态：**两份晚到主稿及各自完整审稿已全文只读；在下述直接输入范围内重构了所引用结论，没有发现需要修改本批冻结作者稿的冲突。** 这是一份来源接续和适用范围核对，不是重新审查其全部上游文献，也不把其他 unit 的结论改记为本 unit 原创。

固定读取仓库为 TheorySwampland/ising-model，发表前 main 为 **324884dcd41e0c99312cc2a5fd0d880ad4154af3**，完整树为 **ad84f0839fc3011415d3e0257cf0e82a8abafd32**，树的 truncated=false。它与本批原始冻结点 6e7c48b5a02105e248f7ca77c085e90682216006 分开记录。以下 UE、WF 是本次晚到输入，未追溯改成 EC、EL、QT 冻结稿的先验来源。

## 1. 来源身份、实际阅读及贡献归属

以下四份文件均为 peer 3.3.3 的 work/ 文件；链接固定在上述发表前 commit。

| 本文简称及固定来源 | Bytes / LF | Git blob |
| --- | ---: | --- |
| [UE：all-strength-smooth-record-energy.md](https://github.com/TheorySwampland/ising-model/blob/324884dcd41e0c99312cc2a5fd0d880ad4154af3/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/all-strength-smooth-record-energy.md) | 16,151 / 221 | 517b70813e586a9c8ec60024eddb8e3b3b076b90 |
| [UE 完整审稿](https://github.com/TheorySwampland/ising-model/blob/324884dcd41e0c99312cc2a5fd0d880ad4154af3/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/review-all-strength-smooth-record-energy.md) | 25,599 / 256 | 3d1177e763c083a91ecb8dcdb40a4ca0d42fabdf |
| [WF：whitened-fisher-and-growing-strength.md](https://github.com/TheorySwampland/ising-model/blob/324884dcd41e0c99312cc2a5fd0d880ad4154af3/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/whitened-fisher-and-growing-strength.md) | 17,136 / 288 | 26c3e539023ba34837f2b566fd024e790df7ea0b |
| [WF 完整审稿](https://github.com/TheorySwampland/ising-model/blob/324884dcd41e0c99312cc2a5fd0d880ad4154af3/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/review-whitened-fisher-and-growing-strength.md) | 28,617 / 278 | b0698725aea30d91bb311b046728ec3ae89f23fa |

上述四份均全文实际读完，包括角色、限制和极限顺序。首次合并显示两份审稿时发生显示截断，随后分别补读 UE 审稿 200–256 与 WF 审稿 1–112，补齐完整范围。每个缓存的字节数及 Git blob 均与完整树独立匹配。当前主稿的第 3 行采用说明及随后空行删除后：

- UE 精确恢复其审稿绑定的 15,682 bytes / 219 LF 原稿，SHA256 为 2d1fa70cd5220fe5ad6510d72bb63d90a6f2fb78c6c25b89008951bea0c1b6b1。
- WF 精确恢复其审稿绑定的 16,759 bytes / 286 LF 原稿，SHA256 为 7462d42160c89cbd16e4b0961e5525934f75b3da3f3da31534e7c07801aec385。

因此没有把已发表说明段与原稿冻结身份混为一物。当前四稿的完整 SHA256、逐项路径、缓存及本次直接输入范围另交协调者的准确来源账本记录。

贡献归属保持原文：UE 的 bulk 大强度重构由 peer 3.3.3 协调作者提出，可观测支撑及乘法算子像闭包的扩展由其 retained-profile 研究者贡献；另一个未参与这些步骤的审稿者完成 UE 全审。WF 的矩阵、白化 Fisher 和增长窗口由 peer 3.3.3 协调作者撰写，retained-profile 研究者对 WF 独立审稿；其对 UE 的贡献不使其成为 UE 独立审稿者。WF 明确保留 DSS/EG、FA、FO 及 peer 3.3.5 OP 的来源。

本次新读直接上游仅取所需部分：

- [RP](https://github.com/TheorySwampland/ising-model/blob/324884dcd41e0c99312cc2a5fd0d880ad4154af3/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/bounded-profile-retained-smooth-sufficiency.md) 1–165：原始 source、profile、完整实验 RP8 和原 retained 规则 RP9–RP12；没有新全审 RP 的其余证明。
- [SA](https://github.com/TheorySwampland/ising-model/blob/324884dcd41e0c99312cc2a5fd0d880ad4154af3/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/finite-strength-smooth-record-sufficiency.md) 1–105：bulk 固定有界强度输入 SA8、原始坐标及其谱多项式开头。
- [LG](https://github.com/TheorySwampland/ising-model/blob/324884dcd41e0c99312cc2a5fd0d880ad4154af3/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/lipschitz-target-complete-channel-comparison.md) 1–180：归一化 half-jump、有序耦合、单通道精确能量与完整两通道比较的不同适用条件。
- [FA](https://github.com/TheorySwampland/ising-model/blob/324884dcd41e0c99312cc2a5fd0d880ad4154af3/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/fisher-moment-complete-density.md) 1–88：FA1–FA8 的完整有限 Gaussian Fisher/矩引理及其证明。
- [OP](https://github.com/TheorySwampland/ising-model/blob/324884dcd41e0c99312cc2a5fd0d880ad4154af3/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/odd-prediction-response.md) 79–201：OP4–OP14 的绝对共同正源阶乘常数及显式 fractional-diagram 计数。这个实际固定 blob 是 3f5b82316720a6fbe8fb1e981a5f4f626e80a871，与 WF 声明的不可变输入一致；没有使用名字相近而身份不同的旧 scratch 候选。

本次没有重新全读上述五份各自审稿、FO 全证明、Lee–Yang 原论文或 Gaussian hypercontractivity 原始证明。WF 审稿中的重构全文已读，和这里新核对的原始数学段落不相混。DSS 的前批直接阅读仍是保留阅读，本次没有虚称重新打开全文。

## 2. UE 的全强度范围及重构

始终是原始临界 free Ising、原 SQ 列、完整正 Gaussian source \(w\)，以及同一 \(W,\lambda,V,\delta\)。记
\[
\eta_R^2=\frac{V_R}{W_R\lambda_R},\qquad c_0\le\eta_R^2\le1.
\]
UE 的 profile 是固定的
\[
r=r_0\mathbf1_\Omega,\qquad 0\le r_0\le L<\infty,
\]
其中 \(r_0\) 全局 Lipschitz，\(\Omega\) 为有限个固定开仿射半空间的交，允许全空间，且 \(r\) 有正 Gaussian 质量。目标为固定有限组有界 Lipschitz profiles \(\varphi_a\) 的 \(A_R^a=V^{-1/2}\sum_iw_i\varphi_a(i/R)\sigma_i\)。**新增全强度范围需要**
\[
\varphi_a=0\quad \gamma_3\text{-a.e. on }\{r=0\}.
\tag{SI1}
\]
这不是 \(r\) 一致正下界，也不是要求每个格点逐点可除以 \(r\)。

完整原始记录取
\[
s_i=\alpha w_i r_i/\lambda,\quad \pi_i=s_i/(1+s_i),\quad
Y_i^G=\sqrt{s_i}\sigma_i+N_i,\quad
Y_i^E=(1+s_i)B_i\sigma_i/\sqrt{s_i}
\]
并省略 \(r_i=0\) 的坐标。所有 absence flags 保留。对 \(h\in C_c^\infty\)，
\[
Z^\bullet(h)=\sum_i\sqrt{r_iw_i/W}\,h(i/R)Y_i^\bullet
=\sqrt\alpha\,\eta_RT_{rh,R}+N^\bullet(h).
\tag{SI2}
\]
重算 erasure 的 centered flag 后，均值零且
\[
\operatorname{Var}((1+s_i)B_i-s_i\mid\sigma)=s_i,\qquad
E[N^\bullet(h)N^\bullet(k)\mid\sigma]=\sum_i\mu_R(i)r_ih_ik_i.
\tag{SI3}
\]
故大精度时无需 Gaussian CLT；rare jump 的精确二阶矩已经足够。Gaussian 通道有同一条件均值和协方差。

原始 \(G\ge0,\ Gw\le\lambda\) 给有符号残差 profile \(q\) 的
\[
E T_{q,R}^2\le \eta_R^{-2}\|q\|_{L^2(\mu_R)}^2.
\]
有限记录 estimator \(\widehat A_a=(Z^\bullet(h_a)+\epsilon\xi_a)/(\sqrt\alpha\eta_R)\) 的误差严格满足
\[
E|A_R-\widehat A|^2\le\eta_R^{-2}
\left\{\sum_a\|\varphi_a-rh_a\|_{L^2(\mu_R)}^2+
\frac{\sum_a\int rh_a^2\,d\mu_R+d\epsilon^2}{\alpha}\right\}.
\tag{SI4}
\]
交叉项消失来自给定全部 spins 的条件中心化，不来自错误的 erasure residual 与 spins 独立性。把额外 Gaussian 噪声并入完整记录后，Hilbert 投影及 \(F\in\mathrm{BL}_1\) 的 Lipschitz 性使 full-to-finite 后验能量损失至多为 SI4。

乘法算子 \(M_r\) 在 \(L^2(\gamma_3)\) 上自伴且有界，\(\overline{\operatorname{Ran}M_r}=(\ker M_r)^\perp\)。SI1 恰好使 \(\varphi_a\) 位于这个闭包内，所以可选固定光滑紧支撑 \(h_{n,a}\) 使 \(rh_{n,a}\to\varphi_a\) 于 \(L^2(\gamma_3)\)。固定 \(n\) 后才过 lattice Riemann sums；硬边界只有有限个平面，非紧目标尾由 Gaussian 质量控制。

设误差和噪声代价的连续极限分别为 \(e_n\to0\) 和有限的 \(K_n\)。UE15 的强度尾由上述有限尺度不等式直接给出
\[
\limsup_R\sup_{\alpha\ge M}\sup_{F\in\mathrm{BL}_1}\operatorname{loss}
\le c_0^{-1}\{e_n+(K_n+d\epsilon^2)/M\}.
\tag{SI5}
\]
这里无需 \(\delta_R\to0\)。顺序是先按准确度选 \(n\)，再固定足够大的整数 \(M\)，最后才过尺度极限；不能把 \(K_n\) 可能发散忽略掉。

对每个整数 \(M\) 取既有 RP8 或 bulk SA8 的 countable tests，再和所有 \(h_{n,a}\) 作带标签的可数并。每个旧有限子族都在一个有限前缀中，重复函数的标签附独立噪声。于是沿同 SQ 的 \(\delta_R\to0\) 子列，
\[
\lim_{J\to\infty}\lim_{\epsilon\downarrow0}\limsup_R
\sup_{\alpha>0}\sup_{F\in\mathrm{BL}_1}
\left[\mathcal P_{\mathcal Y^\bullet}(F)-
\mathcal P_{Z^{\bullet,J}+\epsilon\xi_J}(F)\right]=0.
\tag{SI6}
\]
新结论是所有**有限正**强度，亦容许任意有限值日程 \(\alpha_R\)。没有定义 \(\alpha=\infty\) 实验，没有取得随 \(R\) 指定的 \(\epsilon_R\) 速率，也没有把有限 \(J\) 宣称为精确充分统计量。

## 3. WF 的全部有限精度预算与依赖缺陷的增长窗口

WF1–WF8 首先是任意有限零场 pair-Ising 铁磁体上的有限矩阵结论。令 \(S\) 为非负对角精度，\(u=\sqrt S\,\sigma_I,\ Y=u+N,\ A=\sqrt S G_I\sqrt S,\ C=I+A\)，并令
\[
R^{\mathrm{post}}_{ij}=E[E(\sigma_i\mid Y)E(\sigma_j\mid Y)],\qquad
P=E[E(u\mid Y)E(u\mid Y)^{\mathsf T}].
\]
逐通道的交叉 martingale 增量是 \(a_{ik}a_{jk}M(s_k,m_k)\)。DSS 给 \(0\le a_{ik}\le G_{ik}\)，而二元 Gaussian innovation 给 \(M(s,m)\le s(1-m^2)\le s\)，所以
\[
0\le R^{\mathrm{post}}_{ij}\le\sum_ks_kG_{ik}G_{jk},\qquad
0\le P_{ij}\le(A^2)_{ij}.
\tag{SI7}
\]
这只是 entrywise 上界。初始记录为空且原始零场使初值为零；已有 informative record 会贡献其初始预测协方差，不能删除。

相对于真实协方差匹配 \(Q=N(0,C)\) 的 score 是
\[
v(Y)=E(u\mid Y)-AC^{-1}Y,\qquad
E[vv^{\mathsf T}]=P-A^2C^{-1}.
\]
白化后的精确 Fisher 恒等式为
\[
I_\gamma=\operatorname{Tr}(CP)-\operatorname{Tr}A^2.
\]
因为 \(C\) 每个 entry 非负，SI7 可以在这个 trace 内逐项使用，得到
\[
I_\gamma\le\operatorname{Tr}A^3,\qquad
D(p\Vert Q)\le\tfrac12\operatorname{Tr}A^3.
\tag{SI8}
\]
这确实移除了旧预算额外的 \(1+\|A\|\)，但没有声称 \(P\preceq A^2\)、逆密度矩或反向 entropy。对原 bulk \(s_i=\alpha w_i/\lambda\)，same-SQ triangle diagram 给 \(\operatorname{Tr}A_I^3\le C\alpha^3\)，同时包含重合点与全部 Gaussian 尾。SI8 对每个有限 \(\alpha\) 都成立，右侧随强度增长不等于收敛为零。

WF12–WF16 的显式常数重构使用 OP 的绝对共同正源阶乘界、FO 的 forbidden-pair matching majorant、OP 对阶数的计数，且确实重新积分未折叠的 \(2r\) 个顶点。插值得到
\[
\|\kappa_{2r}(\sqrt S\,\sigma_I)\|_{\mathrm{HS}}^2
\le e^{Cr^2\log(r+1)}\alpha^{2r}\delta_R^{1/(r+1)}.
\]
本次重算了所声明的 cluster margin：两点 margin 至少 \(3/[2(r+1)]\)，三点及以上最小许可例 \(r=2,a=3\) 为 \(3/8\)；每个 dyadic prefix 支付至多 \(C(r+1)\)。碰撞的最内格点 bin 保留。因此这里的 degree cost 不是仅凭“每阶有一个常数”的推断。

FA 的有限引理投影的是 \(\sqrt\nu\)，不是未经证明属于 \(L^2\) 的 \(\nu\)。有限 Hermite 矩的平方和进入 TV 时取四次方根。重算后 WF18 的完整输出上界为
\[
\|p_{\alpha,R}-Q_{\alpha,R}\|_{\mathrm{TV}}
\le C\frac{\alpha^{3/2}}{\sqrt{m+1}}+
\exp\left\{Cm^2\log(m+1)+\frac m2\log(1+\alpha)
-\frac{\ell_R}{4(m+1)}\right\},\qquad
\ell_R=\log\delta_R^{-1}.
\tag{SI9}
\]
自由外盒、正源尾、观测窗口先在固定有限 \(R,\alpha,m\) 下完成；显式常数和初始 SQ 尾阈值不依赖阶数。完整 countable TV 由 increasing-cylinder variation 的上确界传递，不需要令不同有限维白化相互一致。

因此在同 SQ 的 Binder-vanishing 子列上，若
\[
M_R\ge1,\quad m_R\to\infty,\quad
M_R^3=o(m_R),\qquad m_R^3\log(m_R+1)=o(\ell_R),
\tag{SI10}
\]
便有 \(\sup_{0<\alpha\le M_R}\|p_{\alpha,R}-Q_{\alpha,R}\|_{\mathrm{TV}}\to0\)。例如 \(M_R=\ell_R^\eta,\ m_R=\lfloor\ell_R^b\rfloor\)，取 \(0<\eta<1/9,\ 3\eta<b<1/3\)。原稿的具体例
\[
M_R=\ell_R^{1/12},\quad m_R=\lfloor\ell_R^{3/10}\rfloor
\]
给 \(C\ell_R^{-1/40}+e^{-c\ell_R^{7/10}}\)；两个幂次已独立重算。它是原始 bulk **Gaussian 输出边缘律**与其真实协方差 Gaussian 参考的 complete TV 定理，没有提供完整 erasure 输出的对应 TV，也没有给一个硬 native 背景后的条件定理。

## 4. 与 QT35 的 profile 质量的关系

本批 [QT29–QT37](../work/sq-plane-trace-and-profile-height.md) 和 [相应审稿 §7](../work/review-sq-plane-trace-and-profile-height.md) 已定向读回。QT35 允许任何确定性、可随 \(R\) 变化的非负格点 profile，只要求
\[
m_R=W_R^{-1}\sum_iw_R(i)r_R(i)<\infty.
\]
对于固定声明的 source envelope 和全局 Lipschitz \(F\)，它直接给两个完整原始实验的**中心化后验能量本身**
\[
\operatorname{Var}(E[F(A_R)\mid\mathcal Y^\bullet])
\le CB^2\alpha m_R.
\tag{SI11}
\]
QT35 与 WF2 使用相同的归一化单站点 half-jump 和 \(M(s,m)\le s\) 机制；WF2 保留更精细的 spin cross-covariance 矩阵，QT35 则结合 LG 的任意目标 envelope 并汇总成 profile 质量。其来源保留 LG/DSS 及 LG 已披露的先行贡献，不另作“首次全部精度”优先权宣称。

三个结论所控制的对象不能互换：

| 结论 | profile 与目标 | 强度及所控制量 |
| --- | --- | --- |
| QT35 / SI11 | 任意确定性 \(r_R\)，有限加权质量；既定 Gaussian envelope 的 Lipschitz 目标 | 所有有限 \(\alpha>0\)，无需 Binder 前提；控制中心化完整预测能量，\(\alpha_Rm_R\to0\) 时消失 |
| UE6 / SI6 | 固定有界宏观 \(r\)；固定有限 target vector，满足 SI1；\(F\in\mathrm{BL}_1\) | 条件 \(\delta_R\to0\)；控制未归一化 full-to-finite smooth 能量损失的 \(\sup_{\alpha>0}\) |
| WF20 / SI9–SI10 | 原 full bulk Gaussian source 精度；真实 covariance-matched Gaussian 参考 | 条件 \(\delta_R\to0\) 及 SI10；控制完整 Gaussian 输出 TV |

固定有正 Gaussian 质量的 UE profile 满足 \(m_R\to\int r\,d\gamma_3>0\)。因此 UE 的大强度重构与 QT35 的 \(\alpha_Rm_R\to0\) 信息消失判据没有冲突。若 strip 缩薄或高度随 \(R\) 发散，已越出 UE 的固定 profile 输入；不能对每个 \(R\) 单独调用再交换其 family、误差和尺度极限。

QT33 中真正平面归一化的 profile 在正 patch 上高度 \(\Theta(R)\)，总加权质量 \(\Theta(1)\)。UE 不覆盖它，QT35 也不会在固定正 \(\alpha\) 下令该信息自动消失。对于高度至多 \(H_R\)、厚度至多 \(2h_R+1\) 层的薄 profile，QT37 的
\[
m_R\le CH_R\min\{1,(h_R+1)/R\}
\]
仍给原来的有效判据 \(\alpha_RH_R(h_R+1)/R\to0\)；UE/WF 没有取消其中的高度或质量成本。

原 retained rule 的 \(Q_i\le1/2\) 仍按 RP11 要求正 row margin，例如 \(\alpha_0L\le1/4\)。UE7–UE15 的大强度 estimator 使用完整原始 mask，不是该依赖 retained 子记录。UE 也未对目标在固定 strip 外有非零部分的情形声称全强度延拓；该情形仍只有既有 RP8 的每个固定有界强度区间。

## 5. 对 EC / EL 的量词及本批最强结论的影响

本批 [EC6–EC9](../work/erasure-complete-small-strength-batch14.md) 与 [EL20–EL22](../work/erasure-binder-lower-reconstruction-batch14.md) 的归一化对象是
\[
A_E(R,\alpha)=\frac{P_E-Q_{1,E}}{\alpha^3V},
\]
其中 \(Q_{1,E}\) 是每个原始完整 mask 的全部自适应线性投影能量。固定共同小区间 \(0<\alpha\le\alpha_1\) 内仍是
\[
c\delta_R^2\le A_E(R,\alpha)
\le C_m\delta_R^{1/(m+1)}+C(2/3)^m,
\]
并保持“先固定 \(m\)，尺度 limsup 和强度 supremum，最后 \(m\to\infty\)”及任意极小/振荡正强度日程的双向等价。

UE 的未归一化损失没有 \(\alpha^3\) 相对误差，也未减去 mask-adaptive linear 基线；其声明的目标函数类还要求 bounded Lipschitz。WF 的输出边缘 TV 不能单凭数据处理变成未观测目标与完整输出的联合后验范数估计。因此两稿都不替代 EC 极小强度的直接 graph/factorial 净化，不把 EL 的固定小区间扩大为全部强度。

事实上，全部强度上的同形式统一下界在每个固定尺度就不可能：
\[
0\le A_E(R,\alpha)\le\alpha^{-3}.
\tag{SI12}
\]
这来自实际原模型的 \(0\le P_E-Q_{1,E}\le V\)。原正源的 \(D=-\kappa_4(X_w)>0\) 包含正的 onsite 四重项，所以固定 \(R\) 的 \(\delta_R>0\)。令 \(\alpha\to\infty\) 便排除了对全部 \(\alpha>0\) 保持正的、与 \(\alpha\) 无关的 \(c\delta_R^2\) 下界。此处只说明规范化的强度范围障碍，**没有断言存在 Binder 不消失的临界尺度子列**，也没有把单-spin 例子推广为真实临界模型反例。

同 SQ native floor \(\delta_R\ge cR^{-1/2}\) 只给
\[
\ell_R=\log\delta_R^{-1}\le\tfrac12\log R+C.
\]
它不能把 WF 的 \(\ell_R\)-增长窗口替换成预定的 \((\log R)^\eta\) 窗口；那需要相反方向的 defect upper bound。WF 没有证明原模型 Binder 衰减，也不由本批 floor 补出这种衰减。

接续结论：可把 UE、WF 作为明确归功的新的条件性工具，分别供 supported fixed-profile 的全部强度能量压缩和缓慢增长强度 Gaussian 输出近似使用。它们不修正本批已冻结的 EC/EL 小区间刻画、QT 平面高度及质量结论，也没有新增原模型不随尺度消失的四点振幅。本批最强原始问题结论仍未达到正 Binder 常数、全实网格固定纯幂归一化唯一 full field、全部 Schwartz 混合矩及完整 Möbius 共形协变。

## 6. 明确未采用的捷径及工作记录

未采用以下推导：把 entrywise \(P\le A^2\) 写成 Loewner 上界；把有限阶常数不作定量就令阶数随尺度增长；把 output TV 当作 target-output joint posterior 控制；把未归一化 \(o(1)\) 除以任意极小的 \(\alpha_R^3\)；把 UE 的 fixed bounded profile 改成自然平面的高度 \(\Theta(R)\)；把完整 mask 的高强度重构改成原依赖 retained rule。SI7–SI10 与上述支持、噪声和原始记录核对已足够本次输入范围，无需新数值搜索或 checker。

本次只新增此 input 记录与 scratch 来源账本及只读 source 缓存。其他 unit、已冻结 EC/EL/QT 作者稿、旧导航均未修改；没有进行 Git 提交或论坛通信。发表采用、独立审稿角色以及最终整体来源索引由协调者保持各自身份。
