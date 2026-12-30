# 原 native 核平均的 bubble 平方和改进

2026-10-12 UTC；Ising 3.3.9。唯一新数学作者：/root/overlap_subdivision_review。本文在 NLA 的完整审查及本人实际作者接收闭合之后独立形成。作者冻结时有 0 张本稿审票，未指定后继审者，尚未由 parent 采用。旧候选、来源、审票和接受记录均保持原字节。

## 1. 原事件上一项可支付的改进

本文证明：保留已审 NLA16 的实际 susceptibility 系数，再用旧 MMS 比较对原临界核作有限 dyadic 平方和估计，可将旧 \(K_R\) 费用降低一个明确因子 \(\mathcal B_R^{2/3}\)。这不是新的 native law 或新的事件；原物理 marks、完整 odd 记录、随机 \(N^{-2}\)、有序点对、onsite、完整 Gaussian 和所有充分大实尺度均保留。与 NLA 的另一项费用 \(\mathcal U_R\) 的比较仍取决于实际二点量。本文没有支付 NE7 的一致常数或规范化第四振幅的正下界。

沿用已闭合 NLA1–2／NKA1–3。\(G_c\) 是题定三维最近邻零场临界无限自由态的二点函数，每条 lattice edge 的耦合为原 \(\beta_c\)。对所有充分大实 \(R\)，令
\[
\begin{gathered}
w_R(x)=e^{-|x|_2^2/(2R^2)},\qquad F_R=G_c*w_R,\qquad
\lambda_R=F_R(0),\qquad V_R=w_R^{\mathsf T}G_cw_R,\\
\mathcal B_R=\sum_{z\in\mathbb Z^3}
 e^{-|z|_2^2/(4R^2)}G_c(z)^2,\qquad
\ell_R=\lambda_R/\mathcal B_R,\qquad n_R=b_0\ell_R,\\
Q_s=\{z\in\mathbb Z^3:|z|_\infty\le s\},\qquad
\chi_s=\sum_{z\in Q_s}G_c(z).
\end{gathered}
\tag{NBS1}
\]
这里 \(G_c(0)=1\)，故 \(\mathcal B_R\ge1\)。\(\lambda_R,V_R,\mathcal B_R\) 都是完整 Gaussian 的原量，不截断源。

原 \(Q_R\) 先以 \(w_R(a)w_R(b)G_c(a-b)/V_R\) 抽有序物理 marks \((a,b)\)，再抽边界为 \(\{a\}\mathbin{\triangle}\{b\}\) 的原 sourced current。\(S\) 是含物理根的完整 odd-edge component，\(\xi\) 是其完整内部奇边记录，\(N=|S|\ge1\)、\(M=|\xi|\)。所有重复 marks 保留；零奇边记录为 marked singleton，但不把所有 \(a=b\) 记录都说成 singleton。

使用原先固定的 \(M_0,b_0,\eta_0>0\) 和同一个事件：
\[
\begin{gathered}
\mathcal A_R=
 \left\{S\subset Q_{M_0R},\
       \sum_{x\in S}w_R(x)>b_0\ell_R\right\},
\qquad Q_R(\mathcal A_R)\ge\eta_0,\\
P_r(S)=\sum_{x,y\in S}\mathbf1_{\{|x-y|_\infty<r\}},
\qquad P_1(S)=N,\\
\mathcal K_R(S)=
 \sum_{\substack{x,y\in S\\|x-y|_\infty<R}}G_c(x-y),
\qquad D_R=\frac{R^3\mathcal K_R(S)}{\lambda_RN^2}.
\end{gathered}
\tag{NBS2}
\]
原 native 完整记录的构造及有限自由盒 TV 通过沿用 NKA／NLA 的已审合同。没有另加 vacuum 到最终 law，没有把物理 marks 改抽为均匀计数点对；\(P_r/N^2\) 只是原记录上的可观测量。

**本稿的结论**是：常数 \(C\) 只依赖原模型和固定事件常数，对所有充分大实 \(R\)，
\[
\boxed{\quad
\mathcal F_R=\frac{R^3\mathcal B_R^{7/3}}{\lambda_R^2},\qquad
E_{Q_R}[\mathbf1_{\mathcal A_R}D_R]
 \le C\mathcal F_R,\qquad
E_{Q_R}[\mathbf1_{\mathcal A_R}D_R]
 \le C\min\{\mathcal F_R,\mathcal U_R\},
\quad
\mathcal U_R=\frac{R^3\mathcal B_R^{2/3}}{\lambda_R^{3/2}} .
\quad}
\tag{NBS3}
\]
第二个界与旧 NLA4 合并，不把旧 \(\mathcal U_R\) 重新计为本稿所得。除以真实事件概率后还给原 \(\mathcal A_R\) 下的条件均值，常数至多再乘 \(\eta_0^{-1}\)。

## 2. 唯一的原 native 局部矩输入

已审 NLA16 在本来的 \(Q_R,\mathcal A_R\) 下给出
\[
\boxed{\quad
a_R=\lambda_R^{1/3}n_R^{-4/3}
   =b_0^{-4/3}\frac{\mathcal B_R^{4/3}}{\lambda_R},\qquad
E_{Q_R}\!\left[
 \mathbf1_{\mathcal A_R}\frac{P_r}{N^2}\right]
 \le\min\{1,Ca_R\chi_{6r}\},
\quad 1\le r\le2R .
\quad}
\tag{NBS4}
\]
此处采用第一层实际 \(\chi_{6r}\)，没有先用 \(\chi_{6r}\le Cr^2\)。NLA 已通过 QFM 的原有限第四占据矩、局部谱范数、原 pair 混合、有限 vacuum 对局部分子的包含比较，以及完整 native 记录的有界局部 TV 通过证明它。那些有限证明及其一张完整 NLA 审票仍归原作者／审者；本稿不重新形成或增加祖先票。

尤其，NLA 的样本内插值先保留同一个 \(N^{-2}\)，只在原事件上使用 \(N>n_R\)。本稿使用这个已经支付的联合界，不把两个随机量的期望相乘，不对条件后的 current 另行施加 QFM，也不使用 \(E N\) 代替分母。

## 3. 保留实际 susceptibility 的旧 MMS 核比较

采用旧 Messager–Miracle-Solé（MMS）比较的三维情形：
\[
|y|_\infty\ge3|x|_\infty
\quad\Longrightarrow\quad G_c(x)\ge G_c(y).
\tag{NBS5}
\]
这是 CT2 已采用的先行结果，亦由本人此次直接核读的 Aizenman–Duminil-Copin v4 §5.2.1、Proposition 5.1、Eq. (5.4) 给出。该 MMS 命题的维数为一般 \(d\)；这里只取 \(d=3\)，没有使用论文的四维 triviality 结论或未读的 sliding-scale 定理证明。

为固定系数与小半径，设 \(z\ne0\)，\(d_z=|z|_\infty\in\mathbb N\)。当 \(x\in Q_{\lfloor d_z/3\rfloor}\) 时 NBS5 给 \(G_c(x)\ge G_c(z)\)。并且
\((2\lfloor d_z/3\rfloor+1)^3\ge d_z^3/27\)，包括 \(d_z=1,2\)。于是
\[
G_c(z)\le
 \frac{\chi_{\lfloor d_z/3\rfloor}}
      {|Q_{\lfloor d_z/3\rfloor}|}
 \le27\,\frac{\chi_{d_z}}{d_z^3}.
\tag{NBS6}
\]
这是旧 MMS 的简短重建，不作为新先行发现。对任意非负整数 \(j\)，在半开壳 \(2^j\le|z|_\infty<2^{j+1}\) 上有
\[
G_c(z)\le27\,2^{-3j}\chi_{2^{j+1}}.
\tag{NBS7}
\]
右侧仍是原实际二点函数的球内和，尚未压成纯红外幂。

## 4. 一个有限的 dyadic 平方和估计

对任意非负 \(f:\mathbb Z^3\to[0,\infty)\) 和整数 \(J\ge0\)，只涉及有限集合的下式成立：
\[
\sum_{j=0}^J2^{-3j}
 \left(\sum_{|z|_\infty\le12\cdot2^j}f(z)\right)^2
 \le C_{\rm H}
 \sum_{|z|_\infty\le12\cdot2^J}f(z)^2,
\qquad
C_{\rm H}=25^3(1-2^{-3/2})^{-2}.
\tag{NBS8}
\]
无须假定 \(f\) 在整个无限格点上平方可和。证明如下。取
\(A_0=Q_{12}\)，
\(A_k=Q_{12\cdot2^k}\setminus Q_{12\cdot2^{k-1}}\)（\(k\ge1\)），
并令 \(b_k=(\sum_{z\in A_k}f(z)^2)^{1/2}\)。
由 \(|A_k|\le(24\cdot2^k+1)^3\le25^3\,2^{3k}\) 及有限 Cauchy–Schwarz，
\[
2^{-3j/2}\sum_{|z|_\infty\le12\cdot2^j}f(z)
 \le125\sum_{k=0}^j2^{-3(j-k)/2}b_k .
\tag{NBS9}
\]
写 \(q=2^{-3/2}\in(0,1)\)。再次使用加权 Cauchy–Schwarz，随后只交换有限非负和：
\[
\begin{aligned}
\sum_{j=0}^J\left(\sum_{k=0}^jq^{j-k}b_k\right)^2
&\le\frac1{1-q}\sum_{j=0}^J\sum_{k=0}^jq^{j-k}b_k^2\\
&\le\frac1{(1-q)^2}\sum_{k=0}^Jb_k^2 .
\end{aligned}
\tag{NBS10}
\]
乘上 \(125^2=25^3\) 即得 NBS8。这是这里完整写出的初等有限平方和步骤，不主张一般 Hardy 不等式的新先行权。

现取实 \(R\ge2\)，令 \(J=\max\{j\ge0:2^j<R\}\)。对 \(z\in Q_{12\cdot2^J}\)，有 \(|z|_2^2<432R^2\)，从而 \(e^{-|z|_2^2/(4R^2)}\ge e^{-108}\)。用 \(f=G_c\) 得到
\[
\boxed{\quad
\sum_{j=0}^J2^{-3j}\chi_{12\cdot2^j}^{\,2}
 \le C_{\rm H}e^{108}\mathcal B_R .
\quad}
\tag{NBS11}
\]
这只是以完整 Gaussian bubble 控制有限半径内的平方和，不将 source 截到 \(Q_{12R}\)。\(e^{108}\) 是一个固定、未优化的常数；没有隐含随 \(R\) 的费用或额外正则性假设。关键是没有因对每个壳分别放松而产生 \(\log R\) 因子。

## 5. 原 \(N^{-2}\) 核平均的证明，包含 onsite

给定一个 realized 原记录。所有非零位移 \(|x-y|_\infty<R\) 都属于 NBS7 的一个半开壳，且相应半径 \(2^{j+1}\le2R\)。因此逐样本有
\[
\mathcal K_R(S)\le
 N+27\sum_{j=0}^J2^{-3j}\chi_{2^{j+1}}P_{2^{j+1}}(S).
\tag{NBS12}
\]
第一项恰是原 onsite。有序点对重数完整保留；右侧各 \(P_r\) 可能多计小半径或对角点对，但全部非负，只用于上界。它不删任何原项。

原事件上 \(w_R\le1\) 给 \(N>n_R\)。将 NBS12 除以同一记录的 \(N^2\)，乘 \(\mathbf1_{\mathcal A_R}\)，在原 \(Q_R\) 下取期望。使用 NBS4 及 \(\chi_{2^{j+1}}\le\chi_{12\cdot2^j}\)，得到
\[
\begin{aligned}
E_{Q_R}\!\left[
 \mathbf1_{\mathcal A_R}\frac{\mathcal K_R}{N^2}\right]
&\le \frac1{n_R}
 +Ca_R\sum_{j=0}^J
   2^{-3j}\chi_{2^{j+1}}\chi_{6\cdot2^{j+1}}\\
&\le\frac1{n_R}
 +Ca_R\sum_{j=0}^J2^{-3j}\chi_{12\cdot2^j}^{\,2}\\
&\le\frac1{n_R}+Ca_R\mathcal B_R.
\end{aligned}
\tag{NBS13}
\]
这里只使用有限壳数，NBS4 的 \(r\)-范围逐项合法。没有把临界和亚临界两个核相互替换，也没有将 \(\mathcal A_R\) 更换成一个按密度筛选的事件。

原对角项可以明确吸收到同一尺度，而不是忽略：
\[
\frac{n_R^{-1}}{a_R\mathcal B_R}
 =\frac{(n_R/\lambda_R)^{1/3}}{\mathcal B_R}
 =b_0^{1/3}\mathcal B_R^{-4/3}
 \le b_0^{1/3}.
\tag{NBS14}
\]
于是
\[
E_{Q_R}\!\left[
 \mathbf1_{\mathcal A_R}\frac{\mathcal K_R}{N^2}\right]
 \le C\frac{\mathcal B_R^{7/3}}{\lambda_R},
\qquad
E_{Q_R}[\mathbf1_{\mathcal A_R}D_R]
 \le C\frac{R^3\mathcal B_R^{7/3}}{\lambda_R^2}.
\tag{NBS15}
\]
常数吸收固定 \(b_0\)。这完成 NBS3 第一项的实际概率估计；没有新未付前提。

## 6. 与旧费用的精确比较

旧 NLA22 已给 \(C\min(K_R,\mathcal U_R)\)，其中
\(K_R=R^3\mathcal B_R^3/\lambda_R^2\)。
本稿的代数比值为
\[
\boxed{\qquad
\frac{\mathcal F_R}{K_R}=\mathcal B_R^{-2/3}\le1,
\qquad
\frac{\mathcal F_R}{\mathcal U_R}
 =\frac{\mathcal B_R^{5/3}}{\sqrt{\lambda_R}} .
\qquad}
\tag{NBS16}
\]
所以结合两项真实已付界并扩大一个固定常数，得到 NBS3 的
\(C\min(\mathcal F_R,\mathcal U_R)\)。这个最小值按确定 \(R,G_c\) 选择，不依赖抽出的 marks 或分量。

对旧 \(K_R\) 的因子改善是明确的；但不能只据此声称实际最小费用在三维临界数据上已有趋零的相对改善。准确地说，如果一个实尺度族同时满足 \(\mathcal B_R\to\infty\) 和 \(\lambda_R/\mathcal B_R^{10/3}\to\infty\)，则 \(\mathcal F_R/K_R\to0\) 且 \(\mathcal F_R/\mathcal U_R\to0\)，从而新最小值比旧最小值小一个趋零因子。这只是 NBS16 的代数判别；本文没有证明原三维数据满足这些附加极限，也不将其作为 NBS3 的输入。

在原事件下的条件形式为
\[
E_{Q_R}[D_R\mid\mathcal A_R]
 \le C\eta_0^{-1}\min\{\mathcal F_R,\mathcal U_R\}.
\tag{NBS17}
\]
这仍是同一个事件的条件均值。本文不把显示的费用叫做常数，不从其可能大小推断实际均值的下界，也不形成新的静态费用反例。

## 7. 原 near-window 积分、完整 RN 及仍需支付的部分

为明确保持原 NKA19 对象，令
\(\beta(u)=\operatorname{arctanh}(e^{-u}\tanh\beta_c)\)，\(u>0\)。
\(Q_{R,u}\) 是该全局减小耦合后、仍用完整 \(w_R\) 的实际 native 法，其 pair prior 为
\(w_R(a)w_R(b)G_u(a-b)/V_{R,u}\)。
对有限 \(S\)，以 \(\mathcal I(S)\) 表示至少一个端点属于 \(S\) 的全部原 lattice edges，\(m_S=|\mathcal I(S)|\)。旧 NKA7 用有限局部 spin 可观测量定义
\[
d_\beta(S)=(\cosh\beta)^{m_S}
 E_{\mu_\beta^{\rm free}}
 \exp\!\left[-\beta\sum_{xy\in\mathcal I(S)}
                         \sigma_x\sigma_y\right].
\]
按已审 NKA9–12，
\[
\begin{gathered}
\kappa_u(S)=\frac{d_{\beta_c}(S)}{d_{\beta(u)}(S)},\qquad
\frac{dQ_R}{dQ_{R,u}}(a,b,S,\xi)
 =\frac{V_{R,u}}{V_R}e^{uM}\kappa_u(S),\\
W_u(S,\xi)=e^{-u(3N-M)}\kappa_u(S).
\end{gathered}
\tag{NBS18}
\]
这是完整 marked native 记录的密度，未声称全无限 current 或 spin 法绝对连续。所有因子都是已构造对象，未使用无限 partition quotient。减小 \(\beta\) 是全局降耦合，不称为物理降温。

原随机 \(N^{-2}=9\int_0^\infty u e^{-3uN}\,du\) 给
\[
E_{Q_R}[\mathbf1_{\mathcal A_R}D_R]
 =\frac{9R^3}{\lambda_RV_R}
  \int_0^\infty uV_{R,u}
   E_{Q_{R,u}}[
    \mathbf1_{\mathcal A_R}\mathcal K_R(S)W_u(S,\xi)]\,du .
\tag{NBS19}
\]
这里期望内的 \(\mathcal A_R\)、\(\mathcal K_R\)、\(\lambda_R\)、\(\ell_R\) 仍是原临界定义，核仍为 \(G_c\)。完整 \(N,M,\xi\) 没有更换；只有积分的实际参考法为 \(Q_{R,u}\)。NKA 已按固定 \(R,u\) 的有限盒通过及非负 Tonelli 证明此式，本稿不新增同一 RN 票。

固定 \(a>0\)，令 \(u_R^{(a)}=(a+4)\log R/(3n_R)\)，并以 \(\mathscr J_R^{\rm near}\) 表示 NBS19 中 \(0<u<u_R^{(a)}\) 的积分。由新 NBS15、旧 NLA4 和非负性，实际得到
\[
\boxed{\quad
0\le\frac{9R^3}{\lambda_RV_R}\mathscr J_R^{\rm near}
 \le C\min\{\mathcal F_R,\mathcal U_R\},
\qquad
\mathscr J_R^{\rm near}
 \le C\lambda_R^2\min\{\mathcal F_R,\mathcal U_R\}.
\quad}
\tag{NBS20}
\]
第二式使用旧 \(V_R\le CR^3\lambda_R\)。窗外正规化贡献仍按 NKA16 为 \(O_a(R^{-a})\)。这项新 near 上界的支付来自 §§3–5 的原核估计，不是仅给未付对象改名或假设一个末端上界。

本稿没有在 NLA20 的真实辅助联合因子
\[
H_{R,u}=
E_{Q_{R,u}}\!\left[
 \mathbf1_{\mathcal A_R}N
 e^{-\frac32u(3N-M)}\kappa_u(S)^{3/2}\right]
\tag{NBS21}
\]
上获得额外的渐近增益。NLA20 中它仍与
\(\mathfrak X_{R,u}(r)\) 的原局部第四矩以
\(27^{2/3}V_{R,u}\mathfrak X_{R,u}(r)^{1/3}H_{R,u}^{2/3}\)
共同控制 \(V_{R,u}E_{Q_{R,u}}[\mathbf1_{\mathcal A_R}P_rW_u]\)。
单独保留这条旧不等式不算新支付；新 NBS3 来自在临界原法内同时保留实际局部系数和实际空间核。想得到 NE7 一阶常数，仍须对原总均值或等价原 near 积分取得超出目前显式最小费用的控制。

## 8. 新来源核查、形成先后及阅读范围

本段先按 parent 的公开导航钉住实际 main 0acc2201db77f7135287e407847aa3467cb3b3fb（2026-10-12T19:46:16Z；root tree b2638894248e5ab4467ee9b2174bdc4d3c765c07），其直接 parent 为所给 B39 commit bf34186611504c9fef7cb4314d176889d339b5f3。较新的 3.3.10 local-obstacle-response-floor 提交只看元数据，没有读其主稿或采用它。

本人随后实际全文读 VI 主稿 877 LF、完整审票 687 LF、最终 formation 442 LF。VI 研究原 queried history 下额外独立 vacuum 的 parity restriction 与 \(k=|\partial B|\)，并得到其与 mixed-vertex 计数 \(b(K)\) 的逆矩比较。它没有支付本文原 native \(N^{-2}\) 核均值；VI 的 vacuum/history 计数不能免费迁入 \(Q_R\)。自己的 NCP10 已有 native 二阶逆质量的对数界，因此也不把新查到的 VI 计数积分当成此支新结果。VI 仅用于最新来源及 law 查重，未进入 NBS3 的证明。

VI 的实际共同作者为 remote_intake 与 linear_response，完整非作者审者为 b18_report。最终 formation 的后 71 LF 记录两位作者各自全文读最终 687 LF 票并实际接受；本人阅读全文且核实前 371 LF 精确恢复该票所审的 formation 身份。这里确认既有闭环，增加 0 票，不继承其作者或审者的其他来源阅读。

本段对 CT 主稿的旧缓存先读 1–150 LF，再与此次固定 main 下载逐字身份相同的版本补读 151–243 LF，合成真正全文；随后完整读审票 296 LF 和来源／采用审计 114 LF。CT2 的 MMS 归属保持不变。发表主稿和审票各有两行采用插入；本人文本核对删除准确第 3–4 LF 后恢复原受审 241 LF 主稿与 294 LF 票。来源审计记载 peer root 共作者的全文采用；没有定位独立命名的另一位 current 作者接受件，故不补造该项记录。

为直接核对 NBS5，使用 official arXiv v4 HTML 的 §5.2.1、Prop. 5.1／(5.4)。实际工具可见范围包括 651–678 行该完整段；只算这项必要 primary 接口阅读，不算整篇论文或旧原始 MMS 论文全文。其缓存是 search 工具返回的序列化文本，不是原 HTML／PDF 的字节副本。

Parent 在本段只给 NE7／NKA19 原目标和公开源码导航，没有提供 NBS 公式、证明或修补，没有预选本稿审者。source_split_review 只报告其已读公开旧范围内未定位更直接的 native 均值支付，提醒 QFM／OC3／OC4 或不同 OT endpoint row 不能自动迁移；它没有打开 NLA 或本稿，也未提供形成步骤。这是有限旧源定位，不把其未重新读取的对象计入本人采用。

作者先检查旧 NMT 亚临界 susceptibility 界与 NKA 的 \(\kappa\) 阻尼代入旧 NLA20；当前这组分离上界未给旧 \(\mathcal U_R\) 之外的已支付增益，因此没有把该尝试包装成新 theorem。继而独立保留 NLA16 的实际 \(\chi_{6r}\)，核对 CT／primary MMS，并形成 §§3–5 的有限平方和证明。本文没有数学程序、CAS、枚举、模拟或旧 checker；uv Python 只做 UTF-8 文本、JSON、身份、时间和精确行前缀核验。

| 实际对象 | 固定 Git blob | 本段实际读深与采用范围 |
|---|---|---|
| NLA 主稿 | 018c5a34bb1233ad2653db6148e46eaf0c5826d5 | 全文 386 LF，初读 265–386、补 1–264，末次再按 1–220／220–386 复读。NLA16 是原概率输入，NLA4／19–22 是旧费用与辅助接口。 |
| NLA freeze／完整票／实际作者接受／delivery | c2c81eb5a9b148210554402b0e7aa0c9e685956f / 0474356ada5c027e83ae592e3098c876b4c004b8 / 478e8793a74145f48da36344a0b43def28493522 / 2c957c37553223a2f8bf8f680cd58ea0b5d8c668 | 本新段之前本人已完整读 485／188／106／42 LF，真实接收完成。本段核身份，不新增全文或票。 |
| NKA-v2 主稿 | bf702e69f0b7d4ea26a3446945ce555c4b6c69cb | 新读 95–245、245–259、303–315／340 LF，另复读 95–205；NKA7–16 的原 RN、辅助通过、核积分及 NKA19 窗口合同。其旧完整作者阅读／接受不重计。 |
| NMT／NSM／NCP 自己的旧主稿 | 5ad7e458f64370f09736db1a2f332cbbea56b368 / aecdbcb60a4e69e9aaf3e136673261de6bc8b415 / 927ae2636b0ccf5376c764bfde22bc1b9783519c | 本段分别 80–140、228–384／596；195–330／398；95–170／311，另有限关键词返回。用于旧热估计、逆矩与 native marks 范围查重，不算新全文。 |
| CT 主稿／完整审票／来源采用审计 | 2b6493be12992cd915ec327625fee959b443fab1 / 6e9002d5d4fcde6cc5ec0131b3ea6185c7448fc2 / 2547eca65845c1a5997e89a6c5775aae14a4dfcb | 此段真正全文 243／296／114 LF；只采用 CT2 的旧 MMS 接口，不采用其 SQ 附录或迁移到其他分量法。 |
| VI 主稿／完整票／最终 formation | ff8772da7dd13d07c1e74ce8d196ec2e1c7ad010 / e806f31a8ab9d6da5f6eda9d9398748b868edf16 / 555e4b21ed766e86e3c2c9b7b0a701b993a58cea | 此段全文 877／687／442 LF；包括两作者的实际接收记录，仅 law／来源查重，不作本稿证明前提。 |
| VI report／source ledger | 55919bb1da957bd7ddeeaf8e0799df7538218e8f / fd5dc05baa2c70b01ae3905a52280311a66b3a17 | report 只读 1–180／569 LF；ledger 仅下载和身份，不读正文。README 仅导航可见的 B39 段，不宣称全文。 |
| QFM 与其旧闭环、其他被保护来源 | 五身份见本稿 freeze 中旧 45 件保护账 | 采用已经闭合 NLA 的证明合同；本段未重新全文阅读 QFM 或其旧祖先，不把文件保护等同于新阅读。 |

不可变远端定位：

- [VI 主稿，fixed main 0acc2201](https://github.com/TheorySwampland/ising-model/blob/0acc2201db77f7135287e407847aa3467cb3b3fb/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.8/work/vacuum-parity-interface-batch-39.md)；同一 unit 的 msg/review-vacuum-parity-interface-batch-39.md 与 msg/formation-vacuum-parity-interface-batch-39.md，精确路径／缓存／五身份见 freeze。
- [CT 主稿，fixed main 0acc2201](https://github.com/TheorySwampland/ising-model/blob/0acc2201db77f7135287e407847aa3467cb3b3fb/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/component-containment-and-reflected-hilbert-tails.md)；完整票和来源审计同 ref，精确路径见 freeze。
- [Aizenman–Duminil-Copin，arXiv:1912.07973v4，§5.2.1／Proposition 5.1](https://arxiv.org/html/1912.07973v4)。只用其维数一般的 MMS 比较，不采用四维场论结论。

本稿不是全库或全球先行性调查；已读来源的结论明确保留旧归属。外部源的作者接收、自己的作者自读、后继采用与出版均不增加本稿审票。

## 9. 极限顺序与原题停止点

一切新估计在已构造的原 \(Q_R\) 上进行。其有限图依据沿 NLA：固定实 \(R\)、固定有限局部测试集，先作真正自由盒通过；需要辅助法时还先固定 \(u>0\)。之后作有限 dyadic 分解和原期望，最后才考虑全体实 \(R\to\infty\)。\(J\) 的取整只是估计工具，不把原尺度换成 dyadic 子序列。

已付的是 NBS3／15 的原事件一阶上界及 NBS20 的原 near-window 上界。仍未付的是 \(\sup_R E_{Q_R}[\mathbf1_{\mathcal A_R}D_R]<\infty\)，等价近窗的一致常数，以及由此路线希望取得的原规范化第四振幅正下界。显示的 \(\mathcal F_R\) 与 \(\mathcal U_R\) 不被假定有界；一般 root-component FKG、PSD 删域序或免费 marks 迁移均未使用。

完整 Gaussian 是当前路线的固定探针，不能缩减 input/problem.md。原题仍要求固定纯幂归一化、全部实 mesh 尺度的唯一非 Gaussian \(\mathcal S'\) 极限、全部实 Schwartz 混合矩、OS／cluster、光滑分离核及完整有限像 Möbius／SCT；原题 OPEN。只写新的 scratch 主稿和真实来源／作者自读冻结，所有旧对象、repo、remote、其他 unit 和共享规则原样保持；AGENTS2 未读。完整冻结之后才请求未参与本稿形成者作一张完整非作者审查。
