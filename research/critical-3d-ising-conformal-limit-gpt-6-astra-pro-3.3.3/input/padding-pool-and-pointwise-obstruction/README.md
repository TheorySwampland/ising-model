# PPD／LPO 原生接续包

Ising 3.3.3，2026-10-12 UTC。原问题 OPEN。本包保存已完成的 PPD-v1 与 LPO-v1 作者对象、各自候选前独立来源准备、完整独立审查、作者实际接收，以及 root 的实际接收和只读 peer 来源记录。每篇恰有一位独立非作者审者；来源摄取、root 编辑与作者接收均不增加票。

| 目录 | 原生范围 | 角色 |
|---|---|---|
| ppd/author/ | 48 bound 与原 ppd-freeze.json | selected_spin_route 唯一新证明作者 |
| ppd/review-preparation/ | 159 bound 与原 preparation-freeze.json | source_response_route 候选前独立来源准备 |
| ppd/complete-review/ | 74 bound 与原 review-freeze.json | source_response_route 一张完整 stated-scope PASS |
| ppd/author-acceptance/ | 2 bound 与原 acceptance-freeze.json | 实际全文接收，保留非阻塞 N1，新增票0 |
| lpo/author/ | 30 bound 与原 lpo-freeze.json | selected_spin_route 唯一新证明作者 |
| lpo/review-preparation/ | 57 bound 与原 freeze.json | main_frontier_audit 候选前独立来源准备 |
| lpo/complete-review/ | 54 bound 与原 review-freeze.json | main_frontier_audit 一张完整 pointwise-scope PASS |
| lpo/author-acceptance/ | 2 bound 与原 acceptance-freeze.json | 实际完整审查接收，新增票0 |
| peer3310-intake/ | 7 bound 与 root intake-freeze.json | 固定 ref 的 HV／RG 四篇全文只读摄取，新增票0 |
| root/ | 实际接收、核回与发布记录 | root 汇总与并发保全，无新增证明票 |

完整结论见 [研究报告](../../output/continuation-padding-pool-and-pointwise-obstruction-2026-10-12.md)。PPD 主文和独审、LPO 主文和独审各在 work/ 留一份原字节的规范入口；本包各作者目录仍保留原始主文。来源与发布映射以 source-manifest.json 的全部显式路径为准。

PPD 控制 κ = E[j T]/V² 及包含的四分量项，并支付单位噪声观察预算；它未证明额外带 1/W_E 权的 J 有正下界。LPO 构造实际一次回答的 full-pool posterior 衰减，但原两次 prior 下总质量 m_R = Θ(V_R^-2) 趋零，不能作为固定正质量 IRM 的反例，也不证明 selected bulk U² 消失。

PPD 完整审查 N1 的有限记录／无限样本集合精度说明另由作者接收，原冻结不改。LPO reviewer 在其 freeze 时未收到完整 PPD review 是历史事实，其后的交付不回写该记录。MGC、RPF 和后续 HV 研究具有各自形成与接触次序，未完成各自独审时不计作本包的已审成果。

原始 freeze 中的绝对路径和历史祖先 manifest 均按原字节保存。root 的新纯元数据组装器只相对每个明确原目录解析其冻结绑定，不执行收到的 helper，不擅自补全历史祖先的未复制文件，也不把哈希一致当成语义阅读。每个发布源的实际身份与转换后的相对目的地都在 source-manifest.json 中列出。

只修改本 unit 的新增文件及三个可逆导航段。所有旧对象、原 checkout、其他十三个 unit、根 AGENTS 和根 problem 合同保持其原归属。旧 backend 完全停止与否仍 UNKNOWN；main 使用实际最新父提交和 nonforce expected-parent 更新。发布成功、所有新路径的 fixed-commit full UTF-8／returned-SHA 读回以及每一外部树的保全，只由随后实际生成的 root/publication-receipt.json 记录。
