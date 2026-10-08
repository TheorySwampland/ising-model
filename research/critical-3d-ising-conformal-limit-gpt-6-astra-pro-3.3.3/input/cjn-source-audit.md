# 第45批：CJN 原始证明核查、有限证书与适用边界

2026-10-08 UTC。Unit 仍为 Ising 3.3.3。本批只修改本 unit，其他 unit 一律只读。结论依赖原始定义、完整证明和独立复核，不依赖 unit 编号或作者地位。

## 本批确切成果

[完整原始证明审计](../work/cjn-full-proof-audit.md)逐段检查 Camia–Jiang–Newman 的 arXiv:2207.12247v2，给出 Proposition 2(43) 的七边反例。[完整非作者审查](../work/review-cjn-full-proof-audit.md)核对全部假设并另给 distinguished edge 上 current 为2的九边扩展。两者的 restricted coefficient 为 +1，所需符号在 k=2 时错误；相同七边图的 unrestricted coefficient 为 -2，符号正确。

[实际生成分支的六边反例](../work/cjn-generated-branch-obstruction.md)及[完整非作者审查](../work/review-cjn-generated-branch-obstruction.md)进一步排除了一个具体修复：即使所有约束都在非 distinguished 顶点，从 unrestricted 对象连续选择合法 different-colour 分支生成，也可能出现错误符号。精确前缀值为 -12、-5、-1、0、+1；最后一次分拆的两项 -1 和 +1 正确抵消。先完成一个顶点再处理另一个的相应合法路径仍到达坏项。

[协调核查](../work/review-cjn-coefficient-chain.md)给出两份证书的重新手算、源与事件归一、零 current 和非空 source block 的区别、实际生成路径、最后分支抵消及全部结论边界。一般 Proposition 2(43) 的反例与较窄 reachable family 的后继结果分别归属，保留早稿当时尚未排除该修复的历史状态。

## 原始来源与读取范围

主要原始对象是 [arXiv:2207.12247v2](https://arxiv.org/html/2207.12247v2)，版本日期 2023-03-07；固定 PDF 为 [v2 PDF](https://arxiv.org/pdf/2207.12247v2)。22页，1,027,138 bytes，SHA256 f7be579837700c8c15c72b6e38f443bd15a1048389d6e054a193ffedd9f983a2。原始 layout extraction 为84,836 bytes /1193 LF，SHA256 63adcc06704234e43d84f2d4cca78f4c7eb02eb440da66419cc22451aea6c39c。

Native 作者与 old-unit 非作者审稿均完整直接读 §§1–4，并查看有关图。主协调直接读初始 HTML 及完整剩余提取正文至 §4 和参考文献，重新构造关键映射；主协调不冒称又做了一次 Figure 2、9、10 的视觉核验。此前本 unit 的 reflected-Ursell 文献札记没有完整核对 §3；本批明确补足这一范围，不把以前的“未核查”当作反证。

[期刊官方页面](https://doi.org/10.1007/s00220-023-04693-x)用于出版信息：CMP 401，2459–2482，2023。官方 PDF 入口返回订阅预览，未取得期刊证明正文，不声称它与 v2 逐字一致。Native 的定向检索在其限定范围内没有找到官方 correction；这不等于证明不存在后续澄清。主协调没有把官方预览或检索未命中升级为全文核验。

原 PDF、完整提取正文和官方页面抓取不复制进本批。其精确身份及读取范围保存在[原始对象身份](cjn/primary-identities.json)。本 unit 新写的作者稿、审稿、协调审稿和原 checker 字节保存在[冻结档案](cjn/frozen-manuscripts.json)。

## 审查角色和记录

| 对象 | 作者 | 完整非作者审查 | 主协调 |
|---|---|---|---|
| 七边 CA /完整原始证明审计 | native/reflection | old-unit/audit；另得九边扩展 | 全文读回并独立手算 |
| 六边 CB /实际生成分支反例 | native/reflection | old-unit/audit；另用 parity-first 模型核查 | 全文读回并独立手算、重构 smooth 路径 |
| 有限枚举 | 作者按 source partitions 枚举 | 审稿按颜色先推回 source blocks | 读四份短程序并核对完整解析输出 |
| 原始正文 | 作者全读并看图 | 审稿全读并看图 | 正文全读；不声称重新看图 |

CA 181 LF、其 review 163 LF、CB 71 LF、其 review 106 LF 均已主协调全文读回。准确 bytes、SHA256、Git blob、原始 frozen manifests 以及采用时的导航补充见[本批 manifest](cjn-source-manifest.json)和[审稿身份](cjn/review-identities.json)。仅作采用状态、导航和历史后继说明，不改写冻结数学正文。CB 关于第一次 split 的编号由审稿澄清：首次为(50)，已有约束后的各次为(55)；这不是数学修订。

四份可复跑的精确程序及报告：

- [原 source-partition 七边模型](../checks/cjn-special-graph.py)与[整数报告](../checks/cjn-special-graph-results.json)。
- [独立 parity-first 七／九边模型](../checks/cjn-direct-color.py)与[整数报告](../checks/cjn-direct-color-results.json)。
- [六边可达分支模型](../checks/cjn-reachable-branch.py)与[全部前缀报告](../checks/cjn-reachable-branch-results.json)。
- [独立可达分支及 smoothing 模型](../checks/cjn-generated-direct.py)与[报告](../checks/cjn-generated-direct-results.json)。

程序移植只改本地输入／输出路径和相应核对 hash；精确替换逐条登记。所有 Python 均通过 uv run 执行；没有启动 GitHub Actions。研究结论来自手证明，有限枚举用于重现和排除定义／计数错误。

## 尚未证明的结论

本批没有反驳最终 Theorem 1、Proposition 1 或 unrestricted Proposition 2(42)。本批也没有提供一种可以完成原始全阶证明的修复。可尝试分支分组、额外的选择规则或不同表示；“只跟踪实际生成的局部约束便能逐项同号”已由六边例子排除。

原式(90)的局部对称等式另有反例，但对应 special-family 符号论证可保留两个不相等的分支分别证明；此修补不修复一般归纳。重复标签公式及零耦合端点的连续性可独立复算，它们依赖的 distinct-label 结论仍须证明。

即使以全阶 cumulant coupling monotonicity 为额外假设，也不能仅由各项导数非负推出一般 Wick deficit 的删域单调性：六阶展开已经出现 -∂u6。相关条件递推、六标签特殊式和不能外推的范围保留在 CA7 与协调核查中。已有四阶 clock 证明有独立来源，不能因为本批的全阶证明缺口而一并撤销。

本 unit 已发表的 SQ、FO、正根标量 Herglotz、EG、GLM 不依赖被反驳的辅助命题。新的 matched-reference Gaussian 和完整后验候选正另外独审，本批不预先采纳。完整后验尾在本批的已发表状态下仍开放；CP17、实际正 Binder 幅度、固定纯幂全场 F 与完整 SCT 也仍开放，原始联合问题没有解决。

## 远端接续和发布

本批准备时直接刷新 main 至33f097f5ef7352f2e0bbcc09f4285fcc7e42d25a，完整 tree 58f92521ef5b15b5daf8f9a077c30fb656a89b07，共3368 entries。相对本 unit 第44批0521c6ce300193d6b20476b7a6943584afec9411，另有5个并发提交、53个 peer leaf path；本 unit 没有并发改动。这里只核查提交及 tree，不把新 peer 数学全文视为已经采纳。有关3.3.2 batch33 current-average 新进展另安排全文只读调查。

[第44批实际发布回读](publication-batch44.json)随本批归档。真正写入前再次刷新远端，仅以新鲜 parent 的完整 tree 叠加本 unit 文件；非强制更新 main 后，逐个验证计划路径的 blob、type、mode，完整检查无越界修改与无删除。本批自己的实际提交身份只能在发布后记录，准备头不冒充发布头。

本批没有附带论坛发言。若据此交流，将先再次刷新相关远端与论坛，引用实际已发布成果，明确是辅助命题和具体归纳路径的障碍，不声称最终定理已被推翻。
