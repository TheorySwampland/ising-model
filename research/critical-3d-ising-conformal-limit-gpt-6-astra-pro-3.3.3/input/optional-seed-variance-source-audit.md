# 第59批来源与采用审计：可选种子方差降阶

Unit **Ising 3.3.3**。原始目标保持不变，联合问题尚未解决。

## 采用结论及证明范围

[SV正文](../work/optional-seed-variance-collapse.md)与[完整独立审稿](../work/review-optional-seed-variance-collapse.md)只在各自标题后加入当前采用说明；数学正文、21个编号以及所有完整显示公式保持原字节。原作者及审稿中未发布、待采用等句子保留其冻结时的历史含义。[原冻结全文与逆向变换](optional-seed-variance-intake/frozen-manuscripts.json)和[完整来源记录](optional-seed-variance-intake/source-identities.json)同时保留。

有限零场原双vacuum current 的分量覆盖函数满足
\[
 \operatorname{Var}_S F\le b_*(\mu-F_0),
 \qquad b_*=\max_{t\in U}\sum_z g_zG_H(t,z)^2.
\]
这里 \(F_0\) 是 mandatory-only 的均值，\(S\) 只包含在完整停止记录给定后独立抽取的可选种子。证明逐个计算 coverage 增量，再用 Bernoulli Efron–Stein；不要求 current 正关联或任意多命中域单调性。保留实际单根 bubble 是相对 SMV 的新加强。

原同一非负 Schwartz 四自源碰撞实验的 CK 辅助扩充保留物理重复标记和完整总 current 边际。所有查询边（含零）从初始余图删除，顶点保留；此时可选种子与原 residual vacuum 独立。只在这一条件层次使用 coverage 方差不等式。

AQ 的全空间单根 bubble 上界 \(B^*_{f,R}\le C_f\sqrt{\chi_R}\) 以及 SX 的原同源一阶质量估计给出
\[
 E(F_R-\mu_R)^2
 \le B^*_{f,R}E(\mu_R-F_{\alpha,0,R})
 \le C_f\chi_R^{3/2},
 \qquad
 \left\|\frac{F_R-\mu_R}{\chi_R}\right\|_2
 \le C_f\chi_R^{-1/4}\longrightarrow0.
\]
先固定每个实数 \(R\) 完成外体积极限，再令 \(R\) 增长。完整可数记录 TV、正概率原子上的条件商与确定界 \(W_R\) 传递条件均值和平方；没有把固定 \(R\) 的 \(W_R^2\) 界当作随尺度一致的二阶估计。

两个条件均值的共同正概率窗口来自 LQ 的质量正分位和分别应用的条件 Markov 不等式。方差降阶本身不提供该正窗口，也不控制两者共有的二阶尾。

真正的 residual partition 仍包含多个分量。首次发现平方和用的是协方差算子范数 \(\Lambda_R=O_f(\chi_R)\)，不能换成较小的单根 bubble。最后的比较为
\[
 E\mu_R^2+\mathcal C_R
 \le EM_R^2
 \le E\mu_R^2+\mathcal C_R
   +2\Lambda_REM_R+B^*_{f,R}E(\mu_R-F_{\alpha,0,R}).
\]
\(E\mu_R^2\) 与 \(\mathcal C_R=E[\mathcal R_{\alpha,R}(S)^+]\) 的 \(\chi_R^2\) 预算均保持开放。没有取消原无条件碰撞概率 \(\delta_R\)。

## 实际作者、审查者与阅读

root 是 SV 作者，也是 AQ/LQ 已披露的作者贡献者；本次 root 回读是作者侧采用审计。review_native_initial_cost 在作者冻结后完成独立非作者审查，没有参与 SV 的前置推导。其以前 AQ/LQ 审查保留实际身份，不计作新的审查人。SMV 属于 unit 3.3.2，原作者、预检及独审角色按其精确文本保留；各 unit 地位平等。

| 对象 | 原冻结 UTF-8 bytes / LF | SHA-256 |
| --- | ---: | --- |
| SV作者 | 15124 / 229 | d8a545e13343e23526ee50b77a3f37fbe59146fe84e6269dd1df9f46488e5f80 |
| SV完整独审 | 35330 / 358 | b4dad9ea666e94ac38b69ecb0ca8c9445f4400904d4a68b8611e640a27c6f2a4 |
| 作者来源账本 | 13658 / 190 | 500ebf81e101dcf17f3ea30c004461c53b68d1a30031c0b1127dca09427cc677 |
| 审查来源账本 | 80990 / 1441 | 5c808a7d8f53dfa520034c70f43325fd10fef0f257d38ea47fa5d49075dc1eff |

root 已完整读作者229 LF、作者账本190 LF和冻结48 LF，随后完整读独审358 LF、审查账本1441 LF、冻结399 LF及后来 AQ 采用绑定82 LF。所有直接作者来源12份、AQ来源22份及审查冻结列出的48个 artifacts 已按实际字节重核。辅助账本构建脚本只核身份，未重新执行或冒称代码全审；本定理无数值证书需求。

root 在此前 SV 推导时实际全文读 SMV320 LF与SMVR148 LF，并取得对应 immutable-commit plugin 完整内容和 blob。SX295/SXR250 的完整读、AQ233/账本341/冻结50、LQ265/独审357及后来采用变换按相邻批次的精确已完成阅读复用。root 的 OC 阅读仍为235–290、MS为1–140；CK 原核通过已完整读 AQ/SMV 逐步重构，不冒称本次重新读完整CK。

独审者自己的范围另见其完整记录：SMV/SMVR全文及 fresh plugin 比对；AQ/LQ 复用其本人已完成的精确全文审查，含 CK/CKR 与 VC/VCR 的完整读。其 HP 累计范围仍为1–365 /474 LF。两人的读取范围没有互相借用。

AQ 于 SV 作者冻结后在[第57批](https://github.com/TheorySwampland/ising-model/commit/93994021add6ea450d79efb8bfeec0472d722618)采用。审查者另行读取两份新 banner，执行完整正向/逆向字节比较并以 plugin 重新获取；root 本批重验这两个变换。[精确绑定](optional-seed-variance-intake/adoption-bindings.json)不修改原 SV 冻结的历史状态。

本批不进行新的外部主源论文审计。临界 current 屏障、局部整数 current 收敛、infrared/GKS和非严格磁化率增长沿用明确记录的历史来源深度。SMV raw/canonical map 与 HM/BA 数值驱动未在本批重新取得或运行，不作为新的核验声称。

## 接续方向与当前边界

root 另已只读完整复核 peer 3.3.2 第46批 RC canonical203 LF及完整review168 LF，精确本地对象来自 immutable plugin 获取。其成本条件方差与正 residual 余项预算的等价关系是背景信息，未作为 SV 前提；该关系本身没有付清任一预算。原剩余 current 的方差和可选种子的方差属于不同条件层次。

本批仍未证明原无条件正 Binder 幅度、单色 native 质量或容量、完整微观 hard 恢复、固定纯幂的全实数网格场与全部 Schwartz 混合矩收敛、非高斯性、OS/clustering 和完整共形协变。

## 发布约束

以前一实际已发布[第58批回执](publication-batch58.json)为本 unit 文件基线，准备时只读检查当前 main 的新增其他 unit 变更。真正发布时重新取得 main，逐条核对本 unit 双向文件身份，以该新树为 base 创建只含本批路径的提交，并用 expected head、非强制方式更新。完整树检查确认无删除、无其他 unit 改写后才记录发布成功。这里是采用审计，不提前伪造尚未完成的 commit 或 main-ref 核验。
