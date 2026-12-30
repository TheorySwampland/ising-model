# 批次 42：保留实际路径几何的奇偶修复与完整 outside FK 响应

Unit **Ising 3.3.8**；2026-10-12 UTC。
数学共同作者 `/root/global_route` 与 `/root`；完整非作者审查 `/root/matching_audit`；
报告、来源账与发布整合 `/root/publication_reconcile`。
**GR1–GR26 与全部未编号论证 PASS，必修 0；原始完整问题仍 OPEN。**

## 1. 本批推进及尚未支付的结论

[完整题面](../input/problem.md)要求原三维临界自由态最近邻 Ising 自旋场的
固定纯幂和固定常数归一化、全实网格全序列极限、全部实 Schwartz 混合矩、
非高斯性、OS 公理和完整 Möbius 协变。本批没有证明或否定这一联合命题。

[GR 主稿](../work/geometric-parity-repair-response-batch-42.md)提出新的几何奇偶修复成本：
补边必须取自实际保留图 H，且支付沿途合并的全部原簇源质量，
包括没有奇标记的中间簇。它在原 vacuum 标签与 fresh 删图自由 FK 法下满足

\[
 0\le\mathcal M_K(w)\le\mathcal P_K(w)
       \le R_K(w)\le L_K(w)\le V_E(w).
\]

其中 \(\mathcal M_K\) 是原最小奇簇匹配证书，\(\mathcal P_K\) 是本批修复证书。
这是真实完整 outside 响应的下界，改进了丢弃保留图路径约束的任意配对。
本批还证明森林情形 \(\mathcal P_K=R_K\)，并给出实际最近邻长环上的
严格分离：\(\mathcal M_K/R_K=t^{L-1}\to0\)。
该长环的 R_K 本身也趋零，不能据此宣称原临界立方格有正的宏观响应。
原模型中的 \(\liminf_N\mathbb E_{\nu_{w_N}}\mathcal P_{K_h}(w_N)>0\)
及其 far-source 版本仍未证明。

## 2. 同一保留图上的真实法与精确归一化

先在齐次耦合 \(\beta>0\) 的有限零场自由图证明，
原模型应用取临界立方格 E、有限 \(K\subset E\) 与 \(H=E\setminus K\)。
删边保留所有顶点和非负可求和源 \(w\)，令 \(W=\sum_xw_x\)、
\(t=\tanh\beta\)、\(p=1-e^{-2\beta}\)，并设

\[
 S_w^H(\omega)=\sum_C\left(\sum_{x\in C}w_x\right)^2
  =\sum_{x,y}w_xw_y\mathbf1_{\{x\leftrightarrow_Hy\}},
 \qquad0\le S_w^H\le W^2.
\]

源点对有序求和；对角项在所有补边增量中消去。
对模二约简的有限偶集 A，\(I_A^H\) 表示每个 H-open cluster 的 A 奇偶数均为偶，
\(g_A^H=\varphi_H I_A^H\)。PM36 的精确插入密度与实际 vacuum 边际为

\[
 D_K=\sum_{B\subset K}t^{|B|}I_{\partial B}^H,\quad
 Z_K=\varphi_HD_K\ge1,\quad d\psi_K=(D_K/Z_K)d\varphi_H,
 \quad q_K(B)=t^{|B|}g_{\partial B}^H/Z_K.
\]

\(\psi_K\) 是原 \(\varphi_E\) 的实际 H-edge 边际；q_K 总质量一，
是独立原 vacuum HT 配置在 K 上的实际限制分布。
零 \(g_{\partial B}^H\) 标签权重为零。
观察量与奇偶事件始终在同一 H 上，不把其中一个换到更大的 restoration 图。
定义

\[
 R_K(w)=\psi_KS_w^H-\varphi_HS_w^H
       =\operatorname{Cov}_{\varphi_H}(S_w^H,D_K)/Z_K,
 \quad L_K(w)=\varphi_ES_w^E-\varphi_HS_w^H,
 \quad V_E(w)=\varphi_ES_w^E.
\]

未条件化 FK association 与全图限制比较给出 \(0\le R_K\le L_K\le V_E\)。
这里没有优化 q_K、替换 source/history 先验或丢弃原 Z_K。

## 3. 可行修复、点态最优下界与真正路径成本

修复家族只含有限保留边集：
\(\mathscr F_H(A)=\{F\subset H:F\text{ finite},\ \partial F=A\}\)。
F 可包括已经打开的边；修复只打开其余闭边，不关闭或重新抽样已有边。
A 可行当且仅当每个确定 H-component 含偶数个 A 点，
也当且仅当 \(g_A^H>0\)。
一方向由各分量中配对、有限路径的对称差构造 F；
反方向用有限度数和的奇偶性。
可行有限 F 全开的概率至少 \(t^{|F|}>0\)；
任意 \(I_A^H=1\) 配置又给出簇内有限配对路径。
此见证不要求整个 open cluster 有限。

定义

\[
 \mathfrak g_A^H(\omega;w)
 =\inf_{F\in\mathscr F_H(A)}
      [S_w^H(\omega\cup F)-S_w^H(\omega)]
\]

于可行 A；不可行 A 规定为零，仅对应 q_K 零权标签。
空 A 的空修复成本为零。有限图取 minimum，
可数图的有限 F 家族可数，故成本可测；不要求无穷图 infimum 达到。
成本满足 \(0\le\mathfrak g_A^H\le W^2\)。
逐次去掉 F 中的循环不改边界且不增加成本，所以可限于有限 parity forests；
成本仍是所有新连接源对的完整平方增量，不成为可加的边长。

对可行 A，GR9 精确证明

\[
 \mathfrak g_A^H(\omega;w)
 =\inf_{\omega'\supseteq\omega,\ I_A^H(\omega')=1}
       [S_w^H(\omega')-S_w^H(\omega)].
\]

任何 admissible 上配置都有有限簇内配对路径，其对称差给出 F；
\(\omega\cup F\subseteq\omega'\) 与非负源单调性支付反向不等式。
因此成本是仅依赖下配置、对**每个**合法 ordered pair 成立的最大点态下界。
这不声明最优运输，也不声明选择最便宜修复后得到实际 parity-conditioned FK 法。

每个修复后的簇含偶数个下层 A-odd clusters。
在其中配对，得到原 PM 最小匹配成本被全部合并交叉项支配，
故 \(m_A^H\le\mathfrak g_A^H\) **只对可行 A** 成立。
不可行标签的无约束匹配未必为零，不能无条件推广这一点态比较。
全部零质量簇与无标记中间簇均保留。

两标记 \(A=\{u,v\}\) 时，每个有限 F 包含一条简单 u–v 路径。
若 \(C_1,\ldots,C_j\) 是这条路径相遇的不同下层簇，则

\[
 \mathfrak g_{\{u,v\}}^H(\omega;w)
 =\inf_{P:u\to v\text{ simple in }H}
   \left[\left(\sum_{i=1}^jM_w(C_i)\right)^2-
                      \sum_{i=1}^jM_w(C_i)^2\right].
\]

路径多次访问同一簇只计一次；所有且仅这些簇被合并。
这支付中间簇质量，既不是路径长度，也不是路径打开概率的下界。

## 4. 条件协方差、原 vacuum 平均与无限体积

未条件化自由 FK association 给
\(\varphi_H(f\mid I_A^H=1)\ge\varphi_Hf\) 对每个有界递增 f 成立。
有限图上 weighted Hall 的向上闭包条件构造两个实际法的 edgewise ordered coupling；
不假设条件化后的 FK 法仍满足 FKG。
对该 coupling 用上一节点态下界，再乘实际 \(g_A^H\)，得到

\[
 \operatorname{Cov}_{\varphi_H}(S_w^H,I_A^H)
 \ge g_A^H\,\varphi_H[\mathfrak g_A^H(\cdot;w)].
\]

\(g_A=0\) 依不可行 convention 两边为零；\(g_A=1\) 时下配置本身
几乎处处有有限全开修复见证，成本与协方差也为零。
保留原标签系数与 Z_K 定义

\[
 \mathcal P_K(w)=\sum_{B:\,g_{\partial B}^H>0}
       q_K(B)\,\varphi_H[\mathfrak g_{\partial B}^H(\cdot;w)]
 =\mathbb E_{\eta^0\sim\mathbf P_E^\varnothing}
       \mathbb E_{\omega\sim\varphi_H}
       \mathfrak g_{\partial(\eta^0\cap K)}^H(\omega;w).
\]

两次抽样独立。乘 \(t^{|B|}/Z_K\) 并求有限标签和，给出完整的
\(\mathcal M_K\le\mathcal P_K\le R_K\le L_K\le V_E\)。
修复优化可在期望内部，是因为点态结论对真实 coupling 的每个 realization 成立；
没有在抽样后优化某个此前只对固定路径成立的概率估计。

原无限临界法固定有限 K、A 后处理。
有限自由盒下配置可递增耦合；有限标记分割由有限连接见证最终稳定，
故奇偶指示函数及 \(\varphi_{H_n}(f\mid I_A=1)\) 对 cylinder f 收敛到真实条件法。
在两份可数 binary edge product 的紧致可度量空间取有限 ordered coupling 的弱收敛子列，
用 cylinder 确定两边际，用逐坐标闭 order 事件的可数交确定全序。
上配置 \(I_A=1\) 来自已识别的上边际，不误用非局部事件的闭性。
最后直接在 limiting coupling 用有限 parity-path 见证和固定源的 \(W^2\) 支配积分。

这条路线**没有**断言有限盒修复 infima 收敛，没有要求无限最优修复，
也没有交换盒极限与物理尺度极限。
辅助 coupling 子列只服务固定 H、A，不是物理场尺度的子列。
新 coupling 证明不使用临界簇大小尾部；原历史 proper completion 另保留其临界前件。

## 5. 森林等式与两个精确最近邻检验

若 H 是森林且 A 可行，有限 \(\partial F_A=A\) 解唯一，
否则两解的对称差是非空有限偶森林，与叶顶点奇度矛盾。
于是 \(I_A^H=\mathbf1_{\{F_A\subseteq\omega\}}\)，
修复正是强制 F_A 全开。
森林自由 q=2 FK 为独立 Bernoulli\((p/(2-p))=\operatorname{Ber}(t)\)，
强制 F_A 打开恰好构造实际条件法，协方差下界成为等式，
从而 \(\mathcal P_K=R_K\)。可数森林用其同一 product free law、有限 F_A 和可求和源。
这不是说有限删边能把完整三维立方格变成森林。

精确分离例只取平面 \([0,r]\times[0,1]\) 矩形周界最近邻边，
H 是长 \(L=2r+1\) 的路径，K 是闭合它的最后一条边；未加入周界外边。
仅相邻 \(v_0,v_1\) 权重为一，其他点为零，标记为两个路径端点。
计算给出

\[
 g_A=t^L,\quad q_K(K)=\frac{t^{L+1}}{1+t^{L+1}},\quad
 \varphi_H\mathfrak g_A=2(1-t),\quad
 \mathcal P_K=R_K=\frac{2(1-t)t^{L+1}}{1+t^{L+1}},
 \qquad\frac{\mathcal M_K}{R_K}=t^{L-1}.
\]

匹配有正成本仅当第一条路径边闭且其余全部开，
其 fresh 均值为 \(2(1-t)t^{L-1}\)。
全闭配置上，匹配可把质量一与质量零的奇簇免费配对，
真实保留路径却必须收集中间 \(v_1\) 源，成本为二。
分离比可指数缩小，但真标签概率也压低 R；这是有限最近邻证书分离，
不是原无限格点临界正幅度或反例。

另取 n 顶点路径、全源权重一、两端标记。
全闭时 \(S=n\)、\(\mathfrak g=n^2-n\)；其 product law 下
\(\varphi_HS=n+2\sum_{d=1}^{n-1}(n-d)t^d\le n(1+t)/(1-t)\)，
而 \(\varphi_H\mathfrak g=n^2-\varphi_HS\)。
因此几何修复甚至在期望下也可远大于下层源方差，
MC/UG 的 \(m_A\le S\) 和相应二阶矩论证不能换名照用。
有统一方差上界的是实际 q_K 加权后的 \(\mathcal P_K\)。

## 6. 原历史、far 源包络与真实剩余缺口

对非零 w 保留原 proper SP 第一源对历史法

\[
 \nu_w(x,y,h)=\frac{w_xw_yG_E(x,y)}{V_E(w)}\pi_{x\to y}(h).
\]

全部零查询进入 K_h，对角只含真实空历史；已归属的临界 completion 保证 K_h 几乎处处有限。
独立抽取额外原 vacuum，并在给定 h 后独立 fresh 抽取 \(\varphi_{E\setminus K_h}\)。
逐历史用有限 K 定理与非负 Tonelli 得到

\[
 0\le\mathbb E_{\nu_w}\mathcal M_{K_h}(w)
 \le\mathbb E_{\nu_w}\mathcal P_{K_h}(w)
 =\mathbb E_{\nu_w}\mathbb E_{\eta^0}\mathbb E_{\omega_h}
    \mathfrak g_{\partial(\eta^0\cap K_h)}^{E\setminus K_h}(\omega_h;w)
 \le\mathbb E_{\nu_w}R_{K_h}(w)\le V_E(w).
\]

这个实际 q-weighted 界支付可积性，不要求 query-count 的一阶矩，
也不把逐标签较大的 \(W^2\) 再乘历史寿命。
每个固定修复增量是新连接有序源对上的非负二次式，
infimum 对非负源逐坐标单调。
对由 h 在 vacuum 标签与 FK 抽样前选定的 \(0\le z_h\le w\)，原 \(\nu_w\) 不变，
同一响应核的逐项非负性给出

\[
 0\le\mathbb E_{\nu_w}\mathcal P_{K_h}(z_h)
 \le\mathbb E_{\nu_w}R_{K_h}(z_h)
 \le\mathbb E_{\nu_w}R_{K_h}(w)\le V_E(w).
\]

这里没有声称响应核是半正定矩阵，也没有将 label-dependent 探针代入单一响应。
对每个实 \(N>0\)，原 \(g_N=e^{-|x|^2/N^2}\)、\(A_N^2=G_E(g_N,g_N)\)、
\(w_N=g_N/A_N\) 可求和且方差一，所以可取任意指定半径的
\(z_{h,N}=w_N\mathbf1_{x\notin V_h+B_{r_N}}\)。
此处只需可求和与正方差，没有把 PB 的 \(N\ge4\) 渐近估计错误外推。
新结论不提供 near-buffer 误差或该 far repair 的正宏观均值。

SP/HV 的原四点 variance-loss 分解确有这个完整 outside 正项；
HV 后续 completed FK 却是 S/V 偏置且含 \(\operatorname{Var}(S)/V\) 修正，不能混入上述法。
SP21 的物理网格同测验公式仍带 M0 等误差前件，
本批没有把它们自动移植到方差归一化 Gaussian，故没有宣布 Binder gap。
从真实正 repair 均值，到所需原场四点缺陷，再到固定归一化、全序列、
非高斯与完整共形性的证明链，仍有实质缺口。

## 7. 来源、完整独审与实际作者接收

[完整独审](../msg/review-geometric-parity-repair-response-batch-42.md)
逐项通过 GR1–GR26、无限 coupling、可测 infimum、森林和 NN 环、原历史与源包络；
完整内部非作者票数一，报告整合不增加数学审查票。
共同作者的分工和实际阅读保存在
[formation](../msg/formation-geometric-parity-repair-response-batch-42.md)。
global_route 形成修复、路径、森林、例子和源包络；
root 贡献正式无限条件 coupling 紧致性路线、避免 repair-infimum 极限和不可行标签约定。
root 因而是共同作者，不能充当本稿非作者审者。

主稿全部 593 LF 与旧 formation170 已由整合者各单段完整实读，
身份核验 20:09:27 UTC；新独审全部 476 LF 单段完整实读，
身份核验 20:13:41 UTC。原数学正文与独审不因报告整合而改写。
独审最终完整读回后时钟为 20:12:22 UTC。
root 已实际全文两段接收独审并于 20:13:05 UTC 核验后作为共同作者接受。
global_route 同样实际完整读取独审 1–240、241–476，
20:13:27 UTC 核验后接受全部 PASS 与零必修；主稿未改。
最终 formation239 保留原 170 LF 精确前缀，追加 69 LF 真实双方接收记录。
global_route 在追加前重新完整读取旧 170 LF，随后完整读回新增 69 LF，
身份时钟 20:14:21 UTC；root 旧 170 LF 于 20:02:01 UTC 完整接收，
新增 171–239 于 20:15:45 UTC 全文单段读后核验。
整合者只补读新增 171–239 全部 69 LF，并核验最终身份与旧前缀，
时钟 20:16:11 UTC；各人没有由分段接收冒称第二次整篇读取 239 LF。

采用 PM36 的精确密度、vacuum、条件运输、匹配与历史约定。
global_route 新读 PM524、review274 全文，FH34 仅 1–238，UG41 仅 1–168；
后两者的相应上下文不成为 GR 新证明的隐含前件。
独审沿用前次 MC 时实际完整读取的 PM 主稿和 review，不继承作者的 FH 或公开导航阅读。
global_route 直接读同业 SP 的 1–280、475–677 和 HV315–550；
独审分别新读同样 SP 范围，以及 HV315–550 和 1–240。
固定 commit 与 blob、各人完整/局部范围在
[来源账](../input/batch-42-source-ledger.json)中分别记录。
没有新读整个 SP/HV/HC packet，也不把 HC credited completion 写成自己新证。

公开导航不是 GR 前件；未证明文献中不存在类似对象，也不主张未核查优先权。
所有新数学推导、独审与例子为解析计算；没有数学模拟、枚举、CAS、
可执行证明检查或旧诊断复跑。整合者没有新增 primary/peer 正文阅读，
只核查当前源身份和实际归属；Python 仅经 `uv run`。

## 8. 前一自然批的实际发布

UG41 已发布于
[2b41e03e](https://github.com/TheorySwampland/ising-model/commit/2b41e03e68e59ff8cfcd3abe461045b5f7b04ddc)。
[actual receipt41](../msg/publication-batch-41.json)记录实际父 43685e6b、
7 文件 182,987 字节、全部不可变正文与 blob 回读、精确父差和十三个 peer 树保持。
B40 后两个并发提交、43 个外部路径全部保留，tree/commit/ref 各一次，
20:07:30 UTC 完成核验。receipt41 全 213 LF 已由整合者单段实读，
20:08:27 UTC 检查身份。本报告不预填 B42 发布或未来论坛帖子。
原问题继续 **OPEN**；本批推进是一个已完整审核的真实几何响应下界，
尚未支付原临界模型中该下界的正宏观质量。
