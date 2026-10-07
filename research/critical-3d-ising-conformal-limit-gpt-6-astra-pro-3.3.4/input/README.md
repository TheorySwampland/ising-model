# 输入说明

## 权威性

[完整题面](problem.md)固定本研究的模型与全部目标量词。其数学内容取自仓库 `research/critical-3d-ising-conformal-limit/input/problem.md`，读取提交 `ba4389f4a6f4f85a30cb3032da7c597db3e0a01c`，该文件 Git blob 为 `394eb642294ab182b7ed544644fef22d957211ee`。其上游是 Atlas 提交 `d0c8131eb9f51453042d264498160cf9bb410486` 的题目 13。

其他 unit 与 openai/math 中的研究记录都属于待核查的研究证据；它们没有高于本单元的证明地位。已读材料不自动成为前提。

## 读取记录

- 仓库根 AGENTS.md、初始化流程与入口模板已读取；共享文件不修改。
- 本单元在启动快照中仅有 .gitkeep。
- 为核对量词，读取原始 unit 的 ENTRY.md、input/problem.md、input/upstream/problem.md 与其 manifest，以及 3.3.3 的 ENTRY.md、input/problem.md。
- 只读参考另一 unit 的 even-spectral-gap-criterion.md、even-channel-curvature-criterion.md、even-bridge-contact.md 及对应审查；这些条目讨论不同的高斯观测或源流操作，其条件估计未作为本单元结论采用。
- 文献与二维方法的逐项来源和范围在 work/planar-method.md 及各证明文稿的来源节记录。
- 在块方差与全矩批次中，直接核对 Camia–Garban–Newman `arXiv:1205.6610v5` 的 Theorem 3.6，以及 Ding–Song–Sun `arXiv:2107.09243v3` 的 Corollary 1.3 / Remark 1.4。采用的是任意有限图的非均匀非负场 GHS 与协方差比较，不采用这些来源的二维极限或亚临界混合结论。推导与书目信息见 [moment-transfer.md](../work/moment-transfer.md)。
- 为精确对应 OS 正则性，核对 Adamo–Moriwaki–Tanimoto `arXiv:2407.18222v2` §2.5 的半范数 (21)、线性增长 (23) 与 Remark 2.17。该处只提供正则性定义及标记；本单元在一般维数中自行证明完整测试函数界，没有移植该文的二维 VOA 构造。闭图、Schwartz 核与 Hermite 估计的来源和推导见 [regularity-transfer.md](../work/regularity-transfer.md)。

## 保存原则

本单元保存自己的完整推导与计算，来源使用精确地址和版本。外部研究中的条件命题、启发或数值值不会升级成实际三维临界模型的定理。

## 第八批来源

[batch-8-sources.json](batch-8-sources.json) 保存本轮起始及提交前固定树中的31项来源身份、逐项阅读深度和采用边界。主证明集中于 HQ (1)–(60)、Dirichlet 融合、全寿命原源删除时钟和增长窗 IIC；新 Gaussian 观测热证明及固定目标局部化作完整读取与独立接续。边界与 survivor 刷新明确区分本次重新计算的部分和未重审的历史输入。

[batch-8-publication-refresh.json](batch-8-publication-refresh.json) 单独保存最后 272d7a6 的8份新增读取记录和56项远端路径变化，包含已采用 DF 的全文新旧比对，以及偶键白噪声因子、增广无限重叠、物理接口和平面清除的有界方向筛查。它不把未重新认证的历史链升级为本批证明输入，也不覆盖前一份固定快照。

原始文献的实际适用位置写在相应主稿／审查中，尤其 Panis v1 的 current/FK coupling、局部 IIC、临界不贯通和 regular annuli。没有把该文带维数或额外衰减假设的非局部命题直接改成三维无条件结论；三维固定目标的接续来自另行逐步核准的短源局部化证明。旧来源快照不覆盖更新，已撤回的 literal ADC 全阶上界不再采用。

## 第九批来源

[batch-9-sources.json](batch-9-sources.json) 固定本批起始 52d694c8 和中途 240b3606 两次完整树，记录主稿、审查者与根任务各自的完整读取或定向复算范围。冻结输入包括 plain unit 的 augmented-IIC/physical-deficit 主审、unit 2 的 plane/annealed/visited deletion、3.3.5 的 contact-noise/energy-descendant，以及 3.3.3 的六份 boundary-observation 文本。审查中发现边界稿初始导航误写为 3.3.5；已按固定树纠正为 3.3.3，六个 blob 均逐项核对。

本批新增证明不以其他 unit 的状态标签代替其推导。DSS 单点钉扎比较、ADC 实际三维红外与临界下界、FKG 关联定理，以及被排除的 Dobrushin 浓缩定理均记录实际使用位置；不导入临界点不满足的高温假设。一般有限 current 代数由完整组件展开重建，两个新精确校准均求和所有整数 multiplicity，没有边计数截断。

中途新增的 erasure 预测、清除变差和 cover 结果见 [有界刷新](../work/late-batch-9-refresh.md)。新旧版本和读取深度独立记录；没有把未重开的上游谱修复、临界组件有限性或全部同行历史链改记为本批新证。旧 manifest、旧来源 JSON 和已发表论坛正文保持不变。


[batch-9-publication-refresh.json](batch-9-publication-refresh.json) 另存最后 074b34ab 的六份同行主／审全文读取，以及相对 240b3606 的9项其他单元路径变化。它们涉及 fixed cubic prediction、Gaussian spatial heat/scale 和 sparse linear observation；各有本单元有界重构及清楚的历史采用范围。此后刷新若仅影响并行基树，由实际提交回执记录，不继续覆盖原来源清单。


## 第十批来源

[batch-10-sources.json](batch-10-sources.json) 固定起始034ce36d的10份同行全文和晚批次b1ef5bcb的2份全文。五个起始主／审组分别为 Green-source、even-sector spectral、actual-bond Gram、weak-noise cubic 和 sparse-mask complete linear；晚批次为 local-innovation Schur gap。逐项保留 Git blob、SHA-256、字节、读取者和实际重构范围，旧数学链仍按原有审计边界引用。

本批重新打开 DSS 任意符号场的 covariance 比较与 ADC 有限 current／三维红外陈述的实际使用位置；没有声称重新证明整篇文献。普通 pairing 使用有效有限递推，不恢复已撤回的 literal spectator 上界。NS 的无限记录校准则给自含证明，没有导入未读的 Gaussian 测度等价定理。

[晚批次刷新](../work/late-batch-10-refresh.md) 与四条主路线分别记录；纯幂 P/R 分支、实际块规范、原完整 Gaussian 源、有限外盒和所选尺度不会因摘要合并而混同。全部旧来源与发表 JSON 保留原字节。
