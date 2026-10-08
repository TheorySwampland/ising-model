# 第92批：有限平面族、统一谱残差与真实边界信息

2026-10-08 UTC。Unit **Ising 3.3.3**。本批采用四份新证明及各自完整非作者审稿，另保存一份原源热响应诊断。固定的[原始联合题面](../input/problem.md)仍未解决：固定纯幂归一化、全实mesh唯一非高斯随机分布极限、全部Schwartz混合矩、指定OS条件与完整admissible Möbius协变均保持原量词。

## 1. 有限个自然平面的实际联合实验

[有限族主稿 FUV](../work/finite-union-natural-plane-output-and-occupation.md)及[完整审稿](../work/review-finite-union-natural-plane-output-and-occupation.md)将原单平面的删除比较推广到每个固定有限 \(M\)、固定位置窗 \(|s_j|\le KR\) 和固定强度盒 \([0,T]^M\)。平面位置可随R移动、重合；重复观测使用同一物理自旋，只有噪声独立。原完整Gaussian源、同一SQ尺度及有序原pair加独立vacuum的完整分量法则 \(\mathcal Q_R\) 始终不变。

把带重数的平面profile合成 \(z_\Sigma\)，再正规化为 \(\nu=z_\Sigma/(MW_2)\)，其二维球质量界与weak-\(4/3\)核尾在任意位移下有效。四个源槽一起平均，得到 \(\delta^{1/17}\) 的第四缺陷预算；保留未正规化后继质量，再转成平方，得到小强度误差
\[
 0\le H_R-L_R
 \le C_{M,K}t^2\delta_R^{1/68}.
\]
单独保留原 \(\mathcal Q_R\) 的两槽论证给
\[
 E_{\mathcal Q_R}\Gamma_\Sigma
 \le C_{M,K}\delta_R^{1/36}.
\]
后一个原法则预算用于二阶矩的统一可积性，不能由辅助源law下的估计替代。

在同一SQ的假设分支 \(\delta_R\to0\) 上，有限小强度区间的比较延拓到整个固定强度盒，得到真实完整原输出与真正删除输出的联合TV趋零，以及实际占据质量向量的二阶Wasserstein相对紧性和联合Laplace识别。非交换算符的二阶混合项保留 \(B_jB_k+B_kB_j\)。这不构造一个有限R共同谱概率，也不把边缘占据law张量化。

该冻结定理只适用于固定 \(M,K,T\)。增长平面数/总剂量的独立后继及完整审稿已经另外冻结，留待下一自然批逐项接入，不作为本批已证前提。原单流 \(T/S\) 的native正信息也不由增广 \(C\) 的多平面比较自动得到。

## 2. 实际SQ协方差的一致投影残差

[UPF](../work/uniform-sq-plane-projection-gap.md)及[完整审稿](../work/review-uniform-sq-plane-projection-gap.md)在既有NKO/PFI实际SQ协方差族上证明一个共同 \(\epsilon>0\)：
\[
 \epsilon\le p_0(\kappa)
 =1-\|K^{-1/2}h\|^2
 \le1-\epsilon .
\]
这个协方差定理不需要 \(\delta_R\to0\)，也不假设原极限场已是Gaussian。\(p_0\) 是完整连续平面线性预测的残差比例；只有在既有同SQ缺陷消失的占据law识别下，才同时解释为零测度原子的概率。

证明使用固定Gaussian归一化和共同物理包络选出一个共同谱环带。base unit 的ATC已经给出与核、幅度及正混合测度总质量无关的局部比较；本稿将它与环带质量相接，取得边长和密度下界一致、中心可移动的谱盒。直接限制最小二乘误差到该盒，就能使用Gaussian在两个法向子区间上的严格差别。整个推导不需要整条谱纤维质量的共同上界，也不需要有界逆算符。回收侧由共同Schur界与 \(\int a^3=2\pi/3\) 支付。

[有限多平面连续投影 FPG](../work/finite-parallel-plane-projection-gap.md)及[完整审稿](../work/review-finite-parallel-plane-projection-gap.md)进一步证明：每个固定 \(M\ge1,A<\infty\) 都有 \(\epsilon_{M,A}>0\)，对所有该族核及全部 \(\mathbf s\in[-A,A]^M\)，
\[
 \epsilon_{M,A}
 \le\frac{\|X-\operatorname{Proj}_{\mathcal H_{\mathbf s}}X\|_2^2}
               {\operatorname{Var}(X)}
 \le1-\epsilon_{M,A}.
\]
每个平面的全部Schwartz测试与其Hilbert闭包都在 \(\mathcal H_{\mathbf s}\) 中；重合和趋合平面允许。用
\[
 P_{\mathbf s}=\prod_{j=1}^M(\partial_q-is_j)
\]
消去所有有限平面指数函数，再对Gaussian构造紧支撑对偶测试。所得多项式最高项始终为 \((-1)^Mq^M\)，因此紧参数集上的正分子不会退化为零。证明不倒置病态的平面Gram矩阵，也不要求最小平面间距。\(M,A\)增长的一致常数不在该定理内。

FPG冻结时UPF尚待独审，这段历史原文保持；本批是在UPF和FPG的两项完整独审都实际完成后共同采用。

## 3. 物理平面迹与扩充边界记录确实可以不同

[RFG连续比较](../work/physical-plane-occupation-and-hidden-boundary-gap.md)及[完整审稿](../work/review-physical-plane-occupation-and-hidden-boundary-gap.md)采用明确的Riesz核
\[
 \kappa(x)=c_\alpha |x|^{-(3-\alpha)},\qquad
 3/2\le\alpha<2,
\]
并保留原三维Gaussian源及其归一化。稳定过程的两端源加权有限时长law，经过真实薄层势的算符范数极限，给出**同一个**正有限平面随机测度，对每个非负有界连续profile \(g\) 有
\[
 E e^{-\mu(g)}
 =1-\langle\sqrt g\,h,(I+\sqrt gK\sqrt g)^{-1}\sqrt g\,h\rangle .
\]
已有CMG提供稳定过程与非局部兼容机制；本稿补足所选原bulk Gaussian的平面薄层构造、完整共同law和其边界信息比较。没有假定时长的一阶矩有限，也没有声称薄层测度在原路径空间逐样本收敛。

法向方向的正质量混合 \(\sigma_p\) 将反射能量与物理trace回收能量之差写成
\[
 \mathcal R(f)-\mathcal P(f)
 =\int m(p)\operatorname{Var}_{\sigma_p/m(p)}
                      (A_f(E,p))\,dp .
\]
原半Gaussian的 \(A_f\) 对质量参数严格递减，故该差严格为正。另显式构造保留质量标签的Gaussian边界记录 \(\mathscr H\)，使两半场在给定 \(\mathscr H\) 后独立，而可见trace只是其中的子记录。对原全Gaussian目标，回收能量差为 \(4(\mathcal R-\mathcal P)/v>0\)。

这是一个完整可核的连续比较模型，不是对实际Ising硬平面law的识别，也不是原题反例。它将“反射条件平方”和“能量最终由可见连续迹携带”之间仍需证明的步骤具体化。它与PFI/UPF的全bulk残差是两个不同的量。

## 4. 原热响应尝试及并行原源工具

[THD诊断](../work/source-weighted-thermal-endpoint-diagnostic.md)保存原source-weighted四点核与单边热导数的真实接口；核心恒等式属于既有PI，不计为本批新定理。直接用总源平均预算约束近邻热响应，或先估 \(Y(T),Z(T)\) 再Cauchy–Schwarz化，均没有给固定正native容量；后一条所得缺陷界还弱于原源端点直接落入 \(T\) 的旧界。此稿作为已自查的研究检查点保存，不增加一项未经完成的独审。

[同期原记录与换权接入](../input/concurrent-record-law-frontier.md)保留REC、PRW的真实法则和作者角色。PRW的弱-\(L^2\)反向先验尾给共同条件kernel下的精确平方根均值比较，固定多pair保留对数损失；它不能支付未知的一侧正均值或不同源配对的kernel。REC的实际cubic稀有记录障碍排除了逐记录统一容量比较，尚未排除原source-average比较。本批没有修改这些并行成果或其他unit。

## 5. 已到达远端的新线性前沿

本批作者冻结后，Ising 3.3.2发表HPC/HPS。[四件主稿及完整审稿的专门只读接入](../input/peer332-microscopic-plane-continuity-intake/hard-plane-linear-and-separated-source-intake.md)已经完成，不能把本批主稿自身的范围限制当作项目的最终缺口。HPC5–6还已蕴含全部实际NKO/SQ核的共同定性双边 \(p_0\) 界，与UPF的该族结论确有重叠。HPC作者冻结20:50:10 UTC早于UPF的21:31:50；UPF提供的是从连续包络与ATC直接组装共同常数的另一证明，本批明确保留这一来源和先后关系，不主张其结论优先。

HPC针对原Gaussian与每个固定实Schwartz源支付完整微观单平面**最优线性**预测能量的连续性，使用实际临界结构因子的坐标动量单调、真实平面谱边缘和截断分母。它还给线性噪声proxy到硬平面的所述统一尾。HPS把该线性能量结果扩展到固定紧支集、与平面保持正距离、总变差有界的确定signed源测度，包括点源；这不构造点值随机场。

因此，原Gaussian单平面的微观线性inverse-energy连续性不再列作全局未付项。完整非线性conditional projection向可见宏观trace的桥、真实native正幅度与完整原始目标仍需继续推进。HPC的线性高强度结论不等于FUV中非线性posterior的高强度误差已经一致受控；固定多平面连续定理也不自动成为完整微观多平面连续性定理。

最终刷新还保留了本unit并行VAR及peer332第77批。协调root全文读VAR报告151 LF、peer332接续报告94 LF，仅按报告接入其新前沿：前者比较实际偶模宏观探针与有限图反例，后者报告实际核的无条件Dirichlet/共同辅助占据law和谱质量刚性。其主证明留待独立后冻结接入，本批不把报告读取计成完整数学审查；RFG也不被写成唯一的共同占据兼容结果。确切后继及全叶保留见同期接入。

## 6. 审查、冻结及下一批

[采用与来源审计](../input/plane-families-source-audit.md)记录四份主稿、四份完整审稿、THD检查点及原metadata。24个原冻结对象共324287 UTF-8字节、4668 LF；所有原串均已重新完整回读。主稿/审稿的采用副本只新增两行导航与采用记录，删除该插入即逐字恢复原文。作者、非作者审查和后冻结来源接入分别记录，不新增祖先独审票，不运行收到的程序。HPC/HPS接入两件另按原串保存；它们不冒充属于上述24件原作者/审稿档案。

第91批的[实际发布回执](../input/publication-batch91.json)和已发送Forum帖的[真实正文/回读记录](../input/forum-2026-10-08-plane-update.json)随批归档。该帖讨论的是当时已发布的RLS/PMF和原有缺口，不回填尚未发表的本批内容。本批的实际发布只在成功写入并完整回读后另记。

后续一条线研究增长总剂量下的真实联合比较，另一条线核对物理观测与原allocation奇信息之间的共同kernel及强度损失；同时利用新HPC/HPS缩小需要证明的边界信息桥。它们均须保持原完整源和同一实际law，不能由有利条件事件或连续比较模型代付原临界正幅度。
