# NCD-v1：完整非贡献者独立审查

Unit **Ising 3.3.1**。审者 **/root/peer_audit_c**；唯一新数学作者 **/root/peer_audit_b**。本票只审作者在 **2026-10-12 23:27:42.545894 UTC** 冻结的 NCD-v1，不修改作者正文、来源或任何旧冻结对象。

**完整判决：PASS within the complete exact printed scope。** 全部 NCD1–18、所有未编号证明、两个不同速率实验、原实际观察、有限小时间极限、来源与未声明范围均覆盖。必须数学修订、可选数学修订、阻塞、未决数学异议、审者修补、作者改稿要求、新增数学假设均为 **0**。这是一条 NCD 完整非贡献者、非盲审查，完成后新增 NCD 票 **1**，祖先新增票 **0**。

获支持的结论是一个精确有限机制：原线性 curl 系数完全为零时，完整全根余项仍可在任意固定小磁化邻域具有正、负开集及原实际正部质量。相同例子的原有符号小时间平均却严格为负。因此本票既不接受完整累计费用已付，也不把此例写成 GCL24、原似然上界或三维临界目标的反例。

## 1. 唯一审查对象、角色及连续阅读

四个作者核心对象和辅助回读记录均先核身份，再在本审者独立目录保留原字节接收副本。作者正文的 SHA256 为 8088f60e1fa1fedf9448bfc380aaf3769ad07e6468a8b24a12bb7a4a1c00d612；以下 Git blob 也由实际字节重算核同。

| 对象 | B / LF | Git blob |
| --- | ---: | --- |
| small-magnetization-signs-after-linear-curl-vanishes.md | 22854 / 266 | 748bf393d51a602f729fd1582547a9db22a7f291 |
| personal-source-ledger.json | 32859 / 497 | 3d6d1e35a79da893e16e55c656e28d411c7ec73d |
| remote-source-verification.json | 22072 / 359 | d0157820988608303685e7e9ddd454182d9808fb |
| author-freeze.json | 4138 / 79 | c21d0585b7b3306b4896f12509f6d4abb3740988 |
| post-freeze-self-read-receipt.json | 2591 / 66 | c2561734ce5073f440f0049bdaa48835694cb212 |

我实际完整读取作者四核心 **1201 LF** 和辅助 **66 LF**。主稿全部公式和未编号段落按以下原模型论证重建，不从作者 handoff 的结论摘要、先前 PASS 标签或他人的阅读记录推定正确。

在正式收到 NCD 前，我只做了已冻结的公开 CCS/JVO 旧来源准备；任务主题和公开定位不包含 NCD 参数、公式或证明。我未打开 NCD 未冻结稿，未向 b 提供形成步骤、参数选择、数学修补或作者侧检查。过去的 own-unit 作者/审者身份、b 曾审我的 GHT，以及我同时作为 TCL 作者等待另一条审查的事实都保留；本票不称整个协作关系盲审或与全部祖先无关系。来源中其他研究会话的 /root 名称不等于本线程 root，也不据名称认定本代理贡献。

本审查跨越了一次上下文压缩。根端已确认实际收到了我此前完成四核心、十二直接件 **2937 LF**、两叶图主稿 **447 LF**、旧准备复用 **1155 LF** 和二十一完整 API 体比对的本人状态；这恢复的是本代理既有阅读事实，不是把根端或作者的阅读转给我。当前链另有全部候选的明确分段阅读，以及 GCL/ZMC/VMA/RNI 主稿、GCL 完整审票/接受和两叶图主稿的再次完整阅读。逐次 chunk 未保留的旧读域不补造 chunk 或时间；重复读取不增加独立票或不同来源总行数。两份既存行政 manifest 原样保存，后来重核也只记为行政重核；压缩缺口不被推断成其他执行者写入。精确新鲜、历史本人全读、准备复用和元数据界限另见本票个人来源账。

## 2. NCD1–4：同一个有限原模型、两流和输出

NCD 使用 [GCL1–6、18–21](https://github.com/TheorySwampland/ising-model/blob/ec9fb1b2b71308030761029bf08154f1f190d4fd/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.9/work/gram-covariance-linear-curl-actual-payment.md) 的有限自由零场 pair ferromagnet，完整非负源 \(w\)、\(F=Gw\)、固定适配 \(q_iF_i\le w_i\)，并明确保留整个观察空间 \(0<\rho=\|\sqrt QG\sqrt Q\|_{\rm op}\le1\)。主张的两个实例均有两正率、两正根权和有限正耦合；不存在零根或零分母约定的漏洞。

归一化自旋计数 \(Z_U=2^{-|U|}\sum_\sigma e^{\sum J_e\sigma_e}\) 正好对应完整 factorial current 权重。\(W_{xk}\) 的两源集为 \((\{x\}\triangle\{k\},\varnothing)\)；物理 \(x=k\) 标记在奇偶相消后仍保留。正偶数、所有更高整数占据、第二流和完整正支撑连通条件全在。补域 \(Z_{\Lambda\setminus C}^2/Z_\Lambda^2\) 与源正规化 \(F_k^{-1}\) 没有删去。当前未把它换成奇偶支持、单流或重新挑选的端点律。

每个 \(B_C\) 对称且逐条目非负，但本论证未要求其 PSD。所有 ordered 标签，包括 onsite 和重合标记，均纳入 Hilbert–Schmidt 范数。活跃根属于 \(C,D\)，故 \(g(C,D)\ge q_k^2>0\)。展开两个原 \(Q_k\) 副本给
\[
\sum_{k,C,D}\frac{4f_k^2}{T_0}Q_k(C)Q_k(D)g(C,D)=1,
\qquad
T_0=4\sum_kf_k^2\|E_{Q_k}B_C\|^2 .
\]
这是均值之后平方、全根总正规化和恰好一个 \(g\)。NCD3 的 \(a_k^2\)、整个 \(H_{k,\varepsilon}\) 与 NCD4 外因子 \(2\) 因而逐项对应 GCL20，而非新的外层后验律。

原 \(O_t=ts+B_t^{\rm raw}\) 来自一个原零场 Ising 样本及独立原噪声。实际密度保留
\[
p_tR_C^2R_D^2
=\varphi_t e^{-tq_\Sigma/2}\zeta_{C^c}^{\,2}\zeta_{D^c}^{\,2}\zeta_\Lambda^{-3}.
\]
再用真正全空间删信号密度 \(p^0_{C,t}=\varphi_t e^{-t(q_\Sigma-M_C)/2}\zeta_{C^c}\)，指数合并恰为 NCD4 的 \(e^{-t(M_C+M_D)}(p^0_C)^2(p^0_D)^2p_t^{-3}\)。两个 \(R^2\) 共享同一个输出；有限和中的 \(g\) 消除没有产生独立观察或新的 \(g^{-1}\) 概率。

## 3. NCD5–7：完整两自旋原律及真正零线性 curl

单边零场归一化配分函数是 \(\cosh J\)。根 \(k\) 的 singleton 只能来自重复物理源 \(x=k\)，其原权为 \(1/[F\cosh^2J]=1-r\)。完整双点的重复源两流总权是 \(\cosh^2J-1=\sinh^2J\)，不同源的总权是 \(\sinh J\cosh J\)；二者相加后除以 \(F\cosh^2J\) 正好为 \(r\)。这里确实求和了全部允许的两个整数流。NCD5 与 [RNI25 的原校准](https://github.com/TheorySwampland/ising-model/blob/ec9fb1b2b71308030761029bf08154f1f190d4fd/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.9/work/root-covariance-inverse-moment-curl-reduction.md) 一致，旧归属保留。

两标记的唯一随机差是 \(q_je_{jj}\)，因此
\[
\Gamma_k=r(1-r)q_j^2(e_{jj}\otimes e_{jj}).
\]
唯一非零四标签全为 \(j\)，交换定义 \(\Xi_{ij\ell m}=\Gamma_{ij;\ell m}-\Gamma_{i\ell;jm}\) 的第二、第三标签后完全不变。故两根的 \(\Xi\) 都精确为零，\(\chi_\Xi=0\)，不是忽略重合标签后的人为消失。与此同时 \(\Gamma_k\ne0\)、\(K_k^0\ne0\)；稿中因此没有否定使用这些另有初值预算的估计。

我按两个 \(\bar B_k\) 的所有矩阵条目重新求和。根 \(1\) 的平方范数是 \(q_1^2+2r^2q_1q_2+r^2q_2^2\)，根 \(2\) 对称。乘原 \(f_k^2=q_kF^2\) 后得到 NCD7 的 \(4F^2[q_1^3+q_2^3+3r^2q_1q_2(q_1+q_2)]\)。正根、正 Gram 与完整 \(T_0\) 均未退化。

## 4. NCD8–11：精确 posterior、两个协方差项与全 curl

NCD8 的 \(\zeta\) 和物理 \(\mu_i\) 直接来自两自旋配分函数。删去根后保留的是原单点场 \(h_j\)，其均值为 \(\tanh h_j\)，没有补偿场。由原 \(Q=(1-r,r)\) 和两个原 \(R\) 计算 \(a=V/\zeta^2\)、full-component 后验质量 \(\beta=r/V\)，所得 \(\delta=\beta-r\) 与 \(v=\beta(1-\beta)\) 的分母均为正。NCD9 的 \(\widetilde B=q_j\delta e_{jj}\) 因而是原归一化求和的精确结果。

直接的 \(a\le1\) 检查也成立：固定 \(h_j\) 后最小化 \(A\cosh h_k+B\sinh h_k\)，给 \(\zeta^2\ge\cosh^2h_j-r^2\sinh^2h_j\)，它减去 \(V\) 为 \(r(1-r)(\cosh^2h_j-1)\ge0\)。本有限例甚至无需把一般场比较的外部证明当作新前提。

两种 score 的 \(k\) 坐标相同。记 \(\vartheta_j=1-2\mu_jT_j+T_j^2\)，两 \(\omega\) 之差为 \(q_j\vartheta_j\)。用二点分布的精确 covariance 等于方差乘两个差，得到
\[
K_k=q_j^2v_k\vartheta_je_{jj},\qquad K_k^0=q_j^2v_0e_{jj}.
\]
直接平均 \(\omega=M-\|d\|^2\) 得稿中的完整 \(\gamma_k\)。没有把标量 \(\gamma\) 的符号传给 \(K-K^0\)。

对 [VMA19 的完整 row curl](https://github.com/TheorySwampland/ising-model/blob/ec9fb1b2b71308030761029bf08154f1f190d4fd/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.9/work/variable-mark-mixed-curl-absorption.md) 而言，\(\operatorname{Cov}_\pi(B,d_k)=0\)，另一个 \(q_j^{3/2}v_kT_je_{jj}\) covariance 只有在两个导数标签同为 \(j\) 时可能进入，并在反对称差中自行相消。剩下的恰为 \(jjk\) 和 \(jkj\) 两个相反条目，故范数平方的系数是 **2**。这核实了 NCD10 的全部 ordered entries；不是先丢 covariance 再做 curl。由于 \(\Xi=0\)，这里的非线性 \(N\) 就是全部 \(\mathcal A^E\)。

把这些式子代入 NCD3，完整 damping 给 \(-q_j^2\delta^2\gamma\)，完整 covariance contraction 给 \(-q_j^3\delta(v\vartheta-v_0)\)，非线性平方给其余项。NCD11 的系数与两个负号均正确，不是只保留平方的充分上界。

## 5. NCD12–16：全根四次符号与六次非线性 curl

固定 \(r=1/2,q_1=1/128,q_2=1/2\) 时，适配量为 \(q_1F_1=3/256\)、\(q_2F_2=3/4\)，两者均不超过原 \(w_i=1\)。完整观察空间算子界 \(\rho\le (\max q_i)\|G\|=3/4\) 有效。速率在这个实验内一直固定；它们不是常源对应的相同比例速率。

NCD7 的括号在这里是 \(265265/2097152\)，乘 \(4F^2=9\) 得所列 \(T_0=2387385/2097152\)。我逐项核过这个全根数值，无 source/root 省略。

各函数为有限实解析函数。原 \(\delta=-v_0h_j^2+O(\|h\|^4)\)，\(\gamma(0)=q_k+rq_j\)，而
\[
v_k\vartheta_j-v_0=-2v_0[(1-r)h_j^2+rh_kh_j]+O(\|h\|^4).
\]
因此 damping 与 covariance 的四次项合并为
\[
-v_0^2q_j^2\{[q_k+(2-r)q_j]h_j^4+2rq_jh_kh_j^3\}.
\]
非线性 curl 的平方从六次开始，\(a_k^2=1+O(\|h\|^2)\)，所以 NCD13 的完整四次系数和六次余项正确。该余项只对固定有限模型、固定有限 \(\varepsilon\) 成立；若让 \(\varepsilon\) 随场发散，不属于稿中量词。

乘两根各自原 \(f_k^2\) 后才作符号判断，确得 NCD14 的多项式，且 \(C_*=256/265265\)。在 \(x=-2u,y=u\) 上括号为 \((-1/2+17\lambda+16\lambda^2)u^4=-59u^4/256\)；在 \(x=0,y=u\) 上为 \(97u^4/64\)。这给 NCD15 的 \(59/265265>0\) 与 \(-388/265265<0\)。\(\varepsilon=0\) 也成立；由 GCL21，此时无任何线性或 cross 项遗漏，正号不是 Young 的人为额外平方制造的。

沿正射线令 \(Y=\tanh u\)，实际 full means 精确为 \(\mu_1=-3Y/2+Y^3/2\)、\(\mu_2=Y^3\)，单点均值同趋于零。根 \(1\) 在 NCD10 的范数贡献是六次，根 \(2\) 是十次；完整原权给 NCD16 的极限 \(18/265265>0\)。所有这些是固定模型的场趋零事实，未取体积、临界或规定空间源的极限。

## 6. NCD17 及未编号原 pair 正部：真实观察质量

\(\mathcal G_\eta\) 同时要求四个实际诱导模型的全部物理均值小于固定 \(\eta>0\)。各均值连续且在零场为零，因此它含一个真正输出邻域；它也是每个实际 \(C,D\) 的小磁化事件的子集。这里只在原输出上乘一个指示函数，没有条件化后重设观察律或选择质量。

NCD15–16 的严格极限和连续性给其中正、负的有界开集，正区还可保持 nonlinear curl 非零。两正率使物理场与观察坐标之间的线性变换可逆。每个 \(t>0\) 的原 \(p_t\) 在整个输出空间严格为正，所以每个开集有正实际概率。分量后验、均值、score 和固定矩阵在该模型中有界，且 \(a\le1,\Xi=0\)，故两个正部期望与原非线性平方期望均有限。稿中的二维 Gaussian 密度下界 \(c_\eta|V|(2\pi t)^{-1}\exp[-t(q_1+q_2)/2-L_\eta^2/(2t)]\) 也成立：在选定正球上用 \(\zeta\ge1\) 即得。

这些常数可依赖模型、\(\eta,\varepsilon\)。没有关于 \(\eta\) 随临界空间尺度缩小的统一正质量，也没有原选择门的宏观质量。时间上每点正、全局有界，给任何固定有限 \((0,T)\) 上严格正且有限的正部、负部累计积分；这没有决定有符号积分的符号。

有限正权和的正部满足 \((\sum w_i x_i)_+\le\sum w_i(x_i)_+\)。这是 convexity 加正齐次性，**不要求**这里 \(\sum 2\Pi_0R_C^2R_D^2=1\)。应用于 NCD4 正好给稿中全根正部不大于原 pair/root 正部的式子。它保留了原非归一权，并没有把右边伪装成新的概率期望或声称等号。因此原 pair 正部也不能单凭 \(\chi_\Xi=0\) 被删为零。

## 7. NCD18：原有符号平均的负号与全部限序

真实同一零场 Ising 样本保留在
\[
h_i(t)=q_it\,\sigma_i+\sqrt{q_it}\,Z_i .
\]
只有原 raw noise 坐标独立；稿中没有把相关物理自旋变独立。固定模型下 \(t^{-1/2}h_i\) 在每个有限 Gaussian 矩中趋于 \(\sqrt{q_i}Z_i\)。所以四次单项的 leading mean 是 \(3q_i^2t^2\)，混合 cubic-linear 项的 leading mean 为零。原自旋 drift 是更高阶，未从实验删去。代入 NCD13 即为
\[
-\frac{24v_0^2}{T_0}
\left[f_1^2q_2^4\{q_1+(2-r)q_2\}
+f_2^2q_1^4\{q_2+(2-r)q_1\}\right]<0.
\]
因固定球内余项是 \(O(\|h\|^6)\)，其期望是 \(O(t^3)\)；球外用固定模型的有界完整 bracket 及原有限 Gaussian mixture 小时间尾控制为 \(o(t^2)\)。这是合法的局部展开加尾部通过，不是无根据的全空间形式 Taylor 交换。固定 \(\mathcal G_\eta\) 的补集避开零场某球，故乘其指示后的极限相同。

于是完整实际 signed remainder 对充分小的正时间严格为负，其从零开始的累计积分在同样足够小的 terminal times 也严格为负。时间区间可依赖模型、\(\varepsilon\) 和固定门。未从此取得跨模型共同窗口、固定正时间发散、或非局部组件律的无限体积极限。

另一个比例速率实验取 \(q_1=q_2=2/3\)，适配等号成立且 \(\rho=1\)。对根 \(1\) 的 \(h=(-3u,u)\)，NCD13 的四次系数确为 \(q^3/32>0\)。原该根及其各 pair 都正权，因而逐根正部的实际结论成立。正文明确没有把这一逐根结果扩为比例速率的全根正号；也没有把非比例实验的全根结论移给规定的临界 Gaussian rate。

## 8. 全部编号的覆盖表

| 编号 | 本完整票核查结果与边界 |
| --- | --- |
| NCD1 | PASS：原归一化 \(Z\)、两 factorial currents、完整连通和重复物理源。 |
| NCD2 | PASS：均值后平方、全根 \(T_0\)、一个 \(g\)、全部 ordered 标签。 |
| NCD3 | PASS：整个 nonlinear square、damping、field-dependent covariance 和 \(a^2\)。 |
| NCD4 | PASS：原 pair 恒等式、共享输出及实际 \(p^{-3}\) 指数。 |
| NCD5 | PASS：完整两流求和给两 component 概率；归功 RNI 校准。 |
| NCD6 | PASS：精确 rank-one covariance、全碰撞 \(\Xi=0\)，其余初始 covariance 不为零。 |
| NCD7 | PASS：完整两根 \(T_0>0\) 的显式求和。 |
| NCD8 | PASS：原两自旋和真正删域的 field partition、means。 |
| NCD9 | PASS：精确原 posterior、正分母及直接 \(a\le1\)。 |
| NCD10 | PASS：全部 score covariance 与两个 ordered curl entries、系数 2。 |
| NCD11 | PASS：两个非 curl 项均保留的完整 bracket。 |
| NCD12 | PASS：固定适配率与全空间帽；明确非比例范围。 |
| NCD13 | PASS：精确四次系数，固定模型/固定有限 \(\varepsilon\) 的六次余项。 |
| NCD14 | PASS：原根权先求和后的 quartic 与完整 \(C_*\)。 |
| NCD15 | PASS：正、负场极限；\(\varepsilon=0\) 也成立。 |
| NCD16 | PASS：原 nonlinear norm 六次正系数，另一根十次。 |
| NCD17 | PASS：固定小磁化门内实际正部/负部/nonlinear 质量及有限累计。 |
| NCD18 | PASS：原相关样本/噪声的小时间 signed 负系数与局部尾部证明。 |

未编号的比例速率例、正部有限和比较、实际 Gaussian 正球下界、analytic parity、有限可积性、全根/逐根区别、source/角色/metadata、全部未付项也在本票中逐段核查，没有把编号之外的限制排除于审查范围。

## 9. 旧结论、比较范围和未支付问题

RNI 已有 inverse-response/constant-mark 子项和两自旋 PSD 校准；VMA 已付完整 mixed block 的累计 terminal absorption；[ZMC](https://github.com/TheorySwampland/ising-model/blob/ec9fb1b2b71308030761029bf08154f1f190d4fd/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.9/work/zero-field-matrix-covariance-actual-payment.md) 已付 \(K^0\) 子项；GCL 已付初始 full covariance 与原实际 linear curl。NCD 未重新声称这些结论，也没有把已付的 \(K^0\) 整项混回新“未付”内容。

GCL24 要求的是原 \(\int_0^T\mathcal R_{N,\varepsilon}\) 对每个 terminal \(T\) 的共同累计上界，且继承的 swapped-score 适用区间仍为 \(T\rho<1/4\)。它不要求实际正部为零，也不要求正部仅由 \(\chi_\Xi\) 支付。NCD18 在这个有限例中给出相反的 signed 小时间方向，具体排除了把 NCD17 误读为 GCL24 反例的可能。

所排除的有限快捷断言确实被反证：完整全根 bracket 点态总非正；其点态正部仅被有限倍的 \(\chi_\Xi\) 控制；或者其 actual positive-part expectation/time integral 仅被有限系数乘 \(\chi_\Xi\mathcal L\) 控制。这里 \(\chi_\Xi=0\)，而相应正量严格正。它不排除使用非零 \(\Gamma\)、\(K^0\)、其他初始张量预算，或通过真实 signed cancellation 完成的估计。

两份叶图比较主稿是有限去重阅读，不是本票采用的新定理前提。[LME](https://github.com/TheorySwampland/ising-model/blob/ec9fb1b2b71308030761029bf08154f1f190d4fd/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/leaf-moving-entry-obstruction.md) 的 deleted-leaf zero-entry 泄漏与 [LSN](https://github.com/TheorySwampland/ising-model/blob/ec9fb1b2b71308030761029bf08154f1f190d4fd/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/leaf-star-actual-norm-payment.md) 的 pointwise norm 增长/actual single-component 支付均没有这份 centered-curl 消失后的完整全根 signed bracket 计算。它们的各自独审/接受链未在本票新读或采用。这里只支持有界已读范围的不同结论判断，不支持全球或全仓首创。

JVO/CCS 的 main、完整审票和真实接受在我正式 NCD 接收前的 source-only preparation 已实际全读；当前核实为相同原字节。JVO 是实际全根 conditional matrix variance 的有限类障碍和模型依赖小时间延续，未证明 fixed-time 或 signed-curl 发散；CCS 支付其方向/operator score-covariance 与 multiplier，仍保留 matrix variance/energy 和 signed contractions。两者仅用来核 NCD 的比较与范围，没有成为 NCD5–18 的隐含前提。batch35 的其余 FLE/BCX 等结果仅属报告导航，未从标题采纳。

原实际附件费用、原初始门/选择正质量、原响应、一般同输出累计余项、moving tensor、临界三维规定 Gaussian 源及完整 non-Gaussian conformal scaling limit 均未由 NCD 支付。没有无限 \(Q_k/\Pi_0\) 构造或 volume/time/critical 交换。原 O1–O5 保持 OPEN。

## 10. 本票读源、保护与最后交付边界

本人的不同来源总读域是十二直接 main/review/acceptance **2937 LF**，两叶图比较主稿 **447 LF**，旧本人准备的 JVO/CCS 六件 **1013 LF**，另 batch35 报告 **142 LF**，共 **4539 个不同 LF**。再次核定义的重复读域另列，不再相加。完整 API 取回和字节相等是独立行政动作，不计算为语义阅读；当前完成的二十一原体逐字比较也不增加数学读深。

没有声称本票重新全文审阅 GCL 的 E8/AM/CJN/SE50、RNI 的 DSS、RSM 或所有更远祖先。一般旧定理通过已读的直接完整接口及其完整票/接受采用；NCD 的新有限例和所有新系数则在上文直接重建。作者的 source ledger 读深只作为作者披露，不转成我的读深。

本次所有数学均为手工推导核查，没有数学程序、数值/CAS/枚举/仿真、收到的 helper 或 Git CLI。uv run --offline python 只做文本、JSON、路径、字节与时钟管理。根 AGENTS.md 通过固定 P76 原体读取；没有读取 AGENTS2。只新写本独立审查目录，作者对象、旧 source-only preparation、TCL 作者原件及其他 unit/canonical/remote/Forum 均不改。

最终本票的自身全文读取、完整源账/remote 核对和实际冻结由后续独立记录绑定；此正文不预签作者接收或 root 采用。作者必须在正式冻结交付后实际全读本票与对应账本再另行接受。最终判断仍是 **一张、完整、严格范围内 PASS**；正部有限机制不升级为原 signed 费用支付或原始问题解决。
