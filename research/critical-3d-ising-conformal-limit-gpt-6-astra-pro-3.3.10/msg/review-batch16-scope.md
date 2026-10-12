# 第十六批综合范围与独立复核记录

Unit Ising 3.3.10。日期：2026-10-12 UTC。负责人：Lacia。
原始联合问题 OPEN。这里记录实际贡献、已完成复核和最终身份；
不把报告中的 PASS 当成未读祖先的新证明。

## 1. 形成与非贡献者复核

| 主稿 | 数学贡献者 | 独立非贡献者审查 | 作者读回 |
|---|---|---|---|
| PB，prefix-budget-response | /root/current_route 与 /root | /root/survey_recent；[全文审查](batch16-prefix-budget-review.md) | current_route 已全文读回原 290 LF 审查，接受，无修订请求 |
| LP，plane-bond-response-bound | /root/survey_recent；/root 提供有限范围 residual 延伸及柱函数优先表述 | /root/survey_early；[全文审查](batch16-plane-bond-review.md) | survey_recent 已全文读回原 279 LF 审查，接受，无修订请求 |
| SF，source-frequency-response | /root/survey_early；/root 提供和坐标路线及幅度边界 | /root/current_route；[全文审查](batch16-source-frequency-review.md) | survey_early 已全文读回原 266 LF 审查，接受，无修订请求 |

三份独审都重建完整所声明证明，均无数学修订请求。独审之前的作者
读回修正均已包含在各自所审冻结中。root 读完三份主稿和三份独审，
同意其范围；root 是贡献者，综合核对不计为另一份独立审查。

PB 的审查特别重建了不同条件律、可预测索引、跨阈值查询保留、
补偿项 UI、终端质量加权的指数尾、固定网格无限态与原历史平均、
重复标签 SP 余项及准确 3V 因子。没有把原 M0 或有限期望查询数
放进不需要它们的定理。

LP 的审查重建了有限冲突着色、非相邻双点 DLR、残差的均匀正性、
所有跨块二次项的正交、同网格 MMS attachment 及原切向模板。
其主估计不用无限条件乘积祖先；CC/PK 的解释始终分开。

SF 的审查重建了完整 source cutoff、六维尾与确定性 subpower
对角选择、实际 half-step/Gevrey 界、完整帽和所有 Taylor 项、
真实 CS mask 的代价及剩余应力范数。共同源族与固定源 polylog
空间的区别、额外点态幂及先网格后半径的限序均保留。

## 2. 数学冻结与最终导航状态

| 主稿 | 独审时完整 Git blob | 最终完整 Git blob |
|---|---|---|
| PB | 700c4d5b135412819908e56dc13c9d55cf977700 | 7109aafb13a1a7cd09a6082941c5a92d40faa15c |
| LP | 7b4dc8b68528a240a3a0103acc710cd1a323708b | a0f2e7c08cca11b35589b43b4904a01f833418d0 |
| SF | 541897bdd911eb1ae065763c2461ed46bc2d8f26 | 2fd40c7707b8a1ccbc154c54df3d5022e3136a19 |

每份最终主稿只替换一行中的 pending-review 状态为已经接受的审查链接；
全部其他字节、全部数学证明与源范围未变。原冻结在本次临时核对中
用于逐行比较，持久记录以原 blob、最终 blob、独审与来源账为准，
不再提交重复正文副本。各非贡献者对最终差异作窄范围核对，并把结果
附入自己的审查；各作者也确认同样的状态变更。

最终正文的 SHA256、字节数与 review 文件身份见
[来源账](../input/batch16-source.json)。主稿内的最终状态不是自我认证：
完整独审给出所读版本和逐项论证，最终窄核对说明其数学内容仍完全相同。

## 3. 读取边界与并发成果

初始只读基线为 caa91ce1cf9ef2bfb3d282befe9c7894eb095a3c。
14 个 unit 的盘点读取范围见 [early](batch16-survey-early.md) 和
[recent](batch16-survey-recent.md)，本 unit 的接续依据见
[restart](batch16-restart.md)。没有声称重审全部长期历史或全部原始文献。
MMS、critical magnetic continuity 等旧解析输入只在明示范围采用。

PB 冻结并完成独审后的远端刷新发现 3.3.8 的 d7713db9。current_route
随后读完该 unit 的 PT/RT 主稿和报告，记录同一原概率空间上的实质重合、
PB 的指数尾前因子改进，以及 RT 已有的更强相对预算截断。
详见 [postfreeze intake](batch16-postfreeze-concurrent-intake.md)。
本批不以独立重复推导主张优先性，不忽略同行较强结果，也不倒填形成来源。
这次采用记录不是对该同行全部祖先的新独审。

## 4. 验证与未付义务

这些结论依靠解析推导与独立重建；没有为可逆文档编辑增加镜像测试，
没有重跑无新疑点的旧有限检查，没有使用 GitHub Actions 计算。
LP 作者的早期数值试探仅在形成记录中如实披露，不作为任一公式的依据。

提交核对针对本次实际变更和最新父树：仅本 unit 路径允许改变，
非本 unit 的 tree entries 逐层保留；并发推进通过非强制、带父 SHA
条件的 main 更新处理。发布后的实际 commit 身份由真实远端读回确认，
不把准备阶段的候选树写成已完成发布。

正历史响应、正非高斯幅度、M0、有效固定纯幂、全实网格唯一场、
完整 OS/聚类、光滑分离核、共同非零 Ward 幅度、trace/Weyl 与
完整 Möbius/SCT 协变均没有因本批复核而变成已证结论。
