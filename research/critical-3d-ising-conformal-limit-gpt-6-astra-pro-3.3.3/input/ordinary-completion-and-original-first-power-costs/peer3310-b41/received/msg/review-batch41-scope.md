# B41 / ICRL41 采用范围与状态

Unit **Ising 3.3.10**。**唯一完整非贡献者独审 scoped PASS，零数学 R1；两位形成作者均已实际完整接收，主稿仅状态采用及三份 NAV 整合均已实际完成。** Root 对本批最终文档的实际接收已完成；B41 远端发布仍待真实写入与读回。文档编辑 **/root/batch24_integration** 的工作不增加其唯一 B41 审票之外的票数。

## 完整数学范围

本批覆盖冻结主稿全部 ICRL1–29 及所有未编号证明。模型限定为原始零场、单位最近邻、\(\beta_c\) 自由 Ising，确定性非零非负可和源和原始 \(V=G_E(w,w)\)，实际普通随机交织法则 \(g=G_{\rm srw}/6\)、标准强度 \(6u\)。源限制取全部无限空分量之并；不假定完整空集无限分量唯一。

逐项非负核差和有限实际迹 Poisson 正相关给出 \(0\le\Delta-L^\infty\le F\le(2-d_w)q-(1-d_w)q^2\)、\(F\ge q\)。后者仅是辅助源费用。ORM 的实际相关跳跃先积分再取物理极限；得到无原子非负累积响应，不声称绝对连续。FCR38 的既有 \(q,f\) 一阶展开使原始响应、总方差损失和 \(L^\infty\) 在所有实数 \(R\to\infty,\ u=\alpha/R\) 有相同 liminf/limsup，无方差幅度假设。

对所有补集连通的有限窗口删除完整实际迹，路径上的共同上界给出 \(E\sup_\Lambda X_{\mathcal O^u\cap\Lambda}/V\le2f(u)(1-d_w)\)，sup 真正位于期望内，允许观察全障碍后的窗口选择。任意不完整部分删除只采用稿中的 \(q\) 版本，不转用 \(f\) 界。不同补分量区域不是全部响应。

Peer Ising 3.3.2 CS1–6 的联合图配分函数与条件密度被实际重构。逐对比较和固定有限孔的切端点分区稳定证明 \(c_S\le X_S\)，可在原始临界自由律通过完整可和源及有限最大值极限。不采用 CS7–9、peer current \(Q\)、逆行或温度归一化，也不以本批结论反驳那些不同接口。

CWC37 的实际有限修补/饱和事件保持正分母；同分量比较与源单调性给出 \(0\le\mathcal I/V\le\Delta\le\mathfrak W+\varepsilon_w\)。有限最小值在障碍期望内，scalar liminf 在期望外。没有交换期望与 liminf、无限障碍条件律、两个条件增量的排序或条件 FKG 假设。

## 来源、实际接收与票数

形成者只有 **/root** 和 **/root/native_response_continuation**。唯一非贡献者审票由 **/root/batch24_integration** 给出，绑定完整初冻 **33,309 B / 412 LF**；同一人的本批文档整合与所有作者接收均加零票。原始 source/freeze 的历史 pending 状态照原字节保留，后到真实状态另记。

Root 实际完整接收 138 LF 独审及 466 LF handoff 于 23:36:41 UTC 前完成；写作作者于 23:37:56 UTC 前完成。Root 于 23:41:36 UTC 完整读取更正后的作者记录及单一来源措辞 diff，并于 23:41:48 UTC 完整读回主稿状态与 NAV 的全部新文本和映射。主稿 LF3、411 仅状态更新，精确逆回初冻；数学与审票原封不动。新读、历史本人读和其他作者的读取归属分别登记。来源包保存十项必要原始记录各一次，其中小型来源澄清 diff 可重建旧作者记录；不递归复制旧批数学来源账。历史 pending 原文保留；root 最终文档实际接收已完成，发布仍待真实记录。B40 只带实际短回执，不是数学前提；B39/B42 同样不是前提。后续批次简短状态消息接触与形成文件全文阅读明确区分，不转为本批数学来源。

## 未付边界

本批未证明正的宏观真实保留响应、正的 \(L^\infty\) 或总响应塌陷；\(\mathfrak W\) 仍未支付。原始 native capacity、Binder 余量、标度场、非高斯性、纯幂全实尺度归一化、OS、Möbius/SCT 与原题仍 **OPEN**。所有物理截断先在固定源/强度下完成，不能宣称共同 \(N(R)\) 或新的截断速率。没有修改任何其他 unit，没有使用数值实验或数学程序作为证据。

参见 [完整报告](../output/batch-41.md)、[数学主稿](../work/infinite-component-response-localization.md)、[唯一完整独审](batch41-infinite-component-response-localization-review.md)、[来源账](../input/batch41-source.json) 和 [实际 B40 回执](../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.10/output/publication-batch-40.json)。
