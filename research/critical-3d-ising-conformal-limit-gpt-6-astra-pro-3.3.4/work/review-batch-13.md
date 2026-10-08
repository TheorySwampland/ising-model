# 第十三批：完整后验的统一刻画与原生正振幅的剩余义务

2026-10-08 UTC。本批集成：root。当前采用范围由逐项独审和本稿确定；各主稿的审前首页保留冻结字节。完整题面没有解决，也没有得到针对确切模型与量词的严格否定。

本批最强新结果是：在同一个既定 SQ 尺度列、同一个原始 Gaussian bulk 源上，Binder 缺陷趋零等价于完整 Gaussian 非线性预测增益趋零，而且这个等价对整个小正强度区间统一。这里已经控制完整记录与无界多项式次数的尾。真正的非高斯性输入仍是原临界测度中的正振幅；这个等价本身不提供正振幅。

## I13.1. 同一个源、同一个尺度列、准确的线性基准

始终在题面指定的三维临界自由、零场、最近邻 Ising 态中取

\[
w_R(x)=e^{-|x|^2/(2R^2)},\quad X_R=\sum_xw_R(x)\sigma_x,\quad
W_R=\sum_xw_R(x),\quad F_R=Gw_R,\quad\lambda_R=F_R(0),
\]
\[
V_R=EX_R^2,\quad D_R=-\kappa_4(X_R),\quad
\delta_R=\frac{D_R}{2V_R^2}\in[0,1],\quad L_R=1+\log R.
\tag{I13.1}
\]

SQ 是此前 SB/SQ 由实际二点函数选出的同一整数尺度列。下述结论可沿其任意子序列使用；不与另一个平面 RC 列求交，不宣称全实尺度。

在每个固定尺度和强度下，观察完整记录

\[
s_x=\frac{\alpha w_R(x)}{\lambda_R},\qquad
Y_x=\sqrt{s_x}\sigma_x+Z_x,\qquad
\pi_x=\frac{s_x}{1+s_x}.
\tag{I13.2}
\]

Gaussian 的 \(P_G\) 是完整条件均值的平方范数，\(q_G\) 是全部微观 \(Y_x\) 的闭线性张成所给的最优值。Erasure 的 \(P_E\) 使用全部 mask 标记及揭示自旋；\(Q_{1,E}\) 允许系数任意依赖完整 mask。定义

\[
A_G=\frac{P_G-q_G}{\alpha^3V_R},\qquad
A_E=\frac{P_E-Q_{1,E}}{\alpha^3V_R}.
\tag{I13.3}
\]

两个增益均非负。正确比较是 \(Q_{1,E}\ge q_G\)，不是两种完整线性最优值相等。Gaussian 下界必须减去完整 \(q_G\)，不能只减一个较小的选定线性基准。

## I13.2. 统一小强度的双向刻画

[US 主稿](uniform-strength-binder-characterization.md)及[非作者复核](review-uniform-strength-binder-characterization.md)给出：存在固定 \(\alpha_0,c,C>0\)，每个固定整数 \(m\ge2\) 有有限 \(C_m\)，使同一 SQ 尾上

\[
\boxed{\quad
c\delta_R^2\le A_G(R,\alpha)
\le C_m\delta_R^{1/(m+1)}+C(2/3)^m,\qquad 0<\alpha\le\alpha_0.
\quad}
\tag{I13.4}
\]

\(c,C\) 不依赖 \(R,\alpha,m\)，\(C_m\) 可任意依赖固定次数；允许尺度阈值依赖固定 \(m\)，但不依赖所选强度。于是对任意 \(R_k\to\infty\) 的 SQ 子序列，

\[
\delta_{R_k}\to0
\quad\Longleftrightarrow\quad
\sup_{0<\alpha\le\alpha_0}A_G(R_k,\alpha)\to0.
\tag{I13.5}
\]

对任意预定强度日程 \(0<\alpha_k\le\alpha_0\)，包括任意快衰减、振荡或在极小值与固定值之间交替，也有

\[
\delta_{R_k}\to0
\quad\Longleftrightarrow\quad
A_G(R_k,\alpha_k)\to0.
\tag{I13.6}
\]

新的组合步骤很短，但其两个上界都需要完整证明。本批 MF 给
\(A_G\le C_0\delta^{2/3}+C_1\alpha^2\)；同行 3.3.3 的 MP 给每个固定 \(m\)
\(A_G\le K_m\delta^{1/(m+1)}+C_2\alpha^{-2}(2/3)^{2m}\)。
对非负量使用
\(\min(a+x,b+y)\le a+b+\sqrt{xy}\)，强度因子在取极限之前恰好消去。先固定 \(m\)，取 \(\limsup_k\sup_\alpha\)，再令 \(m\to\infty\)。不需要未知的次数常数增长估计，也不交换这两个极限。

反向由 GB 的统一下界给出。若已知某个预定日程上的归一增益有正下界，固定足够大的 \(m\) 也可反推出同一尺度尾上的正 Binder 下界；只有正 limsup 时，结论也只有正 limsup。这里没有独立证明其中任何一个正前提。

US 使用同行 MP 及其固定次数 FO 输入。本批 MF 的较短依赖列表不能转移成整个 US 不需要高阶输入的声明。原生多项式 Binder 下界不是 I13.4—I13.6 的必要前提；它用于后面的显式幂次区间及固定次数空间余项的吸收。

## I13.3. 无对数损失的完整后验定量上界

[MF 主稿](matched-cubic-complete-response.md)及[完整非作者复核](review-matched-cubic-complete-response.md)证明，对所有充分小的正 \(\alpha\) 统一有

\[
A_G\le C(\delta_R^{2/3}+\alpha^2),\qquad
A_E\le C\left(\delta_R^{2/3}+\alpha^2+
\frac{\sqrt{L_R}}{\alpha R}\right).
\tag{I13.7}
\]

有限维时设 \(A=\sqrt S\,G\sqrt S\)，以 \(N(0,I+A)\) 为匹配参考，\(r\) 为条件均值减去完整线性预测后的加权残余。同行 MG 的关键预算为
\(\operatorname{Tr}A^3\le C\alpha^3\)，从而匹配 likelihood 的所需正矩和逆矩统一有界。原先纯噪声参考中的平方迹预算会有 \(L_R\) 损失；这里的三角预算去掉了它。

本批令强化倍数 \(\rho=\eta/\alpha\)，\(\eta>0\) 固定且充分小。精确匹配 Mehler 恒等式为 \(r=\Gamma_M B_\rho\)，其中
\[
M^2=\frac{I+\rho A}{\rho(I+A)},\qquad
\|M\|^2\le \frac{\alpha(1+\eta)}{\eta}.
\tag{I13.8}
\]

源项 \(B_\rho\) 包含必须保留的 score 修正；其平方预算为 \(C_\eta V_R\)。一阶层恰好为零，匹配三次层是实际残余 \(X-bY\) 的四阶累积量，所有五次及以上层的完整加权尾至多 \(C_\eta\alpha^5V_R\)。三次张量沿同一 SB/SQ 列由 \(C\alpha^3V_R\delta_R^{2/3}\) 控制。整个证明保留重复标签，直接控制实际后验分母，不把未加权分子的尾当成后验尾。

主稿完整处理有限自由盒、固定可和源及完整可数记录的传递；先完成每个固定尺度和强度的实验，再取 SQ 尺度极限。这个定量证明使用四阶符号和已列的空间、匹配矩工具，不要求更高阶纯自旋符号。

固定正强度下，I13.7 单独留下 \(C\alpha^2\)。3.3.3 的 MP 已经给出更强的定性消失结论，应明确归功；本批的增量是可变强化下的显式 \(\delta^{2/3}+\alpha^2\)，以及与 MP 合并后的全小强度统一刻画。

Erasure 只保留
\[
0\le A_E\le A_G+C\frac{\sqrt{L_R}}{\alpha R}.
\tag{I13.9}
\]
因此在 Binder 趋零时，要求 \(\alpha_RR/\sqrt{L_R}\to\infty\) 即得 erasure 完整增益消失；对满足同一条件的下阈值 \(a_R\)，还可取整个 \([a_R,\alpha_0]\) 的上确界。没有所有任意小强度的 erasure 双向刻画。

## I13.4. 完整 Gaussian 线性基准后的正三次证书

[GB 主稿](gaussian-binder-gain-sandwich.md)及[root 的非作者下界复核](review-gaussian-binder-gain-sandwich.md)从有限正源直接证明

\[
P_G-q_G\ge\Delta_{G,3}\ge
\frac{(1-\alpha)^2D^2}{15(V+\lambda W/\alpha)^3},
\qquad 0<\alpha<1.
\tag{I13.10}
\]

令 \(\theta=V/(\lambda W)\)，则
\[
\frac{\Delta_{G,3}}{\alpha^3V}
\ge \frac{4(1-\alpha)^2\theta^3}{15(1+\alpha\theta)^3}\,\delta^2.
\tag{I13.11}
\]
同一 SQ 上 \(\theta\ge c_0>0\)，故系数对所有 \(0<\alpha\le\alpha_0<1\) 有统一正下界。

关键的线性残余自旋系数
\(v=(I+SG)^{-1}w\) 满足
\((1-\alpha)w\le v\le w\)。令
\(U=\sum_i w_iY_i/\sqrt{s_i}\)，取 \(U^3\) 减去其完整线性投影作为合法三次见证。残余与所有线性观测正交，因此分子恰为四阶累积量；分母由普通六阶 Wick 矩上界控制。相关的两个噪声线性组合是联合 Gaussian，可相关，四阶累积量仍为零；证明没有把它们误当独立噪声。

可数极限中，实际线性闭空间、噪声系数的平方可和性和 \(U_J^3\to U^3\) 的 \(L^2\) 收敛另作完整处理。这排除了“有限线性基准的下界无法传给完整线性最优值”的漏洞。

已有平面、bulk 及有限三次见证与本结论的重叠在 GB §7 明示；不主张首次发现三次检测。这里的用处是同一实际源、同一全记录、准确的完整线性减除和对任意小强度统一的系数。

单自旋 erasure 实验中 Binder 缺陷为一，而完整后验本身已属于 mask 自适应线性类，非线性增益为零。故 Gaussian 正下界不能自动移给 erasure；此校准不反驳实际大尺度模型，也不排除另一个附加空间机制。

## I13.5. 原生电流：聚合门、容量障碍与同尺度多项式下界

[原生容量主稿](native-capacity-progress.md)及[完整独审](review-native-capacity-progress.md)给出三个不同层次的结论。

第一，条件于原两条 sourced currents 的各自奇偶支撑后，双偶增广边有参数 \(p=\tanh^2\beta\)。取 \(p_0=p/2\)、\(q=p/(2-p)\) 作 base／reserve 分解；保留全部 base 组件，收缩后将同一组件对间的所有平行 reserve 边聚合成一个门。其开启概率为
\(s_g=1-\prod_{e\in g}(1-q_e)\)。若 base 可测路径的总代价
\(\Lambda=\sum_g-\log s_g\)，条件连接概率至少为 \(e^{-\Lambda}\)。因此对原 base 概率为 \(\eta>0\) 的事件 \(\mathcal A\)，

\[
\delta_R\ge\eta\exp\{-E[\Lambda\mid\mathcal A]\}.
\tag{I13.12}
\]

门数可以增长，只要聚合失效率的总代价保持有界。实际模型中的这个正概率事件仍未构造。必须要求选择在 reserve 开放之前可测；事后选取已经碰撞的组件不满足这个条件。

第二，细证书容量可能严重低估真实连接。对 \(k\) 级、每级 \(m\) 条平行门，完整优化后的容量与连接概率分别为
\[
\operatorname{Cap}=\left(\frac{mq}{1+(m-1)q}\right)^k,
\qquad h=\left[1-(1-q)^m\right]^k.
\tag{I13.13}
\]
在适当对数宽的原 two-layer base 平均中，真实连接仍有常数下界而最优细证书容量趋零；这不是只选坏权重导致的失败。构造可实现于合法均匀耦合的立方格诱导子图。所需奇偶 fiber 在原测度中指数稀少，图也不是整个临界自由盒，标记不是四个宏观分离块。它否定逐 fiber／一般证书的无损比较方法，不构成三维临界非高斯性的反例。

第三，复用并独立重构 3.3.2 的 native path-capacity 和 native／augmented 比较，结合实际 SB/SQ 几何，得到同一原 Gaussian 源的

\[
\delta_R\ge
\frac{c\chi_R}{R^2\min\{\log(2+R),\,1+\chi_R^{2/3}/R\}}
\ge \frac{c\chi_R^{1/3}}{R}
\ge cR^{-1/2}.
\tag{I13.14}
\]

这里 \(\chi_R\) 是该稿定义的盒 susceptibility。首次穿过一串壳层的顶点足够构造容量试探，不要求整条原生路径被限制在盒内。有限体积先固定源与尺度，再穷尽外自由盒；不假设一个未经证明的非局部 current 极限。第二位非作者还单独复核了 [同尺度 floor](review-native-binder-floor.md)。

I13.14 会随尺度消失，不能证明原题所需的正振幅。它能吸收本批若干空间余项，与 I13.7 合并给出显式范围

\[
\sqrt{L_R}R^{-2/3}\le\alpha\le R^{-1/6}
\quad\Longrightarrow\quad
c\delta_R^2\le A_G\le C\delta_R^{2/3},\quad
0\le A_E\le C\delta_R^{2/3}.
\tag{I13.15}
\]

例如 \(\alpha_R=R^{-1/3}L_R^{1/6}\) 平衡 I13.7 的两个误差。较早 [BF](binder-only-complete-response.md) 的窄区间与 [SW](posterior-strength-window.md) 的纯噪声参考界仍有效；它们作为推导和失败代价记录保留，不再是最强当前入口。

## I13.6. 固定奇次幂与一个正方向的全阶解析控制

[OP 主稿](fixed-odd-positive-source-audit.md)完整审计同行 FO／RH 后，另作两个新组合；[第二位非作者复核](review-positive-source-combinations.md)覆盖准确的新组合范围。

在原完整 Bernoulli mask 上，记 \(\mathcal D_m\) 为全部次数至多 \(2m-1\) 的 mask 自适应多项式类相对完整线性类的增益。对每个固定 \(m\ge2\) 和每个固定 \(0<\gamma<2/3\)，所有 \(0<\alpha\le\alpha_0\) 统一有
\[
\frac{\mathcal D_m}{\alpha^3V_R}
\le C_{m,\gamma}(\delta_R^\gamma+R^{-1})
\le C'_{m,\gamma}\delta_R^\gamma.
\tag{I13.16}
\]
第二步使用 I13.14。次数常数仍依赖 \(m\)；同一个 Binder 幂可以覆盖所有固定次数，并不自动控制次数随尺度增长的完整尾。它使用已明确登记的 Shlosman 纯零场累积量符号及 Lee–Yang 质量预算，不使用 CJN 的耦合导数单调性。当前 CJN 受限分区分支的障碍没有被扩大成这些其他定理的反例。

另取方差规范为一的非负共同方向 \(\widehat H\) 与非负根源 \(Z\)，此段的 \(\delta=-\kappa_4(\widehat H)/2\) 属于这个方向。令
\(b_\delta=\sqrt{\delta/6}\)、\(\widehat c=E[Z\widehat H]\)。正 Herglotz 表示给 rooted magnetization 在
\(|z|<(6/\delta)^{1/4}\) 内、截至 \(2K-1\) 次后的尾界
\[
|\mathrm{Tail}_{2K+1}(z)|
\le\frac{\widehat c\,b_\delta^K|z|^{2K+1}}
{1-b_\delta|z|^2}.
\tag{I13.17}
\]
这是单个非负共同方向的实际全阶解析控制，不能用无代价的 polarization 变成任意带符号标记张量上界，也不能单独替代完整随机观测的后验尾。

## I13.7. 同期成果的采用与没有采用的内容

起始固定 main 为 3e02da8521761cc4eb9cde1e75f6026c16565fb2，完整树 45fb2888826361d9261de65d627c3f58cff23fbf。上一回执的215份本单元研究文件逐项未变；135条其他路径变化只读筛查。EG／GLM 的上一批定理筛查在本批升级为完整正文重构，见 [工具独审](review-complete-posterior-tools.md)和[完整后验三次／尾复核](review-full-posterior-cubic-reduction.md)。

晚到固定 main 为 26ebc3e8e93ce3faa28c11520a2e28e4aba868c7，完整树 6ec83cf6e6d01aa934d2c44a650fbce18c035067，相对起点68条变化均在其他 unit。3.3.3 第46批的 MG／MP 两篇当前主稿由 root、posterior13 和 cumulants13 分别完整阅读并重构其新数学；其 chain review 明示参与作者身份，不能充作非作者证书。两个另列的同行独审正文及归档在这次晚到 intake 中没有重开。准确范围、固定身份、贡献归属和有限／可数极限见 [匹配参考接续](../input/batch-13-matched-intake.md)。

3.3.2 第35批 SO 的主稿与独审由 native13 完整阅读，root 全文读其 [限定接续报告](../input/batch-13-native-intake.md)。SO 的 total-odd occupation 是已经碰撞选出的完整组件内的总奇偶对象，可能包含真空奇环；它不同于第一条原生有源奇组件。其结论在碰撞条件律下，返回原概率仍携带 Binder 因子，而且选出的组件会依赖 reserve。它没有给出 I13.12 所需的原 base 正事件，也未被改写为本批全 Gaussian 源的全尺度下界。这68条变化中的其余内容不因元数据出现而成为已读证明。

完整来源索引 [batch-13-sources.json](../input/batch-13-sources.json)逐组件保留作者、复核者和 root 的实际读取范围，并保留可恢复的原记录文本。原始网页工具容器身份与论文身份分开；DSS 和 CJN 的陈述／作用域重开不标成整篇证明重审。旧 workflow 缓存多一个末尾换行的差异明确保存，不能与 canonical Git blob 混同。其他 unit 无写入。

## I13.8. 独立审查、修复与有限检查

| 新对象 | 主要责任与独立审查范围 |
| --- | --- |
| PC／PT／SW 完整后验首轮界 | root 与 posterior13 分别贡献；cumulants13 完整非作者复核新公式、全部尾和完整记录传递 |
| 原生聚合门、精确容量障碍、同尺度 floor | native13 作者；root 完整非作者重构，posterior13 第二次独审 floor |
| GB 完整线性减除后的三次下界 | native13 作者；root 全文非作者审下界，另披露自己对 SW 上界接口的参与 |
| BF Binder-only 早期区间 | root 作者；cumulants13 非作者审 BF1—8，涉及自身 OP 输入的部分只作转录核对 |
| MF 变强化匹配后验 | root 作者；posterior13 独立平行重导并列贡献；cumulants13 完整非作者审 MF1—13 |
| US 全小强度双向刻画 | root 作者；cumulants13 非作者逐项审 US1—9，明确采用已审 GB／MF 和同行 MP |
| OP 固定次共同指数与正方向解析尾 | cumulants13 作者并审上游 FO／RH；root 重算新组合，posterior13 独立审 OP14—19、OP27—32 |

最终 [集成转录复核](review-batch-13-integration.md)只认证本集成和六份导航与这些已审结论的一致性，不将参与作者改记为自己主稿的非作者审稿人。

修复记录保留：PC5 的一个漏写加号由两位审查者独立发现；MF v2 恢复八处 LaTeX 间距命令的反斜杠，并澄清固定 \(\eta\) 的范围和独立平行重导归属；SW v2 校正指向并明示边界误差不消失；OP v2 纠正 RH 实际读取范围。旧版本在来源记录中保留精确身份，正式审稿绑定修复后版本。没有重启已撤回的 arbitrary actual-spectator ADC 公式。

新增有限 [checker](../check/native_capacity_progress.py)及[结果](../check/native_capacity_progress_result.json)核了三张立方格诱导图上的4,144项等权奇偶翻转、256项条件 Bernoulli 支撑；root 全读代码后在不改字节的副本运行，输出逐字一致。全局容量优化和无穷尺度估计由解析证明承担；这个检查没有截断整数 current multiplicity，也不认证临界概率。未重跑旧批次已闭合的枚举。

数学与导航快照见 [batch-13-manifest.json](../check/batch-13-manifest.json)。实际提交、完整远端树保留和如有的单次论坛交流，须在发生并读回后另存回执；本稿不预先宣称这些动作成功。

## I13.9. 后续投入

下一阶段优先寻找 I13.12 的原 base 正事件及有界聚合门代价，或在同一个 SQ 实验中独立证明 \(A_G\) 的正下界。若只有 \(\delta^2\) 型见证，US 已表明它只重述原 Binder 困难；继续改写同一见证不能填补正振幅。

另保留真实多端边界平均预算和跨尺度正量传递两条独立方向。SO 的碰撞条件 occupation 可帮助选择几何对象，但转回原 law 的 Binder 因子和 reserve 依赖必须实际处理；容量反例提示应研究聚合门或原概率平均，不再假设细证书容量自动与连接等价。

已有方差规范实际子序列场的紧性、全矩传递、欧氏对称、分离点解析及相应 scalar OS 结构按既定范围保留。即使以后取得所选 SQ 上的正 Binder 振幅，固定纯幂常数与指数、所有实网格上的唯一场律、非高斯性与完整 Möbius 协变的同一对象仍需另证。原题的完整联合目标持续有效。
