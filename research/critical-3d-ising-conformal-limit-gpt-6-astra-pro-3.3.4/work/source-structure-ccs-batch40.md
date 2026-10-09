# B40 CCS 来源结构准备：仅元数据

2026-10-09 UTC；Ising 3.3.4；准备者 audit_native。当前结论是来源结构与身份核验通过，**零新增数学审查票**。CCS 的既有完整非作者 PASS 归 audit_scale；此准备不再证明 CCS。原始问题仍 OPEN。

本次只新建 scratch 三件。六件原 CCS 主稿、独审、来源账及 freeze 全部不改；TCM 及其他旧冻结件不改。当前 B40 intake、ref、tree、publication parent 与 current-side bindings 均为 null，未请求 live main。

## 1. 六原件与真实角色

| 原件 | B / LF / CR | Git blob | SHA256 |
|---|---:|---|---|
| next-batch-common-center-schwartz-fresh-spin.md | 17019 / 199 / 0 | `900c440bbf635cb33cd516ff22e14312c1da9354` | `1d34f4339a0b7b6eb6f687e352763911fc2d1c323a64d786f1311c0b7b942793` |
| next-batch-common-center-schwartz-fresh-spin-sources.json | 26221 / 600 / 0 | `6827ae1b7c04384d58cd7d34c4018ef6711b0171` | `b54e7803a9d7d1c38d72594851d2dbe68eb5b6b7a155c26ef77671371e41be5b` |
| next-batch-common-center-schwartz-fresh-spin-freeze.json | 4696 / 94 / 0 | `3bfa9b68542b30d67a1026271076bf4a6636ea4b` | `0d76a64e758aaa8d7c747d08142f10202673835bc4bf33ee8b8673614bfac06c` |
| review-next-batch-common-center-schwartz-fresh-spin.md | 15947 / 123 / 0 | `4e3e9f2bb73ba0ffe7c5ccf0f3d1b5dce39d42f8` | `c2d71ffda5c89edd67beaf845e314cc64cb8dd03f0993e36906bad605126b611` |
| review-next-batch-common-center-schwartz-fresh-spin-sources.json | 76294 / 1655 / 0 | `8ea9e195b361d777c97d0306a4ef33a12df77575` | `c36715d2bfd4dabe9d2765f94a3a46b752695ee1053c0f8d495dfa512f414076` |
| review-next-batch-common-center-schwartz-fresh-spin-freeze.json | 5208 / 108 / 0 | `4374948e4d871a16dfc088a6393d0be72d690dad` | `feb791d2224aea7a3481bb8fd13c91ccfe708ddb64b604117e61d7e4bb425042` |

六件合计 145385 B。审者 freeze 本体的独立 handoff 身份由 root 在本任务中确认，匹配这里的 5208 B / 108 LF / 0 CR、blob 4374948e4d871a16dfc088a6393d0be72d690dad 与 SHA feb791d2224aea7a3481bb8fd13c91ccfe708ddb64b604117e61d7e4bb425042；其自体不递归包含 selfhash。

Response 是 CCS 的合同核准、发展与成稿作者。Root 给出条件整数平移、好/坏中心和四标记尾的具体证明纲要；native 先前给出 common physical-mark-center 路线提示。三者均保留形成边界，不作本稿独审。Scale 的 CCS 完整非作者 PASS 保留，同时保留其旧 QST/MPK 等形成角色，不为这些祖先增票。

## 2. 原账可逆、字段不改

作者和审者两账的真实 source-array key 都是 `sources`，各 12 条，合计 24 次直接来源出现、12 个唯一 source blob。它们不是 24 个不同来源，更不是 native 的 24 次新 proof reading。两账完整非 source 头、原 key 顺序、原 source 数组顺序、每条完整 record、actor/reading/role/use 原文、原 null 与历史 pending 均保存。审者的原 pointer `/original_author_sources_record/sources/i` 与作者第 i 项、角色和 binding 逐一匹配。

四原 JSON 是作者 sources/freeze 与审者 sources/freeze。按原 key 次序合并 complete header 和原数组、用 UTF-8 `json.dumps(..., ensure_ascii=False, indent=2)` 加一 LF，可逐字恢复四个原文件。审者内嵌作者 sources 和 freeze 两对象也各自精确恢复原作者字节。作者的“待独审”历史状态不回写成 PASS；采用状态由既有独立审稿另行表达。

## 3. 直接计数与递归计数分开

24 条直接记录中，14 条有原 canonical binding，10 条保留原 scratch null。只遍历四个原 JSON 的实际值（含原内嵌作者值），得到 87 次完整 local identity 声明、29 个唯一 local path、29 个唯一 local blob；所有 bytes/LF/CR/Git blob/SHA256 与实际文件一致。新准备复制字段不再参与这些计数。

同一递归范围有 28 次显式 `(ref,path,blob)` 出现、7 个唯一三元组、2 个实际 ref。分别为 399c3ff0ed6749a2be6c0d6bb8cd93b88fb415fa 和 0f69e1252499d10e4ca9a07afd793b5ed85b4745。每项只对其原保存完整树作 path/blob/size 核准；旧 fetch pin 不改写，未声称这些是 B40 当前 head 或发布父。

两个保存树的完整原文件身份亦核准。这里核的是有限个已声明叶子和保存快照文件身份，不是重新从远端遍历或独立重算 Git 树对象。

## 4. 外置结构不混入 24 条来源

SFC/QST 的 8 份 supporting ledger/freeze 单独保留身份、实际顶层 key 次序及作者/审者各自的 metadata-reading 原值，只核结构，不展开为新增 CCS proof sources。

QVL 外置 frozen-manuscripts 容器另核：4 原对象，各原 content UTF-8 身份一致；canonical main/review 仅在内存移除原 LF3–4 的 publication navigation 后，各自精确恢复已审原正文，反向插回也恢复 canonical 字节，没有改缓存。两个 peer 原 metadata 的完整头与 source arrays 可逐字重建；作者数组分别为 adoptedAndComparisonSources 10、backgroundSources 9、additionalBoundedSearch 3，审者 sources 10，共 32 条**外置**出现。原作者阶段 pending 与原审稿 PASS、原 reading/role 范围保持。这 4/2/32 不并入 CCS24，也不使 native 获得其数学读取或祖先审票。

外置 QVL 信息来自原仓库内容；本准备没有复制任何完整 copyrighted primary 论文或新增外部 primary 阅读。较早 B39 计划仅作已保存外置结构定位，实际容器内容与两处导航恢复在本任务重新核验。

## 5. 本次实际读取与执行边界

Native 本轮只新读 CCS 主稿 LF1–18 和独审 LF1–18 的标题、角色及范围；未声称完整新读主稿 199 LF 或独审 123 LF，也未新增数学复核。两账全部 source reading/role/use 和完整非 source 头已查看，四原 JSON 全结构解析与逐字重建；两 freeze 全文显示。作者与审者各自 1446 LF 的原阅读始终留在原 actor 名下。

首次并列显示两账字段发生一次输出截断；随后分别完整显示审者所有头/canonical checks/supporting metadata、作者 source9–11 修复遗漏，来源项不重复计读。作者、审者此前各自的导航失败与显示修复作为原历史逐字保存，不混称本次执行。

全部 Python 使用 `uv run --no-project python`，只运行本代理新写的元数据 helper。数学程序、数值/符号计算、枚举、模拟、旧 checker、收到的 helper、远端 fetch、仓库写入均为 0。此来源准备不增加任何数学断言；Xi 的后续解析控制另行进行，不并入本包。

配套 JSON 的新字段和完整 memo/freeze 在手递前读回，最终六原件及全部已声明身份复核后明确冻结。发生修改需求时另立版本，不回写原件。
