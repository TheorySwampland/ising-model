# P24 非作者审稿：灭源分量时钟与终态碎片预算

2026-10-08 UTC。Unit：Ising 3.3.1。审稿人：`p24_peer`。本稿记录两篇冻结候选的完整非作者数学审阅，并记录 root 新诊断的完整静态代码及结果审读；不是作者自检的转述。

**审稿结论：HR v2 与 FB v2 在各自明示的原律、源权、可预测性及极限范围内通过；root 另写的 P24-I 并合也通过。** HR v1 的致死查询索引说明有一处需要修正，作者已作唯一的局部文字修订；修订后的完整 271 LF 正文已重新读取并绑定。FB v2 未发现需要修改的实质证明缺口。两篇均不证明正的尺度一致四阶亏损或正的原律捕获，也不完成原始 O1–O5。这里的通过只批准所写命题，不能把这两个接口合成未证明的晚期源响应付款。

## 1. 对象与独立性

审阅对象将进入同一 own unit 的 [灭源分量时钟](ns-extinction-component-clock.md) 与 [终态碎片预算](ns-terminal-fragment-budget.md)。实际冻结源仍分别是 scratch 的 `p24-history-component-replay.md`、`p24-cut-fragment-budget.md`。本审稿前者简称 HR，后者简称 FB。

| 对象 | 实际 B / LF | SHA256 | Git blob |
| --- | ---: | --- | --- |
| HR v2 完整正文 | 22,002 / 271 | `2398a9fd2c8494251fcaf12338528e18045481334e16302ce5c9f1871d120f99` | `5d28d74fb425c7f056fcde63767651c15899e00b` |
| FB v2 完整正文 | 24,635 / 310 | `bb4b8082aa811e4131cd0a9d813deb38c4cf7f96b792fb08513921695e6fb6c8` | `da92054148c9065e5cd74b0fa9d2248794f2ebdc` |
| HR v2 作者阅读账本 | 10,047 / 246 | `4365e9c686574621109a7e211b04d218c917f395d639618d2b2ebdd09f8c558b` | `9ade3596e5ef3f9f9fbb2fd0b4fc52df1337c20a` |
| FB v2 作者阅读账本 | 7,198 / 163 | `99b93cddc807e9a8c2ad1089ee060411e9d73b61564abe34fec61ca93c5237e5` | `af79236d000ae59454e14957c2ca5605f564e961` |

root 为这批研究的贡献者，尤其提出 FB 的平均相关运输及其无限分量使用；`p24_cut`、`p24_history` 分别是对应正文的作者。三者的检查不计为独立票。`p24_peer` 在作者冻结之前只提供已经发表的 peer ES 及其完整 review、来源身份与适用范围，没有参与新 HR/FB 证明的构造，没有向作者提供新研究路线。收到冻结通知后才阅读全文；审阅期间仅要求 HR5 后的索引表述修正。因此本稿是一份非作者完整审稿，而不是两份独立审稿。

审稿人只写 `p24-peer-*` scratch 文件，未修改仓库、作者文件或任何其他 unit。新诊断也没有由审稿人导入或执行。作者账本中的源文件全部另核了实际字节、LF、SHA256、Git blob 和远端真树；这验证作者所列对象的身份，不意味着独立目击作者实际阅读过程。审稿人自身的阅读范围另列，不能用作者声明替代。

## 2. 来源与实际阅读

本次远端证据固定在 commit `d6e49bf6cbf0a49368a5a4377ae7918d8b62261c`，对应真树 `fe765b58993635746035740807f8045729a0649e`；不是把 commit SHA 当 tree SHA。已取得的完整树为 4,918 entries、`truncated=false`。当前 peer delta 的 49 个实际 UTF-8 对象在 intake 中全部核了 blob 与内容身份；只有账本中列明的数学对象全文读过。两篇新稿的审阅不新增“49 篇全读”主张。

本轮直接依赖的新鲜阅读范围如下。完整阅读包括证明后的限制、归属与极限段落；部分阅读保留实际范围。

| 直接依赖 | 审稿人的实际范围 | 本次用途 |
| --- | --- | --- |
| [SP](single-stop-prediction-budget.md) | 全文 1–278 LF | 原一对 source-plus-vacuum 律、实际 padding、条件 complete-component clearing、单次亏损预算 |
| [RG](ns-residual-positive-transport.md) | 全文 1–184 LF | 非负相关运输及试探向量的两侧 GKS 控制 |
| [FI](ns-finite-island-retention.md) | 最后审后版本全文 1–362 LF | 分量捕获可加性、孤立点 direct/padding 付款、既有 first-detachment 边界机制 |
| [EP](retained-boundary-trial-memo.md) | 全文 1–234 LF | 原 complete component 的一访、二访；Gaussian potential 上下比较 |
| [ME](ns-marked-extinction-localization.md) | 全文 1–356 LF | 原前缀损失、四标记桥接及其历史范围限制 |
| [SE](ns-two-color-source-extinction.md) | 全文 1–475 LF | 可预测灭源漂移、桥两侧源插入比及首次灭源解释 |
| [KS](killed-source-critical-passage.md) | 全文 1–146 LF | 真正固定临界律的有限记录、有限源及固定实尺度 passage |
| [EJ](exchangeable-source-shadow-bound.md) | 全文 1–483 LF | 原 accepted decorated packing、精确边缘与合法单对 shadow |
| [SR](ns-sequential-stopping-retention.md) | 1–123 LF 连续正文，另有有界 `rg` 命中 | SR8–SR9 中已有的有界密度 TV 方法；后段 adaptive-probe 证明未全文重读 |
| [two-source deletion](two-source-deletion-stability.md) | 1–124 LF | 有限设置、正源第四张量输入、complete-component deletion identity；后段 coupling 未全文重读 |
| [source-cluster capacity/deletion](source-cluster-capacity-and-deletion.md) | 1–160 LF | 一访、二访与 actual complete source law 的直接出处；无新 capacity-to-active-set 推断 |
| peer Ising 3.3.5 ES | source 全文 1–304 LF；review 全文 1–276 LF | 同色 changed-source 灭源扇区的直接采用与已知重叠归属 |
| peer Ising 3.3.5 SH | source 全文 1–190 LF；review 全文 1–111 LF；为 P24-I 再完整重读 source | 同一 SQ、同一原响应加权所选查询律的早期 horizon |

peer ES 的采用来自 [冻结正文](https://github.com/TheorySwampland/ising-model/blob/d6e49bf6cbf0a49368a5a4377ae7918d8b62261c/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/source-extinction-pairing-separation.md) 与 [冻结完整 review](https://github.com/TheorySwampland/ising-model/blob/d6e49bf6cbf0a49368a5a4377ae7918d8b62261c/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/review-source-extinction-pairing-separation.md)。正文实际为 15,443 B / 304 LF、SHA256 `747423b7d7a5b0bb23a84773360f56cbf6713eab0f66fecd58ee05bbc25e0cb8`、blob `4a1be4ba84f75a622f75e97221bc2bc19768674a`；review 为 14,830 B / 276 LF、SHA256 `2091c62eb8e3f12a4d78df14fb04aa330ad54aeb7a23f37ff691b6b2759dbb93`、blob `f3edd54aff8e86269e75e93bced2f06ad5a65f1f`。这里按证明对象与原律采用，unit 序号不提供额外权威。

HR 采用 ES 的已成结论，并明确既有 EJ/SP/SR 机制。它不把此前独立想到但已经重叠的 ES 扇区观察登记为新结果。FB 的单预算、谱及普通切割机制继承 FI/SP/RG；终态全碎片、平均相关和不交停止线是这次的具体整理与扩展，不被命名为新宏观临界定理。

精确读数及源身份见 `p24-peer-math-dependency-read.json`（9,178 B / 253 LF，SHA256 `208d7e456e9bb08a63fc1213abdeb4de7c7ef5f98590f2a21db924647ead641d`）与 `p24-peer-math-review-ledger.json`（20,113 B / 440 LF，SHA256 `ef07d72ccea9665df3f49b62425a81eda3dc4bc5c05da297ea151f569552fe16`）。较广的 peer intake 范围仍在原 `p24-peer-source-identity.json` 中，不与本次直接依赖范围混算。

本次没有打开新的 primary paper。临界 current 的无无限 marked component、IR/MMS 与 DSS 的原始论文证明均保留既有稿件所述来源范围；完整读现有中间证明不等于这次重新审计了全部上游论文。其他 peer 的 capacity、mean-field、query-information 或 natural-plane 结果没有被无声明接入这两篇证明。

## 3. HR 核验

### 3.1 原律、同色扇区与可预测性

HR3 的有限测度是原 physical pair law 加两个 target source insertions 后的同色 `(abxy,0)` current 测度，归一因子为 (V^{-2})。其质量 (c=3-2\delta) 正是四阶矩比。ES 在同一 coloured law 中给出
\[
\mathsf K=B_1\mathbin{\dot\cup}B_2
\mathbin{\dot\cup}(\mathsf K\cap\mathsf A),\qquad
\mathfrak N(B_i)=1-\delta,\quad
\mathfrak N(\mathsf K\cap\mathsf A)=l.
\]
所以总灭源质量为 (m=2-2\delta+l)。这是使用 ES 已证明的同色事件，不是把只适用于 positive union 事件的 total switching 公式套在颜色敏感记录上。原物理标记及目标标记允许重复；`B1`、`B2` 仍互斥，因为它们要求不同的两块正分量。对角重复可以在同一块中产生空边界，不能把该物理标记或其分量删除。

HR5 的左边是原律可行前缀的漂移乘预查询函数，再积分完整原记录；右边是 changed-source 的首次致死柱集。在每一可行前缀，原源归一化因子与 forbidden shifted numerator 的相应因子抵消，然后对全部 target marks 求非负和。函数只能在致死揭示之前求值；下一条边、下一查询 origin 及已经累积的 origin 权重均可预测，实际致死边的揭示值、未来原记录或事后终态几何不能直接插入此式。原完整记录作为左侧概率空间不使未来函数变为可预测。

v1 把这个右侧前缀称为“feasible through query (\kappa-1)”。零基索引下该查询已经是致死揭示，因此该句不够精确。v2 改为经过恰好 (\kappa-1) 次完成的揭示后、在索引 (\kappa-1) 的最后查询之前可行，下一边及 origin 在该时刻已知。实际 diff 只有这一处说明，不改公式；旧稿 21,914 B / 271 LF、SHA256 `92acd1b3fced17a29d43cf0b7500760eb09b5c9e18119cab799571f6e6a3ecde` 被保留。diff 为 1,492 B / 11 LF、SHA256 `f309c7799031ec026eed936c46ffeda2764a92a3dc5d99aee3f67978c55befdf`。独立逐字替换检查及完整 v2 重读均通过。

### 3.2 分量翻色与 killed history 重建

在 `B1` 上，第二 marked component 的全部 boundary counts 为零。把它内部的两色整数记录整体互换，逐边乘积 (J^{n_1+n_2}/(n_1!n_2!)) 不变，支撑分量不变；第一分量与未标记 exterior 不动。翻色后两块分别带 `(a,x)` 和 `(b,y)` 的有序标签，恢复 canonical sourced-first 约定即得到 EJ 的真实 accepted packing。内部重复标签只把该块的 source boundary 变为空，整体翻色仍是保持权重的 involution。`B2` 完全类似。

两块 canonical decorated components 足以重建 nominal `(u1△u2,0)` 的致死记录：查询 origin 只沿已揭示奇边从两个 nominal roots 传播，始终在两块 full positive components 中；边界 counts 全零，边界查询不产生外部 charge。算法的可行性检查仍在原 ambient graph 的实际剩余边上进行。删除不相干 exterior currents 并未改变 ambient graph，因此没有把自由边界或诱导子图错误当作原查询图。新 HR7 是此显式 coloured bijection 的推前恒等式；可以容纳完整 killed-prefix 函数，原因是记录已由两块和原图确定，而不是借助 union-event switching。

HR6 的外部权重 (Z_0(G\setminus(C_1\cup C_2))^2) 与源系数都不可省。两块是接受后的 packing 测度 \(\nu_2\)，质量 (1-\delta)，不是两个独立原律 complete components。HR7 右边两个 target 排列贡献解释左边 `B` 总质量 (2(1-\delta))；同一 nominal roots、同一 coalesced currents 产生相同 killed history。

### 3.3 合法 replay 边缘及其限制

对第二 raw component 与 exterior vacua 求和，得到精确边缘
\[
\nu_2^{(1)}(d\eta)
=\frac{V_{G\setminus C}(w)}V\,Q^{\rm aug}(d\eta).
\]
没有 missing source normalizer。由此得到 HR9 的不归一非负函数控制，常数 2 来自两种排列；无界非负函数通过单调截断合法。独立的单对 legal replay 用 EJ15 在原 ambient graph 中生成，SP 的条件 clearing 再把该边缘因子化为
\[
\frac{d\bar\mu}{d\mu}(\beta)
=\frac{1-d_\beta}{1-\delta},\quad
d_\beta=\ell_\beta+E_\xi\mathscr H_{H_\beta,w}(T)/V,
\quad 0\le d_\beta\le1,
\quad E_\mu d_\beta=\delta.
\]
TV 采用 supremum convention，故为 (E|d-\delta|/[2(1-\delta)]\le\delta)。这是已有有界密度方法的正确使用，条件质量 (1-\delta>0) 明示。HR12 只给原捕获经过该有界密度后的上界，方向没有反转。

单边 contact example 包含允许的重复 physical/target marks。两条 legal repeated-pair replay 可以都为空，而 coalesced nominal pair 仍查询并致死。因此 killed query set 连包含于两条 legal replay query sets 的并这一断言都不成立。该反例仅否定有限类中的确定性替换；稿件没有把它推广为临界三维渐近反例。

### 3.4 可预测 Gaussian 时钟

在 `B` 内，每个 origin 位于 (C_a\cup C_b)，每个顶点至多发起 (\Delta_*) 次不同边的查询。结合 EP 的原 complete-component 一访、二访，HR9 的两倍边缘以及 ((u+v)^2\le2(u^2+v^2))，分别得到
\[
\int_B Q_h\,d\mathfrak N
\le\frac{4\Delta_*}V\sum_z h(z)F(z)^2,
\]
\[
\int_B Q_h^2\,d\mathfrak N
\le\frac{16\Delta_*^2}V
\sum_{z,y}h(z)h(y)G(z,y)F(z)F(y).
\]
所有常数与不归一测度一致。对于实际 Gaussian (w_L)，已有 (F_L(z)\le\Theta_L) 使右侧分别不超过 (24\Theta_L)、(576\Theta_L^2)。这不需要 SQ 好尺度、不需要整个 component 的有限期望体积，也不需要 raw total query count 的有限均值。

碰撞致死扇区只支付质量 (l_L\le\delta_L)。HR18/HR22 对该部分使用事件指标不超过 1，未把它乘以无界时钟。选择
\(\Psi_k=\mathbf1\{\sum_{r\le k}w_L(z_r)>s\Theta_L\}\)
确实在第 (k) 次边值揭示前可预测，所以 HR5 导出原律 response tail
\[
E_{\mu_L}\sum_{k<\tau}\frac{\mathcal L_{1,k}}{V_L}
\mathbf1\{\mathcal T_{L,k+1}>s\Theta_L\}
\le l_L+\min\{24/s,576/s^2\}.
\]
只有在 (m_L>0) 时才除以 (m_L) 定义 selected-bridge probability。沿假设的 (\delta_L\to0) 序列有 (m_L\to2)，故所写 tightness 与 limsup 常数成立。这里控制的是 response-weighted selected query 的 Gaussian origin clock；不是原未加权记录的 raw query horizon，也不是 full selected law 的二阶矩。局部窗口 raw origin count 的指数因子来自窗口内 Gaussian 的确定性下界，使用正确。

### 3.5 固定临界 passage

完整 marked integer records 的有限性与局部化采用已完整读的 KS。翻色与两种 deterministic maps 只看有限分量及有限边界，所以先固定 sources、固定记录/查询截断，在真正 free-box exhaustion 中通过；不会把 box 外缘登记为真实被查询的 cut。HR6 的 partition formula 只在有限体积使用，无无限体积 (Z_0) 的形式相除。

随后在每个固定实 (L) 用 \(\ell^1\) Gaussian source tail 恢复原 pair/four-mark laws，acceptance factor 位于 `[0,1]`；非负 intrinsic scores 与 (h\uparrow w_L) 用单调收敛。最后才令 (L) 增长。HR5 的 infinite-horizon 使用也是有限 horizon 柱集 cancellation 后非负求和；没有未证明的 optional-stopping uniform integrability。稿件明示的 fixed-source passage 足以承担所写结论。

## 4. FB 核验

### 4.1 终态局部分账与实际平均相关运输

FB2–FB4 的 (\nu_C) 用固定原始 (F_G)，而 (v_C) 用实际 terminal (H_\beta)。不同 zero-field components 之间残余相关为零，删除单调性逐项非负，故 (L_C=\nu_C-v_C\ge0)，且各终态分量只出现一次：
\[
\sum_C\nu_C=V,\quad \sum_Cv_C=V_H(w),\quad
\sum_CL_C=V\ell.
\]
这是真实原律 record 下的固定测试 marginal，不能解读为生成 record 的 physical source 落在该随机集合中的概率。

FB5 的平均采用残余 source 权重 (w_xF_C(x)/v_C)。对每个 (x) 选实际 finite (D_C) 上使 (G_H(x,z_x)=h_C(x)) 最大的 anchor，试探系数 (a_C(z)=\sum_{z_x=z}w_xh_C(x)) 为非负且支撑合法。两次 GKS 分别给
\[
h_C(x)G_H(z_x,z_y)h_C(y)\le G_H(x,y),
\quad G_H(y,z_x)\ge G_H(y,x)h_C(x),
\]
因此分母 (V_H(a_C)\le v_C)，分子交叉项 (C_H(w_C,a_C)\ge v_C\eta_C)，试探比至少为 (v_C\eta_C^2)。多个 target 落在同一 anchor 的情形被系数求和保留；GKS 中重复 spin labels 按模二相消，不要求 anchor 互异。若 (D_C) 为空或 (v_C=0)，采用零试探和零贡献；非零非负试探因单位对角及相关非负而有正分母。

无限 component 的推广只用 fixed summable source 与 finite completed record 所给的有限 (D_C)。系数和双和有绝对上界，Tonelli 与有限支撑合法；不调用无限维 optimizer。实际残图不同分量的 spin blocks 正交，因此有限多个有 anchor 的分量可以正向缩放使试探比可加。FB6 的 `alpha=eta²` 因而在这一范围内成立。最大 surviving depth 有限时 (\alpha_C\ge t^{4d_C})，只是旧深度系数的下界；无限分量不被强行赋予有限最坏深度。

### 4.2 孤立点、单预算与原 marginal 推论

初始图无孤立点的假设保证每个 terminal isolated vertex 都有已查询 incident edge。已在 exposed core 的顶点直接观察；其余由通往 core 的 double-even queried edge 的 genuine union padding 支付至少 (p=t^2) 的边缘概率。不同顶点之间不需独立，期望线性即够。因此孤立点 `alpha=1` 使用 FI/SP 的单独直接项，并不是声称其空 active set 中存在 anchor。

把上述试探与孤立点放回同一 SP18 后得到 FB7
\[
\delta\ge E_\mu\sum_C(L_C+p\alpha_Cv_C)/V.
\]
对于 (v_C\le b_C\nu_C\)、(0\le b_C\le1)，FB8 的等式后不等式方向正确，系数 (1-(1-p\alpha_C)b_C) 同时支付普通损失和保留下来的可达部分。FB9 不是把两份独立 deficit 预算相加；稿件对此已明确。

对 `tilde h=1` 的孤立约定再次单独理解，得到 FB9a 的 (0\le A-B\le\ell)、(0\le B\le1-\ell)。以 (v_C/V) 为权的第一次 Cauchy–Schwarz 给出 \(\sum_C(v_C/V)\eta_C^2\ge B^2/(1-\ell)\)。分母因 retained-vertex model 中 (V_H(w)\ge\|w\|_2^2>0) 而严格正。第二次两项 Cauchy–Schwarz、(p\le1) 及 (A\le\ell+B) 给
\[
\ell+pB^2/(1-\ell)
\ge p(\ell+B)^2\ge pA^2,
\]
其中 (\ell=0) 的分式按零延拓。于是 (\delta\ge pE A^2)，再得 (EA\le\sqrt{\delta/p})。推论没有把普通 \(w\) 支配的势差控制扩大为 EP 的更奇异 boundary-potential vector，也没有产生 (EA>c) 的下界。

### 4.3 谱、无限分量与全碎片

Gaussian 比较 (F_G(x)\ge w_L(x)\Theta_L) 给 (\nu_C\ge\Theta_L\|w_C\|_2^2)。有限 component 的真实 residual covariance matrix 是正半定有限矩阵，Rayleigh bound 给 (v_C\le\lambda_C\|w_C\|_2^2)。故 (b_C=\min(1,\lambda_C/\Theta_L)) 合法。这里使用真实 covariance norm，不是 inverse covariance，也不是 conditional-spin 替代模型。

在临界格点的有限已完成查询记录下，残图有一个无限分量和有限多个有限分量。无限分量的 (b=1) 项只依赖 (v_C\le\nu_C) 与前述有限 anchor 试探，不赋予它一个受控 covariance operator norm。FB13 的无限项因此有实际证明。FB14 是小 deficit 下“低 residual spectral mass 的有限碎片所占固定测试质量必须小”的必要条件；没有证明有限碎片总质量正，更没有排除测试质量主要留在无限分量。

IR/MMS 与删除单调性给出 row sum (O(|C|^{2/3}))；有限对称非负矩阵的 row-sum bound 控制其范数。再用三维格点 edge isoperimetry 转为原格点全部 boundary 的上界。FB15–FB18 的边界是整个顶点集合的原格点边界，而非最近一次查询的单边。FB18 的 \(\delta+C A/\Theta_L\) 上界由各 selected components 的能量和 (V\ge\Theta_L\|w\|_2^2) 得到，不需要假设 (A<\Theta_L/C)。相对于 FI 的 first-detachment，覆盖全部 final descendants 的范围扩展已支付。

### 4.4 不交停止线与两种首次分离账

FB19 要求 selected finite vertex sets 两两不交，且每一个是完整 terminal components 的并。这样损失、方差与 weighted alpha 均可按分量相加；block diagonal matrix 的范数为各块范数的最大值。有限中间 component 及其 descendants 构成 laminar splitting tree，任何不交停止线符合条件。把所有嵌套节点同时求和会重算同一原测试质量，稿件没有这么做。

FB21 对每一有序不同顶点对指定第一次被剩余图分开的查询；该查询一定是当时的 bridge。不同层级之间的 cross pair 不重复，因子 2 正确补足两个 orientation，对角从不分离。因此
\[
\sum_{k:\,e_k\,\mathrm{bridge}}B_k^G
=V-\sum_CV_G(w_C)\le V-V_H(w)=V\ell.
\]
其中 (G) 始终是初始协方差；这不是源插入权重的 cut account。

FB23 则逐一固定 target pair。分离前，两点在同一剩余连通分量，追加两个 source labels 不改变该分量的边界偶性，所以 shifted source 可行。若当前 edge 不是这对点的 separating bridge，forbidden original branch 中的奇分量不能由位于同一片的两个新标签修复，漂移为零。第一次 separating bridge 后，每个可行 original branch 中 shifted source 都不可行；下一比值为零，故损失恰为预查询比值。以后删除不可能重新连通这两点，shifted infeasibility 永久保持。对角 target 永远不分离。因此 FB23–FB24 的首次分離公式成立，没有漏掉更晚重复损失，也没有使用 realized-loss edge value 代替 predictable drift。

这个公式保留了每个 separating bridge 的源插入比及 (t^{1-2r_j})。普通 first-separation 只解决 pair 重数，不能消除源归一化放大。FI 的初始 singleton 中 physical source 恰在该点才能产生额外 cancellation；后期 small child 的 target label 不保证等于原 physical source，稿件正确拒绝此替换。因此全晚期 source-response 比较在 FB 中仍是未付缺口。

### 4.5 固定临界 passage

FB 可在每个固定实 Gaussian scale 的实际有限 trace 上直接分解终态残图；有限 components 的矩阵、boundary、depth 都是 concrete finite objects，无限 component 只做绝对收敛的源和。SP 原无限律预算直接承担 FB7–FB21，不需用有限 outer box 的边界猜测真实 terminal fragments。FB23 是每条有限 trace 上的确定性恒等式；非负 targets 求和，固定 prefix 的 source denominator 正且总源权可和，KS 已付总响应可积性。这里没有引入随尺度一致的 localization rate 或有限平均查询数。该 passage 范围与结论相符。

## 5. 新诊断静态审读

完整静态阅读 [新 checker](../checks/check_ns_clock_fragment.py) 与 [实际输出](../checks/p24-clock-fragment-exact.json)。实际 scratch 对象分别为 `p24_check_clock_fragment.py`、`p24-clock-fragment-exact.json`。root 报告本次成功执行一次；输出也记录该次数。审稿人没有执行、导入或复跑本程序，也未运行旧诊断。因此数值执行 provenance 是 root 的一次运行，独立部分是整份代码、结果及其绑定身份的检查。

| 对象 | 实际 B / LF | SHA256 | Git blob |
| --- | ---: | --- | --- |
| checker 完整源 | 20,824 / 448 | `b91fbeddd0e230e9b0ece321edb726b50964ed0409ab2bfc4e98ebdaf4a8c748` | `ea794daf9c8d10814af610828317688861ed5640` |
| 实际结果 JSON | 5,782 / 195 | `9aba3e4043239288d432965bb127d8701306ef4ce53916cc3b5bcd20d7966d18` | `fbbbde22b388db63490a6b7a443ade2898ec7cee` |

结果内 `executed_code` 的 B/LF/SHA256/blob 全与实际源吻合。代码用 `Fraction` 做所有数学断言，自行枚举 spins 和独立 high-temperature parity partitions 作为双 oracle。没有导入旧 checker。

| 结果范围 | induced square | induced three-leaf star | 合计 |
| --- | ---: | ---: | ---: |
| 五类 edge quotient candidates | 625 | 125 | 750 |
| 原 sourced-plus-vacuum 合法原子 | 212 | 68 | 280 |
| 原 ordinary completed records | 52 | 16 | 68 |
| 合法有序四标记原子 | 3,176 | 920 | 4,096 |
| 其中带物理重复的四标记原子 | 2,936 | 896 | 3,832 |
| 分量翻色与独立重建检查，各 | 440 | 240 | 680 |
| 终态分量检查 | 164 | 44 | 208 |
| 非孤立平均相关试探 | 22 | 10 | 32 |

五类 edge quotient 为双 parity 与 positive-union 状态的精确解析合并：双零且 union 为空权 (1-t^2)，双偶但 union 正权 (t^2)，单奇各权 (t)，双奇权 (t^2)。其归一化来自每条边两色 integer-current vacuum factors。该商记录保留本次算法、分量与 replay 所需信息；individual integer multiplicity 逐项的翻色双射仍由正文解析证明，不应把 quotient 枚举称为整数配置逐个认证。

原律 clock 侧先按完整原 current 原子积分，给每个预查询 origin clock 乘 independently computed forbidden-branch drift；changed-source 侧另枚举四标记和致死记录。比较的是完整有限 clock 分布的精确字典，非仅比较总质量，且 origin 在当前 parity reveal 之前加入时钟。组件翻色、恢复后各色 source boundary、权重不变、involution 与从两块丢弃无关 exterior 后的 killed trace/states 相等均有实际断言。decorated marginal 与 legal replay marginal 分别求和后比较，未假设两块独立。

FB 部分在每个实际 ordinary record 上重建 queried edge set、odd core、active pool 与 terminal components；逐分量核普通损失、GKS transport 两个方向、positive-cone face maximization、原 marginal 的 (A-B\le\ell)、两次 Cauchy–Schwarz 及同一个 mixed budget。有限正 coupling 下 spin covariance 的严格正定性保证枚举 face 的线性方程可解；列举全部 nonnegative stationary faces 是实际 cone 比的有效有限检查。普通 bridge first-cut account 另外按剩余图分裂计算，和终态协方差 block sum 比较。

代码使用 \(\theta=\min_x F(x)/w(x)\) 及 exact Schur row-sum upper bound；这是有限正源图中合法的替代量，不能把所列有理数当作三维临界 Gaussian 的 \(\Theta_L\) 或真实有限分量特征值数值。代码没有覆盖 source zeros、无限 component、全部不交停止线、逐 target 的 FB23 全部断言、临界 passage、碰撞 sector 二阶矩或正捕获；这些要么由本次解析审阅处理，要么仍明确未证明。有限两个图的 PASS 不是宏观证明的替代物。

## 6. P24-I 的独立组合审阅

另完整读取 root 冻结的 `p24-frontier.md` 1–131 LF：14,137 B，SHA256 `1f4a5765b8b45488cc4c413f1239b3ff3ee112b7f36e1d88f421f1bd435be263`，Git blob `e82be4febf172bfbde9c7933dc6c4dbcf594613a`。对应目标为 [P24 接续页](continuation-frontier-p24-2026-10-08.md)。这里明确独立审阅其新公式 P24-I；前段既有 O1–O5 地图和历史统计仍采用各自已有证明及 intake 账本，不把全文读接续页记作重新全文审查其所有祖先。

所用 peer [SH 冻结正文](https://github.com/TheorySwampland/ising-model/blob/d6e49bf6cbf0a49368a5a4377ae7918d8b62261c/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/source-extinction-sq-horizon.md) 实际为 7,890 B / 190 LF、SHA256 `744e28f9d211bec222ee56ec4d2cf1dbb1a5d580a4f526ac21f29cc64b1b42e2`、blob `d8f6cd6fddcdf01bb5c5e33ff2ecb196f3147a2a`。其完整 review 已在同轮 intake 读过，13,078 B / 111 LF、SHA256 `20973d299c9503f02e2d9a888dc50e4e982c6fa05889921e7111eb06fddd7b0d`、blob `d5cc1fa4c6cafd18691cf1c91b0fc32392b33c0e`。为这个组合再次全文核了 SH，并重读 ES 181–304 LF 的 ES13 及来源边界。没有执行新的数学诊断。

SH1/SH6 令 `j=k+1`，所以事件 (j\le n) 对应原响应和 (0\le k<\min(\tau,n))。在该 SQ 及 (1\le n\le L) 上，SH5 除以 (m_L) 给出早期坏事件的质量上界
\[
\frac{C[((n+1)/L)^{3/2}+((n+1)/L)^3]}{m_L}.
\]
ES13 对同一个原 response-weighted selected law 给出 (A_j\le M) 的上界 (M l_L/m_L)，其中有正第一色漂移而第二色为零时比值为无穷；零第一色漂移的 steps 在该所选律中没有质量。HR22 给时钟过大的上界 \([l_L+\min(24/s,576/s^2)]/m_L\)。因此三个坏事件的普通 union bound 恰给 P24-I 的分子
\[
C[((n+1)/L)^{3/2}+((n+1)/L)^3]
+M l_L+l_L+\min(24/s,576/s^2).
\]
三项并非在三个不兼容概率空间中求和；它们已经由各自恒等式写到同一 (\widehat\mu_{1,L})。这一证明不需要事件独立。

假设该 SQ 的一条趋于无限的子列满足 (\delta_L\to0)，则 (l_L\le\delta_L)、(m_L\to2)。取 (n=o(L))，再取 (M\to\infty) 且 (M\delta_L\to0)，前两类坏事件及碰撞质量都趋零。取足够大的固定 (s) 后，剩余 Markov tail 常数小于总概率，留下固定正比例的选定响应。稿件没有在极限中悄悄令 (s) 与未付条件联动，也没有把任意坏尺度序列放进 SQ。结论为同律下的“晚查询、大放大、加权时钟受控”交事件，尚不能转换成无 response weights 的原记录概率或 FB 的固定 source marginal 质量。

P24-I 是 root 对已有 SH/ES 与新 HR 的直接组合；其 late/large-amplification 的二项组合已见 SH 原稿，新增项是 HR 的有限 Gaussian-clock 约束。对此作如此归属足够，不把全部组合登记成独立的同行新定理。独立审阅结论：P24-I 与其量词通过。

## 7. 采用范围与原始缺口

| 可采用的本批结论 | 必须保留的限制 |
| --- | --- |
| alternative-pairing 灭源 sector 的显式 coloured component transport、nominal killed-history 重建 | ES 扇区本身是已有 peer 成果；packing 非独立，不能套换原 actual terminal record |
| legal replay 的精确 accepted marginal 与 TV/capture 上界 | 不是正捕获下界；replay query sets 不能替代 nominal killed query set |
| response-weighted selected query 的 Gaussian clock tightness | 只在假设小 deficit 序列得 tightness；raw total horizon、全 selected law 二阶矩、空间半径未付 |
| 所有终态碎片与合法不交停止线的 mixed deficit budget | 测量固定原 marginal；不能直接变为 record-generating physical mark 或源响应 law 的随机碎片概率 |
| 平均实际 retained correlation 的 (\delta\ge pE A^2) 必要条件 | 未证明 (EA) 正；不能借此产生矛盾或正 deficit |
| 全 bridge 的普通协方差首次切割账与 target-pair 源响应首次分离式 | 两者保留不同权重；后者的源插入放大未由前者消除 |

这批把灭源响应的部分历史几何和终态普通质量预算写成了可检验接口。仍缺一个在真实原一对 source-plus-vacuum NS 历史、真实 terminal (D_\beta,H_\beta) 下成立的正捕获下界，或把晚期源插入响应支付到 (E_\mu(\ell+q)) 的有效比较。两稿均未把 complete components 的较强性质直接降到 active pool，也未把四标记边缘支配提升为未证明的 joint-history domination。

因此，本批不会把“三维临界 Ising 模型的非高斯共形标度极限”原始目标登记为解决，非高斯性、完整标度极限和共形结论所需的 O1–O5 仍保留原状。后续采用应引用 HR/FB 的具体公式、原律与源权，不以本审稿或 unit 排序替代那些尚缺的证明。

**最终登记：HR v2 通过；FB v2 通过；P24-I 通过；新有限诊断代码与实际结果的静态审读通过；原始 O1–O5 未闭合。** 审稿在以上冻结字节上成立。任何改变公式、假设、原律、来源作用或边界声明的后续修改都不自动包含在这个审稿中。
