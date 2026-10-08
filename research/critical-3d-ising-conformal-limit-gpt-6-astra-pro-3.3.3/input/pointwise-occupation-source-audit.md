# 第60批来源与采用审计：原四源逐点占据

Unit **Ising 3.3.3**。本批的空间估计沿用原始临界模型、源与物理标记，完整非高斯共形联合问题仍开放。

## 精确采用与实际结果

[OI正文](../work/pointwise-fourth-deficit-and-collision-occupation.md)及[完整独立审稿](../work/review-pointwise-fourth-deficit-and-collision-occupation.md)只加标题后的当前采用 banner；所有数学文字、20个编号、显示公式和源链接保持原字节。[完整冻结全文](pointwise-occupation-intake/frozen-manuscripts.json)保存原阶段待审措辞及精确逆向变换。

先固定实数 \(R\) 完成原无限 critical free state 的外体积 passage。对同一固定非负非零 Schwartz 源 \(f\)，令 \(D_R=-\kappa_4(X_R,X_R,X_R,X_R)>0\)，\(q_R(z)=-\kappa_4(X_R,X_R,X_R,\sigma_z)\)，\(F_R(z)=E[X_R\sigma_z]\)。非负四核、正锥第四根 Minkowski 与整数平移给全空间上界及有缓冲正 core 内的下界
\[
 \frac{q_R(z)}{D_R}\le\frac{C_f}{R^3}\quad(z\in\mathbb Z^3),
 \qquad
 \frac{q_R(z)}{D_R}\ge\frac{c_f}{R^3}\quad(z\in\Omega_R).
\]
辅助多项式包络和 cube 只用于同一自旋态的确定源比较；原 current 实验始终使用 \(f_R\)。每一步位移都为整数，\(R\) 与 core 中心无需取整数值。

原占据恒等式的两侧常数保持1和4：
\[
 \frac{F_R(z)q_R(z)}{D_R}
 \le\widehat Q_R(z\in K)
 \le\frac{4F_R(z)q_R(z)}{D_R}.
\]
所以占据概率全空间至多 \(C_f\chi_R/R^3\)，在 \(\Omega_R\) 至少 \(c_f\chi_R/R^3\)。\(K\) 是原两色总正支撑的完整共同分量。

每个固定物理 occurrence 的边缘却是另一个精确式：
\[
 \widehat Q_R(x_j=z)=\frac{f_R(z)q_R(z)}{D_R}.
\]
原 ordered tuple 的 joining 权重及其总权重各含一个 \(1/2\)，在这里相消。没有额外的2或4；重复标签全保留。条件 tuple 边缘的对称性不意味着任意重排后原有颜色和配对边界的 law 不变。

对确定有限 \(S_R\)，
\[
 E_{\widehat Q_R}|K\cap S_R|
 \le C_f\chi_R|S_R|/R^3.
\]
从 current 或随机物理标记选取的集合不能直接代入。固定面积 \(R^2\) 的内 core 平面片期望占据为 \(\asymp\chi_R/R\)，固定物理标记命中该片概率为 \(\asymp R^{-1}\)；它们不是整张无界平面的 trace 定理。

每个已有单标记位置概率测度在宏观空间紧。沿任意 \(R\to\infty\) 弱收敛子列，极限对 Lebesgue 绝对连续，密度至多 \(C_ff\)、在开内 core 至少 \(c_f\)。上下界通过非负 \(C_c\) 测试函数和 Riemann sums 传递，只在几乎处处意义成立。不声明 joint 四标记密度、随机标记间距、随机占据测度或自旋场的标度极限。

## 角色与实际读取范围

current_six_degree_continuation 推导逐点平移比较并撰写主稿；root 前置复核两个平移论证并补充单边缘弱极限与 core 测试函数范围。二者都是作者。review_native_initial_cost 在作者冻结后独立完整重构 OI1–20，没有参与冻结前推导；其早先独立审稿按真实身份复用，不扩增审查人数。

| 对象 | 原冻结 UTF-8 bytes / LF | SHA-256 |
| --- | ---: | --- |
| OI作者 | 12576 /218 | 5e3b130fd79f186063faadb635170086d9d7d4bf9bb6c8e3aecbbf8ee45fffca |
| OI完整独审 | 26891 /308 | b357a975b38126c891f88b1d900811ab3157a0c84a19171e3ff66178b0940f1e |
| 作者账本 | 12810 /144 | e6344ee47fb45ae43b0ba08162d10c8af73ad31881a73c53b86031e68077434f |
| 独审账本 | 45666 /743 | 8f7480d07ef25ea3c074b4ad69c2de95d5ac494fa4f940606a61b35ae0f9f2f8 |

root 现已完整读作者218 LF、作者账本144 LF、冻结82 LF，独审308 LF、独审账本743 LF、冻结266 LF，以及此前 checkpoint75 LF。一次聚合输出中被截去的完整独审冻结与 checkpoint 已另行重新打开全文。七项作者输入（五份数学/审查来源、两份历史记录）及独审冻结29个 artifacts 已全部重核身份；不把两个历史记录计为新的数学前提。账本构建脚本只核字节，未重跑或冒称代码全审。

[原 pre-freeze checkpoint](pointwise-occupation-intake/pre-freeze-checkpoint.md)以其7626 B /75 LF 原字节保存，只是工作历史，未另行采用为定理。其仍称下一任务是旧 CL 独审的句子属于原阶段，当前工作以本批主稿为准。旧 LQ 来源账本沿用已冻结身份，不伪造另一次完整读取。

root 对 SX295/SXR250 的完整读取沿用相邻 LQ/SV 的精确已完成记录；OI 所需正锥、实际源律与单点 localization 的接口通过已读原证明及本完整独审逐式重构。root 的 OC、MS 目前实际新读段仍为235–290、1–140；不把作者或独审者的 OC/MS/PC 全文摄取算作 root 自己的完整读。

作者完整读 SX295/SXR250、OC382/MS314/PC293。独审者本次完整读 SX295、OC382/MS314/PC293，SXR250及旧LQ作者账本350复用其本人已完成的精确全文阅读；FM 新读1–184和236–307，保留其旧307 LF全文读。双方实际来源与祖先范围分别存在[来源档案](pointwise-occupation-intake/source-identities.json)，不依赖 unit 名称排序。对 OC/MS/PC/SX 的交集比较只覆盖这些具体对象，不声称外部或跨所有 unit 的历史首创。

本次 OI 采用没有新增网络获取主源论文或数值实验。此前精确来源的完整本地字节与 plugin 绑定重核；DSS、DLQ、critical component screen 等沿用明确记录的实际 theorem/证明深度，不把已有范围记录的 hash 冒作原始完整 HTML/PDF hash。

## 未证部分与发布

原未条件法则仍需乘 \(\delta_R=D_R/(2V_R^2)\)。OI 未证明正 Binder 幅度、真正 current 或探索成本的二阶预算、单色 native 质量/容量、宏观跨度、完整 hard 恢复或固定纯幂全网格场/全部混合矩/完整共形联合目标。

本批基于[第59批实际发布](publication-batch59.json)的本 unit 状态，只写所声明的本 unit 路径。发布动作另从 fresh main 的完整树接续，保留并发其他 unit 变更，核对全部叶子和目录对象，并使用 expected head 的非强制 ref 更新。尚未发生的发布不计作本源审计的既成事实。
