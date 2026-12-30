# 第112批：任意观察支撑源的二次预测与显式源尾误差

Ising 3.3.3 · 2026-10-09 UTC。采用 [SWQ-v1](../../../../../../work/observation-supported-quadratic-prediction-and-source-windows.md)与[完整非作者审稿](../../../../../../work/review-observation-supported-quadratic-prediction-and-source-windows.md)，SWQ1–30 与全部未编号论证 **PASS，必修 0**。原始固定纯幂、全实 mesh 非高斯共形极限问题仍 **OPEN**。

## 1. 本批增量及与并发 NC/NQ 的关系

本稿统一处理**任意确定、有符号、被原 Gaussian 源支配且支撑在真实观察集内的目标**。即使其原方差很小或为零，分母始终保留完整源的 \(V\)。在原指定 SQ、缺口趋零分支上，全部确定窗口与全部有限强度的预测误差、中心化条件方差、二次近似误差和线性预测器四阶累积量得到共同控制。另给出不依赖缺口趋零的全实尺度显式二次重建界。

SWQ 冻结后，远端发布了同 unit 的 [NC/NQ](https://github.com/TheorySwampland/ising-model/blob/d52d55600b8c7fb810ba9b6d0dac05c7bffeb707/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/output/continuation-near-complete-posterior-2026-10-09.md)。root 已完整读取其两主稿、两完整审稿及报告共 1063 LF，另选读两作者 freeze 的顶层字段。这些是冻结后的比较来源，不追溯改写 SWQ 的原前提或作者记录。

| 接口 | 已读 NC/NQ | 本次 SWQ 的关系 |
|:--|:--|:--|
| 近完整窗口的完整目标中心化条件方差 | NC9 已证明 | 实质重合，保留同一结论的两份证明记录 |
| 窗口内正截源的全强度线性残差与累积量 | NQ11、NQ19 已证明 | SWQ 扩展至任意 \(|b|\le w\) 的有符号支撑源 |
| 完整目标偶后验由支撑源线性预测器平方近似、用完整解释方差校准能量 | NQ6、NQ7、NQ23–25 已证明 | 近完整部分实质重合，不作为首次填补此接口 |
| 任意支撑源、任意窗口的中心化条件方差与偶二次近似 | NC/NQ 没有相同的全目标类合同 | SWQ7–8 在无需近完整的支撑类中给出统一结论 |
| 同记录方差差的确定区间及半宽 \(\beta_I/2\) | NC7、NC19 的更尖表达 | 单独保留 NC 的这一估计，不归入 SWQ 的新公式 |
| \(12r,24r,96r\) 与无缺口趋零前提的 trial-square 误差 | 未在所读 NC/NQ 中见相同明确合同 | SWQ24–30 的单独定量结果 |

NC、NQ 作者 freeze 分别记录 05:12:29.717201、05:27:40.535263 UTC，早于 SWQ 作者两件实际终核 05:57:27；NC/NQ 实际发布较后不能支持本稿对重合结论的优先主张。NC 原文的并发流 root 与 foundation_audit 共同作者、NQ 的 foundation_audit 独著、transport_review 完整审查均按其原件保留；本次协调 root 是 SWQ 作者，不能给 SWQ 独审。review_native_initial_cost 的新 SWQ 完整独审单独记一票，祖先和 NC/NQ 新增独审票均为零。

## 2. 原法则与更宽的支撑目标类

保持原三维临界自由零场最近邻模型，所有实 \(R\ge1\) 的全 Gaussian 源
\[
 w_x=e^{-|x|^2/(2R^2)},\quad
 X=\sum_xw_x\sigma_x,\quad V=EX^2,\quad
 \lambda=(G*w)_0,\quad q_x=w_x/\lambda,\quad S_x=\sqrt{q_x}\sigma_x.
\]
已有 [UT](../../../../../../work/gaussian-enveloped-target-prediction.md)、[AE](../../../../../../work/all-strength-even-quadratic-prediction.md) 中明确的原归一化给
\[
 K=\operatorname{Cov}(S),\quad 0\preceq K\preceq\mathrm{Id},
 \quad K\ge0\ \text{逐项},\quad Ku\le u,\quad
 u_x=\sqrt{\lambda w_x},\quad 1\le\lambda W/V\le\kappa_*.
\]
渐近部分严格使用 UT1 的同一指定 SQ 列表、其 normalized covariance envelope、infrared 输入及所假定的 \(\delta_R=-\kappa_4(X)/(2V^2)\to0\) 分支。这里没有证明该分支存在，没有新增尺度选择，也没有把条件 SQ 收敛改成全部实尺度收敛。

取任意确定有限或可数 \(I\) 和实系数 \(b\)，满足 \(|b_x|\le w_x\)、\(\operatorname{supp}b\subset I\)。允许 \(I,b\) 随尺度变化，但不依赖抽出的 spin、噪声或原生几何。目标 \(B=X_b\)，真实记录为
\[
 \mathcal O_I(t)=\sigma(\sqrt t\,S_i+N_i:i\in I),\quad 0\le t<\infty .
\]
记 \(V_b=EB^2\)、\(\mu_b=E[B\mid\mathcal O_I]\)、\(P_b=E\mu_b^2\)、
\(H_b=\operatorname{Var}(B\mid\mathcal O_I)-V_b\)、
\(Q_b=E[B^2\mid\mathcal O_I]-V_b\)。

压缩 \(K_I\) 后，因目标确实支撑在 \(I\)，协方差向量恰为 \(K_Iu_b\)，其中 \((u_b)_i=b_i/\sqrt{q_i}\)。实际最优线性预测器为
\[
 L_b=\sqrt t\,\langle(\mathrm{Id}+tK_I)^{-1}K_Iu_b,Z_I\rangle,
 \qquad p_b=EL_b^2.
\]
不出现 \(K_I^{-1}\) 或 \(V_b^{-1}\)。对白噪声仅形成真实 \(L^2\) 级数；不把它当作 \(\ell^2\) 样本。

## 3. 全部有限强度的支撑源定理

定义 \(\sup\) 为所有上述确定 \(I,b,t<\infty\) 的**期望值上确界**：
\[
 n_R^s=\sup\frac{P_b-p_b}{V},\quad
 h_R^s=\sup\frac{\operatorname{Var}H_b}{V^2},\quad
 a_R^s=\sup\frac{E|Q_b-(L_b^2-p_b)|^2}{V^2},\quad
 c_R^s=\sup\frac{|\kappa_4(L_b)|}{V^2}.
\]
SWQ7–8 证明
\[
 n_R^s,h_R^s,c_R^s\to0,\qquad
 a_R^s\le2h_R^s+C_{\kappa_*}\sqrt{n_R^s}\to0,
\]
\[
 \sup_{I,b,t}
 \left|\frac{EQ_b^2}{V^2}-2(p_b/V)^2\right|
 \le C_{\kappa_*}\sqrt{a_R^s}+c_R^s\to0.
\]
中心化条件方差是 \(H_b+P_b\)；绝对 \(H_b\) 和偶响应 \(Q_b\) 不因此趋零。没有要求目标自身 Binder 缺口、正的 \(V_b/V\) 或观察集对完整源近完整。

证明的关键付费依赖如下：

- [WTC](../../../../../all-strength-even-continuation/own106-107-intake/sources/work/source-tail-posterior-tensors-in-partial-windows.md) 的真实反向通道以 \(h=1/2\) 给常数 \(384\)。对校正目标作确定 resolvent 多项式逼近，再调用 UT 的完整 signed-envelope 标量合同，得到
  \[
  \Theta_R(T)\le
  768\,\epsilon_R(B_n,T+1/2)+192\left(\frac{T}{1+T}\right)^{2n+2}.
  \]
  \(\Theta_R(T)\) 是有序三指标条件四阶张量的共同原 \(6V\) 范数，包含重复点；\(B_n=1+\tfrac12(2^{n+1}-1)\)。先固定 \(T,n\) 取原尺度极限，再令 \(n\to\infty\)。
- [IFP](../../../../../all-strength-even-continuation/own106-107-intake/sources/work/innovation-flow-poincare-and-centered-source-variance.md) 的实际输出 Poincaré 常数 \((e^{2t}-1)/(2t)\)，配合真实支持的第二源槽，控制紧强度区间的 \(h_R^s\)。有符号源的逐场方差上界是原完整 \(V\)，不能改成 \(V_b\)；也不假设后验协方差在 Loewner 意义下小于 \(K_I\)。
- 真正可观察的支撑源估计器 \(t^{-1/2}u_b\cdot Z_I=B+\text{独立 Gaussian 噪声}\) 给误差至多 \(\lambda W/t\)，单独支付大强度尾，避免对增长的 Poincaré 常数作尺度假设。
- AE 的谱矩与六阶矩机制在 \(d_b=K_Iu_b\) 上成立。先支付高矩，再比较平方；原零场全标记 Lebowitz 核在取系数绝对值后控制 signed 目标的绝对四阶累积量，不给 signed 目标的累积量错误定号。

有限自由盒、固定场强、全源恢复、可数观察完成先于尺度极限。WTC 的 \(26/75\) 强张量完成另控制逐渐恢复的目标源尾；没有用逐坐标收敛替代强范数完成。

## 4. 返回同一观察记录下的完整目标

现在选 \(B=X^I=\sum_Iw_i\sigma_i\)，记原遗漏方差比例
\[
 r=r_R(I)=\operatorname{Var}(X-X^I)/V.
\]
用 \(\widetilde L\)、\(\widetilde p\) 表示该支撑源的预测器与方差；完整目标的最优线性预测器另记 \(L\)、方差 \(p\)。所有条件期望使用同一个 \(\mathcal O_I(t)\)。

原正源四阶矩和 Cauchy–Schwarz 直接给
\[
 \operatorname{Var}(X^2-(X^I)^2)\le12rV^2.
\]
在同一记录下作条件投影、中心化并分别控制均值平方，SWQ23–25 得到
\[
 \frac{P-p}{V}\le(\sqrt{n_R^s}+\sqrt r)^2,\qquad
 |p-\widetilde p|/V\le2\sqrt r,
\]
\[
 \frac{E|Q-(\widetilde L^2-\widetilde p)|^2}{V^2}
 \le2a_R^s+24r,\qquad
 \frac{\operatorname{Var}H}{V^2}\le2h_R^s+96r.
\]
所以在 \(r\le\varepsilon_R\to0\) 的确定窗口类中，恢复完整目标的相应统一结论，并且
\[
 \left|\frac{EQ^2}{V^2}-2(p/V)^2\right|
 \le C_{\kappa_*}\sqrt{2a_R^s+24\varepsilon_R}
      +c_R^s+8\sqrt{\varepsilon_R}\to0.
\]
最后一式的**标量** \(p\) 是完整目标的解释方差。随机平方仍是 \(\widetilde L^2-\widetilde p\)。将它替换成 \(L^2-p\) 需要另付 \(L^4\)/一致可积性，这与 NQ26 的共同缺口保持一致。

旧源尾条件 \(r\le\kappa_*\sum_{I^c}w/W\) 使包含 \(Q_{L_R}\)、\(L_R/R\to\infty\) 的确定窗口合格；一个固定倍数的宏观盒须另取盒倍数极限。自然微观平面不因本结果变成近完整窗口。

## 5. 不用缺口趋零假设的显式二次重建

另在每个实 \(R\)、每个确定 \(I\) 与 \(t>0\)，定义同一实际记录中的
\[
 Y=t^{-1/2}\sum_{i\in I}\sqrt{\lambda w_i}\,Z_i
   =X^I+N_v,\qquad
 n=\frac{\lambda\sum_Iw_i}{Vt},\qquad e=r+n.
\]
这里 \(N_v\) 独立于原 spin，方差为 \(nV\)。SWQ28–30 给出
\[
 (V-p)/V\le e,\qquad \operatorname{Var}H/V^2\le e,
\]
\[
 \frac{\|(X^2-V)-(Y^2-EY^2)\|_2^2}{V^2}
 \le3(4+n)e,
\]
\[
 0\le2(1-\delta_R)-EQ^2/V^2\le3(4+n)e,
 \qquad
 \left|EQ^2/V^2-2(p/V)^2\right|
 \le2\delta_R+(16+3n)e.
\]
关键是 \(X-Y\) 与 \(X+Y\) **共享**噪声，不能当作独立变量。各自非正四阶累积量来自正 spin 源加独立 Gaussian；分别控制四阶矩，再对二者作 Cauchy–Schwarz 即得 \(3(4+n)e\)。平方误差由真正可观察的 \(Y^2-EY^2\) 支付，没有将一个小均方误差直接平方。这些界不需 SQ 或 \(\delta_R\to0\)，但右端的大小仍由原 \(r,n,\delta_R\) 决定。

## 6. 复核、来源和原问题缺口

SWQ 作者两件于 05:57:27 UTC 实际全文回读终核；review_native_initial_cost 于 05:57:52 首次取到新证明，06:04:03 完成两作者与两审稿件的终核。该审者披露 IFP 作者、UT/WTC 旧审者身份；本次只新增 SWQ 的完整独审，不把祖先自校验或旧审稿算新独立证据。[四件冻结原稿](../../../../../observation-supported-window-intake/frozen-manuscripts.json)逐字保留，包括后来过时的候选状态文字，采用关系由本报告说明。

root 作者阶段完整读六份立即来源共 1474 LF，接收新审稿及其元数据共 515 LF；NC/NQ 的 1063 LF 是明确的冻结后去重。独审者的 1311 LF 新完整来源和 356 LF 紧前保留来源按读者分别记录。[来源审计](../../../../../observation-supported-window-source-audit.md)和[身份账](../../../../../observation-supported-window-intake/source-identities.json)给出固定 commit、真实 tree、blob、字节、LF、SHA256、实际范围及角色；不扩展成新 primary 全文阅读。

本结果保持实际 raw spin 记录及实际条件投影。进一步合法压缩只能把已付误差做条件投影，不能删掉留下的二次项、把 quotient 改成独立符号，或从上述公式推出正跨点奇响应。完整目标最优部分记录预测器的随机平方、自适应原生记录、正 Binder 幅度、固定纯幂归一化与完整共形闭合仍未付。原题见完整量词。

[第111批实际收据](../../../../../publication-batch111.json)记录已完成的前批提交。当前研究采用报告与[本批发布清单](../../../../../../output/continuation-observation-supported-windows-publication-2026-10-09.json)不预先宣称未来 ref 更新成功；所有同 unit 并发与其他 unit 的未声明叶均须在实际完整树中保留。三个索引仅纯插入，原 NC/NQ 与全部既有正文保持不变。
