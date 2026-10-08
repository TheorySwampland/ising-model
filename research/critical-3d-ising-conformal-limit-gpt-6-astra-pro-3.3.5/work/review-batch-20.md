# 第二十批报告完整非作者范围复核

2026-10-08 UTC。Ising 3.3.5。审查者：peer_survey_a。

**结论：PASS。** 已全文读取最终报告、两份主稿及各自完整独审，核对报告的公式、条件、归属、限序、晚到来源和未解问题边界。报告准确总结 UP 与 PG，未将条件性全过程上界或微观信息下界升级为原题已经解决。审查提出的 compact profile 非零条件和有限向量括号两处澄清，已由报告作者在最终冻结前补齐；没有未解决的必改项。

这是内部、非盲、非作者审查。报告作者为 root；UP 作者为 root、concurrency_audit，PG 作者为 peer_survey_b、root。本审查者未参与两份新主稿的推导，已担任 UP 的完整非作者审查者。此次完整读取 PG 主稿和 concurrency_audit 的独审，独立重建报告实际使用的 PG 公式与限序；不把报告审查虚称为再次全文审核 PG 的所有历史证明链，也不把他人的来源读取改记为本人的全文读取。

## 1. 最终冻结对象与读取范围

本复核绑定 [output/batch-20.md](../output/batch-20.md) 的最终对象：

| 项目 | 最终值 |
| --- | --- |
| bytes / literal LF | 14,799 /160 |
| SHA256 | a62bc62fcb99632793458313aaf637b3842ab471647d39d020c4adf1c66e398f |
| Git blob | 262bd3b5de6ff7da0e0107664f83514b1f0a608a |

初读版本为 14,782 bytes、SHA256 2388565c29884bf6e6d5b3bbeb9496e4cdcdece167727e11d12a7d2f3c97d986、blob f24c4486aa418447aca908e412e3d408c7143b15。初版全文读完后，报告作者仅补入“非零”并明确有限向量括号。我直接回读了这两处，重新核算最终字节身份；初版其余完整读取与最终两处复读合成最终全文审查范围。

两处修改的数学意义明确：

1. PG 的 compact profile 必须非零；否则其算子范数可能为零，不能定义报告使用的速率归一化。最终报告已写“固定非零、非负光滑紧支撑剖面”，与 PG2 一致。
2. 目标明确写作 \(F_R=\varphi_R((V_R^{-1/2}\sum_i b_{j,i}\sigma_i)_{j=1}^m)\)，即有限向量的一个标量函数；不再使末置下标产生逐坐标函数的歧义。

直接核对的冻结数学对象如下：

| 对象与读取范围 | bytes / LF | SHA256 | Git blob |
| --- | --- | --- | --- |
| [UP 主稿](native-record-uncertainty-profile.md)，全文 UP1–21 | 17,204 /382 | ab38c6041fc43438e54e3f3146faf3c7ff3e380c08c3fb285ca4ff4f3b9ad645 | 2dad74b351d487aa36e1af3d3aa297881b180ce1 |
| [UP 完整独审](review-native-record-uncertainty-profile.md)，本人此前逐式完成 | 17,883 /176 | bfe7bdd990e3fb70056199884c3925eaa89c615563b79157e55872ed19d17e2c | 3e9c6e7fc1e558cde590c11fb6e24cbb43533af9 |
| [PG 主稿](plane-supported-native-globalization.md)，本次完整七节、PG1–15 | 21,276 /236 | fe061a370f9a8840e00b6859fc13074bbad801b95e2a3cbd56325549b0867c48 | ed63acfbf22cf844a8c213cef2f83195f538f2c9 |
| [PG 完整独审](review-plane-supported-native-globalization.md)，本次全文读取 | 13,950 /139 | a7a3e627f1a168b770df9abbd61522da65de70a943a3ad4b7efa45dae4b4781a | feabc6ffd38bb964d31e530dde5570e888f468da |

这四份身份均实际重新核算，与作者及独审冻结值一致。UP 数学审查中，我直接读取 NE §§1–4、NE1–17，并核对 Alvarado v4 模型、自然对数约定、Theorems 1–3 及邻近说明；详见已冻结 UP review 的准确读界。本次不扩大该范围。

PG 独审明确由 concurrency_audit 全文读取 MNP 和 PNP，重建原 law、plane normalization 和 fixed-scale passage。我直接读取的是 PG 与该独审；采用其明确范围内的 MNP 输入，不将该代理的祖先全文阅读改记为我的本次阅读全文。既有 NPG 尾机制本审查者以前已全文重建，此次又核对 PG 中的支持条件、估计器及尾常数。

## 2. UP 的报告公式与适用 law

报告§2保留了原临界自由态、最近邻有限局部场界、确定的非负可和速率，以及元数据 \(U\) 与整份 fresh spin/noise 的独立性。集合 \(A(U)\) 有限、平均基数可积。这里先固定 \(u\)，再对观测输出平均的 \(H_u(T)\) 与 \(P_{\rm succ}(T\mid u)\)，正是 UP 使用的两个量。报告没有把它们变成每个输出上的后验原子界，也没有覆盖依赖这份观测或新自旋选出的记录。

两条 profile 界及附加失败界分别对应 UP3–4：

\[
 c\Gamma_u(T)\le H_u(T)\le C\Gamma_u(T),\qquad
 e^{-C\Gamma_u(T)}\le P_{\rm succ}(T\mid u)
 \le e^{-c\Gamma_u(T)},\qquad
 1-P_{\rm succ}\le\min\{1,C\Gamma_u\}.
\]

其常数依赖局部场界，覆盖所有有限 \(T\ge0\)、空记录和零 rate。相关 Ising pattern 本身不被假定为独立。报告对三个证明步骤的叙述方向正确：熵链中进一步给定全部其他自旋支付下界；在给解码器额外补集信息后，棋盘子集才因无内部边而分解；符号 decoder 的错误在给定整份自旋后由独立噪声产生，且错误率不随该自旋配置变化。

标量熵首项 \(\sqrt{\pi/2}\operatorname{sech}h\) 与 MAP 首项 \(\operatorname{sech}h/\sqrt{2\pi}\) 的归属准确。Alvarado 等 v4 的二元特例给 \(d=2\)、\(B_P=\operatorname{sech}h\)，其 Theorems 1、3 分别给熵与 MAP 风险相对于 \(\Phi(-\sqrt v)\) 的极限系数 \(\pi B_P\)、\(B_P\)。报告不把经典首项当本批发现；对有界 \(h\) 一致的余项和全 \(v\) 比较由 UP 的自足证明支付。报告也没有冒称作者或复核者读完该论文全部附录。

## 3. Native 应用、事件概率与 NE 的 SQ

报告§3准确使用 NE 自己固定的 SQ 列表、Gaussian bulk 权重、原 bulk 方差与 \(\lambda_R\)。有序物理端点按 \(w_aw_bG(a-b)/V_R\) 抽取，硬记录来自单条 sourced current 的 marked odd component \(S\)，随后在固定球内截断。没有换成 sourced-plus-vacuum complete component \(C\)，也没有作按信息或容量的改权。

旧 NE 事件只给 \(P(\mathcal E_R)\ge\eta>0\)，在该事件上有 \(|A_R|\ge cR\)；报告将路径事实准确留给已发表输入。由于 \(w_i\le1\) 且 \(g\) 递减，

\[
 E\sum_{i\in A_R}g(s_Rw_i)\ge E|A_R|g(s_R)
 \ge cR g(s_R).
\]

这支付的是平均条件熵发散；在 \(\mathcal E_R\) 上的成功概率则由确定于 metadata 的 profile 逐条界控制，故统一趋零。无条件恢复失败只得到 \(\eta-o(1)\)，不能升为趋一；报告明确保留了这个区别。

对 \(s_R=(2-\varepsilon)\log R\)，\(0<\varepsilon<2\)，有
\(Rg(s_R)\asymp R^{\varepsilon/2}/\sqrt{\log R}\)。
对 \(s_R=2\log R-(1+\varepsilon)\log\log R\)，固定 \(\varepsilon>0\)，有
\(Rg(s_R)\asymp(\log R)^{\varepsilon/2}\)。
这两处指数、平方根和 loglog 系数均正确。一般熵/条件失败结论需要 \(Rg(s_R)\to\infty\)；source 尾趋零另需 \(\lambda_Rs_R\to\infty\)，报告也单列了后一条件。NE 的 \(\lambda_R\ge cR^{3/2}\) 足以支付展示的两个窗口。

报告保留三种不同量：全 microscopic trace、source covariance-difference 的加权平方积分，以及 posterior-mean difference 的时间上确界二次矩。仅前者通过所有 bulk rates 为正的最终 pattern recovery 等于两倍剩余熵。后两者分别使用 \(4K_0/T_R\)、\(36K_0/T_R\) 尾界。它们既不互相等同，也不从微观熵发散推出宏观 source 增益为正。UP17–21 和这些晚尾结论不需要 \(\delta_R\to0\)，报告对此无误。

## 4. PG 的支持条件、归一化和两个后验过程

报告§4一开始明确同一 SQ 仅指 MNP 已固定的列表与半径约定；它不能与 NE/RC 列表自由相交、平移或重标度而保留某一缺陷趋零分支。UP 的条件与 PG 的条件没有被拼成未经支付的新共同尺度列。

最终报告保留非零 compact profile 或指定完整 Gaussian profile；plane precision 用真实算子范数
\(\lambda_{\zeta,R}=\|\sqrt{\zeta_R}G_P\sqrt{\zeta_R}\|\)。
分母 \(V_R\) 始终是原 bulk-source 方差。将 MNP 已付比较代入可直接重算

\[
 \kappa_{R,\zeta}
 =\frac{R^2\lambda_{\zeta,R}W_{\zeta,R}}{V_R}
 \le C_\zeta,
\]

这里 \(R^2(\lambda_R/R)R^2/(R^3\lambda_R)\) 的尺度因子恰好抵消。该常数对指定 SQ 的整个尾部统一，足以支持后来的先尺度、后时间极限。

系数包络
\(\sum_j\ell_j|b_{j,i}|\le LR\zeta_R(i)\)
强制每个实际使用的目标系数在零 rate 处为零，并给固定 \(R\) 的绝对可和性。估计器的信号恰为 \(P_R\)，独立噪声方差为 \(\kappa_{R,\zeta}/T\)。报告没有在平面外除以零，也没有假定 nonlinear \(F_R\) 本身有线性估计器。

翻转任一点时，\(LP_R\) 的增加控制 \(|\Delta_iF_R|\)，所以 \(LP_R+F_R\) 和 \(LP_R-F_R\) 均递增。真实 Gaussian 后验保留非负 pair couplings；FKG 给这两者协方差非负，等价于报告所写的条件方差包络。增加硬记录只需在平均 MMSE 上单调。整个 hard native 集仍是原 bulk \(S\)，可以含未观察的平面外点；受限的是要预测的目标，而非把 \(S\) 换成 \(S\cap P\)。

目标系数所在的每个正速率坐标最终可恢复，绝对可和性让有限组 probe 及其 Lipschitz 函数成为 \(\mathcal G_\infty\) 可测。两条 posterior 因而具有同一终值 \(F_R\)。分别在各自 filtration 中用 Itô 等距，先得到两条 covariance-square 尾等式，再用 \((a-c)^2\le2a^2+2c^2\)，得到 \(4L^2K_\zeta/T\)。分别用 Doob，再与共同终值比较，得到 \(36L^2K_\zeta/T\)。报告没有把小 filtration 的 posterior 当成大 filtration 中的鞅，也没有声称恢复全部平面外 hard spins。

PG 固定尺度的完整 Gaussian 观察/硬记录 passage 由主稿§6与独审§6明确支付：可和 \(q,\sqrt q\) 给有界时间窗上的连续 \(\ell^1\) 观测场，固定坐标 conditional expectations 和 covariances 的收敛加上目标有界、\(\sum q_i<\infty\) 支付有限时间等距；有理时间网和连续版本支付 supremum。报告的概要未额外要求随 \(R\) 统一的 finite-volume 门槛或无穷时间投影一致收敛。

## 5. PG 全时间结论和谱测度

报告完整保留 PG15 的两条常数：

\[
\begin{split}
 E\sup_{t\ge0}|Z_F(t)|^2
 &\le L^2[(15+24\rho T+3\rho^2T^2)k_R(T)+36K_\zeta/T],\\
 \int_0^\infty\mathcal B_F(t)\,dt
 &\le L^2[(1+2\rho T)k_R(T)+4K_\zeta/T].
\end{split}
\]

这里 MNP 所给 \(k_R(T)\to0\) 只在其规定同 SQ、指定 \(\delta_R\to0\) 分支上，对每个固定有限 \(T\) 成立。先固定 \(T\) 再令 \(R\to\infty\)，留下 \(O(1/T)\) 尾，然后 \(T\to\infty\)，足以推出报告的两项全轴收敛。无需也没有得到增长 \(T_R\) 的定量缺陷率。report 的 \(E\sup_t\) 没有换成 \(\sup_tE\)，结论也没有扩为完整 posterior-law 收敛或对任意不可数目标类的随机上确界。

谱部分同样正确。令 \(u_i=R\zeta_R(i)/\sqrt{q_i}\)、\(v=K_R^{1/2}u\)，只在正速率坐标定义，则

\[
 \nu_R^{\rm pl}(ds)=V_R^{-1}s\,\mu_u(ds),\qquad
 \int_{(0,1]}s^{-1}\nu_R^{\rm pl}(ds)
 \le\|u\|^2/V_R=\kappa_{R,\zeta}.
\]

它的总质量为 \(\operatorname{Var}P_R\)，不是未声明归一化的概率。谱公式不需要在全空间定义有界 \(K_R^{-1}\)。无零原子加统一逆矩给 \(\nu_R^{\rm pl}([0,\epsilon])\le K_\zeta\epsilon\)，从而排除移动尺度弱极限在零点积累质量；单独每个 \(R\) 无零原子不足，报告指出了这一点。

bulk/auxiliary 目标在未观察坐标有非零系数，不能构造同意义的 \(u=b/\sqrt q\)，故报告没有消除 MNP 对这些目标可能存在的零原子。实际 original-to-deleted 输出比较也不能替代 original-to-own-matched-Gaussian 比较。报告保留 PH 的不同 law 障碍，没有用本条谱界声称付清它。

## 6. 十三个 unit、来源阅读与远端连续性

本次直接读取 scratch 中的 batch20-baseline.json、batch20-mid-refresh.json 的相关结构记录。前者固定 main f947a5041cab0eba0b5badb1c9fd8c1643704978；后者固定 main 58f69d8277dea1d611613445dac54b24bf2ee52d。两者 owned tree 均为 1afb2e96e5736b59c5f5492304184b7ad68178e0，完整 owned listing 为 443 blobs 加6目录，未截断。research 子树从8个 unit 变成13个。报告正确把这些记录当可见远端与自身树的连续性证据，未据此宣称旧会话后台已停止或未发布推理已经恢复。第十九批已发布状态保留 root 本轮不可变提交与回执复核的来源边界；本报告审查没有另行重取全部远端发布对象。

我在固定晚到提交中直接完整读取3.3.6–3.3.10各3文件，共15份，并核对未截断 tree。每个新 unit 只有 ENTRY、input/README、input/problem；五份 problem 字节相同，命题主体与本 unit 原题一致。方向分别是 Defect 接续、独立跨领域探索、纯幂与全序列、Lee–Yang/磁场非高斯机制、应力/Ward/完整 Möbius。没有新 proof/review/output；报告将它们计为初始化而非成果，符合证据。

该只读 intake 固定在 scratch batch20-new-units-intake.json：19,105 bytes，SHA256 fb8671f888997ed5305f545fa507432619027172d937d5aa3850f462efa7e43d，blob 1c0f9606b8a9bae8fc0595adfd81552dea89c324。其中保留逐文件身份和读界。README 所述从 Defect/Atlas 复制的祖先来源是原文声明；没有将未重新打开的祖先正文记为本次亲读。

我还读取 peer_survey_b 的 batch20-peer-intake.json 和 batch20-late-peer-intake.json。前者明确 B 完整读了 NPC、MP、TQ、VW 与 NPC review；后者明确 B 完整读了3.3.4 ER主稿和 author-check。报告的团队读取表述与这些记录一致。本审查不将这两份 intake 的读取替换成自己重新完整读过全部五篇来源，亦不把 ER 同作者 check 当非作者独审。PG 主稿和独审均明确这些晚到成果不是 PG15 的新增证明前提。

原 native 正几何探索的未果边界也准确：未取得新幅度输入，不把有限文献搜索失败写成不可能性；高温随机线结果没有被外推为临界路径维数结论。此前所有 unit 地位平等；这份报告及本审查均只依实际假设、证明与来源区分成果。

## 7. 待完成的资料绑定与发布边界

本审查完成时，报告引用的 input/batch20-source.json 和 input/batch20-source-binding-audit.json 尚待后续生成并核验。本复核批准的是已冻结报告的数学与范围内容；**不声称这两个待建文件已完成、不预先给 source binding audit 的 PASS，也不认证尚未执行的远端发布。** 后续 source 应单向绑定当前报告、本 review 和相关冻结对象；完整性审计应核对最终实际字节、链接、旧文件保留与提交范围。

报告写“预期八个新增、五个导航变化”，且紧接说明实际发布以之后不可变 commit 和远端回读为准，语气与当前阶段相符。两新主稿、两独审、本报告与本复核、source 与 binding audit 合计八个计划新增对象；这只是范围计划，实际路径、旧 blob 保留和目录树仍交给后续审计。数学主稿上的历史“待独审”作者首段不覆盖已经存在的独审冻结结果；报告正确以各独审入口说明当前状态。

本批本 unit 的新增数学程序运行、旧 checker 重跑和模拟为零，与各稿执行记录一致。他人 ER 稿所报告的程序和重跑属于其来源作者的工作，不被本批冒领，也不使本 unit 的“零运行”声明失实。哈希、UTF-8 字节、JSON、链接和 Git 树核验属于资料完整性工作。

## 8. 最终判定

报告准确保留两条进展的不同意义：UP 给真实相关记录的熵/完整恢复剖面以及正概率事件上的临界晚时障碍；PG 在其同 SQ 小缺陷条件下，为真正受平面观测支撑的标量目标补足全时间比较。前者不产生正宏观 source 增益，后者不自行排除小缺陷分支。固定正 Binder 幅度、complete-to-native 正容量传递、任意坏尺度选择、固定纯幂与全部实 mesh 唯一极限、完整矩/OS/共形联合闭合仍未支付。

两处范围与排版澄清已由 root 解决并重冻；最终报告无必改项。此次仅新增本报告复核，不修改主稿、旧稿、导航、peer或远端；未运行数学程序。该 PASS 绑定§1的最终报告身份，后续文件完整性审计和发布回读各自另行作结论。
