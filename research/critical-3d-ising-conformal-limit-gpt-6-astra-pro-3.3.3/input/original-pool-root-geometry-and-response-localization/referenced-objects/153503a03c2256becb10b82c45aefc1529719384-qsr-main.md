# 原生成标记自项给出的固定池门定量响应

Ising 3.3.4；QSR-v1 作者候选；2026-10-12 UTC。唯一新证明作者 /root。此稿尚无独立非作者审票；作者自读不算审票。原始三维临界 Ising 非高斯共形标度极限问题仍 **OPEN**。

## 1. 所得下界和前提

[BCR 主文][BCR]及其[完整审稿][BCR-R]已给出原根响应的非负 self term 和原 genuine parity padding。本稿只在 BCR3 指定选择器的适用域内，进一步把**已经给定的选择质量**变成一个固定池门内的明确衰减下界。

具体地，保持临界自由最近邻 \(\mathbb Z^3\) Ising、原 Gaussian profile、两个原 ordered priors、实际 ordinary 完成与原 full physical kernel。若某个实际尺度 \(R\ge1\) 上，指定选择器满足 \(0\le j_R\le B\) 与 \(E_{P_R}j_R\ge m_0>0\)，其中 \(B,m_0\) 为固定常数，则存在只依赖这些常数及旧 Gaussian/critical 常数的固定有限 \(L_0\)，使同一原池的
\[
 \mathcal J_R^{L_0}\ge
 \frac{p_{\rm D}^2m_0e^{-3C_0^2/2}}
      {2\lambda_{B,R}V_R}
 \ge c_{\rm QSR}R^{-9}>0 .
 \tag{QSR1}
\]
\(C_0,L_0,c_{\rm QSR}\) 在下文明确选取。结论适用于每一个满足所列条件的实尺度，也适用于已给定的同一尺度族；本稿不构造新的正质量族，不相交不同 record/Binder 族，不以任意子序列替代原题的 full-mesh 要求。

这个下界允许随 \(R\) 衰减。它没有支付宏观正响应、边界簇对的统一正质量、native surplus 或 Binder floor。它也不声称固定门捕获了整个 \(\mathcal J_R\) 的一个固定比例。

## 2. 原法与已有合同

记
\[
 \begin{gathered}
 w_R(z)=e^{-|z|_2^2/(2R^2)},\qquad
 W_R=\sum_z w_R(z),\qquad W_A=\sum_{z\in A}w_R(z),\\
 G(u,v)=\langle\sigma_u\sigma_v\rangle_{\beta_c}^{\rm f},\qquad
 \lambda_{B,R}=\sum_z w_R(z)G(0,z),\qquad
 V_R=\sum_{u,v}w_R(u)w_R(v)G(u,v),\\
 \pi_R(a,b)=\frac{w_R(a)w_R(b)G(a,b)}{V_R},\qquad
 P_R=\pi_R(a,b)\pi_R(x,y)P^{a\triangle b,\varnothing},\qquad
 p_{\rm D}=\tanh^2\beta_c>0 .
 \end{gathered}
 \tag{QSR2}
\]
两个 ordered priors 原样保留。给定生成对后第一 current 有源、第二 current 初始 vacuum，目标对独立且不 source current；重复物理 marks 仍在。\(K\) 是完整正支撑中含生成标记 \(a\) 的 raw 根。\(E=E_\beta\) 是 BCR2 的实际普通完成池，包括 queried-zero endpoints 和 isolates。BCR23 后的原 marked-record 约定保证 \(a\in E\)，而 \(a\in K\) 由根定义给出；**不需要也不声称 \(E\subseteq K\)**。

\(j_R\) 只取 BCR3 的 \(j^\chi,j^{\min}\) 或其已允许 \(\mathscr H_{\rm par}\) restrictions，保留原 cap、guard、late/retained masks、proper prospective 排除、真实 answered decrements 与原 hit rate。固定 \(0<m_0\le B<\infty\)，在所考虑尺度假设
\[
 0\le j_R\le B,\qquad m_R:=E_{P_R}j_R\ge m_0 .
 \tag{QSR3}
\]
这不是对任意完整整数可测 attachment 密度授予 padding 合同。质量 \(m_R\) 没有被除掉，也没有替换原 prior。

令 \(M_w^i=\sum_z w_R(z)\sigma_z^i\)，\(M_E^i=\sum_{z\in E}w_R(z)\sigma_z^i\)，\(E_N\) 为原完整物理核平均。对确定性 \(L>0\)，定义原 BCR23 mixed coefficient 的同池门版本
\[
 \mathcal J_R^L=
 E_{P_R}\!\left[
  \frac{j_R1_{\{W_E\le L\lambda_{B,R}\}}\,
       E_N(M_w^1M_w^2M_E^1M_E^2)}
       {\lambda_{B,R}V_RW_E}\right].
 \tag{QSR4}
\]
全正 Gaussian 下 \(W_E>0\)；一般零池分支沿用原零值约定。观察者仍只有原 \(\beta\) 及其池上两份原 unit-noise Gaussian 记录，源强 \(\alpha_R\) 不改。\(K\) 仍是解析 latent variable。

本稿采用已审 BCR9、13、18 及 §6 的同 gate genuine padding：
\[
 \begin{split}
 \mathcal J_R^L
 &\ge p_{\rm D}^2 E_{P_R}\!\left[
  j_R1_{\{W_E\le L\lambda_{B,R}\}}
      \frac{W_E}{\lambda_{B,R}}\bar r(K)\right],\\
 V_R\bar r(K)&=W_K^2+W_Kb_K+q_K^\partial\ge W_K^2 .
 \end{split}
 \tag{QSR5, credited BCR/RPF}
\]
门事件只由原 coarse record 决定，属于旧合同已经允许的同一 \(\mathscr H_{\rm par}\) restriction。这里不是从一般完整根字段的条件恒等式扩大 padding 范围。

另外仅用 BCR16、§9 中明确支付的原 Gaussian 全实尺度合同
\[
 E_{P_R}\left(\frac{W_E}{\lambda_{B,R}}\right)^2
       \le \frac2{p_{\rm D}^2},\qquad
 F_R(z):=\sum_u w_R(u)G(z,u)\le\lambda_{B,R},\qquad
 V_R\ge c_G\lambda_{B,R}W_R ,
 \tag{QSR6}
\]
其中 \(c_G>0\) 固定。来源分别归 PPD 的原 pool 二阶矩、GM5 及 SSG31；本稿通过 BCR 已审合同采用，不声称重新独审这些祖先。QSR6 是原 \(P_R\) 的无条件矩与原 homogeneous profile 的比较，不是稀有历史、删图 prior 或 \(j_RP_R/m_R\) 的同常数条件估计。没有使用 Binder collapse。

## 3. 生成标记的原概率尾

原 generating prior 直接给边缘
\[
 P_R(a=z)=\frac{w_R(z)F_R(z)}{V_R}.
 \tag{QSR7}
\]
这里仅把原 \(b\) 求和，独立目标 prior 总和为一；没有对 \(j_R\) 或根作新的条件化。由 QSR6，对于任何 \(C>0\)，
\[
 P_R(|a|_2>CR)
 \le c_G^{-1}
 \frac{\sum_{|z|_2>CR}w_R(z)}{W_R}.
 \tag{QSR8}
\]

为把高斯源尾写成对所有 \(R\ge1\) 统一的常数，令 \(h=\sqrt3/2\)。若 \(x\in z+[-1/2,1/2]^3\)，则
\[
 |z|_2^2\ge |x|_2^2/2-h^2,\qquad
 w_R(z)\le e^{3/8}e^{-|x|_2^2/(4R^2)}.
\]
当 \(|z|_2>CR\) 且 \(C>h\) 时，这个单位立方体中的点满足
\(|x|_2>CR-h\ge(C-h)R\)。对互不重叠的单位立方体积分，得到
\[
 \sum_{|z|_2>CR}w_R(z)
 \le e^{3/8}R^3
       \int_{|u|_2>C-h}e^{-|u|_2^2/4}\,du .
 \tag{QSR9}
\]
边界重叠只在零 Lebesgue 测集上，不影响求和。该估计不需要 lattice source cutoff 与 current graph cutoff 的任何互换。

另一方面，取 \(|z_i|\le\lfloor R/\sqrt3\rfloor\) 的格点，它们满足 \(|z|_2\le R\)，且每点源权至少 \(e^{-1/2}\)。由 \(2\lfloor t\rfloor+1\ge t\) 对 \(t\ge0\) 成立，
\[
 W_R\ge
 e^{-1/2}(2\lfloor R/\sqrt3\rfloor+1)^3
 \ge \frac{e^{-1/2}}{3\sqrt3}R^3 .
 \tag{QSR10}
\]
结合 QSR8–10，定义
\[
 T(C):=3\sqrt3\,e^{7/8}
        \int_{|u|_2>C-h}e^{-|u|_2^2/4}\,du
 \quad(C>h).
 \tag{QSR11}
\]
则 \(T(C)\downarrow0\)，且
\[
 \sup_{R\ge1}P_R(|a|_2>CR)\le c_G^{-1}T(C).
 \tag{QSR12}
\]
积分尾的消失只用通常的 Gaussian 可积性，未作数值计算、枚举或模拟。这一步是原生成标记的绝对尾，不称为稀有 selected history 的相对尾。

## 4. 两个固定门保留实际选择质量

固定选择 \(C_0>h\)、\(1\le L_0<\infty\)，满足
\[
 \frac{B}{c_G}T(C_0)\le\frac{m_0}{4},
 \qquad
 \frac{2B}{p_{\rm D}^2L_0^2}\le\frac{m_0}{4}.
 \tag{QSR13}
\]
第一个选择因 QSR11 的尾消失可行；第二个例如取
\(L_0=\max\{1,\sqrt{8B/(p_{\rm D}^2m_0)}\}\)。
二者依赖固定 \(B,m_0,c_G,\beta_c\)，不依赖 \(R\)、实现的 current、marks 或被选中的稀有历史。

在同一个原 \(P_R\) 中，用 \(j_R\le B\)、QSR6 的二阶矩和 QSR12，
\[
 \begin{split}
 E_{P_R}[j_R1_{\{|a|_2>C_0R\}}]
 &\le Bc_G^{-1}T(C_0)\le m_0/4,\\
 E_{P_R}[j_R1_{\{W_E>L_0\lambda_{B,R}\}}]
 &\le B\,P_R(W_E>L_0\lambda_{B,R})\\
 &\le \frac{2B}{p_{\rm D}^2L_0^2}\le m_0/4 .
 \end{split}
 \tag{QSR14}
\]
这只把有界密度乘回无条件尾；没有断言 \(j_R\) 与 \(a\)、\(W_E\) 独立。尤其没有把无条件二阶矩移入新的条件 law。

记
\(\mathsf G_R=\{|a|_2\le C_0R,\ W_E\le L_0\lambda_{B,R}\}\)。
在非负有限测度 \(j_R\,dP_R\) 中使用并集界得
\[
 E_{P_R}[j_R1_{\mathsf G_R}]
 \ge m_R-\frac{m_0}{2}\ge\frac{m_0}{2}.
 \tag{QSR15}
\]
池门本身保留的质量至少为 \(m_R-m_0/4\ge3m_0/4\)。
这些是实际原选择质量估计；没有将空间门追加到实际停时，也没有改造原采样流程。空间门仅用于对已有非负自项取下界。

## 5. 同一原自项的响应下界

在 \(\mathsf G_R\) 上，生成标记源权满足
\[
 w_R(a)\ge e^{-C_0^2/2},\qquad
 W_EW_K^2\ge w_R(a)^3\ge e^{-3C_0^2/2}.
 \tag{QSR16}
\]
第二式只需要 \(a\in E\cap K\)。不要求整个 \(E\) 包含于 raw 根，亦没有把 raw 根与 first-current FK 根混同。

将 QSR5 用于原 \(j_R\) 和同一确定池门 \(L_0\)，再仅在其非负 self term 中限制到 \(\mathsf G_R\)，得到
\[
 \begin{split}
 \mathcal J_R^{L_0}
 &\ge \frac{p_{\rm D}^2}{\lambda_{B,R}V_R}
 E_{P_R}\!\left[
 j_R1_{\{W_E\le L_0\lambda_{B,R}\}}W_EW_K^2\right]\\
 &\ge \frac{p_{\rm D}^2e^{-3C_0^2/2}}{\lambda_{B,R}V_R}
          E_{P_R}[j_R1_{\mathsf G_R}]\\
 &\ge \frac{p_{\rm D}^2m_0e^{-3C_0^2/2}}
             {2\lambda_{B,R}V_R}.
 \end{split}
 \tag{QSR17}
\]
这完成 QSR1 的第一个界。相同证明对任意已指定 \(L\ge L_0\) 成立，因为 \(\mathsf G_R\) 仍包含在该池门中。同样，直接对无池门的 QSR5 使用 \(\mathsf G_R\) 给原完整 \(\mathcal J_R\) 的相同下界；这两个结论分别来自已有 padding，不需要额外断言某个未逐点检查的 mixed integrand 的单调性。

没有先删除原 hit、换掉 \(j^{\min}\) 的 \(\omega_k\) 或改用 \(j^\chi\) 的质量：QSR3 必须对正在使用的那个具体选择器成立。所有有限 cap、proper exclusion 和已准许 restrictions 均留在它自身的 \(m_R\) 中。

## 6. 一个不需额外临界指数的全实尺度率

单调 Gaussian 的一维积分比较给
\[
 \sum_{n\in\mathbb Z}e^{-n^2/(2R^2)}
 \le 1+\sqrt{2\pi}R
 \le (1+\sqrt{2\pi})R,\qquad R\ge1 .
\]
第一步是把每个正整数点值用其左邻单位区间的积分控制，再用负半轴对称性。三维源为三个一维因子的乘积，故
\[
 W_R\le(1+\sqrt{2\pi})^3R^3.
 \tag{QSR18}
\]
原自旋两点函数满足 \(0\le G(u,v)\le1\)，所以
\[
 \lambda_{B,R}\le W_R,\qquad
 V_R\le W_R^2,\qquad
 \lambda_{B,R}V_R
 \le (1+\sqrt{2\pi})^9R^9 .
 \tag{QSR19}
\]
这里没有使用未证明的纯幂二点渐近、三维临界指数、删图比较或新的 infrared 上界。

因此可明确取
\[
 c_{\rm QSR}
 =\frac{p_{\rm D}^2m_0e^{-3C_0^2/2}}
        {2(1+\sqrt{2\pi})^9}>0,\qquad
 \mathcal J_R^{L_0}\ge c_{\rm QSR}R^{-9}.
 \tag{QSR20}
\]
这个指数来自对 \(\lambda_{B,R}V_R\) 的粗体积上界，没有最优性声称。更精细的旧临界估计若被另行准确接入可以改变显示率；本稿没有为此引入额外来源或计算。

## 7. 适用族、限序和不能推出的结果

QSR17 比 \(R^{-9}\) 更直接：它保留原 \(\lambda_{B,R}V_R\) 分母。所有证明都在已经构造、具有完整 Gaussian source 的原临界 \(P_R\) 上进行。固定尺度的定义与可积性由 BCR 的 complete-current/physical-kernel 合同给出；上述 Gaussian 尾和源和界只对确定源权作通常的正求和。不另取 \(j_L\) 的有限体积极限，不把原真正第二 residual source 强行设为空。

若原先给定一个无界实尺度族 \(\mathscr R\)，并且 QSR3 在其中每个足够大尺度对同一个 \(B,m_0\) 成立，则同一固定 \(C_0,L_0,c_{\rm QSR}\) 对该族最终全体尺度有效。若只知道各 \(m_R>0\) 而没有统一 \(m_0\)，不能宣称这些常数统一。若 \(B=B_R\) 增长，也不能继续把这里的 \(C_0,L_0\) 称为固定。证明对 Binder deficit 没有假设，但不因此制造某个满足 QSR3 的 family 或与另一 family 的交集。

特别保留以下范围：

- QSR20 不给 \(\liminf_R\mathcal J_R^{L_0}>0\)。BCR 已付 self term 的 \(O(BR^{-1/3})\) 上界与本稿更弱的 \(R^{-9}\) 下界相容，没有矛盾。
- 固定门保留选择质量和一个微弱 self response，仍不证明它捕获原完整 response 的固定比例。这里没有控制 response-weighted 门外相对误差。
- 下界只来自 self term，不能从中推出 BCR 的 \(\Xi_R\)、\(\mathcal B_R^\partial\)、BCO 的固定 cut 质量或其他边界多分量量为正。
- 这是原 mixed coefficient \(\mathcal J\) 的下界。Gaussian 观察强度、unit noise、原 \(\alpha_R\) 和既有投影误差必须在后续比较中完整保留；\(\alpha_R=0\) 时它不产生正观察信号。
- 任意原 attachment 密度、不同 prior、额外 FK completion、changed target law 或 unrestricted integer masks，不能只凭 \(0\le j\le B\) 与正质量套用 QSR5。一般实际 allocation \(\kappa\) 仍未付。
- 任何下游要求一个 \(a_R\le\mathcal J_R\) 或 \(a_R\le\mathcal J_R^{L_0}\) 的使用，必须先核对它与本稿具有同一 law、指定 selector、gate、normalizer 和尺度族。衰减下界不能被改写成所需的统一正输入。

\(m_0>0\) 排除了零选择质量；若 \(B=0\) 或原 \(m_R=0\)，原加权量为零，不能使用正结论，也不对零质量归一化。全正 Gaussian 保证原分母有意义。重复 marks 和 marked singleton 的原约定保留；如果某个实际记录的指定 \(j=0\)，它不会贡献 QSR15 的好区质量。

## 8. 来源、贡献和完整审查请求

本稿的直接数学前提只有两件已完整读过的 BCR main/full review。根 flip、self term、原 genuine padding、原池二阶矩和 Gaussian 比较都是旧贡献。新文本把这些合同与原生成边缘的紧性及两个固定门预算合并，给 QSR17、20 的显式同-selector 衰减下界。通常的 Gaussian 求和、并集界、Markov 界和非负积分不作新工具或全仓优先权声称。

Root 为本候选唯一新证明作者。此前只请 frontier 查找已有 self term 和相近已写明下界；对方返回的是旧 RPF/BCR/PPD 的已存在公式定位，没有提供本文新的 Gaussian 尾推导、固定门选择、组合证明或修补。本文不把未亲自作为直接前提读取的 PPD 段落纳入证明。后来 occupation 被请做 BCR source-only 准备，未向其交付本候选公式或推导；其来源核查不会变成本文的共同作者贡献或提前审票。完整形成与角色时序见随附 ledger。

请独立非作者完整审查 QSR1–20 及全部未编号论证，尤其核对：原 generating marginal；\(a\in E\cap K\) 的 marked-record 合同而非 \(E\subset K\)；same-gate genuine padding 的指定 selector 范围；Gaussian 单位立方体尾常数和全实 \(R\) 量词；两个相关尾在 \(j\,dP\) 中的并集预算；self term 的三次原源权、\(\lambda_BV\) 分母与 \(R^{-9}\) 率；固定质量前提及全部不推出的宏观结论。

此稿尚无独审。真实尺度一致联合 boundary response、原 \(\kappa\)、native conversion、正第四亏损、固定纯幂指数、唯一 full-mesh 非高斯场、全部 Schwartz 混合矩、OS/clustering 及完整 Möbius/SCT 协变均未在本稿解决。原题 **OPEN**。全程数学程序、CAS、枚举、模拟、formal checker、收到 helper 代码体阅读/执行/import、Git CLI、远端写入及旧冻结/同行修改均为零。

[BCR]: sources/BCR-main.md
[BCR-R]: sources/BCR-review.md

