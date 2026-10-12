# Ising 3.3.8 — Batch 30：完整外部熵由真实删边接口刻画

日期：2026-10-12 UTC。唯一新证明作者：/root/remote_intake。
完整非作者独审及报告整理：/root/b18_report；独审 PASS，必修修改 0。
作者已全文读取独审并接受全部结论；报告整理不增加第二张数学独审票。

## 1. 本批完成了什么

对整个原临界 \(\mathbb Z^3\) 模型中的任意有限删除边集 \(K\)，定义接口
\[
 \mathcal B(K)=\{v:0<\deg_K(v)<6\},\qquad b(K)=|\mathcal B(K)|.
\]
这些点同时 incident 于删除边和保留边。
令 \(\psi_K\) 为 fresh 原 FK 法的外部边际，
\(\phi_K\) 为 fresh 真正全 \(K\)-deleted 自由 FK 法，均保留全部顶点。
本批证明完整外部相对熵满足
\[
 \boxed{\quad c_-b(K)\le
 d_\infty(K):=D(\psi_K\Vert\phi_K)
 \le\min\{|K|\log(1+t),c_+b(K)\}<\infty.\quad}
\]
常数只依赖原固定临界耦合：
\[
 \begin{split}
 t&=\tanh\beta_c,\quad p=\frac{2t}{1+t},\\
 \delta&=\frac{t^4(1-t)}{1+t}(1-p)^{16},\quad
 \kappa=2\delta^2,\quad c_-=\kappa/180,\\
 q_\beta&=(1+e^{12\beta_c})^{-1},\quad
 c_+=\log(1/q_\beta).
 \end{split}
\]
空 \(K\) 时所有熵与接口大小为零。（IE1–IE2。）

因此在原 Gaussian 源历史法下，允许无穷值的完整联合熵满足
\[
 c_-E_{\nu_N}b(K_h)\le\mathcal D_N^\infty
 \le c_+E_{\nu_N}b(K_h),\qquad
 \mathcal D_N^\infty<\infty
 \Longleftrightarrow E_{\nu_N}b(K_h)<\infty .
\]
这给出实际接口均值的精确有限性判据，没有证明该均值有限。
有限前缀则由截断均值 \(T_N(m)=E_{\nu_N}\min\{m,b(K_h)\}\) 刻画：
\[
 c_-T_N(m)\le\overline H^{\rm interface}_{N,m}
 \le\sup_{\mathcal O}\overline H^{\mathcal O}_{N,m}
 \le c_+T_N(m).
\]
下界由同一个 \(h\)-预定、\(N,m\) 无关的公平规则实现；
上界适用于全部共同 predictable 外部规则，无须公平。
同一规则同时用于每个实 \(N\ge4\) 和整数 \(m\ge0\)。
它没有把每个规则的前缀熵都夹在两个正界之间。（IE3–IE4。）

完整 [IE 主稿](../work/interface-completed-entropy-batch-30.md) 共 755 LF，
包括 IE1–IE35 及全部未编号限序、量词和例子。
[完整独审](../msg/review-interface-completed-entropy-batch-30.md) 共 485 LF，
结论覆盖全稿，未要求修改主稿。
最终 [形成记录](../msg/formation-interface-completed-entropy-batch-30.md) 共 244 LF，
保留原 196 LF 交审前缀，仅新增 48 LF 的真实完整收审与接受。
字节身份、各人读域及上一批发布回执见
[来源账本](../input/batch-30-source-ledger.json)。
原始非 Gaussian 共形标度极限问题仍 **OPEN**。

## 2. 原历史、源和 fresh 外部实验

完整 Gaussian 与实际归一化保持为
\[
 g_N(x)=e^{-|x|_2^2/N^2},\qquad
 A_N^2=\sum_{x,y}g_N(x)g_N(y)G_c(y-x),\qquad w_N=g_N/A_N .
\]
固定实 \(N\ge4\) 时这些和有限且 \(A_N>0\)，没有替换成纯幂。
原 deterministic-order source-parity trail 的终止概率是 \(\pi_{x,y}(h)\)，
保留完整零查询与所有真实分支，并采用对角源对的空历史。
既有 HC 完成输入保证其可数终止分割和 \(K_h\) 几乎处处有限。
原先验始终是
\[
 \nu_N(x,y,h)=\frac{g_N(x)g_N(y)G_c(y-x)}{A_N^2}\pi_{x,y}(h).
\]
没有重抽删边历史、修改 neighbor order 或筛选有利历史。（IE6–IE7。）

给定原 \(h\) 与独立 seed \(\theta\sim\rho\)，
同一规则在 \(\psi_{K_h}\)、\(\phi_{K_h}\) 上读前 \(m\) 个外部 fresh 位及标签。
前缀相对熵取上法到下法方向，随后按恰好 \(\nu_N\otimes\rho\) 平均。
历史已有的 parity 位属于共同先验；fresh \(K\) 位不在比较空间内。
完整保留 \(h,\theta\) 和标签是后续完成熵同值的 sigma-field 条件。
历史长度或接口均值没有在定义时假定可积。

## 3. 上界：积分完全删空的内部，只留下接口自旋通道

令
\[
 \mathcal A=\{v:\deg_K(v)>0\},\quad
 \mathcal I=\{v:\deg_K(v)=6\},\quad
 \mathcal A=\mathcal I\sqcup\mathcal B.
\]
每个 \(\mathcal I\) 顶点在下法中完全孤立，其自旋是独立公平号。
先取包含全部相关 incident edges 的自由盒，对内部号精确积分：
\[
 W_K(\eta)=2^{-|\mathcal I|}
 \sum_{\tau\in\{-1,1\}^{\mathcal I}}
 \exp\!\left(\beta_c\sum_{\{u,v\}\in K}s_us_v\right),
 \quad s_{\mathcal I}=\tau,\quad s_{\mathcal B}=\eta .
\]
所有 \(K\) 端点都在 \(\mathcal I\cup\mathcal B\)，
所以这个正有限函数只依赖接口赋值，含接口内部的全部 \(K\) 边。
空内部仍有一项；空 \(K\) 给 \(W_K=1\)。（IE8–IE9。）

在 \(O=\Lambda\setminus\mathcal I\) 上保留其余自旋和全部外部 FK 位，
有限盒上下联合密度恰为
\[
 \frac{dP_\Lambda}{dQ_\Lambda}
 =\frac{W_K(\sigma_{\mathcal B})}{E_{Q_\Lambda}W_K}.
\]
给定自旋的外部 Edwards–Sokal kernel 相同；
密度又只依赖接口，因此给定完整 \(\sigma_{\mathcal B}=\eta\) 后，
其余外部自旋与全部外部 FK 位有同一条件法。
特别地，两种外部 FK 法通过同一个 channel \(\mathscr K_K\) 表示为
\(P_{\mathcal B}\mathscr K_K\) 与 \(Q_{\mathcal B}\mathscr K_K\)。
两种接口先验仍不同，前缀后验也没有被宣称相同。（IE10–IE11。）

下法单点在给定其余自旋后，局部场绝对值至多 \(6\beta_c\)。
任意指定符号概率至少 \(q_\beta\)，部分条件化后仍然成立。
依次指定 \(b\) 个接口符号，得到每个实际原子
\(Q_{\mathcal B}(\eta)\ge q_\beta^b\)，不需要接口号独立。
共同 channel 的熵收缩于是给
\[
 D(P_\Lambda^F\Vert Q_\Lambda^F)
 \le D(P_{\mathcal B}\Vert Q_{\mathcal B})
 \le-\sum_\eta P_{\mathcal B}(\eta)\log Q_{\mathcal B}(\eta)
 \le c_+b .
\]
指数小的原子概率在固定 \(K\) 的对数内支付，没有隐藏随机指数的平均。（IE12–IE13。）

固定 \(K\) 的 \(W_K\) 有界、正、依赖有限自旋，
所以自由盒极限保留有限自旋及外部 FK cylinder 上的联合恒等式；
这些 cylinder 确定整个可数外部法。
写
\[
 \ell_K(\eta)=P_{\mathcal B}(\eta)/Q_{\mathcal B}(\eta),\qquad
 r_K=E_{\rm lower\,ES}[\ell_K(\sigma_{\mathcal B})\mid\omega_F],
\]
便有 \(d\psi_K/d\phi_K=r_K\)，以及
\[
 0<\min_\eta\ell_K(\eta)\le r_K
 \le\max_\eta\ell_K(\eta)\le q_\beta^{-b}.
\]
这是完整外部 sigma-field 上的 density 与 channel 界。
结合 [LE22–LE24](../work/fair-low-prefix-entropy-batch-27.md) 已证
\(d_\infty(K)\le |K|\log(1+t)\)，得到首节上界的最小值。（IE14–IE16。）

## 4. 下界：混合 plaquette 与受保护的公平查询

设一个单位 plaquette 同时含 \(g\in K\)、\(f\notin K\)。
目标 \(f\) 可以是其余三条边中的任一条，包括与 \(g\) 相邻的边。
只要求此前 fresh 前缀没有查询 incident 于该 plaquette 四角的边。
在相同前缀下，用仅删 \(g\) 的辅助法 \(Q^g\) 比较，
其开概率满足 \(r_f\le r_f^g\le s_f\)。
设 \(I\) 为删 \(g\) 后的端点连接，精确恢复密度给
\[
 s_f-r_f^g=
 \frac{t\,\operatorname{Cov}_{Q^g}(\omega_f,I)}
      {1+tE_{Q^g}I}.
\]
所有其他实际 \(K\) 边只在这个比较法中恢复，没有改真实下法。（IE17–IE18。）

暴露除三条内部路径边外的所有边。
条件内 FK 关联性支付第一项协方差；
外部开边合并边界分块，两个条件均值随之递增，
边际关联性支付全协方差分解的第二项。
四角的十六条 outgoing 边都未在前缀中，顺次全闭概率至少 \((1-p)^{16}\)。
全闭时三条内部路径边独立 \({\rm Bernoulli}(t)\)，
\(I\) 为其乘积，故对任一目标位的条件协方差均为 \(t^3(1-t)\)。
于是每个兼容前缀都有
\[
 s_f-r_f\ge\delta,\qquad
 \operatorname{kl}(s_f\Vert r_f)\ge2(s_f-r_f)^2\ge\kappa .
\]
关闭事件的概率已乘入原协方差，真实实验未被条件在该事件。（IE19–IE21。）

每个接口顶点有 incident \(K\) 与 \(F\) 边。
若二者共线，再选一条垂直边即可组成混合垂直对，
所以每个接口点是某个混合 plaquette 的角。
混合 plaquette 数 \(M\) 满足 \(b\le4M\le16|K|\)。
每个格点属于十二个单位 plaquette，共享顶点的冲突图度数至多
\(4(12-1)=44\)。固定次序 greedy 得到顶点互不相交的
\[
 P_1,\ldots,P_L,\qquad L\ge M/45\ge b/180 .
\]
该整数计数覆盖所有有限 \(K\) 和空集。（IE22–IE23。）

规则只依赖已知 \(K_h\)：在每个所选 plaquette 取固定次序的 retained 边，
先读这 \(L\) 条，再枚举补齐全部外部边。
它不依赖 \(N,m\) 或 fresh 答案，在每个配置上公平。
此前所读边的两个端点均在别的所选 plaquette 上，
恰好保证当前四角的前缀保护；无需全部 outgoing stars 两两不交。
前 \(L\) 步的每个 KL 增量至少 \(\kappa\)，后续非负，故
\[
 H_{h,\theta,m}^{\rm interface}
 \ge\kappa\min(m,L)\ge c_-\min(m,b(K_h)).
\]
一般共同规则另由 \(t\le r_j\le s_j\le p\) 得单步 KL 至多 \(\log2\)，
再对完整外部法用数据处理，得到
\[
 0\le H_{h,\theta,m}^{\mathcal O}
 \le\min\{m\log2,\ |K_h|\log(1+t),\ c_+b(K_h)\}.
\]
固定 \(K,m,\theta\) 后只涉及有限决策树的有限标签；
正有限能量的 cylinder 概率使这些界传到真实无限前缀。（IE24–IE25。）

## 5. 完成熵、真实原平均与截断尾

固定历史和 seed 后，前缀 likelihood ratio 是
\[
 r_{K,m}=E_{\phi_K}[r_K\mid\mathscr F_m],\qquad
 H_{h,\theta,m}=E_{\phi_K}[r_{K,m}\log r_{K,m}].
\]
条件 Jensen 给熵单调。
若完整 labelled transcript 和 seed 生成所有外部坐标，
递增前缀 sigma-field 的有界函数逼近 \(r_K\) 给 \(L^1\) 收敛；
\(u\log u\) 在固定 \(K\) 的紧正 density 区间上 Lipschitz，故
\[
 H_{h,\theta,m}\uparrow d_\infty(K_h).
\]
共同 predictable 公平规则保留全部标签和 seed 时满足生成条件。
将 interface 规则的下界取完成极限，补齐 \(d_\infty(K)\ge c_-b(K)\)。
上述 density 常数只在固定历史使用，没有平均。（IE26–IE27。）

联合空间保留 \(h,\theta\)，上、下法恰为
\(\nu_N\rho\psi_{K_h}\)、\(\nu_N\rho\phi_{K_h}\)，共同密度为 \(r_{K_h}\)。
由于 \(r\log r\ge-1/e\)，负部可积，允许正部无穷的条件积分给
\[
 \mathcal D_N^\infty=E_{\nu_N}d_\infty(K_h)\in[0,\infty].
\]
非负前缀熵再用原 \(\nu_N\otimes\rho\) 下单调收敛，
得到所有完整记录公平 observer 的完成熵同值。
先固定 \(N\) 才令 \(m\to\infty\)，没有交换增长尺度。（IE28–IE30。）

对有限 \(m\)，统一的 \(m\log2\) cap 允许原平均。
因为 \(c_+\ge\log2\)，逐历史三项最小值至多 \(c_+\min(m,b)\)，
即得首节的两侧 \(T_N(m)\) 比较。
整数接口大小的精确尾公式是
\[
 T_N(m)=\sum_{r=1}^{m}\nu_N(b(K_h)\ge r),\qquad
 E_{\nu_N}b(K_h)=\sum_{r=1}^{\infty}\nu_N(b(K_h)\ge r).
\]
第二个和可以发散。实际前缀和完整熵分别对应这两个明确费用。（IE31–IE32。）

## 6. 一致紧性量词与可同时成立的结论

对任何同类有限历史先验族，所有共同规则的前缀熵都一致为 \(o(m)\)，
当且仅当该族接口大小分布一致紧：
\[
 \lim_{m\to\infty}\sup_N\sup_{\mathcal O}
       \overline H_{N,m}^{\mathcal O}/m=0
 \quad\Longleftrightarrow\quad
 \lim_{R\to\infty}\sup_N\nu_N(b(K_h)>R)=0.
\]
证明来自两侧截断均值界，以及
\[
 1_{\{b\ge m\}}\le\min(1,b/m),\qquad
 T_N(m)/m\le R/m+\nu_N(b>R).
\]
这个条件是分布的一致紧性，没有升级成一致可积性或一致有限均值。

| 范围 | 已证明及未付的条件 |
|---|---|
| 固定有限 \(K\) | 完整外部熵有限，且与 \(b(K)\) 双向可比。 |
| 固定 \(N\)，完成后原平均 | 熵有限当且仅当 \(E_{\nu_N}b(K_h)\) 有限；两者的实际有限性尚未证明。 |
| 固定 \(N\)，任意规则的长前缀 | \(b<\infty\) 几乎处处给 \(T_N(m)/m\to0\)，不需要有限均值。 |
| 增长 \(N\) 的整个 Gaussian 族 | NG 已证 rule-uniform 的 \(o(m)\) 失败；由本批等价式，接口大小分布不一致紧。 |
| 预先选择的 LE 低熵公平规则 | 仍可对全部 \(N\) 有 \(O(1+\log m)\) 等低熵上界，与存在高熵规则和共同完成值一致。 |

原 Gaussian 族的非一致性采用
[NG1–NG3](../work/native-gaussian-prefix-entropy-batch-24.md)
已经审定的结果：可取 \(m(N)\to\infty\)、\(m(N)=o(N^{2/3})\)，
同一个 NG 规则的熵/查询数有正下界。
这个推论没有计算任何固定 \(N\) 的接口尾率或尾和，
更没有将增长 \(N\) 的现象当成固定 \(N\) 的无穷均值证明。

## 7. 等周边界、确定性例子与原题缺口

本稿以两次 Cauchy–Schwarz 证明有限点集的投影不等式
\(|A|^2\le P_1P_2P_3\)，继而由各坐标线首末点计数得
\(|\partial_EA|\ge6|A|^{2/3}\)。
取 \(A=\mathcal A(K)\)，其内部边界点必在接口，且 \(2|K|\le6|A|\)，所以
\[
 b(K)\ge(|K|/3)^{2/3},\qquad
 d_\infty(K)\ge\frac{c_-}{3^{2/3}}|K|^{2/3}.
\]
有限完成原平均熵因此要求 \(E_{\nu_N}|K_h|^{2/3}<\infty\)；
这个分数体积矩并未被证明足以反推接口均值有限。（IE5、IE33–IE34。）

若 \(K_R\) 为边长 \(n=2R+1\) 的格子盒内全部边，
\[
 |K_R|=3(n-1)n^2,\qquad
 b(K_R)=n^3-(n-2)^3=6n^2-12n+8.
\]
完整外部熵于是为面积阶，\(d_\infty(K_R)/|K_R|\to0\)。
这是整个格子中的确定性有限删边例子，
没有声称该盒是原历史的可实现原子或给它任何原先验质量。（IE35。）

本报告整理者已完整独审 IE755，并全文回读最终独审485；
随后完整读取作者最终形成244，核对原196前缀精确保持。
Root 已全文接收主稿及独审，不增加独审票；实际形成读域另记在来源账本。
新直接来源阅读为 NG1–450、LE250–525，此前已全读其完整主稿和独审。
旧 EP、HC、peer 与原论文读域继续按来源账本分别记录，
没有新抓取外部原论文或新增 source 独审票。
本批作者、独审者、报告整理者的数学程序与旧诊断重跑均为 0；
Python 只经 uv run 做文档身份与链接等核验。

剩余核心费用是原 Gaussian 历史的真实接口尾和。
即使它被控制，熵或开概率差仍没有支付响应中的下法 future 差
\(U_{j,1}-U_{j,0}\)，也没有给出捕获正份额源响应的查询时间。
本批没有证明正宏观响应、固定 \(c>0\) 与 \(\Delta_\sigma\in(1/2,1)\)
的纯幂全实网格归一化、唯一非 Gaussian 完整分布场、
所有实 Schwartz 混合矩、OS/聚类、光滑分离核、
归一二点函数或完整有限像 Möbius/SCT 协变性。原题仍 **OPEN**。
