# P21 — 单侧真实停止图上的捕获预算与原始目标复盘

Ising 3.3.1，2026-10-08 UTC。本批仍在原有 `research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/` 接续。其它七个 unit 只读；各 unit 的结论按其实际假设、证明、独立审阅与来源范围判断。本文是协调者的研究复盘，三篇数学正文另有完整非作者审阅，不能把本复盘当作它们的独立证明。

## 1. 固定原题与尚未完成的五项义务

原题 的原始字节保持不变：自由、零场、最近邻单位耦合的三维临界 Ising 模型；一个固定常数和一个固定幂指数；全部实网格尺度趋零，不选子列；在温和分布空间中的唯一场极限与全部实 Schwartz 混合矩；非高斯性；标量 OS 性质；互异点上的光滑相关层级、归一化二点函数与包含特殊共形变换的全部 Möbius 协变。

| 义务 | 本批结束时的状态 | 本批没有替代的缺口 |
| --- | --- | --- |
| O1 固定幂归一化 | 开放 | 条件性指数限制不构造固定幂或固定归一化常数。 |
| O2 唯一完整场与全矩 | 开放 | 有限图恒等式及固定源极限不建立原题无子列的场极限。 |
| O3 非高斯性 | 开放 | 得到更直接的单侧充分证书；其原始临界概率律下的正均值仍未证明。 |
| O4 最终 OS 要求 | 开放 | 已有条件性继承结果不构成原题全部要求同时成立的最终对象。 |
| O5 完整共形层级 | 开放 | 本批没有获得特殊共形变换或完整层级的缺失证明。 |

既有条件性必要界 $\Delta<3/4$ 保持其原有假设范围，不是存在性结论。单一选定尺度类上的正 Binder 下界，也不能直接替代全部实尺度及完整场/矩的通过。

## 2. 先只读检查同行增量

原八个 unit 的初始完整地图仍由 [P17 调查](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/continuation-frontier-p17-2026-10-08.md) 承接。本批先冻结远端 `a90af0420fb0806ecde26ca486c8c398ee2bb63a`，实际 Git tree 为 `d34b9ef9faf5deda3f35a91dc6e01a2bbbef22fd`。相对 P20 回执 `7404060d9785cf63ea89bda20f6b87b621e46131`，有 207 个变化路径、零删除；本 unit 没有变化。

有界增量核读的 [报告](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro/input/peer-audits/p21-peer-delta-review.md.txt) 和 [逐对象身份](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro/input/peer-audits/p21-peer-source-identity.json) 保留真实阅读范围：22 个完整 fetch 对象，805,916 字节；其中 10 个全文数学对象、2 个全文 ENTRY、3 个有界导航、3 个有界审稿、4 个仅身份对象。下载完整对象不等于读完其数学证明。协调者另读的 DE 对象保留其有界范围，没有升级成全文采用。

本批选路实际使用的判断如下。

| 同行结果 | 已核对的实质 | 对本批的边界 |
| --- | --- | --- |
| 3.3.4 CP complete marked odd-union stopping | 保留真正共同 vacuum 残图；$2\delta/3\le E\mathcal C^{cp}=EL^{cp}\le\delta$。 | 下界来自已合并分支，不是 disjoint 反向命中/预测比较；完整 positive component 的 double-even 接枝还未传到 odd closure。 |
| defect CB/CU 物理支撑桥响应 | 在规定的 tangent cooling 下，负对数二点函数的导数等于同一 sourced-plus-vacuum law 的 physical-edge support-pivotal 数的期望；有限立方格例子排除特定 coefficient-one 初始响应传输。 | 未否定真正无限临界厚 collar 上更强的带损耗估计；不得把源权重换成另一个 current law。 |
| 3.3.2 GE | weak-$L^2$ 包络与逐点均值产生指数尾及 $m\log(C/m)$ 二阶预算。 | 应用是完整 augmented component 的 vertex deletion；不是原 NS 停止核心的下界。 |
| 3.3.5 GN、另行有界读取的 DE | 原 native Gaussian 增益保留与三阶源质量矩有新的定量控制。 | 正零时增益仍是前提；DE 质量矩不直接给 NS 上的能量或正捕获。 |
| defect physical-color、3.3.4 CV、3.3.3 有界导航 | 固定深度物理颜色传输、特定 cell-tree 的条件方差控制、相应零缺陷刚性接口各有自身范围。 | 未证明完整深度平面回传、一般多端口图或原模型的正振幅。 |

以上是来源/选路核查，不是对每个新增同行文件及其所有 primary 祖先的重新认证。本文的新数学只采用逐条列出的 NS、HP、current 与第四阶比较输入。

一项旧来源定位变化也单独处理：defect 的 `boundary-step-response.md` 只增加导航段。本 unit 保存原 `047b2744f581ba861fe41424c559588792a20d72` 证明的 [精确历史字节](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro/input/peer-audits/p21-boundary-step-historical.md.txt)，仅重定位旧来源 JSON 的路径。原 URL、blob、SHA-256、证明和历史阅读范围保留，不因新导航而自动采用其后内容。

## 3. 本批最直接的新结论：单次停止的精确分解

下文所有源均是同一个非负 $w$，原归一化是

\[
V=\langle M_w^2\rangle_G,
\qquad \delta=-\kappa_{4,G}(M_w)/(2V^2),
\qquad p=\tanh(J)^2.
\]

原单侧实验先按 $w_aw_bG(a,b)/V$ 抽有序源对，取一条该源 current 和一条独立 vacuum current，同时查询两色，直到两组剩余奇边界均平衡。记停止记录为 $\beta$，真实删边图为 $H_\beta=G\setminus F_\beta$，曝光核心为 $A_\beta$。重复源保持物理标记；其停止记录可以为空，但其完整 current 分量并不因此退化为单点。

SP 正文 证明：给定 $\beta$ 和真实 queried-even padding $\xi$，完整 marked positive component 恰由 $H_\beta$ 中所有命中 padded set $T_{\beta,\xi}$ 的双 vacuum 分量补全，而且

\[
G\setminus K
=H_\beta\setminus\mathcal C_{H_\beta}(T_{\beta,\xi}).
\]

由原完整分量删除恒等式与 HP15b，得到

\[
\boxed{\delta
=E_\mu\left(1-\frac{V_{H_\beta}(w)}V\right)
 +E_\mu E_\xi\frac{\mathscr H_{H_\beta,w}(T_{\beta,\xi})}{V}.}
\]

HP 的完整预测比较进一步给精确的三项分解

\[
\delta=E_\mu\ell_\beta
+E_\mu E_\xi\frac{\mathscr P_{H_\beta,w}(T_{\beta,\xi})}{V}
+E_\mu E_\xi\frac{\mathscr S_{H_\beta,w}(T_{\beta,\xi})}{V},
\qquad \mathscr S\ge0.
\]

这里 $\mathscr P$ 是对完整 $M_w$ 的实际条件预测平方范数，$\mathscr S$ 是 HP 分区函数比值方差的非负余项。因为目标与观测集合可以重叠，已观测孤立自旋贡献 $\sum w_z^2$，必须保留；它们在双端口比较中可消去的旧规则不能套到本式。

定义停止记录可测的活动池

\[
D_\beta=\{z:\deg_{H_\beta}(z)>0\}\cap[A_\beta\cup V(F_\beta)],
\]

以及在**该真实 $H_\beta$** 上的非负线性捕获比例

\[
q_\beta=\frac1V
\sup_{0\ne a\ge0,\ \operatorname{supp}a\subseteq D_\beta}
\frac{C_{H_\beta}(w,a)^2}{V_{H_\beta}(a)}\in[0,1].
\]

当 $D_\beta=\varnothing$ 时定义 $q_\beta=0$。

每个外部活动点选一条 distinct queried-even anchor edge，核心内活动点附加独立丢弃位，得到嵌在真实 padded port 内的独立 Bernoulli$(p)$ 子集。一侧 Cauchy–Schwarz 因而给

\[
\boxed{\delta\ge E_\mu\ell_\beta+pE_\mu q_\beta
\ge pE_\mu q_\beta.}
\]

SP18 还显式保留孤立观测点的非负直接贡献。因而对每个固定 $\varepsilon>0$，

\[
\mu_L\{q_\beta\ge\varepsilon\}
\le\frac{\delta_L}{p\varepsilon}.
\]

这是原概率律的约束；其逆否命题是一个充分证书。**本批未证明 $E_{\mu_L}q_\beta$ 的正下界。** 也没有证明 $\delta\le C E_\mu q_\beta$：首次删边损失、直接孤立贡献和 HP 余项都可能承载缺陷。

## 4. 两项仍有独立用途的新工具

[EJ 正文](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/exchangeable-source-shadow-bound.md) 使用完整 B2 分量既有的任意有限阶 accepted packing，用交换性与计数二阶矩，而非独立性，证明同一个单侧 score $0\le f\le1$ 的双侧下界。令 $m=E_{\mu}f$，则原双侧 NS law 满足

\[
E_Q[\mathbf1_{\mathrm{Far}}f(\beta_-)f(\beta_+)]
\ge m^2-3\delta^{1/3}-p^{-2}\delta.
\]

精确有限 $k$ 版本保留 $\operatorname{Var}(f)/(k-1)$ 与 $k^2m\delta$。两侧必须使用同一个函数；不自动覆盖两个不同宏观窗口事件。完整分量附带其真实内部两色 counts，在原 ambient 图上重放 shadow。Far 时两个查询轨迹可交错，活动池与原共同 NS 残图的池完全一致；完整 positive components 与这些 stopped cores 仍是不同对象。

[SR 正文](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/ns-sequential-stopping-retention.md) 证明原 Far law 的精确逐次表示：先取原单侧停止，再在其真实 $H_1$ 中取第二次停止，并保留接受权 $V_{H_1}(w)/V$。两项中间分区函数及源方差恰相消。对在第一次记录之后、第二次查询之前选定的非负 $a,b$，

\[
E_Q\left[\mathbf1_{\mathrm{Far}}
\frac{C_{H_1}(a,b)-C_H(a,b)}{\sqrt{V_{H_1}(a)V_{H_1}(b)}}\right]
\le\sqrt\delta.
\]

若其中一项 $0\le f\le c_f w$，更有

\[
E_Q\left[\mathbf1_{\mathrm{Far}}
\frac{C_{H_1}(a,f)-C_H(a,f)}{\sqrt{V_{H_1}(a)V}}\right]
\le c_f\delta^{3/4}.
\]

该证明使用已经独立修复的**零场第四阶 raw deficit 单调性**，没有使用仍有缺口的一般 CJN7、Binder 单调性或协方差的逐实现 Loewner 单调性。第一项 probe 可以稀疏且依赖第一次记录；第二次记录之后才选择的另一个 optimizer 不在条件化范围内。

研究中一度考虑用 EJ 与 SR 支付“每侧超过一半方差捕获”的 Hilbert 夹角证书。该推导不再作为新的 active 前提：SP 已给任意正捕获的直接充分条件。EJ/SR 作为一般同事件交集和后续删边稳定性工具保留，不将较强的半方差假设包装成最简缺口。

## 5. 下一项研究估计

仍只保留一个活跃的 NS 研究方向，将其下一步具体化为：在原临界单 sourced-plus-vacuum 同步停止法、原完整 Gaussian 源和其真实单删边图上，证明

\[
\liminf_{L\to\infty}E_{\mu_L}q_\beta>0,
\]

一个具体替代是构造停止记录可测的 $a_{\beta,L}\ge0$，支撑在 $D_\beta$，并证明

\[
\liminf_{L\to\infty}E_{\mu_L}
\frac{C_{H_\beta}(w_L,a_{\beta,L})^2}
{V_L V_{H_\beta}(a_{\beta,L})}>0,
\]

其中零 trial 的比值定义为零。这里要求尺度一致的正下界；仅仅每个固定有限尺度的均值严格大于零不足够。若先获得选定尺度类上的定理，必须同时写明它如何进入原题所需的全尺度/全场矩结论。这个选择继承 NS 方法，不产生一个并行的第二 active route。

具体未付费用是：**停止记录本身给出足够的正能量观测，并且这些观测在它们自己的删边图中仍与原块磁化有足够相关。** 完整 augmented component 的非零质量或有限能量、离开一个已排除的细管族、活动边数多，都不能替代该随机活动池上的比值。P20 的源平均受限域核工具仍可用于控制真正坏核心族；它并未已经覆盖所有低捕获记录。

P18/P19 的双侧 $\mathcal B_L$ 与 $E_QR_\alpha$ 继续是有效充分接口。SP 不是这些量与单侧 $q$ 的等价定理，也不从 $E_\mu q>0$ 推出每一项双侧证书均为正。

唯一 challenger 保持原来的 dense contact-count entropy，分母仍为原始未条件化 plane count law，outer volume、horizon、空间尺度的次序不变。其未付 entropy rate 与从 clearing/线性恢复到适当物理或非线性缺口的后续问题不由本批解决。ordinary-fold $\Gamma$ 等其余接口继续保留为背景。

## 6. 验证、来源与发布边界

三篇正文均先在有限自由零场图上证明，再依原 NS/P17 的 fixed-source complete-record localization 通过真正自由外盒。在每个固定真实 Gaussian 尺度恢复 $\ell^1$ 源后才取尺度极限。没有先选成功的 remainder，没有把单删图、双删图和原图的 covariance 混为一体。

EJ 的 packing/counting 由协调者与 energy 子任务共同提出和重构，shadow 交换由 energy 与 retention 交叉核查。SR 与 SP 由 retention 推导，协调者和 energy 复核。未参与这些证明推导的 peer-intake 子任务对三篇最终正文提供 [完整非作者审阅](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/review-p21-stopping-interfaces.md)，各人实际阅读范围及未重新全文审计的 primary 祖先均单独记录。协调者另重新打开 DSS Corollary 1.3 的准确有限模型/混合符号外场范围；其主定理全证明仍按已采用的来源记录继承。

[精确有限诊断](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro/checks/check_single_stop_prediction_budget.py) 从全整数 current 的五类非负边权直接枚举，spin 预测与非负锥优化由有理数 Boltzmann 和及 KKT 条件独立计算。两幅有限图共 193 个原始单对 current records、43 个 parity records、61 个 padding records，涵盖重复源、零源系数、vacuum 环和正偶边；52 个 padding records 有非零的孤立观测贡献。它核对本次新增停止/补全接口，不能证明临界尺度正振幅或替代普遍解析证明。[结果](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro/checks/single-stop-prediction-budget-exact.json) 保留每项精确分数；非临界的 $J=\log 2$ 不冒充 $\beta_c$。

所有历史数学正文、原题、165 个旧 claims、73 个旧 current records、57 个基础来源及旧 supplement 的对象保持原样；本批登记新的有限/条件结论。结构校验只核文件、链接、来源字节、依赖与原题状态，不能代替数学审阅。实际内容 commit、真实父树、外部路径保全和不可变字节读回，只有在成功发布之后才写入 [本批回执](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro/output/ns-single-stop-continuation-2026-10-08.json)。
