# 第47批：原临界高斯探针的两端口刚性与有限自旋信息界

**Unit：Ising 3.3.9。2026-10-13 UTC。原问题 OPEN，未证明也未反驳。**

本批闭合两条原尺度的绝对估计：GTR 控制真实两端口区域的相互作用损失，GPI 控制完整实际观察对任意有限组物理自旋提供的信息。二者都沿用原临界自由态及完整高斯源的归一化，没有用有限体积的另一个归一化替换。GPI 还构造固定尺度下的真实无限自旋／噪声实验并完成信息界的传递。局部绝对控制尚未支付完整似然加权四点张量与正归一化第四幅度。

## 1. 原目标与本批地位

目标仍是指定最近邻、单位耦合、零场三维临界 Ising 无限自由态，存在固定 c>0、Delta_sigma∈(1/2,1)，使 c a^(3−Delta_sigma) Σ_x sigma_x f(ax) 随所有正实 a↓0 收敛到唯一实 S-prime 非高斯场；须有全部实 Schwartz 混合矩、正规范化纯幂二点函数、完整标量 OS 与 clustering、分离核光滑，以及所有有限像 Möbius／特殊共形变换协变。高斯只是当前证明路线的探针，未替换上述全题。各 unit 地位平等，结论依据假设、证明、来源与实际审查判断。

两份完整主稿为 [GTR](../work/critical-gaussian-two-port-rigidity.md) 与 [GPI](../work/critical-gaussian-pin-information.md)。GTR 的实际作者为 RS、唯一完整非作者非盲审者为 OR；GPI 的实际作者为 root、唯一完整非作者非盲审者为 RS。两位实际作者均已亲自完整接收最终审票，各计1票；root 的阅读、采用和本批整理均新增0票。历史交叉角色明确披露，不包装成盲审或全无来源关系。

## 2. 共同原尺度参数

写 G 为指定无限临界自由态二点函数，w_R 为原高斯权，保持

\[
 \lambda_R=\sum_x w_R(x)G(x),\qquad
 B_R=\sum_x w_R(x)G(x)^2,\qquad
 \delta_R=B_R/\lambda_R,\qquad q_R=w_R/\lambda_R.
\]

两个独立自旋副本仅用于证明 G² 正定，不改变任何实际观察或 current 律。正定谱表示结合格点高斯 Fourier 非负性给出每个整数 a 的卷积最大值不等式。原红外界 G(x)<=C/(1+|x|) 在 L=ceil(sqrt(lambda_R)) 内外分割，得到

\[
 0<\delta_R\le\min\{1,C\lambda_R^{-1/2}\}\longrightarrow0,
 \qquad \sum_iq_R(i)G(i-a)^2\le\delta_R.
\]

这里只调用既有 SFA 的原状态、红外界和 lambda_R 发散，不假设临界指数或纯幂渐近。结论对所有实 R 成立；在任意有限自由子图，原 q_R 的非负限制和相关单调性给同一个上界。SFA/BQC 保留原有成果地位，不增加祖先审票。

## 3. GTR：真实两端口区域的绝对刚性

对于原物理图中外部仅经 a,b 与内部 B 相连的区域，保留每个内部观察坐标。四个固定端点边界配分函数定义有效耦合 K_B，令 e_B=K_B(0)−K_B(O_t)。既有 TPL 的精确单点边界影响和本批原尺度卷积界给 eta_B<=min(2rho,4delta_R)。由已闭合的实际生成元与 TCI 曲率估计，

\[
 E e_B(t)\le2t\delta_R,\quad
 E\|\nabla e_B(t)\|^2\le2\rho t\delta_R,\quad
 \int_0^T E\|\nabla^2e_B(t)\|_{HS}^2dt\le12\rho T\delta_R.
\]

主稿还给出指数矩、各阶整数矩和固定区域的停止时刻界。对 t>0，E[exp(e_B/t)−1]<=15delta_R；路径上界为 P(sup_{u<=T}e_B(u)>=r)<=2Tdelta_R/r。后者来自非负损失及上漂移界，不假设 e_B 是下鞅；没有免费对所有区域同时取最大值。

初始原一次 Gram 记录独立于实际自旋／噪声样本时，可以先选区域再平均以上绝对界。似然加权版本仍保留全部 L、M1、entry/record 不同梯度费用及正确系数，例如主稿给出的分别适用的曲率费用为

\[
 \int_0^T K_*(t)dt
 \le4\delta_R\left[4L(T)+4\int_0^TM_1(t)dt+5\int_0^TL(t)dt\right].
\]

右侧尚未统一支付，不能因为前面的 delta_R 小就宣布闭合。全源、正偶 current 占据、重复物理根、一次 g／完整 T0、共同实际输出 p_t^(-3) 与全部有符号项均保留。未得到相对 e_B/K_B(0)、除以端点相关的界、完整四点费用或无限 current 构造。

[唯一整审](../work/critical-gaussian-two-port-rigidity-full-review.md)、[实际作者接收](../work/critical-gaussian-two-port-rigidity-author-acceptance.md)、[root 零票采用](../input/critical-gaussian-two-port-rigidity-root-adoption.md)及[实际闭合记录](../input/batch47-gtr-actual-closure.json)绑定全部最终身份。root 对八个核心件实际完整阅读共1705 LF，另读采用27 LF。来源文件当前局部读深与历史整读分开记录。

## 4. GPI：完整观察中的有限自旋信息上界

先在任意有限铁磁图、任意有限实底场、任意非负观察率 q 上，使用同一实际观察 O_t=t s+B_t，s_i=sqrt(q_i)sigma_i。令 P 是互异物理自旋的有限集合，G^0 为同图零场自由相关，d_q(a)=Σ_i q_i G^0(i,a)^2。对每个有限 t>=0，

\[
 I(\sigma_P;\mathcal F_t)
 =E\,D_{KL}(\pi_{P,t}\Vert\pi_P)
 \le\frac t2\sum_{a\in P}d_q(a).
\]

这个有限图定理不要求 rho 帽或短时间。证明先固定之前所有 pin 的实际取值，再直接使用 DSS Theorem1.1 的任意背景单边界比较控制新 pin 的影响；二元过滤熵产生给出 d_q(a)/2，最后对同一个联合实验使用信息链式法则。没有除以小自旋方差，也没有重采样独立后验。DSS、经典过滤熵、链式法则与 Pinsker 均明确署源。

采用 TV=一半 l1 的约定，Pinsker 给

\[
 E\,TV(\pi_{P,t},\pi_P)^2\le\frac t4\sum_{a\in P}d_q(a),
 \qquad E\,TV\le\frac12\sqrt{t\sum_{a\in P}d_q(a)}.
\]

原临界高斯率使右端的每个 d_q(a)<=delta_R，因而 k=|P| 时信息<=ktdelta_R/2，平方 TV<=ktdelta_R/4。每个固定 R，先在有限 pin 和有限观察集上取自由体积极限，通过有限 Gaussian 混合密度及条件熵的可积控制传递；再递增观察坐标，用有限字母条件概率鞅得到完整无限观察。计数可数的独立 Brownian 桥恢复固定时间前的全部观察历史。这是实际无限 spin/noise 实验，不需要无限 current／Pi_0，且没有交换同时极限。

因此，移动但有限的 P_R 和有限 t_R 只要满足 |P_R|t_R delta_R→0，就有后验相对于其对应原先验的平均 TV 趋零。四个物理标签可重复，其连通四阶累积量的绝对变化满足

\[
 E\,|\kappa_{4,t}-\kappa_{4,0}|^2\le5625\,k t\delta_R,\qquad k\le4.
\]

原一次 g／完整 T0 的初始独立静态记录选取有限 pin 也能平均上述界，但不能插入或删除 R_C²R_D²，不能改成输出自适应选点，不能消除 p^(-3)。这不是相对四点控制，不给 source-summed 张量的归一化费用。

[唯一整审](../work/critical-gaussian-pin-information-full-review.md)、[实际作者接收](../work/critical-gaussian-pin-information-author-acceptance.md)及[实际闭合记录](../input/batch47-gpi-actual-closure.json)已完成。最终审票有1处角色措辞不够准确，审者新增[独立角色澄清](../work/critical-gaussian-pin-information-reviewer-role-clarification.md)：root 是旧 SFA 完整审者，GTR 的唯一完整审者是 OR，root 的 GTR 采用为0票。旧冻结件均保留，不隐去该问题、不重出票；数学必改0。

## 5. 只读导航、实际提交与下一缺口

本批固定导航 main=`1c2dfc41fc5006aba907be767af53259e6449fcf`，较第46批实际提交 d72f926d 前进4个提交、34个路径；本 unit 树仍为2b118906。仅新增公开报告阅读：3.3.5 B75 239 LF、B76 116 LF、base P87 11 LF，共366 LF，**均为报告导航，未采用未读证明链**。B75 报告低度根向高度根的精确归约；B76 报告原桥和终端加权两时刻 score–HS 归约，其正时间 HS 假设未付；P87 归档七条失败／重复研究，0新已接受定理。详见[只读导航](../input/batch47-navigation-1c2dfc.json)。

[本批来源账本](../input/source-47.json)映射所有实际冻结件与必要来源原字节，继承既有同 blob 文件时不伪造新的阅读。OR 当前暂停的私人 native 形成检查点仅保留交付中的身份元数据，明确排除语义打开和批次复制。ABT 任意有限块桥接候选仍单独审查，本批不预先采用；任何形成中的后继研究均不列为本批定理。

[第46批实际回执](../input/batch46-publication-receipt.json)与[本地／远端核验](../input/batch46-publication-verification.json)记录 d72f926d 的1196文件逐项一致；[第45—46批论坛回执](../input/forum-batches45-46-receipt.json)记录已实际发布的合并进展。当前 GitHub plugin 正常；没有出现需要清缓存的限制，也未声称执行不存在的清缓存接口。第47批实际非 force 写入及回读将在发生后另记，不预签成功。

下一步仍须支付原实际加权 L/M1、一般四异物理标签及其有符号交叉、完整 native 转移和 near-window，取得统一严格正归一化第四幅度，再完成原全实 mesh／纯幂／唯一性／全部 Schwartz 矩／OS／Möbius 目标。当前新增的是可复用的原尺度局部绝对控制，不是该宏观缺口的解决。所有数学为手工解析推导，uv Python 仅用于自写文本、JSON、路径、复制和哈希管理；未执行数值、CAS、模拟、枚举、外来 checker、Git CLI 或 AGENTS2 正文。
