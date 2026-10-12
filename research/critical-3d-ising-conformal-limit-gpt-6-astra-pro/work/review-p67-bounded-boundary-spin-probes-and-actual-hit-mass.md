# CB-v1 完整独立审查：bounded boundary-spin probe 与原实际 hit mass

Unit：**Ising 3.3.1**。审者：**/root/peer_audit_c**。候选唯一新论证作者：**/root**。日期：2026-10-12 UTC。

## 1. 判决、对象与贡献边界

**PASS，限于 CB1–18 与完整正文实际声明的有限/固定删域不等式、原选择权重下的充分响应证书及 growing-cut 证书限制。必改 0，阻塞 0，未解决数学异议 0，审者修补 0，作者稿在审查中修订 0。** 此结论不接受一个未证明的 CB18 正下界，也不宣称已支付实际 NS 正响应、P60.28 或原 O1–O5。

唯一候选为 /workspace/scratch/feb981e0eb0a/p67-boundary/bounded-boundary-spin-probes-and-actual-hit-mass.md：13,453 bytes，197 LF，CR 0，末尾 LF；SHA256 4ea8848c9f7957c5dd6948f92eb16dbb56e6413fcc8aa40af1f398f3f4d44acb；Git blob 2bdc8b2dad1dab4f9ec4a8edcd968011fae6c03b。明确作者冻结时间为 2026-10-12T12:55:20.839061+00:00。

本轮实际全文读取该主稿 197 LF、作者来源账 256 LF、作者 freeze 64 LF、remote-source-verification 110 LF，共 627 LF。各完整显示没有残留截断。另据实际需要读取和复读下述来源，没有只审 sine 的某一行或只沿用已有 PASS 标签。

我此前是 FCB 和 BCV 作者，也是旧 NB/P64 的审者。在 root 形成 CB 期间，我只接受了 ordinary labelled Wick、CFK first-spin 合同与 bounded 旧文重复搜索的来源准备任务；未收到 CB 公式、未冻结正文或推导，也未提供 CB 的证明或修补。正式冻结交付后才读取此候选。本审查不是主题盲审，但属于新 CB 对象的 noncontributor review。作为旧 FCB/BCV 作者，我不能给这两项旧成果增加独立票；本票只属于 root 的新 CB。

此前来源准备的内容和身份保持在 collective-probe-source-prep。该准备确实包含旧 Wick/CFK 适用范围的说明，并非假称从未接触主题。这里没有把来源定位或旧合同的读回改记成 CB 形成贡献，也没有用我的旧作者/审者身份替代新稿的逐式检查。

## 2. 精确来源与实际阅读

所有直接源的本地字节均重新匹配作者账中的 size、LF、SHA256 和 Git blob。P66 的四件 main/review 在固定 commit a054f7fd1cfd2441b4cb831ac1f384be3a6e2bd5 由我通过 GitHub plugin 另行取得完整 body，并逐字节匹配 canonical copy。其余五件在紧接本审查之前的个人旧来源准备中由我在固定 7ff512d8cf5a69fa91b8282a1420848d311578e8 取得完整 body 并核对；本次复核同一身份，不虚称再次网络获取。

下表的“此前全文”只指我本人确实读过，不继承作者、他人或 source label 的阅读。直接九件各有本人全文记录，总计 1,768 LF；当前 CB 阶段新增读域明确列出，共 658 LF。完整读取和逐式审查是不同事实：旧来源作为注明范围的输入采用，不在这里重新颁发其全部祖先的票。

| 来源 | 精确 blob | 本人实际读域与使用 |
| --- | --- | --- |
| own/work/lee-yang-fourth-defect-repair.md | bb854aa000696fafc27750f16fdf4bef8399287e | 此前来源准备全文 117 LF；本轮 LF73–113。采用 §3 的普通 labelled switching/Wick；不采用更强第四缺陷上式、Lee–Yang 产品或 endpoint 多尺度结论。 |
| own/work/review-endpoint-tightness-gaussian.md | 3e79f0aa1bc9c6df24ccdad17103e9d6248cd32d | 此前全文 51 LF；本轮身份复核。其原文明确为自审，不能作独立祖先票。 |
| own/input/sources/endpoint-tightness-gaussian-alternative.json | e0cc77315cafb7f4cdabdf94afdbde6c9ccd24cd | 此前全文 102 LF；本轮身份复核。仅 source attribution 与错误旧 import 的范围。 |
| peer336/work/current-fk-completion.md | bcbf5e6f78a4c0690b70fbdae0c89cd13d2d329a | 此前全文 350 LF；本轮 LF1–35、123–174、276–330。原 base joint、F11 signs、固定 complete-component/source passage。 |
| peer336/msg/current-fk-completion-review.md | 07bd84d90ebf07038b6f313ba83ec99fc6174f55 | 紧接本任务前的来源准备全文 211 LF；本轮身份复核。完整审稿绑定同一 main SHA256；不继承该审者的全部 primary 阅读。 |
| own/work/boundary-covariance-mass-across-actual-hole-cuts.md | 8fd05bde038d1561bd034d1db78dcf734a9638c5 | 本轮已发表主稿完整 272 LF；此前作为其作者全文自读。只采用原 law 与 hit-level cut/color/padding 合同；FC21 正前提不被采用。 |
| own/work/review-p66-boundary-covariance-mass-across-actual-hole-cuts.md | 789f44c4a96e85c2e5554d2477d80474be1313a7 | 本轮 canonical 完整 203 LF；其 raw 审稿此前作者接收时全文读过。已发表版本的链接迁移不改变审查数学。 |
| own/work/fixed-cut-boundary-covariance-certificate-vanishes.md | f1e3c4caad5b4ed934b6f36b6f72706d4b206604 | 此前作为其作者全文 271 LF；本轮固定 P66 body 核对。只作不同证书范围比较。 |
| own/work/review-p66-fixed-cut-boundary-covariance-certificate-vanishes.md | bfd5d74f87a9ffa8df83e6ddffda553cad80c55a | 刚完成 BCV 作者接收时全文 191 LF，连同 ledger470/freeze253；本轮固定 P66 body 核对。不是本稿的正输入或新 CB 票。 |

own 前缀为 research/critical-3d-ising-conformal-limit-gpt-6-astra-pro，peer336 在该前缀后加 -3.3.6。完整路径、源 commit、SHA256、个人阅读阶段和远端核对记录在配套来源账中。

另外，本轮实际读 peer333 BCR §9 至结尾 LF343–365，blob 0e24bf5a671649e37ac7e7d18f29f3251c197035，核清固定完整根记录后的真 double-vacuum finite-hole kernel 和 source 恢复；我此前已本人全文读过其 365 LF。这是 23 LF 的当前补读，不把它记成当前全文复审。

没有为 CB 新读完整 ADS、ADC、Newman–Wu、ADTW/HJK 或 colored-FK 非渗流 primary 证明。普通有限 switching 的仓库证明直接读过；CFK/FCB 的完整已存在审查及其采用范围直接读过。这足以明确本审查的输入边界，不等于递归认证所有旧引文。

## 3. CB1–5：有限 sine 下界及重复标签

有限 free、zero-field、finite ferromagnetic pair law 的设定准确。非零非负 a 给
\(v_a=\sum_{u,v}a_ua_vG_L(u,v)\ge\sum_u a_u^2>0\)；
非负 f、a 与 GKS 给 \(b(f,a)\ge0\)。没有除以一个可能为零的相关系数 b。CB2 的标量 \(\tau\) 与第二原 replica \(\tau'\) 在稿中分开。

对 CB4，展开 \(M_fM_a^{2k+1}\) 后每个系数非负。每个 monomial 有 \(2k+2\) 个 labelled occurrences，包含一个被指定的 f 槽。即使这些槽落在同一物理顶点，它们仍是 Wick pairing 的不同标签。普通 switching 证明保留 parity 抵消后的物理标记，因而可以逐项使用其上支配；GKS 给原偶数自旋乘积非负。

在 Gaussian pairing 求和中，f 槽恰好与一个 a 槽配对，选择数为 \(2k+1\)；剩余 \(2k\) 个 a 槽有 \((2k-1)!!\) 种配对。每项 source contraction 都是 \(b(f,a)v_a^k\)。因此总系数正好是 \((2k+1)!!\)，既无额外 factorial，也不要求 f 与 a 的物理支撑分离。\(k=0\) 就是 CB1 的二阶恒等式。

CB3 的 sine 展开可以在有限图逐项积分，因为两个 source sums 都有确定有限界。对 \(k\ge1\)，绝对值余项的上界为
\[
 \frac{\tau b}{\sqrt{v_a}}
 \frac{(\tau^2/2)^k}{k!}.
\]
这里 \(v_a^k\) 与分母中的 \(v_a^{k+1/2}\) 相消；\((2k+1)!!/(2k+1)!=1/(2^kk!)\)。对余项取绝对值会把本来有利的正号项也一并支付，方向正确，不需要逐点小角度约束或截掉大的 \(M_a\)。

从领先项 \(\tau b/\sqrt{v_a}\) 减去全部该余项，恰得
\[
 \tau(2-e^{\tau^2/2})\,b/\sqrt{v_a}.
\]
指定开区间 \(0<\tau<\sqrt{2\log2}\) 使常数严格为正。其端点没有被用作正界，也没有声称常数最优。当 b=0，CB4 使所有相关混合矩为零，CB3 的零结论合法。

这些步骤只对普通零场铁磁侧边缘使用 Wick。没有用到那条曾被否定的一般 all-order 第四缺陷上界，没有给 selected/current-conditioned law 赋予 Wick，也没有用一份 signed-source Lee–Yang 假设。f、a 的非负限制贯穿混合系数展开；本稿不声称可免费去掉它。

## 4. CB6–8：确实下界同一个 base CFK hit mass

CB 的 base construction 与 CFK 一致：独立原温度 spins \(\sigma,\tau'\)，\(q=\sigma\tau'\)，doubly aligned 边的局部 coin 参数 \(1-e^{-4J_e}\)。F11 的条件独立公平性属于完整 \((q,\Omega)\) 下第一 replica 的 complete-component signs。不是条件 \(\Omega\) 下 overlap colors 的独立性。

CFK 原有限设定写正耦合；CB 允许零耦合的扩展没有缺口。删除零耦合边不改变 Ising law，且其 coin 从不打开；保留所有顶点即可。断开图上的 free law 是各块乘积，同一 first-sign 构造仍有效。重复 marks 与 isolated vertex 的自连接约定没有被删除。

给定 \((q,\Omega)\) 以及所有碰 A 的 component signs，\(F(\sigma_A)\) 已确定。若 z 的 component 避开 A，其尚未揭示的第一 sign 仍独立且均值零，故条件混合期望为零；若碰 A，绝对值由 \(|\sigma_zF|\le1\) 控制。对这两个事件积分后得到 CB7。没有把非线性的 F 当成线性函数，也没有在条件 overlap colors 中加入独立性。

因此
\[
 |\mu_L(M_fF)|\le
 \sum_z f_z\,|\mu_L(\sigma_zF)|\le T_L(A;f)
\]
对非负 f 成立。CB3 又给 sine test 的非负下界，正好得到 CB8 的两个方向。其期望是同一 \(\mu_L\)，hit 则是包含这份 spin marginal 的同一 \(\mathcal B_L\)。没有换成全格点 spin sample 或自然 sourced 输出 \(\rho\mathcal B\)。

此测试是条件外部积分内的解析工具。CB 并未声称真实 Gaussian pool observer 观察到 A 上的这些 auxiliary spins；也没有用扩大观察场的预测下界去下界原较小观察场。原混合响应的联系留到已经证明的 FCB hit-level 比较。

## 5. CB9–11：正系数 optimum、归一化与单 anchor

每个 quotient 在缩放 a 后不变。有限非空 A 上可以固定 \(\sum a_u=1\)；由 GKS，
\(v_a\ge\sum a_u^2\ge1/|A|\)。
所以分子、分母在该 compact simplex 上连续且分母统一不为零。supremum 存在，并等于对非负有理 dense coefficients 的 supremum。没有用 inverse 的项符号、无约束 signed optimizer 或 growing-domain 的 uniform eigenvalue 下界。

CB8 对每个 a 同时成立，故 \(c_\tau Q_L^+\le T_L\)。另一方向使用 ordinary Cauchy，
\[
 b(f,a)^2\le\mu_L(M_f^2)v_a,
\]
给 \(Q_L^+\le\sqrt{\mu_L(M_f^2)}\)。零 f 和空 A 的约定都一致。非负系数限制在取 sup 时保留；这些 a 是测试系数，不是原生成或目标 ordered-pair prior。

单 anchor 时，给定 \((q,\Omega)\) 的第一 signs 使 \(\sigma_z\sigma_u\) 的条件均值在同 component 为 1、不同 component 为 0。因此
\[
 \mathcal B_L(z\leftrightarrow u)=G_L(z,u)
\]
对真实 base law 成立，也含 z=u。又因 \(M_a=a_u\sigma_u\)、\(v_a=a_u^2\)，CB11 的两个质量相等。这是 finite-law 身份，未推出 fixed-anchor critical 正量。

## 6. CB12–15：原 conditional integral、supremum 与颜色支付

本轮全文重读 FCB 的 FC1–16 后核清：原 \(P_R\) 仍有两个独立 ordered-pair priors；生成 currents 为 \((a\triangle b,\varnothing)\)。完整 raw K、两份内部整数、double-zero boundary、四 marks 和原 NS completion 均保留。只有对这个 complete root record 条件化后，才能由 BCR5/§9 识别真正 double-vacuum exterior，并在根已删除的外部 completion 中使用 \(\mathcal B_{H_K}\)。

这里的 base exterior 不是根重新连接以后整份物理 spin joint 的任意条件边缘。源偏置和选择仍在外层原 \(P_R,Z_\Lambda\) 中。CB 明确调用完整 FCB experiment；这一层次与 source proof 一致。原 \(j^\chi,j^{\min}\) 及 FCB 已允许的 restrictions 才拥有后续 genuine-padding 权利，任意新 completed density 并未被纳入。

CB12 保留原未归一
\(Z_\Lambda=jW_E/\lambda_R\,1_{\{W_E\le\Lambda\lambda_R\}}\)。
解析 source \(f_{K,r}\) 没有替换 Gaussian channel、生成 source prior 或目标 prior。固定 K 后的有限几何 S 在外部抽样前选择；\(\Gamma=\partial_{H_K}S\) 只计 H_K 内边，不把通向 K 的边加回 cut。两侧 covariance 是实际 cut-deleted free side 在原 \(\beta_c\) 的 covariance。

FCB 的 finite comparison 保留两个 replica 的 tilt normalizer平方：
\[
 E_{\mathcal B_H}[1_{\Gamma\ \mathrm{closed}}F]
 =A_\Gamma^{-2}E_{\mathcal B_{H^\circ}}
 [F e^{-2\beta_cN_=^\Gamma(q)}],
 \qquad 1\le A_\Gamma\le\cosh(\beta_c|\Gamma|).
\]
它是子概率恒等式，没有除以 closed-cut 事件概率。对无色 hit-mass 乘积使用整侧 \(\tau'\)-flip，给 \(k_t\)。在删 cut 比较 law 中，两侧 spin/coin 系统独立；关闭 cut 时每个跨侧 pair 都是 BCO 允许的 finite-component-union cut pair。unordered pair 有唯一的 S 端，因而 \(T_ST_T\) 没有额外二倍。

对颜色必须另保留 colored 非负 pair sum。整侧翻第二 replica 交换同色/异色跨侧 pair，保持两侧图和质量，所以其期望同色贡献为 \(T_ST_T/2\)。再在上述原 colored 子概率中用下界 \(e^{-2\beta_ct}\)，才得到
\(a_t=e^{-2\beta_ct}/[2\cosh^2(\beta_ct)]\)。
CB15 沿用这个步骤，没有直接把含 sine 的 signed test 塞进无色 cut 比较，也没有从无色比较免费取得颜色因子。

在 FC12–13 的 hit-product 层，CB10 允许逐个确定 S 插入
\[
 T_ST_T\ge c_\tau^2 Q_S^+Q_T^+ .
\]
两个 Q 非负，因子为 \(c_\tau^2\)，不是 \(c_\tau\)。原条件左侧已经积分 exterior，而且与选取的 S 无关；所以它同时下界每个几何 Q-product 后，才可以取它们的 supremum。不能把 supremum 移进 exterior 期望，CB 没有这样做。

CB13 自带 \(1/V_R\)，再乘原 \(Z_\Lambda\) 恢复 \(P_R\)，正好给 CB15 的第一、第二行。remote mass 不超过完整 pair mass，并保证被计完整 components 离开 \(K^{+r}\)，所以与 \(\mathcal U_{\mathrm{far}}\)、\(\widetilde{\mathcal U}\) 的方向一致。最后 FCB/BCR 已有的
\(\mathcal J_R^\Lambda\ge p_D^2p_1^2\Xi_R^\Lambda\)
仅在原 selector/gate 合同下采用。padding \(p_D=\tanh^2\beta_c\)、原跨根 coin \(p_1=1-e^{-2\beta_c}\)、外部 FK coin \(1-e^{-4\beta_c}\) 没有混用。

原 \(\mathcal J\) 的混合矩分母为 \(\lambda_RV_RW_E\)；\(Z_\Lambda\) 的 \(W_E/\lambda_R\) 和 CB13 的质量平方/\(V_R\) 与 FCB 中同一归一化匹配。没有漏 \(V_R\)、重复一个 \(B\)、除以 \(E j\)，也没有暗中加入 Gaussian \(\alpha_R\) 的响应结论。

## 7. CB16–18：真实上比较、全部 gates 与剩余正前提

对固定 free-domain 两点函数，普通 ferromagnetic domain comparison 的可用方向是 \(G_L\le G\)。于是非负 f≤w_R 下，两侧各自二阶矩之和只计原全格点二阶矩的一部分非负项：
\[
 v_{f,S}+v_{f,T}\le V_R.
\]
它不需要两侧在原未删 law 下独立；独立性只在之前的 cut-deleted comparison law 中使用。也没有为任意有限图套用原齐次 Gaussian convolution ceiling。

CB10 和算术—几何平均给
\(Q_S^+Q_T^+\le\sqrt{v_{f,S}v_{f,T}}\le V_R/2\)。
此上界对每个 S 一致，故取 supremum 后仍为 CB16 的 \(0\le\mathscr Q\le1/2\)。没有 anchor 数量因子，也没有假定该界可以达到。

原 pool 二阶矩已在 FCB20 的来源链给出
\(\|W_E/\lambda_R\|_2\le c_p=\sqrt2/p_D\)；
ordinary Cauchy 给其一阶上界。结合 \(0\le j\le B\)、原 gate≤1 和 CB16，得到 CB17。它保留同一相关权重积分；没有把实际 j 与随机 Q 的均值相乘。\(B=0\)、零 selected mass 与 \(\Lambda=\infty\) 均被同一式覆盖。

固定有限 t 与任意固定许可 \(\tau\) 时，CB15 所有乘数严格为正。因此 CB18 如果在某个明确原尺度族和 gates 上得到证明，确实是该原 mixed coefficient 的充分正前提。稿件没有证明该 liminf，没有指定一个已支付的有利族，也没有用 whole-lattice covariance 当 side covariance 的下界。它也没有把 BCO 更强的 realized-\(\Omega\)-adaptive cut 自由度交给本几何 supremum。

若 finite-valued \(t_R\to\infty\)，CB17 给 weighted Q 的一致上界，\(a_{t_R}\to0\)，故 CB15 显示的 response lower quantity 趋零。这个推论只限制该具体下证书，不是 \(\mathcal J\) 的上界。不存在在 growing t 后取消指数 comparison cost 的一步。

BCV 的 C-product 是各点边界线性预测能量之和的乘积；CB 的 Q-product 是整份 source 与共同非负 boundary coefficient 的协方差除以其标准差，再作未平方乘积。两者不是同一量。CB 没有从 BCV 的衰减反推新 Q 的正性，也没有声称已证明新 Q 的渐近非零或衰减；其实际剩余状态标成 CB18 未付是准确的。

## 8. 固定洞、无限侧、可数选择与限序

先固定原 marks、supported finite complete K、两份内部 integer arrays 和 double-zero boundary，再固定 finite S。有限侧 S 没有极限问题；无限侧 T 是 \(\mathbb Z^3\setminus(K\cup S)\) 的固定 finite-hole free state。BCR §9 明确通过正概率有限边条件化、原 coins 与完整 components 给出其正确 kernel，不要求一个 growing random hole 的统一概率或任意随机无限域的 Gibbs 唯一性。

固定有限 A、非负 coefficients a 时，free outer exhaustion 给其 finite spin marginal 和 \(v_a\) 收敛；同一 \(v_a\ge\sum a_u^2>0\) 防止分母退化。固定 summable f 的 source tails 有确定 \(\ell^1\) 界，所以普通 mixed moments 与 bounded sine test 可以按稿件顺序从 finite sources 恢复。没有在一个无界随机 source 上凭有限型 MGF 收敛直接交换极限。

CB7 的 whole-component signs 在已构造的 fixed-hole CFK law 上直接使用。因而没有把仅仅 finite-cylinder 收敛当成 hit 或完整 component 的收敛。采用的 complete-component passage 是 FCB/BCR/CFK 中明确的额外输入。

给定 K 后，finite S 可数；每个 finite A 上可取非负有理 dense coefficient 集。逐个建立确定的 side inequalities 后，同时取 countable supremum，正好构成可测 Q。无需先交换 random maximizer 与 outer-volume limit，也无需一个跨 growing A 的协方差 inverse 估计。CB16 更直接提供原积分所需的 fixed-R 确定界。

在每个固定 real R，w_R 可和，原 \(V_R,\lambda_R>0\)，\(Z_\Lambda\le BW_R/\lambda_R\)。在该固定实验恢复原 complete-root/mark disintegration 和两个 original ordered priors后，才改变 R、r_R、t_R 或确定性 gate。原 cap、guard、proper stop 和 equality thresholds 在已经构造的原法上评价；没有重新证明或假设有限体积停止规则在等号阈值处连续。

全篇的 finite-scale bounds 不需要一个 \(\delta_R\to0\) 分支或多个 favorable scale families 的交集。它们自身也没有构造这种分支。不存在先把窗口随 R 增大、再取消 fixed-hole/source 条件的隐藏通行步骤。

## 9. 零端点和完整覆盖表

A 为空、某侧为空、f=0 时按 CB9 的零定义，所有后续积为零；CB1–3 只在 a 非零时取正分母。断开 sectors 的 b=0 已在余项中包含。零耦合边如上删除，所有 isolated vertices 仍保留。单 anchor 自连接和原 repeated physical marks 均未删除。\(r=0\) 时 f 是 exterior 上完整 w_R，仍不把 K 算回 side。\(t=0\) 时 \(k_0=1,a_0=1/2\)，与真实断开比较 law 相符。无限 cut 预算不是 CB14 的正常数情形。

下表是同一票的逐式覆盖，不是额外独立票。

| 公式 | 判断 | 核心核对 |
| --- | --- | --- |
| CB1 | PASS | 原零场 side law，非负 sources，\(v_a>0,b\ge0\)。 |
| CB2 | PASS | 有界 sine、固定正 c_tau 范围、与 replica 符号分开。 |
| CB3 | PASS | 全余项有价的非负 tested covariance；b=0 合法。 |
| CB4 | PASS | 普通 labelled Wick，重复物理槽，唯一 f slot 的 \((2k+1)!!\)。 |
| CB5 | PASS | factorial、variance powers、absolute series 和指数常数。 |
| CB6 | PASS | 同一实际 base CFK 的完整 component hit，所有顶点保留。 |
| CB7 | PASS | 给定 q/Omega 后只揭示碰 A 的 first signs，非 hit 消失。 |
| CB8 | PASS | 非负 f 求和与 sine 下界，同一个 spin marginal。 |
| CB9 | PASS | positive-coefficient quotient，实际 side covariance，空 A 约定。 |
| CB10 | PASS | compact simplex、countable supremum、ordinary Cauchy。 |
| CB11 | PASS | 真 base connection identity 与单 anchor 归一化。 |
| CB12 | PASS | 原未归一 Z、原 selector、两 priors 与完整根字段。 |
| CB13 | PASS | geometry-only finite cut，真实两侧，\(1/V_R\)，sup 可测。 |
| CB14 | PASS | 原 cut/color/padding/attachment 参数各处于正确层次。 |
| CB15 | PASS | 先 conditional integral 后 sup，两个 c_tau、单 colored half、原 J 分母。 |
| CB16 | PASS | 只用 upper domain GKS，二侧 source variance 之和≤V。 |
| CB17 | PASS | 原 pool 二矩，相关 Z 内积分，全部 gates，一次 B。 |
| CB18 | PASS as explicitly unpaid sufficient premise | 固定 t、同一实际 scale family 的未付正量；不当作已证结论。 |

全部 197 LF 的非编号正文也已覆盖：有限设定、两个复制符号、sine 推导、无限侧 source passage、所有 degeneracies、原 observer、source attribution、role history、growing-cut 结论和非结论。作者 ledger/freeze/remote verification 的身份、角色与 actual-reading 声明均以可核字节、已知自身接触史和明确归属审核；他人的未亲读祖先不改记为我的阅读。

## 10. 冻结与原研究的边界

没有向作者提交新证明、替换正文或修补建议，原四件保持冻结。报告与来源账将在实际完整自读后另立 review-freeze，随后才发送 verdict；未来作者接收、root adoption、canonical integration 或发表不预记。

当前新结果是一个具体、正确的 bounded spin-test/hit-mass 下界及其在已付原 cut comparison 中的应用。实际要使它推进原正响应，仍需要 CB18 在原 weight 和实际 deleted sides 上的正下界。完整 current KL、P60.28 的特定余费、正 fourth-defect floor、纯幂指数、full-mesh 唯一非高斯场、所需 OS/clustering 与完整共形协变都没有由此解决。

审查只用了书面数学、原文读取、只读 GitHub 取源、literal scratch copies 和自行 text/hash/JSON 账务。Python 均为 uv run --offline python；没有数学程序、numerical smoke test、simulation、enumeration、CAS、received helper、remote/forum action、canonical/peer 修改或 AGENTS2 阅读。

**最终判决：对这份精确冻结 CB-v1 完整 stated-scope PASS；必须修订和未解决数学异议均为零。本票只审新 CB，不给旧 FCB/BCV 自增独立票，原 O1–O5 保持 OPEN。**
