# B30 完整非作者独审：有限删边接口与完整外部熵

Unit **Ising 3.3.8**。审查者：**/root/b18_report**。
日期：2026-10-12 UTC。

**整稿结论：PASS，必修修改 0。**
本票覆盖唯一冻结主稿全部 755 LF，IE1–IE35，
以及所有未编号的证明、原概率法、来源、限序、量词和不推出项。
我没有参与 IE 的形成、构造、预冻结证明或修复；
先在冻结后全文读取，再独立重建下述各步。
这是 IE 的一份完整非作者独审，不增加 NG、LE、EP 或其他来源的审票。
原始非 Gaussian 共形标度极限问题仍 **OPEN**。

## 1. 冻结对象、完整阅读与角色

| 对象 | 确切身份 |
|---|---|
| [IE 主稿](../work/interface-completed-entropy-batch-30.md) | 755 LF / 33,411 bytes / 0 CR；其他异常 C0 为 0 |
| 主稿 SHA256 | 23bf9db178b92f4bdcf54494f72b4ec15ac166bd6b7dbcff733996d43dd4e39f |
| 主稿 Git blob | 73e74c393f9bb9c5ff1ee53728f11a49ed47e088 |
| [交审形成记录](formation-interface-completed-entropy-batch-30.md) | 196 LF / 10,136 bytes / 0 CR；其他异常 C0 为 0 |
| 形成 SHA256 | 79d30f245a335b9b2dd5596bf08f3408a4b4917c107334fb13402cb33c3f01aa |
| 形成 Git blob | e528518fe3d038c5f57fcc5c16ab19efe157a886 |

我完整读取主稿连续 LF1–255、LF256–510、LF511–755，
并完整读取形成记录 LF1–196；四次返回均完整，无截断缺口。
随后直接重算 bytes、LF、CR、C0、SHA256 和 Git blob，
主稿及形成身份均与交审信息吻合，IE1–IE35 标签各一次、顺序正确。
没有修改两份冻结文本，也没有把作者未来的接受提前记为完成。

唯一新证明作者是 /root/remote_intake。
形成记录明确：作者先提出完整接口通道、任意 retained plaquette 边的
局部差、界面覆盖与 packing，再独立补齐原平均、截断尾和等周论证。
Root 收到具体候选后选定批次并要求完整范围核验，没有提供构造或证明步骤。
我收到完整冻结任务前也未提供 IE 步骤或修复。
原有 NG 与 LE 的作者、独审及接受身份仍各自独立。

本次完整独审使用的新增直接来源阅读是 NG1–450 与 LE250–525。
两段均完整显示；它们是在我此前已完整读过 NG732/审稿305、
LE691/审稿466 的基础上针对本稿前件重新核对。
我的全部实际来源范围在第 9 节列出，不继承作者或其他审查者的阅读。

## 2. IE1–IE8：对象与原实验没有改变

原模型是整个 \(\mathbb Z^3\) 上零场、单位最近邻耦合的临界自由态。
全部有限删边模型都保留顶点，特别是删完 star 后留下的孤立顶点。
令 \(F=E\setminus K\)，其中 \(K\) 是任意有限边集。
\(\psi_K\) 是 fresh 原 FK 法限制到 \(F\) 的边际；
\(\phi_K\) 是 fresh 真正删去全 \(K\) 的自由 FK 法。
完整比较只包含外部 fresh 坐标，未加入上法的 fresh \(K\) 位。

接口定义
\[
 \mathcal A=\{v:\deg_K(v)>0\},\quad
 \mathcal I=\{v:\deg_K(v)=6\},\quad
 \mathcal B=\{v:0<\deg_K(v)<6\}
\]
给 \(\mathcal A=\mathcal I\sqcup\mathcal B\)，且三者有限。
这里 \(b=|\mathcal B|\) 是部分删边顶点数，
与 AG/BH 中名称相似的 cavity 量 \(B_K\) 不同。
每个 \(\mathcal I\) 顶点没有任何 incident 外部边；
每条 \(K\) 边的两个端点都在 \(\mathcal A\)。
这些事实正是后续边界通道能够关闭的原因。

主稿保留
\[
 g_N(x)=e^{-|x|_2^2/N^2},\quad
 A_N^2=\sum_{x,y}g_N(x)g_N(y)G_c(y-x),\quad w_N=g_N/A_N.
\]
固定实 \(N\ge4\) 时，可和 Gaussian 与 \(0\le G_c\le1\) 使和有限；
对角正项保证 \(A_N>0\)。没有将真实 \(A_N\) 替换为纯幂。
原历史仍为
\[
 \nu_N(x,y,h)=A_N^{-2}g_N(x)g_N(y)G_c(y-x)\pi_{x,y}(h).
\]
原 neighbor order、全部零查询、source-parity 的真实分支和对角空历史均保留。
HC 完成输入仅保证逐原源对的可数终止概率分割及 \(K_h\) 几乎处处有限，
没有附带历史长度矩、源分离或自避前提。

给定 \(h,\theta\)，同一 predictable rule 在 \(\psi_{K_h}\) 与
\(\phi_{K_h}\) 中选择外部 fresh 边。完整标签、位及原独立 seed 保留，
前缀熵取上法到下法方向并在原 \(\nu_N\otimes\rho\) 下平均。
把上法 fresh \(K\) 位同下法强制闭位比较、隐藏 seed 或历史、
丢标签或在两法中改规则，均是本稿明确排除的不同实验。
IE6–IE8 的全部定义支持开篇 IE1–IE4 的指定对象。

## 3. IE9–IE16：全接口自旋条件下的真实共同通道

### 3.1 完全删空的内部顶点可以精确积分

先选包含 \(\mathcal A\) 及全部 incident edges 的自由盒。
下法中 \(\mathcal I\) 的自旋为独立公平号，与其余自旋和全部 \(F\) 位独立。
令 \(O=\Lambda\setminus\mathcal I\)。恢复 \(K\) 的 Ising 权重后，
对这些公平号求和恰留下
\[
 W_K(\eta)=2^{-|\mathcal I|}
 \sum_{\tau\in\{-1,1\}^{\mathcal I}}
 \exp\!\left(\beta\sum_{\{u,v\}\in K}s_us_v\right),
 \quad s_{\mathcal I}=\tau,\ s_{\mathcal B}=\eta .
\]
因子 \(2^{-|\mathcal I|}\) 来自下法独立公平内部号；
\(K\) 中两端都在接口的边也在指数内，未遗漏任何恢复相互作用。
所有 \(K\) 端点只在 \(\mathcal I\cup\mathcal B\)，
所以该有限正函数没有额外的外部自旋依赖。
空 \(\mathcal I\) 时有限和为一项，空 \(K\) 时 \(W_K=1\)。

给定全自旋，\(F\) 边的 Edwards–Sokal kernel 在两模型中完全相同。
上法先对 fresh \(K\) 位求和、再积分内部号，得到同一变量
\((\sigma_O,\omega_F)\) 上的真实联合密度
\[
 \frac{dP_\Lambda}{dQ_\Lambda}
       =\frac{W_K(\sigma_{\mathcal B})}{E_{Q_\Lambda}W_K}.
\]
这包含所有外部 FK 位，并非只对一个自旋期望成立。
密度只依赖 \(\sigma_{\mathcal B}\)，因此固定任意完整接口赋值后，
其余外部自旋及 FK 位的条件法相同。
记这个 FK channel 为 \(\mathscr K_{\Lambda,K}\)，便有
\[
 P_\Lambda^F=P_{\mathcal B}\mathscr K_{\Lambda,K},\qquad
 Q_\Lambda^F=Q_{\mathcal B}\mathscr K_{\Lambda,K}.
\]
共同的是条件 channel；两个接口先验 \(P_{\mathcal B},Q_{\mathcal B}\)
通常不同。主稿没有据此声称前缀后的两种后验相同，
也没有调用常数为一的跨法后验范数比较。

### 3.2 每个接口原子都付了实际概率

任意下法顶点在给定其余自旋后，局部场绝对值至多 \(6\beta\)。
无论指定正号或负号，其条件概率至少
\[
 q_\beta=\frac1{1+e^{12\beta}}>0.
\]
这个界不依赖其余自旋的符号；继续平均未指定自旋仍保留它。
依次给接口各点指定符号，每个先前事件由归纳有正概率，
条件概率相乘给 \(Q_{\mathcal B}(\eta)\ge q_\beta^b\)。
这里没有接口自旋独立性。接口的实际下法度数可能更小，使用六只是安全上界。

共同 channel 的熵收缩或联合熵链式法则给
\[
 D(P_\Lambda^F\Vert Q_\Lambda^F)
 \le D(P_{\mathcal B}\Vert Q_{\mathcal B})
 \le-\sum_\eta P_{\mathcal B}(\eta)\log Q_{\mathcal B}(\eta)
 \le b\log(1/q_\beta)=c_+b .
\]
被去掉的 \(\sum P\log P\) 非正。
指数小原子概率先在固定 \(K\) 的对数内支付，
没有把随机指数费用替换成未证明的平均。

### 3.3 传到完整无限外部法

固定 \(K\) 的 \(W_K\) 有限、正、有界并只依赖有限接口自旋。
有限自由自旋极限因此保留所有有限自旋 cylinder 上的密度；
共同 ES kernel 再把它传给每个有限外部 FK cylinder。
接口所有原子仍至少 \(q_\beta^b\)，上述密度没有退化分母。
可数 product cylinder 确定整个外部法。

令
\[
 \ell_K(\eta)=\frac{P_{\mathcal B}(\eta)}{Q_{\mathcal B}(\eta)}
 =\frac{W_K(\eta)}{E_{Q_{\mathcal B}}W_K},\qquad
 r_K=E_{\mathrm{lower\ ES}}[\ell_K(\sigma_{\mathcal B})\mid\omega_F].
\]
则 \(d\psi_K/d\phi_K=r_K\) 在完整外部 sigma-field 上成立，
并且
\[
 0<\min_\eta\ell_K(\eta)\le r_K
 \le\max_\eta\ell_K(\eta)\le q_\beta^{-b}.
\]
下界只需在固定 \(K\) 为正；上界由 \(P_{\mathcal B}(\eta)\le1\)
与已付的 \(Q_{\mathcal B}(\eta)\) 得出。
两种无限外部法等价，完整外部熵至多 \(c_+b\)。
这是对全法的 density/channel 论证，
无需把某个未经验证的局部熵族的上极限认作完整熵。

此前 LE22–LE24 的完整有限积 ES 证明另给
\(d_\infty(K)\le |K|\log(1+t)\)。
保留二者的最小值正确，完成 IE1 的上半部。
IE9–IE16 全部通过。

## 4. IE17–IE21：混合 plaquette 的任一 retained 边

取一个同时含 \(g\in K\) 和 \(f\notin K\) 的单位 plaquette，
\(g,f\) 只需不同，可以相邻。前缀没有查询任何 incident 于四角的边。
有限自由盒包含 \(K\) 与四角整个 stars。
在共同固定前缀下，引入仅删 \(g\) 的比较法 \(Q^g\)。
固定闭边等同删除、固定开边等同收缩，其他耦合仍有原顺序，
故 \(r_f\le r_f^g\le s_f\)。前缀不含 \(K\) 位。
这个中间模型只用于比较，不替换真实下法或原历史。

令 \(X=\omega_f\)，\(I\) 为 \(g\) 端点在删 \(g\) 配置中的连接。
对恢复的 \(g\) 位求和，端点已连接时相对因子为 1，
未连接时为 \(1-p+p/2=1/(1+t)\)。
共同归一化给
\[
 \frac{1+tI}{1+tE_{Q^g}I},\qquad
 s_f-r_f^g=\frac{t\,\operatorname{Cov}_{Q^g}(X,I)}
                         {1+tE_{Q^g}I}.
\]
条件化同一前缀只重新归一化该 density，未生成 \(|K|\) 的指数费用。

暴露除 \(P\setminus\{g\}\) 的三条内部边外的全部边，记为 \(\mathscr G\)。
全协方差分解的两项均已分别核定：
固定暴露图给三条内部边带诱导边界分块的 FK 法，它关联；
\(X\) 与 \(I\) 对内部位递增，故条件内协方差非负。
增加未固定的外部开边会合并边界分块、随机增加内部位，
且连接事件 \(I\) 自身也随外部开边增加。
两个条件均值因此是未固定外部位的递增函数；
同一固定前缀下的边际 FK 法关联，支付第二项的非负性。
未只依赖无条件 FKG 就跳过条件均值项。

每角六条 incident 边中两条在 plaquette 内，恰有十六条不同的 outgoing 边。
这些边都不在前缀中，在 \(Q^g\) 全部存在，
包括实际属于 \(K\setminus\{g\}\) 的那些边。
逐边开概率至多 \(p\)，顺次关闭的实际概率至少 \((1-p)^{16}\)；
不需要十六个关闭事件独立。

在全闭事件 \(D\) 上，四角与盒外部隔绝，
三条内部边形成自由路径，独立 \({\rm Bernoulli}(t)\)。
连接 \(I\) 是三个位的乘积。
对路径中任意一个目标位 \(X\)，
\[
 E(XI)=t^3,\quad EX=t,\quad EI=t^3,\quad
 \operatorname{Cov}(X,I\mid\mathscr G)=t^3(1-t).
\]
这项不取决于 \(f\) 位于路径中段还是端段，
所以 NG 中 opposite-edge 限制确实在这里被完整解除。
外部其他结果的条件协方差非负，故
\[
 s_f-r_f\ge
 \frac{t^4(1-t)}{1+t}(1-p)^{16}=\delta .
\]
关闭概率已在中间法的原协方差内乘入；
真实实验未被条件在 \(D\)，也未选择有利前缀。

二元相对熵对第一参数的二阶导数为 \(1/[u(1-u)]\ge4\)，
在 \(u=r\) 的函数值与一阶导数都为零，因而
\(\operatorname{kl}(s_f\Vert r_f)\ge2(s_f-r_f)^2\ge2\delta^2=\kappa\)。
有限能量保证这里的两个参数严格在 \((0,1)\)。
常数与 \(K\)、plaquette 方向、盒和兼容远端前缀均无关。
IE17–IE21 全部通过。

## 5. IE22–IE25：接口覆盖、180 与一个全时域公平规则

每个接口顶点有一条 incident \(K\) 边和一条 incident \(F\) 边。
若二者垂直，它们即确定混合 plaquette；
若二者共线，取任一垂直第三边，按其属于 \(K\) 或 \(F\)
分别与原 \(F\) 或原 \(K\) 边组成垂直混合对。
所以接口点全部是某个混合 plaquette 的角。
每个 plaquette 只有四角，得 \(b(K)\le4M(K)\)；
每条 \(K\) 边只属于四个 plaquette，还给 \(M(K)\le4|K|\)，保证有限。

每个格点属于 \(3\cdot4=12\) 个单位 plaquette。
一个候选四角各至多另接 11 个候选，
因此按共享顶点建立的冲突图度数至多 \(4(12-1)=44\)。
重复计数只增大这个上界，不损害它。
固定次序 greedy 每次删除至多 45 个候选，
产生两两顶点不交的 \(P_1,\ldots,P_L\)，满足
\[
 L\ge M(K)/45\ge b(K)/180.
\]
这是每个有限候选集的整数计数，无大尺寸或渐近例外。
空集给 \(L=0\)。

选择全格边与 plaquette 的固定可数次序。
给定 \(K\)，先 greedy，再于每个所选 plaquette 选第一条 \(K\) 边 \(g_i\)
和第一条 \(F\) 边 \(f_i\)；先查询全部 \(f_i\)，再按固定枚举补齐其余 \(F\)。
这是同一个只依赖 \(K\)、因而只依赖实际 \(h\) 的无限规则，
不依赖 \(N,m,\theta\) 或 fresh 答案。忽略 seed 不改变原 seed 法。
初段有限，补齐段真正穷尽所有未查询外部边，
故每个配置上公平；零概率非终止记录的定义不影响实验。

此前任一 \(f_j\) 的两个端点都在与当前 plaquette 顶点不交的 \(P_j\) 上。
它不会 incident 于当前任何角，正好满足第 4 节的前缀保护。
无需两个 plaquette 的整个 outgoing stars 相互不交；
所需事实只是此前真正查询的边不碰当前角。
所以每个前 \(L\) 的条件 KL 在每个兼容 bit 分支都至少 \(\kappa\)。
链式法则在真实上法前缀下平均，给
\[
 H_{K,m}^{\rm interface}\ge\kappa\min(m,L)
 \ge\frac{\kappa}{180}\min(m,b)=c_-\min(m,b).
\]
最后一步分 \(b\le m\)、\(b>m\) 即可，
保留所有整数小集合与 \(m=0\) 情形，后续 KL 增量非负。

一般共同前缀由 finite energy 与比较得 \(t\le r_j\le s_j\le p\)。
开比 \(s_j/r_j\le p/t=2-p\le2\)，闭比至多一，
因此每个条件二元熵至多 \(\log2\)，总熵至多 \(m\log2\)。
这是给定原 seed 后的实际链式熵，并非采用另一种预期。

固定 \(K,m\) 后，interface 规则只涉及有限标签和保护 stars。
两法的兼容深度 \(m\) 位 cylinder 概率至少 \(\min(t,1-p)^m\)。
自由盒前缀分布收敛，有限正概率单纯形上的 KL 连续，给真实无限前缀界。
不需把此时固定的 \(K\) 重新采成有限盒中的终止历史。
对一般自适应规则，固定 seed 后深度 \(m\) 二叉决策树只有有限条路径，
因而出现的全部标签仍有限，同一传递成立。
独立地，完整外部法的数据处理给 \(H_{h,\theta,m}^{\mathcal O}\le d_\infty(K_h)\)。
合并得到 IE25 的三项最小值：
\[
 0\le H_{h,\theta,m}^{\mathcal O}
 \le\min\{m\log2,\ |K_h|\log(1+t),\ c_+b(K_h)\}.
\]
上界无须公平性。IE22–IE25 全部通过。

## 6. IE26–IE30：完整 sigma-field、无限值和原平均

在固定 \(h,\theta\) 的共同外部空间上，
prefix 是同一个 measurable map，故其似然比为
\[
 r_{K,m}=E_{\phi_K}[r_K\mid\mathscr F_m],\qquad
 H_{h,\theta,m}=E_{\phi_K}[r_{K,m}\log r_{K,m}].
\]
条件 Jensen 给熵随 \(m\) 非减，IE15 的固定 \(K\) 正上下界也传给 \(r_{K,m}\)。

在完整标签、seed 与位生成全外部坐标的条件下，
递增 \(\mathscr F_m\) 的并集中的有界函数在完整 \(L^1\) 空间稠密。
取某个足够早前缀可测的有界 \(f\) 逼近 \(r_K\)，在以后各前缀上
\[
 \|r_{K,m}-r_K\|_1
 \le\|E[r_K-f\mid\mathscr F_m]\|_1+\|f-r_K\|_1
 \le2\|f-r_K\|_1 .
\]
先固定逼近、再令误差趋零，得到 \(L^1\) 收敛。
\(u\log u\) 在固定紧正区间上 Lipschitz，故
\(H_{h,\theta,m}\uparrow d_\infty(K_h)\)。
常数可以依赖 \(K\)，全过程只在固定历史使用它，没有平均该常数。

共同 predictable rule 若在两法下每条外部边都最终被查询，
完整标签可在各边有限查询时刻恢复其位；predictability 给反向可测性。
对一般有 seed 的规则，这些条件按相应共同法的零集处理；
原 seed 保留后即可用于逐历史条件论证及平均。
interface 规则对每个配置公平，因此没有额外异常集选择。
令其 \(m\to\infty\) 即得 \(d_\infty(K)\ge\kappa L\ge c_-b(K)\)，
补齐 IE1。隐藏记录或不完整规则仅有数据处理，没有同值断言。

联合上、下法分别为
\[
 \mathbb P_N=\nu_N(dh)\rho(d\theta)\psi_{K_h}(d\omega_F),\qquad
 \mathbb Q_N=\nu_N(dh)\rho(d\theta)\phi_{K_h}(d\omega_F).
\]
有限终止记录可数；可以给 \(K_h\) 位填共同占位符，
同时由完整 \(h\) 标明实际外部坐标，因此这是同一个可测实验空间。
联合密度为 \(r_{K_h}\)，且 \(r\log r\ge-1/e\) 支配负部，
允许正部为无穷的条件积分，从而
\[
 \mathcal D_N^\infty=D(\mathbb P_N\Vert\mathbb Q_N)
                   =E_{\nu_N}d_\infty(K_h)\in[0,\infty].
\]
逐历史 prefix 熵非负、单调，故在原 \(\nu_N\otimes\rho\) 下
直接用单调收敛，所有完整记录公平 observer 的完成熵相同。
这里先固定 \(N\) 才完成；没有与增长 \(N\) 的交换。

IE1 的正有限常数上下界可以按扩展值积分，
故 \(\mathcal D_N^\infty<\infty\) 当且仅当 \(E_{\nu_N}b(K_h)<\infty\)。
原来 \(|K|\) 的上界还在 IE30 的平均最小值中。
没有由“每个固定 \(K\) 熵有限”推断其原混合平均有限，
没有删掉接口均值、历史长度或其指数。IE3、IE26–IE30 全部通过。

## 7. IE31–IE32 及未编号的一致紧性量词

令 \(T_N(m)=E_{\nu_N}\min(m,b(K_h))\)，它对每个有限 \(m\) 都有限。
固定前缀的 \(m\log2\) 支配允许原历史与 seed 平均。
因为 \(c_+=\log(1+e^{12\beta})\ge\log2\)，三项最小值至多
\(c_+\min(m,b)\)。因此
\[
 c_-T_N(m)\le\overline H_{N,m}^{\rm interface}
 \le\sup_{\mathcal O}\overline H_{N,m}^{\mathcal O}
 \le c_+T_N(m).
\]
下界由同一个 \(h\)-预定、\(N,m\) 无关的规则实现；
上界涵盖每个共同 predictable 规则，包括不公平规则。
没有把某个 \(N,m\) 下的最优规则重新包装为一个统一规则，
也没有把该存在下界改写成对所有规则的下界。IE4 成立。

整数非负 \(b\) 满足点态
\(\min(m,b)=\sum_{r=1}^m1_{\{b\ge r\}}\)，
故 \(T_N(m)=\sum_{r=1}^m\nu_N(b\ge r)\)；
令 \(m\uparrow\infty\) 用单调收敛得完整尾和，
允许 \(E_{\nu_N}b=\infty\)。

对于任意同类有限历史先验族，rule-uniform 且对该族一致的
\(o(m)\) 熵界等价于 \(\sup_N T_N(m)/m\to0\)。
一方向由 \(1_{\{b\ge m\}}\le\min(1,b/m)\) 得
\(\sup_N\nu_N(b\ge m)\to0\)，即接口大小法一致紧。
另一方向对固定整数 \(R\) 使用
\[
 \sup_N T_N(m)/m\le R/m+\sup_N\nu_N(b>R).
\]
先由一致紧性选 \(R\)，再令 \(m\to\infty\)，得到所需极限。
这并非一致可积性，也不要求该族接口均值一致有界。
固定某个 \(N\)，\(b<\infty\) 几乎处处、上界为一，
直接 dominated convergence 给 \(T_N(m)/m\to0\)，无需有限均值。

原 Gaussian 族的非一致紧性结论采用已完整审过的 NG1–NG3：
存在一个规则在增长尺度上保留正的 prefix 熵/查询数比例。
这与上述等价式联合，足以否定该族接口分布的一致紧性；
没有给某个固定 \(N\) 的真实尾和、尾率或有限性。
LE 的低熵公平规则与此兼容，因为 IE 下界没有施加给所有规则。
IE31–IE32 和这些完整未编号量词均通过。

## 8. IE5、IE33–IE35：等周证明与确定性盒例子

对有限非空 \(A\subset\mathbb Z^3\)，三个坐标平面投影的指标
分别记为 \(f(y,z),g(x,z),h(x,y)\)，基数为 \(P_1,P_2,P_3\)。
每个 \(A\) 点在 \(\sum fgh\) 中贡献一。
先在 \(z\) 上用 Cauchy–Schwarz，再在 \(x,y\) 上用一次，得
\[
 |A|\le\sum_{x,y}h(x,y)
       \left(\sum_zf(y,z)^2\right)^{1/2}
       \left(\sum_zg(x,z)^2\right)^{1/2}
 \le\sqrt{P_1P_2P_3}.
\]
最后一次剩余和分离为 \(x\) 与 \(y\) 的乘积，
所有指标支撑有限，故 IE33 无未付可和性条件。

每条与 \(A\) 相交的坐标线有首、末点，至少贡献两条边界边。
三方向合计，再用 AM–GM 和投影界，
\[
 |\partial_EA|\ge2(P_1+P_2+P_3)\ge6|A|^{2/3}.
\]
每个内部边界顶点最多接六条这样的边，故内部边界顶点数至少
\(|A|^{2/3}\)。取 \(A=\mathcal A(K)\) 时，每个这样的顶点已有 \(K\) 边，
通向 \(A\) 外的边不可能属于 \(K\)，所以是接口点。
又 \(2|K|=\sum_{v\in A}\deg_K(v)\le6|A|\)，得到
\[
 b(K)\ge|\mathcal A(K)|^{2/3}\ge(|K|/3)^{2/3}.
\]
空 \(K\) 单列为零；代入 IE1 得 IE5 的常数 \(c_-/3^{2/3}\)。
有限完成原平均熵因而要求 \(E_{\nu_N}|K_h|^{2/3}<\infty\)，
主稿没有声称该分数体积矩反过来足以付接口均值。

整盒内边集 \(K_R\) 在 \(n=2R+1,\ R\ge1\) 时，
每一坐标方向有 \((n-1)n^2\) 条边；
严格内部 \((n-2)^3\) 个顶点全度六，其他盒点为部分度。
所以 IE35 的
\[
 |K_R|=3(n-1)n^2,\qquad b(K_R)=n^3-(n-2)^3
                              =6n^2-12n+8
\]
正确。接口熵上下界同为面积阶，因而 \(d_\infty(K_R)/|K_R|\to0\)。
这只是整个格子内的确定性有限删边例子，
没有当作原 fixed-order 历史的可实现原子，也未附任何 \(\nu_N\) 质量。
IE5、IE33–IE35 及例子全部通过。

## 9. 实际来源、执行与整稿结论

| 来源 | 本审查者的确切直接范围及使用边界 |
|---|---|
| [NG 主稿](../work/native-gaussian-prefix-entropy-batch-24.md) 732 LF / 30,948 bytes；SHA256 78ecdf12466cf6d76677a9dcd28eaf2e3c477e843b6b046acce16d62d7b6e84c；blob 40aa216ccb1204a75c02ac9e8e2ee65904be72ff | 此前在 LE 独审中完整读取 1–245、246–490、491–732。本次新增完整 NG1–450，核原 law、NG9–NG15 两协方差项、常数、finite-prefix 限序和原规则量词；不声称本次又全文读 732。 |
| [NG 完整审稿](review-native-gaussian-prefix-entropy-batch-24.md) 305 LF / 16,076 bytes；SHA256 b7b7893fb128a23ebcbc8455ecee118e0c8b95c20a72bba17885146d80706580；blob ddb682e7471ac16f9db93225ac0ca6c19724d77f | 此前在 LE 独审中完整读 305；本次身份重核，无新增整份回读。原完整审者 root，既有 PASS 与作者接受不变。 |
| [LE 主稿](../work/fair-low-prefix-entropy-batch-27.md) 691 LF / 29,643 bytes；SHA256 1ce3e016e2b7d00d37f7663bbb330b0be3c02eee89891a453f94641f952d8a04；blob 029c93d69eece20d76e862ad17aab273d5692d41 | 我此前是完整非作者独审者，全读 1–240、241–480、481–691。本次新增完整 250–525，核全外部 density、体积上界、生成 sigma-field、扩展值平均与低熵对照；不增加 LE 票。 |
| [LE 完整审稿](review-fair-low-prefix-entropy-batch-27.md) 466 LF / 25,074 bytes；SHA256 2f7adc9916c6972fc1ff5b0592eea4a3839b7317b1acddaf688ba3e732bb4442；blob d8c9c01894728144dc9c4396b66416bad884fd89 | 我此前写成并完整回读 1–240、241–466，作者随后全文接受。本次元数据吻合；没有把既有 LE 票重复计算为 IE 票。 |
| [EP 主稿](../work/entropy-paid-early-response-batch-20.md) 519 LF / 23,504 bytes；SHA256 af0c39901bc15684b2a4c3fb1aac3f6cd8f3e720efa0a6d97a09fd96b8404428；blob 934932fc5455aa6f951dc22812f95426f55f35b1 | 此前全文读主稿及完整审稿300，LE 中另新读1–145与268–380。本次无新增 EP 文本读取；采用 LE 明列的原前缀、体积与响应边界。 |
| [原题](../input/problem.md) 18 LF / 2,354 bytes；SHA256 331b5e45222299eabc7162dc4603c882bae5ebcbda9097b5e1d1ba71caa91634；blob 30a1064c0386821a8a3653fa52eb0e8791b92a76 | 此前允许规则已全读，原题在 B25 报告阶段完整重读；本次重核身份，未变更目标。 |

以上当前源文件都在本次直接重算身份，与实际冻结字节一致。
作者的 NG1–450 新读域、LE250–525 新读域与旧源读域，
以及作者在 IE 写作前实际全读 LE 审稿466，按交审 formation 分开记录。
我的更广旧源读取没有转授给作者。

HC 完成性与原 critical-free 输入继续按 NG/LE 采用。
我在 LE 独审此前实际新读 HC55–240 与241–425，
以及固定 pin 的 susceptibility 全202、原论文 v2 HTML0–158/696；
EX670/审稿276、MH914/审稿709 则是更早已完整读过的来源。
本次没有新抓取 peer 或原论文，没有宣称完整 HC、完整 ADCS/DSS 证明、
整篇原论文或 displayed PDF 的新增审查。
作者较窄的 EX1–300、MH1–184/810–914 等旧读域仍按其 formation 保留。
NG 的已有 Gaussian 非一致结论是有明确来源的前件；
新固定 \(K\) 接口通道、packing 与投影证明没有额外衰减定理。

既有 PG、BH、AP 以及后续候选不是本次新 IE 步骤的替代证明。
我此前报告工作或其他完整独审的身份没有被合并成额外 IE 票。
没有修改主稿、交审形成记录、冻结来源、README、其他 unit 或共享文件，
也没有 commit、ref、论坛、plugin-cache、browser 或 AGENTS2 操作。
本任务数学程序、数值积分、随机模拟、图枚举、CAS、形式证明器和旧诊断重跑
全部为 **0**。Python 只经 uv run 用于文档身份、控制字节、
公式标签和相对链接核验；本审稿中的计数与不等式为手工重建。

**完整结论：IE1–IE35 与全部未编号论证 PASS，必修修改 0。**
原 \(E_{\nu_N}b(K_h)\) 及其截断尾和仍是未付的具体费用；
熵或局部开概率差没有支付响应中的下法 future 差
\(U_{j,1}-U_{j,0}\)，也没有给定源响应份额的捕获时间。
正宏观响应、纯幂全实网格极限、唯一非 Gaussian 全场、
所有 Schwartz 混合矩、OS/聚类、光滑分离核与完整 Möbius/SCT 仍未完成。
请作者实际完整读取本审稿后再在形成记录追加接受，
保留上述 196 LF 交审身份；本票不预填该未来动作。
