# 第二十一批最终报告：完整非作者范围复核

2026-10-08 UTC。Ising 3.3.5。复核者：report_review_final；报告作者：root。

**结论：PASS。** 已完整读取当前冻结报告，核对它与完整 SPC 主稿、完整 SPC 数学独审和原题的一致性。报告没有必改项。初读发现的导航角色错误及原 S 容量状态歧义，已由 root 仅在本批新增段修正；我已重新读回并关闭这些意见。完整原题仍未解决。此结论是最终报告的非作者范围复核，不是第二张完整 SPC 数学审稿票，更不是对所有同行祖先的新独审。

## 1. 冻结对象、身份与实际读取

本次直接读取的四个完整文本如下；全部身份由当前本地 UTF-8 字节自行重算，与任务给定冻结值一致。读取发生截断的组合输出没有被记作完成；报告及两份 SPC 文件均随后分别完整显示并读完。

| 对象 | 完整读取 | SHA256 | Git blob |
|---|---|---|---|
| [最终报告](../output/batch-21.md) | 18,969 bytes；LF1–220 | b2a239d917adfa4d11871d9d8fe6e22056529ee5d87ab73147d51b6ad8bc11a8 | 28f01974ca3a9910b4002aeb4480174f3636d371 |
| [SPC 主稿](single-positive-component-capacity.md) | 23,400 bytes；LF1–329 | ff6048c3f9b8a675bbc1d02ac1132d7275890c8bcfe02e0288554c952b44bcc1 | 950e634ffc6b50741c7e857a4304aa2934ba6e39 |
| [SPC 完整数学独审](review-single-positive-component-capacity.md) | 18,696 bytes；LF1–206 | 38c86313e43d9c1e34cd24a15decff19316b56e4aa6d8d9f6633e09f6e9e246a | 2a82acb27ab4322071d092b1aa7a6a6d9e68afd0 |
| [原题](../input/problem.md) | 2,304 bytes；LF1–19 | 31ea07693014d989d8c1ad32ee69fce36a0a9407e9978ec1e393ff2d59848a4b | a7f72f81c2525372171d0ae3b6470d77a32bf8c6 |

我没有参与本批报告或 SPC 的推导、撰写或作者修订。任务交接已给出候选链、冻结身份、现有数学独审结论和晚到重合提示，因此这是非盲的非作者复核。我的核对依据是实际读到的当前文本；没有继承被中断线程 peer_survey_a 的未完成报告审阅。首次检查时，本 review 和 batch21-last333-review-intake.json 都不存在，故不存在被我接收并冒称重新完成的旧审稿文件。

SPC 的完整新数学审查由 concurrency_audit 独立完成，其具体作者关系和非盲边界已在所读 review 中披露。我采用该审查的准确角色与 SPC1–20 disposition，并检查报告是否忠实传达冻结证明。没有重新取回 PT、CT、RC、IB、occupancy 的完整祖先链；读取现有数学 review 不使其中的原始文献阅读变成我的新阅读。

## 2. 报告主定理与证明概述

报告开头及 §§2–4 与 SPC4、SPC6 保持同一对象和两层量词：

\[
\frac{c\lambda_R^2}{R^3\mathcal B_R^3}
\le E\operatorname{Cap}_R^F(T)
\le E\mathscr P_w(T)/V_R
\le 2\delta_R-\delta_R^2
\]

适用于全部充分大的实 R；其中没有 SQ、Binder 趋零、固定纯幂或正则变化前提。显式的

\[
\delta_R\ge cR^{-2/5}[\log(2+R)]^{-7/5}
\]

则只在原 RC/IB 已固定的同一个 SQ 列表上得到。报告没有把这两个尺度量词混为一谈，也没有重新选尺度以回避旧列表的限制。

完整 Gaussian 源、有序端点密度 w_aw_bG(a-b)/V、原 sourced integer current、重复时保留的物理根，以及独立新抽原自旋的预测实验均与 SPC 相符。S 是第一份电流的 odd 分量，T 是同一电流的完整正支撑分量，C 才包含附加独立全域 vacuum。报告使用 S⊆T⊆C 的方向正确；容量下界的对象是原 T，接到 Binder 所用的预测上界也明确是 PT 对同一原 T law 的结论。

报告 §3 准确保留了新连接的三个部分。第一，有限完整正分量记录包含零 crossing counts，故 exterior 为真实 vacuum(D)；singleton completion 的两个避免和结合既有有限 GKS partition 超模性，给出 rho≤h≤sum G²。第二，CT 的实际整分量空间包含概率与原 C 的一／两次访问质量，允许先固定 M，再强迫 T 支付平均 full Gaussian 质量 c/𝓑_R。第三，非负实际源核、T⊆C 和 complete-C two-visit 上界使真实 F_i、F_j 精确抵消；完整 Gaussian 卷积支付能量 CR³𝓑_R/λ_R²。实际随机试测度仍是完整 q1_T，Cauchy–Schwarz 给出 𝓑_R 的三次损失。

这些概述没有声称一般 current FKG、任意删域的原平移不变二点恒等式、C 到 T/S 的逐点反向访问比较，或随机逆协方差矩阵的未经证明极限。有限图证明、固定源／固定 R 的完整记录 passage、可和原端点恢复、原无限态空间预算、最后尺度变化的顺序，与 SPC 及其数学独审一致。

报告 §4 的参数代换也准确。a_R=λ_R/R^(3/2)，L_R=1+log_+(R/a_R²)，D_R=1+log(1+a_R)。新项 a_R^(-4)L_R^(-3) 与已有 IB 路径项 a_R/(sqrt(R)D_R) 同时成立；以同一个 log(2+R) 控制两项对数，再用 max(Aa,Ba^(-4))≥A^(4/5)B^(1/5)，恰得 2/5 与 7/5。旧路径机制仍归属 NP／PC／IB。报告保留二者最大值，故没有误称新统一 floor 对每个实际幅度都优于旧参数化路径值。与旧统一 R^(-1/2) 的比较仅是渐近改善；新的 floor 仍可能趋零。

## 3. 同行增量、直接重合与精确 adoption 绑定

报告 §5 对早期和晚到来源采用不同固定快照，并明确实际读者范围。为检查这一部分，我读取了 scratch 中 peer332、peer333、peer336337、root、late333、late336、late-root 的 intake 中实际读取、结论、law、限制和用途字段，以及 overlap/concurrency 记录的对应范围字段。这里是阅读各读者的来源报告，不是我重新全文阅读这些 peer 主证明。报告对 3.3.6 logarithmic thermal response 与本批 Binder 的区分、3.3.9 正对数密度与全尺度的区分、3.3.10 bubble 的未付归一化二阶矩前提，以及 3.3.8 保留数据唯一性缺口，均与这些明确归属的 intake 一致。

3.3.9 的旧 real-response review 绑定限制没有被抹去；报告不冒称恢复旧稿并完成逐字反向替换。DSS 和一臂论文的版本、节段和检索误配纠正继续归属于 root 的 bounded primary 阅读；本次没有重新打开原论文。AB 多柱假设和 plane 逆范数残差均作为未付估计保留，没有被改写为原模型不可能性定理。这些其他路线不进入冻结 SPC 的前提链。

最后直接重合固定于 8d28306791611d3bb327ae53512d990663e1110c。我另通过 GitHub fetch 读取该 commit 的两份 canonical companion reviews，分别完整显示并读完：

| 当前同行 review | 本次实际读取 | SHA256 | Git blob |
|---|---|---|---|
| [SMC review][SMCR] | 全文，26,721 bytes；LF1–241 | 6833344c33b96f6492b73c78033d4aa3ea500299be1069f9084e3474eff74f73 | f4ec2913711c6f8daeaad5f2257a95533a3a9140 |
| [ZA review][ZAR] | 全文，22,809 bytes；LF1–188 | 1f5aabfc232f56621121ed50109fbe8e29ca8334d9b7b5537709059d5aa44c96 | cd0cce7f2d708f0b5c87bdda893c7ce0f2a0901a |

两份当前主稿使用 root 已精确缓存的相同固定版本。我直接读了 SMC canonical LF1–100，以及 ZA canonical LF1–100、145–231；主稿的其余字节只用于完整身份计算，不称我的全文阅读。Root 的两主稿全文阅读另记在 batch21-last-overlap-final-intake.json。

我对每份当前主稿仅删除 canonical LF3–4 的 adoption 注记，保持其余所有字节、换行和顺序不变，得到如下完整 identity。它们的 bytes、LF、SHA256 和 Git blob 四项，均与各 companion review 开头声称审过的原作者稿完全一致：

| 主稿 | 当前 canonical → 去除 adoption 后 | 恢复的 SHA256 | 恢复的 Git blob |
|---|---|---|---|
| SMC | 22,902 bytes / 315 LF → 22,568 bytes / 313 LF | 569a9a7e91a4e73d85775b14fb91efe11a6a14753f1a21d3f0f2e6d9a8a7ce32 | 687ef2f2c9dc304af36eac435b1de459c9b93a2f |
| ZA | 16,991 bytes / 231 LF → 16,650 bytes / 229 LF | e9a26f20ee92a02e0f8e2385f0f6f8d5b8e72888b8428324c1812a34ae0bf194 | 1c64776a93771bc6b31b614f7acc81348d75b1d6 |

这是对 review 所声明作者身份的精确恢复核验；没有另行抓取 frozen archive、ledger、protocol 或 freeze，也没有重新继承两个原 reviewer 的祖先阅读。当前 review 的全文阅读仅服务于范围和归属检查，不增加 SMC、ZA 或其共同前提的数学审稿票。

SMC4 已在完整 Gaussian 原 law 和同一个旧 SQ 上给出原 S 的固定正概率质量／实际容量事件。其容量阈值 c/(a_R^4L_R^3) 可趋零；SMC 使用的标量 D_R 正是本批记为 L_R 的量。SMC5 再采用本 unit 既有 IB 路径界，确实得到与本批相同的 2/5、7/5 Binder 推论。报告 §5 明确记录其已先于本批提交发表，因此没有把这个 SQ 幂率说成当前各 unit 中独有。报告同时正确保留 SPC 独立的完整正 T 条件补全证明，以及不需要 SQ 的全部大实尺度 Gaussian-bubble 公式；晚到 SMC 不被追溯放入冻结 SPC 前提。

ZA 的原零 crossing、两种整数 parity 的可达边核和独立 target 原避免权，与报告概述相符。ZA15–17 是显式四电流接附费用上界，ZA18? 的 clipped core 费用消失仍未证明。它没有提供固定正容量幅度，也没有被报告写成一个已消失的 attachment 预算。

本次新 companion intake 为 batch21-last333-review-intake.json，13,605 bytes / 229 LF，SHA256 730e873ef394a2026c8d02eebb5f8ed38e3a5332e7db2f4f7c22cc2f92f72e4d，Git blob 647d2bff00160e0741e2393736c54808b7476d39。它保留实际范围、精确删除的 adoption 文本和每项恢复结果，供后续 source 单向绑定。

## 4. 导航复核、实际修订与关闭意见

导航只复核本批新增段，不重审其历史内容。下表绑定最终读回的完整文件身份；完整文件 hash 不等于历史全文阅读。

| 文件 | 本次最终语义读取范围 | 完整文件 bytes / LF | SHA256 | Git blob |
|---|---|---|---|---|
| [ENTRY](../ENTRY.md) | LF59–66 | 13,183 / 99 | 08aa791fed82432a488c73ac6f8a6bed5458998589dd392e46ef977d741f039f | 91dc516d59990f81f1e156b355987b4da3dbe282 |
| [README](../README.md) | LF5–14 | 42,588 / 202 | c4e60e5a4dc65cbf2a24bcff7c1858e68cf4ac805db0da895a9058fcddfeaf32 | 70594fc052bc6a92124a564dd4a381c2c866a72c |
| [input README](../input/README.md) | LF3–8 | 19,126 / 158 | 99c4d541a32a095e1c33ba82cf7d0fb45a954cadedcd22f0ab2d14a5d7167c55 | 94d0f50fa72a5328809d5c9358fdce890d4a05c4 |
| [ledger](ledger.md) | LF9–48 | 115,538 / 725 | 80082f04ffc5112233c1cc2d5de6a902bc19b6d6a62ad52eae769305be7f4dda | 3acca75338f44be31942fb6c32e23598d72d25b9 |
| [open estimates](open-estimates.md) | LF3–23 | 87,047 / 1,120 | 9b7eb57d0f4f7d5cdba3f10792f29b91a8b0441521b7b9a21c2ba696c1c1f994 | 2b59970fe7743af41deb184c108f84165665b426 |

首次读到的 ENTRY 与 ledger 仍把最终报告 reviewer 写成 peer_survey_a；ENTRY 和 open-estimates 对原 S 的“正容量未证”措辞也未限定固定正幅度，会与晚到 SMC 已付的可趋零阈值混淆。我要求的实际修订是准确归属最终 reviewer、保留中断边界，以及把 S 的未付部分限定为尺度一致固定正下界并记录同 SQ 的同行重合。Root 已在这三个文件的本批段完成修订，我已逐段重新读回；这些意见全部关闭。冻结报告、SPC 主稿及数学 review 未因本次意见改字节。

旧 scratch overlap intake 仍含较早报告 hash 和已中断 reviewer 分配；我将此指出后，root 保留旧记录并生成 batch21-last-overlap-final-intake.json。我已读其 objects、companion_reviews、findings、integration 和 supersedes_reader_assignment_only 字段，确认最终报告为本 review 绑定的 b2a239…，当前 companion reader 为 report_review_final，旧稿及中断边界保留。旧历史记录没有被冒充当前最终身份。

报告及新增导航段中的已有相对链接，均指向正确的原题、SPC、数学 review、occupancy 或本批报告。本 review 与两个来源文件是本批有意新增的链接目标；读取阶段两个来源 JSON 尚未生成，不能声称其链接或内容已通过最终发布核验。本 review 生成后，该 review 入口才有实际文件；source 与 binding audit 仍由后续门关闭。

## 5. 原题缺口、归属与后续资料门

原题要求固定 Δ_σ∈(1/2,1)、固定正 c、所有实 mesh 趋零的唯一非零 law、全部实 Schwartz 混合矩、OS 与 clustering、光滑离对角核、单位 Riesz 二点函数，以及适用有限域上的完整 Möbius 协变，包含特殊共形变换。报告 §§1、7 对这些结论的联合未解状态判断正确。既有条件性矩桥、Euclidean／OS 接口和接触整理仍按原假设保留；报告既未把它们退回完全未证明，也未把它们扩大成原题的完整固定纯幂全族极限。

本批及晚到 SMC 的下界都允许 Binder／容量幅度消失。它们没有解决任意坏尺度与既有 SQ 的相交问题，没有构造固定正非 Gaussian 极限见证，也没有补上完整 SCT 闭合。报告提出减少实际 T 质量／能量链中的 𝓑_R³ 损失或证明真实平均 T 容量固定正下界，属于明确的下一步估计目标，不是假装已经完成的推论。

报告准确区分 root／peer_survey_b 的 SPC 作者工作、concurrency_audit 的完整新数学审查、此前已完成的来源筛查，以及本次最终报告范围复核。旧 reviewer 的审查、新稿作者校验、来源身份检查和本 review 均不额外冒充完整 SPC 数学独审。没有数学程序、旧 checker、枚举、模拟或数值临界参数运行；本次 uv 仅用于 UTF-8 身份、限定行删除及链接元数据检查。

来源和发布还有明确的后续步骤。[batch21-source.json](../input/batch21-source.json) 将绑定九个 artifact：五份导航、SPC 主稿、其完整数学 review、最终报告及本 review；[binding audit](../input/batch21-source-binding-audit.json) 再对冻结 source 与相关字节作单向核验。这两份文件在本 review 的读取阶段尚未生成，本 review 不预批准它们，也不记录任何远端发表成功。

451-blob 基线、446 个旧 blob 保留以及五个旧导航变化，是当前只读证据和后续完整树门的约束。六个新文件加五份导航合计十一条变化，若全部按计划创建而无删除，应为 457 blobs、6 个目录条目、463 entries。这是待最终 source／audit 和发布树验证的期望，不是我在本次报告复核中重新遍历并审计了全部旧文件。发布仍需新父树上的完整 owned-prefix 比对、非强制 expected-parent 更新，以及成功后完整不可变回读；既有观察不证明旧后台已经停止。

**最终 disposition：报告所有七节及导言 PASS；最终新增导航段 PASS；两份晚到 peer review 的范围与 adoption 身份核验 PASS；未关闭的报告／导航必改项为零。** 后续 source／binding-audit 字节门及实际发布门保持待完成。本次只新写本 review 和指定 scratch companion intake，未修改其他 repository 文件、未执行远端写入，也未发送外部消息。

[SMCR]: https://github.com/TheorySwampland/ising-model/blob/8d28306791611d3bb327ae53512d990663e1110c/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/review-same-sq-native-mass-and-capacity.md
[ZAR]: https://github.com/TheorySwampland/ising-model/blob/8d28306791611d3bb327ae53512d990663e1110c/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/review-zero-crossing-attachment-and-retained-avoidance.md
