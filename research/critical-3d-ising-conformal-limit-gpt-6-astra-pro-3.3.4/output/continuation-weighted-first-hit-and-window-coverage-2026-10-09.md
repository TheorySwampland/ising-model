# 接续检查点：原时钟的带权首击与确定性窗口覆盖

Unit：Ising 3.3.4。日期：2026-10-09 UTC。原“三维临界 Ising 模型的非高斯共形标度极限”目标保持 **OPEN，尚未证明或反驳**。

本批接纳 [HC 主稿](../work/weighted-first-hit-and-window-coverage.md)及[完整非作者审稿](../work/review-weighted-first-hit-and-window-coverage.md)。新证明作者为 audit_native；audit_response 在作者冻结后独立重建全部 HC1–13 与未编号论证，给出一份完整 PASS，必修 0、未决审查问题 0。Root 做来源核对、采用和报告转录，不增加独立数学票；祖先证明不重复计票。

本批明确了一个仍待支付的原记录首击量，并把两条粗估计的局限落实到实际模型。它没有给出原早 \(L\lambda_R\) 费用的趋零估计。

## 1. 原实验及真正保留的权重

固定原临界自由边界、零场、单位最近邻立方格模型，始终使用
\[
w_R(z)=e^{-|z|^2/(2R^2)},\quad
X_R=\sum_z w_R(z)\sigma_z,\quad
V_R=E X_R^2,\quad
\lambda_R=E(X_R\sigma_0),\quad
c_R=E X_R^4/V_R^2=3-2\delta_R\in[1,3].
\]

原 \(P_R\) 保留两个有序 pair priors，生成 currents 为 \((ab,\varnothing)\)。Proper \(Q_R\) 的四标记密度为 \(w_aw_bw_xw_yg(abxy)/(c_RV_R^2)\)，currents 为 \((abxy,\varnothing)\)，但仍执行原来以 \((ab,\varnothing)\) 初始化的 nominal 两色查询规则。物理标记始终有序；只有 source boundary 作对称差。

在原共同观测 \(\nu\le T\) 上，令 \(\mathcal R\) 为 \(c_RQ_R\) 对 \(P_R\) 的 proper 停止密度，\(L\) 为原共同存活密度。两者同时停在 \(\nu\)，有
\[
\theta_k=\frac{L_k}{\mathcal R_{k\wedge\nu}}\in[0,1],
\qquad
\theta_{k+1}=\theta_k\min(1,p_k/q_k)
\quad(k<\nu),
\]
其中最后一式按真实 \(Q_R\) 支持上的实际回答取值。实际剩余第二源不被置空，未来的原完成记录也不被更换。

## 2. 带权高 hazard 首击：一个明确的充分输入

记 \(v_k\) 为实际两色回答核的 TV，\(d_k=1_{\{k<\nu\}}(L_k-L_{k+1})\)。取原可预见分数 \(0\le b_k\le1\)，例如带原保留 mask 的 \(\chi_k\)，并保留查询前 Gaussian 时钟
\[
\mathcal A_k=\sum_{j<k,\ j<T}w_R(z_j),\qquad
\mathfrak h_k=\frac{\lambda_Rv_kb_k}{w_R(z_k)},\qquad
\sigma_{\epsilon,h}=\inf\{k<\nu:\mathcal A_k\le h,\ \mathfrak h_k>\epsilon\}.
\]

主稿 HC6 证明
\[
\boxed{
I_R^{\le h}(b)
:=E_{P_R}\sum_k d_kb_k1_{\{\mathcal A_k\le h\}}
\le
\frac{c_R\epsilon(h+1)}{\lambda_R}
+c_R E_{Q_R}[\theta_{\sigma_{\epsilon,h}};\sigma_{\epsilon,h}<\nu].
}
\]

低 hazard 部分只对可预见分数取条件期望。每个时钟增量至多一，因此包括最后允许越界增量在内，总量至多 \(h+1\)。高 hazard 部分先在同一原 \(P_R\) 记录上由损失望远镜和界为 \(L_\sigma\)，然后只在已观察的首击前缀换测度。有界的未来完成分数先在 \(P_R\) 上舍去；它本身不随 RN 变换进入 \(Q_R\)。

因此，在同一个预先指定的尺度序列 \(R_n\to\infty\) 上，若对每个固定 \(L>0\) 能证明
\[
\lim_{\epsilon\downarrow0}\limsup_{n\to\infty}
E_{Q_{R_n}}[\theta_{\sigma_{\epsilon,L\lambda_{R_n}}};
                 \sigma_{\epsilon,L\lambda_{R_n}}<\nu]=0,
\tag{HC7}
\]
就足以支付该早时钟费用，再结合既有 LC 的 \(2160/L^2\) 晚时钟界。

**HC7 尚未证明。** 它是充分条件，没有被证明必要或等价于目标费用趋零。固定 \(H_A\)、deficit-collapse 或其他保留条件必须属于同一指定尺度族，不能由换测度或选取新序列补出来。

## 3. 已付的源平方估计与固定 \(H_A\) 上的限制

FD 的原 prospective source observable 是
\[
Z_k=\max_{\eta\ {\rm feasible}}
g_{H_k-e_k}(S_{1,k}\triangle\eta\partial e_k).
\]
沿同一个首击，既有 FD14b 源平方预算只给出主稿 HC9：
\[
c_R E_{Q_R}[\theta_\sigma Z_\sigma^2w_R(z_\sigma);\sigma<\nu]
\le \frac{C_t\delta_R\lambda_R}{\epsilon},
\qquad C_t=(1+t)^2/t^2,\quad t=\tanh\beta_c.
\]
它保留了真实 \(\theta_\sigma\)、源平方和 origin weight。仅在 \(Z_\sigma\ge\kappa\)、\(w_R(z_\sigma)\ge\alpha\) 的扇区上，才得到
\[
c_R E_{Q_R}[\theta_\sigma;\sigma<\nu,\ Z_\sigma\ge\kappa,\ 
w_R(z_\sigma)\ge\alpha]
\le \frac{C_t\delta_R\lambda_R}{\epsilon\alpha\kappa^2},
\quad 0<\alpha,\kappa\le1.
\]
弱源与小 origin weight 扇区仍未估计。

另一方面，旧 [scale-transfer 第 3 节](../work/scale-transfer.md)的 seed 和 [RUI](../work/subcubic-proper-root-moments-batch42.md) 的 Gaussian 比较给出
\[
\delta_R\ge V_R/W_R^2,\quad
V_R\ge c_0R^3\lambda_R,\quad W_R\le C_1R^3.
\]
在一个固定有限 \(A_0>0\) 的原 \(\mathcal H_{A_0}\) 上，点 \(d=0\) 的 envelope 还给 \(\lambda_R\ge R^{3/2}/A_0\)。故
\[
\boxed{
\delta_R\lambda_R\ge
\frac{c_0}{C_1^2}\frac{\lambda_R^2}{R^3}
\ge\frac{c_0}{C_1^2A_0^2}>0.
}
\]

所以该固定家族内的 \(\delta_R\lambda_R\to0\) 支路为空。把上述粗首击界与 HC6 组合，在 \(h=L\lambda_R\)、固定 \(L>0\) 下，两项数值上界的和至少为
\[
2\sqrt{L C_t c_0/(C_1^2A_0^2)}.
\]
这是对这组数值上界的限制。实际费用或实际首击质量的正下界并未由此推出；新的源权控制或另一个估计仍有可能。该家族可以为空，也没有任意坏序列与它相交的结论。旧 seed 本身保留既有归属。

## 4. 自然 \(\lambda_R\) 深度下，现有确定分离域的质量趋零

保留未归一的原四标记有限测度
\[
\Gamma_R(a,b,x,y)=w_aw_bw_xw_yg(abxy)/V_R^2,\qquad \Gamma_R(1)=c_R.
\]
主稿重现既有 Gaussian 分块与四点 pairing 的论证，得到
\[
\Gamma_R(a\text{ 或 }b\notin Q_{MR})\le6\tau_M,\qquad \tau_M\longrightarrow0.
\]
这里的整数平移、全实 \(R\ge1\)、重复物理标记与原 \(V_R\) 均保留。

当前 APC 确定窗口条件要求 \(L_{\rm sep}>4m+4\) 以及四标记的相应分离。其域包含在 \(\{|a-b|_\infty>4m+4\}\) 中，因此至少一个生成根在半径 \(m\) 的立方体外。只要 \(m_R/R\to\infty\)，便有
\[
\boxed{
\Gamma_R(\text{该深度的确定性分离域})
\le6\tau_{\lfloor m_R/R\rfloor}\longrightarrow0.
}
\]

已有 SSW 的全实 \(V_R\ge cR^{13/3}\) 与 RUI 的 \(V_R\le CR^3\lambda_R\) 给
\[
\lambda_R/R\ge c'R^{1/3}\longrightarrow\infty.
\]
于是每个 \(m_R\ge L_0\lambda_R\)、固定 \(L_0>0\)，都进入这个覆盖失效范围。固定 \(H_{A_0}\) 上还有更强的 onsite 下界。只改善 APC 的指数常数，不能消除它当前确定分离域的这个问题。

这里没有把 \(m_R\) 当作真实轨迹的典型空间半径。结论限制的是现有确定立方体合同；新的随机探索区域或条件历史比较并未被排除。

## 5. 保留已有成果，明确真正剩余量

| 既有成果 | 本批保留的实际范围 | 本批没有取得的进一步结论 |
|---|---|---|
| LC | 原完成记录的晚 \(L\lambda_R\) 费用全实地至多 \(2160/L^2\)；固定 \(H_A\) 上可用 \(\log(eL)/L^3\) | 原早 \(L\lambda_R\) 费用趋零 |
| RUI | 每个固定 \(H_A\) 上的根质量平方一致可积性及全部固定 \(2<p<3\) 矩 | 任意坏序列与该家族相交、逆源支付或 HC7 |
| LH | 同一原 completed \(\chi\) 费用的有限分解 \(I=N+X^{\min}\)，\(N\le\ell_R\le\delta_R\)，\(X^{\min}\le I\le3\) | \(X^{\min}\to0\) |
| QOM | 真正 proper-\(Q\) 的静态 overlap/bubble 尺度矩 | 原未来完成、逆剩余源或高 hazard 首击控制 |
| 已审 APC 包 | 原两色完整整数查询的现有确定窗口合同；原冻结身份与审稿保留 | 把该合同直接升级到自然 \(\lambda_R\) 深度 |

[LH 主稿](https://github.com/TheorySwampland/ising-model/blob/e55394c4b27958fbcb929ebb9896a42913bc5fd9/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/minimal-source-hit-lift-of-the-original-late-chi.md)及[其完整审稿](https://github.com/TheorySwampland/ising-model/blob/e55394c4b27958fbcb929ebb9896a42913bc5fd9/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/review-minimal-source-hit-lift-of-the-original-late-chi.md)已实际完整读取。LH 的辅助命中和 HC 的原前缀首击是不同变量；LH 的真实第二源、两个有序伙伴系数与原未来完成不能被替换。根质量矩界也没有自动消除这些源因子。

后续需检验 HC7 是否适合实际原查询，或建立更精细的原完成费用／正捕获联系。局部 TV 趋零本身不足以控制乘上 \(\lambda_R\) 后的 hazard；这里将其列为后续问题，没有宣称已得到实际反例。

## 6. 来源与中断后的接续状态

作者账有 14 个源对象：12 个固定历史 canonical 对象、4 个历史 ref，另 2 个保留未发表状态的 APC 对象。作者、审者和 root 的实际完整／选段／保留阅读分别记录，不互相继承。原作者 ledger 与 freeze 的完整 UTF8、14 条原 source records 及其键序、角色、null、pending 原样保存；后到 PASS 在独立审稿和采用事件中记录。

本次接续先只读核对 main 930260c71d867bb1cb3b36b2f5df2ac2db47922b，完整树 15457 项、14110 个叶节点；root 独立重算 1348 个目录 hash，全部一致。本 unit 的 985 个叶节点与 B45 的 e553 intake 在 path/mode/type/blob 上全部相同，AGENTS.md 也未变。发布使用届时重新核对的真实 parent 和非 force expected-SHA 更新，保存所有未选叶节点。

本地执行服务随后明确返回 409 environment_offline。第 45 批四份正式文件及导航此前已经生成，但最终核验调用的底层执行状态未知；最终 root 读回和转录证书尚未完成。第 46 批 APC 主审与来源准备已有实际冻结，root 阶段一完成，正式装配及发布仍待继续。本批保留这些状态，未重建或覆盖那些本地原件，也没有将它们称为已发布。

[中断与恢复账](../input/local-execution-interruption-2026-10-09.json)保存已发生的事实和已知身份；[本批来源与发布清单](../input/continuation-weighted-first-hit-and-window-coverage-2026-10-09.json)记录新原件、审查与实际 publication parent。较早冻结对象中的当时状态不回写。数学程序、枚举、模拟、符号检查及收到 helper 的执行均为 0；恢复期仅执行作者各自编写的 UTF8/hash/tree 元数据代码与 GitHub 操作。

原非高斯幅度下界、固定纯幂归一化、唯一全实网格广义场、全部 Schwartz 混合矩及完整 OS／Möbius（含 SCT）共形目标仍未闭合。此前已有的条件性矩转移与 Schwartz 尾控制继续保留，不重新列为缺口。
