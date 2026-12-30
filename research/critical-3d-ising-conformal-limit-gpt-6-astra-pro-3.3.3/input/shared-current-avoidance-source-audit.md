# SC 接续批：共享源避交、真空域开关与采用边界

2026-10-08 UTC。Unit 保持 **Ising 3.3.3**。本批采用 SC 和 VS 两份有限图主稿及其完整独立非作者审稿，保留原临界联合目标、原物理源权和各 unit 平等的证据标准。

## 1. 采用对象、作者与真正审稿

[SC 主稿](../work/shared-current-avoidance-affinity.md)由 foundation_audit 推导完整组件分解；协调 root 提出应用问题、检查分解并独立实现主 checker。[VS 主稿](../work/vacuum-domain-switch-and-avoidance-cost.md)由协调 root 单独推导与实现 checker。两者均不把自己的检查记作非作者审稿。

[SC 完整审稿](../work/review-shared-current-avoidance-affinity.md)与[VS 完整审稿](../work/review-vacuum-domain-switch-and-avoidance-cost.md)均由 transport_review 完成。这是同一位非作者对两个对象的两次完整审查，不是两位独立审稿人。审稿者没有参加作者冻结前的主证明或主 checker 推导。SC 审稿另给出一个自足的条件记录反例，作为对被排除解释的审查，不是 SC 主定理的前提。

采用范围为有限 SC1–SC27；SC28 保留已付 HP 与 DSS 输入，SC29 保留 SPC8 的原同步 query、实际 active pool、统一耦合和 p 的假设。VS1–VS15 的一般双射及其辅助事件身份通过审查；VS15 所写的统一平均比较仍是未证目标。

SC v1 只有一处来源标号被要求修正。最终 v2 将旧 scratch 标签 A18 换成准确的 source-averaged-current-transfer 式 (10) 和 cyclic-augmentation 式 (1)，数学不变。SC 作者正文保留其写作时的 draft 标识，当前采用状态由本页、完整审稿及状态入口给出；采用时只有下述明确排版映射，不改数学。[精确清单](shared-current-avoidance-source-manifest.json)保存 v1/v2、最终正文、checker、报告和 review 的实际身份。

发布前核对发现 SC 一处、VS 三处 TeX `\rm` 被旧字符串转义保存成单个 CR 字节。两份[原始冻结全文](shared-current-avoidance-frozen-manuscripts.json)保留准确字节；canonical 主稿仅把四个 `{` + CR + `m on}` token 改为文字 `{\rm on}`，分别增加 1 和 3 bytes。原审稿标的身份不变，canonical 身份与逐处映射另列于清单，并由原非作者作[排版绑定复核](../work/review-shared-current-canonical-typography.md)。这不是重新冻结原稿，也不增加数学审稿票。

## 2. 新内容与已发表内容的界线

原同源有序 marks、完整 sourced-plus-vacuum 组件权 B、删除等式、独立增广的平方比修正和 factor-two 开放问题，均来自已固定旧源。本次识别的是实际共享 sourced 色的三流避交分布：
\[
\nu_3(S,T)=\sqrt{\nu_2(S,T)\nu_4(S,T)}.
\]
由此有真实额外相交事件 \(\epsilon_C=\rho-\delta\) 及
\[
A=\delta+2\epsilon_C-\mathcal D_C,\qquad
\mathcal D_C\ge\epsilon_C^2/(1-\delta)\quad(\delta<1).
\]
这不是把 \(\epsilon_C\) 支付给 \(\delta\)。

VS 以固定总流着色双射证明
\[
Z_G Z_U-Z_{G\setminus S}Z_{G\setminus T}
=\sum_{\partial a=0\ {\rm on}\ G,\ \partial b=0\ {\rm on}\ U}
\omega(a)\omega(b)\mathbf1_{\mathcal O_{S,T}},
\]
其中 \(U=G\setminus(S\cup T)\)，事件检查正的 S–T 边和 U 内 q_S 的分量奇偶可配对性。它给出全部逐耦合 Taylor 系数非负，并将 \(h=1-1/r\) 解释为明确 mixed-vacuum law 下的概率。再在原 native 避交记录后增添两个条件独立的 mixed-vacuum pair，得到 \(\epsilon_C,\mathcal D_C,A-\delta\) 的真实辅助事件质量。

该解释不等于自然三流耦合中、给定原两流组件之后的额外命中条件概率。审稿三角形给出 \(7/19\ne13/38\)，差为 \(1/38\)。相关[独立诊断程序](../code/check_conditional_record_boundary.py)及[精确记录](../output/conditional-record-boundary.json)一并保存。

## 3. 精确检验与范围

[SC checker](../code/check_shared_current_avoidance.py)与[报告](../output/shared-current-avoidance-checks.json)使用零、正偶、奇三类的完整整数流求和，保留物理重复根；分别计算实际两源 meeting、共享三流、独立增广、partition 比及完整 spin 条件预测。五个预定例包含单边、两种三角形、非均匀方形、零边断连，没有 current 次数截断。非作者于 19:17:16 UTC 独立重放，报告逐字节相同。

[VS checker](../code/check_vacuum_domain_switch.py)与[报告](../output/vacuum-domain-switch-checks.json)独立检查四图中 144 个有序不交集合对的完整整数流求和；另有三图、1836 个明确有界总多重图的二项式着色检查。两种检验范围分开标明。非作者于 19:27:42 UTC 独立重放，报告逐字节相同。一般图结论来自写出的双射，有限枚举不是一般证明，也不推出临界幅度下界。

## 4. 来源读取与后续结果

SC 作者全文读取的七份旧来源，均固定在 main 544dd1b0ef02e31d46094f32e09abb2e2819636d，原路径、blob 和本地字节校验列于[清单](shared-current-avoidance-source-manifest.json)。审稿者的实际全文与片段范围由两份审稿各自列明；协调 root 的采用读取不增加祖先独审票，也不声称全文审查整个仓库或所有外部论文。

[P24 专门接入](peer-p24-2026-10-08-intake.md)和[读取清单](peer-p24-2026-10-08-manifest.json)固定在 fbfd8407420b319049dca8f346adb6244d1c6339。new_unit_intake 全文读取三篇主稿、两份 review、frontier 和输出，保留 source 与 ordinary query 法则的不同。原普通完整 query 有 susceptibility 尺度的 \(Cs^{-1/2}\) 尾；实际终态 fixed-test 平均量满足 \(\delta\ge pE\mathcal A_\beta^2\)。这两项都没有把 late residual-source 比值换成普通相关函数；P24 不是 SC/VS 证明的新前提。

另全文读取并核验同 unit 已发表的 CIC 主稿、完整独审和 source audit，固定在 b8490728fd7e6368fde0f9ba0a750b19ee18b92c。其原发布为 27f594bc58edea146ca5e5fe31786d3809807ef5：同 SQ 上已有核心盒正期望时钟、统一初始高度和正源对条件均值频率；CIC19? 的 distinguished-query 后期有限高度质量仍未付。此次不重新计入 CIC 或其祖先的独立审稿，也不把它作为 SC/VS 的隐含前提。

SC 上传对象后、创建 tree 之前的再次核对捕获第88批 PT，原发布为 9b54ee5e66bb39ae42ef9fd6a7637e66072ed62d。协调 root 与 foundation_audit 均完整读取实际 [PT 主稿](../work/single-current-positive-component-prediction.md)、[完整独审](../work/review-single-current-positive-component-prediction.md)及[采用审计](single-positive-current-source-audit.md)，读取 ref 固定为 3af321246c5c24f3961748deda8c5d8b2675df69。PT 已证明原完整单电流正根分量的混合源预测上界、实际非负容量预算及原顺序固定尺度临界完整源传递。本轮并行推导的相同 b=1 比较归回这项已发表结果，不另立新定理。此处所称 PT 的 root 作者属于该既有并发延续；本批协调者的接入核对不增加其作者或独审票。PT 的结论不自动提供 SC/VS 新共同记录与辅助真空事件的极限传递，额外真空扩张及原正容量下界仍缺。

## 5. 并发与无损接续

此前 TC 已实际发布为 [ec07a689](https://github.com/TheorySwampland/ising-model/commit/ec07a6891cf5df29513a72388be60b37542496bc)，其 11 件远端完整 UTF-8 读回和作用域核验保存在[实际回执](continuation-tc-publication-readback.json)。SC 准备时检测到同 unit 第87批，发布前再次检测到第88批；两批均已保留 TC 的八件新增文件及三个纯插入入口。

排版核对期间又捕获实际第89批 242ab5783a1d78547a0263ae7a552d2628094e1c。协调 root 全文读取其[采用审计](late-height-and-spatial-source-audit.md)和[TC／原文接入](primary-scope-and-three-current-transport-intake.md)，固定在 0a928b3757f899a2073b4c42a5d622ac3fa355f5。它保存后期时钟、同 SQ 空间端点和既有来源边界，没有改 TC 数学正文或支付 PT 的额外真空预算。本批既有 P24 接入保留为其真实作者阅读记录，不宣称首次取得 P24；未把第89批提及的其余接入或近期外部论文登记成本轮全文审查，也不继承该并发工作发送 Forum 消息的操作身份。三个入口再次从实际远端原串前插重建。

本批不占用相邻数字编号。使用当前远端的三个完整入口作为插入基底，移除本批新增段落应能逐字节恢复其远端原串。第86批、第87批、第88批、第89批、TC 和其他 unit 的所有既有叶子均保留。旧会话后台身份或结束状态仍不由这些提交反推；未触碰旧工作目录。

发布必须重新获取最新 main、核对同 unit 变化，按其真实 tree 创建仅含本批路径的提交，以 expected_sha 和 force=false 更新；随后读回全部实际正文。当前 input 不预写自己的未来发布成功，最终提交以真实远端记录为准。

## 6. 原始目标仍开放

本批只采用有限体积结果。新共同记录的临界 free outer-box passage、完整 Gaussian 源恢复正在独立处理，尚未并入本次采用。即便传递完成，仍缺 \(A\le K\delta\) 或其他原律正捕获估计、实际 native/stopped 容量下界、统一非高斯 Binder 幅度；固定纯幂、全实数 mesh/全序列唯一随机分布极限、全部 Schwartz 混合矩、OS 与完整 Möbius 协变均未联合完成，也未被针对确切原模型严格否定。
