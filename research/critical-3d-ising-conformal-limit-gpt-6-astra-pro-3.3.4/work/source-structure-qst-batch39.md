# B39 QST 六原件的来源结构准备

Unit **Ising 3.3.4**；准备者 **audit_scale**。本件是文档、身份和来源结构的元数据证书，结论为 **PASS**。本件不是数学审稿，不新增 QST 或祖先审稿票，也不构成 B39 已采用、已发表或已选出版父的记录。原题仍 **OPEN：未证明，也未反驳**。

本包严格限于 QST 作者三件和 response 完整非作者审稿三件。作者冻结时的 `review pending` 与审者后到的完整 `PASS` 分别保留，历史对象未更新。本准备新增的 memo、结构 JSON、freeze 三件不加入下表六原件的计数。

| 六原件，scratch 根目录内 | Bytes | LF | Git blob |
|---|---:|---:|---|
| `next-batch-full-common-stop-fresh-spin.md` | 12079 | 95 | `0ae74c68f7692adb94d2798277bb5fb2ac6bf3cc` |
| `next-batch-full-common-stop-fresh-spin-sources.json` | 31198 | 691 | `5d56e2430255915454aeff5492d755ae1198de64` |
| `next-batch-full-common-stop-fresh-spin-freeze.json` | 4316 | 76 | `c6fee2a39b7454b19f683c71c986492adbf0a043` |
| `review-next-batch-full-common-stop-fresh-spin.md` | 13359 | 91 | `a004a1284ea4ad5cd54b0d6720eb9c4da4baf0cf` |
| `review-next-batch-full-common-stop-fresh-spin-sources.json` | 74067 | 1671 | `b10d38df2aebcf55587026e9c44a844a3c22ae4e` |
| `review-next-batch-full-common-stop-fresh-spin-freeze.json` | 5083 | 112 | `454817b4b4b02a4c97a5547e42d375522191961e` |

合计经实际原字节核算为 **140102 B / 2736 LF / 0 CR**，与任务估值相同。结构 JSON 的 `packet_originals` 保每件完整绝对路径、bytes、LF、CR、Git blob 和 SHA256；freeze 再绑定这六件及准备结果。所有身份均由真实原始 UTF-8 重算，未用标题、文件时间或来源自报代替原字节核对。

## 1. 角色和读取范围

Root 提出了实际完整共同停时组合及可数有限删边图耦合核的核心思路，是 QST 的数学形成贡献者，明确不能充当 QST 独立审者。audit_scale 核验、发展并撰写 QST，也是形成贡献者；此次自己整理文档与来源不产生独审票。audit_response 未参与 QST 形成，在作者冻结后完成完整非作者审查，给出 PASS、零必修；本包保留的 QST 完整非作者审稿属于 response。native 的旧 OQ／KS 阅读、N 作者身份不产生新的 QST 审稿票。

旧来源的地位继续按各自假设、正文、证明和来源判断。QVL 与 OQ 的既有非作者审者保持原身份，MC 的 SELF 文件保持自审；FT 比较不变成它更强拓扑结论的采用。Root 对旧 N-v2 的独审不因其进入来源表而成为对 root 自己参与形成的 QST 的独审。审者表中 `source_roles_unchanged` 的原作者措辞也按原字符串保存，不能把其中 “Own” 一词自动解释为审者的新作者身份。

本任务完整解析并核对作者 691 LF 与审者 1671 LF 两本来源账的全部结构、头字段及完整源记录。所有22条顶层记录的 reading、role、purpose／use、祖先票字段以及嵌套历史 B37 记录均实际读入；审者内嵌的完整作者结构与已经读取的作者对象逐字节同一。两个 freeze 的完整76＋112 LF字段也已读。源正文在此任务仅作原字节身份检查，不新增源数学全文阅读或 primary 审查；此前作者与审者的实际数学读域保存在各自原账，不能转记给当前准备者。

作者原阅读账保六篇全文1082 LF、两处选读125 LF、共1207 LF，以及两件保留上下文287 LF。审者原账保冻结前单独来源准备696 LF、作者冻结后全文 FT172 LF、保留全文上下文1058 LF；其中 KS 选读106与保留全文146有重叠，不能相加冒称独立页面。N 主文和审稿选读仍分别限其实际原范围。原 B37 的 FT metadata-only 记录未因 QST 后来的 FT 全文读取而改写。

## 2. 无损结构与精确分口径

`batch39-source-structure-scale.json` 的 `preserved_ledgers` 保留两个实际 schema：作者的顶层来源键是 `sources`，审者是 `reviewer_sources`。每件保原 `original_key_order`、全部非来源头字段 `original_header`、完整来源数组 `original_sources` 和原来源键名 `source_array_key`。恢复时按原键序遍历：来源键放回其完整数组，其余键取完整头字段；以 UTF-8、`ensure_ascii=False`、`indent=2` 和末尾 LF 序列化，得到与原文件完全相同的字节。不存在投影后丢掉 role／reading／use 的情形。

审者头字段 `author_ledger_original_structure` 内嵌的完整作者对象按同样格式单独序列化，亦与原作者账原字节相同。两个原 freeze 则完整保存在 `preserved_freezes`，含各自原键序和未改原对象，同样逐字节恢复。嵌套的大小写、列表顺序、null、pending、原主体及历史自检字符串均不改。源结构文件不复制4.5 MB完整树，只保树文件身份、必要叶匹配及恢复算法。

| 口径 | 实际结果 | 不能混同的范围 |
|---|---:|---|
| 原作者／审者账 | 2 | freeze 不是新增来源账 |
| 顶层来源 occurrence | 22＝10＋12 | 审者内嵌作者10条不再加进顶层 |
| 顶层唯一来源 blob | 12 | 含两个历史上下文，不等于12个新定理 |
| 顶层原显式 canonical 绑定 | 18 | 作者8＋审者10；这是重复 occurrence 口径 |
| 顶层原 null | 4／2个唯一 blob | QVL旧合同、FMV上下文各在两账出现一次 |
| 原四个 JSON 内完整递归 local 身份 | 88／27 paths／27 blobs | 范围仅两账＋两freeze，不无限递归追依赖 |
| 显式 canonical／history 声明 | 42次／10个唯一 ref-path-blob | 包括原内嵌和验证列表里的重复声明 |
| 这些显式声明涉及的历史 ref | 1 | 全部是固定0f69；没有未来 B39 ref |
| 固定0f69全树旁匹配 | 18个绑定occurrence／50个唯一路径 | 含大量 deep mirror，不是50个canonical证明 |
| 原 B37 内嵌来源记录 | 4 | QVL、review、KS、FT旧读域原样保留 |
| QVL外置原件／导航恢复 | 4／2 | 独立于顶层来源和递归local计数 |
| QVL外置peer账／其中来源项 | 2／32 | 仅metadata，未加入22顶层来源 |

88条递归完整 local 身份按原文件分为作者账19、作者freeze2、审者账61、审者freeze6；27个不同本地对象全部实际核验五身份。头内的保留合同账／freeze、来源容器、审者此前准备三件、FMV／CDT审稿来源锚点及审者元数据 helper 都保留原用途；它们不是额外顶层来源，helper 只检查身份，未执行。头内来源角色和原 reading 信息仍可从完整保留头字段恢复。

## 3. 历史树、旁匹配与 QVL 原始四件

唯一使用的完整历史树是已存 `batch35-intake.json`，main **0f69e1252499d10e4ca9a07afd793b5ed85b4745**，tree **f4f41f54cf39ab71b17a23f7c8e017c63272106b**，**10435 blob leaves**、`truncated=false`。树文件自身五身份重新核同；ref、commit、tree与来源声明一致。42条显式绑定声明全部核 blob／size，并登记实际叶mode，去重后的10组 canonical/history triple原样保留。未访问更晚 main，也不把0f69称为未来 B39 intake或出版父。

对12个顶层唯一 blob另在该固定树中进行完整只读旁查，共50个不同路径；其中只有原明确选定的10组是该口径的 canonical/history triple。OQ、其审稿和 N 等在同行深层 input 中的同 blob 镜像仅作为匹配路径登记，不升级为独立成果。两个上下文 blob在这个历史树中无匹配，原4处null保持；它们是否在后来别的批次发表，不改变原冻结账。

QVL 外置容器 `batch37-qvl-scale-0f69-frozen-manuscripts.json` 保四份原始 content 字节：QVL115 main、作者metadata、QVL116 review、审者metadata。逐件重新计算并核同完整五身份。作者、审者 canonical 文本仅各移除原记录给定的唯一两行导航文本，在内存中恢复到真正已审原文身份；没有更改缓存或声称两个不同版本具有不同数学定理。

外置作者账的数组必须按真实 schema 分别数 `adoptedAndComparisonSources=10`、`backgroundSources=9`、`additionalBoundedSearch=3`；外置审稿账的 `sources=10`，合32。这些外账的原顶层键序和状态在结构文件中登记，完整原字节仍位于绑定的容器；这不等于当前准备者重读或独审其全部数学来源。其历史更早 ref 的读取行为保留在外账内，本任务不另取 e5d 树或 primary 返回体，也不把它们纳入本任务42条显式历史声明的计数。

## 4. 历史、执行和后续使用边界

两本原来源账与两freeze的完整 execution 字段均保留。作者的输出截断及补读、冻结前一处 `\qquad` 排版修复和有限非负 probe 常数澄清，都保持原历史；审者已有自己的元数据 helper一轮成功／零失败也按原freeze保存，未由本准备重跑或替换。

本任务初次把两账的大段元数据合并显示，返回体被截断。随后作者完整reading／role行、审者全部头字段、12条审者reading／role行及两个freeze都用有界投影完整补读，没有依截断中段声称已读。新建自己的准备脚本第一次执行，在外置peer数组计数处断言失败，原因是按名称包含 `source` 的启发式漏掉了实际 `additionalBoundedSearch`；当时尚无输出写入。检查实际数组键后，改为上述三个确切作者数组和一个审者数组，第二轮所有身份／恢复断言通过。此为新元数据代码的schema修复，没有改任何来源、冻结件或数学结论。成功和失败均记录，不称自己首次执行即通过。

所有 Python 均用 `uv run --no-project python`。数学程序、枚举、模拟、旧checker、收到的helper执行、远端请求、repository写入、其他unit写入和冻结原件修改均0。本准备只新写scratch；原六件在freeze前再次核同。新结构与memo完成读回后由单独freeze绑定，不自填递归自哈希。

本包供 root 后续 B39 整合使用：它保持同一个实际 proper Q、物理有限删边图及完整共同停时的既有QST合同和完整非作者审稿记录，不为这些数学结论增加一次作者自审。它不转为原P完成测度、生成流的条件自旋、任意无限删图自由律、额外CP删除付款或新尺度极限。B39 intake、subject/nav、保护父树、CAS、完整原文发布读回与收据都仍须后续实际完成，本预备件不预填。
