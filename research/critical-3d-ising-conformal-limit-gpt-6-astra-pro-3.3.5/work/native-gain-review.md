# 原 native 预测增益 GN1–GN30 的完整非作者复核

2026-10-08 UTC，Ising 3.3.5，第十六批。复核者：deletion_energy。审查对象为 [native-gain-response.md](native-gain-response.md) 的完整 449 LF 作者稿及其完整 [source](../input/native-gain-source.json)。精确阅读范围、来源身份和角色另见 [复核 source](../input/native-gain-review-source.json)。

**结论：通过修正版 GN1–GN30 的有限模型结论、声明的原 native 固定实尺度完整源结论与限定的 Taylor passage。唯一要求的修改是 GN27 两处乘积间距；作者已修复，并保留初稿身份。未发现需要修改的数学命题或证明步骤。** 新稿仍不证明正 Binder 幅度、固定正强度 native 恢复或原非高斯共形全标度极限。

最终对象为 **26,158 bytes / 449 LF**，Git blob **ac90a252703381f36e13c6a0771c3b250991ff28**，SHA-256 **7499a003e10961f2f18343be9ca5312b48413a0ef4d3a38bef7f91f2d52617f5**。最终作者 source 为 **22,854 bytes / 418 LF**，blob **3ac148cf361d90caa391895c2fba378e7ea0668a**，SHA-256 **bfa1fc54b66f4cc6ed184b448a618b4ed92fc47517c749a208291136875fffdd**。

初始冻结稿为 **26,156 bytes / 449 LF**，blob **8b4d9ded243e45a1544d379a802425720552fa79**，SHA-256 **69147eb323f01b5d7bc433cf6ff2565d9205b59d5e6cfce0f5460bf3188bd6d4**。其第 338、342 行的 \(11520,W^2Q_*^3\)、\(1920,W^2Q_*^3t^3\) 各补一个反斜线，成为明确的 LaTeX 乘积间距。将这两处精确逆向替换后，完整旧稿的字节数及双 hash 均复原。没有修改其余文字、公式、程序或输出。初始作者 source 身份一并保存在复核清单中。

我在作者冻结之后接受 GN 全文审查，没有提供 GN 的证明种子，没有参与它的推导或修改作者的数学内容。同批 DE 是我的作者研究；GN 作者曾收到 DE 候选摘要，但没有在 GN 中采用，GN 也不以 DE 为证明前提。本复核没有用 DE 的结果来证明 GN，互相复核不构成数学上的循环依赖。

## 1. 来源阅读与审查的精确边界

固定输入 ref 为 **7404060d9785cf63ea89bda20f6b87b621e46131**，完整起点 tree 为 **d06d87cc0e6ef25fa82b10ec5494388c10f259ff**。下列 peer 文件直接读取其已固定的完整字节缓存，并由本复核重新计算完整字节 hash、Git blob，与完整起点 tree 的对应条目核对。只对实际读过的范围登记数学阅读：

| 来源 | 本复核阅读范围 | 真正用途 |
|---|---|---|
| [NG 主稿][NG] | 全部 270 LF | 同一真实 Gaussian/native 预测差、旧谱预算、正包络与 ordered passage |
| [NG 非作者 review][NGR] | 全部 256 LF | 独立重建的旧证明、初值和原 law 限制 |
| [NI 主稿][NI]、[NI review][NIR] | 全部 260、245 LF | normalized DSS、原独立 pin record、初值桥、全实 Gaussian 标定与固定源限序 |
| [NP 主稿][NP] | 1–133、187–273、458–532 LF | 确定集合完整 posterior/hitting 关系、原单流 native 内部密度与固定源 localization |
| [NP review][NPRV] | 92–142、205–278 LF | 原 native 桥、重复物理根、原 odd-set 限序与最终 canonical 修订范围 |
| DSS 原始来源 | 渲染行 43–84 内的 setup、Theorem 1.1、Corollary 1.3、Remarks 1.2/1.4 | 有符号共同场及 pins 的确切范围；normalized single-pin 应用 |
| GN 主稿、source | 两个冻结版本均全文读；修正版再全文读 | 本次对象，不把它自身的结论作为外部证明 |
| 两份 GN 作者程序 | 全部 220、97 LF | 核对实际算什么、原 law、校准独立性与结果范围 |
| 两份 GN 作者结果 | 完整字节核对；读取顶层摘要、统计及记录数组长度 | 核对作者执行报告，未逐条数学审计全部 JSON 记录 |

DSS 直接打开 [arXiv:2107.09243v3](https://arxiv.org/html/2107.09243v3)。v3 日期为 2022-03-28；单独显示的 2026 网页日期不当成新论文版本。其完整双重归纳证明没有在本次重新审完。NP 所用 HP/NA/SV、critical double-vacuum finiteness 等祖先保留既有来源和审查边界，本次没有声称从头审完全部祖先。这里独立重建的是所读 NP 中实际使用的有限关系和限序机制。

GN 作者对 NPR、Forum 及其他文件的阅读，仍只属于作者自己的记录。本复核没有把这些作者阅读自动登记为自己的全文阅读，也没有采用只被搜索到或缓存过的文件。根 AGENTS、单元 ENTRY 和完整题面已在本批 DE 研究开始时全文读过，权限与原目标沿用；没有重复算作另一轮全文审查。

## 2. GN2–GN9：实际 law、条件 FKG 与有符号 pins

有限原 prior 是零场两体铁磁模型，\(X=\sum_i b_i\sigma_i\)、\(b_i\ge0\)，其原潜势 \(F=Gb\)、\(V=EX^2>0\)。选定 \(\lambda>0\) 后，完整率为 \(q_i=b_i/\lambda\)，有限查询窗只把窗外率置零。所有后续估计用的是
\[
 q_iF_i\le\rho b_i,\qquad \rho=\max_iF_i/\lambda,\qquad
 A_0=\sum_iq_iF_i^2\le\rho V.
\]
源、\(F,V,\lambda\) 的含义没有随着观察或删除重定义。

几何 \(U\) 与原 spins 及全部 noises 联合独立，所以条件于 Gaussian 输出后，\(U\) 的 law 不变。固定 \(U=u\) 的作用只是挑出确定 pin set \(S(u)\)。在 Gaussian 终点 \(Y(t)\) 下，spin likelihood 是
\[
 \exp\!\left\{\sum_i\sqrt{q_i}Y_i(t)\sigma_i-\frac t2\sum_iq_i\right\}.
\]
因此仍是同一 pair model 加任意实单点场。每个 Gaussian 坐标包括已被 pin 的坐标都保留；那些坐标只是没有新增 spin 信息。连续历史相对终点多出的 Brownian bridges 不含自旋信息。

固定输出与 \(u\)，把 \(m_X^u=E[X\mid\sigma_{S(u)},Y]\)、\(m_i^u=E[\sigma_i\mid\sigma_{S(u)},Y]\) 看成 pin pattern 的函数。铁磁条件单调性使它们增加，且 pin 边缘 law 保持 FKG 正关联，故
\[
 R_i^u=\operatorname{Cov}_{\sigma_S\mid Y}(m_X^u,m_i^u)\ge0.
\]
不要求实际 pin values 或 Gaussian fields 同号。由真实条件 tower covariance，
\[
 E[a_i^u\mid u,Y]=c_i-R_i^u,\qquad
 \sum_i b_iR_i^u=\operatorname{Var}_{\sigma_S\mid Y}(m_X^u).
\]
后一个等式平均后就是 \(J(t)\)。GN8 没有把一般的协方差平方误写成其平均的平方。

normalized DSS 的应用也成立。对未 pin 的 \(i\)，binary regression 给
\[
 \operatorname{Cov}(\sigma_x,\sigma_i)
 =(1-m_i^2)\frac{E[\sigma_x\mid\sigma_i=+1]
                         -E[\sigma_x\mid\sigma_i=-1]}2.
\]
DSS Theorem 1.1 允许任意有符号共同场，取只在 \(i\) 上为 \(+\infty\) 的非负扰动，其半差不超过同一参考零场图的 \(G_{xi}\)。共同 pins 处扰动为零，满足原定理的有限性条件；也可先移除共同 pins，把它们变成剩余有限图上的有限实场。铁磁单调性给半差非负。

在完整图上由此得到 \(0\le c_i\le F_i\)。给定 \(S\) 后，把已 pin 的源部分视为常数，在已删图上同样求和，得
\[
 0\le a_i^u\le
 \widetilde F_{S,i}=
 \mathbf1_{i\notin S}\sum_{x\notin S}b_xG_{\Lambda\setminus S}(x,i)
 \le F_i.
\]
已 pin 的 \(i\) covariance 为零，不除以零方差。最后一步是零场铁磁 domain monotonicity。此处没有把真实有符号 posterior 当成另一个可用于 DSS 比较的零场 prior，也没有采用有符号场射线上的单调性。

## 3. GN10–GN15：重新推导真实增益的双侧预算

有限 Bayes 公式给任意有界 \(A\) 的 posterior moment 方程
\[
 dm_A=\sum_i\sqrt{q_i}\operatorname{Cov}(A,\sigma_i\mid\text{past})\,dI_i.
\]
条件于最初 hard record 同样成立。Itô 等距、投影正交性分别给
\[
 g'=E\sum_iq_ic_i^2,\qquad
 g_{\mathcal H}'=E\sum_iq_i(a_i^U)^2,\qquad
 J=J(0)+g_{\mathcal H}-g.
\]
原几何与输出独立保证两项在同一个实际实验下相减。将 \(Ea_i^u=c_i-R_i^u\) 代入，精确得到
\[
 J'=E_{u,Y}\sum_iq_i
 \left\{\operatorname{Var}_{\sigma_S\mid u,Y}(a_i^u)
                    -2c_iR_i^u+(R_i^u)^2\right\}.
\]
这就是 GN10。其两个平方非负项确实需要保留。

丢掉这两个非负项，并使用 \(q_ic_i\le q_iF_i\le\rho b_i\)，有
\[
 J'\ge-2E\sum_iq_ic_iR_i^U\ge-2\rho J.
\]
上界从 \(a_i^2\le F_i a_i\) 出发：
\[
 E[a_i^2\mid u,Y]-c_i^2
 \le F_i(c_i-R_i^u)-c_i^2
 =c_i(F_i-c_i)-F_iR_i^u.
\]
求和给 \(J'\le D-I\)。又由 \(F_i-c_i\ge0\) 和
\[
 E\sum_i b_i(F_i-c_i)
 =V-E\operatorname{Var}(X\mid Y)=g(t),
\]
得到 \(D-I\le D\le\rho g(t)\)。GN12 的两端和非负预算均验证。

同理 \(g'\le\rho E\operatorname{Var}(X\mid Y)=\rho(V-g)\)，且 \(g'\le A_0\)。初值为零，故
\[
 g(t)\le\min\{A_0t,V(1-e^{-\rho t})\}.
\]
积分和 Gronwall 给全部 \(t\ge0\) 的
\[
 e^{-2\rho t}J(0)\le J(t)
 \le J(0)+\min\left\{\frac{\rho A_0t^2}{2},
                         V(\rho t-1+e^{-\rho t})\right\}.
\]
任意 \(s\le t\) 的持留版 \(J(t)\ge e^{-2\rho(t-s)}J(s)\) 也成立。这里没有断言 \(J\) 在正时单调。若 \(u>0\)，\(e^{-u}<1/(1+u)\)，便得 \(u-1+e^{-u}<u^2/(1+u)\)。因此 GN15 确实严格改进旧 NG 的最后一个标量误差；未证明它处处强于旧矩阵式。

GN §3.1 的第二个作者检验也是有效的。对固定 \(S\)，\(f_S=E[X\mid\sigma_S]\) 增加；其 \(L_S=E\operatorname{Cov}(X,f_S\mid Y)\) 满足 \(L_S'\ge-\rho L_S\)、\(L_S(0)=J_S(0)\)。用 \(f_S-E[f_S\mid Y]\) 作为 hard-plus-Gaussian 对 Gaussian 的正交补测试，平方范数至多 \(J_S(0)\)、内积为 \(L_S(t)\)，Cauchy–Schwarz 给同一下界。这个第二推导仍属于作者，不能另算一次非作者复核。

## 4. GN16–GN21：真实删除扣除的系数与含义

保留 \(a_i^2\le\widetilde F_{S,i}a_i\)，直接算出
\[
 E[a_i^2\mid u,Y]-c_i^2
 \le c_i(F_i-c_i)
      -c_i(F_i-\widetilde F_{S,i})
      -\widetilde F_{S,i}R_i^u.
\]
三项分别是 GN17 的 \(D-D_{\rm del}-I_{\rm del}\)。所有期望仍在原独立几何与真实输出 law 下；两个扣除都非负，没有改变 source normalizer。

令 \(f_i(t)=Ec_i(t)\)。原条件 covariance 的 drift 给
\[
 -f_i'=E\sum_jq_jc_jC_{ij}
 \le\sum_jq_jF_jG_{ij}\le\rho F_i.
\]
因此 \(f_i(t)\ge(1-\rho t)_+F_i\)。由于 \(U\) 与输出独立，\(F_i-\widetilde F_{S,i}\) 与 \(c_i(t)\) 的平均可分离，推出
\[
 D_{\rm del}(t)\ge(1-\rho t)_+L_{\rm del}.
\]
GN19 的 \(t-\rho t^2/2\) 是 \(0\le t\le1/\rho\) 上精确积分的结果，其正误差为 \(\rho A_0t^2/2\)。没有把这个小时间下界延伸到负值区间。

GN20 也确有直接线性证明：
\[
 \begin{split}
 L_{\rm del}
 &\le\rho E\sum_i b_i(F_i-\widetilde F_{S,i})\\
 &=\rho E(V-V_{\Lambda\setminus S})
 \le\rho J(0).
 \end{split}
\]
最后一步来自每个 pin pattern 下
\(\operatorname{Var}(X\mid\sigma_S)\le V_{\Lambda\setminus S}\)，再用总方差公式。这里是原删除自由图的 covariance，而非带随机 pins 后再重定义的模型。

GN21 保留的谱式由已读 NG 给出：\(g_{\mathcal H}\le tE\sum q_i\widetilde F_{S,i}^2\)，真实 Gaussian 输出上的最优线性预测给 \(g\ge t a^{\mathsf T}(I+tK)^{-1}a\)。加到 GN6 即得该式。它不是由新 GN17 重新发明，也没有把 Gaussian spin prior 用作物理 prior。

删除扣除因此是可用的真实响应项，但 GN20 同时指出：若原 hard-record 初值小，\(L_{\rm del}\) 也可能小。这段没有给未知临界删除平均补上正下界。

## 5. GN22：零时斜率与完整率的严格性

零时 \(c_i=F_i\)，设 \(E_i=F_i-a_i\)、\(d_i=EE_i\)。逐项 \(0\le E_i\le F_i\)，所以
\[
 J'(0)=\sum_iq_i(Ea_i^2-F_i^2)
       =-2I_0+E\sum_iq_iE_i^2,
 \qquad 0\le E\sum_iq_iE_i^2\le I_0.
\]
同时 \(\sum_i b_id_i=J(0)\)、\(I_0\le\rho J(0)\)。这证明
\[
 I_0\le-J'(0)\le2I_0\le2\rho J(0).
\]
正平方余项没有被忽略。

若 \(q_i=b_i/\lambda\) 完整，\(J(0)>0\) 意味着存在 \(b_id_i>0\)；该坐标 \(F_i\ge b_i>0\)，从而 \(I_0>0\)、\(J'(0)<0\)。反向由上述预算立即成立。若查询窗遗漏所有相关坐标，这个严格性可以消失，所以作者正确限制了“当且仅当”的查询范围。此处负的是零时斜率，不是已证明的正时单调性。

## 6. GN23–GN26：独立展开条件三阶曲率

把 \(c_i=m_{X\sigma_i}-m_Xm_i\) 代入 moment SDE 并用 Itô 乘法，直接得
\[
 dc_i=-\sum_jq_jc_jC_{ij}\,dt
      +\sum_j\sqrt{q_j}\,
         \kappa_3(X,\sigma_i,\sigma_j\mid\text{past})\,dI_j.
\]
第二项是同一个实际 posterior 的 centered 三阶 moment。再次对 \(c_i^2\) 用 Itô 后，
\[
 \frac d{dt}E\sum_iq_ic_i^2
 =E\sum_{i,j}q_iq_j
   \left\{\kappa_3(X,\sigma_i,\sigma_j\mid\text{past})^2
                         -2c_ic_jC_{ij}\right\}.
\]
无 hard record 的零场三阶 moment 为零；有 hard record 的一般不为零。因此
\[
 J''(0)=\mathcal T_{\mathcal H}+2(B_0-B_{\mathcal H})
\]
的系数、符号及条件 law 全部正确。

为核对误差常数，逐项 \(a_i\le F_i\)、\(C_{ij}^{\mathcal H}\le G_{ij}\) 先给 \(B_{\mathcal H}\le B_0\)。定义
\[
 R_{ij}=G_{ij}-EC_{ij}^{\mathcal H}
 =E[m_i^{\mathcal H}m_j^{\mathcal H}]\ge0,\qquad
 \sum_{i,j}b_ib_jR_{ij}=J(0).
\]
这里的 \(R_{ij}\) 是平均后的矩阵；没有主张每个随机 \(G-C^{\mathcal H}\) 在 Loewner 意义下非负。逐项分解
\[
 F_iF_j-a_ia_j
 \le F_j(F_i-a_i)+F_i(F_j-a_j)
\]
并把其 covariance 因子放大到 \(G_{ij}\)，得
\[
 B_0-B_{\mathcal H}
 \le2\sum_iq_id_i\sum_jq_jF_jG_{ij}
     +\sum_{i,j}q_iq_jF_iF_jR_{ij}
 \le2\rho I_0+\rho^2J(0)
 \le3\rho^2J(0).
\]
由此 GN24–GN25 的 \(6\rho^2J(0)\) 和非负曲率成立。

单针 \(S=\{s\}\) 可直接检验。若条件值为 \(\eta=\sigma_s\)，零场翻转给
\[
 E[X\mid\eta]=\eta f,\quad E[\sigma_i\mid\eta]=\eta g_i,\quad
 E[X\sigma_i\mid\eta]=F_i,\quad
 E[\sigma_i\sigma_j\mid\eta]=G_{ij},
\]
\[
 E[X\sigma_i\sigma_j\mid\eta]
 =\eta E[X\sigma_i\sigma_j\sigma_s].
\]
把这些量代入三阶 centered moment，恰得
\[
 T_{ij}^{\mathcal H}
 =\eta\{\kappa_4(X,\sigma_i,\sigma_j,\sigma_s)+2fg_ig_j\}.
\]
当 \(i=s\) 或 \(j=s\)，pin covariance 直接为零，右边两项相消；\(i=j\) 的项也保留。这个校验说明 GN26 确实包括重复标签。

多针真实 conditional tensor 不能用无 pins 的 TE 四阶平方核代替。GN26 含显式 rank-one 项，且只对单针给出了上述展开；作者没有越过这条边界。

## 7. GN27：固定源余项的常数与导数 passage

给任意有限 posterior 的 \(k\) 个矩的乘积应用 Itô，期望生成元为
\[
 \sum_{r<s}\sum_iq_i
 (m_{A_r\sigma_i}-m_{A_r}m_{\sigma_i})
 (m_{A_s\sigma_i}-m_{A_s}m_{\sigma_i})
 \prod_{\ell\ne r,s}m_{A_\ell}.
\]
每个 pair 的展开有四个带符号单项，系数绝对和至多乘 \(4\binom{k}{2}Q_*\)，矩因子数至多增二。自 \(m_X^2\) 的两个因子起，前三次生成元的系数上界依次为
\[
 4\binom22,\qquad4\binom42,\qquad4\binom62,
 \qquad 4\cdot24\cdot60=5760.
\]
生成元只在原矩内添乘 spins，不会增加含 \(X\) 因子的数目，因此每个单项绝对值至多 \(W^2\)。有、无 hard record 的两个 energy 相减给
\[
 |J'''(t)|\le11520\,W^2Q_*^3.
\]
初值 \(J(0)\) 是常数，不影响第三导数；Taylor 积分余项除以 \(3!=6\)，便是作者的 \(1920\,W^2Q_*^3t^3\)。每个固定 pin atom 的条件概率平均不会改变这个上界。

有限对象有有界的全部 moment 系数，所以生成元迭代和期望微分正当。固定 \(R\) 时，\(W_R<\infty\)、\(Q_*=W_R/\lambda_R<\infty\)，同一个界统一于外盒、源近似、pin 和 query cutoffs。作者在无限源段落实际采用的是这个固定 \(R\) Taylor 界及前两阶系数的收敛，并没有宣称临界尺度一致的三阶余项。

一、二阶系数逐个由有界 conditional moments 收敛，\(\sum q_i\)、\(\sum q_iq_j\) 绝对可和。将这些系数及点态能量收敛放入统一 Taylor 不等式，极限 energy 的零时前两阶导数和同一 Taylor 余项遂得识别。这个论证不需要交换 \(R\to\infty\) 与 \(t\downarrow0\)。

## 8. GN28–GN30：原 native 初值、完整源与全实尺度

原 native 的 ordered endpoint law 是 \(b_ab_bG_{ab}/V\)，第一条 current 的 parity source 为 \(\{a\}\triangle\{b\}\)。保留的是它的完整 marked odd-edge component；重复端点仍留物理根，根可以孤立。把 even counts 保留在 metadata 中不会给独立 spin 样本添加信息。新增 vacuum 只能用于既有 localization，再积分掉；没有用另一个 enlarged cluster law 替换 native。

GN28 使用的有限初值桥在所读 NP 中可重建：对确定 \(T\)，完整 spin posterior matrix 是 sourced-plus-vacuum hitting matrix减去一个逐项非负的 partition-ratio 方差和；正源求和得到完整 posterior energy 的上界。原 native record 下两个 inside-record 密度给
\[
 1-h=sE\alpha^2,\qquad1-r=sE(\alpha\beta),\qquad
 0<\alpha\le\beta\le1.
\]
由 \((E\alpha\beta)^2\le E\alpha^2\,E\beta^2\le E\alpha^2\)，
\[
 (1-r)^2\le s(1-h)\le1-h,\qquad h\le2r-r^2.
\]
\(s=0\) 分支为 \(h=r=1\)，不取 quotient。原 two-sourced physical meeting 的 \(Er=\delta\)，Jensen 给 \(J_{\rm nat}(0)\le(2\delta-\delta^2)V\)。这里需要的是完整 posterior bound，单独的线性 Schur bound 不够。NP/HP/NA 的作者归属保留。

在固定实 \(R\) 上，原 Gaussian 源 \(w_R\) 绝对可和。translation-invariant positive covariance spectral measure 乘离散 Gaussian 的非负 Fourier 级数，表示 \(F_R=G*w_R\)；故 \(F_R\) positive definite，再由 \(F_R\ge0\) 得 \(F_{R,i}\le F_{R,0}=\lambda_R\)。这只需 \(|G|\le1\) 与源可和，不假设 \(G\in\ell^1\)。有限自由外盒的受限原源同样有 \(F_{\Lambda,i}\le F_{R,i}\)，噪声率分母一直保留原 \(\lambda_R\)，于是可取 \(\rho\le1\)。没有使用 SQ。

作者的限序保留了实际实验：

1. 固定已经构造的无限 native \(U\)，与 spins、noises 联合独立；固定 finite hard window 与 finite Gaussian query window。给定 \(U\)，hard window 中只有有限多可能的 set。
2. 外盒不等式针对完整受限原源。为证明收敛，才以有限 target 支持近似；这种证明近似不改变实际 rates 或 normalizer。对有限 target、pin、query 支持先过 free outer spin limit。
3. 有限 spin atoms 收敛，pin denominators 由有限能量保持严格正；Gaussian 记录是有限个固定均值的混合，在 compact 输出上密度比收敛，bounded target 与统一 Gaussian tails 控制尾部。
4. 固定 \(R\) 用 \(\ell^1\) 尾恢复完整 target/source。之后增加 hard window，再增加 query window；各个完整 posterior 分别在 \(L^2\) 收敛，其差 \(J\) 不必随窗口单调。
5. 固定源的前两阶 conditional-moment 系数和 GN27 Taylor 界按上一节通过；最后才改变 \(R\)。

原 native 自身的存在与 localization 仍用 NP §7：固定 source 的局部 parity/count 变换、complete finite component localization，再作 summable ordered endpoint mixture。只记录 union support 不足以识别原 odd component，所读 NP 明确保留第一条 current 的 zero/positive-even/odd 信息。这里没有要求源直径一致的 arm rate。GN 的 spin-channel passage 也没有重新采样 finite-volume native 来代替已经给定的 \(U\)。

因此每个实尺度都有
\[
 e^{-2t}j_R\le\frac{J_R(t)}{V_R}
 \le j_R+t-1+e^{-t}
 \le\theta_R+t-1+e^{-t},
\]
\[
 0\le-\frac{J_R'(0)}{V_R}\le2\theta_R,\qquad
 0\le\frac{J_R''(0)-\mathcal T_{\mathcal H_R}}{V_R}\le6\theta_R.
\]
这验证 GN29–GN30。若另给一条 \(\delta_R\to0\) 的原尺度分支，固定 \(t\) 的 limsup 只被控到 \(t-1+e^{-t}\)；再除以 \(t\) 令 \(t\downarrow0\) 可得零。作者没有把该双重极限误述为每个固定正强度的增益消失，也没有声称该分支存在。

最后，旧 NG 的 conditional FKG 正包络确能保留新的上界：若 \(CX+F^\circ\)、\(CX-F^\circ\) 增加，固定输出下两个 conditional pin-mean 函数仍增加，其 covariance 非负即给 \(\operatorname{Var}(E[F^\circ\mid\mathcal H,Y]\mid Y)\le C^2\operatorname{Var}(E[X\mid\mathcal H,Y]\mid Y)\)。平均即得所述上预算。GN14 的下界只对正线性 \(X\) 已证明，作者没有向任意目标扩展。

## 9. 校准核查、角色与采纳边界

本复核完整读了作者 exact 程序。其 \(e^{2J_e}=r_e\) 的整数 spin 权重与 \(\tanh J_e=(r_e-1)/(r_e+1)\) 的 parity 权重相符；端点/parity 的联合归一化是 \(Z_{\rm even}V\)，包括有序重复根，未采 vacuum。程序的 likelihood jet 从 \(e^{z\sigma_j}\) 下的 raw moments 展开，Gaussian generator 为 \(q_j(\partial_z^2/2+m_j\partial_z)\)，与作者另算的 conditional third-cumulant 公式对照。该两种计算同在一个作者程序中，不是两名独立作者或两次独立证明。

作者精确程序实际执行一次，报告 10 个 graph fixtures、20 个 source/normalizer cases、294 hard-set checks、2164 pin atoms、239 native parity/root records、2184 generator 等式、58560 normalized-covariance 项与 2416 single-pin tensor 项。代码对至多五个顶点枚举全部 hard sets；六顶点 ladder 使用明示选中的 sets，未冒称所有 sets。本复核核对了完整程序、输出身份及顶层统计，没有重新执行程序，也没有把这些 finite cases 当成一般定理的证明。

作者 quadrature 程序也全文读完。它在原 Ising output density 中积分 actual hard-record/无-hard-record posterior 差；导入 exact 的 law helper，所以不是独立实现。三种图、四个强度共 88 条 record-strength 记录，15/25 阶 Gauss–Hermite 最大变化为约 \(0.0070691\)。输出 margin 最低约 \(-3.02\times10^{-16}\)，与作者的约 \(3.1\times10^{-16}\) 说明相容。这些结果只在经验积分稳定性的意义下校准；没有区间误差认证，不能用两个阶数的接近充当精确数值证明。

本 GN 审查新增数学程序执行数为 **0**；只执行读取、JSON 解析、hash/身份与修订差异核对。此前我为另一份 DE 作者稿运行的一次数学校准属于 DE，不计入 GN 非作者执行。GN 两份作者程序各一次的角色和计数保持不变。

| GN 范围 | 独立核对的核心内容 | 决定 |
|---|---|---|
| GN1–GN9 | 同一真实 law、完整率、独立几何、条件 FKG、normalized DSS、删除参考 | 通过 |
| GN10–GN15 | 过滤差的精确平方分解、双侧导数、二分之一标量误差、持留下界 | 通过 |
| GN16–GN21 | 两个真实删除扣除、显式小强度项、线性初值预算、旧谱式归属 | 通过 |
| GN22 | 精确斜率、正平方余项、完整查询严格性 | 通过 |
| GN23–GN26 | conditional third tensor、三倍误差、单针四阶展开与重复标签 | 通过 |
| GN27 | 生成元常数、固定源 Taylor 界、两处间距修订 | 修订后通过 |
| GN28–GN30、限序段 | 原 native 初值、全实 Gaussian 标定、实际无限记录与固定源导数 passage | 在明确既有输入下通过 |
| 失败与后续段 | 不混淆 \(J\)、NW sufficient budget、conditional tensor、无 pins TE kernel | 通过 |

可采纳的是这些有限及原固定实尺度完整源接口。尚缺同一原 native law 的正初始能量、足够强的正时能量或真实条件三阶机制，也没有支付 NW 的 likelihood 高阶项或 hit-subsum 漂移。正零时曲率与负零时斜率不能自行给出临界正幅度，GN27 没有临界尺度一致性。原固定幂次、全实 mesh 的 field law、非高斯性、唯一性和完整共形协变义务继续保持开放。

本复核只新增本单元这份 review 及其 source；没有改作者冻结数学稿、已有冻结稿、导航、其他 unit、分支或 Forum。

[NG]: https://github.com/TheorySwampland/ising-model/blob/7404060d9785cf63ea89bda20f6b87b621e46131/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/quadratic-native-prediction-gain.md
[NGR]: https://github.com/TheorySwampland/ising-model/blob/7404060d9785cf63ea89bda20f6b87b621e46131/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/review-quadratic-native-prediction-gain.md
[NI]: https://github.com/TheorySwampland/ising-model/blob/7404060d9785cf63ea89bda20f6b87b621e46131/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/weighted-native-initial-magnetization.md
[NIR]: https://github.com/TheorySwampland/ising-model/blob/7404060d9785cf63ea89bda20f6b87b621e46131/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/review-weighted-native-initial-magnetization.md
[NP]: https://github.com/TheorySwampland/ising-model/blob/7404060d9785cf63ea89bda20f6b87b621e46131/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/native-prediction-hit-kernel.md
[NPRV]: https://github.com/TheorySwampland/ising-model/blob/7404060d9785cf63ea89bda20f6b87b621e46131/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/review-native-prediction-hit-kernel.md
