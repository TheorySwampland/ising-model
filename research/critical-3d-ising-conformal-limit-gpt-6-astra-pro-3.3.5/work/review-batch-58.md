# 第58批发布采用核对：原 Gram 质量／协方差迹全阶联合矩（PT）

Ising 3.3.5，2026-10-12 UTC。核对者：/root/advance_matrix_marks（MM）。对象为 root 在20:48:12 UTC正式冻结的自然第58批最终报告、source、七件数学／独审／接收副本、导航差异及发布路径。本核对是发布采用审查，**0张新增数学独审票**。

## 1. 结论与审查身份

**采用核对 PASS；必须修订0，所声明采用范围内阻塞0。** [最终报告](../output/batch-58.md)与[本批来源](../input/batch58-source.json)忠实采用 PT 已完成的一张新完整非作者独审及真实主要作者接收，没有把初始辅助矩预算写成原实际正时间预算。原三维临界非高斯共形全标度极限继续 OPEN。

PT 的数学作者为 root 与 RCO /root/review_current_occupation；完整非作者审者为 CO /root/advance_current_occupation，唯一 PT 数学独审票仍为 CO 的1票。RCO 的实际作者接收、root 作者阅读、本次准备及发布采用均为0新数学票。MM 先前的 PG 完整数学独审保留其历史范围，不转为 PT 票；本次没有重开 PT 或前提的第二次数学独审。CO 既往 PG／OM 作者及 AM59 合并采用审者身份已在新 PT 独审中披露，未被冒认为 PT 新构造的作者贡献。

原 PT 三件的零票／pending 历史文字，以及准备稿形成时的远端上下文，均保持原字节；当前状态由后出的 CO 完整独审、RCO 真实作者接收及本批报告说明。本稿不自证发布成功，也不预填第58批提交或未来 raw 回读。

## 2. 最终冻结输入与七件采用对应

最终冻结控制为本地 /workspace/scratch/d781838df207/batch58/report-freeze.json。以下三件身份均实际重核：

| 对象 | B / LF | SHA256 | Git blob SHA1 |
|---|---:|---|---|
| output/batch-58.md | 10243 / 120 | 1a24c2915b61376ad47b5fbf817110a12d2513068caf6d029c071f1b13caa1ce | 101de7cc30b1dd6eed6fd1a49038446636d0161f |
| input/batch58-source.json | 26470 / 543 | 8fdd83c076b0eb9f38c069d81ba0a512cf5d665cbb2bc8d1664b38cb5b9a4909 | be3894dbff3616498c2efc4abaf9abc9d36f4bc5 |
| batch58/report-freeze.json | 13343 / 330 | 2eb7c66612f083e87699a7273bff39beb56e1e881b4db8e8ec063debdddb9aa6 | 8751ee241881337fb4a8ce392d4daf5625888cfc |

七件原件来自 occupation_research/pi_trace_moments/，各自与 batch58_pt_preparation/work/ 的准备副本及本 unit work/ 的发布副本逐字节一致。原 basename、相对同目录链接及实际审阅对象没有替换；合计 **209481 B / 3331 LF**。

| work/ 对象 | B / LF | SHA256 | Git blob SHA1 |
|---|---:|---|---|
| [original-gram-mass-trace-moments.md](original-gram-mass-trace-moments.md) | 24494 / 587 | ff21b5758297efe3f7f1d985d7d0da95ebffc4d39735fbc300f69ea2550156b7 | 6b9f4486d0e2a17ffb6bf0d67561368698dff9c0 |
| [original-gram-mass-trace-moments-source.json](original-gram-mass-trace-moments-source.json) | 46737 / 694 | 67903032f6dfe5f8300836e44dc9dbf9f57ec97373cac5603ec41c26063b3a24 | 5d483985107d3fe3bbb4f6fbbf9f00b6d23b6478 |
| [original-gram-mass-trace-moments-author-freeze.json](original-gram-mass-trace-moments-author-freeze.json) | 8802 / 137 | ed96e00a511858af78d90a94789aa9aee5e530d8df7c0649560c4ffc10e21a9d | dd26bbd06af2ee0c91876428078c0a55f26f6135 |
| [review-original-gram-mass-trace-moments.md](review-original-gram-mass-trace-moments.md) | 23387 / 484 | fe9b6c0f84944cf34164a26d8851b9a55bc4698e6458b8034fa6df5860afb21c | b4ab8e5331863d41695563619c9d7b2862334f5d |
| [review-original-gram-mass-trace-moments-evidence.json](review-original-gram-mass-trace-moments-evidence.json) | 51146 / 744 | 33abd5d8b5b0cb0e4981cb393b4960152065ed8aa6d57fe84da42260dff88a91 | 9bb7d3518ed8c5bf1d30a7c465e1f50770552a40 |
| [original-gram-mass-trace-moments-author-acceptance.md](original-gram-mass-trace-moments-author-acceptance.md) | 11632 / 135 | c1fd39e6897cb7cf8d8007281392adf05f27f9bf94b5051a77f85412fa18370d | 0efccef444dd502452bacbba0db5e1096db7162f |
| [original-gram-mass-trace-moments-author-acceptance-evidence.json](original-gram-mass-trace-moments-author-acceptance-evidence.json) | 43283 / 550 | 3acd0468037cdf9865127f8e10a07a3330781811adaabbf3a86ba26ec050a3b8 | d199cd882fd721f2fb8c119853589d2a6ecd376a |

七件中的原 source／freeze、CO review／evidence 与 RCO acceptance／evidence 的身份互相对应。作者接收确实覆盖原 main、source、freeze 与 CO 两件；源记录中对四个非负参数的非阻塞说明，已在最终报告§4完整落实。

## 3. 本人真实阅读范围及复用边界

本连续会话20:42:05 UTC完成的 PT 预读归 MM 本人，不借用 root、CO 或 RCO 的阅读。其实际无截断全文范围如下：

| 原件 | MM 已完成的全文 LF 范围 |
|---|---|
| PT main | 1–200、201–400、401–587 |
| PT source | 1–250、251–500、501–560、561–620、621–694 |
| PT freeze | 1–137 |
| CO review | 1–240、241–484 |
| CO evidence | 1–220、221–440、441–610、611–680、681–744 |
| RCO acceptance | 1–135 |
| RCO acceptance evidence | 1–180、181–360、361–430、431–470、471–505、506–550 |

预读还全文读取准备稿1–117 LF、manifest1–449 LF，共 **3897个不同LF**；七件副本不重复增加正文阅读数。一次合并工具输出使 source 尾段截断、freeze 未显示，未据此记全文；随后以表列分段重新实际读完。准备稿9423B／117LF、SHA1ce26841db870f10ad85037f11d74c0333d27642e2e16c0a0b2a8ef371384a8f，与manifest17369B／449LF、SHAbd4d3ea5f85bc28da3d5d0e01919a0fcb98413e842ecb7ec7171eecf0e97a650，均保持该预读身份。

正式冻结交接后，本轮新实际全文读取：最终report1–120；source1–210、211–410、411–543；report-freeze1–330；ENTRY／README／input-README三份diff各1–21、1–18、1–15；pre-review-manifest1–106；navigation-record1–77；count-derivation1–48；root-reading-complete1–68；preparation-reception-confirmed1–119；第57批实际receipt1–184；new-link-record1–198。合计 **1847个不同LF**，列出的回显均完整、无截断。与已完成预读合计5744个不同LF，不把重复身份核验算作再读全文。

baseline8220LF及pt-reception-confirmed4892LF只解析完整JSON结构、必要决定／阅读／参数／来源字段和全部需核的身份位置，不声称全文语义阅读这两件。旧61件、PG前提及其他历史正文没有为本次0票采用核对重新全文通读；对其实际字节的身份核验也不等于正文阅读。此前 MM 的 PG 完整审查仍按其原记录保留，不把他人的 AM59 等阅读转到 MM 名下。未新读外部论文、形成中的 CAH 审稿或 AGENTS2 正文。

## 4. 原模型、原法则及有限定理的采用对应

报告§2与 PT6–PT12、CO review§3–§4及 RCO acceptance§2一致：任意有限 loopless、有限非负 pair 耦合、free零场 Ising；完整有限非负 source及rates、\(X=\sum_xw_x\sigma_x\)、\(F=Gw\)、\(qF\le w\) 均保留。指标限制到 \(I_*=\{q>0,F>0\}\) 只去除零贡献行，full source本身不截断；活跃块 \(Af\le f\) 支付真实谱帽，不对无源独立块附加全图谱帽，也不借 SAT 的不同假设代替此处论证。

原 source-plus-vacuum 两整数 current、完整 union根组件、任意整数及正偶占据、重复source的物理根都在。零相关渠道保留零未归一化权；\(q_k=0,F_k>0\) 的裸Q有意义但不生出活跃Gram根；无活跃根时不形成 \(T_0^{-1}\) 或归一化 \(\Pi_0\)。\(B_C\) 对称、逐项非负而不假设PSD；\(M_C=\operatorname{tr}B_C=\sum_{i\in C}q_i\)、\(\tau_C=\operatorname{tr}(B_C^2)=\|B_C\|_{\rm HS}^2\) 与原有序及重复标签相容。

报告保留 \(P_{kij}=-\kappa_4(X,s_k,s_i,s_j)=2f_kE_{Q_k}B_C(i,j)\)、\(T_0=\|P\|_{\rm HS}^2\)，以及原 \(\Pi_0(k,C,D)=4f_k^2Q_k(C)Q_k(D)\langle B_C,B_D\rangle/T_0\)。PT 的 P 是含一个原X的三指标张量。Gram权恰付一次，两个原Q均值在平方前；未变为固定根条件law、独立组件law或posterior组件law，也未使用component Jensen。

报告§3的采用链与 PT13–PT20、CO review§5–§6和 RCO acceptance§3–§4对应：保持 \(f,Q,q,w\) 固定，指定 observed \(i,j\) 在H的同一二块；single为\(2M\)，一对原组的两个cross matching共\(8\tau\)，L二阶的完整指定组为\(2\tau\)。两路分别在\(p\ge1\)、\(m\ge1\)存在，形式标签不因物理相合而合并；同一n中不同\(p,m\)项族不交，故可同时保留。

因此最终报告所采用的 \(K_{p,m}=2^n(n-1)!(p+m)/(p!m!)\)、\(n=p+2m\ge1\)，与 \(F_{p,m}=d_n/K_{p,m}\) 一致；原 PG 的 \(\|\Gamma_n\|\le(d_n/2)\|P\|\) 及 \(\Gamma_n\ge K_{p,m}c_{p,m}/2\) 没有多余根权或逆rate。零阶独立取 \(c_{0,0}=P,F_{0,0}=W_0=D_0=1\)，不把含\((n-1)!\)的式子外推到0。全根张量内积给原联合矩，随后才作 Cauchy–Schwarz。最终报告的同时W2／W3／W4、费用14／188／4016及混合14／47／4016/9／2008/3均与已审原件一致；不把裸Q常数移入原Gram。

## 5. 指数域、优先权及未付边界

报告§4与 PT21–PT28、CO review§7和 RCO acceptance§5相符：\(F_{0,m}=2(m!)d_{2m}/[4^m(2m)!]\) 只用于\(m\ge1\)，正系数sec四次级数与明确阶乘比给\((3m)!\) majorant，scalar稀疏指数比较给单侧5、双侧25；联合矩正级数的乘积上界没有冒称组件独立。每个 \(0\le\eta<\eta_*=(\pi^4/12)^{1/3}\) 可选合法r；HS阈值指数为2/3，没有端点或最优半径声明。

四变量的精确充分域保持为 \(0\le\alpha,\beta<\pi/(2\sqrt2)\)、\(0\le\eta,\zeta<\eta_*/2\)，并要求 \(0<r,s<\pi/2\)、\(a_r(2\eta),a_s(2\zeta)<1\)。平方因子费用4与25给最终费用 \(10\sec^2(\sqrt2\alpha)\sec^2(\sqrt2\beta)\sqrt{B_r(2\eta)B_s(2\zeta)}\)。原source的缩写按main／freeze的四个非负下界使用；CO、RCO已经明确接收，最终报告没有扩域。严格高整数矩推出固定非负混合实幂UI，也未用它构造无限组件law。

报告§5正确保留 DC5 的 \(M^2+\tau\) 加额外正矩阵项费用14、DC6–7的first trace及总质量平方加双trace费用36，GM／HM低阶mass、PG四叶网络及纯质量全矩／平方根指数均属既有数学。AM59有限内部符号证明与OM方法归属不改写，未声称修补外部论文旧审计缺口。PT新增范围仍是一般混合迹幂抽取、同时Wn、原Gram全混合联合矩及明确的迹／HS和质量／迹指数域。

原初始 \(\tau_C\) 不被提升为正时间删除HS控制。共同 \(p_t^{-3}\)、inverse Gram、带符号moving Hessian／score、退出后似然权、原 \(H/g\)、一般同步钟和完整观察relative posterior预算仍未付；正线性 \(e^{cM}\)、\(e^{c\tau}\)、无限非局部组件law及原完整3D目标继续OPEN。SAT、CAH、冻结后滤波／停时讨论均非本批PT前提或已采纳结论；不同组件仍面对同一实际输出。

## 6. 原来源字段、字节保护及机械核验

20:52:27.086007 UTC的写前行政门共1512项全部通过，无失败。逐个解析 root 接收控制中232个carrier／source_location，回到实际原JSON节点，再核该节点目标路径及B/LF/CR/NUL/末LF/SHA256/Git blob；不是只信exact汇总。完整枚举与所列位置集合一致，没有遗漏或重复替代：PT source76、freeze2、CO evidence77、RCO acceptance evidence77。

同时实际核 root 的66件不同保护文件，并与 RCO acceptance evidence 的66件记录对应；将PT七件中的作者接收两件计入后，本轮实际保护集合为68件。原source61清单按声明规范序列化后的实际digest为75ae3689d0727e1e0c3d66bed3b20875bcf87857c509c09d674cdcfd4c7a286e；接收66清单实际digest为8a089d6fb6bc79f0c4e5bebf2e3e82f3dcaebabff2d9b1c8ace7c35e2f0fce30。

PG的48处另从原PG source的45件保护记录及source.main、freeze.main、freeze.source构造，再与root记录及实物相核；PG45实际digest仍为0a771e819fc88fa9b2f27a50b3c7e5f4066655633a6f21ef1c7d6374f434559b。RP／HM／DC／problem四份缓存，仅在内存移除恰一个终末LF后重算canonical身份，四关系均符，未改缓存。上述实际字节核验属于本正式采用阶段；预读阶段的旧61件记录一致性没有被追写成当时已做的实际字节核验。

13件pre-review-manifest与report-freeze内嵌清单完全一致，实物合计484848B；root完整阅读记录对report/source/diff的身份与最终冻结一致。另保留24件控制／报告／来源／准备稿／差异／导航前后缓存／原收据身份，供本稿落盘后终验。所有七件原件、准备副本和发布副本均已按各自绑定核字节，不因basename相同而略过路径。大JSON记录的实际解析不增加数学票。

## 7. 真实第57批基线、收据与发布路径

[第57批实际收据](../input/batch57-publication-receipt.json)为8113B／184LF，SHA256 1ad53c30a0162b06f5df542d1f65be913c06f0a7773641f778f85912cffdc7b5，Git blob 7ae5fca32325483a04c82e650799a6337e101932；与本地batch57/publication-receipt.json逐字节相等。其真实成功更新为e6579f7f35b135e8344dea601653977377e8041e，Git时间20:44:57Z；14件412359B固定提交raw全部相等完成于20:45:09UTC，无失败。本人核收据的成功结构、逐件记录、总数／总B、与基线blob及本地历史字节的对应；没有把root的远端读取记成本人新发起的网络回读。

基线commit与source、receipt完全一致；root tree为2e1c516aafdfcc0269d48a51efc21fcd47bff21a，research tree为89cb0744e9ed12fbf4a2f4e42370a997cb2dd2a6，own tree为6eb25ab09244ce152942791ad01df3a2701ae8f3。实际解析未截断树清单，依Git tree编码从目录直接子项重新计算own的19目录及own根、research根、仓库根哈希，全部一致。该核验只读树元数据，不读取AGENTS2正文，也不把其他unit树哈希当成其正文审阅。

| 计数 | 起始基线 | 本批变化 | 覆盖计划结果 |
|---|---:|---:|---:|
| own blobs | 983 | 新增11；替换3导航 | 994 |
| own目录 | 19 | 0 | 19 |
| own递归项 | 1002 | 新增11 | 1013 |
| 旧非导航blob | 980 | 按原mode/type/SHA继承 | 980 |
| 变更路径 | — | 11新+3既有 | 14 |

14条路径严格等于七件PT副本、真实第57批receipt、本批report/source、本审稿及ENTRY／README／input-README三导航；13件预审清单加唯一待写本审稿即为完整集合。所有父目录已存在。逐条与基线集合求差得到11新及仅3既有导航；按该集合覆盖的计划保留980个旧非导航的mode/type/SHA，包括历史checkpoint与合并审阅材料。其他13unit及根／共享项保留计划明确；实际执行须取最新main并核own起始树仍等于冻结基线，再非force更新。此处验证的是可执行范围和继承计划，没有把尚未发生的第58批远端更新记为完成。

## 8. 导航、链接与最终交接

三份冻结diff实际全文读毕，并以导航before缓存和当前导航字节重新生成unified diff逐字比对。ENTRY从458至468LF，仅新增本批内容并将旧第57批当前标题改作历史标题；README从524至533LF，input/README从501至509LF，二者均只插入本批条目。各before blob与第57批不可变基线及实际receipt对应，未损伤原历史正文。

最终report与三块新增导航共28个相对链接，重新从实际Markdown抽出并解析，逐项与new-link-record对应；其中4处指向本稿，其余24处均已存在。另七件包内同目录链接沿用预读确认的准确布局。最终本稿保存后，4处待审稿链接须实际存在，再作同一轮终验，不修改冻结pending字段。

本次唯一新增为work/review-batch-58.md；不写额外evidence文件，不修改原数学／审稿／接收七件、最终report/source/nav、旧稿、其他unit或远端。Python仅经uv run作JSON、字节／LF／哈希、路径／链接及Git树编码核验；没有数学程序、数值扫描、模拟、符号软件、旧测试或数学祖先的无关重审。

本文保存后须本人实际全文读回，复核68件保护、24件控制、13件预审字节、232来源位置、PG48、canonical4、14条最终路径与28处链接，再交接本稿非循环最终B/LF/SHA/Git身份。**采用PASS、必须修订0、0新数学票**；独立PT数学票保持CO的1票，原actual正时间与完整3D目标继续OPEN。
