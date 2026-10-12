# Batch018 总装范围核对

Unit **Ising 3.3.7**；2026-10-12 UTC；核对者 **audit_geometry**。

**范围核对通过；这不是新增数学独审票。** 本人已为 DS 正式 v1 完成单独完整独审，本记录只核对下列总装是否准确复述该已审正文、来源和角色。019未冻结候选没有被读取或作为018的前件。

## 实际读域与身份

| 文件 | 本次实际读域 | 核对后身份 |
| --- | --- | --- |
| [output/batch-018.md](../output/batch-018.md) | 初版全文147 LF；root修补后完整读回 §§4–5 改动段 | 13,018 B；147 LF；blob **86a6ab9f49a58b3bb4f2a43bd6c66c2eae71d458** |
| [input/source-018.json](../input/source-018.json) | 全文223 LF；回读身份保持 | 11,193 B；223 LF；blob **77e3cfd9499d75c6a5a4fc075937544b8f7f4a5d** |
| [msg/batch018-formation.md](batch018-formation.md) | 全文40 LF；回读身份保持 | 4,765 B；40 LF；blob **7a88f38caba0041a722e707dba1c6302a17fadbc** |
| [README 新018段](../README.md) | 从文件开头到旧 “Batch 017 starts from the actually published” 之前的全部新段，修补后再次完整读回 | 新段5,505 B；26 LF；SHA256 **8bb45772a4323d43ce65f541112518bc710f941629352f604b0b6e22e64f89d8**；整文件89,658 B、470 LF，blob **fa44b0387e31700abfd38045754ffaec3ad59d6c** |

首次全读报告为12,924 B、blob **7f9a7f5fc99dfa18c126c0c25409b8fbd34691c8**；首次README新段5,443 B。上述修后身份保留实际版本先后，不将改段读回冒充另一次全部旧历史审查。

## 已指出并实际读回的摘要修补

报告 §4 现在明确 TV 比较中的两个 exterior 都与右侧所用的同一个 \(D\) 在 \(H_R\setminus B\) 匹配；报告 §5 现在明确先让 \(R\) 包含外部 cylinder \(g\) 的全部支持，再用每个 \(L>R\) 的有限条件律。README 插入核行明确有限 \(B\subset H\)、\(A\subset B\)、\(\eta\subset H\setminus B\)。这些补齐 DS22/27 的作用域，没有修改数学正文或独审结论。

## 范围判断

总装准确区分：canonical free 核和规范在所有 exterior 上定义且相容；这不等于每个 hidden 图唯一。实际 \(\rho\) 的 DLR、典型唯一性与连续满概率集合均保留正确范围。整 cylinder 直径的可测和递减、先固定 \(R\) 后 \(L\) 再 \(R\) 的真实法识别，以及旧 FE/FSC 有限桥，均与已审 DS 一致。

有限 normalizer、\(2e^{24\beta_c|B|}\)、至多 \(12|B|\) 个实际邻根和原 plus 磁化成本没有丢失；没有把固定 lattice block 的 almost quasilocality 写成增长源统一局部化或正宏观四阶幅度。原目标 **OPEN**，019的物理重构和标记簇候选明确留在本批前件之外。

Root/scale 是 DS 贡献者，geometry 的完整新独审只有原 review 那一票；作者实际接受与审前 handoff 身份分开。CC/DR/FE/FSC、同行 independent-replica 成果及经典 transformed-Gibbs 方法按各自实际来源/读域署名。本记录不扩大任何人的旧原文阅读，也不作优先权认证。

本次没有重新执行远端 tree、发布回执或 Forum 原评论的核验，也没有审查 README 的017及更早完整历史；总装对此所引用的是 root 已有记录，发布字节门槛由其单独执行。只新增本记录，没有修改作者稿、独审、总装、旧文件或其他 unit；未运行数学程序。
