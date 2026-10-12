# 第三十八批：有限空腔的一阶强度与单一源费用

Unit **Ising 3.3.10**，2026-10-12 UTC。**本批数学已采用：唯一完整非贡献者独审 scoped PASS、零数学 R1；两位形成作者均已实际完整接收。主稿仅两处状态更新，数学与审票保持冻结。** 最终报告、范围、来源新字段及已读原记录的精确合成接收已由 root 完成；本批实际发布仍待远端写入和读回。原题仍为 **OPEN**。

## 1. 本批推进了什么

[主稿 finite-cavity-first-order.md](../work/finite-cavity-first-order.md)把 ordinary 随机交错障碍的有限空腔概率明确到严格正的一阶系数，并把 CWC37 中删点和有限空腔的源费用合并为单一的 \(2q(u)\)。这里 \(q(u)\) 是原点不属于无限空域分量的概率，\(f(u)\) 则只统计原点空置但所属分量有限的情形。本批的两个核心结论是

\[
f(u)=\kappa_f u+O(u^{3/2}),\qquad 0<\kappa_f<\infty,
\]

\[
0\le\frac{\mathcal I_w(u)}{V_w}\le1-A_w(u)
\le\mathfrak W_w(u)+2q(u),\qquad
2q(u)=2\kappa u+O(u^{3/2}).
\]

其中 \(\kappa=6\theta_0'(0)\)、\(\kappa_f=\kappa-\gamma^{-1}\)，\(\gamma=g(0,0)\)。\(\mathcal I_w\) 是 ORM27 已构造的累计保留端点响应，\(V_w\) 始终是原 Ising 方差。此处的旧 \(C^1\) 定理及差商误差来自 Sznitman 的既有结果；本批完整给出它们在当前定标下的应用、单轨迹系数解释及合并费用。条件 FK 预算 \(\mathfrak W_w\) 仍没有渐近估计，因此不据此宣称正宏观响应、响应退零或原题解决。

## 2. 标记随机盒给出实际 \(O(u)\) 上界

FCR1 保留每条相邻有向边速率一、总速率六，故 \(g=G_{\rm srw}/6\)、\(\operatorname{cap}_g=6\operatorname{cap}_{\rm srw}\)，native 强度 \(u\) 对应标准强度 \(6u\)。这也是 \(\nu_g=6\nu_{\rm srw}\) 的完整双向轨迹 Poisson 法则。

FCR2–5 先抽样一个固定低强度 \(u_0\) 的**未标记**轨迹云，再给每个完整轨迹独立附加 \([0,u_0]\) 均匀标记。随机半径 \(D\) 只由未标记云决定：取第一个碰到该云空域无限分量的居中盒。DRS Theorem 1.1(1.2)直接给出这个 \(D\) 的 stretched-exponential 尾界。

令 \(N_n\) 为命中半径 \(n\) 盒的轨迹数。由容量上界 \(\operatorname{cap}_g Q_n\le Cn\)，有 \(E N_n^2\le C(n+n^2)\)。沿倍增尺度应用 Cauchy–Schwarz，得到 \(E N_D<\infty\)，而无需假定 \(D\) 与轨迹数独立。条件于未标记云，若命中 \(Q_D\) 的轨迹均未保留，整盒清空并连接到一个始终保留的无限空域分量。因此

\[
q(u)\le E\bigl[1-(1-u/u_0)^{N_D}\bigr]
\le\frac{u}{u_0}E N_D\le Cu.
\]

这一推导使用实际轨迹标记。随机盒在低强度标记被揭示之前选定；它不假定顶点独立删去，也不把一个大的有限空簇当作无限分量。

## 3. 严格正的有限空腔系数和可截断单轨迹公式

FCR6–7 对 Sznitman 旧式(39)在标准起点零、步长 \(h=6u\) 直接应用，得到 \(q(u)=6\theta_0'(0)u+O(u^{3/2})\)。减去精确的原点占据概率 \(1-e^{-u/\gamma}\) 后，只靠非负性尚不能支付 \(\kappa_f>0\)。

FCR8–11 为严格正性使用真实双向入口律。令 \(S=\{\pm e_1,\pm e_2,\pm e_3\}\)，\(\mathcal A\) 为访问全部六个邻点且始终避开原点的轨迹类，\(\rho=\nu_g(\mathcal A)\)。以 \(e_1\) 为入口，反向过去按实际“不再返回入口”条件律选取一段向远方的路径，之后同时避开原点和入口；正向未来在去掉原点的连通晶格上访问六邻点，再从远处永久避开原点。Green 命中界使两部分均有正概率，入口律乘积给出

\[
0<\rho\le\gamma^{-1},\qquad
f(u)\ge e^{-u/\gamma}(1-e^{-\rho u}),\qquad
\kappa_f\ge\rho>0.
\]

FCR12–17 进一步识别了**完整**系数。令 \(\mathcal D_L\) 为单条轨迹已使原点无法在 \(Q_L\) 中到达内部边界的轨迹类，允许该轨迹直接命中原点；\(\kappa_L=\nu_g(\mathcal D_L)\)。完整轨迹的有限窗口 Poisson 实验给

\[
|q_L(u)-u\kappa_L|\le\tfrac32u^2\operatorname{cap}_g(Q_L)^2.
\]

结合 DRS Corollary 1.2 的一致有限空簇尾界和 \(q(u)\le Cu\)，取对数尺度 \(L(u)\)，先在不借用 \(C^1\) 结论的情况下识别 \(\lim_{u\downarrow0}q(u)/u=\lim_L\kappa_L\)。再与既有导数比较，得到

\[
\kappa_f=\nu_g\{w^*:0\notin\operatorname{range}(w^*),\quad
0\text{ 在 }\mathbb Z^3\setminus\operatorname{range}(w^*)\text{ 中的分量有限}\}.
\]

此轨迹类允许任意大的有限空腔，其总强度有限由证明支付。旧式(39)的误差还给出

\[
0\le\kappa-\kappa_L=\kappa_f-(\kappa_L-\gamma^{-1})
\le C'e^{-c'L^\eta}.
\]

主稿借 ORM7 的实际有限迹率写出 \(\kappa_L\) 的有限容量容斥和；这是精确有限公式及误差证明，没有进行数值求和，也不宣称未知系数的数值。

## 4. 原 Ising 源只收取一次 \(2q\) 费用

FCR18–21 固定原临界、零外场、unit NN 耦合的自由态 Ising，以及任意确定非零非负可和源 \(w\)。对有限顶点障碍 \(O'\)，把源分成无限确定保留分量上的 \(w_\infty\) 和其余 \(b=w-w_\infty\)。后者同时包含被删去的源与保留有限分量中的源。

CWC19 对同一确定分量的比较及条件核对非负源的单调性给

\[
0\le V_w-V_w(O'^c)
\le C^*_{K(O')}(w\mathbf1_{O'^c})+2G_E(b,w),
\quad C^*=\min\{C^P,C^J\}.
\]

这里两项 \(C\) 是真实删图 FK 在“有限修补边全开”和“真实密度饱和”事件下的条件连接增量，分母均为正；仍保留原真空边际密度，未把条件量替换为 raw opening 或 matching 证书。

若 \(O'\subseteq\mathcal O^u\) 是任意在 fresh FK 抽样前选定的可测有限障碍，则完整空域中的每条无限路径也保留在 \(O'^c\)。逐点概率包含关系、平移不变性和 Tonelli 给 \(E[2G_E(b,w)]\le2q(u)V_w\)。这样删点与有限空腔作为一份合并源只收费一次。

对完整障碍取 \(O_N=\mathcal O^u\cap Q_N\)，每个固定 \(w,u\) 先用 ORM 的全诱导域统一近似传递**物理协方差**，再取标量 liminf：

\[
\mathfrak W_w(u)=\liminf_{N\to\infty}
\frac{E\min\{C^P_{K(O_N)}(w\mathbf1_{O_N^c}),
C^J_{K(O_N)}(w\mathbf1_{O_N^c})\}}{V_w}.
\]

顺序始终是逐障碍取 min、障碍平均、最后 liminf；没有把条件 FK 测度送到无限全开事件。ORM 的累计响应仅用其连续非减测度性质，未假设无限体积响应密度或绝对连续性。对完整原 Gaussian 源 \(w_R(x)=e^{-|x|^2/(2R^2)}\) 和所有实数 \(R\to\infty\)，取 \(u_R=\alpha/R\) 后的几何费用为 \(12\theta_0'(0)\alpha/R+O_\alpha(R^{-3/2})\)。每个固定 \(R\) 的截断极限先完成，未推定统一 \(N(R)\) 速率。

## 5. 来源、审查和未付问题

写作作者实际完整接收的 CWC37 数学版本为 **42,811 B /455 LF**，随后实际读取 49-LF 状态差异和 canonical 两个新状态段，精确反演到该数学初冻；再于 22:31:17 UTC 完整读取 [B37 发布回执](publication-batch-37.json)，登记实际提交 **9a4e2c1e9d89a3194ba2450f6162b97d5cd85e26**。这三步分别记录，不追认为一次新的 canonical 全文阅读。B37 的远端核验属于 root，未伪装成 B38 作者的独立远端审计。

本批作者为 **/root** 与 **/root/protected_patterns_continuation**。DRS 的低强度定理与模型定义按实际读取深度采用；Sznitman 的引言和完整 Section 1（含式39）由作者实际读取，后续变分证明未采用。文档写者 **/root/batch24_integration** 已完整读取本批主稿392 LF、来源446 LF、初冻97 LF和后到接收记录，只负责整合，不继承其他人的原文阅读，也不增加数学独审票。详见[来源账](../input/batch38-source.json)与[采用范围](../msg/review-batch38-scope.md)。[唯一完整独审](../msg/batch38-finite-cavity-first-order-review.md)由 **/root/native_response_continuation** 完成，scoped PASS、零数学 R1；文档写者已实际完整收到196 LF审票与395 LF交接，root 与写作作者分别于 22:42:04、22:44:41 UTC 完整接收相同审票与交接，各自接受全部范围，均不增加票。

审票绑定 **33,499 B /392 LF** 的完整数学初冻。Root 随后仅更新主稿第 3、392 行状态，canonical 为 **33,837 B /392 LF**；精确反向替换恢复初冻全部字节。三份导航只增加本批入口和缺口第 44 节，历史内容可精确恢复；原始记录中的早期 pending 与后到实际完成分别登记。

目前仍缺 \(\mathfrak W_{w_R}(\alpha/R)\) 的实际渐近估计、正宏观保留响应、native 方差幅度和非高斯 Binder 缺口。有限空腔的严格一阶概率既不是 Ising 损失的正下界，也不消除条件预算。原固定纯幂、全实网格的非高斯共形标度极限以及完整 OS、clustering 和 Möbius/SCT 目标继续 **OPEN**。
