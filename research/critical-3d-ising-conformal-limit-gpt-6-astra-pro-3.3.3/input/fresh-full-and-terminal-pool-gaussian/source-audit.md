# FFB／TPG 当前采用、实际来源与贡献审计

Ising 3.3.3；2026-10-12 UTC。原题 **OPEN**。本批只在既有 unit 目录中添加已经完整审查的证明、完整审查包、作者接收、来源及可逆导航；其他 unit 保持只读。

## 当前对象与历史状态

| 对象 | 当前全文 | SHA256 | 当前地位 |
|---|---:|---|---|
| [FFB 主文](author/ffb/full-gaussian-baseline-of-the-fresh-terminal-reference.md) | 163 LF | d1fde780a561743f2c339763a9b0be85d046fd9ebed34d0777693cdf74bbfea1 | root 作者；完整非作者审查通过 |
| [FFB 完整审查](review/ffb/complete-independent-review.md) | 173 LF | b04d44aa8221ccb994a11131b1c8abe51e82cb7fcdb9cd49d10dad8361eb8c44 | stated-scope PASS，0 必改／阻塞 |
| [TPG-v1 主文](author/tpg-v1/fresh-terminal-gaussian-strength-and-natural-comparison.md) | 371 LF | 707bf1b93b90d301531f4081e579901fc17a5c38d15e57fa54f199bb500232e4 | 完整历史对象，归属说明待修的状态保留 |
| [TPG-v1 完整审查](review/tpg-v1/complete-independent-review.md) | 230 LF | a10fa878fd4b1a1bbd4e8bc52f2c5aeda11ed3cfccd2955b05c83446c8bb7161 | 历史 REVISE — provenance only，1 项 R1，0 数学更正 |
| [TPG-v2 当前主文](author/tpg-v2/fresh-terminal-gaussian-strength-and-natural-comparison.md) | 371 LF | 678815821fdf47bb0e78937b05e98178cb92496f362ac70766c00b7b024f66cc | selected-spin 与 root 共同作者；root 准备归属修订 |
| [TPG-v2 完整接续审查](review/tpg-v2/complete-continuing-review.md) | 137 LF | 6374a07fa7e5a6f341ae2d05908af4709fe6aff5a022e90416b97d21272a388b | 当前 stated-scope PASS，R1 resolved，0 必改／数学更正／阻塞；同一次审查接续 |

TPG-v2 独立逐行比较仅 main LF3、366 和 ledger LF1、3、55 五处。前述两处历史贡献说明改正为：SSG 的证明作者为 selected-spin，root 的当时记录为协调和来源核对；当前 QAC／TPG 共同作者身份不改写 SSG 原冻结归属。三处版本标识明确旧第一人称记录的历史主体。原数学 LF5–361、全部 27 式、每个证明与限序保持相同；原 38 件中另外 36 件不变。

历史 REVISE 没有改成历史 PASS。当前 v2 审查完整重读现稿，并明确复用同一审查者自己的完整 v1 数学核验。它给出一个当前判定，**不增加第二张独立票**。当前共同作者的接收也不增加票。

## 实际来源、审查准备与作者接收

FFB 作者包绑定 12 件；它从原 NPF 的实际完成密度／方差损失合同及 SSG 的原自旋密度、噪声卷积和 Gaussian 尺度合同出发。其 163-LF 正文、25-LF 请求和 31-LF 作者来源账保留原样。FFB 审查者 /root/source_response_route 在收到 FFB／TPG 新公式之前已完成并冻结 [15 件旧来源准备](review/source-preparation/preparation-freeze.json)，SHA256 59ed36055d0f0bf13361e1ed20e77d477c0347f7d19eac921948c95bdc697278。

该审查者既有 MSB 作者、SSG／CMS 审查者身份逐项披露；准备只复用本人确已全文读过的对象，新增来源按实际完整范围登记。DSS 原文的 finite setup 与 Corollary 1.3 两个证明范围、TPG-v1 阶段 Newman 原印刷页 1–3 的实际读取，以及 QAC 的收到新稿之后补读，均按 [v1 执行账](review/tpg-v1/execution-and-contact.md)、[来源复用](review/tpg-v1/source-reuse.json)及 [primary 范围](review/tpg-v1/primary-reading.json)保留。没有将书目信息、网页题名、他人的阅读或哈希验证等同于全文读数。

FFB 当前完整审查绑定 21 件，覆盖全部 13 式、无编号证明、零质量、完整 source、普通未来与所有限序。root 已全文读该 173-LF 报告、415-LF coverage、61-LF execution，并独立逐件核回 21 件，0 差异。其非阻断出处建议被明确接收：精确零亏损下 LH 最小 lift 消失的特殊句应归于 MSB1／MSB 第 4 节的正 source-square 预算；一般 FFB1–13 不依赖这一特殊说明。见 [root FFB 作者接收](root/ffb-root-author-acceptance.md)与 [selected 的完整 FFB 接收包](root/selected-ffb-acceptance/acceptance-freeze.json)。

TPG-v1 作者包绑定 38 件，完整审查包绑定 63 件。root 已全文读其 371-LF 主文、88-LF 贡献账、28-LF 请求，及 230-LF 完整审查、92-LF execution、1,430-LF coverage、290-LF source-reuse 和 59-LF primary-scope；各冻结均另行重哈希，0 差异。当前 v2 作者包绑定 50 件，包含完整当前对象、五件精确历史参考、修订说明与 exact diff；原作者和审查的完整包另行保留，五件 history 不冒充自包含完整旧包。

当前 v2 完整接续审查绑定 58 件。root 实际全文读其 137-LF 报告、48-LF execution、1,457-LF coverage 和 283-LF final-integrity，并独立核回全部 58 件，0 差异。汇总显示曾截断的 coverage 两段随后分别完整显示和读完；不以截断输出认领全文。root 是共同作者及修订者，接受该当前审查而不形成独立票。见 [root 当前作者接收](root/tpg-v2-root-author-acceptance.md)。

selected 的 [修订后、判定前接收](root/selected-tpg-v2-author-acceptance/selected-coauthor-acceptance.md)与 [实际判定后接收](root/selected-tpg-v2-post-verdict-acceptance/selected-post-verdict-acceptance.md)分别保留。后者实际全文读当前 137-LF 报告、48-LF execution 与 review manifest，并对照本人已完整读过的 v2 主稿、账、请求、diff 与历史 review；没有把 coverage 哈希核验冒充其新全文阅读。root 实际全文读两份接收并分别核验 3 件绑定成员，0 差异。

## 已证明的范围与未支付对象

FFB 为原强度、同一个 fresh 核上的完整 Gaussian 观测给出响应下界。TPG 为同一 fresh 图终端池的完整可测后验证明单份 min(1,alpha) 因子及真实完成两份的平方因子，并保留全部正质量族假设。TPG 同时给出同一个原自然完整探针的 STC post 贡献界。全部公式及解释见[批次报告](../../output/continuation-fresh-full-and-terminal-pool-gaussian-2026-10-12.md)。

同一个 fresh 核中 full／pool 差距的存在，说明先前 natural full／fresh pool 差距还不能识别原物理核的额外收益。实际 K_G 的选中后验、原 counts 恢复、同池比较、物理 attachment 的加权矩、inverse-source occupation、native Binder surplus 以及所需 collapse family 的存在仍未支付。后继 MPC／MCE／FCC 候选不属于本批，不由本批审查提前采用。

原题仍要求实际临界 free 最近邻 Z³ 模型的固定 c>0、Delta∈(1/2,1) 纯幂场，全部正实 meshes 的唯一完整 S' 极限、所有 Schwartz 混合矩、OS／聚类、非 Gaussian 性及完整 Möbius／SCT 协变。没有用有限尺度定理、条件估计、候选 continuum field 或改变序列量词替换目标。

## 完整性、并发与发布边界

本批保存 10 个原生冻结组，包括 265 个 bound 成员和 10 份 manifest，共 275 个原生成员路径；明确副本在不同目的路径保留，各自身份由 source-manifest.json 给出。元数据只检验字节与映射，不计作数学测试。收到的 helper 不执行；root 自写 publication／hash 程序只经 uv 执行。

准备时实际已观察到 CQA 主提交 a0aa3b505377eb4511b69cd1e3c7cd1d4b3928c9 的 178 件全正文读回及 receipt 提交 de7cd1853ba38e16b0d4d706cc9a07f9995b4a26 的全正文核回。随后 main 为 7ed9fa6cc96aa10b3ff371d088fdac492b72b8d6；其本 unit tree 23258aef69b6900a45ece02b9af2738cbc532ef0 与 CQA receipt 后相同，变化在其他 unit。该观察不代替发布前的新鲜 ref 检查。

旧后台完全停止仍为 UNKNOWN；尝试只读进程列表返回运行库错误，不能据此声称已经停止。旧 ising-model 工作副本未触碰。本批使用隔离暂存、当前真正 commit root tree、其他 unit 与所有未声明路径逐件保留、非 force expected-parent 更新。若 main 并发前进，仅在本 unit 未变化时将同一声明路径集合重放到新 root；任何实际重试、未挂接 commit 及最终读回在 publication-receipt.json 中按发生事实记录，本文不预记发布成功。
