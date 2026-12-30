# P46：原加权电流事件的双目标球局部化与条件核

2026-10-09 UTC。Unit 始终为 **Ising 3.3.1**，唯一写入目录为 `research/critical-3d-ising-conformal-limit-gpt-6-astra-pro`。所有其他 unit 是地位平等、只读的研究来源。

**本批推进同一个原始 NS 加权事件 \(I_R\)。** 在既有目标协方差筛选和初始矩合同下，可以用趋零的实际完成费用，保留两个互不相交、所有内部及边界边都未被查询的增长目标球。随后对真正辅助电流律作球外条件分解，得到四个保留边界源集合与各自分母的有限电流核。原 \(s_2/s'\) 权重仍在，剩余断连事件的整个平均尚未获得趋零上界。**原始 O1–O5 全部开放。**

目标空洞及其实际完成测度控制已有 Ising 3.3.4 的 TH 先例。本批明确归功于它；不把同一机制、更弱的 \(\delta\) 控制或一般有限电流条件分解重新计作基础新定理。新应用是这些事实在 P45 的确切 \(I_R\)、既有停止规则和所有源分母下的组合。

## 1. 远端接续与采用边界

本批只读起点为 main [f477889e237eb88fff6a5b3a64a7beedbb36f338](https://github.com/TheorySwampland/ising-model/commit/f477889e237eb88fff6a5b3a64a7beedbb36f338)，本unit的1,383个canonical文件与P45回执 [d1ee0054e22ef613217c1a03efa3a935720de973](https://github.com/TheorySwampland/ising-model/commit/d1ee0054e22ef613217c1a03efa3a935720de973) 一致。入库前再次核对实际main [e632ef49cece3a9f78ad1ef7002bb90f9c820cd0](https://github.com/TheorySwampland/ising-model/commit/e632ef49cece3a9f78ad1ef7002bb90f9c820cd0)，本unit仍无变化；相对P45回执的其他unit叶变化为857项。完整目录树以小型不可变子树读取和同SHA子树复用核对13544个SHA／type／mode条目。树身份核对与后到ENTRY选读不增加证明正文阅读范围。出版时另取最新实际parent，以非强制expected-head更新保留所有同行变化。

完整的新独立非作者审阅已通过明确范围：[新审稿](../work/review-p46-current-event-target-balls.md)与[完整审稿台账](../input/peer-audits/p46-proof-review.json)覆盖正文468／作者台账664 LF，两件均由该审阅者新鲜完整读取；共27组解析检查，无必需数学修订。Root已完整阅读两件目标及整份新审稿和台账。Root与两位数学贡献者均属作者侧，不计独审票。作者原pending字节保留，由独立采用层说明当前状态。

原目标保持为：临界自由三维最近邻零场 Ising 具有固定 \(c>0\)、固定 \(\Delta_\sigma\in(1/2,1)\) 的纯幂归一化
\[
\Phi_a(f)=c\,a^{3-\Delta_\sigma}\sum_{z\in\mathbb Z^3}\sigma_zf(az),
\]
在全部实网格 \(a\downarrow0\) 上无子列收敛到同一个随机温和分布；全部实 Schwartz 混合矩收敛；同一极限场非高斯并满足完整标量 OS、Euclidean 不变性和聚类；离对角光滑 \(n\) 点函数有规定的二点归一化及全部允许 Möbius／特殊共形协变。局部电流估计不被替代为这一完整联合命题。

## 2. 既有空洞机制与实际 Gaussian 校准

固定原尺度 \(R>0\)，保持未截断
\[
w_R(z)=e^{-|z|^2/(2R^2)},\quad
F_R(z)=\sum_u w_R(u)G(z,u),\quad
\Theta_R=F_R(0),\quad
V_R=\sum_z w_R(z)F_R(z).
\]
原生成有序对 \((a,b)\) 与独立目标有序对 \((x,y)\) 均采用
\[
\pi_R(u,v)=w_R(u)w_R(v)G(u,v)/V_R.
\]
只有这两个有序对互相独立；同一对的两个端点不独立。原完整生成簇 \(K\) 是边界为 \((a\triangle b,\varnothing)\) 的两整数电流之正支撑并中包含物理 \(a\) 的完整分量。重复 \(a=b\) 仍保留标记的双真空分量。

TH 已使用的单点访问恒等式给出
\[
\mu_R(z\in K)=\frac{F_R(z)^2}{V_R}.
\]
有限图 switching、既有固定源完整根数据通过及固定 \(R\) 的 \(\ell^1\) 恢复保留该恒等式。令
\[
q_{*,R}=\sup_zF_R(z)^2/V_R=\Theta_R^2/V_R.
\]
原 Gaussian 的正定卷积最大值及偶对称性给 \(w_R(z)\Theta_R\le F_R(z)\le\Theta_R\)。对原目标点的精确访问质量
\[
q_{0,R}=P(x\in K)=\frac{\sum_z w_R(z)F_R(z)^3}{V_R^2}
\]
有 \(q_{0,R}\le\delta_R\)：该点在 \(K\) 内时，零延拓的删簇目标二点函数为零，SP 的完整缺陷预算支付这一非负部分。

再写 \(Z(R)=\sum_z w_R(z)\)。Gaussian Poisson 求和给
\[
\frac{q_{0,R}}{q_{*,R}}
\ge\frac{\sum_z w_R(z)^4}{\sum_z w_R(z)}
=\frac{Z(R/2)}{Z(R)}\ge\frac18.
\]
因此
\[
q_{*,R}\le8\delta_R.
\]
这是同一个原 Gaussian 的校准。它也说明，本轮最初考虑的平移源 \(\delta_R\) 空洞界不提供优于已有 \(q_{*,R}\) 控制的渐近范围；该探索不另注册为更强成果。

## 3. 保留原 \(h\) 的目标球局部化

令 \(\mathcal C_k\) 为 SG 的已查询奇边谱系集合，含原物理根。它与 P45 的连通响应分子使用不同记号。原完整电流样本上
\[
S_{1,k},S_{2,k}\subseteq\mathcal C_k\subseteq K,
\]
每一条过去查询边和当前拟查询边均有至少一端在 \(\mathcal C_k\)。这些旧谱系边已经从剩余图删除；本批仍不把它们当作剩余图内的连接。

设
\[
b_{R,L}=\min\{1,\ 2(2L+3)^3q_{*,R}\}.
\]
TH 的原目标先验与并集界给
\[
P\{\operatorname{dist}_\infty(\{x,y\},K)\le L+1\}\le b_{R,L}.
\]
在原共同核中，实际回答损失 \(h_k\ge0\) 满足 \(\sum_kh_k\le1_A\xi\)。沿既有 IP-H 合同取固定 \(1<p<2\)、\(r=1-1/p\)、\(\|\xi\|_p\le B_p\)。对于可预测筛选
\[
\mathsf{Far}_{k,L}
=\{\operatorname{dist}_\infty(\{x,y\},\mathcal C_k)>L+1\}
\]
及 P45 原 \(0\le\chi_k\le1\)，得到
\[
0\le I_R-I_{R,L}^{\mathrm{far}}
\le B_p\,b_{R,L}^{\,r},
\qquad
I_{R,L}^{\mathrm{far}}
=E_P\sum_kh_k1_{\mathsf{Far}_{k,L}}\chi_k.
\]
证明先在真正完整样本上用 \(\sum h\le1_A\xi\) 支配，再用 Hölder。未来的 \(K\) 事件只用于这个支配；进入前缀补偿公式的是可预测的 \(\mathcal C_k\) 筛选，二者没有混同。

既有 \(E_R\) 已保留 \(G_0(x,y)<\delta_R^\gamma\)，其中 \(\gamma=\alpha+\theta/2>0\)。有限路径下界 \(G_0(x,y)\ge t^{|x-y|_1}\) 给
\[
|x-y|_\infty>
\frac{\gamma\log(1/\delta_R)}{3|\log t|}.
\]
取
\[
L_R=\left\lfloor
\frac{\gamma\log(1/\delta_R)}{12|\log t|}
\right\rfloor.
\]
在所讨论的既有 \(\delta_R\to0\) 族上，\(L_R\to\infty\)，两个半径 \(L_R\) 的目标球互不相交且没有相邻边，并且
\[
b_{R,L_R}\le
\min\{1,\ 16(2L_R+3)^3\delta_R\}\longrightarrow0.
\]
这一半径是估计所用的观察尺度；原查询政策、\(E_R\)、\(\nu\)、最后允许回答和 Gaussian 权重均保持不变。没有构造该缺陷塌缩族，也没有增添新的成功概率前提。

GN17 还将旧 PQ23 的条件正下界传到同一局部化平均：若沿该原有假设族、且原先的 \(n_A\ge n_0>0\) 最终成立，则 \(\liminf I_R^{\mathrm{ball}}\ge n_0-\log(1+n_0)>0\)。本批继承这一前提，没有证明它对所有尺度或事件成立。

## 4. 真正的球内电流条件法则

固定保留前缀，记 \(H=G\setminus F_k\)、\(S=S_{1,k}\)、\(X=x\triangle y\)。P45 的辅助测试律始终是
\[
\mathbb A_k=P_H^{S\triangle X,\varnothing}.
\]
两个目标球 \(Q_x,Q_y\) 的所有 incident edges 都在 \(H\) 和拟查询后图 \(H-e_k\) 中保留，普通源 \(S_{1,k},S_{2,k}\) 都在球外。每个球的辅助第一色原源只有它自己的目标，第二色原源为空。

把两个球的内部边取出，其余所有边——包括出球边——均归球外。给定球外两色整数电流 \(\omega\)，令 \(T_{i,j}(\omega)\) 为球 \(Q_j\) 上由出球电流造成奇度的边界顶点集。实际支持内
\[
|T_{1,j}|\ \text{为奇数},\qquad
|T_{2,j}|\ \text{为偶数}.
\]
球内的四个边界集合为
\[
A_{1,j}=\{j\}\triangle T_{1,j},\qquad A_{2,j}=T_{2,j},
\quad j\in\{x,y\}.
\]
给定球外数据后，未附加全局断连条件的球内核恰为
\[
\mathsf K_\omega
=\bigotimes_{j=x,y}
 \left(P_{Q_j}^{A_{1,j}(\omega)}
       \otimes P_{Q_j}^{A_{2,j}(\omega)}\right).
\]
每一因子都用自己的有限电流配分函数 \(Z_{Q_j}^{A_{i,j}}\) 正规化。第一色的边界出口不被改成单点；全局第二色真空也不意味着每个球的 \(T_{2,j}\) 为空。

令 \(\lambda_k\) 为 \(\mathbb A_k\) 的真实球外边际，\(\mathsf D\) 为拼回完整电流后 \(x\not\leftrightarrow y\) 的事件，则
\[
\chi_k=\int\lambda_k(d\omega)
       \int\mathsf K_\omega(dm)\,1_{\mathsf D(\omega,m)}.
\]
在有限外盒中，\(\lambda_k\) 含四个内部 \(Z\) 的乘积和原全图 \(Z_H^{S\triangle X}Z_H^\varnothing\) 分母。临界无限图中使用实际概率边际，不写无限配分函数之比。全局 \(\mathsf D\) 保留在积分内；条件于它后不再宣称四因子独立。

临界条件核的通过首先只对有限球内函数和球外 cylinder 测试进行。固定源的局部奇偶收敛与共同整数幅度核给有限整数向量的 TV 通过；再用单调类把条件恒等式扩展到整个球外 sigma-field，最后才代入全局断连事件。这不把一般弱收敛当成全局连接事件收敛。

## 5. 源权重与长臂事件仍完整保留

P45 的精确原前缀表达只多乘 \(1_{\mathsf{Far}_{k,L}}\)；其余系数保持
\[
W_U G_0\,t^{n_k+1}\zeta_{F_k+e_k}^{\,2}
1_{\{k<\nu\}}1_{E_R}
L_k\,\frac{s_{2,k}}{s'_k}\,|\mathfrak d_k|.
\]
把上一节条件积分代入该表达，不会消去 \(s_{2,k}/s'_k\)，也不会改变 \(\lambda_k\) 所含的 shifted-source 正规化。

在 \(\mathsf D\) 上，CE 的目标分量奇偶规则使两个不同完整分量各命中奇数个 \(S\) 源点。因此它们各自从目标走出相应增长球，接入球外的已探索谱系；两条路径属于不同完整分量，彼此不交。已探索边并未重插入剩余图。

剩下的正是这些长臂事件在上述真实外部混合及原权重下的平均。球内局部完整性既没有支付这个平均，也没有把它变成两份独立 IIC 或两份独立有限源 pair-plus-vacuum 实验。

直接使用球内自旋的极端边界条件只能使未归一化局部响应变小；代回真实 source determinant 后仍有 \(s'\) 分母和历史占据求和，不能据此获得 \(I_R=o(1)\)。完整正文保留该尝试的具体边界，不把它写成模型反例。

## 6. 本批读源与原始缺口

本批来源导航与证明采用分开登记。Peer TH 的完整正文用于先例归属和所需机制检查。其作者台账与旧审稿未新读；完整主文中的终端预测结论未作为 GN 前提。Root 与 p42_signed_bridge 已按固定 ref 完整阅读 Peer AR、BI 主证明，用于核对固定局部 IIC、原 return 事件及独立乘积法则的范围；GN 主作者本批未新读这两篇，它们不提供本批 \(\lambda_k\) 的替代律或宏观速率。

初始只读核对 main f477889e 时完整读取的 Ising 3.3.4 第 38 批报告记录了全第二源允许的线性几何源下界和真实首次失配图的线性方差预算。本批只按完整报告读取登记这些进展，没有将未新读的 LR／FMV 主证明当作上述 GN 的前提。其他 unit 的导航范围、固定提交和实际全文／选段读取保留在来源记录中。

| 原义务 | 本批后的状态 |
|---|---|
| O1：固定纯幂归一化与规定指数 | OPEN |
| O2：全部实网格的唯一同一场及全部混合矩 | OPEN |
| O3：该最终场的非高斯性 | OPEN；原 \(I_R\) 长臂平均、正捕获及最终场传递仍缺 |
| O4：同一最终场的完整 OS／Euclidean／聚类 | OPEN |
| O5：光滑完整 \(n\) 点层级、归一二点与全部共形协变 | OPEN |

后续主线继续研究同一个原加权长臂事件的球外电流混合与源响应成本。唯一 challenger 仍为固定 \(L\)、原平面、未改变参考律的 fine-count KL；本批没有加入第三条路线。

## 7. 验证与发布

结构检查已通过：1,390个canonical文件、136条当前记录、281个claims、66个sources；930个当前依赖路径、925个blob pins、3,328个Markdown本地链接、13个负控制，以及10组／46个恢复成员通过。它核对声明结构、链接、pins与恢复字节，不认证解析证明或依赖声明完整性。本批作者正文、原始作者账与最终独立审稿／台账均按冻结字节保留，无需导航衍生版。

### 已发生的内容提交与完整回读

内容提交 [ef70d6d6ebb4bd091c7ea62b7b658976a15baf22](https://github.com/TheorySwampland/ising-model/commit/ef70d6d6ebb4bd091c7ea62b7b658976a15baf22) 已于 2026-10-09T11:49:48Z 使用最新实际parent e632ef49cece3a9f78ad1ef7002bb90f9c820cd0、expected-head及force:false成功更新远端main；tree为 6ed8c6ca2ebb4ef755224e0f1e6e5dd7a380566e。随后于 2026-10-09 11:52:30 UTC 完成不可变回读。

12个变更文件的全部正文与blob均精确匹配；新增7个，零删除、零范围外变化。完整父子tree的SHA／type／mode逐项核对，差异精确限于本unit及必要祖先tree。内容parent保留P45回执之后其他unit的857项叶变化。新own subtree为 4195f92dfd1471dd6ca2d4729d64932d9ed9ba83，1,390个canonical文件相对该提交重打包差异为零。

冻结作者正文、原始作者台账与本轮最终独立审稿／台账均按原字节保留；作者的历史pending与远端观察范围没有改写。采用仅限本批27组新独审所核定的明确结论，原事件均值、正捕获与原始O1–O5仍未闭合。

当前回执只记录已经发生的内容发布和核验，自身承载提交与后续回读在实际发生后另记，不预填未来hash。见[机器回执](ns-current-event-target-balls-2026-10-09.json)。原始O1–O5全部开放。

