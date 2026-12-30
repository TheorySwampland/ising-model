# Development 46：完整非作者数学审查

2026-10-09，unit **Ising 3.3.5**。实际完整非作者审阅者：**/root/gram_pair_review40**。作者为 /root 与 /root/complex_strip_author，/root/complex_strip_author/same_component_moment_check41 属于作者侧核查。本人未参加 MS 的作者推导，也未参与其冻结。

**结论：PASS，限于冻结 MS1–17 及其明示的全部未编号范围。** 指定非单点根组件的原始 current 平均在真实完整观测过滤下是非负超鞅；单点根项的减法给出逐项非负的精确漂移；借助原 RV28 全场上界，原组件均值之后的平方具有 \(p_k^2/4\) 的时间积分预算。完整移动 Hessian、任意标记及原始三维共形极限没有因此解决。

本次是一张新 MS 完整非作者数学票。本人已有的 RV、GL 或此前报告票不转移到 MS；作者及其 child 的检查均为零独立票。Development46 **严格排除在自然第35批之外**；本审稿不指定其未来自然批号，不执行 canonical 或远端发布。来源 companion 为 batch46-independent-review-source.json。

## 1. 精确冻结包与真实亲读范围

| 对象 | 字节 / LF / CR | SHA256 | Git blob |
| --- | --- | --- | --- |
| batch46-nonisolated-root-score-payment.checkpoint.md | 12945 / 175 / 0 | c574858b75beda33fa54587c08da0e7305a7c35ebcbb8e5737a74db23fbf8796 | 0bd5a2f7cdee955ebfb49ad40c380ffbffed1434 |
| batch46-nonisolated-root-score-payment.source.json | 12005 / 192 / 0 | 37f126d675272ab4a503900138bd84a3125c1203f1e913fe76f83c0b4c2e4380 | a3459d6a4720d5bf2956bd0dcc7d40e79dd49dda |
| batch46-nonisolated-root-score-payment.freeze.json | 9444 / 203 / 0 | e238bd7cfeb8b9970273005b9a12a6a3cdb53a2f73f49275eab4f77ede55dc30 | 1b46faa5870d40607313958f4f8eea45111c2f3e |

本人在自然35 Phase 1 正式交付后，依次新读 guide 全31行、MS 主稿全1–175与 source 全1–192、freeze 全1–203，均完整且无截断。freeze 为 2026-10-09T10:34:19.976851+00:00 的后续状态记录；主稿与 source 的未冻结/待审措辞按写作时点保留，不擦掉历史。

本次新读 [NW](../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/native-witness-response.md) 1–65、124–175、235–263，以及 [NM](../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/hard-record-gain-nonmonotonicity.md) 220–290。NW 使用其中原实验、raw-ratio SDE、完整协方差漂移；NM 使用其中 NM19–20 和来源边界，不运行或采用其旧计算程序。本人先前亲读的 [NL](../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/three-pin-native-link.md) 全180行、RP 全266行及 RV 五件全2682行，以本次精确同哈希身份复用，不冒充新全文阅读。

另由本人自主调用 GitHub 固定 commit 472fd74f18c1200ea51e901e61199aec39289567 的 [CL](https://github.com/TheorySwampland/ising-model/blob/472fd74f18c1200ea51e901e61199aec39289567/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/conditional-current-likelihood-and-erasure-budget.md)，请求147–192行。返回文件 blob 为 6de5d42da401a98627380983940f6c155f04f3a8，完整返回文本含45个 LF；本人读完这份 CL16–19 有界正文，包括一般带符号背景的指定命中曲率仍缺证明的最后一段。请求范围与实际返回文本分别记录，不宣称全文264行或 CL 审稿/source 已读。

## 2. MS1–5：原根律、单点减法与零通道

模型是任意固定有限图上的有限非负成对耦合、零初始场自由 Ising；所有后验场可取任意有限实值并允许混合符号。\(X=\sum_xw_x\sigma_x\) 为完整非负源，\(V>0\) 保留。每个诱导子图的 partition 含 \(2^{-|U|}\)，空图为一；这与 NL/NW 的 current 分解一致。

\(W_{xk}(C)\) 是两条内部 current 的完整根分量权，包含标记端点，即使 \(x=k\) 也保留根。因此单点项 \(W_{kk}(\{k\})=1\)，\(M_k(\{k\})=w_k\)。未在 \(C\) 内的端点通道权为零，非负源系数保证每个 \(M_k(C)\ge0\)。\(a_C=r_C(0)>0\)，不把未出现的组件的零权误写成 \(a_C=0\)。

在 \(F_k>0\) 时，
\[
Q_k(C)=M_k(C)a_C^2/F_k,\qquad
c_k(h)=\operatorname{Cov}_h(X,\sigma_k)=\sum_C M_k(C)r_C(h)^2
\]
正是 NL 的 source-plus-vacuum 根律。其端点概率为 \(w_xG_{xk}/F_k\)，不是 NW 的 ordered source-pair 律 \(w_xw_yG_{xy}/V\)。\(Q_k\) 固定于零场，不是输出律、后验自旋律或按事件重新条件化的律。MS3 的任意实场恒等式使用既有 signed-field current 恒等式，未赋予 signed currents 一个概率解释。

指定事件 \(C\ne\{k\}\) 对完整连通根分量等价于命中正耦合根邻点。减去单点项给
\[
A_k=c_k-S_k,\quad S_k=w_kr_{\{k\}}^2,\quad
A_k(0)=a=F_kp_k=F_k-w_ka_{\{k\}}^2.
\]
这里标量 \(a\) 与组件常数 \(a_C\) 分别定义，无率或事件概率被除掉。\(A_k,S_k\ge0\) 来自有限正分组恒等式；\(\operatorname{Cov}_h(\sigma_x,\sigma_k)\ge0\) 来自铁磁正关联，适用于任意混合实场。单自旋方差至多一，故各两点协方差至多一，得到 \(c_k\le W_{\rm src}\)。这没有使用三阶或四阶累积量在任意场的符号。

若 \(F_k=0\)，零场正和及全部 \(a_C>0\) 强制每个 \(M_k(C)=0\)，特别 \(w_k=0\)，于是任意场下 \(c_k=S_k=A_k=0\)。MS 中未除以 \(F_k\) 的恒等式全部平凡成立；不定义 \(Q_k\) 或 \(p_k\) 即可。源在其他独立分量仍可非零，完整 \(X,V\) 不因此改变。

## 3. MS6–9：真实过滤与两个精确微分

MS6 用同一原自旋样本及独立 Brownian 噪声实现整个时间记录。后验密度的二次补偿 \(-u\sum_iq_i\sigma_i^2/2\) 对自旋为常数，故后验场就是 \(h_i=\sqrt{q_i}O_i\)，全记录的 innovation 给
\(dh_i=q_im_i\,du+\sqrt{q_i}\,dW_i\)。
\(O_i(u)/\sqrt u\) 具有原 \(Y_i(u)=\sqrt{uq_i}\sigma_i+Z_i\) 的联合定时刻分布。所写相对标准 Gaussian 密度包含一次 \(e^{-u\sum_iq_i/2}\)，没有重复指数因子。

零率观测保持纯噪声；若 \(k\notin I\)，只取 \(q_k=0\)，不为证明添加根输出。任意有限率允许本定理成立；应用原实验时原 \(q=w/\lambda\) 保持不变，也未以 \(F_k^2\) 替代全局方差 \(V\)。

我独立逐坐标检查 MS7。对 \(i\notin C\)，
\[
\partial_i r_C=r_C\delta_i^C,\quad
\partial_i^2r_C=r_C\{(\delta_i^C)^2+
(1-(m_i^{\Lambda\setminus C})^2)-(1-m_i^2)\}.
\]
加上实际生成元的 \(q_im_i\partial_i\)，该坐标漂移相消。对 \(i\in C\)，分子对该场不变，删除均值与删除方差皆为零；余项恰为 \(-q_ir_C/2\)。所以 MS7 的 raw-ratio 漂移正确，不依赖错误的“被删自旋仍有方差一”。

对 \(S_k=w_kr_{\{k\}}^2\) 使用一次 Itô 产品法则，得到 MS8 的扩散系数 \(2S_k\sqrt{q_i}\delta_i^{\{k\}}\) 和漂移
\(S_k[\sum_iq_i(\delta_i^{\{k\}})^2-q_k]\)。
系数是 raw ratio 的平方，不能把 \(dr_C\) 线性求和当成 \(d(r_C^2)\)。

设 \(m_X=E_hX\)、\(m_{Xk}=E_h(X\sigma_k)\)。三者 \(m_X,m_k,m_{Xk}\) 均为真实条件期望鞅。对 \(c_k=m_{Xk}-m_Xm_k\) 用产品法则，二次变差为 \(\sum_iq_ic_iC_{ki}\)，扩散为中心三次混合矩。因此 MS9 的漂移为负该和、扩散为 \(\sqrt{q_i}\kappa_{3,h}(X,\sigma_k,\sigma_i)\)，包括物理标签碰撞。不存在假定三阶项非负的步骤。

## 4. MS10–13：根漂移精确抵消与条件支付

对根坐标，\(\delta_k^{\{k\}}=-m_k\)，所以从 \(dc_k-dS_k\) 得
\[
-q_kc_kv_k-q_kS_k(m_k^2-1)
=-q_kv_k(c_k-S_k)=-q_kv_kA_k.
\]
非根坐标则给
\[
-q_i\{c_iC_{ki}+S_k(\delta_i^{\{k\}})^2\}.
\]
于是 MS10–11 中 \(dA_k=\beta_k\cdot dW-K_kdu\)、所列 \(\beta\) 和逐项非负 \(K_k\) 均精确。每个 \(c_i,C_{ki}\ge0\) 用的只是非负完整源及有限铁磁正关联；不需无环图、GHS 高阶符号或单个删除矩阵 PSD。

有限 \(W_{\rm src}\)、有界自旋及 \(|\delta|\le2\) 给全实场的一致系数界。例如三次中心混合矩的绝对值至多 \(8W_{\rm src}\)，\(2S_k|\delta|\le4W_{\rm src}\)，因此每个扩散系数由 \(12W_{\rm src}\sqrt{q_i}\) 控制；有限 \(\sum_iq_i\) 使固定有限时间上的平方可积成立。漂移亦由常数倍 \(W_{\rm src}\sum_iq_i\) 控制。这些粗界仅手工检查真鞅合法性，不是本结果的稀有性常数。

因此在任意有限 \(0\le s\le T\) 上，随机积分的条件期望确为零，得到 MS12 的
\[
E[A_k(T)+\int_s^T K_k(u)\,du\mid\mathcal F_s]=A_k(s).
\]
\(A_k\) 是有界、非负的真超鞅；本式是任意较晚记录开始的条件恒等式，不仅是零场的初始负斜率或无条件 \(E A_k(T)\le A_k(0)\)。

MS13 将每个有限正分组 \(M_k(C)r_C^2\phi_k(C)\) 的 Itô 漂移相加，与 MS10 的漂移比较。两边是同一平滑场函数的生成元恒等式，因而在每个有限实场成立，而非仅沿某条路径几乎处处推出全部场。原 \(F_k,Q_k\) 都未随场改变。该符号是在指定标记完整组件平均后成立；不推出每个组件或任意递增标记的符号。

## 5. MS14–17：保留原均值内部的平方

MS14 复用本人已经完整独审的 [RV28](../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/root-variance-bubble-square.md)：
\[
0\le A_k(h)\le a\,v_k(h)\le a,\qquad a=F_kp_k.
\]
这项强化依赖原 RV25–28 的 DSS 固定扰动路径；MS10–13 的超鞅本身只需要先前粗有界性。稿件准确区分两层前提，未给旧 RV 的初始平均或指数上界重新计为新结果。

因为 \(Q_k\) 固定且组件和有限，逐场求导 MS4 得
\[
\sqrt{q_i}\partial_iA_k
=2F_k\sqrt{q_i}\,
E_{Q_k}[R_C^2\phi_k(C)\delta_i^C]
=\beta_{ki}.
\]
与 MS11 的扩散系数完全相同，沿用 \(\delta=m_{\rm complement}-m_{\rm full}\) 的符号。此处没有改输出测度、改端点混合、按 \(\phi=1\) 重新归一化或对场依赖概率求导。

令 \(Z=a-A_k\)。MS14 给 \(0\le Z\le a\)，且 \(Z(0)=0\)。从 \(dZ=-\beta_k\cdot dW+K_kdu\) 手工得到
\[
dZ^2=-2Z\beta_k\cdot dW+
\{2ZK_k+\sum_i\beta_{ki}^2\}\,du.
\]
有界性保证这里的随机积分亦为真鞅。因此
\[
E\int_0^T\sum_i\beta_{ki}^2du
=E Z(T)^2-2E\int_0^TZK_kdu
\le a\,E Z(T)=a[a-E A_k(T)]\le a^2.
\]
负补偿项的符号与系数2正确；上界 \(Z^2\le aZ\) 正是 MS14 的用途。无须假定 \(A_k\) 路径逐点单调，也没有把鞅轨道上的随机上升当成矛盾。

对于 \(F_k>0\)，将 MS15 的扩散平方代入并除以 \(4F_k^2\)，得到
\[
E_{\rm actual}\int_0^T\sum_iq_i
\left(E_{Q_k}[R_C^2\phi_k\delta_i^C]\right)^2du
\le\frac{p_k}{4}\left[p_k-\frac{E A_k(T)}{F_k}\right]
\le\frac{p_k^2}{4}.
\]
因此 MS17 的 \(1/4\)、原事件概率平方和完整共享输出均正确。被平方的是原组件平均，不是单组件分数；不能以 Jensen 反向把它换成 \(E_Q[R_C^4\phi_k\sum_iq_i(\delta_i^C)^2]\)。稿件明确拒绝这个更大对象，保持了核心量词。

对固定有限模型与固定有限率，积分非负，故只对积分用单调收敛即可令 \(T\uparrow\infty\)。这是全时间总积分的界；没有从这里擅自取无限体积、无限观测集、移动 Hessian 或原始尺度极限。

## 6. 全部退化边界

若 \(q_k=0\) 或根不被观测，根漂移项消失，其余项仍非负；不除以根率。全零率时所有扩散/漂移/积分为零，\(A_k\) 保持初值。零耦合边不能构成非单点正权组件的路径，事件的“正耦合邻点”表述正确。

若 \(w_k=0\)，单点减法 \(S_k=0\)，结果退化为原完整后验协方差的已知超鞅，未登记为另一个新命题。若根孤立，组件只能为 \(\{k\}\)，\(A_k\equiv0\)。若 \(p_k=0\) 且 \(F_k>0\)，所有非单点正权分组消失，故 \(A_k,\beta_k,K_k\) 与两项支付为零；\(c_k=S_k\) 可以严格正。主稿已保留这一必要区别。

\(F_k=0\) 的分支已在§2独立处理，MS17 不在该分支使用不存在的 \(Q_k\)。有限 \(V>0\)、全源与原率并未因这些退化分支被重定义。重复端点、重复三次累积量指标与根查询均包括在证明中。

## 7. NM20 重合、CL 的真实范围与新旧边界

NM20 对“查询点属于命中集”的精确二次系数恒等式，确实覆盖本结果的非根查询机制。这里应极化其**精确恒等式**，然后用 FKG 判断交叉项；不能仅从单源不等式对两个源盲目极化推出符号。

具体地，取两个非负源 \(X\) 与 \(\sigma_k\)，命中集为 \(\Lambda\setminus\{k\}\)。对 \(i\ne k\)，被减去的避命中分组只有根单点；总协方差的二次系数为 \(-d_i(X)d_i(\sigma_k)\)，其两因子由正关联非负。单点 ratio 的仿射平方再贡献非正项。以 \(d_i(X)=c_i/v_i\)、\(d_i(\sigma_k)=C_{ki}/v_i\)、ratio 的仿射系数 \(r_{\{k\}}\delta_i^{\{k\}}/v_i\) 表示，乘 \(q_iv_i^2\) 恰为 MS11 的非根漂移负项。根 \(i=k\) 不在该命中集中，需 MS10 的单点精确抵消另行支付。这与作者“可视为该机制的极化”的有限措辞相符，无须修改冻结正文。

本人新读的固定 CL16–19 明确把一般混合实场下指定 hit 子和的曲率列为未证条件。它没有提供可直接覆盖本标记全部查询的旧通用定理；本次有界检查也不是文献全域的优先权证书。NW 使用的是 source-pair 方差分组；本结果的原根 \(F_k\) 归一化必须通过上述精确双线性恒等式保持，不能将两个几何概率律等同。

新结果限于该指定标记的条件传播、显式非负漂移和一次场导数的原均值平方积分。旧 NL/NW 恒等式、NM20 的非根机制、RV28–30 已有全场质量上界及零场起始平均估计均保持旧归属。MS17 不提供二次场导数、任意带标记矩阵传播、个别组件似然或完整 \(C,D\) Gram 核控制；原 RP5、CV28 固定正强度和原始非高斯共形标度极限仍 OPEN。

## 8. 来源、历史、执行与交付

本人于 2026-10-09T10:50:25.660552+00:00 独立核定 source 的全部10处路径身份、freeze 的全部12处路径身份及其10条 source-pointer 投影；字节、LF、CR、SHA256、Git blob 均完全一致。并另核 freeze 自身及 fresh guide 身份，共13个本地不同目标。CL 仅按固定 commit 和工具返回的完整文件 blob 绑定有界读取，未把45 LF 摘段的内容身份冒充整个文件字节身份。

root、作者和 child 的行为在源中区分正确：child 未声称完整 source JSON 或 NM/CL 亲读；root freeze 也明确没有新读 CL。本人新读 CL 的行为是本审阅自己的，不能反向补记给 root。旧 RV 五件的完整非作者 PASS 可作前提，其票仍只属于 RV。

主稿与 source 的历史“未冻结/尚无本稿独审”语句由后续 freeze 和本审稿接续；旧初稿12866 B及三项文字澄清、作者 malformed rg 后重查、root 文件名清单截断后有界正文读回都原样保留。本人没有读取旧初稿，也未把这些作者错误或补读登记成本人的行为。此前自然35的定位/V8/聚合显示事件属于已交付的报告阶段，亦不重标为 MS 阶段。

本 MS 审查截至创建交付文件时没有自己的工具失败或正文显示截断。最终两新文件须在最后写入后各自全文无截断回读，再以外部 handoff 给出身份；不在 source 内自哈希。只写 batch46-independent-review.md 与 batch46-independent-review-source.json，所有已冻结对象、canonical、其他 unit、guide 与远端均不改；未读 AGENTS2 内容。

全部数学判断均为手工推导。工具仅作必要来源读取、UTF-8/JSON文本及路径、字节、LF/CR、SHA256/Git blob 元数据检查；没有数学程序、枚举、模拟、符号/数值 checker 或旧 tests。**PASS：一张完整 MS 非作者数学票，零新增祖先票；自然35排除 MS；原题仍 OPEN。**

