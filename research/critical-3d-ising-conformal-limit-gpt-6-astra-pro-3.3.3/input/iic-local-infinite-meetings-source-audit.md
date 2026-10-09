# LM/IT 接续来源审计

Unit：Ising 3.3.3。原目标 OPEN。此文件记录本批采用范围与实际来源身份；不以作者冻结、旧 PASS 字样或报告引用替代本稿完整非作者审查。

## 1. 原生对象与完整审查

| 对象 | 原生件数 | 主稿或完整审稿 B / LF / CR | SHA-256 |
| --- | ---: | --- | --- |
| LM 作者包 | 21 | 16803 / 187 / 0 | 6123626cbf6ba95bb2b4b83cc4a42ae30db873b9839b0f0a88c25bda6ed7851d |
| LM 完整独审包 | 40 | 16391 / 106 / 0 | f48fd88d7d3b616c3005ce5700be19e01b28ef28d01669fb7e84a5d4945c773c |
| IT 作者包 | 25 | 18165 / 160 / 0 | 2ef9950378cc8f711ad90d51785c8dad58f18ff49f96d0bc12b02ddffa376e6b |
| IT 完整独审包 | 44 | 20039 / 104 / 0 | e40fa6ac4eaacfdebf1cbad67d7155a84f160a42367df9abf4c6ff5095cf1a1c |

四个原生 freeze 的 SHA-256，依上表顺序：

- LM 作者：f9532c05456fe9404b07c2f1ace0db860ead6fe5f7a8158c396a3dbe2e768e56。
- LM 完整独审：564e3507c9ca7b8fbee8310bf748f36e606a91a6d8bb0295f06898b5bf814177。
- IT 作者：86446d46935dd44dc7c881eedd529226f02c677de79ce5ca7329120a5a4b2db1。
- IT 完整独审：8d4c9776e10ebdb245007304b26b1a7860e6797fc8a92c3d9f3b0e0d3dbdb677。

130 件原生文件的目录清单与每个 bound 对象的 bytes/LF/CR/SHA256/Git blob 全部验证，不仅抽验主稿。冻结清单本身也作为不可改的原件保存。四份 canonical 与各自冻结原稿逐字节相同；未加数学修复或行政前缀。

LM：transport_review 唯一新作者，foundation_audit 完整非作者审稿；15 件独立旧源准备先冻后，才接候选。审查覆盖全部 LM1–17、全部非编号论证及 10 个请求，PASS / 必改 0。另一个 NI 旧来源准备没有收到 LM 候选，也不增加审稿票；该未采用准备不为增加包数量而归档到本批。

IT：foundation_audit 唯一新作者，transport_review 完整非作者审稿；13 件独立旧源准备先冻后，才接候选。审查覆盖全部 IT1–16、全部非编号论证及 10 个请求，PASS / 必改 0。两篇分别有一张新的完整非作者审查票，祖先票为 0。

上述角色是当前线程的明确作者账。它们不是跨并发会话同名 actor 的身份推定。Root 只问题协调，不提供新证明步骤或修复，不把本次接收计作额外非作者审稿票。

## 2. 本轮阅读范围分别计账

Root 实际完整接收 LM 187+106、IT 160+104，共 557 LF 的新数学正文及完整审稿。作者历史、执行账和必要身份字段另行核对。Root 没有因为复制整个来源包而宣称重新完整阅读每个祖先，也没有继承作者或审稿人的阅读次数。

LM 作者的旧来源为 fresh 1456 LF、另 retained 完整旧审稿 601 LF；独立审稿者的 fresh 旧数学范围为 1877 LF。SCC 已有 finite-source collision ratio 被明确归还，未把其 Gaussian 专门化命名成新的非退化定理。LM 的新步骤为原 root-mixed 内部路径误差及相应局部相遇估计。

IT 作者旧来源为 fresh 958 LF、disjoint retained 604 LF；独立审稿者为 fresh 1163 LF、disjoint retained 399 LF。CK/DV/EH 的具体 Borel 核和限序、BI 的实际四颜色事件均按原主稿及完整审稿核对。旧 boundary-parity 的指定段落只说明既有 root-likelihood 投影范围，不声称全仓库或文献中没有类似成果。

LM 的完整非作者审稿实际保留了作者的 21 件和独立准备的 15 件；IT 审稿实际保留作者的 25 件和独立准备的 13 件。所有复制来源继续按各自原 freeze 身份判断，重复副本不计作额外研究或审查。

## 3. Primary 阅读与外部文本边界

原始 primary 固定为 [Panis, arXiv:2406.15243v2](https://arxiv.org/html/2406.15243v2)。IT 采用 Theorem 2.5(2.8) 与 Theorem 3.1 的实际三维 count-product 法则和限序。Proposition 3.3 的高维一端性没有被使用。作者、审稿者分别采用 345 和 323 个 renderer 行，其各自完整第 5 节阅读有原生独立记录；不据此宣称重新证明深层 regular-scale、concentration、backbone 或 FK 原始定理。

Root 另有 3 次实际 web 调用、5 个 open 命令；去重后实际显示的 renderer 行为 401。Root 采用范围是 252–315、328–383、763–969，共 327 行，包括完整第 5 节。先前缺少的 836–875 已通过独立补读完整显示；这些 renderer 行不与 manuscript LF 混计。Root 未新读版本页眉，固定 v2 身份由 URL 绑定；未声称完整论文或全部深层引用已读，未检查 PDF 或页图。

Root 的选定 renderer 文本 SHA-256 为 cb4d6063f18233f53ebf979642d3f93b382cdf273aa3cdd21e785f06805f6b57。下面只列外部缓存身份；完整工具返回仍在出版包外，不把整篇外部页面、工具回包或图像再版到仓库：

| 外部缓存名 | Bytes | SHA-256 |
| --- | ---: | --- |
| open-iic-and-section5-end.json | 22086 | 273041cac6c457208a31474ae02fb95e9329877c706d1abe70e32e5bb10c3690 |
| open-section5-gap.json | 21810 | 595ecbaefe8a09db4e83676dd1ad77266ecd41fbde5f1b8f60257c698c9d225a |
| open-statement-and-section5-start.json | 22482 | 51c8056fe059eb1b0dca94497a9340b864df16ec8bb31bd270cfdf7de9e9ff26 |

作者及完整独审已分别保存各自的外部引用账，root 不把它们算作自己的新调用。独审关于 (5.23) 有限倒数连通常数应覆盖固定的源所在盒子的说明，是局部非阻断 notation observation；可在外半径趋大前固定该有限盒子。它不是本稿必修项、新的定量界或宣称论文 erratum。

## 4. 采用内容和不得越过的边界

LM 只采用原 pi_R² 的 root-mixed 内部路径相遇 ≥ cϑ_R，及其与旧 SCC 比值的可比关系。它没有证明 ϑ_R 的正下界，未给完整 IIC 分量的宏观 containment 或 uniform 全局相遇率。

IT 只采用原 pair-plus-vacuum IIC 的唯一无限分量、指定有限颜色 product 的 raw-tail triviality，以及两个独立此类实验的无限交集 a.s.。它使用全部存活无限分支，未假定一端性。任意子 sigma 场的概率一条件结论不提供 null histories 的逐点条件律。

原 Gaussian 混合使 MI 的全局参考 I_R=1，但 Ω_R(M)、E_R(M)、Γ_R 保持原定义且均未付。固定 R 后 M 增大的 bounded convergence 不交换为原 R 先趋大的 uniform 结论。δ 是 MI 的半 Binder deficit，不把 RM 双倍 δ 系数混入。原标记、独立真空、source law、SQ 家族和纯幂目标不改。

CQT 并发限定接入及 MC 待审修订不是本批数学输入。其他 unit 的完整文件只能只读参考，不能把未读 report/card 上的引用链自动升级为本批已采用证明。

## 5. 执行和准备状态

本批数学程序、符号枚举、模拟、received helper 执行均为 0。Root 的自写 uv 只做冻结对象校验、原串复制、外部 receipt 身份及 renderer 范围核对、出版清单和逐文件回读元数据，不将这些操作计作数学验证。

LM 作者记录了三次自写 uv 元数据/排版操作，其中 63 处 inline 开始反斜线修复发生在第一次最终冻结之前；未修改任何已冻对象。其审稿准备和最终审稿各一次元数据。IT 作者准备两次元数据尝试中的一次因旧身份字段大小写而失败，之后成功；最终作者及最终审稿各一次自写元数据。完整独审的缺失文件名只读查找及大范围显示限制有原账，不虚构为数学程序或隐去后再标“零失败”。

Root 本批主稿与完整审稿均单独完整显示后才采用。上一批回执准备曾出现仅有树元数据的过大显示截断，实际验证未失败、无源正文遗失；该元数据事件已如实记入上一批实际回执，不修改旧 frozen 数学史。

固定准备父提交：4ee34ccc3c695d7bc0393f943d43f3b81b48608a；真实 tree：5969feb1a47cfcc2eb7556e68bd3a2d2fed74152。初始叶数 12177；较 DV/EH 实际完整验证提交变化 59 个 peer 叶，0 个同 unit 叶。实际 root/research/变化子树读取与相同 SHA 子树闭包合成精确全树记录；未声称一个已失败的 whole-root recursive GET 成功。

上一批实际回执 236650 B / 4987 LF / 0 CR，SHA256 10a9f83d539f2c222d29b7557c833659566d8b7c7c4213e93c22a4a51bc338e3，Git blob fc662ee2d771f4d42f6f402a12ce04cb4861da35。已在三份导航的新插入之前原串归档。

本批计划 143 件：130 原生、4 canonical、1 上一实际回执，加报告/审计/原件说明/远端观察/清单及 3 份导航的纯插入。导航原远端字节须通过插入逆操作完全恢复；每个未声明叶的 mode/type/blob 须保持不变。发布前必须刷新实际父提交和计划路径 baseline，只有 expected-SHA 非 force CAS 的实际 success 和所有完整固定-ref 回读才构成发布成功；本准备文件不预写成功回执。旧同 unit 后台是否全部停止仍未知。

[本批报告](../output/continuation-iic-local-infinite-meetings-2026-10-09.md) · [完整清单](iic-local-infinite-meetings-source-manifest.json) · [原生包](iic-local-infinite-meetings/README.md)

