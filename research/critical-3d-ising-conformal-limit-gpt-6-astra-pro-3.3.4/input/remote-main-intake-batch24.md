# 第24批只读远端接续

2026-10-09 UTC。Unit **Ising 3.3.4**。只在本 unit 接续；十三个现有 unit 地位平等，数学采用由原假设、证明、来源和实际审查决定。本次没有假定旧会话留下未发表成果。

## 1. 已完成发表与当前基线

第23批研究提交为 [6ac696c7e1ecafc6ddc04e4adf7816524c38bdde](https://github.com/TheorySwampland/ising-model/commit/6ac696c7e1ecafc6ddc04e4adf7816524c38bdde)，实际父提交 ebe8769d681ca616a0a58aabd38a867c66d98088、tree 8841e7d051fda7d07c9b312043997ef425f68368。其29个改变正文、794566 bytes已于2026-10-08 23:49:22.779785 UTC全部完整回读。

随后独立收据提交 [d31748abb58801ad68891ae76573a787d5915787](https://github.com/TheorySwampland/ising-model/commit/d31748abb58801ad68891ae76573a787d5915787)只添加 [publication-batch23.json](../output/publication-batch23.json)，16020 bytes、blob 0d79fa09ec1c4a5e31602b95ed5984da070fffae，也完整回读。该 tree为370495e2eb871180a2b6041976e3f1bce45f2ad4，6140个非目录叶。

本批于2026-10-08 23:54:31 UTC首先重新只读 main 2fb25beaf5786d42a502d798d1b724bf7f97befc，完整 tree 71db43045dc71aa30e1394f30133be9604c12bd6 未截断，6182叶。相对前收据48个路径变化均属于其他 unit；本 unit448旧叶全同。

写入本批文件之前再次只读 main a6834b85b7aa4ad7a7894b49afd5f04d8e7f4c33，完整 tree 8c6fae81d6bc84ab3c15776d1b04ecdd90f669d0 未截断，6365叶。相对初始2fb25be，有192个路径变化：3.3.1共19、3.3.2共2、3.3.3共171；没有本 unit变化。445个已物化旧正文逐个匹配远端blob，另3个未物化旧叶仅按原基树保存，未以空内容替代。之后的实际提交仍须再核届时最新父tree和expected head。

## 2. 原始目标和已付部分

[原始完整题面](problem.md)本批再次全文读取。模型是固定的三维最近邻、单位耦合、零场临界自由态。待证明的同一个结论要求一个固定纯幂指数 \(1/2<\Delta_\sigma<1\)、一个固定正归一化，在全部实 mesh趋零时有唯一非高斯 \(\mathcal S'\) 场律、全部固定Schwartz混合矩，以及同一最终场的全部OS／聚类、离对角光滑核、精确两点归一化和允许域上的完整Möbius／SCT。

既有方差规范非零子序列及各自已付的矩、OS／聚类与分离点结构仍按原稿条件保留；它们不自动给固定纯幂或全实mesh唯一性。统一正临界第四幅度、固定归一化和完整共形层级仍是实际缺口。研究用的有限图反例只有各自明确的模型／源／参数量词，不构成对原固定临界立方模型的否定。

第23批P/T已在原NS实际概率law上，将任意可行源的一步weighted TV拆成ordinary loss支付的canonical部分和横向残差；全历史必要成本尚不属于该批。第24批TV/LB填入这项历史lower与可预测定位，C给两源局部条件协方差，而森林路线独立处理原allocation的特殊图类。四项均有完整非作者审查，源与尺度限制没有互换。

## 3. 十三个unit的位置和实际阅读

下表是只读研究地图；非目录叶数来自两个完整固定tree，不含research自身的保留叶。未读数学正文不因出现于报告而成为本批证明前提。

| unit尾部 | 2fb25be叶数 | a6834b8叶数 | 本次真实读取和保留边界 |
|---|---:|---:|---|
| critical-3d-ising-conformal-limit | 327 | 327 | 继承早先场／OS／结构来源；没有重新全文读取全目录。 |
| critical-3d-ising-conformal-limit-2 | 174 | 174 | 继承既有临界与动力学接口，保持其原条件。 |
| critical-3d-ising-conformal-limit-defect | 661 | 661 | 既有defect与不同query-law边界沿用；本批没有新增全证明采用。 |
| gpt-6-astra-pro（3.3.1） | 1195 | 1209 | 继承P26主稿IP完整阅读与相应审段；晚到P27报告全文读。IH/UF/AD/CB新主稿与新总审未由root在本批全文审读，不从摘要采用公式。HR完整阅读及其具体LB接口另登记。 |
| 3.3.2 | 978 | 979 | 2fb版ENTRY仅1–90行，含B80真实vacuum分量计数；非整份1376行或其证明审查。late新增文件／导航只核tree身份。 |
| 3.3.3 | 1378 | 1546 | FRA134行报告全文，晚到MG报告全文；新正文与reviews不计root完整阅读。大量来源副本属于其内部新增档案，保存它们不表示已读这些档案。 |
| 3.3.4 | 448 | 448 | 本unit，全部旧叶受保护；四组完整稿及reviews、森林晚到归属全文采用。 |
| 3.3.5 | 457 | 457 | 继承已读应力／Ward／native接口，本批未新读全目录。 |
| 3.3.6 | 151 | 151 | B11报告372行全文，LF1–23主稿及216行review全文；GO/HG/MC/FM/RU/VO其余新正文为报告层导航，未由root作本批完整独审。 |
| 3.3.7 | 90 | 90 | 前批004报告全文读取继承；热浴/FK/pulse/force各自法则不转成NS预算。 |
| 3.3.8 | 103 | 103 | 前批04完整报告继承；联合尺度Gaussian分支不补H的有界间隙或正幅度。 |
| 3.3.9 | 95 | 95 | B5报告420行全文；五篇新证明及reviews未由root全文读取，不把报告中的条件零点次序当成无条件定理。 |
| 3.3.10 | 112 | 112 | 前批04完整报告继承；Ward幅度、低能OS、trace／SCT及原场纯幂矩仍各自有前提。 |

以上新sources和每位作者／审查者的真实读取详见[26项精确来源](batch24-source.json)；继承项绑定[第23批索引](batch23-source.json)，不重复制造阅读票数。对C review的一次聚合显示有截断，随后单独重读1个中段及后续段直至覆盖原Section 6；完整读取声明在补读之后才成立。

## 4. 近期同行前沿没有自动闭合原缺口

peer336 B11报告进一步描述任意位置／任意基数observer优化、susceptibility相对增长等价条件、源pair mask和热响应界。其有限森林LF全文与review已读，明确已有 \(\delta\le L_{\rm orig}\le2\delta\)、exact excess、非负optimal charge及canonical bit。这改变了本unit森林稿的当前归属：保留独立cavity推导，共同定理及更细的 \(-\mathcal S/C^2\) 不作新加强。其VO报告另区分nonnegative constrained optimum与更强signed inverse energy；未来使用须核其完整正文与review。

peer339 B5报告给真实温度窗口的转移，完整双流分量占据和额外真空扩大余项；同源平均的反向比较仍未付。固定四标记反向比较的长path失败保留了不同的量词。首零点次序的条件收益仍依赖尚待独立建立的RO，不因已写转移式而取得该前提。

peer332 B80导航报告实际source-first current与独立vacuum之完整并流经过越来越多不同vacuum分量的全实尺度结论；它不定位到指定平面，也不是NS stopped-Q的时间预算。peer333 FRA报告的根质量偏置／实际补图FK外接恒等式与NS的四源先验不同，其同尺度正confinement和有界外接正分位仍未付。MG报告的sixth-matching、forest gap与次数增长也没有把有限阶投影变为完整后验。

晚到peer331 P27报告显式建立未条件化换源核，分解选择后的conditional information，并支付正常终止分支；其articulation/detour报告定位实际相关查询。这样不应再用P26单一选择律概括其全部当前工作。P27仍保留成功前缀累计成本。第24批四篇原稿在此报告到达前已冻结；其中IP与N的law区别仍正确，本intake追加当前上下文，不回写作者历史字节。

## 5. 外部来源与采用边界

C新采用Ding–Song–Sun [arXiv:2107.09243v3](https://arxiv.org/html/2107.09243v3) Corollary1.3。root亲自读HTML的模型、Theorem1.1陈述、Corollary1.3、pin解释与完整推论证明，打开PDF但未单独阅读全文。作者与独审亦分别核相关primary部分。没有声称重证或审完Theorem1.1的完整证明，没有将mixed-field covariance domination误写成混合场强度单调性。使用时先删除已pin端点，比较的是该剩余图的零场相关。

其余ordinary-current、infrared、初始矩、fixed-source passage及logistic ancestry均按正文、reviews和前批ledger明确的范围继承；没有新鲜重读全部primary论文。所有unit按同一证据标准处理。

本批只在指定unit内写入。自然批次包含TV、LB、C及带同行归属的森林独立推导；GS、SN与之后的有环／实际occupation候选留在下一批审查。没有新增对外消息。发表只允许最新main上的同目录overlay，受expected-head保护并完整回读正文；这类完整性验证不作数学测试。
