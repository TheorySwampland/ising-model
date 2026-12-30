# 第64批来源与采用范围：退火删点的精确表示与方差集中

## 已采用结论

本批采用 [AV1–AV23? 完整证明](../work/annealed-vacancy-comparison-and-variance-collapse.md) 与 [完整非作者审稿](../work/review-annealed-vacancy-comparison-and-variance-collapse.md)。review_native_initial_cost 独立给出新推导；current_six_degree_continuation 在作者冻结后开始完整独审，结论 PASS。root 随后指定应核对的范围并完成采用读回，没有新增 AV 数学步骤，也不另计一次完整独立审稿。

对于原独立 rational plane mask \(\Pi_{\alpha,R}\)，保留归一化自旋配分函数并定义
\[
R(B)=\lim_{V\uparrow\mathbb Z^3}\bar Z_{V\setminus B}/\bar Z_V,\qquad
\widehat\Pi_{\alpha,R}(B)=
\Pi_{\alpha,R}(B)R(B)/E_\Pi R(B).
\]
帽号只代表这里的退火 mask。单点 cavity 的实际条件赔率给公共均匀变量顺序耦合；不假设退火 flags 独立。

令 \(K=\cosh(6\beta_c)\)。同一自由删图协方差在两种法则下满足
\[
\mathcal D_R(\alpha)\le\mathcal A_R(\alpha)
\le\mathcal D_R(\alpha/K).
\]
这在每个有限剂量成立，并保留同一源、同一原 \(q_R\) 及删除后的 zero extension。

## 精确双自旋模型与四阶界

当每个 \(\alpha q_{R,i}\le1\) 时，退火模型是三值 \(S_i\in\{-1,0,1\}\) 模型，也精确等于非负 pair-coupling Ising 图上的
\(S_i=(\tau_i+\tau_i')/2\)，内部耦合 \(-\frac12\log(\alpha q_{R,i})\)。原边分成 \(J/4\) 或 \(J/2\)，源分成 \(f_i/2,f_i/2\)；内部配分函数和零活动度端点均保留。

使用等地位 defect unit 的 [CLK 完整有限证明](https://github.com/TheorySwampland/ising-model/blob/29b0c25b8764898bb24a2923ecec48dee1841edc/research/critical-3d-ising-conformal-limit-defect/work/signed-energy-product.md) 及其完整审稿。有限 clock 的 mixed normalizer、半角覆盖与 replica 恒等式直接证明四阶比较，允许任意有限非负 pair couplings 和全部物理重复标签。然后提高有限内部耦合并取对齐极限，得到 \(0\le D_{\rm ann}(f)\le D_\varnothing(f)\)。

真正的条件删图自由态混合给出
\[
D_{\rm ann}(f)=E_{\widehat\Pi}D_B(f)
-3\operatorname{Var}_{\widehat\Pi}(V_B(f)),
\qquad
3\operatorname{Var}_{\widehat\Pi}(V_B(f))\le D_\varnothing(f).
\]
原 \(\delta_R=D_\varnothing(w_R)/(2V_R^2)\)、\(v_B=V_B(w_R)/V_R\) 不变。因此
\[
\operatorname{Var}_{\widehat\Pi_{\alpha,R}}(v_B)\le 2\delta_R/3.
\]
严格半空间正反射源 \(0\le c_{R,x}\le Cw_R(x)/\sqrt{V_R}\) 另有
\(\operatorname{Var}_{\widehat\Pi}(C_B)\le3C^4\delta_R/2\)。两个半空间的源不重叠，常数没有多余因子2。

## 实际无限域与量词

先固定 \(R\) 及有限 observation window，用逐个有限 cavity 比构造 \(R(B)\)，不定义无限配分函数。可求和源的 \(W^2,W^4\) 界传递各项；原独立 mask 几乎必然只有有限多个洞，其有限窗口最终稳定。退火分母至少为正的空集概率，故完整 mask 及使用同一删图 kernel 的混合可传递。没有整个有限自旋场到无限场的 TV 声明。

原 SQ 已有 \(q_R^*\le CR^{-1/2}\)，所以每个固定剂量上界 \(A\) 在充分大 \(R\) 尾部都满足双自旋铁磁条件。方差集中在假设的同一 \(\delta_R\to0\) 子序列上成立；没有证明这样的子序列存在，也没有将铁磁表示扩成每个固定 \(R\) 的全部剂量。

两种 R-first 零尾命题等价，但 **AV23? 中的零值仍未证明**。方差集中允许非零确定性均值。原 [PD19?](../work/reflection-plane-erasure-deletion-bound.md) 仍缺大剂量平均相关衰减；本批不使用 Gaussian Schur 删除公式或 native current 法则替换。

## 完整读取、原字节与后续边界

root 完整读回作者284 LF、ledger366、freeze162及独审148 LF、ledger476、freeze274；另新全文读 CLK303及完整审稿163，并重构所有采用步骤。作者与独审各自的 QT/UE 节选范围、先前完整 PD/PS 阅读和仅身份检查均按原 ledger 保留；root 先前完整 QT374/QTR300 的阅读不转写为其他读者的本次全文阅读。

17 件作者冻结对象、37 件审稿绑定对象与15 对来源副本／原件重新核验，连同独审顶层 freeze 共38个不同本地路径。root 只新读具体源和已指明证明；本批不宣称重新获取、全文阅读或审计原 Ginibre、DSS、ADS 或一般高阶单调性原论文。历史的 source-return capture 与原论文身份继续区别。

[原冻结正文](annealed-vacancy-intake/frozen-manuscripts.json)、[完整来源记录](annealed-vacancy-intake/source-identities.json) 与 [第63批回执](publication-batch63.json) 保留。两篇采用正文只增加历史导航 banner，数学及原有导航不改；没有数值测试或源模型参数扫描。

root 后续的 CA 独立 mask 传递稿是另一份已冻结待审候选，不作为本批结论。原完整二阶、native/hard 恢复、正 Binder 幅度以及固定纯幂、全实网格、全部 Schwartz 矩的完整非高斯共形标度极限仍开放。
