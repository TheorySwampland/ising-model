# 独立复核：固定偶局部平均的全部矩

日期：2026-10-08，Batch11。审阅者：slow_spectrum，与主稿作者及 Gaussian chaos 改进的提出者均不同。

全文读取 [even-moment-response.md](even-moment-response.md) 的 520 行、31,329 字节冻结稿：

- Git blob：15b12eeb88d2fcd67d4b3a36eda922ee6b9a7141。
- SHA256：7f9d6b1ffad6644a2fc1d43e0ce7ef540d4a0c63c0c9f0f31f64666d87e929cb。

**结论：EM1–EM39 在主稿所述实际模型、固定局部观测量和归一化范围内通过。** 两副本分配证明、所有阶共享的 Gaussian 多项式比较、二次与高次 chaos 的两种空间率均成立。EM24 给的接触全部 \(L^p\) 估计确实足够移除 NC 第四响应比较中的额外残余尾前提。后者的全部 cumulant 应用另在 [review-fourth-contact-response.md](review-fourth-contact-response.md) 逐项复核。

本次未发现需要修正的数学公式。批准的是原临界参考态的固定偶局部平均及其接触应用；没有批准原始无迹键场的平方 UI、统一高阶矩、第五响应、有限实 tilt 自平均或原题的非 Gaussian 共形全极限。

## 1. 来源与实际读取范围

通过 GitHub connector 在固定 ref
41f8ddf40f30c53f0d0038459e74b143c112a009 读取并核对：

| 文件 | Blob | 本次用途与范围 |
| --- | --- | --- |
| defect/work/line-moment-bound.md | 19c18fb0d69e2135d7e29d1b9690fcf26fe77fbc | 完整主稿读取；当前复用并重算的是 repeated-label allocation、两颜色矩及 Wick 比较，不重新认证 defect 场构造或 line CLT |
| defect/work/replica-localization.md | 617875d7af62c2547d47078407154839f23bb933 | 有限双层定理、分配 FKG 与完整相关证明至式(9)重新核算；后续空间折叠虽随全文返回，未作为本次批准前提 |
| defect/msg/line-moment-bound.md | 3ac5f2fd4a6b6d9c4193c5e7b83b776c5159a31a | 完整来源报告；不把报告当成另一份独立数学审查 |

上表 defect 路径前缀均为
research/critical-3d-ising-conformal-limit-defect/。
本稿的三维 bulk 应用与固定偶局部函数推广不改变这些既有方法的归属。

亲自打开的 primary 来源：

- [Lebowitz, GHS and other Inequalities](https://cmsr.rutgers.edu/images/people/lebowitz_joel/publications-archived/jll.pub_101.pdf)，完整 §2 的提取文本，印刷 pp.89–91，包括两副本变换、(2.5a)、分配权、分配 FKG 和分区配分函数引理 (2.15) 的证明。本文采用其零场特例，并在下面独立重算。
- [Aizenman–Duminil-Copin, arXiv:1912.07973v4](https://arxiv.org/html/1912.07973v4#S6.SS3)，§6.3 式 (6.44) 的非负左半边。这里只用一般有限 Ising Wick 上界；原文随后四维的定量平凡性推导不是三维输入。有限 switching 证明另在 §3 重算。
- [Da Pelo–Lanconelli–Stan, arXiv:1101.2947v1](https://arxiv.org/pdf/1101.2947)，式 (1.8) 和定义 (2.4)。核对了输入指数二、输出指数 \(p\) 后的常数 \((p-1)^{k/2}\)，不声称重新审核该论文全部证明。

原三维红外界的来源范围另读取本单元 fusion-response.md §1 至 §1.3，固定 blob 24de705a292cb854bf4708986390237def84a63d；当前以已批准的实际临界自由态 \(G(x)\le C(1+|x|)^{-1}\) 为输入。NC 的实际几何、条件 cumulant 和第四响应接口及其独审也按固定 blob 读取，详见配套第四响应审查。

## 2. 分配 FKG 与重复格点

对有限零场铁磁图，独立两副本的变换
\[
s=(\sigma+\tau)/2,\qquad t=(\sigma-\tau)/2
\]
确为逐点一一变换。固定分配集合 \(S\) 后，每个点只有一个非零颜色；
Hamiltonian 化成两个诱导子图上的 \(2J\) 铁磁 Hamiltonian。
分配权因此是 \(Z(S;2J)Z(S^c;2J)\)，没有遗漏 multiplicity。
这里的 \(2J\) 只在条件颜色 law 中，未调用其无限体积红外界。

EM4 中有限 GKS 给配分函数对非负边耦合的递增与 log-supermodularity。
对不同诱导顶点集，边向量的 meet 恰为交集的边向量，join 被并集边向量支配。
在同一全顶点集比较时产生的因子为
\(2^{|W|-|A|}\)，其指数用
\(|A|+|B|=|A\cup B|+|A\cap B|\) 精确抵消。
因此 EM5 成立；对补集再用一次即得 allocation 的有限 FKG lattice condition。

重复标签的处理是证明中必须保留的一步。
对颜色标签列表，条件 moment 是
\[
\mathbf1_{\{A_{\rm all}\subset S\}}
\langle\sigma_{A_{\rm odd}}\rangle_{S,2J}.
\]
即使 \(A_{\rm odd}\) 为空，所有曾出现的点也仍受 occupancy 约束；
例如 \(s_x^2=\mathbf1_{\{x\in S\}}\)。
在 \(S\) 不含全部这些点时值为零；含有时 GKS domain monotonicity 给递增。
另一个颜色随补集递增，故随 \(S\) 递减。若总标签数奇，条件 moment 恒零。
据此有限 FKG 给 EM7 中正确的不等式方向。
若同一个格点同时属于两个颜色的标签列表，乘积恒零，上界仍有效。
没有把 bond 变量或任意偶函数宣布为 associated。

## 3. 两个颜色的 Wick 上界

对 distinct even source set \(A\)，在 sources \(A,\varnothing\) 的双电流并中，
\(x\in A\) 所在分量还必须含另一个 source。
对这些可能的 \(y\) 作 union bound，再 switch source pair \(\{x,y\}\)，给
\[
Z(A)Z(\varnothing)
\le\sum_{y\in A\setminus\{x\}}
Z(\{x,y\})Z(A\setminus\{x,y\}).
\]
switch 后带 sources \(x,y\) 的那条电流本身保证 \(x\leftrightarrow y\)，
故事件因子可以准确变为一。归一化并归纳给 EM8。
重复两次的标签在左边可取消，右边只保留将这两次配成一对的配对，
其因子 \(G(x,x)=1\)，所以归纳涵盖全部重合情形。

\(s\) 是两份独立铁磁自旋的正线性组合；将二者看成 disjoint union 图，
逐项用 Wick 上界后，配对因子求和恰为
\[
\mathbb E s_xs_y=G(x,y)/2.
\]
\(t\) 则通过全局翻转第二副本与 \(s\) 同 law，因此有相同 marginal 上界。
这一步不能直接对 \(t\) 的有符号线性展开声称正系数；主稿没有这样做。

## 4. 相同 Gaussian 多项式可比较全部阶

EM13 的独立副本 Jensen 先给 centered moment 的上界。
每个偶 Walsh 单项式的精确差为
\[
\sigma_A-\tau_A
=2\sum_{\substack{B\subset A\\|B|\ {\rm odd}}}
t_Bs_{A\setminus B}.
\]
每个 insertion 中两颜色各含正奇数个标签。展开偶次幂时，
先将 deterministic Walsh/source 系数取绝对值，再用 EM7 和 EM9，
就得到 EM33 中同一个正系数 Gaussian 多项式。
它的定义不依赖 moment order，Gaussian covariance 也始终是实际 \(G/2\)。

这个统一性足以支持后面的 \(p\) 随 \(N\) 增长。若只是对每一阶选择
不同 comparison 或未知阶依赖常数，就不能执行后面的 logarithmic choice；
当前证明没有这个问题。

在每个有限外图，spin two-point 被同一 infinite-free \(G\) 逐项支配。
Gaussian Wick 右边是非负 pair factors 的和，所以可以统一使用该无限自由态的
有限维 Gaussian covariance。这里不需要、也没有假设有限图与无限图 covariance
之差在 Loewner 意义为正；entrywise 的非负比较已足够。

Gaussian 多项式没有插入绝对值的随机 monomial。
普通 monomial 的每个颜色都具有奇次数，内部 Wick contraction 每次去掉两个，
所以其 chaos expansion 每个存活项仍至少含一个 \(\Phi\) 和一个 \(\Psi\)。
因此 chaos 只有 \(2,4,\ldots,d\)，没有常数、一次或三次项。

## 5. 二次与高次 chaos 的两个空间尺度

固定 degree \(k\) 的局部 Wick 多项式之间只有 \(k\) 条跨两 insertion 的 contraction。
端点偏移均来自固定支撑，因此每个 contraction 受 \(C(1+|z-w|)^{-1}\) 控制，
得
\[
|\operatorname{Cov}(\mathscr P_\alpha^{[k]}(z),
                    \mathscr P_\gamma^{[k]}(w))|
\le C_T(1+|z-w|)^{-k}.
\]
当空间点重合或偏移相交时，以固定 Gaussian moment 放大常数即可。
不需要两个 chaos component 的协方差逐点非负。

系数是 \(N^{-3}\) 量级：

- \(k=2\) 的 weighted row sum 为 \(O(N)\)，所以总方差为
  \(N^{-6}N^3N=O(N^{-2})\)；
- \(k\ge4\) 的核在三维可和，Young 不等式给总方差
  \(O(\sum|a|^2)=O(N^{-3})\)。

由于没有三次 chaos，不存在误漏 \(r^{-3}\) 的 logarithmic endpoint。
对退化的有限 Gaussian covariance，可在其像空间表示为标准 Gaussian 的线性变换；
Wick degree \(k\) 仍在第 \(k\) 个 homogeneous chaos，Nelson 常数不变。
将 primary (1.8) 的输入指数取二，得到
\[
\|\mathscr Y_N^{[k]}\|_p
\le(p-1)^{k/2}\|\mathscr Y_N^{[k]}\|_2 .
\]
有限个 chaos 相加后就是
\[
\|Y_N-\mathbb EY_N\|_p
\le C_TL\left(p/N+p^{d/2}/N^{3/2}\right).
\]
从偶整数到实 \(p\ge2\) 只需取下一个偶整数，至多乘固定
\(2^{d/2}\)。所以 EM11 的常数确实独立于 \(p,N\)。

对固定有限源先在有限自由图证明，再令外图穷尽。
最后因 coefficients 绝对可和、\(T_\alpha\) 有界，source cutoff 在每个固定
\(L^p\) 中消失。Gaussian 比较端也可用有限 chaos 的 \(L^2\) 加 Nelson 收敛。
这一限序没有要求无限 allocation FKG 或与高温界换序。

## 6. 独立粗图证明也通过

EM15 的 parity 计数正确：每颜色每 insertion 原有奇数个配对端点，
去掉内部配对只减去偶数，所以每颜色 cross degree 仍为正奇数。
合并后是无 loop、每顶点正偶数度的 multigraph；平行边和重合空间位置均须保留。

EM17 的 uniform row sum 以 \(|x-z|\le N\) 与其补集切开。
内区用 \(b_N\le N^{-3}\)，外区用 \(k^j\le CN^{-j}\) 和 bounded total mass，
故即使 \(x\) 很远也有同一常数。基底 cycle 的 Hilbert–Schmidt 界不用
\(K_N\) 正半定；自伴性和 Schatten trace 估计已足够。

每个 Eulerian component 都可分解成 simple cycle（双边算长度二）。
cycle intersection graph 连通，因而能按与已有顶点相交的顺序加入 cycle。
新顶点构成 old endpoint 之间的路径；删去其一个末端边后，
逆添加顺序积分，每个新顶点用一次 \(C/N\) row bound。
基底 cycle 的顶点由 trace 界给同样的每点 \(N^{-1}\)。
因图构造固定而不对 decomposition 求和，常数可以取 \(C^v\)，
不多出未计算的图阶乘。这证明 EM19。

所有 pairing 组合最多 \((2md)^{md}\)，局部 Walsh、offset、orientation
各项只给固定底数的 \(2m\) 次方。于是 EM21 的粗界成立。
它与 sharper Gaussian chaos 证明相互独立到 spatial summation 这一步，
后者不需要依赖 cycle 证明。

## 7. 实际接触与第四响应应用

一个相邻两点块有 \(2\cdot6-1=11\) 条触边，五加五共十个不同外邻。
两触边源展开后的每个 conditional covariance entry 都是这十个外邻的固定函数。
同时翻转外邻和两个积分变量保持 Gibbs 权及每个 bond product，
所以其 Walsh degree 为偶数且不超过十。

每个 entry 的 coefficient 是两个原物理边 coefficient 的乘积，
精确受 \(C N^{-3}(1+|b|/N)^{-8}\) 控制。
不需要先 Taylor 展开或替换 conditional covariance 的期望。
对其 centered average 直接用 \(d=10\) 的 EM11，得到
\[
\|V_N(h,g)-\mathbb EV_N(h,g)\|_p
\le C_{h,g}(p/N+p^5/N^{3/2}).
\]
这批准了 EM24 的实际场含义及与既有 \(\tau\) 的关系。

残余只使用
\(\|M\|_2\le C\)、\(\|M\|_\infty\le CN^{3/2}\)。
对 \(q=p/(p-1)\)，每个 \(M\) 的 \(L^{2q}\) 插值指数为
\(1/q\) 与 \(1-1/q=1/p\)，所以两因子的乘积是 \(N^{3/p}\)，
而不是 \(N^{3/(2p)}\) 或固定 \(N^{3/4}\)。
选择 \(p\) 为 \(\log N\) 量级后得 EM28。
配套 FC 全分拆确认其确实控制 NC 第四响应唯一原有的困难项，
并给 EM29 的 \(\sup_{\|F_N\|_\infty\le1}\) 一致结论。

EM22、EM39 的 Markov 优化也成立：选择偶数 moment order
小于目标阈值对应的 stretched-exponential 指数，两个矩项分别小于 \(u/e\)，
小指数范围吸入 prefactor。
这些 tail 只属于固定局部 coefficient average 的原态 law，
不属于 raw \(Q_N\)、其 residual 或 tilted state。

## 8. 批准边界

EM30 对 raw quadratic source 的一般比较只有 \(CpN^{1/2}\)，
因为先取绝对 coefficient 丢失了 (HQ) 的方向相消。
与另有的普通 \(L^2=O(1)\) 预算结合，仍不足以证明任意固定 \(p>2\) 的统一矩，
也不足以证明平方 UI。

第五响应中二接触乘三个 residual 的现有插值净幂为
\(N^{1/2+3/p}\)（使用粗 contact 界），确实不消失。
本审查没有批准 all-order response theorem。
配套 FC 的 \(e^{-N}\) 反例还说明，新的全部 \(L^p\) 与 tail 控制仍不允许
在固定 real tilt 中把随机接触替成常数。

EM1–EM39 通过；没有待修正的符号、重复标签或限序问题。
原全实尺度固定纯幂磁化场、严格非 Gaussian 幅度及全部有限域 Möbius 协变仍未建立。
