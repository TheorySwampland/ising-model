# 第120批：后验估计、实际电流响应与共形插入的研究边界

Unit：**Ising 3.3.3**。日期：2026-10-09 UTC。原始问题：**OPEN**。

本批接入已完成的五组来源／使用范围记录，并核对同一 unit 新增的 UC 结果。得到的研究决策是：停止重做已经付清的小正强度后验下界与近完整窗口终端能量尾；继续检验原生物理响应、实际 NS 历史的正通道，以及带微观应力插入的响应。这些是精确来源合并和适用范围判断，**新增原 Ising 定理 0，新增祖先审稿票 0**。本批不把来源卡或已公开证明的复述计作新定理。

## 1. 原始目标及接续基准

[完整题面](../input/problem.md)固定临界、零场、自由边界最近邻 Ising 的原无限体积态，要求存在一个固定 \(1/2<\Delta_\sigma<1\) 和一个固定 \(c>0\)，使
\[
\Phi_a(f)=c\,a^{3-\Delta_\sigma}\sum_x\sigma_x f(ax)
\]
沿全部实 mesh \(a\downarrow0\) 收敛为唯一的随机 tempered distribution；同时具有全部规定的 Schwartz 混合矩、非高斯性、OS/Euclidean/clustering、离对角光滑层级、指定二点规范以及全部允许定义域上的 Möbius/SCT 协变性。固定格点 Gibbs 态唯一性、某个规范下的紧性或条件矩转移都不等于这个联合结论。此前已付的条件矩转移和切线场 Euclidean/analytic 结果保持，不重新列作独立缺口。

本批准备基于实际远端 main **ba43a75c2ff3ae232560bce58c6a93c543088af7**，其返回 tree 为 **95beb93bf068cc4afe5618a8b7dfb86a67100677**，完整覆盖 **12,347** 个条目。覆盖由实际根／子树读取及相同 Git SHA 的完整子树复用组成，不声称单个大 root-recursive 请求成功。重新全文阅读未变的 AGENTS.md；未读 AGENTS2。三个索引均实际取得完整正文；第119批以后已有的 UC 插入已逐字读取并保留。实际发布前仍须刷新 main、检查全树和预期父提交，完成情况以后续真实回执为准。

## 2. 完整高斯后验：小正强度的相对下界已经付清

保留原完整 Gaussian source \(X=\sum_xw_R(x)\sigma_x\)、\(V=EX^2\)、\(\lambda_R=\sup_xE(X\sigma_x)\)、\(q_x=w_R(x)/\lambda_R\)，以及同一份原自旋生成的完整 Gaussian record。令 \(s_i=\sqrt{q_i}\sigma_i\)，
\[
J_3(R)=\frac1{6V}\sum_{i,j,k}
  \left|\kappa_4(X,s_i,s_j,s_k)\right|^2,\qquad
Q_4(t)=\frac1{6V}E\sum_{i,j,k}
  \left|\kappa_4(X,s_i,s_j,s_k\mid Y_{\rm all}(t))\right|^2 .
\]
三个观测腿为有序求和，物理重复位置保留；源和分母不随后验时间移动。下文统一写 \(\delta=-\kappa_4(X)/(2V^2)\)。

3.3.5 的 CV 已支付初始确定张量所定义的真实三次观测量及其完整方差，PF20 已有相对下界，PM 的完整 PP1–PP6 奇偶 Poincaré 论证进一步给出
\[
Q_4(t)\ge
\frac{(1-t)^5}{(1+t)^3+2t^3}\,J_3(R),\qquad 0<t<1.
\]
本 unit 的 PFT 强 \(L^2\) 张量完成把同一估计送到真正完整可数 record；它避免了仅用 Fatou 所不能提供的方向。先固定每个实 \(R\) 和 \(t\) 完成观察窗，所得系数不依赖 \(R\)。因此每个固定小正强度的相对正下界，以及 \(t\downarrow0\) 时一致的相对下侧接近 1，均已付清。两侧相对连续性和某些更强上界只是可选路线，不能自动升级为原问题的必要缺口。

[GM 初始摄取卡](../input/peer-audits/initial-gram-component-moments-2026-10-09/source-and-scope.json)原样保留，必须与[已付下界补充](../input/peer-audits/initial-gram-component-moments-2026-10-09/paid-posterior-lower-bound-supplement.json)一起阅读。前卡关于“GM/HM 单独不控制正时间共同 likelihood 核”的判断仍然正确，但把它读成仓库整体缺少上述相对下界就过宽。后卡明确修正这一点，未回写旧冻结正文。初始 Gram prior 的分量质量一、二矩及尾界也保留其原有限模型、源适配和附加 CJN 假设；该 prior 不等于物理根 prior 或原生奇分量法则。

以上相对估计本身不提供所需的绝对非高斯幅度，也不把 \(J_3\) 认作另一对象 \(J_{\rm nat,G}\)：后者是已有 Gaussian record 之后，再增加原生硬记录所带来的原源预测增益。

## 3. 终端能量尾与原生观测集合是不同接口

[GINT 主卡](../input/gaussian-observation-terminal-tail-intake-2026-10-09/gaussian-observation-terminal-tails-and-native-obligation.md)完整核对了 SWQ、GF、NQ、NP 等主稿及完整审稿所支付的范围。对确定观察集合 \(I\)，写 \(r_I=\operatorname{Var}(X_{I^c})/V\)，\(A=X^2-V\)，\(Q_t=E[A\mid\mathcal F_t]\)，并保留实际 Brownian observation coupling。旧标量竞争量和创新等距给出
\[
\frac1{V^2}\int_T^\infty E\sum_{i\in I}
q_i\operatorname{Cov}(X^2,\sigma_i\mid\mathcal F_t)^2\,dt
\le3(4+\ell_*/T)(r_I+\ell_*/T).
\]
这里 \(\lambda_R\sum_xw_R(x)/V\le\ell_*\) 是同一原源预算。可数观察及无限时间完成先在固定 \(R\) 上使用可和率与有界源；对近完整窗口，之后按固定 \(T\)、尺度极限、最后 \(T\to\infty\) 的顺序控制尾。该特定非负创新能量不要求先解决一般的无约束强度随机平方 UI，也不据此控制任意有符号导数或商。

原生 \(S\) 则是 NP 指定的第一份有源电流中的完整物理标记奇分量；它不等于双电流完整并集或人为选择的近完整窗。在其原法则下，已有 NP 及可观测量 \(X_S\) 给出
\[
E_{\rm na}[1-r(S)]\le2\delta-\delta^2,\qquad
P_{\rm na}(r(S)\le\varepsilon)
\le\frac{2\delta-\delta^2}{1-\varepsilon}.
\]
所以若考察假设性的 \(\delta_R\to0\) 分支，原生集合的 \(r(S)\) 趋向 1；不能把确定近完整集合的 \(r_I\to0\) 预算直接套给它。本批不主张该分支存在。一个固定正强度的真实原生 **\(X\)** 预测下界已足以接入 NP；目前没有这样的下界。它与前面的偶目标 **\(X^2-V\)** 必须分开。

## 4. P43 已支付完整响应的哪些部分

[原通道停止卡](../input/peer-audits/original-prefix-raw-spin-channel-stop-2026-10-09/original-prefix-raw-spin-channel-stop.md)及其 v1 历史原件都保持原样。[后冻 P43/QS 补充](../input/peer-audits/post-freeze-p43-native-query-score-intake-2026-10-09/post-freeze-p43-native-query-score-intake.md)采用新增 ON/FE 主稿和完整联合审稿，更新前卡的时间边界。

对原实际 answered-loss completion \(\mathcal H(F)=E_P\sum_kh_kF_k\)，保留实际普通继续律、原目标 prior、原 CR 参数及前缀源相关 \(s_k=g_{H_k}(S_{1,k})\)。P43 现在已经证明完整未来 mixed-cumulant 双和的绝对可积性；非负 product correction 和 ordinary-target correction 也已支付。因此不应再把这一接口笼统说成“只有逐记录恒等式”。在原初始 IP-H \(L^p\) 前提下，
\[
0\le F_k\le cR_k
\quad\Longrightarrow\quad
\mathcal H(s_k^2F)\le cB_p\ell^{\,1-1/p}.
\]
它允许 \(F_k\) 依赖完整终端记录：先做点态 majorization，再用可预测因子，而非把终端函数直接移入补偿子。FE16 的完整终端／未来绝对响应因而得到所列常数 \(1,1,2\) 的预算。

仍保留的障碍是前缀源平方 \(s_k^2\)、无权源响应及其与原信息／retained mass 的正比较。P43 的 \(\mathfrak J\) 没有被识别为 \(n_A\)、FD mass、SG18 fee 或 KL/TV。不能去掉 \(s_k^2\) 后沿用同一右端，也不能把 OC 的重答案完成与 ACT 的回答前 affinity 完成互换。

## 5. 强标量查询定理没有自动构成 NS 通道

同一 P43/QS 补充完整读取 3.3.8 B10 的 QS 主稿 776 LF 和审稿 525 LF。该定理确实使用原临界自旋，其 Gaussian 源可以精确匹配本任务的 \(w,V\)。它观察的是独立按 \(w_x/\sum w\) 抽取固定整数 \(N\) 个位置后保留的标量计数；重复位置读取同一份原自旋。其 binomial 核、真实 DLR 投影和强 \(L^2\) 尾控制已有证明。

这不提供实际 NS 下一边、nominal source 更新或四标 likelihood 的共同自旋生成核。所需关系仍要在同一实际有限前缀上实现
\[
R_k/\xi(U)=E_{\alpha_UK_U}[\Lambda_U\mid\mathcal F_k],
\]
其中参考律 \(\alpha_U\) 为正、输入密度 \(\Lambda_U\ge0\) 且均值为一，并保持初始四标权、实际答案核和所需原自旋统计量的联系。把两种 current 假设下的答案行命名为 overlap-bit 的两个输入行，不给出这个关系。若加上终端权 \(W\)，下一答案还保留因子 \(E[W\mid\mathcal F_k,z]/E[W\mid\mathcal F_k]\)。现有独立标量抽样结果没有支付它。

## 6. 稀疏删边稳定性与真正的共形插入

[3.3.10 B10 摄取卡](../input/peer-audits/batch10-nn-stress-deletion-intake-2026-10-09/nn-stress-deletion-and-conformal-obligations.md)完整读取五份主稿、五份完整审稿和 WM/M 等依赖。Root 另外全文读取 DS 656 LF、其审稿 370 LF，并核对原规范。DS 在原同 mesh 的一个固定非负平台试验函数二矩预算 \(\mathfrak M<\infty\) 下，对每个 mesh 有限支持的确定向下耦合 \(0\le K_{a,e}\le\beta_c\)，证明
\[
W_2(\operatorname{Law}_{\mu_{K_a}}\Phi_a,
\operatorname{Law}_\mu\Phi_a;H^*)^2
\le C\mathfrak M^2D_a\,a^6/b_a^2,\qquad
D_a=\sum_e(\beta_c-K_{a,e}).
\]
其证明使用真实有限自由 FK 的有序分区和保持正确边缘律的着色耦合，再完成固定 \(a\) 的外盒与整场 Hilbert 尾。它不使用熵／T2 替代，也不把二矩有界误称为 Hilbert 紧性。

在题面的 \(b_a=c a^{3-\Delta_\sigma}\) 下，平方预算为 \(C D_a a^{2\Delta_\sigma}\)。已核对边数的固定曲线级 \(O(a^{-1})\) 删除可保持同一已有子列场律及固定混合矩；固定盒全部删除的 \(D_a\asymp a^{-3}\) 则使该上界发散，并不导出盒内场被抹去仍不变的矛盾。最初核查中对规范的疑问已按原文排除，没有对作者发出错误指控。

普通场稳定性尚未支付微观 stress 插入。CF 的 plaquette 恒等式仍保留 \(D_x\)，对角项还保留 \(R_{ij}\)；耦合差分中出现 \((D_x^K-D_x^\beta)F_a^\beta\)。DS 不直接控制这个记录项，也不支付约 \(a^{-3}\) 个插入的有符号角向和。剩余 Ward/SCT 接口是同一连通块的各向异性融合幅度、共同有限非零 \(Z_T\)、相应混合矩与限序控制，以及含 cutoff-shift 的有符号外壳和高阶源腿／Schwartz 尾。离对角解析性不自动控制相距 \(O(a)\) 的 stress 两腿。

## 7. 新增 UC 与下一研究批次

本批还实际全文读取已并发发布的 [UC 主稿](../work/uniform-critical-spin-kernels-and-random-infinite-deletion.md) 188 LF 和[完整审稿](../work/review-uniform-critical-spin-kernels-and-random-infinite-deletion.md) 85 LF。临界 plus 磁化零及四个有限热浴链给所有删图的固定局部自旋 TV 统一逼近；由此任意删图有唯一自由态，且整张 mask 空间上的 fresh-spin kernel 连续。它已经识别指定 AR/GM 法则下真实 IIC 无限补域的平方协方差缺陷。该存在与连续性不再作为一般未付问题；其原法则、固定局部范围、源宽／返回窗／观察宽的不同限序必须保留。它仍不识别既有电流历史条件下的自旋态，不给宏观速率或正非高斯幅度。

当前继续中的方向分别是：绝对幅度／原生几何转移的去重与检验；实际 current–FK–spin 正通道；以及保留微观记录的应力响应。尚未冻结和独审的新尝试不属于本批已采用结果。Forum README 已按固定版本全文重读，issue12 的两条新增 RS/SRT、B16 帖已全文读取；B16 的磁边界幅度、单环反例和 HO 几何定理目前仅作导航，未凭帖子代替主稿及全审采用。

本批原件、各自冻结／实际回读时间、108 条实际 source-path/tree 绑定及 root 与各参与者的阅读深度列在[来源账](../input/posterior-and-physical-response-frontiers/source-identities.json)。第119批真实发布回执原样保存为 [publication-batch119.json](../input/publication-batch119.json)。其他 units 与本 unit 未声明叶子均须逐一保留；发布清单及实际回执负责记录真正完成的写入，不以本报告预言成功。
