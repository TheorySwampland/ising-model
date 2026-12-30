# 第40批：共同记录中心的 fresh Schwartz 向量

Unit 仍为 **Ising 3.3.4**。本批按已冻结[CCS主稿](../work/common-center-schwartz-fresh-spin-batch40.md) CCS1–21 及 scale 的[完整非作者审稿](../work/review-common-center-schwartz-fresh-spin-batch40.md)采用共同记录中心的有限 Schwartz 向量接口：**完整 PASS，零必修**。Response 起草、root 全文读取后整合；原作者 pending、后到 PASS 及形成者角色保留，本次整合不增加数学票。

本批只读基线 main **0caf41b684c3368b7557ec9b487ee63555499807**，tree **5c2a833d7a60c80328ca7ee2b075b91fcc322e97**，观测于 2026-10-09 11:07:08 UTC。[地图](../input/remote-main-intake-batch40.md)列明13个平等unit；完整11905非目录叶、own857，19部分不可变子树组装，全部1070个Git tree hash独立核同。851旧非导航中848本地逐blob核同、3个remote-only受保护。

第39研究 [b2068144](https://github.com/TheorySwampland/ising-model/commit/b20681446af250714d9774a46c458d0fbaf0760c) 的27个完整原始UTF-8 body／1,893,833 bytes已逐字节与五身份核同，实际父71f1569a；独立回执 [0caf41b6](https://github.com/TheorySwampland/ising-model/commit/0caf41b684c3368b7557ec9b487ee63555499807) 的43,622 bytes／932 LF也已完整核同。两次实际条件更新各首轮成功，分别保留11877个未选叶和全部11904个原叶；v2本地汇总首轮完成。原历史失败记录仍在各自旧批记录中。

[正式来源索引](../input/batch40-source.json)保全部四原JSON及两处内嵌作者的可逆原字节结构，当前旁匹配另列，不填历史null。[采用范围](../input/adoption-scope-batch40.md)、[最终转录](../work/check-batch40-report-transcription.md)与[manifest](../check/batch40-manifest.json)绑定本批对象；实际发布父、研究commit及回执均在后续真正执行后记录。

Root 提供条件整数平移、好／坏中心分解和四标记尾的具体证明纲要；native 先前指出共同 physical-mark-center 路线；response 核准合同、发展并写成主稿，亦负责本内容草稿。三者都是已披露的形成贡献者，不能独审 CCS。Scale 未参与 CCS 形成，其冻结后完整独审是本结果的一票；其旧 QST／MPK 等形成角色保留，不为祖先新增票。作者原件的“待独审”是历史状态，后到 PASS 由审稿另行表达，不回写作者原串。

[原始题面](../input/problem.md)仍要求固定临界自由三维 Ising 在固定纯幂常数及 $\Delta_\sigma\in(1/2,1)$ 下，于全实 mesh 趋零、无子列时得到唯一同一非退化且非高斯实场；全部固定实 Schwartz 混合矩、完整 OS／反射正性／Euclidean 不变性／clustering、离对角光滑核与全部有效 Möbius（含 SCT）协变同时成立。**该联合目标仍 OPEN，既未证明也未反证。** 各 unit 地位平等，采用依实际假设、证明与来源。

## 1. 保持同一 proper Q、源与物理停止图

固定每个实 $R\ge1$，令 $G=\mathbb Z^3$ 的原态为零场、单位最近邻耦合的临界自由态，完整源及归一为
\[
w_R(z)=e^{-|z|_2^2/(2R^2)},\quad X_R=\sum_z w_R(z)\sigma_z,\quad V_R=E_GX_R^2,
\quad\delta_R={3V_R^2-E_GX_R^4\over2V_R^2},\quad c_R=3-2\delta_R\in[1,3],
\quad\mathcal B_R=\min\{1,3(2\delta_R-\delta_R^2)/c_R\}.
\tag{B40.1}
\]
四个有序物理标记的原 proper-Q 先验为
\[
 Q_{R,0}(a,b,x,y)={w_R(a)w_R(b)w_R(x)w_R(y)g_G(abxy)\over c_RV_R^2}.
\tag{B40.2}
\]
给定 marks，两独立实际 factorial 整数流源为 $(abxy,\varnothing)$，名义 NS 从 $(ab,\varnothing)$ 开始，两个实际答案与原固定顺序不改。重复 labels 仅在边界集合中 XOR，四个物理出现仍保存。它不是原 P、不是实际源 $(ab,xy)$ 的配对流，也不是选中 response 的条件律。

T 在名义消源，或下一候选边将分离 targets 的**回答之前**停止；该分离边不读、不删。$F_T$ 只含已允许回答的真实物理边，$H_T=G-F_T$，没有 CP 额外擦除。$\Gamma$ 保留四 marks、两完整整数流和全部 stopped record。已审 QST 给 $T<\infty$ 几乎处处及 $E_Q\ell_T\le\mathcal B_R$，其中 $\ell_T=1-V_{w_R}(H_T)/V_R\in[0,1]$；不要求 $E_QT<\infty$。

对每个有限 F 保持 QST／SFC **已经选定的同一个**完整 spin kernel $K_{R,F}$，上边际 $\mu_G$、下边际 $\mu_{G-F}$，同时对全部确定 $|h|\le Aw_R$ 有
\[
 E_{K_{R,F}}|M_h(\sigma)-M_h(\tau)|^2\le A^2[V_R-V_{w_R}(G-F)].
\tag{B40.3}
\]
先按 Q 抽 $\Gamma$，再条件于记录附加 $K_{R,F_T}$。故上 spin 独立于全部 $\Gamma$，下 spin 是真正 $\mu_{H_T}$ 的 fresh 抽样；不是由已抽 current 条件生成的 spin。固定 R 的临界法则、可和全源和有限删图核已经构成，本稿不新增外盒／源／停止的联合过限。

## 2. 一个共同整数中心，先定于记录

令 $A_R=A_R(\Gamma)\in\mathbb Z^3$ 几乎处处有限，可看全部原记录，但不能看随后抽取的上、下 fresh spins。全部有限个固定实 Schwartz profiles 必须使用这**同一个中心**。记
\[
 f_{R,A}(z)=f((z-A)/R),\qquad q_R(K)=Q_R(|A_R|_\infty>KR),\quad K\ge0.
\tag{B40.4}
\]
有限 R 的误差不等式不需要中心 tightness；tightness 只在后面的序列结论使用。中心只是原记录可测数据，既不重标记／重加权原四标记，也不把中心窗口条件化成另一 probability law。

取 SFC 的半开单位块 $C_j=j+[-1/2,1/2)^3$。$Rj$ 的确定 nearest-integer point 给所有实 $R\ge1$ 的块 Gaussian 支配常数 $e^{3/2}$。设
\[
 C_f=e^{3/2}\sum_j\sup_{u\in C_j}|f(u)|<\infty,\quad
 a_{j,K}(f)=\sup_{u\in C_j,\ |v|_\infty\le K}|f(u-v)|,\quad
 S_{f,K}(M)=\sum_{|j|_\infty>M}a_{j,K}(f).
\tag{B40.5}
\]
每个固定 K 有 $S_{f,K}(M)\downarrow0$，常数允许依赖 K，不宣称无界平移族统一尾。任意整数 A、有限删图 F 的条件边际满足
\[
 \|M_{f_{R,A}}\|_{2,\mu_{G-F}}\le\|M_{|f_{R,A}|}\|_{2,\mu_G}
 =\|M_{|f(\cdot/R)|}\|_{2,\mu_G}\le C_f\sqrt{V_R}.
\tag{B40.6}
\]
这里先取绝对系数、用非负两点条目的 GKS 支配，再只对完整上态使用整数平移不变性；下图和核均未平移。$|f|$ 无需光滑，只用系数衰减。固定 R 所有这些系数绝对可和，因此是实际全 spin sums。

## 3. 同一核的 good／core／tail／bad 付款

以原 source 原点为中心，取 $I_{R,M}=\{z:|j(z/R)|_\infty\le M\}$，$M\in\mathbb Z_{\ge0}$，并令 $A_f(M)=\|f\|_\infty\exp[3(M+1/2)^2/2]$。对**每个** A，中央系数 $|f_{R,A}1_{I_{R,M}}|\le A_f(M)w_R$。给定 $\Gamma$ 后 A、F 已固定，在同一既选核中使用 B40.3；不能按中心或 probe 另换 coupling。

好中心事件 $|A_R|_\infty\le KR$ 上，中央差的归一化 $L^2$ 成本至多 $A_f(M)\sqrt{\mathcal B_R}$；上下两个尾边际各至多 $e^{3/2}S_{f,K}(M)$。坏中心事件上，B40.6 对每个完整记录都成立，故两边际各付 $C_f\sqrt{q_R(K)}$。这用的是统一**条件边际**二阶矩，不是仅凭无条件 tightness 乘一个概率因子。Minkowski 给
\[
 {\|M_{f_{R,A_R}}(\sigma)-M_{f_{R,A_R}}(\tau)\|_2\over\sqrt{V_R}}
 \le A_f(M)\sqrt{\mathcal B_R}+2e^{3/2}S_{f,K}(M)+2C_f\sqrt{q_R(K)}.
\tag{B40.7}
\]
不丢 core-tail 交叉项，不假设误差独立、coordinate martingale 或误差 covariance 为 $G-G_H$；更不宣称后者 Loewner 半正。平移 Gaussian 仅支付边际范数，不改变原源、Q、亏损或 normalizer。

对固定有限 $f_1,\ldots,f_d$，令 $A_*^2=\sum_iA_{f_i}^2$、$S_{*,K}^2=\sum_iS_{f_i,K}^2$、$C_*^2=\sum_iC_{f_i}^2$。同一核、同一中心给向量 $L^2(\ell_2^d)$ 成本
\[
 \varepsilon_R(K,M)=A_*(M)\sqrt{\mathcal B_R}+2e^{3/2}S_{*,K}(M)+2C_*\sqrt{q_R(K)}.
\tag{B40.8}
\]
所有 K、M 和 coordinates 共用这一个 joint law，故可以对确定上界取 infimum；没有 expected supremum 或无限 probe-family 定理。

## 4. 条件上向量恰为同一未中心化参考律

令 $\widetilde Y_G^A=(M_{f_{i,R,A_R}}(\sigma)/\sqrt{V_R})_i$、$Y_{H_T}^{A,\mathrm{fresh}}=(M_{f_{i,R,A_R}}(\tau)/\sqrt{V_R})_i$，$Y_G^0$ 为未居中的原 $\mu_G$ 向量。条件于完整记录后 A 是固定整数，同一次整数平移保全部 coordinates 的**联合分布**，所以
\[
 \mathcal L(\widetilde Y_G^A\mid\Gamma)=\mathcal L_{\mu_G}(Y_G^0),\qquad
 \widetilde Y_G^A\text{ 独立于全部 }\Gamma.
\tag{B40.9}
\]
这不是说同一个上 spin 上的居中、未居中向量逐点相等。结合 B40.8 得 $W_2(\mathcal L(Y_{H_T}^{A,\mathrm{fresh}}),\mathcal L_{\mu_G}(Y_G^0))\le\varepsilon_R(K,M)$；对任意完整记录的有界可测 $Z_R$、固定 Lipschitz $\Phi$，
\[
 \left|E[Z_R\Phi(Y_{H_T}^{A,\mathrm{fresh}})]-E_QZ_R\,E_G\Phi(Y_G^0)\right|
 \le\|Z_R\|_\infty\operatorname{Lip}(\Phi)\varepsilon_R(K,M).
\tag{B40.10}
\]
Lipschitz 函数可有线性增长，因两向量二阶矩由 $C_*^2$ 一致控制。Proper Q 已归一，没有额外 $c_R$、首次失配质量 m 或事件条件化分母。以上是 Q 平均界，不是每个 history 都有同一个小 $\mathcal B_R$ 条件界。

若实际实尺度序列 $R_n\to\infty$ 满足 $\delta_{R_n}\to0$ 且 $\lim_{K\to\infty}\limsup_n q_{R_n}(K)=0$，先固定 K、M 取 $n\to\infty$，再在固定 K 下 $M\to\infty$，最后 $K\to\infty$，得上述 $W_2$ 和均匀有界 $Z_{R_n}$ 的因子化误差趋零。**亏损 collapse 是条件，不制造这样的 family，也不证明未删向量本身收敛。** 任何更早实际共同停止可按原 ordinary-loss 支配继承，但仅对其真实物理删图，不给全停时族 expected supremum。

## 5. 四个原始物理 marks 给全实尺度一致 tightness

这里仅组合既有 SL 原四源先验／重复标签 Lebowitz 不等式与 SFC Gaussian 边际尾。对任意 $B\subset\mathbb Z^3$，三种 pairing 每项求和恰为 $V_R V_R(w_R1_B,w_R)$，因此
\[
 Q_R(a\in B)\le {3\over c_R}{V_R(w_R1_B,w_R)\over V_R},\qquad
 V_R(w_R1_B,w_R)=\sum_{u\in B,v}w_R(u)w_R(v)G_G(u,v).
\tag{B40.11}
\]
初始 prior 对四物理 marks 对称，后续名义探索的不对称不改变此事实；重复标签、空 XOR source 仍在有序和中，没有遗漏原子。令 $g(u)=e^{-|u|_2^2/2}$、$S_g(M)=\sum_{|j|_\infty>M}\sup_{u\in C_j}g(u)$。对 $B=\{|z|_\infty>(M+1/2)R\}$，用非负 covariance 扩大到块尾，再 Cauchy–Schwarz 与 SFC 范数界，得到
\[
 {V_R(w_R1_B,w_R)\over V_R}\le e^{3/2}S_g(M),\qquad
 Q_R\!\left(\max_{v\in\{a,b,x,y\}}|v|_\infty>(M+1/2)R\right)
 \le\min\{1,12e^{3/2}S_g(M)/c_R\}\longrightarrow0.
\tag{B40.12}
\]
尾界对**全部实 $R\ge1$**一致，不需亏损小、H／SQ、初始 likelihood 矩或 critical 两点衰减指数。可选 $A_R=a,b,x,y$ 任一个，或由任意 $\Gamma$ 可测规则从四个 labels 选择一个，随后所有 coordinates 使用这同一个选择。取 $K=M_0+1/2$，将 B40.12 的平方根代入 B40.8，按 $n\to\infty$、$M\to\infty$、$M_0\to\infty$ 付款；原 marks 不截去、不重权、不条件化。这不是响应选择后的同常数界或宏观分离／正捕获下界。

## 6. 来源、角色与明确未付项

CCS 新增的是同一既有核内的条件平移／tight-center 三项估计及原四 mark 尾组合。MC、QVL、QST、SFC 的 coupling、普通损失、停止与确定 Schwartz 补全分别保留原归属；SL 仅采用无 H 依赖的初始 prior 代数。FT 在自身 plateau／source-envelope 条件下已有更强局部拓扑，MPK 是相反 spin-to-record 方向的障碍，均为有界去重比较，不作本稿新定理。MC／FT 的 SELF 不升级为独审。

六份 CCS 作者／审者原件共145385 B；[作者来源账](../input/common-center-schwartz-fresh-spin-sources-batch40.json)与[审者来源账](../input/review-common-center-schwartz-fresh-spin-sources-batch40.json)各12条，共24 occurrences／12唯一 blobs，原绑定14、原null10。Native 的[来源结构准备](../work/source-structure-ccs-batch40.md)及[可逆结构](../input/source-structure-ccs-batch40.json)保存四原JSON、两处审稿内嵌作者的原UTF-8：递归87身份／29路径，历史28声明／7三元组／2原pins；8 supporting metadata 与 QVL外置4原件／2导航恢复／32来源另计，不膨胀为数学源或新票。本次9份原样canonical副本合561988 B／11336 LF；当前0caf41b6旁匹配另为12个blob／24路径／24次有匹配occurrence。作者和审者的10个原null及native准备中的future null不回写。

原作者与审者各自记录的1446 LF、九全文／三选段保持各自actor。冻结草稿作者response的新读CCS199／review123／native memo52／freeze150及其metadata显示修复保存在原companion。Root已完整读同一CCS199 LF与scale审稿123 LF、两原freeze94／108 LF、来源准备memo52／freeze150 LF、冻结draft124 LF和companion272 LF；两来源账的全部24条reading/role/use及完整非source头以有界投影读回。Root一次review元数据大合并显示被截断，已单独完整补读全部所需头与12条review角色字段；另一次并列显示旧root导航helper与draft companion时旧helper中段轻微截断，已单列读取实际需要的导航操作段，draft companion本体完整显示。没有借元数据检查声称新读全部祖先证明。

Root自写metadata独立重建四原JSON及两嵌入作者，核87身份／29路径、28历史声明／7三元组／2ref、9原件与canonical副本、当前旁匹配和所有旧非导航保护；物化与结构核验首轮PASS。QVL4外置原件与2导航双向恢复、2peer账32来源另核，8supporting metadata另列。原作者、审者、native和草稿的各自失败／显示修复均原样保留，不变成root执行或新数学票。数学程序、枚举、模拟、旧checker和收到helper执行0，Python仅经uv作元数据。

共同中心的限定不可删：不同 coordinates 若用不同中心，联合上参考一般依赖相对位移，仅各边际平移不变不足以因子化为固定未中心化 joint law；也未宣称所有特殊不同中心都不可能。中心不能依赖随后 fresh spins。本稿不付 CP额外擦除、原P在T后继续、source-inverse联合费用、真正current-generated spin、positive terminal odd trial或宏观捕获；无随机相对位移参考定理、无限probe族、S′／Sobolev拓扑或高阶混合矩升级。

**HM、TCM、Xi 与其他根矩后继不作为 CCS 前提。** 归一仍为原完整Gaussian的 $\sqrt{V_R}$，不是固定纯幂。冻结内容草稿保留，root六项显式唯一替换可双向恢复；本批六导航九操作另有before/after记录。正式报告的采用只覆盖上述完整审查的窄合同；发布须重取main、核全树与本unit/AGENTS、保所有未选mode/type/blob、按实际父条件更新并完整raw回读，随后独立回执。原始非高斯共形极限联合目标继续 **OPEN**。
