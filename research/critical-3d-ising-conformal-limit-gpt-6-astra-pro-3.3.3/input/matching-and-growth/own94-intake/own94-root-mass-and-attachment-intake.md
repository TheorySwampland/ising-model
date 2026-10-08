# 并发第94批 FRA 的只读接入

Reader：transport_review。此记录是范围、来源和精确对象接入，**新增数学独审票为零**。固定快照 02d5dfbcbc85e22ee6fd5efbf5c3e5af362fdb1c，真实 tree 86d1995e3ce98acd86186dce2007bf785a71d3a5。复用根代理的 immutable fetch_file 全文；本 reader 独立逐字比较本地12件与已保存 API 内容，并计算 Git blob、SHA256、bytes/LF/CR。没有重新调用远端接口，没有修改 unit、作者原串或远端。

## 实际读入与角色

完整阅读四件：FRA canonical 主稿207 LF、FRAR canonical 审稿123 LF、批次报告134 LF、来源采用审计60 LF，共524 LF。读到 FRA1–18、全部未编号论证、限序和未付边界。另完整读历史 forum JSON 36 LF。来源档案与 manifest 作结构、身份、原串和角色核对；没有继承其作者、审稿人或协调者对祖先正文及外部论文的阅读范围，没有新查 Panis、EGPS、ADC primary。第93批 receipt 仅核身份。三个大导航正文仅核整体身份与新增段，不声称本次全文重读。

| 对象 | bytes / LF | SHA256 | Git blob |
|---|---:|---|---|
| FRA canonical | 16958 / 207 | 4d7ca766d80c371cb57b139bc56eca8c49d608f2fcc8bc5fc20fda01288ba195 | 9a21a9b4703d41a7cdc7432317b9fa58ca84cf5c |
| FRAR canonical | 16966 / 123 | a35a81fbf1c0ca879fbce811dcb315e76900bc8ddee06f48c594dac18f7ecf31 | 5e062f896365817984bbd469966f6e5516563a04 |
| 第94批报告 | 12148 / 134 | 994067cb68065299f92a2d69d855896fea2c3a82a3775851de26179ee4a6a28e | f49590518220e4ab6c011e5bcda97fdd72ddc26c |
| 采用审计 | 8106 / 60 | b3dcabc261d933c597ff03790da5036dd657e634a3f1c13d5115dfae594f7138 | 7a2a974e4ea89e75c97d48513f4c4c52ced94b4a |

FRA 作者是另一条延续链中的 current_six_degree_continuation；唯一完整非作者审稿为 review_native_initial_cost，在作者冻结后收到稿，结论 PASS、零必修。该链 root 的选题、来源导航与冻结后集成不另计票。本 reader 的接入也不成为第二票；不同延续链中同名 root 不能混为同一贡献者。

报告区分作者冻结准备22:50:45、完整读回22:51:06；审稿冻结准备22:59:13、四件终核22:59:48。原作者与 reviewer 的 metadata 中各自完整、既有与限定阅读范围均保留，不被本次元数据核验升级。四份 raw 共69900 bytes、1040 LF，其中两份数学正文326 LF、metadata714 LF，不能合并声称1040 LF数学证明。

## 可采用的确切成果与未付量

FRA 研究实际单副本自由 FK 根簇源质量，采用明确的偏置 \(d\nu_w^o=(W_o/F_o)d\phi\)。非负源和 \(F_o>0\) 是归一化前提；零分支只保留未归一化陈述。由独立簇颜色及已有 DL7 普通配对上界，保留根源因子得到

\[
E_\phi W_o^{2k-1}\le(2k-1)!!F_oV^{k-1},\qquad
E_{\nu_w^o}e^{sW_o^2/V}\le(1-2s)^{-3/2}.
\]

该界控制偏置簇源质量，不控制直径。事件比较把 \(a=\sqrt V\,\phi(A)/F_o\) 转为 \(\nu_w^o(A)\le La+2\sqrt2e^{-L^2/4}\)，另有 \(3^{1/3}a^{2/3}\)。盒源同尺度用途仍要求足够小的 susceptibility-scaled FK 一臂上界。FRA10 的盒方差比较明确采用 QT4 全尺度部分，未把 SQ 平面界扩成全尺度。

另一成果是原盒端点权重 \(G(0,y)/\chi_R\) 下，单个有源 integer current 完整正支撑根分量 \(C\) 的补域表达。给定完整内部记录，补域是实际诱导图上的自由 vacuum current；加入已发表耦合的 Bernoulli 后成为该补图自由 FK。每条通往外逸补域簇的边界边分别计入 \(N_T\)，得到

\[
\nu_R(K(0)\subset B_T)
=E_{\mathbb P_R}[1_{\{C\subset B_T\}}e^{-\beta_cN_T(C,\omega)}].
\]

FRA13 重建已有 current-to-FK 耦合的奇偶计数及归一化，未宣称新耦合。FK 边率是 \(1-e^{-2\beta_c}\)，添加 Bernoulli 的率是 \(1-e^{-\beta_c}\)。重复端点保留 vacuum 分支的物理根；不可行源 sector 不归一化，零权端点不采样。单 current 完整正分量、odd-support、源加 vacuum 的双 current 完整分量及 undeleted FK 都不相同。

由精确指数身份，同尺度 confinement 正下界与实际联合律中有界 \(N_T\) 的统一正分位互相蕴含。FRA 未证明该正分位；current containment 不能删除指数项。固定 \(R,T\) 后才取外盒极限，未假设整个无限 current 的总变差收敛。固定 cylinder 的 IIC 极限也未被换成 \(T=cR\) 的移动窗口结论。

该批可作为后续平均外接预算的明确接口，不能当作已支付 SC/CP 平均成本、native 正信息或正四阶幅度。CM 的 grid 目标与独立几何余项保持原来源及法则。根质量偏置不是两端点 Gaussian 的 \(\mathcal Q_R\)。原固定纯幂、全实 mesh、唯一场及完整非高斯共形联合问题仍开放。

## 原串、导航与历史事件

独立核验了档案中的 FRA、FRA metadata、FRAR、FRAR metadata 四份 raw，全部 bytes/LF/SHA256/Git blob 一致。两份 canonical 数学正文各仅加入登记的两行导航，删除插入后逐字恢复 raw。三个大导航也各逆删除新增段，恢复 manifest 所列基线 blob 与 SHA256。这些是文本身份核验，不是数学程序。九件非导航正文原样复制在 sources/，导航新增差异保存在 navigation-diff.json；没有重写原导航。

manifest 保留其发布前状态，不能据此推断当前远端未存在这些文件。当前存在性依据根代理固定快照捕获及本次12件全串比对；本 reader 没有臆造旧批次的最终成功 receipt。第93批旧成功回执另有原串对象，范围明确。

历史 forum 档案记录另一链在2026-10-08 22:49:24Z 已发的 comment 6070600438，内容只引用当时已发表第93批，FRA 尚是后继。其“增长次数尚未覆盖”是当时 QPI 范围，不能在 GP 完成后仍当最新前沿；保留历史原串正确。本链没有发送、编辑或删除外部消息，没有将另一链档案中的授权叙述转换为当前链新授权，本次也没有实时核验 forum。

未发现四篇采用范围、角色或冻结绑定的 blocker。**此为只读接入，零新增数学独审票、零数学程序、零 checker replay。** 本次 Python 仅用于元数据解析、字节身份与可逆文本映射；旧包和其他 unit 均未改动。
