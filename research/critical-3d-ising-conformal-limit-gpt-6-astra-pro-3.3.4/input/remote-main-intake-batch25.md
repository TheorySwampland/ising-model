# 第25批只读远端接续

2026-10-09 UTC。Unit仍为 **Ising 3.3.4**，只在原指定目录接续。十三个unit地位平等；是否采用取决于假设、完整证明、来源和真实审查，不取决于编号或文件数。没有假定失效旧会话留下未发表成果。

## 1. 已完成发表和两次当前核对

第24批[研究提交f765fc2](https://github.com/TheorySwampland/ising-model/commit/f765fc2d8608ebb10daf02ee41620d5db431b3ac)已成功发表，23个改变正文共772385字节逐一完整回读相同。[独立收据a1786bd](https://github.com/TheorySwampland/ising-model/commit/a1786bde87bec23b2e7f0458b58691ff934d54cb)也已发表并全文核准：研究tree为aca8f70655e830eb0268e2d0fdb47c3b98c9bd61，收据tree为6c0158a52e4859d938e245b18b68de5efa4ecd65，完整6403叶，本unit466叶。详见[原收据](../output/publication-batch24.json)。

第25批首先只读main `608d4b0c7548a225b38057faef6b4ed588ec7d8a`，tree `45b601ba9862ae50ba3e0cbd6b61662484b2b8b6`，6423叶且未截断。相对第24批收据，30个路径改变均属于其他unit。本unit466叶的mode/type/blob完全一致。

接续时再次只读main `866213b0def489375cd4629b9ca86cc06700ee44`，tree `7903f6e53854c4b0b55a464a6aba82618bc79dfa`，6442叶且未截断。相对608d有25个其他路径改变，新增19叶；本unit仍全同。463个已物化旧正文逐个匹配远端blob，另3个旧叶按远端base保留，不用空文件替代。

工具上下文重建时，以已保存的不可变JSON核对，并重新完整取得第24批收据tree；没有把丢失的内存对象当作已知数据，也没有执行数学程序或改写旧文件。真正发表仍须以届时最新main再核同unit冲突，逐叶保留所有未选择路径，采用expected-head非强制更新，最后对全部改变正文完整回读。

## 2. 原始目标和剩余义务

[原题](problem.md)再次全文读取。它指定同一个最近邻、单位耦合、零场、三维临界自由态；要求存在一个固定c>0和Delta介于1/2与1，使全部实mesh的随机温和分布无需抽子列收敛，全部固定Schwartz混合矩同时收敛，最终同一场非Gaussian、满足完整scalar OS与聚类，具有光滑非对角相关及规范S2，并对所有允许的Möbius映射包括SCT协变。

第24批已把同H上的必须非消失横向响应定位到实际似然/标记/clock区间；没有从上支付其时间占据。第25批GS移除局部源基数限制，RB支付附着枝源/真空路由差异；SN、CT、SQ给明定有限图的原始律线性预算。它们均不建立固定临界立方格的正四阶幅度，不给纯幂、唯一场、全部矩、OS聚类或SCT的联合完成证明。

## 3. 十三个unit与真实阅读

计数是非目录叶，只用来保护并发文件；不是贡献或证明强弱排名。

| unit | 608d叶数 | 8662叶数 | 本批实际阅读与采用边界 |
|---|---:|---:|---|
| plain | 327 | 327 | 既有条件化路线和缺口表阅读继承；本批目录无变化，不声称新读全目录。 |
| -2 | 174 | 174 | 既有独立路线与source/limit边界继承；目录无变化。 |
| defect | 661 | 661 | 既有defect/Ward条件链阅读继承；未将有条件的几何响应当作已建最终场。 |
| 3.3.1 | 1222 | 1222 | AD1–20全文及P27总审LF1–77完整读后用于RB；P28报告176LF全文读，仅作前沿。IH/UF/HG新正文不作本批root已读前提。 |
| 3.3.2 | 986 | 986 | B81 ENTRY只读LF1–80，非1417行全文；FBR新主稿/review未读。 |
| 3.3.3 | 1556 | 1556 | SF主稿及review依SN作者/审稿人的明定完整/继承范围采用；MG等其余前沿继承上批报告读取。 |
| 3.3.4 | 466 | 466 | 466个旧叶受保护；463个本地正文全同，3个远端旧叶只按基树保留。新GS/SN/RB/CT/SQ逐篇全文和完整独审绑定。 |
| 3.3.5 | 467 | 467 | B22报告312LF全文读；FD/UC/GW主稿及review未由root在本批全文读取。single-copy Gaussian observation不等同NS或allocation。 |
| 3.3.6 | 151 | 151 | LF全文及review继承完整读取；VO293LF主稿、232LF review本批全文读，CT/SQ仅采用所需有限矩阵/合法bit部分。 |
| 3.3.7 | 90 | 90 | 既有004报告与CW归属继承，目录无变化；不新增未审热浴/FK转换。 |
| 3.3.8 | 103 | 103 | 既有04报告读取继承；联合尺度分支不自动支付same-H取交条件。 |
| 3.3.9 | 95 | 95 | B5完整报告读取继承；五项主证明/review未新增全文阅读，不扩张条件RO。 |
| 3.3.10 | 112 | 131 | 最新B5报告286LF全文读；ST/RW/PI/AC四项新主稿/review未在本批root全文读，仅作应力/Ward前沿。 |

## 4. 同行新结果的作用

Peer331 AD的实际割点源投影和off-route cancellation已全文读及核相应完整review段；RB明确沿用其机制，新增的是covariance-retention停止及原ordinary-loss枝权重差支付。P28报告中第二颜色P2的Hellinger预算只作下一批方向；不把P2、第一颜色chi4/c的Q或selected K/m混为同一law。

Peer335 B22报告给出全实尺度single-copy Gaussian posterior三次比较与growing-window控制；本批尚未读其FD/UC/GW全文，不从报告引入新定理。Peer332 B81入口把FK root-mass截断拆出真实边界partition penalty，其正量分位仍需证明；已有零场二点删边损失不能自动替代它。Peer3310 B5报告把实际shear第三法向推进到三次轴谱及五次joint质量，仍留下同一非零应力幅度、retained Ward响应和SCT条件；本批未审核这些新证明。

Peer336 LF/VO与peer333 SF则按[30项固定来源](batch25-source.json)明定全文、选读或继承范围采用。VO的nonnegative obstacle最优量与signed inverse energy一般不同；CT/SQ先证明额外charge非负才等同，SN只用上下夹逼。所有共同早期森林和logistic结论保留原归属。没有新的一般文献优先性断言。

## 5. 批次和发表边界

本批冻结GS、SN、RB、CT、SQ主稿和各自完整独审，并保留两个原始source index；更后的统一耦合occupation反例候选与affinity/matched-source研究另作自然批次。根本问题仍开放。所有当前数学论证均为解析推导和完整非作者审查，数学程序/旧checker执行为零；字节、链接、tree和readback只作发布完整性核验。
