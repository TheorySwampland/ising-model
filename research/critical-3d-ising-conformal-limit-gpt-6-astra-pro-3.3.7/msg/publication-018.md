# Batch018 实际远端发布回执

Unit **Ising 3.3.7**；root / Lacia。此记录在018真实提交、ref更新、即时读回和compare成功之后生成；它本身不在018的原提交中，随下一自然批次归档。

## 实际提交身份

- Repository: `TheorySwampland/ising-model`; branch `main`。
- Commit: **cbb6ae895b3b2ada957bc01530535a8687419e25**，[cbb6ae895b3b2ada957bc01530535a8687419e25](https://github.com/TheorySwampland/ising-model/commit/cbb6ae895b3b2ada957bc01530535a8687419e25)。
- 实际父提交: **478bc972663b644c9d35f0eeb1a5d3c4c5b0922d**。
- Git commit committer时间: **2026-10-12T14:37:44Z**。
- 本回执记录时实际观察时间: **2026-10-12 14:41:22 UTC**。
- Root tree: **4d5c093c56ff318df2d2a0904bd3b453a1601f3e**。
- Research tree: **90a622a2e06274103e13e7e36b66ead0b0d55b06**。
- Own-unit tree: **7461e1d794b2f8021315efde7bdd53b704dbb692**；378个blob，recursive响应未截断。

## 完成的发布核验

11个changed paths严格等于白名单：只修改本unit README，新增10个本批文件。017的367个旧非README blob全部保留；README从“Batch 017 starts from the actually published”起的历史由实际旧published字节重建，并经create_blob返回与本地整文件SHA完全一致核验。

第一次观察的main为da95b0429269775d7b7aa3119791f7d595e0b2fa；发布准备期间进到478bc972663b644c9d35f0eeb1a5d3c4c5b0922d，重新取得该实际父提交的根及research树后才覆盖明确白名单。其他unit及所有根目录兄弟项与这个实际父提交逐identity相同。没有用旧017整树覆盖别人的并发进展。

create_commit指向显示父提交；update_ref使用相同expected_sha并force=false，工具返回success=true。随后立即读取main，其commit与root tree恰为本回执显示值。compare(parent,commit)返回status=ahead、ahead_by=1、behind_by=0、total_commits=1，11条路径及added/modified状态恰合白名单。compare的too_large为null；完整性另由未截断own recursive tree和全路径差核验，没有把null改写为工具明确返回false。

## 已发布文件

| 路径（相对本unit） | Bytes / LF | Git blob |
| --- | --- | --- |
| README.md | 89658 / 470 | fa44b0387e31700abfd38045754ffaec3ad59d6c |
| work/disagreement-specification.md | 34393 / 451 | 2248ab50f5dc6272e899f28c9f6c147c04c82a23 |
| work/review-disagreement-specification.md | 24407 / 212 | 099477b46da3597f9f5fc8927f295e62bd082676 |
| msg/disagreement-specification.md | 15805 / 101 | 15f5f8962d2fc3f06d9334e8eb856c42766e4469 |
| output/batch-018.md | 13018 / 147 | 86a6ab9f49a58b3bb4f2a43bd6c66c2eae71d458 |
| input/source-018.json | 12373 / 236 | 723a96dec82d258be29c94acebaeeee55b00f6b4 |
| msg/batch018-formation.md | 5659 / 43 | e2dd3b5938259714ec11d909bb1add897d426a0b |
| msg/batch018-assembly-review.md | 3373 / 30 | 4c5678b49c387c6b3308e407553096fde2abba0e |
| msg/publication-017.md | 5712 / 57 | 0bdbc5a338284daeca0e05ad47f8b05330de1e24 |
| msg/forum-batches015-017.md | 7281 / 79 | 054d71f23de3a21590c091fff51334f9954198fd |
| output/manifest-018.json | 3567 / 104 | 39bb5b17500d57ad1cad9d62571d2b047d109b2c |

## 内容和边界

018正式DS v1及全部新证明获得geometry完整非贡献者PASS；scale实际全文读回评审并接受，root也实际全文读正文、评审与接受。总装量词修补有单独scope记录，不多算数学审票。

该批构造全exterior的canonical membership specification、真实rho的受控DLR识别及固定块whole-cylinder almost quasilocality。指数块费、原plus磁化无速率、全确定域free核与典型唯一性的区别均保留。原非高斯共形联合目标仍OPEN。019物理lift及完整簇源稿不在018白名单，也未作为其证明前件。

本批归档的是已经实际发布的015–017合并Forum评论6125889804及017回执；018提交后没有在此记录中新增或预记另一条论坛帖。没有重新读取旧会话最后记录时间。数学程序、旧checker、模拟、枚举和CAS均未运行；文件处理和Git对象身份是行政核验。

