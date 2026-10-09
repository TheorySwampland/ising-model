# Ising 3.3.3：signed-source 延拓与 ST 切片试探的真实幅度限制

2026-10-09 UTC。原始问题状态：**OPEN**。本批完整采用两份数学主稿及两份完整非作者审稿，另保留 own114 和当前 primary 文献的限定接入。准备基线为实际远端提交 2b63a3ed6ada2947a7ee7d42574695effad34a52，真实树 84d89f9b36e9ae0ede0fcbf7d26d4c336d692e8d；本报告不预写任何本批提交成功或回读结果。

本批结果沿两条清楚分开的原模型路线推进。SX 把已付的支持源、完整目标四阶矩预算扩展到有符号源及真正可数的确定观察集。STA 使用真实残余自旋协方差，证明一个明确指定的 ST 切片试探在额外的原响应衰减与同族初始矩条件下捕获幅度趋零，并给出正捕获所必需的有效支撑尺度。前者扩大适用范围，后者限制试探选路；二者均未支付原问题的正非高斯幅度。

## 1. 原目标与采用范围

[原始问题](../input/problem.md)仍要求实际最近邻、零场、自由临界三维立方 Ising 模型，以一个固定正因子和固定 \(\Delta\in(1/2,1)\) 的纯幂归一化，在全部实数网格趋零时收敛到同一个非零实随机广义函数；混合 Schwartz 矩、二点规范、欧氏/反射正性及聚类、分离点光滑性、非高斯性和完整 Möbius/特殊共形协变都必须支付。用 \(V_R\) 自适应归一化的场或条件性接口不能代替此目标。

SX 保留旧 SQ 中指定的 \(R=\lfloor n/16\rfloor\) 序列及同一给定的 collapse 家族，不抽取新的有利子序列，不扩大假设。其缺陷为
\[
\delta_{\mathrm{PCC}}=(3-c_R)/2,\qquad c_R=EX_R^4/V_R^2.
\]
先前 RM/LG 的 \(\delta_{\mathrm{RM}}=3-c_R=2\delta_{\mathrm{PCC}}\) 仍保持原约定。STA 的主要真实费用估计本身不假设缺陷趋零；其中额外的 \(\lambda_R/R^2\) 衰减和初始矩条件单独列出。

全部现有 unit 按假设、证明和来源判断。own114 的同期结果原样保存，重合的四阶矩机制按实际公式比较；不由名称、先后或 unit 身份赋予更高证明地位。

## 2. SX：以真实遗漏方差控制有符号源

完整主稿：[signed-source budgets and countable observers](../work/signed-source-budgets-and-countable-observers.md)；[完整非作者审稿](../work/review-signed-source-budgets-and-countable-observers.md)。

设 \(|b_x|\le w_R(x)\)，完整有符号源 \(B=\sum_xb_x\sigma_x\)，支持内源 \(B_i\)，遗漏源 \(B_o=B-B_i\)。观测仍是原来的 \(q=w_R/\lambda_R\) 与实际独立 Gaussian 记录。记
\[
V_b=EB^2,\qquad r=\frac{EB_o^2}{V_R},\qquad
r_{\rm abs}=\frac{E(\sum_{x\notin I}|b_x|\sigma_x)^2}{V_R}.
\]
中心化使用 \(V_b\)，各比较分母始终是原正源方差 \(V_R\)。不以 \(V_b\) 重归一化，也不要求其有统一正下界。原逐标签四阶累积量符号只在取绝对源包络时使用；signed 累积量本身不被宣称非正。

沿旧原模型 collapse，主稿先以
\[
\theta=\min\{r_{\rm abs},\,r+2\delta_{\rm PCC}/3\},\qquad
\omega=\min\{r_{\rm abs},\,\sqrt{r^2+2\delta_{\rm PCC}/3}\}
\]
控制原条件二次响应、支持源预测、奇预测和中心化 Hessian 的遗漏误差。关键是 \(r\to0\) 可来自真实 signed 抵消；并未额外要求 \(r_{\rm abs}\to0\)。这些部分是旧 SWQ/NC/NQ 与逐标签累积量估计的明确推论，不重报为新的静态高斯化机制。

完整目标的随机平方还需要支付真实线性预测差
\[
D=L^{\rm full}-L^{\rm in}=P_{\rm lin(Z_I)}B_o
\]
的四阶矩。主稿将 FUI 的实际 Riesz 分解和 BW 的原协方差行预算用于 signed 源，得到
\[
\frac{ED^4}{V_R^2}\le
16r^2 Q(t,I)\log(eQ(t,I)),\qquad
Q(t,I)=\min\{1+t,q_I\},
\]
\[
q_I=\max\!\left\{1,\frac{\sup_{i\in I}\sum_{j\in I}G(i,j)}{c_\beta}\right\}.
\]
若行和无穷，仍可使用有限强度的 \(1+t\) 项；并未给任意无限观察集一个免费的空间预算。以上代理来自实际 signal/noise 的方差和独立性，未假设 OLS 系数非负，也未调用尚未证明的 inverse-M 性质。

在 \(r\le\varepsilon_R\)、\(r^2Q\log(eQ)\le\eta_R\) 且二者趋零的原家族上，完整 signed 目标的随机平方误差为旧支持源误差加上
\[
4a_R+48\varepsilon_R+32\delta_{\rm PCC}
+C(\sqrt{\eta_R}+\eta_R).
\]
相应完整线性预测四阶累积量的极限，在这项随机平方付款之后取得。标量 \(p^2\) 的替换与随机变量 \(L^2\) 的替换继续区分。

### 真正可数的观察集

对固定 \(R,t\)，用有限 \(J\uparrow I\) 的实际投影构造可数观察。源系数 resolvent 的强收敛、同一记录下变化的支持源及四阶矩传递分别核查。signed 遗漏方差只声称收敛，不声称随 \(J\) 单调；不能单凭 \(L^2\) 收敛跳过四阶矩。

一个已付的具体类是：取固定 \(A>1\)，令 \(M^2=A\log(e+R)\)，保留包含半径 \(MR\) 内球、外径与 \(MR\) 可比的确定 core，再加入倍增远端点列 \(\{n2^je_1:j\ge0\}\) 的任意确定子集，其中 \(n=\lceil4C_0MR\rceil\)。四类协方差行和分别估计，给出
\[
q_I\log(eq_I)\le C R^2\log^2(e+R),\qquad
r^2q_I\log(eq_I)\le C_A(e+R)^{1-A}\log^2(e+R)\longrightarrow0.
\]
Gaussian 遗漏尾仍使用旧 BW/GW 的双源估计。新增远端点可无限多个，全部有限强度一致；这不是任意可数观察集的无条件定理，也没有把 \(A=1\) 端点或随机自适应观察集纳入。

## 3. STA：切片试探的真实逆费用

完整主稿：[actual inverse cost of the sliced odd trial](../work/actual-inverse-cost-of-the-sliced-odd-trial.md)；[完整非作者审稿](../work/review-actual-inverse-cost-of-the-sliced-odd-trial.md)。

STA 保留原完整 Gaussian 端点先验、原 pair-source 加 vacuum 两流、原 nominal NS 策略的普通完成、实际 answered losses 和原保留规则。完成有限测度为 \(d\mathfrak F_R=j\,d\mu_R\)，质量 \(\mathfrak M_R\le3\)。它不是 proper \(Q\)，也不是 HSA 辅助源测度。

固定 \(1<p<2\)，设 \(B_{p,R}=\|\xi\|_{L^p(P_R)}\)，其中 \(\xi\) 是原初始插入量。固定半径结论保留该实值常数；家族结论另要求同一族上 \(B_{p,R}\le B_p<\infty\)。完成几何和 pure-power 第二矩均没有被用来偷偷推得此均匀初始矩条件。

ST 使用保留一个坐标的切片映射，按实际 loss 分解产生非负概率 \(p_\beta(n)\)。不同切片给不同实际活跃顶点。OT 的最近活跃点映射不享有同一个切片计数，不能替换。真实残余自由零场协方差给出
\[
\mathcal C_\beta
=V_R\sum_{n,\ell}
\frac{p_\beta(n)p_\beta(\ell)G_{H_\beta}(z_n,z_\ell)}
{m_\beta(n)m_\beta(\ell)},\qquad
Y_\beta=\mathcal C_\beta^{-1}.
\]
两个残余响应因子和条件概率均保留。旧 ST18 的非负协方差与单位对角，配合 \(m_\beta(n)\le\lambda_R\)，直接给
\[
\mathcal C_\beta\ge
\frac{V_R}{\lambda_R^2}\sum_np_\beta(n)^2
\ge\frac{V_R}{\lambda_R^2N_\beta},\qquad 0\le Y_\beta\le1.
\]
这是对真实费用的下界和对逆费用的上界，不倒用射线费用上包络。无须假设未付的算术平均费用可积。

CGP/CT 的原完成空间尾为
\[
\mathfrak F_R(E_M^c)\le
B_{p,R}(C_{\rm CT}/M)^{1-1/p}.
\]
在 \(E_M\) 上，查询边端点的一步缓冲给 \(N_\beta\le2MR+3\)，全部实数 \(M\ge4\) 适用。因而
\[
b_R^{\rm slice}:=\int Y_\beta\,d\mathfrak F_R
\le\min\!\left\{\mathfrak M_R,\,
\mathfrak M_R(2MR+3)\frac{\lambda_R^2}{V_R}
+B_{p,R}(C_{\rm CT}/M)^{1-1/p}\right\}.
\]
结合原 \(V_R\ge c_0R^3\lambda_R\)，设 \(x_R=\lambda_R/R^2\)，在同族均匀 \(B_p\) 下优化真实 cutoff 得
\[
b_R^{\rm slice}\le
K_p\min\{1,x_R^{(p-1)/(2p-1)}\}.
\]
故额外的 \(x_R\to0\) 会使这一个指定切片试探的捕获趋零。主稿没有证明实际 \(x_R\to0\)，也没有将结论推广成所有 odd 试探的上界。

### 正捕获所需的支撑与原 pure-power 条件

对同类正概率试探，合并重复顶点后令 \(N_{\rm eff}=(\sum_zp(z)^2)^{-1}\)。若 \(b_R\ge b_*>0\) 并有同族均匀 \(B_p\)，则可取固定 \(M\) 使
\[
\mathfrak F_R\!\left(E_M\cap
\{N_{\rm eff}>b_*V_R/(12\lambda_R^2)\}\right)\ge b_*/4.
\]
所需有效支撑至少达到 \(V_R/\lambda_R^2\) 的尺度；可用顶点数量本身不能支付该条件，残余响应和非对角协方差也仍需控制。

原目标的固定纯幂 Gaussian 测试第二矩若另有统一上界，则
\[
V_R=O(R^{6-2\Delta}),\qquad
x_R=O(R^{1-2\Delta})\longrightarrow0.
\]
与另行要求的同族 \(B_p\) 合用，给
\[
b_R^{\rm slice}
=O\!\left(R^{-(2\Delta-1)(p-1)/(2p-1)}\right).
\]
这是原目标可能成立时对某条试探路线的条件性约束，不能读成原共形极限的反证。仅有弱收敛不能代替这里的第二矩界。

## 4. own114 与 primary 文献的限定接入

[own114 intake](../input/signed-source-and-sliced-trial/own114-intake/intake.md)固定于实际 0f25cbf2d19e18b625b3823f083b3bd8122acdd8。完整主稿、审稿、报告与审计共551LF已由接入者实读，另完整读 BW211LF；六个实际 GET 与真树身份相符。规范正文只比原作者/审稿串增加两行导航，四份原件未被虚构版本替换。

FWQ 的 \(16r^2\Theta\log(e\Theta)\) 与 BW 的空间四矩机制一致，FWQ 另给其平方误差中的显式常数。其立方窗口 \(2+\zeta\) 是单槽 Mills 尾的充分条件；旧 BW 双源估计已覆盖固定 \(A>1\) 的内球包含、外径可比窗口，因而包括相应立方窗口。该包含是旧定理的应用，不新增审稿票，不推断作者互见、抄用或优先。LG/FUI/BW 上一批在 own114 处只声明导航读取；本次更完整接入不会改写那份历史记录。

[当前 primary memo](../input/signed-source-and-sliced-trial/current-primary-intake/memo.md)保存有界检索，而非穷尽文献或全篇证明审查。经当前版本原文核对：[Duminil-Copin–Panis v2](https://arxiv.org/html/2404.05700v2)的三维指数结论以指数存在为前提，并给 bubble 发散；[Panis IIC v2](https://arxiv.org/html/2406.15243v2)支付固定局部事件的方向无关极限，其非局部连接身份在三维的额外点态衰减条件已经写在原文；[scale implies conformal v4](https://arxiv.org/html/1501.01776v4)明确使用非微扰 scaling-limit/operator equivalence 假设。局部 IIC 唯一性不能代替场的全实网格唯一性。

memo 对其他维数、长程/层级模型、metric-graph GFF 簇和 bootstrap 输入逐项限域。检索没有核实到直接完成原目标的新定理，不能由此宣称这样的定理不存在。其最后提出的 Gaussian 平均回返误差仍是当时记录的待证接口；本批不采用未审后继推导。

## 5. 审查、冻结和实际工作记录

SX 作者为 new_unit_intake；foundation 完整非作者审查 SX1–23 及限序，PASS。唯一请求属显示排版，另存 v2；完整 v1、修订差异和两版冻结全部保留，数学/范围必改0。STA 作者为 root 与 transport；foundation 在独立旧来源准备冻结后才接收171LF候选，完整重建 STA1–17，PASS，必改0。两份审稿各计一票、同一独立 reviewer，祖先增票0；root 的 STA 核查是共同作者核查。

root 完整接收 SX-v2 228LF+审稿107LF，STA171LF+审稿118LF，共624LF；另完整读 own114 intake76LF 与 primary memo64LF，共140LF，总764LF。root 针对三份 primary 实际选读91个解析行，不声称通读。不同阅读者的来源行数不相加冒充 root 的全读。上游角色、选读、保留读取和读取错误边界均保存在原账本与[本批来源审计](../input/signed-source-and-sliced-trial-source-audit.md)。

七个冻结包236件、四个规范数学/审稿原串及[LG/FUI/BW 实际回执](../input/signed-source-and-sliced-trial/log-spatial-budgets-publication-receipt.json)原样接入。上一批实际提交2b63a3e，345件完整回读一致，总7070865B；非强制条件更新1次成功、回读错误/重试0，实际本地文件名查找错误另有准确记录。

本批数学程序、测试重放、received-helper 执行与外发消息均为0。身份核验和提交准备使用 root 自写 metadata；不能把这些操作称为数学实验或证明测试。作者包保留各自真实历史执行记录。

后续发布须再次读取实际远端引用与真实树，逐一检查新路径和导航 baseline；只以非强制 expected-SHA 更新提交，逐件固定提交回读后另生成实际回执。未声明修改的远端 mode/type/blob 必须全部保留。旧后台仍不能推定已停止。

## 6. 尚未支付的下一步

完整正遗漏源在任意确定近完整观察集、全部有限强度下的无预算四矩界仍未完成；可核的方向是原协方差回归系数符号或绕开该符号的实际矩估计。signed 类也只在明确预算内支付。ST 的支撑必要条件要求寻找保留原 completed law、真实响应和 covariance 的更有效 odd 试探，不能再把切片计数当作充分幅度来源。

原非高斯正幅度、固定纯幂的幅度与指数、全实网格唯一场、混合矩及完整共形主项仍须继续证明。IIC 的非局部连接与 Gaussian 平均限序研究、其他 unit 的真实新接口将按原假设逐项接入，不把条件推论写成原问题已解。
