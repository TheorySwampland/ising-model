# Ising 3.3.8 — batch 38：原奇偶标签的两侧匹配预算与概率窗口

日期：2026-10-12 UTC。原始问题状态：**OPEN**。

本批证明：完整奇簇最小匹配代价的 fresh FK 条件均值，
在奇偶端点数过少、过多的两端都有可付上界。
对原高斯源，这两界给每个实际历史及每个标签一个统一常数上界，
从而把“匹配证书的原平均为正”转成原概率下的有限正窗口必要条件。
本批没有证明该正平均假设，也没有由证书上界推出真正响应的上界。

完整证明见 [PW 主稿](../work/parity-window-matching-budget-batch-38.md)。
其 PW1–PW22 及全部未编号论证已获
[完整非作者独审](../msg/review-parity-window-matching-budget-batch-38.md)
**PASS，必修 0**；作者已实际完整读审并接受，见
[形成及接受记录 §6](../msg/formation-parity-window-matching-budget-batch-38.md)。
精确字节身份、来源和每人的真实读域另列
[本批来源账](../input/batch-38-source-ledger.json)。

## 1. 原法与整个匹配对象

先在有限无自环、自由边界 \(q=2\) FK 图 \(H\) 上工作。
平行边副本分别计数；图有一个正常的 \(\chi\)-着色，
每点 incident coupling 之和至多 \(b<\infty\)。设

\[
p_e=1-e^{-2J_e},\qquad c=e^{-2b},\qquad C_0=\chi e^{2b}.
\]

删边、删点继承这两个常数；把原前缀收缩成 wired quotient 不在此范围。
原 \(\mathbb Z^3\) 临界最近邻模型的删图可取
\(\chi=2,b=6\beta_c,C_0=2e^{12\beta_c}\)。

给定非负可和探针 \(f,g\)，记

\[
W_f=\sum_xf_x,\qquad F_H^f(a)=\sum_xf_xG_H(a,x),
\qquad F_{*,H}^f=\sup_aF_H^f(a).
\]

对有限偶数集 \(A\)，令 \(k=|A|\)。一个 FK 配置中所有 \(A\)-奇簇
记为 \(C_1,\ldots,C_r\)，其总数 \(r\) 为偶数；
质量 \(f_i=\sum_{x\in C_i}f_x,g_i=\sum_{x\in C_i}g_x\)。
所有零质量奇簇也必须保留。定义整个奇簇列表的最小完美匹配代价

\[
m_A(f,g)=\min_{\mathcal P}\sum_{\{i,j\}\in\mathcal P}
 (f_i g_j+f_j g_i),\qquad
e_A^H(f,g)=\mathbb E_{\phi_H}m_A(f,g).
\]

若 \(r=0\)，代价为零。总有 \(0\le m_A\le W_fW_g\)。
不同探针的混合代价不使用标量的反序配对公式，
也不把预定 marked vertices 的配对当成实际奇簇配对。
本批统一常数控制的是 \(e_A^H\)，即给定历史及标签后的 fresh 均值；
它没有逐配置控制 \(m_A\) 为同一个常数。

## 2. 同一 fresh 均值的线性界与倒数界

[PMB 的完整证明](../work/linear-parity-matching-budget-candidate.md)
及其 [已有完整独审](../msg/review-linear-parity-matching-budget-candidate.md)
已给 \(k\ge2\) 时

\[
e_A^H(f,g)\le C_0 k F_{*,H}^fF_{*,H}^g. \tag{1}
\]

PW 加入整个代价的倒数计数界。其概率输入仍是 PMB 的实际 FK 引理：
对任意 \(m\) 个 marks 组成的集 \(T\)，若 \(r_T\) 为奇簇数，则

\[
\mathbb E_{\phi_H}\frac1{1+r_T}\le\frac{C_0}{m+1}. \tag{2}
\]

理由是选一个颜色中至少 \(m/\chi\) 个顶点。
这些顶点的星形边集互不相交；给定星形外的实际信息，
每个星全部闭合的条件概率至少为 \(c\)。
先前星的闭合指标是下一星之外的信息，故逐次条件期望可用；
不需要这些指标独立。每个闭星给一个奇单点簇。
对闭星数 \(X\) 积分其生成函数，
\(\mathbb E s^X\le(1-c+cs)^n\)，就得到 (2)。
这里没有强制所有星同时闭合并漏掉其概率费用。

当 \(r\ge2\)，均匀随机的完美匹配把指定 \(i\) 与 \(j\) 配对的
概率为 \(1/(r-1)\)。因此在同一配置上

\[
m_A\le\frac{\sum_{i\ne j}f_i g_j}{r-1}
\le\frac{W_fW_g}{r-1}\le\frac{3W_fW_g}{r+1}.
\]

最后一界在 \(r=2\) 也成立；\(r=0\) 用零代价另行处理。
对这个点态界使用 (2)，并结合原有 \(W_fW_g\) 界，得到

\[
e_A^H(f,g)\le
\min\left\{1,\frac{3C_0}{k+1}\right\}W_fW_g. \tag{3}
\]

故 \(k\ge2\) 时，同一原 fresh 均值同时满足

\[
e_A^H(f,g)\le\min\left\{
C_0kF_{*,H}^fF_{*,H}^g,
\frac{3C_0W_fW_g}{k+1},W_fW_g\right\}. \tag{4}
\]

源总质量先确定；用 \(W_fW_g\) 控制随机分子并不假定它与 \(r\) 独立。
这些估计对原删图成立，不套用任意 wired 前缀的局部耦合常数。

## 3. 原真空标签、原历史与真正响应的方向

给定有限 \(K\)，令 \(H=E\setminus K,t=\tanh\beta_c\)，
\(g_A=\mathbb P_{\phi_H}(\text{每簇与 }A\text{ 相交为偶数})\)。
[PM 的原密度与匹配接口](../work/parity-cluster-matching-response-batch-36.md)
保留完整的 \(B\subset K\) 标签律

\[
Z_K=\sum_{B\subset K}t^{|B|}g_{\partial B}\ge1,
\qquad q_K(B)=\frac{t^{|B|}g_{\partial B}}{Z_K}.
\]

这是原独立真空高温图在 \(K\) 上的实际 marginal。
它不是由观察者优化的标签分布；\(g_{\partial B}=0\) 的标签权重为零。
上律 \(\psi_K\) 是原全图 FK 限制到 \(H\) 的律，下律是 fresh \(\phi_H\)。
给定历史与额外真空标签后，用于 \(e_A^H\) 的下律样本是独立新抽取的。
双方比较相同的全 \(H\) 混合簇源目标，得到

\[
\mathcal M_K(f,g):=\sum_{B\subset K}q_K(B)e_{\partial B}^H(f,g)
\le R_K(f,g)\le L_K(f,g)\le V_E(f,g). \tag{5}
\]

这里 \(R_K\) 是这个相同目标的 upper-minus-lower 响应，
\(L_K=V_E(f,g)-V_H(f,g)\)。不替换成另一个 restoration 图的目标。
混合非负源下，簇合并产生的交叉项均非负，完整奇簇匹配被其支付。
本批给 (5) 左端的上界；左端消失不推出 \(R_K\) 或 \(L_K\) 消失。

对非零非负可和源 \(w\)，原有序源对及完整历史律仍是

\[
\nu_w(x,y,h)=\frac{w_xw_yG_E(x,y)}{V_E(w)}\pi_{x\to y}(h).
\]

保留全部零查询、原邻居次序及对角空历史；原 proper completion
保证 \(K_h\) 几乎处处有限。令 \(h\) 简写包含源对的完整信息，
在额外标签抽取之前选择 \(0\le f_h,g_h\le w\)，并置

\[
\mathbf Q_w(dh,dB)=\nu_w(dh)q_{K_h}(B),\qquad
\overline{\mathcal M}_w=\mathbb E_{\mathbf Q_w}
e_{\partial B}^{E\setminus K_h}(f_h,g_h).
\]

于是 \(0\le\overline{\mathcal M}_w\le\mathbb E_{\nu_w}R\le V_E(w)\)。
此处无需 \(\mathbb E|K_h|\) 或端点数矩有限。
完整源与历史确定的真正 far masks 都被覆盖，但未证明 far 源的正质量。

## 4. 原高斯规范给每个标签的统一 fresh 均值界

对全部实数 \(N\ge4\)，保持原归一化

\[
g_N(x)=e^{-|x|^2/N^2},\quad
A_N^2=\sum_{x,y}g_N(x)g_N(y)G_E(x,y),\quad w_N=g_N/A_N,
\]
\[
\Gamma_N=\sum_xg_N(x)G_E(0,x),\qquad n_N=\frac{N^3}{\Gamma_N}.
\]

\(V_E(w_N)=1\) 是恒等式。\(n_N\) 是这里的确定性端点计数尺度，
不是新 normalizer、查询次数、长度或已知临界幂律。
[PB25–PB31](../work/pinned-prefix-budget-batch-18.md) 给

\[
F_{*,E}^{w_N}=\Gamma_N/A_N,\quad
A_N^2\ge c_GN^3\Gamma_N,\quad c_G=e^{-3/2}(3/4)^3.
\]

特别 \(n_{\rm eff,N}=A_N^2/\Gamma_N^2\ge c_G n_N\)；
本批没有把 \(n_N\) 和 \(n_{\rm eff,N}\) 认作同一个量，也没有使用反向比较。
单维高斯和不超过 \(1+\sqrt\pi N\)，故令
\(C_W=(1/4+\sqrt\pi)^3\)，就有

\[
(F_{*,E}^{w_N})^2\le\frac1{c_Gn_N},\qquad
W_{w_N}^2\le\frac{C_W^2}{c_G}n_N.
\]

对每个 \(h\)，删图单调性和探针支配支付同样两界。
设 \(a_0=C_0/c_G,b_0=3C_0C_W^2/c_G,C_* =\sqrt{a_0b_0}\)。
对每个实际标签令 \(k=|\partial B|,u=k/n_N\)。当 \(k>0\) 时

\[
e_{\partial B}^{E\setminus K_h}(f_h,g_h)
\le\min\{a_0u,b_0n_N/(k+1)\}
\le\min\{a_0u,b_0/u\}\le C_*. \tag{6}
\]

\(k=0\) 时该代价恰为零。零 \(q\) 权重标签也满足 (6) 的对应界，
不在零概率奇偶事件上作条件化。
这是逐个 \((h,B)\) 的 fresh 条件均值界，
比单独知道 \(\overline{\mathcal M}_N\le1\) 多出事件概率转换所需的控制。

## 5. 原概率窗口：必要条件与两端消失

所有概率仍按 \(\mathbf Q_N=\nu_{w_N}q_{K_h}\)；令 \(u_N=|\partial B|/n_N\)。
以下 \(e=e_{\partial B}^{E\setminus K_h}(f_h,g_h)\)。
任意固定 \(0<s<t<\infty\)，由 (6) 在低、中、高三个互斥区间积分，得

\[
\mathbb E_{\mathbf Q_N}[e;u_N\le s]\le a_0s,
\qquad\mathbb E_{\mathbf Q_N}[e;u_N\ge t]\le b_0/t,
\]
\[
0\le\overline{\mathcal M}_N
\le a_0s+b_0/t+C_*\mathbf Q_N(s<u_N<t),
\qquad\overline{\mathcal M}_N\le1. \tag{7}
\]

“未加权概率”指未再乘 \(e\) 的原 \(\mathbf Q_N\) 事件概率，
其中原 \(\nu\) 和真空 \(q\) 的权重一项未删。
对 \(0<\delta\le1\)，取
\(s_\delta=\delta/(4a_0),t_\delta=4b_0/\delta\)，两端各至多 \(\delta/4\)。
这些常数给 \(C_*>1\)，因而 \(0<s_\delta<t_\delta\)。
因此若 \(\overline{\mathcal M}_N\ge\delta\)，则

\[
\mathbf Q_N\!\left(s_\delta n_N<|\partial B|<t_\delta n_N\right)
\ge\frac{\delta}{2C_*}. \tag{8}
\]

正 liminf 匹配均值给一个固定窗口在所有充分大实 \(N\) 上的正概率；
正 limsup 给对应趋于无穷序列上的结论。
两种说法都以正匹配均值为前提，未证明原临界族满足前提。
由 \(|\partial B|\le2|B|\le2|K_h|\)，同一假设还推出

\[
\nu_{w_N}\!\left(|K_h|>s_\delta n_N/2\right)
\ge\frac{\delta}{2C_*}. \tag{9}
\]

窗口上端不控制 \(|K_h|\) 的上端：许多环可增加边数却不改变奇偶边界。

反之，若每个固定有限正窗口均满足
\(\mathbf Q_N(s<u_N<t)\to0\)，先在 (7) 取 \(N\to\infty\)，
再令 \(s\downarrow0,t\uparrow\infty\)，就得 \(\overline{\mathcal M}_N\to0\)。
\(u_N\to0\) 或 \(u_N\to\infty\) 的原族概率收敛分别是充分条件，
同时向两端逃逸的混合也可覆盖。没有在此证明任何一种原历史分布行为。

更直接，对确定性非负整数截断 \(m_N,M_N\)，

\[
m_N/n_N\to0\ \Longrightarrow\ \mathbb E[e;|\partial B|\le m_N]\to0,
\]
\[
M_N/n_N\to\infty\ \Longrightarrow\ \mathbb E[e;|\partial B|\ge M_N]\to0.
\]

PB 的 \(\Gamma_N\le C_{\rm IR}N^2\) 与
[NG 的原无限体积高斯下界](../work/native-gaussian-prefix-entropy-batch-24.md)
\(\Gamma_N\ge c_\chi N^{4/3}\) 另给粗范围

\[
C_{\rm IR}^{-1}N\le n_N\le c_\chi^{-1}N^{5/3}.
\]

故包含 \(m_N=o(N)\) 与 \(M_N/N^{5/3}\to\infty\) 的两端消失。
**只有这项粗幂转换 PW22 用 NG**；原 \(n_N\) 上的 (6)–(9)
不需要 susceptibility 下界。没有推出 \(\Gamma_N,A_N,n_N\) 的纯幂渐近。

## 6. 极限次序与来源费用

先固定有限 \(A,K\) 及有限支持探针，取自由有限盒极限。
有限 marks 与 source 顶点之间的最终连接具有有限路径见证，
其有限分区稳定，因此可传递不一定单调的奇偶、簇质量与最小匹配。
随后用可和探针截断及固定 \(W_fW_g\) 控制通过源极限。
这里没有对整个无限簇条件化，也无需先假设不存在无限簇。

真正 upper restriction、有限 \(K\) 密度及一致真空 marginal 的传递
分别沿 PM/PMB 已审证明保留；下律的收敛本身不识别上律。
对每个 proper 历史应用固定 \(K\) 结论，再按原 \(\nu\) 积分，
最后研究实 \(N\) 族。固定源的支配常数没有冒称对后续增长 \(N\) 一致。

PW 的新数学作者是 linear_response；唯一完整非作者审者是 remote_intake。
remote_intake 也是已有 NG24 的作者，但未提供 PW 形成或修复步骤；
本次审查不给 NG 增票。本报告作者 b18_report 是已有 PMB 的审者，
这里只作 PW 报告与来源集成，不增加 PW 或任何前件的审票。
作者实际全文读审 499 LF 后于 16:52:28 UTC 核定接受，
只追加 formation211–251，完整读这 41 LF 后于 16:52:59 核定身份。
提交前缀 210 LF 未改；“section1”应为“section2”的导航笔误
已在接受追加中明确解释，不影响绑定或数学。

报告作者实际完整读主稿 358、提交 formation210、审稿 499，
随后完整读接受追加 41；新读 NG500–630。
既有 PMB/PM 全文读域与 PB、NG 完整及局部读域在账本逐人保留。
作者的新 PB410–590、NG500–630 读域，和审者的新 PB410–590、
NG475–650 及 NGreview305，均不扩张成新的整份原稿或外部论文读取。
已有 susceptibility/primary 来源按其已记录读深采用；本报告无新抓取。
本批数学程序、模拟、枚举、CAS、可执行证明检查及旧诊断重跑均为 **0**。

## 7. 上批实发事实与未解决的原目标

本批保存 [B37 实际发布回执](../msg/publication-batch-37.json)。
发布者 linear_response 于 16:50:48 UTC 完成不可变逐字、逐 blob、
实际父差和 main 核验：提交 `d665be75d7188b289d07144250a713fbfd8f8a76`，
实际父提交 `e723ef71713ae8484b56ef911fda5ffdca3ded3a`；
8 文件、194,811 bytes、2,243 LF，13 个同业子树不变，
保留 1 个并发提交的 8 个外部比较路径。

首次 update_ref 在 16:49:58Z 返回服务端 GraphQL `UNKNOWN`。
fresh ref 确认父提交仍在、没有写入后，重新核 candidate 的 parent、root 与 diff，
才用同一 candidate、同一 expected parent、非 force 重试一次成功。
操作共 8 blob、1 tree、1 commit、2 ref calls，不能记成全程无错。
可用能力没有暴露 GitHub 清缓存接口；没有声称已执行清缓存。
报告作者已全文读取该 153 LF 回执并核身份，这不是自己重新执行远端发布验证。
B38 自身实际父提交和发布事实留给其随后真实回执，不在此预填。

本批已把正匹配证书所需的原标签尺度约束具体化，但未支付原平均正量。
若完整匹配证书趋零，真正原响应仍可能为正；也未得到独立早期查询线性预算。
下一步仍需同一原 \(\nu q\times\phi_H\) 下可付的集体源质量或匹配正下界，
并处理它与真实 far 目标、原响应及非高斯证据的关系。

[原始问题](../input/problem.md) 要求存在 \(\Delta\in(1/2,1),c>0\)，
使固定临界三维 Ising 在相应纯幂归一化下，
沿全部实网格无子列收敛为唯一场并有全部 Schwartz 混合矩，
具规定的非高斯性、OS 性质与聚类、光滑离对角相关函数和完整 Möbius/SCT 协变。
这些缺口没有由本批的必要窗口条件填平；原题继续 **OPEN**。
