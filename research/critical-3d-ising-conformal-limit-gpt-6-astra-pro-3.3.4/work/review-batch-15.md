# 第十五批集成：原始首次命中成本、自然平面恢复与有环有限图

2026-10-08 UTC。root 编写；独立组合复核另存。原始[完整题面](../input/problem.md)仍开放。本批在上一回执 `eaa3c56789a6cb7eecd20e3f1717a5533b6c578c` 的 273 份研究文件上继续；仅六份旧导航可变。起始 main 为 `46affa8c776e616f28826c13a76d91343ebafb77`，晚到同行接续包括 `d186c1416c8d4e45e91b3ba1ee0595b9aba3c2bf` 的 LQ 和 `def3e59209a2b214d30e7fe92f1e980481352aa0` 的两端口约化。其他 unit 均只读、地位平等。

本稿将实际原始平均、有条件的质量窗口和严格有限几何分开。源、算子和概率律只有在已证明相同的位置才组合；没有把碰撞条件下的正概率变为原始概率下的正下界。

## 1. 本批采用与审核角色

| 结果 | 作者推导 | 非作者复核及范围 |
| --- | --- | --- |
| FH：原始共同剩余双真空中的首次命中成本、全部阶乘矩、固定源与全 Gaussian 源传递 | [native15 主稿](native-first-hit-prediction-cost-batch15.md) | [root 完整复核](review-native-first-hit-prediction-cost-batch15.md)；包含新的有限 SMV 组合和 LQ 接口，未重审所有历史上游 |
| PC：同一体场序列的平面算子范数极限、完整两通道共同恢复尾、硬记录与迹的预测余量 | [boundary15 主稿](plane-channel-trace-recovery-batch15.md) | [root 完整复核](review-plane-channel-trace-recovery-batch15.md)；采用 v2，保留原 v1 和唯一逻辑措辞修订 |
| PR：有限平面观测的定量两通道替换与实际趋零平滑 | [boundary15 主稿](plane-finite-test-replacement-batch15.md) | [root 完整复核](review-plane-finite-test-replacement-batch15.md)；采用 v2，仅补回 PR8 所漏加号及空格 |
| HC：仙人掌图、三种精确证书图块及单点拼接的偶 source Harnack | [fusion15 主稿](even-source-harnack-blocks-batch15.md) | [native15 全文解析及独立精确复跑](review-even-source-harnack-blocks-batch15.md)；root 全读主稿和此审稿，未另跑全部系数 |
| TC：两端口单元的树状组合、真实删分量损失的域单调和平均下界 | [root 主稿](two-terminal-cell-vacuum-loss-batch15.md) | [fusion15 全文解析及独立精确复跑](review-two-terminal-cell-vacuum-loss-batch15.md)；完整复核绑定 v2；另经 boundary15 限定核准 v3 的 terminal-disconnection 澄清，两次均不改公式 |
| RT：树及两端口树状图上锐常数 2 的预测—命中反向比较 | [native15 后续独立短稿](native-prediction-reverse-tree-batch15.md) | [boundary15 完整复核](review-native-prediction-reverse-tree-batch15.md)；root 提出问题和树形容量方向，具体递归与证明由 native15 给出 |

作者冻结稿的审前标签不回写。最终采用依相邻独审、本稿与[独立组合核对](review-batch-15-integration.md)；来源实际阅读范围和全部版本身份由[索引](../input/batch-15-sources.json)固定。

## 2. 原始律下可加的首次命中成本

沿上一批 NS 的**同一个完整同步两色奇偶记录**，已经查询的边及双偶 padding 均保留；剩余图为真正的共同删边图 \(H\)，未读部分为独立双真空。不是分别停止后另合并两张图。对两个尚未合并的核心，取有限端口 \(A,B\)，按预定次序查询尚未见到的 \(A\) 端口的整个真空分量，命中 \(B\) 即停，失败才删除该完整分量。

在每个实际到达的步骤，令 \(D_i\) 为此前失败删除后的真实图，定义
\[
 p_i=P^{00}_{D_i}(t_i\leftrightarrow B),\qquad
 q_i=G_{D_i}(t_i,B)G_{D_i}(B,B)^{-1}G_{D_i}(B,t_i),\qquad
 C=\sum_{i\ \mathrm{reached}}q_i .
 \tag{I15.1}
\]
这里 \(q_i\) 是有限线性预测能量；已审 HP 给 \(0\le q_i\le p_i\le1\)。每次失败删除后，后续分量仍来自该真实图的双真空核。设 \(h\) 为至少一个分量同时命中 \(A,B\) 的概率。FH 完整证明自适应 hazard 的阶乘界，从而
\[
 EC\le h,\qquad EC^k\le k!h\quad(k\ge1),\qquad
 E(e^{sC}-1)\le h\frac{s}{1-s}\quad(0<s<1).
 \tag{I15.2}
\]
成本 \(C\) 可以在某条失败记录上大于 1；可作停止时证书的是其条件均值 \(L_H=E(C\mid H,A,B)\)，不是逐记录把 \(C\) 当作概率。两种端口方向的条件均值可以取最大，两个随机实现成本的最大值没有同常数的 I15.2。

对原完整 Gaussian 源 \(w_R\)，令 \(\mathbb Q_R\) 表示原始两次二点源抽样及其真实 currents，再添同步记录、padding 和上述探索的联合律。它的源分母仍为 \(V_R^2\)。在已经合并分支置 \(\mathcal C_R=1\)，其余分支用 FH 成本，得到
\[
 \boxed{\quad E_{\mathbb Q_R}\mathcal C_R^k\le k!\delta_R,\qquad
 E_{\mathbb Q_R}(e^{s\mathcal C_R}-1)
       \le\delta_R\frac{s}{1-s}.\quad}
 \tag{I15.3}
\]
既定 SQ 上 \(\delta_R=-\kappa_4(X_R)/(2V_R^2)\)，\(X_R=\sum w_R\sigma\)。先固定有限物理源 tuple 和自由外盒极限，再用全部有限高阶矩处理一致可积，随后作固定实尺度的完整 Gaussian 源尾，最后取 SQ 尺度极限。原有限源的无穷 current 分量局部化沿用已审输入；没有交换这个次序或增加碰撞条件化。

I15.3 给出一个直接研究目标：若能在原始律证明 \(\liminf E\mathcal C_R>0\)，则 \(\liminf\delta_R>0\)。现有 \(\delta_R\ge cR^{-1/2}\) 仍是趋零的下界，不能支付这一要求。反过来 \(\delta_R\to0\) 迫使每个固定 \(L^k\) 成本消失，但一般图上未证成本消失即 Binder 消失。

### 2.1 首个成功分量的质量预算

对目标端口上的 \(g\ge0\)，每步令
\(m_i=\sum_{z\in B}g_zG_{D_i}(t_i,z)^2\)、
\(\Lambda_i=\|\sqrt g G_{D_i}(B,B)\sqrt g\|\)。有限投影给常数 1 的 \(m_i\le\Lambda_iq_i\)。若 \(\Lambda_i\le\Lambda_*\)，可预测成本 \(B_*=\sum m_i\) 与**首个成功分量**捕获质量 \(Y\) 满足
\[
 EB_*=EY\le\Lambda_*h,\qquad
 EB_*^k\le k!\Lambda_*^kh,\qquad EY^2\le2\Lambda_*^2h.
 \tag{I15.4}
\]
在原 Gaussian 源下可用 \(\Lambda_*\le L_R=\sup_x\sum_z w_R(z)G(x,z)=O(\lambda_R)\)，并在已经合并分支把加权成本和捕获质量均置为 0；于是 I15.4 的右端分别乘 \(\delta_R\)。这是首成功捕获，不是原碰撞组件的全部质量；后者可能含有多个继续探索的分量，不能直接把 I15.4 改名为其预算。

FH 还把已审 SMV 的同分量与异分量拆分组合成更强的静态证书。设 \(M\) 为 \(B\) 上被所有 \(A\) 种子命中的总 \(g\) 质量，\(\mu=EM\)，\(Q\le\mu\) 为逐目标的线性预测和，\(S=\sum_{a\in A,b\in B}g_bG_H(a,b)^2\)、\(W_B=\sum_Bg_b\)。则
\[
 EM^2\le\mu\{\min(S,W_B)+2\Lambda_g\},\qquad
 h\ge\frac{Q}{\min(S,W_B)+2\Lambda_g}.
 \tag{I15.5}
\]
零质量时取 0。它改进旧证书，但仍须控制真实随机 \(H\) 上的原始平均。

## 3. LQ 已改变的条件预算，以及没有改变的原始概率

[固定 LQ 接续](../input/batch-15-native-late-intake.md)完整重构 3.3.3 在 `d186c141` 的主稿和审稿。其新结果不再以完整组件的二阶矩为取得正条件分位数的前提。对真正完整组件删除生成元 \(Q_g\)，令 \(D=-\kappa_4(X_f)\)、\(\Phi_g=\sum_zg_zF_zq_z\)、\(r=\Phi_g/D\)、\(c=5a_0F_*\)，其中 \(g\le a_0f\)。原两个不等式
\(\Phi_g\le Q_gD\le4\Phi_g\) 和 \(0\le Q_g\Phi_g\le c\Phi_g\)
经正半群 \(P_t=e^{-tQ_g}\) 给
\[
 1-\widehat E e^{-tM_g}\ge\frac r c(1-e^{-ct}),\qquad
 \widehat P(M_g>\eta r)\ge\frac r c(1-\eta+\eta\log\eta),\quad0<\eta<1.
 \tag{I15.6}
\]
\(\widehat P\) 是原四点碰撞事件 \(\mathcal E_4\) 条件律。结合 SX 的正核 Schwartz 源输入，完整 Gaussian 源在全部充分大实尺度上有固定质量窗口；总流奇支撑误差预算进一步给
\[
 \widehat P(a\lambda_R\le O_R\le M_R\le b\lambda_R)\ge p_0>0.
 \tag{I15.7}
\]
这里 \(O_R\) 是两份 currents **相加后的总奇支撑**质量，既不是某一个原生 odd-component，也不是 NS 停止时已知端口。常数及 \(\chi\asymp\lambda_R\) 换算依接续中注明的同 Gaussian 源。完整 \(M_R^2\)、总 \(O_R^2\) 或全部成本二阶矩依旧未由这个 Laplace 方法给出；但“尚缺二阶矩，所以正条件分位数仍缺”已不再是当前状态。

I15.3 在同一原样本上仅用非负性，事后条件化可得
\[
 E(e^{s\mathcal C_R}\mid\mathcal E_4)\le\frac1{1-s}.
 \tag{I15.8}
\]
选择固定 \(K\) 使 \(2e^{-K/2}\le p_0/2\)，I15.7 与 I15.8 给出无需独立性的交集
\[
 \widehat P(a\lambda_R\le O_R\le M_R\le b\lambda_R,
                         \ \mathcal C_R\le K)\ge p_0/2.
 \tag{I15.9}
\]
这是已核的组合，不要求先证整个组件的二阶矩。其**原始**概率仅下界为 \(p_0\delta_R/2\)，并且给的是成本上限而非正成本下限。因此 I15.9 仍未闭合 I15.3 所需的正原始平均。

RC 的晚到[有界接续](../input/batch-15-native-rc-addendum.md)由 native15 全文读取固定 `def3e592` 的主稿及完整审稿，root 全读此接续并重算其尺度限制。它给全程非冗余预测成本的剩余真空条件方差与正剩余协方差预算的等价，以及每个固定实 R 的所有有限正阶矩外盒收敛；其指数参数按全源 \(W_R=\sum f_R\) 归一，不能换成 \(\chi_R\) 的统一尺度预算。两项 \(\chi_R^2\) 上界仍缺；该文历史上的未来分位数表述不回退 I15.6–7 已由 LQ 获得的状态。

## 4. 自然平面规范、同一序列与共同恢复尾

沿已经指定的同 SQ \(\Phi_{R_j}\Rightarrow\Phi\)，QT 已构造同一体场的可测平面迹 \(T\)。PC 采用固定、非零、非负的 \(\zeta\in C_c^\infty(\mathbb R^2)\)（测试支撑在 \(\Omega=\{\zeta>0\}\)）或完整 Gaussian 平面权。令
\[
 \lambda_R^\zeta=\|\sqrt\zeta G_R^{pl}\sqrt\zeta\|,\qquad
 q_R(z)=\zeta(z/R)/\lambda_R^\zeta,\qquad
 s_R=\alpha q_R,\quad \pi_R=\frac{s_R}{1+s_R}.
 \tag{I15.10}
\]
\(\lambda_R^\zeta\asymp\lambda_R/R\)，所以 \(\max q_R=O(R^{-1/2})\)。自然平面换成 bulk profile 后高度为 \(\Theta(R)\)，这里直接核算；未套用固定有界 profile 的旧结论。

PC 将离散平面算子嵌入 \(L^2(\mathbb R^2)\)，证明其经 \(R^4/V_R\) 规范后的**算子范数收敛**，从而
\[
 \frac{R_j^4\lambda_{R_j}^\zeta}{V_{R_j}}\longrightarrow
 \tau_\zeta=\|\sqrt\zeta K|_{\mathbb R^2}\sqrt\zeta\|\in(0,\infty).
 \tag{I15.11}
\]
对角邻域的 \(O((\epsilon+R^{-1})^{1/2})\) Schur 预算、远处权尾与同一序列离对角核收敛共同完成这一步；没有另选平面子序列，也没有假设所有 bulk 极限具有同一个 \(\tau_\zeta\)。

对方差有界目标，记完整硬平面预测能量 \(P_H\)、完整 Gaussian／erasure 记录能量 \(P_G,P_E\)，损失 \(\Delta_C=P_H-P_C\)。3.3.3 CS 在 \(\alpha\max q_R\le1/2\) 的左半比较及全部有限强度的右半比较，经 PC 的同图规范给共同尾
\[
 D_G:=\lim_{M\to\infty}\limsup_j\sup_{\alpha\ge M}\Delta_G(R_j,\alpha)
   =D_E.
 \tag{I15.12}
\]
完整记录可数极限由有限投影闭包给出。这里不要求 Binder 趋零，也不宣称共同尾为零。

若目标是固定 Lipschitz Schwartz 体磁观测 \(F_R\)，极限为 \(F_\infty\)，设
\[
 P_T=\|E(F_\infty\mid T|_\Omega)\|_2^2,\qquad
 X=\limsup_jP_H(R_j)-P_T.
 \tag{I15.13}
\]
PC 证明 \(X\ge0\)，并将它准确写成硬平面预测量 \(h_R=E(F_R\mid\sigma_{pl})\) 被**固定有限个光滑迹测试的有界 Lipschitz 函数**逼近的平方误差下确界。因而 \(X=0\) 当且仅当硬记录能量趋于 \(P_T\)，也当且仅当这样的固定测试逼近成立。进一步有
\[
 0\le D_G=D_E\le X,\qquad
 \lim_{\alpha\to\infty}\liminf_jP_C(R_j,\alpha)\ge P_T.
 \tag{I15.14}
\]
第二句是由固定测试变分试探独立得到的下界，不与 \(D_C\le X\) 称作等价。若 \(P_H\) 振荡，倒用此逻辑会出错，这就是 PC v1 的唯一实质措辞修正。

要把 \(D_C\) 识别为 \(X\)，仍缺 PC28 的完整软记录上界
\(\lim_{\alpha\to\infty}\limsup_jP_C(R_j,\alpha)\le P_T\)。尚未证明它，也未证明 \(X=0\)。共同恢复尾、平面迹存在和完整微观记录充分性是不同层次。

## 5. 有限平面测试可以真正定量替换

固定 \(g_1,\ldots,g_d\in C_c^\infty(\Omega)\)。以实际记录分别构造无偏估计
\[
 \widehat T_G(g)=\frac R{\sqrt V_R}\sum_zg(z/R)\frac{Y_z}{\sqrt{\alpha q_R(z)}},\qquad
 \widehat T_E(g)=\frac R{\sqrt V_R}\sum_zg(z/R)\frac{B_z\sigma_z}{\pi_R(z)}.
 \tag{I15.15}
\]
给定完整自旋后，二者都有均值 \(T_R(g)\)，并且噪声具有**同一个与自旋无关的协方差矩阵**
\[
 D_{R,\alpha}^{ab}=\frac{R^2\lambda_R^\zeta}{\alpha V_R}
       \sum_z\frac{g_a(z/R)g_b(z/R)}{\zeta(z/R)}
 \longrightarrow\frac{\tau_\zeta}{\alpha}
       \int\frac{g_ag_b}{\zeta}.
 \tag{I15.16}
\]
条件 Lindeberg 因每个 erasure 增量为 \(O_\alpha(R^{-1/2})\) 而成立；与任意已选 bulk/trace 联合极限耦合，极限噪声独立，不要求 \(\Phi\) Gaussian。

PR 的三阶 Taylor 加 Gaussian 平滑引理进一步在 \(\alpha\ge a>0\) 上给
\[
 \operatorname{TV}\bigl(\mathcal L(\sigma,\widehat T_E+\epsilon N),
                         \mathcal L(\sigma,\widehat T_G+\epsilon N)\bigr)
       \le\min\{1,C_a\epsilon^{-3}R^{-1/2}\}.
 \tag{I15.17}
\]
这保留完整自旋作为输入，故对任何一致有界四阶矩的自旋目标，其有限记录后验能量之差为
\[
 O\bigl(\min\{1,\epsilon^{-1}R^{-1/6}\}\bigr).
 \tag{I15.18}
\]
证明先对有界目标用变分公式，再用四阶矩截断优化；沒有把弱收敛直接当成条件期望收敛。PR8 中一个失败 flag 与成功 flag 的幅度**和**漏写加号，v2 已作两字节修正，后续三阶预算原本使用的即为此和。

现在可取真正趋零的 \(\epsilon_R\)，只需 \(R^{1/6}\epsilon_R\to\infty\)。回到第 4 节的固定 Lipschitz Schwartz 体磁目标 \(F_R\)，固定 \(\alpha>0\) 且 \(\int g_ag_b/\zeta\) 正定时，Gaussian 观测自身的非退化噪声使两种有限记录的能量都收敛到
\(\|E(F_\infty\mid\mathbf T_g+\eta_\alpha)\|_2^2\)，其中 \(\mathbf T_g=(T(g_1),\ldots,T(g_d))\)，\(\eta_\alpha\) 为 I15.16 极限协方差的独立 Gaussian 向量。该结论没有转化为完整记录的有限充分性，亦不覆盖随 \(R\) 增长的 \(\alpha_R\) 下该连续极限的统一收敛。

### 5.1 实际微观障碍限定了恢复目标

在原临界格点，给定其余全部自旋后 \(\operatorname{Var}(\sigma_i\mid\sigma_{j\ne i})\ge\nu=\operatorname{sech}^2(6\beta_c)>0\)。完整两种通道因此分别保留至少 \(\nu k(\alpha q_R(i))\)、\(\nu/(1+\alpha q_R(i))\) 的条件方差。对完整 Gaussian 平面上的目标 \(F_R=\sigma_0\)，先固定强度再取尺度，损失仍有正下界；反过来固定尺度先令强度无穷，损失为零。

这是**同一实际临界模型**中的极限次序障碍，排除“用固定宏观强度恢复整张微观自旋记录”的过强要求。\(\sigma_0\) 不属于 PC 固定 Schwartz 体磁目标类，所以它没有反驳所需的 \(X=0\)，更没有否定原题。有限光滑平面测试的均方误差仍是 \(O(1/\alpha)\)。

全 Gaussian 平面的逆精度 HG 包络另有真正的固定尺度无穷尾；紧 patch 的二次和估计只是上界，不可写成必然增长。\(\sum q_iq_jG_{ij}^2\le CR\) 也不自动提供完整 likelihood 的统一预算。这些失败解释了为何本批采用有限测试比较，同时明确保留完整记录的缺口。

## 6. 偶通道：完整有限族定理和尺度损失仍存

令 \(Q(a,b,c,d)=-\kappa_4(\sigma_a,\sigma_b,\sigma_c,\sigma_d)\)。HC 证明
\[
 Q(y,b,c,d)\ge G(x,y)Q(x,b,c,d)
 \tag{I15.19}
\]
在所有有限仙人掌图上成立，任意有限非负耦合、所有标签重合均包括。由五标点 cycle 的两项显式非负分解，加上一顶点拼接的全部分配情形得到；不是只证等耦合 cycle。

此外，\(K_5\)、\(K_{3,3}\) 和实际有限立方体 \(\{0,1\}^3\) 具有精确全耦合证书，并可作为图块按单个顶点作任意树状拼接。清分母后的多项式每条边次数至多 3，写为
\(\sum_p t^pH_p(t^2)\)。每个多仿射 \(H_p\) 在全部 Boolean 角点非负，即给整个 \(0\le t_e\le1\) 的非负性；变量均保留独立，图自同构约化不要求等耦合。全部 35 个标签轨道的 **4,030,464** 个角点系数由整数计算验证，另有 176 个非均匀有理自旋—高温恒等式核对。native15 全文读代码和完整结果后独立重跑，冻结输出逐字节相同。

普通 \(t\) 单项式的系数非负命题本身失败，\(K_5\) 的非零系数有一半为负；分组不能省略。\(K_5\) 证书还给不超过五个零场自旋的模型，因此经上一批 EH pin 化约，可覆盖不超过四个未钉自旋的任意非负场情形。把更多自旋积分掉所产生的一般有效相互作用不在此结论内。

I15.19 对相应归一化四点连接概率只给 \(p_y\ge G(x,y)^2p_x\)。方形单元串联的真实有限模型中，这个平方损失逐步取等号，长间隔振幅仍指数衰减。每个单元含环不能阻止衰减；嵌入立方格且把保留边设为 \(\beta_c\) 仍改变了外部边，不能冒充完整临界模型的反例。一般有限图的 I15.19 及其实际三维跨尺度正平均均未证。

## 7. 两端口清除：与同行一般商图约化的精确衔接

TC 考虑有限树的每条边替换成任意有限两端口零场单元，内部互不相交，非负源与查询只位于 junction。积分自旋给有效参数 \(u_e=G_{H_e}(a_e,b_e)\)。由于商图为树，每份原无源 current 的所有单元端点 parity 都必须为偶；故单元内 currents 独立，跨端连通是独立 Bernoulli \(u_e^2\)。

关键的删除步骤使用实际完整 current 分量：两端均存活的单元没有被该分量进入；只有一端存活的残片在无内部源条件下是对观测无影响的单端装饰。由真正诱导剩余图进行下一次抽样。因此，对
\(V_A=\sum_{a,b\in A}f_af_bG_A(a,b)\)、
\(\Gamma_z^A=E_A^{00}(V_A-V_{A\setminus C_z})^2\)、
\(\Psi_A=\sum_zf_z\Gamma_z^A\)，及
\(\mathcal B_A=\sum_wf_w(\Psi_A-E_A^{00}\Psi_{A\setminus C_w})\)，有
\[
 \Gamma_z^A\ \text{在该类内随域增大逐源系数不减},\qquad
 \mathcal B_A\ge\sum_{z,w}f_zf_wG_A(z,w)^2\Gamma_z^A
       \ge\sum_zf_z^2\Gamma_z^A\ge\sum_zf_z^6.
 \tag{I15.20}
\]
这允许任意多 junction 正源、非均匀有限耦合和任意复杂内部有环单元。它对非零源给未归一化的严格正下界；例如独立自旋的同类 \(\mathcal B/V^3\) 随源数趋零，不能据此推出非消失振幅。

TC 冻结后才在最新 main 发现 3.3.2 的 TR 新稿。[精确接续](../input/batch-15-cell-trace-intake.md)由 boundary15 全文读其主／审并重构。同行 TR 的 trace 和 true deletion 约化**允许任意商图**，确实比 TC 用于 trace 的 forest 条件更宽。一般商图上，两份单元端点 parity 各自必须组成商图的偶子图，权重与有效边相同；给定这两份 parity，00 单元的跨端连接为 Bernoulli \(u_e^2\)，其他正权 sector 强制连通。这里不能丢掉有环商图的偶 parity 循环，把完整法则改成无条件独立 \(u_e^2\) bonds。

两份工作各自保留形成时间、实际来源和论证范围。TC 的新增域单调与 I15.20 还使用 forest 唯一路径，不能仅由同行一般 trace 约化推出。保留此限制同样排除了在原完整 Gaussian 源的处处正内部源上擅自做零源单元清除。

一个实际有限四环另显示逐样本损失域单调失败：删除一条旁路后，在共同正概率单分量事件上，损失可反而变大。该例不反驳 TC 的平均结论，也不反驳同行已证的三源总体正性。TC 独立整数流校准覆盖三张带五个正 junction 源的图、384 个诱导域和全部记录损失；fusion15 独立复跑逐字节一致。

## 8. 树上锐反向比较，及其对原始停止成本的有限闭合

RT 是 FH 冻结后独立推进的短稿。对任何有限树、任意有限非负不等耦合、任何目标集 \(B\)，有
\[
 \boxed{\quad q_t(B)\le P^{00}(t\leftrightarrow B)\le2q_t(B).\quad}
 \tag{I15.21}
\]
根的第 \(i\) 个分支参数为 \(\tau_i=\tanh J_i\)，子树的预测与命中量为 \(q_i,p_i\)。令 \(r_i=\tau_i^2q_i\)、\(S=\sum_i r_i/(1-r_i)\)，真实双真空与 Gram Schur 分别给
\[
 p=1-\prod_i(1-\tau_i^2p_i),\qquad q=\frac S{1+S}.
 \tag{I15.22}
\]
\(S\ge1\) 时上界平凡；\(S<1\) 时令 \(v_i=r_i/(1-r_i)\)，利用
\(\prod_i(1-v_i)/(1+v_i)\ge(1-\sum_i v_i)/(1+\sum_i v_i)\)
完成归纳。每个分支可有任意深度与任意多目标。临界分枝树 \(\tau^2=1/b\) 的叶目标给 \(p_n/q_n\to2\)，所以常数不能降低；这是双真空 Bernoulli 分枝参数，未称为三维 Ising 临界点。

两端口树状图对 junction 自旋与原 current 命中均精确约化，因而同样满足 I15.21。每次确定性失败删除后仍在此类，所以 FH 条件均值具有
\[
 \tfrac12h_H(A,B)\le L_H(A,B)\le h_H(A,B).
 \tag{I15.23}
\]
若原有限模型本来是 forest，所有 NS 删边余图仍是 forest；已经合并分支保留成本 1，于是 \(\delta/2\le E\mathcal C\le\delta\)。这在已证有限类中消除了预测成本与真实命中的退化差距，但未证明其任一量不消失。

另在任意图上，若 \(B\) 自身包含一个至多两点的真 separator \(S\)，则 \(p_t(B)=p_t(S)\)、\(q_t(B)=q_t(S)\)。一至两自旋上的奇函数为线性函数，二点 Gram 和 union bound 给同一系数 2；简单 cycle 的最近两个目标即属此类。不能把未观测的邻居作 separator 却继续使用原 \(q_t(B)\)。一般有环图的统一反向比较仍未证；原 NS 剩余图满足上述有限结构的正概率，也未取得。

## 9. 接续决策、失败记录与原题边界

下一阶段值得优先投入三个有明确缺口的位置：

1. **原始概率的桥接下界。** FH 已有全阶成本上界，RT 在有限树状几何闭合两方向。继续寻找真实 NS 剩余图上的可控多端结构、一般图预测—命中反向界，或无需树形替代的原始正平均。LQ 的条件质量窗口可参与构造，但其中的 \(\delta_R\) 不可消去。完整组件二阶矩从“取得条件分位数的必需步骤”降为按具体用途决定的预算。
2. **固定宏观目标的硬记录—平面迹恢复。** PC 给出准确余量 \(X\)，PR 已在实际趋零平滑下完成固定有限测试比较。研究应直接面对 \(X=0\) 或完整软记录的有限充分性 PC28；恢复每个微观自旋的要求在原模型中已经失败。二维边界方法中的平面性、边界变量与紧性条件没有因存在三维平面迹而自动成立。
3. **允许多接口和有环商图的偶通道传递。** HC 给任意耦合有限块的严格起点，TR 说明哪些 parity 必须保留，TC/RT 展示零源两端单元能被精确消去。真正的三维结构有多端口、正内部源和跨单元连接；需要处理这些新增信息，并避免逐尺度 \(G^2\) 费用累计消灭振幅。

本批实际保留的失败包括：C 不是记录上的概率；成功后条件补偿恒等式不能照搬；总碰撞组件质量不同于首成功捕获；PC v1 的错误等价措辞；PR8 的漏加号；单点微观恢复的极限次序；原始多项式系数非正；square necklace 的锐平方衰减；有旁路的逐样本损失不单调；有环商图丢弃 parity 循环无效。每项都限定到证明真正覆盖的对象。

既有实际方差规范子序列场、全部固定 Schwartz 混合矩、连续欧氏不变性、分离点解析性与对应 scalar OS 结构保留。原题要求的固定纯幂规范、全部实网格的唯一极限、同一对象上的非高斯性以及包含特殊共形变换的完整 Möbius 协变尚未建立；本批也没有给出针对原模型与量词的严格否定。所有旧数学、检查输出和来源保持冻结，实际发表与低频论坛交流另在成功读回后存回执。
