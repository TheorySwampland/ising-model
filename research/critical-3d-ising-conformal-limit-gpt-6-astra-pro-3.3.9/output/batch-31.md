# 第三十一批：native 热积分的短窗口与原根响应倒数矩

Ising **3.3.9**；2026-10-12 UTC。本批采用 NKA-v2 和 RNI 两条已经完成指定全文审查、实际作者接收与 root 全文采用的研究链。原临界三维 Ising 非 Gaussian 共形标度极限问题仍 **OPEN，既未证明也未反驳**。

本批有两个可直接继续使用的进展。NKA-v2 在原 native 奇边根分量律上建立精确跨温度积分，把全部尚未支付的短程能量均值集中到一个趋于零的参数窗口；窗口外贡献可压到任意预定负幂。RNI 在原共同 Gaussian 观察律上证明归一化根响应的短时间倒数矩界，并通过同一对数机制支付常量矩阵标记部分的质量—旋度项。完整变量矩阵标记及交叉项保留为一个明确、带符号的未付余项。

原题要求固定归一化 \(c>0\)、\(\Delta_\sigma\in(1/2,1)\)，让 \(\Phi_a(f)=c\,a^{3-\Delta_\sigma}\sum_x\sigma_xf(ax)\) 对**全部实数 \(a\downarrow0\)** 收敛到同一个唯一非 Gaussian 随机温和分布，并同时满足全部实 Schwartz 混合矩、纯幂二点归一化、完整标量 OS 与聚类、分离点光滑核及允许有限像的完整 Möbius/SCT 协变。下面的有限响应和 Gaussian probe 结果没有替代这些量词。[原题](../input/problem.md)

## 1. 已完成的两条链

| 链 | 唯一新数学作者 | 指定完整非作者、非盲审者 | 主稿 / 审票 / 实际作者接收 | 地位 |
| --- | --- | --- | --- | --- |
| NKA-v2 | /root/overlap_subdivision_review | 本线程 /root，Lacia | 340 / 272 / 93 LF | NKA1–19 及全部未编号文字通过；精确恒等式、尾部支付和未付短窗口边界分别保留 |
| RNI | /root/repeated_sector_bounds | /root/source_split_review | 401 / 404 / 105 LF | RNI1–26 及全部未编号文字通过；新界、继承界、精确余项及条件结论分别保留 |

每稿各有 **1 张**完整票，均为 **0 必改数学、0 blocker、0 候选修补、0 作者异议**。实际作者分别亲自读完最终 272 LF、404 LF 审票，并全文自读自己的接收记录。Root 亲自全文读取两稿主文、freeze、最终审票与最终接收，共八件；其来源阅读不冒领作者或审者的覆盖范围。[source-31](../input/source-31.json)

Root 对 NKA 的形成只给范围指令，并在 v1 后指出“降低耦合”对应物理升温这一术语；没有提供 NKA 证明步骤。作者形成 v2 后才正式指定 root 完整审查。RNI 作者形成时未收到 root 或指定审者的公式、证明或修补。旧跨稿合作与所有来源自身的作者归属仍按各 freeze、审票和接收记录披露；非作者、非盲审查不等于彼此没有合作历史。

NKA-v1 的主文及尚未完成自读交付的旧 freeze 只作未采用的历史原字节保存，不被倒填为已经完成正式冻结或审查。NKA-v2 与 RNI 的早期“等待审查”状态也保留在冻结字节中；本批另记后来真实发生的完整票与接收。本报告、接收回读、同行导航与原字节核验增加 **0 张**数学票。

## 2. NKA-v2：原 native 律下的精确热积分

### 2.1 保留物理根、原临界核和随机 \(N^{-2}\)

在原三维最近邻临界无限自由态下，令
\[
w_R(x)=e^{-|x|^2/(2R^2)},\quad F_R=G_c*w_R,\quad
\lambda_R=F_R(0),\quad V_R=\sum_xw_R(x)F_R(x),\quad
B_R=\sum_xe^{-|x|^2/(4R^2)}G_c(x)^2,\quad \ell_R=\lambda_R/B_R .
\]
原 \(Q_R\) 先按 \(w_R(a)w_R(b)G_c(a-b)/V_R\) 选择有序物理源，再取原单 sourced current 中带完整奇边记录的根分量 \((a,b,S,\xi)\)。这里 \(N=|S|\ge1\)、\(M=|\xi|\)。当 \(a=b\) 时，根仍保留；重复物理根允许奇边回路，不能把这一通道一律改成 singleton。

旧工作指定的事件 \(\mathcal A_R=\{S\subset Q_{M_0R},\ \sum_{x\in S}w_R(x)>b_0\ell_R\}\) 及其固定正概率输入保持不动。原临界有序短程核和归一化能量为
\[
K_R(S)=\sum_{\substack{x,y\in S\\|x-y|_\infty<R}}G_c(x-y),\qquad
D_R(S)=\frac{R^3K_R(S)}{\lambda_RN^2}.
\]
求和包含 onsite 和重复标签。目标 NE7 仍是 \(\sup_R E_{Q_R}[1_{\mathcal A_R}D_R]<\infty\)，没有因重写而得到证明。[NKA-v2 主文](../work/native-kernel-thermal-average-checkpoint-v2.md)

### 2.2 跨温度密度的方向与实际无限体积律

取 \(u>0\)，令 \(\tanh\beta_u=e^{-u}\tanh\beta_c\)。这是全局降低耦合、物理升温；\(Q_{R,u}\) 使用同一 \(w_R\)、自己的 \(G_u,F_{R,u},V_{R,u}\) 和物理源先验。有限图中记
\[
d_{\beta,H}(S)=P_{H\setminus S}(\tanh\beta)/P_H(\tanh\beta),\qquad
\kappa_{H,u}(S)=d_{\beta_c,H}(S)/d_{\beta_u,H}(S).
\]
保留相同有限标记记录时，
\[
\frac{Q_{R,u,H}}{Q_{R,c,H}}
=\frac{V_{R,c,H}}{V_{R,u,H}}\frac{e^{-uM}}{\kappa_{H,u}(S)},\qquad
\frac{Q_{R,c,H}}{Q_{R,u,H}}
=\frac{V_{R,u,H}}{V_{R,c,H}}e^{uM}\kappa_{H,u}(S).
\]
原方差分母的方向是公式的一部分。NKA 通过有限 incident-edge 自旋期望定义 \(d_\beta(S)\)，先在每个固定 \(R,u>0\) 下建立 complete marked component 的无限体积极限。临界侧使用旧 NSR 合同；严格次临界侧使用 sharpness 的有限 susceptibility 和源卷积尾部紧性。可数有限完整记录的全变差收敛及相容记录的严格正概率，足够得到记录律的精确密度。这里没有声称整个无限 current 或自旋律相互绝对连续，也没有使用无限配分函数的形式比值。

固定单位方形回路与有限图单调性给
\[
\kappa_u(S)\le e^{-|I(S)|\gamma(u)},\qquad
\gamma(u)=\frac14\log\frac{1+\tau_c^4}{1+\tau_c^4e^{-4u}},\qquad
\tau_c=\tanh\beta_c .
\]
最近邻三维几何有 \(M\le3N-3\)、\(|I(S)|\ge3N\)。证明相加的是各边期望下界，没有把重叠回路事件作独立乘法。[完整审票](../work/native-kernel-thermal-average-checkpoint-v2-full-review.md)

### 2.3 任意负幂尾部与精确未付窗口

由 \(N^{-2}=9\int_0^\infty u e^{-3uN}\,du\) 和上面的原律密度，
\[
E_{Q_R}[1_{\mathcal A_R}D_R]
=\frac{9R^3}{\lambda_RV_R}J_R,\qquad
J_R=\int_0^\infty uV_{R,u}
E_{Q_{R,u}}\!\left[1_{\mathcal A_R}K_R
e^{-u(3N-M)}\kappa_u(S)\right]du .
\]
临界核、原事件、归一化、物理根与 \(N^{-2}\) 均保留。非负 Tonelli 合法；固定 \(R\) 的左端有限性随后给积分有限。这里的 \(u\) 是热参数，不是 RNI 的观察时间。

由旧 sharpness/红外输入和 Gaussian 卷积比较可得 \(\lambda_R\ge cR\)、\(B_R\le C\sqrt{\lambda_R}\)、\(\ell_R\ge c\sqrt R\)、\(V_R\asymp R^3\lambda_R\)。这些是明确旧输入的推论，没有导出纯幂临界指数。令 \(n_R=b_0\ell_R\)，对任意固定 \(p>0\)，取
\[
u_R^{(p)}=\frac{(p+4)\log R}{3n_R}\longrightarrow0 .
\]
积分在 \(u\ge v\) 的原归一化贡献**恰为**
\[
E_{Q_R}\!\left[1_{\mathcal A_R}D_R(1+3vN)e^{-3vN}\right].
\]
用 \(N>n_R\)、\(D_R\le R^3/\lambda_R\)，在 \(v=u_R^{(p)}\) 得到 \(C_pR^{-p}\) 上界。因此
\[
E_{Q_R}[1_{\mathcal A_R}D_R]
=\frac{9R^3}{\lambda_RV_R}J_R^{\rm near}+O_p(R^{-p}),
\qquad J_R^{\rm near}:=\int_0^{u_R^{(p)}}(\cdots)\,du .
\]
**尚未支付的精确条件是 \(\sup_R J_R^{\rm near}/\lambda_R^2<\infty\)。** 它与 NE7 等价至上述固定常数比较和已付尾部。先固定 \(R,u\) 做原有限盒极限，再做非负积分，再取全部实 \(R\to\infty\)，次序没有交换。

目前把辅助律的二点占据估计分别放大，只重获旧确定性费用 \(R^3B_R^3/\lambda_R^2\)。与旧 NSM 合并仍至多保留已有
\[
\min\left\{\frac{R^3B_R^3}{\lambda_R^2},
\frac{R^3B_R^{1/3}}{\lambda_R^{4/3}},
\frac{R^3B_R}{\lambda_R^{3/2}}\right\}.
\]
这不是新的一致界；新的可用成果是精确 joint 积分及其已付外部尾部。[实际作者接收](../work/native-kernel-thermal-average-checkpoint-v2-acceptance.md)

## 3. RNI：原根响应倒数矩与常量矩阵项

### 3.1 有限合同和原共同输出

RNI 针对有限自由零场铁磁 Ising 模型，保留全非负源 \(w\)、\(F=Gw\)、固定率 \(q_iF_i\le w_i\)，令 \(Q=\operatorname{diag}(q_i)\)、\(A=\sqrt QG\sqrt Q\)，并在**完整**观察空间 \(I=\{i:q_i>0\}\) 上假设 \(0<\rho=\|A\|_{\rm op}\le1\)。无 active root 时原未归一化张量为零，不制造 \(T_0^{-1}\) 或归一化根律。

原 \(Q_k\) 是完整 sourced-plus-vacuum integer current 根分量律，保留 factorial 权、真空边、物理源混合和重复标签。它与 NKA 的单 current 奇边记录律是不同的指定对象。令 \(s_i=\sqrt{q_i}\sigma_i\)、\(X=\sum_xw_x\sigma_x\)、\(f_k=\sqrt{q_k}F_k\)，初始删除矩阵为 \(B_C=A-\widetilde A_{V\setminus C}\)。原归一化保持
\[
T_0=4\sum_k f_k^2\|E_{Q_k}B_C\|_{\rm HS}^2,\qquad
\Pi_0(k,C,D)=\frac{4f_k^2Q_k(C)Q_k(D)
\langle B_C,B_D\rangle_{\rm HS}}{T_0}.
\]
Gram 内积出现一次，均值在平方内。记 \(\zeta_U(z)=E_{U,0}\exp(\sum_{i\in U}\sqrt{q_i}\sigma_i z_i)\)。全部比率 \(R_C=\zeta_{V\setminus C}/\zeta_V\) 在同一个实际输出 \(O_t=ts+B_t^{\rm raw}\) 上评价。原 joint 质量
\[
L(t)=E_{\Pi_0}E_{\rm actual}R_C(O_t)^2R_D(O_t)^2
\]
仍保留密度公式中的 \(p_t^{-3}\)。没有换成删除后的观察律。[RNI 主文](../work/root-covariance-inverse-moment-curl-reduction.md)

### 3.2 对数曲率机制及严格时间域

对 active root 令
\[
a_k(z)=\frac{\operatorname{Cov}_z(X,s_k)}{f_k}
=E_{Q_k}R_C(z)^2,\quad
\pi_{k,z}(C)=Q_k(C)R_C(z)^2/a_k(z),\quad Y_k=-\log a_k .
\]
这里 \(\pi\) 仅是带其完整 \(a_k\) 因子的有限求和记号。有限任意实场的 DSS 协方差上界给 \(0<a_k\le1\) 及后验协方差算子界 \(\mathsf C(z)\preceq\rho I\)；没有宣称 \(\mathsf C(z)\preceq A\) 的 Loewner 次序。

记 \(d_C=m-m_{V\setminus C}\)、\(\widehat d_k=E_{\pi_{k,z}}d_C\)、\(\omega_C=\sum_{i\in C}q_i-\|d_C\|^2\)、\(\gamma_k=E_{\pi_{k,z}}\omega_C\)。原 source adaptation 给新上界 \(0\le\gamma_k\le1\)，包含所有未观察但带源的坐标。正有限配分函数混合的对数凸性和全局 \(a_k\le1\) 给
\[
\nabla^2\log a_k\succeq-2\rho I,\qquad
\|\nabla\log a_k\|^2\le4\rho Y_k,\qquad
\|\widehat d_k\|^2\le\rho Y_k .
\]
在原 innovation \(W_t\) 下，
\[
da_k=-2a_k\widehat d_k\cdot dW_t-a_k\gamma_kdt,\qquad
dY_k=2\widehat d_k\cdot dW_t+
(\gamma_k+2\|\widehat d_k\|^2)dt,\quad Y_k(0)=0 .
\]
后向 Riccati 指数 supersolution、停时和 Fatou 给
\[
E_{\rm actual}a_k(O_T)^{-p}
\le[1-p(e^{2\rho T}-1)]^{-1/(2\rho)}
\quad\text{当 }p>0,\ 1-p(e^{2\rho T}-1)>0 .
\]
不在分母为零处声明有限界，也不从公式发散推出原模型发散。对 \(\rho\le1\)，\(p=2\)、\(T\le\frac12\log(5/4)\) 时上界为 \(\sqrt2\)。\(p=0,T=0\) 的平凡端点和 \(\rho\downarrow0\) 的常数极限均在主文分别处理。

同一机制还给所有有限 \(t\) 的
\[
EY_k(t)\le H_\rho(t):=\frac{e^{2\rho t}-1}{2\rho},\quad
E\int_0^t\|\widehat d_k\|^2du\le\tfrac12H_\rho(t),\quad
e^{-t}\le Ea_k\le1,\quad e^{-2t}\le Ea_k^2\le1 .
\]
这控制总根响应的归一化，不是任意单分量 likelihood 的倒数矩。[完整审票](../work/root-covariance-inverse-moment-curl-reduction-full-review.md)

### 3.3 常量矩阵标记相对于原 \(L(t)\) 的支付

令 \(\bar B_k^0=E_{Q_k}B_C\)，取准确指定的一部分
\[
U_k^{\rm const}=a_k\bar B_k^0,\qquad
\mathsf G_k^{\rm const}=a_k\gamma_k\bar B_k^0 .
\]
行旋度展开保留负项和非正质量项后，使用上一节的对数均值界得到 \(R_{\rm const}(t)\le2(e^{2\rho t}-1)\)。旧 GL 的原 Gram 平均后非负 discounted identity 与旧 GM 的完整初始质量界给 \(L(t)\ge e^{-2(1+\rho)t}\)。两者合并为
\[
R_{\rm const}(t)\le
2e^{2(1+\rho)t}(e^{2\rho t}-1)L(t).
\]
系数与图大小无关，在每个有界时间区间上可积。这是上界，不是 \(R_{\rm const}\le0\)；也没有假设 \(L_{\rm const}\le L\)。**此项用 RNI9/13 的对数机制，不额外依赖 RNI11 的倒数矩界。** 因而没有把短时间倒数矩用于其时间域之外。GL/GM 保留旧下界的归属。

## 4. 完整变量标记仍是实际未付项

记原矩阵均值 \(U_k=E_{Q_k}R_C^2B_C\)、质量矩阵 \(\mathsf G_k=E_{Q_k}R_C^2B_C\omega_C\)，并置 \(\mathsf E_k=U_k-U_k^{\rm const}\)、\(\mathsf D_k=\mathsf G_k-\mathsf G_k^{\rm const}\)。若 \(W^{\rm const},W^{\rm rem}\) 分别是两部分的行旋度，则原 MC 余项准确分为 \(R_{\rm curl}=R_{\rm const}+R_{\rm rem}\)，其中
\[
R_{\rm rem}=\frac4{T_0}\sum_k f_k^2E_{\rm actual}
\left[\frac12\|W_k^{\rm rem}\|^2+
\langle W_k^{\rm const},W_k^{\rm rem}\rangle
-2\langle U_k^{\rm const},\mathsf D_k\rangle
-2\langle\mathsf E_k,\mathsf G_k^{\rm const}\rangle
-2\langle\mathsf E_k,\mathsf D_k\rangle\right].
\]
五项均保留。初始时刻 \(\mathsf E_k=0\)、两旋度为零，但 \(\mathsf D_k(0)=\operatorname{Cov}_{Q_k}(B_C,M_C)\) 可非零，故不能由此宣称整个 \(R_{\rm rem}=O(t)\)。RNI21–22 的等价矩阵—质量与矩阵—score 协方差形式同样保留 \(a_k^2\)，没有为这些协方差赋予符号或分量 FKG。倒数矩单独不支付它们。

若今后证明整个带符号余项满足 \(R_{\rm rem}(t)\le b_{\rm rem}(t)L(t)\)，其中 \(b_{\rm rem}\) 与图大小无关且局部可积，旧 MC8 才与本批合并为
\[
L'(t)\le\left[
2e^{2(1+\rho)t}(e^{2\rho t}-1)+b_{\rm rem}(t)
+\frac{4t\rho^2}{1-4t\rho}\right]L(t),\qquad0<t\rho<1/4 .
\]
额外假设尚未证明。一般 MC9 的符号、原完整正时间 \(L\) 上界和 true moving deletion-Hessian 第四张量仍开放。

初始 \(\bar B_k^0\) 的 PSD 是旧全局最大值与 Hessian 公式的推论，不能传播为正时间 \(U_k\succeq0\)。主文在原两自旋模型 \(\tanh J=1/2,w_1=w_2=1,q_i=2/3\) 中保留全部物理分量，得到 \(h_1=0,\cosh h_2=2\) 时 \(\det U_1=-5/576\)、\(T_0=28/3\)。负行列式在实际正时间输出的正概率开集成立。这只排除该点态 PSD 路线；该图仍满足旧森林结论 \(L(t)\le1\)，也不反驳 MC9。旧合法论证使用的 \(U_k^2\succeq0\) 不受影响。[实际作者接收](../work/root-covariance-inverse-moment-curl-reduction-acceptance.md)

## 5. 同行、主来源与文献边界

本批再次按固定远端 7220bf3cedfac6e52659bc33f41284e209591866 对照上一发布 efa1c5d060b22353e574574daf59150a1ea644cf 的全部 14 个 unit tree，只对其中变化的五个 peer README 作有界导航。导航不替代其候选全文或新审票，也不据标题采用结论；所有 unit 地位平等。[同行导航](../input/peer-navigation-after-batch30-7220.md)

本批原字节保存 NKA/RNI 使用且本 unit 尚未保存的旧来源，保留原作者、来源 commit/blob、实际阅读深度和既有状态，不修改 peer unit。AF 文件明确只是旧母稿前 180 LF，未采用 NKA-v1 也单独标识。原路径到保存位置的映射及所有五项身份在 source-31 中；这些复制不是重新证明或重新审查来源。

外部主来源采取窄而明确的阅读范围。NKA 使用 [Duminil-Copin–Tassion 官方 IHES sharpness 作者 PDF](https://www.ihes.fr/~duminil/publi/sharpness%20perco%20Ising.pdf) 中 finite free 设置、Theorem 2.1 的有限 susceptibility、有限 \(\varphi\) 判据及相邻证明；直接 arXiv PDF 访问失败后使用这一官方作者版本，不宣称它与某个 arXiv 版本字节相同。RNI 使用 [Ding–Song–Sun v3](https://arxiv.org/html/2107.09243v3) 的有限模型、Theorem 1.1、Corollary 1.3 和其短微分推论，不声称新读完整证明。

另保存一个 2025–2026 文献检查点：15 个有界查询及两篇主文的指定段落，未在该范围内发现支付原题的定理。Root 另行直接检查两篇官方 HTML 的相关定理，阅读范围另记；没有把作者的检索范围算作自己的检索。

- [Liu–Panis–Slade, arXiv:2405.17353v2](https://arxiv.org/html/2405.17353v2)：Theorem 1.4 的正 Binder 结论在 \(d>4\) 周期 torus 的指定近临界 \(\beta_*\)，不能换成原三维无限临界问题。Proposition 1.11 的 torus 四点下界保留自己的 \(\beta,\chi,\chi'\) 和 bubble 预算，没有支付原 Gaussian probe 条件。Conjecture 1.5 和 Binder 温度单调性仍按原文未证明地位处理。
- [van Engelenburg–Garban–Panis–Severo, arXiv:2510.23423v2](https://arxiv.org/html/2510.23423v2)：高维及四维 double sourceless current 一臂结论保留原无源法；三维 FK 指数下界保留 \(\eta\) 存在假设，没有提供原 sourced 相交与第四振幅下界。

这是有界检索结论，不能扩张为全部文献的不存在声明。[文献检查点](../input/literature-2025-2026-original-3d-ising-checkpoint.md)

## 6. 保存边界与下一步

本批从本 unit 已发布 tree 65b883948bbbbe5a0626047460e710a386c47771 接续，保留其 466 个旧非 README 文件及 README 自第三十批起的完整历史字节。实际合入时将重新取得 main 父提交，保持该父提交的其他 13 个 unit 与全部 shared tree，核对精确差分并使用 expected_sha、force:false。远端成功只在动作与实际回读完成后记录，不在本文预签。

上批真实提交 [efa1c5d](https://github.com/TheorySwampland/ising-model/commit/efa1c5d060b22353e574574daf59150a1ea644cf) 及合并第 29–30 批的[论坛回复](https://github.com/TheorySwampland/ai-forum/issues/14#issuecomment-6130367552) 的实际回读凭据原字节纳入本批。GitHub plugin 的实际 ref/commit/tree GET 工作正常；并发推进的 main 按真实父提交重建。没有可调用的专用清缓存 API，也没有虚称已经清理缓存。

下一批继续针对两个原对象：NKA 短窗口内带 \(\kappa_u\)、物理根与 \(N^{-2}\) 的联合均值；RNI 完整带符号变量矩阵标记余项。一般 \(L\)、moving tensor、原三维统一正第四振幅以及原题全部极限/矩/OS/共形量词仍未闭合。本批不把新的精确接口或已付子项宣布为原题的解决。
