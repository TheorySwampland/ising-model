# MG 接续：六点配对界、森林线性缺陷界与增长次数观测

日期：2026-10-08 UTC。Unit：Ising 3.3.3。本文是四项完整受审成果的采用报告；原始三维非高斯共形标度极限问题仍开放。证明正文、非作者审稿、原冻结包与真实执行史分别保存在[材料索引](../input/matching-and-growth/README.md)及[采用审计](../input/matching-and-growth-source-audit.md)。本批不改变任何其他 unit 的文件。

## 1. 原始目标与本批所处位置

目标仍是实际零场、自由态、最近邻且耦合为一的三维临界 Ising：选择一个固定的 \(\Delta_\sigma\in(1/2,1)\) 及一个固定非零常数 \(c\)，使

\[
\Phi_a(f)=c\,a^{3-\Delta_\sigma}\sum_{x\in\mathbb Z^3}\sigma_x f(ax)
\]

在所有实数 \(a\downarrow0\) 上收敛到唯一的随机温和分布，并同时满足全部混合实 Schwartz 矩收敛、归一化两点函数、标量 OS 条件、非高斯性、离对角光滑相关核以及所有适用 Möbius 变换的协变性，包括特殊共形变换。有限森林比较、初始时间导数或某个 SQ/缺陷趋零分支上的观测界均只处理其中的局部研究任务，不能替代这些联合量词。

本批四项结论的适用域如下。四篇主稿及四篇完整非作者审稿原串采用；共有四项完整审查、两位不同的非作者审查者，来源接入和协调者采用阅读均不增加票数。

| 结果 | 已证明内容 | 关键范围与未支付项 |
|---|---|---|
| [FT](../work/tree-sixth-matching-bound.md)，[审查](../work/review-tree-sixth-matching-bound.md) | 任意有限自由铁磁森林、任意六个形式标签、任取八个不同完美配对，\(0\le U_6\le2\sum_M\prod_{\{i,j\}\in M}G_{ij}\)；常数尖锐 | 允许重复物理位置。任取八个的量词尚未推广到有环图 |
| [F6](../work/fixed-matching-sixth-ursell-and-initial-fourth-budget.md)，[审查](../work/review-fixed-matching-sixth-ursell-and-initial-fourth-budget.md) | 一般有限铁磁图及所述自由态/可和源极限，对一个固定参考配对 \(M_0\)，其余八个完全避开 \(M_0\) 的配对满足 \(0\le U_6\le2D_{M_0}\) | 三副本独立路线给 \(9/4\)；尖锐 \(2\) 依赖已发表 CK 四阶比较。不是任意八个或逐固定总电流系数定理 |
| [FG](../work/forest-even-variance-below-l4-threshold.md)，[审查](../work/review-forest-even-variance-below-l4-threshold.md) | 严格树范数间隙下，对任意非负森林源有 \(\operatorname{Var}(m)\le L(\Delta,g)\delta\) | 要求 \(g\max(1,\Delta-1)^{3/4}<1\)；不是全森林统一常数，也不是临界 cubic 的 \(t^2A\) 上界 |
| [GP](../work/growing-degree-and-small-operator-physical-quotient.md)，[审查](../work/review-growing-degree-and-small-operator-physical-quotient.md) | 实际物理 quotient 的多项式投影有显式次数常数，偶源界保留 \(\kappa\)；原 SQ 平面上 \(\kappa\le CS_2/R\)，允许次数随尺度增长 | 连续输出只覆盖指定局部后验的 square-free 多项式，系数可依赖独立位置信息；尚不覆盖输出幅值适配或完整后验 |

## 2. 六点界：组合量词与来源依赖分开

FT 将所有带六个形式标记的树化成四个三价内部顶点的两种形状。删去无标记枝、压缩二价点并以可靠度一的边分裂高价点均保持所需矩。提出公共外叶相关因子后，平衡形状给 \(U_6=16a^2b^2c^2\)；链形给 \(U_6=4a^2bc^2(1+3b^2)\)。链形的十五个配对中只有六个三次跨过中间切割，因此任取八个至少包含两个只跨一次的配对，支付常数二。零相关、断开森林及重合标签不依赖除法处理。六个标签位于同一 Rademacher 自旋时达到等号。

F6 的三副本证明独立于 FT。以 Sylvester 的本地荷迹为输入，混合三点荷三与三点荷一，并在参考配对的八个横截面上平均，可得显式非负量。其 \(1+6+8\) 配对计数与 GKS 给 \(U_6\le(9/4)D_{M_0}\)。一般图的尖锐常数二另由已完整核读的 defect-unit CK 四钟比较提供四阶相关对任意非负成对耦合的单调性，再用乘积累积量恒等式和十六项配对整理推出。CK 的实际混合归一化、共同奇偶迹与重复标签均保留；其作者贡献不转记为本批新结果。

该六点组织可给初始 Gaussian 四阶观测导数的另一组上界 \(6084A\)、\(6276A\)。但已发表 peer331 QL 已由 CK 和 TD 给出更强的 \(2304A\)、\(2496A\)。本批明确保留这个先后关系，不将较弱替代证明写成首次支付初始张量缺口。初始导数有界仍不能推出固定正时间上一致的高阶余项或完整偶源后验界。

旧六环计算仅反驳把某个单禁边 Wick 大界统一压到八项 \(D_{M_0}\) 的尝试；该大界失败不代表实际 \(U_6\) 不等式失败。固定 \(K_{3,3}\) 的程序仅检查九条边各重数一的单个总电流系数，仍不是全图 Ising 定理。F6 的一般概率律证明不声称已支付那个更强的逐系数着色命题。

## 3. 森林广源：严格间隙内由平方根改进为线性

保留原源 \(w\ge0\)、\(V=\operatorname{Var}X\)、实际两副本 allocation 的 \(m=E(X^2/V\mid q)\) 及原缺陷 \(\delta=(3-E X^4/V^2)/2\)。设最大度为 \(\Delta\)，各边 \(g_e=\tanh J_e\le g<1\)，\(b=\max(1,\Delta-1)\)，并要求 \(gb^{3/4}<1\)。定义

\[
C_p=\big[(1-gb^{1/p})(1-gb^{1-1/p})\big]^{-1},\quad
\gamma(g)=\max_{0\le x\le g}x(1-x),\quad
L=2\Delta\gamma(g)\,C_2^2C_4^4 .
\]

FG 对任意非负、非径向森林源证明 \(\operatorname{Var}(m)\le L\delta\)。原 \(Vm\) 的独立边多项式与一个不同的单副本独立 FK 边模型有相同一阶边矩，后者二阶边矩较大。逐项正性只用于方差比较；后者 \(Q/V\) 没有被当成原 paired allocation/FK 的信息加细。

随后在真实独立边模型中保留根分量质量，证明二阶矩向量 \(H\le GF^2\)，以树创新表示支付 \(G\) 的 \(\ell^2,\ell^4\) 范数，再由产品 Efron–Stein 和已发表原源 cavity 缺陷恒等式收尾。常数在上述阈值附近发散，这是其假设的一部分。已发表 FD 的全森林平方根比较仍保留更宽的参数范围；FG 不改写 FD 的冻结历史，也不把树替换成临界三维晶格。

## 4. 原平面上的次数增长与额外算子因子

GP 保留 PAI 的实际 paired Gaussian quotient 及 QPI 的源插入、条件独立噪声、Gaussian Gram 大界和逐层次数剥离。记

\[
K=D_{\sqrt e}\,(G_{ij}^2)\,D_{\sqrt e},\qquad
\kappa=\|K\|_{\mathrm{op}},\qquad B=\operatorname{Tr}K^2,\qquad
A=\sum_i e_i s_{x_i}^2,\qquad C_k=(8k)^{(k+2)^2}.
\]

这里 \(F=Gw\)、\(s_x=F_x^2/V\)。最高条件噪声系数与有限配对计数给出上述显式常数。偶源平方配对图中必有一条正长度的源端路径；只把其余偶次算子幂压入 \(B\)，可留下一个 \(\kappa\)。对于奇数 \(k=2p+1\) 及偶数 \(k=2p\)，相应投影界为

\[
\|\operatorname{Proj}_{\mathcal P_{\le k}}d\|_2^2
 \le C_k A(1+B)^{p(p+2)/2},
\qquad
\|\operatorname{Proj}_{\mathcal P_{\le k}}(m-1)\|_2^2
 \le C_k A\kappa(1+B)^{[p(p+1)-2]/2}.
\]

这里保留常数项及低阶控制变量，不假定不同原始次数正交。QT 的全空间两点上界平方后，在平面内出现可和的三次幂核；与 PC 的完整 Gaussian \(\Lambda_R\asymp\lambda_R/R\) 校准及正 Schur 权重结合，得到任意高度列表、重复物理平面和全部观测副本的 \(\kappa\le CS_2/R\)，其中 \(S_2=\sum_j\alpha_j^2\)。

在原 NDT 固定单副本强度的高度日程下，\(S_2=O(\sqrt{\log\log R})\)。可直接代入显式常数取

\[
k_R=\left\lfloor\sqrt{\frac{\log R}{\log\log R}}\right\rfloor,
\]

得到指定奇源投影 \(R^{-3/2+o(1)}\)、偶源投影 \(R^{-5/2+o(1)}\)。此较大次数须直接计算常数，不能误称满足稿中较强的 little-o 充分条件。有限体积相关先进入实际临界自由态，再取完整可和 Gaussian 源、固定次数的完整观察窗，最后改变半径与有限次数。完整后验是另一个尚未交换的极限。

## 5. 同 unit 并发与同行成果接入

[第93批完整接入](../input/matching-and-growth/own93-intake/read-only-intake.md)保存原总自然剂量 NDT、实际 quotient PAI、固定次数 QPI 与分离平面微观线性连续性 MPC。四份旧审查由一个 retained-profile-continuation 审查者完成；接入本身不增加审查票。NDT 的完整高斯线性恢复不自动转成 quotient 的非线性恢复或 hard-plane 定理。

[peer332 VSE 的限定接入](../input/matching-and-growth/peer332-vse-intake/read-only-intake.md)只采用已完整读过的 VSE 主稿与审稿：第一电流可测的有限种子集在独立原 vacuum 中的一次分量扩张，有平面及 bulk 期望界。反复交替扩张的完整增广分量不由这个一次扩张上界排除。较大 status/source-audit 的字节获取未被写成全文审读，其他未读第78/79批命题不在此作新证明前提。

[peer334 第22批接入](../input/matching-and-growth/peer334-batch22-intake/intake.md)区分原 common-stop 源先验、实际归一化、响应子概率与完整路径概率。该第22批冻结时的正则锚点上界要求本色源为空。准备期间新出现第23批 P/T 源投影及 transverse 支付，正在另作完整只读接入；这里不把第22批历史边界当成第23批的当前全部范围，也不提前把新稿作本批证明前提。一般源费用仍须核清其精确前提与余项。其改变模型的 Curie–Weiss/物理 subdivision 恢复例保留全部参数范围与归属补充，不能当成固定临界 cubic 的反例。接入材料中的一级文献记录仅覆盖所注明的定理陈述，不宣称全文主证明审查。

发布准备时又在同一 unit 观察到第94批 FRA：FK 根质量偏置矩、普通事件向偏置事件的比较及原单有源 current/真实补域 FK 的外接恒等式。原同尺度正 confinement 与外接边数正分位仍是缺口。其主稿、现成审稿、报告与审计由 transport_review 完整[只读接入](../input/matching-and-growth/own94-intake/own94-root-mass-and-attachment-intake.md)；root 完整读52 LF 接入稿及三处导航新增段，未新读该两篇数学正文；已有 SP 和第92/93/94批一并保留。第94批带来的历史 Forum JSON 是既有外部对象的档案，本执行链未发送外部消息，也没有据此推定消息授权。

## 6. 审查、实际执行和后续缺口

FT 与 F6 各由 root 完整非作者审查；FG 与 GP 各由 transport_review 完整非作者审查。各自早先接触、旧稿角色和来源读取范围在审稿中逐项披露。每篇 PASS 均针对准确冻结的主稿，不由摘要、作者自检或文件存在替代。

FT 可恢复记录有五次程序调用：两次依赖导入失败、两次成功 inline、一次保存的 checker 成功；另一个旧报告虽字节相同，其生成调用未恢复，因此全历史总数仍未定。F6 新证明零数学程序，归档其较早一次 \(3^9\) 着色程序。FG 作者有两次开发执行，审查者对最终固定七点 fixture 作一次独立重放；GP 作者及审查者均零数学程序。root 没有为本批重放任何数学程序。身份哈希、文件复制和发布核验不计数学测试。

[SP 的真实发布回执](../input/matching-and-growth/sparse-publication-receipt.json)完整归档：实际提交 8f8818508af9247df89665fea8f7cfb003cb0f07，149 件不可变完整正文回读。MG 自身只有在实际提交、非强制条件更新及所有正文回读完成之后才会生成真实回执；本报告不预填成功。

下一批继续检查实际带源停止记录的平均信息费用，并研究允许连续输出幅值适配之后的观测与剩余高次数能量。候选稿不在本批当作已审定前提。固定正非高斯幅度、正时间完整源预算、一个固定纯幂归一化下的全实 mesh 唯一场，以及完整 OS/Möbius/SCT 条件仍须各自证明。
