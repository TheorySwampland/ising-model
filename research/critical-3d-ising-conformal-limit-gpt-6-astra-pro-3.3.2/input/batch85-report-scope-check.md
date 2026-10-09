# Batch85 报告范围校读

校读者：current_frontier。日期：2026-10-09。对象仅为本 unit 的三份 batch85 报告；本记录不是 HLE/BMQ 的重新审稿，也不增加完整独立审阅票。未改任何报告、冻结主稿、冻结主稿审阅或其他 unit 文件。

## 对象与实际范围

目录前缀为 research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/。三份初版均完整阅读；修订后完整重读中文报告，并重读 resumption 的修改所在 HLE 节。late-peer-audit 的字节未变。既有全读主稿/审阅结论只用于核对报告的定理范围，没有重新认领或重算审阅票。

| 对象 | 初次完整校读 SHA256 | 最终校读 SHA256 | 最终 Git blob | UTF-8 字节 / LF |
| --- | --- | --- | --- | --- |
| input/batch85-resumption.md | 275e0a5890a8b8d08f2ea632934363adc50d9cb64f528e6feb4b5507fdc264dd | d3e9bc8752dfb1f9415841efd855a616c01c4b007f218088088843fae42fd69a | 66d49ade8f66497dce32ec2d72259881b1008845 | 18234 / 208 |
| input/batch85-late-peer-audit.md | 962081ace75521758a80c679e5f3c64e1db17b4b7b0a03d0c3eeef75c36943a9 | 962081ace75521758a80c679e5f3c64e1db17b4b7b0a03d0c3eeef75c36943a9 | 053efca6327835b4ce11cb9534cee0899b68cd0a | 3230 / 26 |
| output/batch85-report.md | 81d564fd4bf57c1d91f5c232fb375e49a1dbf208ced006911661f9e69c845590 | 95387306a891f0bc7ed332a4dfe28775c2b481ddfeb914318371c9032ab94c34 | 3b1586a39fd9c93f5d1faa2f1bd1b4268b7de25c | 7548 / 105 |

本轮额外核对材料只包括：冻结 HLE 的原实验/假设段（LF1–155）与临界序列结论段（LF345–402）；CED 中定义及同一 H/IP-H 续接条件的检索行；已存 current-frontier 与 global-frontier intake 全文；boundary-frontier intake 的结果概览、后部相关段和完整 Reading record。一次较长 boundary intake 显示被截断，中段不据此宣称本轮全读。BMQ 的比较使用本校读者先前完整审阅并绑定的 v3 结论，未重读全祖先。未重新抓取晚期 SX/STA/LFR 主稿；late-peer-audit 自己明确限定为当前 ENTRY 段落层面的 statement intake。

## 初读发现的三类漏项及实际改正

1. **HLE 条件压缩遗漏，已改正。** 初版中文报告只写“同一缺口趋零序列”和初始 Lp，未显式写出同一 H/IP-H 家族、固定 1<p<2 下的统一 B_p、原 CR 阈值 Lambda_n=delta_n^(-theta) 及 0<theta<1。最终中文报告 HLE 首段已全部列明，并继续把 n_A>=n_0>0 作为额外前提。resumption 原已保留 H/IP-H、固定 p、统一 B_p 和 n_A 前提；其阈值句所漏的 0<theta<1 也已补齐。没有把覆盖任意坏尺度当作结论。

2. **BMQ 固定放大倍数遗漏，已改正。** 初版中文报告只有 cR 和 O_c，未显式限定 c 为固定且充分大。最终 BMQ 首段已写明“固定一个充分大的 c”，并明确常数依赖该固定 c、不对增长的 c_R 作一致断言。既有原始 SQ 尺度及无需缺口趋零的范围均继续保留。

3. **BMQ 全支持成本上界 B 未定义，已改正。** 初版中文报告在使用 exp(-L)>=exp(-B) 前没有定义 B，也未区分分离根集合上的 L<=J 与全支持上的 L<=B。最终成本域段明确限定实际 L 的正概率根集合支持，给出分离情形 L<=J、全支持 L<=B，并把 B 定义为 J 加 beta_c 乘以直接连到盒外的根集合边数。因而“上界方法失效”没有变成全支持 L<=J 的误述。

这些都是报告层面的遗漏及 root 随后完成的文字修订，不是新的主稿数学纠错；两份冻结主稿原有的真实纠错历史继续按各自审阅记录保存。

## 指定范围的最终结果

在以上最终对象上，没有剩余的具体范围误述或漏项需要报告。

HLE 保留同一原始 P/Q/Gamma 记录、同一 H/IP-H 缺口趋零族、统一初始矩条件及正上穿质量前提；结论仍是晚期弱源查询的标准化二次条件 parity 信息量，不是未标准化平方差、合法残余自旋能量、Binder 下界或非高斯场极限。无速率的 m_n 与“未覆盖所有坏尺度”的限定仍在。

BMQ 保留原始 SQ、固定 c、真实有限自由根质量偏置 W_R/chi^f 及原全格点 G 下界的来源范围。它只排除指定 FBR17 确定性乘积和给出固定有界正分位数/正 Laplace 下界的路线；exp(-L)>=exp(-B) 的方向、实际 L 及真实约束问题仍未解决的边界均正确。

混合矩的接续在两份主体报告中都限定为指定场律极限已存在后由配对界/统一可积性推出；没有将固定纯幂全场收敛宣布解决，也没有另列一个重复的 moment 紧性缺口。

各 unit 的汇总表明确是现有结论及实际读取深度的归纳，不是各单位全部祖先的新完整审阅。全读 B15、轴向谱说明等特定证明，与 status/ENTRY 层面的单位 2、3.3.7、3.3.9 及晚期 SX/STA/LFR 报告区分保留。late-peer-audit 没有把晚期语句提升为冻结 HLE/BMQ 的前提或新 PASS 票。本校读不代替发布前的远端鲜头核对、原字节复制及读回回执。
