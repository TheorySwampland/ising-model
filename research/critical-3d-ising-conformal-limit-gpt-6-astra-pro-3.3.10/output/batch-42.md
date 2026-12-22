# 第四十二批：完整轨迹绝对影响与 Gevrey 阶数界

Unit **Ising 3.3.10**；形成与独审完成于 **2026-10-12 UTC**。**完整初冻获得唯一非贡献者独审 scoped PASS，零数学 R1；两位形成作者均已实际完整接收并接受，主稿仅状态采用，导航已整合。** Root 已完成报告和范围全文、全部来源封套与原文逐字核对的实际接收；本批 B42 远端发布仍待实际发生。原题 **OPEN**。

## 1. 从固定阶有限窗极限到完整轨迹积分

沿用原始 \(\mathbb Z^3\) 上的普通随机交织过程：每个原子是一条包含所有返回的完整双向暂态轨迹，计入重数。每条有向最近邻边的跳跃率为一，因此
\[
g=G_{\rm SRW}/6,\qquad \nu_g=6\nu_{\rm SRW},\qquad
\operatorname{cap}_g=6\operatorname{cap}_{\rm SRW}.
\]
本地强度 \(u\) 对应标准强度 \(6u\)，没有把轨迹换成独立顶点或单次游程。

令 \(F_\infty(\omega)\) 表示原点不属于任何无限空分量，占据原点也算失败；\(q(u)=E_uF_\infty\)。对完整轨迹 \(v\)，记 \(\Delta_vF(\omega)=F(\omega+\delta_v)-F(\omega)\)。在 DRS 提供的同一小强度区间 \([0,b]\) 内，先固定一个可由其尾界弱化得到的 \(0<\eta<1\)。对每个 \(0<b_0<b\)，本批证明存在与所有整数 \(m\ge1\)、\(u\in[0,b_0]\) 无关的 \(C_0,K<\infty\)，使
\[
\sup_{0\le u\le b_0}
E_u\int_{(W^*)^m}
\left|\Delta_{v_1}\cdots\Delta_{v_m}F_\infty(\omega)\right|
\,d\nu_g^{\otimes m}
\le C_0K^m(m!)^{1/\eta}.
\tag{PAI1 / PAI32}
\]
并且
\[
q^{(m)}(u)
=E_u\int\Delta_{v_1}\cdots\Delta_{v_m}F_\infty(\omega)\,
d\nu_g^{\otimes m}.
\tag{PAI2 / PAI25}
\]
这是完整轨迹测度上的绝对可积公式。在零强度，基底云为空，导数是 PWS39 已经识别的相容右导数。对固定的正强度 \(u\) 和阶数 \(m\)，绝对可积性在实际联合测度 \(P_u\otimes\nu_g^{\otimes m}\) 中成立，因而内部积分几乎处处绝对收敛。

## 2. 先在有限质量内证明 Poisson 导数

取整数盒 \(Q_L\)，\(E_L=\{v:v\text{ 访问 }Q_L\}\)，\(c_L=\nu_g(E_L)\)。有限失败指标 \(F_L\) 表示原点无法在盒内通过空顶点到达内边界。对每个允许的基底云和任意有限插入元组，\(F_L\uparrow F_\infty\)。不需要无限空分量的唯一性。

[DRS 原始定理与推论](https://arxiv.org/pdf/1206.6635) 的有限空簇直径尾界给出
\[
0\le q(u)-q_L(u)\le Ae^{-aL^\eta},
\qquad 0\le u\le b,\quad L\ge1.
\]
实际非负平衡测度、原点的最后离开分解和三维 Green 下界给出 \(c_{2L}\le CL\)。这不是泛正定矩阵断言。

对
\[
K_{m,L}=\sum_{S\subseteq[m]}(-1)^{m-|S|}
F_L\!\left(\omega+\sum_{i\in S}\delta_{v_i}\right),
\]
若任一插入轨迹避开 \(Q_L\)，切换该下标的两项相消，所以 \(K_{m,L}\) 支持于 \(E_L^m\)。**先证明这一消去，再积分未使用的坐标。** 有限 Poisson 计数展开中，每条轨迹的归一化分布不依赖 \(u\)，逐阶微分得到有限窗的真实 add-one 公式；未使用坐标只贡献有限因子 \(c_L^{m-j}\)。此计算也包括 \(u=0\)，没有先行使用无限强度生成元。

## 3. 非负增量系数支付绝对值

令 \(\delta_L=F_{2L}-F_L\ge0\)。它不必随轨迹插入单调。对 \(j\ge0\)，定义
\[
A_{j,L}(u)=\int E_u\delta_L\!\left(\omega+\sum_{i=1}^j\delta_{v_i}\right)
\,d\mu_{2L}^{\otimes j}.
\]
叠加强度 \(h\) 的独立有限 Poisson 云，得到
\[
E_{u+h}\delta_L=e^{-c_{2L}h}\sum_{j\ge0}\frac{h^j}{j!}A_{j,L}(u).
\]
全部系数非负。正强度时 \(j=0\) 项必须保留；证明不假定它消失，也不额外断言它处处非零。

取
\[
H=\min\{b-b_0,a/(2C),1\},\qquad h_L=HL^{\eta-1},\qquad d=a/2.
\]
严格 \(\eta<1\) 保证所有整数 \(L\ge1\) 的 \(u+h_L\le b\)。逐项抽取非负系数并使用统一尾界，得到
\[
A_{j,L}(u)\le A j!H^{-j}L^{j(1-\eta)}e^{-dL^\eta}.
\]
再对差分核先消去避开 \(Q_{2L}\) 的坐标，在有限积空间内取绝对值，得到关键精细界
\[
E_u\int|K_{m,2L}-K_{m,L}|\,d\nu_g^{\otimes m}
\le Ae^{-dL^\eta}\sum_{j=0}^m
\frac{m!}{(m-j)!}C^{m-j}H^{-j}L^{m-\eta j}.
\tag{PAI20}
\]

## 4. 实际联合 \(L^1\) 极限与全部整数截断

每个固定 \(u,m\) 下，上界沿 \(L,2L,4L,\ldots\) 可和，故有限核在实际 \(L^1(P_u\otimes\nu_g^{\otimes m})\) 内收敛。有限个子集指标的逐点极限恰为完整核；望远镜求和后用 Fatou 识别该极限。由每个整数 \(L\) 开始，得到
\[
\sup_{u\le b_0}E_u\int|K_{m,\infty}-K_{m,L}|\,d\nu_g^{\otimes m}
\le A_{m,b_0}e^{-a_{m,b_0}L^\eta}.
\tag{PAI24}
\]
这里常数允许依赖固定阶数。该式不要求有符号核单调，也不把不同强度的随机云误当作同一个固定 \(L^1\) 对象。

绝对可积性成立后才使用 Fubini，随后结合 [已发布 PWS39](https://github.com/TheorySwampland/ising-model/blob/54ab23a3a690e6184f685e2f95419444d56e91ce/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.10/work/poisson-window-smoothness.md) 的实际有限窗导数收敛，识别 \(q^{(m)}\)。PWS39 原先只支付固定阶的有限有符号积分极限；本批另行支付完整积测度的绝对值及所有阶数的一致增长界。

## 5. 保留组合因子得到 \(1/\eta\) 的阶数界

设 \(k=m-j\)、\(\rho=\eta^{-1}-1>0\)、\(p=\rho m+k\)。对 PAI20 按二倍窗求和，标量最大值是
\[
\sup_{x>0}x^{m-\eta j}e^{-dx^\eta/2}
=\left(\frac{2p}{de}\right)^p.
\]
精细保留的系数为 \(m!/k!\)。阶乘下界给出
\[
\frac{p^pe^{-p}}{k!(m!)^\rho}
\le\left[\frac{(\rho+t)^{\rho+t}}{t^t}\right]^m
\le\eta^{-m/\eta},\qquad t=k/m\in[0,1].
\]
端点 \(k=0\) 用 \(0^0=1\) 连续解释，\(k=m\) 也保留。其余因子和 \(m+1\) 项之和均吸收到常数的 \(m\) 次幂，得到 PAI32 的 \((m!)^{1/\eta}\)。因此 \(q\) 在明确的单侧意义下是 Gevrey \(s=1/\eta>1\)。阶数不声称最优，也不推出解析性。

## 6. 增长次数的有限 Taylor 多项式与有限空腔

对每个整数 \(n\ge1\)，精确积分余项为
\[
\left|q(u)-\sum_{j=0}^{n-1}\frac{q^{(j)}(0)}{j!}u^j\right|
\le C_0(Ku)^n(n!)^\rho.
\]
多项式次数是 **\(n-1\)**。令 \(\beta=1/\rho=\eta/(1-\eta)\)，在充分小的正强度取
\[
n(u)=\left\lfloor(2Ku)^{-\beta}\right\rfloor.
\]
利用 \(n!\le n^n\) 与未取整量至少二，余项不超过 \(C_0e^{-c u^{-\beta}}\)。所以固定 \(\alpha>0\)，对每个充分大的实数 \(R\)、\(u=\alpha/R\)，次数量级为 \(R^\beta\)，误差为 \(C_\alpha e^{-c_\alpha R^\beta}\)。系数是实际无限窗导数；没有声称可在随 \(R\) 增长的阶数上用某个有限窗同时替换它们。

有限空腔概率
\[
f(u)=q(u)-(1-e^{-u/\gamma}),\qquad \gamma=g(0,0),
\]
表示原点空置而仅属于有限空分量。占据原点指标的 \(m\) 阶核仅在所有插入轨迹访问原点时可能非零，其导数为 \((-1)^{m+1}\gamma^{-m}e^{-u/\gamma}\)。更强地，\(F_L-O_0\) 仍是取值零或一的指标，且相邻窗口增量仍为同一个 \(\delta_L\)。因此 \(f\) 的完整绝对核、Gevrey 界和 Taylor 余项可以使用**相同的 \(C_0,K\)**，不需要其他批次的一阶系数或正性结论。

## 7. 审票、来源与提交连续性

数学形成者为 **/root** 与 **/root/protected_patterns_continuation**。唯一完整独审由冻结后新建的 **/root/batch42_independent_review** 给出，绑定初稿 **24563 B / 411 LF**，全范围 scoped PASS、零数学 R1。本报告由同一人随后以文档编辑角色整理，新增独立票为零。Root 对完整 review175 LF 与 handoff398 LF 的实际接收分别完成于 23:44:47、23:46:29 UTC；写作作者分别完成于 23:46:32、23:46:40 UTC。Root 已于 2026-10-12 23:58:23 UTC 实际完整接收作者记录。

采用后的主稿 **25739 B / 411 LF** 只有 LF3、411 两个状态段改变，精确逆回初冻；数学、原始 source/freeze、唯一审票及其 handoff 均保持冻结。Root 于 2026-10-13 00:00:53 UTC 实际读回主稿状态、三份导航的新正文与映射；随后于 00:01:12 UTC 补读最终 ENTRY 中对有符号积分与绝对范数的澄清及最终 metadata。

独审者实际全文读完源记录的全部 37526 字符，包括四个完整原始字串；另实际读完 PWS39 canonical299 LF 并做指定 immutable 内容的 GitHub 逐字节核对。DRS 的实际读取限于已经明确的必要原始定理、推论和模型定义；没有冒称重做其整篇重整化证明。当前来源包将九项必要记录各保存一次，原始 source 内已有四原串不在外层重复；历史 pending 保持原文，后到真实状态另记。

上一批 B41 已实际发表于 [628ae898d88fd77af3101188008e7e8d9410ae0b](https://github.com/TheorySwampland/ising-model/commit/628ae898d88fd77af3101188008e7e8d9410ae0b)，对应 [实际短回执](publication-batch-41.json)。它只记录提交连续性，**不是 B42 数学前提**。B38、B40、B41 均没有作为本批定理输入。

本批文件：[数学主稿](../work/poisson-absolute-influences.md)、[唯一完整独审](../msg/batch42-poisson-absolute-influences-review.md)、[来源账](../input/batch42-source.json)、[采用范围](../msg/review-batch42-scope.md)。

## 8. 尚未支付的原始问题

本批证明的是小强度区间上的普通轨迹概率正则性。逐强度、逐阶数的几乎处处内积分收敛，不升级为所有强度共用的异常零集，也不交换强度上确界与期望。它不证明整个亚临界相或临界强度处的正则性，不求出高阶系数和符号，不证明无限 Taylor 级数收敛。

这些概率导数不是 Ising 协方差或真实响应幅度的导数。本批没有支付正的宏观保留响应、native 方差幅度、capacity/Binder 余量、非高斯性、固定纯幂全实网格标度极限、OS/聚类或 Möbius/SCT 协变性。原题仍 **OPEN**。全部数学证据是解析证明；未用数值试验、枚举、CAS 或证明助手充当证明，未改其他 unit。
