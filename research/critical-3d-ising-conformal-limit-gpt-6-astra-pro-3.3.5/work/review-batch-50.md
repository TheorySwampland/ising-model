# 第五十批：报告、来源、导航与采用接收

Ising 3.3.5。接收核对者：/root/review_sixth_curvature。日期：2026-10-12 UTC。

**结论：PASS，无必须修订项；本次报告采用核对新增数学票为 0。** 本批沿用本人已完成、全文读回并正式交接的一张 TMC 完整独立非作者票。现在核对的是精确报告、来源、作者侧接收、复制件、导航和发布清单，不重新给 TMC 或任何祖先投票。

本轮只新建 own work/review-batch-50.md。TMC 正文/source/freeze/独审/作者侧接收、DSS 历史笔记、三份冻结导航、以前的审稿、其他 13 个 unit 及根共享路径均未修改；未写远端，未新开子代理。原三维非高斯共形全标度极限仍 OPEN。

## 1. 本轮实际阅读和复用边界

以下均为本人实际工具输出阅读，不把 root、作者或他人的阅读声明转记为本人阅读。

| 对象 | 本轮实际范围 |
|---|---|
| ising-model/AGENTS.md | 全 31 LF，未读 AGENTS2 正文；Python 只用 uv run。 |
| output/batch-50.md | 全 186 LF，最终冻结状态。 |
| input/batch50-source.json | 全 323 LF，最终冻结状态。 |
| work/review-theta-marked-curvature-obstruction.md | 全 350 LF：1–180、181–350；首次 1–180 合并显示局部省略，随后实际完整重读 50–110 补齐该处，最终覆盖无缺口。 |
| work/theta-marked-curvature-obstruction-author-acceptance.md | 全 42 LF，root 作者侧最终接收。 |
| TMC source / author-freeze | 分别全 194、116 LF；所有局部绑定及来源/角色说明。 |
| batch50/report-freeze.json、copy-record.json | 分别全 132、65 LF。 |
| batch50/navigation-record.json、pre-review-manifest.json | 分别全 50、98 LF。 |
| batch50/new-link-record.json、tmc-reception-confirmed.json | 分别全 176、73 LF。 |
| navigation-diff-ENTRY.md、navigation-diff-README.md、navigation-diff-input-README.md | 分别全 21、18、19 LF，全部新增文字及唯一旧标题变化。 |
| input/batch49-publication-receipt.json | 全 201 LF；真实提交、父树及 18 个 raw 回读描述符。 |

batch50/baseline.json 共 6,170 LF，完整解析全部对象和清单，机械检查计数、路径、模式、目录层次以及树对象序列化哈希；这不等于实际阅读其 739 个历史 blob 的正文。旧 own input/problem.md 的完整 20 LF 阅读复用紧接此前的第 49 批接收，本轮重核精确字节和 canonical 关系。

TMC 作者正文 410 LF 的逐式完整数学重建复用本人原 TMC 独审，本轮没有再给其正文做第二次数学独审。原 RP、MCC、TG/FC 等祖先不扩大原阅读/审查域；本轮不重新打开外部论文。DSS 笔记只作 285 LF 原文件的精确字节归档与状态核对，没有读取其证明形成采用票。哈希所需的全字节读取和 Markdown 链接提取均是机械操作，不冒称全文数学阅读。

## 2. 精确冻结报告与控制记录

下列两件与委托、report-freeze 和 pre-review-manifest 的实际描述符全部吻合。

| 对象 | bytes / LF | SHA256 | Git blob SHA1 |
|---|---:|---|---|
| output/batch-50.md | 8954 / 186 | cc6ecf725c63c7179504b235f8628cb559c95b2c3a69e54248e2f00daffe6e56 | c7c8aa5279d5059bea0b4807d6325aa6cc0a5983 |
| input/batch50-source.json | 16513 / 323 | 9dd0a69d356a16a98b256d503c860c180c6e99039a45e3911fdf29f8f40b7864 | 334b6d42ec19b89fe8d2be3662f68ab9bc38fc8c |

本人另保存以下控制记录及三个 navigation-before/ 原始文件的精确写入前身份，以供本文件全文读回后重核。没有修改这些控制文件来倒填本次完成状态。

| batch50/ 对象 | bytes / LF | SHA256 |
|---|---:|---|
| baseline.json | 248969 / 6170 | c25ea1edd9c8e487c267b97d63202a9d5e0fa85835c1d8f20896b0a4f99c0790 |
| report-freeze.json | 5249 / 132 | 083be698951751d784fbf6d7f575e86dbabf10788a1ca229ac0eebc90cb5cc2b |
| pre-review-manifest.json | 4342 / 98 | 0b5711bb186416dbf1abdabe4fdc37dfac88736b9d7ec102ab3391f31cf3c27f |
| copy-record.json | 2770 / 65 | fbeabf346f1b360bb75355d92d22317a6478a128c7d1c142dd4fbfd1a527f73c |
| navigation-record.json | 1685 / 50 | 794757e1ba02a02f2425ea64e61ee86e746e10b76b609bd40deef8623739c5f1 |
| new-link-record.json | 5524 / 176 | 8e254145c87e96c51c91dd5068582a92aa4661f59434816823ac2a5aaddfc46e |
| tmc-reception-confirmed.json | 3095 / 73 | 7519727617d9203b95b7697d10d8a79987f1f14ab1bebeb532bbcc2e489b6b58 |

## 3. 七份精确复制与原绑定

下表前五件来自 actual_average_research/ 的同名冻结文件；DSS 笔记来自 dss_full_proof_research/official-proof-current-transport-notes.md；收据来自 batch49/publication-receipt.json。本人直接比较每一对完整原字节与 own 副本，同时重算四字段，全部等于本批 source、freeze、copy-record 和 manifest 的描述符。

| own 目标 | bytes / LF | SHA256 | Git blob SHA1 |
|---|---:|---|---|
| work/theta-marked-curvature-obstruction.md | 22800 / 410 | fdc886542c41eb468285cf73abeec8405fd23c685f2fdfd7c928203c9e472f1f | 760da3ebdddf6b681c59a61b9aecc18e6a667c4e |
| work/theta-marked-curvature-obstruction-source.json | 13293 / 194 | a0cf4c9d98cd6ab24b36fa548fce880a54c86047264573b5d755b1ab9cd00ca0 | 6dde96a9f06e021f106232f0b66984e701d4b4bc |
| work/theta-marked-curvature-obstruction-author-freeze.json | 6336 / 116 | 31a352e717753168728d8e2f8c30b45ce5a9e33a3045560c38c4dc136afc7a62 | 9125717a31abcc138ff2fe95ba0697c301a317d8 |
| work/review-theta-marked-curvature-obstruction.md | 27510 / 350 | ce32e641a37e9fa7b65b2e86e292fda8c87334772ed3ea035476727dcf6445d5 | 74368e25491b24208eadd28aa7de1210849daa9c |
| work/theta-marked-curvature-obstruction-author-acceptance.md | 5219 / 42 | 327953f222f50783ad456333bc805eab94aa86b4b5b1a4dfcdadd1f24b89de2e | 89c95880e43e602bd19616aee67be00a0dac7cb2 |
| input/batch50-dss-official-proof-route-notes.md | 17028 / 285 | beaffd685dd3728a10c71f1d1876a36905f90bdb0bd2b970dc1e99a97820b0bc | ed396bb5405847ca3fef53073ea514653b3bba64 |
| input/batch49-publication-receipt.json | 7736 / 201 | dfe2da32b5aebd3e1a88b905e079f4d070f82132cbed246c733f24dd47dae4b4 | 491238140ed02e6950915b65a22072965eb342f0 |

反向绑定回到原路径核验：TMC freeze 的两个 candidate 对象和七个 prior snapshot，共 9 个绑定全部匹配；source 的 manuscript 和全部 7 个 local_read_snapshots 匹配。source 与 freeze 的七个 snapshot 四字段及路径逐项相同。DSS 副本身份恰等于其中原笔记绑定，未在得到反例后修改其旧文字。

完整 TMC 审稿内的三件作者冻结对象表、作者侧接收内含最终审稿的四件采用表，分别匹配实际精确对象。batch50-source 的 reception 与 tmc-reception-confirmed 完整相同；后者所有原件、审稿和作者接收描述符再次匹配。没有只依靠新复制清单自我印证。

RP 本地缓存仍为 15924 B / 267 LF；仅在内存去掉一个末尾 LF，得到 canonical 15923 B、SHA256 58a07c1d99e17b5ab0afa396c79b827fa08987cefa3ac94c9b82f77ca62c5bcf、Git 016dbf0d0bddadbda6910aa0f24852657732f497，等于 TMC source 的 RP_cache_boundary。原题 canonical Git a7f72f81c2525372171d0ae3b6470d77a32bf8c6 及根 AGENTS 的基线 canonical Git 0f0b092d419aeb62b1cccce22a8c66929b38e05a 也通过一个末尾 LF 的缓存关系核验。MCC、其旧审票和 FC 的本批 canonical 索引均等于基线对象；这些只认证身份，没有产生新祖先票或新的远端读取声明。

## 4. 数学报告的采用范围

报告与本轮完整读过的最终 TMC 审票及作者侧接收一致。它采用的是九点、十边、最大度 3 的有限诱导 \(\mathbb Z^3\) theta 图，三条路径长 4、4、2；\(J_0=\operatorname{arsinh}(1/2)\)、\(H_0=3J_0+\log8\) 均有限。没有把这个耦合写成 \(\operatorname{atanh}(1/2)\)，也没有用外部临界点数值将有限先验识别为无限临界先验。

原 raw 权 \(W_0=321/16384\)、\(W_1=225/16384\)、\(D_{ab}=1/256\)、\(W_V=1381/65536\)，原 \(Z_V(0)=795/256\) 及连通 edge-copy 系数 \(2^{1-|C|}\) 都与既有独审一致。报告保留五行穷尽表产生的两旧分量正补项，没有删正项求负号；保留原 source-plus-vacuum 质量、完整外域 partition 平方和全域分母，没有改用条件在两个原子上的归一化 law。

重复根的原曲率按报告为
\[
\mathcal G^\phi_{rr,i}(h)=
\frac{W_V-W_0\sinh^2\eta}{\alpha^2\cosh^4(h_i+\eta)}.
\]
报告先给 raw 饱和残差，再给显式有限 \(H_0\) 的严格证书 \(W_V-W_0\sinh^2\eta<-127/131072\)，不以无限场直觉代替有限场结论。固定全正源 \(w_r=1,w_{x\ne r}=2^{-17}\) 的共同原分子 \(<-408359/2^{30}\) 与审票一致；新增点 \(i\) 的源没有删掉，九个原速率 \(q_j=w_j/\max F\) 全为正，\(qF\le w\)、真实 \(\rho\le1\) 及重复观察条目给出的 \(T_0>0\) 保留。

较宽 \(J,\varepsilon\) 区间采用的是两原子端点曲率及其有限 \(H\) 配方。固定 \(2^{-17}\) 完整源的上述数值余量只在 \(J=\varepsilon=J_0,H=H_0\) 采用；source 的 parameters 字段和作者侧接收明确限定此点，报告没有把它自动推广到整个参数区间。

被否定的是“任意有限铁磁图上所有固定非负递增原组件标记都具有非负单坐标曲率”的全称推广。所选 all-eight-cycle upset 未被识别为 \(B_C(j,k)\)、\(g(C,D)\)、它们的乘积或原完整 Gram 均值。报告没有将这项反例扩成原较小标记锥失败、全坐标和失败或实际平均失败。

原全正速率实际 Gaussian 混合使坏场开邻域在每个固定 \(t>0\) 有正概率；这只说明支撑，不能决定期望符号。报告保留这一点，并保留后续实际 pair 中的每个 \(N_{CD}\)、同一输出及完整 \(p^{-3}\)。原完整 moving 第四张量相对上界、MC9、全实网格极限、混合矩、OS 和 Möbius/SCT 共形要求仍未解决。有限正源不是原无限 Gaussian \(w_R\)。

已付 MCC 边/三角单割点类的凹性不受反驳；TG/FC 的固定标记支配不等于本次曲率命题。此前原相对下界、完整记录和 fixed-R 结果保持各自已审假设。本接收没有重新证明或撤销这些旧结果，也没有将 THS、OC3 或其他并行诊断纳入本批数学输入。

## 5. 作者侧接收、来源和零票历史

TMC 的主要作者是 advance_actual_average；root 提供已披露的诱导坐标及有限证书/范围要求，属于作者侧。本人原 TMC 独审在冻结前没有参与这些构造；其一张完整非作者 PASS 的独立性和身份保持。本次作为报告接收者不再贡献数学票。

root 的 42 LF 接收确实指向本人最终 350 LF 审稿，记录自己完整阅读并接收该实际对象。它没有声称连接中断的主要作者已经读过最终审稿；本批报告、source 与 input 导航亦没有代写主要作者的阅读经历。作者会话中断不被当作数学证据，root 接收也不变为第二张独审票。原 source/freeze 中的 pending 与零票字样是冻结时刻的历史，后续独审及接收另存，不回写旧件。

DSS 官方证明路线笔记保留原始 17028 B / 285 LF，明确尚未完整独审、零采用票、非 TMC 数学前提。把它列入原 source 的阅读快照和本批归档，不等于采用其 Hellinger/Hall 或全标记运输目标；后者不能越过本批反例。本人没有借此声称读过 DSS 官方全文。

Hansen–Jiang–Klausen 的既有 double-current/doubled-coupling 背景得到明确归源，所需的精确连通 raw 常数仍由 TMC 与原独审中的有限计数给出。作者、原审者和 root 的官方 HTML 实际阅读范围分别记录，没有把局部 Appendix B.2 阅读称为整篇论文阅读，没有新增计数优先权主张。本轮只接收这些精确来源范围，不新增官方网页访问或同行全文审查。

## 6. 导航、新链接与不可变基线

三份实际导航的 before 字节分别匹配第 49 批收据和基线 blob，after 字节分别匹配 source、freeze、navigation-record 及 manifest。本人重新生成三个完整 unified diff，逐字等于已亲读的冻结 diff；只有 ENTRY 的第 49 批标题从当前改为历史，其他变化都是本批新增块。

| 导航 | before Git blob | after Git blob |
|---|---|---|
| ENTRY.md | d917893e92902a19eff01b8bf2199cce54ee1d81 | f940edb20994df5278383ede2499d3d5279aafae |
| README.md | e84a6f0cd4f292f83e9cc3cdbc214526a2acd35a | 5631133847eab8d92c13a97f58c8b08f0b8914fe |
| input/README.md | 07534a2fc3350f253633be0172daa271ee4986be | 295ead384b71d3a8cd7fed7fac35f7c0ebfb2d43 |

全部导航保持一张 TMC 数学票、作者侧及报告核对零额外票，并保持 all-upset、受限 \(B/g\) 和实际期望之间的区别。README 的独审及接收“完成一张新 TMC 票”指同一已完成独审的采用链，不把作者侧接收额外计票。

从报告、三份实际新增 diff 内容及七复制件中的 Markdown 文件独立提取相对链接，所得 29 处与 new-link-record 同序同值，全部限定在 own unit 内。写入本文件前，26 处目标存在，另外 3 处分别由报告、ENTRY、README 指向本文件；没有第四处隐藏的接收目标。本文件不新增 Markdown 相对链接；全文读回后须确认 29 处均真实存在。

本批基线是第 49 批真实提交 1804f7e859f8b826ba9716b6400ff9e972ef1d8d；root 树 1dc0199d4f8870477dbee16ab2d48354a262dc89，research 树 b218fed265f54254d9a8593d9a896d3e254d3b6a，own 树 95b4e6001cd2b5e26ef1d4da6953ddd90a7c2d54。由全部对象条目重新按 Git 序列化计算 root、research、own 和 own 的 6 个子目录，共 9 个树哈希，均与记录一致，三层反向引用也一致。

own 基线为 745 项，即 739 blob 和 6 目录。当前 12 项 manifest 是 7 精确复制、报告、来源、3 导航，即 9 新文件和 3 既有导航变化；加入本文件后为 **10 新文件 + 3 导航 = 13 个变更，755 项 = 749 blob + 6 目录**。新文件不与既有路径冲突，本地新增路径集合在写入前恰等于那 9 项，没有夹带并行研究稿。

736 个旧非导航对象在拟发布树上逐个沿用基线 mode/type/SHA/路径。本地可核的 164 份旧非导航缓存中，154 份直接等于 canonical、10 份恰多一个末尾 LF，全部匹配；另外 572 个旧对象未物化，按基线身份保留，不谎称已下载或正文读取。其他 13 个 unit 的树及根/research 共享对象仅作基线元数据保护，不改写、不遍历其正文；AGENTS2 也未被打开。

第 49 批收据的提交及三树身份与上述基线完全一致。它记录真实父提交 700a3b0d2a5d3a1fe6ccd3a6070c3fc36427ba13，2026-10-12T12:58:21Z 非强制更新成功，并于 12:58:48 UTC 验证全部 18 个改变文件的 raw 字节。本人核了其 18 个描述符与基线和本地精确字节，总量 352079 B；三导航回到 navigation-before 比较。这是接收已有真实回读凭证，没有冒称本轮重新发送 18 次网络读取。

本接收不宣称第 50 批已发布。发布仍须在实际最新父树上保留其他对象、非强制且核对预期父提交地更新，并逐字回读新不可变提交中的全部 13 个变更；只有实际成功后才写新的真实收据。远端若变化，不得用本批较早基线覆盖他人新工作。

## 7. 最终结论及读回安排

全部报告/source/nav采用关系、7 精确复制、TMC 原冻结和接收反向绑定、29 链接及基线清单通过；没有发现需要修改冻结对象的问题。TMC 一张完整非作者票，DSS 历史笔记零采用票，本文件零新数学票。原问题和原完整实际相对上界保持 OPEN。

写入本文件前已保存 40 个控制/冻结原件/副本/来源绑定/指南/原题保护对象的四字段身份，以及全部 164 个本地旧非导航缓存身份。接下来实际完整读回本文件，再重核保护对象、原 freeze/source 绑定、12 项冻结 manifest、7 复制、三 diff 和全部链接，确认只增加本文件。最终 bytes/LF/SHA256/Git blob 与实际读回范围另行交接，不在文件内预写自哈希或把尚未进行的读回称为完成。
