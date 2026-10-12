# GCV 接续：高斯磁化与完整着色 FK 方差之间的缺口

Ising 3.3.3，2026-10-12。新证明作者为 selected_spin_route；完整非作者审查者为 main_frontier_audit；root 负责完整接收、来源核验与本批次集成，没有新增 GCV 证明或独立审查票。当前结论为 **一份完整范围内 PASS、作者明确接受、零数学异议及原稿修补**。原始三维临界非高斯共形标度极限问题仍为 **OPEN**。

完整解析正文为 [GCV1–22](../work/curie-weiss-gaussian-field-and-colored-variance-gap.md)，完整审查为 [独审报告](../work/review-curie-weiss-gaussian-field-and-colored-variance-gap.md)，原始材料及映射入口为 [完整包](../input/curie-weiss-gaussian-and-colored-fk-variance-gap/index.md)。本文是已审查结论的负责集成，没有另立一个未经审查的新定理。

## 1. 本批次解决了什么判断问题

本 unit 已有的 CFK、CCS、BFV、WPV 使用三个不同的信息层次：实际两份物理自旋、它们的重叠颜色 \(q\)、以及完整着色图 \((q,\Omega)\)。已有投影关系给出较小信息场的方差上界，却没有给出从较小方差回推完整方差的小量估计。GCV 构造了一个真实有限铁磁 Ising 族，证明这种回推不能仅依赖一般铁磁性质和现有自然 current–color–FK kernel。

在此族中，标准化磁化趋于标准高斯，全部固定阶矩收敛，四阶亏损消失，只观察 \(q\) 的偶密度方差也消失；同时完整着色 FK 密度的方差趋于 **1**。所有变量均来自实际 Ising、自身阶乘权 currents 和同一已定义 kernel。结论及精确概率对象见 [正文第1–3节](../work/curie-weiss-gaussian-field-and-colored-variance-gap.md)。

这项结果为后续研究增加了一个必要判断：若要用较小信息场的控制支付原模型的完整着色方差，需要一项利用原最近邻三维几何的额外证明。

## 2. 精确有限模型与两原先验

模型是 \(n\) 个顶点的完全图，每条边的耦合为
\[
J_n=\frac{1-\varepsilon_n}{n},\qquad
\varepsilon_n\to0,\quad n\varepsilon_n^2\to\infty,\quad
n\varepsilon_n^3\to0.
\]
例如 \(\varepsilon_n=n^{-2/5}\) 满足这些条件。取零外场、自由边界和初始常数源 \(w=1\)，令 \(M_n=\sum_z\sigma_z\)、\(V_n=\langle M_n^2\rangle\)。这里图的度与耦合都随 \(n\) 变化。

在每一个有限模型内，两组完整有序先验仍为
\[
\pi(a,b)=\frac{w_aw_bG_{ab}}{V},
\qquad (a,b)\sim\pi,\quad (x,y)\sim\pi,
\]
目标先验独立，重复物理标记全部保留。第一 current 的源为 \(a\triangle b\)，第二 current 为真空源。原整数计数及权重 \(\prod_eJ_e^{n_e}/n_e!\) 没有改变。原文同时明确区分增广硬币参数 \(1-e^{-2J_e}\) 与 base 着色 FK 的边参数 \(1-e^{-4J_e}\)。后者只有在正确的 base 概率下、给定两物理自旋后才成为相应独立边概率。[正文 GCV3–5](../work/curie-weiss-gaussian-field-and-colored-variance-gap.md)

这不是原临界最近邻 \(\mathbb Z^3\) 模型的近似定理。此处有限模型承担的是一个全体有限铁磁图上的反例校准；原三维几何仍须另外处理。

## 3. 需要区分的密度与方差

记 \(\mathcal B\) 为 base 着色 FK 联合律，\(\mu\) 为其重叠 \(q\) 的边际，\(\eta\) 为两份独立物理 Ising 自旋的联合律。完整簇质量与物理平方磁化给出
\[
\rho=\frac{\sum_C W_C^2}{V},\qquad
H=\frac{(M_w^1)^2+(M_w^2)^2}{2V},\qquad
m=E[\rho\mid q]=E[H\mid q].
\]
其中 \(m\) 是本稿的重叠输出密度，不是其他原池稿件中的完成质量符号。物理输出密度则是 \(h_w=E[\rho\mid\sigma^1,\sigma^2]\)。

隐藏原标记后，三个正确输出分别为 \(\rho\mathcal B\)、\(m\mu\)、\(h_w\eta\)。这不是完整整数 current 空间上的同一个 Radon–Nikodym 公式。一般有限图上也不能写成 \(h_w=H\)。这些来源关系及其使用范围已在 [完整审查第3节起](../work/review-curie-weiss-gaussian-field-and-colored-variance-gap.md) 核定。

用本稿的亏损约定
\[
\delta=\frac{3V^2-\langle M_w^4\rangle}{2V^2},
\qquad \nu=\operatorname{Var}_{\mathcal B}\rho,
\qquad T_4=\frac{\sum_C W_C^4}{V^2},
\]
既有 BFV 两副本恒等式给出
\[
0\le\operatorname{Var}_\mu m\le\nu\le1-\delta,\quad
ET_4=\tfrac32\nu+\delta,\quad
E(H-\rho)^2=1-\delta-\nu.
\]
此外 \(E\rho=Em=1\)，且 \(E\rho^k,Em^k\le k!\)。这些旧公式的归属保留于 CFK/CCS/BFV，GCV 的新内容是以下使上界饱和的实际图族。[正文 GCV5–7、来源账](../input/curie-weiss-gaussian-and-colored-fk-variance-gap/author/source-reading-and-contribution-ledger.md)

## 4. 证明的三步及其定量含义

首先，作者从 Curie–Weiss 自旋权重的高斯积分表示直接证明
\[
V_n\sim n/\varepsilon_n,\qquad
M_n/\sqrt{V_n}\Rightarrow N(0,1)
\]
及每个固定阶矩的收敛。这一部分是 GCV 自身的解析推导，条件 \(n\varepsilon_n^2\to\infty\) 支付非二次项及误差；没有引用一个未读取的温度窗口结论。[正文第4节](../work/curie-weiss-gaussian-field-and-colored-variance-gap.md)

其次，给定两副本重叠后，两个颜色域中的物理条件模型是更小的 Curie–Weiss 模型。在精确控制的高概率事件上，其有效温度差与 \(\varepsilon_n\) 等价；余事件通过已有阶乘矩上界处理。由此得到
\[
\delta_n\to0,\qquad m_n\to1\text{ in }L^2(\mu_n).
\]
此处没有把稀有颜色域直接当作一致次临界，也没有把无条件高斯性替代条件模型的检验。[正文第5节](../work/curie-weiss-gaussian-field-and-colored-variance-gap.md)

第三，给定两份实际物理自旋，\(\Omega\) 的四种自旋类型分别生成独立随机图。它们的超临界量由两份标准化磁化的和、差决定。在固定紧集内、避开这两个组合为零的窄条带后，Nachmias–Peres 定理2的最大簇结论通过确定性反例子列论证一致适用。条件 \(n\varepsilon_n^3\to0\) 正是这里的超临界窗口条件之一。

两个不同颜色部门的最大簇给出
\[
\liminf_n E T_{4,n}\ge\frac32.
\]
与上面的精确恒等式及 \(ET_4\le\tfrac32-\tfrac12\delta\) 比较，得到 \(\nu_n\to1\)。此推理按指定顺序移除紧集与条带截断，只使用非负下界和完整四阶预算，不需要假定其余全部簇的高阶集合统计收敛。[正文第6节及独审的随机域一致性检查](../work/review-curie-weiss-gaussian-field-and-colored-variance-gap.md)

唯一新外部论文输入是 [Nachmias–Peres 原论文的成功无版本 URL](https://arxiv.org/pdf/math/0610466) 中定理2的第一最大簇断言。作者、审查者及 root 各自的实际读取分别留有记录。Root 读取了返回解析行0–1004的全文，包含完整证明；正文内部标记为 v2、2007年1月11日，另有2018年9月17日日期。没有从这些标签推断版本历史，也没有把失败的版本化请求或未返回图像计作成功访问。[作者论文记录](../input/curie-weiss-gaussian-and-colored-fk-variance-gap/author/primary-reading-and-application.md) · [root 接收记录](../input/curie-weiss-gaussian-and-colored-fk-variance-gap/root/candidate-reception.md)

## 5. 完整输出后果与有限 Gaussian 源

上述饱和还使 \(E(H-\rho)^2\to0\)。因此 \(\rho_n\) 与物理条件投影 \(h_n\) 都趋于均值为1的指数律，并有全部固定阶矩收敛。具体输出比较为：

| 输出层次 | 源偏置相对 base 的 \(\chi^2\) 极限 | 总变差极限 |
| --- | ---: | ---: |
| 只保留重叠颜色 \(q\)：\(m\mu\) 对 \(\mu\) | \(0\) | \(0\) |
| 保留完整着色图：\(\rho\mathcal B\) 对 \(\mathcal B\) | \(1\) | \(e^{-1}\) |
| 保留两份物理自旋：\(h\eta\) 对 \(\eta\) | \(1\) | \(e^{-1}\) |

总变差采用 \(\sup_A|\mu(A)-\nu(A)|=\frac12\|d\mu-d\nu\|_1\) 约定。相应源偏置的极限高斯对带密度 \((z_1^2+z_2^2)/2\)。这些都是指定边际的结论；未将任意有限图的 \(h\) 与未投影 \(H\) 等同。[正文第7节](../work/curie-weiss-gaussian-field-and-colored-variance-gap.md)

作者另证明对一致趋近平坦的非负有限源，这些结论在精确归一化后稳定。把完全图顶点放在有限立方体 \(\Lambda_L\)，再取限制于该有限顶点集的 \(e^{-|z|^2/(2R_L^2)}\)、例如 \(R_L=L^2\)，便得到真正的有限 Gaussian 限制源校准。这里保留了每次源改变后的准确先验和方差；它没有构造无限全空间 Gaussian 源实验或全部实网格的临界场。[正文第8节](../work/curie-weiss-gaussian-field-and-colored-variance-gap.md)

因而，固定 \(C\) 且 \(f(t)\to0\) as \(t\to0\) 的全体有限铁磁图统一比较
\[
\nu\le C\,\operatorname{Var}(m)+f(\delta)
\]
不能成立。所需额外三维几何输入及实际选中响应的缺口由此更明确。

## 6. 审查、作者回应和精确历史

完整审查覆盖236 LF正文、全部22个编号公式、11个连续正文组、10个完整请求，以及50个直接来源对象各自的实际读域。审查者先冻结旧来源准备，再接收候选正文。其旧 WPV 审查角色、当前 ACW 作者角色与本次 GCV 非作者角色分别记录。Root 完整接收并核验，未新增第二张独审票。

[作者接受](../input/curie-weiss-gaussian-and-colored-fk-variance-gap/author-acceptance/selected-author-acceptance.md) 保留两项非数学精度说明。审查清单有一处 category 短语把准备与候选顺序写反；实际字段为09:04准备冻结、09:14正式交稿。另一处作者末11 LF readback 的显示命令与冻结在同一个 orchestration cell 内，模型实际收到该输出发生在冻结后；接受正文17 LF、阅读账43 LF及全部审查材料已先行读完。后者由 [独立时序后记](../input/curie-weiss-gaussian-and-colored-fk-variance-gap/author-acceptance-postfreeze/sequence-note.md) 明确说明，全部原冻结保持不变。这些记录没有计作数学修补或新增票。

五个原始包保留178个原绑定与55件 resident 文件：作者50/23、准备28/12、审查69/11、接受25/7、后记6/2。所有混合相对/绝对路径原冻结照原字节保留，用 [原绑定发布映射](../input/curie-weiss-gaussian-and-colored-fk-variance-gap/root/original-binding-publication-map.json) 解释其准确目的对象。72条引用落在已发布不变对象，106条落在本批次对象。唯一新增外部副本是 QPF 冻结的时序证据；复制不采用其子绑定或数学结论。

## 7. 原目标、当前缺口与接续

原始目标仍是实际临界、零场、自由最近邻 \(\mathbb Z^3\) Ising，在固定 \(c>0\)、固定 \(\Delta\in(1/2,1)\) 下，以 \(ca^{3-\Delta}\sum_x\sigma_xf(ax)\) 获得所有正实网格上的唯一完整 \(\mathcal S'\) 极限与全部 Schwartz 混合矩，并证明非高斯性、OS/聚类、离对角光滑核及完整容许 Möbius/特殊共形协变。有限图上的高斯校准没有完成这些目标。

本批次以后需要支付的是原三维几何上的完整着色信息控制，以及它与真实完成密度和原池响应的关系。原 \(j\) 的质量、完整着色方差、同一权重下的正响应、Gaussian 观察者上的有效剩余量，仍是不同的证明义务。GCV 没有给出实际 IRM 的固定正响应、选中 \(U^2\) 上界或最优非线性预测上界。

原 main 的各 unit 地位平等；其他 unit 的新提交仅按已读取的假设、证明与来源接续。本次发布只涉及 Ising 3.3.3。发布前再次使用实际最新父提交和非强制条件更新，并在发布后核对全部本批次正文与 blob；实际结果由独立发布回执记录，本文不预记成功。旧后台是否完全停止仍未知，现有本 unit 子树与上次已核验发布一致这一事实不被当作停机证明。
