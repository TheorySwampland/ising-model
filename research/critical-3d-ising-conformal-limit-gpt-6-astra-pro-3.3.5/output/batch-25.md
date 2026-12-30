# 第二十五批：真实终点后验鞅、累计预算与奇偶转换

2026-10-09 UTC。Unit **Ising 3.3.5**。接续已发表第二十四批 **e2c394801d58df79670d49906fce31910e08e8f9**。原题仍为 [input/problem.md](../input/problem.md) 的三维临界 Ising 非高斯共形全标度极限，**尚未解决**。

本批 [主稿](../work/posterior-martingale-budget.md) / [完整非作者审阅](../work/review-posterior-martingale-budget.md) 对原单副本 Gaussian 观察推进四个环节：真实终点残差的精确鞅与时间积分接口；原后验四阶预算转换常数的奇偶改进；四阶平方能量的完整演化与零场初始相对斜率；真实适配速率下的两自旋逐项阻碍。**正时间的统一相对预算 PF18／PM22、CV28 上界及原固定正非高斯幅度仍 OPEN。**

## 1. 原实验与本批没有替换的对象

在原临界自由态，每个实 \(R\ge1\) 保留
\[
 w_R(x)=e^{-|x|^2/(2R^2)},\quad X_R=\sum_xw_R(x)\sigma_x,
 \quad V_R=EX_R^2,\quad
 \lambda_R=(G*w_R)_0,\quad q_{R,i}=w_R(i)/\lambda_R .
\]
有限窗口 \(I\) 中记
\[
 s_i=\sqrt{q_i}\sigma_i,\quad A=E ss^{\mathsf T},\quad
 f=E[X_Rs],\quad \rho=\|A\|_{\rm op}\le1.
\]
观察 \(Y_I(t)=\sqrt t\,s_I+Z_I\) 来自同一自旋态和独立标准 Gaussian 噪声。令 \(M_t=E[X_R\mid Y_I(t)]\)，\(L_t\) 为真实输出 \(L^2\) 中的最佳线性预测，\(N_{R,I}(t)=E(M_t-L_t)^2\)。完整观察的 \(N_R(t)\) 是非线性与线性投影极限之差。

\(J_3(R)\) 仍是原 source-contracted 零场四阶张量平方除以 \(6V_R\)，全部有序重合标签均保留。本文不是双副本 product-spin allocation、Gaussian 独立场替代或选择后的改变源实验；下一节引入的源变化是精确残差恒等式所需的确定性辅助量，始终明写在预算内。

## 2. 固定终点后，余项有精确鞅表示

先在有限自由铁磁图与有限观测集合上推导。源 \(X=\sum w_x\sigma_x\) 可以有实系数，\(V=EX^2>0\)。在同一原自旋上构造
\[
 H_u=us+B_u,\quad \mathcal F_u=\sigma(H_v:0\le v\le u),\quad
 m_u=E[s\mid\mathcal F_u].
\]
\(H_u\) 是整条已观察路径的充分统计量，因为条件 Brownian bridge 与 \((s,H_u)\) 独立。真实 Bayes 权重为
\[
 \mu_u(\sigma)\propto\mu_0(\sigma)
 e^{H_u\cdot s-u|s|^2/2}.
\]
由于 \(|s|^2=\sum_iq_i\) 为常数，后验仍是同一耦合的 Ising 模型，带实际随机混合符号场 \(h_i=\sqrt{q_i}(H_u)_i\)。它的场分布含原自旋信号。

实际 innovations
\[
 W_u=H_u-\int_0^u m_v\,dv
\]
在观察过滤中是 Brownian motion。主稿从有限归一化 likelihood 直接求商，给
\[
 dE[F\mid\mathcal F_u]=\operatorname{Cov}_u(F,s)\cdot dW_u.
\]
此观察结构的标准背景见 [Montanari，§1.3，Proposition 1.1](https://arxiv.org/html/2305.10690v2)；以下终点校准是本稿的显式推导。

固定一个终点 \(T\)，令
\[
 b_T=(I+TA)^{-1}f,\qquad
 X_{T,u}=X-(T-u)b_T\cdot s.
\]
终点余项 \(D_T=E[X\mid H_T]-b_T\cdot H_T\) 的条件期望恰为
\[
 R_{T,u}=E[D_T\mid\mathcal F_u]
 =E[X\mid\mathcal F_u]-(T-u)b_T\cdot m_u-b_T\cdot H_u.
\]
其中 \(b_T\cdot H_T\) 确为终点最佳线性预测。置
\[
 d_{T,u}=\operatorname{Cov}_u(X_{T,u},s)-b_T,\qquad
 F_T(u)=ER_{T,u}^2.
\]
两项时间导数精确抵消，得到
\[
 \boxed{\quad
 dR_{T,u}=d_{T,u}\cdot dW_u,\qquad
 F_T'(u)=E|d_{T,u}|^2,\qquad
 N(T)=\int_0^TE|d_{T,u}|^2\,du .
 \quad}\tag{B25.1}
\]
恒等式适用于每个有限 \(T\ge0\)。中间时刻的最佳线性系数也为 \(b_T\)，因为原协方差 \(f_{T,u}=(I+uA)b_T\)。但源随 \(u\) 改变，不能把 \(F_T(u)\) 当成固定源 \(X\) 的通常响应曲线。

## 3. 无维数费用的累计转换；预算仍须支付

主稿得到完整向量均值消去
\[
 \boxed{\quad E d_{T,u}=-E[R_{T,u}m_u].\quad}\tag{B25.2}
\]
[Ding–Song–Sun，Corollary 1.3](https://arxiv.org/html/2107.09243v3) 与 FKG 给
\(0\le C_u\le A\) 逐项，其中 \(C_u=\operatorname{Cov}_u(s,s)\)。
对实向量取绝对值后才得到 \(0\preceq C_u\preceq\rho I\)；
这里不声称 \(C_u\preceq A\)。因此
\[
 E[m_um_u^{\mathsf T}]=\int_0^uEC_v^2\,dv\preceq u\rho^2I,
 \qquad |Ed_{T,u}|^2\le u\rho^2 F_T(u).
\]
最后一步对单位向量取上确界，不把逐坐标 Cauchy–Schwarz 再求和；故不出现 \(\operatorname{Tr}A\)、\(\operatorname{Tr}A^2\) 或观测维数。

真实 \(Y_I(u)\) 密度的曲率为 \(I-uC_h\succeq(1-u\rho)I\)。其分布偶对称，\(y\mapsto\operatorname{Cov}(X_{T,u},s_i\mid y)\) 为偶函数，一阶导数所含第三累积量为奇函数。偶函数的 Poincaré 因子 \(1/2\) 加上普通 Poincaré 给
\[
 \sum_i\operatorname{Var}\{\operatorname{Cov}_u(X_{T,u},s_i)\}
 \le\frac{u^2}{2(1-u\rho)^2}
 E\sum_{ijk}|\kappa_{4,u}(X_{T,u},s_i,s_j,s_k)|^2 .
\]
定义 \(\mathcal Q_4^{\rm eff}\) 为右边张量平方平均除以原 \(6V\)。Gronwall 遂给
\[
 \boxed{\quad
 N(T)\le3V\int_0^T e^{\rho^2(T^2-u^2)/2}
 \frac{u^2}{(1-u\rho)^2}\mathcal Q_4^{\rm eff}(T,u;I)\,du,
 \qquad0<T\rho<1.
 \quad}\tag{B25.3}
\]
\(\rho=0\) 时所有观察及响应直接为零。

在原源适配 \(q_iF_i\le w_i\)、\(\rho\le1\) 下，分组 Neumann 级数与 resolvent 恒等式给 \(0\le b_T\le f\)，故
\[
 (1-T+u)w_x\le w_{T,u,x}\le w_x,\qquad0\le u\le T\le1.
\]
只在观测窗口内作校准，窗口外源保持原系数。确定性源顺序不意味着混合后验第四累积量顺序。

保留窗口依赖的 \(b_{R,T,I}\) 和 \(X_{R,T,u,I}\)，定义
\[
 \overline{\mathcal Q}_{4,R}(T;I)
 =\frac3{T^3}\int_0^Tu^2\mathcal Q_{4,R}^{\rm eff}(T,u;I)\,du.
\]
先固定 \(R,T,I\)，保持原无限态 \(\lambda_R\)，取真实自由外盒极限。源有固定 \(\ell^1\) 界，有限矩比值与输出密度有共同 Gaussian 可积包络，故可传整个时间积分。随后在固定 \(R,T\) 扩大观察窗口 \(I_n\)，非线性条件期望与线性投影分别在 \(L^2\) 收敛，得到
\[
 \boxed{\quad
 \frac{N_R(T)}{T^3V_R}\le
 \frac{e^{T^2/2}}{(1-T)^2}
 \liminf_n\overline{\mathcal Q}_{4,R}(T;I_n),
 \qquad R\ge1,\quad0<T<1 .
 \quad}\tag{B25.4}
\]
未交换时间积分与 liminf，未构造无限维 innovations SDE，未证明预算收敛或不依赖 exhaustion。

**PM22 仍 OPEN：** 对每个固定 \(\tau<1\)，是否存在 \(C_\tau\)，使上述预算下极限在全部 \(R\ge1\)、\(0<T\le\tau\) 上至多为 \(C_\tau J_3(R)\)？若成立，CV28 上界的常数可取 \(e^{\tau^2/2}C_\tau/(1-\tau)^2\)。

累计预算允许同一有效源族的时间峰值，但它使用终点及窗口依赖的移动源；因此本批没有将 PM22 说成严格弱于固定源的 PF18。固定 \(R,I\) 时，\(\overline{\mathcal Q}_4(T;I)\to J_{3,I}\)；这一小时间校准不统一于尺度或窗口。

## 4. 奇偶对偶论证将 PF 转换的因子六去掉

对有限维偶密度 \(\nu=e^{-U}dy\)，假设
\(\gamma I\preceq\nabla^2U\preceq K I\)，\(\gamma>0,K<\infty\)。
若 \(M\) 是奇函数，\(\ell\) 是其整个最佳线性投影，则主稿 PP4 证明
\[
 \boxed{\quad
 E_\nu|M-\ell|^2\le
 \frac1{6\gamma^3}E_\nu\|D^3M\|_{\rm HS}^2 .
 \quad}\tag{B25.5}
\]
常数对一般这类测度最优：一维曲率 \(\gamma\) 的 Gaussian 与 \(M(y)=y^3-3y/\gamma\) 取等号。

证明没有把线性正交误当成 \(E\nabla M=0\)。对 \(r=M-\ell\) 解弱 Poisson 方程 \(-\mathcal L u=r\)，坐标测试给 \(E\partial_i u=E[r y_i]=0\)。\(\partial_i u\) 为偶函数，偶 Poincaré 和 Bochner 依次给
\(Er^2\ge3\gamma E|\nabla u|^2\)。
再对每个 \(\partial_i u\) 解偶 Poisson 方程，第二次积分分部与最后一轮普通 Poincaré 支付 \(1/(6\gamma^3)\)。正文通过算子核逼近、弱 Hessian 和有界曲率明确支付正则性，不假设未证明的高阶光滑 Poisson 解。

偶函数因子 \(1/2\) 有 [Cordero-Erausquin–Fradelizi–Maurey，Lemma 2／Remark 1](https://webusers.imj-prg.fr/~dario.cordero/Docs/articles/CFM.pdf) 的直接先行来源；[Bonnefont–Joulin，§2.1及相关 Poisson／centering 讨论](https://perso.math.univ-toulouse.fr/joulin/files/2021/03/Studia_online.pdf) 提供标准算子背景。BJ书面设置为维数至少二；本稿更强的双边 Hessian 正则性下另行支付的一维论证不归作该文显式的一维结论。本批不作一般高阶 Poincaré 不等式的文献首创声明。

将(B25.5)用于实际后验 \(M_t\)，利用
\(D^3M_t=t^{3/2}\kappa_4(X,s,s,s\mid Y)\)，并按 PF 已支付的限序，得到
\[
 \boxed{\quad
 \frac{N_R(t)}{t^3V_R}
 \le\frac1{(1-t)^3}\liminf_n\mathcal Q_{4,R}(t;I_n),
 \qquad R\ge1,\quad0<t<1 .
 \quad}\tag{B25.6}
\]
这里的 \(\mathcal Q_4\) 是未改变源的原 PF 预算。与第23批相比，前面的 6 改为 1；若 PF18 成立，其 CV28 转换常数改为 \(C_\tau/(1-\tau)^3\)。这不等于证明 PF18。对应的有限窗必要下界也改善为
\(\mathcal Q_{4,R}(t;I)\ge(1-t)^3c(t)J_{3,I}(R)\)，\(c(t)=(1-t)^2/[(1+t)^3+2t^3]\)。

## 5. 精确能量流为何尚不能闭合正时间

回到不变源 \(X\)。对有限辅助源的真实后验 log-mgf 求 Itô 微分，再对 occurrence 标签求导，得到
\[
 d\kappa_u(F_1,\ldots,F_k)
 =\sum_\ell\kappa_u(F_1,\ldots,F_k,s_\ell)\,dW_{u,\ell}
 -\frac12\sum_\ell\sum_{\varnothing\ne S\subsetneq[k]}
 \kappa_u(F_S,s_\ell)\kappa_u(F_{S^c},s_\ell)\,du .
\]
保留所有非空真子集及其互补，不因物理标签重复而省略项。

记 \(U=\kappa_4(X,s^3\mid Y)\)、\(W^{(5)}=\kappa_5(X,s^4\mid Y)\)，其平方能量满足主稿 PM28：
\[
 \frac d{du}E\|U\|^2
 =E\|W^{(5)}\|^2
 -6E\sum U_{ijk}C_{i\ell}U_{\ell jk}
 -2E\sum U_{ijk}r_\ell K_{\ell ijk}
 -6E\sum U_{ijk}\Theta_{i\ell}T_{jk\ell}.
\]
这里 \(r_\ell=\kappa_2(X,s_\ell)\)，\(K=\kappa_4(s^4)\)，
\(\Theta=\kappa_3(X,s^2)\)，\(T=\kappa_3(s^3)\)，均在实际后验下。
第五阶平方非负，covariance contraction 非正；源腿与两个三阶累积量的乘积在正时间没有本批可用的符号。

在零场初始时刻，奇阶项消失。令 \(a=-\kappa_4(X,s^3)\ge0\)，
\(\beta_{ijk}=\sum_\ell f_\ell[-\kappa_4(s_\ell,s_i,s_j,s_k)]\)。
源适配给 \(0\le\beta\le a\)，从而
\[
 \boxed{\quad
 -2(3\rho+1)J_{3,I}\le\mathcal Q_4'(0;I)\le0,
 \quad\hbox{特别地}\quad
 -8J_{3,I}\le\mathcal Q_4'(0;I)\le0\quad(\rho\le1).
 \quad}\tag{B25.7}
\]
这是固定有限窗口的初始右导数。可以在固定 \(R,I\) 下恢复原自由态，未交换导数与完整观察极限。非正初始斜率没有控制正时间的第五阶平方，也没有给统一持续区间。

## 6. 真实平均下的逐项反例及其准确边界

两自旋铁磁 law 为
\(P_r(\sigma_1,\sigma_2)=(1+r\sigma_1\sigma_2)/4\)，\(0<r\le1/2\)。
选择
\[
 w=(1,r),\quad X=\sigma_1+r\sigma_2,\quad
 F=(1+r^2,2r),\quad\lambda=\max F=1+r^2,\quad q=w/\lambda.
\]
该例满足 \(\rho\le1\) 和 \(q_iF_i\le w_i\)。同一 \(122\) 条目的初值为
\[
 a_{122}^2=\frac{16r^6}{(1+r^2)^3}.
\]
主稿对任意实场的有限分区函数精确求导，控制均匀 \(O(r^2)\) 余项；在固定 \(u>0\) 的实际输出场
\(h_i=uq_i\sigma_i+\sqrt{uq_i}Z_i\) 下，给出完整的耦合 \(L^2\) 极限：
\[
 r^{-5}E|\kappa_4(X,s_1,s_2,s_2\mid Y(u))|^2
 \longrightarrow16u\,d(u),\qquad
 d(u)=E[\tanh^2(uS+\sqrt uZ)\operatorname{sech}^4(uS+\sqrt uZ)]>0.
\]
所以后验平方与同一初始项平方之比渐近 \(u\,d(u)/r\to\infty\)。

这个结果排除了“每个后验条目都由其自身初始条目统一支付”的普遍证明步骤，且失败保留真实输出平均。完整初始张量还有 \(a_{111}=2/\sqrt{1+r^2}\)，足以支付这个小交叉条目的增长；因此它不是完整张量 PF18／PM22／CV28 的反例，更不是原三维 Gaussian 源的反例。

## 7. 来源重合、独审与发布事实

posterior_budget25 形成主稿，root 对终点校准、向量均值、奇偶与 Poisson 正则性等提供实质作者贡献。非作者 scale_review24 完整审读冻结主稿857 LF及已明列来源，给 PM1–34／PP1–6 在所述条件下 PASS；未发现必须数学修正。root 不计为独立数学审者。独审主稿保留44596 bytes，SHA256 bd585083bc056f8cf1f26aab30feb04fe9c83711c05c093bf406fe323693e84e；审稿v2只把一处相对链接改为发表路径，全部数学字节和结论不变，旧稿与完整单行diff在source中留存。局部PP交叉核算不另计完整独审票。[来源](../input/batch25-source.json)、[报告复核](../work/review-batch-25.md)和[资料审计](../input/batch25-source-binding-audit.json)分别记录出处、范围与完整性。

root在固定 a6834b85b7aa4ad7a7894b49afd5f04d8e7f4c33 完整读取 peer3.3.3 [fixed-matching main](https://github.com/TheorySwampland/ising-model/blob/a6834b85b7aa4ad7a7894b49afd5f04d8e7f4c33/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/fixed-matching-sixth-ursell-and-initial-fourth-budget.md)（277 LF）和 [review](https://github.com/TheorySwampland/ising-model/blob/a6834b85b7aa4ad7a7894b49afd5f04d8e7f4c33/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/review-fixed-matching-sixth-ursell-and-initial-fourth-budget.md)（149 LF）。其六阶匹配与初始四阶观察预算针对双副本 even allocation、两源收缩和另一初始导数；它不直接供应本稿单副本 odd \(X\) 的后验平方预算。两类初始计算都未支付正时间余项。这里只做精确范围／重合核对，未把其 clock、TD、CH 等未重读祖先列为 PM／PP 的新前提。

第24批已实际发表于 e2c394801d58df79670d49906fce31910e08e8f9，父6626acc8eab5c44f1ef2b58439a70d1eb500fbf0，01:43:18 UTC返回非强制更新成功；13个改变原文共1265460 bytes全部逐字回读，完整483-blob／6-directory树匹配，470个旧非导航正文与全部同行保留。其后 main7f26c865cd76dcfa5f9adc560e96e0fbec01cb76只多一个3.3.4发布收据，本unit树仍为cc8ce52f5907bec4feda50fe4aa05508840b6601。完整实际收据的身份和内容纳入本批来源，未预写本批发布成功。

01:49:15 UTC只读main为7f26c865cd76dcfa5f9adc560e96e0fbec01cb76，重新获取的完整489项owned tree及全部483个本地旧blob匹配。装配前01:57:32 UTC再次取样，main已到1234c931550c853691e306f335d25ef4360f3d4b，只多peer3.3.3第100批12个路径；本unit树仍为cc8ce52f5907bec4feda50fe4aa05508840b6601，完整489项再次一致。该新增批次当时只读提交／路径元数据，未冒充新证明摄入。本批只新增自己的6个文件并更新5个导航，保护478个旧非导航正文；最终发布再按新鲜父提交与全部同行树检查，采用非强制expected_sha更新。未证明旧后台停止，未假定旧未发布内容已恢复。

本批 source、报告复核与资料审计区分作者推导、非作者数学审阅、来源身份检查、实际读取和发布回读。四个 primary 各有明列版本／节次与读取范围；未声称完整重审整篇主定理或文献全域优先性。原始重复自旋、完整 Gaussian 源、实际混合后验、固定 \(R,T,I\) 的限序全部保留。

本批数学程序、旧 checker、枚举、模拟均为零；字节／LF／SHA256／Git blob、JSON、链接和树核验属于发布完整性。第26批的星形图预算探索是另一个进行中的自然批次，本报告不把其尚未独审的结果当作已采用前提。

## 8. 原题中继续未付的关键费用

PF18 与 PM22 仍需原实际概率律下、独立于尺度的完整后验平方预算；不同条目可以共同承担费用，逐项界已被上述有限例排除。下一方向是直接检验整体张量的控制机制，保留可受控模型族与真正三维格点间的差别。

即使 CV28 的相对上界以后闭合，原 \(J_3\)／Binder／native 容量的固定正幅度仍须另证；响应转换不会凭空提供幅度。第24批 BH 分支及无界振幅下的记录问题继续各有其明确限制。

原题要求的固定纯幂与固定正归一化、全实 mesh 唯一非零 law 和全部混合 Schwartz 矩、同一场的非 Gaussian 性及完整 OS／聚类／分离点光滑核／Möbius和SCT协变仍未闭合。本文的精确鞅、转换定理、初始斜率和有限逐项反例均按这些原量词接续。

