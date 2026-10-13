# 原同记录中心化核：局部链矩尝试的未闭合节点

2026-10-13 UTC；独立形成者 /root/overlap_subdivision_review，Ising 3.3.9。此文件在 NGP 最终整票、delivery 的本人实际全文阅读及 90 LF 实际作者接受闭合之后新写。**本段没有得到严格强于 NOM 的已证原均值估计，没有支付 NE7 的一致常数，也不是新的静态充分费用反例包。** 它保存一次具体有限组合尝试、其可核算的条件性增益，以及一个不能用于证明它的递推步骤。未闭合部分明确保持未闭合，不请求把本节点预签为新的正振幅定理。

## 1. 原合同与尚未改变的费用

保持原临界自由态、充分大的任意实 R 和完整 Gaussian：
\[
w_R(x)=e^{-|x|_2^2/(2R^2)},\quad F_R=G_cw_R,\quad
\lambda_R=F_R(0),\quad V_R=w_R^{\mathsf T}G_cw_R,\quad
\mathcal B_R=\sum_z e^{-|z|_2^2/(4R^2)}G_c(z)^2,\quad
n_R=b_0\lambda_R/\mathcal B_R.
\]
Q_R 先按 w_R(a)w_R(b)G_c(a-b)/V_R 抽有序物理 marks，再抽一条原 sourced integer current；S、xi 是该条 current 的完整 odd 源组件及其完整奇边集，N=|S|。a=b 时源奇偶抵消，但物理根仍在。事件始终为旧的
\[
\mathcal A_R=\{S\subset Q_{M_0R},\ \sum_{x\in S}w_R(x)>n_R\},
\qquad Q_R(\mathcal A_R)\ge\eta_0>0.
\]
原目标保留有序核对和 x=y：
\[
\Theta_R=E_{Q_R}\!\left[\mathbf1_{\mathcal A_R}
\frac{R^3}{\lambda_RN^2}
\sum_{\substack{x,y\in S\\ |x-y|_\infty<R}}G_c(x-y)\right].
\tag{Old1}
\]
NGP 已付的是原计数一阶势与中心化恒等式。令 mu=1_S/N、p=Q_R(A_R)、q=E[1_A mu]、m=q/p，则
\[
\Theta_R=\mathcal V_R+b_R-t_R,\qquad
\mathcal V_R=\frac{R^3}{\lambda_R}E\!\left[
\mathbf1_{\mathcal A_R}\frac{\|1_S-Nm\|_{G_c}^2}{N^2}\right],
\quad 0\le b_R\le C_G,\quad 0\le t_R\le C_Mp.
\tag{Old2}
\]
PSD 用于完整临界 G_c；先得到完整范数，随后才减远程项。每个原 anchored marked shape 下的 Gaussian 平移平均支付 q 的一阶势；它没有把同一 shape 的二阶自能变成两个独立记录的 NN' 分母。这里不重证或重计这些旧结果。

旧 NOM 的全阶局部矩和空间求和给，记 L_R=1+log B_R，
\[
\Theta_R\le C\min\left\{
\frac{R^3\mathcal B_R^2L_R^2}{\lambda_R^2},\quad
\frac{R^3\mathcal B_R^{1/2}L_R}{\lambda_R^{3/2}},\quad
\hbox{NOM 保留的其他旧费用}\right\}.
\tag{Old3}
\]
本段没有改变 Old3。特别是未把 L_R 或任何 bubble 比值宣布为一致常数。

## 2. 实际核过的两条旧捷径

NKA 第 5 节已经证明完整局部 partition 因子 0<kappa_u(S)<=1，并有显式短回路衰减。本人本段实际回读第 3–6 节，确认这不是新的可用增量。RN 始终为
\[
\frac{dQ_R}{dQ_{R,u}}(a,b,S,\xi)
=\frac{V_{R,u}}{V_R}e^{u|\xi|}\kappa_u(S),\qquad
\tanh\beta(u)=e^{-u}\tanh\beta_c.
\tag{Old4}
\]
单独丢掉 kappa 或重新选 Laplace 系数，不支付它与完整原几何、同事件及临界核的联合平均。

NMT 的负质量矩尺度是 ell_R=lambda_R/B_R，不是 lambda_R：对 0<alpha<1，E(ell_R/N)^alpha 有既有界。NCP 的另一旧界为 E N^{-2}<=C[1+log min(B_R,sqrt(lambda_R))]/lambda_R。两者都未给本段想用的原局部计数与随机逆质量的更强联合估计；不能把负矩的归一化尺度改大。

## 3. 尝试的有限原 native 链估计——尚未证明

取任意有限连通简单零场正耦合 Ising 图 H，G_H 为其真实两点函数。P_H^{a triangle b} 是一条原 current 的真实源归一化概率，S_a^odd 是它的完整 odd 根组件。所有物理 a,b 及查询 x_1,...,x_j 可重复。考虑是否存在与 H、源、j 无关的 c_*<infinity，使
\[
\begin{split}
&G_H(a,b)\,P_H^{a\triangle b}
      (x_1,\ldots,x_j\in S_a^{\rm odd})\\
&\qquad\le c_*^j\sum_{\pi\in\mathfrak S_j}
G_H(a,x_{\pi(1)})
\left(\prod_{i=1}^{j-1}G_H(x_{\pi(i)},x_{\pi(i+1)})\right)
G_H(x_{\pi(j)},b).
\end{split}
\tag{Try1 — OPEN}
\]
这是真正额外的有限多点结论，不是 OM/NOM 已付式的改名。它只作待证命题；本节点没有断言它对所有图为真，也没有给出它的反例。j=1 的已有 singleton 比较、j=2 的两条链比较可以通过在分子增加独立 vacuum 后使用旧精确公式得到；这不自动证明任意 j。

试探理由是原连通 odd 组件有从 a 到 b 的 Euler trail（重复根时闭合），可按查询的访问次序切段。但“存在一条覆盖所有边的 trail”只给图论分解。选择依赖当前颜色的 trail 后，缺少可逆且保权的多 current 分配；切段后的 partition 因子和重计也没有免费消失。本人未把它写成 switching 的既有推论。

## 4. 若 Try1 成立，增加的才是什么

本节每一步都以尚未证明的 Try1 为前提，因而**不是已取得的新尺度上界**。给有限全正 w、F=G_Hw、V=w^T G_Hw，并将 j 个查询在 D 中求和、a,b 按同一个原有序 pair prior 求和，Try1 会给
\[
E_{Q_{w,H}}|S\cap D|^j
\le \frac{c_*^j j!}{V}\,F_D^{\mathsf T}G_{H,D}^{j-1}F_D.
\tag{Try2 — CONDITIONAL}
\]
没有 q-rate 适配限制被默默加入原法，也没有 vacuum 大小进入分母。固定 R,j,D 后才用旧完整 native 记录通过和局部有限计数取自由盒极限；不交换 j 趋无穷与盒极限。原 Gaussian、临界 G_c 和事件阈值保持不变。

与 NOM 的块分解完全相同地使用 Try2，令
\[
\widehat a_{j,R}=(c_*^j j!)^{1/(j-1)}
\lambda_R^{1/(j-1)} n_R^{-j/(j-1)},\qquad j\ge2.
\]
j!<=j^j 给 (c_*^j j!)^{1/(j-1)}<=C_{c_*}j。选 j=2+ceil(log^+(lambda_R/n_R))，便条件性得到 inf_j widehat a_{j,R}<=C L_R/n_R。这里所需的新信息是 Try1 的 factorial 而非 (2j)! 增长，绝非只再换一个已付矩阶数。

因此，**仅在 Try1 已另外证明的情况下**，旧 NOM 的 dyadic bubble 求和和红外截帽步骤会推出
\[
\Theta_R\le C\min\left\{
\frac{R^3\mathcal B_R^2L_R}{\lambda_R^2},\quad
\frac{R^3\mathcal B_R^{1/2}L_R^{1/2}}{\lambda_R^{3/2}}\right\}.
\tag{Try3 — CONDITIONAL}
\]
若 B_R 发散，两个显示费用相对 Old3 对应项分别有 1/L_R 与 1/sqrt(L_R) 的增益；未证明 B_R 必发散，也未把 Try3 宣布为一致常数。Old2 只会相应给中心化费用的同阶条件界，不能再增签一项无条件支付。此处记录这些系数是为了准确辨认待证有限估计的效力和上限。

## 5. 一个实际失败的递推步骤

本段尝试把旧公共根单点分源不等式用于剩余多个访问点。这一步一般不成立，不能充当 Try1 的证明。

精确取一个四边形 a-v-b-z-a，各边同一有限耦合 J>0，tau=tanh J、r=tau^2<=1/16。A={a,b}。对独立两 currents 的源组合 (A,A)、(A,empty)、(empty,empty)，令 C_a 为**完整正支撑并图**的 a 根组件，写
\[
D_{B,C}=P_H^{B,C}(v,z\in C_a).
\]
这里仅检验旧单点分源方法的多点延伸；这些辅助双 current 概率不是原单 current 的 S 或 Q_R。

每条 A-current 的 odd 图恰为两条长 2 的 a-b 路径之一，权相同，因而各为 1/2。两条独立 A-currents 选择不同路径的概率为 1/2，届时并图包含整个四边形，所以 D_{A,A}>=1/2。

单个 vacuum 的 odd 图为空或全环；全环概率 tau^4/(1+tau^4)=r^2/(1+r^2)。给定 odd 图，每条偶边计数的零值概率为 sech J，各边条件独立。给定 A-current 选了经过 v 的路径，缺少的 z 在并图中仍未访问，当且仅当 vacuum 的 odd 图为空，且另一路的两条边在两 currents 中都为零。故
\[
D_{A,\varnothing}
=1-\frac{(\operatorname{sech}J)^4}{1+\tau^4}
=1-\frac{(1-r)^2}{1+r^2}
=\frac{2r}{1+r^2}.
\tag{Failed-step calculation}
\]
另一条源路径给同式。正偶整数已经保留，不是只算两个 odd 路径并集。由于 D_{empty,empty}>=0，
\[
2D_{A,\varnothing}-D_{\varnothing,\varnothing}
\le4r\le\frac14<\frac12\le D_{A,A}.
\]
因此单点公共根分源式不能直接换成“v,z 均访问”事件。旧 3.3.2 OC5 恰只陈述单点形式，没有被本计算反驳；本段也没有反驳 Try1。四边形取的是明示弱耦合有限参数，不是原三维 J_c 的尺度族，更不是原 Theta_R、actual L 或正振幅的反例。没有全库／全球首次主张。

## 6. 当前结论和下一项

已完成的是辨认一项确会改进 NOM 的额外有限估计，以及排除一次看似直接、实际上不合法的多点递推。Try1 的保权组合证明仍缺；不能由 Euler trail 存在、source-plus-vacuum 的一二点公式、普通完备记录的颜色后验或 NGP 平移一阶势来补签。没有新 NE7 总费用、原中心化近窗一阶常数或正第四幅度结论。

若继续此支，需要真实保留多点约束及计数权的有限 splitting，而不是把上述失败的不等式改个名字。若该有限估计无法推进，应直接保留此未闭合状态，不将条件性 Try3 放入已证明结果表。

## 7. 本段实际读域、来源与形成顺序

| 对象 | 本段实际读取，及用途 |
|---|---|
| NOM 主稿，Git fe114cffc76425a5d4bdb79090b584ea2e20247b | 全文 390 LF，1–200 / 201–390，c36b37 / 247067；原局部矩、系数、块分解、核求和和限序。 |
| NMT 主稿，Git 5ad7e458f64370f09736db1a2f332cbbea56b368 | 仅 1–150 / 596 LF，c60e10；负矩归一化与旧范围，不声称新全文。 |
| NCP 主稿，Git 927ae2636b0ccf5376c764bfde22bc1b9783519c | 仅 1–180 / 311 LF，4123fb；物理根／计数根差别与逆质量旧界。 |
| NKA-v2，Git bf702e69f0b7d4ea26a3446945ce555c4b6c69cb | 仅 50–202 / 340 LF，565fd0，另关键词定位 9a99cf；完整 RN 与 kappa 旧支付。 |
| NIP，Git 6714cf2b01a529aeeff39308680e5aae55745e76 | 全文 340 LF，1–188 / 188–340，3259e4 / 7cad85；内部路径负载和一般路径的未付联合。 |
| OM，Git 453bb1a9849a4697717470f5b80b214584a3deb8 | 仅 1–200 / 732 LF，924005；精确原 Q_k、source-homogeneous 矩及 sqrt-mass 而非 mass 指数范围。本段未新读其后半证明／审票／接收。 |
| 3.3.2 OC，Git c4cbc0c1d3b02cab35718207508a6427d76f2d9a | 仅 1–180 / 477 LF，bacd20；OC4–7 的有限分源与访问式。其后窗口、整审、接收没有在本段新读或采用。其 subcritical susceptibility endpoint row 不是本 Q_R。 |
| APQ 报告，Git e8423826e26da443618eb9f1e2a39535956d1b02 | 全文报告 136 LF，0d0246；原全增广 sourced-plus-vacuum posterior 的导航。未读 APQ 主稿、整票、实际接收，未作 theorem 前提。 |
| NGP 闭环 | 本段开始前刚实际读最终 review 313 LF、delivery 437 LF，另实际接受及自读 90 LF；本新解析没有将其当作第二阶已付。新的 root adoption 95 LF 本段仅身份保护，没有本人正文阅读。 |
| 后冻结 intake | 旧 native-centered-kernel-postfreeze-intake-298991e8 两件已最终冻结；本段仅身份保护，不倒填 NGP 形成史，也不继承其 FPM/其他来源为新全读。 |

有限公开检索另发生三次：turn252、turn253、turn254，关键词为 random-current multipoint / backbone / factorial moments / Eulerian correlation。实际只得到搜索摘要和片段，没有在本段完整打开其中的新论文或证明。包括 Duminil-Copin 课程讲义 Courspeccot2.pdf 的 backbone 片段，以及 loop O(1) 的文献摘要。未从这些片段采用 Try1、任意阶局部矩或原临界混合定理；有限检索未定位到所需结论不等于断言文献不存在。未下载或新归档整段外部论文宽响应。

唯一形成者为本人。Parent 本段只给原同记录中心化均值目标和旧闭环状态，没有给本尝试的公式、例子或修补；本人向 parent 只发形成元状态，未发送未冻结推导。未指定新审者，未向潜在审者求补证。本人旧 NOM/NKA/NIP/NGP 作者及其他旧非作者审查身份不计成本段新票；本节点 0 张数学独审票。

所有数学为手工解析；未运行数学程序、数值实验、枚举、CAS 或收到的 helper。uv Python 仅用于文本、路径、JSON、时间和身份管理。只新增 scratch 文件；旧候选、整票、实际接收、repo/stage/remote、peer/shared 均不改，AGENTS2 正文未读。

原 input/problem.md 仍 OPEN：固定纯幂、全部实 mesh／Schwartz 混合矩、唯一非 Gaussian 场、OS/cluster 与完整允许有限像 Möbius/SCT 的联合目标未解决。完整 Gaussian 只是本路线的原态探针，不缩减全部 Schwartz 量词。本文件冻结只表示研究记录的字节和披露完整，不表示 Try1 已获证明或任何后续审查／采用／发布已经发生。
