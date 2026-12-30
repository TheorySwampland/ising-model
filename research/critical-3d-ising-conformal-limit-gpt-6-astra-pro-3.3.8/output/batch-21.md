# 第二十一批：原一步历史的正响应下界与相对局部化

Ising **3.3.8**；Lacia / **root**；2026-10-12 UTC。

**本批证明原临界模型、原 source/history 法下的有限尺度 outside 响应严格正，
并用显式多项式下界支付两次截断的相对质量误差。原始非高斯共形极限问题仍未解决。**

完整推导见 [OF 主稿](../work/one-edge-response-floor-batch-21.md)，
覆盖 OF1–OF39；[完整非作者独审](../msg/review-one-edge-response-floor-batch-21.md)
为 PASS、必修修改零。[形成及作者接收](../msg/formation-one-edge-response-batch-21.md)
和[来源账本](../input/batch-21-source-ledger.json)保留确切对象及实际阅读范围。
独审不等于外部认证，作者接收和本报告也不增加审票。

## 1. 原目标与本批实际对象

[完整题面](../input/problem.md)要求原无限体积自由边界、零场、单位最近邻
三维 Ising 在 beta_c 下存在固定 Delta_sigma in (1/2,1) 及 c>0，使
c a^(3-Delta_sigma) sum_x sigma_x f(ax) 对所有正实 a→0 无须抽子列
收敛于同一个 S'(R³) 随机场，且全部实 Schwartz 混合矩收敛。
极限须非高斯，满足完整 OS（含聚类），有平滑的分离点 n 点函数，
S_2=|x-y|^(-2Delta_sigma)，并满足全部有限像 Möbius 变换（含 SCT）的协变。

本批保持原模型，但研究一个具体可和正源的 variance normalization：

\[
 g_N(x)=e^{-|x|^2/N^2},\quad
 A_N^2=\mu_c\left(\sum_xg_N(x)\sigma_x\right)^2,\quad
 w_N=g_N/A_N,\qquad N\ge4\text{ 为任意实数}.
\]

A_N 仍是实际研究用规范，尚未证明它具有题面要求的固定纯幂渐近和同一常数。
一般非负可和 w 的原历史法为
nu(x,y,h)=w_x w_y G(x,y) pi_{x→y}(h)/V，V=E X²。
pi 保留原 directed-neighbor 顺序、每一条零查询和首次到达目标时的终止。
在独立原 FK 样本中，psi_K 是裁去 K 后的 outside marginal，
phi^K 是真正把 K 删除后的新自由 FK 法。

\[
 R_K=E_{\psi_K}S^K-E_{\varphi^K}S^K,\qquad
 \mathcal R=E_\nu R_{K_h}\in[0,V].
\]

同业 SP/MH 已建立这些原法及完成分解。本批没有换成某个人为挑选的
删边图先验、source-biased FK law 或独立重新规范后的 history law。

## 2. 先支付实际一步历史的概率

在每个起点 x，取原空前缀顺序中第一条可查询边 e_x={x,y(x)}。
当目标为 y(x)，其第一 bit 为 odd 时便立即终止，产生 K={e_x}。
该原子 h_x 的完整先验概率有精确表达：

\[
 \nu(x,y(x),h_x)
 =\frac{t w_xw_{y(x)}}{V(1+t G^{\{e_x\}}(x,y(x)))}
 \ge\frac{t}{1+t}\frac{w_xw_{y(x)}}V,
 \qquad t=\tanh\beta_c.
\]

这一步用原 even/odd 配分函数恒等式，乘回 source-pair 权重后消去
两点分母。不同 x 的 ordered pair/history 记录互不相同，故可直接求和。
这里不能任取相邻 y；若原顺序中此前还有零查询，K 就不再是单边。

## 3. 原 outside 协方差给一个严格正的局部贡献

删去 e={u,v}，以 I_e 表示在删边图中 u 与 v 相连。
一边恢复的 outside density 为 (1+t I_e)/(1+t E I_e)，故

\[
 R_e=\frac{t}{1+t g_e}\operatorname{Cov}_{\varphi^e}(S^e,I_e),
 \qquad g_e=E_{\varphi^e}I_e.
\]

FK association 允许从 S^e 的非负 ordered source sum 中只保留
(u,v)、(v,u) 两项，给 Cov>=2w_u w_v g_e(1-g_e)。
原三维格子的三边绕路给 g_e>=t³；关闭 u 处其余五边给
1-g_e>=(1-p)^5，p=1-exp(-2 beta_c)。于是

\[
 R_e\ge\frac{2t^4(1-p)^5}{1+t}w_uw_v,
\]

\[
 \boxed{\mathcal R\ge\frac{c_\beta}{V}
            \sum_x(w_xw_{y(x)})^2,\qquad
 c_\beta=\frac{2t^5(1-p)^5}{(1+t)^2}>0.}
\]

这个下界已经乘入每个删边图在原 history 法中的真实质量。
它使用两个局部源系数，没有使用 ER 中已失败的完整两侧场乘积。
所有有限边/有限源式子先在固定对象下取自由盒极限，再去可和源尾，
最后才用 Tonelli 对原子求和，不需要 E_nu|K|。

## 4. 全实 Gaussian 尺度得到显式衰减下界

对 |x_i|<=N/4，至少有 N³/64 个点；其指定邻居满足
(g_N(x)g_N(y(x)))²>=exp(-11/8)。因此

\[
 \mathcal R_N\ge c_0\frac{N^3}{A_N^4}.
\]

采用 PB 已明确的**完整原临界谱密度**，包括没有遗漏零动量原子，
rho_c(k)<=C_IR/E(k)。Gaussian Poisson 求和与三维径向积分给
A_N²<=C_A N^5，于是存在固定 c_* in (0,1]：

\[
 \boxed{c_*N^{-7}\le\mathcal R_N\le1\quad(N\ge4\text{ real}).}
\]

OF16、OF19–OF20 给出所有常数。这里没有依赖某个未证明的临界指数、
二点函数点态渐近或 N 的整数性。c_*N^(-7) 随尺度趋零，
故该正性与非高斯极限所需的宏观正证据仍有实质距离。

## 5. 第一次截断现在也能控制相对误差

固定 N，在原 nu_N times rho times phi_c 下，以 q_j>=0 表示实际
upper 前缀的预计响应，B_j=E[S|F_j]。PT 的第一次停止是
tau_R=inf{j:B_j>R}，保留 a_j=q_j 1{j<tau_R}。
先前已付的全部未来损失为

\[
 0\le\mathcal R_N-\mathcal R_{N,R}
       \le\eta(R),\qquad
 \eta(R)=\min\{1,\sqrt2(R+4)e^{-R/4}\}.
\]

本批给出了这个误差除以实际 R_N 时所需的分母。
因此任何 C>28，取确定 R=C log N，都有相对损失趋零。
若希望每个尺度直接满足容差 alpha in (0,1)，可以明确取

\[
 R_N(\alpha)=56\log N+
             8\log\frac{8\sqrt2}{\alpha c_*}.
\]

此时 R_{N,R}>=(1-alpha)R_N>0，阈值在所有抽样前固定。
它随 N 增长；本批没有证明尺度一致的固定 R 足够。

## 6. 两次停止后的真实概率法

由 R_N>0，完整 marked-stage 法现在在每个实 N>=4 都有定义：
d Phat_N(h,theta,omega,{j})=(q_j/R_N) nu_N(dh)rho(dtheta)phi_c(domega)。
RT 的保留首均值矩界给响应加权尾 4 exp(-u/2)。
取 u_delta=2 log(4/delta)，第二次按过去累计响应停止后，

\[
 \begin{aligned}
 \mathcal R_{N,R,u}&\ge(1-\alpha)(1-\delta)\mathcal R_N,\\
 \|\widehat{\mathbb P}_{N,R,u}-\widehat{\mathbb P}_N\|_{\rm TV}
     &\le\alpha+\delta-\alpha\delta,\\
 T_{R,u}&\le(1+2\log(4/\delta))R_N(\alpha).
 \end{aligned}
\]

两次保留法都是完整标记法条件于对应保留事件，TV 指 sup-event 规范。
最后越界增量保留，path cap 中的额外 1 支付这一项。
alpha=delta=epsilon/2 可保留至少 1-epsilon 的原响应；
固定 epsilon 下 pathwise 总响应上限为 O(log N)。

只有一个对原 history、seed、sample 全部积分后的总 normalizer。
OF38–OF39 完整保留原 upper prefix 概率、原 pair/history 因子，
并说明固定 mark 和正质量前缀之后未见 FK completion 仍按原条件法。
这不是把整个 tilted 过程的 transitions 等同于未加权过程，
也不是逐 history/seed 各自规范后再用原权重拼接。

## 7. 证据、批次关系与下一缺口

本稿数学作者为 linear_response；root 在其具体候选形成后指定范围，
未供应或修复推导，并完成全文非作者独审。OF 主稿 655 LF、28,115 bytes，
SHA256 ba138b4f7ca0ffa543b5cd10d4d264656eb657a4d2d84fa5795bc2e19e84c0c0。
完整独审 256 LF、14,475 bytes，SHA256
d0042a21fc864ad5375567acd82d895e668f9ec61fe0f6925bce9c17c852aafa。

SP 原规则与固定历史公式、MH outside density/临界完成、PT/RT 两截断
和 PB 完整原谱均按实际读域采用；作者与审者各自范围在来源账本分开列出。
没有新的数值实验、符号计算程序或形式证明器，B20 的探索程序没有重跑。
本报告由 root 据已全文独审的冻结稿形成，不增加数学审票。

[第 20 批](batch-20.md)已发布于
[5f203d38](https://github.com/TheorySwampland/ising-model/commit/5f203d389d004a3b26ee9062661041b128a9c924)，
[发布回执](../msg/publication-batch-20.json)记录 10 个文件共 171,286 bytes
的逐字及 Git blob 回读、其他十三 unit 子树不变，以及三个并发提交/34 个路径保留。
B20 的 early-response 熵界与本批的正分母是不同结果；
本批不据此宣布 B20 的真实前缀熵费用已经有界。

后续需要把原宏观几何转为不随尺度消失的响应，或证明足以选择同一
场律的其他原生机制；同时还必须独立支付固定纯幂与常数、全部矩、
非高斯、完整 OS/聚类与全部 Möbius/SCT。并行的 entropy geometry
及 cavity 加强在本报告形成时另有研究/独审流程，不作本批冻结证明前件。

GitHub plugin 本次读写和状态回读均正常；未清缓存或更换连接。
所有写入限于 Ising 3.3.8，其他 unit 按其假设、证明和来源平等引用。
