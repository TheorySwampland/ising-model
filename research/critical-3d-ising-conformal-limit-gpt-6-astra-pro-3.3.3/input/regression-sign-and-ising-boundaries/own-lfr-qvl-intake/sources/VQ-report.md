# 第116批：原四源查询的普通方差损失预算

Ising 3.3.3 · 2026-10-09 UTC · 原始非高斯共形目标：**OPEN**。

本批对象为 [QVL 主证明](../../../mixed-source-pool-current-decay/review/preparation-fresh-terminal/source-copies/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/proper-q-ordinary-variance-loss-and-fresh-spin-transfer.md)及[完整非作者复核](../../../mixed-source-pool-current-decay/review/preparation-fresh-terminal/source-copies/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/review-proper-q-ordinary-variance-loss-and-fresh-spin-transfer.md)。QVL1–24及全部未编号论证经真冻结后完整非作者审查，**PASS、零必修、零未解决数学异议**；本批在该确切范围内采用。

新增结论在原 proper \(Q\) 四源法则下控制真正的普通自旋方差损失，既不换成一对源法则，也不使用加权 occupation 代替方差。有限图先有完整四个物理根分量之并的精确等式；再由原查询边的路径包含得到原 NS 查询预算。固定前缀、自由外盒、完整可和源以及非负时域的逐步过渡，支付真实临界无限体积的查询上界。

## 1. 三个概率法则必须分清

固定有限连通零场铁磁图及非零 \(w\ge0\)，记
\[
X=\sum_xw_x\sigma_x,\quad V=EX^2,\quad
D_G(w)=3V^2-EX^4,\quad
\delta=\frac{D_G(w)}{2V^2},\quad c=\frac{EX^4}{V^2}=3-2\delta.
\]
真实整数流使用 \(\prod_eJ_e^{n_e}/n_e!\) 权重。全部重复物理标记保留，只有源奇偶按模二约化。

| 法则 | 物理标记先验 | 两色实际整数流源 |
|---|---|---|
| \(\mu\) | \(w_aw_bg_G(ab)/V\) | \((ab,\varnothing)\) |
| \(P_{\rm phys}\) | 两个独立的上述 pair prior | \((ab,xy)\) |
| proper \(Q\) | \(w_aw_bw_xw_yg_G(abxy)/(cV^2)\) | \((abxy,\varnothing)\) |

本批的 \(Q\) 总是第三行。有限测度 \(\bar N=cQ\) 的质量是 \(c\)，并非概率一。在 \(\mu\) 下以 \(C\) 表示完整物理根分量；在 \(Q\) 下 \(K_*\) 是全部四个物理根所在完整总流分量之并，含重复根及 marked singleton。

对删点集合 \(S\)，令
\[
\ell(S)=1-\frac{V_w(G\setminus S)}V,\quad
s_2=E_\mu\ell(C)^2,\quad
e_1=E_\mu\frac{D_{G\setminus C}(w)}{2V^2}.
\]
删后源系数仍为原 \(w\)，\(e_1\) 分母仍是原 \(V^2\)。空源与空余图均以零处理。

## 2. 完整根分量的精确普通方差身份

[现有 XC](../../../../work/localized-source-extinction-clock.md)在同一个有序物理标记与总整数流空间上证明
\[
\sum_{\pi\in\{ab|xy,\ ax|by,\ ay|bx\}}M_\pi
=\bar N+2\bar N|_{\mathcal A},
\qquad \bar N(\mathcal A)=\delta,
\]
其中 \(\mathcal A\) 表示四个物理根全在一个总流分量中。每个可行颜色分配纤维的大小相同；四根在一个分量时三种配对都可行，分成两个根分量时只有一种可行。重复标记同样按实际出现次数计数。

\(\ell(K_*)\) 与颜色分配无关，且在全部标记置换下不变，因此可合法测试这个等式。[已有 RC](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/ns-residual-covariance-budget.md)的完整物理 pair-pair 分量计算给
\[
E_{P_{\rm phys}}\ell(K_{\rm phys})=2\delta-s_2,\qquad
E_{P_{\rm phys}}[1_{\mathcal A}\ell(K_{\rm phys})]=\delta-e_1.
\]
QVL 重新展开非负的二源、四源连通活动度，核对有序不交分量、原归一化、源消失及 meeting 修正后，得到
\[
\boxed{c\,E_Q\ell(K_*)=4\delta-3s_2+2e_1.}
\]
由 \(\delta^2\le s_2\le\delta\)、\(e_1\ge0\) 和 meeting 损失非负，
\[
\frac{\delta}{c}\le E_Q\ell(K_*)
\le\mathcal B(\delta):=
\min\left\{1,\frac{3(2\delta-\delta^2)}{3-2\delta}\right\}
\le\frac{6\delta}{c}.
\]
左侧只涉及有限图的完整根分量。它不提供查询损失下界，也不提供随尺度一致的正缺陷下界。

## 3. 回到同一个原始 NS 查询实验

proper \(Q\) 的实际源是 \((abxy,\varnothing)\)，原 nominal NS 残余源从 \((ab,\varnothing)\) 开始。查询次序、两色实际 parity 答案、更新规则与共同停止 \(T\) 全保持原定义；\(T\) 在 target-separating query 之前停止，排除其答案。

[既有 OQ](../../../../work/original-query-occupation-and-polynomial-core-cost.md)的 rooted-origin 归纳表明：每个 nominal 活跃点都通过已见奇边接到物理 \(a\) 或 \(b\)，或本身是保留的初始根。因此实际查询边均接触 \(K_a\cup K_b\subset K_*\)。这包含第二色奇答案、多个残余源、double-zero answers、重合标记以及原停止前合法的 guard-exit 答案。

记 \(H_k\) 为只删除前 \(k\) 条实际查询边的图。所有端点均在 \(K_*\) 外的边仍被保留；普通 GKS 给
\[
V_w(G\setminus K_*)\le V_w(H_T)\le V,\qquad
\sum_{k<T}[V_w(H_k)-V_w(H_{k+1})]=V-V_w(H_T).
\]
故
\[
\boxed{
E_Q\sum_{k<T}\frac{V_w(H_k)-V_w(H_{k+1})}{V}
\le\mathcal B(\delta).
}
\]
三配对恒等式只用于前节的完整 color-blind 量；查询历史与停止核从未在三种配对之间搬移。任意更早停止和 \([0,1]\) 预测掩码可由非负增量支配，没有逐标记条件版预算的声称。

对 \(|f|\le A w\)、\(|h|\le B w\)，同一逐项损失还给
\[
E_Q\frac{|f^{\mathsf T}(G_G-G_{H_T})h|}{V}
\le AB\,\mathcal B(\delta).
\]
这是自由自旋协方差的逐项收缩后估计，不声称删图协方差的 Loewner 顺序。

## 4. 临界无限体积：只传递实际查询上界

固定有限源及有限查询 horizon，先使用同一真实整数流驱动局部 emergency majorant：忽略 target separation，只在 nominal 完成或活跃点无未读边时停。它逐路径覆盖原共同前缀，且仍有 rooted-origin 包含。有限步所能访问的边局限在根的有限邻域，故其决策可在实际自由外盒中通过固定有限源 current 局部极限。

每个固定有限删边图的自由临界自旋律由原态的有限正 tilt 给出；逆 tilt 保留唯一性。因此实际损失函数里的有限自旋相关也收敛。这里不把 target-separation 本身假装成局部 cylinder 事件，不要求整个完整分量收敛或平均查询寿命有限。

在一个固定实数 \(R\) 再恢复完整 \(\ell^1\) 源。对 \(v=w1_{\Lambda_M}\)、\(m=\|w\|_1\)、\(r=\|w-v\|_1\)，全部删边图 \(D\) 一致满足
\[
|V_w(D)-V_v(D)|\le2mr,\qquad
\left|\frac{V_w(D)}{V_w}-\frac{V_v(D)}{V_v}\right|
\le\frac{4mr}{V_w}.
\]
完整 marked-current 空间上，\(Q_v\) 正是 \(Q_w\) 在四个物理标记全落入 cutoff 条件下的概率律，故其总变差 overlap 精确为
\[
1-\|Q_v-Q_w\|_{\rm TV}
=\frac{EX_v^4}{EX_w^4}\longrightarrow1.
\]
这同时处理概率律和损失函数的改变。最后增加 horizon，原方差增量非负且路径总和不超过一，单调收敛给实际无限临界图上的同一查询上界。对完整 Gaussian 源，每个固定实数 \(R>0\) 都成立；无需缺陷趋零假设。

本批不将有限图完整 \(K_*\) 等式自动升级为无限体积等式，不认定任意无限终末删边图已有指定自由律。原结论可直接定义为非负查询增量级数。若某原尺度分支满足 \(\delta_R\to0\)，其 proper-\(Q\) 普通查询损失便趋零；没有构造该分支。

## 5. 已有 FK 构造给新法则下的新鲜自旋推论

[既有 source-martingale coupling](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/source-martingale-deletion-coupling.md)已提供更强的源加权颜色继承耦合，本批明确复用。单调嵌套 FK 几何中，下层各子分量先取独立公平符号；上层分量按各子分量的 \(w\)-质量选择继承颜色，删点失去的质量选新符号。删边时所有顶点保留，失去质量为零。上、下完整自旋边缘均正确。

该同一耦合对全部 \(|f|\le A w\) 给
\[
E|M_f(\sigma)-M_f(\tau)|^2
\le A^2[V-V_w(H)],
\]
而 \(f=w\) 时成本为精确方差差。先抽整个 \(Q\) current record，再条件使用这个耦合，上侧边缘始终是与 record 独立的原自由自旋律；下侧是实际删边图上的新鲜自由自旋样本。它不是生成 current 样本自身的某个已条件化自旋副本。

因此在有限图或临界无限图的每个有限查询 horizon，对有限探针族 \(|f_j|\le A_jw\) 的 \(Y_j=M_{f_j}/\sqrt V\)，
\[
W_2^2(\operatorname{Law}(Y^{\rm fresh}_{H_{T\wedge n}}),
                       \operatorname{Law}(Y_G))
\le\left(\sum_jA_j^2\right)\mathcal B(\delta).
\]
同一耦合给 bounded record test \(Z\) 与 Lipschitz \(\Phi\) 的因子化误差
\[
|E[Z\Phi(Y^{\rm fresh}_{H_{T\wedge n}})]-EZ\,E\Phi(Y_G)|
\le\|Z\|_\infty\operatorname{Lip}(\Phi)
\sqrt{\left(\sum_jA_j^2\right)\mathcal B(\delta)}.
\]
固定有限删边集的无限体积耦合通过自旋乘积空间紧性及 \(\ell^1\) 探针尾界取得；可能的有限边集可数，选择无需额外不可数可测性假设。没有在期望里放入全部探针的上确界，也没有扩成任意无限孔洞场定理。

## 6. 它补了什么，仍缺什么

QVL 新增的是原 proper-\(Q\) 完整根分量的普通方差身份及原查询的预算。RC、XC、OQ、KS 提供既有输入；MC/FT 的耦合机制已存在，此处只插入新 \(Q\)-law 损失。已有加权空间尾部与根质量二阶矩继续有效，各控制不同量。

小普通方差损失可以与 kernel-response queries 的正概率共存。下一步仍需在同一个真实实验中，证明正容量导致明确自由删图损失，或构造合法的正终末奇试探。even source quotient、current parity、辅助标记、原 \(P\) 的 completion score 与 proper \(Q\) 的 continuation 不可相互替换。旧实际完成密度 \(L_k-L_{k+1}\) 也不能被 prequery 总变差乘上 \(L_k\) 代替。

本批不提供正 Binder 幅度、固定正纯幂归一化、全部实网格唯一强 \(\mathcal S'\) 非 Gaussian 全律及全部 Schwartz 混合矩，或剩余 Ward/完整 Möbius/SCT 结论。既有切线 Euclidean/解析性成果保留，原始联合目标仍 OPEN。

## 7. 来源、审查和发布记录

QVL 新证明唯一作者是 native_query_intake；root 提供问题与旧来源导航、MC/FT 去重，没有新证明贡献。NI 在作者真冻结后首次完整接触 QVL，并负责完整非作者审查。NI 先前接触另一份 LFR 未冻结概要的事实，不被混同为 QVL 预读。

作者主稿 281 LF 与元数据 556 LF 于 07:28:17 UTC 完成终末全文语义回读及远端原串核同。NI首次正文接触为07:29:37，完整审稿与元数据07:39:27创建、07:39:35终末全文核同；root对四件1475 LF完整读取完成于07:56:14。完整主稿、作者元数据、审稿和审稿元数据分别保留，不把来源卡阅读当成所有底层来源全读，也不增加祖先独审票。MC 的旧伴随审稿明示 self-review，未升级为独立认证。

[冻结原件](../../../proper-q-variance-intake/frozen-manuscripts.json)、[身份账](../../../proper-q-variance-intake/source-identities.json)和[来源审计](../../../proper-q-variance-source-audit.md)保留实际对象及范围。安装的[第115批实际收据](../../../publication-batch115.json)只记既成事件。发布从真实新 main 保留全部未声明叶，三个旧索引只插入新段，再作唯一父提交、expected-parent 非强推及完整已发布内容回读；实际结果在成功验证后另存回执。

## 8. 同步的有界来源核查与未采用探索

本批原样归档[post-LFR 正尾回归 checkpoint](../../../peer-audits/post-lfr-regression-2026-10-09/positive-tail-normal-equations.md)，共73 LF。它明确仍是未独审探索，非QVL前提：遗漏目标系数非负给 normal-equation 约束，但没有推出实际预测器负系数能量的统一上界；抽象大抵消代数例子没有被称作 Ising 反例。其限制强度小量与一般全强度缺口保留。

[尺度漂移来源卡](../../../peer-audits/scale-drift-frontier-2026-10-09/source-card.json)由native完成，原样归档223 LF。它记录实际2919 LF底层全文和33 LF选读，root只完整读这张卡，不继承全部底层阅读。卡中保留GD/GHSC/WP的既有幅度、径向矩与精确漂移接口：有限径向矩及有界对数导数并未支付同一固定指数的长尺度中心化原函数收敛。本卡零新定理、零新独审票，三个近期报告的结论仍停留在报告级使用范围。

对空间窗口的来源归属作明确补充：[BW主稿](../../../../work/spatial-budget-for-full-target-predictor.md)及[完整审稿](../../../../work/review-spatial-budget-for-full-target-predictor.md)在第115批发布父树中已经存在，root本次完整读211+100 LF。BW17的双槽Gaussian比较已经给出 \(r_I\le a^{-3}e^{-(1-a)M^2}\)，BW18–20已支付任意固定 \(A>1\) 的 \(R\sqrt{A\log(e+R)}\) 球窗。因此第115批的 \(2\log R+\omega_R\) 窗口仅是一个充分类例子，不能称为当前最小窗口；LFR新增归属在实际四阶矩的无对数改进。旧冻结稿和旧索引字节保持不变，这一比较在此新段追加。
