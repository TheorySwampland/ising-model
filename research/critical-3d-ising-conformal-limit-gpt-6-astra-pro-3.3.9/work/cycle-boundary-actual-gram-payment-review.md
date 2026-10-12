# CBG：小物理边界与原实际 Gram 质量的完整非作者审查

Ising 3.3.9；2026-10-12 UTC。指定审者：/root（Lacia）。实际数学作者：/root/repeated_sector_bounds。

**判定：PASS，限于下列精确有限模型和显式费用；0 必改、0 候选修补、0 blocker。** 本票覆盖冻结主稿 CBG1–26、全部未编号证明、来源、适用域和作者 freeze。它是一张新的完整非作者、非盲数学票。实际作者须亲读最终审票并另存接收；root 后续采用和发布不增加数学票。

## 1. 精确对象、个人阅读和角色

| 对象 | Bytes / LF / CR | SHA256 | Git blob |
| --- | --- | --- | --- |
| cycle-boundary-actual-gram-payment.md | 35,598 / 426 / 0 | ba2d3fe04566f29ca374e9cb37404d389b65c54330658861a29f5800c4f2f557 | bde1cdc0f940c7e8faa743e17df7ffb720faab12 |
| cycle-boundary-actual-gram-payment-author-freeze.json | 27,151 / 433 / 0 | ec048cc38b0f69fbdbea82b5ba2075c305bfc158fa49e7b4d2a9a323bd4c0d33 | 12a13c4d69cba17d07569886923696b58f473cab |

本人在作者最终冻结后实际全文读取主稿 1–215、216–426 LF，两个输出均完整；freeze 最初的合并输出受总长度截断，不计为完整阅读，随后以 1–150、151–300、301–433 重新亲读全部 433 LF。正文和 freeze 的冻结前后历史句保持原字节。本人另外逐件重算主稿及25个来源 descriptor 的 bytes、LF、CR、SHA256、Git blob，26件全部匹配；freeze 自身也另核与上表相符。该身份核查不冒充来源正文阅读。

CBG 形成期间 root 只给任务与范围、接收进度，没有提供 CBG 等式、构造、证明修补或计算。本次从冻结稿重建以下证明。本人此前对 OGM、TCP 等有已披露完整审查或采用角色，对不同路线 C4D 有作者角色；这些关系不构成 CBG 新形成，也不被说成与全部祖先无关。作者自己的回读、另一 agent 的 CM 来源定位及 root 的状态读取均不是本票之外的独审。

本轮直接访问的外部数学来源是 Ding–Song–Sun，A New Correlation Inequality for Ising models with external fields，官方 https://arxiv.org/html/2107.09243v3 。本人实际核对模型与 pinning 约定、Theorem 1.1、Corollary 1.3、Remarks 1.2/1.4 的渲染行48–81；页面版本标识为 arXiv:2107.09243v3。采用的是有限任意实场 covariance 不超过自由零场相关的已知定理。没有声称新审整篇外部证明或其后续应用，更没有从该定理直接推出任意完整电流组件支配。

## 2. CBG1–6：完整原有限对象和实际密度

原图有限、自由零场、二值自旋、所有非负有限耦合保留。源 \(w_x\ge0\) 完整，观察率 \(q_i\ge0\) 固定，\(s_i=\sqrt{q_i}\sigma_i\)，
\[
 F_k=\sum_xw_xG_0(x,k),\quad f_k=\sqrt{q_k}F_k,\quad
 A_{ij}=\sqrt{q_iq_j}G_0(i,j),\quad \rho=\|A\|_{\rm op}.
\]
应用中的逐项适配 \(q_kF_k\le w_k\) 与完整谱条件 \(\rho\le1\) 是分别明确的假设。固定删除集合的概率估计本身只使用真实 \(\rho\)，不需要为证明它更改源或率；源自由独立块也没有被一个不适用的 Schur 论证无声丢掉。

原 \(Q_k\) 对完整的 sourced-plus-vacuum 联合根组件求和，混合权仍为 \(w_xG_0(x,k)/F_k\)。零两点通道不造比值；\(x=k\) 时 parity source 取消、物理根 mark 保留。内部正偶数边、全部支路、两份补域 vacuum partition 和重复观察指标均在原定义内。

令 \(B_C=A-\widetilde A_{V\setminus C}\)，全部矩阵和张量索引有序。GKS 给出逐项非负性，不需要声称 \(B_C\) 为 PSD。RP 的既有初始四累积量恒等式准确给
\[
 T_0=4\sum_kf_k^2\|E_{Q_k}B_C\|_{\rm HS}^2,\qquad
 \Pi_0(k,C,D)=\frac{4f_k^2Q_k(C)Q_k(D)
 \langle B_C,B_D\rangle_{\rm HS}}{T_0}.
\]
只有一次 Gram 内积，均值保留在平方内部。主动根有 \(q_k>0,F_k>0\)，原组件均含 \(k\)，故 \(g(C,D)\ge q_k^2>0\)，且 \(a_{kkk}=2q_kf_k>0\)。无主动根时初始张量通道为零，不形成 \(\Pi_0\) 或 \(\mathcal L\)。零率 fiber 保留为零。

真实过程始终是一个原自旋样本产生的
\[
 z_t=t s+W_t,\quad h_i(t)=\sqrt{q_i}z_i(t),\quad
 Y_i(t)=z_i(t)/\sqrt t .
\]
\(t>0\) 时这与原 \(Y_i=\sqrt{tq_i}\sigma_i+Z_i\) 完全相同；零率坐标是纯噪声，物理场仍为零。\(t=0\) 的结论直接由归一化 partition 和连续性给出。

\(\zeta_U(z)=E_{U,0}\exp(\sum_{i\in U}\sqrt{q_i}z_i\sigma_i)\) 是各自自由零场归一化；\(R_C=\zeta_{V\setminus C}/\zeta_V\)。同一实际输出密度及同空间删除密度给
\[
 N_{CD}(t)=E_{P_t}[R_C^2R_D^2]
 =e^{-t(M_C+M_D)}
   \int\frac{(p^0_{C,t})^2(p^0_{D,t})^2}{p_t^3}.
\]
指数、三次逆密度以及 \(C\cap D\) 的重复费用都正确；没有把两个组件换成独立输出。物理边界 \(B=\{b\in V\setminus C:\exists c\in C,\ J_{bc}>0\}\) 计真实正耦合邻接点，包括 \(q_b=0\) 的点。以下 \(r=|B|\) 无需最小正率。

## 3. CBG7–11：任意场、零率 pin 与条件均值

### 3.1 真实加权 covariance 谱界

任意诱导子图 \(H\)、任意有限实场中，有限 FKG 与 DSS 给
\(0\le\operatorname{Cov}_{H,h}(\sigma_i,\sigma_j)\le G_{H,0}(i,j)\)；
自由零场 GKS 再给 \(G_{H,0}\le G_{V,0}\) 于共同坐标。把删去和已固定的坐标按需要补零，任意实向量 \(v\) 满足
\[
 v^{\mathsf T}\operatorname{Cov}_{H,h}(s)v
 \le |v|^{\mathsf T}A|v|
 \le \rho\|v\|^2 .
\]
左侧 covariance 自身为 PSD，因此这给真正的谱上界。步骤用的是逐项非负上界与绝对值 Rayleigh 商，没有假定删域后的 posterior covariance 在 Loewner 次序上小于原 posterior covariance。

### 3.2 单个物理 pin 的范数支付

零场 \(H\) 中取 \(b\in H\)，定义 \(v_i=\sqrt{q_i}G_{H,0}(i,b)\)。自旋 \(\sigma_b\) 方差为1，随机向量 \(s-v\sigma_b\) 的 covariance 为 \(A_H-vv^{\mathsf T}\succeq0\)，故
\(\|v\|^2\le\|A_H\|_{\rm op}\le\rho\)。该论证从未除以 \(q_b\)，所以 \(q_b=0\) 仍成立。

对于固定其余有限场的模型，可以唯一调节有限 \(h_b\) 使 \(\sigma_b\) 正负各半；其他自旋在 \(\sigma_b=\pm1\) 下的条件均值不依赖这个调节。平衡模型准确有
\[
 \frac{m_i^+-m_i^-}{2}
 =\operatorname{Cov}_{h_{\rm bal}}(\sigma_i,\sigma_b)
 \in[0,G_{H,0}(i,b)].
\]
\(i=b\) 时左侧为1，亦包含在式内。于是加权条件均值之差不超过 \(2\sqrt\rho\)。若已有其他 pins，将其从图中删去并加上相应有限场；同一论证依然成立。固定不动的 pins 在两均值之差中为零，正在翻转的 pin 仍显式包含。

### 3.3 多 pin 和非中心条件模型

逐个翻转至多 \(r\) 个边界 spins，得到所有实际 \(z\) 下
\[
 \|m_\eta(z)-m_\xi(z)\|\le2r\sqrt\rho .
\]
比较的是同一诱导图、同一当前外场的两种边界条件，不把实际场居中。零输出处原零场 spin flip 给 \(m_{-\eta}(0)=-m_\eta(0)\)，因而
\(\|m_\eta(0)\|\le r\sqrt\rho\)。投影到 \(C\) 或 \(D=V\setminus C\) 不增范数；pins 所在坐标也没有省略。

每个条件先验通常有非零均值 \(u\)。其任意有限 tilt 的 log-partition Hessian 就是上面受 \(\rho\) 控制的真实 covariance。沿线积分得
\[
 E e^{a\cdot s}\le \exp(a\cdot u+\rho\|a\|^2/2).
\]
主稿保留 \(a\cdot u\)，没有把条件模型误记为零场或中心模型。这个有限 sub-Gaussian 估计对任意实 \(a\) 有效，随后用于大小随 \(t\) 变化的向量也合法。CBG7–11 及所有固定、全删、空删和零率边界通过。

## 4. CBG12–14：两套原边界混合与同一实际分解

设 \(D=V\setminus C\)。原全图先验中 \(\sigma_B=\eta\) 的概率为 \(\alpha_\eta\)，自由补域先验中的相应概率为 \(\beta_\xi\)。每个都是原模型的正概率，分别和为1；两者一般不同，不比较它们的最小值或相互比值。

给定 \(\sigma_B=\eta\) 后，原跨域相互作用的全部补域端点已经固定。条件全图精确分解为 \(C\) 上带边界场的模型与 \(D\) 上固定 \(B\) 的模型的乘积。后者等于自由补域模型再条件于同一 \(\eta\)：来自 \(C\) 的归一化只改变边界混合概率，给定边界后不再改变 \(D\) 的条件律。由此
\[
 \zeta_V=\sum_\eta\alpha_\eta\zeta_C^\eta\zeta_D^\eta,
 \qquad
 \zeta_D=\sum_\xi\beta_\xi\zeta_D^\xi .
\]
\(B\) 只属于 \(D\)，其固定坐标指数在两个条件 partition 中没有重复放置；每个条件 partition 都以自身概率先验归一化。

对 \(p\ge1\)，分别对正数使用 \(x^p\) 和 \(x^{-p}\) 的凸性，方向给
\[
 R_C^p\le\sum_{\xi,\eta}\beta_\xi\alpha_\eta
 \left(\frac{\zeta_D^\xi}{\zeta_D^\eta\zeta_C^\eta}\right)^p.
\]
这里是两次加权 Jensen，交叉产生的权仍准确求和为1，不出现 \(2^{|B|}\)、\(1/\min\alpha\) 或 \(1/\min\beta\)。

再对原真实信号的 \(\sigma_B=\nu\) 条件化，同一实际输出精确为
\(P_t=\sum_\nu\alpha_\nu P_{C,t}^\nu\otimes P_{D,t}^\nu\)。
这不是改先验；独立性只在给定该真实边界的条件下使用。Jensen 给
\(\zeta_C^\eta(z_C)\ge e^{u_\eta\cdot z_C}\)，其中 \(u_\eta=m_C^\eta(0)\)。于是所需原期望被以下三重原概率平均控制：
\[
 \sum_{\xi,\eta,\nu}\beta_\xi\alpha_\eta\alpha_\nu
 E_{P_{D,t}^\nu}\!\left(\frac{\zeta_D^\xi}{\zeta_D^\eta}\right)^p
 E_{P_{C,t}^\nu}e^{-p u_\eta\cdot z_C}.
\]
混合权总和确为1。这一步保留实际条件信号项，下一节才分别支付两个条件因子。

## 5. CBG15–18：条件实际 innovation 和完整矩常数

### 5.1 同一补域上的 likelihood ratio

所有 \(D\) 条件信号都满足确定恒等式
\(\|s_D\|^2=\sum_{i\in D}q_i\)，包括已经固定的坐标。因而其真实 \(z_t\) 密度为
\[
 p_{\eta,t}(z)=\varphi_{t,D}(z)
 e^{-t\sum_Dq_i/2}\zeta_D^\eta(z),\qquad
 \ell_{\xi\eta,t}(z)=p_{\xi,t}(z)/p_{\eta,t}(z)
                  =\zeta_D^\xi(z)/\zeta_D^\eta(z).
\]
未条件全图不能直接作此替换；主稿只在已经正确分解的同一 \(D\) 条件律之间使用它。

真实条件 \(\nu\) 的观察过滤下
\[
 W_t^\nu=z_t-\int_0^t m_\nu(z_s)\,ds
\]
是 Brownian innovation。有限有界信号保证其为连续平方可积 martingale，二次变差为 \(tI\)；原路径后验的密度为
\(\exp(s\cdot z_t-t\|s\|^2/2)\)，确定信号范数使后验均值只依赖当前 \(z_t\)。这证明所用 drift 正是 \(m_\nu(z_t)\)，而不是把 planted Brownian noise 在观察过滤中继续当成 Brownian。

设 \(\Delta=m_\xi-m_\eta,\ d=m_\nu-m_\eta\)。所有均值在当前同一 \(z_t\) 处取值，且 \(\|\Delta\|,\|d\|\le2r\sqrt\rho\)。log-partition 的空间 Laplacian 差为
\(-\|m_\xi\|^2+\|m_\eta\|^2\)，Itô 精确给
\[
 d\log\ell=\Delta\cdot dW^\nu+
      \bigl(\Delta\cdot d-\tfrac12\|\Delta\|^2\bigr)\,dt .
\]
\(p\) 次幂的补偿 drift 是
\(p\Delta\cdot d+\tfrac12p(p-1)\|\Delta\|^2\)，被
\(2p(p+1)r^2\rho\) 控制。指数 martingale 的二次变差有确定上界
\(4p^2r^2\rho t\)，有限 \(t\) 下 Novikov 条件直接成立，期望恰为1。因此
\[
 E_{P_{D,t}^\nu}\ell_{\xi\eta,t}^p
 \le e^{2p(p+1)r^2\rho t}.
\]
所有信号数和率有限，积分、Itô 和条件期望都在这一个有限实例内完成；没有交换无限记录或尺度极限。

### 5.2 被删部分保留真实信号产生的二次时间项

在 \(C\) 条件 \(\nu\) 的真实律下 \(z_C=t s_C+W_C(t)\)，噪声与条件信号独立。先准确积分 Gaussian 噪声，再用以真实 \(u_\nu\) 为均值的 CBG11：
\[
 \begin{split}
 E_{P_{C,t}^\nu}e^{-p u_\eta\cdot z_C}
 &\le
 \exp\!\left[-pt\,u_\eta\cdot u_\nu+
 \frac{p^2t}{2}\|u_\eta\|^2+
 \frac{\rho p^2t^2}{2}\|u_\eta\|^2\right]\\
 &\le
 \exp\!\left[r^2\{(p+p^2/2)\rho t+
                    (p^2/2)\rho^2t^2\}\right].
 \end{split}
\]
这里 \(u_\eta\cdot u_\nu\) 可以为负，故用绝对值范数上界；不能删除它。第一正项来自噪声、最后项来自条件信号，\(t\) 与 \(t^2\) 都正确保留。主稿没有将条件实际输出替换成纯 Gaussian 输出。

## 6. CBG19–24：一般边界费用和所有有限简单环

把上述两因子相乘，再求和权重1，固定任意 \(C\) 有
\[
 E_{P_t}R_C^p\le
 \exp\!\left[r(C)^2\{(5p^2/2+3p)\rho t+
                         (p^2/2)\rho^2t^2\}\right],
 \quad p\ge1,\quad 0\le t<\infty .
\]
\(p=1\) 的 numerator Jensen 可取等号，其余步骤仍成立。若 \(r=0\)，跨边为零，原零场 \(\zeta_C\ge1\) 直接给 \(R_C\le1\)，与右端1一致；\(C=\varnothing,V\) 均覆盖。若 \(\rho=0\)，因 \(A_{ii}=q_i\) 所有率为零，\(\zeta_U=1\)，固定集合结论是恒等；不因此造一个不存在的归一化 Gram。

在同一个 \(P_t\) 下 Cauchy–Schwarz 给
\[
 N_{CD}(t)\le
 [E R_C^4\,E R_D^4]^{1/2}
 \le e^{(26\rho t+4\rho^2t^2)(r(C)^2+r(D)^2)}.
\]
\(p=4\) 的常数是 \(52\rho t+8\rho^2t^2\)，再开方得26和4。按原 \(\Pi_0\) 求和，没有改变密度或 Gram 权，得到一般图上准确的剩余费用
\[
 \boxed{\quad
 \mathcal L(t)\le E_{\Pi_0}
 e^{(26\rho t+4\rho^2t^2)(r(C)^2+r(D)^2)} .
 \quad}
\]
这是有限实物理边界费用的支付接口；没有证明其在三维临界族上一致有界。

有限简单环上的正支持联合根组件是连接集。适当的真子集就是环上的连续段，补域正耦合邻接点至多两个；全环边界为零，单点和环长3也包括在内。零边只能减少实际边界或断成路径，不增加边界数。因此每对原组件 \(r(C)^2+r(D)^2\le8\)，从而
\[
 N_{CD}(t),\ \mathcal L(t)
 \le e^{208\rho t+32\rho^2t^2}.
\]
任意非负源、原率和完整 active/inactive 规则均保留。此固定正时间界与环长、耦合大小、总观察率和 source 比值无关，只通过真实 \(\rho\) 表达。相同理由包括最大度至多2的有限图的不交并。旧森林结果在其范围内仍是更强的全部时间点态 \(\mathcal L\le1\)。

\(\rho\le1,\ t\le1/512\) 时指数至多
\[
 208/512+32/512^2=3329/8192<1/2<\log2 .
\]
最后不等式例如由 \(\log2=\int_1^2x^{-1}dx>1/2\) 直接得。因此主稿选定 \(t_0=1/512,C_0=2\) 合法，包含零时刻。它没有推出 \(\mathcal L'\le0\)、单 pair \(\le1\)、mark 支配或 MC 的质量–旋度号。

## 7. CBG25–26：原适配整环例和未被隐藏的旧费用

固定 \(a=\tanh J\in(0,1)\)，取均匀正耦合简单环 \(n\ge3\)、完整 \(w_i=1\)。常见高温环展开只存在空图及整环两个偶子图；有两端点时为两条弧，故
\[
 G_n(0,d)=\frac{a^d+a^{n-d}}{1+a^n},\qquad
 \chi_n=\sum_dG_n(0,d)
 =\frac{1+a}{1-a}\frac{1-a^n}{1+a^n}.
\]
\(d=0\) 得1；求和包括所有 \(n\) 个点，\(n=3\) 无特殊丢项。公式是已知的有限环相关，不是本文另造的相关定理。

保留最初就指定的 canonical 率 \(q_n=1/\chi_n\)，准确有 \(q_iF_i=w_i\)、所有 \(A\) 行和为1。非负对称矩阵的常向量特征值为1，最大谱半径不超过最大行和，故真实 \(\rho=1\)。同时
\(q_n\ge q_\infty=(1-a)/(1+a)>0\)，
\[
 G_n(0,1)-a
 =\frac{a^{n-1}(1-a^2)}{1+a^n}>0 .
\]
于是
\[
 \sum_iq_i\ge n q_\infty,\qquad
 S_{\rm off}=\sum_{i\ne j}q_iq_jG_{ij}^2
 \ge2n q_\infty^2a^2\longrightarrow\infty .
\]
\(2n\) 是全部有向近邻边数，三角形亦恰为6。它证明新环界不依赖一致总率或旧 \(S_{\rm off}\) 费用，并且所有有限实例已经满足原适配；没有先取极限再重调率。

这个例子不是原三维临界源的反例，也不是一般图 joint Gram 上界。KH 的星图和本 unit APM 的障碍有可增长的物理边界，不与这里的 \(r\le2\) 结论冲突。CBG 没有消除那些障碍或将它们重算为新发现。

## 8. 来源去重、真实读深和适用域

| 来源链 | 本人实际阅读与身份核查 | 本票采用或比较 |
| --- | --- | --- |
| RP、GL | 复用本人此前 TCP 审查中实际全文的 RP 266 LF／review 217 LF、GL 330 LF／review 157 LF；本轮再核 freeze 中4件的精确身份 | 原 source/current/固定 tensor/实际 \(p^{-3}\) 接口；森林的旧强结论 |
| FCM | 复用本人此前 OGM 来源采用中实际全文主稿499 LF、review286 LF、acceptance60 LF；本轮身份再核、仅作范围定位 | 旧一般谱充分条件、等全源且最大连接块大小有界时的正时间区间；不采用其未付一般号 |
| FC47 | 本轮主稿只亲读1–39、506–604／604 LF；review只亲读1–41、400–442／442 LF；实际 acceptance64／64 LF全文；三件身份匹配 | 已有四环和单割点小块的更强全时点态结论以及显式排除长度至少5环的范围；不是 CBG 主证明前提 |
| OGM、TCP | 复用本人各自此前完整非作者审查、全文实际接收采用；此次 freeze 中6件重新核身份 | 本 unit 旧 \(S_{\rm off}\) 支付与精确隐藏两终端投影；均不重计 |
| KH、APM v3 | 本轮只核 freeze 指定5件身份及主稿所写比较边界，相关旧完整阅读依原保存记录；不添加本轮新全文声明 | 星图障碍归属与边界增长的兼容性；不是 CBG 正证明前提 |
| CM | 本轮只完整读取 CBG freeze 中其来源定位和作者读深；没有把作者的主稿1–140或 review1–95复制成本人正文阅读 | 仅知道该比较对象和冻结源边界；其系数正文不作本票前提 |
| DSS | 本轮官方模型、pin、定理／corollary 和非单调性说明48–81实际访问阅读；未新审整篇论文 | 明确外部有限任意实场 covariance 输入 |

此前一个覆盖多文件的 rg 定位输出发生截断；它不算正文全文或新的完整先行审查。FC47 后续明确分段返回的范围才记作当前读取。来源作者的完整读深、其源路径定位、本人当前局部采用和已经存在的独审是四种不同事实；本票没有把任一项转为另一项。以上只在已读、已核材料之间作去重，不声称全球优先性或覆盖同时发展中的全部平等 unit。

CBG 正证明新核的是任意场多 pin 的范数估计、原边界混合、真实条件 likelihood 矩及其原 Gram 应用。其陈述比“每个固定环长存在常数”强，因为常数对所有有限环长一致；在旧森林或四环小块范围内则保留旧点态支配的更强地位。主稿没有以新较弱矩界替代或撤销旧 fixed-\(R\) passage。

固定矩阵 \(B_C\) 与目标 moving 矩阵仍然不同：
\[
 H_C(h)=\operatorname{Cov}_h(s)-
  \widetilde{\operatorname{Cov}}_{V\setminus C,h}(s)-2d_C(h)d_C(h)^{\mathsf T}.
\]
本票未从 \(\mathcal L\) 的支付推出原 \(E_{Q_k}[R_C^2H_C]\) 的完整相对第四张量预算。任意乘权费用、一般图上的 mark 支配和 MC 导数号也不由一个 \(\mathcal L\) 矩上界自动给出。

三维格点组件的外部边界没有两个点的统一上界；局部四环相交于边，不能据此取得 CBG22 的假设。原 Gaussian 全源、原率下的指数边界费用、正时间完整 moving tensor、固定正原 spin 非 Gaussian 振幅，以及全实尺度无子序列的共形极限均仍未支付。旧有限／固定-\(R\) 结果的已有适用域不被这一新有限结论的边界撤销。原始问题保持 **OPEN**。

## 9. 覆盖与交接

| 冻结范围 | 核查结论 |
| --- | --- |
| CBG1–6 | 原有限模型、全源原率、完整 current、一次 Gram 权、同输出密度和物理边界，全部通过 |
| CBG7–11 | DSS/GKS/FKG 的准确使用、零率 pin、余 covariance、逐 pin 望远镜、非零条件均值及所有 tilt，全部通过 |
| CBG12–14 | 两套真实概率、条件分解、两次 Jensen 方向、第三套实际条件混合和不变归一化，全部通过 |
| CBG15–18 | 同范数真实密度、观察 innovation、完整 Itô drift、指数 martingale、原信号及噪声常数，全部通过 |
| CBG19–21 | 任意有限集合的全部 \(p\ge1,t\ge0\)、同输出 Cauchy–Schwarz、原 \(\Pi_0\) 指数边界费，全部通过 |
| CBG22–24 | 任意长有限简单环、连接组件边界数、原 adapted 应用及统一 \(t_0,C_0\)，全部通过 |
| CBG25–26 | 全有序环相关和源、真实 \(\rho=1\)、原率总和及 \(S_{\rm off}\) 增长，全部通过 |
| 全部未编号段和 freeze | 零边／零率／无主动根、空全删除、实际 law、旧来源、角色、历史和原 OPEN 范围，全部通过 |

所有数学复核均为上述解析推导。Python 仅以 uv run --no-project python 读取文本、解析 JSON、比较 bytes/LF/CR/SHA256/Git blob；本票没有运行数学枚举、模拟、数值积分、CAS 或 received checker。唯一新增审查写入为本文件及另存的身份／实际自读行政记录；未修补任何已冻结主稿、来源、其他 unit 或远端对象。

**最终数学判定：CBG-author-v1 完整 PASS，0 必改、0 修补、0 blocker；恰一张新 CBG 非作者、非盲票。** 本票写完后须由本人实际全文自读并重新核对输入身份，最终身份在交接中另给，避免自引用。作者随后对该确切最终票的真实全文接收独立保存；尚未发生的接收、提交和远端读回不由本票预先宣告。

