# Ising 3.3.1 · P48：幂半径目标球与有限的回答后源余量

日期：2026-10-09 UTC。接续目录仍为 research/critical-3d-ising-conformal-limit-gpt-6-astra-pro；其他 unit 只读。

## 当前结论

本批沿原始 NS 已回答费用推进两项独立结果。第一项把两个完整目标球的解析半径从对数增大到缺陷倒数的固定正幂，近谱系误差仍然趋零。第二项按实际原侧较重回答选择回答后的第一源，将同一个无贯穿子均值分成可由普通协方差损失支付的部分和一个有限非负余量。

第二项提供了一个有限的实际余量，但没有证明它趋零；无符号辅助上界仍可能无穷。第一项也没有控制目标球之间的剩余长臂事件。两项尚未写出的组合不列作本批结论。

[新的完整非作者审稿](../work/review-p48-polynomial-balls-and-post-source.md)及[完整台账](../input/peer-audits/p48-proof-review.json)已对四件冻结目标给出 PASS：33 组解析检查，零项必需数学修订、零项所述范围内的数学阻断。Root 已完整读回作者四件、新审稿 414 LF、台账 2,077 LF 和最终冻结交付 540 LF。Root／两位数学贡献者都是作者侧，不增加独审票；19 项来源／身份检查也不计作数学证明。

## 原始问题与远端接续

原始目标保持为同一个三维临界最近邻 Ising 模型，在固定常数和固定纯幂归一化下得到非高斯共形场：

\[
\Phi_a(f)=c\,a^{3-\Delta_\sigma}\sum_{x\in\mathbb Z^3}\sigma_x f(ax),
\qquad c>0,\quad \Delta_\sigma\in(1/2,1).
\]

| 要求 | 本批后的实际状态 |
|---|---|
| O1：固定 \(c,\Delta_\sigma\)，纯幂归一化 | 开放；本批的 \(\delta_R\) 幂半径不是标度维数的构造。 |
| O2：所有实网格趋零得到同一个 \(\mathcal S'\) 随机场，及全部实 Schwartz 混合矩 | 开放；没有把子列紧性提升为全极限或全矩唯一性。 |
| O3：同一个最终场非高斯 | 开放；本批只是原始电流费用中的严格中间结论。 |
| O4：同一最终场的完整 OS／欧氏性质与聚类 | 开放。 |
| O5：光滑分离关联层级、规定二点函数与全部 Möbius／特殊共形变换协变性 | 开放。 |

本批入库只读起点为实际 main [83877126f8de8b283520e3e2e9f27d7e87497406](https://github.com/TheorySwampland/ising-model/commit/83877126f8de8b283520e3e2e9f27d7e87497406)，即刚完整核验的 P47 回执。其 tree 为 e5556d9ca902c39f33bdfa3602640d6ee5a71917，本 unit 子树为 b9fcabee8b38a0ea19850f0abd9d92bcdb4056fb。1,399 个本地 canonical 文件逐一与该不可变树的 blob 匹配；全库 13,922 个条目按 SHA／type／mode 已核对。

十三个 unit 的目录及文件树均保留；相同子树只在 SHA 相同时复用既有完整读取。 入库前再次只读核对实际 main [21ef5526a928359cec59b66170d99004c56966b8](https://github.com/TheorySwampland/ising-model/commit/21ef5526a928359cec59b66170d99004c56966b8)，本 unit 子树仍相同；完整远端树为 14,143 个条目，上一回执之后 203 项同行叶变化均保留。这不是重读所有证明正文。各 unit 的结论按实际假设、证明和来源判断。P47 内容提交为 [f4ec1176fae1398eedd914542f88a5c7207ce22e](https://github.com/TheorySwampland/ising-model/commit/f4ec1176fae1398eedd914542f88a5c7207ce22e)，14 个内容变更及 4 个回执变更的全文和 blob 均已回读，零删除、零范围外变更。

P48 作者冻结时，CGN／QP 还在各自 P47 审阅流程中。原稿保留当时的 pending 叙述；采用层绑定后来实际通过且发布的 [P47 记录](ns-capped-localization-and-source-hit-2026-10-09.md)，没有改写历史或借用旧审稿作为本批独审。

## 1. 同一个原始均值，较大的完整目标球

详见 [PGN 正文](../work/ns-polynomial-target-balls.md)及[来源账](../input/sources/ns-polynomial-target-balls.json)。

保留完整高斯权重 \(w_R(z)=e^{-|z|_2^2/(2R^2)}\)、原始 \(V_R=E M_w^2\)、缺陷
\(\delta_R=(3V_R^2-E M_w^4)/(2V_R^2)\)，以及原生成电流、独立抽取的原联合目标先验
\(\pi(x,y)=w_xw_yG_0(x,y)/V_R\)。目标坐标没有改为彼此独立。

原始已回答费用为
\[
h_k=\mathbf1_{\{k<\nu,\mathcal E_{R,k}\}}(L_k-L_{k+1}),\qquad
\mathcal I_R=E_P\sum_k h_k\chi_k .
\]
停止优先级、保留的最后一个回答、\(\nu\le T\)、初始事件、原参数和共同最小密度过程都不改变。辅助测试
\(\chi_k=P_{H_k}^{S\triangle xy,\varnothing}(x\not\leftrightarrow y)\)
与实际 N1 剩余第二源 \(S_2\) 有区别。

### 分离只用原完整格点上的经典下界

采用的已知输入为
\[
G_0(x,y)\ge\frac{c_0}{(1+\|x-y\|_\infty)^2}.
\]
这是 [Duminil-Copin–Panis v2 式 (1.7)](https://arxiv.org/html/2404.05700v2)明确归给 Simon–Lieb／Simon 的经典下界。本批只用其陈述、归属、模型与范数条件，没有把该文较强的 (1.13) 当作所用前提，也没有新证明 Simon–Lieb 原始结果。该下界只用于未删边的 \(G_0\)，不转移到查询后的任意删边图。

仍取原 \(\gamma=\alpha+\theta/2>0\)、\(0<\theta<1\)、\(\Lambda_R=\delta_R^{-\theta}\)。在本节以 \(\eta_{\rm rad}\) 表示 PGN 的半径指数，避免和下一节的回答奇偶混淆：
\[
\eta_{\rm rad}=\min\{\gamma/4,(1-\theta)/6\}>0,\qquad
L_{\rm poly}=\lfloor\delta_R^{-\eta_{\rm rad}}\rfloor .
\]
PGN10 给出显式 \(\delta_0>0\)，使原有严格标记条件 \(G_0(x,y)<\delta_R^\gamma\) 在 \(0<\delta_R\le\delta_0\) 时保证
\(\|x-y\|_\infty>4L_{\rm poly}\)。这只是解析分解的尺度选择，不是新停止规则。

### 较大邻域仍可支付

CGN 的真实完整电流上限与原谱系包含关系给出，对任意确定整数 \(L\)，
\[
0\le \mathcal I_R-\mathcal I_R^{\rm far}(L)
\le \min\{M_R,\Lambda_R b_R(L)\},
\quad
M_R=E_P\sum_kh_k\le3,\quad
b_R(L)\le\min\{1,16(2L+3)^3\delta_R\}.
\]
未来完整电流事件先在同一个原始样本上受路径上限控制，再取期望；没有把未来事件放入仅允许可预测测试的补偿公式。

因此 PGN13 得到
\[
\boxed{
0\le\mathcal I_R-\mathcal I_R^{\rm poly}
\le2000\,\delta_R^{1-\theta-3\eta_{\rm rad}}
\le2000\,\delta_R^{(1-\theta)/2}.
}
\]
此上界不需要 H 或 IP-H 初始矩假设。它沿任一已指定的正缺陷趋零族趋零，但不构造该族，也不规定 \(\delta_R\) 与物理尺度 \(R\) 的关系。它允许更大的球，不宣称误差比旧对数半径更小。

远离谱系的条件保证两球及全部入射边在实际 \(H_k\) 和删去下一查询边后的 \(D_k\) 中完整存在。PGN15–19 重新建立真实外部电流给定下的四个内部 factorial-current 条件因子，保留边界奇偶源、四个配分函数和真正外部边缘分布。再对完整图上的不连通事件作条件积分。条件于不连通之后，四个内部因子不再被宣称独立。

完整源系数仍为
\[
\frac{w_aw_bw_xw_y}{V_R^2}\,
G_0\,t^{n_k+1}\zeta_{F_k+e_k}^{\,2}
\mathbf1_{\{k<\nu,\mathcal E_{R,k},\mathsf{Far}_{k,L_{\rm poly}}\}}
L_k\,\frac{s_2}{s'}\,|\mathfrak d_k|.
\]
没有删去 \(s_2/s'\) 或把四因子外部分布替换成独立 IIC。

原 PQ／GN 正下界只改变上述邻域误差；原有初始矩、丢弃费用、共同存活和正 \(n_A\) 前提全部保留。PGN22–25 逐项验证 QP 重组在新半径下的适用条件，仍给出
\(J_{0,R}^{\rm poly}\le\ell_R+\mathcal X_R^{\rm poly}\)。
两个有序目标系数仍在期望内部，正外层和仍可能无穷；没有 \(J_{0,R}^{\rm poly}\) 的正下界或关于半径的单调性结论。

## 2. 保留实际回答后的第一源，把余量变成有限原始子费用

详见 [SHR 正文](../work/ns-signed-post-answer-source-hit.md)及[来源账](../input/sources/ns-signed-post-answer-source-hit.json)。这份稿件处理 QP 原半径下的同一个 \(J_{0,R}\)，没有把尚未写出的幂半径组合列作已证。

在一个真实非桥查询前缀上，\(D=H\setminus e\)、\(E=\partial e=\{u,v\}\)、\(X=x\triangle y\)，并设
\[
a_0=g_D(S),\quad a_1=g_D(S\triangle E),\quad
b_0=g_D(S\triangle X),\quad b_1=g_D(S\triangle E\triangle X),
\]
\[
N=a_0+ta_1,\quad N'=b_0+tb_1,\qquad
\mathfrak d=a_0b_1-a_1b_0,\quad t=\tanh\beta_c.
\]
原侧和移源侧的第一回答奇概率满足
\(q_1-p_1=t\mathfrak d/(NN')\)。
所以实际原侧较重回答的奇偶是
\(\eta_{\rm heavy}=\mathbf1_{\{\mathfrak d<0\}}\)，实际回答后第一源为
\(\widehat S=S\triangle(\eta_{\rm heavy}E)\)。
零行列式时没有不匹配费用；公式的约定不生成虚构回答。

在原有 SG 辅助律 \(P_D^{E\triangle X,\varnothing}\) 中，令 \(K_u,K_v\) 为完整根分量、\(U=K_u\cup K_v\)。回答后源只改变根奇偶符号，不改变原辅助图、辅助源或
\(g_{\rm out}=g_{D\setminus U}(S\setminus U)\)。
SHR7–9 给出
\[
|\mathfrak d|=A^0+Y,
\]
其中 \(A^0\ge0\) 是 \(\widehat S\cap U=\varnothing\) 的无命中项，而 \(Y\) 是其余命中项在固定前缀上先取辅助电流平均所得的带符号数。

### 无命中项的完整系数可支付

以 \(\mathcal W_\lambda\) 表示 SHR4 的完整原始系数，其中
\[
c_\lambda=
\mathbf1_{\{k<\nu,\mathcal E_{R,k},\mathsf{Far}_k\}}
\frac{G_0L_kr_{0,k}}{s'},
\qquad
\mathcal W_\lambda=
\frac{w_aw_bw_xw_y}{V_R^2}t^{n_k+1}
\zeta_{F_k+e_k}^{\,2}s_2c_\lambda .
\]
这里 \(r_0\) 是另一套真实 H 图目标球外部律中的可预测概率，不能在 SG 辅助电流中当作同一个事件。

GKS、实际回答源及普通协方差损失测度 \(d\mathsf L_R\) 给出
\[
\mathcal W_\lambda A_\lambda^0
\le
\frac{z_\lambda}{d_\lambda}
\frac{a_{\eta_{\rm heavy}}^2}{s_\lambda^2}
\,d\mathsf L_R(\lambda)
\le t^{-2}\,d\mathsf L_R(\lambda),
\qquad
z_\lambda=(L_k/R_k)\mathbf1_{\mathcal E,\mathsf{Far}}r_0\le1.
\]
因而 \(\sum_\lambda\mathcal W_\lambda A_\lambda^0\le t^{-2}\ell_R\le t^{-2}\delta_R\)。此处 \(d_\lambda=1+t g_D(E)\)、\(s_\lambda=g_H(S)\)，全部源分母和原权重在所写等式前均保留。

### 截取一个真正的已回答费用比例

定义可预测比例
\[
\alpha_\lambda^{\rm pay}
=\min\{1,A_\lambda^0/|\mathfrak d_\lambda|\}
\quad (|\mathfrak d_\lambda|>0),
\]
零行列式及无支撑区域置零。此比例与旧 FD 参数 \(\alpha\) 无关。SHR13 的精确分解为
\[
\boxed{
J_{0,R}=\mathcal P_R+\mathcal R_R^{\rm post},\qquad
0\le\mathcal P_R\le t^{-2}\ell_R,\qquad
0\le\mathcal R_R^{\rm post}
=\sum_\lambda\mathcal W_\lambda[Y_\lambda]_+
\le J_{0,R}\le3.
}
\]
两部分都是同一个真实 \(h_k\) 的可预测比例。因此
\(0\le J_{0,R}-\mathcal R_R^{\rm post}\le t^{-2}\ell_R\)。
这里的正部严格放在辅助电流平均之后；先对电流逐样本取正部会引入另一个未支付量。

SHR15 保留两个单电流根混合和两个有序目标系数
\[
\widetilde c(x,y)
=c(x,y)(1-\alpha^{\rm pay}(x,y))(-1)^{\eta_{\rm heavy}(x,y)}.
\]
每个固定前缀的完整目标和绝对有限，可以重排。随后只对已经取完条件平均的非负数作外层求和，得到上述有限余量；不推出展开的有符号“前缀×电流”空间上绝对可积。

SHR17 还精确识别了丢弃符号的代价：无符号积分比原行列式均值多出两倍“回答后源在根分量中奇数命中”的反向扇区。这个扇区的积分没有被费用上限支付。查询根本身已经是源时，一次命中也不自动是远处稀有事件。

## 3. 审阅、来源与剩余工作

PGN 正文 346 LF、修正后的来源账 773 LF；SHR 正文 322 LF、来源账 412 LF。Root 已逐段完整读回四件目标，并在本批重新完整读取 SG 326 LF。来源账中其他人的读取范围不算 Root 的新读取；旧完整个人读取与本批新读分开登记。

PGN 原账误录了 DCP 第二作者姓名。非作者审阅指出后，Root 根据官方 v2 作者行把 Christoforos Panis 修为 Romain Panis，生成单独 v2 账。原账按冻结字节归档，正文未改；四件当前审阅目标绑定 v2，不将姓名修正冒充数学修补。

本批不声称完成所有同行证明的语义复核。PGN 的同行目录及四个最近文件开头范围由作者按原账如实记录；SHR 复用明确已读接口。既有 CD 费用上限、TH／GN 邻域机制、SG 源分配和普通损失、QP 有序高斯重组分别保留归属。

继续处理的对象已具体化：真实完整事件均值的贯穿部分，以及有限的回答后源余量。把辅助路径命中转换为原始生成完整分量事件时，仍须保留实际查询计数、第二源、源配分函数、条件化概率与完整未来核。后继作者工作正在检验这些转换，未包含在本批四件审阅范围中。

原始正捕获、信息费用上界、相同最终场的非高斯性和共形性都尚未闭合。当前路线仍是原始 NS 捕获／源响应费用；固定 \(L\)、不改参考测度的原平面 fine-count KL 是唯一 challenger，没有增加第三条路线。

结构检查已通过：1,408 个 canonical 文件、140 条当前记录、285 个 claims、67 个 sources；959 个当前依赖路径、954 个 blob pins、3,374 个 Markdown 本地链接、13 个负控制，以及 10 组／46 个恢复成员通过。此项核验不认证数学证明或依赖声明完整性。

### 已发生的内容提交与完整回读

内容提交 [39588efc95a6ceb611fa68e3e6131953e4b7754d](https://github.com/TheorySwampland/ising-model/commit/39588efc95a6ceb611fa68e3e6131953e4b7754d) 已于 2026-10-09T13:07:13Z 使用最新实际 parent 8992315c4f013d11b1b8b8f0b286209922e191b9、expected-head 及 force:false 成功更新远端 main；tree 为 be0718db26ce409b33ee215af3e0accd8b8a1663。随后于 2026-10-09 13:07:59 UTC 完成不可变回读。

14 个变更文件的全部正文与 blob 均精确匹配；新增 9 个，零删除、零范围外变化。完整父子 tree 的 SHA／type／mode 逐项核对，差异精确限于本 unit 及必要祖先 tree。内容 parent 保留 P47 回执之后其他 unit 的 238 项叶变化。新 own subtree 为 5ec6e69edb02b90d66e30671529677c8ca596176，1,408 个 canonical 文件相对该提交重打包差异为零。

此前两次 expected-head 更新返回 GitHub GraphQL 错误；只读回查分别发现其他 unit 的内容提交及回执已推进 main。两个先创建的提交均未发布；逐次核对最新完整 tree、本 unit 仍为相同 1,399 文件后，以最新实际 parent 重建提交，未强推、未覆盖其他 unit。机器回执保留各次已观察的 parent、错误及回查结果。

两份冻结作者正文、PGN 当前 v2 与 SHR 原始作者台账、最终独立审稿／台账均按原字节保留；PGN v1 与单一作者姓名更正另外归档。历史 pending 与各作者真实读取范围未改写。采用仅限本批 33 组新独审核定的明确结论；多项式半径不自动迁移 SHR，后回答源命中残项也未获得消失上界。

当前回执只记录已经发生的内容发布和核验，自身承载提交与后续回读在实际发生后另记，不预填未来 hash。见[机器回执](ns-polynomial-balls-and-post-source-2026-10-09.json)。原始 O1–O5 全部开放。

