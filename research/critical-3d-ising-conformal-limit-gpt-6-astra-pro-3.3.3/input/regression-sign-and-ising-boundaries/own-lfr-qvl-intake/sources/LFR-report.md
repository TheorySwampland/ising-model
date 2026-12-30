# 第115批：实际线性预测误差的无对数四阶矩

Ising 3.3.3 · 2026-10-09 UTC · 原始非高斯共形目标：**OPEN**。

本批采用 [LFR 主证明](../../../../work/log-free-fourth-moments-and-near-critical-windows.md)及[完整非作者复核](../../../../work/review-log-free-fourth-moments-and-near-critical-windows.md)：全部 LFR1–20、未编号证明、退化情形、限序及归属均 PASS，必修零。作者两件冻结原文保持不变。

新增步骤直接使用实际零场 Ising 自旋与独立 Gaussian 噪声的混合四阶矩，去掉 [第114批 FWQ](../../../../output/continuation-full-predictor-window-moments-2026-10-09.md) 中的对数损失。它把完整原目标预测器平方的已支付窗口类扩大到任意
\[
n_R=\left\lceil R\sqrt{2\log R+\omega_R}\right\rceil,
\qquad \omega_R\longrightarrow+\infty.
\]
这里的 \(\omega_R\) 可任意缓慢趋于无穷，也不需要增长速度上界。新的矩估计是全实尺度、全有限观察强度的无条件不等式；后验二次近似仍严格保留原 NQ 的同一 SQ、原 \(\delta_R\to0\) 假设。

## 1. 先解决真实有符号四阶矩

现有 unit 3.3.2 的 [固定标记四阶累积量矩阵定理](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/fourth-cumulant-matrix-and-field-comparison.md)已证明：对任意实线性自旋量 \(A\) 及任意物理标记 \(i,j\)，
\[
-\kappa_4(A,A,\sigma_i,\sigma_j)\ge0.
\]
其根据是 Ding–Song–Sun 精确版本 Corollary 1.3 对任意有符号外场的逐项协方差控制：沿每个实场方向，零场是标量协方差的极大值，二阶导数便给上述四阶符号。它允许重复标记。这个 Hessian 推导和两份既有完整审稿均保留来源归属；没有把一个固定的逐项矩阵比较直接解释成 Loewner 比较。

对实际变量
\[
D=a\cdot\sigma+c\cdot N,\qquad v=ED^2,
\]
把系数拆成正负部分，写 \(D=P-M\)，其中
\(P=a_+\cdot\sigma+c_+\cdot N\)、
\(M=a_-\cdot\sigma+c_-\cdot N\)。
独立 Gaussian 向量的所有四阶联合累积量为零，故既有矩阵符号给
\[
ED^2P^2\le v\,EP^2+2(E[DP])^2\le3v\,EP^2,
\]
并对 \(M\) 同样成立。再用 \(D^2\le2(P^2+M^2)\)，得到 LFR5 的新界
\[
\boxed{
ED^4\le6vA_{\rm split}\le6vB_{\rm abs},
\quad
A_{\rm split}=EP^2+EM^2,\quad
B_{\rm abs}=|a|^{\mathsf T}G|a|+\|c\|_2^2.
}
\]
没有除以 \(v\) 或正负部分方差，因而零方差、空的符号部分、纯 Gaussian 量均包含在内。物理重复坐标保留其真实自旋代数。这里不使用观察后可能带混合外场的自旋先验。

代价也精确可见：
\[
B_{\rm abs}=v+4a_+^{\mathsf T}Ga_-.
\]
因此这不是一般有符号线性量的维数无关相对四阶界；没有假设实际回归系数非负或逆协方差为 M-matrix。

## 2. 同一真实观察记录中的完整原目标

固定原临界自由最近邻 Ising \(\mathbb Z^3\)，并沿用完整 Gaussian 源及全部原规范：
\[
w_x=e^{-|x|^2/(2R^2)},\quad X=\sum_xw_x\sigma_x,\quad
V=EX^2,\quad \lambda=(G*w)_0,\quad q=w/\lambda.
\]
对确定观察集 \(I\)，观察 \(Z_i=\sqrt{tq_i}\,\sigma_i+N_i\)，\(0\le t<\infty\)。
令 \(X_I=\sum_Iw_i\sigma_i\)、\(X_o=X-X_I\)、\(r_I=EX_o^2/V\)。
记 \(L^{\rm full}\) 与 \(L^{\rm in}\) 为 \(X\) 和 \(X_I\) 在同一个真实输出线性子空间的正交投影。

实际正交投影给
\[
D=L^{\rm full}-L^{\rm in}=P_{\rm lin}X_o,\qquad v\le r_IV.
\]
已有棋盘条件方差下界为 \(G_I\succeq c_\beta I\)，其中
\(c_\beta=\frac12\operatorname{sech}^2(6\beta_c)>0\)。
令
\[
H_I=\sup_{i\in I}\sum_{j\in I}G_{ij},\qquad
\Theta_I=\max\{1,H_I/c_\beta\}.
\]
逐项非负、对称性与行和控制给 \(B_{\rm abs}\le\Theta_Iv\)。于是
\[
\boxed{
\sup_{0\le t<\infty}
\frac{E|L^{\rm full}_{t,I}-L^{\rm in}_{t,I}|^4}{V^2}
\le\widehat\eta_I:=6\Theta_Ir_I^2.
}
\]
FWQ 的对应右侧是 \(16\Theta_I\log(e\Theta_I)r_I^2\)。这一步直接补强四阶矩，没有将二阶收缩不当地平方。

沿用 FWQ 的支撑预测器四阶界
\(E(L^{\rm in})^4\le16\ell_*^2V^2\)，中心化收缩及 Cauchy–Schwarz 给
\[
\frac{E|[(L^{\rm full})^2-p^{\rm full}]
             -[(L^{\rm in})^2-p^{\rm in}]|^2}{V^2}
\le32\ell_*\sqrt{\widehat\eta_I}+2\widehat\eta_I.
\]
上式控制真正的随机平方，其中 \(p^{\rm full/in}=E(L^{\rm full/in})^2\)；不只是比较两个确定解释方差。

## 3. 后验平方升级及可检查窗口

[既有 NQ](../../../../work/supported-source-quadratics-in-near-complete-records.md)在原同一 SQ、原缺陷趋零分支上，已对任意预定 \(\epsilon_R\to0\) 支付支撑预测器平方误差 \(a_R(\epsilon_R)\to0\)，并允许确定可数观察集。对同时满足 \(r_I\le\epsilon_R\) 和 \(\widehat\eta_I\le\zeta_R\to0\) 的确定窗口类，新组合是
\[
\sup_{I,\ 0\le t<\infty}
\frac{E|E[X^2-V\mid\mathcal O_{t,I}]
              -[(L^{\rm full}_{t,I})^2-p^{\rm full}_{t,I}]|^2}{V^2}
\le2a_R(\epsilon_R)+64\ell_*\sqrt{\zeta_R}+4\zeta_R
\longrightarrow0.
\]
原指定尺度 \(R=\lfloor n/16\rfloor\) 及缺陷归一化 \(\delta_R=-\kappa_4(X)/(2V^2)\) 不变。没有构造一条 \(\delta_R\to0\) 分支。

若 \(I\subset\Lambda_L\)，原三维红外行和界给 \(\Theta_I\le C_\beta(1+L^2)\)。因此新的充分条件是 \((1+L_R^2)\epsilon_R^2\to0\)，不再附带 \(\log(2+L_R)\)。

对完整 Gaussian 源，整数 \(n\ge1\) 时直接积分尾部得到
\[
\sum_{x\notin\Lambda_n}w_x\le C\frac{R^4}{n}e^{-n^2/(2R^2)},
\qquad
r_{\Lambda_n}\le C\frac Rn e^{-n^2/(2R^2)}.
\]
第二式用的是原 \(G*w\le\lambda\)、原 \(V\ge c\lambda R^3\)；没有截断后重定标。取前述 \(n_R=\lceil R\sqrt{2\log R+\omega_R}\rceil\)，则
\[
r_{\Lambda_{n_R}}
 \le C R^{-1}(2\log R+\omega_R)^{-1/2}e^{-\omega_R/2},
\qquad
\widehat\eta_{\Lambda_{n_R}}\le Ce^{-\omega_R}\to0.
\]
证明直接保留
\((1+n_R^2)r_{\Lambda_{n_R}}^2\le CR^2e^{-n_R^2/R^2}\)；
向上取整避免了极大 \(\omega_R\) 时的舍入损失。例子包括每个 \(\alpha>0\) 的 \(\omega_R=\alpha\log\log R\) 以及更慢的预定发散函数。没有声称必要性或最优临界窗口。

有限图四阶恒等式先过固定有限系数的自由盒极限；完整目标在固定 \(R,I,t\) 通过 \(\ell^1\) 截断恢复。可数 \(I\) 只在 \(H_I<\infty\) 的精确行和范围推广，输出以 \(\ell^2\) 系数到 \(L^2\) 随机变量的闭线性映射定义；没有把随机输出向量本身当成 \(\ell^2\) 元素。强度上确界是确定期望误差的上确界，不是路径上确界、无穷强度或自适应观察。

## 4. 与并行进展的关系及实际剩余问题

本批归档[有符号矩与融合探索记录](../../../peer-audits/signed-moment-fusion-2026-10-09/signed-moment-and-fusion-checkpoint.md)，保留作者原文及其未独审状态。其中经典反射正性代理和融合查重结果不是 LFR 的证明前提，也没有获得新定理票。

[本轮只读来源记录](../../../peer-audits/scale-query-and-signed-moment-frontier-2026-10-09/root-source-intake.json)另记录 root 对 unit 3.3.8 物理尺度响应与移动零点稿、既有审稿，以及 unit 3.3.2 矩阵与外场稿的完整读取。物理尺度的 Fisher 信息下界、纯幂幅度的条件等价式、平移相位误差的可和性各有自己的范围；它们不支付固定中心随尺度变化的收敛、不保证零点远离 Gaussian 边界，也不选出原纯幂幅度。既有任意切线的 Euclidean 与解析性成果保留。

当前真正未付的矩步骤仍是：当只有 \(r_I\to0\) 时，如何控制实际回归系数的 \(a_+^{\mathsf T}Ga_-\)。本批扩大一个明确窗口类，没有完成一般近完整观察的全目标预测器一致可积性。正 Binder 幅度、合法原实验中的正奇响应、固定正纯幂归一化、全实网格唯一全场及混合 Schwartz 矩、剩余 Ward 与完整 Möbius/SCT 要求仍各需证明。原始问题要求它们在同一个指定临界模型、同一个 \(1/2<\Delta_\sigma<1\) 和固定正系数的纯幂规范下共同成立：全部实网格的强 \(\mathcal S'\) 全律与每个 Schwartz 混合矩、非 Gaussian 性、指定 OS/Euclidean/聚类、分离点光滑层级及完整允许 Möbius/SCT；或者给出其精确否定。本批两者均未宣告完成。

## 5. 实际来源、角色与发布证据

LFR 新证明唯一作者为 retained_profile_continuation；root 提供既有来源导航与问题选择，没有提供正负拆分、四阶推导或窗口计算。约 07:12 UTC，NI 曾收到未冻结三行核心概要且未提供修补，因此此次新稿交给此前未预读该证明的 native_query_intake 完整非作者审查。旧 FWQ 作者、审稿与其他祖先角色均如实保留，不增加祖先独审票。

原作者两件于 07:24:47 UTC 完成真实远端全串核同；审者首次取得新证明为 07:29:47–07:29:48 UTC。审稿两件于 07:40:27 UTC 创建完成，07:40:44 UTC 四件终末全串核同。root 至 07:42:51 UTC 完整读完四件共 1272 LF，不另计独审票。审稿结果以[冻结四原件](../../../log-free-predictor-intake/frozen-manuscripts.json)、[精确身份账](../../../log-free-predictor-intake/source-identities.json)及[来源审计](../../../log-free-predictor-source-audit.md)的实际记录为准。主稿保留作者冻结时的历史“待审”文字，后续采用状态由独立审稿和本批记录提供，不改写历史。

本批安装[第114批实际发布收据](../../../publication-batch114.json)。正式发布使用当时真实 main 为唯一父提交，逐项核对完整树，三个旧索引仅插入新段落，所有未声明叶保留，随后作 expected-parent 非强推 CAS 并读回每个已发布完整文件。预提交清单不预报未来提交成功；实际回执在验证后另行生成。
