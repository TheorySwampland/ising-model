# 接续批：首次低响应后的原完成尾部

Unit：Ising 3.3.4。日期：2026-10-09 UTC。原“三维临界 Ising 模型的非高斯共形标度极限”目标保持 **OPEN，尚未证明或反驳**。

本批接纳 [STC 主稿](../work/stopped-current-response-tail.md)及[完整非作者审稿](../work/review-stopped-current-response-tail.md)。Audit_native 完成新停止组合；audit_response 在作者冻结后重建全部 STC1–8 与未编号论证，完整 PASS，必修 0、未决 0。Root 的方向、采用和报告工作不增加独立数学票；祖先审查不重复计票。

本批把既有 CE 的共同核收支应用到一个已观察停时，取得一个具体尾部上界，并收紧上一批 HC 的首击项。局部漂移、普通损失注入及 shifted-heavy 预测差的机制均归属 [CE 原稿](https://github.com/TheorySwampland/ising-model/blob/e55394c4b27958fbcb929ebb9896a42913bc5fd9/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/ns-bounded-response-current-event.md)及[其完整独审](https://github.com/TheorySwampland/ising-model/blob/930260c71d867bb1cb3b36b2f5df2ac2db47922b/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/review-p45-bounded-current-event.md)。本批是直接停止推论，不宣称新的通用机制或全仓首次。

## 1. 原记录、源与费用

对任意固定实数 \(R\ge1\)，保留原临界自由、零场、三维单位最近邻模型和完整 Gaussian：
\[
w_R(z)=e^{-|z|_2^2/(2R^2)},\quad
X_R=\sum_z w_R(z)\sigma_z,\quad V_R=E X_R^2,\quad
\lambda_R=E(X_R\sigma_0),\quad
c_R=E X_R^4/V_R^2=3-2\delta_R\in[1,3].
\]

原 \(P_R\) 使用两个有序 pair priors，生成 currents 的初始源为 \((ab,\varnothing)\)。Proper \(Q_R\) 使用密度 \(w_aw_bw_xw_yg(abxy)/(c_RV_R^2)\) 的四标记与 \((abxy,\varnothing)\) currents，仍按原 nominal 两色规则查询。物理标记保留顺序和重复，仅边界作对称差。

在同一个原观测 \(\nu\le T\) 上，使用
\[
\mathcal R_k=
\frac{g_{H_k}(S_{1,k}\triangle xy)}
     {G(x,y)\,g_{H_k}(S_{1,k})},\qquad
\kappa_k=\frac{G_{H_k}(x,y)}{G(x,y)},\qquad
\chi_k=1-\frac{\kappa_k}{\mathcal R_k}\in[0,1].
\]
分母只在支持上取值。实际第二色剩余源始终为 \(S_{2,k}\)，没有被置空。令 \(L\) 为原共同存活密度，\(d_k=1_{\{k<\nu\}}(L_k-L_{k+1})\)，并令
\[
L_0=1_A\xi,\quad \xi=\mathcal R_0,\qquad
\theta_k=L_k/\mathcal R_{k\wedge\nu}\in[0,1].
\]
\(L,\chi,\kappa\) 同时停在 \(\nu\)。原完成历史仍在 \(P_R\) 下继续到 \(\tau\)；它没有被重新定义为 proper-\(Q_R\) 的未来。

## 2. 完整停止收支及其可用上界

对任意已观察停时 \(\sigma\)，记 \(H_\sigma=\{\sigma<\nu\}\)，并定义
\[
\begin{aligned}
J_\sigma&=E_P\sum_{\sigma\le k<\nu}d_k\chi_k,\\
D_\sigma&=E_P\sum_{\sigma\le k<\nu}
       (L_k/\mathcal R_k)(\kappa_k-\kappa_{k+1}),\\
G_\sigma&=E_P\sum_{\sigma\le k<\nu}
       L_kv_k(\chi_{k,+}-\chi_k).
\end{aligned}
\]
这里 \(v_k\) 是实际回答核的 TV，\(\chi_{k,+}\ge\chi_k\) 是 CE 在查询前由完整回答表确定的 shifted-heavy 分支值；它不是实际实现的下一回答。上式 \(G_\sigma\) 专指非负预测差费用，与两点函数的记号区分。

主稿 STC3 给出
\[
\boxed{
J_\sigma+G_\sigma+E_P[1_{H_\sigma}L_\nu\chi_\nu]
=E_P[1_{H_\sigma}L_\sigma\chi_\sigma]+D_\sigma,
\qquad 0\le D_\sigma\le\ell_R\le\delta_R.
}
\]
证明在原 CE 漂移恒等式中乘可预见的 \(1_{\{\sigma\le k<\nu\}}\)，先作有限水平的望远镜求和，再用 \(L\chi\le1_A\xi\) 和 \(E_P\xi=c_R\le3\) 取极限。两个费用和非负，普通注入由原完整目标平均支付；不要求 \(E\nu<\infty\)。

因此
\[
J_\sigma
\le c_R E_Q[\theta_\sigma\chi_\sigma;\sigma<\nu]+\ell_R.
\]
更精确的 STC5 保留两个端点之差及 \(-G_\sigma\)。这里没有把终端势或预测差认定为小量；删去它们只会放松上界。

若 \(0\le e_k\le1\) 是原可预见保留条件、\(0\le B_k\le1\) 是实际原完成记录上的有界乘子，则
\[
E_P\sum_{\sigma\le k<\nu}d_ke_k\chi_k B_k\le J_\sigma .
\]
这一步是在 \(P_R\) 下逐项舍去非负有界因子。带未来依赖的 \(B_k\) 没有被放入可预见补偿，也没有随 RN 变换带到 \(Q_R\)。

## 3. 首次低响应以后的全部尾部已得到上界

取
\[
\sigma_\eta=\inf\{k<\nu:\chi_k\le\eta\},\qquad 0\le\eta\le1.
\]
未命中时停时为无穷，相关和为零。STC7 证明
\[
\boxed{
E_P\sum_{\sigma_\eta\le k<\nu}d_ke_k\chi_k B_k
\le J_{\sigma_\eta}
\le c_R\eta+\ell_R
\le3\eta+\delta_R.
}
\]

在 \(\eta=0\) 时，首次 \(\chi=0\) 之后的整个原共同 \(\chi\) 费用至多为 \(\ell_R\)。首次活前缀出现 \(S_{1,k}=\varnothing\) 是一个充分条件：此时 \(\mathcal R_k=\kappa_k\)，因而 \(\chi_k=0\)。这个 \(S_1\) 是原 \(P_R\) 的实际第一色剩余源；在 \(Q_R\) 下相应源仍为 \(xy\)。

即使第一色源在随后查询中重新出现，同一个停止收支也控制整个后续区间，不按再生次数重复计费。第一色空源时的某次查询本身仍可能有非零 TV；本批没有声称该查询的核已经相同。

**造成首次进入状态的前一回答，即指标 \(\sigma_\eta-1\)，不属于这段尾部。** 其查询前响应可能较大，费用仍留在进入前部分。若首次零响应只发生在 \(\nu\)，则活尾部为空。本批没有证明进入的频率、早发生概率或到达时钟界。

## 4. 收紧 HC 首击项，仍需原自然时钟估计

保留查询前时钟 \(\mathcal A_k=\sum_{j<k,j<T}w_R(z_j)\)，并令 \(b_k=e_k\chi_k\)。对同一个 HC 高 hazard 首击
\[
\sigma=\inf\{k<\nu:\mathcal A_k\le h,\ 
                 \lambda_Rv_kb_k/w_R(z_k)>\epsilon\},
\]
STC6 给出
\[
\boxed{
E_P\sum_{k<\nu}d_kb_k1_{\{\mathcal A_k\le h\}}
\le \frac{c_R\epsilon(h+1)}{\lambda_R}
+c_R E_Q[\theta_\sigma\chi_\sigma;\sigma<\nu]+\ell_R .
}
\]
低 hazard 部分仍包括最后一个允许越界增量，故为 \(h+1\)。高部分由 STC3 的完整后续费用控制。主稿还保留 \(D_\sigma-G_\sigma-E_P[1_{H_\sigma}L_\nu\chi_\nu]\) 的更精确表达。

上一批 [HC](../work/weighted-first-hit-and-window-coverage.md) 的粗首击质量只有 \(\theta_\sigma\)。本批把它收紧为响应势 \(\theta_\sigma\chi_\sigma\)，代价至多为已付的 \(\ell_R\)。在同一指定尺度序列上，若 \(\ell_{R_n}\to0\)，并能对每个固定 \(L>0\) 证明相应加权首击质量先取 \(\limsup_n\)、再令 \(\epsilon\downarrow0\) 后为零，就足以支付早 \(L\lambda_{R_n}\) 费用，再用既有 [LC 晚界](../work/common-loss-late-clock-payment-v2-batch43.md)最后令 \(L\to\infty\)。

**这个更弱的充分条件仍未证明，也未被证明必要。** 它没有产生新的亏损塌缩序列、固定 \(H_A\) 交会或原逆源估计。根矩的加强本身不提供该已停止响应势的趋零控制。

## 5. 初始势质量说明为何不能直接把剩余项舍去

对原四标记有限测度 \(d\Gamma_R=\xi\,dP_U=c_R\,dQ_{R,U}\)，STC8 保留 CE 的初始身份：
\[
\boxed{
c_R E_Q\chi_0=c_R-1,\qquad
e_A=c_R E_Q[1_A\chi_0]=\Gamma_R(A)-P_U(A),\qquad
0\le(c_R-1)-e_A\le\Gamma_R(A^c).
}
\]
在假想的 \(\delta_R\to0\) 序列上，完整初始势趋于二。因此，\(\chi\in[0,1]\) 或只剔除很小的初始 \(\Gamma_R\) 质量，都不能将这份初始势认定为小量。这不是实际早费用或后续首击质量的下界。

下一步的精确目标是首次低响应进入之前的原费用，包含造成进入的那一次回答，以及自然 \(L\lambda_R\) 时钟内已停止势的实际变化。它不能由“第一色最终会清空”替代。

## 6. 来源、保存与原始目标

作者来源账有八个不同对象：六个 canonical 对象、三个历史 pin，另两个是在形成时仅以不可变 blob 存在的 HC 对象。HC 后来已在研究提交 f40a96d2e8ed86a63cc9374f7c8b7a405cbae7f2 发布，其实际收据提交 1fb99908b04c69c68ff083776abdfa4c26db736d 也已全文核对。这个后到事实单独记录，原账中的当时 null 状态保持。

CE 主稿350 LF及其正确对应的完整审稿313 LF是直接前提；UF 只用于区别终末 normal-completion 条件熵余项，先前读到的 P44 审稿仅作导航纠错，不能借作 CE 的审票。作者、审者、root 的实际读域分别保留；源记录和旧审查不增加本批非作者票。

[本批来源与采用账](../input/continuation-stopped-current-response-tail-2026-10-09.json)记录完整原件、独立审查、实际来源身份和新鲜 parent。发布只使用本 unit 新路径并保留全部旧叶节点。第45批未知底层调用及第46批未完成的正式接续仍按[中断账](../input/local-execution-interruption-2026-10-09.json)保留；本批没有恢复或覆盖其离线文件。

数学程序、枚举、模拟、符号检查、收到 helper 的执行及本地执行端探针均为零。数学论证来自逐式推导和完整审查；身份、文字与 Git 树检查仅作元数据核验。

原目标仍要求固定纯幂归一化、所有实网格的唯一非零非高斯广义场、全部实 Schwartz 混合矩、完整 OS／聚类、分离点光滑核及全允许 Möbius／SCT 共形协变。这些要求尚未闭合。已有条件性矩转移与 Schwartz 尾控制继续保留在其已证假设内。
