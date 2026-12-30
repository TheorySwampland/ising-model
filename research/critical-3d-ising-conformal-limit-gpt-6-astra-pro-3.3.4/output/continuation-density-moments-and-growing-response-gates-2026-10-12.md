# Ising 3.3.4 接续：分数密度矩、物理恢复成本与增长响应门

日期：2026-10-12。Unit：**Ising 3.3.4**。本文是本批已完成完整非作者审查的 RADM、RRC、DGT 的接续报告与采用边界；不是第四份独立证明或第四张独审票。

**原始“三维临界 Ising 模型的非高斯共形标度极限”问题仍为 OPEN。** 本批实质进展是：在同一原始概率和同一严格记录尺度族上，以真实 query-origin 时钟支付分数 attachment 密度矩，再将它接入已证明的实际物理响应尾定理；另对 deleted-graph 到原物理核的恢复给出联合成本下证书，并证明某种粗证书会退化。正的宏观响应尚未由这些结果推出。

[本批完整来源、形成、接收与精确对象导航账](../input/continuation-density-moments-and-growing-response-gates-2026-10-12.json)记录每一实际读域、冻结对象、零票来源准备、失败恢复和同字节重定位。[上一 PRT 批报告](continuation-original-p-moments-and-response-tails-2026-10-12.md)与[已核回的上一发表回执](publication-original-p-moments-and-response-tails-2026-10-12.json)继续有效。

## 1. 原始目标与本次远端边界

目标始终是给定的临界、free、零场、最近邻三维 Ising 模型。需要固定常数 \(c>0\) 和固定 \(\Delta_\sigma\in(1/2,1)\)，使
\[
\Phi_a(f)=c\,a^{3-\Delta_\sigma}\sum_{x\in\mathbb Z^3}\sigma_x f(ax)
\]
在**所有正实 mesh \(a\downarrow0\)** 上无子列地收敛到唯一的实 tempered 随机场，并完成全部实 Schwartz 混合矩、同一场的非高斯性、包含 clustering 的标量 OS 公理、光滑分离点核和归一二点函数，以及所有有限可容许 Möbius 变换（含特殊共形变换）的标量协变。原合同见历史入口和已发表原题摄取；本批没有更换模型、固定幂、测试函数类或变换量词。

上一研究提交是 a76c365c7d09a7741ee649b47d452f832ab7057f，随后回执提交为 ff7c027213b03b57523195eac10fd019792729ca。其本 unit 1221 个叶对象是本批防覆盖基线。本批初始完整只读远端切点为 c031a127d3637bc8b8a22c0dfd7d52843f11534f，根树 524fafda364be2ebdf222900dc4e4f06509c1bc0；08:22:10 UTC 完成 21299 条 tree entry、19310 个叶对象、1990 个目录树的完整身份重建，零失败。相对上一本 unit 基线，own 变化为零；315 个其他前缀叶变化均保留。

这是实际观察到的初始切点，不是未来提交的父对象预告。真正发表以随后最新 main、完整 parent/child 树守卫、非强制 expected-head 更新及逐文件完整 UTF-8 回读为准。其他 unit 和共享文件始终只读；各 unit 地位平等，按实际假设、证明和来源采用，不按编号或“unit 主导权”裁决。

## 2. 本批三份完整结果与形成归属

| 结果 | 新形成者 | 完整非作者审者 | 采用状态与精确主体 |
|---|---|---|---|
| RADM：原根时钟与 attachment 分数矩 | occupation | activation | [308 LF 主文](../work/original-p-root-clock-and-attachment-density-moments.md)；[221 LF 完整审稿](../work/review-original-p-root-clock-and-attachment-density-moments.md)。明示范围 PASS；31 个编号式及未编号部分。 |
| RRC：物理核恢复与 fresh-field 联合预算 | activation | occupation | [331 LF 主文](../work/physical-kernel-restoration-and-fresh-field-budget.md)；[185 LF 完整审稿](../work/review-physical-kernel-restoration-and-fresh-field-budget.md)。明示范围 PASS；26 个编号式及未编号部分。 |
| DGT：分数密度矩与增长响应门 | root | frontier_review | [248 LF 主文](../work/fractional-attachment-density-moments-and-growing-response-gates.md)；[154 LF 完整审稿](../work/review-fractional-attachment-density-moments-and-growing-response-gates.md)。明示范围 PASS；20 个编号式及未编号部分。 |

每稿仅有上述一份新完整非作者独审，必改、可选、阻塞和审稿后作者修订均为零。root 对 RADM/RRC 的完整接收、root 对自己 DGT 的作者接受、各来源准备和同行摄取均增加零票。各作者已有的旧结果贡献照实保留；同一人的旧审稿不会自动移给新稿。

RADM 的冻前范围修正保留：不能把总损失界 \(\sum h^+\le Z_0\) 误用为逐时刻 \(L_k\le Z_0\)。最终稿独立保留 \(L_k\le\xi\)。RRC 冻前放弃了不付分量碰撞成本的多融合相加路线；这些失败不是后来“已证明的前提”。DGT 的两个冻前措辞澄清仅涉及 RAD12 引用标签和非零池单位向量，原始未提交稿照原字节保存。

DGT 在 RADM 审稿完成前曾有 root 私下初步组合；最终采用实际 RADM 完整审稿之后才冻结。RRC/SP/CFK/NPF 只属于 root 形成动机，**不属于 DGT 证明前提**。DGT 审者先完成独立 RADM source-only 阶段，08:15:36 才首次接触冻结候选，未参与冻前公式或证明形成。

## 3. RADM：真实命中粗投影之后才使用根时钟

全篇保留
\[
P_R=\pi_R(a,b)\pi_R(x,y)P^{a\triangle b,\varnothing},
\qquad
\pi_R(u,v)=\frac{w_R(u)w_R(v)G(u,v)}{V_R}.
\]
第二 pair 是独立目标先验，不是第二个 current 源。完整正计数支撑、正偶计数、singleton、标记重合、原 NS 停止、获准有限 cap 和普通 completion 都保留。

设 \(\xi\) 为原标记似然比，\(K_\cup=K_a\cup K_b\) 为完整根并集，\(W_{K_\cup,f}=\sum_{z\in K_\cup}f(z)\)。实际非负密度 \(j_F\) 保留每次真实 post-heavy hit 和恰好一个 allocation；\(F\) 在颜色及观察噪声之前可测，但可依赖完成后的原 currents。RADM 的核心分数估计是
\[
E_Pj_F^q
 \le 6^{q-1}E_P\!\left[Z_0\,\xi^{q-1}W_{K_\cup,f}^{q-1}\right]
 \le 6^{q-1}E_P\!\left[\xi^qW_{K_\cup,f}^{q-1}\right],
\quad 1<q\le2,
\]
其中要求 \(F_k^q\le f(z_k)^{q-1}\)。这不是把既有 \(L^2\) 范数做形式插值所得的无代价结论。[RADM，RAD12–21](../work/original-p-root-clock-and-attachment-density-moments.md)

证明先在受支持的有限列表上保留真实 hit，对完整第二流与已查询第一流作合法粗投影，再使用同一样本的 query-origin 时钟。每个顶点至多计六次查询源，从而得到 \(Q_{f,N}\le6W_{K_\cup,f}\)；最后才处理有限 horizon 的非负极限和同原概率 Hölder。未读第一流不能提前条件化，当前密度也不能塞入后来 padding 的未选择条件期望。

这支付了 Gaussian 加权的原时钟和相应分数密度成本。它没有支付无权完整空间时钟，也没有把 Gaussian 质量门改成空间半径门。RAD30 仍保留真实 conditional normalizer、命中因子与原历史下的费用；一般稀有历史的条件根加权矩仍未由无条件 OPRM 自动给出。

## 4. DGT：同一记录族上的范数与物理响应尾

令 \(w_R(z)=\exp(-|z|^2/(2R^2))\)，\(\lambda_R=\sum_z w_R(z)G(0,z)\)，\(V_R=\sum_{u,v}w_R(u)w_R(v)G(u,v)\)。这里只把字母简写为 \(\lambda,V\)，没有用不同宽度的 Gaussian 量替换它们。

固定 \(0<\eta<3/2\)。沿 GRC 已定义的**同一严格记录族** \(E_\eta\)，已有
\[
1<s<S_\eta:=\frac3{3-\eta},
\qquad
1\le r<P_\eta:=2+\frac{2\eta}{3-2\eta},
\]
范围内的原标记 \(s\) 矩与原双源根并集 \(r\) 矩。根矩输入来自[已审 OPRM](../work/original-p-two-source-gaussian-root-moments.md)，不会把 proper-Q 根律改名为原 P 根律。

固定 \(1<q<2\)、\(q'=q/(q-1)\)、\(\alpha=1-1/q\)，选取严格允许的 \(s,r_d,r_g\)，满足
\[
\frac qs+\frac{q-1}{r_d}\le1,\qquad r_g>q'.
\]
若 \(0\le F_k\le w_R(z_k)^\alpha\)，则 RADM 与同 P 广义 Hölder 给
\[
\|j_F\|_q\le C_{\rm den}\lambda_R^\alpha,
\quad
C_{\rm den}
=6^\alpha C_{\xi,s}^{1/s}C_{\cup,r_d}^{\alpha/r_d}.
\]
旧 \(F_k\le\sqrt{w_R(z_k)}\) 的分数也满足此包络。常数依赖事先固定的严格参数；这里没有端点统一性、无权 \(F=1\) 外推或 \(\lambda\) 无关的范数界。[DGT，DGT5–8](../work/fractional-attachment-density-moments-and-growing-response-gates.md)

令 \(E\) 为实际可能池（包括已观察孤立顶点），\(Z=W_E/\lambda\)，\(D\) 为原全图物理核下、分母为 \(\lambda VW_E\) 的真实混合响应，\(\mathcal J_R=E[j_FD]\)。原物理矩满足 \(0\le D\le ZY\)、\(E e^{Y/8}\le3\)。未选择 parity 域上的真实 padding 经条件 Jensen 才给
\[
EZ^{r_g}\le p^{-r_g}C_{\cup,r_g},\qquad p=\tanh^2\beta_c.
\]
没有逐样本 \(W_E\le p^{-1}W_{K_\cup}\) 结论。[已审 RGT](../work/conditional-root-moments-and-pool-response-gates.md)

取 \(\mathcal J_{R,L}=E[j_FD\,1_{\{Z\le L\}}]\)、\(\gamma=r_g/q'-1>0\)，DGT 完整证明低 \(Y\)/高 \(Y\) 两部分的尾，并先支付 \(E[j_FZY]<\infty\)，得到
\[
0\le\mathcal J_R-\mathcal J_{R,L}
 \le C\lambda_R^\alpha\log(eL)L^{-\gamma},\qquad L\ge1.
\]
零密度、零池和零矩常数逐一按原构造处理，不归一化零质量律；三个随机因子之间没有独立性假设。[DGT，DGT9–11 及完整审稿](../work/review-fractional-attachment-density-moments-and-growing-response-gates.md)

### 两组已逐项书面核合的固定参数

| 同一尺度族 | 固定参数 | 根矩的有限阶支付 | 实际响应尾 |
|---|---|---|---|
| \(E_{5/4}\) | \(s=5/3,\ r_d=r_g=6,\ q=3/2\)；Hölder 和 \(59/60<1\) | 固定奇数 \(n=27\)，二阶根尾指数 \(125/31>4\)，支付六阶矩 | \(C\lambda_R^{1/3}\log(eL)/L\) |
| \(E_1\) | \(s=149/100,\ r_d=r_g=39/10,\ q=27/20\)；Hölder 和 \(11573/11622<1\) | 固定奇数 \(n=61\)，\(59/31-19/10=1/310>0\) | \(C\lambda_R^{7/27}\log(eL)L^{-1/90}\) |

在第二行，\(q'=27/7\)、\(\gamma=1/90\)、三因子余指数 \(\tau=351\)。没有把严格小于四阶的结果写成第四阶矩。GRC 给 \(\underline d_{\log}(E_{5/4})\ge1/21\)、\(\underline d_{\log}(E_1)\ge1/6\)、\(\overline d_{\log}(E_1)\ge1/4\)。记录定义逐项给 \(E_{5/4}\subset E_1\)，未声称实际严格包含。

E1 上旧 ICT 指定接口只有 \(s<3/2\)，其 \(q'_{\rm ICT}=2s/(s-1)>6\)，无法接上当时已支付的 \(r_g<4\)。RADM 的不同密度机制使这一新参数组合成立；这只是明确接口之间的比较。若实际 \(\kappa_f\) 更小，[PRT](../work/original-p-moments-and-actual-attachment-response-tails.md) 的 \(C\sqrt{\kappa_f}\) 成本仍可能更有利，本批没有普遍支配旧结果的断言。

## 5. 增长门可付绝对尾，正响应与观察成本继续保留

不需要先知道 \(\lambda_R\) 的渐近增长律，设
\[
A_R=1+R+\lambda_R,\qquad
L_R=2A_R^{\alpha/\gamma+\varepsilon},\quad\varepsilon>0,
\]
则尾至多为固定常数乘 \((1+\log A_R)A_R^{-\varepsilon\gamma}\)，沿明确 \(E_\eta\) 趋零。上表两行的已付门指数分别为 \(1/3+\varepsilon\) 与 \(70/3+\varepsilon\)。第二个门很昂贵；它仍是有效且明确的绝对尾结论。[DGT，DGT16–17](../work/fractional-attachment-density-moments-and-growing-response-gates.md)

如果**另外证明**同族 \(a_R>0\)、\(a_R\le\mathcal J_R\)，并使 \(\lambda_R^\alpha\log(eL_R)L_R^{-\gamma}=o(a_R)\)，才得到最终 \(\mathcal J_{R,L_R}\ge a_R/2\)。绝对尾小不会产生这个正下界。

在同一原观察 channel、原可见字段和原实际有限测度上，DGT 还保留频率选择
\[
\theta_R^2\le
\min\!\left\{1,\,
 \frac{3e^{-1}a_R}{4H_q C_{\rm den}\lambda_R^\alpha L_R^2\alpha_0}
\right\},
\qquad H_q=(8q'/e)3^{1/q'},
\]
其中 \(0<\alpha_{{\rm ch},R}\le\alpha_0\) 是实际信道强度。在上述额外正响应前提下，真实响应至少为 \(e^{-1}\theta_R^2\alpha_{{\rm ch},R}a_R/4\)，实际观察能量满足
\[
\mathcal E_R
 \ge\frac{e^{-2}\theta_R^4\alpha_{{\rm ch},R}^{\,2}a_R^2}{16m_R}
 \ge\frac{e^{-2}\theta_R^4\alpha_{{\rm ch},R}^{\,2}a_R^2}{48},
\qquad m_R=E j_F\le3.
\]
正响应保证 \(m_R>0\)。零强度仅给零信号，零质量不形成归一化概率。增长的 \(L_R\) 和 \(\lambda_R^\alpha\) 可以迫使 \(\theta_R\) 收缩，因此本批没有非消失的宏观能量系数。[DGT，DGT18–20 及完整独审](../work/review-fractional-attachment-density-moments-and-growing-response-gates.md)

## 6. RRC：恢复原物理核时支付碰撞与密度可测性

RRC 使用同一原双 pair 概率、原整数 currents、原真实 padding 与原全图物理核。删除 queried edges 后的 \(H\) 保留全部顶点。原物理 raw 分量颜色、equal-color augmentation 和原第一自旋恢复均保留；不能用在 \(H\) 上新抽取的 Ising 对替代最终原响应。

对 residual 分量作根融合时，多个锚点可能落在同一分量。RRC 以
\[
C_h=\sum_{z,t}h_zh_t\,1_{\{z\leftrightarrow t\}}
\]
记录这种碰撞，得到带 \(\sqrt{C_h}\) 的合法范围界。直接把多个融合响应按不变系数相加的路线没有被采用。[RRC，RRC8–15](../work/physical-kernel-restoration-and-fresh-field-budget.md)

对于原 parity 可测的 \(0\le j\le B\)，令 \(g=jZ1_{\{Z\le L\}}\)，以及
\[
\mu=Eg,\qquad a=E(gf),\qquad d=E(gc),\qquad v=E(gY C_h).
\]
这里 \(f,c\) 是 RRC 明确定义的 fresh-field 锚点响应与碰撞量；不能替成分离边际期望。RRC 给
\[
\mathcal J_{R,L}\ge p^4\frac{a^2}{v},
\qquad
v\le 8d\log(3BL/d),
\]
因而在正分母分支得到显式下证书
\[
\mathcal L_{\exp}
=\frac{p^4a^2}{8d\log(3BL/d)}.
\]
这保存同一原历史、原池权重和真实密度。[RRC，RRC16–20](../work/physical-kernel-restoration-and-fresh-field-budget.md)

一般 pre-color 的完成后密度未必是 parity 可测。RRC 先取 \(\eta=j\wedge B\)、\(\bar\eta=E[\eta\mid\mathcal H_{\rm par}]\)，再显式支付
\[
\left|\mathcal J_{R,L}(\eta)-\mathcal J_{R,L}(\bar\eta)\right|
 \le L H_q\,\|\eta-\bar\eta\|_q.
\]
因此 DGT 的一般实际 \(j_F\) 不会仅凭一个范数上界自动成为 RRC 中无误差的 coarse density。这个 conditional projection 误差仍待控制。

### 已识别的下证书退化

令 \(\epsilon_R=\lambda_R^2/V_R\)。RRC 的 fresh-field Cauchy 关系给 \(f^2\le c\)、\(f\le\epsilon_R\)、\(a^2\le\mu d\)。据此
\[
\mathcal L_{\exp}
 \le\frac{p^4BL}{8\log(3/\epsilon_R^2)}
 \longrightarrow0
\]
在固定 \(B,L\) 的全实尺度成立。借 NPF 的原 fresh-pool deficit 预算还得
\[
\mathcal L_{\exp}
 \le\frac{p^3BL}{8\log3}\,\delta_R.
\]
两式上界的对象均是**这一个显示的下证书**，不是实际 \(\mathcal J_{R,L}\)、不是精确 \(a^2/v\)，也不是整个 native predictor 的能量。更精细的联合 \(v/d\)、额外恢复响应或其他正见证仍可能有效。[RRC，RRC21–26 及完整审稿](../work/review-physical-kernel-restoration-and-fresh-field-budget.md)

临界完整分量的 passage 先按 CFK/SP 的固定有限孔、完整整数源和正确外部真空条件化，再在固定 \(R\) 恢复全部 Gaussian 源与权重，最后变化 \(R\)。本批没有统一增长孔或整个无限配置的 total variation 断言。

## 7. 同行只读接收：边界分量对与 FK 质量

本批保存 peer3.3.9 第十五／十六批的完整摄取报告、形成账及冻结；root 完整阅读这些交付对象，但没有继承摄取者 25 件底层来源的阅读。有限 free 立方体的历史多项式证书只是那个有限图的结论，未运行其数学程序，也没有把它当作三维无限临界的正响应证明。

随后只读切点 e2b23524f92a8807ac1993f75d6ca8f174e81fa8 的 frontier 摄取选择 BCR 与 FM。root 又独立作七件完整 canonical UTF-8 GET，并亲自完整阅读 1337 LF，所有返回 blob 与五项身份匹配；这与只读摄取报告的层级分开记录。

**BCR，peer3.3.3。** [完整主文](https://github.com/TheorySwampland/ising-model/blob/e2b23524f92a8807ac1993f75d6ca8f174e81fa8/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/boundary-cluster-pairs-in-the-actual-root-response.md)及[完整审稿](https://github.com/TheorySwampland/ising-model/blob/e2b23524f92a8807ac1993f75d6ca8f174e81fa8/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/review-boundary-cluster-pairs-in-the-actual-root-response.md)把实际根响应分成根自质量、线性接触和不同同色外部分量对贡献。给定完整根内部计数和零边界后，外部才是两个独立真空 currents。外部颜色在给定无色分量配置后并不独立；指定不同分量的联合附着因子含同色指标，不能改成固定 \(1/4\)。

在 BCR 明确允许的 bounded selector 下，根自质量及线性项为 \(O(BR^{-1/6})\)，主要响应被定位到原加权边界分量对量 \(\Xi_R\)，且有 \(\mathcal J_R\ge p^2p_1^2\Xi_R\)，\(p_1=1-e^{-2\beta_c}\)。这个 selector 范围不会自动覆盖所有 DGT 完成后 \(j_F\)。BCR 尚未证明 \(\Xi_R\) 的正下界；小根自身项也不是实际总响应的上界。

**FM，peer3.3.2。** [完整主文](https://github.com/TheorySwampland/ising-model/blob/e2b23524f92a8807ac1993f75d6ca8f174e81fa8/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/physical-fk-source-mass-separation.md)及[完整审稿](https://github.com/TheorySwampland/ising-model/blob/e2b23524f92a8807ac1993f75d6ca8f174e81fa8/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/review-physical-fk-source-mass-separation.md)使用原 pair-marked 普通 FK 耦合，保留原 sourced current 和第二真空 current。只增广第一流得到的 FK 源簇质量 \(S\)，与双流完整正支撑根质量 \(A\) 满足定量 \(A/S\to0\)；未断言双 current 根被那个单流增广簇逐样本包含。

FM 的归一化是 \(\lambda_M=V_R/W_R\)，DGT/BCR 的归一化是 \(\lambda_B=\sum_z w_R(z)G(0,z)\)。完整 Gaussian 下二者有固定双边比较，但不是相等。FM 用 \(m_c(1/\lambda_M)\) 支付带质量偏置的逆半矩和分离；没有把 \(\lambda_M/m_c(1/\lambda_M)\) 无条件提升为正比例 \(\sqrt{V_R}\)，没有直接支付原 \(\kappa\)、无权 occupation、原空间逃逸或 deficit 的反向下界。

两项同行成果按原证明、原独审及当前真实接收范围采用，新增祖先票为零。后续研究正在检查它们能否分别支付实际正响应与密度成本；尚未交付的新稿不属于本批已审结果。

## 8. 完整接收与保存范围

root 已完整阅读 RADM 主文 308 LF、作者账 1309 LF、作者 freeze 209 LF，以及独审 221 LF、独审账 1831 LF、独审 freeze 473 LF；85 个不同对象的五项身份零失败，07:55:54 完成采用。作者后到的接收 787 LF 与 freeze 297 LF也已全文接收，原作者自己的阅读不转给 root。

root 已完整阅读 RRC 五件作者对象合计 970 LF，独审正文 185 LF、完整账 2483 LF、freeze 488 LF；64 个不同对象的接收守卫零失败。后到的作者接收正文 69 LF、账 615 LF、freeze 244 LF也全部读取。RADM/RRC 后置作者接收合并 150 个不同路径守卫零失败，既有历史不改写。

DGT 独审正文 154 LF、完整来源账 1632 LF、freeze 779 LF由 root 逐段无缺口完整阅读至 08:35:35；44 个命名对象的根守卫在 08:35:53 通过。root 作为唯一作者于 08:36:41 接受明示范围结论，作者接收 184 LF于 08:36:44 完整自读。独审者的 3989 LF 个人直接来源读域仍归独审者；root 自己的来源读域在 DGT 原作者账中。

source-only 准备和 peer339／BCR-FM 摄取各有完整主文、完整账和冻结，root 也亲自接收。身份核对、JSON 解析或 canonical 重新 GET 不等于语义全文阅读。只读报告层、局部读取、重叠回读、旧本人准确读域复用和新完整来源读取在账中分别标记。

冻结主文、审稿、完整账和历史均不做文字重写。重复的旧来源副本以精确 Git blob 和原读取路径映射到已存在 canonical 对象；原 frozen 文本里的本地路径及相对引用照实保留，不假装它们已被逐项改写。两个原嵌入 carrier 的 P57 raw 主文／完整审稿另保存精确 standalone 副本，不新增证明或票。新 root 报告和新入口引用可导航的真实对象。

## 9. 下一批真正要付的输入

1. **正响应。** 在实际原 \(j\,W_E/\lambda_B\) 权重下，支付边界不同分量对的同色／附着费用并证明有宏观质量。仅有非负性、固定图上的严格正数或增长门内的正质量都不够。
2. **密度与时钟成本。** 保留实际 post-heavy hit、conditional normalizer 与完成后分数；FK 辅助 coins 若参与分数必须先解决原 pre-color 可测性。无条件根矩不会自动支付稀有历史下条件矩，无权原时钟仍需新输入。
3. **观察信号。** 同一尺度族上支付正 \(\mathcal J_R\)、相对尾和不会耗尽所需信号的门／频率选择，并接入确切原 observer/native comparison。已有条件桥继续有效，缺的是实际 Ising 前提。
4. **原题闭合。** 固定纯幂、全部正实 mesh 的同一唯一场、全部 Schwartz 混合矩、同场非高斯性、OS/clustering、光滑核和完整 Möbius/SCT 合取仍待证明。正对数密度的记录族不能替代任意 deficit-collapse 族的交集，更不能替代所有尺度。

全部新数学采用书面解析论证；零数学程序、枚举、模拟、CAS 或形式证明检查器。root 仅执行自己的文本、JSON、路径、字节、hash 和 Git-tree 元数据工具；received helper 的代码体不读取、不执行、不 import。Python 仅经 uv，GitHub 读写仅经 connector，无 Git CLI。没有修改其他 unit 或共享文件，也没有发送外部人员消息。

**当前结论：RADM、RRC、DGT 的各自明示结果已通过完整独立审查并接收；原始问题仍 OPEN。** 实际提交、并发保留及每件 canonical 核回随后在发表回执中记录，不由本文预记。
