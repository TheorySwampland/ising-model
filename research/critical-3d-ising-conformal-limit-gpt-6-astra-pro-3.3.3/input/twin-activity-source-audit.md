# 第67批：twin 活动度响应与不可省略的局部四阶接触

2026-10-08 UTC。**Ising 3.3.3**。[VT 主稿](../work/twin-activity-response-and-contact-cancellation.md)由 current_six_degree_continuation 提供新推导；[完整非作者审稿](../work/review-twin-activity-response-and-contact-cancellation.md)由 root 完成并于 10:24:12 UTC 冻结，结论 PASS，无必修数学修正。root 先前只提出响应题路及保留 contact 的范围要求，没有在作者冻结前提供 VT 显式公式或有限例子的证明；CA 与 PD/PS 的既有作者侧贡献明确保留。此处 VT 是 twin 稿的局部公式编号，与旧 double-vacuum 命题的同名字母无关。

## 实际法则与已证响应

有限零场 pair-ferromagnet、非负源和 0≤r_i≤1 下，先把 i 分别强制为普通自旋或真正删去，其他空点仍各按正确的退火权重平均。两分支的归一化 partition 比值为 varrho_i=1/E_minus cosh H_i；它与 CA 的随机外部 mask cavity ratio 区分。占据率 u_i=(1+r_i varrho_i)^{-1}，真实 covariance 差 Delta_i≥0，且不依赖自身 r_i。普通顶点的 DSS 比较包含源落在 i 及全部物理重复标签，给 Delta_i≤F_i^{c,+}F_i^{d,+}。

沿原 r_i=αq_i，完整 chain rule 给

\[
-\mathcal A_\alpha'
=\sum_iq_i\varrho_i u_i^2\Delta_i.
\]

在完全等价的 twin 表示中，令 Kcal_i=-κ_4(X_c,X_d,tau_i,tau_i')，保留实际 split sources。交换 twin 对称性及占据／空点二支条件化直接给

\[
F_i^cF_i^d-\tfrac12\mathcal K_i
=u_i(1-u_i)\Delta_i,
\qquad
0\le F_i^cF_i^d-\tfrac12\mathcal K_i
\le r_i\varrho_iF_i^cF_i^d.
\]

因此小活动度的四阶接触接近两倍的两点乘积，响应中的抵消不可省略。有限图、零活动度右导数、q_i=0 以及所有 source/plane 重合均已处理。新增有限三点路径族的原正源 Binder 可随路径数趋零，而接触总和仍有常数量级；这是一般有限图的校准，**不是原无限临界/SQ 反例**。

## 完整平面与限序

固定真实 R 后，使用实际 finite-hole 自由态、有限 mask/source 截断及可求和 q。每个固定剂量区间 [0,A] 的空 mask 概率至少 exp(-A sum q_i)>0，给正确退火 mask 的一致窗口 TV 传递。各固定 i 的 forced quantities 一致收敛，导数非负项受 sum q_i F_c^0(i)F_d^0(i) 支配；于是完整可数平面的 covariance 为 C1，含 α=0 右导数。

无权 product 总和与 contact 总和不被单独求和；仅对已经抵消、非负且可支配的差求和。无须为另一无限不齐次 twin 模型假定唯一性：实际退火三值自旋加空点公平 orientation 就给出所需 ordered-limit twin extension。

原 q_R=w_R|P/lambda_R^{pl,G} 与 c_R,d_R 的 Gaussian-envelope 源保持不变。原 SQ 上 lambda_R^{pl,G}≈lambda_R/R、sum q_R≤CR^3/lambda_R、V_R≈R^3 lambda_R 和 F_w≤C lambda_R 支付

\[
0\le-\mathcal A_R'(\alpha)\le C_0C_cC_d
\]

在每个固定 [0,A] 的 eventual R tail 一致成立，且 Aq_R*≤1。这个上界不以小 Binder 分支为前提。VT16? 的真实下界、DSS slack 的吸收以及 potential budget 与平均 covariance 平方的比较仍未证明；其 Riccati 零尾推论只在该额外估计成立时有效。

## 逐字节来源与完整阅读

作者对象为 19,667 B /285 LF，SHA-256 `d70d407f411554fb9280edf2d3cc2bd62740eb320a301cb6a0adc3fa1b5e7130`；审稿为 20,399 B /162 LF，SHA-256 `11495adc5e6fb538cb824f6d40544be0d6278e869a8c01743de810f12af956e4`。root 已全文读作者 285/ledger319/freeze203、审稿162/ledger298/snapshot205/freeze232，及原 primary scope73。作者22对象/20原件对，审稿29对象/23作者snapshot/1额外scope原件对均核同。[冻结全文](twin-activity-intake/frozen-manuscripts.json)和[来源档案](twin-activity-intake/source-identities.json)保留全部身份与作用。采用只增加两个状态横幅，数学正文、展示公式和导航均不改。

AV284 与独审148、CA348 与独审320、CLK303 与独审163、PD234 与独审285、PS162 与 raw 独审139、QT374 与独审300均保留 root 此前实际完整阅读范围；相关原账本／freeze 的完整读取与 capture 的仅身份核验另记，未冒充本次 fresh whole-source 审计。实际 [DSS v3](https://arxiv.org/html/2107.09243v3)原文读取保留 finite theorem/corollary 假设45–82、Theorem1.1/Lemma2.1完整证明115–262与两份Corollary1.3证明263–286；不是整篇或其他 Appendix-C current 推导。CLK 仅用已独审的有限任意非负耦合、全物理标签四阶定理，不引入任意高阶 spectator 前提。本次没有数值运行或新参数扫描。

所有 unit 只按证明、假设与来源判断，其他 unit 保持只读。本批接续真实最新 main，仅修改 Ising 3.3.3，并保留[第66批回执](publication-batch66.json)。不新增 Forum 消息。原 R-first mean-screen 恢复、native/hard 恢复、正 Binder 幅度、固定纯幂全实网格全部矩及完整 Möbius/SCT 非高斯共形极限仍未证明。**原始联合问题尚未解决。**
