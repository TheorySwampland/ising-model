# Ising 3.3.8 — Batch 28：任意块 packing 的二奇点证书平均消失

日期：2026-10-12 UTC。唯一新证明作者：/root/linear_response。
完整非作者独审：/root / Lacia；整稿 PASS，必修修改 0。
报告与来源账本整理：/root/b18_report，不新增数学独审票。

## 1. 已完成的结果与适用范围

本批证明一个覆盖任意块大小和形状的原历史平均上界。
给定实际有限删除集 \(K\)，对任意边互不重叠的块族，
保留每块正展开中所有恰有两个奇度端点的子集，
用真实删边 cavity 的 retained-leaf 协方差下界计值；
再对每条实际历史的全部这类块族取最大，记为 \(\mathfrak C_K\)。
所用块分母明确为已支付的 \((1+t)^{|B|}\)。本批得到
\[
 0\le\mathfrak C_K\le R_K\le V,\qquad
 0\le E_\nu\mathfrak C_{K_H}
 \le\min\{V,12c_0\lambda F_*^2\}.
\]
对原方差归一 Gaussian 源，\(V_N=1\) 且每个实 \(N\ge4\) 有
\[
 E_{\nu_N}\mathfrak C_{K_H}(w_N)
 \le\frac{12c_0\lambda}{c_{\rm eff}N}\longrightarrow0.
\]
因此整类已定义证书不能给出正的宏观平均下界；
真实外部响应 \(R_K\) 的宏观平均尚未由此确定。

完整证明见 [AP 主稿](../work/arbitrary-block-packing-obstruction-batch-28.md)
全部 AP1–AP24 与未编号论证，430 LF。
[独审](../msg/review-arbitrary-block-packing-batch-28.md) 全部 240 LF
已经由作者全文读取并接受。
[形成记录](../msg/formation-arbitrary-block-packing-batch-28.md) 的原 185 LF
与新增 42 LF 分别保留交审历史和实际接受；最终共 227 LF。
主稿及独审正文未改，旧 pending 状态由形成记录的接受追加明确接续。
确切字节、来源读域及发布接续见
[本批来源账本](../input/batch-28-source-ledger.json)。

## 2. 同一原模型、源与外部目标

先在自由边界的有限立方晶格最近邻子图证明确定性比较，
删边后保留全部顶点。无限结论采用指定的临界自由态及真正有限删边自由态。
设
\[
 t=\tanh\beta,\quad p=\frac{2t}{1+t},\quad
 \lambda=\frac{t}{1+t},\quad
 c_0=2t(1-t)(1-p)^4>0.
\]
这些常数对每个有限正 \(\beta\) 都有效，未引入临界温度数值条件。
非零非负源 \(w\) 在抽样前固定；无限时要求 \(W=\sum_xw_x<\infty\)。
写 \(G_J(x,y)=\varphi_J(x\leftrightarrow y)\)，并设
\[
 F_J(z)=\sum_xw_xG_J(z,x),\quad F=F_E,\quad
 F_*=\sup_zF(z)\le W,\quad
 V=\sum_{x,y}w_xw_yG_E(x,y)>0.
\]
全部辅助恢复步骤都计算同一 retained-edge 目标
\[
 S^K=\sum_{x,y}w_xw_y
 1_{\{x\leftrightarrow y\text{ using only open edges in }E\setminus K\}},
 \qquad
 R_K=E_{\varphi_E}S^K-E_{\varphi_{E\setminus K}}S^K .
\]
上法是全图 FK 法下忽略所有 \(K\) 边的观测，下法是 fresh 全 \(K\)-deleted FK。
图单调性及 \(S^K\le S^\varnothing\) 给 \(0\le R_K\le V\)。
这个差与完整方差损失有不同定义；后续上界始终针对所定义证书。

实际历史法保留原两点函数加权有序源对和 deterministic-order parity trail：
\[
 \nu(x,y,h)=\frac{w_xw_yG_E(x,y)}V\,\pi_{x\to y}(h).
\]
全部查询含零回答均进入 \(K_h\)，每条边至多查询一次；
对角源对采用空 \(K_h\) 与空访问集 \(V_h\)。
原 proper completion 输入保证 \(K_h\) 几乎处处有限，
不假定 \(E_\nu|K_H|\) 或访问数的均值有限。（AP2–AP4、AP18。）

## 3. 任意块和全部二奇端点子集

对两个不同端点定义
\[
 H_{K,r}=E\setminus(K\cup\operatorname{star}_E(r)),\qquad
 m_K(\{a,b\})=
 \max_{\substack{(r,s)=(a,b)\ {\rm or}\ (b,a)\\
                  \{r,z\}\in E\setminus K}}
 w_rF_{H_{K,r}}(z)G_{H_{K,r}}(z,s).
\]
最大只有至多十二个候选，空候选取零；\(H\) 删除全部 \(K\) 和端点整个 star，
保留孤立顶点，完全不含已在辅助步骤中恢复的 \(K\) 边。
若 \(\partial C\) 表示有限边集 \(C\) 的奇度顶点集，令
\[
 \mathcal C_K(B)=
 \frac{c_0}{(1+t)^{|B|}}
 \sum_{\substack{C\subset B\\|\partial C|=2}}
 t^{|C|}m_K(\partial C),\qquad \varnothing\ne B\subset K.
\]
这里的 \(C\) 可以另含环和偶度分量，全部均被计入。
packing \(\mathcal B\) 只要求各非空 \(B\) 的边互不重叠；
块可以不连通、共享顶点和 retained 边，也无需覆盖 \(K\)。
定义
\[
 \mathfrak C_K=\max_{\mathcal B}
                  \sum_{B\in\mathcal B}\mathcal C_K(B).
\]
固定有限 \(K\) 时这是有限候选中的实际最大，允许值为零的空 packing，
未对块数、块大小、形状或选择复杂度加先验上限。（AP5–AP7。）

## 4. 为什么每个证书确实由同一响应支付

依任意顺序恢复所选块，再恢复剩余 \(K\) 边；同一 \(S^K\) 的非负增量
严格 telescope 为 \(R_K\)。辅助恢复序号与 observer 查询序号分开。
当前图 \(J\) 允许含此前恢复边，当前块 \(B\) 尚缺失。
对 \(J\)-open clusters 独立公平着色，精确密度为
\[
 \frac{D_B}{E_{\varphi_J}D_B},\qquad
 D_B=\sum_{C\subset B}t^{|C|}I_{\partial C},\qquad
 1\le D_B\le(1+t)^{|B|}.
\]
\(I_A\) 表示每个开簇包含偶数个 \(A\) 中顶点；它随簇合并递增。
当 \(A=\{a,b\}\) 时恰是两点连接指标。
FK 关联性使每项协方差非负，故真实增量满足
\[
 \Delta_B\ge
 \frac{\sum_{C\subset B:\,|\partial C|=2}
           t^{|C|}\operatorname{Cov}_{\varphi_J}(S^K,I_{\partial C})}
      {(1+t)^{|B|}}.
\]
这里仅用真实分母的上界，没有把两种分母认作相等。（AP8–AP10。）

对每个被保留的 \(C\)，选择奇端点 \(a\) 和 retained 边 \(f=\{a,z\}\)。
至少一条 incident \(C\) 边在当前 \(J\) 缺失，所以至多还需关闭四条边，
含任何此前恢复边；其实际条件事件概率至少 \((1-p)^4\)。
固定边 pattern 后的 FK 法关联，条件均值随 pattern 单调，
pattern 边际也关联，因此全协方差的两项符号均已支付。

关闭后 leaf 位 \(Z\sim{\rm Bernoulli}(t)\) 与当前外部法独立。
设 \(M\) 为 \(z\) 沿所有非 \(K\) 外部边连到的源质量，
\(J_b\) 为当前外部的 \(z\leftrightarrow b\)；后者可用此前恢复边。
精确分解和保留的协方差为
\[
 S^K=S_{\rm ext}^K+w_a^2+2w_aZM,\quad I_{a,b}=ZJ_b,
\]
\[
 \operatorname{Cov}(S^K,I_{a,b}\mid{\rm closures})
 =t\operatorname{Cov}(S_{\rm ext}^K,J_b)
 +2w_a\{t(1-t)E(MJ_b)+t^2\operatorname{Cov}(M,J_b)\}.
\]
先用外部关联性，再比较真正较小的 \(H_{K,a}\)，得到下界
\(2w_at(1-t)F_{H_{K,a}}(z)G_{H_{K,a}}(z,b)\)。
付关闭概率后，每个 \(C\) 可分别取最大，
\(\operatorname{Cov}_{\varphi_J}(S^K,I_{\partial C})\ge c_0m_K(\partial C)\)。
这是同一法下各个数值不等式，不要求不同 \(C\) 的关闭事件同时发生。
因此 \(\Delta_B\ge\mathcal C_K(B)\)，求和取最大给
\(\mathfrak C_K\le R_K\)。（AP11–AP13。）

## 5. 一个实际属于子集的根边支付全部组合

对每个 \(C\)，选择实现 \(m_K\) 的端点方向 \(a\)，再选实际属于 \(C\)
且 incident 于 \(a\) 的边 \(e(C)=\{u,v\}\)；奇度保证它存在。
最大为零时任选同类根边。于是
\[
 m_K(\partial C)\le w_aF_*\le F_*(w_u+w_v).
\]
关键是 \(e(C)\in C\)。固定 \(e\in B\)，去掉其余选择和奇边界限制后，
精确有限和为
\[
 \frac{\sum_{C\subset B:\ e(C)=e,\ |\partial C|=2}t^{|C|}}
 {(1+t)^{|B|}}
 \le\frac{\sum_{C\subset B:\ e\in C}t^{|C|}}{(1+t)^{|B|}}
 =\frac{t(1+t)^{|B|-1}}{(1+t)^{|B|}}=\lambda .
\]
所以单块上界可沿 edge-disjoint packing 合并，逐历史得到
\[
 \mathfrak C_K\le
 \min\left\{V,c_0\lambda F_*
                  \sum_{\{u,v\}\in K}(w_u+w_v)\right\}.
\]
先有这一点态界，再取任意最大或随机选择，均不付候选数因子。
这里没有路径计数收敛条件 \(5\lambda<1\)。（AP14–AP16。）

任意长度简单路径块的全子集 \(C=B_i\) 是上述正展开的一项，故
\[
 c_0\sum_i\lambda^{|B_i|}m_K(\partial B_i)
 \le\mathcal C_K(\{B_i\})\le\mathfrak C_K .
\]
它包含任意增长长度上限乃至不限长的 edge-disjoint 路径 packing；
任意重叠路径的无约束总和则不在这个结论中。（AP17。）

## 6. 原历史访问与同源平移给出常数 12

[BH26](../work/local-block-response-and-history-obstruction-batch-26.md)
重建的实际 switching 输入给
\(\nu(a\in V_H)\le F(a)^2/V\)。
有限有源流加独立真空流中，访问蕴含总流连接；
标记副本 switching 给 \(G(x,y)P(x\leftrightarrow a)=G(x,a)G(a,y)\)。
无限时先限为至多 \(L\) 次查询完成的 cylinder，再取自由盒极限，
最后用原 proper completion 令 \(L\uparrow\infty\)；不采用 M0 前件。

把每条实际查询边赋给查询当时的 active endpoint。
该点实际被访问，每点至多六条边；零回答的另一端不必被访问。
因此
\[
 \sum_{\{u,v\}\in K_h}(w_u+w_v)
 \le\sum_{a\in V_h}\left(6w_a+\sum_{|d|_1=1}w_{a+d}\right).
\]
这个映射与上节的 \(C\) 根边选择有不同用途。
在同一平移不变态中平移整个源，其方差仍为 \(V\)，所以
Cauchy–Schwarz 给 \(0\le\sum_aw_{a+d}F(a)\le V\)。
Tonelli、访问界及 \(F\le F_*\) 联合得到
\[
 E_\nu\!\left[F_*\sum_{\{u,v\}\in K_H}(w_u+w_v)\right]
 \le\frac{F_*^2}{V}
 \left(6\sum_aw_aF(a)+\sum_{|d|_1=1}\sum_aw_{a+d}F(a)\right)
 \le12F_*^2.
\]
于是得到本报告首节的原平均上界。
整个过程保留原 \(G\)、源权和 \(V\)；无需临界 \(G\) 空间可和、
无权历史长度矩或筛选有利历史。（AP18–AP22。）

## 7. 无限限序、全实 Gaussian 与剩余缺口

先固定有限 \(K\)、有限源以及所有相关 star，再取自由盒极限。
增图 FK 耦合下，连接有有限路径 witness；有限终端的簇奇偶指标也随之传递。
关闭事件是概率一致为正的 cylinder，条件期望用比值传递。
然后恢复可和源：尾质量 \(\epsilon\) 对二次目标影响至多 \(2W\epsilon\)，
对线性场影响至多 \(\epsilon\)；固定 \(K\) 的全部子集、块与最大均有限。
这些点态无限比较完成后才对原有限历史平均，最后变化 Gaussian 尺度。

使用完整 Gaussian
\[
 g_N(x)=e^{-|x|^2/N^2},\quad
 A_N^2=\sum_{x,y}g_N(x)g_N(y)G_E(x,y),\quad
 w_N=g_N/A_N,\quad n_{{\rm eff},N}=1/F_{*,N}^2.
\]
[PB25–PB31](../work/pinned-prefix-budget-batch-18.md) 已付的谱输入及 Poisson
计算给 \(V_N=1\)、\(n_{{\rm eff},N}\ge c_{\rm eff}N\)，适用于每个实 \(N\ge4\)。
除平均 \(O(N^{-1})\) 外，Markov 界还给每个 \(\epsilon>0\)
\[
 \nu_N\{\mathfrak C_{K_H}(w_N)\ge\epsilon\}
 \le\frac{12c_0\lambda}{\epsilon c_{\rm eff}N}.
\]
常数与块大小、形状、数量、选择及辅助恢复顺序无关；
不要求 \(W_N\) 对增长 \(N\) 一致有界。（AP23–AP24。）

范围限制由证明的实际费用决定：
若改用 \(E_{\varphi_J}D_B\)，根边求和会留下尚未在本稿控制的
\((1+t)^{|B|}/E_{\varphi_J}D_B\)；
若保留四个及更多奇端点，指标是集体簇奇偶事件，不能直接代入二点 leaf 界。
后续 B29、B31 工作另行形成和审查，没有倒填为 AP 的证明前件。
最关键的方向仍是 \(\mathfrak C_K\le R_K\)：证书消失不推出真实响应消失，
也不推出 Gaussian 场。BH 的每个非空有限 \(K\) 严格正响应，
以及 OF/CF 的衰减正下界，与本结论一致。

本报告作者完整接收 AP430、独审240、最终形成227，另新全文读 BH850、
其完整独审321和最终形成289；这些都是报告来源读取，不增加独审票。
PB 主稿及完整独审是此前全文读过的来源；本次未新增 peer 或外部原论文读取。
未完成且未采用的温度、Watson/FILS 导航仅按形成记录保存，不成为数学前件。
本批作者、独审者及报告整理均未运行数学程序或旧诊断；
Python 只经 uv run 做文档身份、控制字符、JSON 与链接核验。

原始问题仍 **OPEN**：尚未得到一个固定 \(c>0\)、\(\Delta_\sigma\in(1/2,1)\)
下纯幂归一化、所有正实网格共同趋向的唯一非 Gaussian 分布场，
也未付齐所有实 Schwartz 混合矩、完整 OS 与聚类、分离点光滑核、
归一二点函数及完整有限像 Möbius/SCT 协变性。
本批完成的是原概率法下整类候选正证书的统一限制，继续研究的对象仍是
真实宏观响应或能够支付其正质量的更强量，及其通向完整原题的后续证明。
