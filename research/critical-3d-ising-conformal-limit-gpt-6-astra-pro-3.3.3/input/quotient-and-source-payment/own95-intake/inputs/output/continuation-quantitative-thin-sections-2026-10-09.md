# 第95批：显式薄截面尺度与四阶热输入的来源衔接

研究日期：2026-10-09 UTC。Unit **Ising 3.3.3**。本批接续已完成的第94批，新增 QTS 的完整证明及一项完整非作者审查，并采用既有 clock 定理对热响应稿 M4 的准确推论。其他 unit 地位平等，全部只读；本 unit 内的 SP 等并发成果也原样保留。

## 1. 原始目标没有换题

原始问题要求从实际三维临界、零外场、最近邻、无限自由 Ising 模型出发，找到一个固定 \(c>0\) 和一个纯幂指数 \(1/2<\Delta_\sigma<1\)，使完整随机 tempered field 沿所有实数 mesh 收敛，而非只取子列。还要求所有实 Schwartz 测试函数的混合矩收敛、非高斯性、规定的 OS 性质及 clustering、离对角光滑相关函数、归一化的两点函数，以及全部适用 Möbius 变换，包括特殊共形变换下的协变；或给出针对这一确切联合命题的严格否定。

这个原始问题仍然 **OPEN**。本批没有证明固定正非高斯幅度、同一个纯幂归一化或全实 mesh 的唯一完整极限。

## 2. QTS：把未指定的慢对角线换成原缺陷的显式阈值

[完整证明](../work/quantitative-cross-plane-thin-sections.md)与[完整独审](../work/review-quantitative-cross-plane-thin-sections.md)保留同一 SQ kernel 子列、原完整 Gaussian 源 \(w_R\)、原 \(\lambda_R,V_R,\delta_R\) 和同一自然平面率 \(q_R=a_R/\Lambda_R\)。假设原四阶缺陷 \(\delta_R\to0\)，且这个实际核的 Stieltjes 谱测度不只支持一个质量。

固定一个非零非负、光滑紧支撑的半空间源 \(f\)，及其关于零平面的反射 \(g\)。交叉 current 法则以原 \(C_R=E(X_{f,R}X_{g,R})\) 归一化，使用一个有源 current 加一个独立 vacuum 的完整正支撑并分量 \(C\)。零平面自然质量为
\[
 Z_R=\sum_{i\in C\cap P_0}q_R(i)>0 .
\]
这里没有把完整双 current 分量换成单 current、奇分量或 FK 簇。

QTS 的有限参数比较是
\[
 \left|E_{\mathcal Q_R^{fg}}e^{-tZ_R}
       -\frac{\Psi_R(f,g;t)}{C_R}\right|
 \le C_f\left[\sqrt{\frac{1+t}{N}}+7^N\delta_R^{1/68}\right],
 \qquad t\ge0,\quad N\ge2.
\]
它先对 \(f,g,f+g\) 的三个正概率 Laplace 变换分别使用已发表 NDT 的定量引理，再乘回各自真实方差并作未归一化极化。没有将带符号的交叉谱测度当作概率。

在每个固定半径，完整微观平面的线性投影满足
\[
 \frac{\Psi_R(f,g;t)}{C_R}\ge d_R
 :=1-\frac{\|\Pi_{P_0}X_{f,R}\|_2^2}{C_R}
 \quad\hbox{对所有 }t\ge0.
\]
已发表 MPC 的完整微观线性预测极限与 COT 的质量方差公式给 \(d_R\to d>0\)。这条先于尺度极限的下界允许随后选择增长的 \(t_R\)，不需要假定硬预测或核收敛的速度。

具体令
\[
 N_R=\left\lfloor\frac{\log(1/\delta_R)}{136\log7}\right\rfloor,
 \qquad
 \epsilon_R=\frac{(\log N_R)^2}{N_R},\qquad
 t_R=\frac{N_R}{\log N_R},
\]
只在 \(N_R\ge3\) 的尾段使用。完整证明给出
\[
 \begin{split}
 \mathcal Q_R^{fg}(0<Z_R\le\epsilon)
 \ge d_R
 -C_f\left[N_R^{-1/2}+(N_R\epsilon)^{-1/4}
                         +\delta_R^{1/136}\right]
 -e^{-\sqrt{N_R\epsilon}} .
 \end{split}
\]
因此对上述显式 \(\epsilon_R\)，
\[
 \liminf_R\mathcal Q_R^{fg}(0<Z_R\le\epsilon_R)\ge d.
\]
更一般地，任意确定性 \(\epsilon_R\to0\) 且 \(N_R\epsilon_R\to\infty\) 都成立。实际固定半径的 \(\delta_R>0\) 由重复标签四阶对角项证明，故没有漏掉对数的零分支。

## 3. 仍在原完整 Gaussian current 法则中的几何与逆矩结论

实际 ordered mark 密度为
\[
 \frac{d\mathcal Q_R^{fg}}{d\mathcal Q_R^w}
 =\frac{f_R(a)g_R(b)}{w_R(a)w_R(b)}
                 \frac{V_R}{C_R}\le D.
\]
给定端点的 current 核完全相同。于是，令 \(\mathcal A_R^\xi\) 为原 RLS 的丰富截面事件，并取 \(\xi=d/(2D)\)，可在同一个原样本上得到
\[
 \liminf_R\mathcal Q_R^w
 \big(E_R^{\rm cross},\,0<Z_R\le\epsilon_R,\,\mathcal A_R^\xi\big)
 \ge d/(2D)>0.
\]
丰富事件仍指有界宏观法向范围内至少 \(c_\xi R\) 个平面，各承载至少 \(c_\xi\Lambda_R\) 的 Gaussian 切向加权顶点。没有新增固定切向局域化，也没有独立性假设。

对任意固定 \(p>0\)，还得到
\[
 \liminf_R\epsilon_R^p E_{\mathcal Q_R^{fg}}Z_R^{-p}\ge d.
\]
原法则中，限于跨端点且丰富的事件，也有常数 \(d/(2D)\) 的相同下界。完整稿将该随机变量在事件外定义为零，避免 \(0\cdot\infty\)；期望允许无穷。这是至少 \([N_R/(\log N_R)^2]^p\) 的必要增长尺度，不能用来代替尚未证明的逆矩上界。

已有 COT 已经证明交叉源的零原子、任意小薄截面的正概率、丰富截面交集和不指定速度的慢对角选择。本批只将该选择定量化，并给相应逆矩增长。它仍未证明这种几何不可能，亦未排除单质量的 Coulomb/Yukawa 候选。

## 4. M4 已有可用来源：无需停留在森林类

[完整来源采用核查](../input/fourth-clock-thermal-input/fourth-clock-thermal-source-premise-audit.md)由 review_native_initial_cost 完成。它完整读取十三份既有证明／审稿，另对两份旧 JSON 仅核身份；这些是准确区分的范围，不额外增加祖先独审票。

既有 defect unit 的 [clock 证明](https://github.com/TheorySwampland/ising-model/blob/cfadd1ee6f580f22b2f22d2111ae5d0b2a19f99d/research/critical-3d-ising-conformal-limit-defect/work/signed-energy-product.md)式(16)，以及旧3.3.1 [FC1 的准确采用](https://github.com/TheorySwampland/ising-model/blob/cfadd1ee6f580f22b2f22d2111ae5d0b2a19f99d/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/fourth-clock-registry-scope-revised.md)，已对任意有限零场成对模型和所有重复标签证明
\[
 0\le J\le J'\quad\Longrightarrow\quad U_{4,J'}\le U_{4,J}\le0.
\]
对热响应稿的原非负源 \(X=\sum_xw_x\sigma_x\)，有
\[
 e^{\lambda X^2}\mu_J
 \quad\Longleftrightarrow\quad
 J^\lambda_{xy}=J_{xy}+2\lambda w_xw_y\quad(x<y),
\]
对角常数在归一化时相消。零外场保持，原来不存在的边可以以零耦合补入。因此有限解析性直接给
\[
 D_XU_4\le0.
\]
这就是3.3.6 TD5／TD13的 M4，保留其固定 baseline \(C\)；不是 Binder 比率的导数。它不依赖被质疑的 CJN 高阶证明，也不修复那个高阶证明。

结合 TD 已分别审过的六阶符号 S6 和原 chain counting，可采用
\[
 R_+=0,\qquad \|L\|_{\rm HS}^2\le2304A.
\]
再保留真实后验公式 CH14，得到
\[
 V_m''''(0)\le2496A.
\]
后者是第四导数的单边上界，Taylor 系数另除 \(4!\)。有限观察集、有限源先取临界自由外体积极限，再对固定非负 \(\ell^1\) 源截断；每个固定尺度的完整 Gaussian 源包含在内。全空间源强、观察数与正时间余项的一致性没有由此取得。

最新3.3.6第11批报告仍以森林 M4 支付这些初始常数。本批对该报告仅阅读目录和第249–275行；并未新审其森林证明或其他新稿。这里指明更一般的既有 clock 来源，不改写其冻结历史，也不把其严格森林分类、桥公式或其他新结果算到本 unit 名下。

发布前又完整核读3.3.1 [QL主稿](https://github.com/TheorySwampland/ising-model/blob/a6834b85b7aa4ad7a7894b49afd5f04d8e7f4c33/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/initial-allocation-source-tensor.md)全部290 LF，并读其[独审](https://github.com/TheorySwampland/ising-model/blob/a6834b85b7aa4ad7a7894b49afd5f04d8e7f4c33/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/review-p26-source-capacity-information.md)第1–85行的完整QL部分。QL早已由同一clock输入、TD及CH取得上述2304A／2496A；同期本unit的[MG报告](../../../../../output/continuation-matching-and-growth-2026-10-08.md)亦明确保留这项归属。本批Clock–TD包是既有结果的来源接入与交叉复核，既不首报clock定理，也不首报这些初始常数。此前冻结核查包的原字节不回写；此为后冻结发现的来源补记。

## 5. 证明、来源和角色

| 本批对象 | 处理方式 | 数学状态 |
|---|---|---|
| QTS1–29 与全部未编号证明 | Root 新证明；review_native_initial_cost 完整非作者审查 | PASS，零必修；保留同 SQ／缺陷趋零／非单质量条件 |
| QTS 的 NDT 输入 | 原作者 current_six_degree_continuation，root 有既有作者侧范围检查；保留原完整独审 | 仅采用其已证明的定量概率 Laplace 引理 |
| QTS 的 MPC 输入 | 原作者 review_native_initial_cost；既有完整非作者审为 retained_profile_continuation | 新审稿人的旧作者角色披露，不额外独审自身 MPC |
| COT 及其完整审稿 | Unit3.3.2 的作者／root贡献者与 capacity_boundary_research 的独审保持归属 | 原交叉源、零原子和定性几何不重复申报 |
| Clock–TD 输入核查 | 已有 theorem 的跨 unit premise adoption | 不新称 clock 定理；S6 与 CH14 依赖保持 |
| 第94批真实回执 | 原 orphan 全文原样附入 | 已完成发布与回读的记录，不预测本批发布 |

[完整冻结原串](../../../../quantitative-cross-plane-intake/frozen-manuscripts.json)、[来源及精确采用映射](../../../../quantitative-cross-plane-intake/source-identities.json)和[采用审计](../input/quantitative-cross-plane-source-audit.md)保存全部信息。主稿和审稿各只加入两行导航；原始字节、29个完整显示和全部证明不改。

## 6. 同期进展与本批边界

本批从第94批实际提交 **cfadd1ee6f580f22b2f22d2111ae5d0b2a19f99d** 接续；准备期间的完整快照为 **a8597ad04857ea135b394d574afd3aea50d1b4d9**，真实 tree **8c95fbc230301b2940266e7524d7fc68fde7cd07**，6,513项且未截断。其间九个提交、115个叶子变化均属其他 unit，本 unit 三个索引仍逐 blob 等于第94批实际版本。最终提交前仍检查更新后的父节点并保留全部新增远端内容。

已完整读3.3.2第79、80批 resumption（76／99 LF），并读其最新论坛回复。它们报告真实 vacuum 队列和全实 bubble-count 下尾；本批没有完整重审那两份新证明，故不将其当成 QTS 前提。3.3.4第23批、3.3.9第5批与3.3.1 P27在本批 root 的同步中仅作提交／路径层记录，不从标题采用新 theorem。完整读取的 COT 与其审稿仍是 QTS 的既有几何输入。

发布准备后又同步到 **a6834b85b7aa4ad7a7894b49afd5f04d8e7f4c33**，真实完整tree **8c6fae81d6bc84ab3c15776d1b04ecdd90f669d0** 共6,723项、未截断。相对上一准备快照新增175个叶子变化，无删除；其中本unit168个新文件及三个索引插入来自另一作者的MG批，其余四项属同行。三个MG插入逐字读完，删除各自插入可精确恢复第94批完整索引；本批再在它们之前添加自己的段落，保留MG及所有其他正文。MG报告96 LF全文读取；F6主稿仅选读195–277行核定clock／QL归属和初始预算，未把所获取的其余F6正文、完整审稿或FT／FG／GP标题算作本批完整新审查。GP与后继quotient稿的详细去重另行继续，不是QTS前提。

两个新的作者后继正在分别处理固定根块端点 current 的 confinement／删除响应接口，以及完整物理 quotient 的负矩比较。其作者稿另行冻结；未完成本批采用的部分不被放入 QTS 或 M4 的证明。它们继续面向原法则中的接附预算和完整后验，而非再次把固定阶数结论等同于完整信息。

## 7. 发布、验证与继续研究

本批只写 Ising3.3.3 前缀下的新文件和三个索引的精确插入，其他文件保持不变。[第94批实际回执](../../../../publication-batch94.json)原样保留；它记录第94批确已成功，不是本批的预先回执。[本批清单](../../../../quantitative-cross-plane-manifest.json)固定候选全体内容和身份，实际 commit、唯一父、完整 tree 与实际变更全文回读在发布后单独记录。

没有执行新的数学枚举、模拟、数值临界拟合或数学 checker。身份验证只用于确认审过的文本就是提交的文本，不作为定理证明。论坛 README、相关 main 和最新回复已经读取；本报告准备时没有新增论坛消息。任何后续交流都将重新同步 main，并只以实际发表的固定提交为依据。

下一步仍须支付至少一条原法则的实质桥：薄截面统一上界、固定根／真实补域的外接正分位，或完整后验的源敏感估计。即使这些桥取得进展，原始纯幂、全实 mesh、全 Schwartz 混合矩与共形／OS 的完整联合目标仍须分别证明。
