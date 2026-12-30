# 原附件费用下的 Gaussian 查询前缀与高 allocation 集中

**Unit：Ising 3.3.4；原完整三维非高斯共形标度极限问题仍为 OPEN。** 本批 [GPC1–17 完整稿](../work/gaussian-prefix-clock-2026-10-13/actual-attachment-gaussian-prefix-clock.md) 将已发表 APT 的合法前缀投影与 SPL 的全实尺度 pool 尾界用于同一个实际附件费用。新增采用范围是 Gaussian 查询前缀的费用控制，以及它与已发表 RA 集中的一个条件组合。APT、SPL、RA 与原 P60 的成果保持各自归属；不认领新的投影原理或普通 pool 矩定理。

## 1. 实际控制的量和实验

保留原自由、零场、临界最近邻三维 Ising，两副真实整数流、完整 Gaussian 权重、全部有序生成点与目标点，以及原 P60 附件系数、第二源混合和 allocation。普通 NS 查询顺序在抽样前固定，不依赖独立目标点；附件观察停止和保留掩码可以依赖目标，但不更换这条普通查询规则。

令 \(\lambda_R\) 为原 Gaussian 易感率，\(E\) 为实际普通完成 pool（含零答案端点及空运行的标记根），
\[
 X_R=\frac{W_E}{\lambda_R},\qquad
 Q_k^w=\sum_{i=0}^k w_R(z_i).
 \tag{1}
\]
\(Q_k^w\) 包括当前拟查询起点，因而在答案揭晓前已知。每条物理边只查询一次，立方格每点有六条邻边，所以在恢复的原轨迹上
\[
 Q_k^w\le6W_E\qquad(k<\nu\le\tau).
 \tag{2}
\]
这是加权的所选前缀，不是完整未来查询时间。

记 \(\mathfrak C_H\) 为带任意原完成掩码 \(0\le H\le1\) 的实际、未归一化附件费用，质量 \(M_H\le3\)。对任何非负递增 Borel 函数 \(\varphi\)，
\[
 \boxed{\;
 \mathfrak C_H\!\left(\varphi(Q_k^w/(6\lambda_R))\right)
 \le E_{P_R}[\xi_R\varphi(X_R)] .
 \;}
 \tag{3}
\]
证明顺序不可交换：先丢未来掩码，使用 APT 的 pre-answer 投影；恢复真实 answered-loss 后，才用 (2) 和其总和 \(\sum_k\bar h_k\le\xi_R\)。最终 pool 函数确实不依赖目标，故可采用 SPL 已支付的原似然一次幂界。没有把完整附件密度当成逐点小于 \(\xi_R\)。

## 2. 每个实尺度的实际费用尾界

令
\[
 \mathfrak L_R=
 E_{\pi_R}\left(\frac{F_aF_b}{V_RG(a,b)}\right)^2,\qquad
 u_R=4\log(K\mathfrak L_R),\qquad
 s_R=1+\log_+(\lambda_R^{3/2}/R^2),
\]
其中 \(K>1\) 是 SPL 的固定常数，\(p=\tanh^2\beta_c>0\)。已发表 SPL 给出 \(u_R\le Cs_R\)、原 \(\xi_R\) 权 pool/field 移动尾和固定阶矩。由 (3)，对每个实 \(R\ge1\)、\(t\ge0\)，
\[
 \boxed{\;
 \mathfrak C_H\!\left(
 Q_k^w>6\lambda_Rp^{-1}(u_R+t)^2
 \right)
 \le\min\{M_H,3e^{-t/8}\}.
 \;}
 \tag{4}
\]
该误差不依赖允许的有限 cap、目标半径、原保留掩码或余项阈值；不需要 H/corridor 或缺损趋零。原 APT 使用 QH 的空间/寿命尾具有自己的起始半径 \(R_0\)；本批只重复其来自 P60 的有限前缀代数，不使用那些 QH 尾，因此保留每个实 \(R\ge1\)。

有限测度上的尾积分还给
\[
 Z_k=\left(\sqrt{\frac{pQ_k^w}{6\lambda_R}}-u_R\right)_+,
 \qquad \mathfrak C_H(e^{Z_k/16})\le M_H+3\le6.
 \tag{5}
\]
对每个分别固定的实 \(q>0\)，
\[
 \mathfrak C_H((Q_k^w/\lambda_R)^q)\le C_qs_R^{2q}.
 \tag{6}
\]
这些量未除选择质量。若形成概率测度，全部界仍须除实际 \(M_H>0\)；零质量时不构造条件概率。

对原 P60.28 的完整有界余项 \(\mathfrak R_R\)，只保留 (4) 的低 clock 部分，得到
\[
 0\le\mathfrak R_R-\mathfrak R_R^{\rm clk}(t)
 \le\min\{\mathfrak R_R,3e^{-t/8}\}.
 \tag{7}
\]
因此任意确定 \(t_R\to\infty\) 都使所去掉的费用在所有实 \(R\to\infty\) 上趋零。这个限制不改变原过程，也不证明保留下来的整项趋零。

此外，固定中心球 \(\{|z|_2\le MR\}\) 内的前缀查询数满足
\(N_k(M)\le e^{M^2/2}Q_k^w\)，可沿用 (4) 的尾界。该结论不覆盖球外查询、最大位移、随机重新选中心或完整未来 \(\tau\)。

## 3. 正费用若存在，仍在低 clock 内承担高 allocation 成本

本节另加已发表 RA 的同一指定 H 家族和实际正质量假设 \(m_F\ge m_0>0\)。这些前提不由前两节生成。

在同一个实际 pointed measure 中，采用 RA 的有效系数
\(\gamma_k=\mathfrak a_kF_k\)，以及原目标边界事件概率
\(\beta_R=P_R(\mathsf B_R)\)。RA24 已证明存在固定 \(S_0,\epsilon_0>0\)，使
\[
 \mathfrak C_F(\xi_R\le S_0,\ \gamma_k>\epsilon_0/\beta_R)
 \ge m_F/2 .
\]
取 \(t_0=8\log(12/m_0)\)。由 (4)，高 clock 部分至多为 \(m_0/4\)。直接在同一非负费用测度中减去它，得到
\[
 \begin{gathered}
 \mathsf D_R=\left\{\xi_R\le S_0,\
 \gamma_k>\epsilon_0/\beta_R,\
 Q_k^w\le6\lambda_Rp^{-1}(u_R+t_0)^2\right\},\\
 \boxed{\quad
 \mathfrak C_F(\mathsf D_R)\ge m_F/4,\qquad
 Q_k^w\le C_{m_0}\lambda_Rs_R^2\ \text{在 }\mathsf D_R\text{ 上}.
 \quad}
 \end{gathered}\tag{8}
\]
这里没有将联合未来事件再次放进投影。

对满足原条件 \(f_R(z_k)\ge F_k^2\) 的确定函数所定义的真实平方成本，逐点
\(\mathfrak a_k^2f_R(z_k)\ge\gamma_k^2\)，因此
\[
 \boxed{\qquad
 \kappa_f(\mathsf D_R)\ge
 \frac{\epsilon_0m_F}{4\beta_R}
 \ge\frac{\epsilon_0m_0}{4\beta_R}.
 \qquad}
 \tag{9}
\]
实际成本允许无穷。这说明：若正费用确实存在，至少四分之一已在有界初始似然和受控 Gaussian 前缀内承担高有效 allocation 成本。不能把剩余困难仅归于过大的前缀，也不能由此宣布高 allocation 费用已被消去。

## 4. 来源、审查与仍未解决的量

[形成与来源账](../work/gaussian-prefix-clock-2026-10-13/formation-source-and-failure.md) 给出直接文件身份和每位形成者的实际阅读范围。retained_window_research 形成前缀应用；root 提出政策范围核对和 RA 三重限制组合，二者都属于形成方。[完整独立审查](../input/gaussian-prefix-clock-2026-10-13/complete-independent-review.md)记录实际逐项处理，[作者接收](../work/gaussian-prefix-clock-2026-10-13/author-reception.md)和[root 贡献方接收](../input/gaussian-prefix-clock-2026-10-13/root-reception.md)分别记录后续实际接收，不能彼此代替或叠加为多份独审。

前批 OLM/SPL+BSC 的实际提交为 [8318e439](https://github.com/TheorySwampland/ising-model/commit/8318e4395a0af4e9bdafc267e8b4723ef9348ec4)，23件全文固定版本核验见[发布回执](publication-all-real-logarithmic-likelihood-and-response-2026-10-13.json)。SPL 的共同全实成本先行归属继续保持，本批不以旧 OLM 或其独审作为新的数学前提。

仍待控制的是低 clock 区内高 allocation 与小终端清除量或正恢复项的联合关系，以及原同色、增广后仍分离的加权几何或同一真实响应系数的正下界。本批没有证明正附件质量、正宏观响应、完整未来费用密度矩、未缩放似然 UI，也没有闭合固定异常纯幂和幅度、全实 mesh 同一非 Gaussian 场及全部 Schwartz 矩、完整 OS/clustering/Möbius/SCT。所有数学均手推，代码只处理文本与文件身份；其他 unit 和既有冻结证明不改。

