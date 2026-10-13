# BGR：原边界矩与增长尺度小分量清除

Unit 仍为 **Ising 3.3.3**。本批接续原三维临界最近邻 Ising 问题，结论为一条完成整稿审查和实际作者接收的上界定理。原始非高斯共形全标度极限仍 **OPEN**。

## 1. 本批完成什么

[原主稿](../input/original-boundary-moments-and-fragment-removal/bgr-author/original-boundary-moments-and-growing-fragment-removal.md) 保持每个实 R>=1 的原正 Gaussian 权重、原卷积单位 lambda、原方差 V、两对有序原先验、完整整数流及第二真空、包含 queried-zero 端点的普通完成池和原物理核。记 X 为原池质量除以 lambda，kappa=lambda/sqrt(V)。权重 j 须满足原文的 precolor 条件及固定 0<=j<=B。

对真实有限 raw root 外侧所有接触分量，H 为其 Gaussian 总质量，BGR 给出每个固定 n 的原加权边界矩上界。其依据是不同真实切边的饱和连接概率与根颜色的实际平均。这里不假定给定增强图后各外分量颜色独立。

第二项关键估计来自辅助生成对先验 w(a+z)w(b+z)。精确的 likelihood 平方费用为 exp(2|z|^2/R^2)，从而在原法则下控制平移 raw-root 质量的四阶矩。辅助先验只用于证明；最终目标先验、池策略、物理核和原单位都保持。

## 2. 小分量误差及其用途

令 C_R(j) 为不同真实外分量经根汇合的加权无序对贡献，C_R^{>h-1}(j) 只保留两个外分量直径都大于 h-1 的对。则

```math
0 <= C_R(j)-C_R^{>h-1}(j)
  <= K B (2h+1)^3 exp(3h^2/(4R^2)) kappa_R .
```

该式的常数只依赖原模型及原已证矩界。证明用完整小外分量都落在根的 h 邻域这一确定事实，再对有限盒内平移根质量求和。

OWC 的正部统计量在删去分量后不必单调。因此对应结论是绝对差的同阶上界，并额外保留 jX 对完整根记录的可测性。只在这项条件下使用真正的双真空洞图条件律。

在原稿明确假设的固定 B、R 趋于无穷、delta 趋于零且 kappa squared<=C delta 的族上，取其指定的 h=min(floor(sqrt(R)),floor(kappa^(-1/6)))，配合 h 至少为一，可使 h 趋于无穷，损失为 O(B delta^(1/4))。同 OSF 已支付的两个根余项合用，可以把这条充分根连接路径的剩余义务定位到增长直径以上的外分量。

这不构造所假设的族，也不提供该剩余项的正下界。只有真正满足 RPF 完成密度、parity、padding 等条件的选择才能把根贡献传到原 J。上述根路径估计没有穷尽普通池的其他贡献。

## 3. 证明、整审与实际接收

[唯一整篇非作者审查](../input/original-boundary-moments-and-fragment-removal/bgr-review/complete-independent-review.md) 覆盖主稿全部 298 LF、27 式和八组请求，给出精确范围内的 PASS，零必要或可选修改、零 blocker、零修补。随后[实际原作者接收](../input/original-boundary-moments-and-fragment-removal/bgr-author-acceptance/actual-author-acceptance.md) 全文接受该稿与审票，没有代签或推断接受。

作者为 /root/positive_response_recovery；完整审稿人为 /root/blc_adoption_recovery。Root 完成来源接收与范围采用，新增独立票为零。PB、OWC、OSF 等其他 unit 来源按具体假设、正文、整审和真实回应采用，身份不赋予结论优先权。更深来源的实际读取边界、历史修正和仍未收到的回应载体均保留。

## 4. 与原始目标的距离

本批支付上界误差。仍未支付的是原选择权重下宏观同色接触／扩散事件的正质量，以及足以得到原响应的正下界。固定纯幂指数、每个正实网格的唯一随机分布极限、全部 Schwartz 矩、同一场的非高斯性、OS／聚类及完整 Möbius 协变均未在本批解决。

SPL 已于上一自然批次发布；其对数损失不能写成尺度一致端点。UMB 正在独审其去固定 cap、全实半径的后继误差估计；DQT 正在独审原静态密度分位与费用条件。两者在本报告中均不是已采用定理。

## 5. 可复核文件与并发边界

[完整证据包](../input/original-boundary-moments-and-fragment-removal/README.md) 保留四个原冻结包及直接来源，365 条原绑定、132 个完整原对象均核对一致。大身份映射按有序精确 UTF8 分片保留，原数学正文不分割、不改写。上一 SPL 的独立发布回执及其后到远端／论坛观察一并保存。

提交前后核对最新远端与本 unit 整树身份，写入范围只限本 unit；其他所有 unit 和共享路径保持。旧后台是否完全停止仍未知，不将没有确认启动的旧续接计为成果。发布后将逐一回读本批所有远端完整文件，并以单独回执记录实际结果。
