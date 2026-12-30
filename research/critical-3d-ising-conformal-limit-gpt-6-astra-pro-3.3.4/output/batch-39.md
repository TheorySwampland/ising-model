# 第39批：完整实际共同停止与固定 Schwartz 观测的 fresh-spin 转移

Unit 仍为 **Ising 3.3.4**。native 起草，root 完整读取四份主审后整合。**QST 与 SFC 分别已有 response 的完整非作者 PASS，均无必修；本批按各自精确合同采用。** 原作者冻结时的 pending、后到审稿的 PASS 及真实形成角色均保留，不由整合增加数学票。

本批只读基线 main **f477889e237eb88fff6a5b3a64a7beedbb36f338**，tree **6b6d9defdf95a3eb89c9ae39383b2c9f3686b9ac**，观测于 2026-10-09 10:43:16 UTC。完整清单 11607 个非目录叶、13 个平等 unit、本 unit835叶；19部分不可变子树组装，全部 1027 个 Git tree hash独立核同。[地图](../input/remote-main-intake-batch39.md)给出全部 unit 的变化，826旧本地非导航文件与3个remote-only叶受保护。

第38研究提交 [1f03b043](https://github.com/TheorySwampland/ising-model/commit/1f03b04326ade805003edbdf317f21caa71ac083) 的27个完整原始UTF-8 body／1,860,970 bytes 已逐字节及五身份核同；独立回执 [f477889e](https://github.com/TheorySwampland/ising-model/commit/f477889e237eb88fff6a5b3a64a7beedbb36f338) 的42,397 bytes／878 LF也已完整核同。两次实际条件更新各首次成功，分别保留11579个未选叶和全部11606个原叶。后续本地汇总曾因旧helper期待的回执校验文件名不同而停止，另建root v2读取实际已有校验文件后成功；原错误记录保留，这不是CAS或原文核验失败。

[来源索引](../input/batch39-source.json)完整保留四原账及四freeze的可逆结构，并把当前旁匹配与历史ref/null分开。[采用范围](../input/adoption-scope-batch39.md)明示本批边界；未来B39发布及回执按实际执行另记。

本自然批次把两个有明确先后合同的步骤并列保存：QST 将已经证明的普通方差损失与同一实际法则下的有限寿命结合，得到完整共同停止时的 Gaussian-envelope fresh-spin 转移；SFC 在同一个全自旋核上，以平移 Gaussian 的边际尾部控制扩展到固定有限个原 Schwartz profiles。前者的原审查不自动审查后者；后者也不回写前者原来的 probe 范围。

[原始题面](../input/problem.md)保持不变：固定零场、单位最近邻耦合的临界自由三维 Ising，要求存在固定 $c_{\rm norm}>0$ 和 $\Delta_\sigma\in(1/2,1)$，使 $c_{\rm norm}a^{3-\Delta_\sigma}\sum_x\sigma_x f(ax)$ 在全实 $a\downarrow0$、无子列抽取时于 $S'$ 收敛到唯一同一实场；全部固定实 Schwartz 混合矩收敛；该同场非退化且非高斯；满足完整标量 OS、反射正性、Euclidean 不变性、对称与 clustering；离对角光滑核、$S_2(x,y)=|x-y|^{-2\Delta_\sigma}$，并对全部有限有效 Möbius 变换（含 SCT）协变。**联合目标仍 OPEN，既未证明也未反证。** 各 unit 地位平等，结论按假设、证明与来源判断。

## 1. 两步结果、形成角色与审查状态

| 对象 | 本批拟采用的精确合同 | 形成贡献 | 非作者完整审查 | 不得额外推得 |
|---|---|---|---|---|
| [QST主稿](../work/full-common-stop-fresh-spin-batch39.md)与[完整非作者审稿](../work/review-full-common-stop-fresh-spin-batch39.md)，QST1–7 | 原 proper Q 下完整实际共同停止 T；有限物理删边图的同一个 full-spin coupling；有限确定 Gaussian-dominated probes 与完整记录的乘积分解 | root＋audit_scale | audit_response 已冻结 PASS；零必修 | 有限 E_Q T、原 P 完成、额外 CP 擦除、自电流生成的自旋 |
| [SFC主稿](../work/schwartz-fresh-spin-completion-batch39.md)与[完整非作者审稿](../work/review-schwartz-fresh-spin-completion-batch39.md)，SFC1–15 | 同 Q、同 T、同 coupling、同 √V_R 归一化；所有实 R≥1 的固定有限实 Schwartz profiles 尾部补全 | root＋audit_native | audit_response 已冻结 PASS；零必修 | 随机标记中心、adaptive/infinite probes、S′ 拓扑、纯幂归一化或场极限 |
| [QST来源准备](../work/source-structure-qst-batch39.md)与[可逆原账](../input/source-structure-qst-batch39.json) | QST 六原件、原账与历史读取字段的无损元数据结构 | audit_scale 整理 | 元数据 PASS，不是数学票 | 不增加 QST、QVL、OQ、KS、MC、FT 或 N 的审稿票 |

Root 的 QST 形成贡献是完整共同停时与可数有限删边核的组合；scale 核验、发展并撰写。Root 的 SFC 形成贡献是平移 Gaussian 单位块尾部方案；native 核验同一核、实 R 取整、尾和与限序并撰写。因此 root 不充当任一稿的独立审者。Response 两次完整审查分别绑定各自原件并披露上游角色；其 SFC 审稿不再为 QST 加一票。本整合是内容转录，不能把 metadata 准备或 native 作者侧阅读计为新数学审查。

## 2. 同一个 actual proper Q 与实际停止图

固定实 R≥1，在临界自由零场最近邻 G=Z³ 上令
\[
 w_R(z)=e^{-|z|_2^2/(2R^2)},\quad X_R=\sum_z w_R(z)\sigma_z,
 \quad V_R=E_GX_R^2,
 \quad\delta_R={3V_R^2-E_GX_R^4\over2V_R^2},
 \quad c_R=3-2\delta_R\in[1,3].
 \tag{B39.1}
\]
QST 原合同适用于固定 R>0；SFC 的统一取整常数将本合批扩展部分明确限制为 R≥1。这里使用完整可和 Gaussian，未在半径盒内重新归一。

Proper Q_R 的四物理标记先验为
\[
 Q_{R,0}(a,b,x,y)={w_R(a)w_R(b)w_R(x)w_R(y)g_G(abxy)\over c_RV_R^2}.
 \tag{B39.2}
\]
给定标记，两实际整数流的 source 为 (abxy,∅)，原 NS 名义 source 从 (ab,∅) 开始；记录每次查询的两色奇偶答案。重复标签只在 source 集合中 XOR 抵消，四个物理出现仍保留。这个 Q 不是原 P 的独立目标先验及 (ab,∅) current law，不是 (ab,xy) 物理配对流，也不是选中分离响应的条件概率。

共同停止 T 是名义源消失，或者下一候选删边会分离物理目标时的答题前前缀。后一条边不回答、不删除。允许查询恰为 k=0,...,T−1，H_T 恰少这些 T 条物理边。任何更早允许共同停止，已回答的最后一条退出边仍计入其图。CP 辅助擦除不属于这些实际查询边。

## 3. 完整 T 的有限性与普通方差预算

QST 继承 OQ 的逐路径 origin 计数：完整原两流 union 的物理根分量 K_a、K_b 保留 singleton，并允许重复计数，U=|K_a|+|K_b|。每个 query origin 在其并集中，每条边只读一次，每个 cubic origin 至多提供六条 incident 查询，因此
\[
 T=\sum_{k\ge0}\mathbf1_{\{k<T\}}\le6U<\infty\quad Q_R\text{-a.s.}
 \tag{B39.3}
\]
几乎处处有限由 KS 对每个固定有限偶 source 对的实际分量有限性及四标记的可数混合取得。活跃名义源却没有可查询边的情形由原法则可行性排除。这里只用几乎处处有限，不用也不声称 E_QT<∞，更没有统一寿命矩。

已有 QVL 的非负损失级数在这个有限 T 上 samplewise 精确望远镜求和。以 V_w(H)=E_HM_w² 记真实自由图方差，令
\[
 \ell_T=1-{V_{w_R}(H_T)\over V_R},\qquad
 \mathcal B_R=\min\{1,3(2\delta_R-\delta_R^2)/c_R\},
 \quad 0\le\ell_T\le1,\quad E_{Q_R}\ell_T\le\mathcal B_R.
 \tag{B39.4}
\]
QST 的贡献是把旧有限停时/级数事实明确组成完整实际共同停止合同；并未重新发现有限源终止或普通损失预算。原 B37 的有限 horizon 采用合同仍原样保存。本式没有以 cylinder 收敛直接替代终末图收敛，也没有把额外 CP core 的删损混入普通物理删边损失。

## 4. 同一个可数有限删边 full-spin kernel

对每个有限边集 F，QST 采用既有 MC/QVL source-adapted FK 耦合及其固定 F 临界极限，选一个 joint full-spin law K_{R,F}。记 M_h=Σ_zh_zspin_z。上侧为原自由态 μ_G，下侧为 G−F 的真实自由态；所有确定性 |h_z|≤A w_R(z) 同时满足
\[
 E_{K_{R,F}}|M_h(\sigma)-M_h(\tau)|^2
 \le A^2[V_R-V_{w_R}(G-F)].
 \tag{B39.5}
\]
固定 F 的无限体积构造在紧 product spin 空间取耦合极限，完整可和 w_R 控制被它支配的 probes 的尾。一个已选极限核即可满足所有这种不等式，无需为每个 probe 重新选核。有限 lattice edge sets 可数，故可以对每个 F 固定一个核，并以 F_T(Γ) 选择；Γ 包含四物理标记、两完整整数流及整个原停止记录。

条件于 Γ，上侧 marginal 恒为 μ_G，因而上侧 σ 与**全部 Γ**独立。下侧 τ 条件 law 为 μ_{H_T}，是另抽的 fresh free spin；不是已有 current-generated spin 在该记录下的条件样本。MC 的源加权符号继承机制不等于全坐标 martingale；耦合误差的协方差并非 G−G_H，也未声称后者 Loewner 半正。这些旧机制与范围保持原归属。

## 5. QST 已审的 Gaussian-envelope 向量与全记录因子化

对有限确定 h_1,...,h_d，设 |h_i|≤A_iw_R，A_*²=Σ_iA_i²，且向量 Y 的每个坐标是相应磁化除以同一个 √V_R。同核平均给
\[
 \|Y_G-Y_{H_T}^{\mathrm{fresh}}\|_{L^2(\ell_2^d)}^2
 \le A_*^2\mathcal B_R,
 \qquad W_2^2\le A_*^2\mathcal B_R.
 \tag{B39.6}
\]
对任何完整记录的有界可测 Z_R 与固定 Lipschitz Φ，
\[
 \left|E[Z_R\Phi(Y_{H_T}^{\mathrm{fresh}})]
 -E_{Q_R}Z_R\ E_G\Phi(Y_G)\right|
 \le\|Z_R\|_\infty\operatorname{Lip}(\Phi)A_*\sqrt{\mathcal B_R}.
 \tag{B39.7}
\]
Proper Q 已归一为概率，不额外乘除 c_R，也没有首次失配选择质量 m 的分母。条件核独立性先给精确乘积分解，再用耦合费用控制差；有界 Z 可以读整个原记录，并不让 probe 变成任意 adaptive 随机系数。该预算是 Q 平均，不是对每一组固定 marks/history 都以同一小常数成立。

## 6. SFC 已审补全：平移块只用于边际尾控制

已冻结作者证明及完整非作者审稿取 C_j=j+[-1/2,1/2)^3，q_{j,R} 为 Rj 的确定性最近整数点。所有实 R≥1 均有
\[
 z/R\in C_j\Longrightarrow |z-q_{j,R}|_2\le\sqrt3R,
 \qquad \mathbf1_{C_j}(z/R)\le e^{3/2}w_R(z-q_{j,R}).
 \tag{B39.8}
\]
整数平移保持完整原上边际的 Gaussian 方差恰为 V_R；任一有限物理删边图 H 又有逐项 0≤G_H≤G_G。令 a_j(f)=sup_{u∈C_j}|f(u)|，则在上下两个**边际**中，每块磁化的 L² 范数至多 e^{3/2}a_j(f)√V_R。此处不使用下图平移不变性，也不主张有限外盒具有该整数平移方差恒等式。

对固定实 Schwartz f，S_f(M)=Σ_{|j|∞>M}a_j(f)↓0。Minkowski 将所有外块相加，得到对所有有限 F 与所有实 R≥1 一致的归一化边际尾界 e^{3/2}S_f(M)。固定 R 时系数绝对可和，故这个 L² 极限就是实际无限 spin sum。

重要区别是：平移 Gaussian 在这里仅作边际范数上界，不把其当作新的查询源，不需要它的第四亏损，不改变 Q，也不为各块换耦合。原 QST coupling、原 w_R、原 V_R 和原停止图全部保留。

## 7. SFC 已审结论与严格限序

对中央块截断 f_{R,M}，取
\[
 A_f(M)=\|f\|_\infty e^{\frac32(M+1/2)^2},\qquad
 |f_{R,M}(z)|\le A_f(M)w_R(z).
 \tag{B39.9}
\]
在同一个核中对中央块用 B39.5，对两个尾边际分别用 B39.8 的尾和，得到
\[
 {\|M_{f(\cdot/R)}(\sigma)-M_{f(\cdot/R)}(\tau)\|_2\over\sqrt{V_R}}
 \le A_f(M)\sqrt{\mathcal B_R}+2e^{3/2}S_f(M).
 \tag{B39.10}
\]
给定固定有限个实 Schwartz profiles f_i，令 A_*(M)²=Σ_iA_fi(M)²、S_*(M)²=Σ_iS_fi(M)²，并定义
\[
 \omega_{\mathbf f}(b)=\inf_{M\in\mathbb Z_{\ge0}}
 \{A_*(M)\sqrt b+2e^{3/2}S_*(M)\},\qquad
 \omega_{\mathbf f}(b)\longrightarrow0\quad(b\downarrow0).
 \tag{B39.11}
\]
两向量的每坐标均为 Σ_zf_i(z/R)spin_z/√V_R，同一核给
\[
 \|Y_G^{(R)}-Y_{H_T}^{(R),\mathrm{fresh}}\|_{L^2(\ell_2^d)}
 \le\omega_{\mathbf f}(\mathcal B_R),\qquad W_2\le\omega_{\mathbf f}(\mathcal B_R),
 \tag{B39.12}
\]
以及 B39.7 右侧替换成 \(\|Z_R\|_\infty\operatorname{Lip}(\Phi)\omega_{\mathbf f}(\mathcal B_R)\) 的乘积分解。固定 Schwartz profiles 的归一化边际二阶矩一致有界，所以 Φ 可为有界 Lipschitz，亦可为可积的线性增长 Lipschitz 函数。

限序是：先在每个固定 R 构造原临界 full-Gaussian law 与完整共同停时核；固定 M；沿任意实际 R_n→∞、δ_Rn→0 的序列取 limsup；最后令 M→∞。上界适用于所有实 R≥1，没有 H-family 交会前提。但它既不证明这种亏损趋零序列存在，也不排除其存在，更不证明原未删 field 自身已有极限。本批不交换外盒、源截断、随机寿命和 R 的未付极限。

## 8. 与其他已读合同的精确区别

| 既有合同 | 已给出的内容 | 本批保留的界线 |
|---|---|---|
| MC / FT | 源适配 coupling、fresh-field 与删除记录独立；FT 在自身平台/空间包络下有更强局部拓扑结果 | 原 SELF 保持自审；FT 更大 compact 的 source 控制不能无条件迁到本原 Q；本批不声称拓扑升级 |
| QVL / OQ / KS / N | 原 Q 损失级数、origin 计数、实际有限源/共同停止与临界法则 | 由 QST 既有完整主审合同采用，不因本草稿重新加祖先票 |
| FMV | 原 P 重侧首次失配后即时 query 图上的归一化 fresh-spin 付款 | 不是完整 P 终末图；其质量 m 与终末 likelihood 障碍不能用 proper Q 删除 |
| TH | 原 P 目标空窗和末端局部 target-spin 预测上界 | 不是全 Gaussian bulk 正捕获，也不是本 proper-Q law |
| MPK | 保全部初始物理 marks 的共同 spin→record 核障碍 | 本 fresh-spin coupling 方向相反，不重建 current-generated spin |
| RSO / CDT / LR 等 source occupation | 原两色 prefix、真实 CP source、完整根及有权小源尾合同 | 本批 ordinary loss 不去掉 inverse source、origin weight、辅助过滤或 CP 额外擦除 |

SFC 的具体补全是**固定实 Schwartz test profiles**，其归一化仍依赖原完整 Gaussian 的 V_R；它没有将 V_R 替换为已证明的纯幂。SFC 源账对10份主审/比较正文的完整阅读为1511 LF，重复显示仅计一次。那些比较来源的数学不因列入本表成为新的本批定理前提；旧审者身份原样保留。

## 9. 来源包、历史和 metadata 口径

本批保存QST六原件＋SFC六原件，共12份作者／审稿原件239865 B／4649 LF；另有QST source-structure三件281622 B／5886 LF，合15份原样副本521487 B／10535 LF。QST六原件140102 B／2736 LF，SFC六原件99763 B／1913 LF。作者阶段pending及后来response PASS均保持各自原字节。

QST source-structure 原口径为两本原账22个顶层 occurrence、12个唯一 source blob；18次顶层显式绑定来自同一历史 ref 0f69，原4处 null 原样保存。其42次完整显式声明去重为10个 ref-path-blob 绑定，仍只涉及一个历史 ref。嵌套两账＋两freeze的88条 local 身份对应27 paths；旁查50路径不等于50个独立 canonical 数学结果。外置 QVL 四原件、两条导航恢复、两本 peer 账的32来源项均是独立 metadata 口径，不能再加入22顶层计数。

SFC的三个peer正文保持原固定399c绑定，其余scratch来源保原null；QST保持原0f69。合并四原账共有42次顶层来源（10＋12＋10＋10）、18个不同blob，原显式绑定24次、原null18次；四账加四freeze内递归162条本地身份／45路径，历史54次声明／13个ref-path-blob／2个原固定ref，全部独立核准。审稿内三处嵌入作者原账／freeze精确恢复，原header、键序、actor读域、role、use均完整保留。当前f477889e旁匹配另为16个blob／61路径／38次有匹配occurrence；4次未匹配仅为SFC作者／审者所引尚未在该基线发布的QST主审。后继发布不倒填这些历史null。

native原冻结草稿的作者侧读域及其两次metadata显示截断补读保留在原companion。Root现已完整读QST95／审稿91 LF、SFC152／审稿91 LF，共429 LF；四份原freeze共348 LF、QST来源准备memo69／freeze414 LF、冻结草稿162 LF及原题18 LF已完整读。四原账结构、全部42个actor-reading-role-use投影与各新proof/scope/exclusion/role/execution头字段已分段读回；没有把元数据数量计为祖先证明新全文阅读。Root一次合并显示的来源准备中段被外层预算截断，随后完整单列重印memo69和freeze414补齐；四原freeze及所有数学主审完整阅读不依赖缺失中段。

Root自写metadata代码独立重建四账、四freeze和三处内嵌作者，重新枚举全部162身份／54历史声明及当前旁匹配，15原件与canonical副本逐字节核同。QVL外置4原件、2导航恢复及外账32来源项与SFC8条supporting metadata单列，不加入42顶层来源。所有数学程序、枚举、模拟、旧checker与收到helper执行均0，Python仅经uv作元数据。[最终转录核对](../work/check-batch39-report-transcription.md)与[manifest](../check/batch39-manifest.json)须绑定本次正式subject/nav字节；原证明、来源账、冻结草稿和其他unit不改。

## 10. 原题剩余缺口与下一研究路标

本批证明范围内，fresh free-spin 的有限确定 Gaussian/Schwartz 观测可在假设原亏损趋零时与完整实际记录渐近因子化。仍未支付的是将这种另抽自由自旋用于真正的原协议 terminal odd trial、从实际 response/current 信息得到正捕获、原 P 在共同停止后的完成、CP 的额外 core 擦除、source inverse 联合时间费用，以及与纯幂/全尺度唯一性/共形协变相连的必要接口。

冻结草稿记录的后续路标是共同初始物理标记中心：需要另证原标记尾部、依记录系数的条件费用及居中参考向量的条件分布。不同中心的联合probe还依赖相对标记位置。后到CCS稿正在独立审查，未作为本批前提，也不回写QST/SFC原来的确定profile范围。

本正式报告依据两份已完成的独立非作者审查采用上述窄合同。Root参与QST与SFC形成，不能对二者提供独审票；本次整合及最终转录均不增加数学票。CCS共同随机中心和高阶根矩检查点属于独立后继，不加入B39前提。发布须使用实际新父、全仓未选叶保护、条件更新和每件完整原始raw读回，随后独立回执；原始联合目标继续OPEN。
