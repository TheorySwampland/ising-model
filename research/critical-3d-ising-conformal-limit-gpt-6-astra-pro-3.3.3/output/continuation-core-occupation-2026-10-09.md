# CP/KR/CO 接续：原始历史的核心补偿与完整占据

2026-10-09 UTC。Unit：**Ising 3.3.3**。本批采用 [CP](../work/target-core-partition-and-reciprocal-history.md)、[KR](../work/fk-domination-of-compensated-native-occupation.md)、[CO](../work/certified-core-reference-occupation.md) 及三份完整非作者审稿，均 **PASS、0 必改**。原始三维临界 Ising 非高斯共形标度极限目标仍 **OPEN**。

本批接通两项此前不能直接组合的机制：CP 构造只累计核心内部查询的实际源倒数补偿；KR 用真正第二真空流和奇桥 killing 将全历史参考过程接到物理 FK 簇；CO 再加一个可实施的附件连接点认证规则，使 CP 的原外部核与该 FK 几何相容。因此得到完整内部寿命上的补偿占据及晚时钟尾，并在原 Q 法则下推出不依赖确定性时钟预算的带折扣 TV 界。核心内部的逆折扣、无权费用与所需 KL 率仍须另外支付。

## 1. 同一个原始模型、源与两种正确的标记法则

有限论证先在零场自由铁磁图、固定 \(J>0\)、度数至多 \(\Delta\) 上进行，\(t=\tanh J\)。原模型的临界立方格取 \(\Delta=6\)。所有源系数在删除边时保持不变：
\[
W=\sum_z w_z,\quad X_w=\sum_z w_z\sigma_z,\quad
V=EX_w^2,\quad F_z=E(X_w\sigma_z),\quad
\pi_{ab}=w_aw_bG_G(a,b)/V,
\quad c=EX_w^4/V^2=3-2\delta,\quad\alpha=W^2/V.
\]
固定实 \(R\) 后恢复全部 \(w_R(z)=e^{-|z|^2/(2R^2)}\)，并使用它自己的原 \(W,V,F,\pi,Q\)。

P 的生成标记与 indexing targets 分别服从原 \(\pi_{ab}\)、独立原 \(\pi_{xy}\)，两流边界为 \((a\triangle b,\varnothing)\)。Q 的四标记密度为
\[
\frac{w_aw_bw_xw_y\,g_G(a\triangle b\triangle x\triangle y)}{cV^2},
\]
实际第一流被移源，第二流仍为初始真空。两律都运行原 **nominal \((a\triangle b,\varnothing)\)** 查询策略。后续第二边界按真实已读答案更新，不能每步重置真空。物理重复标记保留，只有边界用对称差消去。

共同停止 T 在 nominal 正常完成，或下一条边删除会分离 x,y 时的答案之前。其他允许的答案即使触发 likelihood、retention 或 clock 退出，也完整计入其查询前费用。由此不能把原 Q 偷换成成功条件律，也不能删除末次 overshoot。

## 2. CP：历史分区恒等式与一致的目标保留核心

### 有限分区揭示的真实费用

使用奇偶高温分区 \(\mathscr Z_H(A)\)，而非缺失 cosh 因子的整数流分区。逐边真空递推给 DH 全局费用
\[
e^{C_k}=(1+t)^{n_{\rm nb}(k)}
\frac{\mathscr Z_{H_k}(0)}{\mathscr Z_G(0)},\qquad
n_{\rm nb}(k)=b(G)-b(H_k),
\]
其中 b 是有限图 cycle rank。归一化 \(\widehat{\mathscr Z}_H=\mathscr Z_H/(1+t)^{b(H)}\) 虽逐个至多1，原分母仍会很小。实际立方子图给 \(\widehat{\mathscr Z}_G(0)\le e^{-\kappa_*b(G)}\)；不能用未定义的无限分区商消掉历史。

CP5 的固定耦合有限 cactus 给一个明确校准：在到达同一个最终核心以前，可以查询任意多已被破坏的外部真空圈，保持 \(\chi=1\)，却有
\[
e^C\chi=[(1+t)/(1+t^\ell)]^m\longrightarrow\infty.
\]
该原策略前缀在两律中的条件概率为 \((1+t^\ell)^{-2m}>0\)，所有早期查询均 \(p=q\)。这是最终核心不足以决定旧补偿因子的逐路径例子；其稀有性、标记权重和源归一化仍在，未被当作临界三维平均反例。

### 新核心过程与每个真实 erasure 因子

CP 令 \(B_k\) 始终保留两 targets，只在内部查询后取目标所在分量并擦除真正单连接点附件。外部查询保留原核且 \(B_k\) 不动。原 source 的奇偶投影在外部查询下逐路径不变；两 source sectors 的外部因子相同：
\[
v_k=\chi_ks_k,\quad v'_k=\chi_ks'_k,\quad
s_k=g_{B_k}(A_k),\quad s'_k=g_{B_k}(A_k\triangle x\triangle y),
\quad Z_k=s'_k/(cb_0s_k),\quad b_0=G_G(x,y).
\]
擦除可依赖两色已读答案，其 common factor \(\theta_{\eta,\xi}\le1\) 在答案之后保留为 killing。定义只计内部非桥的
\[
C_k^B=\sum_{j<k\wedge T,\ e_j\in B_j,\ {\rm nb}}
\log\frac{1+t}{1+tG_{B_j-e_j}(u_j,v_j)}.
\]
CP9–10 证明
\[
\boxed{L_k=e^{-C_k^B}/s_k\ \text{为 P 超鞅},\quad
L'_k=cb_0e^{-C_k^B}/s'_k\ \text{为 Q 超鞅},\quad Z_kL'_k=L_k.}
\]
它们的初始共同质量为 \(\alpha_B\le\alpha\)；\(B_0=G\) 时精确等于 \(\alpha\)。内部非桥的参考第一 bit 是 Bernoulli \(t/(1+t)\)，允许奇桥的 retained mass 为 \(t^\eta\theta\)，第二 bit 保留原条件核。外部查询则保留整个原共同核。有限分区 bookkeeping 中，已擦除 piece 必须冻结在擦除时的图；以之后进一步删除的 piece 替换它会使公式错误。

在每个 target 自己的核心上用已证 SFN minor，再做原 target 求和，得到
\[
\boxed{E_Q\sum_{k<T,\ {\rm nb}}s_k^2d_k\le l/c\le\delta/c,\qquad
d_k=|q_k-p_k|.}
\]
这里的 l 是原普通源方差损失。目标依赖保留在和式内，所以不需要 RB 的 routed-target 因子，也没有创造一个目标独立的观察核。CP14 的确定性总预算版本保持为
\[
E_Q\sum_{k<\sigma}(a_ke^{-C_k^B})^{2/3}d_k
\le(l/c)^{1/3}(M\alpha_B A_*)^{2/3},
\quad Z_k<M,\quad\sum a_k\le A_*.
\]
[完整 CP 审稿](../work/review-target-core-partition-and-reciprocal-history.md)核验全部 CP1–14、cactus、两色答案、目标求和及实际临界限序。

## 3. KR：全局补偿参考与物理 FK 的完整寿命占据

DH 的全局 \(K=e^{-C}/v\)、\(K'=cb_0e^{-C}/v'\) 满足 \(K\,dP=K'\,dQ\)。除以原初始质量 \(\alpha\) 后，参考生成标记真正服从独立 \((w_a/W)(w_b/W)\)，targets 仍是原 \(\pi_{xy}\)。

KR 预采样完整原第二真空奇偶场 \(\zeta_2\) 与独立 edge uniforms \(U_e\)。参考非桥第一 bit 用 \(U_e\le t/(1+t)\)，允许奇桥只在 \(U_e\le t\) 时存活。固定完整过去 cylinder 后，第二色未读部分保持真实残余源条件律。故
\[
\omega=\zeta_2\cup\{e:U_e\le t\}
\]
支配全部存活已读正边。有限 cycle-space count 识别它为原物理自由 FK：cluster weight 2，\(p=2t/(1+t)=1-e^{-2J}\)。这是既有 FK 机制在该 killed 原策略上的具体应用。

每个存活查询前起点都在 \(\omega\) 的 a/b 簇中，每个顶点至多作起点 \(\Delta\) 次，包含 killing-query 的起点。因此对确定性 \(f\ge0\)，
\[
\boxed{E_Q\sum_{k<T}K'_kf(z_k)
\le\frac{2\Delta W}{V}\sum_z f(z)F_z,\qquad
E_Q\sum_{k<T}K'_kw(z_k)\le2\Delta W.}
\]
立方格常数为 \(12W\)。旧确定性全寿命预算已有 \(\Delta\alpha W\)；新结果改善其额外源因子，二者可取小，不能宣称此前全寿命有限界从不存在。

FRA 已证原 FK rooted mass 的指数平方矩，KR11 因而给实际完整 origin clock \(A_k=\sum_{j<k}w(z_j)\)：
\[
\boxed{E_Q\sum_{k<T}K'_kw(z_k)1_{\{A_k\ge L\}}
\le4\Delta W(1-2u)^{-3/2}
\exp[-uL^2/(4\Delta^2V)],\quad0<u<1/2.}
\]
其尺度为 \(\sqrt V\)，不是固定倍数 \(\lambda_R\) 上自动趋零的尾。[完整 KR 审稿](../work/review-fk-domination-of-compensated-native-occupation.md)逐项核实原双流核、初始 root average 和尾常数。KR 与 HC 的组合仍保留 \(\Xi=e^C\chi\)：
\[
E_Q\sum_{k<\sigma}(w(z_k)/\Xi_k)^{2/3}d_k
\le(L_*l/c)^{1/3}(2\Delta MW)^{2/3}.
\]

## 4. CO：在保留原外部核时接通 CP 与 FK 占据

不能直接把 KR 的正边支配搬到任意 CP 擦除：外部原第一 bit 可以是概率1的奇桥，CP 在那里不额外杀死轨迹。CO 给一个可实施的充分规则来处理这一点。

从 \(B_0=G\) 开始，历史证书只记录“查询时属于核心，且至少一色答案为正”的边。只有当一个可擦除附件的连接点已经经这些历史边连到原 a 或 b 时，才允许擦除它。由内部桥断开的整个无 target 分量可另行删除，因为它已无回到核心的连接。证书留存已经查询的边，不随剩余图删除而消失。

两个逐路径不变量是：核心里的每个 nominal source vertex 都有该证书；每个仍连接核心的外部 piece 只能在一个已认证连接点接触核心。内部正答案扩展证书，外部答案即使改变核心 source，也只能在已认证点改变。于是所有存活 **内部** 起点都位于同一个预采样 \(\omega\) 的 a/b 簇内，外部第一 bit 继续使用完整原核。

以 \(I_k=1_{\{e_k\in B_k\}}\) 表示内部查询，答案后的全部 \(\theta\) killing 保留。CO9–11 证明
\[
\boxed{E_Q\sum_{k<T}I_kL'_kf(z_k)
\le\frac{2\Delta W}{V}\sum_zf(z)F_z,\qquad
E_Q\sum_{k<T}I_kL'_kw(z_k)\le2\Delta W.}
\]
同一 rooted moment 给内部时钟 \(A^B_k=\sum_{j<k}I_jw(z_j)\) 的上式 Gaussian 型尾，常数相同。这里是内部时钟，不能替成可能更大的外部加内部总时钟。

把这个真正 CP 占据与 CP13 原 source-square 费用接合，在 \(Z_k<M\) 的查询前 sector 上对 \(d_k\,dQ\) 用 Hölder，得到
\[
\boxed{
E_Q\sum_{k<\sigma,\ {\rm nb}}
\bigl(w(z_k)e^{-C_k^B}\bigr)^{2/3}d_k
\le(l/c)^{1/3}(2\Delta MW)^{2/3}.}
\]
无需预给确定性时钟总预算，也无需假设无权费用测度有限。末次允许答案照计。追加内部晚时钟条件时，右端的 \(2\Delta W\) 可换成相应尾界与它的较小值。[完整 CO 审稿](../work/review-certified-core-reference-occupation.md)核验认证规则、真实 exterior 核、两色 cylinder、killing 起点及全部限序。

结果只针对这个规则；没有证明任意 CP erasure 的同一 FK 支配。其精确逆 tilt 仍为 \(1/L'_k=Z_ke^{C_k^B}s_k\)，且立方格 \(C_k^B\ge\kappa_*n_B(k)\)。即使源尺度下右端为 \(O(\delta_R^{1/3}R^2)\)，也不能删除左边 \(w_R^{2/3}e^{-2C^B/3}\) 后与原必要无权下界比较。

## 5. 同步采用的新来源与各自保留的缺口

[peer334/335 接入](../input/core-occupation/peer334-335-intake/intake.md)和[P32 接入](../input/core-occupation/p32-intake/intake.md)原字节保存。本批 root 全读的是两份 memo198/212 LF，不冒称重新全读其全部 peer 原稿；接入者实际原件阅读与原完整审稿另有精确记录。

| 已有新输入 | 已付范围 | 对本批仍需保留的条件 |
|---|---|---|
| peer334 AF/RA/EA | 实际 first-change affinity；matched 与 endpoint-complementary certificate 的 union 费用已付，同原 H 必要正占据定位到其补集 | 不给补集 core 的无权费用上界，不给逆补偿矩 |
| peer334 UC | 固定微观耦合、原记录平均的一般有限图反例 | 核心度数无界、内部源为零，不是实际 cubic Gaussian 平均反例 |
| peer335 DS | 在未证 BH 下，全实尺度二点与 source/capacity 分支、对数衰减 Binder 下界及端点紧性 | BH 不能当实际无条件事实，也不能移植到历史删除域 |
| peer335 DC | 指定二点必要条件与两个传播充分窗口仍不足的辅助构造 | 没有实现最近邻 Ising DLR/current/四点 tensor，不能作原模型反例 |
| P32 GI/TP | prospective covariance guard 下，每个固定 R 的 whole KL、rare overshoot 可积性；common terminal overshoot 指数支付；确切 IM/IP-H 上的 logarithmic ceiling 与带尺度损失 late moments | 所需次对数率、绝对 source 下界、完整未保护 T 与逆补偿仍未付 |

P32 的记号是 \(N_1=cQ\)、\(Z_{\rm GI}=cZ\)。其每个已读 post-answer 保持 \(\kappa\ge\rho\)；HC/RB 允许末次跌破 \(\rho\) 的整段观察不自动属于它。CP/KR/CO 的完整 T 也不能直接改称 P32 guarded observation。本批已更新 guarded fixed-R 可积性的真实前沿，没有继续把这项已付结果写成缺口。

装配时 main 的 P33 新研究叶已只读核对并完整保留；其 source-annihilation/high-covariance 的具体组合由后续接入和 CK 独审处理，本批不借入尚未完成的 CK 推导。已审 DP 平面预算亦另成自然批。

## 6. 采用、并发与原始目标

CP 作者 new_unit_intake、审稿 foundation_audit；KR 作者 transport_review、审稿 new_unit_intake；CO 作者 foundation_audit、审稿 transport_review。旧祖先作者身份及冻结前公式公告均公开，未供新证明的公告接收不虚增作者或审票。Root 给研究方向与范围，未供 CP/KR/CO 新推导；本次全文接收三主稿与三审稿共1199 LF，另接入两 memo410 LF，采用记录不是第四票独审。

八冻结包共194件、六规范数学正文与 [Gaussian 实际回执](../input/core-occupation/gaussian-interface-publication-receipt.json)逐字保留。旧稿的待审状态和历史未付句不回写；后继结论由本报告准确更新。[采用审计](../input/core-occupation-source-audit.md)、[精确清单](../input/core-occupation-source-manifest.json)与[来源目录](../input/core-occupation/README.md)列明身份、阅读和实际执行。

初始装配父为54c00422ec49feb9ffc016ab7e60c7b707b82b2d，真树7c8652a9a133f3b5901995802e5406db8f7ea59a。三导航只作可精确逆删的插入，发布前刷新实际远端，按 expected-parent 非强制 CAS，并逐叶保留未声明内容、逐件回读完整正文。成功回执只在这些步骤真实发生后生成；本报告不预填成功。

原[完整题面](../input/problem.md)要求实际临界模型的固定正非高斯幅度、固定纯幂归一化的全实网格唯一随机分布极限、全部 Schwartz 混合矩、规范二点、OS/欧氏/反射正性/聚类以及完整 Möbius/SCT 协变。上述补偿和占据定理都没有完成这一联合目标。后续继续研究原费用中的源与逆折扣，而不把条件分支或辅助参考法则的有限上界写成原问题的证明。


### 后续并发第101批的实际接入

发布前远端已至ba331f4cfc94aa2237281fbc65d2e5bcce6d911d，真树dc42a73b5328966c79d36426f5990ca45e2676ad。与初始装配父相比，70条变化中17条属于同unit，包括三导航和14个新叶。本批新证明路径无冲突；三个旧导航都只增加了第101批段落，逐字逆删验证后重新插入本批导航，全部新旧正文保留。

Root 另外全文读取第101批[报告](continuation-retained-query-information-2026-10-09.md)148 LF和[采用审计](../input/retained-query-information-source-audit.md)58 LF，精确原串保存在本批remote-observation记录。按该报告的范围，AEC在原NS付清匹配/端点互补union的小系数全部KL，TPC在TIP自己的法则上重建crossing信息；二者都有完整非作者审查。这里没有把206 LF报告阅读算成四篇新数学正文全读，也没有把TIP的源对不变量安到原NS。CP/KR/CO冻结输入与上述证明均未改写；后继费用研究须保留AEC已经支付的sector，而非继续称该部分完全未付。
