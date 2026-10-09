# B28 只读前沿：cce9 固定快照的十三 unit 与七份新报告

2026-10-09 UTC。Reader：response；并行协助：native 完整读取 peer331、peer333 两报告并写范围备忘，response 随后也亲自完整读取两份精确缓存。Unit仍为 Ising 3.3.4。

**结论：七个 unit 报告了实质推进，但原题联合命题仍未解决。需要更新旧缺口措辞：受普通协方差保护的实际 CR 阶段完整 KL 在每个固定尺度下已获有限上界；一般有限图初始 M4 比较已由先行 Defect 证明闭合并被 peer336 采用。所需的临界小量率、正时间完整后验预算、必要核心占用上界与全实尺度固定非 Gaussian 幅度仍未获得。**

本备忘只承担固定快照的前沿阅读，不是七个新证明包的完整独审。下面“报告证明”均指所读报告明确陈述且列有其完整审稿的结果；本次没有顺着链接读取这些新底稿或给它们额外 PASS。若要把其中公式作为本 unit 新前提，须先实际完整读取相应主稿和必要独审，核查概率律、停止协议和尺度量词。

所有缓存、来源账和本备忘只写 scratch。没有修改任何 repo 文件、同行 unit、冻结作者稿或既有审稿。新前沿用于 B28 intake；不追溯改变第27批的既有采用范围。

## 1. 固定树、差异与原目标

只读对象为 main commit cce9f458cf4749f9f6a5b2d727e9d521c6702ce5，完整非截断 tree e2fb46dc04ff7840bdff043ed5622e3e23511cc1。已有本地快照是 batch27-freeze-intake.json，观察记录为2026-10-09 02:36:02 UTC；commit 本身记录时间为02:27:09Z，这两个时间不互换。

比较基线为 batch27-preflight.json 的1234c931550c853691e306f335d25ef4360f3d4b、tree21388647015c1a4a3ca0147616c6c7c677d0d123。两棵完整树从6961到7183个非目录叶，250条变动路径全部属于七个其他 unit；本 unit506旧叶的 mode/type/blob全未变。250是改变路径数，222是净增叶数，两者不同。

原目标仍是指定三维最近邻单位耦合、零外场、临界 free Ising 状态中的一个固定 \(c_{\rm norm}>0\)、固定 \(\Delta_\sigma\in(1/2,1)\)，使纯幂归一化自旋场沿全部实 mesh 趋零收敛为唯一非零实温和分布，并同时有全部固定实 Schwartz 混合矩；同一最终场还须非 Gaussian、满足完整标量 OS/欧氏对称/聚类、光滑分离点相关及规范二点函数，对全部有限可容许 Möbius 映射包括 SCT 协变。新预算、条件分支、子列或有限图结果都不能替换这个合取命题，也未严格否定它。

本次重新完整读取61 LF的 B27 十三 unit 地图，继承未改变 unit 的既有证明读取等级；没有再审它们的全部历史。编号、体量、发表先后和读者身份不代表证据等级。

| 平等 unit | 1234叶数 | cce9叶数 | 变动路径 | 本次读取及当前层级 |
|---|---:|---:|---:|---|
| plain | 327 | 327 | 0 | 无新内容；既有条件路线与未解合取义务按原读域继承。 |
| -2 | 174 | 174 | 0 | 无新内容；源/场/极限边界按原读域继承。 |
| defect | 661 | 661 | 0 | 无新内容；先行 clock/M4 结果被同行采用不构成本目录新改动，也不证明最终场。 |
| 3.3.1 | 1255 | 1268 | 18 | P32报告221 LF全文；新底稿/独审未读入。 |
| 3.3.2 | 994 | 1000 | 11 | B83 resumption135 LF全文；其 RCF74184字节主稿和完整审稿未读入。 |
| 3.3.3 | 1933 | 2066 | 136 | DH/THP/HC接续报告149 LF全文；三个新底稿/独审未读入。 |
| 3.3.4 | 506 | 506 | 0 | 固定快照仍是本 unit 的受保护506叶；进行中的 B27 发布及 B28 scratch 不能倒写进该快照。 |
| 3.3.5 | 483 | 489 | 11 | B25报告242 LF全文；PM/PP新主稿/独审未读入。 |
| 3.3.6 | 151 | 175 | 29 | B12报告336 LF全文；六新主稿/独审和新采用审计未读入。 |
| 3.3.7 | 117 | 117 | 0 | 无新内容；既有报告层级继承，未新增证明采用。 |
| 3.3.8 | 103 | 122 | 21 | B5报告346 LF全文；TP/PM/PF/MC底稿及独审未读入。 |
| 3.3.9 | 111 | 111 | 0 | 无新内容；既有同源森林/交叠范围继承，不推广到任意有圈图。 |
| 3.3.10 | 133 | 154 | 24 | B6报告398 LF全文；CW/FT/RT/SB底稿及独审未读入。 |

## 2. 七个精确报告与阅读范围

共同 immutable ref 为 cce9f458cf4749f9f6a5b2d727e9d521c6702ce5。下表 unit path 相对 research；每件均完整阅读全文，包括其来源、失败、独审和限序段落。完整 URL、绝对 cache path、SHA256和逐叶差异保存在 batch28-frontier-cce9-sources.json。

| Unit / unit path 下的选定报告 | 字节 / LF / CR | Git blob | scratch cache |
|---|---:|---|---|
| 3.3.1：critical-3d-ising-conformal-limit-gpt-6-astra-pro/output/ns-guarded-information-ceiling-2026-10-09.md | 13026 / 221 / 0 | accfbeb43d0c5cdc82bc4b70d8505a75f18f52c0 | batch28-frontier-native-331.md |
| 3.3.2：critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/input/batch83-resumption.md | 18067 / 135 / 0 | 4a23706ca71f4c27ef765eb3320c99670b35e4cc | batch28-frontier-332.md |
| 3.3.3：critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/output/continuation-history-clock-2026-10-09.md | 12411 / 149 / 0 | b3457583f3adccf97482326cf19c5ac144df95bc | batch28-frontier-native-333.md |
| 3.3.5：critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/output/batch-25.md | 16143 / 242 / 0 | ee87e62086ad680a39a7b51364594efa07645185 | batch28-frontier-335.md |
| 3.3.6：critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/output/batch-12.md | 20533 / 336 / 0 | e129cade5cc00824ebdb6d68d12c519f75148a2d | batch28-frontier-336.md |
| 3.3.8：critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.8/output/batch-05.md | 22443 / 346 / 0 | 96727e54a5beb905317244425397a6d7c5b7c6de | batch28-frontier-338.md |
| 3.3.10：critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.10/output/batch-06.md | 20390 / 398 / 0 | 49a3ecb3808334180987842e441cc3743eb82c05 | batch28-frontier-3310.md |

七件都由 GitHub plugin 在指定 ref取得，并由原 bytes重算 Git blob匹配固定树。331/333由 native先缓存；response完整读其正文和 native68 LF备忘，因而这里不是只接收子代理摘要。其余五件由 response获取及完整读取。没有把此前 B27的六份旧报告又计作新阅读；新 peer332 选择的是完整 resumption，亦未将旧 ENTRY1—100升级为新主稿全文。

## 3. 3.3.1 P32：guarded 全阶段可积性已付，缩小率未付

P32 的 GI/TP继续使用原 NS 记录与 P31同一个 CR 观察阶段。proper 第一色有限测度为 \(N_1=cQ\)，初始测度 \(\Gamma=\xi P_U\)，固定标记的条件似然为 \(R_1/\xi\)，不是 \(R_1/c\)。它们与响应选择律 K/m不同。

在实际终点协方差受保护 \(G_H(x,y)\ge\rho G_0(x,y)\) 时，两个方向的 GKS 给
\[
 \rho\le R_{1,k\wedge\nu}
 \le B_{xy}=\frac1{\rho G_0(x,y)^2}.
\]
保护规则在答案前检查删边后的普通相关，故包含真正导致跨越的最后答案之后的状态。它不是任意未保护 common stop的统一界。

报告据此给实际完整累计 KL
\[
 \mathcal C_A^\sigma\le
 \int_A\log(B_{xy}/\xi)\,d\Gamma
 \le\int_A\log B_{xy}\,d\Gamma<\infty
\]
在每个固定真实 Gaussian 尺度成立。标记距离下界及 Gaussian可积性先付清，才作终点/初始熵相减；不需要有限平均寿命。**因此原受 guard CR 阶段的 core和tail不再应被描述为“固定 R 可积性尚未证明”。**

在同一个 H包络上，GI进一步报告
\[
 \mathcal C^\nu\le
 4\log(2+R^3/\lambda_R)+2\log(1/\rho)+C_H,
\]
并有真实晚停 \(p>1\)矩，保留尺度损失 \((R^3/\lambda_R)^{2(p-1)}\)。正常完成子测度的投影使承担尺度对数的质量降为旧成功质量；没有把未来成功事件先告知观察。

TP将实际尾精确拆为截断凸势、稀有终端 overshoot和常见终端 overshoot。常见部分随 cutoff指数小，其他部分现在也有有限标记上界，但仍可能是所需对数级。未证 \(o(\log(1/\delta))\)，也未提供幅度矛盾。

对本 unit：它可能是 JPA某些具精确 guard的停时的额外信息上界；JPA已有固定R affinity有限性，不靠 GI补洞。不能把该新 KL预算搬到任意 JPA mask/stop，也不能从有限性或对数上界推出 JPA20 的 \(O(l)\)。它继续使用 H，未解决 HS 的任意坏尺度交会。

## 4. 3.3.2 RCF：可支付的是投影核心源平方

完整 resumption报告将旧 NS和TIP两个已构造 policy分别处理，不静默互换记录。回答前从原 prefix选择包含查询边的真实 core，选择不查看目标或下一个答案；只去掉有限个合法一顶点附件。临界版本允许 core/选定附件本身无限，但不假设无限 block tree。

全 query-component源相关可分成 \(\alpha s_B\)，外枝 \(\alpha\) 可任意小；新式留下实际 predeletion core源 \(s_B\)。source-aware路由 \(R_{xy}\) 与 vacuum路由 \(v_{xy}\)严格不同，\(\Theta_{\rm br}=R_{xy}/v_{xy}\)，\(\chi_B=r_B/G_B\)。报告的原律恒等支付是
\[
 E_{P_\pi}\sum\kappa\,\chi_Bs_B^2|q-p|
 =cE_{Q_\pi}\sum\Theta_{\rm br}^{-1}s_B^2|q-p|
 \le l_\pi\le\delta.
\]
因此原 P 上保留普通协方差 \(\kappa\ge\rho\) 可付 \(l_\pi/\rho\)；Q 上仅保留枝放大 \(\Theta_{\rm br}\le\Lambda\) 可付 \(\Lambda l_\pi/c\)，不另要求 core插入比有界。core targets 的枝因子为1。

实际 core源若可用至多 L条 predeletion core边连接，GKS给 \(s_B\ge t^L\)，所以该明确子类获得未带源平方的局部TV上界，外枝因子无需下界。它没有证明必要费用被这个子类捕获。方核加长 pendant path展示新权重的适用范围；长矩形圈展示不能一般删掉 \(s_B^2\)。后者只有限前缀校准，原四标记概率很小，不是临界平均反例。

对本 unit：RCF与 RB/SFN/JPA的来源和 component/core层级直接相关。未来不能笼统把所有小全局源历史都列为未付；有合法剥离时，小全局源可能只是外枝小，而 core源仍已付。要把它用于 JPA，还须完整核 RCF主稿/审稿，明确其 P/Q线性TV权重与 JPA平方根 affinity权重、停止和路由条件的转换。现在不能因此删掉 JPA的 \(u_1u_2\)、第二色因子或原 target权重。

## 5. 3.3.3 DH/THP/HC：真实可预测 clock的带权支付

DH报告在原 P/Q下的补偿倒源非负超鞅、共同被杀参考和准确初始质量 \(\alpha_w=W^2/V\)。非桥补偿保留，odd bridge有真实 killing。固定前 N次查询的 TV界仍含 \(\alpha_w(1+t)^N\)；不是任意长历史已付。THP的固定耦合大圈反例排除一般逐点横向/删除比较，不给立方临界历史频率。

HC在原 LB/RB停止及合法、目标无关的一顶点分解上先给 core平方源预算，再对任何逐路径总支出不超过 L的可预测 \(a_k\)证明
\[
 E_Q\sum(a_k/\Xi_k)^{2/3}d_k
 \le(L_*l/c)^{1/3}(M\alpha_wL)^{2/3},
 \qquad \Xi_k=e^{C_k}\chi_k,\quad d_k=|q_k-p_k|.
\]
这里 \(\chi_k\)保留其他源分量/附件，C是实际非桥补偿。原 Gaussian origin clock与相对协方差 clock都可代入；后者末次 overshoot的 \(1+\log(1/\rho)\)不能删掉。源平方和可预测超鞅支出结合是真正累计定理，不只是固定query数。

未带权界只在明确子扇区 \(\mathcal G_A=\{\Xi_k\le Aa_k\}\)成立。覆盖所需费用、互补成本和 KL secant均未付；报告明确给充分率 \(\delta_R\alpha_R^2A_R^2L_R^2\to0\)，不把任意 \(\delta_R\to0\)当成此率。

另一个与本 unit已审 NCS的代数校准应保留：实际种子 \(\delta_R\alpha_R\ge1\)意味着若 \(A_RL_R\)有固定正下界，上述充分率在亏损坍缩分支不能成立。A可以缩小，但其好扇区也随之受限；此观察不否定 HC带权 theorem或未来有用捕获，只说明不能使用固定阈值就宣布矛盾。这里是跨已述公式的校准，不冒充 HC报告自己的附加 theorem。

DH的被杀参考或 HC的次概率 clock测度仍留无界逆core源被积函数；总质量至多1不支付该函数。SQ仍是指定 \(\lfloor n/16\rfloor\)序列，不能改成任意实R或任意亏损坍缩序列。故 HS接口和 JPA20均未由报告闭合。

## 6. 3.3.5 B25：终点鞅和转换常数已推进，完整正时间预算仍缺

这条路线是原单副本 Gaussian观察，不是双副本 allocation或 NS记录。报告给固定终点 T的实际残差鞅：校准系数 \(b_T=(I+TA)^{-1}f\)，移动确定性源 \(X_{T,u}=X-(T-u)b_T\cdot s\)，终点非线性剩余
\[
 N(T)=\int_0^T E|\operatorname{Cov}_u(X_{T,u},s)-b_T|^2\,du.
\]
完整向量均值消去、真实输出曲率与奇偶 Poincaré使转换无 trace/维数成本。累计有效四阶平方预算 PM22 若有统一相对 J3上界，就足以支付 CV28；PM22 本身仍 OPEN。移动源依赖终点/窗口，不能简单称它严格弱于固定源 PF18。

对一般满足双边 Hessian界的偶密度，报告给最佳线性投影后奇函数余项的 \(1/(6\gamma^3)\)三阶导数平方界；用于实际后验后，既有 PF转换常数从6改善为1。它保留先行 even-Poincaré和算子背景归属，没有声称高阶不等式全域首创。

完整 cumulant Itô能量演化保留正的第五阶平方和无已知符号的源腿/三阶混合项。初始零场 \(-8J_{3,I}\le\mathcal Q_4'(0;I)\le0\)没有统一正时间区间。真实两自旋/源适配/实际后验平均下，同一交叉条目的后验平方可比其自身初始平方大无界倍；但完整张量有其他初始条目可付款。因此它反驳逐项捷径，不反驳 PF18/PM22/CV28整体预算，更不反驳三维 Gaussian源。

对 HS：既有 BH有界分支未由本批证明为无条件。对 JPA：此处“后验鞅”不是 NS源似然；两种实验的初始/正时间预算不能仅凭术语相近互换。

## 7. 3.3.6 B12：初始M4已闭合，有限单环与实际空间接口

报告采用先行 Defect finite normalized clock证明，含重复formal labels和混合 partition denominator，给 \(|U_{4,L}|\le-U_{4,J}\)（\(J\ge|L|\)），从而一般有限 M4与此前分解的初始预算闭合：
\[
 R\le0,\qquad \|L\|_{\rm HS}^2\le2304A,\qquad V_m''''(0)\le2496A.
\]
该组合在相应固定临界源范围也有继承；不是归一化亏损随耦合单调，也不是正时间 remainder界。peer336明确把旧未成功直接尝试保留为历史，并归还 Defect/QL/peer333先行成果。**不能再将“一般有限初始 M4尚未证明”作为当前全局缺口。**

新的有限 unicyclic预算允许异质耦合、任意非负全源、任意 observer子集和附树：
\[
 \mathcal O(G\circ G,s)\le32\delta.
\]
它通过精确四弧核及两棵 cut-tree覆盖证明，常数与圈长/附树规模无关。强度1/6的合法 logistic观察可得条件 covariance至多 \(-\delta/9\)；未证旧强度1/3，也未证广泛多圈临界图比较或非消失 \(\mathcal O\)。

forest-cover若有原响应平方的非负覆盖总质量 B，报告可付 \(\mathcal O_H\le2B^2\delta_H\)。但实际 cubic物理子森林只有指数距离相关，原Gaussian响应要求线性覆盖质量至少cR、平方覆盖质量至少cR²；所以统一有界正物理森林覆盖方案被实际模型排除。这个障碍不排除 hidden vertices、增强有效耦合、signed组合或条件森林，更不否定 \(\mathcal O\le C\delta\)本身。

单顶点附件的 AP给原 allocation任意共同 q_H观测下精确源消去，even variance和 A都按同一 \(\alpha^2\)缩放；适用域必须保留所有观察点且每个删分量最多一个接口。临界有限core的实际外部一般不满足此条件。另一个 AO说明固定 articulation counterterm的强归纳猜想在一条边的小第二源上失效；普通源预算未被反驳。

空间 RF报告把实际原 reflected-flux占 bubble正比例、所有实R的 \(B(R)\lesssim\chi(R)^2/R^3\)、严格全相对尺度增长 \(3/2+\varepsilon\)三者相连。新下界仍是假设；现有固定正 flux和 bubble至少log增长不足以给 bubble大小的flux。谱端点及其 Gaussian sign-field校准保留列明正性，但不是NN Ising、完整GKS或switching模型。

对 HS：这些全相对尺度正条件一旦证明可能提供更强尺度输入；本报告没有证明它们，因此不改 HS无条件缺口。谱校准可用于防止只凭必要二点条件误推增长，但不能拿来作实际 Ising坏尺度反例。

## 8. 3.3.8 B5：真正全实跨尺度磁源比较，归一化比仍在

此 unit固定其原径向参考 \(\psi\)，\(\Gamma_L^2=EM_L(\psi)^2\)，\(X_L=M_L(e^{-|\cdot|^2})/\Gamma_L\)，\(v_L=EX_L^2\asymp1\)一般不是1。报告的 \(\delta_L=-\kappa_4(X_L)\)也不是本 unit的 \(-\kappa_4/(2V^2)\)。若比较相同Gaussian形状，需 \(R=L/\sqrt2\)及 \(\delta_{\rm normalized}=\delta_L/(2v_L^2)\)，不能直接混用两个δ。

MC报告原正有限磁强压力/相对熵亏损 F=R或E，在固定强度上对任意实 \(M\ge L\ge2\)给
\[
 F_M(\theta)\ge(M/L)^3(\Gamma_L/\Gamma_M)^4
 F_L(\theta)\exp[-C_Ae^{-c_AL}].
\]
尺度比无上界、误差不随比值累积，是实质全尺度推进；但是单调的是带 \(\Gamma_L^4L^{-3}\)及可积修正的复合量，不是归一化 F本身。实际平移中心的指数小误差已付，非负分离距离响应保留；未知归一化/磁强弹性的长期抵消仍未付。

TP的空间与谱正半径恒等式去掉二点中心误差，留下 \(\operatorname{Var}T-ET\)长期有符号积分。若Gaussian探针将来有固定纯幂振幅，可精确转移到原径向 \(\psi\)；现有条件未证明探针纯幂。对数周期Gaussian例子仅说明已列二点结构不足，未具全Ising法则，不是原题反例。

PM在原FK内簇/边界几何及真实自旋条件下给平均 precision矩阵界和实际界面能量入口，不把 \(G_C-\bar K\)全部计作几何保留。PF把真实磁源压力与保留网格的完整 \((P,Q)\)响应比较推进至四阶；正Fisher响应仍需误差低于实际缺陷。全实强度—尺度漂移的长期有符号项、界面量正比例、固定亏损幅度继续缺。

对 HS：这是最直接值得后续完整审读的跨尺度新输入，但报告中的未知 \(\Gamma\)四次比值仍可能抵消体积增益；不能仅凭该式宣布任意亏损坍缩序列进入某个固定 H_A。对 JPA没有直接的记录法则替代。

## 9. 3.3.10 B6：Ward接口扩大，完整共形性仍不自动成立

报告将同一个实际应力 Q0从无散度向量場扩展到任意紧支向量场，保留非零行和和 half-density作用，完整 strain误差为 \(O(\sqrt a)\)，Weyl/Gaussian接触得到明列小源因子。新 compressible Ward桥需要同一个有限非零 Z适用于全部 v、f，并证明完整实际响应趋零；本批只证明比较，不证明该消失或canonical divergence。

有限辅助矩阵得到正确标量权重和全部固定Schwartz seminorm下二阶一致性，并完整保留正RN密度。只有在探针全部轨迹附近实现相应 similarity/SCT时，密度的弱中性才是目标共形条件。一般compact diffeomorphism无补偿不变性不是原题额外目标。避开有限极点的两段SCT几何输运已处理，尚未证明物理共形不变。

原奇子格线性场、真实二十星/五十三halo循环以及 retained场误差得到准确接口；局部非零Walsh/有限能量只支付指定局部residue，不是临界场非Gaussian幅度。预测应力与循环得分的同一Z匹配、SCT连接区有符号混合仍未付。

重要导航修正：一般第三法向正侧OS Dirichlet界无需先证明逆三次谱矩有限。已证三次轴质量可经半轴Hankel–Hardy支付全部合法signed/complex profile；ordinary Fourier二次模的对数边界仍可能存在。对角应力同级界、raw O(1)预算、更强joint低能抑制继续开放。不能继续把该 inverse-third前置列为所有第三法向OS的缺口。

这推进原题的共形候选接口，与 HS的H-family记号或 JPA的NS记录不是同一对象。这里 HS还可能指 Hubbard–Stratonovich辅助场，勿与本 unit的 scale-interface简称混淆。

## 10. 对 HS/JPA 的采用判断和建议阅读顺序

本人此前对 HS v2及其必要 GW/DC/DS来源已有完整非作者审查，本次只复用其既有范围。为了比较 JPA适用性，本次只读取 JPA LF1—65、180—270、272—323：有限模型/原P/Q定义、完整停止和、SFN偏差接口、JPA20未付项及临界限序。没有声称本人完整独审 JPA；其完整非作者审稿由 native另行完成。

就所读七报告，**没有一项要求修改已冻结 HS或JPA的数学陈述**。HS的固定H包络、按固定A选择guard/mask以及最大H_A族不足的边界仍必要；JPA的联合marked-prefix恒等式、实际源/第二色/外分量因子和 proper P/Q限序仍必要。JPA20是待证总付款，不能因报告出现“完整阶段上界”或“可预测clock”就记为已解决。

下一次若以这些结果形成新前提，建议按任务直接性读取：

1. **RCF及完整独审**：比较 core源平方如何替代全component源平方、原P与branch-retainedQ的不同支配。最接近必要小源余区的进一步几何定位。
2. **HC/DH及完整独审，必要THP**：核可预测clock、补偿/剥离因子和原先验质量，避免重做已经证明的带权支付；新工作应针对有效因子/clock之比或真实费用捕获。
3. **GI/TP及完整联合独审**：需要固定R可积性或同H对数上界时，携带CR实际guard和固定标记归一化。不要把其界套到未保护common stop。
4. **MC/TP及完整独审**：若推进 HS全实尺度接口，核原参考归一化、有限磁强和跨尺度比；若推进纯幂幅度，处理剩余半径曲率而非再算中心误差。
5. **RF/SC及完整独审**：若想用反射正性/二点结构来保证H交会，先核新条件等价与非Ising端点校准，避免把必要条件当足够条件。

这些候选的21个精确主稿/审稿 path/blob均已从cce9树提取进来源账，**仅树身份，尚未fetch或全文采用**。例如GI主blob64d5907b3ae86b2619c66254aa01853b12004d9c、TP主78ffedfca7b07a3f1cd54fd532e886618cd248ae、RCF主2f4ef0cd97c9e4cca6ab36150f11518bb51c8d54、HC主d894a990fd69620d6bfaed4e7bde86297ac445ed、MC主d822d8716920be787d3a46b09d61b93f99930af4；对应独审身份一并列出，不能只拿本备忘当证明来源。

## 11. 执行和冻结边界

来源账 batch28-frontier-cce9-sources.json为50030字节、651 LF、0 CR，blob c08105c947779e8c53b76f2df4200b5b1b4e7dbd，SHA256 dbc8432c4c7b1b28865351fe163216a84152f15cf3b2d033af29f901942794df。它含七cache身份/全文读域、十三unit计数、完整250路径列表、21候选底稿的仅树身份及本次HS/JPA实际读取边界。

native的两报告辅助备忘为 batch28-frontier-native-memo.md，9426字节、68 LF，blob71c0c6d364806500967c2edd92f4e73189d61170，SHA2567808a2f01fa888765d547bcc942c953549796dff5b2c39b5d1574f7fa194e77f。其新底稿未读范围与本总备忘一致。

执行中一个纯元数据组装脚本在写文件前失败：unit枚举未排除research根级叶，13unit断言中止。修正为只取 research/<unit>/ 内路径后，250差异、13unit和506本unit保护全部核准。此失败无文件写入，不是数学测试失败。读取过一次较长base64工具响应，随后只保存精确bytes并通过可读文本完整阅读；没有将编码内容的显示当数学正文审读。

本次数学程序、模拟、图枚举和旧checker运行数均为0；peer报告记载的程序只作为其报告事实转述，未在这里复跑或认证。GitHub只读fetch、字节/hash/tree核对和新scratch文档写入之外无外部行动，没有发送Forum消息。固定cce9并非声称永远最新；B28真正发表仍须由root另取当时最新完整父树并保护同unit并发内容。
