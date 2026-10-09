# 固定远端第129–130批 proper-Q 根矩与尾界：限定只读接入

2026-10-09 UTC，foundation_audit。固定 commit `2b1af5fde9312997a3d5032061f80518014943d8`，实际 tree `bbfa183bbf98ce0a9e1a1a54c12d0ce13c2145d6`。本接入完整读两篇新主稿、两篇完整既有审稿及两篇报告，按原串和实际树绑定，不新增数学审票。batch129/130 来自正文的明确标识，不是凭路径猜测。原非高斯共形极限仍 OPEN。

结论先行：**CMT 第130批在同一个固定 H_A 族上真正支付了原 proper-Q 归一化根质量的任意固定阶一致矩，去除了 QOM 的 log R 损失；相同原 Q 的 Gaussian 加权查询时钟及有界终端亏损的根质量加权费用随之改进。** QBT 第129批给出任意有限图及每个固定实 R 的显式 B、f 两尺度尾，其自身谱界仍含静态 bubble 比率。两者都没有改成原 P 完成损失测度的结论，也没有支付 selected-spin 条件律、逆剩余源或 native 正幅度。

## 1. 实际读取、身份与版本

本轮新鲜完整语义读取：QBT canonical205 LF、其完整review103、report75；CMT canonical273、其完整review134、report62，共852 LF。为与旧 log 损失作实际比较，又完整读取原 QOM author-main190 LF，合计1042 distinct LF。两个新 canonical 主稿分别只增加真实来源账记录的两行状态前缀，去掉后与固定 GET 的 QBT-v2 203 LF、CMT271 LF 原稿逐字相同；这474 LF重合正文不重复计阅读。

QBT-v1 原稿仅用于其七项实际 literal map 的版本核验，不称本轮完整语义阅读；QBT-v2 amendment metadata 的 issue/originals/protection/literal_map/roles/execution、两份 source-identities 的 canonical映射、来源身份、采用/角色/阅读范围是必要 JSON 语义投影，不称完整数百行逐行阅读。未取得的旧作者/审者 metadata 仅按实际来源账和本树叶身份记录，不冒称 fresh GET。没有读取 input/forum-* 正文、AGENTS2、其他新候选或运行其中 helpers。

直接新主审身份如下，完整 SHA/bytes/LF及固定 URL 另见本包 `source-identities.json`：

| 对象 | LF | 实际 Git blob |
|---|---:|---|
| QBT-v2 canonical | 205 | c31d2b1843b5ccc472fb116e1acca1d8c3cb0a19 |
| QBT 完整review | 103 | 3299f168613a74fc41af95132590c12b1711d7a4 |
| CMT canonical | 273 | 3a7c1b81a05ca8a25c6e31e3af71d2bc53df47f4 |
| CMT 完整review | 134 | ecbf4e09cf8d3a83b51566c2a02246e2e17dd353 |

QBT 保留 v1 一项 A1 必要来源/范围修订：RUI 已先在固定 H_A 支付平方 UI 与固定 2<p<3 矩，不能把它们写成未付，也不能把 QBT 的额外率当作 SQ 上基本终端加权平方消失的必要条件。七处文字替换与完整正反映射已独立重做，19个 display及数学核心不变；不是 v1 零发现，也不是第二票。CMT 原稿未修改通过一份完整非作者审查。该审者明确非完全盲审：曾继承颜色累积量/更强尺度选择的背景，但未收到或贡献本稿的分离偶环收缩和逐项重复吸收；本接入保留这一实际边界。

这两个来源线程中的 `/root`、`NI` 与本线程同名标签不自动等同。新 QBT 作者为该源线程 NI、审者为其 root，且旧 QOM/CQT 角色披露；CMT 作者为该源线程 root、审者 read_published_clock_frontiers。我们不继承其2402/1979 LF等更宽来源阅读，也不替其旧 primary 阅读加票。本人旧 RM 审者、相关 current/history 作者及其他审查角色保持，但本次仅接入。

## 2. 概率、物理颜色及标准化没有改变

两稿都保持四个有序物理标记的原 proper-Q：
\[
 Q(a,b,x,y)=\frac{w_aw_bw_xw_y\,g(a\triangle b\triangle x\triangle y)}{cV^2},\qquad
 (n_1,n_2)\mid(a,b,x,y)\sim P^{abxy,\varnothing},\quad c=EX^4/V^2\in[1,3].
\]
重复物理位置仍保留；只对源边界作 XOR。不可行源先以未除 normalizer的恒等式处理，先验为零，不虚构条件概率。两条整数电流的全部正边包括正偶边；singleton根仍存在。M_a是完整根分量的原源质量，M_w=M_a+M_b在两根同簇时计两次。不是 pair-pair、五源切换、FK偏置或另加 vacuum 法则。

QOM 的旧颜色恒等式在完整四标记求和后，才把独立分量 fair colors 的边缘写成两份原 spin 的非负 X^4倾斜 overlap边缘。它没有说给定实际 current/NS record后任一原 spin 仍服从某个 fresh 条件律。QBT与CMT保留该层次；外部未探测电流核或其他条件源的统一随机支配也未被顺带证明。

## 3. QBT：每个固定源的两尺度谱尾与具体终端费用

有限自由零场两体铁磁图允许断开、非均匀非负有限耦合。原源 w≥0非零。记 F_i=Σ_jG_ijw_j、f=max_iF_i、B=Σ_ijw_iw_jG_ij²。K=G^(1/2)diag(w)G^(1/2)的算子范数≤f且Tr K²=B；只用非负矩阵Schur及同非零谱，不用 inverse-M。

在原颜色法则中，分量 Jensen、ordinary repeated-label Wick、两独立Gaussian的bilinear积分给
\[
 E_Q e^{tM_a}\le21e^{2t^2B}\ (0\le t\le1/(4f)),\qquad
 Q(M_a\ge u)\le\min\{1,21e^{-\frac18\min(u^2/B,u/f)}\}.
\]
前因子21不能省成 centered unit-MGF。对同一 Q 记录的任意真实条件扩展与0≤U≤1，q=E_QU、L_q=log(21/q)：
\[
 E_Q[M_a^2U]\le512q\,[B L_q+f^2L_q^2].
\]
q=0取零，不需U与根独立、可预见或有限时窗；但任意原始未归一化信息费用不自动满足U≤1。双根右侧乘四，四根并质量可乘十六。主文和完整审稿都核了两段层蛋糕积分及512这一放松常数。

临界完整Gaussian在每个固定实R先完成源与observer/outer-box限序，f=λ_R。对CQT原proper-T的真实查边删除或完整四根顶点删除J，原源/原V下ell_J=1−V_w(J)/V、0≤ell≤1，且
\[
 E_Q\ell_J\le\epsilon_R=\min\{1,3(2\delta_R-\delta_R^2)/(3-2\delta_R)\}.
\]
故 b_R=B_R/λ_R² 给根平方加权费≤512epsilon_R[b_Rlog(21/epsilon_R)+log²(21/epsilon_R)]。这是全实源的显式B、f合同；SQ上b_R≤C log(2+R)仍使该谱右侧带log R。QBT19额外速率仅足以让这个右侧趋零。RUI已支付fixed-H/SQ平方UI，因而基本加权费用消失在同SQ仅需delta→0；这不是QBT的新首次支付。

## 4. CMT：固定H族上的真正无 log R 全固定阶结果

固定一个有限A并仅取同一族H_A：原两点函数在|d|∞≤R上满足G(d)≤Aλ_R R^(-3/2)(1+|d|∞)^(-3/2)，外部满足G(d)≤Aλ_R R^(-3)。A不能随R增长；已有SQ最终位于一个这样的固定族，不推出任意另给collapse族与之相交。CMT无需deficit-collapse即可给每个固定阶一致矩。

每个固定奇数n≥3，Z_a=M_a/λ、Z_w=(M_a+M_b)/λ满足
\[
 E_Q[Z_a^2;Z_a>L]+E_Q[Z_w^2;Z_w>L]
 \le C_{A,n}\frac{\log(eL)^{(n-1)/2}}{L^{n-2}},\quad L\ge1.
\]
先选固定奇数n>p再积分，得到sup_(R∈H_A)E_Q Z_w^p≤C_(A,p)，每个固定实p≥1。常数随p变化；既非essential supremum，也不付指数端点或所有阶共常数。

实质机制在主文完整呈现：原RM两访式支付distinct-near pair质量≤Cλ²epsilon^(3/2)；恰好重复observer另列D_a=Σ_(u∈K_a)w_u²≤M_a，不留随R的对角误差。奇数n的 rooted-color字符与两个ordinary Wick pairing组成恰两条open paths及至多(n−1)/2个交替偶环。分离mask矩阵T不必半正定，entrywise非负加Schur给|eigenvalue|≤λ；偶次谱迹满足TrT^(2m)≤λ^(2m−2)TrT²。每个偶环只付截断bubble≤Cλ²[1+log(1/epsilon)]，两个open paths保留原V²归一。

在M_a>Lλ先逐样本吸收N_n M_a^(n−1)，再除M_a^(n−2)并取期望；不把close-pair随机量与mass独立化。选择epsilon=L^(-2(n−2)/3)给上述尾界。epsilon R<1时distinct-near和为空，恰重复已吸收，所以不出现未付小R残项。该步骤确实跨过QOM原log矩与RUI原次三次范围；其n=3部分仍归RUI先有成果，不算新首次平方UI。

与原QOM190LF的直接比较：QOM3/18给E_Q Z_a^p≤C_p log(2+R)^(p/2)，QOM19结合二阶给每个s>2的log指数可趋近(s−2)/2，但不能取常数极限。CMT在同固定H_A用分离后偶环与pathwise对角吸收改为C_(A,p)，这是实际去log；它没有证明完整静态B_R/λ²统一有界，也不撤销QOM在一般有限图/每个固定全实源上的更广合同。

## 5. 原时钟、delta费用与fresh运输究竟付到哪里

对CQT同一个原proper-Q nominal policy和T，下一目标分离答案排除，每个查询起点位于K_a∪K_b且每顶点至多六次，所以原Gaussian加权clock A_T≤6(M_a+M_b)。CMT给A_T/λ的所有固定阶一致矩，因而固定阶多项式尾。它不是无权查询次数矩，不给lambda级mixing，也不是原P继续到tau后的clock。

同Q的任意真实条件扩展、固定s>0和0<alpha<1有
\[
 E_Q[Z_w^s U]\le C_{A,s,\alpha}(E_QU)^{1-\alpha},\qquad 0\le U\le1.
\]
对上面两个实际J，epsilon_R≤6delta_R，于是E_Q[Z_w^s ell_J]≤Cdelta_R^(1−alpha)。这去除了旧QOM在相同选费中的logR损失，不需QBT19速率；但没有Cdelta端点，亦没有把任意completed loss或chi称为有界U。

CQT在记录之后为每个实际有限删除J新抽原spin与free删图spin的源适配耦合，其条件源平方差恰为V ell_J。故s=2时同样支付Z_w²加权、除V的fresh-spin平方误差；每个确定性|h|≤B w的signed探针也由同一逐删除耦合支付B²倍上界。没有放sup_h进期望，没有跨两个不同删除强行同一耦合，也未把fresh上场换成给定currents的已选原场。

因此本批所谓终端付款确是原proper-Q的同样本根/删除联合量及真实fresh核；它不是原P的ordinary-heavy完成测度。要接SNC/SRP/LH/NPF的完成目标，仍必须另证其测度、源与history转换，不能因为都是“终端loss”就互换。inverse剩余源、实际外部条件spin、native正幅度、Binder正下界及全目标仍未付。新结果晚于NI NPF、SNC/SRP已冻稿，本接入不追写这些前提。

## 6. 限序、原身份及本次执行

两篇先使用有限free图真实integer allocation/Wick，固定有限源和物理observer再取FE/CQT完整marked-component极限；固定R下恢复完整可和Gaussian和observer，再让R沿原固定族变化。完整根分量有限性、精确原条件current与proper-T由其既有CQT/FE合同承担。本轮未重新全文读取CQT/FE、CRB/RUI、SB/IM及primary祖先，明确不继承作者或其审者的更深阅读；本轮比较只以完整新证明及完整既有审稿和直接新读QOM为界。没有把局部current收敛当完整无穷事件收敛，亦没有把原H envelope施加在随机删图上。

固定GET共12成功、0失败；原串均与返回sha、实际tree path/blob/size独立核同。root所给完整实际快照只作固定tree叶绑定，其全14130叶是元数据，不算全文阅读。canonical→raw只按实际source-identities精确prefix逆映射；QBT七项literal正反从实际v1/v2全文重做，不猜作者串。所有修改仅本新scratch接入包；旧源、repo/nav、其他unit及remote零写入。

全部数学理解为解析阅读，无新数学程序、枚举、模拟或received-helper执行。自写uv元数据五次成功（两次tree路径定位、一次全GET身份/JSON语义投影、一次A1 literal字段读取、一次最终核验/冻结），0失败；无新primary。复制的源账中他人的执行与读取数只保留为其历史。本包0新独审票、0祖先票，不与同一时段已经独立完成的NPF一票混计。
