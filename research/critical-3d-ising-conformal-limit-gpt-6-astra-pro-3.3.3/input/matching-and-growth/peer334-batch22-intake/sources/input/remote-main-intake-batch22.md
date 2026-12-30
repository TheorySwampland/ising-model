# 第二十二批只读接续：原目标、并发状态与来源修正

2026-10-08 UTC（北京时间 2026-10-09）。Unit 保持 **Ising 3.3.4**。接续 Owner 的继续推进指令，工作仍只写本 unit。旧会话的空正文结束不被当作任何未发表成果；接续基点是上一批实际发布及完整回读。

## 1. 开始时先核对远端

第二十一批数学提交为 e8976f96589cc0e1b0c1a08493aaf17ca8022faf，实际收据提交为 ce8a234db67983e3407ae4cd3a47b76c571f28b7；21 个数学批次变更文件和收据都已经从各自固定提交完整取回并比较原字节。第二十一批首次 prepared commit 的 ref 更新错误和随后在新实际 parent 上重建的经过，保留在其 [真实发布收据](../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/output/publication-batch21.json)，没有把失败响应推断为成功。

第二十二批先只读取得 main ref、其对应 commit 及真实 recursive tree：

- main：3a3508a4335e81173eb42b3517cce6b2e4fddad2；
- commit time：2026-10-08T22:22:29Z；
- actual tree：6eac18262bf57f0fddcd11dc8c8d52ff0ca294d4；
- recursive tree 未截断，共 5760 个非目录叶；
- 本 unit 全部 **407 个旧叶**与第二十一批实际收据完全一致；
- 本地 404 个已物化旧文件逐 blob 相同；另外 3 个未物化旧叶继续继承远端 tree，不当作删除；
- 相对该收据，其他目录只有 3.3.6 的 25 个变化路径：20 个新增、5 个已有叶修改。

完成新稿审读后的只读 preflight 仍为同一个 main 和 tree。发布时仍须取得当时的实际 main，以最新完整 base tree 保存其他 unit 的所有叶；本 intake 的快照不会替代最终 expected-head 检查。根 AGENTS.md 已完整只读核对，研究任务不读 AGENTS2.md，不改仓库规则，Python 使用 uv。

## 2. 各现有 unit 的同级差分核对

完整原始接续的逐 unit 目标与成果审读见 [第二十批全 unit 核查](../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/input/remote-main-unit-audit-batch20.md)，后续准确采用边界见 [第二十一批 intake](../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/input/remote-main-intake-batch21.md) 及其发布前补读。没有将本轮未重读的全部旧证明说成重新完成全文审查。

| 现有 unit 目录简称 | 上批收据叶数 | 本次 main 叶数 | 本次差分路径 | 此次处理 |
|---|---:|---:|---:|---|
| plain：critical-3d-ising-conformal-limit | 327 | 327 | 0 | 原实际 susceptibility 等结果按既有证据采用 |
| -2 | 174 | 174 | 0 | 原 Schur／source-filtering 等范围保留 |
| -defect | 661 | 661 | 0 | native 为 N 去重全文读两篇 entropy 主稿；其 cooling 预算不转入当前法则 |
| gpt-6-astra-pro，即 3.3.1 | 1157 | 1157 | 0 | 新全文补读 ME 及完整 P23 审稿；明确纠正旧 SL 基础机制归属 |
| 3.3.2 | 955 | 955 | 0 | 已采用的端点／signed-probe 等范围保留 |
| 3.3.3 | 1207 | 1207 | 0 | SF 主稿及完整独审全文读取，用于真实有限细分机制及原 variance-ratio theorem |
| **3.3.4** | **407** | **407** | **0** | 唯一写入目录；原数学与回执全部保留 |
| 3.3.5 | 457 | 457 | 0 | 既有 ES source-sector 机制保留 |
| 3.3.6 | 94 | 114 | 25 | 根全文读 batch09 报告；GA 按贡献者实际范围读；新层级证明不因摘要自动采用 |
| 3.3.7 | 64 | 64 | 0 | 根全文读 batch003 报告；G 作者全文读 MC／CS 及两个 review，另核先行发表 commit |
| 3.3.8 | 81 | 81 | 0 | 上批发布前补读的报告边界保留 |
| 3.3.9 | 59 | 59 | 0 | 上批发布前补读的报告边界保留 |
| 3.3.10 | 84 | 84 | 0 | 上批发布前补读的报告边界保留 |

目录大小、提交时间和 unit 名字都不决定证明地位。来源判断依真实 law、假设、公式、完整证明与实际独审；时间仅用于说明此次归属修正发现的顺序。

## 3. 原题和已经取得的结构

完整固定题面 problem.md 本轮重新全文读过。需证明指定 \(\mathbb Z^3\) 最近邻、零场、临界自由极限态存在固定 \(c>0\) 与 \(\Delta_\sigma\in(1/2,1)\)，使
\[
 \Phi_a(f)=c\,a^{3-\Delta_\sigma}\sum_{x\in\mathbb Z^3}\sigma_xf(ax)
\]
沿全部实 \(a\downarrow0\)、不抽子列地收敛到同一非零非 Gaussian 随机温和分布；全部 Schwartz 混合矩同时收敛，并满足题面 scalar OS／聚类、分离点光滑性、二点精确纯幂归一及包含 SCT 的完整允许 Möbius 协变。或者给出针对这一确切联合命题的严格否定。

既有实际方差规范的非零子序列场、全矩传递、反射／欧氏结构、聚类和分离点解析性按原证明继续保留。一般 finite source-Harnack／corner 符号、实际 fixed-source current coloring 接口亦保留已付状态。本次没有将这些重新列为未知。

仍缺的是实际 critical Gaussian 源的统一正四阶幅度，固定纯幂及其非零振幅，全实 mesh 的唯一场律，以及原场完整共形协变。任意有限图上的 complete recovery 反例只是判定一类研究路线的边界，不是原题的严格否定。

## 4. ME 补读产生的明确来源纠正

根和 native 均完整读取固定 dcf15c53ab9b5da2c509c1e71ac56d37c896b5ef 的 ME 主稿及完整 P23 审稿，原字节与该树核准。ME 已先证明
\[
 K_{\rm marks}\le\Xi,\quad
 \Xi=\pi_{ax}\pi_{by}+\pi_{ay}\pi_{bx},\quad
 (\Xi-K_{\rm marks})(1)=2\delta-l\in[\delta,2\delta],
\]
以及 normalized TV 不超过 \(\delta\)。ME17 已包含固定四元组的 first-kill cancellation，ME19–ME23 已有 full Gaussian 标记尾部和原 pair／target pair 近碰预算。

因此第二十一批报告 B21.2 前“真正的新原律连接是”、旧 SL root 审稿对该身份的“main new physical point”等措辞，需要按 [追加来源补记](source-prior-attribution-supplement-batch21.md) 收窄。原 SL 的公式仍正确，其新的内容限定为既有 prior-moment、first-separation 与同记录晚期约束的组合等。旧正文、review、manifest 均保持原字节。补记还有由 ME＋相同 H 包络推出的 \(3/2\) 近碰端点，由 [新独审](../work/review-source-prior-attribution-supplement-batch22.md) 单独核准。

该补读没有打开或运行 ME 的 checker。根此前 P23 review 聚合显示中被截断的 FI 部分，本轮以完整分段读取修复；没有把单纯 hash 核准当作全文阅读。

## 5. SF 与同窗口 MC／CS 的准确采用

SF 与其完整 review 在固定 08c9a2bfb9d68af4985323a87780c2e4225a1098 的 blobs 分别为 1dd4bd7c9ec30095da6f857bcedc54064ed7a26a、06d7e062cfb6d544105f38871b00838f8bbbc47c。根、scale、response 均完整读过。其原 source-spin 边缘保持、私有边路径细分、实际 q 常色路径与 agreement-FK 的 finite-state 极限是 G 的关键既有接口；R 另采用其 fixed-\(\beta\) 有限 common-mode variance-ratio 反例。旧 SF checker 未由本批重新打开或运行；已有 reviewer 的重放保持原出处。

G 在作者冻结后发现 3.3.7 已发表相同精确 coupling/window。作者随后完整读取 MC、CS 及其各自完整 review，并在先行 publication commit 7748a22fddd5b49ce5d45ba91031aa1125e97a49 重新取得两个 main，其完整字节与本次 intake 相同。该 commit 返回的 created_at 为 2026-10-08T22:15:24Z。

相同 \(J_{ij}=(1-N^{-\alpha})/N,\ 1/3<\alpha<1/2\) 的 Gaussian all-moment 结论、ordinary-FK giant、compact-band 反证统一化和 spin-moment UI 机制均须归功已有并行先行稿。MC 还给了更强的 fourth first correction。G 的 Hubbard 展示是独立再推导，不构成共享结果首次证明。

G 保留的新扩展范围是实际两 replica 的四 cell 与 Q 控制、两色 giant 平方比观察、原 hidden-sign source weighting 下 payoff 趋于 \(1/2\)，以及结合 SF 的 finite physical q-only 实现。[G 归属补记](curie-weiss-giant-attribution-batch22.md) 与 G 主稿、完整非作者审稿一起采用。根全文读了该补记与 G review，不把作者读取的全部 MC／CS source bodies 冒充根自己的全文读。

## 6. 3.3.6 新批报告和仍缺的正向预算

根全文读取固定 main 的 output/batch-09.md，blob 6a6f77189b90040ae0a28c413435f85efbdf87c8。报告记录 connected-component reduction、filtering 高阶层级、thermal source tensor、Sylvester 六点符号和低维 aligned logistic 观察等；这些新主稿的全部证明没有仅因读报告而自动采用。

该报告明确保留 weak Gaussian channel 的 positive-time even-response square budget，以及特殊 source-conditioned covariance 的未付符号。其 thermal tensor 中 pairing 与负部分已有支付，剩余正部分仍是具体门槛。本批 G 的 complete nonlinear observer 既不证明也不反驳这些 operator-normalized weak-channel 专属估计。后续研究可沿这些明确的原法则缺口推进；独立的下一批 scratch 探索不混入当前冻结版本。

## 7. 外部原始定理与验证边界

G 唯一新增外部渐近输入为 [Nachmias–Peres, arXiv:math/0610466v2](https://arxiv.org/pdf/math/0610466v2) 的 Theorem 2 最大 ER 分量结论。作者、完整 reviewer 和根都亲自读取所用 theorem/setup；reviewer 另看 PDF 首页截图。没有声称新审整篇证明，没有采用第二大分量结论，也没有虚构 PDF 原字节 hash。

本批 [33 项源索引](batch22-source.json) 分别记录实际阅读者、固定版本、原字节身份和采用深度。N、R、G 和 A 均以解析重构为证据；本批没有新数学 checker，也没有重放旧 checker。文档的身份、链接和树保护核对不作为数学测试次数。

本 intake 本身不宣称原题解决或文件已经推送。数学采用、版本和剩余量词见 [第二十二批报告](../output/batch-22.md)；实际 parent、expected-head 更新、完整树保护和原字节回读只在操作成功后另存收据。
