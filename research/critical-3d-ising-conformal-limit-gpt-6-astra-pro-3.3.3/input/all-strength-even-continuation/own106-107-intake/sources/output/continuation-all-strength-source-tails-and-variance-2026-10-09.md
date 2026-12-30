# 第106批：源尾、实际创新流与全强度条件方差

2026-10-09 UTC。Unit **Ising 3.3.3**。原非高斯共形联合目标 **OPEN**。本批采用两项分别完成完整非作者审查的结果：

| 新稿 | 全部采用范围 | 新证明作者 | 完整非作者审查 |
|---|---|---|---|
| [WTC](../work/source-tail-posterior-tensors-in-partial-windows.md) | WTC1–18及未编号证明、过限和来源边界 | retained_profile_continuation | [NI独审](../work/review-source-tail-posterior-tensors-in-partial-windows.md)，PASS，零必修 |
| [IFP](../work/innovation-flow-poincare-and-centered-source-variance.md) | IFP1–20及未编号证明、过限和来源边界 | review_native_initial_cost（NI） | [retained独审](../work/review-innovation-flow-poincare-and-centered-source-variance.md)，PASS，零必修 |

root负责问题选择、来源导航、完整稿件阅读和发布，没有为这两稿提供新证明步骤，也不增加独审票。二稿在各自冻结前没有取得对方新证明；共同的 PAT/PFT 和已有 Gaussian 估计器均按祖先成果归属。

## 1. 结果在原目标中的位置

[第102批 PAT](../../../own102-intake/sources/PAT/continuation-all-strength-posterior-tensor-2026-10-09.md)已经支付实际后验四阶张量在任意有限窗口、固定强度区间的统一消失，并对完整 bulk 支付全部有限强度。本批使其中两条应用完成：

**WTC** 将全强度绝对张量消失扩到遗漏原源方差趋零的确定部分窗口。这一条件可由任意预定 \(L_R/R\to\infty\) 的 Gaussian 立方体窗口满足，无需匹配 Binder 缺陷的速度。

**IFP** 在实际 Ising Gaussian 输出上证明每个有限强度可用的 Poincaré 常数，再把 RH 的两次 Poincaré/两源收缩机制接到 PAT 的已付紧时间控制，另由完整 bulk 的真实估计器处理高强度。结论是原条件方差的中心化波动在全部有限强度上一致趋零，均值贡献完整保留。

两项极限都只在同一既有 SQ、原 \(\delta_R\to0\) 分支成立，并不构造该分支。前者没有扩到自然微观平面；后者的全强度尾需要完整 bulk。它们没有给出原 native 正信息或正 Binder 常数。

## 2. 同一原模型与归一化

两稿保持原临界自由零场最近邻 Ising 状态、完整 Gaussian 源及
\[
 w_i=e^{-|i|^2/(2R^2)},\quad W=\sum_iw_i,\quad X=\sum_iw_i\sigma_i,\quad
 V=EX^2,\quad\lambda=(G*w)_0,\quad q_i=w_i/\lambda,\quad
 s_i=\sqrt{q_i}\sigma_i .
\]
每个实 \(R\ge1\) 的 \(W,\sum q_i\) 都有限，原 \(G*w\le\lambda\) 及 Schur 界给 \(0\preceq K=\sqrt qG\sqrt q\preceq I\)。写 \(\kappa_R=\lambda W/V\)；WTC正文把同一量记作 \(C_R\)。仅在声明的 SQ 上使用 \(\sup_R\kappa_R<\infty\)。

观察集 \(I\) 的实际记录为
\[
 \mathcal O_I(t)=\sigma(\sqrt t\,s_i+N_i:i\in I),
\]
没有先加硬自旋记录。对可和实系数 \(b\)，\(X_b=\sum b_i\sigma_i\)，张量定义为
\[
 \mathcal Q_b(t;I)=\frac1{6V}
 E\sum_{i,j,k\in I}
 |\kappa_4(X_b,s_i,s_j,s_k\mid\mathcal O_I(t))|^2 .
\]
分母始终是原 \(V\)，不是改变目标后的方差。有序三重指标保留全部重复物理点；可数记录由 PFT 的强完成识别为实际张量。

## 3. WTC：先支付一般目标，再在同一记录内分源

固定有限 \(I,t>0\)，取 \(0<h<1\)、\(\rho=t+h\)，令
\[
 d=\operatorname{Cov}(s_I,X_b),\qquad
 \ell=(I+tK_I)^{-1}d,\qquad X_b^*=X_b+h\ell\cdot s_I .
\]
真实强观察 \(Z=\sqrt\rho\,s_I+N\) 经 Gaussian 降噪关系得到弱观察 \(Y\)。这个确定 source correction 精确使
\[
 E[g(Z)\mid Y]=E[X_b\mid Y]-L_{t,I}(X_b),
 \qquad g=E[X_b^*\mid Z]-L_{\rho,I}(X_b^*) .
\]
这是 PAT 的实际终端/source 校准；目标可有有符号系数或支于窗口外，概率律未变。

真实反向核的曲率下界为 \(\rho(1-h)/h\)。对中心化三阶 Appell 多项式连续三次 Poincaré，再作张量 Hilbert 对偶，得到 PAT 的转移常数
\[
 \mathcal Q_b(t;I)\le
 \frac{6}{h^3(1-h)^3}\frac{\|g\|_2^2}{V}.
\]
这里不用 forward 输出的强对数凹性，也不把反向核分母换成参考 Gaussian 分母。WTC 用原协方差块支付 \(\|d\|^2\le\operatorname{Var}(X_b)\)，再用正交残差投影的收缩性，在 \(h=1/2\) 给
\[
 \mathcal Q_b(t;I)\le864\,\operatorname{Var}(X_b)/V .
\]
它对可和实目标成立，也覆盖目标方差零的情形，不除以该方差。

如果 \(b\) 真正支于 \(I\)，令 \(u_i=b_i/\sqrt{q_i}\)。校准后仍是窗口内的线性目标，真实估计器 \(\rho^{-1/2}u^*\cdot Z\) 的误差就是独立噪声，于是
\[
 \mathcal Q_b(t;I)\le
 \frac{864\sum_{i\in I}b_i^2/q_i}{V(t+1/2)} .
\]
现在在**同一个** \(\mathcal O_I(t)\) 下分解 \(X=X_{w1_I}+X_{w1_{I^c}}\)，对张量范数用三角不等式，得到每个实尺度、每个有限强度的
\[
 \sqrt{\mathcal Q_w(t;I)}
 \le\sqrt{864}\left[
 \sqrt{\frac{\lambda\sum_{i\in I}w_i}{V(t+1/2)}}+
 \sqrt{r_R(I)}\right],\qquad
 r_R(I)=\operatorname{Var}(X_{w1_{I^c}})/V .
\]
没有比较两个不同条件记录的张量，也没有假设其随观察增加单调。

## 4. WTC：遗漏方差准则与统一全强度

原正源、正相关给
\[
 r_R(I)\le\frac{\lambda\sum_{i\notin I}w_i}{V}
 =\kappa_R\,\frac{\sum_{i\notin I}w_i}{W}.
\]
令 \(\Psi_R(T)=\sup_{J\ {\rm finite},\,0\le t\le T}\mathcal Q_w(t;J)\)。PAT5已证它在原缺陷趋零 SQ分支上趋零。PFT 的实际 \(26/75\) 条件矩增量完成机制对任意确定可数 \(I\) 仍适用，所以同一 \(\Psi_R(T)\) 控制这些完整记录。由此对任意 \(\epsilon\ge0\)，
\[
 \sup_{\substack{I\ {\rm deterministic},\,r_R(I)\le\epsilon\\0\le t<\infty}}
 \mathcal Q_w(t;I)
 \le\max\!\left\{
 \Psi_R(T),\
 864\left(\sqrt{\frac{\kappa_R}{T+1/2}}+\sqrt\epsilon\right)^2
 \right\}.
\]
先固定 \(T\) 取尺度极限，再让 \(T\to\infty\)，给每个预定 \(\epsilon_R\downarrow0\) 的所述全类消失。固定 \(R\) 的 Gaussian 尾部先付清；例如任意 \(L_R/R\to\infty\) 的立方体都适用。若只保留固定宏观倍数 \(AR\)，则只能得到 \(Ce^{-A^2/4}\) 的极限上界，还须单独让 \(A\to\infty\)。

peer335 的 [CM](../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/complete-moving-posterior-budget.md)已经证明 terminal-dependent moving source 的强完成及 \(t\le1\) 的相对 \(J_3\) 截断近似。其指定 \(R\sqrt{\log R}\) 立方体也满足 WTC 的几何条件；这不重证 CM 的相对误差，也不支付其 CM27 的相对预算。WTC作者和独审均全文读取 CM、完整审稿和报告后才确认此范围。

## 5. IFP：实际输出的有限时间 Poincaré 常数

先看任意有限自由铁磁模型和有限观察 copies。copy \(i\) 可重复同一物理点 \(x_i\)，但有独立噪声，令 \(S_i=\sqrt{q_i}\sigma_{x_i}\) 和原 \(K_{ij}=\sqrt{q_iq_j}G(x_i,x_j)\)，\(\rho=\|K\|\)。DSS 的任意实场逐项协方差界及 FKG，通过绝对向量二次型给
\[
 0\preceq\operatorname{Cov}_z(S)\preceq\rho I .
\]
这不是 \(\operatorname{Cov}_z(S)\preceq K\) 的 Loewner 断言。copies对原 \(K\) 及 \(\rho\) 的影响完整保留。

实际未规范观察 \(U_t=tS+B_t\) 的路径似然，只通过 \(U_t\) 依赖自旋，因为 \(|S|^2=\sum q_i\) 是常数，即使物理点重复也如此。因此实际后验漂移是
\[
 m(z)=\frac{E_0[S e^{z\cdot S}]}{E_0e^{z\cdot S}},\qquad
 Dm(z)=\operatorname{Cov}_z(S),\qquad\|Dm\|\le\rho .
\]
其实际创新过程给 \(dU_t=m(U_t)\,dt+dW_t\)，\(W_t\) 是观察过滤中的 Brownian motion。有限有界信号及全局 Lipschitz 漂移足以证明这个实际方程与唯一性。

IFP 对理论 Euler 递推的整体 Jacobian 给
\[
 \|D_{\xi_k}U_n\|\le\sqrt\Delta(1+\rho\Delta)^{n-k}.
\]
产品 Gaussian Poincaré 后的系数为 \(\Delta\sum_{j<n}(1+\rho\Delta)^{2j}\)。用同一个 Brownian motion耦合，有限维均方收敛将它传到实际 \(U_t\)。近似误差常数可依赖维数，最终 Poincaré 常数没有维数因子：
\[
 \operatorname{Var}f(Y_t)
 \le C_\rho(t)E|\nabla f(Y_t)|^2,\qquad
 Y_t=U_t/\sqrt t,\quad
 C_\rho(t)=\frac{e^{2\rho t}-1}{2\rho t}.
\]
\(\rho t=0\) 时取1。证明覆盖每个有限强度，不要求 \(t\rho<1\)、forward 对数凹性或迹费用。该常数可以随 \(t\) 指数增长。Euler仅是解析证明，没有运行模拟或数学程序；一般的扩散/Poincaré机制不冒称新定理。

## 6. IFP：两次 Poincaré、完整第二源和真实尾部

对原正源定义
\[
 \mu_I=E[X\mid\mathcal O_I],\quad P_I=E\mu_I^2,\quad
 Z_I=\operatorname{Var}(X\mid\mathcal O_I),\quad H_I=Z_I-V .
\]
自旋翻转使 \(H_I(y)\) 为偶函数、每个一阶导数为零均值奇函数，二阶导数精确为
\[
 \partial_i\partial_jH_I
 =t\,\kappa_4(X,X,s_i,s_j\mid\mathcal O_I).
\]
两次实际 Poincaré 给两源四阶平方和。使用同unit [RH](../../../../../work/raw-even-posterior-and-source-hessian.md)已有第二源收缩，
\[
 \left(E\sum_{i,j\in I}|\kappa_4(X,X,s_i,s_j\mid\mathcal O_I)|^2\right)^{1/2}
 \le\sqrt{6V\lambda W\,\mathcal Q_w(t;I)}
       +26WW_{\rm tail}Q_I .
\]
未观察的第二源尾没有删除。固定 \(R,t\) 先完成真正 free outer、全源及全部观察，PFT强张量收敛与 \(H_I\) 的实际 \(L^2\) 收敛使最后的尾项消失。

完整 bulk 另有 \(0\le Z_{\rm all}(t)\le V\)，以及真实估计器
\[
 \widehat X_t=t^{-1/2}\sum_i\sqrt{\lambda w_i}\,Y_i(t)
 =X+t^{-1/2}\sum_i\sqrt{\lambda w_i}\,N_i .
\]
信号绝对可和、噪声系数平方可和，其均方误差为 \(\lambda W/t\)。于是每个实 \(R\)、有限 \(t>0\) 得到
\[
 \frac{\operatorname{Var}H_{\rm all}(t)}{V^2}
 \le\min\left\{
 6t^2C_1(t)^2\kappa_R\,\mathcal Q_w^{\rm all}(t),\
 \frac{\kappa_R}{t},\ 1
 \right\}.
\]
\(t=0\) 左侧为零。第一个分支在每个固定 \(T\) 内使用PAT控制；高强度使用第二个分支，再让 \(T\to\infty\)。不能将 \(\sup_t\mathcal Q\to0\) 乘上随 \(t\) 无界的指数系数来完成证明。

## 7. 正确的中心化与保留的原问题

在同一 SQ、原 \(\delta_R\to0\) 分支上，
\[
 \sup_{0\le t<\infty}
 E\left|\frac{H_{\rm all}(t)+P_{\rm all}(t)}{V_R}\right|^2\to0 .
\]
若 \(A_{\rm all}=E[X^2\mid\mathcal O_{\rm all}]-V_R\)，精确分解为
\[
 EH_{\rm all}=-P_{\rm all},\qquad
 A_{\rm all}=\mu_{\rm all}^2+H_{\rm all},
\]
故同一结论也是
\[
 \sup_{0\le t<\infty}
 E\left|\frac{A_{\rm all}(t)-[\mu_{\rm all}(t)^2-P_{\rm all}(t)]}{V_R}\right|^2\to0 .
\]
这不是 \(EH_{\rm all}^2/V_R^2\to0\)；\(P_{\rm all}^2\) 的均值贡献仍在。所有 \(\sup_t\) 都是确定数值二阶矩的 supremum，不是路径 supremum 的期望，也没有定义一个新无限强度观察。

自然微观平面遗漏大量原源方差，不能用WTC全强度条件；IFP的高强度真实估计器同样需要完整bulk。二稿不覆盖初始hard/native pins、数据依赖窗口、一般适应性记录、WA0的额外空间系数/时间阶数或 PF18 的相对 \(CJ_3\) 预算。原非高斯幅度、固定纯幂全网格唯一极限、所有混合矩、指定OS/聚类、光滑分离核及完整Möbius/SCT联合要求继续开放。

## 8. 实际完整审查和发布记录

root于04:01:28 UTC前完整读WTC四件690LF和IFP四件805LF，共1495LF；联合输出边界截断的元数据已按实际LF单独补读。WTC作者新全文读PAT/PFT及PFT审稿和CM三件共1654LF；NI新全文读CM三件891LF，并明确沿用/选读PAT/PFT的实际历史。IFP作者保留其RH/PAT/GLM完整intake和本次指定选读；IFP独审新全文读RH232、RHR205、PATR289共726LF，旧PAT/PFT完整阅读与本次选读分开。

IFP审稿人的本轮DSS访问两次超时，未算新primary阅读；其先前实际声明/推论范围和NI先前完整有限证明范围分开保存。所有旧作者/独审角色、实际首次取得时间及两个新稿各自的冻结顺序都在[来源账](../../../../all-strength-tail-intake/source-identities.json)和[采用审计](../input/all-strength-tail-source-audit.md)保留。peer335中的root标签不与本任务root合并。

[八件精确冻结原串](../input/all-strength-tail-intake/frozen-manuscripts.json)不回写历史pending状态。四个canonical正文各只增加两LF导航，逐字可逆且全部数学显示块相同；ENTRY、README、status只作插入。另附[第105批真实发布回执](../../../../publication-batch105.json)。最终父提交取实际fresh main，所有未声明同unit和peer叶子由完整树比较保持；本批真实发布回执仅在所有正文实际回读后另建。
