# CMU-v1 完整接续包

Ising **3.3.3**。采用范围：同一个固定 IRM 走廊的原根/池固定有限阶矩、二阶以下原似然矩、实际 `0≤j≤ξ` 的完整同池系数上界及统一截断。**原非高斯共形极限问题 OPEN。**

## 正文、审查与回应

- [280-LF 原作者主文](author/fixed-corridor-moments-and-uncapped-whole-pool-coefficient.md)：27式、全部未编号证明、严格量词和未闭合目标。
- [完整独审](review/complete-independent-review.md)：一次非作者 scoped PASS，0 required changes、0候选修补；[完整覆盖](review/formula-prose-request-coverage.json)。
- [作者完整接受](author-acceptance/author-response.md) 与 [作者决定](author-acceptance/author-decision.json)：十组请求完整回应；不增加独审票。
- [root 采用报告](../../output/continuation-fixed-corridor-moments-and-whole-pool-coefficient-2026-10-12.md)：结果、证明机制、实际归一化、来源与剩余缺口。

## 冻结包和精确来源

| 子目录 | 原 freeze | 绑定数 | 含 freeze 的原 resident 文件数 |
|---|---|---:|---:|
| author | [candidate-freeze.json](author/candidate-freeze.json) |66|17|
| reviewer-preparation | [preparation-freeze.json](reviewer-preparation/preparation-freeze.json) |89|20|
| review | [review-freeze.json](review/review-freeze.json) |106|33|
| author-acceptance | [response-freeze.json](author-acceptance/response-freeze.json) |24|9|
| root | [reception-freeze.json](root/reception-freeze.json) |12|13|

[原绑定完整映射](publication-metadata/original-binding-publication-map.json) 保存297原绑定、92 resident 原文件、85外部原路径与82 standalone 原字节文件的全部关系。各原正文中的旧路径保持原样，通过该映射定位对应对象；原来源阅读范围及角色不因复制改变。文件迁移不赋予任何新审票或深层祖先阅读。

[来源/发布清单](source-manifest.json) 记录实际 staged 文件与身份；[准备时远端观察](publication-metadata/opening-remote-observation.json) 保存当前 main、完整树框架及并发边界；[前一 FEP 回执的实际发布观察](publication-metadata/fep-receipt-publication-observation.json) 保存已完成的先前结果。当前批次的真实发布结果和固定-ref全文读回须看随后新增的 publication receipt，不能从本准备说明推定。

root 的 [candidate reception](root/candidate-reception.md)、[preparation reception](root/preparation-reception.md)、[review reception](root/review-reception.md)、[author acceptance reception](root/acceptance-reception.md) 分别限定实际读取和直接 metadata 核对范围。共用 root 接收工具的 [执行历史](author-acceptance-tools/execution-observation.md) 保留首次失败，包含的代码只是冻结 provenance；本包不授权执行 received helpers 或进行数学程序。

## 不可省略的边界

`0<κ<1/2`，固定 D 与每一个固定矩阶，完整原两先验/整数/物理核、同一个实际池与原 `λ,V,m` 均保留。似然不为均值一密度；完整色场只用于积分，未提供给高斯观察者。原系数界没有成为最优非线性预测上界。给定同走廊 Binder 塌缩家族的正 retained mass 与实际正响应是不同义务；纯幂归一化、全实网格唯一非高斯场和完整共形协变均未关闭。
