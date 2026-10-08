# 第58批：条件 current 似然与预测次模性的精确边界

本批采用 [CL 条件似然](../work/conditional-current-likelihood-and-erasure-budget.md)、[完整独审](../work/review-conditional-current-likelihood-and-erasure-budget.md)，以及 [ST 四点反例](../work/star-prediction-nonsubmodularity.md)、[完整独审](../work/review-star-prediction-nonsubmodularity.md)。这是 hard 观测路线的一个自然批次。原始三维临界 Ising 非高斯共形标度极限仍未解决。

## 1. 作者、完整独审与实际读取

retained_profile_continuation 推导同一原自旋律下的条件似然、精确正负分解、梳形图似然增长和 ST 一般有理参数族。root 提供梳形图的诱导三维嵌入、参与单点边缘均值二次式，并提出 ST 的四点 star、具体参数和条件二值 gain。这些均为作者贡献。

current_six_degree_continuation 对两份冻结稿均无冻结前数学贡献，分别完整独审，于 07:42:46 与07:47:16 UTC 冻结限定范围内 PASS，无必修数学改动。两份审稿出自同一独立 reviewer，不能计成两个不同人的独立意见。作者内部的两种独立计算也不是非作者审稿。

| 原冻结对象 | 字节 / LF | SHA-256 | Git blob |
| --- | --- | --- | --- |
| CL作者 | 18938 / 262 | e2126a40b21193c459fb9dfcd7b2a3c897472d1d225ebffacda02c8971bbae56 | 18b7380020c9b75f5232b9bbb58e2967733d4610 |
| CL独审 | 27413 / 230 | a762ec01deb5134f603d4ac7ffd5f198327b68ed3e1508ac01b2c7bf4e3dfa04 | d3f730bd92ea622a281765ffaaeb858652d302d7 |
| ST作者 | 6429 / 134 | bd6c274fef5aaf778ecbfc0ad59a780031c8f2d7900c178bf6d2ddb6d64a9f0d | b5fb23cd377ae58f2cce59d2c6665ae90e814a76 |
| ST独审 | 12306 / 148 | 6c18d41962cc3b62f55f4d1eeb88eaee95622fae7b8a3d44f8cb1c0a6d9fc91c | a85dec8996a750ec82947229f01cb7c4b47eaa49 |

四份数学正文都完整保留。采用时各加阶段说明，并将 CL 的两处本地缓存来源链接改指同一不可变 commit 的同一 HP/CS 文件；这两项仅改变导航目的地，全部公式和假设保持。[冻结正文](conditional-likelihood-intake/frozen-manuscripts.json)和[全部来源/角色记录](conditional-likelihood-intake/source-identities.json)保存精确对象。root 全文读四篇、作者与审稿的全部 ledger/freeze、ST checker98 LF、全部362 LF输出和21 LF执行记录；CL作者262/来源89来自相邻已完成全文读取，独审230为新全文读取。

HP474 的完整正文由 CL 作者和独立 reviewer 读取；root 从完整 CL/独审重构所需有限 signed-field 恒等式，不冒认这两人的 HP 全文阅读。root 保留已完成 CS218/独审344及第55批采用绑定。没有因引用就扩展所有祖先文献/程序的阅读范围。行政元数据 builder 只按冻结身份核查，不执行为证明。

## 2. 同一原概率律下的精确似然

有限自由、零场、非负有限二体耦合，取非负线性目标 \(Z=\sum_xb_x\sigma_x\)。归一化配分函数为 \(Z_U=2^{-|U|}\sum_\sigma e^{\sum_eJ_e\sigma_e}\)。固定真实完整 source component \(C\)，令
\[
a_C={Z_{V\setminus C}\over Z_V},\qquad
w_Z(C)=W_Z(C)a_C^2,\qquad W_Z(C)=\sum_{x,y}b_xb_yW_{xy}(C).
\]
则 \(\sum_Cw_Z(C)=V_Z=\operatorname{Var}Z\)。此处 \(Q_Z(C)=w_Z(C)/V_Z\) 是原 pair-sourced current 加 vacuum 的分量律，包含重复物理端点；不是四源碰撞条件律，不引入 \(\delta^{-1}\)。

把所有接触 \(C\) 的原边从 Hamiltonian 中取消，得到同一 \(\mu\) 下的正随机变量
\[
L_C=\exp\!\left(-\sum_{e:e\cap C\ne\varnothing}J_e\sigma_e\right),\qquad
r_C^A=E_\mu[L_C\mid\sigma_A]\quad(A\cap C=\varnothing).
\]
\(E L_C=a_C\)。对嵌套避开 \(C\) 的 hard 集，\(r_C^A\) 是同一概率空间中的条件期望，因而方差增加量正好是条件期望增量的平方。真实 pins 产生任意 signed 局部场时，HP 通过绝对可重排的 ghost-current 展开给正的完整分量分组；不将 signed currents 当概率测度。

置 \(P_Z(A)=E[E(Z\mid\sigma_A)^2]\)、\(H_Z(T)=\sum_{C\cap T\ne\varnothing}w_Z(C)\)。对 \(A\cap T=\varnothing\)，
\[
\begin{aligned}
P_Z(A\cup T)-P_Z(A)
={}&\sum_{C\cap A=\varnothing,\ C\cap T\ne\varnothing}W_Z(C)E(r_C^A)^2\\
&-\sum_{C\cap(A\cup T)=\varnothing}W_Z(C)E(r_C^{A\cup T}-r_C^A)^2.
\end{aligned}
\]
第二项不可丢掉后再把第一项认作原 \(H_Z(T)\)：第一项额外含 \(\operatorname{Var}r_C^A\)。CL8?/9? 将所需原命中上界准确约化为这些额外方差被另两项吸收；一般吸收尚未证明。空共同背景或单个共同 pin 可由翻转对称支付，多点不自动成立。

正系数 envelope 的条件 FKG 比较允许非单调、支于观察集外的目标 \(F\)，只要 \(|F(\tau)-F(\sigma)|\le Z(\tau)-Z(\sigma)\) 对 \(\sigma\le\tau\) 成立。此时 \(\Delta_F\le\Delta_Z\)，无须把目标换成平面内部自旋或假设正的任意 signed 系数预算。

## 3. 完整 erasure 记录中的 likelihood 因子

观察集合 \(I\)，每个成功标记独立且概率为 \(\pi_i\)，所有成功/失败 flags 都保留。对分量 \(C\) 定义
\[
\eta_C=\prod_{i\in C\cap I}(1-\pi_i),\qquad
\Xi_C=1+\chi^2(\mathsf P_C^{\rm del}\Vert\mathsf P_C).
\]
这里两种输出都在 \(I\setminus C\) 上用同一个完整 erasure kernel；密度方向是“删除所有 incident-\(C\) 边的输出相对于原输出”。它的密度为 \(E[L_C/a_C\mid\mathsf E_{I\setminus C}]\)。

CL14 给出 hard-minus-erasure gap 的精确分解：正部是 \(\sum_{C\cap I\ne\varnothing}w_Z(C)\eta_C\Xi_C\)，另减去避开整个 \(I\) 的条件似然增量平方。于是
\[
{\Delta_E(Z)\over V_Z}
\le E_{Q_Z}\!\left[\mathbf1_{\{C\cap I\ne\varnothing\}}\eta_C\Xi_C\right].
\]
\(\eta_C=0\) 时按零项处理，不条件化零概率事件；全成功、全失败和空 \(I\) 的退化端点都在原式中核对。所需估计包含似然二阶矩，不能只保留 missed-hit 概率或将密度方向倒置。

单个新 pin 的 CL17–19 把指定 hit-\(T\) 分组和的平均变化写成一个精确二次式：固定其他局部场，以 \(m_i=E\sigma_i\) 为变量，变化为 \(A_2(1-m_i^2)\)。所需符号等价于 \(A_2\le0\)，也就是这个特定分组量对边缘均值的凹性。该一般符号未证，更不是沿任意外场射线的凹性或下文 \(P\) 的次模性。

## 4. 梳形图反例的准确对象

取 \(2m\) 个 backbone 顶点，每点接一叶，边耦合分别固定为 \(J_p,J_l>0\)，最大度3，局部条件方差一致至少 \(\operatorname{sech}^2(2J_p+J_l)\)。全叶观测下，backbone 分量 \(C\) 的 relative likelihood 有
\[
{E(r_C^A)^2\over a_C^2}\ge(1-\rho^2)^{-m},
\qquad \rho=\tanh J_p\,\tanh^2J_l.
\]
证明使用原树边变量独立性、互不共边的叶对 parity 及正确方向的密度 \(L^2\) 收缩；无 current 截断。完整 erasure 后仍有逐对乘积下界
\(\Xi_C\ge\prod_k[1+\pi_{2k-1}\pi_{2k}\rho^2/(1-\rho^2)]\)。

这排除只依赖固定耦合/度数/局部方差下界的单分量常数估计。它**没有**给原 aggregate gap 正下界：该分量原权重恰为
\(w_{xy}(C)=\tanh^{2m-1}J_p\,\operatorname{sech}^{4m}J_l\)，可以同时指数小；只观测叶子时 \(C\) 还避开全部 \(I\)，并非 CL14 正 hitting 项。

用 \(v_j=(j,0,0)\)、\(a_j=(j,0,(-1)^j)\) 可把图实现为三维格点的真实诱导子图，且令 \(J_p=J_l=\beta_c\)。这只是同一临界参数的有限自由子图族，未补回完整无限临界态的外部耦合，也未变成题设 Gaussian strip 恢复反例。

## 5. 四点 star 严格否定更强的次模捷径

在零场 star 上，target 是中心 \(\sigma_0\)，共同 hard 叶为1，新叶为2、3，设 \(r=\tanh J_{01}\)、\(t=\tanh J_{02}=\tanh J_{03}\)。原 tree law 给精确二值 gain
\[
k_t(m)={t^2(1-m^2)^2\over1-t^2m^2}.
\]
令 \(u=r^2,v=t^2\)，则平均预测能量的次模缺陷为
\[
D(r,t)=
{2v^2(1-u)^2((3-v)u-(1+v))\over
(1-uv)((1+v)^2-4uv)}.
\]
所以 \(D>0\) 当且仅当 \(r^2>(1+t^2)/(3-t^2)\)。这是原零场铁磁自旋律和原 hard 记录平均，没有挑一个罕见的 pin 背景代替期望。

取 \(r=9/10,t=1/2\)，四个能量是 \(81/100,262/319,262/319,50567/60200\)，严格正缺陷为 \(141151/19203800\)。独立 reviewer 在新目录仅运行一次固定的16态精确有理枚举，输出与原冻结的完整权重和全部观察 atoms 逐字节相同。[程序及输出](../checks/conditional-likelihood-star/README.md)完整保存。root 已全文读代码、输出和执行回执并再次核验身份，没有加做参数或图搜索。

同一例子中的实际 hard 增益为 \(361/12040\)，而原 double-vacuum hit 质量是 \(7/16\)。因此它符合较弱的 CL8? 比较，不能用来否定该比较或 CL18 指定子和凹性。这里固定耦合不相等，也不是完整无限 \(\beta_c\) 态。

## 6. 极限顺序与剩余任务

CL 的有限恒等式先在固定 \(R,\alpha\)、有限观察和有限目标下通过自旋原子极限，再在同一无限态内用耦合 flags 增大到完整记录。目标按 \(L^2\) 截断，非归一化有限 current 预算保留有序 \(\liminf_k\liminf_N\)；不由局部自旋收敛凭空构造无限 current likelihood。最后才讨论 \(R\)-first 的大强度尾。

[CS55](../work/finite-energy-channel-sandwich.md)的 Gaussian/erasure 两个 hard-gap 尾相等，只能传递另行证明的零值，不能自动给恢复。[第57批回执](publication-batch57.json)保存相邻 AQ 发布，本批两份有限硬观测稿没有把 AQ 的四源碰撞律改用到 \(Q_Z\)。

一般条件增益的原 current 命中上界、likelihood 方差的实际吸收、统一 erasure 预算、原 native/完整 hard 恢复、正 Binder 幅度，以及固定纯幂全网格场/全部 Schwartz 矩和完整非高斯共形联合命题仍开放。
