# CHU-author-v1：完整独立非作者数学审查

2026-10-12 UTC。Unit：Ising 3.3.5。审阅者：`/root/review_source_defect`。受审作者：`/root`（唯一作者）。本文件是新 CHU 候选的完整独立审查；审阅者未参与 CHU 的提议、推导或写作。此前对 CHD 的独审不替代本次审查，也不因本次应用而增加 CA、TP 或 CHD 的数学票。

## 1. 裁定及适用边界

**PASS。** 对下述精确身份的 CHU-author-v1，已完整核查 CHU1–CHU8、全部无编号论证、来源和版本边界，未发现必须修订项。通过范围是：在完全不改变 CHD 原图、原全源、原观测速率、原实际记录和原初始第四张量能量的条件下，正确应用已经采用的 CA5，得到所有有限 \(N\ge2\)、所有有限 \(t\ge0\)、所有确定性 \(0\le a_i\le1\) 的原实际第四能量界；并独立证明其潜变量树表示保留完整物理后验，却不保留删除物理顶点后的诱导模型。

这是一张新的 CHU 独立非作者票。其定量输入仍是精确身份的 CA5 及该定理明确继承的 TP5 谱系；本审查没有另给 CA/TP 定理或其更早祖先投票。CHD 的同一对分量障碍由此前完整审查的精确版本继承。一般图 MC9、原固定 current marks 的平均似然支付、moving/fixed 删除 Hessian 比较和原三维非高斯共形标度极限均未由本稿解决。原目标保持 **OPEN**。

冻结正文中的“requires review”“adoption pending”等是保存时的历史状态；本文件没有回改它们。此 PASS 是数学及来源接收，不是远端发布收据。作者须另外全文接收实际保存的本审查；作者接收不增加独立票。

## 2. 受审对象与完整版本历史

受审目录为 `/workspace/scratch/d781838df207/cyclic_hub_compatibility_research/`。正文始终为 CHU-author-v1；当前采用来源为 source-v2，不能把来源版本号误写成数学正文 v2。

| 对象 | Bytes / LF | SHA256 | Git blob |
|---|---:|---|---|
| `cyclic-hub-original-energy-compatibility.md` | 12779 / 156 | `ee0e5436095096151aaacb8c2c628886660f33aa2bb345a3550ac822ed01c455` | `7b86bad6a3e9f81259296abd23afc89583b0c770` |
| `cyclic-hub-original-energy-compatibility-source-v2.json` | 10706 / 167 | `369f30d166ebab888c11f110c41e3060b0aac8bdced2de4735fee8b6103564a2` | `71a76486211d1202df6f0bc3b971f112e3430d48` |
| `cyclic-hub-original-energy-compatibility-author-freeze-v2.json` | 7688 / 137 | `c9e4d7070a1e3a8c104887a5570865d48b08cc6b6f78e9ef1d190737a37448bd` | `579df8c43c235d2be3a8eb4ce569da7035a9bbb9` |
| 历史 `cyclic-hub-original-energy-compatibility-source.json` | 9513 / 147 | `4c73d711908437a0d73eeedcdf4b0dddd4756337354c3539a59e9e30ef833469` | `fd8bf059cab4e6132d0d46bfd160fa4ed6136083` |
| 历史 `cyclic-hub-original-energy-compatibility-author-freeze.json` | 6548 / 114 | `df4996d01279ff582ff559f62a019158696198f48014f1d8c4576e1f9029f5b9` | `974e60e5bfb3f8adccd9a66eee856229b2e17ba8` |
| `source-v1-to-v2.diff` | 2402 / 38 | `59e7e2404a49f5cdb00cecbd30a2deb1ac81077a9be5d813382078cbbd9697b4` | `bba4896610e2e2a4f0e609a36951b5a29c9fccc9` |

上述六份文件均完整实际读取。当前来源及冻结分别为 167 LF、137 LF，旧来源及旧冻结分别为 147 LF、114 LF；38 LF 差分也完整读过。初次冻结时间为 2026-10-12T09:33:32.816021+00:00，当前来源修订冻结时间为 2026-10-12T09:34:37.041617+00:00；两份冻结绑定同一 12779 B 正文，没有数学字节修订。

已做精确来源差分核对：从当前 JSON 去掉新增 `source_revision`，并把正文的 `root_actual_read_scope` 恢复为旧值，所得解析对象与旧来源完全相同；对实际旧、新来源生成的统一差分与保存的 38 LF diff 逐字相同。改动把作者最初写成“LF 1–180”的读取描述纠正为实际执行区间“1–230”、正文实际终点 156 LF。两个区间均覆盖全文，但作者读取命令的历史应按事实记录；本次修订如实保留了旧件和差分。未通过更换来源版本掩盖正文改动或补做数学审查。

## 3. 本审查的实际阅读范围与继承前提

已完整阅读仓库根 `ising-model/AGENTS.md` 的 31 LF，按 exploration 子代理范围执行；未读 AGENTS2。本次只读材料和新增 scratch 审查，不改任何受审对象、仓库文件、其他 unit 或远端。

当前 CHU 正文 156 LF 全部读过，并在写本审查前再次完整读回；本次读取不是抽取结论或只检查八个公式。第 2 节六份 CHU 对象以及当前来源、冻结引用的 14 个不同对象均已按本地实际字节核 SHA256、Bytes、LF、Git blob。哈希和解析程序只处理身份、差分及目录清单，不作为数学证据。

本次必要的 CA/TP 材料位于 `/workspace/scratch/d781838df207/readonly_unit_sources/`。这个缓存名不代表另一 unit：四份来源都属于本 unit 的既有定理链。

| 来源 | 本次实际读取 | SHA256 / Bytes / LF | Canonical Git blob |
|---|---|---|---|
| `cactus-source-reduction.md` | 完整 1–413 LF；分段 1–240、241 至实际终点 413，并定向复核 CA1–CA6 | `359d4dcfe3a229dd4d1bec2e45c00d3ca099242ae7396c57093548bd3eb935fa`；25641 / 413 | `5fc30b31bf8891e5d46d31cc6d03dfef65c094da` |
| `review-cactus-source-reduction.md` | 完整 1–278 LF；分段 1–150、151 至实际终点 278 | `adc2db8c4f3c8899b9bcef2a3750523cda496f51ceeac9e59b5fb4bd7e89386d`；28208 / 278 | `f507d808abc9ee8950777d7fec42466bf6fe84f7` |
| `tree-path-source-payment.md` | 实际 1–100 LF，含原有限模型、定理接口及 TP5；余下定量证明本次未完整重读 | `571617eafbd08c80750dae1428377a02019879ca523df2a1b1682f8cea313d8e`；19896 / 398 | `d57c59a75bd25a7cafaad877de2eec5f21ea85ad` |
| `review-tree-path-source-payment.md` | 身份元数据核对；本次没有新读其正文 | `120c4ce98e05faf8ee4efbb93a60a9d70111c45b986b2f55b634bf3bc2b1c840`；26779 / 421 | `df578d40080ddc9495092ff856dd7ce1b53bf8fc` |

四份实际原始字节身份与 `batch43/baseline.json` 中不可变第 42 批 commit `6a604902b8b1a752cea1e9a0e74c2fe470bfeeea` 的对应 canonical 条目相符；canonical 路径为 `research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/` 下的同名文件。这里依据已提供的原始 GET 字节、身份与 baseline 清单，没有由本审阅者新发远端 GET，也没有把带额外末尾 LF 的旧缓存冒充 canonical 原件。

CA 作者是 root 与 scale_review24，既有完整独审作者为 unicycle_review29。本次完整读其正文和独审，是为了核定 CHU 应用的几何条件、原量保持、零速率和全有限时间量词；不是把已有独审的 PASS 当成对 CHU 新推导的审查。TP5 的完整定量证明及更早 TM/PM/UR 或外部祖先继续作为 CA 的既有明确继承前提，不宣称本次重新全审。CA 后段关于响应的谱限制与小时间条件没有偷渡成 CA5 的前提，也没有把那些响应结论作为 CHU 的新结果。

CHD 的下列五件已在紧邻任务中由本审阅者完整读过并完成独审及作者接收核对，本次重新核定精确身份后复用。此处明确区别已有完整阅读与本次新票，不将重新核哈希写成第二次全文数学审查。

| CHD 对象（位于 `actual_average_research/`） | Bytes / LF | SHA256 | Git blob |
|---|---:|---|---|
| `cyclic-hub-deletion-obstruction.md` | 28294 / 556 | `5fcf268937728dbaf5f90e236b33346021d1bb5af8708b2aae34b4838973543c` | `782336ade55d08dd192bd91d76e816bff3c4838b` |
| `cyclic-hub-deletion-obstruction-source.json` | 8406 / 119 | `b960ecf25c1cb88719bf95cb1dac3a95e845059b953b501909f6030fc5e6287f` | `bafd255cb4457806a73f5c35bb5be15ae0d9c5ef` |
| `cyclic-hub-deletion-obstruction-author-freeze.json` | 3512 / 64 | `41ee39a37c9370aa3803826b3d42a710d7838974c9c4516f8d1d01d17d116d67` | `1ea6b6e24a4b46f0198857ab8e3cf22ab3cd0efd` |
| `review-cyclic-hub-deletion-obstruction.md` | 26067 / 290 | `9d42f069cb6eb805ace0618e79753ee7b96768d97b42e73a88c153393ddc07a6` | `7f379b91b952d03d32f0129ccd59c300d0610967` |
| `cyclic-hub-deletion-obstruction-author-acceptance.md` | 9647 / 62 | `1dafa98773a76200bfd478e95d99b757753e06d05a800409f5dd485d2a607296` | `92309a76bdcbd30985d757f03da1a02091ef57d9` |

对 CHD 原 Q、原 \(B_C\)、原 \(\Pi_0\) 和实际 likelihood 的定义，继承的是该次完整审查中明确读取的 RP/DC 等本 unit 来源。CHU 没有新增一个 current 表示定理或改变这些定义。本次没有新增其他 unit 的结论或新 primary paper 为前提，也没有把未读 TP review 正文记成新读。

## 4. CHU1：图、原全源与归一化的独立重算

设 \(S=\sigma_0\)。普通叶在给定 \(S\) 后独立，其相对自旋 \(S\sigma_r\) 均值为 \(\theta=\tanh J=1/2\)。对三角，直接零场高温展开给出每对特殊顶点的相关
\[
\frac{\theta+\theta^2}{1+\theta^3}=\frac23.
\]
因此原全图相关包括 \(G_{0r}=1/2\)、\(G_{1r}=G_{2r}=1/3\)、不同普通叶间 \(G_{rs}=1/4\)。普通叶的消去在 hub 上只产生与自旋符号无关的常数，故不会改变三角相关。这些计算核对的是原全图，并未使用删除后或潜变量图来定义初始适应量。

逐行相加得到
\[
F_0=1+2\cdot\frac23+\frac N2=\frac N2+\frac73,\qquad
F_1=F_2=1+2\cdot\frac23+\frac N3=\frac N3+\frac73,
\]
\[
F_r=1+\frac12+\frac23+\frac{N-1}{4}
=\frac N4+\frac{23}{12}.
\]
这里 \(F_0-F_1=N/6>0\)，且 \(F_0-F_r=N/4+5/12>0\)。于是对每个 \(N\ge2\)，严格正的统一原速率正是 \(q_N=F_0^{-1}=6/(3N+14)\)，并满足所有物理顶点的 \(q_NF_i\le1=w_i\)。该核算不依赖一个渐近的最大行和近似。

CHU1 固定全源 \(X_N=\sum_i\sigma_i\)。后续 \(X_a\) 只是确定性的待测线性可观测量；没有用 \(a\) 重算 \(F\)、\(q\)、先验或观测分布，也没有允许 \(a\) 依赖输出记录。这正是 CA3–CA5 中 \(a\le w\) 的顺序要求。所有物理速率严格正；新 latent 速率为零的情形只在表示步骤出现。

## 5. CHU2：原实际 posterior、完整记录与张量域

给定自旋，\(O_t=t s+B_t\) 的有限 \(t>0\) 似然相对零漂移 Brownian endpoint 为
\[
\exp\{O_t\cdot s-\tfrac t2\|s\|^2\},\qquad
\|s\|^2=q_N(N+3).
\]
平方范数确定而不随自旋改变，因此物理 posterior 恰为原 Ising 先验在字段 \(h_i=\sqrt{q_N}O_i(t)\) 下的倾斜。期望是这个原实际混合输出律 \(P_{N,t}\)，没有用零信号 Gaussian 律、组件 law 或归一化 pair law 来替换。

对 \(t>0\)，\(Y=O_t/\sqrt t=\sqrt t\,s+Z\)，而 \(\sqrt{tq_N}Y=\sqrt{q_N}O_t\)。这逐项给出 CA4 的同一个输出及字段，而不是仅仅同样的方差。所有有限 \(N\) 下，物理先验全支持、字段有限时配分函数严格正，所用 posterior 与 cumulant 均有定义。

完整 Brownian 记录的论证也成立：任意 \(0\le v\le t\)，
\[
O_v-\frac vt O_t=B_v-\frac vt B_t.
\]
右侧整个 bridge 过程独立于 \(B_t\)，且 Brownian 路径原本独立于自旋；故 bridge 过程独立于 \((\sigma,O_t)\)。可先在所有有理时刻使用有限维 Gaussian 独立性，再由路径连续性得到整个记录的结论。因此 endpoint 对自旋 posterior 充分，完整记录下的每个物理 cumulant 以及其实际平均都与 CHU2 相同。这里只是固定有限图、固定有限时刻的充分性；没有建立或调用新的无限体积/固定 \(R\) 转移。

由 cumulant 对每个槽的多线性，
\[
\kappa_{4,h}(X_a,s_i,s_j,s_k)
=q_N^{3/2}\kappa_{4,h}(X_a,\sigma_i,\sigma_j,\sigma_k).
\]
即使三个物理指标相等或部分重复，等式仍成立；平方给出精确 \(q_N^3\)。全部有序三元组保留，且只第一槽是源，不存在把源槽再乘一个 \(q_N^{1/2}\) 或误删重复指标的问题。于是 CHU2 两边确实对应 CA4/CA5 的原第四张量总能量。

## 6. CHU3：完整 CA5 应用检查

该图是有限、连通、简单、零初场、有限非负耦合的 cactus：唯一循环块是 \(0,1,2\) 三角，所有普通叶边均为 bridge。hub 的度随 \(N\) 增长不破坏 cactus 性。

观测支持是全部原物理顶点。因每个块的物理端点均属于观测支持，最小块—顶点 incidence 子树包含所有物理顶点和所有块；没有漏掉任何观测或先删掉 hub 的普通叶。唯一 cycle 的 retained ports 恰为三个，所有 bridge 恰为两个。因此对任意 \(N\ge2\)，CA2 成立，\(R=V\)，CA11 源投影在全部原物理系数上是恒等映射；其后的 latent 表示不是改变原模型的观测支持。

CA3 已由第 4 节的精确 \(q_NF_i\le1\) 证明；CA4 与原实际实验及能量的逐项一致性已由第 5 节证明。代入精确 CA5 并取 \(u=t\)，一次给出
\[
E_{P_{N,t}}\sum_{i,j,k}
|\kappa_{4,h}(X_a,s_i,s_j,s_k)|^2
\le (1+6\sqrt t)^2
\sum_{i,j,k}|\kappa_{4,0}(X_N,s_i,s_j,s_k)|^2.
\]
不需要把定理按 leaf 或 cycle 重复使用，因此不会积累 \(N\) 个误差，也没有额外 \(\rho\) 因子。CA5 明确允许全部有限 \(u\ge0\)，并无谱假设；CA27–CA33 等响应论证的谱或小时间范围没有附加到本应用，也不能作为删域似然已获支付的理由。

边界已逐项检查。\(a=0\) 时左侧为零；一般 \(0\le a\le1\) 包括零系数和端点系数。\(t=0\) 应直接取零字段，不能用 \(O/\sqrt t\) 的定义；CA5 的零时刻形式给出所需从属源能量比较，而 \(a=w\) 时初始能量相等。\(N\ge2\) 使本文原实验中的所有量有限且 \(q_N>0\)。所有有限 \(t\) 的结论可以分别应用，但系数随 \(t\) 增长，稿件只声称固定有限时间的 \(N,a\) 一致性，没有声称一个同时对全部 \(t\to\infty\) 有界的常数。

## 7. CHU4：原初始能量严格正与原分母

零场 spin-flip symmetry 给出所有一阶及三阶奇矩为零，且 \(\sigma_0^2=1\)。四阶联合 cumulant 的三种配对均为 \(F_0\)，故
\[
\kappa_{4,0}(X_N,\sigma_0,\sigma_0,\sigma_0)
=E[X_N\sigma_0]-3E[X_N\sigma_0]E[\sigma_0^2]
=-2F_0.
\]
保留的单个有序对角项 \((0,0,0)\) 因而贡献
\[
|-2q_N^{3/2}F_0|^2=4q_N^3F_0^2=4q_N.
\]
其余项均为平方，得到 \(T_{0,N}\ge4q_N>0\)，这里没有把旧 CHD 的概率原子当成归一化能量下界，也未换成稀疏源能量。

原方差 \(V_N=\sum_{i,j}G_{ij}\) 的全部项非负，且 \(N+3\) 个对角项为一，所以 \(V_N\ge N+3>0\)。CHU4 正确地在 CHU3 两边除以同一原 \(6V_N\)，并保留 \(J_{3,N}=T_{0,N}/(6V_N)\)。左侧从属源能量仍按全源 \(V_N\) 归一化；没有改用 \(E X_a^2\)、latent 自旋方差或删除后的方差。严格正下界避免了零初始能量的比值边界问题。

## 8. CHU5–CHU6：潜变量树的完整 law 等式

\(\eta=\sqrt{2/3}\) 严格位于 \((0,1)\)，所以 \(K=\operatorname{atanh}\eta\) 有限且为正。把三角的三条原边全部替换为 \(z\) 至 \(0,1,2\) 的三条边，并保留 \(N\) 条普通叶边，所得图连通，有 \(N+4\) 个顶点、\(N+3\) 条边且没有循环，确是有限树。没有留下原三角的一条额外边。

原孤立三角的零场 law 由完整的三变量 Fourier 展开确定：全局翻转令三个一阶系数和三阶系数为零；剩下只有常数与三项相关。已重算的相关 \(2/3\) 给出稿件的 \(1/8\) 展开。新树取公平中心 \(\zeta\)，给定中心后的每条子边条件权重为 \((1+\eta\zeta\sigma_i)/2\)，于是联合归一化因子确是 \(1/16\)。求和时奇次 \(\zeta\) 项消失，偶次项的系数为 \(\eta^2=2/3\)，逐项证明 CHU6 的八种物理构型概率相同。

这个结论是完整边界权重恒等式。两个归一化三角边界 law 相同，故对应未归一化权重之比为与 \((\sigma_0,\sigma_1,\sigma_2)\) 无关的正常数；乘上任意一组未改变的普通叶边因子后仍可提出该常数。因此加回共用的 hub 和全部普通叶时，整个物理先验仍相同，而不只是在孤立三角上匹配了三个相关系数。

对任何有限实物理字段 \(h\)，乘以 \(\exp(\sum_i h_i\sigma_i)\) 后同一个逐构型等式仍然成立；latent 字段保持零，求和 \(z\) 不改变倾斜后的物理 marginal。由此全部物理矩与 cumulant 都逐字段一致。耦合同一物理自旋样本和同一物理 Brownian 噪声后，原实际 endpoint 及完整原记录也一致；这不是从无条件二阶相关相等推断 posterior 相等。

新中心的源系数和观测速率均为零。物理全源 \(X_N\) 以及所有 \(X_a\) 完全不变，故本例的原 \(V_N\) 也是精确相等，不只得到 CA 在一般消去源情形中的方差不增关系。physical \(F_i=E[X_N\sigma_i]\) 因完整先验恒等而保持原值；center 的适应式是 \(q_zF_z=0\le w_z=0\)。latent posterior 可有非零均值，但其零源、零速率不会因此失效；任何含 \(z\) 的后三槽张量项都具有零观测权重。若在树渠道上形式添加 \(z\) 的纯噪声记录，它也独立且无信息，不更改原物理记录的 posterior。

这些检查解释了 CA5 应用中的精确有限表示。其本身没有证明一个新的 TP 定量常数，也不需要删域/current law 在两图之间相同。

## 9. CHU7：删除物理 hub 后的真实差异

对原图删除 \(C=\{0\}\)，原普通叶全部孤立，特殊顶点间只剩原 \(1\!-\!2\) 边。因此其诱导补图零场相关为 \(\tanh J=1/2\)。对增广树删除同一个物理 0 而保留新中心 \(z\)，补图中的两个特殊顶点由 \(1\!-\!z\!-\!2\) 路径连接，零场相关为 \(\eta^2=2/3\)。叶仍然全孤立。零观测速率并不表示删除中心 \(z\) 或删去它的两条剩余相互作用。

两张完整图的物理相关均为 \(2/3\)。按照原 weighted deletion matrix 的定义，其物理 \((1,2)\) 项带 \(\sqrt{q_1q_2}=q_N\)，所以
\[
(B_{\{0\}}^{\mathrm{original}})_{12}
=q_N(2/3-1/2)=q_N/6,\qquad
(B_{\{0\}}^{\mathrm{augmented}})_{12}
=q_N(2/3-2/3)=0.
\]
这证明 CHU7，所有速率保持原值。该等式没有要求 \(B_C\) 半正定，也没有将 entrywise 差异提升为矩阵序或高阶 cumulant 的单调比较。两图的全部物理 posterior 相同和该删域矩阵条目不同并不矛盾：删除操作取决于原 interaction graph。

## 10. CHU8：归一化 complement likelihood 的逐字段检查

零场一条两自旋边若相关为 \(c\)，其归一化 MGF 为
\[
E e^{h_1\sigma_1+h_2\sigma_2}
=\cosh h_1\cosh h_2+c\,\sinh h_1\sinh h_2.
\]
原 complement 使用 \(c=1/2\)，增广 complement 在中心零字段下使用 \(c=2/3\)。每个孤立普通叶贡献一个 \(\cosh h_r\)；被删去的物理 0 不在 numerator 中。两种 full physical MGF \(\zeta_\Lambda(h)\) 完全相同、严格为正，并包括全部原物理字段。

将两个已经分别在零场归一化的 complement MGF 除以这个共同 full MGF 后相减，恰得到
\[
R_{\{0\}}^{\mathrm{augmented}}-R_{\{0\}}^{\mathrm{original}}
=\frac{\tfrac16\,\sinh h_1\sinh h_2
\prod_{r\in\mathcal O_N}\cosh h_r}{\zeta_\Lambda(h)}.
\]
没有遗漏未归一化配分函数比，也没有应补的 \(\cosh K\) 常数；这些常数已在各自 MGF 的定义中除去。它是确定字段的原删域 likelihood 恒等式，不是把单个组件 law 的实际密度和原实际密度互换。latent rate 和 field 为零是这里的显式前提。

因 \(\cosh h_r>0\) 且 \(\zeta_\Lambda(h)>0\)，上式在 \(h_1h_2\ne0\) 时非零，符号与 \(h_1h_2\) 相同；异号时为负。零字段时两 likelihood 均为一并无冲突，初始 \(B_C\) 记录的是其导数层面的不同。故稿件正确地不声称一个字段全域的 likelihood 大小次序。

从完整 law 相等不能把两图的重复 root current 分布、组件诱导补图或原 Gram weights 直接互换；CHU7–CHU8 已提供这种朴素识别失败的明确原始量。稿件没有进一步声称已经逐原子计算两张完整 \(\Pi_0\)，也没有推断两图任意某个全求和平均必然不同。本审查的 PASS 保留这一精确逻辑范围。

## 11. 与 CHD、CA 几何及原问题的关系

CHD 此前已经完整独审的固定 \(0<t<1/4\) 结论，涉及同一原 singleton deletion 的 \(M_N=q_N\to0\)、\(\tau_N\to1/4\)、同一 pair 归一化 law 下的正 score 极限 \(\gamma_t\)、严格大于一的 pair 质量极限，以及该原 \(\Pi_0\) 原子的指数小加权贡献。CHU 既没有更换那个原组件及同一输出 law，也没有重定义 CHD 的 pair normalization；这些原结论可以继续保留。

另一方面，本次严格满足 CA1–CA3 的应用已经控制同一族的完整原实际第四张量。因此该族的逐 pair 标度支付失败与完整实际 tensor 的 \(N\) 一致相对上界同时成立。CHU 的加强是给出“这整族原 tensor 的所需上界已有定理保证”的确切结论；它不再仅依赖坏原子的稀有性来判断没有得到原平均反例。CA5 的 proof 通过 full posterior law 做 tensor 比较，完全不要求 CHD 原删域 likelihood 在增广树上逐项保持。

没有从 CHU3 反推原 MC9、原 fixed-current likelihood mass \(L\) 的导数符号、general marked-cluster domination 或 moving/fixed 删除 Hessian 的比较；已知 tensor 上界也不是那些充分条件的必要性定理。特别地，当前 source Gram、原 \(\Pi_0\) 和辅助 latent 图的 marks 并未因 full-law identity 自动相等。

量词与几何边界明确：此处 \(N\) 是有限星形图普通叶数，hub 度无界而唯一 cycle 的 port 数始终为三。所有顶点均观测的四环有四个 retained ports，故不满足 CA2；三维立方格的多循环块也不属于这一 cactus 论证。稿件没有把它们判为上界反例，只声明当前应用不覆盖。没有把 \(N\) 识别成原真实 \(R\) 的穷尽、原网格尺度或三维体积极限，也没有建立临界性、全序列唯一性、非高斯性或共形协变。

既有完整 fixed-\(R\) 记录转移与其他已支付结论保持各自原范围；本次有限 Brownian endpoint 充分性只说明 CHU 的原有限实验没有遗漏记录，不能冒充新增的 moving tensor 统一转移。原非高斯共形标度极限仍为 OPEN 与稿件全部新结果相容。

## 12. 逐项裁定与保存接收

| 受审项 | 独立检查结果 |
|---|---|
| CHU1 | 原图、全源、全部正速率和精确最大行和归一化正确。 |
| CHU2 | 原实际 posterior、完整有序张量、重复指标和从属源解释正确。 |
| CHU3 | 所有 CA1–CA3 前提及 CA4 接口逐项满足；CA5 一次应用，全部有限时间量词和零时刻处理正确。 |
| CHU4 | \(T_{0,N}\ge4q_N>0\)、\(V_N\ge N+3>0\) 与原 \(6V_N\) 分母正确。 |
| CHU5 | \(\eta,K\) 有限正、三角完整替换成树、center 零源零速率正确。 |
| CHU6 | 完整三自旋概率恒等式、全图粘合、任意物理字段和全实际记录保持正确。 |
| CHU7 | 两张诱导补图不同；原 \(q_N/6\) 与增广零条目计算正确。 |
| CHU8 | 两归一化 complement MGF 的差、共同 full denominator、系数 \(1/6\) 与全字段符号范围正确。 |
| 全部无编号说明 | CA/TP 继承、CHD 复用、Gram/current 不可朴素替换、几何与原目标边界、来源修订和无数值证明声明均准确。 |

本审查的所有数学推导均为解析重算，没有运行数学实验、数值积分、模拟、符号验证器或以计算输出充当证明。元数据程序只核身份、JSON 来源字段、精确 diff 与 baseline 对应。未执行作者准备脚本；未改冻结正文、当前/旧来源、冻结、差分、祖先文件、仓库或其他 unit。

受审六份对象在审查及写作前的实际身份复核均与第 2 节一致；所采用 CA/TP canonical 身份和 CHD 五件链已如第 3 节核定。完成本文件后须以实际保存字节全文读回，确认本文件前后身份一致，并再次核受审冻结对象未变；交接消息给出本审查的 SHA256、Bytes、LF 和 Git blob，避免在正文形成自哈希循环。

**最终裁定：CHU-author-v1（正文 SHA256 `ee0e5436095096151aaacb8c2c628886660f33aa2bb345a3550ac822ed01c455`，当前 source-v2 / freeze-v2）完整独立非作者审查 PASS；无必须修订项；新增且仅新增一张 CHU 数学票。** 作者全文接收与后续具体批次采用另行记录，不能把本审查预先写成已发布。

