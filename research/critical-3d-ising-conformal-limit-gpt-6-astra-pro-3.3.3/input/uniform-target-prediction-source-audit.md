# UT 来源、完整复核与本批采用范围

日期：2026-10-08 UTC。Unit：Ising 3.3.3。本文记录第80批 [UT1–UT25](../work/gaussian-enveloped-target-prediction.md) 与[完整独立非作者审稿](../work/review-gaussian-enveloped-target-prediction.md)的实际范围。原始三维临界 Ising 非高斯共形联合目标仍开放。

## 1. 采用的定理与不能更换的归一化

保留原临界零场自由最近邻模型、原 Gaussian \(w_R\)、\(\lambda_R=(G*w_R)_0\)、\(q_R=w_R/\lambda_R\)、\(V_w=E X_w^2\)，以及指定同 SQ 分支上的 \(\delta_R\to0\) 假设。没有构造这样的分支，也没有改用目标自身的 Binder 缺陷。

对每个预先固定的 \(B,M<\infty\)，确定数组 \(|b_{R,i}|\le B w_{R,i}\)、\(0\le D_R\le MI\) 可以随尺度变化，允许零目标、方差趋零和零观察坐标。它们不得由已经抽样的 current、spin 或 output 选择。所有误差除以原来的 \(V_w\)，从不除以可能趋零的 \(V_b\)。已证
\[
 \sup_{\substack{|b|\le Bw\\0\le D\le MI}}\Delta_{b,R}(D)\longrightarrow0,\qquad
 \sup_{\substack{0\le b\le Bw\\0\le D\le MI}}\mathcal E_{b,R}(D)\longrightarrow0 .
\]
这里 \(\Delta_b\) 是实际完整 Gaussian 输出的预测能量减去其闭线性张成空间的预测能量，再除以 \(V_w\)；\(\mathcal E_b\) 只对非负 \(b\) 定义为正 current 有限测度下的阻尼实际 likelihood 余项。

对于正目标，保留完整原物理端点和重复标签：
\[
 d\mathfrak Q_b=\Theta_b\,d\mathcal Q_w,\qquad
 \Theta_b=\frac{b_ab_{a'}}{w_aw_{a'}}\le B^2,\qquad
 \mathfrak Q_b(1)=V_b/V_w .
\]
有限外域中必须先保留 \(V_{w,H}/V_w\) 的质量因子。原完整几何记录不丢失，\(\mathfrak Q_b\) 是有限正测度而非重新归一化的概率；零质量极限被包含。

## 2. 新证明为何不依赖改写旧稿

已发布 DX 提供原完整几何与真实 original/deleted 输出联合律的两向小强度 chi-square 界。对 \(0\le D\le tI\)，同一个独立降噪核逐坐标把 \(Y_t\) 送到
\[
 Y_D=\sqrt{D/t}\,Y_t+\sqrt{I-D/t}\,Z' .
\]
它在两种实际联合律上保留同一标记几何；条件 Jensen 给出两向数据处理。零倍率、删除后零信号和真正的分母均保留。此直接证明是在 FP 冻结以后发现的 UT 后继步骤；不倒填为 FP 的原证明或审稿输入。

每个固定 \(R,M\) 的粗二阶 likelihood 界只用于真实自由外域和完整可数记录的构造，不充当尺度一致小误差。两向 \(L^2\) likelihood 鞅与精确 NW partition 因子一起给出
\[
 H_b(D)-L_b(D)=\Delta_b(D)+\mathcal E_b(D)\ge0,\quad
 H_b(D)=\frac{\langle v_b,(I+K^{1/2}DK^{1/2})^{-1}v_b\rangle}{V_w}.
\]
\(K=\sqrt qG\sqrt q\)、\(v_b=K^{1/2}(b/\sqrt q)\)。不交换 \(D,K\)，不逆置可能奇异的 \(K\)，不引入无限维白化。SHF 的实际有符号目标估计与正测度支配控制小强度。

NW 的一次访问式使质量分布和移动谱指数混合的有限测度总质量同为 \(V_b/V_w\le B^2\)，且一次矩均不超过 \(B^2\)。任意坏目标／profile 序列的紧性和小区间 Laplace 唯一性给出全指定分支的一致结论；无须固定极限协方差，也无须目标方差下界。对有符号目标，用同一实际残差正交投影及 \(b=b^+-b^-\) 完成延伸。本文不追加 UT 未声称的有符号 current 概率或新目标 \(W_2/W_3\) 定理。

## 3. 全 bulk 大强度尾与 plane 边界

对于完整 bulk \(D=tI\)，实际线性估计量
\[
 t^{-1/2}\sum_i\frac{b_i}{\sqrt{q_i}}Y_i
 =X_b+t^{-1/2}\sum_i\frac{b_i}{\sqrt{q_i}}Z_i
\]
具有可求和噪声方差，从而无条件给出 \(H_b(tI)\le B^2/(c_0t)\)。结合固定强度区间的结论，得到所有有限 \(t\ge0\) 上一致的 \(\Delta_b\) 衰减，以及正目标 \(\mathcal E_b\) 衰减。另有准确的 \(t^{-3}\Delta_b\)、\(t^{-2}\mathcal E_b\) 齐次一致界；大强度尾分别为 \(O(T^{-4})\)、\(O(T^{-3})\)。

有零坐标的一般 profile 不拥有这个完整 bulk 估计量。QT 给出的自然 microscopic plane 精度换算为本 bulk 倍率后高度为 \(\Theta(R)\)，超出每个固定 \(M\)。本批不声称 plane 硬恢复、随机适应性观察、erasure 延伸、任意非线性目标的 Gaussian-versus-linear 定理、大强度未阻尼 \(\Xi\) 收敛、native 正下界或共形场构造。

## 4. 作者、独审和原始对象

Root 与 retained_profile_continuation 是 UT 共同作者。作者四件在 15:13:51 UTC 冻结，15:14:40 UTC 完成实际完整回读。review_native_initial_cost 首次实际取回 UT 新证明为 15:17:39 UTC；其完整非作者审稿接受 UT1–UT25，无须数学修订。审稿四件在 15:34:27 UTC 冻结，15:34:56 UTC 完成实际完整回读。

Root 全文读完作者294 LF、审稿354 LF、双方全部 ledger／protocol／freeze 字段，核对18个原来源身份与3个额外历史／治理元数据。Root 是采用者和共同作者，不增加独审票。本批 UT 新独审票为1。审稿者旧 DO／NG／TV／LT 作者身份、UE／AS 审稿身份保持历史角色；旧来源审稿不改算新 UT 票。

审稿者重新取回18个完整原来源，独立绑定16个实际 commit/path，并保留其先前完整或有界阅读记录；本次实际重新显示源行数为1316 LF。AS 原稿是已完整审读的历史背景，FP 原稿仅核身份且未语义阅读；两者都不是 UT 数学前提。不得把5307 LF来源对象总长度称为本次新增完整语义阅读量。

[冻结正文档案](uniform-target-prediction-intake/frozen-manuscripts.json)保存两篇原始全文；canonical 只在 LF3–4 增加采用段落及空行，删除这两行精确恢复原文。[来源档案](uniform-target-prediction-intake/source-identities.json)保存13个完整元数据字符串及各原来源身份。[机器可读清单](uniform-target-prediction-source-manifest.json)记录实际读取范围和正文映射。原声明中的待审措辞属于冻结时的历史正文，当前采用状态以开头新增段为准。

作者早期存储检查曾期待 fetch_blob 返回 sha 字段；实际工具只返回完整正文，故其最终绑定使用 create_blob 返回的 SHA、指定 SHA 的完整取回、全文相等和自行重算身份。冻结数学内容没有改变。D78 接入引用的元数据 helper 身份未被 root 的 Git blob 请求取回；root 不声称其已经远端保存或重新阅读。helper 不构成数学输入；全部实际接入稿、元数据与数学来源均已完整取回并核身份。未执行贡献者 helper 或数学程序。

## 5. 同批保存的两份只读接入

[Defect 奇偶信息与源探索](defect-parity-and-source-drift-scope.md)由 retained_profile_continuation 完整阅读四篇实际正文／审稿，合1212 LF。PCIF 确实证明条件于四副本完整点奇偶的热分数方差下界 \(e^{-88\beta_c}\|d\|_2^2/18\)，并给出原 source lift 与固定不匹配物理 kernel 的重构分离。该条件方差下界没有给出原 source 响应均值或独立 native 预测的正下界。

SCED 保留真实 \(\mathbb P(\cdot\mid A)\) 下 \(\delta=E^A\sum\alpha_t d_t/q_{34}\)，并得到与 \(\delta\) 可比的有界非负证书及 \(\mathcal J=E^A\sum\alpha_t^2\asymp\log R\)。剩余问题是加权查询律下 \(E_\Pi(d_t/\alpha_t)\gtrsim q_{34}/\log R\)。有限能量和高复杂度扇区的相对保留都没有支付这一平均下界。有限 source 支撑、mark 分离及极限次序仍按原稿保留。

[Source parity 与 cavity 补偿](parity-source-and-cavity-compensation-intake.md)由 current_six_degree_continuation 完整阅读四篇 message 正文／审稿1241 LF，另有两份 canonical 的完整对应和 RC1–155 的有界接口。PSI 的实际 \(\mu^{src}=(P/c)\pi\)、\(\nu=\mu^{src}K\)、\(c=D_R(J)/(2A_R)\) 不被替换为独立 sourced currents。小误差只覆盖原 physical cooling 的 \(\varepsilon R^{-2}\) 初段，不能用于长度至少 \(c/R\) 的整条 staircase。Cavity 在原完整停止记录 \(\zeta_0\) 下付出线性 \(\tau EN\) 项；余下 clipped off-edge 或 annealed pair-loss 相对实际熵 \(S\) 的预算仍缺。其 \(\delta_0=-\partial_u\log D_u|_0\) 不是本 unit 的 Binder \(\delta_R\)。

Root 全文阅读两份接入和全部对应元数据，实际核对11个固定来源对象，逐项复现 PSI 两个 canonical 前缀对应，并有界阅读各审稿末次实际身份确认。四篇／四篇完整源证明的新增语义阅读量分别属于上述读者，不能变成 root 的新增全文审计。两份接入均原文保存，不增加独审票，不隐入 UT 前提；其他 unit 一律只读。

## 6. 提交范围和下一接口

[第79批核验回执](publication-batch79.json)随本批保存，避免把未发布记忆当作已有远端文件。本批只改本 unit 的新定理、审稿、接入、来源档案与 ENTRY／README／status。提交时重新读取 main 并逐路径检查，以当前实际 main 为父提交，保留并发 peer 工作。

原问题下一步仍需要支付实际原模型中的正 capture／native／热响应预算，并最终处理纯幂归一化的全实网格极限、完整 Schwartz 混合矩、OS 与全 Möbius 协变。正在进行的停止核容量和 odd-union 三-current 余项探索、WT／rung 接入及新端点下界接入不属于本批已采用定理；不能从本批条件性上界宣称原问题已解。
