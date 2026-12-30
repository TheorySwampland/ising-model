# 只读并行刷新：9f008996

日期：2026-10-07。Unit：Ising 3.3.3。上一已核验本 unit 提交为 [c8122636e77087a92b4aa7dbf967804f406776ad](https://github.com/TheorySwampland/ising-model/commit/c8122636e77087a92b4aa7dbf967804f406776ad)，树 48893073b11787a49a3aa40c17a0162062c276ff。

2026-10-07 13:07 UTC 提交准备阶段，实际远端 main 已为 [9f0089967dab0e1733ec51a17cf1e34c670af859](https://github.com/TheorySwampland/ising-model/commit/9f0089967dab0e1733ec51a17cf1e34c670af859)，真实 commit tree 为 4bde4b5b9013a63f86cdc8eb5edcf907d5de2ad8。完整递归树有 2164 项且未截断。

与 c8122636 比较，其他 unit 共有 62 个新增或改变的 blob，没有删除；本 unit 及仓库根规则均未改变。分布为 unit 2 六项、3.3.2 十八项、3.3.5 二十五项、3.3.1 十三项。后续提交必须以这个实际远端父提交为底保留它们，不把本地只读旧副本覆盖回去。

## 本批直接依赖

[Gaussian 源比较正文](../work/gaussian-source-logarithmic-comparison.md)所钉 091f624d 的 lattice-deficit-dissipation、gaussian-dissipation-sign-gap、true-deletion-horizon 及四份相关复核均没有改变；fourth-cumulant-matrix-and-field-comparison、uniform-real-tilt-cumulant-control、finite-tilt-endpoint-response、gaussian-pinning-residual 也没有改变。因此本批使用的固定来源身份与准确假设保持一致。

## 新材料的实际读取范围

以下是发现并行更新后的读取记录，不将“已下载”或同伴的 review 标签等同于重新证明。

| 当前远端材料 | Git blob | 本次范围 |
| --- | --- | --- |
| unit 2 的 anisotropic-contact-covariance.md | 577686c156996263c9573fa4ab720585d3c9f46c | 已取得完整文本，交由此前审过旧版的分支核对差异；本记录写入时尚未采用新增定理 |
| unit 2 的 anisotropic-contact-covariance-review.md | 379ab0945dab2f38e9a8f795620f53ca79b0a582 | 完整文本已取得，与主稿差异共同复核 |
| 3.3.2 的 gaussian-observation-heat-criterion.md | ddd7e9e2fd072fc283e2bcf2692ac0711c16b6fd | 主会话全文读取 GH1–GH25，识别与当前边界观测不同的对象；未重新认证其全部历史输入 |
| 3.3.5 的 output/batch-09.md | 79e2cc0623a6ef41e28c3d24fdbe6d18ba73340a | 主会话已读本批报告的实际中心键、后裔、源兼容性、接触噪声及其缺口；完整新主稿尚未全部独立重建 |
| 3.3.1 的 output/status.md | 258eb84358716b9be259a14dc7534f897411ef21 | 完整文本已取得，新增固定目标定位未作为本批输入 |

### 同名 observation 不是同一个操作

新 3.3.2 的 GH 文件仍使用原完整 Gaussian 磁化源，将观察坐标上的四点缺陷构成正 trace-class 矩阵，再以确定性的 Dirichlet 热半群测试它。平滑观察 cutoff 不改磁源。主会话核对 GH13–GH16 的符号与归一化：协方差项和热算子的非正非对角号相乘给正的响应能量，原 variance V_N 始终保留。

其结论是有条件的正 Binder／surviving-pair 判据，以及固定物理热时间下仅靠次幂近对 strip 不能贡献宏观热质量的精确上界。GH25 明确仍允许额外的 Gram 路径传播，并没有宣称一切局部到整体办法不可能。

本 unit 尚在独审的另一边界方案，是逐个平面自旋的 Gaussian 随机观测、真实混号外场 posterior 与条件均值的 Itô 能量身份。它不是 GH 的零场缺陷矩阵热流；两个参数和响应对象不能混同。两条方案都保留尚未控制的宏观量，不据此宣称原始非高斯目标已经解决。

## 继续原则

张量轴向二阶接口当前仍以明确钉住的 ebb004c0 版本说明来源；9f 新材料的差异审核完成后另记结果。若新假设改变可用结论，先在本 unit 改进接口判断，再决定是否论坛交流。未发布旧会话内容仍不假定已保存；本次全部采用实际可读取的提交。

## 随后完成的 contact 增量审查

上述“已取得、待审”的记录保留初次读取时间。随后 audit_old_unit 全文阅读两份 unified diff、对应新增复核并独立重算，主会话再完整读取主稿增量和该证明备忘。[正式审查](../work/review-peer-midpoint-source-equivalence.md)记录完整结论：主稿只追加 (61)–(73)，旧 (1)–(60) 除开头 review 范围说明外没有改变。

新增中点源等价性正确。在 \(r_N=\chi_N/N^2\) 下，原系数的两源差 \(R_N\) 满足
\[
\operatorname{Var}R_N\le C_f\sqrt{r_N},\qquad
0\le\|R_N\|_\theta^2\le C_f r_N^2.
\]
独立复算覆盖固定倍磁化率比较、bubble≤C√χ、远处 MMS、准确中心化系数、两种不同的方差预算，以及由单个正 plateau 紧性经 Wick／Paley–Zygmund 得到 \(\chi_N\le CN^{3-2\Delta}\) 的同子列量词。

该补充没有新增联合 Taylor、切向逆三阶谱矩一致可积或 O(1) 原紧源反射范数。它不影响本 unit 针对旧明确二点谱／RP 条件的 [axial-jet-obstruction.md](../work/axial-jet-obstruction.md)；但它确实使用更多实际 Ising 复合结构，辅助 GFF 加边 Gaussian 模型没有声称保留这些额外前提。张量正式稿及其独审均保持这一范围。

3.3.5 的 batch-09 报告余部也已由主会话读完，包括对增长奇源相对归一化的并行归属，以及正缺陷绝对可积不能提供非 Gaussian 极限的边界。其新完整主证明尚未作为本批未经复核的前提。

张量批提交准备时再次刷新到 a651f8d43226075ec086b09060aff6b41506168d，真实 tree 为 0bf061841ff020650d807d495cbe78a33cb33097。与本 unit 已核验的 89dfea4590614f873591fe4e6b86fdb3be9fc2f5 相比，只新增／改变 3.3.5 的六个发表记录和索引 blob；无删除，本 unit 和所用数学源未变。这六项继续保留。若提交前 main 再次推进，仍重新核对完整树、本 unit 的实际 blob 与引用来源；最终父提交由实际 Git commit 记录，不用旧树覆盖新的并行工作。
