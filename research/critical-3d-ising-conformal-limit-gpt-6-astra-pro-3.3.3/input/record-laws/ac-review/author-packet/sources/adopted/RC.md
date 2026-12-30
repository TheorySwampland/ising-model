# 原 complete current 分量的空间容量下界

2026-10-08 UTC。Ising 3.3.5，第十八批。作者：peer_survey_a。本文是原模型、原 Gaussian 源、原 sourced-plus-vacuum law 下的空间下界；RC1–21 已通过[完整非作者审查](../../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/review-original-component-riesz-capacity.md)，数学冻结对象保留在该审查中。原非高斯共形全标度问题未解决。

在同一已选 SQ 列表上，对每个固定 \(0<s<3/2\)，原完整分量在 \([-R,R]^3\) 中以固定正概率具有至少 \(c_sR^s\) 的显式正则 Riesz 容量。证明不假设 \(\delta_R\to0\)，也不使用谱质量律的结论。端点 \(s=3/2\) 保留 \(\log R\) 损失。换成原 Ising 二点核和原目标势 \(F_i\) 后，得到一个精确的预测容量接口及同一对数预算；它没有变成原 native odd 分量的正宏观信息。

## 1. 原 law、量词与来源

始终取题面规定的三维最近邻、零场、临界无限自由态。令
\[
 G(i-j)=E\sigma_i\sigma_j,\quad
 w_i=e^{-|i|_2^2/(2R^2)},\quad W=\sum_iw_i,\quad
 X=\sum_iw_i\sigma_i,
\]
\[
 F_i=E[X\sigma_i],\quad \lambda=F_0,\quad V=EX^2,\quad
 q_i=w_i/\lambda,\qquad B_R=[-R,R]^3\cap\mathbb Z^3.
 \tag{RC1}
\]
这里先固定每一个实 \(R\ge1\)。\(\mathcal Q_R\) 先按原有序权
\(w_aw_bG(a-b)/V\) 取物理端点，再取 sources \(a\triangle b\) 的原 current 和一条独立原 vacuum current，记录其完整正边并集的标记分量 \(C\)。重复端点取消 parity 但保留标记根。它不是单条 current 的 marked odd 分量 \(S\)，不是 collision-conditioned 分量，也不是以容量重新加权的 law。

尺度列表采用已发表 SQ 的原列表。为避免把它误记成任意坏尺度提取，明确写其定义。置
\[
 g(r)=G(re_1),\qquad H(r)=(r+1)^{3/2}g(r).
\]
已证明的 logarithmic bubble 输入给 \(\limsup H(r)>0\)。因此有固定 \(\eta>0\)、固定有限 \(C_{\rm rec}\) 及 \(n_j\to\infty\)，使
\[
 H(n_j)\ge\eta,\qquad
 H(r)\le C_{\rm rec}H(n_j)\quad(0\le r\le n_j),\qquad
 R_j=\lfloor n_j/16\rfloor.
 \tag{RC2}
\]
无界 \(H\) 用 running records；有界 \(H\) 用高于 \(\eta\) 的 quasirecords，并保留可能未知但有限的 \(C_{\rm rec}\)。删去重复与一个固定初始段。本文所有统一空间下界对这个列表中每个充分大的 \(R_j\) 成立；常数只依赖固定模型、\(C_{\rm rec}\) 和明确标出的 \(s\)。没有另选与 Gaussianizing 分支相交的列表，没有给任意指定坏尺度的保持性提取，也不声称所有大实尺度满足 RC2。

本稿的固定来源 checkpoint 是 `48a729d15f7fff5f7a7746963349c7dfac334e9e`。采用的数学输入如下。

| 来源 | 此处准确采用及读取边界 |
| --- | --- |
| 本 unit [NW](../../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/native-witness-response.md)，NW20–21；[DE](../../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/deletion-energy-response.md)，DE2、DE6、DE19–21、§6 | 原一/两次访问、原质量二阶界及固定尺度 complete-record passage。DE 本轮正文全文读取；NW 采用上述公式与 §8，未重审全部祖先。 |
| 3.3.3 [SQ](https://github.com/TheorySwampland/ising-model/blob/48a729d15f7fff5f7a7746963349c7dfac334e9e/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/square-root-plane-contacts.md) 与 [独审](https://github.com/TheorySwampland/ising-model/blob/48a729d15f7fff5f7a7746963349c7dfac334e9e/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/review-square-root-plane-contacts.md) | 二者本轮全文读取；采用 SQ9–14 的列表、两个 MMS 方向及原 fixed-source passage。正文 blob `77a199ed444beac95363118679e9e1748b455c94`；独审 `5d845ba5555fd2cf83a6674e034d99c01c8c61fc`。Hardy/primary-current 祖先不记作本轮全文重审。 |
| 3.3.4 [SR](https://github.com/TheorySwampland/ising-model/blob/48a729d15f7fff5f7a7746963349c7dfac334e9e/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/shared-root-source-splitting-batch17.md) | 正文全文读取，blob `4ea05ef25c6de8851f465e191bbe4da0d314fa91`。Gaussian cosh 下界及原 positive mass windows 已在 SR21–24；不作为本文首次成果。其独审本轮未读。 |
| 3.3.4 [PC](https://github.com/TheorySwampland/ising-model/blob/48a729d15f7fff5f7a7746963349c7dfac334e9e/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/native-capacity-progress.md)；3.3.2 [batch67 capacity intake](https://github.com/TheorySwampland/ising-model/blob/48a729d15f7fff5f7a7746963349c7dfac334e9e/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/input/batch67-native-capacity-intake.json) | PC 的 finite setup、原路径/实际 covariance 容量 §§7–9 与去重范围直接读取；未记作全文。intake 全文读取，仅用于已有 native capacity/bubble bridge 的来源地图，不等同逐篇祖先证明重审。 |

一/两次访问、正质量窗口、SQ 列表及一般 Rayleigh-capacity 机制均是已有输入。本文的具体新组合是下面原 \(\mathcal Q_R\) 下的 Riesz 能量、固定正概率空间容量与同时多尺度覆盖结论；不申领仓库外文献优先权。其证明逐式给出。

## 2. 原占据测度的固定正质量

定义未归一化随机正测度
\[
 \mu_R(i)=q_i\mathbf1_{\{i\in C\cap B_R\}},\qquad
 m_R=\sum_i\mu_R(i).
 \tag{RC3}
\]
原身份及非负删除余项给，包括 \(i=j\)，
\[
 \mathcal Q_R(i\in C)=\frac{F_i^2}{V},\qquad
 \mathcal Q_R(i,j\in C)\le\frac{2F_iF_jG(i-j)}{V},
 \qquad E_{\mathcal Q_R}q(C)^2\le2.
 \tag{RC4}
\]
对角第一式不是第二式中系数二的近似；本文两者各按其用途保留。

Gaussian 的已知中心最大值为 \(F_i\le\lambda\)。偶对称的精确卷积又给
\[
 F_i=w_i\sum_zG(z)w_z\cosh(i\cdot z/R^2)\ge\lambda w_i.
 \tag{RC5}
\]
特别是 \(V\le\lambda W\)，且 \(V\ge\lambda\sum_iw_i^2\asymp\lambda R^3\)，而 \(W\asymp R^3\)。这些比较对全部实 \(R\ge1\) 有共同常数，不需 SQ。由 RC4–5，
\[
 E m_R=\frac1{\lambda V}\sum_{i\in B_R}w_iF_i^2
 \ge\frac1W\sum_{i\in B_R}w_i^3\ge a>0,
 \qquad E m_R^2\le2.
 \tag{RC6}
\]
最后的常数可取任意正数
\(a\le\inf_{R\ge1}\sum_{B_R}w_i^3/W\)。其严格正性来自
\(w_i^3\ge e^{-9/2}\) 于 \(B_R\)、\(|B_R|\ge cR^3\) 和 \(W\le CR^3\)。没有把无限源改成盒内源；只有被检验的占据测度作了截断。

Paley–Zygmund 的同一原 law 版本遂给
\[
 \mathcal Q_R(m_R\ge a/2)\ge p_0:=a^2/8.
 \tag{RC7}
\]
这个质量结论是 SR/DE 机制的局部化应用，不是本稿的新质量定律。

## 3. SQ 上的局部两点包络及 Riesz 能量

固定 RC2 的 \(R=\lfloor n/16\rfloor\)，记 \(h=g(n)\)。对 \(r\le n\)，
\[
 g(r)\le C_{\rm rec}h\left(\frac{n+1}{r+1}\right)^{3/2}.
\]
由下 MMS 比较，\(G(z)\ge h\) 于 \(B_R\)，故
\(\lambda\ge cR^3h\)。上 MMS 比较与 \(|i-j|_\infty\le2R\le n\) 因而给
\[
 G(i-j)\le C\lambda R^{-3/2}
 (1+|i-j|_\infty)^{-3/2},\qquad i,j\in B_R.
 \tag{RC8}
\]
这是局部包络，足够以下证明；没有在任意删域调用 MMS。其对角亦有效：RC2 在 \(r=0\) 已保留 \(g(0)=1\)。顺便 \(h\ge cR^{-3/2}\) 给 \(\lambda\ge cR^{3/2}\)。

对 \(s>0\) 定义明确的正则核
\[
 k_s(i,j)=(1+|i-j|_\infty)^{-s},\qquad
 I_{s,R}(\mu)=R^s\sum_{i,j}\mu_i\mu_j k_s(i,j).
 \tag{RC9}
\]
对角核等于一；不使用无穷自能核，也不删除对角项。本文所谓 Riesz 容量只指这个核的变分定义，不额外调用连续或随机游走容量的等价定理。

因为 \(q_iF_i\le w_i\)，RC4 给
\[
 E I_{s,R}(\mu_R)
 \le\frac{2R^s}{V}\sum_{i,j\in B_R}w_iw_jG(i-j)k_s(i,j).
 \tag{RC10}
\]
原两点分量概率是先平均，再用非随机核求和；未对 current-adapted 的端点源使用一次访问定理。用 RC8、\(w\le1\)、三维壳数至多 \(C(r+1)^2\)，得到
\[
 E I_{s,R}(\mu_R)
 \le C R^{s-3/2}\sum_{r=0}^{2R}(r+1)^{1/2-s}
 \le
 \begin{cases}
 K_s,&0<s<3/2,\\
 K_*\log(2+R),&s=3/2.
 \end{cases}
 \tag{RC11}
\]
这里先乘 \(|B_R|\le CR^3\)，再用 \(V\ge c\lambda R^3\)。\(r=0\) 的贡献是 \(O(R^{s-3/2})\)，在所述范围内已支付。固定 \(s<3/2\) 时 \(K_s<\infty\)，但不宣称其在 \(s\uparrow3/2\) 一致；该估计的常数至多按 \((3/2-s)^{-1}\) 增长。

## 4. 固定正概率的空间容量与覆盖

对非空有限 \(A\subset\mathbb Z^3\)，定义
\[
 \operatorname{Cap}_s(A)
 =\left[\inf_{\nu\in\mathcal P(A)}
       \sum_{i,j\in A}\nu_i\nu_jk_s(i,j)\right]^{-1},
 \qquad\operatorname{Cap}_s(\varnothing)=0.
 \tag{RC12}
\]
概率单纯形是紧的，核严格正且有限，故这个定义无奇异逆问题。

取 \(0<s<3/2\)。由 RC7 与 Markov，不要求两个事件独立，
\[
 \mathcal Q_R\{m_R\ge a/2,\ I_{s,R}(\mu_R)\le2K_s/p_0\}
 \ge p_0/2.
 \tag{RC13}
\]
在此同一事件取 \(\nu=\mu_R/m_R\)，立即得到
\[
 \boxed{\quad
 \mathcal Q_R\{\operatorname{Cap}_s(C\cap B_R)\ge c_sR^s\}
 \ge p_0/2,\qquad
 c_s=\frac{a^2p_0}{8K_s}>0,
 \quad R\in\mathrm{SQ}.
 \quad}
 \tag{RC14}
\]
特别 \(s=1\) 给正概率的 \(R\) 级显式核容量。它是对完整原分量空间分散的下界，不只是总质量矩上界。

端点用 RC11 的第二行同样给
\[
 \mathcal Q_R\{\operatorname{Cap}_{3/2}(C\cap B_R)
      \ge c_*R^{3/2}/\log(2+R)\}\ge p_0/2.
 \tag{RC15}
\]
本文没有去掉此对数。若固定有限多个 \(s\)，对能量事件分配有限个 Markov 预算可使这些结论同时成立；未声称所有 \(s<3/2\) 共享同一常数。

还有一个不另付概率的几何推论。若任意 \(A\) 可由 \(N\) 个 \(\ell^\infty\) 直径至多 \(\ell\) 的集合覆盖，分配重叠点形成分割，任意 \(\nu\) 满足
\[
 \sum_{i,j}\nu_i\nu_j k_s(i,j)
 \ge(1+\ell)^{-s}\sum_{b=1}^N\nu(A_b)^2
 \ge\frac{(1+\ell)^{-s}}N.
\]
所以 \(\operatorname{Cap}_s(A)\le N(1+\ell)^s\)。在 RC14 的同一事件上，覆盖数满足
\[
 N_\ell(C\cap B_R)\ge c_sR^s/(1+\ell)^s,
 \qquad 1\le\ell\le R,
 \tag{RC16}
\]
并且对所有这些 \(\ell\) 同时成立。无需逐尺度事件独立性或并合界。这没有证明任何固定连续极限集合的维数，因为尚未构造那种集合极限。

## 5. 换回实际二点核：准确的目标势与 bubble 成本

为准确比较物理用途，在同一个固定 \(R\) 定义
\[
 K_R^F(i,j)=\frac{V G(i-j)}{F_iF_j},\qquad
 \operatorname{Cap}_R^F(A)
 =\left[\inf_{\nu\in\mathcal P(A)}
             \sum_{i,j}\nu_i\nu_j K_R^F(i,j)\right]^{-1},
 \tag{RC17}
\]
空集时定为零。所有 \(F_i>0\)；这个核正半定，是原 covariance 的确定性对角变换。逐样本的原线性投影给精确变分解释
\[
 \operatorname{Cap}_R^F(A)
 =\sup_{b_i\ge0,\ \operatorname{supp}b\subset A,\ b\ne0}
 \frac{(\sum_i b_iF_i)^2}{V\sum_{i,j}b_ib_jG(i-j)}
 \le\frac{E\{E[X\mid\sigma_A]^2\}}V\le1.
 \tag{RC18}
\]
换元为 \(\nu_i=b_iF_i/\sum_jb_jF_j\)。所有自旋是与 current 记录独立的新原样本；因此对随机 \(A=C\cap B_R\) 先固定 \(A\)，再平均即可。这里没有改变协方差到 free deleted-domain，也没有将符号可变的最优系数误认为非负最优系数；等式只涉及所显示的非负变分类。

同一个占据测度有完全抵消的精确上界
\[
 \begin{aligned}
 E\sum_{i,j}\mu_R(i)\mu_R(j)K_R^F(i,j)
 &\le\frac2{\lambda^2}
     \sum_{i,j\in B_R}w_iw_jG(i-j)^2\\
 &=:\mathfrak B_R.
 \end{aligned}
 \tag{RC19}
\]
这里 \(F_iF_j\) 与原两次访问上界直接抵消。没有 source、normalizer、law 或删域的转换损失。由 RC8 与三维壳数，
\[
 \mathfrak B_R\le
 C R^{-3}|B_R|\sum_{r=0}^{2R}(r+1)^{-1}
 \le C\log(2+R).
 \tag{RC20}
\]
重复 RC13，或直接保留已定义的 \(\mathfrak B_R\)，得到
\[
 \boxed{\quad
 \mathcal Q_R\left\{\operatorname{Cap}_R^F(C\cap B_R)
       \ge\frac{a^2p_0}{8\mathfrak B_R}\right\}
 \ge p_0/2,
 \qquad
 \operatorname{Cap}_R^F\ \text{因此有 }c/\log(2+R)\text{ 的同概率下界。}
 \quad}
 \tag{RC21}
\]
\(\mathfrak B_R>0\)，因对角项存在。RC19–21 是原实际核和原目标势的可检查接口；一般 Rayleigh 与 bubble cancellation 方法已经见于所列 native-capacity 文献，本文不将一般方法领为新创。

RC11 与 RC20 的差别具体可见：Riesz 测试支付 \((1+r)^{-s}\) 乘一次 \(G\)；实际核测试支付第二次 \(G\)，在 SQ 端点包络下成为 \((1+r)^{-3}\)，正好出现调和和式。这是本证明的对数预算，并非证明真正最优容量只能有对数量级。

此外 \(S\subset C\) 只给容量的 \(\operatorname{Cap}(S)\le\operatorname{Cap}(C)\) 方向；RC14 或 RC21 不能下传到 native \(S\)。现有 native information/Binder 接口需要那个更小原记录，或另一个原概率空间见证。即使 RC21 对完整 \(C\) 改进到固定正常数，也不自动支付这个区分。本文未推出正 native gain、正 Binder 幅度、谱指数混合形状的固定违约或非高斯极限。

## 6. 固定实尺度的无限完整记录 passage

这里不把 connectivity 当作 cylinder event。采用 DE §6 已读且已独审的 ID 固定源 complete-record 输入及其 FE 祖先：在本临界自由态中，固定兼容 source tuple 的标记完整 sourced-plus-vacuum 分量几乎处处有限；free outer exhaustion 对其有限闭合记录收敛，记录保留外穿边为零及重复标记根。本文没有重新证明该 qualitative finiteness theorem。

具体地，先固定实 \(R\)、有限 source tuple 列表及一个确定容纳盒。完整分量位于该盒的闭合事件可在有限边记录中表达；限制此事件后把有限图 RC4 传过去。容纳盒再增大，既有 almost-sure finiteness 使遗漏概率趋零。随后恢复 summable ordered endpoint mixture：固定 \(R\) 时 \(\sum_{a,b}w_aw_b=W^2<\infty\)，相关权不超过 \(w_aw_b\)，且有限源分母趋于正 \(V\)。先截断 tuple 尾再归一化，便是 ID/DE 的原 complete-record TV passage。不存在按容量或当前分量重选 endpoint 的步骤。

固定 \(R\) 时 \(B_R\) 是有限集合。\(m_R\)、RC9 能量和 RC19 能量均为有限个占据指示的有界函数，界可依赖此固定 \(R\)。因此上述 complete-record TV 传递其均值及事件概率，无需先证明跨尺度一致可积。所有二点数值、\(F_i\)、\(V\) 先由原 spin moment convergence 和 Gaussian summability 恢复；率分母始终是原无限态 \(\lambda\)。有限图的 \(G_H\le G\)、\(F_i^H\le F_i\le\lambda\) 也保证 DE 二阶矩界统一有效。

RC5 的 Gaussian cosh 下界是在已经恢复的平移不变无限态中使用；不将它断言为任意有限 free box 的逐点下界。RC8 同样只使用无限态 MMS。固定 \(R\) 的原 law 及其身份全部建立之后，才让 \(R\) 沿 RC2 的同一列表变化。整个论证既不需要 outer threshold 关于 \(R\) 的一致速度，也不交换 scale limit 与 nonlocal current limit。

## 7. 验证与本批贡献边界

本稿是解析证明；没有运行临界模拟、有限图 Monte Carlo 或数值拟合。所有新的估计只用已注明的一/两次访问、Gaussian 卷积、壳求和、Paley–Zygmund、Markov 和一个明确试测度。无需新增有限图枚举来验证这些有符号方向及对角项。

对邻近新文件的只读筛查也保留边界：defect 的 `source-query-spatial-spread.md` 和 `majority-root-quadratic-information-obstruction.md` 各只读开头约一万字符，未采用它们的未读主证。前者是 source-conditioned legal-query 记录的对数径向散开，后者是另一 root partition/信息实验；没有据其摘要断言当前原 \(\mathcal Q_R\) 的容量定理。仓库关键词搜索未返回命中并不构成不存在同类定理的证据。

与已发表原质量谱律 MS/SL 及全时间 native 标量输入 AS/NPG 的关系是：本稿确实给同一真实完整 \(C\) 的空间正事件，且不需 Binder vanishing 假设；它不与那些必要条件形成已证矛盾。尚缺的空间机制须把真实几何转成正确原 law 下的非消失预测/删除能量，或直接给质量 law 的谱混合违例。固定纯幂、全实 mesh law 及完整特殊共形协变的原缺口也未由本稿解决。
