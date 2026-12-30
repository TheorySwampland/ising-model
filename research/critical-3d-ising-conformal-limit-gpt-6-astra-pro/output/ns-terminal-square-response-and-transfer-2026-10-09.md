# P42：实际终端非线性预测、完整平方响应与删边转移边界

Ising 3.3.1；2026-10-09 UTC。原始联合命题仍 **OPEN**。本批接续原 NS 实际费用主线，未改变临界模型、全 Gaussian 源、原四标签律、CR 停止或旧正质量。

## 1. 本批实际推进了什么

本批建立了实际终端核心加一个查询端点的完整非线性预测上界，并用同一个 DSS 有限图输入控制全部有界边界测试和完整条件平方响应。所有量都在实际剩余自由图上评价，均值分别保留原记录测度与实际回答完成测度。它们给出真实终端量的上界；尚未给出排除 Gaussian 化所需的正捕获或原前缀费用上界。

直接测试的另一条接口已经得到明确答案：不能在一般有限 Ising 图上，以终端预测能量和普通方差损失控制前缀预测或偶源二次响应。两份精确路径构造证明了该一般转移不成立。实际 NS 可能利用其特有法则与权重；本批反例没有实现该实验，不否定原问题。

| 正文 | 新采用范围 | 仍缺少的实际量 |
| --- | --- | --- |
| [NQ1–24](../work/ns-terminal-nonlinear-square-response.md) | 真正 padding 对 core 加一个最优查询端点的非线性保留；完整二次边界响应的 L1/L2 控制；原 \(\mu\) 与原 \(j\mu\) 均值；真实未来删边的精确修正 | 原源分母、目标依赖的选择权重、混合第三累积量的实际均值 |
| [DG：两项待检验式及 DG3–10](../work/observed-core-deletion-transfer-guard.md) | 两个明确的一般有限图删边转移不等式的反例，包括固定等耦合、严格正权及连通观测核心 | 真实 NS 随机核心、完整 Gaussian 权重和原加权平均下的比较 |

完整的新独立非作者审阅已通过明确范围：[新审稿](../work/review-p42-terminal-square-response-and-transfer.md)及[完整审阅台账](../input/peer-audits/p42-proof-review.json)覆盖 NQ233／作者台账312 LF、DG129／作者台账187 LF，共四件全部新鲜全读；新审稿 173 LF、台账 811 LF，含 27 组解析检查，无必需数学修订。Root 也完整读取四件和完整新审阅，属于作者侧，不计独立票。

## 2. 原始目标和接续基线

原问题固定三维最近邻、单位耦合、零场临界无限自由态。它要求存在同一个固定 \(c>0\) 与 \(1/2<\Delta_\sigma<1\)，使
\[
 \Phi_a(f)=c\,a^{3-\Delta_\sigma}
       \sum_{x\in\mathbb Z^3}\sigma_x f(ax)
\]
沿全部实网格 \(a\downarrow0\) 收敛为同一个非高斯共形随机场。已有必要指数限制没有构造出这样的固定指数与幅度。

| 原义务 | 题面要求 | 本批后的状态 |
| --- | --- | --- |
| O1 | 固定纯幂指数和固定正幅度 | OPEN |
| O2 | 唯一的全实网格 \(S'\) 场律极限及全部实 Schwartz 混合矩 | OPEN |
| O3 | 同一个最终场的非高斯性 | OPEN；实际正捕获或其他足以给出原非高斯正幅度的估计仍缺 |
| O4 | 该场的完整 OS、欧氏及聚类条件 | OPEN；已有切线场范围不能替代尚未构造的目标场 |
| O5 | 光滑分离关联核、归一化二点函数和所有允许 Möbius 变换，含 SCT | OPEN |

只读起点为 main [b164e266d392246fd218569641383471a3b31665](https://github.com/TheorySwampland/ising-model/commit/b164e266d392246fd218569641383471a3b31665)，本 unit 的1,349个 canonical 文件与 P41 回执 ac6059abda999e2536727279cd4e8868f0d137f6 一致；相对该回执有1,417项 peer-only 叶变化。入库前再次读取实际 main [5347718fe0223d4e4d957537feedf033aec95495](https://github.com/TheorySwampland/ising-model/commit/5347718fe0223d4e4d957537feedf033aec95495)，本 unit 仍无变化，其他 unit 相对 P41 回执已有 1598 项叶变化。原始和后到导航分别按实际读取层级归档，不把未读的新文件算作完整采用。出版另用当时最新真实 parent 和非强制 expected-head 更新。

P39 已支付每个固定原查询长度，并在原 H/IP-H 分支保留某个定性增长长度之后的原 \(n_A-o(1)\) 质量；在原 \(n_A\) 有正下界时仍保留正质量。P40 的 OT/ST 保留合法活动试探的真实协方差费用，SG 保留原源命中商。P41 的 FT 到达完整活动池，但保留辅助更深删边图的误差；RI 把原源命中项表示为一次带权桥事件，却留下源分母和总增长费用。它们没有被本批改写或降格为未发生；其证明范围与未付项分别保留。

## 3. 真正 padding 保留完整核心和一个最优端点

记完整实际记录为 \(\beta\)，其剩余图、查询集、物理核心为 \(H_\beta,F_\beta,A_\beta\)。令
\[
 C_\beta=A_\beta\cup V(F_\beta),\qquad
 V=E_G M_w^2,\qquad \eta=\tanh^2\beta_c,
\]
并定义
\[
 P_\beta=E_{H_\beta}\!\left[
       E_{H_\beta}(M_w\mid\sigma_{A_\beta})^2\right],
\quad
 Q_\beta=\max_{z\in C_\beta}
       E_{H_\beta}\!\left[
       E_{H_\beta}(M_w\mid\sigma_{A_\beta\cup\{z\}})^2\right].
\]

这个最大值先在固定记录上选择。核心始终属于真正 padding 集合 \(T_{\beta,\xi}\)。若最优端点在核心之外，它有一条通向核心的已查询双偶边；该边真正并集 padding 成功的概率为 \(\eta\)。条件期望投影的单调性给
\[
 E_\xi \mathscr P_{H_\beta,w}(T_{\beta,\xi})
 \ge (1-\eta)P_\beta+\eta Q_\beta.
\]
这一步不按端点数量做 union bound，也不限制查询长度。原 SP 精确预算因而给
\[
 \boxed{
 E_\mu\left[
 \ell_\beta+(1-\eta)\frac{P_\beta}{V}
             +\eta\frac{Q_\beta}{V}\right]\le\delta,
 \qquad \ell_\beta=1-\frac{V_{H_\beta}(w)}V.
 }
\]

这里的预测包括全部非线性函数。适用观察集是“整个实际核心加一个端点”；没有声称任意全活动池非线性函数都以同一个常数保留。重复生成标签、空查询记录和终端孤立点均在证明内。新增孤立端点仍贡献直接 \(w_z^2\)，不得因其没有剩余边而删除。

## 4. 完整条件平方响应也受控制

对固定自由零场图 \(H\) 和有限观察集 \(B\)，令
\[
 m=E_H(M_w\mid\sigma_B),\quad
 v=\operatorname{Var}_H(M_w\mid\sigma_B),\quad
 P=E_Hm^2.
\]
Ding–Song–Sun 的 [Corollary 1.3](https://arxiv.org/html/2107.09243v3) 对任意混合外场给逐点连接协方差上界。由于 \(w\ge0\)，可合法求和得到
\[
 0\le v\le V_{H\setminus B}(w)\le V_H.
\]
它没有提供矩阵 Loewner 上界或混合场射线单调性。

写 \(d=V_H-v\ge0\)，总方差恒等式给 \(Ed=P\)。于是
\[
 Z_B=E_H(M_w^2\mid\sigma_B)-V_H=m^2-d,\qquad
 E_H|Z_B|\le2P.
\]
因此对全部 \(|F(\sigma_B)|\le1\)，同时有
\[
 |\operatorname{Cov}_H(M_w^2,F)|\le2P.
\]
这控制整个有界边界测试类，极值就是 \(F=\operatorname{sign} Z_B\)。偶源单项式只是其中一类。GKS 另外给
\[
 0\le C_H(S;w):=\operatorname{Cov}_H(M_w^2,\sigma_S)\le2P,
 \qquad S\subset B\text{ 偶}.
\]

同一个 DSS 输入在外场 \(u w\) 下给
\[
 \log E_H e^{uM_w}\le \frac{u^2V_H}{2}.
\]
条件 Jensen 把这个界传给 \(m\)。明确尾积分与 \(0\le d\le V_H\) 给
\[
 \boxed{
 \frac{E_H Z_B^2}{V_H^2}
 \le\min\left\{2,\;
   16\,\frac P{V_H}\log\frac{eV_H}P\right\}.
 }
\]
当 \(P=0\) 时响应为零。常数二来自同一 log-mgf 推出的第四矩界与条件期望收缩；没有附加新的高阶 Ursell 假设。

## 5. 原完成测度没有被替换

记原实际回答下降量为
\[
 h_\beta(x,y,k)=\mathbf1_{\{k<\nu\}}\mathbf1_{E_k}
                (L_k-L_{k+1}),\qquad
 j_\beta=\sum_{x,y}\pi_R(x,y)\sum_k h_\beta(x,y,k).
\]
完成后的记录测度仍为 \(j_\beta\mu(d\beta)\)，未归一化成概率。初始四源密度 \(\xi\) 的原 \(L^p\) 控制及 OC 的真实完成支配保留全部目标标签和 CR 条件。

定义
\[
 U_\beta=\frac1{2V}\max_{z\in C_\beta}E_{H_\beta}|Z_{A_\beta\cup\{z\}}|,
\quad
 X_\beta=\frac1{V^2}\max_{z\in C_\beta}E_{H_\beta}Z_{A_\beta\cup\{z\}}^2,
\]
以及 \(u_R=\min(1,\delta/\eta)\)、\(\chi(u)=u\log(e/u)\)、\(\chi(0)=0\)。新均值界为
\[
 E_\mu U_\beta\le u_R,\qquad
 E_\mu X_\beta\le\min\{2,16\chi(u_R)\}.
\]
在同一明确的 IP-H 假设下，若 \(1<p<2\)、\(\|\xi\|_p\le B_p\)、\(r=1-1/p\)，则
\[
 \boxed{
 \int j_\beta U_\beta\,d\mu\le B_pu_R^r,\qquad
 \int j_\beta X_\beta\,d\mu
 \le2B_p[\min\{1,8\chi(u_R)\}]^r.
 }
\]

这些量在假设的同一 \(\delta_R\to0\) 分支上趋零。它没有构造这样的分支，也没有从正的查询质量推出正的物理平方响应。实际完成密度 \(j_\beta\) 仍由回答后的 \(L_k-L_{k+1}\) 构成，没有用可预测补偿量 \(L_k|p_k-q_k|\) 替换。

## 6. 真正剩余的前缀表达式

每个原前缀源 \(S_{i,k}\) 都包含于最终物理核心。当前边的两个候选第一色后源均包含于核心加其另一个端点；这个支撑结论不要求两支同时可行。因此上述观察集确实覆盖这些源的自旋支撑。

但是源正规化不消失：
\[
 \frac{E_H(M_w^2\sigma_S)}{g_H(S)}-V_H
     =\frac{C_H(S;w)}{g_H(S)}.
\]
原前缀的 \(g_{H_k}(S)>0\) 不保证终端 \(g_{H_\beta}(S)>0\)；后者为零时，未除源的终端二次响应仍可能非零。

本批沿真实未来查询边给出精确分解。冻结 \(S=S_{1,k}\)，令
\(H_{r+1}=H_r\setminus e_r\)、\(a_r=t/(1+tG_{H_{r+1}}(e_r))\)。则
\[
\begin{aligned}
 C_{H_r}(S;w)-C_{H_{r+1}}(S;w)
 ={}&a_r\kappa_{H_{r+1}}(M_w^2,\sigma_S,\sigma_{e_r})\\
 &-a_r^2\operatorname{Cov}_{H_{r+1}}(M_w^2,\sigma_{e_r})
          \operatorname{Cov}_{H_{r+1}}(\sigma_S,\sigma_{e_r}).
\end{aligned}
\]
第二行的两个协方差非负。普通实际方差损失只直接支付
\(a_r\operatorname{Cov}(M_w^2,\sigma_{e_r})\) 的和；没有支付第一行的混合第三累积量。将此式从 \(k\) 累加到终端时，原来的 \(g_{H_k}(S)^{-1}\) 仍乘在整个式子外。

实际目标依赖的 \(h_\beta(x,y,k)\) 还阻止把所选目标求和替换成无选择权重的完整 \(M_w^2\) 收缩。需要保留逐目标版、原分母、原 \(h\) 和全部真实未来边。NQ24 把这项义务明确写出，未宣称其可积上界或小量已经成立。

## 7. 一般删边转移为何不能补上这个缺口

取等耦合路径 \(a-u-v-b\)，\(t=\tanh J\in(0,1)\)，观察 \(A=S=\{a,b\}\)，目标 \(M_0=\sigma_u+\sigma_v\)。删除两条叶边得到 \(K\)。自由叶求和不改变 \(u,v\) 的联合分布，所以
\[
 V_H-V_K=0,\qquad P_K(A)=0,
\]
然而
\[
 P_H(A)>0,\qquad
 \operatorname{Cov}_H(M_0^2,\sigma_a\sigma_b)
       =2t^2(1-t^2)>0.
\]
这直接否定了以 \(P_K(A)+V_H-V_K\) 统一控制该偶源响应的一般式。

完整 DG 还计算了
\(M_\varepsilon=M_0+\varepsilon(\sigma_a+\sigma_b)\)
的全部精确项：对每个 \(\varepsilon>0\) 所有权重严格正，右侧仍可随 \(\varepsilon\downarrow0\) 趋零。这排除对源系数一致的常数；允许常数随源系数比发散的版本不在该固定四点反例的结论内。另一个固定等耦合路径族让观察核心自身连通、删除数恒为二，并使对应比值随核心长度发散；显式正权扰动也已证明。

这个反例的地位必须准确：它排除一般任意核心的转移，不能当成三维临界全 Gaussian、真实 NS 抽样与原平均下的反例。旧单边预测／删除反例已经存在于本 unit 的边界筛选稿，本批没有重复注册为新发现。

## 8. 有界带符号桥尝试已停止

本批另检验了保持原 prefix 与固定总流的旧谱系重着色。固定目标桥的方向由残余源在桥切口一侧的奇偶性决定；保持同一源和旧答案的重着色差是当前图上的偶子图，不能穿过该支持桥。借用已删除旧边反转方向会改变旧答案；后续源、图、\(L\) 及 mask 不再有已证的同一性或保权关系。

该检查没有建立跨不同总流支持的带符号平衡，也没有支付 RI 的原加权桥均值。其完整作者记录在[本批来源总账](../input/sources/p42-terminal-square-response-and-transfer.json)内原字节保存，明确在新 NQ/DG 审阅及 registry claims 之外。它只停止这次特定尝试，不是整条路线的不可能性结论。

## 9. 各 unit 的当前结论按范围保留

本轮先固定远端 main 进行有界导航。以下是所读入口、README 或状态／报告的范围总结；链接的全部旧证明并未在本批重新全读，表格不增加新的数学采用或审稿票。

| Unit / 目录 | 本轮读到的现有成果范围 | 仍不能替代的义务 |
| --- | --- | --- |
| 原 conformal-limit | 归一化切线场、Gaussian 端点、旋转和接触分解等已有范围；当前仍暂停交接 | 固定纯幂幅度、唯一全序列与完整共形场 |
| conformal-limit-2 | 必要指数区间、原奇分量比较、保留原权重的局部化／衰减幅度等状态记录 | 宏观正相交和非高斯正幅度；本批只读状态指定段 |
| defect | 缺陷、有限能量响应及几何微扰的已有结果 | 回到原 bulk 场的控制 |
| Ising 3.3.1 | P39–41 原停止信息、原完成费用与本批 NQ/DG | 实际 RI/FT 费用、正捕获及 O1–O5 |
| Ising 3.3.2 | B85 原 late Hellinger 信息与特定 FK majorant 的分位数障碍 | 原合法自旋能量转移或真实完成费用 |
| Ising 3.3.3 | SX/STA 的实际平方与切片试探费用；后到 AR 报告的一点 current-IIC 完整连接 | 未折扣的原费用、宏观相交和非高斯正幅度 |
| Ising 3.3.4 | B34 真正目标空洞下的终端目标非线性上界；确定 Gaussian 信道的截断平方 | 整体磁化源正捕获、原 NS 记录到该信道的转换 |
| Ising 3.3.5 | B32 单／双观测的谱与源响应结果、前批有限后验解析范围 | 增长观察集的相对预算和正幅度 |
| Ising 3.3.6 | B15 原 deficit 相对于对角尺度的更强下界、保方差域磁响应和原后验预算 | 固定正 Binder floor 与所需实际磁响应缺口 |
| Ising 3.3.7 | B7 径向曲率、局部端点、匹配表示和单点零点结构 | 空间匹配与回到原临界场的极限控制 |
| Ising 3.3.8 | B8 有限真实查询中的幅度判据和临界根相位控制 | 中心化尺度积分的 Cauchy 性、固定纯幂与场律选择 |
| Ising 3.3.9 | B9 指定单环／双通道的全偶源响应与保方差图的环结构必要条件 | 一般 cubic 响应、原正幅度和实际改律费用 |
| Ising 3.3.10 | B9 同网格 M0 下的多阶 stress 异块项及变量比较 | 同块角向融合、共同 Ward 幅度和 SCT 外极限 |

3.3.4 的 TH 控制抽样单目标或非负双目标；本批 NQ 控制整个 \(M_w\) 在实际核心加一个端点上的响应，二者法则与观察集边界均保持。TH 未读主稿不作为本批证明前提。

后到 3.3.3 的 AR 报告保留“先局部 IIC 极限，再扩大空间窗口”的顺序，得到 \(\mathsf I(0\leftrightarrow y)=G(y)\) 的一点陈述；绝对 \(C/L\) 误差不能直接改成移动目标的相对误差或宏观求和。本批完整读报告，未新读其链接证明，也未将它用于 NQ/DG。

## 10. 证据、量词和下一处实际工作

作者稿与作者台账的 pending 字样是冻结时的历史状态。新独立审阅另存；root 与两名提案作者均属于作者侧。DSS 原输入仍是逐点有限图结论；本批记录官方 HTML 的具体读取范围及其中一处局部错误中间式，未声称新认证整篇原论文或全部祖先证明。每个临界应用使用既有固定真实记录通道，先恢复固定实尺度完整可和源，后作所述尺度比较。

这次直接转换测试得到实质范围判断：实际终端非线性和完整平方响应可以支付为上界，一般删边桥不足以将其用于所需前缀商。接续应直接处理 NQ24 的原带权混合响应，或 RI 中保留可行源条件的逐 prefix 带符号平均；若仍用 FT 的活动池试探，必须估计其实际 \(s,r,j\) 均值。不能将上界、可测性、可达性或新的条件式记成正捕获。

主线仍只有原 NS 实际费用，唯一 challenger 仍是固定 \(L\)、原未改参考、原平面 fine-count KL。P41 记录的 dense bin 内混合平均与截断问题未被本批解决。没有再开一条路线。

## 11. 结构检查与发表状态

结构检查已通过：1,358 个 canonical 文件、130 条当前记录、270 个 claims、66 个 sources；869 个当前依赖路径、864 个 blob pins、3,224 个 Markdown 本地链接、13 个负控制及10组／46个恢复成员均通过。它验证声明结构、链接、pins 和恢复字节，不认证数学证明或依赖声明完整性。

### 已发生的内容提交与完整回读

内容提交 [a5e4a5118f81f0ed28e674a1a84bed1549aa22c9](https://github.com/TheorySwampland/ising-model/commit/a5e4a5118f81f0ed28e674a1a84bed1549aa22c9) 已于 2026-10-09T08:52:06Z 使用最新实际 parent 1b13e762a9e22e6ad3301324844fcd07a5fa73c1、expected-head 和 force:false 成功更新远端 main；tree 为 5839ae261a0145f6e57a4cfd29a415bacd349ef5。随后于 2026-10-09 08:53:15 UTC 完成不可变回读。

14 个变更文件的正文与 blob 全部精确匹配；新增9个，零删除，零范围外变化。完整父子 tree 的 SHA、type、mode 已逐项核对，差异精确限于本 unit 与必要祖先 tree。内容 parent 保留 P41 回执之后其他 unit 的 1613 项文件变化。新 own subtree 为 c625aa47444cda3307bfcfb3346d9bcf50b8a6c0，1,358 个 canonical 文件重打包差异为零。

当前回执只登记已经发生的内容发布和核验，其自身承载提交与后续回读在实际发生后另记，不预填未来 hash。见[机器回执](ns-terminal-square-response-and-transfer-2026-10-09.json)。完整独立审阅仅覆盖本批有界结果，原始 O1–O5 仍全部开放。


