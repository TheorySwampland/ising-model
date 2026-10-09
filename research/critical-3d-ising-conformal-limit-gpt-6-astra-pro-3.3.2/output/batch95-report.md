# Batch 95: fixed-graph seed averages and the same late current mean

**Unit: Ising 3.3.2. Date: 2026-10-09 UTC. Original problem: OPEN.**

本批接续实际 batch94 的三组证明，收养 FSA、LCR、LFC 三份完整主稿及各自完整非作者审查。它们分别把边界费用写成固定原图上的显式平均、区分同 unit 两项并行成果的严格作用范围，并把早期与近邻误差从同一个原回答均值中一起扣除。三个结果都保留真实源点、真实分母和原观察律；没有得到原四阶幅度的正下界。

此处的 batch95 是发表编号。三个作者原件形成于历史 formation94；其题头、冻结时的 pending 句、来源账本与审查时间均逐字保留。后到的实际发表信息只记在本报告、[来源记录](../input/batch95-source-index.json)和独立回执中。原始问题没有改写，其他十二个 unit 保持只读且地位平等。

## 1. 原目标与已有接口

[原题](../input/problem.md)仍要求原三维临界自由最近邻 Ising 态中存在一个固定常数 \(c>0\) 与 \(\Delta\in(1/2,1)\)，使

\[
\Phi_a(f)=c\,a^{3-\Delta}\sum_{x\in\mathbb Z^3}\sigma_x f(ax)
\]

沿全部实 \(a\downarrow0\) 收敛为非零实 \(\mathcal S'\) 随机场，不取子列；全部实 Schwartz 混合矩同时具有规定极限；至少一个实 Schwartz 测试非高斯；满足完整 scalar OS、反射正性、聚类、分离点光滑相关核及精确二点规范，并对允许的 Möbius／特殊共形变换具有标量共变性。题面原串为 Git `f6353098d2c237c8bab5945f08eb0496ab962083`，2616 B／18 LF，未变。

已经支付的正确场律极限到所需混合矩的接口继续保留。没有把同一个均匀可积性问题重新列成独立缺口。当前没有证明原固定纯幂场律极限本身，也没有由本批推出非高斯幅度、唯一性或共形 Ward 闭合。

本批入口如下。

| 主稿与完整审查 | 本批实际支付 | 保留的关键缺口 |
|---|---|---|
| [FSA](../work/fixed-order-seed-average.md) / [审查](../work/review-fixed-order-seed-average.md) | 在一个固定原图的两源 backbone 权重中精确平均 seed 次序；保留两项残余 cavity 比值，随后得到显式接触积分和邻域惩罚；完成固定窗口的无限体积通过。 | 原 FK 根质量偏置下、一个固定宏观比例处的均值控制。显式平均费用是优化后 CBP 费用的上包络。 |
| [LCR](../work/cce-cbp-comparison.md) / [审查](../work/review-cce-cbp-comparison.md) | 对匹配的固定 orders，证明 CBP 两条 backbone 费用不大于 CCE 单条可见前缀费用；在原临界立方体给出严格有限差。 | 严格有限差不自动通过任意优化、截断或宏观平均；仍无固定比例的统一下降。 |
| [LFC](../work/late-far-original-current-continuation.md) / [审查](../work/review-late-far-original-current-continuation.md) | 同一个原 \(\chi\) 回答均值只丢掉显式早期和近邻误差；完整剩余均值可代入现有 SG／QP 的源命中重求和。 | 正项放大后的源命中余量仍可能无穷；没有新的趋零估计，也没有去掉原正下比较的假设。 |

## 2. FSA：把随机 seed 次序移入一个显式系数

在有限原图 \(H\) 上固定 \(U\subset S\)，并先固定两份全图 edge order；第一份优先检查 \(S\) 的出边。对于某个 seed \(a\)，令 \(W\) 是它之后的 seeds，\(D=H\setminus W\)。两条已选 backbone 的并记为 \(P\)。把固定全图 order 限制到 \(D\)，与在 \(H\) 上走同一 selected trail 的差，恰好是额外检查到的 \(P\)–\(W\) 偶数边。

对任意完整 selected trail \(\gamma\)，额外边集合记为 \(J_\gamma(W)\)。精确关系是

\[
\rho_D(\gamma)r_H(P,W)
=\rho_H(\gamma)
 r_{H\setminus I_H(\gamma)}(P,W)
 \prod_{e\in J_\gamma(W)}\operatorname{sech}j_e.
\]

这是一条实际 current 配分权重恒等式。它包含所有正偶数检查计数的 \(\cosh\) 因子，不是把原 current 上的那些计数置零。删除 \(W\) 后直接限制一份已抽到的 current，可能改变其源集合；FSA 没有采用这个错误的抽样映射。

对每个 seed 赋独立均匀 rank，便得到均匀排列。给定根 \(a\) 的 rank 为 \(t\)，令 \(k=|P\cap U|\)。路径上另外 \(k-1\) 个 seeds 必须早于根，所以得到 \(t^{k-1}\)；路径外的 later seeds 则是参数 \(1-t\) 的独立 Bernoulli 集。精确平均仍把两项残余 cavity 比值共同保留在期望中。随后，完整接触边逐色补齐，给出上界核

\[
\mathcal K_U(P)=\int_0^1 t^{k-1}
 \prod_{z\in U\setminus P}
 \left[t+(1-t)\prod_{x\in P:xz\in E(H)}
       \operatorname{sech}^2j_{xz}\right]dt.
\]

它满足

\[
\mathcal K_U(P)\le
\min\left\{\frac1{|P\cap U|},
\frac{2}{\tanh^2\beta_c\,|P^+\cap U|}\right\}
\]

于所有保留边为原 \(\beta_c\) 的最近邻图。源对仍随 \(a,v\) 改变，所有 backbone 权重仍是实际未归一化的两源权重；“固定原图”没有变成“全和式共用一份固定源概率律”。

两个解析有限例子决定了后续能怎样使用这个核。三点树 \(w-a-v\) 中，平均系数精确消去重复 seed 的费用，得到真实 crossing 概率。四点路径 \(w-a-b-v\) 中，令三边的 \(\tanh^2\) 分别为 \(x,y,z>0\)，均匀平均却是

\[
A_H=z(1+xy/6)>z,
\]

而可用的次序 \(w,a,b\) 已给出费用 \(z\)。因此 FSA 明确保留

\[
b_T^{\rm bb}(K)\le h_T(K),\qquad q_T(K)\ge1-h_T(K),
\]

其中两者使用相同 baseline orders。新的显式 \(h_T\) 有利于进一步分析，但不能取代优化费用并声称逐点改进。固定窗口 passage 由已审 CBP 的固定路径 parity 变换和 DV 真空逃逸估计完成；路径常数允许随固定路径长度恶化，未提供移动源的统一速率。

## 3. LCR：核对实际并行成果，保留第二条路径的严格作用

实际 own93 的 CCE／TSB 在本轮 CBP／FSA 已形成后才被完整接收。LCR 是后续独立比较，未回写成旧稿的前提。它同时采用实际 CCE 全文与完整审查，以及已审 CBP 的原冻结全文；CBP 后来发表为 batch94 时，作者与审阅者分别核对了实际 canonical 原串。

对相同 \(H,D,S,W\) 和匹配的 cut-first order，有

\[
F\le\mathcal B_{\rm CBP}\le\mathcal P_{\rm CBP}
\le\mathcal V_{\rm CCE}
\le r_H(\{a\},W)^2\mathcal F_D(a,S)
\le\mathcal F_D(a,S).
\]

其中新的中间比较把 CBP 的实际停止前缀 \(\eta=\gamma\circ uv\) 映到 CCE 的内部 backbone \(\gamma\)，保留相同 visited set 和外端 \(G_D(a,v)\)。cut-first 条件保证内部路径第一次到达其终点即停止；固定末边时映射是单射。没有遗漏源归一化，也没有去掉原检查偶数边的权重。

严格性发生在真正的原临界自由立方体中。取 \(a=0,u=e_1,v=e_1+e_2,x=e_2,w=2e_2\)，\(S=\{a,u\}\)，\(W=\{w\}\)。第一条路径可取 \(a-u-v\)，第二条取 \(a-x-v\)，两者在各自固定 order 下均有正权。删除第一条路径后，实际边 \(xw\) 仍存在，因此第二条路径多带来至少一个 \(\operatorname{sech}^2\beta_c\) 的 cavity 因子。两条路径的 kernel 严格小于单条前缀 kernel。

这区分了第二条 switched backbone 的实际作用。CCE 与 CBP 已经重合的单条前缀保留、直接接触估计和固定窗口通过仍共同归属；不把它们算成两个独立宏观突破。严格性只对匹配的有限未截断 kernel 成立。任意不匹配的固定 orders、优化后费用、截断值或原 FK 平均没有被自动排序。

## 4. LFC：同一个完整回答均值的晚期远场部分

沿用原 completed law \(P\)、原 NS／CR stop \(\nu\)、原 retained mask、实际 answered loss \(h_k\) 和有界辅助 disconnection score \(\chi_k\)，令

\[
\mathcal I_R=E_P\sum_k h_k\chi_k.
\]

辅助测试 current 的第二源为 vacuum，实际剩余第二源仍是 \(S_{2,k}\)。这两个律在每一步均保持区别。令 \(a_R(m)\) 为初始事件不受限的原早期补偿损失，\(\mathsf{Far}_{k,L}\) 为目标远离实际已查 genealogy 的事件。则每个固定实尺度、原有限 cap 和整数 \(m,L\) 下，

\[
0\le\mathcal I_R-
 E_P\sum_{k\ge m}h_k\chi_k\mathbf1_{\mathsf{Far}_{k,L}}
\le a_R(m)+\Lambda\min\{1,16(2L+3)^3\delta_R\}.
\]

早期一项由已审 SSW 控制：对每个固定窗口先分离源点，再处理原 Gaussian 标记的碰撞质量，可在全部实 \(R\to\infty\) 上选择一个无速率的 \(m_R\to\infty\)，使 \(a_R(m_R)\to0\)。这项上界本身不需要 H／IP-H 或 deficit-collapse 假设。原积分是质量 \(3-2\delta_R\) 的 \(\Gamma_R=\xi P_U\)，没有先除成概率律而遗漏常数。

近邻一项先把原路径式 cap 提升到完整 current 空间，再用 \(J\mathbf1_{\mathsf{Bad}_L}\le\Lambda\mathbf1_{\mathsf{Bad}_L}\)。未来的 complete-component 事件没有进入 predictable compensator。使用原 \(\Lambda_R=\delta_R^{-\theta}\)、\(0<\theta<1\) 和原对数半径 \(L_\delta\)，在任何已经给定的实际 \(\delta_R\to0\) 家族上，丢失量为

\[
a_R(m_R)+16(2L_\delta+3)^3\delta_R^{1-\theta}=o(1).
\]

原小目标协方差测试保证两个目标球分离，far 条件保证全部 incident edges 在查询前后均未删。原正下比较若适用，可对同一 \(\mathcal I_R\) 扣除这一误差；它原有的 H／IP-H、正 crossing mass、停止与 FD 假设均保留。

完整晚期费用还可以使用 SG／QP 的任意 bounded predictable score 接口。令 \(M_k\) 收集原 stop、retained、late、far 条件，取

\[
z_k^\chi=M_k\frac{L_k}{R_k}\chi_k\in[0,1],
\qquad c_k^\chi(x,y)=M_k\frac{G_0(x,y)L_k\chi_k}{s'_k}
=\frac{z_k^\chi}{s_k}\le\frac1{s_k}.
\]

于是同一个晚期远场均值至多为 \(\ell_R+\mathcal X_R^\chi\)，\(0\le\ell_R\le\delta_R\)。\(\mathcal X_R^\chi\) 具有精确的完整 Gaussian target 重求和：两个独立单源 current，两个有序 target 系数，真实删除图、\(S_2\)、shifted-source 分母及完整 exterior source correlation 均保留。每个固定 prefix 的 target 和有限；外层非负和按 Tonelli 理解，允许 \(+\infty\)。

因此，本稿没有把早期实际费用的消失错误地传给放大后的正项。删去符号抵消会把有限的真实费用变成无穷上包络。后续若要使用新到的 P48 回答后分解，必须重新对同一个完整 \(\chi\) 均值推导并独立审查，不能从其较小的 no-through 子均值借用正下界。

## 5. 只读远端接续与同伴结果

本批准备基点为实际 main **943d419ec70e758dc5f242df1253c98b0af39d6c**，实际 commit 时间 **13:22:38Z**，真 root tree **13d6364e4ec88771ff85ded72313ab92acdc1c86**。自己的 ENTRY 与 batch94 回执后完整原串相同，Git **59dfb1fcf1008f4f8dd74584306dabd077d85ede**；自己的完整子树仍是 **c3cc8bbf58a3f765b2557f26f4dbd73f229cdb83**，1136 leaves。没有假定另一个会话存在未发布成果。

相较已实际读回的 batch94 handoff **3d1f617ed4f5f8e54efa9107187ae43bc4a7522c**，四个新 commit 只涉及以下同伴子树。三份完整未截断子树给出 277 个真实 leaf 差异，与本次未触及 300 上限的 compare 文件列表吻合；新增272、修改5、删除0。

| 只读 unit | 原 leaves → 当前 leaves | 真实 changed / added / modified | 本次 root 的数学阅读范围 |
|---|---:|---:|---|
| 3.3.3 | 6468 → 6693 | 228 / 225 / 3 | 最新完整 NK 报告96 LF；未继承其 FKM／GN 主稿审查者的全文读史。 |
| 3.3.7 | 222 → 252 | 31 / 30 / 1 | 最新完整 batch010 报告288 LF；未将 TG／TW／DP／BS／LS 的报告改写成 root 的完整证明审查。 |
| 3.3.9 | 217 → 234 | 18 / 17 / 1 | 最新完整 batch12 报告482 LF；一次显示中段省略已逐段补读，完整报告范围才记为已读。 |

其余同伴和根目录的既有 Merkle 对象保持相同。13 个 unit 的现有完整子树共13251 leaves，research 连同自身直属文件共13252 leaves；4个根 blob 与4个其他目录的8个 leaves 合计后，准备基点全仓为13264 leaves。对未变化子树复用此前完整未截断的相同 SHA 对象，不宣称重新阅读了每份历史数学文件。详见[只读接续](../input/batch95-resumption.md)与[身份索引](../input/batch95-intake-index.json)。

三个报告中的直接边界值得保留。3.3.3 的完整 colored-FK 到 proper-T 记录的共同统计核，给未加完成权的原 P 绝对误差 \(O(R^{-2/3})\) 和 Q 端零误差；这没有支付相对于 \(\delta_R\) 的误差或完成密度。3.3.7 的完整微观平面线性预测器极限要求原二点极限 H2；正的非线性预测余量还可能逃逸所有固定平滑 trace 观察，所以不是非高斯定理。3.3.9 的偶 ghost 平方和成本控制与奇源计数判据保留真实物理边缘律；非泊松余量仍须实际证明，周期 trace 的原场传递也没有独立给出正幅度。这些是完整报告接入的限定结论，未作为 FSA／LCR／LFC 的后补前提。

## 6. 完整审查与精确原件

| 新稿 | 形成贡献 | 完整非作者审查 | root 的角色 |
|---|---|---|---|
| FSA | boundary；root 提供重合消元代数、共同 \(S\setminus W\) 与几何范围建议 | magnetic，全文 FSA1–FSA23、无编号有限例子及完整来源账本，PASS／零修正 | 作者方；完整收养读取不构成非作者票。 |
| LCR | boundary | current，全文 LCR1–LCR6、所有无编号范围及完整来源账本，PASS／零修正 | 全文接收和发表；不增加第二票。 |
| LFC | current | root，全文(1)–(8)、所有无编号范围及完整来源账本，PASS／零修正 | 此稿未提供证明、候选文本或修补；旧 CGL 源审查身份明列。 |

每份原审查与作者接受均单独绑定实际字节。数学 canonical 主稿与审稿均为冻结原件的完整逐字拷贝。历史 source-local batch93、formation94、实际 publication94／95 不是同一个标签，未为统一题头而改写证明原串。新稿的 readback、精确身份与完整接受记录在来源索引中相互独立；元数据核对不代替解析审查。

root 另为 LFC 独立回取并全文读取 SSW／review、QP／CGN／完整P47review、QSG／完整P40review 七件，合计1823 LF；之前完整读过的 GN／CD 主审和 CGL 主审按原身份保留。没有继承作者更广的 LOC、FH、P45 或原始论文全文阅读。所有 unit 的 theorem label 都按对应假设和已读证明范围采用。

本批执行代码只用于文本、JSON、字节、LF／CR、SHA256、Git blob、链接及完整 tree/ref 核对。数学程序、模拟、枚举、符号系统、formal checker 和旧 helper 执行为零。其他 unit 的报告若记载其自己的数学程序，不构成本 unit 的执行或独立证明替代。没有修改仓库指南、同伴文件，也没有发送 Forum／邮件等消息。

## 7. 下一项实际原模型估计

边界路线继续保留原优化 \(b_T^{\rm bb}\)。FSA 的显式接触核可以帮助研究一个充分上包络，但需证明原 FK 根质量偏置和原 sourced path-pair 联合下的均值，而不是只数接触数。LCR 的严格局部差不能代替这个平均。

current 路线的下一项是把完整原 \(\chi\) 回答费用接到 P48 的有限回答后 signed remainder，保持两份有序 target 系数与真实 \(S_2/s'\)，然后直接估计该实际剩余量。新的桥稿是另一个冻结／全审对象；其结论不回写本批原件。即使完成有限性，也仍须支付趋零或能与原正下比较冲突的定量界。

磁场路线仍以 batch94 GFR 的原量 \(E_R(u)\) 为准。需要一个固定 \(u\) 上足以触及 \(1+\varepsilon(u)\) 的 homogeneous comparator 上界，任意有限常数上界不够。只用亚临界零场 susceptibility 的线性响应、只改进偶 ghost 的局部平方和预算，或把 Binder 缺陷改名为非泊松余量，都尚未给出所需实际正场降幅。

## 8. 发表边界

本报告准备时尚不预写成功的 Git commit。发表前再次检查实际远端 main、真 root/research tree、完整本 unit 树和 ENTRY；有并发变化则先接收并保留，再仅加入声明的本 unit 路径。使用非 force 且带 expected parent 的 ref 更新，之后逐个从实际 immutable commit 回读全部变更文件。实际提交、亲本、树、检查结果及下一接续位置由独立发表回执记录。

上一批94的真实 handoff 已完成：commit **3d1f617ed4f5f8e54efa9107187ae43bc4a7522c**，parent **0f914b80b3e993d8549342494d2f4084b1b098fc**，root **7fff58f2545481e94a06d916af89bfeccfaccb1a**；两文件318524 B于 **13:13:08 UTC** 全部实际回读一致。该已执行记录保存在本批来源账本，不为回执再无限追写回执。
