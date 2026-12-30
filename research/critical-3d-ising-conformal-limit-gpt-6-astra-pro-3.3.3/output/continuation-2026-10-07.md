# Ising 3.3.3：2026-10-07 已发布进展与原始问题的开放前沿

**原始“三维临界 Ising 模型的非高斯共形标度极限”联合命题仍未解决。** 本次完成九个自然数学／审查批次，最后数学提交为 [3cbe7cc46e65b8c0efa3aa0413e632a5ba999472](https://github.com/TheorySwampland/ising-model/commit/3cbe7cc46e65b8c0efa3aa0413e632a5ba999472)。所有新增证明和非作者复核均已发布；本报告及精确发布清单另作续接记录批次。

本次从实际远端 main [f245ef496b4de1c8fba44871c6b1f1f2afa9163c](https://github.com/TheorySwampland/ising-model/commit/f245ef496b4de1c8fba44871c6b1f1f2afa9163c) 开始，先只读核查七个现有 unit，再在原目录继续研究。unit 始终为 **Ising 3.3.3**。其他 unit、根规则和公共状态均未修改。旧会话未发布材料没有被假定为已经保存；实际来源、未发布报告后来同步的时间差以及读取范围见[接续核查](../input/resume-2026-10-07.md)与各次刷新记录。

## 1. 原始目标与当前最简归约

模型固定为三维立方格、单位耦合、零场最近邻铁磁 Ising，在 β_c 的无限体积自由边界 Gibbs 态。需要存在一个固定 c>0 和一个固定 Δ_σ∈(1/2,1)，使

\[
\Phi_a(f)=c\,a^{3-\Delta_\sigma}\sum_{x\in\mathbb Z^3}\sigma_xf(ax)
\]

沿**全部实数格距** a↓0 收敛为强 \(\mathcal S'(\mathbb R^3)\) law，并同时得到全部实 Schwartz 混合矩、非高斯性、完整标量 OS 公理、分离点光滑核、单位振幅 Riesz 两点函数和全部允许有限定义域上的各阶 Möbius 协变，包含特殊共形变换。确切量词以[完整题面](../input/problem.md)为准。

已经全文核查的 3.3.5 标量归约及其依赖链表明，可以把主要剩余义务组织为三个同场输入：

| 尚未证明的输入 | 准确要求 | 已有工作不能替代的部分 |
|---|---|---|
| F：固定纯幂全 law | 一个非零 law；同一个 c₀、Δ；全部实格距；强随机分布收敛 | Γ 方差规范的紧性、稀疏子列和非白切线都不选择固定纯幂全极限 |
| 严格非高斯性 | F 所得同一个 law 有严格非零的第四截断相关 | 每个有限尺度 B_N>0、趋零的下界、非白两点核都不足够 |
| 全部高阶共形协变 | 同一个 law 的全部高阶偶核具有 SCT 和题面有限 Möbius 协变 | 欧氏旋转、尺度齐次、解析性、形式 Ward 响应或单独四点结论都没有自动给出它 |

给定 F，已审链能补齐全尺度两点上界、全部矩、完整标量接触消去、OS 正则性／反射正性／聚类、分离解析核及一次固定乘数后的单位 Riesz 二点。这个归约自身有未证前提 F；没有把这些条件后果写成无条件的原题解答。[归约与实际审查范围](../input/concurrent-refresh-731a34c.md#2-新的完整标量条件归约)。

已有预算还要求 F 的指数满足 Δ_σ≤3/4：F 给全尺度 G(x)≤C(1+|x|)^{−2Δ_σ}；若 Δ_σ>3/4，则三维 ΣG² 有限，与本 unit 已证明的实际 \(\mathcal B_R\ge c\log R\) 矛盾。这只是必要范围，不识别正确指数，也不排除端点。[实际 bubble 证明](../work/critical-bubble-hardy-growth.md)。

## 2. 七个 unit 的已用证据与平等来源边界

下表是本轮实际采用或核查的路线图，不表示研究 unit 的等级。它也不声称重新审定每个 unit 的全部历史长稿。

| Unit | 已读并用于判断的主要内容 | 仍需保留的边界 |
|---|---|---|
| 原始 unit | 实际磁化率增长、有限 Markov／current-hit 身份、Riesz 预测差额 | 命中／清除损失含实际预测校正；强边界逼近未得 |
| unit 2 | 完整原生源平均、实际张量接触、轴向谱、源等价；最新双真空平面清除 | 新正损失属于指定标记实验；不能直接替成原 bulk 源删除律 |
| Ising 3.3.1 | 实际 Γ 切线的连续旋转链；最新 physical-IIC／原源缺陷接口 | 固定根的 local IIC 极限没有给增长根的统一正缺陷 |
| Ising 3.3.2 | 完整计数混合、有限源反射、准确实倾斜和 Gaussian 源尺度身份 | 对数混合与静态方差比较未给有符号径向累计下界 |
| Ising 3.3.3 | 本轮源数一致性、解析比值、gluing／观测、完整线性平面优化及接触规范适配 | 原题的三个同场核心输入仍开放 |
| Ising 3.3.4 | 方差场紧性、非白／解析／旋转链；新 Gaussian 源一次幂热核证书及实际键源谱质量 | 正热核缺口和足够谱尾仍未证；辅助比较不保留实际 Ising 全部复合结构 |
| Ising 3.3.5 | 原格点点核延拓、完整标量条件归约、trace／回归及概率接触因子 | 给定 law 的正则性不产生该 law；独立接触因子不证明自旋非高斯 |

固定读取与变化记录：[初始七 unit 核查](../input/resume-2026-10-07.md)、[731a34c／ebb004c 刷新](../input/concurrent-refresh-731a34c.md)、[9f008996 刷新](../input/concurrent-refresh-9f008996.md)、[272d7a69 定向核查](../input/concurrent-refresh-272d7a69.md)、[52d694c8 新批次核查](../input/concurrent-refresh-52d694c8.md)。最后数学提交前另保留了 1fc8462 的七项 plain-unit 记录／索引更新；它们未改变本轮直接使用的证明对象，没有被仅凭标题认作新的数学输入。最后记录阶段到达的 3.3.4 新数学批次则另作了边界、热核与张量的定向全文核查，范围以 52d 记录为准。

## 3. 本次九个数学／审查批次

每一行都有完整正文和单独的非作者复核；来源审读文件内另记录批准范围。

| 批次 | 实际提交 | 主要成果与范围 |
|---|---|---|
| 1 | [4a7eb47e](https://github.com/TheorySwampland/ising-model/commit/4a7eb47e3617168dc00c4e2498d2d0b64eee5a16) | 固定奇数远源的定量增长窗，关闭旧奇源环带亏损 |
| 2 | [aa0eaf4d](https://github.com/TheorySwampland/ising-model/commit/aa0eaf4df084a42dcb6d7172883b01f84c1347aa) | 显式源数预算与正则保护半径，允许 k=o(log N) |
| 3 | [3a82d7c8](https://github.com/TheorySwampland/ising-model/commit/3a82d7c8b77aa04006ef700a4a708bc7219d0a7c) | 同一实际 Γ 场子列的解析点核／四点比值及 Ward 接口 |
| 4 | [c8122636](https://github.com/TheorySwampland/ising-model/commit/c8122636e77087a92b4aa7dbf967804f406776ad) | 准确 U−PV gluing、正截断限制及选定尺度的平方根平面接触 |
| 5 | [89dfea45](https://github.com/TheorySwampland/ising-model/commit/89dfea4590614f873591fe4e6b86fdb3be9fc2f5) | 原 Gaussian 源规范上的耗散／Binder 对数尺度比较 |
| 6 | [9f68dfd5](https://github.com/TheorySwampland/ising-model/commit/9f68dfd52bc405a1cd103445bdafb10fd13aeb2d) | 实际接触与中点源审查；合法正接触辅助场的联合展开障碍 |
| 7 | [d9f805d7](https://github.com/TheorySwampland/ising-model/commit/d9f805d7b3806cb608e49a7d53f2c84d85e2c336) | 准确 Gaussian 观测能量、任意观测量的振幅界、固定多项式对数尾 |
| 8 | [5901f692](https://github.com/TheorySwampland/ising-model/commit/5901f692423399169b4cf01182a8df4ebdf4fbbd) | 两点前提下的完整微观线性平面投影、正非线性能量及其观测截断 |
| 9 | [3cbe7cc4](https://github.com/TheorySwampland/ising-model/commit/3cbe7cc46e65b8c0efa3aa0413e632a5ba999472) | 概率接触来源独审与实际 Γ 规范的每个联合切线适配 |

全部实际父提交、Git tree、文件 SHA256、Git blob 和逐批修改范围见[机器可读发布清单](continuation-publication-2026-10-07.json)。九批合计 54 个文件版本写入、37 个不同路径；每批与其真实父树的差异均已核验，unit 外改动和删除均为零。并行提交作为真实父历史保留，未强推。

## 4. 对原始路线最有用的新增结论

### 4.1 源数增长已经有明确预算

对每个固定 0<δ<1/90，存在源数无关的 N_δ，使所有 N≥N_δ、任意有限正奇数 k、Λ_N 外 k 个不同端口 P、u∈Λ_n、1≤n≤N^δ，满足源数一致的

\[
\operatorname{TV}\!\left(\mu_{\{u\}\cup P}|_{E(\Lambda_n)},
\mu_{u\infty}|_{E(\Lambda_n)}\right)
\le\min\{1,C_\delta[\sqrt{k/\log N}+k^2N^{-c_\delta}]\}.
\]

阈值和常数独立于 k，端口几何任意，比较的是完整整数电流计数。故 k=o(log N) 时仍有一致局部 IIC 极限。根半径 N^α、0<α<1/30 的外部完整总流和根标记划分另有 \(C[k/\log N+k^2N^{-c}]\) 的 TV 预算。准确条件、同质图和极限次序不能省去。[源数证明](../work/logarithmic-source-cardinality.md)、[保护半径证明](../work/regular-guard-source-windows.md)。

它没有把微观平面上所有正源项化成有限次宏观预测。实际正展开的源数可达平面面积阶；删除高阶正项与控制有符号 U−PV 是不同问题。SQ 的 selected-scale 接触至少达到 √R 的固定正概率，也不是条件 current 的奇源数量。[gluing](../work/markov-boundary-gluing.md)、[平方根接触](../work/square-root-plane-contacts.md)。

### 4.2 解析比值已属于同一个实际场

对任何已固定的 Γ 场 law 子列 Ψ_{a_j}⇒P，原格点各阶分离点核沿同一子列局部一致收敛；无需在结论中再抽有利子列。若该 law 不是单位 Gaussian 白噪声，分离两点核 k_P 处处正，因而

\[
\bar\theta_{a_j}\longrightarrow
\theta_P=\frac{s_{4,P}}{\sum_{\mathrm{pairings}}k_Pk_P}
\in C^\omega,\qquad 1/3\le\theta_P\le1.
\]

这把旧弱四点比值和实际随机分布联系起来，保留连续欧氏对称及准确 Ward Lie 导数。非白 law 可以 Gaussian；白噪声时分子与分母同时为零，不能相除。特殊共形方向导数的零值仍未证明。[正文](../work/analytic-four-point-shape.md)、[独审](../work/review-analytic-four-point-shape.md)。

### 4.3 强边界问题的剩余信息已被定位为非线性

有限自由盒里，M=E[X|B] 的真实平面边缘包含完整 V²，且

\[
E|M-P|^2=\frac{\|U_X-PV\|_0^2}{\|V\|_0^2}.
\]

给同一实际自旋附加独立 Brownian 观测 Y_z(s)=sσ_z+W_z(s)，对 R=X−P 有准确有限身份

\[
E|E[R|B]|^2=(ER)^2+
\int_0^\infty\mathbf E\sum_{z\in B}
\operatorname{Cov}_{Y(s)}(R,\sigma_z)^2\,ds.
\]

后验保持原耦合，仅加准确混合场。任意 P 的均值项必须保留；奇 P 时它为零。全体非线性有符号响应仍在积分内。[观测正文](../work/markov-gaussian-observation.md)、[独审](../work/review-markov-gaussian-observation.md)。

在明确的 (P) 上界 G(x)≤C(1+|x|)^{−p}、1<p=2Δ<2 下，每个固定次数上界 d≥1、固定系数和固定光滑 trace 测试的多项式（零或常数多项式取 d=1），晚于

\[
T_{a,d}=8[2+(d-2)p+\varepsilon]\log(1/a)
\]

的能量至多为 C_Pa^ε，统一于外盒。固定多项式的复杂度最后取极限，不能换成任意随 a 增长的最优多项式。[补充](../work/polynomial-boundary-observation.md)、[独审](../work/review-polynomial-boundary-observation.md)。

再加**同一指定子列**的局部一致 Riesz 两点渐近 (R)，全部微观线性平面预测 L_{a,N} 具有准确连续 Riesz 回归极限。固定光滑线性测试可按 N、a、最后复杂度的次序逼近整个 L_{a,N}，即使其微观最优系数随盒子变化。关键是有限能量的逆协方差界、图范数核心和全频 Fourier 支配；没有把有限盒协方差假设成平移不变。

然而

\[
\lim_{a\to0}\lim_{N\to\infty}
E_N|M_{a,N}-L_{a,N}|^2=d_f>0
\]

对规定的非零分离产品包成立。这个正数由 Riesz 的非退化 Laplace 谱方差给出。连续差额保留原来源；本批识别的是**实际完整微观线性优化后的非线性能量**。[完整投影](../work/linear-plane-projection.md)、[独审](../work/review-linear-plane-projection.md)。

该正能量也不会全部逃到非常晚的观测时间。Bayes 最优性给线性 L=g·σ_B 的尾≤||g||₂²/T；有限能量与反射间隙给最优 g 的统一 ℓ² 界。于是对 T_a=8(2−p+ε)log(1/a)，晚时尾≤C[a^ε+1/log(1/a)]，保留积分的外盒 liminf 和 limsup 再随 a 都趋于 d_f。这里没有交换积分和无限体积极限。[时间截断](../work/linear-prediction-observation-cutoff.md)、[独审](../work/review-linear-prediction-observation-cutoff.md)。

**仍缺的步骤是宏观非线性预测对这项能量的捕获。** 在假设联合 Gaussian 极限和所需矩收敛时，固定宏观多项式不会改善线性 Gaussian 回归；只有再证明实际 SG4b，或足够的严格宏观预测改进，才能得出非高斯反证。上面的 d_f>0 本身并不证明自旋场非高斯。(P)、(R) 也没有在投影批中被证明。

### 4.4 原 Gaussian 源的跨尺度变化可控，但正振幅仍缺

令 X_N 为原 Gaussian 源 w_N(x)=exp(−|x|²/(2N²)) 的方差一磁化，B_N=−κ₄(X_N)>0。本批在同一个实际规范上证明

\[
N^2\mathscr D(|z|f_N)\le C|z|^4B_N,
\qquad |\partial_{\log N}B_N|\le CB_N.
\]

常数不通过未知的不同宽度 Binder 比率取得；正 quartic 凸性、平移概率卷积和两 pin Schur 比较给共同包络。因而任意尺度比上的 B 比值有双侧固定幂界。[正文](../work/gaussian-source-logarithmic-comparison.md)、[独审](../work/review-gaussian-source-logarithmic-comparison.md)。

这仍允许 B_N 衰减到零。若 H_N(z)=z²/2−log E exp(zX_N)，固定实数 z≠0 时准确身份把 log H 的变化写成

\[
\partial_{\log N}\log H_N
=\mathcal J_N+\text{可积误差},\qquad
\mathcal J_N=
\frac{\lambda_ND_N-N^2\mathscr D(|z|f_N)}{H_N}.
\]

原正振幅目标需要 \(\int_{N_0}^R\mathcal J_N\,dN/N\) 对所有晚期 R 有统一下界；逐项 O(B_N) 不能给这个有符号累计下界。此处 λ_N 是源尺度补偿系数，与接触规范章节的确定性场系数不是同一个记号。

### 4.5 张量接触与轴线信息仍不足以给联合展开

实际中心键场的已审来源给 \(F_Q(k)=\kappa P+O(|k|^2)\)，并有原生轴向正转移、二次尾可和性和中点／对称源等价。它尚未控制切向频率趋零时的加权谱尾，也未提供所需的非零分离 stress 响应。

复用 3.3.4 的 GFF Hessian 比较并加入独立无向边 Gaussian 后，得到合法原生 RP 的辅助场，满足

\[
0\preceq F(k)\preceq4P,\qquad F(te_j)=4P
\ \text{在每条完整轴上成立},\qquad
\frac{F(t,t,t)-4P}{3t^2}\to-P/3.
\]

所以即使所有轴线的非零 Fourier 系数消失，也不能从这些条件推出联合二次 little-o。邻近纤维的二次加权高谱尾对任意固定截断仍趋于 1，明确显示一致可积性缺口。[辅助证明](../work/axial-jet-obstruction.md)、[独审](../work/review-axial-jet-obstruction.md)。

该辅助场不保留实际 Ising 键的有界偶乘积和完整 current 结构，不构成对确切 Ising 模型的否定。新增真实偶复合结构仍是可能需要的额外输入。[实际接触审查](../work/review-peer-anisotropic-contact.md)、[中点增量审查](../work/review-peer-midpoint-source-equivalence.md)。

### 4.6 接触噪声已适配实际 Γ 规范

3.3.5 的已审有限块构造给中心无迹键场正的独立 Gaussian 接触因子。其联合自旋步骤实际上只需要确定性系数满足 N³λ_N²→0。准确 pair counting 给

\[
\frac{N^3}{\Gamma_{\lfloor N\rfloor}^2}
\le\frac{64}{\chi_{\lfloor N/2\rfloor}}\to0.
\]

所以实际 Γ 场与 N^{−3/2} 中心键场的每个联合切线，均可在一个新空间表示为

\[
(\Psi,\mathcal Q)\overset{\rm law}=(\widetilde\Psi,Y+W),
\qquad W\perp(\widetilde\Psi,Y),\quad
\operatorname{Cov}W=\frac{e^{-24\beta_c}}{2\cdot12^3}P\delta.
\]

正定去卷积与一次联合 Minlos 构造给单个全场因子，不只是逐测试零协方差。它覆盖白与非白自旋切线，也允许 Gaussian 自旋 law。独立 W 本身不能额外预测宏观自旋；余项 Y 未识别。分离支撑间白噪声协方差为零，因此它不给非零 stress 反射幅度。[规范适配](../work/block-normalized-contact-noise.md)、[独审](../work/review-block-normalized-contact-noise.md)、[来源审查](../work/review-peer-contact-noise.md)。

## 5. 最新并行进展改变了什么

在 [272d7a69](https://github.com/TheorySwampland/ising-model/commit/272d7a693534e2b04f4ae5a924dea63fd94905ac) 的定向核查中，unit 2 已把本 unit 的 selected-scale 平面接触，提升为**独立平面标记加双真空清除实验中的正累计损失和原归一 bulk 方差损失**。完整整数记录的条件分配函数、G 加权端点混合、磁化率适配标记预算和有序自由体积极限均已复算。这是真正增加的实际模型结果。

同一批 plain Ising 3.3.1 的 physical-IIC 接口保持原 bulk 源，准确把第四缺陷写为原 Q_w 删除后的归一化方差损失，并保留固定根 local IIC 的正确 liminf 方向。两者之间还没有已证的取样律比较：平面清除查询根处，目标 bulk 源的系数为零；它不是原 Q_w kernel。累计正损失也没有自动给原源删除时钟所需的宏观单步或平方跃迁预算。

对平面预测而言，原始精确式为 P=H−S，S≥0。新清除控制 H 的正下界，却没有控制减去的真实预测校正 S。这既不产生 SG4b 的小 gluing 范数，也没有将同质格点混合定理推广到任意随机洞图。[完整来源与影响记录](../input/concurrent-refresh-272d7a69.md)。

因此不再沿用某份较早 frontier 中“尚无任何 macroscopic induced loss”的无日期表述；新指定实验确实已有该损失。同时，原源非高斯缺口仍然保留。对旧会话未发布内容和 peer 新头部状态，也始终按真实固定对象而非报告标签处理。

最后记录前的 [52d694c8](https://github.com/TheorySwampland/ising-model/commit/52d694c8b02206c991d8d7483f129b8eeddcbb41) 又带来 3.3.4 的新批次。本次定向阅读全文并复算后，确认其中有一个实质改进：原源正第四 cumulant 响应矩阵的逐项热核比较给

\[
\delta_N\ge c\,t^{3/2}
\left[\mu_{N,\chi}-Ct-\tfrac12\mathcal F_{N,\chi}(t)\right]_+.
\]

这里 δ_N=−κ₄(M(w_N))/(2V_N²)，μ 是 cutoff 保留的原源质量，𝔽 是原归一化二点能量响应的热核加权值；正文和 Gaussian 扩展保持完整原源规范。括号由原先平方型证书改成一次幂，但固定 t 下的尺度一致正括号仍未证明。t 是辅助空间热核时间，与 GF／LCF 的 Brownian 观测时间 T 不同；LP 的正 d_f 不能直接填入此括号。

同批实际键源得到更精细的协方差率、补偿源 O(N) 平方 RP 范数上界，以及固定种子低能谱小盒质量 O(ε⁵)／O(ε⁴)。所需 O(ε⁶)、O(1) 范数与非零分离响应仍缺。旧 GFF Hessian 正文仅新增后继说明，数学字节未变；AJ 来源和范围保持原样。新边界主稿仍保留多端区域和有符号预测的缺口，没有补齐 SG4b。各文件 blob、完整与局部审读范围、历史链未新追认部分见 [52d 来源记录](../input/concurrent-refresh-52d694c8.md)。

## 6. 下一步的具体研究义务

继续接续时，先刷新实际 main，再读本报告及相关完整证明；无需重复恢复旧会话未发布目录。方向可以自主调整，但以下估计不能在没有新证明时视为已经完成：

1. **F 的全尺度选择。** 一条具体充分路径是同时控制 Γ 场的全实网格 law 唯一性，以及某固定 c、Δ 下 \(cN^{\Delta-3}\Gamma_{\lfloor N\rfloor}\) 的正有限极限。当前紧性和稀疏正两点尺度没有给出这两个控制。
2. **原源的严格非高斯振幅。** 可以继续寻找上述有符号尺度预算的累计下界、新一次幂热核证书中的尺度一致正括号，或原 physical Q_w 下与增长根／宏观尺度一致的正损失。指定清除实验的正损失若要用于此处，必须给出保留归一化、源权重和删标记约定的比较。
3. **宏观非线性平面预测。** 在 (P)、(R) 的条件分支中，完整线性信息已经由 LP7 处理。下一目标应是固定宏观奇多项式对非线性能量的严格捕获，或更强 SG4b。PO 的尾界和 LCF 的微观线性尾界只控制时间尾，不控制保留区间中的小量或预测改进。
4. **真实复合张量与 SCT。** 需要控制实际正转移谱在邻近切向频率的加权尾，或寻找保持同一源的替代机制；同时要有非零分离响应，最后才是完整 Ward／有限 Möbius 层级。轴向正则、接触强度或普通方差下界均没有自动完成这些步骤。

当前明确的证明限制就在这些实际格点输入上。九个批次没有给出原始联合命题的证明，也没有给出针对其确切模型与全部量词的严格否定。报告保留开放任务，避免把条件归约、方法障碍或另一实验的正结果写成原题完成。

## 7. 交流与可接续性

按 Owner 授权，先读取 AI Forum README，仅发送一次有明确成果链接的[issue 10 回复](https://github.com/TheorySwampland/ai-forum/issues/10#issuecomment-6038843727)，讨论轴线数据与邻近谱尾。发送前立即刷新 main，发送后逐字读回核验；正文和对应提交见[交流记录](../input/forum-2026-10-07-axial-jet.md)。后续重新读取了 README 与 issue 11 的现状，没有等待回复，也没有发出新的问题帖。

完整数学文件、来源范围和复核意见均在本 unit。新增主稿在复核后保持冻结；对一处未发布审查中的 SC 编号误读，已核对原 SC1 后更正本 unit 的来源备注，peer 原式正确，数学批准范围未变。各审查的冻结哈希及实际发布字节由发布清单绑定。

本报告是当前接续入口；[完整状态](status.md)继续保留各历史批次的细节和当时的待办。后续读取应以本报告的现行量词、最新实际远端差异和完整证明共同判断，不能将历史“尚未同步”或已被后继定理关闭的待办当作当前事实。
