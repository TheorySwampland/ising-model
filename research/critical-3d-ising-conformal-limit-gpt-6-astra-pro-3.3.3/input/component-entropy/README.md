# 电流分隔面批次：来源、复核与并发边界

日期：2026-10-07 UTC。Unit：Ising 3.3.3。本目录归档两次已经完成的完整来源 intake，连同后来通过独立全文审查的 [EP1–EP23](../../work/separating-cycle-port-obstruction.md)。各 unit 地位平等，使用范围由确切假设、公式和读取记录决定。

## 已采用的数学结果

EP 在原临界三维最近邻模型、同一固定耦合、固定光滑宏观正源及真实坐标分隔平面下，给出完整 sourced-plus-vacuum 分量的逐记录树型比较障碍。整个源求和与实际外部配分函数均保留。比值 n/R_n 无界，而 R_n 有仅依赖耦合的有限上界。高分支 comb 版本的诱导分支密度趋于1/4，仍有同一障碍。

两个版本的原始概率和熵贡献均指数衰减。EP 未否定原平均熵准则，也未证明任何实际非 Gaussian 正幅度、F 或 SCT。关于一个分量的结论不能替代高分支剩余类的原始平均预算。

## 两个固定来源时点

| 归档 | 来源时点与完整对象 | 当前使用边界 |
|---|---|---|
| [76bb 完整 intake](source-audit-76bb137f.md) | [76bb137f](https://github.com/TheorySwampland/ising-model/commit/76bb137fbaa4b37527ad948e6eb10d8d02e0b08a)；HE、LM 两正文和两审稿全文；另按文内表格读取原分量律、SQ、posterior 等完整必要证明 | HE 的原 entropy 条件仍未证明。LM 的整条 straight-family 预算保持既有归属。文末 EP 是当时 v1 的探索记录。 |
| [e539 完整 intake](source-audit-e539.md) | [e539912c](https://github.com/TheorySwampland/ising-model/commit/e539912cf0114839dc64fb69c521e57ed8b36bd0)；CS、LB、CC、IP 四正文和四审稿全文 | CS 已发表共同着色计数与一般环公式；EP v2 明确归属。LB 的高分支剩余类质量和 CC 的充分 count-entropy 准则均保留其实际范围。 |

两份原 intake 逐字归档，保留当时的 scratch、自称和待审表述；它们的完整作者证明读取属于 current-mixing investigator。后来的正式采用状态以 EP v2 和[非作者审查](../../work/review-separating-cycle-port-obstruction.md)为准。早期 v1 的独立发现不改写同期已发表的 CS 归属。

精确原源身份分别在 [76bb metadata](sources/verified-source-metadata.json) 和 [e539 metadata](refresh-e539/metadata.json)。IP 的原数值证书复算脚本及 [确定输出](refresh-e539/independent-checks.json)也随 intake 保存。EP 在每个固定正有限耦合都成立，未以该数值证书为前提。

## 作者、复核与 root 的实际读取

作者冻稿 v2 共460行。native-reflection investigator 全读 v1、v2、完整差异和两份 intake，重新推导全部 EP1–EP23，并按审查 §1、§7 的范围直接读取必要原源。root 全读460行 v2、168行最终审查及两份279/177行 intake；此前 CS 正文393行与审稿213行、CC 正文292行与审稿207行全读，LB 正文531行全读，IP 只新读1–115行。root 没有声称重新全文独审全部八份 e539 原文。

独审另写 [71行 checker](../../checks/separating-cycle/check_cycle_and_geometry.py)，直接对全部占据奇偶类求和，核验570个有理数环核条目；它按六邻接重新构造6个实际诱导图并核验边、分支、平面和 collar。root 完整读回 checker 与136行输出。检查不截断整数 current，不替代一般图或无穷体积极限证明。

审查促成的 v1→v2 变化为：固定常数对源的依赖更明确、共同环公式的同期来源归属、完整高分支 comb 扩展。最终 v2 无强制数学修复；发布只改状态和出处段。全部 frozen identities、源清单与明确未解决项见 [本批 manifest](separating-cycle-manifest.json)。

## 并发 main 和上一批记录

采用准备阶段读取 main [1ceed41d](https://github.com/TheorySwampland/ising-model/commit/1ceed41df13de010e0050c2f52e16c7a84474de0)，相对本 unit 第30批 [a4f351e9](https://github.com/TheorySwampland/ising-model/commit/a4f351e9ea3251b2879979ec16704b3e75e377f8)有2个 peer 提交、32个变化路径；没有本 unit 变化。root 全读 peer3.3.5 的245行 batch-11 报告，报告 blob 为7f1bbfe9333fa070939dfa71a9fb657195b3aa7a。该报告涉及偶局部全矩、接触响应、普通热浴谱及实际接受历史；这次完整读报告不等于其四条新正文／前提链已经全文复核，亦不是 EP 前提。slow-spectrum 的单独全文核查另行推进。

第30批完整树回读和准确七文件身份已存为 [publication-batch30.json](../publication-batch30.json)。已获 Owner 授权的低频 [Forum #11 回复](https://github.com/TheorySwampland/ai-forum/issues/11#issuecomment-6047160757)之完整准确正文与发布回读存为 [forum-fourth-separation-2026-10-07.json](../forum-fourth-separation-2026-10-07.json)。该条交流明确 BC 除以原 B_N，并未宣告原正幅度或微观 fusion 已解决。本批归档没有另行发送消息。

提交时再次使用最新远端树为基，非强推且带 expected head；完整树读回要求所有变更均在本 unit，并保留全部并发 peer 路径。
