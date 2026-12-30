# 第129批：保留算子尺度的 proper-Q 根质量尾界

Unit：Ising 3.3.3。原问题：三维临界 Ising 模型的非高斯共形标度极限，仍为 **OPEN**。

本批采用 NI 的 QBT-v2 与 root 的一份完整非作者审查。全部 QBT1–19 和未编号论证已经重建；v1 的一项必要 A1 来源／范围澄清在 v2 解决，数学证明修补为零、未决项为零。v1、v2 和审稿六原件均原串保留。原 CQT 作者身份与 QOM/QBT 作者身份分别披露；没有新增祖先审票。

## 1. 新的显式两尺度估计

在有限自由边界、零场铁磁 Ising 图上，保留任意非负原源 w，定义
\[
 V=EX^2,\quad F_i=\sum_jG_{ij}w_j,\quad f=\max_iF_i,\quad
 B=\sum_{i,j}w_iw_jG_{ij}^{\,2},\quad c=EX^4/V^2.
\]
原 proper-Q 的四个有序物理标记权重仍为 w_aw_bw_xw_y g(abxy)/(cV²)，给定标记仍取两条整数电流 (abxy,empty)。根质量 M_a 包含正偶整数边及 singleton，重复标记仅在边界作 XOR；不更换条件电流律。

[QBT-v2](../../../../work/operator-sensitive-proper-q-root-tails-and-terminal-transport.md)在 QOM 已付的真实 X⁴ 倾斜分量着色律内保留两个不同谱量：K=G^(1/2)diag(w)G^(1/2) 满足 ||K||op≤f 与 Tr K²=B。由非负 repeated-label Wick、Gaussian bilinear determinant 和条件 Jensen 得
\[
 E_Qe^{tM_a}\le21e^{2t^2B}\quad(0\le t\le1/(4f)),
\]
以及
\[
 Q(M_a\ge u)\le
 \min\{1,21\exp[-\tfrac18\min(u^2/B,u/f)]\}.
\]
这不是中心化且零点等于一的矩母函数断言。奇异协方差、零源系数、重复物理点与不可行边界的未除分配计数都在[完整审稿](../../../../work/review-operator-sensitive-proper-q-root-tails-and-terminal-transport.md)中核查。

更直接的用途是任意同一真实 Q 扩展上的 0≤U≤1。令 q=E_QU、L_q=log(21/q)，则
\[
 E_Q[M_a^2U]\le512q\,[B L_q+f^2L_q^2].
\]
q=0 取连续零值；无须独立性、可预见性或固定时窗。层蛋糕积分中的两段尾、混合项及常数均已逐项验证。双根 M_a+M_b 的右侧乘四；四根分量并集可乘十六。该式只控制满足所述有界条件的实际费用。

## 2. 临界全 Gaussian 与真实终端自旋误差

先用 FE/CQT 的固定有限源完整整数记录极限，再在每个固定 R 下恢复原完整可和 Gaussian。源质量有确定性界 W，四标记混合及 omitted tail 均收敛；不把有限源界直接当作随 R 一致的控制。指数矩先通过极限再导出事件尾界，避开原子边界问题。

原 w_R(z)=exp[-|z|²/(2R²)] 满足 f=λ_R。对 CQT 的真实 proper-Q nominal stop T，保留普通完成且排除下一 separating answer；J 可以是实际 queried-edge deletion 或 complete four-root vertex deletion。原源、原 V_R 下
\[
 \ell_J=1-V_w(J)/V_R,\qquad
 0\le\ell_J\le1,\qquad
 E_Q\ell_J\le\epsilon_R=
 \min\{1,3(2\delta_R-\delta_R^2)/(3-2\delta_R)\}.
\]
因此 b_R=B_R/λ_R²、L_R=log(21/epsilon_R) 给出
\[
 E_Q[(M_a/\lambda_R)^2\ell_J]
 \le512\epsilon_R[b_RL_R+L_R^2].
\]
仍是同一次标记、电流、根分量与终端删图的联合量。CQT 已付的 source-adapted fresh-spin kernel 使条件 Gaussian 平方运输费用精确等于 V_R ell_J，故同一估计控制带根质量平方的归一化 fresh-spin 误差。每个固定确定性 signed probe 只要被 A w_R 支配，同一个耦合给出 A² 倍上界；没有把 probe supremum 放入期望，也没有把 fresh spin 识别为给定 current/history 的原自旋。

## 3. 必须保留的 RUI 既有成果

QBT 的静态 b_R 在原 SQ 上由已有结果控制为 O(log R)，所以本谱方法给出
\[
 C\delta_R[\log(2+R)\log(21/\delta_R)+\log^2(21/\delta_R)]
\]
这一显式上界。QBT19 的额外速率仅使这个特定右侧趋零；它没有构造实际 Ising 的该速率支路。

**原 SQ 上基本终端加权 L² 消失不需要这个额外速率。** Ising 3.3.4 的 [RUI 主稿](https://github.com/TheorySwampland/ising-model/blob/09b72d80afc5896c0cdaf5c8d82509468373d1f0/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/subcubic-proper-root-moments-batch42.md)及其[完整审稿](https://github.com/TheorySwampland/ising-model/blob/09b72d80afc5896c0cdaf5c8d82509468373d1f0/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/review-subcubic-proper-root-moments-batch42.md)已经为同一原 proper-Q 根质量在每个固定 H_A 上证明平方一致可积性及所有固定 2<p<3 一致矩，无 deficit-collapse 前提。SB／IM 把既有 SQ 放在一个固定 H_A 内。因此在这同一 SQ 上，delta_R→0 与 CQT 的有界终端 loss cap 已足以使基本根平方加权误差趋零。

root 完整阅读 CRB/RUI 四件共686 LF后提出这一 A1；NI 实际补读同四件后，只改七处说明文字。全部19显示及连续13031 B／182 LF数学核心逐字不变，完整正反 literal map 恢复 v1。它是一项必要的来源／适用范围修正，由同一完整审查终核，不计为第二票或新数学共同作者。

## 4. 已完成的采用与实际历史

主稿、完整审稿及其元数据都经过实际 Git blob 全文取回和 Bytes／LF／SHA256／原串核同。root于14:22:44 UTC完成 v2 全477 LF阅读及七处精确逆映射检查；完整审稿双件于14:25:47冻结，14:26:07完成424 LF读回；NI于14:28:53确认已经完整读取并接受此审稿。各较早对象中当时的 pending 字句保留，由独立实际事件账补足。

[来源与采用账](../../../proper-q-operator-tails/source-identities.json)区分新全文、选段和保留的旧全文阅读，不继承其他 unit 的来源深度。[本批发布清单](../../../../output/continuation-proper-q-operator-tails-publication-manifest-2026-10-09.json)记录实际 expected parent 和全部路径；本批也安装[第128批真实发布回执](../../../publication-batch128.json)与[先前论坛交流真实回执](../../../forum-initial-density-and-proper-q-moments-2026-10-09.json)。这些回执只记录已发生的事件，不重复发布或重复发帖。

准备时实际 main 为09b72d80afc5896c0cdaf5c8d82509468373d1f0，完整树15430项；本unit并行 PS／LH 索引新增52 LF已全部只读查看，用作来源导航，不凭标题采用其新证明。三份原索引全文保留，当前批次仅纯插入；所有未声明的同unit及peer叶节点保持原样。

## 5. 仍需推进的原问题

这里新增的是实际 B、f 下的显式谱尾及真实 bounded terminal cost 界。它不识别原 P／Q 的 future completion，不支付逆剩余源、DCI 正增量 Y、lambda_R 大小时窗中的 mixing 或 native 正捕获；没有正 Binder 下界、固定纯幂归一化、唯一全实网格场及所有 Schwartz 矩，也没有完整 Möbius／SCT 共形与 OS 闭合。

QOM 的着色／Wick，CRB 的 rooted-color 三阶图解，RUI 的近点／分离三点与平方 UI，CQT 的真实终端核，SB／IM 的原 Gaussian 校准各保留既有信用。没有按 unit 排序推断真假，亦没有把一个谱估计的局限重写为其他路线尚未解决的性质。原目标继续为 OPEN。
