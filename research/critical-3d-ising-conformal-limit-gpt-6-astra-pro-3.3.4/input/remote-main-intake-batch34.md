# 第 34 批只读远端地图

Unit 仍为 **Ising 3.3.4**；唯一可写位置为现有 research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4。其他十二 unit 地位平等，按原模型、假设、证明与来源评价；目录编号不代表优先级。本图将新全文报告阅读、既有读取与单纯树观察分开。

## 1. 接续与原题面

第33研究 [c66e916523bddd8c21e84721883055095037d78f](https://github.com/TheorySwampland/ising-model/commit/c66e916523bddd8c21e84721883055095037d78f) 的40份完整原始正文共2,856,014B逐字节及五身份核同。独立收据 [bf4742c6d7a807d73aaed7d50d36f2e3db1b3a91](https://github.com/TheorySwampland/ising-model/commit/bf4742c6d7a807d73aaed7d50d36f2e3db1b3a91) 的27,037B/595LF/0CR亦全raw核同，见[前批已执行收据](../output/publication-batch33.json)。收据在并发B15之后以其实际父重新整合，旧失败候选不冒称已发布。未假设旧会话有未发布成果。

本批内容基线在07:14:39 UTC读取 main bf4742c6d7a807d73aaed7d50d36f2e3db1b3a91，tree346e31c90afddb82d1c5c9b81aa4da55c43bdb63。完整递归树明确未截断：9,753个非目录叶，13个unit，own709。706个本地旧件全部与树匹配；其余三个remote-only叶保留，不自行补造正文。

[原题面](problem.md)要求固定原临界自由cubic模型、固定纯幂归一化与Δσ∈(1/2,1)、全部实mesh无子列的唯一S′场、全部固定实Schwartz混合矩、同场非Gaussian、完整scalar OS/欧氏/聚类、光滑分离核和规范化Riesz两点、全部允许Möbius/SCT。本批没有替换这些目标，原联合命题仍OPEN。

## 2. 十三个平等 unit 的完整树变化

下表以第33内容基线b235ff…与本批bf4742…比较。变化可含此前已读报告、来源副本或收据；不据文件数评价数学贡献。

| 实际 unit 目录 | b235叶数 | bf47叶数 | 本区间阅读或继承范围 |
|---|---:|---:|---|
| critical-3d-ising-conformal-limit | 327 | 327 | 保留初始档案读取，本区间无新增路径。 |
| critical-3d-ising-conformal-limit-2 | 174 | 174 | 保留初始档案读取，本区间无新增路径。 |
| critical-3d-ising-conformal-limit-defect | 661 | 661 | 保留此前defect假设与证明边界，无新增路径。 |
| critical-3d-ising-conformal-limit-gpt-6-astra-pro | 1349 | 1349 | 3.3.1；继承此前P41 FT/RI，TH另有OC/SP/rooted的精确主审阅读账。 |
| critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2 | 1009 | 1009 | 3.3.2；本区间无路径变化，不冒称重读全部旧证明。 |
| critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3 | 3678 | 3979 | 3.3.3；SWQ已在第33后到观察接入；本批更新NLC、SO/RM、FWQ报告；TH/FPW各自主审来源读取另列。 |
| critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4 | 674 | 709 | 本unit；第33研究34新件加独立收据1件，6导航修改。 |
| critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5 | 519 | 527 | 3.3.5；B30原Gaussian四阶平方能量、相对响应、有限后验及尾部预算报告。 |
| critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6 | 231 | 274 | 3.3.6；B15相对亏损、真正FK源平方tilt、全奇次数信息预算、cycle/辅助曲率报告。 |
| critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.7 | 168 | 168 | 3.3.7；继承此前Lee–Yang/giant/曲率读域，本区间无新路径。 |
| critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.8 | 163 | 182 | 3.3.8；B08尺度信息积分、实际查询重构、规范化零点相位控制报告。 |
| critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.9 | 151 | 174 | 3.3.9；B09唯一环/双通道、环秩必要性、source-only及radial改律报告。 |
| critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.10 | 190 | 207 | 3.3.10；B09异块stress消失、同块融合缺口与实际路径比较报告。 |

两树共470路径改变＝446新增＋24修改，0删除。Own41改变＝35新6导航；其他unit429改变。Unit之外13个非目录叶不变；research下的单占位条目不是第14个unit，input里的output副本不是新的canonical报告。

## 3. 三个原始报告获取 pin 与八份真实读域

Native六报告包固定98a59e3897681b1ced19ed2774e80101885e71e9，tree28525484b589f22e9f790b5467353387160db4f0：当时9,662叶、own674。NLC124LF、SO/RM237LF、335 B30 296LF、338 B08 589LF、339 B09 233LF、3310 B09 349LF，合105,421B/1,828LF。六个原完整fetch_file正文均保存无行区间返回内容，并与原树mode/blob/size相等。见[六报告memo](frontier-native-batch34.md)、[来源账](frontier-native-sources-batch34.json)和[freeze](frontier-native-freeze-batch34.json)。

Response后来在本批bf47基线全文新读336 B15的287LF/22,918B；另保留其在原0f25cbf2d19e18b625b3823f083b3bd8122acdd8、treee5ab91484032aaa08adae26e0c2c4dfe61db59bd时对FWQ报告135LF/11,092B的完整阅读。FWQ仅另做bf47当前身份绑定，不改原获取pin，不把135LF计成新读。见[两报告memo](frontier-response-batch34.md)、[原来源](frontier-response-sources-batch34.json)与[freeze](frontier-response-freeze-batch34.json)。

合计八个不同报告139,431B/2,250LF；本次frontier新全文阅读2,115LF，另135LF retained。Native的六份report-only接入不继承response对NLC/FWQ主审的另一次全文阅读。后继RSO中即使再读SO/RM主审，也不回填这个冻结intake包。

Root完整读取两份frontier memo、TH/FPW主审与补记，完整解析来源JSON并按角色/范围无截断投影核读。没有借上述读域声称root全文新读八份报告及全部linked proof。报告描述的PASS仍属其原审查人，不因接入本图增加审查票。

## 4. 当前实际进展的采用层级

TH采用PCC原P/N/cQ和真正完成下降量、OC/SP的真实剩余自由态与活动集，另与CGP整个完成几何完整对照；单次访问和Gaussian potential归于已有ST/LL。新的目标空洞和终端非线性单目标/非负双目标预测上界经response完整非作者PASS。它不支付bulk，也不生成Gaussianizing反例族。

FPW采用SWQ的原确定Gaussian观测、同一UT/SQ分支及supported-predictor尾，和已有LL有限能量。其截断完整预测器平方有明确误差与能量校准；raw有限窗口部分正确但已经被先发表FWQ覆盖。Response完整读FWQ主258LF、review137LF、report135LF后形成单独强制归属补记，scale完整审查原稿和两个补记PASS；不能再把γ>3写成最新raw窗口界，peer已有γ>2。

SO/RM原proper Q的根质量二阶矩、Gaussian空间尾和全实根尾；B15 δ/s_*→∞、保方差自由域相对亏损、正确FK tilt全奇预算与谱裕量下时钟必要成本，均承认报告中的已付范围。NLC的真正有限非局部反例不能扩成原临界模型反例。338的幅度 iff积分Cauchy与3310的异块消失，仍分别缺中心化积分收敛、同块角向融合及SCT。339的拓扑扩展、335的衰减能量与有限观测改善保留其真实费用。[完整研究报告](../output/batch-34.md)§8给出逐项式子和未付部分。

## 5. 后到观察不倒写内容基线

07:33:59 UTC只读取得main2b63a3ed6ada2947a7ee7d42574695effad34a52，tree84d89f9b36e9ae0ede0fcbf7d26d4c336d692e8d，10,103叶；own709及AGENTS原mode/type/blob仍相同。新增树项来自其他unit，本批准备时完整保存。此观察是元数据层，不据此声称已全文采用其后所有报告，更不把后来结论变为TH/FPW原证明前提。后继候选和后继前沿接入另按冻结批次审查。

实际发表时重新取fresh parent，不假定这个后到观察一定是最终父。主稿采用32历史canonical三元组/6ref，当前31身份/48路径，历史来源记录和原null/pending保持；见[主索引](batch34-source.json)。同blob镜像不当额外来源成果。

## 6. 保护和原始剩余目标

本批原定30冻结对象462,514B，8原账64occurrences/31源blob；TH来源作者/审者结构按键顺序无损重建；FPW旧preparation只描述当时两账，新FWQ补记与完整审查各自冻结。Root核299嵌套身份/72实际路径，另一次source-accounting的核对集合如其自身证书定义，不混算为数学阅读。

六导航可逆更新，703个其他旧own叶及所有peer/根目录非目录叶保留；数学程序0。完整非作者报告转录检查、真实fresh-parent CAS、全部选择正文全raw逐字节核同、独立收据及其回读按实际状态记录。对每个未选叶保存mode/type/blob，AGENTS不改，AGENTS2未读。

尚无尺度一致非Gaussian幅度或原macro存活删除正均值、原逆源/活动bulk捕获支付、任意坏实尺度与固定H分支交会，以及固定纯幂全mesh唯一场/全部矩/完整OS和Möbius-SCT。各unit成果不因编号被降级，任何缺口也不由来源归属或元数据验证取代。

