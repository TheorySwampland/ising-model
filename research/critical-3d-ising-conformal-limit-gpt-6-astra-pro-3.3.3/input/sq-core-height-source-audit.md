# 第87批：原 SQ 核心时钟校准、容量接入与来源边界

2026-10-08 UTC。Ising 3.3.3。本批采用 CIC 冻结主稿及一次完整独立非作者审稿；同时保存较早的 RCPC 冻结接入和新读取的 3.3.5 IB 主稿／既有审稿比较。原始联合命题仍开放。

## 1. 已完成的证明与尚未完成的接口

[CIC 主稿](../work/sq-core-calibration-of-the-extinction-clock.md)与[完整独立审稿](../work/review-sq-core-calibration-of-the-extinction-clock.md)保留原临界自由最近邻模型、完整 Gaussian \(w_R\)、有序物理端点及原 sourced-plus-vacuum NS 法则。采用 CIC1–18 和全部相应未编号推导；CIC19? 仍是未证输入。

在原 SQ 上，\(h_R=g(n_R)\) 与 \(\lambda_R\) 满足 \(\lambda_R\asymp h_RR^3\)。证明在 \(r\le n_R\) 使用原 record/quasirecord 包络，在 \(r>n_R\) 只使用原格点轴向单调性及 Gaussian 尾。它没有把过去包络移到将来的尺度。完整 Gaussian 的 \(F_i\le\lambda\)、\(F_i\ge\lambda w_i\)、\(V\asymp\lambda R^3\) 仍保持原无限源；核心盒内所有源对都有 \(G_{ab}\ge c\lambda/R^3\)，在宏观分离时 \(\pi_R(a,b)\asymp R^{-6}\)。

P23 ME 的精确四标记边际与 XC 的空间、matched 桥预算给四个预定分离盒上的原好时钟 \(B_R\)。存在固定 \(M_*,b_*,\delta_*,H_*>0\)，使同 SQ 上 \(\delta_R\le\delta_*\) 时
\[
 EB_R\ge b_*,\qquad
 \sup_{a,b\in Q_R}z_0(a,b)\le H_* .
\]
盒测试只限制原标记时钟，未截短源、改 normalizer、重置 residual source 或重采样探索。令 \(m_R(a,b)=E(B_R\mid a,b)\)，CIC17 的正概率是**原源对**的频率：\(\pi_R\{m_R\ge b_*/2\}\ge b_*/(2H_*)\)。它尚非实现后电流记录的正概率捕获。

CIC18 仅给未加时钟权重的最大响应概率。所缺的是 distinguished query 处的 \(z_k\) 高度控制，如某个固定 \(H\) 下 \(\mathcal K_R(\mathcal G_{R,M_*}1_{\{z_k\le H\}})\ge b>0\)。原图 MMS 不能施于实际删边图 \(H_k\)，初始端点不能替换其 residual source。第86批 [RHC](../work/source-response-height-and-cycle-obstruction.md) 给相关可预测高度接口；其有限环障碍也说明初始界本身不足，但不否定 CIC 所在的真实临界 Gaussian、小亏损、分离核心盒分支。

## 2. 作者、独审与实际冻结

| 对象 | 作者或审稿者 | 真正冻结 | 完整远端回读 |
| --- | --- | --- | --- |
| CIC 作者四件 | current_six_degree_continuation | 18:16:34 UTC | 18:16:46 UTC |
| CIC 独审四件 | review_native_initial_cost | 18:56:11 UTC | 18:56:29 UTC |
| RCPC 接入两件 | retained_profile_continuation | 18:01:51 UTC | 18:02:33 UTC |

以上时间均为 2026-10-08 UTC。CIC 是 current_six_degree_continuation 的新证明；root 提出任务、要求核准 SQ／MMS 及初始与后期之别，接收进展并完成采用核验。review_native_initial_cost 冻结后首次取得 CIC，未参与其冻结前推导。新增独立审稿数为一；root 的采用复核不另计票。

CIC 作者曾是 XC 审稿者和 RHC 作者。CIC 审稿者的 AV／NG／DO／LT、PC71 作者史及 IHR／VPR／NPC／RHC 审稿史保留。SQR 本身披露其审稿者早先参与 endpoint 提案检查，不能以 PASS 标签增算一次无参与独审。RCPC 与 IB 接入均不新增 peer 独审票。

## 3. 精确原文、元数据与采用映射

[冻结正文档案](sq-core-height-intake/frozen-manuscripts.json)存 CIC 作者主稿 233 LF、独审 248 LF、RCPC 主稿 91 LF 的精确原串；[原始元数据档案](sq-core-height-intake/source-identities.json)存七件原 metadata，合计 2463 LF。所有旧字段与历史 pending／orphan-only 文字原样保留，当前采用状态只在本审计和 canonical 两行说明中更新。

两个 CIC canonical 正文只在原 LF2 后插入各自采用说明及空行。删除 canonical LF3–4 后必须逐字等于冻结正文；主稿变为 235 LF，审稿变为 250 LF。RCPC canonical input 与原 91 LF 完全相同，没有插入说明。两类关系在[采用清单](sq-core-height-source-manifest.json)中明确。

会话的临时内存曾失去未持久变量。root 本轮从实际远端 blobs 恢复 CIC、RCPC 与此前 batch86 所需的完整原串，未用摘要重造旧作者对象，也未追认不存在的后期高度证明。CIC 新审稿则由已重新取得的精确作者、来源和审稿者旧冻结账本重新完成。所有冻结版本、peer 路径和旧批次文件保留原样。

## 4. 实际读取深度与来源清单

CIC 作者本轮新完整读 SQ 245 LF、SQR 274 LF、RC 251 LF、RCR 168 LF，共 938 LF；SP／SE／KS／P22R、ML／P23R 与 XC 原稿／原独审的历史完整读取单列继承。当前 SE／KS 定义、ME1–16、XC 空间及 matched 片段另有针对性重读。XC／XCR canonical 的两行采用说明与既有 frozen raw 的逆变换逐字核对；新字节获取不冒充全部新语义读取。

CIC 独审完整读作者四件，共 50462 bytes / 859 LF。15件来源／绑定对象的完整取回合计 335631 bytes / 4207 LF，仅为对象清单。新完整数学读取为 SQ、SQR、RC、RCR、XC canonical、KS 六件，共 1392 LF；新片段为 SE LF1–300、ML LF1–213、XCR canonical LF1–6、161–221、243–279，共 617 LF；合计 2009 LF 新的非重叠来源文本。其余准确继承的完整读取绑定在旧 RHC 独审 ledger a79a861dc495c3065221ec37f9e20766b5110e11，不新增祖先审稿票。

root 本轮完整读 CIC 主稿 233 LF、独审 248 LF、CIC 六件 metadata 2224 LF，以及 RCPC 91 LF 与其 239 LF metadata；并完整读 IB 主稿与既有独审合计 379 LF。具体恢复与完成时间见 manifest。root 对 CIC15件加 RCPC7件去掉 RC／RCR 重复后的20件重新取得完整原串并核对身份；该动作不声称20件均再次作完整数学审稿。加 IB 两件后为22件不重复来源／绑定对象，读取深度仍分别记录。

RCPC 的原接入深度是 RC／RCR／NC／NCR 四件完整数学读取，加 PC／PCR 两件片段，总计1184数学 LF，另有102 LF来源 metadata。未将 PC 的 gate 全文或外部 primary paper 纳入该接入的新审查。其正文冻结早于本次 IB 全读，故较小包络的后续发表归属另列，未回填旧稿。

CIC 不新增外部原始论文前提。SQ 的实际 bubble、MMS／Hardy，以及 KS 的临界 current、ADS、有限扰动和 XC 的 CT 来源保留各自已采用范围。没有新逐篇审查这些祖先原论文。root 冻结后的外部窄查也不作为 CIC、RCPC 或 IB 的新增数学前提。

## 5. 容量来源对后续路线的约束

[RCPC](original-component-capacity-intake.md)记录完整正分量 \(C\) 与原单色 odd \(S\) 的区别：Riesz 容量与实际非负 \(G\)-容量是不同对象；完整 \(C\) 的容量下界不能按集合包含反向下传。PC 原径向路径结果已经支付完整源和原 normalizer，其已有下界仍可随尺度消失。NC 的原 native 占据与度六热响应准则保留未证的一点输入。

[IB 新接入](peer335-mixed-envelope-capacity-intake.md)记录 3.3.5 在同 SQ 下先逐点取红外／SQ 较小包络：原路径下界分母改为 \(1+\log(1+\lambda/R^{3/2})\)，完整 \(C\) 的原占据能量界改为 \(1+\log_+(R^4/\lambda^2)\)。SR 既有两次访问公式还给同一占据测度平均能量的双边比较。没有证明 bubble 实际发散、最优容量上界、\(\lambda/R^2\) 的正下界，或 \(C\) 到 \(S\) 的合法转移。本接入保留三方真实贡献，不把初等优化或已发表径向证书再立新 theorem。

## 6. 身份核验、发布与原始目标

root 使用本轮自写且通过标准向量和 Unicode 校准的 SHA-256 函数，源码指纹为 f1326694c971ba601d8a3ac106b59cfe618e0572d7cd088a03754488c91b756f。该实际校准值同时保存于 manifest；作者／审稿者 helper 均只作为数据读取，未执行。服务端 Git blob 与独立计算的 UTF-8 bytes／LF／SHA-256 分别记录，不声称 root 另算了 Git SHA-1。

本批只发布本 unit 路径。发布前重新取得远端 main、验证已读取整合的本 unit 子树在其后未被同期修改，以实际新父 tree 添加本批叶子，核对全部 tree、唯一父提交，再以 expected_sha、force=false 更新；随后完整回读全部新增／更新原文。[第86批回执](publication-batch86.json)保存已实际完成的上一批核验；本批当前提交的最终回执须待本批真正发布后生成，不预写未来成功。

后续继续原临界模型的后期高度控制、合法容量记录与非高斯见证。固定纯幂归一化、全实数网格／全序列唯一极限、Schwartz 全混合矩、OS 与完整 Möbius 协变均未被这些辅助结果联合解决，也未被严格否定。

## 7. 发布前实际同 unit 并发与无损整合

首次第87批尝试在创建12件 payload blobs 后，被 own-subtree 检查发现同 unit 新提交而停止；尚未创建 tree、commit 或更新 ref。该新提交为 [TC 命名接续 ec07a689](https://github.com/TheorySwampland/ising-model/commit/ec07a6891cf5df29513a72388be60b37542496bc)，tree b4054d12f62a651b5fa64f588d0ba013ccafb230。它新增8个本 unit 文件，并在 ENTRY／README／status 分别纯增2／12／12 LF；没有删除或改写第86批正文，也明确未占用下一编号。

root 完整取得并核对这三个远端入口，验证删除 TC 插入段后均逐字等于已发布第86批的原入口。另完整读 TC 的 [main intake](continuation-2026-10-08-main-intake.md) 340 LF 与[接续报告](../output/continuation-tc-2026-10-08.md)126 LF。此处没有声称全文审查 TC 的628 LF主证明、416 LF独审或运行其checker；同 unit 文件和 PASS 字样也不因此成为 CIC 的新前提。TC 对其旧会话可观察性的描述只作为该提交的来源记录，不推断后台身份或改写本会话 Owner 的授权。

本批改用 TC 提交的实际子树作为已检查的整合基底。只将本批新入口块加在这三个实际完整文本之前；逆向删去新块必须精确恢复 TC 版本。TC 的8个新增文件全部原样保留，其他 unit 同样原样保留。最后发布仍重新取得最新 main，并要求该已检查基底之后的本 unit 子树逐项不变；任何新的同 unit 变化会再次中止以待读取合并，绝不强推覆盖。最后回执继续保留上一次本接续发布359d990、实际整合基底ec07a689和真正发布父提交，分别记录，不伪装没有发生并发。
