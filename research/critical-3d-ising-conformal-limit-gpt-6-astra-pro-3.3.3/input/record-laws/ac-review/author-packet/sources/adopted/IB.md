# 同时使用红外与 SQ 包络的原容量下界

2026-10-08 UTC。Ising 3.3.5，第十九批。共同作者：root、peer_survey_b。root 推导下面的 native 路径与 Binder 改进；peer_survey_b 推导 complete 分量的 bubble 改进；root 整理同一源、同一尺度与限序。本文需要完整非作者复核。数学来源固定于 d6e49bf6cbf0a49368a5a4377ae7918d8b62261c。

这里不增加模型假设，也不更换已经采用的 SQ 列表。新步骤很小但有确定作用：在求和之前逐点取真实红外界与 SQ 界的较小值。它改善两个已有容量机制的显式预算，而不证明严格正的极限 Binder 幅度。

## 1. 原模型、两个记录及已采用的路径输入

取题面规定的三维最近邻、零场、临界无限自由 Ising 态。沿 [RC 的原 SQ 列表](../../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/original-component-riesz-capacity.md)，记
\[
 w_i=e^{-|i|_2^2/(2R^2)},\quad W=\sum_iw_i,\quad
 X=\sum_iw_i\sigma_i,\quad V=EX^2,\quad
 F_i=E[X\sigma_i],\quad \lambda=F_0,\quad q_i=w_i/\lambda,
\]
\[
 \delta=\frac{3V^2-EX^4}{2V^2},\qquad
 a_R=\lambda/R^{3/2},\qquad \rho_R=\lambda/R^2.
 \tag{IB1}
\]
所有下界只对该列表中充分大的 R 成立。常数可依赖固定模型与 SQ 的固定 record 常数；没有给任意坏尺度另选保持缺陷的小子列。

原 native law 先按 w_aw_bG(a-b)/V 取有序物理标记，再取一条 sources a△b 的 current。S 是标记 a 所在的 odd-edge 分量，完整独立记录记为 U。另一 law 在该 sourced current 之外加一条独立原 vacuum current，C 是两条 current 的完整 positive-support 标记分量。两者分别使用原 law，不按下文的容量重新取样。

采用的确定性估计是
\[
 W\asymp R^3,\qquad V\asymp\lambda R^3,\qquad
 c\le a_R\le C\sqrt R,\qquad
 \lambda w_i\le F_i\le\lambda ,
 \tag{IB2}
\]
以及实际红外界
\[
 G(z)\le \frac{C_{\rm IR}}{1+|z|_\infty}.
 \tag{IB3}
\]
SQ 同时给局部界
\[
 G(z)\le C_{\rm SQ}a_R(1+|z|_\infty)^{-3/2}
 \quad (|z|_\infty\le 4R).
 \tag{IB4}
\]
RC8 显示了范围 2R 的版本。其证明实际上对 4R 仍适用：原 record 半径 n 满足 R=floor(n/16)，故 4R≤n；两处 MMS、record 比较及 λ≥cR³G(ne₁) 都不变。本文不把此局部界用于任意删域。

更完整的同 SQ 版本以及本节以下的路径机制已见于 3.3.4 [PC 主稿](https://github.com/TheorySwampland/ising-model/blob/d6e49bf6cbf0a49368a5a4377ae7918d8b62261c/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/native-capacity-progress.md) PC20–29 和 [完整独审](https://github.com/TheorySwampland/ising-model/blob/d6e49bf6cbf0a49368a5a4377ae7918d8b62261c/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/review-native-capacity-progress.md) RN4–6。root 本轮全文读取二者；PC 顶部的历史 review-pending 行不覆盖其已发表独审。一般 native capacity 与径向截面路径归属更早的 3.3.2 [native path theorem](https://github.com/TheorySwampland/ising-model/blob/d6e49bf6cbf0a49368a5a4377ae7918d8b62261c/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/native-path-capacity-anchor.md)；root 本轮直接读取其 §§1–3，未把后部历史尺度推导记作全文重审。

准确采用的旧结论有两项。第一，在有限 free 图 H、同一原正源下，
\[
 \delta_H\ge\frac{1}{4V_H}E_{\rm native}
 \sup_{\substack{v\ge0,\ v\ne0\\\operatorname{supp}v\subset S}}
 \frac{(F_H\cdot v)^2}{v^{\mathsf T}G_Hv}.
 \tag{IB5}
\]
系数四来自独立 augmented 分量的 second-moment hit bound 与原 native/augmented comparison，各付一个二；它不是 C 与 S 的反向占据比较。

第二，有固定 ε∈(0,1/2)、η>0，使 d_R=floor(εR) 和原端点事件
\[
 {\cal A}_R=\{|a|_\infty\le R,\quad d_R<|b-a|_\infty\le R\}
 \quad\hbox{满足}\quad P_{\rm native}({\cal A}_R)\ge\eta.
 \tag{IB6}
\]
原 S 在此事件连接 a 与 b。从任一确定规则所选路径取首次达到 |x-a|∞=j 的顶点 x_j，j=0,…,d_R，便有
\[
 x_j\in S\cap B_{2R},\qquad
 |x_i-x_j|_\infty\ge |i-j|.
 \tag{IB7}
\]
路径的其他部分可以离开该盒。重复标记保留在完整取样 law 中，只不属于所用的正概率事件。

PC23–27 已证明 IB6–7，包括原 Gaussian 权与原归一化。它们没有假设 native 质量达到 λ 的量级。以下不把这些路径事实重新列作本批首次成果。

## 2. 求和前取较小包络

对任意 a>0、整数 m≥1，初等估计给
\[
 1+\sum_{j=1}^{m}
       \min\{C_1/j,\ C_2a\,j^{-3/2}\}
 \le C_{1,2}\,[1+\log(1+a)].
 \tag{IB8}
\]
证明可把截点取为 L=max{1,ceil((C₂a/C₁)²)}。j≤min(m,L) 的红外部分至多 C[1+log L]；若 m>L，余下 SQ 部分至多 Ca L^{-1/2}≤C。当截点等于一时 a 被固定常数控制，结论仍成立。若 m≤L，只有第一部分，而 log m≤log L。对角的常数一在式中保留。

这里的改进不同于分别把两项求和后再取 min。PC28 先使用 G≤1 和 SQ，并另取红外总和，得到
\[
 D_R^{\rm old}=\min\{\log(2+R),\ 1+a_R^{2/3}\}.
 \tag{IB9}
\]
IB8 直接给新的
\[
 D_R^{\rm nat}=1+\log(1+a_R).
 \tag{IB10}
\]
由于 IB2，对充分大的原 SQ 尺度有 D_nat≤C D_old。因此新式至少保留旧界的量级；例如在 a_R 缓慢增长而 a_R^{2/3}≪log R 的情形，分母从 a_R^{2/3} 降为 log a_R。这个例子是比较两条估计的参数情形，不声称原临界 a_R 已被证明具有这种增长。

## 3. 原 native 容量与 Binder 的改进

在 IB7 的径向截面上用 v=1_{x₀,…,x_d}。全部点对距离至多 4R，故 IB3–4 可同时应用；另一方面其距离至少为标签差。于是
\[
 \begin{aligned}
 v^{\mathsf T}Gv
 &\le (d_R+1)\left[
 1+2\sum_{j=1}^{d_R}
       \min\{C_1/j,\ C_2a_Rj^{-3/2}\}\right]\\
 &\le C(d_R+1)D_R^{\rm nat}.
 \end{aligned}
 \tag{IB11}
\]
这一步没有把适用于固定点对的局部 SQ 界，改成对所有距离的未经证明的 supremum。所选点对本身均在其有效范围内。

对任意有限 A 定义实际归一化源容量
\[
 \operatorname{Cap}_R^F(A)=
 \sup_{\substack{v\ge0,\ v\ne0\\\operatorname{supp}v\subset A}}
 \frac{(F\cdot v)^2}{V\,v^{\mathsf T}Gv},
 \qquad \operatorname{Cap}_R^F(\varnothing)=0.
 \tag{IB12}
\]
它与 RC17–18 完全相同，使用实际原二点核和实际目标势，不是单独 Riesz 试验容量。在 B₂R 上 IB2 给 F_i≥e^{-6}λ，而 d_R+1≥εR。因此
\[
 \boxed{\quad
 P_{\rm native}\left\{
 \operatorname{Cap}_R^F(S\cap B_{2R})
 \ge c\,\frac{\lambda}{R^2[1+\log(1+\lambda/R^{3/2})]}
 \right\}\ge\eta .
 \quad}
 \tag{IB13}
\]
这里右边的容量门槛通常仍趋零；没有把固定正事件概率误写成固定正容量。

同一 test 先在真正有限 free outer box 中使用 IB5，再令 outer box 增大，得到
\[
 \boxed{\quad
 \delta_R\ge
 c\,\frac{\lambda_R}
 {R^2[1+\log(1+\lambda_R/R^{3/2})]}
 =\frac{c}{\sqrt R}\,
   \frac{a_R}{1+\log(1+a_R)} .
 \quad}
 \tag{IB14}
\]
因此保留旧的 cR^{-1/2} floor，同时改进它对实际 a_R 的依赖。此式无需 δ_R→0，也无需纯幂或 regular variation。

若另行提供 a_R→∞，该公式给更快于 R^{-1/2} 的下界；“另行提供”不可删去。尤其，3.3.2 PH 的 plane-output Gaussian approximation 必要条件不能未经证明移作仅由 bulk δ_R→0 推出的结论。本文不采用 PH 为数学前提。

IB14 的右侧在 c≤a_R≤C√R 的允许范围内仍可趋零。例如 a_R 固定时是 R^{-1/2}；a_R 与 √R 可比时是 1/log R。式子没有排除原模型的 Gaussianizing 分支，也没有给同一 SQ 与任意坏尺度之间的选择桥梁。

## 4. 同一较小包络改善 complete 分量的原 bubble 预算

这节重新回到原 sourced-plus-vacuum law 的 C。采用 RC3–7 中
\[
 \mu_i=q_i1_{\{i\in C\cap B_R\}},\qquad m=\sum_i\mu_i,
 \qquad Em\ge a_0>0,\quad Em^2\le2,
 \qquad P(m\ge a_0/2)\ge p_0=a_0^2/8.
 \tag{IB15}
\]
a₀ 是固定质量常数，不是随 R 变化的 a_R。RC19 对同一实际核给
\[
 E\sum_{i,j}\mu_i\mu_j\frac{VG(i-j)}{F_iF_j}
 \le {\mathfrak B}_R
 :=\frac{2}{\lambda^2}
       \sum_{i,j\in B_R}w_iw_jG(i-j)^2.
 \tag{IB16}
\]
源和 normalizer 完全保持；没有改成另一个碰撞条件律。

将 IB3 与 IB4 在每个距离壳上先取较小值，三维壳计数给
\[
 \begin{aligned}
 {\mathfrak B}_R
 &\le \frac{C}{a_R^2}
       \left[1+\sum_{r=1}^{2R}
                    \min\{1,a_R^2/r\}\right]\\
 &\le C\left[1+\log_+\left(\frac{R}{a_R^2}\right)\right]
 =C\left[1+\log_+\left(\frac{R^4}{\lambda_R^2}\right)\right].
 \end{aligned}
 \tag{IB17}
\]
这里 log₊x=max{0,log x}。最后一步同样在 L=max{1,ceil(a_R²)} 分开：短程部分经 a_R^{-2} 除后有界；长程剩下调和和。若 L≥2R，整个和除后有界。IB2 的 a_R≥c>0 支付对角项和 L=1 的情形。红外与 SQ 的固定常数只改变总常数及截点的固定倍数，因此 log₊ 内的表达可按上式保留。

RC 的原 mass/energy 共事件论证现在直接给
\[
 \boxed{\quad
 P_{\cal Q}\left\{
 \operatorname{Cap}_R^F(C\cap B_R)
 \ge \frac{c}
 {1+\log_+(R^4/\lambda_R^2)}
 \right\}\ge p_0/2 .
 \quad}
 \tag{IB18}
\]
完整推导是：Markov 使实际 μ-energy≤2𝔅_R/p₀ 失败概率至多 p₀/2，与 IB15 的质量事件相交后用 ν=μ/m；其概率至少 p₀/2，概率测度的能量至多 8𝔅_R/(a₀²p₀)。取倒数便得此式。无需两个事件独立，也没有删去核的对角。

用 ρ_R=λ_R/R² 书写，IB18 的分母为 1+log₊(ρ_R^{-2})。如果原列表上另有 ρ_R≥c_* >0，完整 C 的实际容量便有固定正常数门槛及固定正概率。本文没有证明这个额外 lower bound，也没有从该完整 C 结论向 native S 下传。

一般 a_R 的增长只会相应缩短 bubble 的对数区间，未必把区间变成有界。例如 a_R=log R 的参数情形仍给 log R 级分母。IB17 是同一个试测度的上界改善，不是最优容量的上界或 sharpness 定理。

还有一个同测度的准确诊断。3.3.4 [SR 主稿](https://github.com/TheorySwampland/ising-model/blob/d6e49bf6cbf0a49368a5a4377ae7918d8b62261c/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/shared-root-source-splitting-batch17.md) SR12 已证明，包括 i=j，
\[
 \frac{F_iF_jG(i-j)}V
 \le P_{\cal Q}(i,j\in C)
 \le\frac{2F_iF_jG(i-j)}V.
 \tag{IB19}
\]
root 本轮直接读取其 §§1–4 并重建 shared-root avoidance 推导；[该稿完整独审](https://github.com/TheorySwampland/ising-model/blob/d6e49bf6cbf0a49368a5a4377ae7918d8b62261c/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/review-shared-root-source-splitting-batch17.md) 本轮全文读取。此处采用已发表的 sandwich，不申领新的两次访问定理。

将 IB19 乘上 q_iq_jVG(i-j)/(F_iF_j) 并在 B_R² 求和，全部系数非负且源势直接抵消，遂有
\[
 \boxed{\qquad
 \frac12{\mathfrak B}_R
 \le E_{\cal Q}\sum_{i,j}\mu_i\mu_j
                   \frac{VG(i-j)}{F_iF_j}
 \le{\mathfrak B}_R .
 \qquad}
 \tag{IB20}
\]
因此这个特定占据试测度的实际平均能量与 bubble 只差至多二倍。若真实 𝔅_R 发散，仅改进其已知两次访问上界的系数不能把同测度能量变为有界。这不证明 𝔅_R 在原模型实际上发散，也不约束根据整条记录另选的最优测度容量。IB20 的 fixed-R passage 使用 RC 的同一有限 B_R 占据指标构造。

## 5. 固定尺度与无限记录的限序

IB14 可完全沿 PC26–29 的有限图证明。先固定原实 R。在大 free outer box H 中使用原 Gaussian 在 H 上的限制；IB6 涉及有限端点列表，IB7 的所有 query 点都在固定 B₂R。固定源 summability 和原 spin moment convergence 使所有充分大 H 同时满足 P_H(𝒜_R)≥η/2、F_H≥cλ 于 B₂R。有限 G_H≤G，V_H≤V，故 IB11 的非随机界统一适用。IB5 因而给同一 R 下的 δ_H lower bound。最后仅以二、四阶源矩收敛取 δ_H→δ_R。outer threshold 可以依赖 R，没有交换两种尺度。

若要在原无限 native law 中表述 IB13，使用已经采用的固定源 complete-record 构造，见 RC §6 及本 unit [GN](../../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/native-gain-response.md)、[NPG](../../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/native-process-globalization.md) 的原 native 设置。原完整 positive component 几乎处处有限，故其中的 odd 标记分量也是有限图；a≠b 时其奇度约束迫使 a 与 b 相连。给每条有限记录一个确定路径规则即可得到 IB7。取样前的端点边缘正是 IB6，因而容量事件的概率下界是直接路径结论。也可先在包含记录的有限盒上取极限；不把 connectivity 无检查地当成 cylinder。

IB18 已使用 RC §6 支付的原 sourced-plus-vacuum complete-record passage。固定 R 时 μ 支持于有限 B_R，质量及能量均是有限个占据指标的有界函数；先恢复其真正完整记录 law，再作空间界。两种记录在各自 passage 中保持各自原 law。

## 6. 验证、归属与剩余问题

这是解析求和与已有容量接口的组合，没有运行新数学程序、Monte Carlo 或旧的有限枚举。没有把数值拟合用作 critical input。

| 项目 | 本文地位 |
| --- | --- |
| native capacity、原 pair 正事件及 radial transversal | 采用 3.3.2 NP 与 3.3.4 PC 的已发表、已审查机制 |
| 原 complete μ、实际源核 bubble cancellation、正 mass/energy 共事件 | 采用本 unit 第十八批 RC |
| 红外与 SQ 逐点取较小值后的 native 求和及 IB13–14 | root 在上述机制上的本批定量改善 |
| 同一较小包络的 complete bubble 求和及 IB17–18 | peer_survey_b 的本批定量改善，root 整理原容量接口 |
| 同试测度实际平均能量的 IB20 夹逼 | peer_survey_b 将 3.3.4 已发表 SR12 接入 RC 的直接诊断；两次访问定理归属 SR |
| 原模型正 Binder 极限幅度、C→S 正容量转移 | 尚未证明 |
| 固定纯幂规范、全部实 mesh 唯一 law、完整 Möbius 协变 | 尚未证明 |

两个新分母来自不同积分：路径能量在一维标签上求和一次 G；complete bubble 在三维空间上求和 G²。它们不允许把两个随机记录混为一个。下一步仍须原模型的新空间估计，而不能仅把已经缩短的对数区间宣称为零。
