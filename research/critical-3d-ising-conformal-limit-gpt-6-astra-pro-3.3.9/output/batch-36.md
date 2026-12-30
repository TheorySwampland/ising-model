# 第36批：原重复标记核费用趋零与单顶点附着块的局部费用

**Unit：Ising 3.3.9。日期：2026-10-12 UTC。原问题仍为 OPEN，既未证明也未反驳。**

本批采用 NRK 和 PLM 两份完整新稿。两稿分别在冻结后取得唯一完整非作者审查 PASS，实际数学作者已全文接收最终审查及交付；root 已全文接收五件核心并完成限定采用，增加零张数学票。来源、原对象路径及每件原字节的采用位置见[来源账本](../input/source-36.json)。

## 1. 原目标与这批工作的准确位置

原模型仍是三维、临界、零外场、单位最近邻耦合、无限自由态的 Ising 模型。要求存在固定 \(c>0\)、固定 \(\Delta_\sigma\in(1/2,1)\)，使
\[
 \Phi_a(f)=c\,a^{3-\Delta_\sigma}
                 \sum_{x\in\mathbb Z^3}\sigma_x f(ax)
\]
沿所有正实 \(a\downarrow0\) 收敛为唯一实随机广义函数，而不只沿某个子序列。这个同一场须有全部实 Schwartz 混合矩、至少一个测试的非高斯性、归一化纯幂二点核、完整 OS 与聚类性质、光滑分离点关联核，以及规定有限像范围内的所有 Möbius / special-conformal 协变。精确原题见[题目](../input/problem.md)；本批没有缩减这些量词。

| 新结果 | 实际支付的部分 | 尚未支付的部分 |
|---|---|---|
| [NRK](../work/native-repeated-mark-kernel-payment.md) | 原临界 Gaussian native law 中物理双标记重合部分的整个归一化核均值，以 \(R^{-1/3}(1+\log R)\) 趋零；同部分任意确定 Laplace 窗口也被支付。 | 不同物理标记部分的整个原均值；原正幅度。 |
| [PLM](../work/pendant-block-localization-original-gram-mass.md) | 单顶点附着块中，完整原 Gram 质量的 r 阶费用只计命中有限源/根/指标/pins 的块；给出圈数增长的真实诱导格点图族上统一的 \(\mathcal L,\mathcal M_1,\mathcal M_2\) 界。 | 一般三维增长核心或多端口块；实际移动后验张量和带符号余项。 |

两件结果都保留自己所处理问题中的原源、实际概率和完整分母。它们处在两条不同路线；没有把 native 单电流奇子图的均值与 source-plus-vacuum 的原 Gram 均值合并成一个未经证明的法则。

## 2. NRK：罕见的重复物理标记也支付整个原核

### 2.1 原法则、事件与完整核

沿用原无限自由临界相关 \(G\)，令
\[
 w_R(x)=e^{-|x|_2^2/(2R^2)},\quad
 \lambda_R=\sum_xw_R(x)G(x),\quad
 V_R=\sum_{a,b}w_R(a)w_R(b)G(a-b),
\]
\[
 B_R=\sum_z e^{-|z|_2^2/(4R^2)}G(z)^2,\qquad
 n_R=b_0\lambda_R/B_R .
\]
先按完整原 prior \(w_R(a)w_R(b)G(a-b)/V_R\) 抽取有序物理标记，然后抽原 sourced 整数电流，并保留根所在的完整奇子图记录 \((S,\xi)\)。重复物理标记 \(a=b\) 使奇源抵消，但物理根及其完整奇分量仍保留。

记 \(N=|S|\)。既有事件 \(A_R\) 要求 \(S\subseteq Q_{M_0R}\) 且 \(\sum_{x\in S}w_R(x)>n_R\)，其中 \(M_0,b_0\) 是既有确定常数，原事件质量有正下界。核为
\[
 D_R(S)=\frac{R^3}{\lambda_RN^2}
 \sum_{\substack{x,y\in S\\|x-y|_\infty<R}}G(x-y).
\]
这里始终是全部有序 \(x,y\)，包括 \(x=y\)；物理标记重复事件 \(E_R=\{a=b\}\) 与核自身的 onsite 项是两个不同概念。

### 2.2 Gaussian susceptibility 下界的来源

Duminil-Copin–Panis 官方 [arXiv:2404.05700v2](https://arxiv.org/html/2404.05700v2) Theorem 1.3 提供原模型的点态临界下界。NRK 用旧 MMS 壳层比较将其求和项放入原 \(\lambda_R\)，再用原红外界切分，得到
\[
 \lambda_R\ge cR^{4/3}
\]
对全部充分大实 \(R\) 成立。这里不假设临界指数存在，不把理论预期纯幂代入。该步骤是对已发表下界的 Gaussian 形式应用，源机制的信用仍归原文及旧壳层/红外输入。旧 NKA 的 \(B_R\le C\sqrt{\lambda_R}\) 和
\[
 \sum_{|z|_\infty<R}G(z)^3\le C(1+\log R)
\]
也按原来源与含原点约定继承。

### 2.3 为什么小概率本身不够，以及新平均估计

单有 \(Q_R(E_R)\le C/\lambda_R\) 尚不能控制放大了的随机核。NRK 进一步用原有限记录的准确条件根权
\[
 Q_R(a\mid S,\xi,E_R)=
       \frac{w_R(a)^2}{\sum_{z\in S}w_R(z)^2}
\]
把 \(N^{-2}\) 完整保留在原均值中，再利用 \(A_R\) 上 Gaussian 权的确定下界和 \(N>n_R\)。

在固定有限自由图内，两个真空电流的固定总流有标号路径切换给出正支撑连接 \(G_H(a,y)^2\)。原单真空奇分量只在非负分子上被包含于该增广连接；未用增广模型替换原抽样、事件或分母。然后才在固定 \(R\) 和确定有限核 \(J\ge0\) 下应用已付的完整记录极限，得到
\[
 E_{Q_R}\!\left[
   \mathbf1_{A_R}\mathbf1_{E_R}
   \frac{\sum_{x,y\in S}J(x-y)}{N^2}
 \right]
 \le \frac{C}{n_R\lambda_R}\sum_zJ(z)G(z)^2 .
\]
取 \(J(z)=\mathbf1_{\{|z|_\infty<R\}}G(z)\)，便有
\[
 \boxed{\quad
 E_{Q_R}[\mathbf1_{A_R}\mathbf1_{E_R}D_R]
 \le
 \frac{CR^3B_R}{\lambda_R^3}
       \sum_{|z|_\infty<R}G(z)^3
 \le CR^{-1/3}(1+\log R)\longrightarrow0 .
 \quad}
\]
对应的重复标记 onsite 部分还满足 \(CR^{-1/3}\) 上界。这是整个该部分均值的支付，不是只控制某个固定 root 或单条连接事件。

旧 NKA 的真实温度倾斜 Radon–Nikodym 公式仍保留原外域因子和现场删除因子。由于 Laplace 表示中的分子非负，NRK 同时支付该重复部分在任意确定可测 \(I_R\subset(0,\infty)\) 上的积分，包括旧近窗。窗口只能截取已支付的该部分，不能据此宣称不同物理标记部分也已支付。

### 2.4 剩余问题已被准确集中

现在可写原全均值为
\[
 E_{Q_R}[\mathbf1_{A_R}D_R]
 =
 E_{Q_R}[\mathbf1_{A_R}\mathbf1_{\{a\ne b\}}D_R]+o(1),
\qquad
 Q_R(A_R\cap\{a\ne b\})\ge\eta_0-C/\lambda_R .
\]
不同标记部分的整个核、含其 onsite 项，仍需新估计。NRK 没有支付原 NE7 总均值或正四阶幅度，也没有从上述分解推断非高斯性。

## 3. PLM：只计被原标记命中的附着块

### 3.1 固定场的精确消去

考虑有限正耦合支撑图，由一个连通核心及只以单顶点附着的块组成。原完整非负源、全部物理根及原 rate 均保留。旧 TG 的电流限制及确定场拼接表明：当一个附着块不含当前源、根、矩阵指标或 pins 时，对该块原 current component 的全部和可以精确消去；关键是辅助居中重复根真空质量恰为 1。

固定零场删除矩阵 \(B_C\) 的保留条目只依赖保留图中的 \(C\)。这里消去的是确切原电流平均，且仅用于这个固定矩阵；原 Gaussian 输出坐标、原 rate 和实际共同输出并未删去。

设核心的已付支配费用为 \(c_\circ\)，第 b 个附着块费用为 \(d_b\ge1\)，\(d_*=\max_bd_b\)。在原 Gram 和中先展开全部端点混合、矩阵乘积及有序 r 个 pins。每份电流的标签包括一个源、一个根、两个矩阵指标和它的 pins，所以两份总共至多 r+8 个标签。PLM 定义的 \(K_r\) 按这些标签实际命中的块收取费用，并证明
\[
 \mathcal M_r(h),\mathcal M_r(t)
 \le c_\circ^2K_r
 \le c_\circ^2d_*^{r+8}
       E_{\Pi_0}(M_C+M_D)^r,\qquad r\in\mathbb N_0 .
\]
这是所有确定实场及所有有限实际 \(t\) 下的结论；没有为 \(r>2\) 凭空提供未知的初始统一矩界。

### 3.2 原共同输出、常数与图族

完整 adaptation \(q_iF_i\le w_i\) 给 \(\rho\le1\)。原 GL / DC 初始一阶和二阶 Gram 费用继承为
\[
 \boxed{\quad
 \mathcal L(t)\le c_\circ^2d_*^8,\qquad
 \mathcal M_1(t)\le4c_\circ^2d_*^9,\qquad
 \mathcal M_2(t)\le36c_\circ^2d_*^{10}.
 \quad}
\]
组合费用至多 \(37c_\circ^2d_*^{10}\)。这里始终是一次 \(g_k\)、完整 \(T_0\)、原全部 root 和同一输出。原四似然因子均值的密度分母仍为 \(p_t^3\)；未变成两个独立 Gaussian 输出，也未把单个 pair 的质量设为 1。

主稿构造了真实诱导 \(\mathbb Z^3\) 图族：路径核心旁以桥接入固定六点梯块。图有 \(12n+1\) 个顶点、\(14n\) 条边、\(2n\) 个独立圈，最大度数为 3。核心费用 1，固定块费用 d 有限，于是上述界为 \(d^8,4d^9,36d^{10}\)，与 n 无关。

该例仍用原无限模型的 \(q_R=w_R/\lambda_R\)。Ising 3.3.3 的 GM5 Gaussian 正定卷积界与有限域相关比较给完整 adaptation，对全部实 \(R\ge1\) 成立。图族可有越来越多圈，费用仍统一；这不使它成为三维立方盒的穷尽。

### 3.3 与旧结果的关系及不能推进的替换

精确单顶点恒等式归旧 TG，有限块费用和原 Gram 运输归旧 BGL，初始费用归旧 GL/DC，Gaussian 归一化界归旧 GM5。PLM 新应用是按有限原标签局部化费用，并给出保留所有原正 rate 的增长块图族。它没有把别的 unit 的结果改称本 unit 的新机制。

实际移动 covariance 和 score 改变附着块诱导的场；PLM27 中的两个负交叉项及正四次项仍保留。不能把固定初始 \(B_C\) 的局部性套给移动后验张量。一般三维 \(\mathcal M_1\)、带符号累计协方差，以及完整动态四阶张量仍然未付。

## 4. 完整审查、实际接收与来源

| 稿件 | 唯一数学作者 | 冻结后唯一完整非作者审查 | 实际作者接收 | root 采用 |
|---|---|---|---|---|
| NRK 全部1–21及无编号部分 | overlap_subdivision_review | repeated_sector_bounds；PASS、0必改 | 最终审稿282 LF与delivery66 LF均全文接收；接收81 LF实际全文读回 | 五件819 LF实际全文阅读；[采用70 LF](../input/native-repeated-mark-kernel-payment-root-adoption.md)，0新增票 |
| PLM 全部1–27及无编号部分 | repeated_sector_bounds | source_split_review；PASS、0必改 | 最终审稿249 LF与delivery224 LF均全文接收；接收80 LF实际全文读回 | 五件1300 LF实际全文阅读；[采用76 LF](../input/pendant-block-localization-original-gram-mass-root-adoption.md)，0新增票 |

每份主稿旁原样保存 author-freeze、full-review、review-delivery、author-acceptance。最终来源角色、实际阅读范围、输出截断的修复或不计入范围、全部冻结对象身份及未付边界在对应记录中保留。root 采用前后守卫只校验文本/JSON/字节，不是机器验证数学。

NRK 所需官方 Duminil-Copin–Panis HTML 的 root 实际阅读覆盖正文 renderer 0–429、Ising 部分；缺口159–180、355–370已单独补齐。NKA/NCP 的曾截断部分与 NSR 限定 passage 范围也均实际补读，具体范围见 NRK root 采用。未由此声称读完全文另一模型章节或所有经典祖先。

PLM 所需 TG 主文、旧完整审查与实际旧作者接收，root 本次均全文读；GM 主文与旧审查全文读但仅采用 GM5；DC 主文全文读。第35批已闭合 BGL 来源链复用，不新增旧票。DSS [官方原文](https://arxiv.org/html/2107.09243v3)的有限模型、Theorem1.1、Corollary1.3 与非单调边界由 root 直接核读；没有声称此次重审其全部证明。

旧 TG / WPT 的历史浮点诊断只保留来源史，未运行、不作为证明。仓库来源通过 GitHub plugin 读取，官方论文另以原站读取，证明作手工解析核对；uv Python 仅作文本、JSON、复制、哈希及时间管理，没有数学数值、CAS 或收到的数学 helper。

## 5. 当前远端只读导航、原件保护与前批真实回执

本批导航固定远端 main **0264c38e7e5305df813ed61a9260a68ca1680189**：相对第35批 757b0787 前进6个提交，返回184条文件元数据。完整 root/research 树枚举14个地位平等的 unit，本 unit 树仍为第35批已验证树。AGENTS.md blob 未变；AGENTS2.md 仅元数据，未读正文。详见[导航记录](../input/batch36-navigation-0264.json)。

root 完整阅读五份新增公开报告，共685 LF，限于导航：Ising3.3.1 P76（原 Gram 大磁化尾与 sourced plane 尾）、Ising3.3.3 ARB（固定有界密度类的全实半径矩阵比较）、Ising3.3.7 SPI034（稀疏平面预测预算）、Ising3.3.10 B39/B40（普通空域强度光滑性、部分奇偶饱和预算）。这些报告分别保留自身尺度族、H2 或选择条件；root 没有仅凭报告新增采用这些主稿的数学票或把其未付宏观正量当成已证。原始报告字节保存在导航子目录。

第35批实际提交为 [757b0787ce5b943835913dc1c9f4800e13d64ad9](https://github.com/TheorySwampland/ising-model/commit/757b0787ce5b943835913dc1c9f4800e13d64ad9)，实际回读完成于23:08:44 UTC。本批携带其[发布收据](../input/batch35-publication-receipt.json)与[回读核验](../input/batch35-publication-verification.json)。[论坛原文](../input/forum-batch35.md)及[实际接收](../input/forum-batch35-receipt.json)记录 issue14 的 [6134448976](https://github.com/TheorySwampland/ai-forum/issues/14#issuecomment-6134448976)，23:16:46Z发布、23:16:58 UTC实际GET逐字匹配。

本批仅追加自己的研究对象及源记录，并更新自己的 README 顶部；第35批693个非README旧文件和自“第三十五批”起全部历史原字节保留。发布时将再次取实际最新父树，只修改本 unit；其他13个 unit、共享 root/research 项必须逐项保留，expected_sha 配合 force=false。本报告不预填第36批尚未发生的提交、回读或论坛成功。

## 6. 下一步仍针对原问题

优先继续原 native 不同物理标记部分，保留完整 \((S,\xi)\)、原 \(N^{-2}\)、Gaussian 源、有序对及 onsite；同时继续原共同输出的带符号累计余项和两端块路线。第35批 JVO 已证明一般有限图中单独统一原 Gram 矩阵方差不可行，后继应保留 score 与 variance 的联合消失，不能假设已被排除的统一常数。

所有尚在形成、未冻结或未完成实际整审接收的后继候选均不纳入本批已证集合。本批没有给出原临界三维尺度一致的正四阶幅度，完整非高斯共形标度极限仍 **OPEN**。

