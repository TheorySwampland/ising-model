# MP v1 完整非作者审查

审查人：new_unit_intake。作者：root、foundation_audit。日期：2026-10-08 UTC。审查人未参与 MP 的分离宏盒 probe、全源缺陷误差或 MP5/MP20 推导；首次实质读取对象是作者冻结稿。本次文献检索没有预供此稿推导。其他既往稿件的作者或审查身份不追溯为 MP 的作者身份，也不多算 MP 审稿票。

**Verdict: PASS。** MP1–MP20 的有限不等式及在实际最近邻三维临界原 Gaussian 源、同一 IM-H 尺度族上的结论成立。没有要求数学修订；原冻结主稿、来源表、freeze 及其他 unit 文件均保持不变。采用时必须连同本审稿的后冻结来源比较：peer 3.3.6 的 WS/WA 与既有 QB 已给
\[
 \operatorname{Var}(m_{I_R})\ge(A_{\rm ad}-\delta_R)_+
 \ge(c/D_R-\delta_R)_+ .
\]
在 \(\delta_R=o(D_R^{-1})\) 时这比 MP20 的 \(D_R^{-2}\) 尺度更强；MP20 另在 \(\delta_R\) 小于固定阈值而 \(\delta_RD_R\) 可能很大时保留有效下界。不能把 MP 写成唯一或统一最强的已知 even-mode 下界。两条估计都没有证明所需的 even-mode 上界、原平均容量或正极限 Binder 幅度。

## 1. 精确对象与审查范围

主稿 macroscopic-even-allocation-probe.md：15082 bytes、213 LF、0 CR；SHA256 **53b8e113dea0912fc477dbdad1bd272395612b434fbd7f92a9e23f7093155af9**；Git blob **2c1177ec0931441bb0ab7d53ddb1523e8f074505**。作者 freeze 时间 2026-10-08T21:32:15.125050+00:00。完整主稿已读；本次逐式重构包括有限零场 ferromagnet、零权/断连情形、重复物理 labels、两宏盒、Gaussian 尾、同一实尺度族及固定尺度限序。

后冻结 peer 来源固定在 ef6a2f7b264e1d87250f3a842d6bcb09d12ab6f2，tree c5a9d28cc85d2e5e73d93ee92d566a27a13fc8a5，parent dcf15c53ab9b5da2c509c1e71ac56d37c896b5ef。postfreeze-intake.md 的 SHA256 是 **5bf40998935b00cd6d1f13a01555d5db93d082b5c8eb8a3fef45002e3bb9fe0d**；该 intake 是作者侧去重，不是本稿独审票。

本次完整读了 IM、IB、CC、FI、WS、WA 六个来源主稿；QB 读 1–80、275–541，包括 m 的定义、两点系数、partial-observation 及完整相关 critical passage。另读 QB review 1–45、WS review 1–32、WA review 1–26 的 verdict/scope；没有把这些历史审稿计为本稿新增审稿。作者侧 postfreeze memo 全文 99 LF 已读，并从 WS/WA/QB 正文独立核对其 PFI1–5。GA、DL、CCC 及未列的历史 review 仅验身份，不冒充本次全文阅读或独审。逐文件范围见 read-scope.json。

22 个不同内容对象的本地 bytes、LF/CR、SHA256、Git blob 与作者冻结表或传入 pins 相符：原包 12 个、postfreeze sources 8 个、postfreeze memo/manifest 2 个。完整证据见 source-identity-evidence.json。没有本次重新请求远端；immutable commit 归属采用来源表，本地 exact-byte 核验与远端重新读取明确区分。没有数值实验、模拟、checker replay 或数学扫描；22 个身份核验不记为数学测试。

## 2. 有限 statement 的独立重构

取 \(Z=(X^2+Y^2)/(2V)\)，\(m=E[Z\mid q]\)。独立 replica 给 \(EZ=1\)，所以 \(Em=1\)，且 \(m_K=E[m\mid q_K]\)。条件期望的 \(L^2\) 投影立即给
\[
 \operatorname{Var}m\ge\operatorname{Var}m_K.
\]
所有场在有限图有界。正 source 支持上的 \(F_i\ge w_i>0\)，因此 MP3 的除法合法；零 source 项按稿件约定删去。\(Eq_i=0\)、\(Eq_iq_j=G_{ij}^2\)，且所有 \(G_{ij}\ge0\)。所以
\(B_A\ge\sum_{i\in A,w_i>0}(w_i/F_i)^2>0\)，\(B_B>0\)。即使不同正权支持落在断连分量中，\(M_{AB}=0\) 与零 signal 也无矛盾；MP4 的最大集合并不为空。

对任意 \(i,j\)，conditional expectation 与 replica independence 给
\[
 E[mq_iq_j]
 =\frac{G_{ij}}V E[X^2\sigma_i\sigma_j],
\quad
 \operatorname{Cov}(m,q_iq_j)
 =\frac{G_{ij}}V\left(E[X^2\sigma_i\sigma_j]-VG_{ij}\right).
\]
第四 cumulant 展开恰为
\[
 E[X^2\sigma_i\sigma_j]-VG_{ij}
 =2F_iF_j+\kappa_4(X,X,\sigma_i,\sigma_j).
\]
这核对 MP6 的系数 **2** 和 source normalizer **V**。当 \(i=j\)，\(\sigma_i^2=q_i^2=1\)，左侧 covariance 为零，且 cumulant 恰为 \(-2F_i^2\)，故没有漏掉 diagonal correction。

重复标签版 Lebowitz 四点上界与 \(w\ge0\) 给
\[
 Q_{ij}=-\kappa_4(X,X,\sigma_i,\sigma_j)\ge0,\qquad
 \sum_{i,j}w_iw_jQ_{ij}=-\kappa_4(X)=2\delta V^2.
\]
这是所有有序 source indices 的和；没有改成 distinct marks，没有以一个 endpoint sector 的 defect 替代完整缺陷。对 \(H=O_AO_B\) 加权求和得
\[
 \operatorname{Cov}(m,H)
 =2p_{AB}-V^{-1}\!\sum_{A\times B}
 w_iw_j\frac{G_{ij}}{F_iF_j}Q_{ij}
 \ge2p_{AB}-2\delta VM_{AB}.
\]
GKS 还独立给每项 \(\operatorname{Cov}(X^2,\sigma_i\sigma_j)\ge0\)，因此整体 covariance 非负，可取右侧正部。非负 \(Q_{ij}\) 允许把子和费用用完整 source 的 MP7 控制；若丢掉这项符号，这一步便不能成立。

四矩控制也与 law 一致。记 \(C_{ijkl}=\langle\sigma_i\sigma_j\sigma_k\sigma_l\rangle\)。零场 ferro 给
\[
 0\le C_{ijkl}\le
 G_{ij}G_{kl}+G_{ik}G_{jl}+G_{il}G_{jk}.
\]
平方后用 \((a+b+c)^2\le3(a^2+b^2+c^2)\)，再乘非负 \(u_iu_ju_ku_l\) 对所有重复允许的四元组求和，每一种 pairing 都给同一个 \(B^2\)。于是 \(EO^4\le9B^2\)。即使 A、B 相交，
\[
 E H^2\le\sqrt{EO_A^4EO_B^4}\le9B_AB_B
\]
仍由普通 Cauchy–Schwarz 成立。

H 对 \(q_K\) 可测，所以 \(\operatorname{Cov}(m_K,H)=\operatorname{Cov}(m,H)\)。再次 Cauchy–Schwarz 给
\[
 \operatorname{Var}(m_K)\,9B_AB_B
 \ge \operatorname{Var}(m_K)\operatorname{Var}H
 \ge \operatorname{Cov}(m,H)^2
 \ge (2p_{AB}-2\delta VM_{AB})_+^2 .
\]
这完整证明 MP5，包括 \(\operatorname{Var}H=0\) 或正部为零的情形；没有除以零的 covariance 或 probe variance。

## 3. 实际宏盒、尺度和 bubble 的独立检查

MP11–MP14 中 G、F、V 均为原完整 lattice/free critical state 的量。实际 Gaussian 行界来自 IM4；原 lower envelope 来自 IM13，不用于删域；infrared 是 IB3 的既有原格点输入。MP12 精确采用 IM-H。审查没有证明 H/SQ 尺度存在，也没有把任何另一个源尺度、强度或尺度列表插入该 family。

两盒 A、B 的每条边长为 \(R/4\)。对充分大**实** R，各坐标允许整数的数量与 R 成固定比例，因此两个体积均与 \(R^3\) 可比，不需 R 为整数。A 到 B 的第一坐标距离在 \(3R/4\) 与 \(5R/4\) 之间，另两坐标差至多 \(R/4\)，故 sup-distance 恰落在 MP15 给的范围；盒内 sup-diameter 至多 \(R/4\)。两盒事实上都在 Euclidean ball \(I_R\) 内，因为其最远坐标组合的范数至多 \(\sqrt{27}\,R/8<R\)。

在两盒上 \(w_i\ge e^{-27/128}\)，从而 \(F_i\ge c\lambda_R\)。盒间 \(|i-j|_1\le7R/4\)，故 IM13 给 \(G_{ij}\ge c\lambda_R/R^3\)。将 \(cR^6\) 个正项求和，再用 \(V_R\le C\lambda_RR^3\)，确得 \(p_{AB}\ge c_0>0\)。这是原 ordered pair law 的真实质量，并未独立重采样两个端点。

盒间距离若不超过 R，MP12 内分支的 \((1+|z|)^{-3/2}\) 与 \(R^{-3/2}\) 相乘给 \(G(z)\le C\lambda_R/R^3\)；超过 R 时外分支直接给同界。故
\[
 M_{AB}\le C/(\lambda_RR^3),\quad V_RM_{AB}\le C_0 .
\]
MP16 和 MP17 的常数都与 R、\(\delta_R\) 无关，仅依固定 model/envelope constants。

设 \(a=\lambda_R/R^{3/2}\)。MP12 在 \(z=0\) 给 \(a\ge A_0^{-1}\)，infrared 与完整 Gaussian 求和给 \(\lambda_R\le CR^2\)。盒内 pair 使用的位移至多 \(R/4\)，因而只需同一 IM-H 的内分支，不依赖 IB 的某个单独 \(4R\) extension。壳层点数为 \(O(r^2)\)，而
\[
 G(z)^2\le C\min\{r^{-2},a^2r^{-3}\}\quad(r\ge1).
\]
将 \(|A|\le CR^3\) 和 \(F_iF_j\ge c\lambda_R^2\) 提出，得到
\[
 B_A\le\frac C{a^2}
 \left[1+\sum_{r\le R/4}\min\{1,a^2/r\}\right].
\]
diagonal 的 \(a^{-2}\) 由 \(a\ge c\) 支付。按 \(r\) 与 \(a^2\) 的相对大小分开：短段总和 \(O(a^2)\)，长段经除法后只剩 harmonic sum；若分点在半径之外，整个和已为 \(O(a^2)\)。所以
\[
 B_A,B_B\le C[1+\log_+(R/a^2)]=CD_R.
\]
这是 IB17 的已知 smaller-envelope 求和机制，在当前 probe 系数上的应用。不能宣称新 bubble theorem，不能从 \(a\le C\sqrt R\) 得 D 有界。代回 MP5 即为 MP20，右侧常数合并合法。

特别地，如果该同一 family 上另有 \(\delta_R\to0\)，最终正部的 numerator 为固定正数，因此得到 \(c/D_R^2\)。这一步没有证明该 sequence 存在，也没有推出右侧有正极限。

## 4. 固定 R、完整 Gaussian 与完整 allocation

在每个固定实 R，\(W_R=\sum_iw_R(i)<\infty\)，故 \(|X_R|,|Y_R|\le W_R\)。X 的二、四次方、所有有限 probe 及系数均有界；source 四重和可由 \(W_R^4\) 支配，所有截断尾趋零。GKS/Lebowitz 先在 finite free boxes 成立，固定有限 spins 的自由态极限保留它们。

一个严格且不需要 current completion 的构造顺序是：

1. 固定 R 和有限 observation K，先用有限 source cutoff，取外层 free boxes 极限，得到实际二 replica 对任意 bounded \(q_K\)-cylinder 的矩恒等式。
2. 保持同一实际 spin law，以 source summability 恢复完整 Gaussian。因为 \(V\ge\sum_iw_i^2>0\)，所有归一化和有限点的 \(F_i\) 分母都稳定。
3. 在这个实际 law 上直接定义 \(m=E[Z\mid\sigma(q_i:i\in\mathbb Z^3)]\)、\(m_K=E[Z\mid q_K]\)。由 tower property 得投影关系；MP6–10 可以直接对有限 H 测试，没有把完整 conditional distribution 与 volume limit 交换。
4. MP7 的总 cumulant 在相同固定 R 下由绝对收敛及非负项恢复为 \(2\delta_RV_R^2\)，然后在已固定的同一 IM-H family 上令 R 增大。

稿件的直接实际-law 定义和其替代有限盒解释都符合这个顺序。R-dependent 有界常数足以支付固定尺度 passage；没有声称 uniform-in-R conditional density boundedness。这个 proof 不需要 full-allocation 条件下 \(h=fg\) 的额外因子化，也不需要组件几乎处处有限。后冻结 PFI 比较会使用 QB 已审查的 partial defect 输入；不要反过来把这条额外依赖安在 MP5 的证明上。

MP 对 CC22 的 current 解读只按该来源的已声明范围采用：有限图是确切 full sourced-plus-vacuum union connectivity；实际态首先是其固定观察点的 finite-free-box probability limits 与 coloring outputs。CC 明确不从 local weak convergence 自动推出任意无限 realization 的全局 component coloring 可交换极限。若采用更强完整 current 构造，须引用相应已支付的 completion；MP 的 variance 下界并不依赖这一步。它不是 single-positive marked component T 的占据下界，也不是不同碰撞问题的 scalar \(A-\delta\)。

## 5. 后冻结来源的独立比较

WS、WA 来自 peer 3.3.6 固定 batch08；各 unit 地位相同，比较只按模型、源、观察、假设与证明。WS 主稿 SHA256 **0fbd8b4b89148c296f70a4780185a1bfe14edff27be1926a6e76e501030b7939**，blob **fe3991afd1fad7ddba8c4eff7e912d1d83a79382**；WA 主稿 SHA256 **d27a602da016070fe8414283a95c9c40f8457511d0161a824dff1a059927cd9e**，blob **d612b8f7706d4a0365ea88ad3d1fe751c9f8795e**。以下直接推论归于这些已发表机制和 QB，不另命名为本轮新研究定理。

令 \(c_{ij}=G_{ij}^2\)、\(s_i=F_i^2/V\)，选择 \(u\) 使 \(M=D_ucD_u\preceq I\)，设
\[
 A=\sum_{i\in I}u_i^2s_i^2,\qquad
 L=\sum_{i\in I}u_i^2s_iq_i .
\]
对 **hard observation** \(q_I\)，\(d_I=E[XY/V\mid q_I]\) 满足
\[
 E(d_IL)=A,\quad EL^2=v^\mathsf TMv\le A,\qquad v_i=u_is_i.
\]
若 A>0，Cauchy–Schwarz 给 \(Ed_I^2\ge A\)；A=0 时结论平凡。QB29 的既有 partial defect identity 给
\[
 0\le\delta_I=Ed_I^2-\operatorname{Var}m_I\le\delta.
\]
所以确有 \(\operatorname{Var}m_I\ge(A-\delta)_+\)。没有通过把 finite-strength noisy posterior 直接改成 hard posterior 来推这个式子。

WS8–10 的 source-adapted \(u_i^2=s_i/(cs)_i\) 满足约束，且 \(A_{\rm ad}\ge A_{\rm unif}\)；WS7 的实际 Gaussian 比较给
\[
 A_{\rm ad}\ge c\,\lambda_R^2/[R^3\mathcal B(2R)].
\]
在 MP 同一 IM-H family 上，sup-distance \(\le R\) 的 G² 和由原 IR/H 较小包络控制；剩余 Euclidean radius \(\le2R\)、sup-distance \(>R\) 的 \(O(R^3)\) 点用 H 外分支贡献 \(O(\lambda_R^2/R^3)\)。因此
\[
 \mathcal B(2R)\le C(\lambda_R^2/R^3)D_R,\qquad
 \operatorname{Var}m_{I_R}\ge(c/D_R-\delta_R)_+.
\]
这支付 postfreeze memo 的 PFI1–4。MP 两盒包含于 \(I_R\)，conditional variance 的单调性允许同时保留
\[
 \operatorname{Var}m_{I_R}\ge
 \max\left\{(A_{\rm ad}-\delta_R)_+,\,
            \frac{(c-C\delta_R)_+^2}{CD_R^2}\right\}.
\]
所以 PFI5 也通过。两分支各自用原同一 source。其组合仅是已有结论的采用账目，不作为新 theorem 单独计数。

当 \(\delta_R=o(D_R^{-1})\) 时第一项是 \(D_R^{-1}\) 级；若 \(D_R\to\infty\)、\(\delta_R\to0\) 但 \(\delta_RD_R\) 较大，第一项可能为零，而 MP20 仍是 \(D_R^{-2}\) 级。后二者只是允许参数区间的比较，没有证明原模型实际上实现其中任何一个。没有以发表时间或 unit 编号判定优先或正确性。

本次没有重新完整审查 postfreeze GA/DL 的 stochastic/filtering 或 directional 全链；其 author-side memo 对那些部分的概述保持来源说明，不升级成这里的新独审结论。已经直接读到的 WA0 和 WS11 均明确把统一 noisy even upper bound 及 spatial ratio 正下界留作未证输入。hard lower bound 既不能证明 noisy upper bound，也不能否定它。

## 6. 归属与最终采用边界

| 项目 | 本审查接受的归属与状态 |
|---|---|
| m 的物理定义、点态 even covariance / two-bit coefficient | QB26–32、CC22 既有结果；本次独立重构所需代数，未重命名 |
| 整体 current-color normalization / coupling | CC 及其外部 HJK 来源；没有在 MP 重申新 coupling |
| full Gaussian 行界、原格点 exponential lower envelope、H/SQ 存在性 | IM4、IM13；scale existence 是继承输入，不是 MP 证明 |
| 取 IR 与 H/SQ 较小值后的 bubble 求和 | IB17 既有机制；MP19 是当前 probe 应用 |
| source-adapted normalization、odd projection、actual bubble ratio | WA/WS 既有；与 QB29 的 hard-even 下界在上述范围直接采用 |
| finite weighted quadratic probe MP5 与 separated-box MP20 | 本次完整独立重构通过；只作 bounded-source comparison，不作全仓库或文献 priority 声明 |
| \(\operatorname{Var}m\le1-\delta\) | 已有 ceiling，亦由 \(Var(Z)=1-\delta\) 与 conditional Jensen 直接验证；与 MP lower compatible |
| \(\operatorname{Var}m\le K\delta\)、WA0、positive-current capacity、retained fee | 没有证明；下界不能冒充这些上界 |
| 正非高斯极限幅度、纯幂规范、唯一全尺度极限、完整共形协变 | 本稿及本审查均未解决 |

如果额外证明同一实际 law 中 \(\operatorname{Var}m\le K\delta\)，MP20 至多先给 inverse-square-bubble 类型约束；没有 D 的有界性，不能直接宣称正常数幅度。既有 source/field 模型的一般反例也不能当作此固定 critical cubic 模型的反例。

本次结果是 **1 份完整非作者 MP 审查，0 数学必改项，0 数值程序/数学测试，0 checker replay，22 对象身份核验**。候选 213 LF、六来源主稿全文、QB 347 个选定 LF、postfreeze memo 99 LF 与三份既有 review 的 103 个选定 LF，合计本清单语义读取 2416 个不同 LF。身份核验、作者侧重复推导与历史 reviews 不增加独立审稿票。原作者冻结对象全数保持不变。

