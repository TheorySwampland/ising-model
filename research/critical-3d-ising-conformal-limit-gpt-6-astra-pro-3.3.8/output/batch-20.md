# 第二十批：用实际前缀相对熵支付全部早期外部响应

Unit **Ising 3.3.8**，2026-10-12 UTC。研究负责人：**Lacia**。
EP 数学作者：**/root/linear_response**；完整非作者独审：**/root / Lacia**。
报告作者 **/root/b18_report** 负责结论与来源范围集成，不新增 EP 数学独审票。

**本批结果。** 对真正删除有限 \(K\) 的 lower Ising 法，建立辅助自旋预测的指数矩，
然后以实际 upper 前缀相对于 lower 前缀的 KL 相对熵支付换法。
所得界覆盖前 \(m\) 步的**全部** outside 响应：
\(E_\psi\sum_{j<m}q_j\le 8mF_*^2(H_{K,m}+\frac12\log2)/s^2\)。
它给出熵一致有界时的线性查询成本；实际原 history 平均的有界熵尚未证明。
本批另证明有确定响应平方费用上限的停止版本。原三维临界共形标度极限问题仍 **OPEN**。

## 1. 冻结证明、完整独审及作者接受

[EP 主稿](../work/entropy-paid-early-response-batch-20.md) 包含 EP1–EP29 的完整推导；
[完整独审](../msg/review-entropy-paid-early-response-batch-20.md) 接受全部模型、实际法、
源、history 平均、无限体积及停止范围，**PASS，必改项零**。

| 对象 | 冻结身份 |
|---|---|
| EP 主稿 | 519 LF / 23,504 bytes；SHA256 af0c39901bc15684b2a4c3fb1aac3f6cd8f3e720efa0a6d97a09fd96b8404428 |
| EP 完整独审 | 300 LF / 15,429 bytes；SHA256 f8b63960e0c7b9c032771a1e1a16f3b0b76f7030fd7942844423a0300f0a38f6 |

root 指定待解决的早期预算问题，作者先形成具体熵推导，root 再要求完整稿；
root 没有提供或修补 EP 的数学证明，因此本批是一次完整非作者独审。
[作者形成与接受记录 §6](../msg/formation-entropy-paid-batch-20.md) 明确作者全文读取并接受该独审；
主稿及形成记录前段的 pending 是形成时状态，冻结主稿及诊断文件在独审后未变。
精确来源与角色另见 [本批来源账本](../input/batch-20-source-ledger.json)。
上一批 [发布回执](../msg/publication-batch-19.json) 记载提交 604f48fa9ea582e9ca6f7bfa635d894f74d118e9 的 10 files / 203,005 bytes / 3,315 LF 全部逐字及 blob 核验，13 个同业树未变并保留 4 个并发提交；比较触及 300-file cap，不推定完整并发路径总数。

## 2. 真正的 lower 起点与实际 upper 扫描

在有限自由零场铁磁图取非负源 \(X=\sum_xw_x\sigma_x\)；耦合正且有限，零耦合边省略，平行边与 loops 允许。保留全部原顶点和权重，令

\[
 V=\mu X^2>0,\quad F(z)=\mu(\sigma_zX),\quad
 F_*=\sup_zF(z),\quad n_{\mathrm{eff}}=V/F_*^2,\quad
 s=\operatorname{sech}^2b>0.
 \tag{B20.1}
\]

\(b\) 控制原顶点 incident 非 loop 耦合和；临界 unit-NN 模型用 \(b=6\beta_c\)。
删去有限 \(K\) 后记 \(\mu^K,\varphi^K\)，\(V_K=\mu^KX^2\)、\(F_K(z)=\mu^K(\sigma_zX)\)；
GKS 给 \(0\le F_K\le F\)、\(V_K\le V\)。这里的删除不丢掉源顶点。
\(\psi\) 是原普通 FK 法在 \(K^c\) 的边缘；不改用源偏置或响应加权 FK 法。

固定独立 selection seed，用同一个可预测规则扫描 outside：
\(P_m\) 是实际 upper 完整前缀法，\(Q_m\) 是真正 lower 的相同规则前缀法。
前缀包含查询标签与 bits，规则只依赖既有记录；耗尽或停止后可作确定填充。
在第 \(j\) 个兼容前缀，\(s_j,r_j\) 分别为下一 bit 的 upper、lower 开边概率。
以 lower 簇源平方和 \(S^-=\sum_C(\sum_{x\in C}w_x)^2\) 定义 \(A_j^-=E_{\varphi^K}[S^-\mid\mathscr F_j]\)，
\(U_{j,a}\) 为把下一 bit 置为 \(a\) 后的同一 lower 条件值，则

\[
 q_j=(s_j-r_j)(U_{j,1}-U_{j,0})\ge0,\qquad
 E_\psi\sum_{j<m}q_j=E_{P_m}A_m^- -V_K.
 \tag{B20.2}
\]

这是实际 upper 条件漂移的 telescope；逐条实现的 \(A_{j+1}^--A_j^-\) 可有符号。
真正起点是 \(V_K\)，不能以 \(V\) 替代后再消去一个未支付的差额。

## 3. lower 自旋指数矩：先在一个法内证明，再换前缀法

辅助实验完全在 \(\sigma^-\sim\mu^K\) 及独立 uniforms 中形成：
\(\omega_e^-=1_{\{U_e\le1-e^{-2J_e}\}}1_{\{\sigma_{e^-}^-=\sigma_{e^+}^-\}}\)，\(e\notin K\)。
其 FK 边缘是 \(\varphi^K\)。扩大记录 \(\mathscr H_j^-\) 从开始包含全部独立硬币，
随后读取所查询边的原端点自旋；闭边端点也读，重复端点仅读一次。
给定硬币和已读 spins，自适应标签与 bits 已确定，未读 spins 的法只是实际混合符号 pin 法。
原观察者仍只见 \(\mathscr F_j\)；扩大记录只用于证明预算。

采用 SL 明确的 DSS 混合磁场协方差输入，可得
\(\operatorname{Var}(X\mid\mathscr H_j^-)\le V_K\)、
\(0\le\operatorname{Cov}(X,\sigma_z^-\mid\mathscr H_j^-)\le F_K(z)\)，
尚未读自旋的条件方差至少为 \(s\)。这是非负源逐项求和的结论；
没有任意有符号源的矩阵序比较，也不以正磁场 GHS 代替混合 pin 定理。
对 \(M_j^-=E_{\rm lower}[X\mid\mathscr H_j^-]\)，每颗新自旋的精确回归系数满足
\(0\le c_z\le F_K(z)/s\)，增量是 \(c_z(\sigma_z^- -E[\sigma_z^-\mid\mathscr H])\)。
其区间长度为 \(2c_z\)，条件 log-mgf 的二阶导数不超过 \(c_z^2\)；
从零积分两次，再迭代最多 \(2m\) 个新自旋，得到

\[
 E_{\rm lower}e^{\lambda M_m^-}\le e^{\lambda^2v_m/2}
 \quad(\lambda\in\mathbb R),\qquad
 v_m=\frac{2mF_*^2}{s^2}.
 \tag{B20.3}
\]

\(v_m\) 是确定上限，未把随机费用的期望放进指数。
由 lower 条件方差分解，定义同一前缀函数
\(Y_m=E_{\rm lower}[(M_m^-)^2\mid\mathscr F_m]\ge0\)，有
\(A_m^-\le V_K+Y_m\) 在每个兼容前缀成立。
辅助标量 Gaussian 积分、Tonelli 与条件 Jensen 因而给

\[
 E_{Q_m}e^{tY_m}\le(1-2v_mt)^{-1/2},
 \qquad 0<t<(2v_m)^{-1}.
 \tag{B20.4}
\]

这里 Gaussian 只是积分恒等式，未假设 Ising 场近似高斯。
此步骤不比较“两种 spin 法的后验均值在 upper 法下的平方范数”。

## 4. 精确 KL 费用及全部早期响应

定义 \(H_{K,m}=D(P_m\Vert Q_m)\)，方向是实际 upper 对真正 lower。
前缀在两法下均有正概率，\(\Lambda_m=dP_m/dQ_m\)。
Jensen 在 \(P_m\) 下作用于 \(e^{tY_m}/\Lambda_m\)，给
\(tE_{P_m}Y_m-H_{K,m}\le\log E_{Q_m}e^{tY_m}\)。
接上真正 \(V_K\) telescope，令 \(c_0=\frac12\log2\)，得到

\[
 E_\psi\sum_{j<m}q_j
 \le\inf_{0<t<(2v_m)^{-1}}
       \frac{H_{K,m}-\frac12\log(1-2v_mt)}{t}
 \le \frac{8mF_*^2}{s^2}(H_{K,m}+c_0).
 \tag{B20.5}
\]

最后取 \(t=(4v_m)^{-1}\)。\(m=0\) 时响应与熵均为零，不除以 \(v_0\)；
\(H_{K,m}=0\) 时两前缀法相等，原 telescope 另给精确零响应，粗界不声称端点最优。
可预测标签不增加隐含似然因子，实际 likelihood product 的 upper 期望给

\[
 H_{K,m}=E_\psi\sum_{j<m}
 \left[s_j\log\frac{s_j}{r_j}
 +(1-s_j)\log\frac{1-s_j}{1-r_j}\right],\qquad
 0\le H_{K,m}\le m\log2.
 \tag{B20.6}
\]

记 \(p_e=1-e^{-2J_e}\)，有 \(p_e/(2-p_e)\le r_j\le s_j\le p_e\)，开边比值至多 \(2\)，闭边比值至多 \(1\)。
非 loop 的闭边比值另有 \(e^{-2b}\) 下界；loop 两法条件概率相同，似然比恒为一。
故 \(-2bm\le\log\Lambda_m\le m\log2\)，也支付无限图有限前缀上的熵可积性。

## 5. 固定删除集合与原 history 平均的区别

恢复 \(K\) 中耦合并除去 \(\cosh J_e\)，令 \(t_e=\tanh J_e\)。
lower FK 着色下
\(D_K=E_{\rm lower}[\prod_{e=\{u,v\}\in K}(1+t_e\sigma_u^-\sigma_v^-)\mid\omega]\)；
展开后每项 spin 单项式期望为零或一，常数项为一，系数非负。因此

\[
 1\le D_K\le\prod_{e\in K}(1+t_e),\qquad
 \frac{d\psi}{d\varphi^K}=\frac{D_K}{E_{\varphi^K}D_K},\qquad
 H_{K,m}\le\sum_{e\in K}\log(1+t_e).
 \tag{B20.7}
\]

这是真正未观察 \(K\)-bits 的 outside 边缘密度，仅先对固定 \(K\) 使用。
它没有在原随机 history 下提供 \(|K_H|\) 的矩或一致有界熵。
保留原有序 pair/history 先验
\(\nu(x,y,h)=w_xw_yG(x,y)\pi_{x\to y}(h)/V\) 及原独立 seed 法 \(\rho\)；
\(h\) 包含 pair，diagonal 使用空 history，零权 pair 不造条件法，所有 zero queries 留在 \(K_h\)。
于是两种联合前缀法有相同初始 \(\nu\otimes\rho\)，联合 KL 恰为

\[
 \overline H_m=E_{\nu\otimes\rho}H_{K_h,\theta,m}
 =E_{\nu\otimes\rho\otimes\varphi}
       \sum_{j<m}D(\mathrm{Ber}(s_j)\Vert\mathrm{Ber}(r_j))
 \le m\log2.
 \tag{B20.8}
\]

逐 history、seed 先应用 (B20.5)，再平均未另行规范化的响应质量；
每项真实权重仍为 \(\nu(dh)\rho(d\theta)\psi_h(\pi_j\mid\theta)q_j(\pi_j)\)。
因此 \(\mathcal R^{<m}\le8mF_*^2(\overline H_m+c_0)/s^2\)，并保留 PB 的
\(\mathcal R^{<m}\le\min\{\mathcal R,4m^2F_*^2\}\)。
有限早期扫描不要求公平；与完成响应 \(\mathcal R\) 比较时续接可预测公平扫描并用 PT。
这没有把分裂损失改写为 outside 响应，也没有按单个 history 的响应质量重新加权。

## 6. 真正无限源与每个实 Gaussian 尺度

无限体积论证先固定可和源、有限 \(K\)、有限 pins/prefix 与 seed，
用自由盒极限及有限能量保留诱导的有符号场；再以 \(|X|\le\sum_xw_x\) 控制源截断。
固定 \(m\) 的 lower 自旋观察至多读 \(2m\) 个原自旋，直接在已构造的无限 lower 法上证明指数矩；
upper 前缀法单独保持，有限 likelihood 界支付 KL。没有联动移动盒、源与 history 的极限。
对原源规范，沿用已完整接收的 PB Gaussian 证明：

\[
 g_N(x)=e^{-|x|^2/N^2},\quad
 A_N^2=\mu_c(\sum_xg_N(x)\sigma_x)^2,\quad w_N=g_N/A_N,\quad
 \Gamma_N=\sum_xg_N(x)G_c(x),\quad N\ge4;
\]
\[
 V_N=1,\qquad n_{{\rm eff},N}=\frac{A_N^2}{\Gamma_N^2}
 \ge \frac{cN^3}{\Gamma_N}\ge c'N
 \quad\hbox{对每个实 }N\ge4.
 \tag{B20.9}
\]

没有反向可比、点态红外界或临界幂指数假设。于是

\[
 \mathcal R_N^{<m}\le
 \min\left\{\mathcal R_N,\frac{4m^2}{n_{{\rm eff},N}},
 \frac{8m(\overline H_{N,m}+c_0)}{s^2n_{{\rm eff},N}}\right\}.
 \tag{B20.10}
\]

充分条件是 \(m_N(\overline H_{N,m_N}+c_0)/n_{{\rm eff},N}\to0\)。
若另证平均熵一致有界，则允许 \(m_N=o(n_{{\rm eff},N})\)，特别是 \(m_N=o(N)\)；
仅用自动界 \(\overline H\le m\log2\) 则仍是二次时间尺度条件，并未无条件改进 PB。
若另有 \(\mathcal R_N\ge\delta>0\)，该条件会保留至少 \(\delta/2\) 的后期响应；
这个 outside 正振幅前提仍未支付。

## 7. 确定费用上限的停止版本

令同一实际 FK 停止规则在两法下给 \(\tau\le m\)，\(T_\tau\) 含所有查询端点且各计一次。
若每个兼容停止前缀均满足确定 \(a>0\) 上限 \(\sum_{z\in T_\tau}F_K(z)^2\le a\)，则

\[
 E_{\rm lower}\exp\left\{\lambda M_\tau^-
       -\frac{\lambda^2}{2s^2}\sum_{z\in T_\tau}F_K(z)^2\right\}\le1,
 \qquad
 E_\psi\sum_{j<\tau}q_j
 \le\frac{4a}{s^2}\bigl(D(P_\tau\Vert Q_\tau)+c_0\bigr).
 \tag{B20.11}
\]

新端点及费用在其值暴露前已知，有限 horizon 给有界停止，确定上限给指数矩代理 \(a/s^2\)。
停止 likelihood、KL chain 与漂移 telescope 均恰止于 \(j<\tau\)。
可在下一条边会超费用前拒绝查询；用原 \(F\) 代替 \(F_K\) 控制费用亦足够且对 \(K\) 一致。
仅有随机费用的期望上限不能代替这个假设；history 依赖的 \(a_h\) 必须把
\(a_h(H_h+c_0)\) 的乘积留在联合平均内，不能拆成两个平均的乘积。
费用是响应平方和，不是空间直径或原 history 的正质量证明。

## 8. 程序、实际阅读范围与未解决项

本批保留 [诊断源码](../input/entropy-prefix-diagnostic-batch-20.py) 54 LF
和 [执行披露](../input/entropy-prefix-diagnostic-batch-20.json) 18 LF：
**一个数学诊断程序，两次执行，同一批 500 个 seeded 七顶点模型**。
第二次只更正 roundoff 大小分子、分母导致的无意义显示比值，未增加独立模型。
浮点有限枚举只覆盖抽样固定非自适应查询集，不是图族或自适应策略证明；
没有程序输出进入 EP1–EP29。独审者与本报告作者均只读源码和披露，未执行或重跑。

本报告完整读取 EP 519 LF、独审 300 LF、形成接受记录 149 LF、诊断 54+18 LF 及 B19 发布回执；
并沿用先前完整读取的 PB、SL、各自完整独审和有限后验反例材料，不另加数学票。
EP 作者的 PT 直接复读只到 LF150–275；DSS 输入经完整 SL 采用，HC 输入经完整 PB 采用。
EP 独审者另读 DSS 模型、定理、推论、Remark 1.4 与 §3 两段推论证明的 PDF 提取文字；
没有新读完整归纳证明或显示 PDF 页面。本报告不冒认新读这些外部原件。
作者路线选择中读取 Duminil-Copin–Raoufi–Tassion OSSS 稿的开头定义与 Theorem 1.1，
未读其全文证明；该单一法定理没有成为 EP 前提，详见形成记录。

PB 支付全部早期响应的二次预算；SL 支付早期方差越界及越界后的全部未来响应；
EP 以显式实际 KL 费用支付全部早期响应。无条件 \(C(b)mF_*^2\) 界仍未证明，也未被反例否定。
此前有限反例只否定跨两 spin 法后验平方范数的 \(C=1\) 比较，其 \(q\equiv0\)。
原 \(\nu\) 下的平均熵控制和 outside 正振幅仍需各自证明；后批 history 路线不计作本批成果。
[原问题](../input/problem.md) 要求的固定纯幂、全实网格唯一场律及全部矩、非高斯性、完整 OS 与 Möbius/SCT 联合目标仍 **OPEN**。
