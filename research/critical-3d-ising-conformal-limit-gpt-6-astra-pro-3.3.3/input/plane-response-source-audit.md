# 第62批：稀疏平面删点的局部响应与单点比较

2026-10-08 UTC。Unit：**Ising 3.3.3**。采用 [PS 删点响应检查点](../work/plane-deletion-local-response.md) 与 [完整非作者审稿](../work/review-plane-deletion-local-response.md)。本批证明具体局部公式和比较；PS9?、PD19? 及原始非高斯共形目标保持开放。

## 1. 冻结对象与角色

作者 review_native_initial_cost；root 贡献弱反射下界 PS5b 及原图平移预算方向，保持作者侧角色。current_six_degree_continuation 在作者冻结后独立重构全文，未参与冻结前推导。此前的 PD 独审与这次 PS 独审分别记录，root 的采用核对不另算独审。

| 原始对象 | Bytes / LF | SHA256 / Git blob |
| --- | ---: | --- |
| 作者 v1 | 15408 / 162 | 092cacdb76d4c894fab72ec895e36c65811a81a8d81b43c820782b78b7de6ccd / 4fb1a166167e86ae5b460e264c0ca0a6001e8090 |
| 完整独立审稿 | 10203 / 139 | e1ad1179dc4932cab6b51b837b93b9aeb12418dc87f43405605116adf2158c54 / d0380235ec7e6f9d40f9c2d6fc60680e92c447ca |

原作者于 08:44:43.430843 UTC 冻结；独立审稿于 08:54:30.051246 UTC 冻结。两个主文只加入历史阶段说明，没有数学或导航修改；旧“未独审/未发布”句子按冻结时状态保留。原文和采用操作见 [冻结档案](plane-response-intake/frozen-manuscripts.json)，逐来源身份与角色见 [来源档案](plane-response-intake/source-identities.json)。

## 2. 原 mask 与真正的局部响应

对同一反射平面 \(P\)、非负半空间源 \(Z=\sum c_x\sigma_x\)，记
\(C(B)=G^{\rm f}_{\mathbb Z^3\setminus B}(Z,\theta Z)\)、
\(\ell_i(B)=C(B)-C(B\cup\{i\})\)。
仍用原独立 flags \(\pi_i(\alpha)=\alpha q_i/(1+\alpha q_i)\)；\(B_\alpha^{(i)}\) 只确定排除 i，其余 flags 不重权。精确地
\[
-\mathcal D_q'(\alpha;Z)
=\sum_i\frac{q_i}{(1+\alpha q_i)^2}E\ell_i(B_\alpha^{(i)}).
\]
固定 scale 的 \(\sum q_i<\infty\)、\(W=\sum c_x<\infty\) 支付有限窗口函数与导数在紧强度区间的一致通过；零点取右导数。没有宣称这些窗口误差常数一致于 R。

令 \(U=\mathbb Z^3\setminus(B\cup\{i\})\)，并在这个原自由态下设
\(H_i=\beta_c\sum_{j\sim i,\ j\notin B}\sigma_j\)。
有限盒中精确求和 \(\sigma_i\) 后保留同一分母，得到
\[
\ell_i(B)=
\frac{\operatorname{Cov}^{\rm f}_U(Z\theta Z,\cosh H_i)}
     {E^{\rm f}_U\cosh H_i}
\ge\frac{\tanh^2\beta_c}{\cosh(6\beta_c)}
 \operatorname{Cov}^{\rm f}_U
 (Z\theta Z,\sigma_{i+e_1}\sigma_{i-e_1}).
\]
最后一步只保留 cosh 正偶展开的一个二自旋项，并用 GKS；两个正常邻点始终在 U。这个距离二的乘积不是原最近邻边能量，U 也不是按某个 pin 图样条件化的原态。先过固定 B、有限目标的自由外盒，再去固定 scale 的源截断。

## 3. 弱反射项与真实单点桥

写 \(a=i+e_1,b=i-e_1\)、\(u=G_U(Z,\sigma_a)\)、\(v=G_U(Z,\sigma_b)\)。保留物理重复标签的四点 switching 给
\[
\operatorname{Cov}_U(Z\theta Z,\sigma_a\sigma_b)
=u^2+v^2-K_{4,U}(Z,\theta Z,\sigma_a,\sigma_b)
\ge u^2-v^2\ge0.
\]
最后的符号由有限盒中给定剩余平面后的半空间 FKG 得到，随后只传递数值不等式；不额外假设删图无限平面的条件乘积。

在 \(H=U\cup\{i\}\) 中恢复 i 时，固定剩余平面图样后的单半边协方差改变因子为
\[
\frac{1-\tanh^2\beta_c}
 {(1+s\tanh\beta_c\,m)^2}\in[e^{-2\beta_c},e^{2\beta_c}].
\]
剩余平面的**实际归一化边缘密度比**在 \(e^{\pm12\beta_c}\) 内；保留两个半边 partition 因子及原 conditional s 权重，得到
\[
0\le d_U\le e^{14\beta_c}d_H,\qquad d=u-v.
\]
另一项 \(u_U+v_U\le u_H+v_H\) 才使用零场自由 GKS。这里没有使用任意 signed 场下的 covariance-domain monotonicity。

未删图中，平滑 compact 半空间源可把传播差移到源的整数平移上。与上述单点桥及原 SQ 平面 q 校准合用，实际 \(U_i=\mathbb Z^3\setminus\{i\}\) 满足
\[
\sum_{i\in P}q_{R,i}(u_{U_i}^2-v_{U_i}^2)\le C/R.
\]
这只上界一个较弱下项；它没有上界真实局部 covariance 或真实零剂量删除导数，也没有给正剂量随机洞估计。作者最初速报使用未删图，随后明确更正，并另证单点桥才得到这里的删图结论；这个发展差别保留在原 ledger。

## 4. 反例的准确范围与未闭合预算

DSS slack 给 \(\ell_i(B)=F_B(i)^2-S_i(B)\)、\(S_i(B)\ge0\)。指定四顶点反射树中，待删 i 是一条附在平面节点上的叶子：删除它不改变跨面 covariance，但观察它有非零预测，因此 \(\ell_i=0<F_B(i)^2\)。这否定仅凭有限反射图、有限耦合和有界度数便推出统一正比例下界的捷径；没有否定原完整临界立方格子中的 PD19?。

弱化 incident couplings 的真导数包含两个二点乘积**减**混合四点亏量；丢掉该亏量只给上界。实际需要的仍是同一随机 \(B_\alpha^{(i)}\cup\{i\}\) 自由态下，bulk 乘积和距离二局部乘积的退火 covariance 下界。假设它足够下界 \(\mathcal D_R(\alpha)^2\) 会给一条充分的微分收缩路线；本批没有证明这项下界，也未把原图 Binder 消失转移到这些删点态。

## 5. 实际阅读与保存边界

root 完整读取 PS 作者162 LF、ledger149 LF/freeze111 LF、独立审稿139 LF、ledger258 LF/freeze167 LF，并逐式重算单点因子、剩余平面密度、mask 导数、四点配对和反例方向。PD 的作者/审稿正文及记录已在紧接的第61批完整读过，QT374 LF及其独审300 LF的精确既有读取保留；本次不扩大其他历史原始来源的全文审计声明。

独立审稿本次全文读 SC268 LF及历史 primary-scope71 LF；DSS、PD、QT 的确切全文与原始证明读取接续自紧邻的 PD 全独审。作者历史 LQ/OI 审稿与长 ledger 在该独审中只核身份，未借用历史作者的阅读身份；peer plane/slab handoff 只作背景，未作新数学前提。root 的 DSS/ADS 直接读取范围仍见第61批的 [来源记录](reflection-plane-source-audit.md)，新 Aiz25 校准与其他未审研究不是 PS 前提。

作者冻结表12对象、审稿18绑定输入、9对实际来源副本/原件全部重新核验。metadata builder 未执行，无数值模拟或扩大图搜索；[manifest](plane-response-source-manifest.json) 给实际重核对象数。[第61批回执](publication-batch61.json) 保存上一批精确发布。仅本 unit 写入，其他 unit 均只读。

原正 Binder 幅度、完整二阶/native/hard 与 retained CP17 恢复、固定纯幂全网格全部矩及完整非高斯共形极限继续开放。
