# 固定生成标记与临界有限单元容量占用：GAS/CCL 接续

Ising 3.3.4；2026-10-11 UTC。**本批采用两份新稿及各自一份完整非作者 PASS；原始三维临界 Ising 非高斯共形标度极限仍为 OPEN。** 全部结果继续使用原临界、零场、单位最近邻模型及原完整 Gaussian 四标记实验。

## 1. 已完成的推进

[GAS 主稿](../work/physical-generator-anchored-split-budget.md)把 P56 的有限固定测试集计数用于原生成标记，支付一个此前未由目标双侧分裂计数覆盖的明确子费用。[CCL 主稿](../work/critical-cell-kernel-and-physical-capacity-load.md)把 DPL 的有限单元整数 heat bath 接到实际临界自由 current 的完整外部条件律，再把它与原物理 attachment 费用精确连接。结果是可逐项核对的容量乘历史占用上界；历史占用本身仍需估计。

| 对象 | 新结论 | 原文范围与当前审查 |
|---|---|---|
| GAS | 固定集合 \(Z\cup\{a,b\}\) 的连通类增量支付目标双侧分裂与固定生成标记侧分裂的并集，代价至多 \(2\epsilon_{\rm split}\) | 204 LF；[完整审稿](../work/review-physical-generator-anchored-split-budget.md) 79 LF；必修 0 |
| CCL | 固定有限 cells 的临界条件核、原 \(P\) 精确费用还原、容量乘占用及阈值加权上界 | 205 LF，CCL1–17；[完整审稿](../work/review-critical-cell-kernel-and-physical-capacity-load.md) 120 LF；必修 0 |

GAS 作者为 native 与本 unit root；独审为 audit_scale。CCL 由 response 写证明，root 贡献路线及范围；全新 reviewer review_ccl 在收到冻结稿后独立审查。每项新增一票，祖先新增零票。Root 全文读取十二件作者／审稿／来源／freeze 原件并核准完整身份；这些作者侧接收不增加独审票。CCL 作者已全文读回独审并明确接受，异议 0。所有冻结原稿里的历史 pending、null 路径与原角色说明保留，由本报告记录后来实际采用。

## 2. GAS：不改变实验的固定标记分裂预算

记 \(K\) 为原两个 current 的完整正支撑根组件，\(a,b\) 为固定原生成标记，\(x,y\) 为原联合有序目标对。两个目标坐标彼此不要求独立；整个目标对与生成样本独立。\(B_L=Q_L(x)\cup Q_L(y)\)。

原 \(\mathsf T_2\) 要求删掉当前查询边后，第一流两个不同的端点组件都碰 \(B_L\)。新增 \(\mathsf T_{\rm gen}\) 要求恰一侧碰 \(B_L\)，另一侧不碰 \(B_L\) 且含固定原 \(a\) 或 \(b\)。它使用完整剩余第一流，是未来事件；固定物理标记不被换成移动的 nominal source。

先在各合法 prefix 和实际奇偶回答下积分当前边的整数幅度。奇数计数必正，偶数计数正的概率为 \(a_\beta=1-\operatorname{sech}\beta_c\)。上述两个测试不依赖这个幅度，所以原物理费用满足正计数比较。**只有在恢复同一个原完成样本以后**，才固定
\[
 Z=(\partial_{\rm in}Q_L(x)\cup\partial_{\rm in}Q_L(y))\cap K,
 \qquad W=Z\cup\{a,b\}.
\]
\(L=0\) 时使用 \(Z=\{x,y\}\cap K\)。每个有正费用的被计数删边使 \(W\) 在剩余第一流中的连通类数增加一。若 \(Z=\varnothing\)，计数为零；否则
\[
 N_{\rm paid}\le |W|-N_0(W)\le |Z|+1\le2|Z|.
\]
这是 P56 一般有限测试集公式的具体新使用，既不要求平均查询寿命有限，也没有在幅度积分时预先固定依赖它的随机 \(K\)。

保留 GN 的原单点访问恒等式与全 Gaussian 校准，令
\[
 h_L=\begin{cases}48L^2+4,&L\ge1,\\2,&L=0,\end{cases}
 \quad q_*=\frac{\lambda_R^2}{V_R}\le8\delta_R,\quad
 \epsilon_{\rm split}=a_\beta^{-1}\Lambda h_Lq_*,
 \quad \lambda_R=\sum_z w_R(z)G(0,z).
\]
则对允许的原可预测 \(0\le b\le1\) 与 \(\mathsf F=\mathsf T_2\cup\mathsf T_{\rm gen}\)，分别有
\[
 \mathcal C(b\mathsf F),\ \mathcal E(b\mathsf F)\le2\epsilon_{\rm split},
 \qquad
 \mathcal K(b\mathsf F)\le2\epsilon_{\rm split}+t^{-2}\ell_R,
 \quad t=\tanh\beta_c.
\]
普通修正只应用于整个并集一次，没有乘 \(a_\beta^{-1}\)，也没有因两个事件再加一次。原真实第二源、全部 queried counts、四个物理权重与 \(s_2/s'\) 始终保留。

沿既有、实际指定的正缺陷塌缩族，原 \(\Lambda=\delta_R^{-\theta}\)、对数 \(L\) 与 \(0<\theta<1\) 给出新增量 \(O(\delta_R^{1-\theta}\log^2(1/\delta_R))\)。这不构造塌缩族或固定 \(H\) 族交集。有限六边形的正密度例子仅验证新增类别的条件代数非空；没有声称它满足固定立方格策略、Far、retention 或宏观正频率。

## 3. 缩小后的入口前剩余区域

继承 [PLR](../work/physical-attachment-low-response-tail.md) 和 [NPR](../work/physical-pre-entrance-nonsplit-residual.md) 的同一停止、原时钟与首次 live 低响应入口 \(\sigma_\eta\)。GAS 剩余区域是
\[
 k\ge J,\qquad \mathcal A_k^{\rm clk}\le B_{\rm clk}\lambda_R,\qquad
 k<\sigma_\eta,\qquad \mathsf T_{2,k}^c\cap\mathsf T_{{\rm gen},k}^c.
\]
先合并早索引与已付分裂并集，再对剩余 late-clock 和低响应尾去掉未来限制，得到
\[
\begin{aligned}
0\le\mathcal C-\mathcal C_{\rm rem}
&\le J\Lambda b_R(L)+2\epsilon_{\rm split}
 +2160/B_{\rm clk}^2+c_R\eta+\ell_R,\\
0\le\mathcal E-\mathcal E_{\rm rem}
&\le J\Lambda b_R(L)+2\epsilon_{\rm split}
 +2160/B_{\rm clk}^2+c_R\eta+\ell_R,\\
0\le\mathcal K-\mathcal K_{\rm rem}
&\le J\Lambda b_R(L)+2\epsilon_{\rm split}
 +2160/B_{\rm clk}^2+c_R\eta+(1+t^{-2})\ell_R,
\end{aligned}
\]
其中 \(b_R(L)=\min\{1,16(2L+3)^3\delta_R\}\)、\(c_R=3-2\delta_R\)、\(\ell_R\le\delta_R\)。以上分别是各费用的界，不是三者之和共用同一常数。

入口产生的前一回答仍在入口之前；后来 source 再出现不重计尾部。已付集合的增大没有证明剩余费用趋零。特别是无固定 \(a/b\) 的 targetless 分支、移动源及辅助 root union 内第三个第一流组件上的见证仍可能留下。Native 的另外有限路径探索未形成新冻结证明，本批不采用它为正费用或宏观频率结果。

## 4. CCL：实际临界法则下的有限单元条件核

新的直接输入是 peer 3.3.3 的 [CK](https://github.com/TheorySwampland/ising-model/blob/8cf43680076945bcad620cf42f4b7826650024b9/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/critical-current-kernels-and-iic-exterior-disintegration.md) 及其[完整审稿](https://github.com/TheorySwampland/ising-model/blob/8cf43680076945bcad620cf42f4b7826650024b9/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/review-critical-current-kernels-and-iic-exterior-disintegration.md)。Root 新全文读了 215+97 LF；CCL 作者与独审各自完整核对其直接来源。采用只到 CK4–9 的固定正源分母自由 current 构造与局部 TV；CK17、IIC 和根组件有限性均未使用。

在固定 retained 图、固定可行有限偶源及固定有限互不共点方格下，方格奇偶边界只依赖有限邻接星。每格的两个互补可行奇偶图样按 \(t^{\#\rm odd}\) 加权；给定奇偶后，边计数核是
\[
 K_{J,0}(n)=\frac{1_{\{n\ {\rm even}\}}J^n}{n!\cosh J},
 \qquad
 K_{J,1}(n)=\frac{1_{\{n\ {\rm odd}\}}J^n}{n!\sinh J}.
\]
完整外部条件包括第一流所有 cell 外计数与第二流所有计数。有限盒恒等式经 CK 的固定边集 TV 传递，再对外部与 current 各作单调类延拓，识别真实无限体积法则的 regular conditional kernel。没有给一个无限外部单点记录分配正概率，也没有假设完整外部记录的 TV 收敛。

实际 heavy 第一回答与同时第二回答先完成，再由该合法有限 prefix 选择未读 cells；必须排除当前边及全部早先查询边。即使回答到达原 stop，这也只是条件分解，不重启查询。先固定这些数据建立恒等式，再在每个固定实 \(R\) 混合原四标记；没有悄悄要求一个对全部标记和增长 cell 家族统一的外盒。

[DPL](../work/next-batch-integer-current-plaquette-attachment.md) 的强保护核几何于是适用于可能无限的 ambient 组件：可变边仍只有有限条。记 \(\mathscr R\) 为完整外部，\(B\) 为可能附着的参考组件并集，\(U\) 为确定有限观察集，则仅在强保护事件 \(A_C\) 上，
\[
 E[\operatorname{cap}_{G_*}(K_a\cap U)\mid\mathscr R]
 \ge p_\dagger\,\operatorname{cap}_{G_*}(B\cap U),
 \qquad
 p_\dagger=1-\frac{\operatorname{sech}\beta_c}{1+t^2}>0,
\]
在同一强保护事件且 \(\operatorname{cap}_{G_*}(B\cap U)>0\) 时，另有条件阈值概率下界 \(p_\dagger/(2-p_\dagger)\)，阈值为参考容量的 \(p_\dagger/2\)。\(G_*\) 固定、对称半正定、逐项非负且对角为一；不需逆矩阵。\(K_a\) 始终是同一个原完整两流根组件。强保护核出现概率和宏观参考容量尚无下界；原 \(P\) 与 proper \(Q\) 的外部记录分布也不被等同。

## 5. 精确物理费用与仍未支付的占用

CCL11–12 逐项保留 JPA 原 prefix 质量和 NPR 原源商，得到对任何实际完成限制 \(0\le F_k\le1\)
\[
 \mathcal C(F)=E_{P^{\rm full}}\sum_{k<\nu}
 1_{\{\eta_{1,k}=h_k\}}L_km_kq_{{\rm op},k}\rho_k
 \mathfrak t_k(n_1|D_k)F_k.
\]
这里 \(q_{\rm op}\) 是 shifted 第一源的相反答案概率系数；真实第二源仍依其真正答案混合。辅助 test source 只定义 \(\mathfrak t\)，不替换实际第二流。精确归一化保留四个 Gaussian 权、\(G_0(x,y)\)、\(s_2/s'\) 与所有 queried magnitudes。

若移去未来命中分数，pre-answer 条件平均变成
\[
 L_km_k\,|p_1-q_1|\,\frac{\omega_k}{\varpi_k}.
\]
因此一项至多 \(\Lambda\) 并不使其历史总和成为共同损失。这个旧 inverse-hit carrier 在原 \(P\) 还原后仍然存在。

对每个合法 post-heavy prefix 的有限 cells，令 \(\mathscr E_k\) 为强保护核且 \(\operatorname{cap}(B_k\cap U_R)\ge\kappa_R>0\)；它对完整外部可测，未被宣称为原 NS predictable。CCL 定义
\[
 \Omega_R=\sum_{k<\nu}1_{\{\eta_{1,k}=h_k\}}b_k^{\rm pre}
 L_km_kq_{{\rm op},k}\rho_k1_{\mathscr E_k}.
\]
先用 \(0\le\mathfrak t\,1_{\mathsf T_2^c}\le1\)，再作条件容量平均，证明
\[
 \mathcal C(b^{\rm pre}1_{\mathsf T_2^c}1_{\mathscr E})
 \le\frac{E_P[\operatorname{cap}(K_a\cap U_R)\Omega_R]}
 {p_\dagger\kappa_R},
\]
以及同一量至多
\[
 \frac{2-p_\dagger}{p_\dagger}
 E_P[\Omega_R1_{\{\operatorname{cap}(K_a\cap U_R)
                    \ge p_\dagger\kappa_R/2\}}].
\]
两右端可为无穷；当前定理没有隐藏的可积性前提。非负 Tonelli 在同一原完成样本上求和，没有定义跨历史同时重采样。

GAS 的更小剩余区域可以在这些左端再乘 \(1_{\mathsf T_{\rm gen}^c}\)：这是 CCL12 的完成限制特例，条件平均前将该未来因子一并上界去掉，右端 \(\Omega_R\) 不变。这一单调限制不新增定理票，也不让 \(\mathsf T_{\rm gen}^c\) 变为外部可测。对 connected fee 仍须在整个所选限制上使用一次 NPR7，或保留既有一次全局普通修正；不能给每个 eligibility 子块分别再收费。

## 6. 当前真正需要的新估计

在这条接口上，充分的新输入可明确写为：未落入合格 cell 外部记录的原剩余 attachment 费用趋零，且
\[
 E_P[\operatorname{cap}(K_a\cap U_R)\Omega_R]=o(\kappa_R),
\]
或改用已给出的带 \(\Omega_R\) 阈值期望趋零。**本批没有证明这两个条件。** 每个有限外部 fibre 的正附着概率，不能直接代替带未来得分的条件比较和整段历史占用。

若在 fibre 内按 \(f=\mathfrak t1_{\mathsf T_2^c}\) 倾斜，单格 toggle 概率变成
\[
 \frac{pE[f\mid I=1,\mathscr R]}
 {(1-p)E[f\mid I=0,\mathscr R]+pE[f\mid I=1,\mathscr R]}.
\]
原 \(p>0\) 对这个比率没有统一下界，除非另证两个真实条件得分的比较。命中分数含断连条件，不能凭 FKG 或单调性略过这一步。本稿也未否定未来可能的几何付款。

原题仍要求固定 \(c>0\)、固定 \(\Delta_\sigma\in(1/2,1)\)、全部实网格而非子序列的同一随机温和分布、非高斯性、全部实 Schwartz 混合矩、同一场的 OS／聚类、光滑分离点核、指定 Riesz 二点函数及完整可容许 Möbius／SCT 协变。已有条件性场／矩传递接口继续保留；局部费用归约没有给出这些条件所需的固定幂唯一场极限。

## 7. 同行只读接入与实际版本边界

首次接续已完整清点 14 个平等 unit 与 47 项来源，见 [PLR 接入账](../input/continuation-physical-attachment-low-response-tail-2026-10-11.json)。本批不复制或扩称这份旧阅读。新到报告只用于方向和状态核对；没有把报告作者的全文审读记作 root 的审读。

| 固定版本与报告 | 本次读取与范围 |
|---|---|
| 9673616 的 3.3.3 MSB | 完整 79 LF 报告；source-square 预算及 source-normalized 分母缺口；未采用其新主审正文 |
| 9673616 的 3.3.7 B11 | 完整 279 LF 报告；平面平均影响、慢模和真实边界热窗口；无新 SI/NC/TL 前提 |
| 3.3.8 B12，8cf4368／9673616 同 blob | 完整 427 LF 报告；固定噪声信息、真实记录长度条件、谱与周期接口；未声称长度或空间尺度迭代已付 |
| 9673616 的 3.3.9 B13 | 完整 271 LF 报告；线性 trace、周期 pressure 和 odd-source 尺度接口；未采用其祖先争议为本批判断 |
| 79dfcf8 的 3.3.2 B101 | 完整 118 LF 报告；completed cycle variation 与正 Coulomb 分支证书限制；不是实际物理费用的反例 |
| 79dfcf8 的 3.3.3 SSG | 完整 76 LF 报告；真实选中 spin 核及原剂量 Gaussian 探针；选中二阶矩下界与比较仍需估计 |
| 79dfcf8 的 3.3.6 B19 | 完整 251 LF 报告；平方边界响应、树上的 retention/attachment 区分、等弧三源；没有把树例用于原立方格 |
| 79dfcf8 的 plain unit P57 输出 | 完整 677 LF 报告，含历史 P51–P56；新 §12 报告可见接触与真实并支撑分裂付款。另开主审全文接入，未作本批 GAS/CCL 冻结证明前提 |

上述八件报告的固定路径、Git blob、完整 UTF8/SHA256 与真实读域在[本批接入账](../input/continuation-generator-split-and-critical-cell-load-2026-10-11.json)。CK 的两件正文是单独实际全文接入的直接数学来源，与报告级接入明确分开。所有同行文件均只读。

## 8. 真实接续和提交边界

本轮前两批实际内容提交为 PLR [60addf2](https://github.com/TheorySwampland/ising-model/commit/60addf294b85c0292f6900527f440fb0a9a22c63) 及 NPR/DPL [8284982](https://github.com/TheorySwampland/ising-model/commit/8284982b8cb7176ea2bd65167e7e32e64022c8e9)，各自真实回执为 [8e916b8](https://github.com/TheorySwampland/ising-model/commit/8e916b8b1513238a9345c6706d15fd8a8243c99e) 与 [6b6ea3a](https://github.com/TheorySwampland/ising-model/commit/6b6ea3a5ebb5f7c7c79fc210aed472a1b26bbe68)。第二批 13 件完整 canonical 正文已精确回读；一次连接断开仅重试对应文件成功，失败历史仍在实际回执中。

本批只读探测的最新 main 是 79dfcf8843d8d1345d60f5653e709226ab219dbc；own subtree 仍为 a8be246814991e47bb2029ed9297dfbeca19b148、1041 叶，与上一回执一致。探测间的 206 项外部叶变化不写入本 unit 的补丁。实际发布将再取最新父树、独立重算完整树身份、逐叶保护这 1041 个 own 原件并使用 expected-parent、force:false；若有同 unit 改动，先处理实际差异。计划仅新加本批十二件原稿与主审记录、接入账和本报告，及对 ENTRY 的最小前置导航更新。

旧 B45/B46 未恢复的原载体不重构。Native 两次额外探索的服务输出中断未产生可采用的新证明；CCL 由新 reviewer 按实际冻结原件完成独审。Root 使用自己写的文本、JSON、hash 和树元数据程序；没有数学程序、枚举、模拟或 received-helper 执行。一次 root identity 输出层级/大小写解析错误已按真实返回格式修正，五件正文的重新核准全部精确，未观察到内容身份不一致；显示截断也均补读实际缺段。

本报告不预填自己的未来提交 hash 或回读结果。后续单独发布回执只记录已发生的完整正文核对、父子树差异、其他 unit 保存和实际非强制更新。原始问题保持 OPEN。
