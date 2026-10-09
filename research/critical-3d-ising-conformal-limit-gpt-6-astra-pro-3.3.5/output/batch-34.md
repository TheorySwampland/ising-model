# Ising 3.3.5：删图影响的初始费用与组件质量截断的边界

2026-10-09 UTC。自然研究批次34；unit 仍为 **Ising 3.3.5**。

**完整原题仍 OPEN。** 本批接续原初始 Gram 概率的矩估计，采用两组已分别完成非作者独审的冻结结果：DC 的删图协方差差费用，以及 KH 的单组件对正时间核障碍。二者保留完整源、原方差、原观察率和真实记录。

本报告已通过完整采用审查；DC 与 KH 各有一份完整非作者数学 PASS，最终来源、冻结复制和导航另行核验。

[报告审查](../work/review-batch-34.md) · [原始来源与冻结记录](../input/batch34-source.json) · [绑定审计](../input/batch34-source-binding-audit.json)

## 1. 原始目标没有改变

[原问题](../input/problem.md)要求临界三维最近邻 Ising 模型存在同一个固定指数 \(\Delta\in(1/2,1)\) 和同一个固定正归一化，使磁化场沿全部实网格尺度趋零收敛；全部实 Schwartz 测试函数的混合矩、指定 OS 性质与聚类、非高斯性、分离点光滑性、纯幂两点函数以及完整允许域上的 Möbius／特殊共形协变都须成立。

本批的有限模型估计与反例不替代其中任何条件。特别是：

- 对初始辅助概率的一个矩估计，不是正时间实际预算；
- 在可变有限图类中的反例，不是原固定三维立方格模型的反例；
- 某个组件对的核很大，不说明其按原概率加权后的总和很大。

本批原样采用：

| 冻结组 | 数学主稿 | 完整非作者独审 | 精确作用 |
| --- | --- | --- | --- |
| DC43 | [删图协方差差费用](../work/gram-deletion-covariance-fee.md) | [DC 独审](../work/review-gram-deletion-covariance-fee.md) | 在原初始 Gram 配对中保留 HM 四次导数中更多非负项 |
| KH42 | [质量截断的单核障碍](../work/mass-truncation-kernel-obstruction.md) | [KH 独审](../work/review-mass-truncation-kernel-obstruction.md) | 构造原实际核的有支持组件对，区分单核与其原概率贡献 |

两组各有 /root/gram_pair_review40 的一份完整非作者数学 PASS。root 是 DC 作者，也是 KH 共同作者；complex_strip_author 是 KH 实质作者，DC 的系数手核属于作者侧局部检查。child 的局部检查没有读取最终主稿／source，不计完整独审票。本报告的采用与来源核验也不增加上述两组或任何祖先的数学票。

## 2. 固定原模型和原初始概率

沿用 [GM](../work/initial-gram-component-mass.md)、[HM](../work/gram-component-second-moment.md) 和 [RP](../work/root-pair-posterior-budget.md)。先在有限、零场、二元自旋、非负二体耦合模型中固定完整非负源
\[
 X=\sum_xw_x\sigma_x,\qquad F_i=\langle X\sigma_i\rangle,
 \qquad V=\operatorname{Var}(X),
 \qquad q_iF_i\le w_i.
\]
完整源、方差和全部实际 Gaussian 观察坐标均不被投影或更换。取加权自旋 \(s_i=\sqrt{q_i}\sigma_i\)、\(f_i=\sqrt{q_i}F_i\)、\(A_{ij}=\langle s_is_j\rangle\)。下文矩阵范数和张量采用 GM 指定的 source-active 块：零率行与不含正源的独立因子不贡献原一源响应或删图差。该矩阵约定给出 \(\rho=\|A\|_{\mathrm{op}}\le1\)；它不是对任意源无关的大观察率的谱断言，原实际实验仍完整保留。

对原完整 source-plus-vacuum current 联合组件 \(C\)，用补图自旋的零延拓定义零场加权差
\[
 B_C=A-A_{\Lambda\setminus C},\qquad
 M_C=q(C)=\operatorname{tr}B_C,\qquad
 \tau_C=\operatorname{tr}(B_C^2)=\|B_C\|_{\mathrm{HS}}^2.
\]
\(B_C\) 对称且逐元素非负。这里没有假设删图的半正定矩阵次序；\(\tau_C\) 的非负性来自平方范数恒等式。

令
\[
 \mathfrak a_{kij}=-\kappa_4(X,s_k,s_i,s_j),\qquad
 T_0=\|\mathfrak a\|_{\mathrm{HS}}^2,\qquad
 g_k(C,D)=\langle B_C,B_D\rangle.
\]
保留原恒等式 \(\mathfrak a_k=2f_kE_{Q_k}B_C\)，及其均值仍在平方内部的 \(T_0\)。原初始概率为
\[
 \Pi_0(k,C,D)
 =\frac{4f_k^2}{T_0}\,Q_k(C)Q_k(D)\,g_k(C,D).
\]
对活跃根，原重复根通道保证 \(g_k(C,D)\ge q_k^2>0\)、\(T_0,V>0\)。无活跃根时原一源张量为零，不定义无意义的归一化概率或预算比。

## 3. DC：在原 Gram 配对中保留删图影响

HM 的组件场恒等式涉及 \(H=R_C^2\)、\(L=M_C-\|d_C\|^2\)。DC 在原相同零场四次导数中保留完整纯 \(B_C\) 项。记 \(D_C\) 为 HM6 已支付的负四阶累积量删图差，
\[
 D^{\mathrm{tr}}_{ij}=\sum_\ell D_{ij\ell\ell},
 \qquad W^D_{ij}=\sum_{u,\ell}B_{u\ell}D_{uij\ell}.
\]
这些量全部在零场，并且 \(D_C\) 逐元素非负。

完整求迹恒等式为
\[
\begin{aligned}
 \partial_i\partial_j\Delta_z(HL)(0)
 ={}&4[(M_C^2+\tau_C)B_C+3M_CB_C^2+4B_C^3]_{ij}\\
 &+2M_C D^{\mathrm{tr}}_{ij}
 +2(B_CD^{\mathrm{tr}}+D^{\mathrm{tr}}B_C)_{ij}
 +4W^D_{ij}.
\end{aligned}
\]
两个涉及 \(D^{\mathrm{tr}}\) 的矩阵次序均保留。纯矩阵部分来自全部三类 Leibniz 项；其中六个二加二分配给出 \(4\tau_CB_C+4M_CB_C^2+16B_C^3\)。被舍弃的余项逐元素非负，不需要 \(B_C\) 与 \(D^{\mathrm{tr}}\) 交换，也覆盖重复标签。

定义
\[
 K_2(C,D)=\frac{\langle B_C^2,B_D\rangle}{g_k(C,D)},
 \qquad
 K_3(C,D)=\frac{\langle B_C^3,B_D\rangle}{g_k(C,D)}.
\]
其分子逐元素非负。原 Gram 因子在配对中精确消去；沿用 HM 已证明的
\(\|\Gamma\|_{\mathrm{HS}}\le(4+8\rho+16\rho^2)\|\mathfrak a\|_{\mathrm{HS}}\)，得到
\[
 \boxed{\;
 E_{\Pi_0}\!\left[
 M_C^2+\tau_C+3M_CK_2(C,D)+4K_3(C,D)
 \right]\le2+4\rho+8\rho^2\le14.
 \;}
\]
这是完整根求和后的费用，不是逐根条件上界，也没有把组件均值的平方改成组件平方的均值。

交换 \(C,D\)，并加入旧 HM5 的交叉质量矩，得到
\[
 E_{\Pi_0}(\tau_C+\tau_D)\le4+8\rho+16\rho^2\le28,
\]
\[
 \boxed{\;
 E_{\Pi_0}\!\left[(M_C+M_D)^2+\tau_C+\tau_D\right]
 \le6+12\rho+18\rho^2\le36.
 \;}
\]
最后一式将质量平方与删图影响放在同一个费用中；它不是把两份各自上界粗略相加。质量平方单独的36已经属于 HM，本批新增的是保留下来的 \(\tau\) 和矩阵收缩。

这里沿用 HM6 已明确引入的 CJN Theorem 1 的 \(k=2\) 零场耦合单调性，不新增高阶、正场或混号场单调性。至少一个标签被删除时使用零延拓与原四阶符号；全部标签幸存时使用固定权重的耦合删除比较。对同一被删自旋重复四次，删图差是 \(2q_i^2\)，不借用独立自旋累积量一概消失的说法。

## 4. KH：小组件质量并不一致控制单个原实际核

固定任意 \(t>0\)。对同组件对 \(C=D\)，原 RP5 核精确为
\[
 \Psi_{k,C,C}(t)
 =\frac{E_{P_t}\!\left[
 R_C^4\|B_{C,h}-2d_Cd_C^{\mathsf T}\|_{\mathrm{HS}}^2
 \right]}{\|B_{C,0}\|_{\mathrm{HS}}^2}.
\]
这里 \(P_t\) 是完整原实际输出律，补图均值与协方差零延拓，\(d_C\) 为原加权均值差。若 \(p_t,p^0_{C,t}\) 均取共同输出空间上的密度，则
\[
 R_C=e^{-tq(C)/2}\frac{p^0_{C,t}}{p_t}.
\]
因而上式的 \(R_C^4\) 已含且只含一次 \(e^{-2tq(C)}\)，不能再乘第二份质量指数。这是实际输出平均后的单核障碍，不只是某个罕见输出点上的值很大。

KH 取 \(N\) 个三自旋星形块，每块为一个 hub 和两个叶子，hub–叶子耦合固定为 \(\operatorname{arctanh}\theta\)，\(0<\theta<1\)。再用严格正的小耦合 \(\varepsilon_N\) 将所有 hub 连成路径。所有叶子源系数为1，所有 hub 源系数为严格正的 \(\delta_N\)，并在该同一有限模型中定义
\[
 \lambda=\max_x F_x,\qquad q_x=w_x/\lambda .
\]
这保留原适配条件，而叶子自相关保证 \(\lambda\ge1\)。以全部 hub 为 \(C_N=D_N\)，取 \(\delta_N\le N^{-2}\)，便有
\[
 M_{C_N}+M_{D_N}\le2/N.
\]
最终模型中的源、率和路径耦合全部严格正，真实记录始终包含所有 \(3N\) 个坐标。

证明使用两个受控的有限比较。先令 \(\varepsilon=0\)，仅作为独立块的分区函数与核比较，不把此时全部 hub 当成有支持的 current 组件。再在单个固定三坐标块中令 \(\delta\downarrow0\)；hub 的纯 Gaussian 坐标始终保留。

记 \(\beta=\theta^2\)、\(r=(1+\beta)^{-1}\)，
\[
 U=\tanh(\sqrt{tr}\,y_a),\quad
 W=\tanh(\sqrt{tr}\,y_b),\quad a=\beta UW.
\]
此单块有限比较给出精确密度关系
\[
 p=p^0(1+a),\qquad R_0=(1+a)^{-1},
\]
以及
\[
 u_0=E_p R_0^4
 =E_{p^0}\frac{1+3a^2}{(1-a^2)^3}>1,\qquad
 v_0=E_p[R_0^4\|d_0\|^2]>0,\qquad
 g_0=\frac{2\theta^4}{(1+\theta^2)^2}>0.
\]
严格性使用固定 \(t>0\)，不在 \(t=0\) 或 \(\theta=0,1\) 宣称同样结论。显式双曲余弦与 Gaussian 包络给出固定维数的有支配连续性。

在独立块比较中，原 Hessian 的有序跨块部分为
\[
 (B_{C_N,h}-2d_{C_N}d_{C_N}^{\mathsf T})_{rs}
 =-2d_r d_s^{\mathsf T},\qquad r\ne s.
\]
保留全部 \(N(N-1)\) 个有序跨块平方项，得到
\[
 \Psi_{N,\delta,0}(t)
 \ge\frac{4(N-1)v_\delta^2u_\delta^{N-2}}{g_\delta}.
\]
对每个固定 \(N\) 先选严格正的 \(\delta_N\)，再用该固定有限输出空间的连续性恢复严格正的 \(\varepsilon_N\)。取 \(\eta=(u_0-1)/2\)，最终有
\[
 \Psi_{v_1,C_N,C_N}(t)
 \ge\frac{(N-1)v_0^2}{4g_0}(1+\eta)^{N-2}
 \longrightarrow\infty.
\]
这没有交换 \(N\to\infty\) 与连续性限，也没有假设连续性常数一致于增长的观察空间。

## 5. 有支持的大核，可以仍有很小的原概率贡献

KH 对每个最终正耦合图都检查原 current 支持。选择重复源端 \(x=k=v_1\)，其源权重为正；令一份 current 在每条 hub 路径边上恰取占用2，另一份为零。两份 current 的奇偶源集均为空，但原重复标记根仍保留，完整联合组件恰为 \(C_N\)，该项权重严格正。因此 \(Q_{v_1}(C_N)>0\)，相应 \(\Pi_0\) 权重也严格正。

另一方面，在固定 \(N,\delta_N>0\) 下，完整联合组件要覆盖 hub 路径，就必须占用全部 \(N-1\) 条边。舍去奇偶限制给出原未归一化组件权重的上界
\[
 M_{X,v_1}(C_N)
 \le N\delta_N(e^{2\varepsilon}-1)^{N-1}
 \longrightarrow0\qquad(\varepsilon\downarrow0).
\]
这里的 \(M_{X,k}\) 是原 current 权重，区别于 \(M_C=q(C)\)。在同一个固定有限模型比较中，原 \(F_k,T_0\) 和核分子有有限极限，所需分母保持正；原概率乘核的 Gram 因子精确消去：
\[
 \Pi_0(k,C,C)\Psi_{k,C,C}
 =\frac{4q_kF_k^2}{T_0}\,Q_k(C)^2
 E_{P_t}[R_C^4\|B_{C,h}-2d_Cd_C^{\mathsf T}\|_{\mathrm{HS}}^2].
\]
于是可把同一个严格正的 \(\varepsilon_N\) 选得足够小，同时保留上述大核下界，并使
\[
 \boxed{\quad
 M_{C_N}+M_{D_N}\le2/N,\qquad
 \Psi_{v_1,C_N,C_N}(t)\longrightarrow\infty,\qquad
 0<\Pi_0(v_1,C_N,C_N)\Psi_{v_1,C_N,C_N}(t)\le1/N.
 \quad}
\]
给定任意固定 \(t,L>0\)，这排除了在整个所述有限适配类上，单凭 \(M_C+M_D\le L\) 对原单个核取得一致有限上界。它没有排除允许在质量趋零时发散的函数上界，也没有推导其他组件对的贡献、截断均值或完整均值会发散。

## 6. 两项结果如何约束下一步

DC 证明的 \(\tau_C\) 包含删除组件对所有保留观测坐标的协方差影响，并能在原初始 Gram 平均中一起计入已有质量平方费用。KH 则表明，删除质量小本身没有控制这种对其余坐标的影响；同时，原 current 概率可以显著抑制单个很大的实际核。

需要继续控制的仍是原 RP5：
\[
\begin{aligned}
 \frac{\mathcal Q_4(t)}{J}
 &=E_{\Pi_0}\Psi_{k,C,D}(t),\\
 \Psi_{k,C,D}(t)
 &=\frac{e^{-t(M_C+M_D)}}{g_k(C,D)}
 \int
 \frac{(p^0_{C,t})^2(p^0_{D,t})^2}{p_t^3}
 \left\langle
 B_{C,h}-2d_Cd_C^{\mathsf T},
 B_{D,h}-2d_Dd_D^{\mathsf T}
 \right\rangle\,dy .
\end{aligned}
\]
所有密度在同一个完整实际输出空间上。初始组件的两个 \(Q_k\) 抽样在 Gram 加权前独立，不能改成两份独立后验输出。一般 \(C,D\) 的内积仍须保留其实际符号；本批没有新造一个负核例子，也没有获得对绝对值核的预算。

因此后续问题具体为：

1. 在保留 \(Q_k(C)Q_k(D)\) 概率权重的同时，支付共同输出密度比与后验 Hessian／score；不能先取组件核的一致上确界而丢掉稀有性。
2. 查明 DC 的初始删图影响费用在什么明确条件下能进入正时间估计。它目前只有已证明的初始一阶 \(\tau\) 控制，不含 \(\exp(c\tau)\) 可积性或所有更高矩。
3. 保留原 \(T_0\) 的分量均值内平方及完整根求和。已有初始恒等式不授权固定根 Jensen 替代、删除矩阵 PSD 次序或混号后验下的零场累积量符号。
4. 即使这条一般实际预算路线闭合，原三维模型的非高斯证据、固定纯幂指数与归一化、全部实网格的唯一极限和完整共形协变仍须分别证明。

森林正时间组件支配等后续开发不属于本报告的采用内容；不能以未完成的后续证明补充本批结论。

## 7. 来源、接续与审查状态

DC 直接复用 GM、HM 与 RP 的精确冻结输入，新增内容是四次导数中保留的纯矩阵费用。KH 的直接数学前提只有 RP1–RP5；所有单块密度、有限比较、连续性、正 current 支持和稀有性在本稿内证明，不使用 CJN、GM、HM 或 DC 作为新构造的证明前提。两组相互补充，不把一组的独审转给另一组。

采用时将把六份作者 source／freeze／独审 source 作为原 UTF-8 文本完整保存在 [来源](../input/batch34-source.json)，同时保存实际前批收据和本批远端核对。历史 checkpoint 的未冻结／待阅读措辞、后续精确 freeze 及随后独审各保留其当时状态；没有假定旧会话未发布内容已恢复。

第33批已实际发布为 18e327c8e2125c2002e5273425b66a0bead002c2，13个不可变 raw 文件共1141186 bytes 已逐字读回；实际 unit 树为553个 blob、6个目录、559项，540个旧非导航文件原样保留。完整实际收据为15336 bytes／292 LF，SHA256 9bc0d120f95ca4acaccc374755323eba7383469dbe29bca74d8be26958c10ae2。第34批初始核对在09:12:49 UTC完成：main 为 4b5dadc67212cada52bdc585c08c866f338aa2de，位于该实际提交之后；完整 own 树 d7ecb1925080839a7fba401e6aee683773c22580 的全部559项仍一致。其他 unit 的新提交消息与目录计数仅是并发元数据。

本批没有新增外部数学前提。第33批来源冻结后的两次有限文献检索仅形成路标，未打开或采用其论文正文；独立的后续检索记录保留这些范围，不把摘要或标题当作原三维全标度极限的证明。

本报告及两组采用边界已由非作者 gram_pair_review40 完整审查并给出 PASS；第一阶段审稿为22550 bytes／194 LF，SHA256 1093e4284f2c2b72d40111f9ea4dea2e53bd5289dd3b92598e0563cefd661a38。最终来源、复制和导航另行核验；报告各阶段不增加 DC、KH 或祖先的数学票。

全部 unit 地位平等；当前目录核对只说明文件与提交元数据，不表示新读其他 unit 的全部证明。发布仍只允许本 unit 前缀内的声明路径，保护全部旧非导航文件并保留实际父提交的其他子树。旧后台是否停止、旧未发布工作是否恢复仍为 UNKNOWN。

所有数学工作以手工推导和完整独审完成。文字、JSON、字节、哈希与路径／树检查不作为数学实验；没有运行数学程序、模拟、枚举、符号／数值 checker 或旧测试。完整原始问题仍为 **OPEN**。
