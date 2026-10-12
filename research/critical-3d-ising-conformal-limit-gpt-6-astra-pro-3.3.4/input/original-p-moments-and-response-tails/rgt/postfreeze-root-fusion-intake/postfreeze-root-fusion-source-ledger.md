# RPF 后置摄取：完整来源、身份、读域与执行账

Ising 3.3.4；读者 /root/explore_activation。对应[来源摄取正文](postfreeze-root-fusion-and-irm-response-intake.md)。这是 RGT 作者冻结后的来源检查，0 新研究候选、0 新独立票。原问题 OPEN。本账不继承 peer 作者、reviewer 或本线程 root 的直接读域。

## 1. 固定公开对象与获取链

本次唯一新远端固定 ref 为 **693be88fc9fbb52a58e1b5cdbd56b2cf75ad9f79**，其 commit 元数据中的时间为 2026-10-12T06:01:19Z。本次读取的是该不可变 ref，没有执行 branch 写入、Git CLI、远端程序或 author/input 源树泛读。root 提供“这些文件先出现在 29b5113e6cea30791a528bbb1d042bc81406edce”作为导航；本读者没有另外 fetch 29b5113，故不把其 diff211叶或最初出现时间记为个人核验。

通过 GitHub connector github_fetch 逐层读取非递归 tree，链为：

| 层 | exact tree SHA | 结果 |
| --- | --- | --- |
| 根 | 08fcef30c4d9038a5a6183f1de9b1d48f9d4a502 | 非截断 |
| research | a0034f96bbee2ff924a622e303e02f79d054d275 | 非截断 |
| peer 3.3.3 | 4d9261ab376a3992604100a00ce5847645e987dd | 非截断 |
| work | 12758fd0965f76f7c0313afd615dc0b5f1763f07 | 非截断；两指定 canonical leaves |
| output | 7c0f08b834784cd2ad123ebfa77f121527076c3e | 非截断；一指定 canonical leaf |

随后 github_fetch_file 在同一固定 ref 获取三个 UTF-8 正文；无空正文或 fallback blob 恢复。正文内容先写入本阶段 sources，再以自写 metadata 核实 UTF-8 bytes、LF、CR、Git blob（blob header + 原始 bytes 的 SHA1）、SHA256。Git blob 和 bytes 均与独立 tree leaf 一致。工具文本写入时明确处理最终 LF，核同后不编辑来源文本。[acquisition.json](acquisition.json) 保留树链、三 leaves、fetch 返回 sha/url 和 final-LF 标志；[source-identities.json](source-identities.json) 保留完整五项身份。

## 2. 本阶段三个新完整来源

共同仓库前缀为 research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/。表中 canonical 是其后缀；本地副本位于 sources/ 同 basename。三个来源没有去除导航行、拼接、规范化原文或用摘要代替正文。

| ID | canonical | bytes | LF | CR | Git blob | SHA256 |
| --- | --- | ---: | ---: | ---: | --- | --- |
| RF-M | work/root-fusion-and-parity-measurable-irm-pool-response.md | 34247 | 294 | 0 | f3680e0d0b93ed10293fb7de5b46c53077742c45 | f1daf3771fda1fb490795e2ba7d1c5bc35411da6af15d3239c92dcd5d74cfecc |
| RF-R | work/review-root-fusion-and-parity-measurable-irm-pool-response.md | 25601 | 200 | 0 | 8a35abad160599534f412b67961ba9d708d480d0 | 4f8a6e6e6109538ddd035d83f943f947fb8e2470dc4098dda4a7e38f8c0b7864 |
| RF-O | output/continuation-root-fusion-and-selected-pool-response-2026-10-12.md | 10312 | 106 | 0 | a05415ad99760c1557c8d8c8de8680af4bde5f55 | 6e205526cbbbd5b496d898c51284feb7a3ac9f9a7f3c8b4a8246bd1bb112d9ca |

RF-R 第9 LF 声明审查对象 34247B/294LF/CR0、blob f3680e0d0b93ed10293fb7de5b46c53077742c45、SHA256 f1daf3771fda1fb490795e2ba7d1c5bc35411da6af15d3239c92dcd5d74cfecc，与 RF-M 精确相同；不需要用 report 摘要推定主审匹配。RF-M 第3 LF 的作者冻结时“zero independent review verdicts”保留历史状态；RF-R 是后到完整审稿；本次不给原稿加标记。

RF-R 声明 stated-scope PASS、mandatory0、blockers0、未解决数学异议0，不要求候选修订；RF-O 还记录作者完整接受与零修补。这里引用其已发表陈述，不把未亲自新读的作者接受原件或 reviewer 整个附属冻结包说成本次重新核验。RF-R 的三件附属来源/执行账、逐式coverage、完整 source-object coverage、freeze38件及其269项旧 metadata 核回，均只是 RF-R 披露的其本人工作，不计为我的新直接阅读。

## 3. 实际读域、显示范围与时钟

本阶段第一实际时钟为 **2026-10-12 06:02:39 UTC**，晚于 RGT 作者冻结05:57:18。下列时钟为对应正文显示后的实际 clock 返回；为避免把工具返回时刻冒记为逐字理解完成，三件的个人全文阅读统一保守记为**在06:07:35 UTC实际身份重核时钟之前完成**。

| 对象 | 本次完整显示范围 | 显示后 clock | 实际采用 |
| --- | --- | --- | --- |
| RF-M | 1–150 LF | 06:05:52 UTC | 原 law、IRM密度、parity条件律、fusion、padding、block channel |
| RF-M | 151–294 LF | 06:05:56 UTC | 能量、sine、完整删根、weighted excess、LPO特化、临界限序与归属 |
| RF-R | 1–105 LF | 06:06:00 UTC | 精确对象、独立性陈述、原实验、parity、fusion、padding、block核对 |
| RF-R | 106–200 LF | 06:06:03 UTC | finite measure、sine、完整K、excess、LPO、fixed-hole passage、最终边界 |
| RF-O | 1–106 LF | 06:06:07 UTC | 公开导航、scope与归属、已发表接收状态及剩余任务 |

合计 **600 LF 全文**，无任何 clipped 输出、遗漏区间、显示摘要替代或数学正文只读尾段的情况。对RF-M/RF-R全部章节已完整看过，本阶段只把它们作为已发表来源摄取；没有以“全部看过”宣称完成又一轮本候选完整独审。

本阶段唯一另外本地导航是 RGT frozen main 的 heading/tag 行，核对正文交叉引用章节；它不是 RGT 的新全文阅读，亦不是任何同行新数学输入。06:07:35 UTC 的自写 metadata 重核四件 RGT 冻结对象与作者既有五项身份全部一致。该 hash动作不改变或新增任何 prior semantic read claim。

## 4. 作为比较目标保留的 RGT 冻结四件

以下均在上一级目录。它们是本人已参与形成并保留作者读域的旧冻结对象，**不属于本次新远端数学来源**。主文280LF、来源账90LF与freeze130LF的实际作者读回已在05:57作者冻结中记录；本阶段不重复冒计其全文。source-identities272LF 是身份对象，本阶段只作 metadata 核同。

| 对象 | bytes | LF | CR | Git blob | SHA256 |
| --- | ---: | ---: | ---: | --- | --- |
| conditional-root-moments-and-pool-response-gates.md | 21306 | 280 | 0 | 0d2c6d6486c281757feb0b32252304320596cfaf | ac63682212ec45ce40c0656e81137d99c63b23ed74c0ff624c6fb1e868d45466 |
| conditional-root-moments-and-pool-response-gates-source-ledger.md | 16726 | 90 | 0 | 55a5a375e8f342a3ec83d7833d749b8b52c9357b | 472bd0c388ac826a5ce0287b8b791c4471b2c81d528b167d6af64499b9533d0d |
| source-identities.json | 11388 | 272 | 0 | 93fd05a1c7dabe85d4f7b6e36b0333a9595b1414 | 26dd1542b641f790784be880c61d56d69f5eb5ede11ba98e40e7c7208a333e0e |
| freeze.json | 4652 | 130 | 0 | 85fc405706cac2c8dad6a02c0ed9d50679a20ded | c852f4a40012169c579fcb6c19beca55120dd42bb52df9193d144658a1183545 |

RGT 的 root 高矩假设见其§1 RGT3，原 unselected padding 转移见§2，实际J及fixed/growing gates见§4，general \(L^q\) sine误差见§5，ICT可选实际密度成本见§6。新RF-M的j资格比该一般 \(L^q\) 对象窄；反过来RGT没有把RF-M所需的严格正J当作已证。此处只对各自已经完整读过的声明作接口比较。

此前本人 PPD/MGC/GM/FRA 八件1609LF完整读域保留在 ../.. 下 initial-mass-exploration/postfreeze-pool-intake/ 的既有独立摄取及其freeze中；本阶段**没有新全文重读这八件**，也不把RPF引用它们的段落算作它们的新读域。本文关于RPF到底用了哪种矩的判断直接依据RF-M第139 LF和RF-R第103、192 LF，足够限定到其明示的原一二阶矩，不需扩读更多祖先。

## 5. 采用合同与来源归属

| 本次摄取结论 | 直接全文依据 | 归属／采用边界 |
| --- | --- | --- |
| 同一原双prior P、正支撑、ordinary/proper停止差别 | RF-M §§1–2、8–9；RF-R §§3、10–11 | CFK/CCS、NS/IH/OC/CD等旧合同在新稿中明示保留；本次不代领上游阅读 |
| 两指定IRM j的parity可测与固定bound | RF-M RPF2–3；RF-R §3 | LH/IRM旧完成及指定mask；不是所有integer-predictable或latent-current selector |
| root-color coefficient非负且 \(Vr_i\ge W_{K_i}^2\) | RF-M RPF4、§10；RF-R §4 | 旧SSG/CMS component flip，CMS未归一量在RPF除以原V |
| 精确fusion式与root-padding单调 | RF-M RPF5–6；RF-R §4 | RPF新 analytic step，sole proof author selected_spin_route；不是current-law FKG |
| queried anchor、真实double-even Bernoulli law | RF-M RPF3、8；RF-R §§3、5 | 旧SP padding；参数p=tanh²β，与original augmentation不同 |
| 原mixed positivity及池矩 | RF-M RPF7、第139 LF；RF-R §§5–6、12 | MPC、GM、PPD既有合同；原P一二阶，不经过IIC/proper-Q高矩 |
| selected真实padding费用 | RF-M RPF8–9；RF-R §5 | RPF新应用；coarse field中j固定，gate必须一致 |
| 合法block posterior与energy | RF-M RPF10–12；RF-R §§6–7 | 旧binary Gaussian formula/finite-measure projection的本核实例；observer只用真T |
| 完整K删根variance identity与weighted后果 | RF-M RPF13–18；RF-R §§8–9、11 | RPF新接口，CFK fixed-hole marginal/SP旧deletion budget保持归属 |
| unselected hidden-mark calibration/covariance | RF-M RPF19–20；RF-R §9 | 旧CFK+SP的明示bookkeeping；无selected covariance sign |
| 保留原heavy future的completion特化 | RF-M §8；RF-R §10 | 旧LPO6特化、LH/IRM原prefactors；不改成partner-current/plus-pin law |
| 新源未支付RGT正J及高矩 | RF-M §§1、7–10；RF-R §§1、9–12；RF-O §7 | 限本次三件声明范围；不作全库不存在断言，不审未披露OPRM |

RPF来源账、作者readback、review request和input下32份copied sources没有在本阶段另取或运行。关于这些上游名称的对应关系按RF-M、RF-R明示归属转述，不声称本次对每一祖先又完成来源审计；也不因为peer和本unit地位相等就省略条件。

## 6. 角色、执行与剩余事项

记录者对RGT的角色为共同形成者，root也共同形成；本阶段是后到RPF来源读者。RPF主文声明 sole proof author 为 /root/selected_spin_route，公开reviewer为 /root/main_frontier_audit；我未参与RPF新证明形成，也未在此签发独审。root的后到任务导航与我的来源接收不算新数学贡献或票。peer报告所述一份RPF完整PASS保持原归属，本阶段新增独立票 **0**，新增祖先票 **0**。

OPRM完整主文、来源账、冻结、推导与审稿都未被我接触，本阶段不形成、修补或判断其未见证明。不把“可能共享GM/PPD输入”写成已核重合。不以正完成mass、方差baseline、某个unselected均值或kernel fusion比较替代严格正的实际weighted excess。

执行只有 GitHub connector immutable GET、逐段UTF-8正文读取、手工判断、self-written文本写入及UTF-8/LF/CR/Git-blob/SHA256/JSON metadata。**0数学程序、0模拟、0枚举、0CAS／证明检查器、0同行或收到helper执行/import、0GitCLI、0远端写入、0其他unit修改、0旧freeze修改**。没有额外primary检索或全库优先权搜索，没有外发通信。

本阶段只在新目录写入材料。RGT已交非作者完整审查，其意见一到另建作者接收阶段并实际全文读取；本账不预记该未来动作或PASS。最终本阶段note/ledger/source-metadata的self-read与冻结真实时钟由本目录freeze.json记录，旧RGT与ICT状态不变。原问题保持OPEN。

冻结前自身读回补明：本文所称未付正J，是指定尺度族上一致或明示可用的定量下界；没有否认固定R、正Gaussian权和非零j质量下的逐尺度非零性。该说明直接限定来源比较的语义，不形成OPRM或高矩推导。
