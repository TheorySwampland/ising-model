# Ising 3.3.2 第85批研究报告

**原始“三维临界 Ising 模型的非高斯共形标度极限”问题仍为 OPEN。** 本批保存两项完整推导和各自完整的非作者审阅：晚期原始 current 记录中的二次信息量下界，以及 FK 边界成本的一种确定性上界方法的失效定理。实际提交与逐文件读回结果由后续发布回执记录。

## 原始目标与既有边界

[原题](../input/problem.md)固定零场、单位最近邻耦合、三维立方格点上的临界自由 Gibbs 态，要求存在单一常数 c>0 和单一指数 1/2<Delta_sigma<1，使

\[
 \Phi_a(f)=c\,a^{3-\Delta_\sigma}\sum_x\sigma_xf(ax)
\]

在所有实网格 a 趋零时收敛为同一个随机温和分布。它还同时要求全部 Schwartz 混合矩收敛、非高斯性、含聚类的标量 OS 公理、分离点光滑关联函数，以及包括特殊共形变换在内的完整 Möbius 协变。

开始时已只读核对实际远端 main、ENTRY 和全部现有 unit；没有假定停止的旧会话留下未发布成果。batch84 交接 d644833256279f9ba6697932b6be90ba5f07629c 的 1009 个本 unit 文件与起始 main 完全相同。最新准备快照 92e1ceff2d5ab6aa278c5110da264c4088cf60c2 仍未出现本 unit 改动；期间 3.3.3 的两次提交完整保留。所有 unit 地位平等，读取深度和采用范围见[接续记录](../input/batch85-resumption.md)及[来源索引](../input/batch85-source-index.json)。

既有成果已包括真实模型的归一化子列紧性、若干欧氏不变性与正性结论、源敏感删除和后验预算、固定查询窗口的信息消失，以及多种精确边界与 Ward 约化。固定混合矩的统一可积性在指定场律极限存在后可自动接续，不应重复列成一个独立的紧性缺口。仍欠缺的是固定纯幂振幅、全网格场律唯一性、非高斯的正振幅，以及完整 OS／共形联合结论所需的剩余格点估计。

## HLE：晚期的二次条件信息量

[完整证明](../work/late-source-hellinger-energy.md)从既有 CED／FQD 的同一原始 NS／CR 记录出发。保留原始 Gaussian 源、四个物理标记和 proper 第一源平移法则。条件是同一指定 H/IP-H 缺口趋零序列、某个固定 1<p<2 下统一的初始 Lp 常数 B_p、原 CR 阈值 Lambda_n=delta_n^(-theta) 且 0<theta<1，以及保留上穿质量 n_A>=n_0>0。这些均为显式前提。

令 Z 为按初始密度归一化的条件似然。增加首次 Z<=epsilon 的停止，损失的比较法则质量至多 epsilon Gamma(A)。对两种源法则的实际下一答案分布 p_k、q_k，使用

\[
 h_k=1-\sum_z\sqrt{p_k(z)q_k(z)}
\]

作为条件 Hellinger 信息量。新增下停支付了似然平方根与旧删除预算之间的比例；同一个标量源包络继续同时控制全部允许的有限 articulation-erasure core。

令 epsilon=n_0/12。对任意 0<s<1/2，存在继承自 FQD 的同序列确定截止 m_n 趋于无穷，使选中查询全部满足 k>=m_n，且所有允许 core 的两种冻结后回答源相关均小于 delta_n^s。最终得到

\[
 P_n\!\left(A_n\cap\left\{
 \sum_{\text{选中查询}}h_k>\frac{n_0}{48}
 \right\}\right)
 \ge
 \left(\frac{n_0}{8B_p}\right)^{p/(p-1)}>0 .
\]

这比仅有累积线性差异更强。若

\[
 T_k=\sum_z\frac{(p_k(z)-q_k(z))^2}{p_k(z)+q_k(z)},
\]

则 T_k/4<=h_k<=T_k/2，同一事件上 sum T_k>n_0/24。该统计量属于实际原始 P 记录，不需要另加不匹配硬币。

结论的边界同样明确：没有证明上述 n_A 前提适用于所有潜在坏尺度；m_n 没有增长率；长源连接并不确定查询的宏观位置。条件 current 答案的信息量也尚未转化成合法残余自旋试探的正能量。因此没有得到正 Binder 下界或原题所需的非高斯极限。

## BMQ：精确排除一种边界成本估计

既有 FBR 把真实 FK 根质量约束写成

\[
 \nu_R(K(0)\subset B_{cR})
 =(1-\delta_{R,cR})
 E_{\nu^{\rm f}_{R,cR}}e^{-L_{cR}}.
\]

第一因子已有自由边界二点比较，第二因子仍需要下界。[本批完整证明](../work/fk-boundary-majorant-quantile-obstruction.md)固定一个充分大的 c，考察 FBR17 中确切的确定性 Lebowitz 上界 J，将真实边界响应替换为全空间二点函数乘积。常数依赖这个固定 c，不断言对增长的 c_R 一致。

在既有 SQ 尺度上，无需缺口趋零假设，保留真实有限自由 FK 根质量偏置 W_R/chi^f。原全格点二点下界和完整边计数给出

\[
 J_{cR}(K)\ge
 d_c\frac{\lambda_R^2}{R^4}|K|
 \ge d_c\frac{\lambda_R^2}{R^4}W_R.
\]

由此，对任意固定有限 M，

\[
 \nu^{\rm f}_{R,cR}(J_{cR}\le M)
 \le C_cM\frac{R^4}{\lambda_R^3}
 \le C'_cMR^{-1/2}\longrightarrow0 .
\]

即使再条件于任何概率有统一正下界的扇区，结论仍成立；全部固定正阶矩也发散。更强地，对所有 alpha>0，

\[
 E_{\nu^{\rm f}_{R,cR}}e^{-\alpha J_{cR}}
 \le \min\!\left(1,C_c\alpha^{-1}
 \frac{R^4}{\lambda_R^3}\right).
\]

alpha=1 时为 O_c(R^(-1/2))，没有对数损失。它证明这个具体上界本身无法给出所需的正概率有界成本事件，严格强于“一个粗上界的均值发散”。

实际成本 L 只在正概率根集合支持上定义。对与外边界分离的根集合有 L<=J；全支持上的上界是 L<=B，其中 B=J+beta_c 乘以直接连到盒外的根集合边数。这里发散的是确定性上界 J，未证明实际 L 发散。exp(-L)>=exp(-B) 的方向决定了：上界方法给出的下界趋零，不能推出真实约束概率趋零。实际根簇约束和原始共形目标均未被否定。

## 审阅与修正

[HLE 完整独立审阅](../work/review-late-source-hellinger-energy.md)由 global_frontier 完成；[BMQ 完整独立审阅](../work/review-fk-boundary-majorant-quantile-obstruction.md)由 current_frontier 完成。HLE 的作者是 root 与 current_frontier；BMQ 的作者是 boundary_frontier 与 root，作者检查不计独立审阅。

审阅留下并落实了两项真实修正：HLE 的时零上停优先级排除了上下穿同时发生，原草稿的相反表述已更正；BMQ 的实际概率比成本仅在正概率根集合支持上有定义，不能直接写到不连通的零概率根集合上。BMQ 后续全 alpha 的 Laplace 改进是另列的共同作者贡献。完整旧稿与差异保存在[修订档案](../input/batch85-revision.json)，没有改写成“初稿零修正通过”。

正文与完整审阅采用精确原字节映射。文件散列、引用目标和发布范围检查只核验载体，不被称为数学或形式化证明。未运行模拟、有限图扫描或 GitHub Actions 计算。

## 下一项真正缺少的估计

current 路线需要对实际晚期原始记录的 sum h_k 给出足够强的上界，或把其正概率下界转移为合法残余自旋能量。源因子的历史依赖倒数、弱源区占据和宏观位置仍未得到所需控制。

FK 路线需要直接估计真实 E_nu exp(-L)，或证明真实 L 的有界正分位数。新的失效定理表明，先把精确响应粗化为 FBR17 全空间乘积和，再做分数矩或正分位数估计，无法完成这一任务。

纯幂振幅和全场唯一性仍需要原始物理尺度上可累加的带符号响应或确定族特征泛函的收缩。一个保留的[谱调制尝试](../input/batch85-normalization-attempt.md)仅用于检验有限漂移捷径，尚无完整独立审阅，也不是固定 Ising 模型定理。本批没有把这些尚缺输入隐藏在新定义之中。
