# 发布前 clock 单文件范围复核

2026-10-08 UTC；审查者 accepted_geometry。**结论：AD26–AD32 不受本次 clock 主稿变更影响，无需修改冻结稿或独审。**

## 1. 精确旧、新对象

| 版本 | ref | Git blob | bytes / lines |
|---|---|---|---|
| [旧主稿](https://github.com/TheorySwampland/ising-model/blob/c371505fb782c56d8dc9994101c4b30b297c3179/research/critical-3d-ising-conformal-limit-defect/work/clock-response-comparison.md) | c371505fb782c56d8dc9994101c4b30b297c3179 | 9723822cca408fca9eafbe7fdb6c74b694b507fd | 15962 / 435 |
| [新主稿](https://github.com/TheorySwampland/ising-model/blob/29b0c25b8764898bb24a2923ecec48dee1841edc/research/critical-3d-ising-conformal-limit-defect/work/clock-response-comparison.md) | 29b0c25b8764898bb24a2923ecec48dee1841edc | bc45e429e9c58bc83101da90fa2d9daabdf01cb0 | 16789 / 437 |

旧 SHA256：3197fd13671ffe47b3a1406908d58d31d6adac6970fc000e10fa246eba732381。新 SHA256：761a4ae8d1191e01a89db2af6b50648f7e2c237f92679e0092437404b95d3db4。

旧字节来自本支线此前完整读过的 AD 来源缓存，再次计算 blob 并与 c371 的完整 tree 核对。新主稿经 GitHub plugin 按 29b0 固定 ref 完整取得，实际计算 blob 与返回的 SHA 一致；本支线未自行取得 29b0 的完整 tree，不声称完成全仓变更审计。

## 2. 完整差分

只有一个插入操作：在旧第 424 行后插入新第 425–426 行。一个是后续成果导航段，一个是空行；没有删除或替换。

```diff
--- c371505fb782c56d8dc9994101c4b30b297c3179/research/critical-3d-ising-conformal-limit-defect/work/clock-response-comparison.md
+++ 29b0c25b8764898bb24a2923ecec48dee1841edc/research/critical-3d-ising-conformal-limit-defect/work/clock-response-comparison.md
@@ -422,6 +422,8 @@
 
 At the homogeneous critical reference, the constants in (19)–(20) depend only on the fixed derivative order and \(\beta_c\). They give no summation control over the positions of the extra response edges, since those positions enter these estimates only through their local coupling constants. They do not establish a third derivative or analyticity of an infinite line pressure.
 
+Subsequent estimates add spatial information with different scopes. The [positive three-energy theorem](spatial-energy-response.md) gives the sharp sum of eight three-propagator cycles and its absolute row summability at nonnegative backgrounds; its signed multicyclic extension remains open. The [signed line-continuity theorem](line-response-continuity.md) instead combines the order-one local bound above with symmetry of the third cumulant and the original covariance decay to obtain a logarithmic Lipschitz operator modulus. The [four-charge flow theorem](four-charge-flow.md) supplies an active-source-edge probability in the positive fourth-deficit derivative bound and passes that event to an actual critical internal-flow law. None of these statements establishes unrestricted three-dimensional response summability.
+
 ## Critical passage and scope
 
 For fixed finite source weights, a fixed finite response edge set, and a fixed finite deletion window, every spin response above is a function of finitely many spin moments and bounded local tilt factors. The [canonical critical convergence](thermodynamic-limit.md) therefore passes the undivided spin-response identities and inequalities to the infinite cubic model and its admissible signed coupling fields. Derivatives there are defined by the analytic local tilt, whose explicit moment formula agrees with the finite-volume derivative; no infinite partition function is differentiated. Equation (11) is stated for the finite-volume normalized current law; no identification with an infinite-volume all-connected conditioning is required or asserted.
```

该段分别指向 positive three-energy、signed line-continuity 和 four-charge flow 工作，并声明各自范围。**本次没有打开或采用这三个目标文件中的新结论。** 本次判断来自实际完整字节差分，与提交标题无关。

机械核对进一步确认：从新文件删去这个插入段，逐字节精确恢复整个旧文件；所有带标签的 (1)–(27) display blocks 完全相同；完整 Deletion response 节、其背景和退化分支说明，以及 Critical passage and scope 至 Review 的全部字节也相同。

## 3. AD26–AD32 的采用链回读

| AD 段 | 使用的有限输入及回读结果 |
|---|---|
| AD26 | clock (12)：归一化二态倾斜中 raw moments 仿射，四阶缺陷二次；保留全部连通减项。字节未变。 |
| AD27 | clock (13)：反号坐标为 -R、删除为 -p，gamma=p/R，正边下 0&lt;gamma≤1/2。字节未变。 |
| AD28 | clock (2)、(15)：规范化 signed 比较给 Q_flip≤Q；把两次实际删除增量代入精确消元式。字节未变。 |
| AD29–AD30 | 沿各步真实耗尽背景应用 AD28 后望远镜相加；同源三个配对相同产生 1/3。clock (18) 的“逐步背景”限定未变；AD 使用 actual deletion increments，未替换成原背景的 flip responses。 |
| AD31–AD32 | 删除顶点全部邻边但保留孤立 spins，终点方差增加 sum(w²)、四阶缺陷增加 2 sum(w⁴)；这来自独立零场孤立 spins 的累积量，插入的导航段不参与证明。 |

再次直接核算最关键的 AD28：若 dC=gamma Delta^-C，则 clock (15) 的平方项变为 (1-gamma)/gamma 乘三个配对的 dC dC 之和。gamma≤1/2 使该系数至少为一，规范化比较使另一项非负。这个推导只使用原有限 signed comparison 和精确 tilt；不依赖新增的空间响应、内部 flow 或任何 general-order cumulant 断言。

当 J_e=0 时，不定义 R 的商或 gamma，直接使用删除无变化的零不等式。所有源在删除链中固定，每步背景仍非负；同源终点的对角孤立项没有遗漏。没有从该检查得到新的空间 occupation、统一正幅度或无限 all-connected conditioning 识别。

## 4. 实际读取与冻结状态

旧稿此前在 AD 作者任务中已完整读取；本次重读其第 1–190 行及第 309 行至 EOF，重新逐段比对中间删除节。新稿本次完整读取，包括唯一新增段，删除节另行回读。AD 本稿第 289–392 行亦重新读取；新旧全量差分及全部 (1)–(27) 公式块比较已经完成。

完整较高阶段本次作为差分上下文读取；本次不对新增导航所链接的定理作独立认证。signed-energy-product 及两个既有 reviews 的“未变”消息来自 root，本次不重复拉取，也不把该消息作为新的数学证明。

四份冻结 AD 文件的 blob 仍分别是 f66f5253fe3a6f853c8687a4d484deca40645d82、aca1a04f0dd4e5cf601b428d59526d48c439a53a、cbedbd0a08c5216ddc3b0a273826e78aca85120a、ba3d637d24753c6d72483823b0dbcc620d05a5f8。脚本只读取这些文件；没有修改 repository、主稿、source 或 reviews。

本次仅运行字节、差分、公式块和冻结指纹核对；没有重新执行有限枚举。机器可读记录为 late-clock-scope.json。
