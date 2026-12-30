# PE 与 SHF：冻结后的完整后验成果比较

2026-10-08 UTC。Ising 3.3.3，第75批的只读来源补充。固定 peer pin 为 8c2713bb523b5d18a5b5e1ea25cf0f365d6270d6。此记录在 SHF 作者与独立审稿冻结以后形成，不修改它们的历史状态，也不增加一份独立审稿。

## 1. 实际读取与身份

root 完整读 [3.3.5 PE 正文](https://github.com/TheorySwampland/ising-model/blob/8c2713bb523b5d18a5b5e1ea25cf0f365d6270d6/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/posterior-cubic-energy.md)的283 LF，以及[完整审稿](https://github.com/TheorySwampland/ising-model/blob/8c2713bb523b5d18a5b5e1ea25cf0f365d6270d6/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/posterior-cubic-energy-review.md)的264 LF。正文于13:38:38 UTC读完，审稿于13:44 UTC前后读完；两件已在原 path/ref 取得精确 UTF-8 并核同。

| 对象 | bytes / LF | Git blob | SHA-256 |
|---|---:|---|---|
| PE 正文 | 18837 / 283 | 1839577089baefe3086f2005038ed7e530201b0d | 327ba2be1cfd1c3f543f8d360ac82964cd24a9373e518a310b428f5df8c2bd55 |
| PE 完整审稿 | 21604 / 264 | 5e69029cbc45b7341a44db0c937aa895d6038957 | db9ac30265cdb98d4da70223878d58715f5d3df80b5e1290463350226744ec6d |

current_six_degree_continuation 也独立作了冻结后的全文来源比较，完整读上述两件及作者 source record，并定向重读 GLM、PC、PT、完整 SW 和 TE 指定部分。其精确回执与范围另存本目录来源归档。此来源比较没有预先参与 SHF 推导，也不重计已冻结的 SHF 审稿票。

root 本次没有读或运行 PE checker、没有独立重现它的数值报告，也没有把 peer 审稿中的全部祖先读取范围归为自己的读取。PE 审稿披露一份作者执行、审稿零次执行；其手工单自旋检查和解析证明与执行次数分开。该审稿确认当前183957正文；旧候选稿不据此宣称已恢复。

## 2. 同一实验上的交集

PE 固定原完整正 Gaussian 磁源 \(X=\sum_iw_i\sigma_i\)，原 bulk \(q_i=w_i/\lambda_R\)，原 \(V_R\)，并使用实际完整记录 \(Y_i=\sqrt{\alpha q_i}\sigma_i+N_i\)。记其相对完整确定线性 span 的非线性优势为 \(\mathcal A_G(R,\alpha)\)。保留所有重复标签的原能量是
\[
J_3(R)=\frac1{6V_R}\sum_{i,j,k}q_iq_jq_k
 \big[-\kappa_4(X,\sigma_i,\sigma_j,\sigma_k)\big]^2 .
\]

在 [SHF](../../work/strength-homogeneous-fisher-and-subset-prediction.md)中取 \(H=I=\mathbb Z^3\)、\(d_i=\alpha\)、\(b_i=w_i/\sqrt{V_R}\)，就是同一个实验和同一个线性 optimizer，只把目标归一化。因为
\[
 \sum_i b_i^2/q_i=\lambda_R W_R/V_R=1/r_R\asymp1,
\]
SHF 给
\[
 \sup_{0<\alpha\le\beta/4}
 \frac{\mathcal A_G(R,\alpha)}{\alpha^3V_R}
 \le C_\beta e_R ,
\]
其中 \(\beta>0\) 固定；\(e_R\) 有界，并在指定同 SQ 的 \(\delta_R\to0\) 分支上消失。该结论允许固定小强度，也允许任意更小的强度序列。

PE 则在同 SQ、\(L=1+\log R\)、\(0<\alpha\le a/(3\sqrt L)\) 下给
\[
 \left|\frac{\mathcal A_G(R,\alpha)}{\alpha^3V_R}-J_3(R)\right|
 \le C\{\alpha\sqrt L\,J_3(R)+\alpha^2L^2\}.
\]
这是有系数一主项的加性误差定理，不需 \(\delta_R\to0\)。任意 \(\alpha_R L\to0\) 时右端消失；在允许窗口上端，误差项 \(\alpha^2L^2\) 未必趋零。不能除以可能趋零的 \(J_3\) 后称为相对误差结论。

## 3. PE 的实际 cubic 有独立内容

PE 另在同一实际输出上构造
\[
 \mathcal C_{R,\alpha}(Y)
 =-\frac{\alpha^{3/2}}6
 \sum_{i,j,k}\sqrt{q_iq_jq_k}\,
 U_X(i,j,k)H_{ijk}(Y),
 \quad U_X=-\kappa_4(X,\sigma_i,\sigma_j,\sigma_k),
\]
并证明实际 posterior residual 与它的 \(L^2\) 误差，除以 \(\alpha^3V_R\) 后满足同样的上界。

证明保留 numerator \(h=n-\ell\,b\cdot y\) 与实际残差 \(h/\ell\) 的区别。先使用标准 noise 下 \(h_3\) 与完整五次及以上尾的正交性，再支付 \(\ell^{-1}-1\) 权重误差，才保留系数一。三次层最初含回归修正源 \(X^\circ\)；四阶核非负和 weighted 回归系数界给 \(|U^\circ-U_X|\le\alpha(1-\alpha)^{-1}U_X\)，支付原源替换。PT 的正确 OU preimage 保留弱实验 optimizer 和梯度修正；整个尾一起受控。GLM 与 PC/PT/SW 是明确的既有来源。

完整 cubic 先在标准 Gaussian \(L^2\)、继而 \(L^4\) 成为 Cauchy，再用正 likelihood 二阶矩转到实际输出 \(L^2\)。它包含无限 microscopic 坐标；不能称为有限个固定 smooth continuum probes 的充分性。SHF 本身没有识别这个 \(J_3\) 主项或构造该实际估计器。

## 4. 范围与限序

| 项目 | PE 已证范围 | SHF 已证范围 |
|---|---|---|
| 强度 | logarithmic 小窗口；渐近识别用 \(\alpha_RL\to0\) | 固定 \(0<t\le\beta/4\)，统一至任意更小强度 |
| 缺陷前提 | 能量与 cubic 误差无需 \(\delta_R\to0\) | 有限界成立；消失结论用同 SQ 的 \(\delta_R\to0\) |
| 目标 | 原完整正 Gaussian 源 | \(\sum b_i^2/q_i<\infty\)，可 signed、可位于记录之外；原 envelope 给统一常数 |
| 记录 | 原 scalar precision 的完整 Gaussian 记录 | 任意确定子记录、任意 \(0\le d_i\le t\)，包括零倍率 |
| 先验域 | 宏观定理为原临界 full state | 任意指定 genuine 零场 free 诱导域及其已定义 free 无限态 |

PE 有限 \(I\) 正确保留观察窗外的目标自旋在原 \(H\) 中的边缘；没有把先验换成 \(I\) 上的 free 模型。该有限步骤不能自动扩为一般 signed 目标、任意倍率数组或所有 genuine 域的宏观统一定理。SHF 的更广目标与子记录结论则另付小正辅助通道消去和带权目标逼近。

PE 先固定 \(R,\alpha,I\) 过原 free 外盒，再在同一无限实验内穷尽 \(I\)，以两个 \(L^2\) 投影与实际 cubic 极限通过；最后才变动 SQ 的 \(R,\alpha_R\)。SHF 也先固定尺度与目标窗口，完成 genuine free 外盒、辅助零通道极限、记录投影与目标逼近后，才使用统一强度界取 \(R\) 极限。没有把有限 Taylor 系数当作未付的完整尾。

## 5. 原始问题仍需支付的量

TE 的既有界
\[
 \tfrac23 r_R^3\delta_R^2\le J_3(R)\le C\delta_R^{2/3}
\]
使 PE 建立相应正振幅的等价关系，但不提供正振幅本身。PE11 与 \(K_3\) 的比较涉及无穷小三 pin erasure 系数，未识别完整有限剂量 erasure posterior。PE 的 Gaussian schedule 可以是任意固定正幂 \(R^{-\varepsilon}\)；不能混入 SW erasure 的额外窗口，也不能由 PE11 自动消除该条件。

两条结果都未给原 single-current marked-odd native 实验的正增益、自然平面的 mean 收缩、固定纯幂全实网格极限或完整共形协变。此比较只据精确假设和证明范围作研究分工，不给 unit 排序或优先级。
