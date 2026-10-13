# FWB040：仅由原磁化场上界驱动的 wired 边界率

Unit **Ising 3.3.7**；2026-10-13 UTC；本件为作者候选 v1 的审前交接。作者与数学形成贡献者为 **/root + /root/peer032 + /root/audit033**。新完整非贡献者审查 **pending，当前 0 票**。本件不预记未来审稿、作者接受、root 验收或发布。

## 1. 固定对象与本次职责

本批只新建 own work/field-driven-wired-boundary-rate.md 与本交接。其他 unit、root/shared、已冻结前驱均保持只读；没有读取、修改或使用 batch 039 的形成稿。Root AGENTS.md 与 own ENTRY.md 已实际阅读并在本次恢复工作时重读；没有读取 AGENTS2.md。GitHub 远端只经插件访问；没有 shell git/curl GitHub 网络。所有数学均为手推；Python 只经 uv run 用于文本、字节、行数与 hash，没有数学程序、枚举、数值、CAS、测试或形式化证明。

完整主稿为 [field-driven-wired-boundary-rate.md](../work/field-driven-wired-boundary-rate.md)，共九节、FWB1–44 及全部未编号证明。最终保存件身份：

| 对象 | Bytes / LF / CR / final LF | Git blob | SHA256 |
| --- | --- | --- | --- |
| work/field-driven-wired-boundary-rate.md | 32,475 / 483 / 0 / yes | 0b6c6c79e199d51769bec112379c81b24c247b98 | 8163f9ef74b0836a4602fcec71c9805b3b9b36bd0f3fa93242165dfb84ade70b |

Audit033 在最后形成修改后，实际重新全文读最终保存件 **1–170、171–330、331–483**，随后核主稿与 BS/CWR/RWB 三项直接 own 依赖的字节身份，再另取独立 clock：**2026-10-13 01:30:02 UTC**。没有以文件已生成、hash 相符、摘要或他人读稿代替全文阅读。该时间是作者读回完成事实，不是新独审票。交接自身的最终身份将在实际整篇读回与元数据核对后另行报告，不作自指 hash。

## 2. 结论和原题位置

一般输入只有同一原三维临界自由态的正均匀场磁化上界 \(M(u)\le C_m u^e\)，其中 \(0<e<1\)、\(0<C_m<\infty\)、\(0<u\le u_0\)。Theorem FWB-A 得 \(a_R=M_R^+(0)\le C R^{-e/(1-e)}\)，对每个实 \(R\ge1\) 成立。这里 \(u\) 是 Hamiltonian 指数中的无量纲系数；实际 plus 增量为 \(b_x=\beta_c\deg_{\Omega_R^c}(x)\)，没有改成无 \(\beta_c\) 的邻点计数、折叠 \(2\beta_c\) 耦合或自由态 arm 事件。

本批新接口是有限同图比较 FWB13 与直接 field-only dyadic 归纳 FWB26–33。它不假设 subcritical \(\chi\) 幂、不做 temperature interpolation，也不把高维磁化或质量定理当作三维输入。原模型已知的有限 GKS/GHS、随机流展开和 free exhaustion 只在各自合法范围使用。一般结论不需要 H2 或 Gaussian 前件。

应用时，H2 仍是完整原题中固定 \(c,\Delta\)、全部实网格和全部实 Schwartz 双探针的协方差极限。BS010 的 BS7–8/BS16 已把它转为全方向 lattice envelope；CWR021 在 \(9/14<\Delta<3/4\) 的已有 AF 论证给 \(e_\Delta=(14\Delta-9)/(18\Delta-9)\)。本批由此得到 \(p_\Delta=(14\Delta-9)/(4\Delta)\)，改善 own RWB037 的 \((14\Delta-9)/(2(3-2\Delta))\)。这里只使用 CWR 的 field 结论；CWR 的 susceptibility 推导保留原作者与原证明归属。

必须保留的先例边界：原 unit 在同一 envelope 窗口已证明更强的 \((14\Delta-9)/(5-4\Delta)\)，且有 \(\Delta=3/4\) 的 \(R^{-3/4}(\log R)^2\) 端点。FWB-C 不改善这个原 unit 结果，不覆盖该端点，不声称仓库最佳率。一般仅 \(M\) 输入接口是与这些已读具体对象不同的适用范围；公开检索没有被用作全库不存在结果的证明。

在严格窗口，\(0<p_\Delta<1/2<\Delta\)。若某项已有误差上界为 \(A_a a_{R(a)}\)，且 \(A_a\le Ca^{-\Delta}\)，本批只支付 \(R(a)\ge a^{-b}\)、\(b>\Delta/p_\Delta>1\) 的充分条件；固定宏观 buffer 仍未支付。GHS feedback 仅得指数 \(p_\Delta/(3-2\Delta+p_\Delta)<e_\Delta\)，不能 bootstrap 磁化。所需 pressure 指数 \(q_*=\Delta/(3-\Delta)>e_\Delta\) 仍缺；FWB44 明列留下的发散 mesh 幂。没有非高斯排除、纯幂振幅、全场唯一极限或完整 Möbius 结论；原题 **OPEN**。

## 3. 完整证明中的关键适用点

FWB4–8 先固定一个 \(g\)、固定 \(\sigma_g=1\)、把 ghost 纳入 source parity。磁化 numerator 是 \(Z^{\{0,g\}}\)，vacuum denominator 是 \(Z^\varnothing\)；重复 physical labels 按对称差消去，\(K(0,0)=1\)。所有图保留同一物理顶点集。Ghost-last 排序使纯 physical 路径的 explored set 只含 physical edges；旧 \(u\) 与新增 \(b\) 两条带标签平行边指向同一 ghost，old 在 added 之前。Binomial convolution FWB14 给真实 \(u+b\) 权重，无额外 \(1/2\) 或 2。

有限场比较的难点是 **first-hit**。原 source-\(\{0,g\}\) 路径第一次离开 \(S\) 时，切在 exit edge \(xy\) **之后**；此前只在 \(S\)，因此外点 \(y\) 确属首次命中。这个 \(\alpha:0\to y\) 才是合法 source-\(\{0,y\}\) backbone；残源为 \(\{y,g\}\)。所有原 ghost fields 留在 residual graph；先把 suffix 总和界为原有限 \(m_{G,u+b}(y)\)，再对合法 prefix 删除新增 ghost fields。禁止先切在“最后一次到达 \(x\)”就把前段视为 \(K(0,x)\)。

FWB9–11 单独支付 restricted AF4.6：固定 source-\(\{0,y\}\) current 的 first-exit-by-\(xy\) 事件，\(n_{xy}\) 必奇；把该边的全部 current count 置零后，源变为 \(\{0\}\triangle\{x\}\)。直到首次 \(x\) 前，\(x,y\) 均未先访，探索不受该改变影响，且仍留 \(S\)/避 ghost。先对 odd counts 求和给 \(\sinh J\)，改写为 \(\tanh J\cosh J\)，加回 even counts 再丢 even 限制，恰得 **同一原图、同一原 \(u\)、同一原 \(Z^\varnothing\)** 的 \(K^S\)。\(x=0\) 时直接丢残余事件，用 empty-source 总质量和 \(K(0,0)=1\)。Loops 全部保留在残流求和内，没有逐项 first-hit 假设。

FWB8 用实际 partition ratio 的 \(t b\) 导数直接证明此处的 fixed-prefix 删除单调性；所有删除后的 fields/couplings 非负，故 GKS 方向成立。FWB16 在合法 \(y\) 切口用残源 \(\{y,g\}\) 因子；不会在被 erase 的 physical 边界重新安装 plus spins。FWB17 用 \(\tanh J\le J\)；原 \(J=\beta_c\) 系数保留。

FWB18–23 是 Panis 3.9 所需总质量上界的保守展开：只取每条首次达 \(y\) 的 physical path **立即**接 \(yg\) 的互不重叠 magnetization 子族，故是 \(M\ge\sum\)，不声称所有 ghost backbones 都有这个首次达末点分解。\(R_y\) 只含 residual graph 中仍存在的 incident physical edges，不能再次乘已 erase 的 incoming edge 的 cosh。删 \(R_y\cup\{yg\}\) 后 \(y\) 无场孤立；真实 vacuum ratio 给 tail weight \(\ge2^{-6}\tanh u\)，再得 \(128M(u)/u\)（\(0<u\le1\)）。该证明同样适用于一般 \(d\) 的 \(2^{2d+1}\)，没有采用 Panis 的高维主定理。

FWB24–25 的每个 physical inner endpoint 只出现于一个 shell \(j=|x|_\infty\)，出边数至多 6，故 \(\min\Psi\le1536\beta_c M(u)/(nu)\)。使用 \(K^S_G\le K_G\) 只是同一 law 中路径子集；全文没有 \(K\) 对 physical volume 的单调性。这里一个实际有限图可以选自己的确定 radius；原 unit magnetic-mass proof 对所有 deleted-edge 图共用同一 **随机 radius 分布并控制期望** 的更强量词没有被替换。

FWB26–33 明列非循环次序 \(u_*=\min(u_0,1)\)、\(\theta=2^{-p-2}\)、先选 \(K\ge\max(2C_m,2^p u_*^{-e})\)，再选 \(A\ge1\) 使 \(1536\beta_cC_mA^{e-1}\le\theta\)，最后选最小 dyadic \(N_0\ge(A/u_*)^{1/r}\)。所有 \(n\le N_0\) 用 \(M_n^+\le1\) 支付；只有 \(n\ge2N_0\) 才用 small-field bound。\(S_n\subset\Omega_{n/2-1}\) 的 margin 使外邻点 \(y+\Omega_{n/2}\subset\Omega_n\)，并由 \(u_n\le u_{n/2}\) 比较 suffix。递推常数是 \(C_m+\theta2^pK\le3K/4\)；最终由 plus-box 单调性覆盖全部实 \(R\ge1\)。

## 4. Audit033 实际原始来源读域

以下是 **本 actor 的实际文字读取**。网页拉取但输出 clipped 的中段不计读过；有用缺口已用重叠区间补读。没有当前批次的 PDF screenshot/pixel 检查，也不继承其他 actor 或旧稿自述的视觉检查。

| 固定原始源 | 实际本 actor 读域与采用范围 |
| --- | --- |
| Panis，arXiv:2608.24868v1，官方 [HTML](https://arxiv.org/html/2608.24868v1)，2026-08-25 | 本批实际 0–170 的标题/模型/field setup；连续 operative 415–741，由重叠读取补齐。含 current/source 421–447、ghost-last 451–455、Defs3.4–3.5 457–489、Prop3.7 497–519、K定义524–534、Prop3.8/full proof536–553、Prop3.9/full proof555–582、Prop3.11/full proof591–621、Lemma4.1/full proof624–648、Remark4.2 651–659，以及高维 Prop4.3–4.4 至705和后续 scope 至741。采用的是 general finite expansion/mass 部分；高维结果只读 scope，未当三维前件。本记录不把曾 clipped 的300–507输出整体记为全文。 |
| EGPS，arXiv:2510.23423v1，官方 [HTML](https://arxiv.org/html/2510.23423v1)，2025-10-27 | 本批实际连续 1393–1609：1393–1515 与1503–1520、再1519–1609 补齐。含 general-J Remark5.5 1411–1414、ordering/Def5.6 1418–1441、backbone properties1444–1469、Lemma5.8/full proof1488–1520、Lemma5.10/full proof1542–1581；1582–1609 是邻接 scope。旧 RWB 审查本 actor 已实际读 §3.2.2 722–802，保留为旧方法归属记录，本批不采用其 temperature interpolation。未把本批曾 clipped 的 1347–1510 输出整体记成全文。 |
| AF，作者站点 [62-page PDF](https://webspace.science.uu.nl/~ferna107/papers/_86_Aiz_Fern_highd.pdf)，On the critical behavior of the magnetization in high-dimensional Ising models | 本批 PDF 提取文本连续 653–1179，来自653–833和828–1179。完整 operative §4 754–1071，含原 ghost-first788–794、consistent path795–811、exploration816–848、weight853–876、Prop4.4/full proof879–971、Def4.5 981–1000（989–993 first-hit）、Prop4.6/full proof1001–1024、Prop4.7/full proof1030–1039、Prop4.8/full proof1044–1071。部分扫描公式 OCR 不清，但采用的 parity/source 操作在正文完整展开；无 pixel 声明。 |
| DCP，arXiv:2404.05700v2，官方 [HTML](https://arxiv.org/html/2404.05700v2)，2025-01-10 | 本批实际 0–158，含 Def1.1 85–98、Thm1.2 statement100–109、Thm1.3 statement/full proof111–141，尤其 Eq1.19 137–141。核实 \(d\ge3\)、\(\beta\le\beta_c\)、固定 lower cutoff \(\le n\le L(\beta)\) 与 threshold \(1/2\)。没有声称读完其后 Thm1.2 的随机流完整证明，也没有把 DCP 长度作为 FWB-A 前件。 |

Root 在形成消息中报告自己直接读 AF PDF 文本完整 754–1071（曾缺805–812后实际补齐），后置 clock **01:18:27 UTC**；截图请求未给可检查像素块，因此明确不记 pixels。Peer032 报告 fresh AF 754–1071 与 Panis415–534，另保留它早先 mass-screen 的443–657范围，后置 clock **01:15:30 UTC**。这些是各自的作者 source-read 报告；本件不将其改写为 audit033 的读取，也不把作者手核计为独审。

Root、peer032、audit033 均手核了 restricted last-edge 与 immediate-ghost 子族的数学步骤；这构成共同形成过程。没有因三位作者都同意而预定独立审查结果。

## 5. 只读核对的公开原 unit 成果与真实审查记录

GitHub plugin 实际读取当时 main 为 **ecc41f912480a80a4c0854db777fcfdfccc799b3**，提交说明为 Ising3.3.2 batch131；本批以下对比全部固定在该提交。先读取 research 目录及其他 unit 的 work 文件清单，未把清单当成正文阅读。12 个其他 unit 的 work inventory 成功；critical-3d-ising-conformal-limit-2/work 返回404，属架构差异。Recursive tree 请求一次 Transport closed，随后改用足够的只读 contents；未改用 shell 网络。四次关键词 code search 返回空集合，因此不作任何“全库无先例”推论。

| 公开对象 | 身份和实际阅读 | 本批判断 |
| --- | --- | --- |
| 原 unit work/boundary-magnetization-bound.md | 17,258 B；Git blob c44fe1735b63f28e6693ce17f4bf76cee4900906；实际全文1–100、101–280、281–411，包含结尾 Review。GitHub line-range API 最后段截取的 final-LF 不能替代原文件 byte 验证，因此本件不为该远端全文虚写 SHA256/finalLF。 | 同 H2 envelope 窗口更强 \(s^{prior}_\Delta=(14\Delta-9)/(5-4\Delta)\)。完整手核 local \(\chi_n\)/DCP1.19 插值、\(\nu^*_\Delta=(5-4\Delta)/(4\Delta)\)、EGPS温度/场归纳链，与源适用范围一致。不是一般仅 \(M\) 假设的接口。 |
| 原 unit work/magnetic-mass-bound.md | 20,598 B；Git blob90f9073d0b1fc2120bb4194af3d61e743d6074bb；实际全文1–100、101–205、206–384，包含结尾 Review。 | 已有 Panis \(\sum K\) 与 \(M/u\) 随机 shell 长度，且对 deleted physical edges 保留 ghost、用公共 radius 分布；此方法优先权明确保留。全文没有 FWB13 的 plus/free 同图差比较或 FWB3 的直接 field-only dyadic theorem。其更强 magnetic length 不是本批前件。 |
| 原 unit work/research-ledger.md | Git blob5d5270d87132e1836100ada0e483ff3b29380850；实际选域151–166、232–240，尤其162–165和239；另实际 commit 导航370/410。未声称整本185,589 B ledger全文审阅。 | 记录 conditional magnetic bound 的 source/check，DCP1.19/threshold1/2/base/endpoint 检查，以及 magnetic-mass 的 lead+compactness reviewer完整检查与接收。是实际读到的历史记录；不是底层原审稿全文或本批新票。 |
| 原 unit output/status.md | Git blob47527ef89da61ebafb61ac5aa8d2ebc2e842a565；实际连续502–520已补齐曾 clipped 的510–519。 | 直接确认更强 boundary exponent、端点log、mass适用范围与未关闭的 magnetic non-Gaussianity。 |
| 原 unit handoff/README.md | Git blob4368f6494beeec6a7ef5d34c2c1d244c1768ee3b，3,425 B；实际全文。原 unit README 仅导航读取，曾截断，不记全文。 | 该 handoff 目录是另一旧任务的构造/模论候选历史补录，明确不重新认证，不是这两篇 boundary/mass 的正式独审文件。现有 work inventory 中未见另命名的 boundary/mass review 文件。 |

插件实际核原公开引入提交 **0796c9b24b3cb349db36d8885095b95ba7ba49e9**（2026-09-29 10:25:31 UTC，boundary）和 **d12f247d2f90b6d288773694ec0b26545e841c66**（2026-09-29 14:07:40 UTC，mass）；当时新增 blob 与上述固定 main blob 相同。完成相应正文、记录、DCP 原 scope 与 commit metadata 后独立 clock 为 **2026-10-13 01:18:45 UTC**。Root 已收到原 AF 链接、具体文本区间、first-hit/odd-even 依据与上述强率对比后，同意保留一般 M-only 接口的不同范围；这只是形成方向决定。

另外只实际读了 .3.3 的 work/panis-annulus-rate-audit.md **1–100**（blob0faa40ffe4e063df499e8c586cf6a830e9e209bb）与 .3.9 的 work/wired-response.md **1–100**（blobd4395a5ebe78a94055ba97f0dde786d558eca86f）。前者是 Panis2406.15243 annulus 源变化，后者是 compact-source wired response；都未全文读、都不是 FWB 前件，也不因此宣称其全文没有相关推广。

## 6. 直接 own 依赖及本 actor 读取边界

| Own 对象 | 当前核对身份 | 本 actor 实际读域与采用 |
| --- | --- | --- |
| RWB037 work/renormalized-wired-boundary-rate.md | 21,464 B /390 LF；blob cee45a63fd50c8211a71ca3392b80b00a7e28c7d；SHA256 87c8e76aba44a28aa91ecf3d00b24a940676959093fa3aab34a856ac77c47c0c | 本 actor 原整篇037独审已读；040形成阶段再次实际全1–220/221–390，后又定点读1–120及259–390。采用 H2/CWR 精确接口、own037率对比与FWB41–44的 pressure缺口；其temperature proof不是FWB-A前件。 |
| CWR021 work/conditional-wired-boundary-rate.md | 31,283 B /389 LF；blob097f9a24c9ec119e6b1ad5bd47ffa8e131c5b3ec；SHA25634807c59e37529dc2831ee130329a3df81850c0830c9bc7282a75a71c799a746 | 本 actor 前序审查准备已全文读389LF、其原review全文154LF及handoff141–161；本批fresh读main1–125，复用已实际读过的Sections4–5原field证明。只继承既有条件field power，不把旧票移作040新票。一次误用不存在的critical-wired-response.md路径返回ENOENT后，已按正确文件名实际读取；错误调用不计读域。 |
| BS010 work/boundary-screening.md | 28,267 B /359 LF；blob3add37a3caf73287c6cd0a1f293e3382412204d6；SHA2562b75d5d9168e4a0e15c7cfbe31fa00be44566e3c9f2ba0de9699c2fdc3b849e2 | 本 actor 已实际1–295，含BS7–8与BS16完整采用域；未声称读296–359。用于H2→lattice envelope，不作为一般M-only theorem前件。 |

以上三件与主稿一起在01:30:02 UTC之前实际重新核过metadata，身份与前序记录一致。旧 AF field-response、DCT sharpness 等来源在 CWR 原证明/审稿中保留；本批没有再展开或声称重新全文阅读全部旧论文。FWB 不改变任何旧接受件，不重新颁发旧审稿票，也不把作者角色沿前驱票继承。

## 7. 后续完整审查应面对的对象

拟由未参与040形成的 audit_response 作唯一新完整非盲独审；是否通过由其完整读取固定主稿、整交接与所需实际来源后判断。没有向它发送未冻结形成证明。Root与peer032作为作者的后续整读与接受只能记录为作者行为；本交接不替它们预填。

需要完整判断的是九节全部数学，而非上述导航摘要。特别应检查 source parity/one fixed ghost、restricted AF4.6 的event放宽与同一Z、first-exit在y的合法cut、原b与physical erase、immediate-ghost子族的方向/remaining-star cosh、finitefree均值到原M的方向、同图K而非volume monotonicity、shell逐点一次、全部base与all-realR，以及旧unit强率/不同输入量词归属。任何数学修改后应对新的完整对象实际重读，不能以旧身份或局部修复票替代。

本稿与本交接的独审当前仍 **pending**。若真实完整review到达，作者应实际全文阅读、核固定对象身份后才作接受或修订；接受追加应保留本审前前缀。发布归root统筹并核最新远端父提交。原任务继续有效，本批结论不被记为原问题已经解决。

## 8. 2026-10-13 已完成的完整独审与真实作者接受

本节仅追加在原审前 92 LF /18,358 B 之后；原前缀 blob `03e618dc5c5f61c5dd6939ba37f4fa87c431b578`、SHA256 `a19f35f657d322f7c9fce8b427c9b9cc648cfacceb9add8e284f8dbce3983b85` 原样保留。§7 的 pending 是当时审前状态；本节记录其后真实发生的审查与作者行为，不回填此前文本。

唯一新完整非贡献者审稿人为 audit_response。正式保存的 `work/review-field-driven-wired-boundary-rate.md` 共 12 节 /129 LF /20,151 B，blob `a5fdccfecda3a063455accf45064bf2a9faa2a9e`，SHA256 `4eac0e360d8b6c60e03b4f3df6fadba8a3e3adc471f67b47ceeb1ed3079fdef0`。审者实际整读保存稿 1–110 /111–129，再核 main/pre/review 三身份，另取独立 clock **2026-10-13 02:00:56 UTC**；结论为全九节 FWB1–44 与所有未编号证明的 **scoped PASS**，无必须数学或来源修订、没有 R1。其实际源读域按该 review §2 原文归审者本人，不借作者来源或前批旧票补足。

作者 audit033 已实际完整读取该 review 1–75 /76–129；随后核 main `0b6c6c79e199d51769bec112379c81b24c247b98`、上述原 pre 与 review 三件字节/行数/哈希，另取独立 clock **2026-10-13 02:07:11 UTC** 后，无保留 **ACCEPT** 该完整 PASS、所有来源归属及适用限制。主稿与审稿不改，没有数学修改、来源修订或追加审稿票。尤其接受 first-exit 仅在首次外点作合法切口、restricted parity-flip 使用同一原 vacuum denominator、immediate-ghost 只取无重叠子族、K 不取体积单调性，以及旧 unit 更强条件率优先、本批一般 M-only 接口不等于原问题解决的全部限定。

共同作者 root 报告其已实际整读 review 1–70 /71–129，核 main/pre/review 与原 92 LF 前缀后，独立 clock **2026-10-13 02:02:31 UTC**，无保留 ACCEPT 全稿 scoped PASS。root 此前实际全读 main483/pre92 的作者记录为 01:42:53 UTC；其原 unit boundary411/mass384、DCP v2 HTML49–204 的实际补源亦另有该 clock 记录，未声称本批新读原 ledger 或旧审稿底层会话。共同作者 peer032 报告其已实际完整读取 main 1–165 /166–330 /331–483、pre 全92、review 1–75 /76–129，再核三件与原前缀，独立 clock **2026-10-13 02:02:41 UTC** 后无保留 ACCEPT。以上均为已完成作者接受，均非独审新票；没有预记它们对此后追加段的读取。

因此本对象目前具有一件真实新完整非贡献者审稿及三位作者各自真实接受，零 R1；最终 handoff 新身份及追加段实际读回应在保存后另行核验。报告与远端发布仍须依实际完成状态记录，本节不预记未来提交或论坛发帖。所有数学仅手工推导，文本字节及身份核验不是数学程序。
