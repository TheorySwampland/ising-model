# BCR-v1：root 实际完整候选接收

接收人 `/root`，unit Ising 3.3.3。此层是作者披露后的编辑接收，**不是独立非作者审查**。BCR 作者仍只有 `/root/selected_spin_route`；原问题 OPEN。

## 1. 已实际读取的对象

主文 `boundary-cluster-pairs-in-the-actual-root-response.md` 全部 365 LF 已按 1–185、186–365 完整读取；32,839 B，SHA256 `42c6d681118c58d3c05f00e599a67ad1712bacf8a884dd39c6c7088249b3401a`，blob `0e24bf5a671649e37ac7e7d18f29f3251c197035`。BCR1–28、所有未编号证明、原实验、源、限制与剩余结论均已读。

来源／贡献账 59 LF、十组完整请求 25 LF、执行账 15 LF、作者读回 11 LF 全文读完。来源 manifest 全部 37 条完整记录及所有头尾字段按 1–18、19–37 结构读取；opening-contact 全部字段与 freeze 全部非绑定字段也实际读完。六个旧 freeze 的非 child 摘要字段已全部读；没有宣称将其 162 个子对象的身份行当作新数学正文。

作者 freeze 为 14,019 B / 474 LF，SHA256 `c28cac06c457b13d7eb4cc006bd7e2f0765fc19eba6594b0f96cf4f689b5378e`，blob `4557f8580fb4b344de1ab36a2b6be4e4073dc47c`，实际冻结于 2026-10-12 04:59:52.417474 UTC。root 的独立字节接收结果见 `candidate-verification.json`：05:06:31.268884 UTC 全 46 bound、完整 47-file 集合、37 份 copy/origin 及六份旧 freeze 身份均 0 差异。旧 162 child checks 是作者已有执行；本次 root 没有重做。

## 2. 数学范围和实际贡献

完整内部两整数电流、零边界及四个原 marks 足以重建原 queried history，因而真实 `j W_E/lambda` 在完整 K 信息可测。先证明该条件分解，再平均真实外部双 vacuum，不能提前删去内部 counts 或 marks。

作者在实际外部 colored-FK 联合律上推导共用根颜色后的两簇附着概率，保留 same-color 与 distinct-cluster 条件。BCR13 把原根响应精确分成根质量平方、线性边界项、非负边界簇对项。BCR17–20 以旧 GM／MPC／PPD／FCC 的原律矩付前两项，全实数 R 上误差为 O(B R^(-1/6))，不使用 Binder 崩塌。原 j、两原 prior、完整 counts 的实际权重留在 BCR24–25 内。

BCR27–28 将 FNC 的有符号比较项加真实辅助增益约束到同一边界簇对量，只在规定的 collapse family 才另令旧 Q 误差消失。正文没有证明剩余边界簇对量在真实 IRM 固定正质量族上的正下界，也没有把根路线小升级成全池 J 或最优预测的上界。

root 在 BCR 冻结以前提供任务、来源导航及作者披露后的范围核对，没有提供本文新公式、插值常数或证明修补。冻结后新探索任务中 root 曾提出同色簇对的平方和下界方向；实际读到 BCR14 前证明后立即明确该代数已在作者冻结稿中，归作者既有工作，不计 root 新贡献，也不回写 BCR。

RPF／FNC 在 BCR 形成时均是尚未送达独审结果的作者来源。随后 RPF 完整独审于 05:05:04 UTC 冻结，是新收到的后续处置，不改变 BCR 原时态。MGC 的晚到 offer 与高层描述存在，但 BCR 作者在本稿形成中未读其 main/review/MCE；RG 未采用。后续新研究的接触另立账，不回填本文。

## 3. 显示与程序边界

一次将主文后半和四个角色／执行对象合并输出时触发外层 10,000-token cap，主文后半完整返回，角色表部分被裁剪；随后单独完整重显四个对象，恢复所有缺失内容。一次初步 schema 导航意外展开旧 integrity 第一组的全部 children，5,617-token 输出受 5,500 cap 裁剪；它仅为 schema 导航，不计 162 子对象全文读取。随后 37 source records、全部 freeze 非绑定字段和六个无 children 摘要字段均足额显示，身份另由自写程序核验。

root 本次无数学程序、无 received helper 执行或 import、无远端改动、无其他 unit 修改。所有 Python 为 `uv run --no-project python` 自写文本／JSON／身份核对。BCR 尚须候选前旧来源准备和完整非作者审查；本接收不预录 verdict。
