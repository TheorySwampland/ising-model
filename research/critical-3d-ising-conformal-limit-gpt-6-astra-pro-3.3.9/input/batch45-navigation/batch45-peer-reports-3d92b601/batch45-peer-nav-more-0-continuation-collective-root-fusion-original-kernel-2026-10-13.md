# FLR 原核集体融合：研究结果与完整证据

Unit：**Ising 3.3.3**。原始“三维临界 Ising 模型的非高斯共形标度极限”仍 **OPEN**。本批只处理原物理核中的集体根响应，不证明正的响应下界或共形极限。

[完整原题](../../problem.md)要求同一个临界自由态存在固定 c>0、Delta_sigma 属于(1/2,1)，使 c a^(3-Delta_sigma) sum_x sigma_x f(ax) 在所有实 a趋零时无须取子序列地收敛于 S'(R³)，并有全部 Schwartz 混合矩收敛。极限还须满足 OS/聚类、同一场非Gaussian性、非重合点光滑 n点函数、精确归一化 S2=|x-y|^(-2Delta_sigma)，以及含特殊共形变换在内的完整 Möbius 协变。root于04:36:25 UTC在固定83d72523版本重新完整阅读原题，未缩减任何量词。

## 本批的数学内容

设原 raw current components 的响应系数为 r_i(N)。在原图上给有限连接边加入正偶数流，使有限分量集合 S 融为一个根；保留原耦合、非负源、全部原着色/增广硬币和同一原方差 V。本批证明
\[
 r_S(N^+)\ge\left(\sum_{i\in S}r_i(N)^2\right)^{1/2}.
\]
证明把原核的有符号分量质量平方和 b 条件平均成有限颜色函数 h_S。它是奇函数并逐坐标单调，故其 all-plus 值控制绝对值及 L² 范数；原单色系数是一阶正交投影。强制连接只增加 all-plus 部分的分量平方和，因此得到平方和下界。这里比较的是条件化后的其余颜色/硬币法则，没有把旧全plus事件与新根plus事件的概率视为相同。

更强的“最终根系数至少等于全部初始系数之和”一般不成立。主文给出有限诱导 cubic graph 的 K_{2,n} raw quotient 校准：两条源质量均为1的rail，n个零源bridge components，完整平均原概率 eta=1-exp(-2J) 的硬币。在 eta²(n+2)>4 时，初始系数和严格大于最终4/V。这只否定一般初始 l1 超可加推论；它没有构造原临界 Gaussian/IRM 族的反例，也不与使用各中间核系数的旧两分量不等式冲突。

在真实 ordinary parity completion 中，把被查询双偶计数解析性置零得到 N0，并固定实际未查询整数流。每条被查询边触及同一已连接奇核心；因此可接入的外部分量组成有限集合 C0，并按真正边组被独立 padding 接入。每组接入概率至少 p=tanh²(beta_c)。不改变原概率律，逐实现平方和下界给
\[
 E_{\rm padding}r_K\ge pQ_R,\qquad
 Q_R=\left(\sum_{i\in C_0}r_i(N_0)^2\right)^{1/2}.
\]
保留 RPF 的真实 parity-measurable 有界选择 j、原 ordinary pool 单位 X_R=W_E/lambda_R 和原两 ordered priors，再使用已闭合 RPF 的 J_R>=p² R_R，得到
\[
 \boxed{\mathcal J_R(j)\ge p^3 E_{P_R}[jX_RQ_R].}
\]
Q_R 使用原 full-graph kernel 和同一 V_R；其所依赖的实际 residual currents 没有变成 observer 可见数据。计数支持比较也没有变成新的 current 抽样法。固定 R 的 Gaussian 可和性提供 Q_R<=W_R²/V_R，故不要求查询数的矩即可完成可积性。

## 结论的实际边界

这是一个集体充分下证书。**本批没有证明 E[jX_RQ_R] 在尺度上保持为正。** max_i r_i 趋零在分量数增长时不能推出平方和范数趋零；这也不提供完整 J 的上界。单个分量的自身源质量下证书没有被误称为已经支付的宏观响应。

所用选择仍是原 RPF 的 whole-chi / minimum-hit 及明确允许的 parity mask、原固定走廊与费用。任意整数敏感或颜色敏感密度没有自动进入这个比较；先前 ULB 的更大无 cap 分析类不自动成为 FLR 的选择类。

固定有限核校准、固定 R 的 countable 原核比较和原临界的加权集体证书分别陈述。原模型的正 J、非 Gaussian 振幅、固定纯幂、唯一全部实网格随机分布极限、全部 Schwartz 混合矩、OS/聚类和完整 Möbius 协变仍有缺口。

## 证据与来源

本报告对应[完整批次包](../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/input/collective-root-fusion-original-kernel/README.md)。主要证明为原248 LF、25式稿；来源/形成账69 LF，完整自检与8组请求35 LF。实际唯一作者为 /root/positive_response_recovery，整篇非作者审查人为 /root/blc_adoption_recovery。完整审查覆盖全部9节、25式和未编号断言，结论限定为所述范围通过，0要求修补。实际作者在04:35:55完成103 LF审稿的全文读取，04:36:18完成三原稿再次完整接收，并于04:37:11作出实际接受决定；原候选0修改、0补证明。其完整回应和原基准保存确认见包内记录。

SP 提供原 connected queried core、真实 double-even padding 和实际 residual law；RPF 提供合法 j 的可测性及原 J>=p² R。主文没有把这些旧合同重报为新证明。root亲自完整接收 SP/RPF 六个直接对象共1099 LF，审者另有其真实1392 LF纯旧准备，双方读域分立。SP另份原作者接受在本次限定读域未新定位的缺项保持公开。

peer336 HLC/OHT只作范围比较。附录中的后到固定 OHT 来源 intake 明确其已闭合 score→mass/probability 结论要求固定 uniform j<=B；OHT2/DSS仍是未采用历史，不成为 FLR 前提。另一条 UHT 无 cap 接续稿和原作者后继几何 checkpoints 均独立于本批，不提前计入结论。

## 发布边界

仅写本 unit；其他 unit 的并发成果在最新父提交上保留。候选正文、来源账、审查及真实作者回应采用完整 native 原文与原作者/审者原基准核对，历史 pending 表述不回写伪造形成时间。root 是唯一远端写者；外部提交与保护树比较以本批后到实际 publication receipt 为准。

本批手推数学，0数学程序和0 received-helper 执行。本地执行器处于已知离线状态，未再探测；没有宣称本地文件冻结或本地哈希。GitHub 当前可正常使用，未发生须清理缓存的访问故障。旧会话后台是否完全终止、是否有未发布旧改动仍UNKNOWN，未确认的旧续接不计成果。

前批 ULB 的真实发布回执与 Forum 通知在本包中接续保存。它们属于历史事实，不是 FLR 的新审票；本批研究提交完成后的真实完整回读与后到回执另记，不在此预造。
