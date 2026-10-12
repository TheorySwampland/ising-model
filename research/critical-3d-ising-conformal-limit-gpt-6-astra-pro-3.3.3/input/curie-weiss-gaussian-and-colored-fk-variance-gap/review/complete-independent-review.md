# GCV-v1 完整独立非作者审查

Reviewer：/root/main_frontier_audit。唯一新证明作者：/root/selected_spin_route。Root 在本候选中承担协调和接收，未向本人提供证明结论或修补。本人的旧 WPV 非作者 reviewer 身份和随后 ACW sole-author 身份分别保留，不转作本稿的作者身份或额外审查票。

## 1. 最终结论与审查对象

**PASS within the manuscript's stated scope。** 本人完成 GCV1–22、全部未编号论证、236 LF 完整正文、十组请求及本轮实际来源/角色/执行记录的审查后，没有发现必改项、阻塞项或未解决的数学异议。候选修补为 0；本报告给出一份完整非作者 GCV 审查，旧来源的 review 票不叠加。

对象是原不可变 GCV-v1：curie-weiss-gaussian-field-and-colored-variance-gap.md，22626 B / 236 LF，SHA256 92dbc0c1068422b86f88f540e52ef34f979054deddf0e798526b896ec59272b2，Git blob 0c4761b4d7522d223a55bf22239ac72d1452e5c8。作者 gcv-freeze.json 为 19889 B / 573 LF，SHA256 f9158946ffa6c761921ca0bdaef31a95b37d03459cc162a423adf075c332ba47，blob 0dc087f963eb04055755adeb0b82407747337699。作者全部 50 直接绑定、23 resident 文件和 10 个旧 source-copy 对已由本人实际核回 0 差异。

成立的是有限完全图的具体分离：原物理磁化归一化后趋于 Gaussian，Binder deficit 和 coloring-only density 的方差趋零，而原完整 colored-FK density 的方差趋于其可达上端 1。其实际未选中 hidden-source 输出仍具有非消失的统计距离；均匀趋平的精确有限 Gaussian 限制源保持这些结论。这里没有固定质量的 IRM 选择器正响应，没有最优 Gaussian prediction 或原 critical Z³ 原题的结论。

本轮在正式候选之前已独立冻结旧准备 cf0e216e1a5693c6437d827c5a3f8a41ce8761fe0728a3903c269cc0af44e5a6。Root 实际接收后才正式交本稿；本目录于 2026-10-12 09:14:23 UTC 确认不存在并创建。Topic 已知，不称盲审。正文和新 provenance 的接触均在该 handoff 之后，旧准备字节未改。

## 2. 原有限模型、两个 priors 与图形 joint（GCV1、3–5）

GCV1 的三条件相容；例如 \(\varepsilon_n=n^{-2/5}\) 使 \(n\varepsilon_n^2\to\infty\) 而 \(n\varepsilon_n^3\to0\)。对 \(n\ge2\)，\(J_n=(1-\varepsilon_n)/n>0\)。所有边属于真正有限完全图，既无自环，也没有通过改变某条 conditional law 伪造数据。

GCV3 的 \(V>0\) 来自非零非负源及有限零场铁磁图；\(\pi(a,b)\) 为有总质量 1 的完整 ordered prior。生成 marks 与 targets 的两次抽取确实独立。给定第一对时，两条 currents 分别有真实 \(a\triangle b\) 和 vacuum source，保留 factorial 权重。Repeated labels 令 source 的对称差为空，但并不删除相应 prior 原子或 raw component。

我把 GCV4–5 与 CFK F3–11、CCS CC9–15、SSG3–4 的实际有限合同逐项核对，并重新检查了必要推导。给定完整两副本时，base \(\mathcal B\) 的开放边恰为两副本都同号的边，各以 \(1-e^{-4J_e}\) 独立打开。先给 q 后取 cluster weight 2 的 free FK，是同一个 base joint 的另一条件分解。原 current augmentation 使用的 \(1-e^{-2J_e}\) 是另一阶段的 coins，不能替换。

固定生成 pair 时，q 输出的相关函数密度与 conditional FK connection 密度相乘，取消中间 \(G_{H(q),2J}\)。再乘真实 \(\pi(a,b)\)，得到 \(w_aw_b1_{\{a\leftrightarrow b\}}/V\) 对 base 的 joint 密度。Summing ordered pairs gives \(\rho=V^{-1}\sum_CW_C^2\)；所有 singleton 和对角贡献都在。未选择的第二 target prior 此时才以总和 1 积掉。

| 实际输出字段 | base/reference | 该 hidden-mark 输出密度 |
| --- | --- | --- |
| 完整 \((q,\Omega)\) | \(\mathcal B\) | \(\rho\) |
| q | \(\mu\) | \(m=E[\rho\mid q]\) |
| 完整两 physical spins | \(\eta=\mu_G\otimes\mu_G\) | \(h_w=E[\rho\mid\sigma^1,\sigma^2]\) |

该表不包含完整 integers 的 Radon–Nikodym density，也没有先隐藏一个仍出现在 j 中的变量。一般 \(h_w\ne H\)；后文的接近是这个具体家族证明出来的极限。源偏置之后的 conditional FK law 也不再是 base 的 conditional FK law。主稿清楚保留这些区别。

## 3. 完整字段的两副本预算（GCV6–7）

给定 \(\mathscr F=\sigma(q,\Omega)\)，第一副本在不同完整 components 的 signs 独立且公平。第二副本的 sign 是同一 sign 乘固定 \(q_C\)，并不是另一组条件独立 signs。因此两个 conditional one-replica second moments 都等于 \(\sum_CW_C^2\)，从而真正有 \(\rho=E[H\mid\mathscr F]\)。

这直接核实 BFV5 的 full-field 前提，才允许在此字段上应用旧 CCS 的两副本方法。不能由 coloring-only 的 ceiling 经 Jensen 反向推出 full-field ceiling。原 CFK 的较松 ceiling 仍有效，但不是本稿所用最强常数的理由。

Under the base law, the physical replicas are unconditionally independent. Thus
\[
 E H^2=\frac{\langle M_w^4\rangle+V^2}{2V^2}=2-\delta.
\]
条件 Jensen、tower 和 \(E\rho=Em=1\) 给出 GCV6 的整条方差链。每个 \(k\ge1\) 的非负源 Wick bound 在两独立 replicas 展开后为
\[
 2^{-k}\sum_{\ell=0}^k {k\choose\ell}(2\ell-1)!!
                         (2k-2\ell-1)!!=k!,
\]
其中 \((-1)!!=1\)。这验证了后续反复使用的 uniform next-moment bounds，而没有借用 PASS 标签。

对单副本的四-sign 展开，非零项是一个 component 出现四次，或两个不同 components 各出现两次。三种 pairings 将前者计三遍，故须减去两遍，恰得
\[
 \langle M_w^4\rangle/V^2=3E\rho^2-2ET_4.
\]
代入 deficit 的实际 factor 2 后，\(ET_4=\tfrac32\upsilon+\delta\)。此外 \(E(H\rho)=E\rho^2\)，所以 \(E(H-\rho)^2=1-\delta-\upsilon\)。这同时给出 GCV7 的上界 \(ET_4\le3/2-\delta/2\)。所有 repeated-index 和 singleton 项已包括；没有假设两个 replicas 在 \(\mathscr F\) 下独立。

## 4. 原 Curie–Weiss 磁化的 Gaussian 极限（GCV8–11）

完全图 Hamiltonian 满足
\[
 J\sum_{i<j}\sigma_i\sigma_j=bM^2/(2n)-b/2.
\]
最后一项只影响 partition constant。GCV8 的 prefactor 与 Gaussian integral 完全相消，得到准确的物理 spin law。给定辅助 \(Y=y\) 后，spins 真正独立且均值为 \(\tanh y\)；这是证明同一 law 的积分表示，并未重选 current kernel。

以 \(Y=z\sqrt{b/(n\varepsilon)}\) 换元，指数准确等于 GCV9。利用 \(\log\cosh u\le u^2/2\) 得到所有 z 的 Gaussian 上界；固定 z 的余项是 \(O(z^4/(n\varepsilon^2))\)。其归一化积分趋于正的 Gaussian 积分，因此大 n 后归一化 density 仍由一个固定倍数的 \(e^{-z^2/2}\) 支配。任意固定绝对矩都可以按 dominated convergence 通过，不只得到 weak convergence。

Centered one-spin log-mgf 的二阶导数至多为 1，且其值和一阶导数在 0 为 0。条件独立相加给出 sub-Gaussian sum，故任意固定 \(p\ge1\) 的 conditional \(L^p\) norm 至多 \(C_p\sqrt n\)。积分 \(\tanh^2 y\le y^2\) 给出 \(|\tanh y-y|\le |y|^3/3\)。

由此 GCV10 两个误差分别为 \(C_p\sqrt\varepsilon\) 和 \(C_p/(n\varepsilon)\)。第二个的 powers 来自 \(\sqrt{n\varepsilon}(n\varepsilon)^{-3/2}\)，没有误成 \(1/(n\varepsilon^2)\)。\(n\varepsilon\to\infty\) 已由前两条件推出，\(\sqrt b Z\) 的 \(b\to1\) 也已保留。

因此归一化 \(M/\sqrt{n/\varepsilon}\) 的 law 和每个固定矩都趋于标准 Gaussian。取二阶、四阶矩得 GCV11，随后替换为实际 \(\sqrt V\) normalization 正确。该证明对任意满足条件的 deterministic size/parameter sequence 有效，不要求参数单调。这是后文 uniform-subsequence 论证真正需要的版本。

## 5. Coloring-only density 的消失（GCV12–14）

Permutation symmetry 给 \(V=n+n(n-1)g_n\)。两原 replicas 的独立性将 off-diagonal overlap correlation 变成 \(g_n^2\)，故 GCV12 的精确式含 n 个 diagonal 项。根据 \(V\sim n/\varepsilon\)，两个 squared scale ratios 分别为
\[
 O((n\varepsilon^2)^{-1}+(n\varepsilon^2)^{-2}),
 \qquad O(\varepsilon+(n\varepsilon)^{-1}),
\]
都趋零。此处还不需要 GCV1 的第三条件。

给定整个 q 后，原 conditional spin Hamiltonian 在等色边上为 \(2J\)，跨颜色边的两副本贡献相消。两个 domains 分别是大小 \(n_\pm\) 的完整图，彼此独立；其 effective parameters 恰为 GCV13。GCV14 是 conditional \(M_+^2+M_-^2\) 的均值除以原 \(V_n\)，没有遗失 cross term 或 factor 2。

令 \(s_n=n\varepsilon_n^2\)，主稿取的 \(r_n=s_n^{-1/4}\) 使坏事件概率至多 \(O(s_n^{-1/2}+s_n^{-3/2})\)。在好事件上，两个 domains 的 relative sizes 趋于 \(1/2\)，relative gaps 趋于 1，且 domain gap-square times size 发散。若 variance approximation 在这一 deterministic admissible set 不统一，取一个违反的 deterministic subsequence 就与第 4 节的 sequential conclusion 矛盾。

因此 \(m_n\to1\) in probability。最后 \(Em_n^3\le6\) 支付 \(m_n^2\) 的 uniform integrability，得到 variance 真正趋零。空 domain 和少数超临界 domain 始终只由该 uniform moment 处理，没有在其上使用 subcritical approximation。

## 6. 原 primary 与四个真实条件随机图（GCV15–18）

本人在候选前独立读完 Nachmias–Peres math/0610466 的实际完整 parsed body，包含 Theorem 2 的全部证明和所需前置引理；这次使用精确复用本人旧范围。作者的 paper 阅读、access errors 或 root 的阅读不充作我的阅读。成功的本人 URL 未带版本后缀，内部 v2 标识、versioned URL 失败和无实际 screenshot image 的限制均在冻结准备中保留。

本稿只用该 primary 的 largest-component assertion：independent \(G(r,(1+a)/r)\)，\(a>0,\ a\to0\)、\(ra^3\to\infty\)，largest size 为 \(2ra(1+o_P(1))\)。其完整已读证明依赖 exploration、漂移和 martingale control；本稿没有调用 remaining-components 的矩或 critical-window theorem。

GCV15 是对四种 \((\sigma_i^1,\sigma_i^2)\) indicator 的精确展开。根据已核实的 GCV4，在完整 physical spins 给定后，四个 induced graphs 是 disjoint independent-edge graphs，参数准确为 \(p_n=1-e^{-4b_n/n}\)。它们是在 base law 下的图，不是在 source-biased law 下强行重抽的图。

关键是区分 \(\varepsilon_n\) 与 conditional excess \(\kappa_{st}\)。Uniform expansion \(p_n=4b_n/n+O(n^{-2})\) 给 GCV16，其 \(O(n^{-1})\) 在 \(N_{st}\le n\) 下统一。以 \(a_n=(n\varepsilon_n)^{-1/2}\) 缩放：
\[
 \varepsilon_n/a_n=\sqrt{n\varepsilon_n^3}\to0,\qquad
 Q_n/(na_n)\to0,\qquad (na_n)^{-1}\to0.
\]
故 \(\kappa_{st}/a_n=sZ_{1,n}+tZ_{2,n}+o_P(1)\)。磁化 tightness 也支付 \(b_n-1\) 对其系数的误差。

固定 \(\eta>0,K<\infty\)，并控制这一 o-probability error 后，每对相反 type 中恰有一类 positive excess；两对分别属于 q 的两种颜色。正 excess 至少为一个 \(c_\eta a_n\)，size 统一为 \(n/4(1+o(1))\)，所以
\[
 N_{st}\kappa_{st}^3\ge c_\eta n a_n^3
       =c_\eta/\sqrt{n\varepsilon_n^3}\to\infty.
\]
原温度 gap 的 cube condition 趋零并没有违反 primary；primary 中的 parameter 是较大的 \(\kappa_{st}\)。

在该 compact restriction 上，若 conditional failure probability 不统一趋零，就可选 deterministic sizes/excesses 违反已读 theorem，同时仍满足 size 趋无穷、positive excess 趋零和 cube condition 发散。因此 uniform application 合法；不需要对随机 parameters 直接断言一个未证明 theorem。

最后 \(2N_{st}\kappa_{st}\sim |M_1\pm M_2|/2\)，所有 relative errors 在 \(|Z_1\pm Z_2|\ge\eta\) 时统一受控。两个选出的 components 属于不同 q colors，因而确实不同。GCV18 的两个 factor \(1/2\) 均正确；无需剩余 components 的 upper bound。

## 7. 原四阶质量上界的饱和（GCV19 与 GCV2）

在固定 compact、away-from-lines restriction 和固定 relative tolerance 下，两个已证 components 的 fourth masses 为原 \(V_n^2T_{4,n}\) 的非负下界。条件失败事件的影响在这一有界截断上消失，随后才取 weak limit。

\(V_n/(n/\varepsilon_n)\to1\) 把该下界化为
\[
 \frac1{16}\big((Z_1+Z_2)^4+(Z_1-Z_2)^4\big).
\]
两 normalized physical magnetizations 在 base 下来自独立原 replicas，因此 joint Gaussian limit 独立。两个和/差各有 variance 2、fourth moment 12；总常数是 \(24/16=3/2\)。

主稿先取 n 极限，再放松 relative tolerance、排除带 \(\eta\) 和 compact cutoff K。可取非负单调趋近的 cutoffs；两条 Gaussian 零测度直线不会留下质量。这个 lower-limit 操作不需要无条件 random-graph component fourth moments 的 uniform integrability。

旧精确 GCV7 同时给 \(ET_4\le3/2-\delta/2\)。结合下界及 \(\delta\to0\)，得 \(ET_4\to3/2\) 和 \(\upsilon\to1\)。这一步完整证明 GCV2 的最后结论，未把一个在 probability 下的大分量断言直接升级为未控制的完整 fourth-moment limit。

## 8. 同一 source experiment 的极限距离（GCV20–21）

\(\rho\) 与 \(H\) 的 \(L^2\) gap 直接由 GCV7 消失。Variance decomposition 给 \(E\operatorname{Var}(\rho\mid q)=\upsilon-\operatorname{Var}m\to1\)。两个 conditional fields \(\mathscr F\) 和 physical-spin field 不必嵌套；因为 H 在后者可测，准确的投影式为 \(h-H=E[\rho-H\mid\sigma^1,\sigma^2]\)，所以 GCV20 的 contraction 有效。

\(H\) 的 limit 是 \((Z_1^2+Z_2^2)/2\)，即 mean-one exponential；\(L^2\) approximation 把 weak limit 传给 \(\rho\) 和 h。每个更高 fixed moment 的收敛由 uniform next-integer-moment ceiling 支付，h 的 ceiling 是对 \(\rho\) 再作 conditional Jensen，不能因有 \(L^2\) convergence 就直接宣称所有高阶矩。

三种 displayed densities 的 mean 均为 1，因此 GCV21 的 chi-square quantities 正是相应 reference 下的 variance。对 \(\rho\) 和 h，用 convergence in law 加 uniform integrability 得到 \(E|D_n-1|\) 的 limit；TV 的 convention 确为一半该值。Exponential law 的 \(E|X-1|=2/e\)，故两者 TV limit 为 \(e^{-1}\)。q 输出的 TV 则由它的 \(L^2\) gap 趋零。

Physical source-biased normalized magnetization-pair limit 也成立：对任意 bounded continuous test，先以 \(L^1\) gap 把 h 替成 H，再用原 pair 的 Gaussian convergence 和 quadratic weight 的 uniform integrability。这给出相对标准 Gaussian pair 的 density \((z_1^2+z_2^2)/2\)。它不是未加权原 spin law 的 limit，也不是任意 latent joint 的声明。

## 9. 精确有限 Gaussian 限制源（GCV22）

图、couplings、原 physical spin law 及 base \(\mathcal B\) 不随 source w 改变。Nonnegative correlations 与 \(1-r_n\le w\le1\) 给 \(V^w/V\) 的准确两边界。每个 component 的 mass 有同样 pointwise bounds，因此把 numerator 和 denominator 的不同方向组合后，得到 GCV22 的 \(\rho^w/\rho\) 两边界。

Difference source \(1-w\) 非负，其 variance 至多 \(r_n^2V\)。旧 nonnegative-source Wick bound 给归一化 difference magnetization 的 \(L^4\) norm 至多 \(3^{1/4}r_n\)。配合 \(V^w/V\) 和原 fourth-moment bound，两个 squares 的 difference 得 \(H^w-H=O(r_n)\) in \(L^2\)。对 q 条件化支付 m 的差；pointwise rho ratio 和旧 moment bound 支付 rho 的差。Big-O 为 \(r_n\to0\) 的 asymptotic statement，不要求常数在所有 \(r<1\) 上统一。

Higher even orders 同理；它们支付新的归一化 magnetization moments。由这些差和 GCV20 的旧 gap 得到 GCV20–21 在 exact w 下继续成立，而不是把 source law 的 priors 近似为旧 priors。若 \(r_n=0\)，所有 comparison differences 精确为 0，没有需要除以 r 的步骤。

在 \(\Lambda_L\) 上保留全部 complete-graph edges，实际 \(|z|^2\le3L^2\)，故给出的 source minimum 为 \(e^{-3/(2L^2)}\)。SSG30 的原 \(w_R=e^{-|z|^2/(2R^2)}\) 与 \(R_L=L^2\) 的代入完全匹配。此处只是相同 Gaussian 函数的有限限制；原 \(V_n^w\) 和两 priors 每次准确重新计算。没有原无限 critical channel 的 \(\lambda_R,\alpha_R,p\) 或 all-real R passage 被调用或证明。

## 10. 被排除的比较、未付接口与来源信用

由这个实际 finite family，任何对全部有限铁磁图/非负源统一成立的 \(\upsilon\le C\operatorname{Var}m+f(\delta)\)，其中 C 有限且 \(f(t)\to0\)，都会在本族矛盾。同样排除 general-ferromagnetism 下的 \(\delta\to0\Rightarrow\upsilon\to0\)。这是稿件真正证明的否定范围。

它不排除 bounded-degree、fixed-geometry 或 prescribed critical Z³ 的额外定理。Growing degree、changing couplings、integer-n limit、finite restricted Gaussian 与原 fixed critical law/source restoration/all-real limit 的不同已逐处说明。这里的 positive unselected distance 不能变成 fixed-mass IRM response；也不能反推原 IRM response 不存在。

WPV 只作为本人已经完整读审的研究背景；它的 whole-pool theorem 不是 GCV Gaussian/cluster limit 的证明前提。GA、RPF/LH 调查和 EIV 的简要讨论也是形成史/排重或边界，而非本结果依赖的未付 lemma。本报告没有通过这些描述打开 EIV/OV/MCE/MGC/RG 数学正文，也不给 EIV 的数学结论或 review 另加确认。GCV 文中已经出现的 EIV smaller-field 描述和所绑定的 EIV freeze/GA bytes 如实记为有限接触，不称零接触。

CFK/CCS/SSG 保留 joint 与 normalization 的原信用；BFV/CCS 保留 full-field budgets 的原信用；Gaussian integral 是经典方法的当前完整重构；NP 的原 theorem 及其旧来源不归为作者原创。共同参数区间、四类型应用、截断饱和、输出分离及有限 Gaussian 稳定性归于 selected。本轮未收到或提供作者修补，root 接收协调也不变为证明贡献。Bounded deduplication 没有被提高为全库或全篇文献的 novelty 证明。

## 11. 实际覆盖与执行结案

本轮新主文236、roles55、request23、execution29、primary17、author-readback11、opening24、source-identities401 和 packet verification346 均实际全文读取；freeze573 全文读取。旧 locator227 依本人刚冻结的全文和精确相同字节复用。两件 received helpers 117/219 LF 均只作文本全文阅读，未执行/import/source。

所需旧数学 main/review 和 NP 全文按本人候选前准备的精确身份复用；本轮另对 CFK1–170、BFV1–174、CCS96–220、SSG1–95及347–363作实际证明重核，共581 LF，另有明确记录的原 Gaussian-definition text search。四份 BFV/WPV 作者接受及其 ledger 共100 LF、旧 WPV roles65/execution21本轮全文读取，只处理当前实际后到身份和形成史，不回写旧 pending 记录或继承它们的深层检查。

所有本人数值操作仅为自写 uv 文件/UTF-8/行数/hash/JSON metadata。没有数学程序、simulation、graph enumeration、CAS、formal checker、received-helper execution 或远端/peer 写入。作者记录的 navigation/schema/JavaScript/formatting incidents 与本人的执行分开；本人当前没有命令失败；自有来源覆盖账最终结构读回发生 1 次显示 clipping（888 tokens），受影响的第 36–40 条记录已在 09:36:44 UTC 单独完整补读。它不是候选正文缺读或数学修补，具体实际范围保存在 failure-and-recovery.json。NP 早期访问失败属于已冻准备阶段，在本报告仍保留而没有重命名为当前操作。

逐22公式、全部连续正文 proof groups、十组完整 request 和50对象的实际读域另有覆盖账。本文的证明核验完整，metadata check 只证明身份。最后正式冻结前将读回所有自有报告与实际 byte guard；任何最终核回结果仅在真实执行后报告。

**最终范围结论：GCV-v1 有一份完整独立非作者 scoped PASS，mandatory / blocker / unresolved / repair 均为0；没有原 critical Z³ 正题的新结论，原题 OPEN。**
