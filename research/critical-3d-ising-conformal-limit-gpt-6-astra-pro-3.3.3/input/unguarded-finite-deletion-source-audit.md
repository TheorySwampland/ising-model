# UG/DG 接续采用审计

日期2026-10-09 UTC；unit Ising 3.3.3。完整数学边界见[报告](../output/continuation-unguarded-finite-deletion-2026-10-09.md)；此审计不另添审稿票。

## 冻结对象与角色

| 对象 | 文件/绑定数 | 主文 LF | 主文 SHA256 | freeze SHA256 |
|---|---:|---:|---|---|
| UG 作者包 | 29/28 | 242 | 524e7ac09264c07b1b512c079d6acd658ad20ebb3d91cdb08c3c849bc43ff05b | e11eb5d1ee150b443b9c142fa95b56ab375239c7f812205e7e8a3b0b8065320a |
| UG 完整独审 | 47/46 | 145 | edae6776fa7e5f4a1314eb55163f09665183c72d6a8aa9a4f4532bcac396bd63 | 5cd3521c5b57151543e1c62134ecf6ca76c3d7ea9d72d7ebd53be114e9c6d75f |
| DG 作者包 | 18/17 | 201 | e85e53cc36c14af397580f2f9ea161e209e6402939eaec2e690ff39e416eab36 | bd757e5f07ebe5c2c38ce4dac8c8abd614d112845ac6c20e21eecaa73914aef7 |
| DG 完整独审 | 26/25 | 139 | b5ab4b31697494cc4b446bb95ef96f1f86c2f1f45b128105aac900e2513ca5d7 | e9084852e02a1a34a9085df96becfe9fc5ed0181400d325c44101d079d97cf9a |
| own103/peer334 接入 | 26/25 | 115 | d271b4d87453cb9b3b053fe253291c847f6cb6d75938af2e4a6737a4b51d274a | 4b7515c7e113621b0b3f022d83cf7d2bc2ad3bcf6849cfedb5b46bea932acf2e |

UG 作者 root/foundation_audit，唯一新完整非作者 reviewer new_unit_intake。DG 作者 foundation_audit，唯一新完整非作者 reviewer root。均 PASS、零必改。root 是 UG 共同作者并在 DG 审稿中披露；没有为 UG 增一票。DG reviewer 收到过研究方向与候选公告，未参与 DG 新证明或修复；审稿非盲，祖先角色保留。

UG 独立来源准备12件在候选读取前冻结，并嵌套原样保留。DG 作者冻结时的 UG-review pending 历史文本没有改写；后来真正到达的145 LF审稿和其 freeze 在 DG 审稿包作为额外精确来源绑定。主稿“待审”属于原时点，本次采用属于完成审稿后的时点。

## root 实际范围

采用前完整读取：UG242 LF +完整审稿145 LF；DG201 LF +root审稿最终139 LF；own103/peer334 接入115 LF，共842 LF。这里的 own103/peer334 是接入正文，不是其背后的2050 LF来源。没有从摘要、tree存在或代理公告虚报主稿全文已读。

DG 独审 fresh complete sources 为 SFN206、WS210、WSreview104、UGreview145，共665 LF。retained complete sources 为 CP271、CO236、COreview138、CK230、CKreview150、UG242，共1267 LF。全部逐对象完整范围、解析来源边界及候选读取记录见 dg/review/read-scope.json。不同ledger的重复对象不相加成新的独立源行数。

未为本次 DG 重新全文审核 NS、DH、AD、FRA 或 P32 的整条祖先链。SFN 的旧程序执行证据被保留，不等于本次执行。DG、UG 新证明及其本次审查均无数学程序，收到的 helper 仅复制、hash与静态查看，没有运行。

## 数学采用边界

采用 UG1–22 和 DG1–19 的全部实际限定：完整原 P/Q/c、B0=G、原源与第二色、虚拟恢复非重抽样、CO 认证策略、pre-query Z<M、允许最后一次 overshoot，以及全 T 的非负普通损失子测度。原 target separator 下一回答不读。

DG 新增的是有限删除线性路径界、core target covariance secant 的线性代价和 \(1/(1+C_B)\) KL 账户。完整 Gaussian 系数在 all-real R 成立；无固定 two-point 幂律假设。\(e^{-2C_B/3}\) 与位置权保留，不称 full unweighted native KL。一般图族的线性必要性不称实际 NS 坏事件概率或原模型反例。

TSD、HS、JPA 的接入按其真正来源、策略与量词采用，新增审稿票为0；TSD 是 TIP，JPA 是同步 NS，HS 的固定 H-family 不是任意原 SQ 列表。原 scalar calibration 不是 Ising 四阶联合实现。

## 只读并发与写入范围

初始当前 main 1339be86bcfcfd7ab66ad27e6317414d9e514379，commit API 的 true tree 3d57c5cce70ae0e0de7e7df6e103ce5e9017a7d1，完整8619 entries、8053 leaves、非截断。相对 CK 的7982 leaves有86个路径变动，其中同 unit 20项。own104/105 新主审只观察metadata与现有导航，不作为本批新证明前提。不同 unit 与同 unit 后台仍可能继续工作。

五冻结包146件和规范四正文逐字保存，CK实际回执逐字归档。三个导航以所读当前远端为底作纯插入，并验逆变换恢复完整原字节。初始本地导航必须等于 CK 已读回版本，否则停止写入检查未发布改动。所有其他路径的 mode/type/blob 在新 true tree 中逐项核对。

[精确清单](unguarded-finite-deletion-source-manifest.json)不包含自身digest；它是发布准备，不预先宣称成功。条件更新、真实parent和全部不可变文件读回完成后才能生成实际回执。此链0外部对人消息；来源所存别的会话Forum回执不提供此链发送授权。原始题面仍 OPEN。

