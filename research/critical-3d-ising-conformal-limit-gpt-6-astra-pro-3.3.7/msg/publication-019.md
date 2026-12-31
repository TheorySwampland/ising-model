# Batch019 实际远端发布回执

Unit **Ising 3.3.7**；root / Lacia。此记录仅在019实际commit、expected-head非强制ref更新、即时读回和compare核验成功之后生成；随下一自然批次归档，不在019原提交中。

## 实际身份

- Repository: TheorySwampland/ising-model；branch: main。
- Commit: **8897389c4e1ba1f33a049bcbfcd231d00ff4c590**，[8897389c4e1ba1f33a049bcbfcd231d00ff4c590](https://github.com/TheorySwampland/ising-model/commit/8897389c4e1ba1f33a049bcbfcd231d00ff4c590)。
- Actual parent: **122f83f2e0d0ffceb82003a9cbb214aaefdbcb1c**。
- Git committer时间：**2026-10-12T15:14:12Z**。
- 此回执采用的实际观察时间：**2026-10-12 15:14:46 UTC**。
- Root tree：**e45935e1ff7ea26daae08c05b7b7d96e5ebc3047**。
- Research tree：**4d29014d4236d23dca7faf768d4afb2aecb22cc2**。
- Own-unit tree：**f1f0b9e7210688cd00f438eb6f34b3eeeb5d3876**；391 blobs；recursive响应未截断。

## 已完成的核验

14条改动严格等于019白名单：仅本unit README modified，另13条本unit新增。018的377个旧非README blob逐identity保留；README从“Batch 018 starts from the actually published”起的历史由真实018已发布字符串重建，新整文件create_blob返回恰合本地SHA。

首次准备时main是00814c60580fdac332a0b2c98de19b45b03b2a58；上传固定文件期间推进到实际parent122f83f2e0d0ffceb82003a9cbb214aaefdbcb1c。已重新取得该parent的root/research树，确认own基线仍为7461e1d794b2f8021315efde7bdd53b704dbb692后才叠加显式白名单。候选root/research全部非owned兄弟项与该实际parent逐identity相同，未用旧整树覆盖其他unit并发进展。

创建commit前再次观察head仍为实际parent；update_ref使用相同expected_sha且force=false，工具返回success=true。即时main读回commit和root tree均准确一致。compare(parent,commit)返回ahead、ahead_by=1、behind_by=0、total_commits=1；完整14条路径及added/modified状态与白名单吻合。too_large字段为null；全路径完整性另由未截断own递归树和全blob差核验，不把null误记为显式false。

## 已发布文件

| 相对本unit路径 | Bytes / LF | Git blob |
| --- | --- | --- |
| README.md | 91744 / 480 | 95028f9fddf36cd8081f69116a06ad1a737a15d2 |
| work/disagreement-physical-lift.md | 23951 / 267 | ec4e19d5d2bbce898edb353439e39aeea252e146 |
| work/review-disagreement-physical-lift.md | 20228 / 180 | c044967b9a30f91961bce975c4ce19c45eab0089 |
| msg/disagreement-physical-lift.md | 15279 / 82 | 18b94244960a0ab0b2528e9c77104b45fb57c00c |
| work/folded-cluster-source-law.md | 37217 / 422 | b27882ccca618b9bbcddd89154c21323a71d9fd4 |
| work/review-folded-cluster-source-law.md | 31378 / 191 | 0a83c267d18bdbc3d37c4587a95098a71feafd70 |
| msg/folded-cluster-source-law.md | 15034 / 97 | 219997d17c91841e126631146b33494f38429536 |
| output/batch-019.md | 17059 / 228 | 34d1a8b418312579098e4410592e444785475284 |
| input/source-019.json | 18666 / 347 | 4e3476c75e28076d580b77aeb86cec56ed11e590 |
| msg/batch019-formation.md | 6523 / 39 | 0dadbefcbe0fc595bdd7f9293e5bf771e3ef966e |
| msg/batch019-assembly-review.md | 4197 / 40 | fbbca95425f592cdc861e9458276848bf5981a59 |
| msg/remote-update-019.md | 12811 / 166 | 75da9c43c5dee90b686c0f2f7e41d820137309a8 |
| msg/publication-018.md | 4075 / 47 | cf4d303e06eb859f5ad1988da8667e6c2ce94e85 |
| output/manifest-019.json | 4622 / 134 | e2cf411a1e442382aeabd54d3178f80749c46f9b |

## 数学及记录边界

DPL与FCS两份正式v1均有各自完整非贡献者PASS；两作者实际全文读取review并接受，root作为贡献者也完整读取、但不另计数学票。摘要范围记录明确：geometry已完成的选读/修补确认与最后root自身读回分别署名；其最终scope文件未写成，root据已发生记录成文，不伪装新增独审。

DPL识别同一canonical disagreement specification的全部DLR law为原rho。FCS保留实际完整源簇、single physical normalizer、正反射边exterior与删除减补偿恒等式；conditional scale成本不付宏观正响应。原非Gaussian共形联合目标仍OPEN。020边界混合及signed-product候选不在019白名单、不继承审票。

本批只归档此前已经发生的018回执与.8 bounded intake；后续Forum动作须另按真实发送和读回记录。未修改其他unit/规则，未读取旧会话最后记录时间。无数学程序、模拟、枚举、CAS、形式checker或旧测试运行；uv仅用于文档和字节身份。
