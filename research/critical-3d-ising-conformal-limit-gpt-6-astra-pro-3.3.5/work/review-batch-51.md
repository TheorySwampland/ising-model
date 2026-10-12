# 第51批冻结版采用核对：存在一项发布计数必修

核对者：/root/review_leaf_norm_final。日期：2026-10-12 UTC。对象：第51批首版报告、source、三导航及其冻结采用包。

**结论：REQUIRE REVISION。唯一必修是拟发布树的两个计数多算 1；当前冻结版不能作为全部采用检查通过的版本。** 数学说明、THS 采用范围、来源身份、原件与归档字节、复现和票数边界通过。这个结论不撤销 THS-author-v1 已完成的那一张完整独立非作者 PASS，也不新增或重投数学票。原三维非高斯共形全标度极限仍 **OPEN**。

本轮仅新建本审稿，不修改报告、source、导航、控制记录、THS 数学对象、其他 unit 或远端。后续修订须另立版本并按新的实际文件集合重新核验；本审稿不预先采用任何后续版本。

## 1. 唯一必修 R51-1：最终 blob / entry 计数

我完整解析实际基线及 25 项预清单，并从 Git tree 编码重建 root、research、own 及 own 的全部 6 个子树。基线确为：

| 对象 | 实际身份或计数 |
|---|---|
| 第50批实际 commit | `774e457522af712e2ed4eb56d7d2cbe8f9341ff6` |
| root tree | `298ea6d8703ba5daae7aa9876fe5dc0122dff76d` |
| research tree | `fbee5f72026eb02b765820ae96c96f5934d8a2d0` |
| own tree | `ffaf5a1ffebf72bf67210488e4661140f4c2dab9` |
| own 基线 | 749 blob + 6 tree = 755 entries |
| 25 项 pre-review manifest | 22 个新路径 + 3 个既有导航替换 |
| 加入本审稿后的首版集合 | 23 个新文件 + 3 个导航替换 = 26 个变更 |

因此首版集合的最终计数应为

\[
749+23=772\ \text{blobs},\qquad
755+23=778\ \text{entries},\qquad
6\ \text{directories}.
\]

冻结 `input/batch51-source.json` 的 `publication_policy.expected_own_blobs=773`、`expected_own_entries=779`，以及冻结 `input/README.md` 新增段中的“773blob/6目录共779项”，各多算 1。三个导航路径本来就在基线中，替换它们不会增加 blob 数；新 runner 所在 check 目录也本来就在远端基线中，先前本地未物化不构成新增目录。预清单没有另一个可解释该差额的新路径。

**必须另版修正这两个计数及所有绑定它们的派生元数据，并重新冻结实际最终集合。** 若另版保留本首版报告/source/本审稿，同时再增添修订件，则不能直接沿用这里针对首版 26 项集合的 772/778；应从另版最终 manifest 的路径集合重新计算。不得为消除差额而回写 THS 冻结包，或把未列入 manifest 的文件默算进发布集合。

本轮发现的是发布描述及门禁元数据的确定错误，不是 THS 证明错误。报告正文没有宣称本批已发布；本审稿也不确认任何远端提交或 main 更新。

## 2. 本轮实际人工阅读与复用边界

以下人工阅读均来自本核对者自己的完整工具输出，没有从作者/root 的“已读”声明获得自己的阅读经历：

| 内容 | 本轮实际范围 |
|---|---|
| 根 `ising-model/AGENTS.md` | 全文 31 LF；AGENTS2 正文未读 |
| 第51批报告 | 全文 161 LF |
| 第51批 source | 1–180、181–360、361–511；全文 511 LF |
| 三导航变化 | ENTRY / README / input README 的完整 diff，分别 21 / 18 / 19 LF；没有把 diff 阅读写成导航全部历史正文重读 |
| THS 主要作者接收 | 全文 92 LF |
| 已完成的本人的 THS 数学审稿归档 | 本轮再次全文读取 212 LF |
| 新仓库 runner | 全文 100 LF |
| 新复现结果 | source 内嵌完整对象，并另读实际 27 LF 文件 |
| recovery 与两份 staging 程序 | recovery 全文 7 LF；stage_inputs.py 全文 71 LF；complete_staging.py 全文 31 LF；只读未执行 |
| report-freeze / pre-review manifest / navigation-record | 全文 313 / 202 / 50 LF |
| root THS reception / 第50批实际 receipt | 全文 212 / 157 LF |

`baseline.json` 的全部 6250 LF、copy-record 全部 19 项、new-link-record 全部 46 项、原 freeze 的全部 19 项、新 evidence 的全部 19 项均完整程序解析。原始字节、LF、SHA256 与 Git blob 逐项计算、交叉比较；这些动作不等于逐行人工阅读全文。证明数据 JSON 本輪完整解析，实际具有 333 个 case、113 个表及 1581 对存储整数，未重跑数学算法。

此前本人与 THS 同一持续会话中已经完整审读正文 342 LF、source 221 LF、freeze 239 LF、作者 generator 260 LF、helper 211 LF、不同算法 verifier 325 LF、新 harness 187 LF、新结果 323 LF；已完成新路径的精确逐系数重建。该完整审查及其原有唯一一票在这里复用，不重投。原系数 JSON 当时人工只显示 1–90 LF，另人工读了正文代表性 14 对系数；完整 10380 LF 的解析与全部系数核验是程序完成的，不宣称逐位人工读完。

旧依赖阅读仍限于原审稿准确记录：MCC 1–135 与 360–420，TMC 1–116 与 150–363；RP 是本人此前 LSN 审查中实际完整读过的 1–267 LF。没有在本轮把这些范围升级为其他祖先的完整重审，也没有新增外部论文阅读、其他 unit 数学采用或浮点实验。

## 3. 数学采用说明与原唯一一票一致

报告和三导航正确保留了 THS 的有限范围：同一九点 theta 图、全部耦合 \(J_0=\operatorname{arsinh}(1/2)\)、根 0、更新坐标 8；环上八个场共同为任意有限实数 \(H\)，更新场为任意有限实数 \(s\)。九个原源端点含重复根，与常数及 36 个非空删根树路径命中标记相乘，正好 333 项。结论为原曲率量严格正，对应 posterior mean 坐标的凹性。

报告保留完整 source-plus-vacuum union 根分量和无限整数占据，没有换成简化连接事件。原 \(Q_{xa}\) 的 \(Z_{\mathrm{outside}}(0)^2/[G_{xa}Z_V(0)^2]\)、原 \(R_C\) 和所有半分区的 \(2^{-|D|}\) 规范化均保留。曲率的精确正因子是 \(4z^2/[G_{xa}(A+zB)^4]\)，包含任意有限更新场。连通染色系数 \(2^{1-|C|}\)、缺席/正偶/奇的 \(1,1/2,\sqrt5/2\) 无限和及 \(2^{18},2^{10},2^{58}\) 缩放，均与原审稿核过的 THS6–14 一致。

报告给出的 reciprocal 中心 16、零次/32 次系数为零、\(Y=X+X^{-1}-2=4\sinh^2H\ge0\)、次数至多 15、正 content 及 \(A_n>0,B_n\ge0,B_0=0\) 均在原完整证书范围内。333×33=10989 个展开系数位置、113 个 primitive 表、1581 对整数、次数分布、最小正常数项和三种 content 统计没有被误改成浮点采样定理。证明类别仍是有限 exact computer-assisted 代数证书。

THS4 的零场森林路径式及 THS5 的固定 \(D\) 完整有序 Gram 正锥保留原 \(q_jq_k\)、所有根行列、对角线与非对角两个次序；没有加入删除矩阵 PSD 假设。原固定 source 的混合权不依赖场。允许的顺序始终是先固定 \(D\) 求曲率，再乘同一场的 \(Q_a(D)R_D^2\) 求和；报告没有把随场移动的 \(R_D^2\) 当作固定标记微分，也没有称该配对式为整个 pair 对象的二阶导数。

一般独立 signed fields、其他根/更新坐标、一般耦合、质量/删除标记产品、九维实际 Gaussian-mixture 输出积分、\(\Pi_0\)、inverse-Gram、moving deletion matrix 与完整第四张量预算均继续 OPEN。TMC 否定所有递增标记的一般曲率推广，不因此成为真正 \(B/g\) 或全局固定标记 domination D 的反例。报告未越过这些界线。

## 4. 19 份精确副本、原 freeze 与反向绑定

19 份副本总计 **1,254,240 bytes**。逐份直接比较原绝对路径与 canonical 归档字节，全部完全相等；bytes、LF、SHA256、Git blob 也与 source、copy-record、report-freeze 及 pre-manifest 对应行一致。副本包括原 THS 正文/source/freeze、原完整独审与作者接收、完整系数、作者程序、明确不作证明的诊断、旧条件算法及报告、新 harness、新独审 evidence、独审原 replay 和第50批真实 receipt。

完整解析原 THS freeze 的 9 个冻结对象、3 个非证明诊断和 7 个旧输入，共 19 个互异路径。对每个原路径重新读字节计算身份，并逐项核对：

- 新独审 evidence 的 19 个 `frozen_inputs` 与 freeze 身份一一相等。
- root reception 的 19 个 `protected_original_bindings` 与同一集合一一相等。
- root reception 的 7 个接收对象与 source 内嵌对象相等，且都吻合实际文件。
- evidence 另列的 freeze / coefficient / verifier / harness 身份均分别吻合实际归档文件。
- 原 source 的 7 个旧来源记录按其实际提供的 bytes/LF/SHA256 核验；没有把该表未提供 Git 字段误当成不匹配。

source 逐份保留原绝对路径到 flat canonical 路径的映射。12 份原 freeze 数学/诊断输入由本批新副本承接；7 个旧输入由既有 canonical TMC 正文/source/freeze、RP、MCC 和 batch43/batch48 程序承接。所有关系都已逐字或按明确的原缓存关系核验，没有靠文件名猜测替代身份。

RP 实际缓存维持 15924 B / 267 LF，SHA256 `1db743cfe0728db9cf90b8f0cd2cf3f209285f8293bb4f354144a8b7dfab4522`，Git blob `27a05bdaafafd6ee72c9e401e6d8c465f30edc1a`。只在内存去掉恰好一个最终 LF，得到 canonical Git blob `016dbf0d0bddadbda6910aa0f24852657732f497`。没有写回规范化缓存，也没有改变 freeze 所绑定的实际字节。

## 5. 迁移复现与历史运行记录

新 100 LF runner 的完整人工审读确认：以自身路径定位 unit，只读取固定 SHA256 的 canonical certificate/verifier；禁用字节缓存，拒绝 `-O`，要求输出目录尚不存在且位于 unit 外。在调用冻结 verifier 的 main 之前重绑定 SOURCE/HERE，运行前后校验两份输入不变，并核实际输出的 333/113/1581、最小正常数项及重建多项式 SHA。它不导入作者 generator/helper 或历史浮点模型，也不写回默认冻结结果。

旧脚本原来的相对路径保持原字节；归档它们不意味着按新 flat 路径直接执行。新 runner 解决的就是 certificate/verifier 的独立迁移入口。不同算法 verifier 的数学归一化及 33 系数比较由本人的既有完整 THS 审查负责，本轮不重复执行该算法。

root 的实际成功运行记录完成于 `2026-10-12T13:20:18.914769+00:00`。我已读取整个实际结果，并确认 source 与 report-freeze 内嵌的完整 JSON 对象与它相等，身份也一致。结果为 PASS，333 cases / 113 tables / 1581 pairs / 10989 展开位置，规范重建多项式 SHA256 为 `94de1d1e1aa1f95cfbcef7c2cdbd75c853394c24f3045198ea423c7af33d03f5`，与既有独审结果相同。这是 root 的迁移复现，本轮核对者没有新执行数学，也不由复现新增数学票。

实际迁移 raw replay 与原独审 replay、旧条件报告均逐字相同；这是冻结 verifier 的确定模板输出。模板中的旧作者侧状态和历史阅读经历不能冒充 root 或本核对者的新增阅读及审票。新独审 evidence 和原完整审稿才记录既有独审者自己的检查与唯一一票。

staging/recovery 叙述与完整已读程序一致：初次完成 19 份精确副本后，写 runner 因本地 check 目录尚未物化而失败；之后尝试调用缺失 runner 也没有进入数学程序。complete_staging 仅逐字检查既存 19 份副本、补建目录和新 runner、写新的控制记录，不重写副本。实际成功数学复现随后发生一次。该历史是本次交接和冻结记录所记；本核对者不冒称亲历原失败进程，也没有重演故障。

主要作者 advance_matrix_marks 的 92 LF 接收确实接收既有完整独审；root 的森林路径、正锥和完整有序 fixed-D Gram 贡献明确为共同作者贡献。原 uniform_slice_audit 条件检查、作者接收、root 接收、迁移复现与本报告核对均为 **0 张新增数学票**。冻结 source/freeze 与原证书中的 pending 保留原时刻，不回写历史。

## 6. 基线保护、导航与链接

第50批 receipt 6147 B / 157 LF 的原件与本批副本完全相同。其 commit/tree 身份吻合 baseline；13 个原 raw-readback 记录各自与 baseline 相应 blob 一致，旧三导航使用保存的 before 字节核对。这里核的是实际 receipt 和本地/基线绑定，没有新访问远端或继承 root 的远端读取动作作为自己的读取。

本轮以 mode/type/path/SHA 精确保留 746 个旧非导航树条目。它们中实际本地物化 174 个：164 个直接匹配 canonical blob；另外 10 个仅为本已存在且未改动的单最终 LF 缓存差异，内存去掉该 LF 后均匹配基线；其余 572 个未本地物化，只核树条目保留，不声称重新读取了全部字节。10 个缓存路径为：

`input/problem.md`、`output/batch-37.md`、`work/actual-source-order-obstruction.md`、`work/gram-component-second-moment.md`、`work/gram-deletion-covariance-fee.md`、`work/gram-likelihood-forest-payment.md`、`work/nonisolated-root-hessian-payment.md`、`work/posterior-martingale-budget.md`、`work/review-nonisolated-root-hessian-payment.md`、`work/root-pair-posterior-budget.md`。

本地全部已物化旧非导航文件没有其他字节差异。本轮没有改它们，也没有把它们加入新 manifest。root/research 共享对象与另 13 个 unit 的条目不在拟变更集合中；本轮只检查已给基线层级，没有读取其他 unit 数学正文或修改其内容。

三导航实际 before/after 字节分别匹配 source、navigation-record 和 report-freeze，重新生成的完整 diff 与保存 diff 逐字相等。改动只有插入第51批段落及把 ENTRY 的第50批标题改为历史记录；其余旧内容保持。唯一语义必修仍是 input README 新段的树计数。

从报告全部 Markdown 链接和三导航新增行重新提取，得到与 new-link-record 完全相同的 **46 条链接多重集合**。写本审稿前 43 条已解析，其余 3 条都指向本审稿，分别位于报告、ENTRY、README。本文件落盘后须在最终只读核验中确认这 3 条也实际存在，不把 source 中历史 pending 改成事先已通过。

## 7. 本首版冻结身份

以下是本轮实际计算并交叉绑定的关键身份。Git blob 均对真实文件字节计算。

| 对象 | bytes / LF | SHA256 | Git blob |
|---|---:|---|---|
| output/batch-51.md | 10824 / 161 | `494c01cc831bbf1730dad859c7ae8e9f1c94e1930e0d3e9637c06895b739b80e` | `1344e144636a916ac296b69aad6574673e33aff9` |
| input/batch51-source.json | 25170 / 511 | `80d238d457889252d55bbce3779f59d6a318c4e7547dacb059702d4454252ad2` | `d1dd6c70c1ab5302668013376701241cabeccd6a` |
| work/review-theta-uniform-slice-hitting-curvature.md | 20163 / 212 | `7a1e41bf4bfbbb818a7ef6691fae6ae1bed7e5f14a675aba5f570718ca0417cb` | `60ac8a9d650cc61ec07c7ab7b461d214bb3adb3f` |
| work/theta-uniform-slice-hitting-curvature-author-acceptance.md | 9989 / 92 | `c80292ec698a02ec78138bdaa821945ae697a648bd293c47509f701a00635f88` | `17a675469607d5f711dcd1b7d6e6f21b68bb0599` |
| check/reproduce_batch51_ths.py | 4028 / 100 | `c367c69e96941a51d34cc3242980bb28dc7eda4fc40038574637202a9fb1500b` | `28c3a17a12199e04629811dcdc7927154f55d073` |
| input/batch50-publication-receipt.json | 6147 / 157 | `df1f15c6cd16335959cc870b051e0b1a63ba9bfd5958d76c3629f3b89db6e41b` | `e8bd7fbc711165280abab72e2db2726165f899a0` |
| ENTRY.md（after） | 60158 / 396 | `8fb1498752d66b0ac115e3f465c11aced717fad403328f57c41876ecf32ed73d` | `b748df112a9781e700280220ad419ff28eb978a6` |
| README.md（after） | 80663 / 468 | `20a8bdb16d84f248d46ab9a8d83414fc110ecd2dc6e8b0b79c850912f64311bf` | `9d1c52848c6d2e5622cadb5471e9e1932532571e` |
| input/README.md（after） | 64490 / 443 | `920b50d653d9abea94cd1d9e348b209085189c12c0e7ff0ffa1f8865fe52b09c` | `8ed7ecd59690cb99ee11ba0d929c31e0e1f5ec48` |

控制记录位于 unit 外的 `batch51/`，全部只读。下表给出本轮绑定的完整控制身份：

| 控制文件 | bytes / LF | SHA256 | Git blob |
|---|---:|---|---|
| baseline.json | 252637 / 6250 | `f5402ffff1a370833b6a0116a6c776ef9f6aad85009db2aebc32e620c1a92fbe` | `734b1508d1fd433a3054d966537f352e7761e1ca` |
| report-freeze.json | 14380 / 313 | `85cd520c3118f06e4118ca992c416b47027510e6a4f596383cf91c48fb37be73` | `f174cea060cd2296ea19c25235667334c2630f07` |
| copy-record.json | 8657 / 192 | `d4dc1949ce4d8cf3b78829d82c006453eb8db13a64bf577aef418217e58807dd` | `884f40ac9c43022a410b36a961f3d73f342f45d2` |
| runner-record.json | 220 / 7 | `06c15d5c20fb08c4abebbd7932c814cc0d8a9f1e59caabf5655907bc658335f7` | `87f9c945274f68da0e85e2c360e754a79aaa3784` |
| navigation-record.json | 1658 / 50 | `8a7dbb8c9569bac25fe77dc0bd74d82234118568423a1b3963daf0208e07bca5` | `d91765194eb3205c6ef0849bac13fb5ff4453b65` |
| pre-review-manifest.json | 9147 / 202 | `5a20dc5344357da8ec8c889248d0b2852b527f0278f97ef9e57b366e02f8f28b` | `a5131a4ad44b3d8f01f977163da4c19cfaf8c474` |
| new-link-record.json | 8901 / 278 | `ca054167e773196ad7b631cc7c4afdac45855e727a2ae92092a598ce644789d4` | `3f234bd3d9833e23f4252aaaba8ea80176babdd2` |
| ths-reception-confirmed.json | 9083 / 212 | `d12eda7caa4376b1bc08ea3a8898e7ae720f5b037493a2b22dbeb641f8adb86b` | `fd3268c0d4a1e5dd3c23c468e26f8a93eead9ec9` |
| staging-recovery.json | 537 / 7 | `909ed7754e25db27d4a9c8227f400bc936cd56def31d756495a4723eafbd15de` | `e47feadc5769c93ba2c75b367dc359d2c3b1c5a0` |
| repository-reproduction/reproduction.json | 1371 / 27 | `30d83f82090bfa7ade771c48236ff826ad546c667899bf10ad031c826cb24b45` | `409b85b0ee65dff6ff31e88b52c7d0a0771320eb` |
| repository-reproduction/historical-verifier-replay/independent_verification.json | 4888 / 172 | `62323dd8db19dfcb12e4508592ea910c7dff67a2207e4b98837244815ef6bbdf` | `168c38c74519ab3d1c5ee0af6de0c42bb1a229b9` |

## 8. 最终交接条件与判定

本首版只有 R51-1 的发布计数必修；其他已具体要求的采用范围均完成核对。THS 原数学包仍为原有唯一一张完整 PASS，本轮新增数学票 **0**，未重复数学测试。原三维完整目标以及一般场、质量产品和实际 \(\Pi_0\) 预算仍 OPEN。

最终交接在本核对者实际全文读回本文件、再次计算全部冻结/副本/反向绑定和控制字节、确认 746 个旧非导航树条目及物化范围不变、复核 46 条链接全部可解析后发出。本文件最终 bytes/LF/SHA256/Git blob 和终验时刻在交接消息单独给出，不作自引用散列。即使这些完整性终验通过，也不把已发现的 773/779 计数错误改判为 PASS。

