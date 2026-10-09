# QST 完整非作者审查：完整实际共同停止时的新自由自旋

2026-10-09 UTC，Ising 3.3.4。审查者：audit_response。结论：**PASS，无必修改请求**。本票只审 QST1–7 的应用范围补全；不为 QVL、OQ、KS、N、MC、FT 或 B37 采用合同增加独立票，不声称证明原始三维非高斯共形极限。

## 1. 冻结对象、角色与实际阅读

审查绑定作者三原件，路径均在本 scratch 根；没有修改任何作者字节。

| 对象 | bytes / LF / CR | Git blob | SHA256 |
|---|---:|---|---|
| next-batch-full-common-stop-fresh-spin.md | 12079 / 95 / 0 | 0ae74c68f7692adb94d2798277bb5fb2ac6bf3cc | b88c046a1839fab97e00e5f7f59a04a12111424eefea461b474a06f849dbc08b |
| next-batch-full-common-stop-fresh-spin-sources.json | 31198 / 691 / 0 | 5d56e2430255915454aeff5492d755ae1198de64 | eb5564729306983d090a7dc72f137ca8a9f306d516ffd5f1ea5a454bd480dd75 |
| next-batch-full-common-stop-fresh-spin-freeze.json | 4316 / 76 / 0 | c6fee2a39b7454b19f683c71c986492adbf0a043 | 38fadacadbe3d8d4aa13f7cae4617bb9261366e853ea0ae1139a6b8127f10f31 |

Root 提出了 QVL 与实际几乎处处有限停止的组合以及可数有限删边图核的关键构造；audit_scale 核验、发展并写稿。因此二者均为形成贡献者。本审查者在作者冻结前只进行了另行冻结的前提阅读，没有读发展稿、没有给该组合或核构造的证明步骤，也未参与作者稿形成。现独立完整阅读主文 95 LF、来源账 691 LF、作者冻结记录 76 LF，逐式重构 QST1–7。本人此前是 FMV 的非作者审查者以及 CDT 的非作者审查者；这些身份不能代替本次审查，也不产生祖先新票。

前提阅读的时间分层严格保留。作者冻结前的独立准备已保存为 prepare-common-stop-fresh-spin-response 三件：新读 OQ 主文 1–192、完整审稿 1–165，N-v2 主文 1–150、原 root 审稿 1–83，KS 主文 1–106，合 696 LF，其中 KS 的完整 146 LF 早在 CDT 审查已读。QVL 主文 283 LF、NI 完整审稿 124 LF 的全文阅读来自刚完成的 FMV 审查，现按已读范围复用。那次 FMV 还完整读取 MC 主文 199 LF 及其 19 LF 自审说明；这里保留为耦合机制的实际阅读，不把自审称为非作者审。B37 QVL 合同 116 LF 和 FMV 主稿 171 LF 也仅为已读范围比较。

本次作者冻结后，另外新完整读取 FT 主文 172 LF，作归属与范围去重。没有把作者账中的 audit_scale 新读 1082+125 LF、其保留 287 LF 或 peer 审稿者的祖先阅读迁移到本人名下。没有新读外部 ADS 原文；KS 的外部输入按其明示合同继承。来源账逐条区分以上读域，完整保留作者原 JSON 结构与历史空绑定；不以当前候选审查改写 B37 原账。

## 2. QST1：原概率、四个物理标记与停止约定

固定每个实数 $R>0$，取原完整 Gaussian $w_z=\exp(-|z|_2^2/(2R^2))$。其总质量 $W=\sum_z w_z$ 有限，故 $X=\sum_z w_z\sigma_z$ 是有界随机变量，$0<V=E_GX^2<\infty$。稿内 $\delta=(3V^2-E_GX^4)/(2V^2)$、$c=E_GX^4/V^2=3-2\delta$ 与旧 QVL 一致。零场铁磁正源四阶界及 $E X^4\ge V^2$ 给 $0\le\delta\le1$、$1\le c\le3$；因此 $\mathcal B(\delta)=\min\{1,3(2\delta-\delta^2)/c\}$ 非负且有限。

四物理标记的质量 $w_aw_bw_xw_yg_G(abxy)/(cV^2)$ 总和为一。物理标签允许相同；只在实际 current source 集合中作 XOR 抵消。给定这些标记，两真实整数流的边界为 $(abxy,\varnothing)$，名义 NS source 从 $(ab,\varnothing)$ 开始。这里不能换成实际 $(ab,xy)$ 两流，也不能把独立目标原 $P$ 的标记 law 当成 $Q$。主文明确保持两种奇偶回答、所有标记和固定环境兼容顺序，正确。

共同停止 $T$ 发生于名义 sources 已消失，或在下一条候选查询边删除后将分离物理目标时的**回答之前**。后一条边没有被回答，也没有被删除。实际允许回答的索引恰为 $k=0,\ldots,T-1$；若另采用更早的允许停止，导致该允许退出的最后已答边仍计入其对应图。主文没有在 $H_T$ 里误添分离边，也没有 $T+1$ 费用。$a=b$ 给空名义轨迹 $T=0$；$x=y$ 给无目标分离障碍。重复标记不是需要另删的零概率例外。

## 3. QST2：实际有限而非有限期望

OQ4 的原逐路径 origin 计数适用于原 NS 查询、两色名义更新和真实 positive-support union。取非负测试函数为常数一，每个 query origin 在原整数两流根分量 $K_a\cup K_b$ 中；每条边只答一次，每个 cubic 顶点至多供六条 incident 查询边。于是 $N_T\le6(|K_a|+|K_b|)$。同一分量被两个根命中时按原约定重复计数，孤立根也保留，所以只产生安全的上界。Double-even 回答消耗一个 incidence，不会逃过计数。CP 的附加擦除不是这些 physical 查询边，不能混进本式。

KS §2 的有限性适用于每个固定有限偶 source 对，不局限于无源或两点 source。其机制是以固定有限 T-join 作有界正的 parity 倾斜、再切换有限边，继承两自由无源 currents 的分量有限性；有限修改至多连接有限多个有限分量。这里只用各固定 source 的几乎处处结论，没有让路径长度随 $R$ 变化后仍冒称一致常数。每个 $(a,b,x,y)$ 给有限 source 集；标记空间可数，故逐 tuple 的零概率异常集合在原归一 $Q$ 混合下仍为零。

因此 $U<\infty$、$N_T<\infty$，QST 的零基索引给 $N_T=T$。还须排除名义 source 活跃却没有可用查询边的非正常终止：这是 KS-A/N-v2 已包含的实际可行性结论，不是只凭图计数忽略的额外假设。OQ/KS 的同一实际 law 与 N-v2 §1 的显式有限共同停止相容。结果是 $F_T$ 几乎处处为有限边集，而非 $E_QT<\infty$；后者没有证明，本稿也没有使用。固定 $R$ 后可数混合不要求标记距离、$U$ 或寿命具有任何统一矩。

## 4. QST3–4：同一物理图上的旧预算

QVL19 已在同一个完整源、临界自由态、proper $Q$ 下给出非负的普通 source variance 损失级数上界 $\mathcal B(\delta)$。这里 $H_{k+1}$ 只比 $H_k$ 少本次实际查询边。铁磁单调性给每项非负，且总相对损失在 $[0,1]$。由实际 $T<\infty$，逐样本有限望远镜求和准确得到

$$
\ell_T=\frac{V_w(G)-V_w(H_T)}{V}
 =\sum_{k<T}\frac{V_w(H_k)-V_w(H_{k+1})}{V},
\qquad E_Q\ell_T\le\mathcal B(\delta).
$$

这不是把 cylinder 收敛直接升成未证明的整个停止图极限。主文正确采用已构造的实际临界 law，引用 QVL 自身的有限源、有限 horizon、有限盒及源截断 passage；随后仅做有限 telescope。QVL §5 本已明说有限 $T$ 的这条等式，归属没有被新署名。任一更早实际共同停止的损失被同路径 $\ell_T$ 支配，故其期望界继承，不需要另付概率质量或改变 $Q$。

## 5. QST5：可数图核、同一个耦合与全部记录独立性

对每个固定有限边集 $F$，KS 的有限正 Gibbs tilt 给原自由态及 $G-F$ 的真正自由态，既有 MC/QVL source-adapted FK 耦合给同一个 joint spin law $K_F$，使所有确定 $|f|\le Aw$ 的 source cost 不超过 $A^2[V-V_w(G-F)]$，且正源 $f=w$ 取等。该机制是对子 FK 分量采用 source 权重选择上层符号；它不是逐坐标 spin martingale，也不需要把 covariance difference 当 PSD。MC 的原完整正文支持这一接口，19 LF 伴随说明只是自审。

无限体积的固定 $F$ 构造可从有限盒耦合紧性取一个子列。上侧 marginal 收敛到原自由态；下侧通过固定有限边 tilt 收敛到 $G-F$ 的自由态。每个被 $Aw$ 支配的 probe 是 product spin 空间上的有界连续函数，其尾绝对值由 $A\sum_{z\notin\Lambda}w_z$ 一致控制。因此对同一个已选极限 joint law，各 probe 的平方费用界均可通过。无需为不可数 probe 集分别选不同核，也无需未证明的 FK 分量统一大小矩。审查确认这里的“一核适用于全部固定有限 probes”比逐 probe 独立选 coupling 更强，稿内使用的是前者。

有限 lattice edge sets 是可数集。固定 $w$ 后，为每个 $F$ 选一个上述 $K_F$，就得到离散可测核。先抽完整真实 $Q$ 样本 $\Gamma$，其中含所有物理标记、两整数 currents 及停止记录，再条件于 $\Gamma$ 使用 $K_{F_T(\Gamma)}$。有限 query set 的映射可测；null infinite-run 集上可指定 $K_\varnothing$，其上边际仍是同一原自由态。由此，对任意 spin event $A$ 与任意完整记录 event $B$，

$$
\Pr(\sigma\in A,\Gamma\in B)=
\int_B K_{F_T(\gamma)}(A\times\Omega)\,Q(d\gamma)
=\mu_G(A)\,Q(B).
$$

故上侧 spin 与**全部**整数流记录独立，而不只与 $F_T$ 独立。下侧条件 law 为真正 $\mu_{G-F_T}$，是新自由自旋；它不是原 currents 的 Edwards–Sokal 条件符号，也不是某个已有偏置 replica。这个 joint extension 保持原 $\Gamma$ marginal 完全为 $Q$。核依赖完整记录只通过有限 $F_T$ 并不损害对完整记录的独立结论。

稿内给出的备选有界 horizon 论证也成立：使用相同的 $K_F$ 时，$F_{T\wedge n}=F_T$ 对每个有限寿命样本最终恒等；固定 $R$ 的 $W<\infty$ 控制所有有界向量费用。此处不需要 $ET$，也不能借此交换 $R\to\infty$、源截断和外盒极限。直接可数核构造已足够，故不依赖这种额外限序。

## 6. QST6–7：常数、概率质量及可积性

对确定有限 probe 家族，逐坐标使用同一 $K_{F_T}$，再除以同一个原 $V$ 并求和，得到 $E\|Y_G-Y_{H_T}^{\rm fresh}\|_2^2\le(\sum_jA_j^2)E_Q\ell_T$。这给 QST6 的 cost 与 $W_2^2$ 上界；不存在不受控制的交叉项，也不需要将随机 adaptive probe 插入界。若所有 $A_j=0$，两向量恒零，公式仍成立。

对完整记录任意有界 $Z$，上侧独立性先给精确的 $E[Z\Phi(Y_G)]=E_QZ\,E_G\Phi(Y_G)$，然后 Lipschitz 与 Cauchy–Schwarz 给

$$
\left|E[Z\Phi(Y_{H_T}^{\rm fresh})]-E_QZ\,E_G\Phi(Y_G)\right|
\le \|Z\|_\infty\operatorname{Lip}(\Phi)
\left(\sum_jA_j^2\right)^{1/2}\sqrt{\mathcal B(\delta)}.
$$

常数没有缺失 $c$：proper $Q$ 已为概率，$\mathcal B$ 本身含正确四阶归一化。这里也没有 FMV 的 mismatch 选取质量 $m$；其相应分母不能搬来。反过来，本界不能在不付条件化概率的情况下宣称对每个固定 marks/history 都以同一 $\mathcal B$ 成立。

$\Phi$ 不要求有界并无漏洞。固定 $R$，$|Y_j|\le A_jW/\sqrt V$ 在双方 marginal 及构造的 joint law 下确定成立；Lipschitz $\Phi:\mathbb R^d\to\mathbb R$ 满足 $|\Phi(y)|\le|\Phi(0)|+\operatorname{Lip}(\Phi)\|y\|$，故各期望有限。稿内没有要求这些确定上界对所有 $R$ 一致，也没有从单个 probe 界得出 supremum、Schwartz 尾、Sobolev norm 或随机无限家族结论。对任一更早实际 common stop，同一 countable-kernel 选择及损失支配给相同形式。

## 7. 去重、边界与元数据核验

QVL 主审已给有限 horizon 新自由自旋预算、有限 $T$ 损失等式和固定有限图的极限核。OQ4 已给 origin 计数，KS/N 已给同一实际 law 的有限停止。FT 的完整正文早已包含随机删除几何独立的 fresh-field coupling 及在其额外 envelope 下更强的场拓扑结论。本稿的正面内容是把这些已证接口明确应用于这里的**完整共同停止、proper $Q$、有限确定 probe 向量**。依这批实际阅读，可接受作者“应用范围补全”的定位；不是新 stopping theorem、新 FK coupling、新普遍场拓扑定理或全仓库首创声明。

B37 QVL 合同仍保持其原明确采用的有限 horizon 范围，不能因为本后继补充而倒写旧 actor 的读域或先行采用状态。FMV 是原重实验 $P$ first-mismatch 完成和不同选取图的结果，本稿未把它当数学前提。外部 ADS 输入没有在本次另获全文审票。

元数据独立核对作者三件、其 10 条来源本地 bytes/SHA/blob、8 条原固定 $0f69e1252499d10e4ca9a07afd793b5ed85b4745$ canonical 绑定及完整树 $f4f41f54cf39ab71b17a23f7c8e017c63272106b$；保留两条 scratch 比较来源的 null binding，不倒填后继发布路径。另核本人保留读过的 MC 主文及 SELF 说明的本地身份与该树绑定。原 QVL 四件嵌入内容、两条 navigation 删除后的精确原串恢复、四条作者继承 B37 record 均只做身份/结构核验；嵌入 ancestor metadata 不是本人的 fresh proof 阅读。作者账完整原结构保存在本审来源账，reader-specific reading 另列。

结论 **PASS，无数学或必需范围修订**。QST 不支付 $P$ 在 $T$ 之后的完成历史，不删除 CP 的额外 core，不产生由原 currents 条件生成的独立自旋，不去掉逆源系数，不给宏观正捕获、合法正 terminal odd trial、尺度一致 Binder 下界或原始非高斯共形极限。数学程序、枚举、模拟、旧 checker、收到 helper 执行、新远端请求均为 0。全部 Python 仅以 uv run --no-project python 作本地身份、JSON 结构与已存树绑定核验；未修改仓库、作者原件或既有冻结件。本审稿、来源账和冻结记录在交付前完整读回并重新核身份。
