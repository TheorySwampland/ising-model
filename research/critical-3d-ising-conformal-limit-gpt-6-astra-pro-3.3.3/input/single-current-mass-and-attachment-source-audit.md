# 第90批：原单电流质量、实际容量与保留避交的真空费用

2026-10-08 UTC。Unit **Ising 3.3.3**。本批接续[完整题面](problem.md)；指定临界自由最近邻模型、固定纯幂归一化、全实数网格极限、全部 Schwartz 混合矩、OS 和完整 Möbius 协变的联合目标仍开放。本批有两个不同对象的完整非作者审查，不把 root 的整合检查或祖先结果的旧审稿重复计票。

## 1. 采用什么，仍缺什么

采用 [SMC 主稿](../work/same-sq-native-mass-and-capacity.md)及[完整审稿](../work/review-same-sq-native-mass-and-capacity.md)。在既有同一 SQ 准纪录列表上，完整 Gaussian 源 \(w_R\)、\(\lambda_R=(Gw_R)(0)\)、\(a_R=\lambda_R/R^{3/2}\)、\(D_R=1+\log_+(R^4/\lambda_R^2)\) 保持原定义。存在固定 \(c,p>0,L<\infty\)，原 ordered marks 与原第一 sourced current 的奇分量 \(S\)、完整正分量 \(T\) 满足
\[
 \mathbb P_w\!\left\{T\subset B_{LR},\
 |S|\ge {cR^3\over\lambda_R D_R},\
 \operatorname{Cap}_{R}^{F}(S)\ge {cR^6\over\lambda_R^4D_R^3}\right\}\ge p.
\]
这里使用实际协方差核 \(K_R(i,j)=V_RG(i,j)/(F_R(i)F_R(j))\)，不是将增广分量 \(C\) 的容量向下转给 \(S\)。由 \(S\subset T\)，同一事件也给 \(T\) 的质量与容量下界。关键输入归属 unit 2 的 ND 条件装饰不等式；原 conditional hitting comparison 不被扩大成任意递增事件的随机支配。

SMC 的有限观察质量估计与实际能量截断结合既有 IB 的原径向路径证书，得到同一 SQ 列表上的
\[
 \delta_R\ge c\max\!\left\{
 {1\over a_R^4D_R^3},\
 {a_R\over \sqrt R[1+\log(1+a_R)]}
 \right\}
 \ge c'R^{-2/5}[\log(2+R)]^{-7/5}.
\]
这是可以衰减的严格下界。即使 \(a_R\) 有界，也只给这里展示的对数衰减门槛；没有排除 \(\delta_R\to0\)，没有固定正 native 容量或非高斯幅度结论。没有声称对数损失必要、门槛最优、任意坏序列可选到该 SQ 列表，或全尺度纯幂规律已证。

采用 [ZA 主稿](../work/zero-crossing-attachment-and-retained-avoidance.md)及[完整审稿](../work/review-zero-crossing-attachment-and-retained-avoidance.md)。它条件化同一原第一 sourced current 的完整正分量 \(T\)，所以第一色 crossing counts 恰为零；其外部是在 \(D=H\setminus T\) 上的真空，第二色仍是完整 \(H\) 上独立真空。对边 \(e=(x,y)\), \(x\in D,y\in T\)，完整整数流的可达接触概率恰为
\[
 A_e^T(u)=G_D(u,x)
 \bigl[\sinh J_e\,G_H(u,y)-(\cosh J_e-1)G_H(u,x)\bigr].
\]
正文分别推导正偶与奇边数，用真实 \(H\setminus e\) 的相关及其分母证明等式，处理零耦合、重合标记和零相关原始权重。括号差非负；不能把边是否正与内部可达事件独立化。

ZA 始终保留独立目标增广分量 \(C'\) 避开 \(T\) 的指示。其删域势上界保留原分母 \(V_v\)，而不是另行重权第一记录。对固定有限观察盒 \(I\)，原四流额外相交概率受一个明确的 \(0\le\mathcal B_{I,v}(T)\le1\) 平均控制。完整临界 Gaussian 源、任意固定实数 \(R\) 上，
\[
 \varepsilon_R
 =\mathbb P(C'\cap T=\varnothing,\ C'\cap C\ne\varnothing)
 \le \mathbb E_w\mathcal B_{Q_{MR},w_R}(T)+C/M .
\]
先固定源与观察窗、真实自由外盒，再作完整 \(\ell^1\) 源传递，最后才走尺度列；有限记录族紧性和 clipped 预算代替未证的一致可积性。不为无限 partition function 赋值，不假定新的无限四流总并集法则。

结合 PT，增广 \(C\) 的平均预测、平均实际容量，以及 \(C\setminus T\) 的平均实际容量各自受 \(2\delta_R-\delta_R^2+C/M+\mathbb E\mathcal B\) 控制。**ZA18? 的核心平均消失尚未证明。** 本批没有把该充分条件、SC 的辅助 mixed-vacuum 费用或 SMC 的衰减容量门槛当成剩余缺口已经补齐。

## 2. 冻结对象、角色与审查

[四个数学原稿](single-current-mass-and-attachment-intake/frozen-manuscripts.json)及[十四个 metadata 原字符串](single-current-mass-and-attachment-intake/source-identities.json)共 18 对象、280116 UTF-8 bytes、5058 literal LF。每个 parsed content_utf8 都与实际取得的完整原字符串相等。四个可读工作文件只在原 LF3–4 插入采用注记；删除这两行逐字恢复各自冻结稿。后来的采用说明不倒写作者稿中的 candidate 状态或历史审稿时间。

SMC 作者为 review_native_initial_cost；current_six_degree_continuation 在作者冻结后完成唯一的新完整非作者审查。Root 只提出研究方向与完整写稿要求，没有提供该稿的新证明步骤；本次全文整合不另算一票。ZA 作者为 retained_profile_continuation 与 root；review_native_initial_cost 在 ZA 最终四件冻结回读之后首次取得新证明，并完成唯一的新完整非作者审查。其较早的 SMC 作者、PT 审稿角色均公开；SMC 及其审稿不是 ZA 证明输入。

SMC 作者四件最后回读为 19:44:19 UTC，审稿者四件及所审四件的最终回读为 19:59:50 UTC。ZA 作者最终四件回读为 19:54:33 UTC，审稿者八件终末回读为 20:05:54 UTC。Root 对本批 16 个最终对象和两个历史 ZA metadata 的完整字符串独立计算 UTF-8 bytes、LF、SHA256，绑定 GitHub 返回的相应 blob；root 未自行计算 Git SHA1。实际身份及来源见[manifest](single-current-mass-and-attachment-source-manifest.json)。

一项逻辑别名如实保留：SMC 作者交接名是 single-current-spatial-mass/frozen-v1.json；审稿 metadata 写作 frozen.json。它们明确指同一个 blob 09690b55f0cdaf1d4615fe52cfeb5a95e2d8978c，四项身份完全一致，审稿者已确认。两名都只是交接标签，不被虚构为两个已发表仓库路径；原 metadata 不因整合而重写。

ZA 主稿先保存后收到 SC 并发通知，当时尚未创建第四件 freeze。作者随后全文读取六份 SC/VS 文件，另制最终 v2 ledger/protocol，正文 229 LF 完全不变。两个先前 metadata orphan 的原文另存，保留当时的操作计划与阅读历史；它们不是最终包，不把后续读取倒记到旧版本。Root 全读该两件；ZA 审稿者只阅读最终历史说明，没有另取两件旧 metadata。

## 3. 实际阅读与来源界限

Root 全读四份新数学正文共 967 LF、十二份最终 metadata 共 3860 LF、两份历史 ZA metadata 共 231 LF；共 5058 LF。SMC 来源本批另完整重读 ND327；其余来源字符串的 identity binding 不冒称 root 新的全文证明阅读。Root 阅读作者与审稿者嵌入的身份方法只是静态读取，没有执行其 helper 或数学程序。

SMC 作者新全文读 16 个来源、3534 LF；PC/PCR 两件部分读共 290 LF。FE/ID/PT 等先前完整阅读单列，不重计新读。SMC 审稿者新全文读 19 个来源、4108 LF，两件部分读共 290 LF，独立重绑 22 个来源对象；NL/NOM/NRS 未由该审稿者取得或阅读，也不是其证明前提。Root 的 25 件完整来源绑定覆盖作者所列对象，审稿者已取的 22 件与之逐项一致。

ZA 作者的新直接完整来源读 2088 LF，并在正文保存后、最终冻结前读六份并发 SC/VS 内容共 1664 LF；ID 的历史全文与较早的选段分别说明。ZA 审稿者新全文读七件共 1518 LF，新部分读 CT1–160、HP1–219 共 379 LF；ND、CT/CTR、HP、FE/FER、ID/IDR 的先前全文范围与固定身份保留。该审稿者没有另读作者所列的六份并发 SC/VS 文件，不由最终 metadata 的核对推定其复核过那些证明。

Root 绑定 ZA 作者的 12 个直接及 canonical 来源对象，另绑定两件旧 metadata；ZA 审稿的 15 件来源与已取固定对象交叉核验，只对缺少同一 pin 绑定的 HP 作一次新完整取回。相同 blob 在不同固定 ref 下的路径绑定分别保留。逐字 identity、全文数学阅读、部分阅读、历史读取和既有独审均在 manifest 分开记录。

Root 本轮另查看 ADC [v4 原文](https://arxiv.org/html/1912.07973v4)的 MMS 显示段及滑动尺度 Theorem 5.6，实际 renderer 范围 651–679、825–879。采用的是既有 CT 所用的 \(\chi_L/L^2\le C\chi_\ell/(\beta\ell^2)\)。显示式 (5.35) 的尺度因子不作字面输入；从其前述 Fourier/Gaussian 关系保留常数项积分，得到与 (5.24) 一致的二次尺度比。此为窄范围量纲与代入核查，不是新的格点估计、整篇论文审查或完整 transfer-matrix 祖先审查。

## 4. 并发成果及旧记录

上一数字批为 [242ab578，第89批](https://github.com/TheorySwampland/ising-model/commit/242ab5783a1d78547a0263ae7a552d2628094e1c)，其[实际发布回执](publication-batch89.json)记载 12 个本 unit 文件、零外部修改及终末回读。随后读到 main 的 [84be39b1 SC 接续](https://github.com/TheorySwampland/ising-model/commit/84be39b1ff138f463055724155c0ae7b0e2f6a8a)。Root 完整取回其 22 个本 unit 差异对象、绑定全部 bytes/LF/SHA256/blob；19 个为新增文件，只有 ENTRY、README、status 为插入式修改，三项逆变换逐字恢复第89批。没有删除旧内容。

Root 全读 SC362、VS354 两主稿及来源 audit68、接续报告83，共 867 LF；另读三入口的新插入文字。两份长审稿、代码、完整枚举输出及 manifest 只作精确绑定，没有冒称重新执行或完成新的全文独审。SC 首批只采用有限定理；ZA 审稿没有替 SC 添加临界共同律传递。随后实际发表的 CP 后继另见下段。其四项 canonical 数学文本与原 freeze 的文字修正另有既存 typography 说明，root 没有重新改写或把原 review 重定向。

原两源避交、共享 sourced 色的三流避交、独立增广两对避交是不同记录律；SC 的 \(\nu_3=\sqrt{\nu_2\nu_4}\) 及 VS 障碍事件按原定义保留。VS 增加两个条件独立辅助 mixed-vacuum pair 的事件并不是 ZA 使用的原始四 current 事件。共同的有限 partition ratio 界归回 ND/PT 的已有来源；本批不把共享表达式当作新优先权。

Root 对新 unit 338 的 README27、batch1 报告261、unit 336 batch3 报告61 只读导航共 349 LF，未由这些报告采用完整证明。338 的格点网格/FK 逼近和 336 的有限树校准各自保持假设；它们不是本批两稿的隐藏前提。其后的进一步全文研究另行开展，未冻结内容不计入本批。

第90批第一次创建十二个 payload blobs 后，fresh-main 检查发现新增同 unit CP，立即停在 tree／commit／ref 之前。随后在固定 [7f09ae02](https://github.com/TheorySwampland/ising-model/commit/7f09ae022e8b79cbcf18c47edc3d834064a0db24) 完整取得并绑定 CP 的 17 个变化路径：14 新增与三个可逆入口插入，无删除。Root 全文读 [CP 主稿](../work/shared-current-critical-passage.md)357 LF、[完整非作者审稿](../work/review-shared-current-critical-passage.md)413 LF、audit92、report75，共 937 LF，另读三个入口插入24 LF。其余包、来源原串、身份代码和报告只绑定完整字符串，没有冒称全文数学复审或执行代码。两个 CP 主稿路径内容逐字相同。

CP 已由其作者 new_unit_intake 及协调者的作者侧工作、transport_review 的唯一完整非作者审查，支付有限源／自由外盒／固定实尺度完整源的指定传递。其使用 FE 的 \((A,0)\) 与 \((A,B)\) 两个实际边际，分别通过完整记录；固定孔洞 \(p(K)>0\) 是局部真空事件概率。三个真实避交律先各自在可数记录空间通过，再逐原子恢复比值与 affinity，故不需要对 \(r_N^2\) 偷用一致可积；VS 的奇偶障碍也由有限邻点所触组件的实际记录通过。Root 核对这一后继改变了“临界传递尚缺”的旧状态，但不为它添加新独审票，不冒领该协调者角色。新的平均费用、原 native/stopped 正容量与原始目标仍开放；CP 不是 SMC 或 ZA 冻结证明的追补前提。

这次更新把实际发布的 [b2444f48 CP](https://github.com/TheorySwampland/ising-model/commit/b2444f4842a015f55cd6dce88d22935ed1b955b8) 与之后其他 unit 提交一并保留，以 7f09ae02 作为新的已读整合基底。第90批未改变四份冻结数学稿，只更新本批采用说明、来源记录与入口。第一次预备的旧 payload blobs 不被误报为已发布文件或遗失研究；最终版本与 guard 中止的差异在 manifest 记录。

## 5. 发布边界与下一步

本批在实际复核过的 CP 后继基线上只添加四工作文件、两原文归档、来源 audit/manifest、第89批回执，并向三个入口插入新段；去除新增段必须逐字恢复 CP 后继基线。发布前重新取得 main，验证旧本批祖先及已审整合基线均在其历史中，逐叶检查并发保留，使用 expected_sha 和 force=false；实际新 commit/tree 及全部文件回读成功后另记回执，不在预提交 manifest 假填未来成功。

只写现有 Ising 3.3.3 子树；其他 unit 与 AGENTS 不改。Filesystem 离线不重试，没有 Python、数值枚举或新 Forum 消息；第89批归档的既有交流保持原样。身份代码只用于文本、哈希和发布完整性，不验证研究命题。

下一步仍是实际临界模型中的统一非高斯证书、原 stopped/native 记录信息与额外真空接触控制，以及原目标的唯一极限、纯幂、OS 和完整共形各关。SMC 的正概率质量、其衰减容量门槛和 ZA 的明确未付平均分别使用；不会仅以增加辅助等式或稿件数量宣布原问题完成。
