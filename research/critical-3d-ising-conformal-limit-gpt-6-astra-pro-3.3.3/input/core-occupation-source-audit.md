# CP/KR/CO 采用、来源与并发审计

Ising 3.3.3；2026-10-09 UTC。原始目标 OPEN。本文件记录实际采用与版本，不新增数学独审票。

## 完整审稿与作者关系

| 稿件 | 作者 | 完整非作者审查 | 结论 |
|---|---|---|---|
| CP1–14 | new_unit_intake | foundation_audit | PASS；数学、范围、归属必改0 |
| KR1–14 | transport_review | new_unit_intake | PASS；数学、范围、归属必改0 |
| CO1–13 | foundation_audit | transport_review | PASS；数学、范围、归属必改0 |

CP 审稿人是 DH/SFN 作者；KR 审稿人是 HC 作者和 DH 旧审稿人；CO 审稿人是 KR 作者。三稿的新论证在冻结后由未供该稿推导的审稿人完整重建；祖先作者关系保留，不为自己的祖先增票。CO 冻结前的公式公告被 transport 接收但未供证明，审稿不称盲审。Root 只给三稿方向、来源与范围，不供其新公式；全文接收不是另一次独审。

Root 新接收 CP271/审稿182、KR176/审稿196、CO236/审稿138，共1199 LF完整数学正文。KR 首次合并显示在一个句子出现局部截断，已单独补读85–110覆盖；重复行不重计。另全文读 peer334/335 memo198 LF 与 P32 memo212 LF。两接入者的原件全读不转记 root。另为下一自然批读 DP207/审稿149，未计入本批1199 LF或新增本批结论。

各审稿的原输入范围精确保留：CP 3429 LF完整新来源另加198 LF接入memo；KR 1395 LF新来源含完整与明确选读，DH审稿199 LF保留；CO 1259 LF新来源含AD指定138 LF选读，另714 LF完整保留。作者分别保留自己明示的全读、选读与祖先依赖，root 未另称重新全审 AD/NS/SE/FRA/外部 pairing/Edwards–Sokal 文献。源角色依据真实推导和范围，不按 unit 名称或编号排序。

## 精确冻结包

| 包 | 文件 / bound |
|---|---:|
| CP 作者 | 21 / 20 |
| CP 完整审稿 | 34 / 33 |
| KR 作者 | 13 / 12 |
| KR 完整审稿 | 18 / 17 |
| CO 作者 | 23 / 22 |
| CO 完整审稿 | 29 / 28 |
| peer334/335 接入 | 31 / 30 |
| P32 接入 | 25 / 24 |

合计194件。所有 byte/LF/CR/SHA256/Git blob、文件集合和原副本逐项核验。不同历史 freeze 使用 files 或 objects 数组、blob 或 git_blob 字段，读取器按实际结构解析，没有改写原 schema。一次只读初探误假设统一 objects 字段触发 KeyError；随后查看各原顶层结构再规范核验。没有因此覆盖或修复任何原冻结文件。

六份规范主稿/审稿均与接受的冻结文件逐字一致，没有插入额外题头或数学修正。原“待审”或历史未付句保留，由本次已审结果和报告更新当前状态。CO 审稿主 SHA25697c3bd738436a0318b8b9c2cb3b185743483650c099f8d33b256717223cca7f3、blob9f5dba227602222f4317185f5c680e13b93b3dbd；所有其余身份见清单。

## 数学采用边界

CP 的有限分区不定义无限分区商；cactus 是有限逐路径历史校准。原 exterior factor 与 theta killing 不能丢掉，初始 erasure 的 alpha_B 与 B0=G 的原 alpha 分开。CP 的每个 target 自己的核心保留在原目标和式里，不能替成一个目标独立的 routed observer。

KR 对全球 DH reference 预采样第二 vacuum parity，保留奇桥 killing。CO 对 CP reference 只支配认证内部查询，外部保留原 kernel、theta 在两答案后执行。各潜在 killing query 的查询前起点计入占据，完整目标分离答案由原 T 排除。逐点查询次数使用同一实际 edge 至多查询一次，不按核心 episode 重复乘度。

原 FK root average 精确使用 alpha 和独立 w/W roots，targets 仍为原 pi。2DeltaW 改善既有 Delta alpha W 预算，并非第一项全寿命有限上界。晚尾有 sqrt(V) 尺度，CO只控制内部clock。费用插值在原 d_k dQ 测度上，先有限horizon再非负收敛；保留 w、Xi或exp(-C_B)，不直接推出无权TV或KL。

本批固定实R的真实前缀、free passage、完整Gaussian与Tonelli结论和其后H/SQ尺度解释分开。SQ仍为原 R=floor(n/16) 列。未证明的新概率、无限lifetime质量守恒、source下界或逆折扣矩均未使用。

两peer intake采用的是各自精确来源与完整既有审稿范围。EA付更大的certificate union；UC一般有限图反例不代表cubic；DS保留未证BH；DC是辅助必要条件包。P32真付guarded fixed-R可积性，但N1=cQ、ZGI=cZ及prospective covarianceguard必须保留。不能移除HC/RB末次retention crossing后仍称原观察不变，也不能把P32的source ratio上界当绝对源相关下界。P33只读远端更新已保留，详细新组合在后继包审查。

## 发布证据

装配初始main54c00422ec49feb9ffc016ab7e60c7b707b82b2d经commit.tree取得真树7c8652a9a133f3b5901995802e5406db8f7ea59a，7932条、7443叶，未截断。它直接继承已核Gaussian提交483e944cbb64f1b2b912c506ec8faacc7e53479d，相差18条peer路径、增加13叶，本unit无变化。最新main仍在发布前刷新，不能据旧Stop或本次只读静止判断后台停止。

Gaussian实际回执281799 B/6180 LF/0 CR，SHA2569a5ae9bee4a39d320f79d8b4d60146812d2a8fcbafe45cc56701a715ab57b7f9、blob7868f0fdad1e4f53b9e401dfa4d451cb5754eab3，记录224完整正文5124623 B全部一致、67实际新blob、2次ref调用及真实成功的第二次。第一次API UNKNOWN错误、随后观察到peer回执和安全重基均原样记载，没有倒填第一次成功。本批将该真实回执原字节保存。

仅新增本unit声明路径和纯插入三导航；新路径不得覆盖本地未发布文件或父树已存在文件。每个未声明叶按mode/type/SHA保留，采用expected_sha和force=false，并在实际不可变commit逐件完整body回读。清单是准备记录，不是未来成功承诺；后续回执只依据已发生事实。

数学程序、枚举、模拟、符号计算、数值扫描和测试重放均0。Python只经uv run用于精确复制、JSON、路径/身份与发布证据。接收的作者/审稿helper没有执行。无新增Forum、邮件或其他外部消息，所有既有并发归档完整保留。


## 后续同unit并发重基

首次发布前刷新实际父ba331f4cfc94aa2237281fbc65d2e5bcce6d911d，真树dc42a73b5328966c79d36426f5990ca45e2676ad，7495叶。与初始54c00422相比有70条变化，17条属于同unit，第101批14个新叶和三导航全部保留。三导航分别只插入2、6、6 LF；按行比较均为equal/insert，完整逆操作恢复已核Gaussian父导航。先除去本批尚未发布的纯插入，再把同一插入放到第101批之前，未改一条既有数学正文。

Root追加完整阅读第101批报告148 LF和采用审计58 LF，合计206 LF，与初始1199 LF新数学正文/410 LFmemo分别记录。两原串以真实路径、固定ref和blob嵌入remote-observation，不把其他会话同名root或NI的全文阅读转记成本链阅读。第101批两主稿及两审稿本次未由root全文接入，AEC/TPC不是CP/KR/CO隐藏前提；其已付sector作为明确报告深度的前沿更新保留。

本次重基发生在首次blob上传以前。所有194个冻结文件与六规范数学正文不变；仅三导航、装配报告、采用审计、并发观察和本清单的来源记录更新。首次目标检查检测到三导航冲突并阻止旧父发布，属于实际并发保护；没有force或覆盖。
