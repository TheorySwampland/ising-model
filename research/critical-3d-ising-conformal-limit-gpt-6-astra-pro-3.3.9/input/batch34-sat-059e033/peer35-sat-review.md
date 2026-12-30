# SAT-author-v1：完整非作者独立审阅

Ising 3.3.5，2026-10-12 UTC。审阅者：/root/review_current_occupation。
审阅对象是 [SAT 正文](../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/single-clock-actual-fourth-transport.md)、
[source](../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/single-clock-actual-fourth-transport-source.json) 和
[author-freeze](../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/single-clock-actual-fourth-transport-author-freeze.json) 三件冻结对象。

**PASS；required 冻结修订为 0；新增完整 SAT 非作者独审票 1。**
本票覆盖 SAT1–SAT29、全部无编号证明、原 source/current/Gram/实际输出接口、
有序及重复标签、零 rate 与 source-free 块，以及一般有限背景的明确停止处。
作者为 MM /root/advance_matrix_marks 和贡献了精细常数的 root；两者均在作者侧。
本审阅者没有参与该证明的形成，也没有在冻结前提供采用进证明的反馈。
本票不转移 RP、ALB、MC、AC、MCC、CSH 或其他旧包的票。

## 1. 身份、亲读范围与实际采用的来源

| 冻结对象 | B / LF | SHA-256 | Git blob |
|---|---:|---|---|
| SAT main | 18324 / 408 | `a42430d73ac140b1a35471fd7e12409fcf904c283246be723693716ab9244904` | `79a6945e400e2964a7951025a15af8d5b364565b` |
| SAT source | 10051 / 219 | `657033852ce0a9678349c848a829ad90a3c239bd8f9e2f2706ec734e99dfb0d4` | `730813e9f5dbb322a7a080b3072d0d081978d122` |
| SAT author-freeze | 13189 / 140 | `c6453f553f8fa8cd842ae0c497cf43bf50b0cddcb8d7300a53de81c74fe25366` | `65a084af9727ced9f9dc9dcc2a7fdab942bd19df` |

本次实际完整读取 main 1–215、216–408 LF，source 1–219 LF，freeze 1–140 LF，
均无截断。source 中的作者阅读记录没有被移记为审阅者的阅读。
本审阅者当前另外实际读取如下：

| 来源及当前身份 | 实际阅读 | 用途与边界 |
|---|---|---|
| RP，15924 B / 267 LF，Git `27a05bdaafafd6ee72c9e401e6d8c465f30edc1a` | 完整 1–267 LF；亦有本审此前完整实读 | 直接核对 RP1–RP5、原组件规范化和 RP9 所禁止的 Jensen 替换 |
| ALB，28662 B / 493 LF，Git `3f4efc6588e650fe86d9045d9a61c4f114cc09f0` | 完整 1–250、251–493 LF | 实际重核 ALB26–ALB32 的 fair channel；其余只读作准确归属与分母边界 |
| MC，18005 B / 408 LF，Git `e821fff6a3d7b041b8aca91b6af6fc36631125f3` | 完整 1–220、221–408 LF | 原共同质量/移动张量定位；MC9 仍是未证明假设，没有作为 SAT 输入 |
| AC-v2，21578 B / 431 LF，Git `2f6aa32af5e703565a1f52d4289a52457f8b2341` | 仅 350–431 LF | AC21–AC23 的 moving tensor/Bochner 停止处；不声称全文独审或新采用 DSS |
| MCC，34611 B / 629 LF，Git `86d0f16336222865464e8bca02c16ef1ad3c6186` | 仅 28–116 LF | 原 marked current 及坐标曲率的定义；不采用一般图全标记曲率 |

RP 本地只比 canonical 多一个终止 LF；去掉这一字节后的
15923 B / 266 LF、SHA `58a07c1d99e17b5ab0afa396c79b827fa08987cefa3ac94c9b82f77ca62c5bcf`、
Git `016dbf0d0bddadbda6910aa0f24852657732f497` 在内存重核一致，未改缓存。
CSH/CNH/THS 旧正文、来源、review 与数学程序/证书均只有本次身份保护，
不伪称它们已由本审完整重读、独审或执行；它们不是 SAT 证明前提。
没有新读外部论文；RP 的既有有限 current/零场比较接口被明确使用，
而 SAT 的导数、Bayes、Gaussian 和 HS 计算在下面直接复核。

## 2. SAT2–SAT5：原法则、张量和 Gram 归一化

有限 loopless、自由边界、零场 pair ferro、有限非负 J、完整
\(X=\sum_xw_x\sigma_x\) 及 \(w\ge0\) 保持全过程不变。
原 \(qF\le w\) 与显式全 \(I\) 上的 \(\rho=\|A\|_{\rm op}\le1\) 是原应用条件；
不能从没有 source 的观测块上的适配式推出全 \(I\) 谱帽。
本单轴证明用到的是实际初始 A 的范数，不需要另改 source 或 rates。

正文的 \(Q_k\) 正是原 source-plus-vacuum 完整 union 组件法则。
两个 current 的 factorial 权重、正偶占据、vacuum 扩展、非负全 source 混合均保留。
当 \(x=k\) 时只抵消 parity source，不能删除物理根，
\(W_{kk}(\{k\})=1\) 仍在原和内。
规范化 \(Z_U=2^{-|U|}\sum e^{\cdots}\) 使外域恰贡献
\(Z_{\Lambda\setminus C}(0)^2/Z_\Lambda(0)^2\)，没有额外的二的幂。

从 RP 的未归一化有限 covariance 组件式乘上 \(\sqrt{q_k}\)，有
\(\operatorname{Cov}_h(X,s_k)=f_k E_{Q_k}R_C^2\)。
在 \(h_j=\sqrt{q_j}z_j\) 下对两个有标签的 z 场微分：
\[
\partial_{z_j}\log R_C=-(d_C)_j,\qquad
\partial_{z_\ell}(d_C)_j=(\mathsf C-\mathsf C_C)_{j\ell}.
\]
因此第二导数为
\[
\kappa_{4,h}(X,s_k,s_j,s_\ell)
=-2f_kE_{Q_k}\!\left[
R_C^2\{\mathsf C-\mathsf C_C-2d_Cd_C^T\}_{j\ell}\right].
\]
这核清 SAT4 的负号和系数 2，并且含所有重复物理标签。
源在全有限图上展开一次；没有把 X 限制到 I。
零相关 source channel 保持 raw 零权重，不对它归一化。

零场 \(\delta=0\)，所以 \(a_{kj\ell}=2f_kE_Q(B_C)_{j\ell}\ge0\)。
对每个活跃 k，C、D 都含 k，\(B_C(k,k)=B_D(k,k)=q_k\)，
从而 \(g_k(C,D)\ge q_k^2>0\)；初始 B 只用逐项非负，未用 PSD。
把两个原组件均值展开，\(\sum_{k,C,D}4f_k^2Q_k(C)Q_k(D)g_k=T_0\)，
证明原 \(\Pi_0\) 总质量恰为一。
存在活跃根即有正的重复对角张量，故 \(T_0>0\)，且 \(V\ge F_k^2>0\)。
若无活跃根，则各 unnormalized 张量渠道为零，不形成 \(0/0\) 比值。

辅助时钟仅改变 actual observation 的各坐标强度；
SAT5 的三观察标签范数、\(T_0,V,q,X,Q_k,\Pi_0\) 都保持原始值。
其分子除以同一 \(6V\) 再除 \(J=T_0/(6V)\) 确实回到 SAT5。
这与把 q 截成单点后另造一个标量张量不同。

## 3. SAT6–SAT10：单轴场的精确公式

先令 \(q_i>0\)，并只开物理场 \(h_i\)。
零场翻转对称性给 \(E_0e^{h_i\sigma_i}=\cosh h_i\)：
每个原二次矩保持 A，每个原一次矩是
\(\tau\sqrt{q_j}G_{ji}\)，其中 \(\tau=\tanh h_i\)。
故 \(m=\tau v,\ \mathsf C=A-u vv^T\)，\(u=\tau^2\)。
若 i 留在补图，同一计算给 \(\tau v_C,A_C-u v_Cv_C^T\)；
若被删，则补图场消失，i 的 column 和均值均为零延拓。
这些分支同时包括重复标签 \(j=\ell\)、\(j=i\)。

分区函数的单场增量比在 i surviving 时分子分母都是 \(\cosh h_i\)，
在 i deleted 时分子为 1；所以 \(R_C^2=1-u\chi_C\) 恰成立。
用 \(b=v-v_C\) 直接展开原 mean-square 项：
\[
vv^T-v_Cv_C^T+2bb^T=vb^T+bv^T+bb^T=K_{C,i}.
\]
因此 \(H_C=B_C-uK_{C,i}\)。删除比较给 \(0\le b\le v\) 逐项；
\(\chi_C=1\) 时 \(v_C=0,b=v,K_{C,i}=3vv^T\)。
没有把 H 替换成 B，也没有把这个有限场恒等式解释成零时刻截断。

## 4. SAT11–SAT16：共同输出和原组件均值

令 \(\gamma=tq_i\)，保留其他输出为同一 \(\mathbb R^I\) 上的纯噪声。
一个 fair spin 的实际密度是
\(p=\varphi_I e^{-\gamma/2}\cosh(\sqrt\gamma\,y_i)>0\)。
i surviving 时补图的该边缘也为 fair spin，故 \(p_C^0=p\)；
i deleted 时信号为零，\(p_C^0=\varphi_I\)。
于是 \(R_C=e^{-\gamma\chi_C/2}p_C^0/p\)，并且
\[
pR_C^2R_D^2
=e^{-\gamma(\chi_C+\chi_D)}(p_C^0)^2(p_D^0)^2/p^3
=p(1-u)^{\chi_C+\chi_D}.
\]
这逐项核清 SAT11 的指数和第三逆密度幂。
C、D 共用一次实际输出；原 \(\Pi_0\) 与 \(g_k^{-1}\) 均保留。
SAT12 的 kernel 可有符号，只有完整和是 tensor square；
pair mass \(E(1-u)^{\chi_C+\chi_D}\) 没有被归一化成 1。
该质量在轴上不超过 1，并不能单独代替 H 的后续控制。

先做原 Q 均值，恒等展开
\[
2f_kE_Q[(1-u\chi_C)(B_C-uK_{C,i})]
=a-uT^{(i)}+u^2S^{(i)}
\]
给 SAT13–SAT14。
\(T-S=2f_kE_Q[\chi_CB_C+(1-\chi_C)K_{C,i}]\ge0\)，且 S 非负，
所以 SAT15 的逐项 \(0\le S\le T\) 有完整正权依据。
不存在对 arbitrary mark 的一般场曲率假设。

对 \(D(u)=u(T-uS)\)，\(0\le D\le uT\)，而 \(a\ge0\)；
因此 \(-2\langle a,D\rangle\le0\)、\(\|D\|^2\le u^2\|T\|^2\)，
恰给 SAT16。这里没有假定后验 \(-\kappa_4\) 仍逐项非负。
组件均值始终在平方里面，未用 \(E_Q\|B_C\|^2\) 替换其平方。

## 5. SAT17–SAT22、SAT1：四项 HS 与全时间常数

\(T^{(i)}\) 的四项必须都在原三标签 tensor 上支付。
第一项 \(2f_kE_Q\chi_CB_C\) 逐项不超过 a，所以范数至多 \(\|a\|\)。
两个交叉 rank 项分别有
\[
2f_kE_Q[v_jb_\ell]=v_j a_{k\ell i}/\sqrt{q_i},\qquad
2f_kE_Q[b_jv_\ell]=a_{kji}v_\ell/\sqrt{q_i}.
\]
对全部 k、j、\(\ell\) 求 HS 范数，每项恰为
\(\|Ae_i\|_2\,\|a_{\cdot\cdot i}\|_{\rm HS}/q_i\)。
最后一个 \(2f_kE_Q b_jb_\ell\) 用逐项 \(b_j\le v_j\) 先在同一原均值内比较，
被第一交叉项控制；这是正项比较，不是 Jensen。
三角不等式因此给
\[
\|T^{(i)}\|_{\rm HS}
\le\|a\|_{\rm HS}
+3\,\|Ae_i\|_2\|a_{\cdot\cdot i}\|_{\rm HS}/q_i.
\]
没有观察数、\(\sum_jq_j\)、trace、根下界或另一个 Gram 归一化的费用。

SAT19 的边缘确为 \(H=\gamma S+\sqrt\gamma Z\)，S fair。
令 \(\tau=\tanh H,u=\tau^2\)。偶函数的实际平均等于 \(E_+\)。
由 \(p_+=(1+\tau)p_{\rm fair}\) 和全体密度的偶性，
\(E_+[\tau\psi(u)]=E_+[u\psi(u)]\)。
Gaussian 分部积分给
\(\frac d{d\gamma}E_+f=E_+f'+\frac12E_+f''\)。
逐项求 \(f=\tanh^2,\tanh^4\) 的导数后用上述 Bayes 式，分别得到
\[
p_1'=E(1-u)^2,\qquad p_2'=6E[u(1-u)^2].
\]
有界导数允许在每个正 \(\gamma\) 微分并从零连续积分，
\(p_1(0)=p_2(0)=0\)，故 \(p_1\le\gamma,\ p_2\le3\gamma^2\)
在全部有限非负 \(\gamma\) 成立。
这正是已存在的 ALB26–ALB32 标量支付；本审重算其短证明，不另授新发现归属。

把 \(\gamma=tq_i\) 代入 SAT16 与 SAT18，分母只除以正 \(T_0=\|a\|^2\)，
\(q_i^2\) 精确抵消 rank 项中的 \(q_i^{-2}\)，得
\[
\mathcal R_i(t)\le1+3t^2(q_i+3\|Ae_i\|_2 r_i)^2,\qquad
r_i=\|a_{\cdot\cdot i}\|/\|a\|\le1.
\]
全部有序切片满足 \(\sum_i\|a_{\cdot\cdot i}\|^2=T_0\)，未漏 diagonal。
初始 A 是 PSD 协方差矩阵，故
\(q_i=A_{ii}\le\rho,\ \|Ae_i\|\le\rho,\ A^2\preceq\rho A\)；
最后一个顺序只用于 A，给 \(\|Ae_i\|^2\le\rho q_i\)。
逐次代入得 SAT22 以及 \(3(1+3)^2\rho^2=48\rho^2\)。
这确认 refined、\(\sqrt{\rho q_i}\) 和最终 48 三个层级，
对所有有限 \(t\ge0\) 有效，不需要观察时间 Taylor 收敛。

\(q_i=0\) 时物理场不动，直接 \(\mathcal R_i=1\)，不应用任何 \(q_i^{-1}\) 公式。
若 \(q_i>0,F_i=0\)，非负 source 与正耦合路径的正相关意味着 i 所在正耦合块没有 source；
该块与 source 块独立。活跃根的组件不含 i，且 \(B_Ce_i=0\)，
所以 \(\chi_C=0,K_{C,i}=0,T^{(i)}=S^{(i)}=0\)，同样得到 ratio 1。
这没有从该块的适配式推出全图谱帽，也未给 \(T_0=0\) 人为定义比值。

## 6. SAT23–SAT26：一般背景的精确 Bayes 四次式

有限背景与有限耦合使所有 spin 原子概率正，故 \(|\mu|<1\)。
给定 \(\sigma_i=\pm1\) 后其他 spins 的条件 law 不因新记录改变。
因此两个 \(\sigma_i\) 原子的 likelihood ratio 插值恰为
\(1+x(\sigma_i-\mu)\)，\(x=(\mu'-\mu)/(1-\mu^2)\)。
对真实条件输出平均，tower property 给 \(Ex=0\)。
这一步不引入任何新的 posterior current law。

对四个形式位置的辅助 field z，精确 moment generating functions 满足
\[
M_{\rm new}(z)=M_{\rm old}(z)
  [1+x\{m_i(z)-\mu\}],\qquad m_i(0)-\mu=0.
\]
取 log 后微分四次；每个 set partition 的系数是
\((-1)^{|\pi|-1}(|\pi|-1)!x^{|\pi|}\)，
\(\partial_Bm_i(0)=\kappa_{h^0}(\sigma_i,L_B)\)。
由此 SAT24 没有高阶 remainder，重复 physical labels 仍是四个有区别的位置。
完整 X 恰在一个 block 中，仍只展开一次。
partition 数为 \(1,7,6,1\)；
二块中的 \(1|3\) 与 \(2|2\) 分别为 4 和 3，
所以 SAT25 的系数 \(1,-1,2,-6\) 全部正确。

零场时五阶和三阶 cumulants 消失，\(L_i=\mathcal B_{3,i}=0\)；
\(x=\tanh h_i\) 后 SAT25 与 SAT14 是同一个多项式。
例如 \(S^{(i)}=6\mathcal B_{4,i}\) 可直接由
\(f_kQ_k(i\in C)=F_i v_k\) 和 \(\chi_C K_{C,i}=3\chi_Cvv^T\) 核对。
该 hitting 式来自原二次重复标签 RP 恒等式，所有 source 均保留。
一般背景没有这些 parity 消失，不能把 \(\mathcal B_2\) 的三阶乘积删去。

条件密度的 Gaussian 因子也按原完整输出空间计算：
i surviving 时 numerator 与 denominator 都有 \(e^{-\gamma/2}\)，
i deleted 时补图信号为零；
因此 \(R_C(h^0+\Delta h)/R_C(h^0)=e^{-\gamma\chi_C/2}p_C/p\)。
乘上两个原 old \(R_C(h^0)^2,R_D(h^0)^2\) 后，用同一输出平均，
余下恰是 SAT26 的 \(e^{-\gamma(\chi_C+\chi_D)}p_C^2p_D^2/p^3\)。
没有归一化掉 pair mass，也没有将两个 components 分配到两份独立记录。

## 7. SAT27–SAT29：标量矩与真实的一阶阻塞

把 \(\mu'=(\pi p_+-(1-\pi)p_-)/p_\mu\) 代回 x，确有
\(x=(p_+-p_-)/(2p_\mu)\)。
若 \(\pi\ge1/2\)，则
\[
E|x|^{2r}
=2^{-2r}\!\int\frac{|p_+-p_-|^{2r}}{p_\mu^{2r-1}}
\le\tfrac12 E_{p_+}(1-p_-/p_+)^{2r}.
\]
另一半 bias 用对称的 \(p_-\) 分支，得到同一界。
在 \(p_+\) 下 quotient 为 \(e^{-2\gamma-2\sqrt\gamma Z}\)，
其 j 次矩是 \(e^{2j(j-1)\gamma}\)；完整二项式展开给 SAT27。
\(\mathcal M_r\ge0\) 来自这个偶次幂积分，不靠有符号和的数值猜测。
r=1,2,3,4 提供 SAT28 所需二至八阶矩，全部有限 \(\gamma\ge0\) 有效，
常数不依赖 \(\mu\)。这里的 density lower bound 仅用于这个单个真实二值混合通道。

对 SAT25 的整个张量用 \(L^2(P;{\rm HS})\) 三角不等式，
分别出现 \(\sqrt{\mathcal M_1},\sqrt{\mathcal M_2},
2\sqrt{\mathcal M_3},6\sqrt{\mathcal M_4}\)，恰为 SAT28。
范数是在原 component 平均已经完成后取；未用组件 Jensen。
这些有限标量数不能自行支付 \(L_i,\mathcal B_{p,i}\) 相对原 \(T_0\) 的范数。

为核清 SAT29，无需以 raw noise 代 innovation：
\[
x=\frac{\tanh(\gamma\sigma_i+\sqrt\gamma Z)}
        {1+\mu\tanh(\gamma\sigma_i+\sqrt\gamma Z)},\qquad
\frac{|x|}{\sqrt\gamma}
\le\frac{1+|Z|}{1-|\mu|}\quad(0<\gamma\le1).
\]
固定有限背景下，Gaussian 支配及逐点收敛给
\(x/\sqrt\gamma\to Z\) 在每个固定有限 \(L^p\) 中成立。
所以 \(Ex^2/\gamma\to1\)，对所需整数 \(r=3,\ldots,8\)，
\(Ex^r/\gamma\to0\)，而 \(Ex=0\) 是精确的。
直接平方 SAT25，order \(x^2\) 的系数恰为
\[
\|L_i\|_{\rm HS}^2
-2\langle\kappa_{4,h^0},\mathcal B_{2,i}\rangle_{\rm HS},
\]
确认 SAT29 的正方差项、负 cross 系数和所有高项的消失。
这只用固定背景的支配，不虚称该支配常数对 \(|\mu|\uparrow1\) 一致。
正文所写 innovation martingale 方向与同一结果相符，未将独立 raw noise 误认作 innovation。

另作一个纯手算的审阅核对：单自旋 \(X=\sigma,q=w=1\)，
在有限背景 \(\mu=1/2\) 下，
\(\kappa_2=3/4,\kappa_3=-3/4,\kappa_4=-3/8,\kappa_5=15/4\)，
\(\mathcal B_2=4\kappa_2\kappa_4+3\kappa_3^2=9/16\)。
SAT29 给能量导数 \(927/64>0\)；当前能量为 \(9/64\)，
所以相对当前能量的一步比值为 \(1+103\gamma+o(\gamma)\)。
这直接验证不能在每个有偏 posterior 上原样重启零背景的 \(1+O(\gamma^2)\) 估计。
它不反驳 SAT 的零背景单轴定理，也不是原零背景同步全坐标预算的反例。
本手算只作本次边界核对，不另增加旧包或其他定理的审票。

## 8. 最终采用范围与保护

本票确认的是零背景单轴真实观测对**完整原张量**的全有限时间上界，
及一般固定背景下一步的精确多项式、显式 scalar 矩界和未付 tensor 接口。
若原实验只有一个非零观测坐标，单轴即为该实验本身；
一般多个坐标时，各轴上的结论不能直接相乘或重启为同步时钟定理。
特别没有将新的 Π 联合矩候选、CSH、MC9、一般 mark domination、
DSS 外部协方差界或 \(\kappa_6/\kappa_8\) 切片作为隐藏前提。

原完整三维非高斯共形全标度题目仍 OPEN。
同步实际 \(\Pi_0\) 的 common \(p^{-3}\)、当前高张量范数及其 original \(T_0\) 支付、
正时间传递和任何新的 scaling passage 均未由本稿解决。
ALB fair-channel 标量结果、RP 原组件/Gram/Hessian 公式及 MC/AC/MCC 的原边界保留原归属。
root 的 \(\chi_CB_C\) 直接范数支付和 \(\rho\) 常数反馈明确属于 SAT 作者贡献。

本次仅新建本审稿及其 sibling evidence。
SAT 三件、freeze 列出的 34 件旧输入和已亲读的 AGENTS/problem 共 39 个不同文件
初验全部一致；9 个 source 数学/身份输入绑定、2 个 freeze 绑定及 RP canonical+LF 关系准确。
旧程序和证书只计算身份，从未运行；没有数学程序、枚举、模拟或符号计算。
Python 仅由 uv run 执行行政 JSON/字节/LF/SHA/Git 核对；
遵守此前真实完整读取的 AGENTS 31 LF，未读 AGENTS2 正文，不写其他 unit 或远端。

最终交接前实际完整读回本审稿与证据，再重核三件冻结及上述 39 件保护身份。
两份新件的终态 B/LF/SHA/Git 由交接消息报告，避免自哈希循环；
正文/source/freeze 中形成时的待审、零票状态不反向改写。
