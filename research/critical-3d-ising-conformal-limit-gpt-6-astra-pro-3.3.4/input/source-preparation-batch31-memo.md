# B31 BK／PV 来源整合准备

2026-10-09 UTC；准备者 audit_response。**这是来源身份、阅读范围和角色的整合准备，不是新的数学独审或 B31 当前远端接入。** 所有输出仅写 scratch，四份原来源账、作者稿、独审、历史冻结件与 repo 均不改。

## 1. 对象和已完成核对

本次读取 PV 作者来源账全部299 LF、PV 独审来源账全部375 LF；保留刚完成 BK 审查中对其作者账全部352 LF的阅读，并重新完整读 BK 独审账636 LF。没有新增 PV 主稿或191-LF独审正文的语义阅读，也没有因校验 source 文件字节而声称新读其数学证明。本人的 BK 完整独审及两份70993报告的既有阅读范围不变。

| 原账 | 原条目数 | 原账 Git blob | 原账 SHA256 |
|---|---:|---|---|
| BK 作者，next-batch-switched-branch-root-occupation-sources.json | 22 | 5743da46df157dcbbf39b51e96a1f6eefc67ebb8 | 9189972ebb0d12e1999357cc8e29c23138039efdd972f204eab8b1656fa89e5a |
| BK 独审，review-next-batch-switched-branch-root-occupation-sources.json | 29 | f3053552747518d257ee0954bb5b4833c604f865 | 97333a113bdd442da8b3df8fef31d068fe9f41439480566209e42a78f930fac9 |
| PV 作者，next-batch-pivotal-amplitude-and-survivor-payment-sources.json | 18 | 1688c7df0194cbdfa4ad676e1d5fa1ab03a4a107 | b885bafb7ed64f9502ebc7843ef9247844c766c79d6f649016ef0eac59e656a3 |
| PV 独审，review-next-batch-pivotal-amplitude-and-survivor-payment-sources.json | 18＋2补充scope | e8077b91ff964bd4bc0f3dac50f080f614e2ad11 | 13dedce8d6a5cb69643baa2e6eb8889cbd618233872aa22769e1bc3d53bd6944 |

四份 sources 数组共 **87 条**；PV review 的 additional_scope_objects 有两条，分别是 BK 角色披露和既有 B30 late memo。因此共核 **89 个原始 occurrence**，按 Git blob 去重为 **42 个不同正文／元数据对象**。每次 occurrence 的原 local path、bytes、LF/CR、blob、SHA 均按磁盘原件重新核准；不同 alias 也各自核准，并未因第一份副本匹配而跳过其余别名。

另核 BK／PV 各自作者和审稿的 main、ledger、freeze 共 **12 件原包身份**，并检查 freeze 里的原引用对象；PV 三个审稿对象均匹配 root 传来的明确冻结身份。此12件是包的身份上下文，不能直接另加到42项来源总数：BK主稿作为PV角色披露已在42项内。

## 2. JSON结构保留原字段，不合并人的阅读

主输出 batch31-source-preparation-response.json 的 input_ledger_records 保留每份账全部非 source-array 顶层字段，含原 status、roles、execution、limits、source_pin、author_objects、subject 等；sources_by_blob 中每个 occurrence 保存原 ledger ID、原 JSON pointer，以及**原 source record 的全部字段与原字符串**。

脚本据这些顶层字段和 occurrence 按原顺序重建四份解析后的 JSON 文档，逐份等于原文解析结果。原 raw JSON 文件的身份另行绑定，未将结构相等冒称重新序列化仍逐字同一。原作者的“review pending”是当时历史状态，完整保留，没有改写成现在PASS；当前独审PASS由另一冻结对象明确给出。

按blob合并的只是同一文件身份，不合并完整/selected/retained/identity-only范围。例如：

- SD 作者记录全文316 LF，PV审稿人仅新读LF1–170；二者各自保留。
- FD 审稿人完整新读333 LF及94-LF独审，但未读P35/P36报告正文；不能把作者完整报告阅读移给审稿人。
- SFN在BK独审的全文阅读、PV作者的旧全文及新LF1–110、PV审稿人的旧全文及新LF1–115都分别保存。
- DRC/HSA的scale作者身份与native先前审稿身份，不自动变成对PV的新独审票。PV由native作者、scale完整独审，并保留scale独立并行BK11形成的披露。
- BAC旧v1账的错误RB角色声明只作为已撤回历史对象保存；采用其v2和可逆修订，RB真实旧独审者仍为response。
- RCF在BK作者账中保留既有LF1–510，而BK审稿人本轮仅新读LF464–509；不扩大为双方全文749 LF或完整review。

root 的真实阅读范围没有在本准备中推断或生成，需其构成canonical index时独立填写。

## 3. 采用层级分开

分类只是索引辅助，不能代替原 occurrence 的 use 与实际读域，更不能自行增加定理采用或审稿票。

| 去重后的类别 | 不同blob数 | 对象 |
|---|---:|---|
| 直接数学输入主稿 | 16 | CP、KR、CO、BAC、SFN、DRC-v2、HSA、RB、RCF、SD、FD、N-v2、NS、JPA、KS、rooted |
| 既有数学独审证据 | 10 | CP、KR、CO、BAC、SFN、DRC、HSA、RB、SD、FD各原review |
| 比较主稿，不作BK/PV证明前提 | 2 | CK、EGC |
| 比较独审，不作新证明前提 | 1 | CK-review |
| 报告级比较 | 6 | CP/KR/CO、CK、EGC、late UG/DG、P35、P36报告 |
| 来源／修订范围记录 | 4 | BAC ledger-v1、ledger-v2、revisions、critical-scope-memo |
| 报告前沿memo/ledger | 2 | late-frontier memo及ledger；memo的scratch/repo两个别名合一 |
| 候选稿角色披露，不作PV前提 | 1 | BK-role-disclosure |
| **合计** | **42** | 89条原occurrence全部保留 |

其中“既有review证据”也不等于每位使用者都新鲜全文读过它。例如PV审稿人对SD-review本次仅身份检查，原记录如实保留；已有独审的存在与某人的阅读动作是两件不同的事。

## 4. 只核原始pinned绑定

89条中 **58条**含原明确ref/path；去重为 **28个不同(ref,path,blob)绑定**。全部只对原缓存完整树核准：

- 2b620d5b55b7a68ec1c95d42840a9966be1b39fc：7个CP/KR/CO主审及报告绑定。
- 1339be86bcfcfd7ab66ad27e6317414d9e514379：20个既有来源绑定。
- 55e2fb6a2596d20b074687b479f93416bb4322b5：1个后到UG/DG报告绑定。

原来 canonical_path/ref 为null或没有声明published绑定的局部冻结件，继续保持原状态；没有因它可能已发表就新增当前路径。别人的publication assertion、root新读取或旧同名文件都没有取代这些原ref。

本次没有网络请求、没有另取live main、没有把任何旧pin抬到70993或将其称为B31正式intake。后续应等B30实际发布与回执后，由root另行取完整远端树建立本批保护基线。

## 5. 两份新报告独立列账

主JSON的new_reports_separate单列下列两份，不混进原四账的42个blob。这使“原source/scope 42＋后到report 2”的并集为 **44个不同身份**。

| 本轮另列报告 | bytes / LF | 原pin | Git blob |
|---|---:|---|---|
| output/continuation-all-strength-source-tails-and-variance-2026-10-09.md | 12492 / 194 | 70993c428be48e80e86199aefd18637b9533bfe5 | f9851a52d3e57a6cc8a0b8b3266dc2fe186318ef |
| output/continuation-spin-operator-and-pin-response-2026-10-09.md | 12112 / 167 | 同上 | 98be73b64563901df55659790dafaabb529ff906 |

两者均在3.3.3，已在前一单独intake完整读361 LF并逐字匹配tree99753b7bdd9122a03fb3e18b40163f42057fff52；本次复核原身份，不扩成链接底稿阅读。对应完整SHA分别为a5f7b3c25ee8a2c50172735851f86d7262eefd51832e08a4404666bc2cd27a75和4b21b0981195bc567076e82caf3d130af4f0e8ff57c04144565cb31514112dc1。

WTC/IFP仍是同SQ、原deficit collapse及确定源尾/完整bulk范围；SOC只限制相应direct线性证书，pin正均值仍未付。这些只是先前报告级地图，没有倒加到BK或PV的数学前提。

## 6. 执行和后续使用

prepare_batch31_source_preparation_response.py只做身份、原JSON字段重构、按blob分组及缓存树比较，使用uv run --no-project python；一次运行成功。没有数学程序、有限图枚举、符号计算、模拟或旧checker重放。本次metadata阶段没有失败写入或修改旧件。

主JSON较长，是为保留全部89条原记录及各自读取/角色/历史绑定而作的明确选择。后续canonical index可引用去重身份，但不得丢弃actor-specific occurrence或把本准备的元数据阅读计成新数学全文阅读。任何新的B31远端绑定、root自身读域和整组报告转录审查都应另记，不回写本冻结准备。
