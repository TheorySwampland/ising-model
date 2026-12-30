# SQ 尺度：完整三次上界、占据分量能量与原生预测门槛

2026-10-07 UTC，Ising 3.3.3。[SB](../work/square-root-scale-binder-cubic.md)、[OE](../work/record-scale-occupied-energy.md)、[后继 WB/NP 接口](../work/occupied-energy-and-native-prediction-interface.md)及各自完整审查已经通过。[root 逐式整合复核](../work/review-square-root-geometry-and-cubic.md)说明来源、当前最强结论与仍缺的实际输入。没有修改其他 unit。

## 1. 同一 SQ 序列上的两个新结果

SQ 的既有构造由实际 H2 对数 bubble 下界和 MMS 比较选取轴向 \(q(n)(n+1)^{3/2}\) 的历史控制点，再取 \(R=\lfloor n/16\rfloor\)。有 \(\chi_R\asymp\lambda_R\ge cR^{3/2}\)，以及归一化协方差的 \(3/2\) 近场包络和常数远场包络。本批使用这一原序列，没有与 BCU 的另一组严格 \(\chi_n/n^{4/3}\) 记录尺度相交，也没有假定纯幂协方差。

[SB 完整非作者审稿](../work/review-square-root-scale-binder-cubic.md)重建全部 SB1–32：同源四点缺陷的一阶总质量为原 \(\delta_R\)，三点直径包络给 weak \(L^4\)，于是平方系数预算为 \(O(\delta_R^{2/3})\)。四标签 MST 必须先对较短尺度求和，端点不额外损失对数。实际 signed 线性回归的外部重复指标保留单次入选概率，内部指标仅有三项特征概率；DS 控制全部低次消去后的真正三次 Schur complement。原完整独立 mask 保持

\[
\pi_x=\frac{\alpha w_R(x)/\lambda_R}{1+\alpha w_R(x)/\lambda_R}.
\]

复用并重推 peer factorial 两次选中余项，保留被选根节点的概率，坏行成本统一带 \(\alpha^3\)。最终

\[
\frac{E_B(\|P_{3,B}X_R\|^2-\|P_{1,B}X_R\|^2)}
{\alpha^3V_R}
\le C(\delta_R^{2/3}+R^{-1}),
\quad R\in SQ,\quad 0<\alpha\le\alpha_0.
\]

共同尺度阈值不依赖正的 \(\alpha\)，允许任意快趋零强度。这个上界没有给出正的三次增益或正 Binder 幅度，也没有覆盖全部实尺度或任意无关目标。

[OE 完整非作者审稿](../work/review-record-scale-occupied-energy.md)检查原 Gaussian 端点的 sourced-plus-vacuum 完整分量 \(K\)。其质量测度 \(\mu_R\) 与实际正占据边数至少三的分支测度 \(\ell_R\) 按 \(\chi_R\) 正规化；所有相消源标记、真空附着和全部 Gaussian 尾部保留。原一／二访公式给

\[
E\mu_R^{\otimes2}\{|x-y|_\infty\le r\}\le C(r+R^{-1})^{3/2}.
\]

因此在 SQ 上，正则化 Riesz 能量的每个 \(0<s<3/2\) 有统一期望上界，格点自原子贡献消失。全质量弱拓扑的 tightness、固定截顶 kernel 的 Portmanteau、再去截顶，给所有共同子列极限的有限能量、无原子及每个被充质量 Borel 集的 Hausdorff 维数至少 \(3/2\)。空间小对角可积性没有冒充能量随机变量的大值尾一致可积性；\(s=3/2\) 仅有对数预算。

## 2. 新 peer 结果已经阅读全文并明确纳入

初始 OE 与其审稿固定于 23d8f4e，原文只给 occupied branch 的正概率非零。后来在固定 [7a89aed0](https://github.com/TheorySwampland/ising-model/commit/7a89aed09edef496e26dbd331c6c40e4c0036704) 完整读取 Ising 3.3.2 的 WB546／审稿359、NP532／审稿278。root 与 intake 作者各自重算所用证明，不能把旧 OE 较弱介绍继续当作当前最强状态。

WB 的条件独立 padding、一次性完整边探索、五条新鲜边上界和带边界／梯度／根误差的指数超鞅，已经证明所有共同大实尺度极限

\[
\alpha_*\mu\le\ell\le\mu\quad\text{a.s.},
\qquad\alpha_*=\tfrac12\tanh^4\beta_c.
\]

每个固定正参数先过尺度极限，再用可数参数趋零提高常数；有限尺度相对尾仍保留较小常数。WC 给极限总质量的 \(r<1\) 负矩，因此本批 companion 的 Proposition A 得到 SQ 上两者几乎必然非零、同零测集／同支撑、均无原子且支撑维数至少 \(3/2\)。正规化为概率测度后，能量有 \(0<r<1/3\) 阶矩。没有宣称每个固定开集几乎必然被充质量，也没有有限尺度负矩定理。

NP 从 HP 的任意符号 ghost 恒等式、实际边界 partition-ratio 方差、current clearing 的 PSD 和 NA 的原生／独立增广比较推出完整原生预测界。线性优化系数允许 signed，端点概率权重仍非负。令 \(c=E_{\rm native}\mathrm{Cap}_+(S;F,G)/V\)，有

\[
\delta\ge1-\sqrt{1-c}\ge c/2.
\]

这改进 OE 旧充分门槛的 \(c/4\)，归属 NP；Proposition B 仅把它接到 OE 的原生能量门槛。实际 native 集上的临界 \(3/2\) 正则能量若有固定概率统一上界，才会由该门槛推出正幅度。已证 augmented 的严格次临界能量及 WB 分支比较没有给出这两个缺失前提。

NP 的双 hub kernel 也已逐式复核：两比特 odd posterior 准确线性，保留非负 posterior remainder；用它替换 GL capped kernel 后，TH 的完整键响应、实际 \(D,H\) 分区和相消／重复标签均保留。所需两种 partition-ratio 方向不同；没有假定 current FKG 或导数符号，没有由有限 kernel 改进推出临界速率增益。

## 3. 精确阅读、版本与极限顺序

[初始完整 intake](sq-energy/occupied-branch-source-audit.md)逐字归档。五份主稿／审稿／接口及 root244 行整合复核的冻结身份、五组精确 peer／own cache 对象及实际阅读范围在 [manifest](sq-energy-source-manifest.json)。root 新全文读取 SB375、独审256、OE292、独审221、初始 intake141、后继 intake238、SQ245／审稿274、OL347、WB546／审稿359、NP532／审稿278、HP474、GL314、TH241；H2 只重读所需完整 §§1–3，GHSC 只重读1–105，NA 重读1–217但只采用有限(1)–(11)。OA／其附属 audit、SV 和 GG 的独立读取按实际 investigator 归属，不冒称 root 新全读。既有 BCU／FA／DS／FB 全读及 WC 记录保持原范围。

root 直接重开 ADC1912.07973v4 Appendix A.2 Proposition A.3 与有限证明(A.10)–(A.16)，使用一／二访结论及明确的原 current 极限，未推断任意多访或无证明的无限连通事件收敛。所有 frozen 数学显示及证明不变；仅采用开头状态、当前后继导航和追加 provenance。SB 所列历史 FA 冻结稿已于 [73ca7096](https://github.com/TheorySwampland/ising-model/commit/73ca70965e348c913d0c0a171b408850c8f5e9bb) 发布，其数学内容相同。

固定源／固定观察窗先过 free 外盒，原 infinite covariance 的 good rule 在有限盒仍充分；有限 marginal positivity 保持真 Schur 及 inverse。去目标截断用 \(\ell^1\) 尾，去观察窗用一个几乎必然有限的完整 mask。current 几何先做固定标记的完整记录定位，再去 Gaussian 端点截断；原生记录额外保留第一颜色的奇偶性。全部步骤完成后才变尺度，无外盒和大尺度无依据交换。

[第39批完整发布回读](publication-batch39.json)与[已发送 Forum 讨论及正文回读](forum-raw-degree-2026-10-07.json)一并归档。本批最初准备基于 main 96a3713d，发布前更新到 3697a11d，保留此前并行的8个提交及69个peer路径；该期间最新 compact-target／碰撞分量／shape-response／collision-conditioned-branch 稿仅记为新出现，未作为这批证明输入。发布前继续检查远端 parent 并完整回读 tree。

原问题仍待实际正幅度、完整 posterior 次数尾与 CP17、固定纯幂全场 F 和完整 SCT。现在可以直接接续完整五次 Schur 优化与同源更高阶预算；候选只有完成独审及本 unit 采用后才进入已证状态。
