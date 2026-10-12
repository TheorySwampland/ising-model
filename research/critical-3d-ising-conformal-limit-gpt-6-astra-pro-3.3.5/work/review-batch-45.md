# 第 45 批完整报告、来源与保存接收

Ising 3.3.5。接收核对者：`/root/review_source_defect`。日期：2026-10-12 UTC。本文件仅记录第 45 批采用包的完整报告、来源、版本、导航及保存边界核对；不构成第二次 TG 数学独审，不增加任何数学票，也不是第 45 批发布收据。

## 1. 接收结论与票数

**PASS：所核冻结报告、来源、TG 作者接收、原件复制、六项诊断无损归档、三导航增量和第 44 批收据相互一致，没有必须修订项。**

TG 数学结论沿用已经完成并实际全文读回的唯一一张独立非作者票：`work/review-triangle-block-current-domination.md`，36,107 bytes / 369 LF，SHA256 `e09c213ced1c0ae3e2fa00fdca6b993338941085a11b25767b502add3032ad04`，Git blob `a70062c8a71ffdd5423cc40f41e757cea98fe0d1`。作者接收现已另存闭合；root 的方向贡献、作者及 root 读回、本报告核对均为 **零额外数学票**，旧 RP/DC/AC 等票数保持。

本接收只允许采用精确的 TG-author-v1 及本批所列证据对象。ALB、未冻结四环 checkpoint、符号更新支线不作本批证明前提。原三维临界 Ising 非高斯共形全标度极限保持 **OPEN**。

## 2. 最终报告、来源与控制文件身份

以下均为本次实际读取及计算的冻结字节；本文件自身哈希不写入本表，以免形成自引用循环。

| 采用对象 | bytes / LF | SHA256 | Git blob |
|---|---:|---|---|
| `output/batch-45.md` | 10,622 / 198 | `eb16708b4bf834b0d87540f6bcd99a2b377c90ee04bd23370f468b5f6f0306e0` | `1cf0837e775c1e93e09c68c81350de5e8ca1b63a` |
| `input/batch45-source.json` | 19,331 / 321 | `c474dccb9600dd26fa15e1af61a6f9322664fab451dfcbf7f123113fefd563d5` | `d7d4d7dbd594712f34f1856fc3c02c06b4977d3c` |
| `input/batch45-tg-diagnostic-archive.json` | 30,563 / 75 | `2960e67adf418ff24c924364bb0612e270220841fecac3f80eb1cae13b6037ea` | `704fe74ef9115fbdf58c9d87132989c3cc99ba07` |

下列 scratch 控制记录均完整读取；baseline 是完整 JSON 元数据解析，不把 5,706 LF 树元数据解析称为同行证明正文亲读。

| `batch45/` 控制对象 | bytes / LF | SHA256 | Git blob |
|---|---:|---|---|
| `report-freeze.json` | 7,061 / 155 | `4676f42e22aa427bb4b78a69e7aa76e2723fe90b495060517f5ec6b9aaf5bc39` | `19bec9388a434dc016fdb4c75693251fe36e89e4` |
| `pre-review-manifest.json` | 4,230 / 98 | `04d2342961dbfb57d4d281bbb7f41910487b9176620f7144c6dcc3e6862802e3` | `0c883425ef1657652cf2a12654fffdb105a31b06` |
| `copy-record.json` | 4,409 / 89 | `7810b82d4124f6e2d3c2d56df7bd217ec51bb3601ec37e308535dae4f14e9f23` | `19fc84d65c329d239d724ee2a29618e7be2900b4` |
| `navigation-record.json` | 1,624 / 50 | `a63ed6d9dc3825b533bdf621b841861a53bdd81fea7537a36c6d964d323d23c5` | `3d0465460f32dde089292ffd9f1f7163acdfec1c` |
| `new-link-record.json` | 5,087 / 177 | `b3458854a648e7d6131ca87ec79b2b61c8ecebc2737ae29091d8f5ec6507363e` | `9e5cd3c7139183522154bc9319d04d3bdfb1f6f5` |
| `navigation-diff-ENTRY.md` | 2,089 / 21 | `a72c9247de86b6f4639e18a23ff46a469c2d706479f69400e30d41cc2e5ce65a` | `61983067ee6b836935ad4419de5cde600c2d310a` |
| `navigation-diff-README.md` | 1,703 / 19 | `6cf9a3c616a29d14716608591244382e6a9653fbc8ac75647d2e15213bc0375c` | `a0f5b719c6e9a794b5830f816b1b7f7c56e6fec6` |
| `navigation-diff-input-README.md` | 1,773 / 17 | `c97f9427d88d3272fc8b591ce7e0526baf57b44883a1f6ddae1ff41d5d58b99a` | `61cf7768f97935ae3b63fba87b7f0dd6b9e37815` |
| `baseline.json` | 230,549 / 5,706 | `6f3eabcef96844ed872eab10c91e70d4b6e5f4ca070faa5e260ad6d21b3e95fa` | `74a0900a8d8f4ee34eed37e640595d22294e08ce` |

## 3. 实际阅读、初稿修正与审查范围

本次完整实际读了最终报告 1–198 LF、最终 batch45 source 1–321 LF、作者接收 1–56 LF、第 44 批真实收据 1–177 LF，以及三份导航完整 diff 的 21 / 19 / 17 LF。完整读了上述 freeze、manifest、copy、navigation 和 link 记录，实际重算全部列出对象的 bytes、LF、SHA256 和 Git blob。另完整读了原题面 `input/problem.md` 的 20 LF。

本审查者在紧邻的 TG 独审中已经完整读并独立审计 TG 主稿 528 LF、source 226 LF、freeze 112 LF 和全部 TG1–46/无编号内容，也完整读过六件诊断原件。本次按其未变身份精确复用那份审票，不把复制核对算作又一轮数学独审。RP、DC、AC 在 TG 独审中的完整阅读范围，GL 的本轮定向范围及 MC 的既往阅读，都沿用那份独审 §3 的精确登记；此报告接收不虚报新亲读所有祖先证明。

root `AGENTS.md` 已在同一连续工作链完整读过；本次未读 `AGENTS2`。没有重新搜索全部其他 unit 的证明正文，没有执行任何数学数值程序，也没有浏览或操作 remote。所用程序只做字节、JSON、树映射、diff、链接和无损还原核对。

预审草稿曾为 10,611 bytes / 198 LF、SHA256 `1e210ff9636de018ee4c433757b2bceec36e17c944c205bb4c9d65fcb35358d1`。我指出其 \(Q_k\) 混合应显式限定 \(G_{xk}>0\)，以免零相关时出现 \(0\) 乘未定义的 \(Q_{xk}\)。root 在正式冻结前改为 \(\sum_{x:G_{xk}>0}\)。对最终文本只逆转这一处域标记，即实际还原上述预审 SHA；因此这次预审到正式冻结的差分已精确闭合，净增 11 bytes、LF 不变。\(Q=\operatorname{diag}(q_i)\) 和 \(d_C\) 定义在本次已读的预审稿中就已具备。TG 冻结数学正文及其来源没有随此报告修正而改动。

## 4. 报告采用的忠实性

| 报告部分 | 与精确 TG 审票及冻结正文的对照结论 |
|---|---|
| §1 原目标 | 保留规定临界自由边界态、同一 \(c>0\)、\(\Delta_\sigma\in(1/2,1)\)、全部实网格趋零、不取子序列、全部混合实 Schwartz 矩、非高斯、OS、二点归一化与完整 Möbius 协变。原题面仍是权威范围；有限图进展没有替代它 |
| §2 原分量 | 外域 \(Z_{\Lambda\setminus C}(0)^2\)、原 source-plus-vacuum 完整 union、重复根标记及零相关 raw 通道保留。\(Q_{xk}\) 只在正相关时归一化，源混合的正相关求和域已修正 |
| §2 定理图类 | 每个块为边或三角形的有限图，可有孤立点、零边、不交并及任意有限块数/度数。全部非负递增 marks 的比较仍是倾斜次概率质量比较；无事后再归一化 |
| §3 三个证明环节 | 任意有限图仅有一个 root-escape 事件；三角重复端点五个 upsets 穷尽；同侧与跨侧 current/外域因子完整拼接。辅助 root 居中只是精确实场证明工具，不能增加实际观测 |
| §3 来源区分 | DSS 原增量定理与 covariance 推论是明确前提，TG 的新 marked comparison 不冒充 DSS 原陈述。Appendix C / 完整未读修正公式不进入证明 |
| §4 初始 Gram | \(Q=\operatorname{diag}(q_i)\)、原 \(B_C,f_k,g_k,T_0,\Pi_0\) 一致；零延拓及所有有序条目由原接口保留。\(B_C\) 仅 entrywise 非负递增，不宣称 PSD；活跃根给正 \(g\)，零通道不构造比率 |
| §4 实际质量 | \(N_{CD}\) 使用同一个实际输出及原 \(p_t^{-3}\)。先完成两个原 component 平均再形成平方，不独立化输出，不删去 pair normalizer。所有有限 \(t\ge0\) 的 \(\mathcal L(t)\le1\) 与 TG41 相符 |
| §4 不扩大结论 | 不宣称逐 pair \(N_{CD}\le1\)、任意时刻单调性、\(\mathcal L'\le0\) 或 MC9；CHD/CHU 只作已采用背景对照，不作为 TG 的证明前提 |
| §5 一般费用 | 关键假设是 \(g_k(C,D)\Phi(C,D)\) 分别递增，而非要求带 \(g^{-1}\) 的费用比值本身单调；与 TG38/TG44 相符 |
| §5 DC 数值 | 14 / 28 / 36 仅在原 adaptation \(qF\le w\) 与真实 \(\rho\le1\) 下，继承 DC5–7 初始常数后传播；保留整个 \(N_{CD}\) 加权乘积期望及既有 HM/CJN 前提，不加旧数学票 |
| §5 AC 推论 | \(0<t\rho<1/4\) 下的收缩及散度四倍系数来自 AC 完整证明，按 TG 独审 §14 已核清的任意有限非负 \(q\)、真实 \(\rho\) 域使用；无 adaptation/\(\rho\le1\) 的暗中新增要求或省掉仍需前提 |
| §6 移动量 | \(d_C=E_hs-\widetilde E_{\Lambda\setminus C,h}s\) 与外域补零明确；moving \(H_C\) 的负 \(2d_Cd_C^{\mathsf T}\) 保留。未把其 Gram 比值称为允许的递增 mark，未把 \(H_C\) 换成固定 \(B_C\) |
| §6–7 剩余缺口 | 较大二连通块、一般 cubic boxes、moving posterior 相对上界、全梯度 trace、一般 MC9、无限记录/尺度交换仍待；既有 fixed-\(R\) passage 和原下界没有撤销。新支线未作为当前已证前提 |

以上是采用一致性核对，不是重新宣称证明每个编号。完整数学论证和依赖深度仍由原 TG 审票负责。特别是 AC 的更广证明级适用域已由原独审逐步核清，并被作者完整接收；当前报告的那一段忠实采用，不另形成 AC 票。

## 5. 作者全文接收闭合

作者接收的实际身份为 8,118 bytes / 56 LF，SHA256 `6afd89fee24ab4db8ba3e2b87a24a0140501b3c847f5ead8bc273d68e6b3e051`，Git blob `d524dab52a41c6dd1f224439e7ca64d0388da799`；已核 scratch 原件与 `input/batch45-tg-author-acceptance.md` 逐字相同。

接收正文明确接受原 TG 审票全部 369 LF，并逐项保留：重复根/零通道、任意图的单事件边界、三角与单割点完整闭包、中心 vacuum 质量一与不同端点次概率之别、跨侧原 \(\operatorname{sech}^2\)、原 source/current Gram、同输出原双和之后的 \(U_k^2\) PSD、实际 \(p^{-3}\)、\(g\Phi\) 判据、DC 费用条件，以及 AC proof-level 适用域。它也明确保留 moving/trace/一般块及原题未付边界。

作者接收、主稿、source、freeze 和原独审在角色与票数上相符。原 freeze 中“待审”的字样保留为准确历史状态；新接收没有把自己的出现时间倒填到冻结对象。报告中“作者接收闭合”的描述现有实际完成对象支持，而非预写尚未发生的动作。

## 6. 七对精确复制及完整预审清单

source 的 `new_exact_copies`、copy record 的 `copies`、report freeze 的 `new_package` 三个完整数组逐项相同。七对源/目的实际字节、大小、LF、SHA256、Git blob 都匹配；没有 trim、换行改写或数学改写。

| 来源 → 本 unit 目的 | bytes / LF | SHA256 | Git blob |
|---|---:|---|---|
| TG main → `work/triangle-block-current-domination.md` | 30,956 / 528 | `7cf9f21f99c166ccc5096eda6752857f90e7c076c0483ca816e8fb0877b5484f` | `c78de06b3c39c4261075b62ac9912fb92f8b5626` |
| TG source → `work/triangle-block-current-domination-source.json` | 12,837 / 226 | `c77994f61e5fa28ae6e1fd0b9d47d23c633573fa3761f56ea5ffd227eeb97253` | `98f481b3cc49aed26b48e93d3c79afab4345db10` |
| TG freeze → `input/batch45-tg-author-freeze.json` | 6,250 / 112 | `ee2be705a6f163a648908e1f6455a1f5c520adce966ec652d513c4b82e8a1f4c` | `9d0ba518dba33d7f37af71c74b589c06cb1fcf23` |
| TG review → `work/review-triangle-block-current-domination.md` | 36,107 / 369 | `e09c213ced1c0ae3e2fa00fdca6b993338941085a11b25767b502add3032ad04` | `a70062c8a71ffdd5423cc40f41e757cea98fe0d1` |
| TG acceptance → `input/batch45-tg-author-acceptance.md` | 8,118 / 56 | `6afd89fee24ab4db8ba3e2b87a24a0140501b3c847f5ead8bc273d68e6b3e051` | `d524dab52a41c6dd1f224439e7ca64d0388da799` |
| `batch44/publication-receipt.json` → `input/batch44-publication-receipt.json` | 6,340 / 177 | `59f5d77ba5bca76f436ca884865c6710bb834198abee40bed33f08b18f53008d` | `b1fc54058225cb7bee4828b10acb75aa3d2dedb8` |
| 最终 `batch45/report-draft.md` → `output/batch-45.md` | 10,622 / 198 | `eb16708b4bf834b0d87540f6bcd99a2b377c90ee04bd23370f468b5f6f0306e0` | `1cf0837e775c1e93e09c68c81350de5e8ca1b63a` |

本接收产生前的 manifest 有 12 项：七对复制的目的、诊断归档、batch45 source、三份导航。已对全部实际路径逐项核其身份，而不只检查报告或主稿。原 TG 主文与同名 source 现在同处 `work/`，主稿内部的相对来源链接实际闭合。

## 7. 六项诊断归档的无损核对

对 `input/batch45-tg-diagnostic-archive.json` 的完整 JSON 实际解析，六个 `raw_utf8` 逐项重新编码为 UTF-8，确认与原冻结文件所有字节相等，并重算以下身份。这里保存的是完整原文，不是只保留 hash 或程序摘要；JSON 转义的字节不是被冒充的原文件字节。

| 归档原件 | bytes / LF | SHA256 | Git blob |
|---|---:|---|---|
| `triangle-block-diagnostic-record.json` | 3,412 / 65 | `5dd9fe30d3fe535eeb0da5472f133401b6b76c5dc9af675556842c239c6f9c57` | `a8b875960472a0dbf6eebbbe8863566f04db0d5e` |
| `prepare-tg-provenance.py` | 13,191 / 198 | `4d0ec80da18e012a52079fb3735d1a1bb333b580e86cbb46fc66872c41483e0c` | `0effa38825d485d3a3540446b72dfe27fa17d21d` |
| `explore_cluster_tilt.py` | 6,620 / 158 | `c5b334a94daf9fc3e552f65a0e206a9cac3da156e676712e5bdbf6e88d368e49` | `b034d2ab04d85e9544ce4f0a1b91c2048f0179c0` |
| `explore_cluster_tilt_larger.py` | 2,926 / 58 | `8ee36fcb0722cd0297e070d12d678f5c10616813fe4702294f9283b88081af13` | `f185c7ee563d648b79fe9f618ca28b7225d034c8` |
| `explore-cluster-tilt-stdout.jsonl` | 90 / 1 | `d82d5153b70902a039f39537cb822abdafb49cb51671f28b777fcf3d2ee61f9b` | `681f0e4baf6e18d891605c0b6dddd0459f431545` |
| `explore-cluster-tilt-larger-stdout.jsonl` | 112 / 2 | `e9d8f5622caba49f5c07b24894ed4f890deaf4aca86e34a0058e2edfed468fd2` | `81065a5a6c9a9cf93e02ab1629497e7444b49011` |

上述六件原文已在 TG 独审时全文读；本次是完整解码和原字节对照，不重新运行。19,440 和 7,680 个有符号场诊断仍只反映先前有限浮点选路；五点全部 upsets 与六点 principal upsets 的不同范围保留。它们不是 actual Gaussian 积分、一般图全事件证书、区间认证或任何新定理前提。stdout 是当时实际输出的已标明转录，未冒充本次执行。

## 8. 五个 canonical 依赖及原题面

逐项核了 batch45 source 中五份 actual/cache 元数据、实际字节和 baseline 中同路径 canonical 条目。RP/GL/DC 的 cache 各多一个终端 LF；去掉**恰这一字节**后，Git blob、长度及 canonical SHA256 全部匹配。AC-v2/MC 为原样 canonical。没有把 cache 上传去覆盖旧文件。

| 依赖 | actual bytes / LF | actual SHA256 | 第 44 批 canonical Git blob；bytes |
|---|---:|---|---|
| RP | 15,924 / 267 | `1db743cfe0728db9cf90b8f0cd2cf3f209285f8293bb4f354144a8b7dfab4522` | `016dbf0d0bddadbda6910aa0f24852657732f497`；15,923 |
| DC | 9,802 / 154 | `ba60668197bb01a5d7296dec1db29d944b7eb3fabd23807cbdb331e4670fd129` | `bc23af8ab7624d2dcd305065830ca404554a6f73`；9,801 |
| AC-v2 | 21,578 / 431 | `4d0f85b02f5d723ef4ae915b8c8581fd2061c619daf3420f0f2aa3f46d450030` | `2f6aa32af5e703565a1f52d4289a52457f8b2341`；21,578 |
| GL | 21,138 / 331 | `2d4fcb63a4e3d35714ab5a4a66abdc50dfd18317ccd1db7c1e9fc039eb3aaa70` | `3fbd1217a482f7cbcdcbcf95e5a30b98ee68906b`；21,137 |
| MC | 18,005 / 408 | `56e7af73395f242df954f30fa9e7b7b1423c5c630826563c02b429c9e0eab0a8` | `e821fff6a3d7b041b8aca91b6af6fc36631125f3`；18,005 |

RP canonical SHA256 为 `58a07c1d99e17b5ab0afa396c79b827fa08987cefa3ac94c9b82f77ca62c5bcf`，DC 为 `e11771d63b5d502a4e991028a33268e1ad06250091d52770a6f098c48e4891fb`，GL 为 `dc9e2fcbc454e4f38090eb37d77bf210d470fa53bd3bd6ee7408d2e7a7a6d5c2`，均与 source 及实际去 LF 核算一致，GL 的完整 blob 字符串没有转录遗漏。AC/MC 的 canonical SHA256 即表中 actual 值。

原题面 actual 为 2,305 bytes / 20 LF，SHA256 `8c3ee8807f1bc07ca1e65bb12d6164369ae87946d41243e0ae56a62e9630cd2f`，Git blob `6ea591be991a23159781de1a2ecdda2912ed3514`。去除 cache 唯一多出的终端 LF 后恰为 2,304 bytes 的 canonical blob `a7f72f81c2525372171d0ae3b6470d77a32bf8c6`；与 baseline 相符，原题面未被改写。

source 分别登记作者、root 和独审各自的实际阅读，不把作者的全文 intake 移记为 root 全文阅读，也不把旧完整阅读说成第 45 批新完整亲读。DSS 仅取明确的有限模型定理/推论；CJN 仅按 DC 已采用的 \(k=2\) 耦合单调性前提继承；公开 correction 摘要/元数据是排除边界，不代表完整公式亲读。本次接收未增加这些外部原文的阅读或数学审票。

## 9. 三导航完整差分及旧字节保留

三份保存的 unified diff 均全文读过，又从 `navigation-before/` 与当前实际导航独立重建，逐字匹配保存 diff。三份旧导航的 Git blob 均与第 44 批 baseline 和收据对应条目相同。

| 导航 | 旧 bytes / LF；SHA256；Git blob | 新 bytes / LF；SHA256；Git blob |
|---|---|---|
| `ENTRY.md` | 50,649 / 326；`4ec68e0d8555f2ac7f6347c354aaa22f9f2fe7b66d4e42971d2a5ffa8b65c79e`；`b4951033a8969004f3360b541c808b0409584940` | 52,106 / 336；`2fac9ae4d6bb0d27e8f073ef019eb1901871ad73ea560d02924435922394763f`；`37bcbc34dfb7966148bc92aa541e7385d5fb5936` |
| `README.md` | 71,544 / 404；`49b28392edf4742557d6c58216a88c38120f72b02852fe9e9ff3070eab2ab4f9`；`7ca9fc4b791de96d323893cfc225fc12405fcb6d` | 72,907 / 414；`60b414dcf47a44436489cb00b394b4a11e78c812b0724ccb424ba6ad56d307d3`；`e1c2bf5cbff51b466539295fcf2b16c8f4d77c4e` |
| `input/README.md` | 50,920 / 363；`f6f0b9a48d85ed12cac2b50257c729acac298fc1a157f84bae0e6b5bd303ea17`；`d313eea40b55862e05b2fb7fe036c111606274df` | 52,548 / 373；`2e6340700adef4511610618eaec57e36b0fc46ca1287071d7e46d9d6fab3df17`；`f5851c87c99a18f9688c713b496cee8d5aae864b` |

两份 README 各只有一个 10 LF 插入段；删除该插入就逐字还原原件。ENTRY 只有一个旧行变更区：把第 44 批“当前”标题变为“历史”，并在前面加入第 45 批段，净增 10 LF；逆去新段并恢复旧标题后逐字等于基线。所有其他旧内容保留，不是只比较 headline 或总行数。

新增内容与报告一致：原非负完整 source、重复根、次概率、边/三角块域、共同输出 \(p^{-3}\)、全有限 \(t\) 的原 \(\mathcal L\)、DC 的 \(g\Phi\) 及条件、AC 收缩、trace/moving/一般块未付和旧 fixed-\(R\) 保留都在。导航是摘要，具体 DC 的 \(\rho\le1\) 与 AC 的 \(0<t\rho<1/4\) 以报告、source 和主稿的明确条件为准；ENTRY 也直接写明。所有入口明确一张 TG 非作者票，作者接收和报告核对零票，不把当前批次写成已经发布。

## 10. 基线、13 个同行与第 44 批真实收据

完整解析的第 44 批基线为以下不可变身份；root/research/own 三棵返回树均声明 `truncated=false`。

| 项目 | 身份或计数 |
|---|---|
| 已发布第 44 批 commit | `111cc3760bd5c21e7e8af4f510fd8c324419e7dd` |
| 其 parent | `a1652b10811853f33f8edecee321b1136deec823` |
| commit UTC / verified UTC | `2026-10-12T10:07:58Z` / `2026-10-12 10:08:56 UTC` |
| root tree | `40e2a41bb949ca0c6ccf432bed42f9127d223fb6` |
| research tree | `4a579631522df9a0af270169739807fd217b8a75` |
| own tree | `e3a8b1ca5eb659488edb0ba538c0246bdefa354c` |
| own 总项 / blobs / 目录 | 687 / 681 / 6 |
| 本批须保留的旧非导航 blobs | \(681-3=678\) |
| 其他 unit trees | 13 |

同行计数取 research 下全部其他 unit tree，包含没有数字/模型后缀的旧 unit，而非按某个后缀筛选。只登记其实际元数据，不根据 unit 名称评价其数学地位，不宣称本批新全文调查同行成果。当前 proposed 变更清单全部在自有 unit，其他 unit、共享 research 与 root 外部条目没有被列入写集合；真实最新父树的保留检查仍由发布步骤执行。

第 44 批收据全部 177 LF 已读，其 18 个 raw-readback 条目均实际核对：15 个旧非导航对应当前保留文件，3 个导航对应 `navigation-before/`。各条目的长度、LF、SHA256、Git blob、baseline 同路径 blob 与 `raw_text_equal=true` 一致，包括 CHD/CHU 主体和审票、CHU 修订历史归档、第 43 批收据、第 44 批报告/source/本接收者旧报告审查及三导航。

因此报告对第 44 批真实 commit、18 份读回、15 新 + 3 导航、663 个当时旧非导航保护、13 同行与共享/外部保留的转述由实际收据支持。这里没有把第 44 批的 663 误抄为本批的 678，也没有把旧收据的 raw 读取说成本审查重新向 GitHub 发起的 18 次 GET。第 45 批不因继承此收据而获得发布成功状态。

## 11. 新文件数、链接与实际发布边界

预审 manifest 的 12 个路径与 baseline 的交集恰为三导航；其余 9 个都是新路径。加入本接收的预定目的 `work/review-batch-45.md` 后，应为：

| 本批完整集合 | 数量 |
|---|---:|
| 现有新文件 | 9 |
| 本接收新增文件 | 1 |
| 新文件合计 | 10 |
| 旧导航改动 | 3 |
| 总变更 | 13 |
| 采用后预计 own 总项 / blobs / 目录 | 697 / 691 / 6 |
| 不被写集合触及的旧非导航 blobs | 678 |

上述是基于已读基线和精确 manifest 的 proposed overlay 边界；不是尚未发生的远端修改保证或新 tree hash。没有新增目录需求，也没有用 cache 版本覆盖任何旧 proof/source 文件。

从实际新主稿、最终报告和三导航实际增量重新提取并归一化相对 Markdown 链接，得到 **35 个出现、14 个不同目的**，与 `new-link-record.json` 完整数组逐项一致。31 个出现已有 baseline 或本批新文件目的；4 个出现分别来自报告及三导航，全部指向唯一待 root 原样复制的 `work/review-batch-45.md`。本文件未另加新的相对 Markdown 链接，完成该一次精确复制后这些入口即可闭合。原主稿到同目录 source 的链接已经闭合，原 source 的 scratch 路径保留为历史来源字段，不冒充仓库导航链接。

本接收允许 root 只作上述文件集合的采用；发布时仍须基于真实最新 parent 检查全部旧路径、其他 unit 和共享/root 条目，非强制更新，并在新不可变 commit 对全部变更 raw 逐字读回后才写第 45 批真实收据。source、report freeze 与本文件均没有预写第 45 批 commit 或发布成功状态。

## 12. 最终接收记录

本次唯一新增写入为 scratch `batch45/review-batch-45.md`。没有修改 TG 主稿/source/freeze/review/acceptance、任何诊断原件、冻结报告/source、导航、旧 unit 文件、其他 unit 或 remote。没有运行数学程序，没有新增任何独立数学票。

**第 45 批完整采用核对 PASS；无必须修订项；TG 保持既有一张完整非作者票，本接收零票；原目标 OPEN。** 本文件写毕后将按实际字节全文读回，再核上述冻结包及控制记录身份不变，并单独交接本文件的 bytes、LF、SHA256 与 Git blob。该最终读回与 root 精确复制本接收不改变已冻 source 的历史状态，也不形成 source 自哈希循环。

