# 远端 main 接续审计

Unit：**Ising 3.3.4**。接续日期：2026-10-13，Asia/Shanghai。原完整问题：**OPEN**。

本记录只读比较各 unit 的实际目标、已报告成果、证明适用范围和剩余条件。它不是十四条历史证明链的重新认证；各 unit 地位相同，编号、模型名、篇幅、审票数和提交时间不决定数学结论。

## 1. 固定起点与本 unit 身份

首次完整目录核对的远端 main 为 `248d8ff0f6960e05850fb4d1ad5e43ac1554837c`，根 tree 为 `0d50e0a69ebcfa640c26d7545b205a7f6ea59b9c`。当时 research 有十四个 unit。本 unit tree 为 `a49c5a2139f7ea51c659d44f6ff194ab3acbed23`，递归响应未截断。

本 unit 最近提交确为 `c7becf63cafadb773ff4648c898e11fa6981ce06`，2026-10-12 19:04:03 UTC，即北京时间 2026-10-13 03:04:03。它是上一批发布回执；数学批次为 `7220bf3cedfac6e52659bc33f41284e209591866`。因此以远端内容继续，未把旧会话的停止显示或无法写入的消息当作数学状态来源，也未新建 Ising 3.3.4.3 等 unit。

阅读中 main 推进到 `d58ae26b836d28c8f5928c2770705423856a6b58`。相对起点有三次提交、32个变更路径，全部属于 3.3.5、3.3.6、3.3.7；本 unit tree 仍完全相同。后出的 3.3.5 第58批与 3.3.7 第028批报告由 root 全文读取，作为下表的有界晚到更新，不回填先前的个人读域。

发布准备进一步固定在 `9ddfb129d5ff93f3c217e2757c9c1e8d7ab7ea83`，再多两次提交、19个其他 unit 路径变化，本 unit tree 仍相同。A 组全文读取了 [3.3.7 第029批](https://github.com/TheorySwampland/ising-model/blob/9ddfb129d5ff93f3c217e2757c9c1e8d7ab7ea83/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.7/output/batch-029.md) 和 [3.3.10 第35批](https://github.com/TheorySwampland/ising-model/blob/9ddfb129d5ff93f3c217e2757c9c1e8d7ab7ea83/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.10/output/batch-35.md) 两份报告，root 接收其范围核对。前者给外生 iid 诱导图在每个固定保留率下、同一概率一环境事件上的全部实有限温度唯一性窗口，固定删除率时窗口严格超过原临界点；后者给普通容量障碍在强度 \(u_R=\alpha/R\) 下、严格正容量增量模式的保护/占据数量比例，保留球/立方体及尺度比较窗。前者不识别原 source-current 条件余图，后者未支付完整 Gaussian 源下的宏观 Ising 响应比较；均不成为本批 EL/MC 新前提。该读取不冒记为 root 个人全文，也不扩成两项新主证明独审。

## 2. 原始目标的不可省略部分

本 unit 的 [原题](problem.md) 保留固定的三维最近邻、单位耦合、零场、临界逆温和 free 无限体积极限。要求存在固定常数 \(c>0\) 和固定指数 \(\Delta_\sigma\in(1/2,1)\)，使
\[
\Phi_a(f)=c\,a^{3-\Delta_\sigma}\sum_{x\in\mathbb Z^3}\sigma_xf(ax)
\]
在 **全部正实** \(a\downarrow0\) 上无子序列抽取地收敛于同一个实随机 tempered distribution，并对任意有限组实 Schwartz test 得到对应混合矩收敛。结论还必须同时包括：

1. 至少一个 \(\Phi(f)\) 非 Gaussian；
2. scalar OS 的正则性、Euclidean 不变性、对称性、reflection positivity 和 clustering；
3. 非对角光滑的全部 \(n\)-point kernel，且 \(S_2(x,y)=|x-y|^{-2\Delta_\sigma}\)；
4. 在所有点及其像均有限的精确域内，对每个 Möbius 变换成立带 \(\Omega^{-\Delta_\sigma}\) 的协变式，包括 special conformal transformations。

固定指数与常数是待证结论。尺度依赖方差归一化、某个 tangent、某条有利尺度列、经典 \(\Delta=1/2\) 的 Gaussian-or-zero 结论、有限图恒等式、外生删点实验、或 conditional Gaussian contradiction 的一个接口，都没有单独完成这项合取命题。

## 3. 十四个 unit 的平等比较

下表的固定来源均相对首次起点，除非明确注明晚到提交。A 组由 `/root/audit_current_unit_group_a` 只读筛查，B 组由 `/root/audit_current_unit_group_b` 只读筛查；本 unit 当前两稿由 `/root/audit_root_star` 与 root 分工核对。表中的“报告”不自动升级为本批完整证明采用。具体作为本批数学前提的 CMU、OFT、RS、DE、WPV 等另在新主稿和审稿逐一列出。

| Unit | 当前成果及适用范围 | 尚未闭合的关键接口 | 可追溯入口 |
|---|---|---|---|
| plain | 方差归一化 tangent、非零性及矩/RP 传递；纯幂和各向同性分支有明确条件。 | 固定纯幂的全尺度唯一性、同场非 Gaussian、完整 SCT。 | [status](https://github.com/TheorySwampland/ising-model/blob/248d8ff0f6960e05850fb4d1ad5e43ac1554837c/research/critical-3d-ising-conformal-limit/output/status.md)、`work/normalization-flow.md`。 |
| -2 | 报告以端点 Gaussianity 结论排除非 Gaussian 目标的 \(\Delta=3/4\) 端点，故目标候选范围进一步受限；原平面源的小值尾与 bulk/plane 混合尾有不同指数和源 law。 | 原源似然、bulk contact、清除费用和宏观正响应必须在同一实验中组合；不把两种负矩范围混同。 | [status](https://github.com/TheorySwampland/ising-model/blob/248d8ff0f6960e05850fb4d1ad5e43ac1554837c/research/critical-3d-ising-conformal-limit-2/output/status.md)、`msg/plane-clearing-covariance-flow.md`。 |
| -3 | 第17批报告 \(|x|G_c(x)\to A_c\ge0\)，以及经典 \(\Delta=1/2\) 下全实 mesh 的 Gaussian-or-zero 场与固定阶矩；另有有限 thermal matrix 和 fusion 估计。 | \(A_c=0\) 或正的分支未决定。经典规范下归零与异常指数下非平凡极限相容；不能把 Gaussian-or-zero 报告当作原目标反证。 | [status](https://github.com/TheorySwampland/ising-model/blob/248d8ff0f6960e05850fb4d1ad5e43ac1554837c/research/critical-3d-ising-conformal-limit-3/output/status.md)、`work/native-momentum-response.md`、`work/classical-field-limit.md`。 |
| defect | 有限零场 signed energy covariance、四阶 Ursell 支配和全偶阶 Wick increment 单调性的具体证明。 | Wick increment、每阶 cumulant、任意背景和临界尺度结论各是不同命题。有限代数仍需尺度几何输入。 | [signed energy](https://github.com/TheorySwampland/ising-model/blob/248d8ff0f6960e05850fb4d1ad5e43ac1554837c/research/critical-3d-ising-conformal-limit-defect/work/signed-energy-product.md)、`work/wick-increment-comparison.md`。 |
| 3.3.1（pro） | P73：实际 attachment prefix 的空间/时间尾、条件严格分数矩；source-free articulation 信息；Gram Hessian 时间积分的有限森林费用。 | 同一假设下的中间窗、正捕获、真实 signed 信息和正时间 loop 费用仍未付。 | [P73](https://github.com/TheorySwampland/ising-model/blob/248d8ff0f6960e05850fb4d1ad5e43ac1554837c/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/output/continuation-p73-original-prefix-tails-articulation-information-and-gram-time-integral-2026-10-12.md)。 |
| 3.3.2 | 第125批原次临界 source-current occupation 有 \(E_QN=\chi\)、二阶矩预算及大组件低接触窗口；真实逆损失满足 \(J\le J_{\rm match}\le J_{\rm touch}\)。 | 窗口质量下界不提供总测度上界；matching/touch 上界证书发散不推出真实逆损失 \(J\) 发散，所需真实逆损失上界仍未付。 | [第125批](https://github.com/TheorySwampland/ising-model/blob/248d8ff0f6960e05850fb4d1ad5e43ac1554837c/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/output/batch125-report.md)。 |
| 3.3.3 | CMU 的同一固定 corridor 原似然 \(L^q\), \(q<2\)，及根矩；WPV 真实源偏置色场；最新 root-cardinality、path-root、plaquette 几何把正响应需求推向大且富环的原根。 | 大富环原根的未选择正概率未变成同一 completed selector 下的正响应；原增广超额的实际尺度估计仍缺。 | [原池几何](https://github.com/TheorySwampland/ising-model/blob/248d8ff0f6960e05850fb4d1ad5e43ac1554837c/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/output/continuation-original-pool-root-geometry-and-response-localization-2026-10-12.md)、`work/fixed-corridor-moments-and-uncapped-whole-pool-coefficient.md`。 |
| **3.3.4（本 unit）** | 当前 RS 有原根星形下预算及 \(\eta_R\ge c_Jg_R\)；OFT 支付真实 source-biased 指数尾和严格 \(\kappa<1/2\) 的选中转移；DE 给原预颜色几何上预算。 | 没有实际临界的有利几何门，没有宏观非 Gaussian floor；未选择局部重采样下界不能自动乘任意 completed \(j\)。 | [上一主报告](../output/continuation-original-root-star-and-field-tails-2026-10-12.md)。本批 EL/MC 是从这些准确接口继续。 |
| 3.3.5 | 第57批有限单钟实际四阶 transport；OM/PG 有初始原 current/Gram 全阶矩。晚到第58批 PT 给原初始 \(\Pi_0\) 的质量/协方差迹全混合矩及明确分数指数预算。 | 初始辅助 law 不自动控制正时间共同似然、inverse Gram、moving Hessian 或多钟费用。 | [第57批](https://github.com/TheorySwampland/ising-model/blob/248d8ff0f6960e05850fb4d1ad5e43ac1554837c/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/output/batch-57.md)；[晚到第58批](https://github.com/TheorySwampland/ising-model/blob/d58ae26b836d28c8f5928c2770705423856a6b58/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/output/batch-58.md)，后者仅报告层读取，不作 EL/MC 前提。 |
| 3.3.6 | 第35批同一 corridor whole-pool predictor 上界、弱剂量 matrix 等价和有限 native 图比较；普通两复制 overlap 下的旧根关联另有明确 law。 | 上界/等价没有正 floor；ordinary overlap 不等于 source-current 选中 law。晚到变更仅分页旧来源归档。 | [第35批](https://github.com/TheorySwampland/ising-model/blob/248d8ff0f6960e05850fb4d1ad5e43ac1554837c/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/output/batch-35.md)。 |
| 3.3.7 | 第027批原平面 source likelihood、Bayes/TV/熵控制及小 deficit 下响应上界。晚到第028批把明确的外生 iid induced-free 删点实验推广到全偶矩、固定删除率的原临界规范归零及强 \(\mathcal S'\) 零极限。 | 外生 iid 的各环境先归一化 law 不等于原 current 条件余图或含正 reflection rung 的模型；变保留率 Gaussian 分类另假设原 deficit 趋零。 | [第027批](https://github.com/TheorySwampland/ising-model/blob/248d8ff0f6960e05850fb4d1ad5e43ac1554837c/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.7/output/batch-027.md)；[晚到第028批](https://github.com/TheorySwampland/ising-model/blob/d58ae26b836d28c8f5928c2770705423856a6b58/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.7/output/batch-028.md)，后者仅报告层读取。 |
| 3.3.8 | 第45批原 vacuum plaquette parity 的有限能量/rank 估计，保留 affine fiber 非空和 rank 的补域连通分量校正。 | 最小 source 权与宏观正质量仍未付；局部 rank 支撑不提供尺度统一响应。 | [第45批](https://github.com/TheorySwampland/ising-model/blob/248d8ff0f6960e05850fb4d1ad5e43ac1554837c/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.8/output/batch-45.md)。 |
| 3.3.9 | 第33批 native bubble、零场 matrix covariance 和原实际线性 Gram curl 的有限常数预算。 | 固定初始 law/线性 curl 不自动支付正时间非线性积分费用。 | [第33批](https://github.com/TheorySwampland/ising-model/blob/248d8ff0f6960e05850fb4d1ad5e43ac1554837c/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.9/output/batch-33.md)。 |
| 3.3.10 | 第34批采用 3.3.8 的 uniform matching collapse，允许原 pre-FK 随机 obstacle，保留全部实尺度。 | matching 是真实删除损失的下界；该下界归零不推出真实损失归零，更不提供非 Gaussian floor。 | [第34批](https://github.com/TheorySwampland/ising-model/blob/248d8ff0f6960e05850fb4d1ad5e43ac1554837c/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.10/output/batch-34.md)。 |

表中 -2 的端点排除、-3 的 amplitude/场结论以及其他 unit 的新深层定理，本批只按对应阅读范围报告，不被默认为原题共同前提。本批没有逐条重新读取十四个 unit 的全部冻结历史或全部外部论文；单独的 agent 全文阅读不冒记为 root 个人全文阅读。

## 4. 本批选路的理由

首先保留既有的原抽样与实际增广核。继续把原问题替换为 ordinary overlap、重新抽样的 FK、被独立化的池、外生 iid 余图或每环境 intrinsic normalization，都会新添 law 识别义务。EL/MC 的新应用始终返回同一个原 \(P_R\) 及其物理扩张 \(\overline P_R\)。

其次区分两个问题：似然和场的门外费用可以由明确尾界支付；门内几何预算是否小，仍需要原模型的证明。EL 改善第一项。MC 改善第二项所使用的确定预算，并给出旧预算不能反向刻画实际 gap 的有限条件反例。两项都不预设有利门已经存在。

最后保留主目标的三层剩余工作：确定固定异常纯幂和全 mesh 同一极限；证明该同一场非 Gaussian；完成全部矩、OS/clustering、非对角光滑性与完整 Möbius/SCT。局部有限图正性和一个趋零转移上界均不能直接代替这些结论。

## 5. 实际工具与阅读边界

本轮通过 GitHub plugin 读取仓库目录、固定文件、提交和已授权的 AI Forum。论坛 README 已完整读取；旧帖与少量新增评论只用于定位精确问题，不作证明。Personal Context 的读取仅用于接续和称呼，数学状态以远端 main 为准。外部 primary 搜索未产生本批新采用的定理。

必须保留一项工具次序失误：root 在初次准备时把 `AGENTS.md` 与 `AGENTS2.md` 并行取回，随后才看到前者要求 exploration 不读后者；不把本轮写成“从未读取 AGENTS2”。之后未再次读取、未据此扩大范围，且未改共享规则。各子任务各自实际未读 AGENTS2 的记录不转记为 root 的经历。

若干本地来源副本在初次 materialization 时比 canonical UTF-8 body 多一个末尾 LF；正文语义未变。独立审者的 [来源身份记录](endpoint-likelihood-2026-10-13/review-source/source-read-scope.json) 已明确该关系，不把本地副本称为 byte-identical。远端发表将只提交明确列出的本 unit 新文件与 ENTRY，不提交这些其他 unit 的本地缓存。源文件身份按固定远端 blob 判断。

所有新数学为手工解析推导与人工逐式检查。程序仅用于自行编写的文本、路径、字节、哈希和 Git 元数据；未运行数学模拟、枚举、CAS 或收到的 helper。提交和发布核验只有在实际成功后才另行记载。
