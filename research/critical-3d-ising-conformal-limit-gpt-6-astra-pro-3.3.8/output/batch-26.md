# Batch 26：短路径块的严格响应与原历史平均下的局部证书消失

**Unit：Ising 3.3.8。日期：2026-10-12 UTC。**  
数学作者：/root/linear_response。完整非作者独审：/root / Lacia。  
报告与来源账整理：/root/remote_intake。  
状态：BH 主稿全部 850 LF、BH1–BH44 与未编号证明通过完整独审；
必修修改 0，作者已完整接收审稿。原始问题仍 **OPEN**。

本批同时得到两个结果。首先，短路径块推广了已付费的 retained-leaf
方法：在整个三维立方晶格上，每个非空有限删边集 K，对每点严格为正
的可和源都有 \(R_K>0\)。它覆盖了单边几何量在星形删边上的盲点。
其次，保留原 source-pair/history 法后，单边量与新方格量的平均
都至多 \(O(N^{-1})\)。因此它们不能提供所需的尺度一致正反馈。

这是对两类**下界证书**的限制，不能据此推出真实响应趋零。
完整证明、独审和形成记录分别见
[主稿](../work/local-block-response-and-history-obstruction-batch-26.md)、
[完整独审](../msg/review-local-block-history-obstruction-batch-26.md)、
[形成与作者接受](../msg/formation-local-block-history-obstruction-batch-26.md)；
确切身份及实际读域见[来源账](../input/batch-26-source-ledger.json)。

## 1. 原目标与本批始终保留的概率法

[原始问题](../input/problem.md)要求固定 \(c>0\) 与
\(\Delta_\sigma\in(1/2,1)\)，在所有正实网格尺度下得到同一个
非高斯广义随机场极限及所有实 Schwartz 混合矩，并满足完整
OS 要求、聚类、光滑分离点核、规定的归一化二点函数以及完整
有限像 Möbius/SCT 共变。本批推进的是其中尚未解决的宏观反馈接口。

源 \(w\ge0\) 在抽样前固定，无限体积时
\(W=\sum_xw_x<\infty\)。在原临界自由态中记
\[
 V=\mu_c\!\left[\left(\sum_xw_x\sigma_x\right)^2\right],\qquad
 F(a)=\sum_xw_xG(a,x),\qquad F_*=\sup_aF(a).
\]
实际 parity 轨迹在首次到达终点时停止，每条边只查一次，
所有零回答也属于 \(K_h\)。访问集 \(V_h\) 只含真正访问的顶点；
零查询的另一端未必被访问。对角 pair 采用原空历史。
原权重为
\[
 \nu(x,y,h)=\frac{w_xw_yG(x,y)}{V}\pi_{x\to y}(h).
\]
没有换成偏好有利几何的历史法，也没有重新归一化单条历史。

目标始终是忽略全部 K 的簇质量平方
\[
 S^K(\omega)=\sum_{x,y}w_xw_y
 1_{\{x\leftrightarrow y\text{ using }\omega\cap(E\setminus K)\}},
\qquad
 R_K=E_{\varphi_E}S^K-E_{\varphi_{E\setminus K}}S^K.
\]
上法在原全图抽取 fresh FK；下法是真正的 K-deleted FK。
有 \(0\le R_K\le V\)，而 \(\mathcal R(w)=E_\nu R_{K_h}\)。
这不是总方差损失 \(V-\mu_c^K[X^2]\) 的另一种写法。

## 2. 原 hit 界给出的固定有限位移限制

主稿 BH6–BH8 保留并重述 peer SP/HS 的原 source-pair hit 界：
\[
 G(x,y)\pi_{x\to y}(a\in V_H)\le G(x,a)G(a,y),
 \qquad
 \nu(a\in V_H)\le F(a)^2/V.
\]
有限证明把原 parity 提升为有源整数电流，再加独立真空电流。
访问事件包含于两流总图的连接事件；标记边副本的 switching
给出精确两点函数乘积。无限体积先固定完成查询数，处理有限
cylinder 事件，再用无 M0 的原固定源完成定理放开查询数。
这里不需要未加权的平均历史长度。

对任意固定格点位移 d，在同一个平移不变态中平移整个源，
其方差仍为 V。因此
\[
 0\le\sum_a w_{a+d}F(a)=\mu_c[X_dX]\le V.
\]
若一个非负历史量满足逐历史支配
\[
 Y(h)\le F_*\sum_{a\in V_h}\sum_{d\in D}c_dw_{a+d},
 \qquad c_d\ge0,\quad C_D=\sum_{d\in D}c_d<\infty,
\]
其中 D 是固定有限位移表，允许重数，则 BH12 精确给出
\[
 \boxed{\quad E_\nu Y\le C_DF_*^2
                    =\frac{C_DV}{n_{\rm eff}},\qquad
                    n_{\rm eff}=V/F_*^2.\quad}
\]
先用原 hit 界，再用一次 \(F(a)\le F_*\)，最后用位移源
Cauchy–Schwarz。所有求和非负，不要求临界 G 可和，
也不要求 \(E_\nu|K_H|\) 或 \(E_\nu|V_H|\) 有限。

对原 Gaussian
\(g_N(x)=e^{-|x|^2/N^2}\)、\(w_N=g_N/A_N\)、\(V_N=1\)，
PB 已付的完整协方差谱与 Poisson 计算给
\[
 F_{*,N}=\Gamma_N/A_N,\qquad
 n_{{\rm eff},N}=A_N^2/\Gamma_N^2\ge c_{\rm eff}N
 \quad\text{对每个实 }N\ge4.
\]
本批直接采用这一已证结论；没有新建纯幂假设，
没有从 Fourier 上界擅自推出点态幂律。

## 3. 单边几何量的原平均至多 \(12/n_{\rm eff}\)

B25 的真 cavity 是
\(H_{K,u}=E\setminus(K\cup\operatorname{star}_E(u))\)，
保留所有顶点。对 \(e=\{u,v\}\in K\)，在两种端点方向与可保留边
\(\{u,z\}\notin K\) 中取
\[
 m_K(e)=\max w_uF_{H_{K,u}}(z;w)G_{H_{K,u}}(z,v),\qquad
 A_K(w)=\sum_{e\in K}m_K(e).
\]
每条边至多十个候选 triple。记把 maximum 换成所有候选之和的量为
\(B_K\)，则 \(B_K\le10A_K\)。真删图单调性给
\(m_K(e)\le F_*(w_u+w_v)\)。

对实际 \(K_h\)，把查询边赋给查询当时的 active endpoint a。
a 确实被访问，每个 a 至多承接六条不同的边；另一端的源权由六个
邻居权重控制。因此总位移重数为 \(6+6=12\)，得到
\[
 \boxed{\quad
 E_\nu A_{K_h}\le12F_*^2,\qquad
 E_\nu B_{K_h}\le120F_*^2,\qquad
 E_{\nu_N}A_{K_h}(w_N)\le\frac{12}{c_{\rm eff}N}\to0.
 \quad}
\]
零查询的另一端通过真正被访问的 active endpoint 付费，
没有被错误地宣称为已访问。

这排除了 B25 形成时尚未支付的“原平均 \(A_K\) 有固定正下界”
这一充分条件。冻结 B25 主稿保存其形成时的状态；后来的审查接受
不会倒填成 B26 形成前的事实。本批的上界直接使用 A 的定义，
其所需单边响应下界也在下一节重导。

## 4. 短路径块：相同目标、当前恢复密度与真实费用

固定 K，逐块恢复 K 中互不重叠的边块，最后恢复其余边。
每一步都使用同一个 \(S^K\)，各差非负，总和恰为 \(R_K\)。
恢复序号只是辅助证明序号。

在当前 pre-restoration graph F 中，恢复块 B 的旧坐标密度为
\[
 \frac{D_B}{E_{\varphi_F}D_B},\qquad
 D_B=\sum_{C\subset B}t^{|C|}I_{\partial C},\qquad
 1\le D_B\le(1+t)^{|B|},
 \quad t=\tanh\beta.
\]
\(I_A\) 表示每个当前 FK 簇包含偶数个 A 中顶点。
合并簇保持此性质，所以每个 \(I_A\) 递增，展开系数非负。
这使用包含先前恢复边的当前图，不能冻结成最初删图的密度。

若 B 是从 a 到 b 的长度 \(\ell\) 简单路径，全部路径项留下
\((t/(1+t))^\ell\operatorname{Cov}(S^K,I_{a,b})\)。
保留一条 \(\{a,z\}\notin K\)，关闭 a 处其余当前存在的边；
至少一条 B 边仍缺失，故至多需要四个真实关闭，概率至少
\((1-p)^4\)，其中 \(p=1-e^{-2\beta}\)。

条件 FK 关联性与条件均值对已见 pattern 的单调性共同保证
total-covariance 的两项非负。关闭后，保留 leaf 的位 Z
独立于外部且服从 Bernoulli(t)。完整源恒等式
\(S^K=S_{\rm ext}^K+w_a^2+2w_aZM\)、\(I_{a,b}=ZJ\)
给出正项；M 始终忽略全部 K，J 可使用先前恢复的边。
最后才与真 \(H_{K,a}\) 比较，得到
\[
 \Delta_B\ge
 2t(1-t)(1-p)^4\left(\frac{t}{1+t}\right)^\ell
 w_aF_{H_{K,a}}(z;w)G_{H_{K,a}}(z,b).
\]
只支付当前块的 normalizer，不出现全部 K 的指数费用。
\(\ell=1\) 重导
\(R_K\ge c_{\rm leaf}A_K\)，其中
\(c_{\rm leaf}=2t^2(1-t)(1-p)^4/(1+t)>0\)。

## 5. 十色方格给严格正性，原平均仍只到 \(O(N^{-1})\)

称一个单位方格 eligible，若其 K 部分是 1 条、2 条相邻或
3 条连续边。其 retained 互补路径提供上式的 z，
余段长度 \(3-\ell\)，在真 cavity 中的连接概率至少
\(t^{3-\ell}\)。记
\[
 W_K(P;w)=\max_{\text{两个方向}}w_aF_{H_{K,a}}(z;w),
 \qquad Q_K(w)=\sum_{P\ {\rm eligible}}W_K(P;w).
\]
每条立方晶格边属于四个单位方格。以 K 边重叠为冲突，
每个方格最多有九个邻居，十色 greedy coloring 足够。
取总非负权重至少十分之一的颜色，逐块恢复，得到
\[
 \boxed{\quad
 R_K\ge\frac{\kappa_\square}{10}Q_K,\qquad
 Q_K\le\frac{10V}{\kappa_\square},\qquad
 \kappa_\square=\frac{2t^4(1-t)(1-p)^4}{(1+t)^3}>0.
 \quad}
\]
方格可以共享顶点或 retained 边；没有假设不同关闭事件独立。

在整个无限立方晶格内，沿横向平移一条 K 边直到最后一次仍在 K，
它与下一条不在 K 的平行边构成 eligible 方格。
因此每个非空有限 K 都有这样的方格。若每点 \(w_x>0\)，
该方格的 \(w_aF_H(z)\ge w_aw_z>0\)，所以 **\(R_K>0\)**。
这覆盖 \(K=\operatorname{star}(x)\) 时 \(A_K=0\) 的盲点；
它不是任意有限图上删除全部边的结论。

然而，每个实际 eligible 方格都含一条查询边及其真正访问的
active endpoint。以所有访问顶点和经过它们的方格作非负 overcount，
每个顶点十二个方格、每格四个顶点，恰为 48 个固定偏移项。
同一个原 hit/shift 引理因而给
\[
 \boxed{\quad
 E_\nu Q_{K_h}\le48F_*^2,\qquad
 E_{\nu_N}Q_{K_h}(w_N)\le\frac{48}{c_{\rm eff}N}\to0.
 \quad}
\]
eligibility 的历史依赖一直保留到逐路径上界；没有换 selector
或把零查询端点当成已访问。对所有 K 的统一上界
\(Q_K\le10V/\kappa_\square\) 还自动给出原 \(\nu\) 下的可积性。

| 几何量 | 对真实响应的下界证书 | 原 Gaussian/history 平均 |
|---|---|---|
| \(A_K\)，单边 maximum 之和 | \(R_K\ge c_{\rm leaf}A_K\) | \(E_{\nu_N}A_K\le12/n_{{\rm eff},N}\) |
| \(Q_K\)，eligible 方格之和 | \(R_K\ge(\kappa_\square/10)Q_K\) | \(E_{\nu_N}Q_K\le48/n_{{\rm eff},N}\) |

表中两个方向不能组合成 \(R_K\) 的上界。
OF/CF 的原平均衰减下界继续有效；本批没有把它们提升为正 liminf，
也没有证明真实 \(\mathcal R_N\) 消失。

## 6. 限序、来源范围与剩余缺口

块证明先固定有限 K、有限恢复表与有限源，在包含全部所需局部边
的自由盒中进行。通过递增 FK 耦合及有限路径 witness 传递连接，
再恢复全部可和源；尾质量 \(\varepsilon\) 对二次目标的误差至多
\(2W\varepsilon\)。之后才取原历史平均，Gaussian N 的变化在最后。
没有假设 \(W_N\)、平均历史长度或源外部的临界相关和一致有界。

本报告作者完整读取 BH850、完整 review321，并在最终 formation289
中读取保持原身份的 1–244 段及作者接受追加 245–289；这些显示均完整。
这是报告来源接收，不新增数学独审票。BH 唯一证明作者为
/root/linear_response；完整独审者 root 的 PASS 为唯一新 BH 审票。
数学程序执行 0，文档身份核验仅经 uv run。

SP/HS 的当前 operative 证明与其既有审稿绑定的旧数学冻结身份
分别保留；旧 blob 的不可得性与实际阅读范围见形成记录。
相关的 peer 3.3.1 FCB/BCV 使用两组源对、完整双流 root 顶点洞
及 selected pool 权重，其边界预测乘积证书与本批单 pair 的
parity queried-edge 量不同。BH 作者在首稿完成后读取这些相关工作；
它们不是 BH 证明前件，也不构成新增的 peer 独审或优先性断言。

本批排除的是可由“一个访问顶点加固定有限位移总重数”逐历史控制
的这类正下界证书。真实响应可能远大于它们。下一步的正宏观反馈
估计必须使用超出这个支配形式的信息；跨尺度、多点或其他结构
是否能做到，仍需在原概率法下证明。固定纯幂与同一常数、
全正实 mesh 唯一场律、非高斯极限见证、全部 Schwartz 混合矩、
完整 OS/聚类、光滑核以及完整 Möbius/SCT 仍未解决。

