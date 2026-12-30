# B21 完整非作者独审：原一步历史响应下界与相对截断

Ising **3.3.8**；审者 **/root / Lacia**；2026-10-12 UTC。

**结论：PASS，必修修改 0 项。** 本票覆盖以下确切 655-LF 主稿的全文、
OF1–OF39、未编号推导、来源及全部模型/极限/概率范围。
它不证明正宏观响应或原始非高斯共形场命题。

## 1. 审查对象、形成独立性与实际阅读

| 对象 | 冻结身份 |
|---|---|
| [OF 主稿](../work/one-edge-response-floor-batch-21.md) | 28,115 bytes / 655 LF / 0 CR |
| SHA256 | ba138b4f7ca0ffa543b5cd10d4d264656eb657a4d2d84fa5795bc2e19e84c0c0 |
| Git blob | a211bf9dd3bc9fa177686c0e5469c1515aeb6ffa |
| [交审形成记录](formation-one-edge-response-batch-21.md) | 当时 10,386 bytes / 155 LF / 0 CR |
| 交审记录 SHA256 | 2300f90fbe2f4c0bbcaef5bf1b5e52b928142edf0fa39eaea493b0aea05c36a5 |
| 交审记录 Git blob | 8d9fe392f9234e69e2fc469d4263fd9b8dd0691f |

审者连续阅读主稿 1–330、331–655，两个返回均完整；形成记录 155 LF
全文阅读。每条 OF 公式和无编号条件均纳入以下检查。
后续作者若只追加收审记录，应保留这一交审对象身份，不能倒推本审者
已经阅读尚未形成的追加文字。

唯一数学作者为 `/root/linear_response`。作者在报告候选前已形成
“第一条实际可查询边的历史质量 × 一边 outside 协方差”的路线。
root 选取该续接方向，要求交代原规则、全实尺度常数及两次截断组合；
root 未提供这些新证明中的数学步骤或修复。
本审者是 PB 前件的共同作者，但不是 OF 新论证的作者。
前件作者身份不构成 PB 新独审票，也未在本票中把 PB 重新认证一遍。

B20 的作者相同，但 B20 的形成、独审及探索程序属于另一个完整对象。
并行 PG/mixed-pin 路线和后来提出的 cavity 加强也不是本稿前件，
不用于补充 OF1–OF39 的证明。

## 2. OF1–OF7：真正原历史原子

原法固定为临界自由零场、单位最近邻耦合的三维 Ising；
t=tanh(beta_c)、p=1-exp(-2 beta_c)，满足 t=p/(2-p)。
可和非负源先于所有历史和 FK 抽样固定，V=E X²>0，W=sum w<infinity。

OF3 使用 SP 的完整 ordered source-pair 法：w_x w_y G(x,y)/V，
其后是以 x 为根、遇 y 立即终止的原 parity 探索。
对角 pair 是同一个空历史。HC/SP 的 proper completion 是明确采用的
已发表前件；本稿没有从每个固定 pair 的 a.s. 完成推出移动 pair 的速率。

OF 中 y(x) 是**空前缀时原 directed-neighbor 顺序的第一条可查询邻边**。
因此在 pair=(x,y(x)) 时，其首查询为 odd 就立即终止；
K 恰为单边，不存在被略去的先行零查询。
一般任意指定邻居不满足这一点，主稿已保留这个关键限制。

有限图中，删去该 odd 边给 even 配置双射：

\[
 \pi_{x\to y}(h_x)=t Z_\varnothing(E\setminus e)/Z_{\{x,y\}}(E).
\]

even 配分函数按 e 的 bit 分拆，分别为 Z_empty 与 t Z_{xy}，
故 Z_empty(E)=Z_empty(E-e)(1+t g_e)。乘回原 pair 权重后，
所有两点分母正确消去，留下

\[
 \nu(x,y(x),h_x)=\frac{t w_x w_{y(x)}}{V(1+t g_e)}.
\]

这里 g_e 是**删去该边的**两点函数；用 0<=g_e<=1 得 OF7。
ordered pair 属于 h 的记录，因此不同 x 给不相交的原先验原子，
即便它们恰好对应同一条无向边，也可求和而没有重复同一原子。

无限态的替代核对同样成立：SP5 固定边 tilt 给
pi(h)=t cosh(beta) E_mu exp(-beta sigma_x sigma_y)/G(x,y)，
反向一边恢复的总平均为 cosh(beta)(1+t g_e)，故得到同一个 OF7。
这是固定有限改边的有界密度；没有把随 |K| 增长的代价平均掉。

## 3. OF8–OF13：outside 响应与局部正性

审者核对了 clipped original marginal psi_K 与真正 fresh deletion
phi^K 的区别。S^K 对两种法是同一 outside configuration 函数，
只用保留边的连接；源顶点不删除，源权重和 V 不重新规范。
0<=S^K<=W²，MH 的非负分解给 0<=R_K，E_nu R_K<=V。

对单边 e={u,v}，给 outside clusters 公平着色，
E_color(1+t sigma_u sigma_v)=1+t I_e。
所以 OF10 的 RN 分母是 1+t g_e，且

\[
 R_e=\frac{t}{1+t g_e}\operatorname{Cov}_{\varphi^{e}}(S^e,I_e).
\]

每个连接指示和 I_e 都是递增函数。FK association 逐项给非负协方差；
保留 ordered 项 (u,v) 和 (v,u) 恰好留下
2w_u w_v g_e(1-g_e)。对无限可和源，先有限截取，再用
quadratic mass 的 2W times omitted-mass 确定界去尾，OF11 合法。

三维最近邻 e 删除后仍有一个三边 plaquette detour。
每条开边条件概率至少 t；逐次条件化有限个 bit 后该下界仍在。
故 g_e>=t³。关闭 u 处余下的五条边使 u 隔离，
每条条件关闭概率至少 1-p，故 1-g_e>=(1-p)^5。
两件事是对同一个 g_e 的两条数值不等式，无需它们作为事件同时发生。
这给 OF12 的系数 2t^4(1-p)^5/(1+t)。

再乘 OF7 的**实际历史质量**并保留这些不相交原子，得到

\[
 \mathcal R\ge\frac{2t^5(1-p)^5}{(1+t)^2 V}
                 \sum_x(w_xw_{y(x)})^2.
\]

所有余项为非负，Tonelli 可用。对一般允许零权的非负源，
只有当某个指定相邻 pair 权重都正时，该右侧才严格正；
主稿未把此条件省略。全 Gaussian 源满足它。
这里没有采用 ER 已否定的完整 endpoint-field product 下界。

## 4. OF14–OF20：全正实尺度与谱常数

原 g_N=exp(-|x|²/N²)、A_N²=E(sum g_N sigma)²、w_N=g_N/A_N
完全未变，V_N=1；所有结论为每个实 N>=4。

中央盒 |x_i|<=N/4 有至少 N³/64 个点，因为
2 floor(N/4)+1>=N/2-1>=N/4。
任意指定最近邻 y(x) 满足
|x|²<=3N²/16、|y|²<=2|x|²+2<=N²/2；
因此 (g_N(x)g_N(y(x)))²>=exp(-11/8)。
无需 directed-neighbor 次序平移不变。
OF16 的明确常数 c_beta exp(-11/8)/64 正确。

OF17 明说采用的是**完整协方差谱密度**，非负且被 C_IR/E(k) 控制，
没有遗漏零动量原子。只有离开零点的密度界不能推出 OF19；
此处保留了已发表 PB/HC 前件的正确较强形式。

Poisson 求和中，每个坐标在 Brillouin cube 上满足
|k_i+2 pi ell_i|>=|k_i| 以及 >=pi|ell_i|。
取平方均值后，在 N>=4 下得到 OF18 的
C_G=pi^(3/2) sum_ell exp(-2 pi²|ell|²)，以及
hat g_N<=C_G N³ exp(-N²|k|²/8)。
E(k)>=4|k|²/pi² 亦按同一 cube 使用。

审者单独手算径向积分：

\[
 \int_{\mathbb R^3}|k|^{-2}e^{-N^2|k|^2/4}\,dk
   =4\pi\int_0^\infty e^{-N^2r^2/4}\,dr
   =4\pi^{3/2}/N.
\]

与 OF19 的 (2pi)^(-3)、pi²/4 相乘，确为 sqrt(pi)/8，
从而 A_N²<=C_A N^5。无须临界指数或点态 G_c(z) 衰减界。
OF16 的 N³/A_N^4 因此给 c_*N^(-7)，其中 c_* 按 OF20 取
min{1,c_beta exp(-11/8)/(64 C_A²)}；它为一个固定正数。
V=1 给另一侧 R_N<=1。有限尺度的严格正性已经证明，
但 c_*N^(-7) 趋零，不能推出宏观 liminf 为正。

## 5. OF21–OF27：第一次真实相对损失

固定 N 后，原乘积法为 nu_N times rho times phi_c。
q_j 是实际 upper 前缀下的条件 expected drift，不是已实现的
lower martingale signed increment。PT 的 inclusive future 从 k=j
开始，所以 q_j<=B_j 且 E T=R_N。

tau_R 是首次 B_j>R 的前缀，a_j=q_j 1{j<tau_R}。
造成首次越界的上一条查询贡献保留；其后的 q_tau_R 不保留。
固定任意有限 K 和独立 seed 的 PT 尾，对原历史平均一致，
给绝对误差 eta(R)=min{1,sqrt(2)(R+4)exp(-R/4)}。

现在 R_N 的分母由 OF20 支付，OF24 不是仅在正宏观振幅假设下成立。
R=C log N，C>28 时，N^(7-C/4)(C log N+4) 确实趋零。
对逐尺度指定容差，(R+4)exp(-R/8)<=8 的上界成立；
其精确最大值为 8 exp(-1/2)<8。
代入 OF26 的 R_N(alpha)，第一损失至多 alpha c_*N^(-7)，
从而 OF27 的保留强度严格正。0<alpha<1、c_*<=1、N>=4
亦保证这一确定 threshold 大于 1。

阈值在抽样前由 N 和容差确定。它随 N 对数增长，
本稿没有将其称为固定 R 的相对截断定理。

## 6. OF28–OF39：完整标记法、第二停止及原概率

OF28 的 q_j/R_N 对原乘积法和计数标记 j 给总质量一。
样本边缘密度为 T/R_N；history 边缘为 R_K/R_N，
完整 mean R_K 对每个公平 seed 相同。
这不等于原 unweighted history law，正文正确保留了该变化。

首次保留事件 A_R={J<tau_R} 的 full marked 概率为 R_{N,R}/R_N。
故 retained law 是 full law 条件于 A_R，sup-event TV 恰为
1-R_{N,R}/R_N；这项不是仅有 triangle inequality 的上界。

RT 的矩界以实际首均值为因子：
E T_R^n<=n! R^(n-1) R_{N,R}，并保留原 history/seed 平均。
OF31 的 power series 使用 n+1 阶矩，系数为 n+1，
求和得到 (1-lambda)^(-2)。令 lambda=1/2 后，OF32 的
4 exp(-u/2) 是**响应加权**的 tail ratio，分母在同一侧准确消去。

第二停止 sigma_{R,u} 从已累积的 P_j=sum_{i<j}a_i 定义。
所有 retained a_j<=R。若发生越界，最后保留的增量至多 R，
故 T_{R,u}<=(u+1)R；若不越界，完整总和至多 uR。
因此去除项只可能在 T_R>uR 上，OF34–OF35 正确。
定义 twice-stopped probability 前已要求 R_{N,R,u}>0。

OF36 的两次条件化等于 full law 条件于 A_R intersect B_{R,u}，
故相对强度相乘；TV<=alpha+delta-alpha delta。
OF37 的 path cap 中额外的 1 恰好支付最后一个 overshoot。
alpha=delta=epsilon/2 时，保留比例至少 1-epsilon，
TV<=epsilon，固定容差时 cap 为 O(log N)。

OF38 中每个 admissible prefix 的概率是实际 upper 的 Bernoulli
conditional factors 连乘；predictable 标签在固定 h、seed 后没有额外权重。
lower 的 r_i 只进入响应定义，没有被放进 upper prefix 概率。
nu 中所有其他历史的零查询和 ordered pair 权重仍然完整。

OF39 在 history、seed、sample 全部积分后只用一个 global normalizer。
分别把每个 seed 的截断结果规范再按原 rho 平均通常会改变法，主稿已排除。
对几乎每个固定 seed 及正条件质量的 marked prefix，q_j、两停止指示
均为该 cylinder 上常数，故 unseen completion 的条件原 FK 法保留。
这不声称 response-tilted 过程本身的下一步 transition 等于 unweighted transition。
任意投影不能增大 TV，所述推论合法。

## 7. 极限、来源与未付项目

新的一边式子先在固定边、固定源截取下过 free boxes；
所需非局部 connection 由原临界 finite-cluster 前件支付。
源截尾再以 2W times tail 统一控制。随后才对原一步原子求和。
一般 h 的 K_h a.s. 有限来自既有 proper history law。

无限公平 scan 的 q 累加、条件未来和两个停止在同一已经构造的
无限空间内完成，随后用 Tonelli 及固定 K 的前件求平均。
没有交换移动源/移动 history/无限盒，也没有引入 E_nu|K|。
W_N 不必对尺度一致有界。每个固定 N 再选择 R_N(alpha) 合法。

审者实际采用/阅读的来源范围如下；这些读取均不额外给予同业票：

| 来源 | 审者真实读域与用途 |
|---|---|
| [SP][sp]，pin 63a39a234d604e289221b6c7de66893e6e23f8b2，blob eb56daf5ed8006712e83bbf71421c4c724e27535 | 新读 LF1–220，包括全部 Sections 0–2、SP1–SP6 和随后开头。采用原顺序、零查询、原 pair 核及固定-history infinite identity；未新读全 SP 或其完整独审。 |
| [MH][mh]，pin e2b23524f92a8807ac1993f75d6ca8f174e81fa8，blob b6c3f672efa74661a22e5d0118b1b03fe135aea2 | 新读完整当前主稿，连续 1–340、341–650、651–结尾。核对完整 outside density、actual prefix law、固定有限删边的临界/source/scan passage、原 pair 平均和两个有限校准。其已有完整独审只按主稿记载保留，本次未读取该独审或重新发 MH 票。 |
| [PT16](../work/prefix-variance-localization-batch-16.md) | 本续接中此前已全文读 512 LF；采用其已完整独审的 inclusive future、uniform first cutoff 及原 history/seed/fairness 范围。SHA256 a54e7c34033bad2cbbf87592c8181e51eff45b2119477cfa78703b653c84d621。 |
| [RT17](../work/response-weighted-tightness-batch-17.md) | 本续接中此前已全文读 618 LF 及相应完整独审；本票逐步复核其在 OF30–OF39 的使用，不声称新 RT 票。SHA256 dfcb8f91cc7256f49278dc768179271b1a2ff846cd72c2d42dbbcd9ec2251552。 |
| [PB18](../work/pinned-prefix-budget-batch-18.md) | 此前全文读 746 LF 及完整非作者独审；本次重读 LF410–580，包括完整 Gaussian 谱部分。完整原谱及有限源 passage 仍按其祖先范围采用，未新读整篇 primary infrared 或 HC。SHA256 715b95740a00417f86cb901890d257c51479cde511dc091d480289149e3c9406。 |
| NI/ER | 作者实际读域已在完整形成记录中披露；本票未追加新全读声称。Gaussian 上界在 OF 中完整再证；ER 的已否定 product 不作本稿下界前提。 |

这批新增价值是原概率下已支付的一步原子、它与实际 outside 响应的相乘，
以及有限尺度正分母使第一次截断也能按相对质量控制。
固定-edge density、FK association、infrared 输入和 PT/RT 是明确既有来源。
没有宣称对整个文献的完备查新；只采用稿件明确的仓内检索范围。

仍未证明：正的宏观 liminf、尺度固定的 R、空间紧性、
固定纯幂与同一个常数、全正实 mesh 的唯一整场及全部 Schwartz 混合矩、
非高斯极限证据、完整 OS/聚类、平滑分离核和全部有限像 Möbius/SCT。
有限尺度非零响应与这一联合目标之间的距离仍如原题所要求保留。

本次数学检查全部手推，**新数学程序 0、旧诊断重跑 0、形式证明器 0**。
工具用于源码读取、文稿保存和文档身份；GitHub plugin 读取正常，未清缓存。
仅写本 unit 此独审记录；未改冻结主稿、peer 文件或远端证明。
作者接受本票后，可将原封未改 OF 主稿作为自然 B21 提交。

[sp]: https://github.com/TheorySwampland/ising-model/blob/63a39a234d604e289221b6c7de66893e6e23f8b2/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.10/work/source-pair-response.md
[mh]: https://github.com/TheorySwampland/ising-model/blob/e2b23524f92a8807ac1993f75d6ca8f174e81fa8/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.10/work/macroscopic-history-loss.md
