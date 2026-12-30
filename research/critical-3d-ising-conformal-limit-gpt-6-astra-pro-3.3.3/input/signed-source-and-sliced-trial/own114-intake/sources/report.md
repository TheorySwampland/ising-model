# 第114批：定量有限窗口中的完整目标预测器平方

Ising 3.3.3 · 2026-10-09 UTC · 原始非高斯共形目标：**OPEN**。

本批采用 [FWQ 主证明](../../../../work/full-target-linear-square-in-logarithmic-windows.md)及[完整独立非作者复核](../../../../work/review-full-target-linear-square-in-logarithmic-windows.md)，FWQ1–24 与所有未编号论证均 PASS，必修零。它补上 [NQ26](../../../../work/supported-source-quadratics-in-near-complete-records.md) 明确保留的四阶矩步骤，在一个可检查且非空的有限窗口类内，把后验二次近似从“窗口内源的预测器平方”提升为“完整原目标的最佳线性预测器平方”。

新增四阶界本身不假设 Binder 缺陷趋零。把它与已有后验近似合用时，仍严格保留原来的同一 SQ、\(\delta_R\to0\) 分支；没有证明该分支存在，没有正 Binder 下界，也没有解出原固定纯幂、全部实网格、唯一非高斯全场与完整共形目标。

## 1. 两个目标、同一个真实观察法则

固定原临界自由最近邻 Ising Z³ 和完整 Gaussian 源
\[
w_x=e^{-|x|^2/(2R^2)},\quad X=\sum_xw_x\sigma_x,\quad
V=EX^2,\quad \lambda=(G*w)_0,\quad q_x=w_x/\lambda,\quad
S_x=\sqrt{q_x}\sigma_x,\quad u_x=\sqrt{\lambda w_x}.
\]
原 \(G\) 是自旋协方差，不是 \(G^{\circ2}\)。既有规范给 \(0\preceq K=\operatorname{Cov}(S)\preceq I\)、
\(\ell_R=\lambda\sum w/V\le\ell_*\)、\(G*w\le\lambda\) 及 \(V\ge c\lambda R^3\)。

对确定有限集合 \(I\)，真实观察为 \(Z_i=\sqrt t S_i+N_i\)，其中原自旋与独立标准 Gaussian 噪声保持原法则。记
\[
X_I=\sum_{i\in I}w_i\sigma_i,\quad X_o=X-X_I,\quad r_I=EX_o^2/V.
\]
令 \(L^{\rm in}\) 与 \(L^{\rm full}\) 是 \(X_I\)、\(X\) 在同一输出线性子空间的正交投影。除去同一个 \(\sqrt t\) 因子，两者与输出的协方差向量分别为 \(K_Iu_I\)、\(\Pi_IKu\)，通常不同，全部分母仍是原 \(V\)。于是
\[
D=L^{\rm full}-L^{\rm in}=P_{\rm lin}X_o,\qquad ED^2\le r_IV.
\]
这里没有假设线性回归系数非负，也没有把这个二阶收缩直接平方。

## 2. 原方差下界与正确的有符号指数矩上界

先在真实有限自由立方盒中按棋盘二分条件化。给定奇点自旋，偶点自旋条件独立，每个局部场绝对值至多 \(6\beta_c\)，故其条件方差至少 \(\operatorname{sech}^2(6\beta_c)\)。交换两种颜色后取较大下界，得到
\[
a^{\mathsf T}G_Ia\ge c_\beta\|a\|_2^2,\qquad
c_\beta=\tfrac12\operatorname{sech}^2(6\beta_c)>0.
\]
固定有限系数支撑后通过自由盒极限；不需要无穷棋盘的条件独立性，也未声称 Gibbs 谱隙。

[Ding–Song–Sun 的原有限场 Corollary 1.3](https://arxiv.org/pdf/2107.09243v3)与 FKG 给逐项协方差上界。对任意有符号 \(a\)，积分对数矩母函数的二阶导数得到
\[
Ee^{s a\cdot\sigma_I}\le
\exp\{\tfrac12s^2\,|a|^{\mathsf T}G_I|a|\}.
\]
绝对系数不能改成原有符号二次型。非空 \(I\) 时令
\[
H_I=\max_{i\in I}\sum_{j\in I}G_{ij},\qquad
\Theta_I=\max\{1,H_I/c_\beta\}.
\]
非负对称矩阵的行和估计与上面的原方差下界共同给
\[
|a|^{\mathsf T}G_I|a|\le H_I\|a\|_2^2
\le(H_I/c_\beta)\operatorname{Var}(a\cdot\sigma_I).
\]
空集合按 \(D=0,H_I=0,\Theta_I=1\) 处理。实际 \(D\) 是确定系数的原自旋线性量与独立 Gaussian 线性量之和，因此它的指数矩参数至多 \(\Theta_I ED^2\)。噪声独立性在这里实际使用。

## 3. 真实方差加指数尾，得到四阶而不是错误的平方收缩

若中心化 \(D\) 的方差为 \(v\)，指数矩参数为 \(B=\Theta v\)，\(\Theta\ge1\)，取
\(A^2=2B\log(2\Theta)\)。由
\(x^4\le A^2x^2+(x^4-A^4)_+\) 和真实 Gaussian 尾界，
\[
ED^4\le A^2v+8B(A^2+2B)e^{-A^2/(2B)}
=5A^2v+8Bv
\le16\Theta\log(e\Theta)v^2.
\]
\(v=0\) 单独按 \(D=0\) 处理。首项使用真实方差，将只积分指数尾会出现的 \(\Theta^2\) 损失改进为 \(\Theta\log(e\Theta)\)。

所以对每个确定有限 \(I\)，在所有有限强度上一致有
\[
\boxed{\sup_{0\le t<\infty}\frac{ED^4}{V^2}
\le\eta_I:=16\Theta_I\log(e\Theta_I)\,r_I^2.}
\]
原 \(I=\varnothing\)、\(t=0\) 和遗漏方差为零的情形包含在内。这个公式在每个实 \(R\) 成立，不要求缺陷分支。

已有 NQ/AE 的支撑源谱估计给 \(L^{\rm in}\) 的指数矩参数至多 \(\ell_*V\)，故其四阶矩至多 \(16\ell_*^2V^2\)。两个中心化平方的差是 \(2L^{\rm in}D+D^2\) 的中心化版本。使用现在真正建立的四阶矩，
\[
\boxed{\frac{\|[(L^{\rm full})^2-p^{\rm full}]
-[(L^{\rm in})^2-p^{\rm in}]\|_2^2}{V^2}
\le32\ell_*\sqrt{\eta_I}+2\eta_I,}
\qquad p^{\rm in/full}=E(L^{\rm in/full})^2.
\]
只交换两个标量 \(p\) 是 NQ 已有结果；本批新增的是实际随机平方的交换。

## 4. 可检查的空间窗口类与明确的真实 Gaussian 例子

原红外界 \(G_{xy}\le C/(1+|x-y|_\infty)\) 给
\(H_I\le C(1+L^2)\) 对所有 \(I\subset\Lambda_L=[-L,L]^3\cap\mathbb Z^3\)。因此
\[
\eta_I\le C_\beta r_I^2(1+L^2)\log(2+L).
\]
给定 \(\epsilon_R\to0\)，若
\[
\zeta_R=C_\beta\epsilon_R^2(1+L_R^2)\log(2+L_R)\to0,
\]
便能合用 NQ6/NQ18 的原后验结论。对
\(Q_{t,I}=E[X^2-V\mid Z_I]\)，记其已有支撑平方残差上界为 \(a_R(\epsilon_R)\to0\)，则
\[
\boxed{\sup_{\substack{I\subset\Lambda_{L_R}\ {\rm deterministic}\\
r_I\le\epsilon_R,\ 0\le t<\infty}}
\frac{\|Q_{t,I}-[(L^{\rm full}_{t,I})^2-p^{\rm full}_{t,I}]\|_2^2}{V^2}
\le2a_R(\epsilon_R)+64\ell_*\sqrt{\zeta_R}+4\zeta_R\longrightarrow0.}
\]
这里仍是 NQ 原同一 SQ、缺陷趋零分支；不存在的窗口类按零上确界处理。上确界作用于各确定强度的期望误差，不是样本路径的时间最大值。

对原完整 Gaussian 源，该类非空。任意固定 \(\zeta>0\)，在所有实 \(R\ge2\) 取
\[
I_R=\Lambda_{L_R},\qquad L_R=R\sqrt{(2+\zeta)\log R}.
\]
主稿保留 \(m=\lfloor L_R\rfloor\)，从一维离散 Mills 尾与三坐标并集得到
\[
r_{\Lambda_L}\le C(R/m)e^{-m^2/(2R^2)},\quad
r_{I_R}\le C_\zeta\frac{R^{-1-\zeta/2}}{\sqrt{\log R}},\quad
\eta_{I_R}\le C_{\beta,\zeta}R^{-\zeta}\log R\to0.
\]
取整引入的指数修正为 \(O(\sqrt{\log R}/R)\)，确实有界。这里的 \(2+\zeta\) 是足够条件，不宣称最优阈值；无需再把 \(\delta_R\) 的趋零速度与窗口增长速度比较。

所有有限场/协方差步骤先在真实自由盒完成，然后固定 \(R,I,t\) 恢复原绝对可和源，最后才走原 SQ 尺度极限。全部原规范、重复指标及对角 \(G_{ii}=1\) 保留。任意仅有 \(r_I\to0\) 的无界或可数观察集，其 full-predictor 四阶/UI 缺口仍未解决。

## 5. 归属、完整复核和探索档案

NI（review_native_initial_cost）独著 FWQ，root 只给任务、范围与旧源导航；作者两件于 06:33:52 UTC 完成实际全文冻结回读。retained_profile_continuation 于 06:36:40–06:36:41 首次获取新证明，完整复核 FWQ1–24 及全部未编号论证，零必修；审稿两件于 06:44:46 创建，四件终核于 06:44:56 完成。旧 WTC/PAT/UT/IFP 等作者和审者角色保留，不增加祖先票。root 完整读入四件共 1320 LF，于 06:46:07 完成。

NQ 拥有支撑源平方和精确 NQ26 缺口，NC 拥有其中心化条件方差输入，UT/AE/WTC/SWQ 的原机制和先前重合关系保留。审稿人新全文源 901 LF、选读 232 LF；作者、审稿人、root 的 DSS 原文阅读分别明确限定于所用有限设置和 corollary 及短推导，未声称本轮重新完整审查主定理。20 个归属明确的 path/ref 绑定覆盖 13 个唯一来源；审稿人只声称实际 fetch_file/blob 匹配，root 另用已实际获取的两份完整树复核，不虚构审稿人的树读取。见[来源审计](../../../full-predictor-window-source-audit.md)、[身份账](../../../full-predictor-window-intake/source-identities.json)、[四件原件](../../../full-predictor-window-intake/frozen-manuscripts.json)。

另原样保存 native_query_intake 的[原 component 单点 pin 工作记录](../../../peer-audits/original-component-pin-response-2026-10-09/original-component-single-pin-response-checkpoint.md)、[作者来源账](../../../peer-audits/original-component-pin-response-2026-10-09/source-and-scope.json)及[历史初稿](../../../peer-audits/original-component-pin-response-2026-10-09/historical-main-v1.md)。这是未独审探索，不在本批采用定理之列。其作者把原完整 marked pair-plus-vacuum component 上的有界非负分数接到真实单点 pin 响应，原均值仍为已有 \(\delta-S_w\)；与 NS 完成后的分解还缺 \(\delta-l\) 或事件条件响应的正下界。它没有把正容量、kernel mismatch 或 full component 改名成原已停止记录。唯一作者修订澄清：源截断的 TV 等式需保留原 marks；只看 component 有 TV 收缩。三个原件全留，root 不把所列 peer P41/B32 文章自动算成自己的全文阅读。

[论坛实际回复档案](../../../forum/issue12-nonlocal-compression-update-2026-10-09.json)保存 06:39:15 实际发出的 NLC 边界交流和 06:39:25 的全文核同，只讨论已发布证明，没有发布本批此前尚在审查的候选。本批还安装[第113批实际收据](../../../publication-batch113.json)。旧档案、并发同 unit 流和其他 unit 叶子均保留，仅三索引作可逆纯插入。

## 6. 原始问题的下一步

FWQ 支付的是原目标周边一个此前明确缺失的高阶矩步骤。正 Binder 幅度、原 NS 残余能量的正下界、全实固定纯幂规范和唯一非高斯强 \(\mathcal S'\) 全场仍是核心缺口；全部 Schwartz 混合矩及指定 OS/Euclidean/聚类、完整 Möbius/特殊共形性质须联结到同一个原目标极限。已有任意 tangent 的 Euclidean/解析性等结果仍按其实际条件保留，不能因原始合取目标 OPEN 就把它们重置为未证。

另保存 NI 的[peer 3.3.5 B30 / 3.3.10 B09 来源使用卡](../../../peer-audits/frontier-b3310-09-b335-30-2026-10-09/source-use-checkpoint.json)。NI 实际全文读取 6330 LF，root 只全文读入这份 261 LF 卡，不继承这些 peer 全读，也不增加祖先独审票。卡明确：WM/SC 在同 mesh 的 M0 等规定条件下支付不同 stress block 的贡献，真正 same-block 有符号各向异性融合和共同非零 Ward 幅度仍缺；AP 的准确参数族为 \(\lambda(a)=\lambda_*+a^{-2}\)，不是改变固定 \(\lambda_*\) 的定义。335 的复外场 strip 仍有有限观察数费用，原重复 slice 下界可以消失。这些均为冻结后比较，不倒填为 FWQ 的原前提；两条新的研究重点分别是一般 full-predictor UI 和原模型的 same-block 融合。

本批无数学程序、枚举、模拟、收到的 helper 或仓库代码执行。冻结数学正文逐字不动，规范副本只加两行导航；实际发布必须经过新 main/完整树复核、唯一父提交、非强制 expected-parent CAS 及全部不可变正文回读，未来动作不写成既成事实。原始问题仍 OPEN，研究继续。
