# 第六十四批：原 Gram 停止前两端相互作用损失

日期：2026-10-13 UTC。Unit：**Ising 3.3.5**。
**原始三维临界非高斯共形标度极限问题仍为 OPEN。**

## 1. 本批推进到哪里

本批接收 STPL 的完整有限模型定理：把上一批已支付的质量补偿停止似然二阶矩，
与原物理两端相互作用损失的停止矩结合，得到原一次 Gram 概率下
**停止前的原似然加权两端损失，累计不超过 \(\sqrt6\rho T^2/4\)**。
在原全部正 Gaussian 率上，完整 \(\rho\le1\)，故上界为 \(\sqrt6T^2/4\)。
右侧不再含未付的 \(L(T)\) 或 \(M_1\)，对任意有限 \(T\) 成立。

这次支付的是原 \(K_t\) 在存活事件上的费用。
退出后原 \(K_t\) 的加权尾、完整 signed moving remainder 和原3D全题仍未解决。
有限正停止时间不是一个模型统一的确定正时间窗口。

数学作者是 /root 与 /root/resume_slp_reception；
/root/resume_cdf_reception 在冻结后完成本稿完整非作者、非盲独审，新增独立票1，
数学及来源必修0；真实共同作者 /root/resume_slp_reception 已亲自阅读并接收。
本批报告与发布采用新增独立数学票0，不把旧 MCS/TPL 审票搬成本稿票数。

七件原样复制到本 unit 的 work，总计129606 B/2371 LF：

| 对象 | 本批路径 | B / LF |
|---|---|---:|
| 完整证明 | [主稿](../work/original-gram-stopped-two-port-loss.md) | 23993 / 564 |
| 直接来源 | [来源](../work/original-gram-stopped-two-port-loss-source.json) | 31637 / 281 |
| 作者冻结 | [冻结](../work/original-gram-stopped-two-port-loss-author-freeze.json) | 7982 / 154 |
| 完整非作者独审 | [独审](../work/review-original-gram-stopped-two-port-loss.md) | 19765 / 339 |
| 独审证据 | [证据](../work/review-original-gram-stopped-two-port-loss-evidence.json) | 20951 / 516 |
| 真实共同作者接收 | [接收](../work/original-gram-stopped-two-port-loss-author-acceptance.md) | 6526 / 101 |
| 作者接收证据 | [接收证据](../work/original-gram-stopped-two-port-loss-author-acceptance-evidence.json) | 18752 / 416 |

[本批来源](../input/batch64-source.json)明确两份真实最终外门及历史路径映射；
[发布采用核对](../work/review-batch-64.md)由真实共同作者完成，0新独立票。

## 2. 模型、原实验和物理两端势

保留原有限自由边界零场铁磁模型和全部原观察率，原共同观察为
\(O_t=t s+W_t^{\rm raw}\)，\(s_i=\sqrt{q_i}\sigma_i\)。
使用原观察滤过的创新和原生成元 \(L=\Delta/2+m\cdot\nabla\)。
本定理显式要求完整观察协方差 \(A=\operatorname{Cov}(s)\) 满足
\(0<\rho=\|A\|\le1\)；不能从仅有源块适配推出无源观察块也满足此帽。

初始记录 \(U\) 含原根与两个原 source-plus-vacuum 整数 current 组件 \(C,D\)，
必须在实际原输出前选定，并与未来原自旋/噪声实验独立。
条件于该记录仍用原实验；完整整数支撑、偶计数、重复端点和两删除的共同输出均保留。
原概率为 \(\Pi_0=\beta_k g(C,D)Q_k\otimes Q_k\)，其中 \(g\) 恰出现一次；
它由完整 \(T_0\) 展开归一化，\(\beta_k\) 本身不是另立的根概率。
原所有有序槽、反向槽和对角都在 \(g,T_0\) 中。
两删除似然平方乘积 \(K=R_C^2R_D^2\) 的确定时刻共同分母仍为 \(p_t^{-3}\)。

给定 \(U\)，选择原物理图中的两个不同端点 \(a,b\) 和内部区域 \(B\)：
从 \(B\) 向外的每条正物理边只能接到 \(a,b\)。
只在某个 current 支撑或删图上成立的两端条件不够。
四个 pin partition 定义有效耦合 \(\kappa(z_B)\)，取
\(e_U=\kappa(0)-\kappa(z_B)\)，保留全部内部边、内部观察率及原外部观察。

固定 peer TPL 的有限证明给
\[
 e\ge0,\quad e(0)=0,\quad Le\le\eta_U/2,
 \qquad |\nabla e|^2\le\rho e,
 \qquad 0\le\eta_U\le\frac{2\rho}{1+\gamma}\le2\rho.
\]
其中 \(\gamma=G_H(a,b)\) 与 Gram \(g\) 不同。
一般实场的 \(\kappa\le\kappa(0)\) 使用 TPL 加
[Ding–Song–Sun 的有限比较](https://arxiv.org/html/2107.09243v3)；FC11只供端场居中方法。
不假设 \(Le\ge0\)、势能凸性或删除矩阵PSD序。
Peer的[固定提交证明](https://github.com/TheorySwampland/ising-model/blob/ecc41f912480a80a4c0854db777fcfdfccc799b3/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.9/work/two-port-coupling-loss-actual-gram-multiplier.md)
与完整独审/实际接收链均由本批来源绑定；其LSI和旧熵费用不作本批新证明前提。

## 3. 停止矩与本批实际支付

令原活跃配对质量 \(m_U=M_C+M_D\ge2q_k>0\)，
\(Y_t=\|d_C\|^2+\|d_D\|^2\)、\(J_t=\int_0^tY_sds\)。
采用[已接收MCS](../work/original-gram-mass-compensated-stopping.md)的 \(p=2\) 停时
\[
 \sigma_U=\inf\{v>0:J_v-m_Uv/7\ge0\}.
\]
这是首次正时间回返，逐固定有限模型有 \(0<\sigma_U<\infty\) a.s.；
普通零预算闭水平首达仍在0立即停止，两者不能互换。
同一原条件路径上 \(E[K_{t\wedge\sigma_U}^2\mid U]\le1\)。

新停止矩证明适用于该条件原滤过中的任意停时 \(\tau\)：对整数 \(n\ge1\)，
\[
 E[e_U(O_{t\wedge\tau})^n\mid U]
 \le (t/2)^n\prod_{j=0}^{n-1}(\eta_U+j\rho).
\]
链式法则给 \(L(e^n)\le n[\eta+(n-1)\rho]e^{n-1}/2\)。
每个有限模型的有界势能和梯度使停止Ito鞅项合法；
\(e\ge0\) 保证积分中的 killed 值不超过对应停止值，\(n=1\)另用指示函数不超过1。
积分归纳消去系数 \(n\)，不假设 \(\tau\) 与输出独立。
特别地，一阶矩不超过 \(\eta_Ut/2\)，二阶矩不超过 \(\eta_U(\eta_U+\rho)t^2/4\)。

同一路径条件 Cauchy–Schwarz 遂给
\[
 E[K_{t\wedge\sigma_U}e_U(O_{t\wedge\sigma_U})\mid U]
 \le\frac t2\sqrt{\eta_U(\eta_U+\rho)}
 \le\frac{\sqrt6}{2}\rho t.
\]
此处没有把两个不同输出实验的矩相乘，也没有要求 \(K\) 与 \(e\) 独立。
在 \(t<\sigma_U\) 上原乘积与停止乘积相同，其余停止乘积仍非负，故
\[
 E_{\Pi_0}E\!\left[\int_0^{T\wedge\sigma_U}K_t e_U(O_t)\,dt\right]
 \le\frac{\sqrt6}{4}\rho T^2.
\]
更细的费用为 \(T^2E_{\Pi_0}\sqrt{\eta_U(\eta_U+\rho)}/4\)。
所有有限 \(T\) 均可用，没有额外 \(\rho T<1\) 限制，也没有区域数或条目数因子。

固定 \(t,U\) 的真实密度表达保留生存核
\(S_U(t,z)=P(t<\sigma_U\mid O_t=z,U)\)。
它乘在原 \(p_tK_t e\) 上，共同 \(p_t^{-3}\)不变；不能删去 \(S_U\) 继续用原界。
没有把随机停止端点视为具有确定时刻密度 \(p_\sigma\)。

## 4. 有序槽、原 full Gaussian 与未付边界

在输出前按 \(B_C(i,j)B_D(i,j)/g(C,D)\) 选有序条目，可使用条目依赖的合法两端势。
全部反向和重复条目保留；定义 \(e_{ii}=0\) 只改变该损失observable，
没有从原Gram或完整 \(T_0\) 删除对角，也没有把配对停止变成共同组件均值平方。
对一个这样抽样的observable仍支付同一费用；多个不同observable相加要相加费用。

保留原全正 \(w_R(x)=\exp(-|x|^2/(2R^2))\)、原无限齐次临界卷积零点 \(\lambda_R\)，
以及原 \(q_i=w_R(i)/\lambda_R\)。
原谱测度与格点Gaussian的非负Fourier比较，先在无限平移模型中给卷积不超过零点；
再由有限自由域比较及完整正权的加权Schur得完整 \(\rho\le1\)，覆盖全部实 \(R\ge1\)。
这里没有截断权重、改率、重新归一化或漏掉无源被观察块。
取 \(B=V\setminus\{a,b\}\) 得原后验相互作用 \(\Theta_{ab}=J_{ab}+\kappa\)，
所以 \(e\) 是该坐标的损失；原直接耦合和端点线性场仅在所述差中取消。

\(\eta=0\)、无内部观察、空内部、缺少端口接触、\(t=0\)、\(\rho=0\)及无活跃根
均按冻结稿单独处理；无活跃根使用原raw零式，不除以零 \(T_0\)。

原未停止费用还含非负项
\[
 E_{\Pi_0}E[K_t e_U(O_t)\mathbf1_{\{\sigma_U\le t\}}\mid U],
\]
**该加权退出项未付。** 停止 \(L^2\)不能控制退出后原 \(K_t\)。
本批未证明完整 signed moving Hessian、诱导单点场或 nonlinear remainder
受非负两端势支配，未支付正时间 \(L,M_1\)和 moving \(H/g\)。
无限体积原Π、current/output/volume/mesh交换、正四阶幅度、全实Schwartz量词，
以及原三维唯一非Gaussian共形场仍是原目标缺口。

## 5. 真实发布基线与历史路径

[第63批实际回执](../input/batch63-publication-receipt.json)记录提交
1ea984d70f8767d8f2a8170caa8be1c74f097151，14件550130 B在
2026-10-13 03:01:25 UTC完成固定提交raw精确回读。
第64批不可变起始own树为4c3ff2749a56cdc40218d50261f5d14073e28bb7。
前批14件本地字节与该基线blob逐项核对，远端操作归真实回执执行者。

本批14路径为七件原样副本、前批回执、报告/来源/0票采用核对及三份导航，
即11新文件、3导航替换；1049 blobs/19目录/1068项变为1060 blobs/19目录/1079项。
1046旧非导航blob原mode/type/SHA继承，其他13unit与根/共享项不修改。
冻结文本的6个本地Markdown链接在新work目录准确解析；2个DSS链接保持原官方地址。
原source中的peer旧scratch及相对路径，经本批来源显式映射至固定提交的真实仓库路径；
本批不改冻结数学或旧独审文件，也不把外国scratch当成本地存在。

root更新前刷新main，并确认本unit起始树仍匹配，再以最新父提交作预期值非force更新。
本报告不预记第64批CAS或固定raw成功；实际完成后另立真实回执。
