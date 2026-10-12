# 原 native 重复物理 marks 的核均值支付

2026-10-12 UTC。Ising 3.3.9；唯一新数学作者 /root/overlap_subdivision_review。候选 NRK-author-v1，在 NNJC checkpoint 冻结及 CCS 审者接收回读之后独立形成。没有预选审者，没有向 parent 或潜在审者传递形成中的公式或请求修补。本文完成作者解析证明；独立完整审查、实际作者接收及 parent 采用均待后续发生。

## 1. 原均值中真正支付的一部分

本文证明：在原 native law、原完整 Gaussian 源与同一局域质量事件上，**重复物理 marks 的整段原核均值趋于零**，有明确的全实尺度上界。它包括该 sector 的全部有序点对与 on-site 项。这不是只用该 sector 的小概率丢弃一个可能无界的能量，也不把一般分量中的均匀计数根误作物理 mark。

关键组合是：旧 NCP 已给的偶分量条件根权、经典有限双 vacuum switching，以及 Duminil-Copin–Panis 的已发表近临界二点不等式。最后一项在本稿中给出一个不假设临界指数存在的 Gaussian 加权和下界。本文没有支付不同物理 marks 下的原核均值，原 NE7/NKA19 的总一致常数和正第四振幅仍 OPEN。

固定题定三维最近邻、零场、临界无限自由态，原每条无向 lattice edge 的耦合为 \(\beta_c>0\)。所有充分大实数 \(R\) 都在范围内，定义
\[
\begin{gathered}
w_R(x)=e^{-|x|_2^2/(2R^2)},\quad F_R=G_c*w_R,\quad
\lambda_R=F_R(0),\quad V_R=w_R^{\mathsf T}G_cw_R,\\
\mathcal B_R=\sum_z e^{-|z|_2^2/(4R^2)}G_c(z)^2,\quad
\ell_R=\lambda_R/\mathcal B_R,\quad n_R=b_0\ell_R,\quad
W_{2,R}=\sum_xw_R(x)^2 .
\end{gathered}
\tag{NRK1}
\]
这里 \(G_c(z)=E_{\mu_c^{\mathrm f}}\sigma_0\sigma_z\)，Gaussian 没有截尾、整体重乘或换成其他探针。

原 \(Q_R\) 按 \(w_R(a)w_R(b)G_c(a-b)/V_R\) 抽取有序物理 marks，再抽一条边界为 \(a\triangle b:=\{a\}\triangle\{b\}\) 的完整整数 sourced current；保留含 \(a\) 的完整 odd-edge component \(S\) 及奇边记录 \(\xi\)。记 \(N=|S|\ge1\)、\(M=|\xi|\)。\(a=b\) 时不能把所有记录都说成 singleton；只有空奇边记录才是 marked singleton。

固定沿用旧 NE/NSR/NOM 的 \(M_0,b_0,\eta_0>0\) 与原事件
\[
\begin{gathered}
\mathcal A_R=\left\{S\subset Q_{M_0R},\
                         \sum_{x\in S}w_R(x)>n_R\right\},
\qquad Q_R(\mathcal A_R)\ge\eta_0,\\
\mathcal K_R(S)=
 \sum_{\substack{x,y\in S\\|x-y|_\infty<R}}G_c(x-y),\qquad
D_R(S)=\frac{R^3\mathcal K_R(S)}{\lambda_RN^2},\qquad
\mathcal E=\{a=b\}.
\end{gathered}
\tag{NRK2}
\]
所有点对有序，\(x=y\) 全保留。\(\mathcal E\) 指物理 marks 相等；它与核求和中的 \(x=y\) 是两件不同的事。在 \(\mathcal E^{\mathrm c}\) 上，核仍含全部 \(x=y\)。原事件给 \(N>n_R\)，且在其中 \(m_0\le w_R(x)\le1\)，其中 \(m_0=e^{-3M_0^2/2}>0\) 固定。

另记有限三次核和
\[
\mathcal T_R^{(3)}
 =\sum_{|z|_\infty<R}G_c(z)^3 .
\tag{NRK3}
\]
本稿证明存在固定模型/事件常数 \(c,C,R_*\)，对全部实 \(R\ge R_*\) 有
\[
\boxed{\quad
\lambda_R\ge cR^{4/3},\qquad
E_{Q_R}[\mathbf1_{\mathcal A_R}\mathbf1_{\mathcal E}D_R]
\le C\frac{R^3\mathcal B_R\mathcal T_R^{(3)}}{\lambda_R^3}
\le C R^{-1/3}(1+\log R)\longrightarrow0 .
\quad}
\tag{NRK4}
\]
第一个不等式是下面由已发表二点不等式推得的加权和结论，不声称新的临界幂律或全球先行归属。第二个不等式真正估计同一个原均值中的非负部分。

证明还给一个有限支持核预算：若 \(J:\mathbb Z^3\to[0,\infty)\) 有有限支持，并令 \(\mathcal K_J(S)=\sum_{x,y\in S}J(x-y)\)，则
\[
\boxed{\quad
E_{Q_R}\left[
 \mathbf1_{\mathcal A_R}\mathbf1_{\mathcal E}
 \frac{\mathcal K_J(S)}{N^2}\right]
\le \frac{C}{n_R\lambda_R}
          \sum_zJ(z)G_c(z)^2 .
\quad}
\tag{NRK5}
\]
常数与 \(J\) 无关；不要求 \(J\) 对称，因为点对原本有序。对于每个固定 \(R\)，也可以选择依赖该 \(R\) 的确定有限支持核。没有作随机选核或源后选。

## 2. 已发表二点不等式给足够的 Gaussian 下界

令 \(g_k=G_c(k\mathbf e_1)\)、\(\chi_s=\sum_{|x|_\infty\le s}G_c(x)\)。Duminil-Copin–Panis [DCP, Theorem 1.3 / (1.13)][DCP] 在临界自由态、\(L(\beta_c)=\infty\) 时给：对充分大整数 \(n\)，
\[
g_n\ge
\frac{c}{\chi_{4n}
             +n\sum_{k=0}^{4n}(k+2)g_k}.
\tag{NRK6}
\]
固定 \(\beta_c\) 的因子吸收入 \(c\)。这是直接采用的已发表不等式；它在三维不要求临界指数存在。本文不把其 Theorem 1.5 的条件幂律推论冒充无条件结论。作者实际读取了 Theorem 1.3 的完整证明、其 Theorem 1.2 的 Ising 证明及有限 switching 原文。

以下只使用同时已采用的 MMS 比较和红外上界：
\(g_k\) 单调不增，\(G_c(x)\ge g_{|x|_1}\)，
\(G_c(x)\le C/(1+|x|_\infty)\)，以及 \(\lambda_R\le CR^2\)。
这些保留 DCP 引用的经典归属与本 unit NSM/NKA 的既有支付。

取 \(n=\lfloor R/8\rfloor\)。在全部充分大实 \(R\) 上，\(n\) 达到 NRK6 的下限且 \(n\asymp R\)。由于 \(4n\le R/2\)，Gaussian 在 \(Q_{4n}\) 内有固定正下界，故
\[
\chi_{4n}\le C\lambda_R,\qquad
\sum_{k=1}^{4n}k^2g_k\le C\lambda_R .
\tag{NRK7}
\]
第二式的离散计数写清如下：对 \(k\ge3\)，令 \(j=\lfloor k/3\rfloor\)。在 \(|x|_\infty=j\) 的整个壳上，\(|x|_1\le3j\le k\)，所以 \(G_c(x)\ge g_k\)。该壳有 \(24j^2+2\ge ck^2\) 个点；而每个 \(j\) 至多由三个 \(k\) 使用。因此把 \(k^2g_k\) 按这些壳相加，由 \(Q_{4n}\) 的和控制。\(k=1,2\) 用 \(G_c\le1\) 与 \(\lambda_R\ge1\) 吸收。这里没有反用 MMS 的方向或假设逐径各向同性。

设 \(L=\lceil\sqrt{\lambda_R}\rceil\ge1\)。在 \(k\le L\) 用 \((k+2)g_k\le C\)，在 \(k>L\) 用 \((k+2)\le3k\le3k^2/L\)。若 \(L>4n\)，后段为空，前段的同一估计仍成立。于是
\[
\sum_{k=0}^{4n}(k+2)g_k
\le C(1+L)+\frac{C}{L}\sum_{k=1}^{4n}k^2g_k
\le C\sqrt{\lambda_R}.
\tag{NRK8}
\]
由 \(\lambda_R\le CR^2\)，NRK6 的分母至多 \(CR\sqrt{\lambda_R}\)，所以 \(g_n\ge c/(R\sqrt{\lambda_R})\)。
另一方面，在 \(Q_{\lfloor n/3\rfloor}\) 上有 \(G_c(x)\ge g_n\) 和固定的 Gaussian 下界，且其点数至少为 \(cR^3\)。从而
\[
\lambda_R\ge cR^3g_n
\ge \frac{cR^2}{\sqrt{\lambda_R}},
\qquad
\lambda_R^{3/2}\ge cR^2,
\qquad
\lambda_R\ge cR^{4/3}.
\tag{NRK9}
\]
全过程只在确定半径中用了整数舍入，结论对全部充分大实 \(R\) 成立。没有选择好尺度子序列，没有把 \(\eta\) 的存在性加入前提。

还需要两条已有核控制：
\[
\mathcal B_R\le C\sqrt{\lambda_R},
\qquad
\mathcal T_R^{(3)}\le C(1+\log R).
\tag{NRK10}
\]
第一式是旧 NKA13。其证明先由精确 Gaussian 自卷积和 \(V_R\le CR^3\lambda_R\) 得 \(\lambda_{\sqrt2R}\le C\lambda_R\)，再将 \(\mathcal B_R\) 在任意半径 \(r\ge1\) 分开，得 \(C(1+r)+C\lambda_R/(1+r)\)，取 \(r=\sqrt{\lambda_R}\)。第二式是红外包络的直接壳和：第 \(k\) 壳至多 \(C(k+1)^2\) 点，每个三次核至多 \(C(k+1)^{-3}\)，故出现调和和。\(z=0\) 在该式中明确留下常数一。

## 3. 仅在重复 marks sector 中合法的一根平均

先在有限自由盒 \(H\) 做全部概率运算，原源仅限制为 \(w_R|_H>0\)，耦合仍为 \(\beta_c\)。原有限归一化记为 \(V_{R,H}=w_R^{\mathsf T}G_Hw_R\)，此式中的源和矩阵均在 \(H\) 上。事件阈值、核和 \(\lambda_R,n_R\) 仍使用 NRK1–2 的原无限临界量，绝不改为盒内阈值。

对完整未标记 odd 分量记录 \(\omega=(S,\xi)\)，旧 NCP4 的奇偶展开给
\[
Q_{R,H}(a,a,S,\xi)
 =\frac{w_R(a)^2}{V_{R,H}}\,
    \tau_c^{|\xi|}
    \frac{\mathcal P_{H\setminus S}(\varnothing;\tau_c)}
         {\mathcal P_H(\varnothing;\tau_c)}
    \mathbf1_{\{a\in S,\ \partial\xi=\varnothing\}},
\qquad \tau_c=\tanh\beta_c .
\tag{NRK11}
\]
这里 \(\mathcal P_K(B;\tau)\) 为有限奇图的 \(\tau^{|\eta|}\) 分区和。非空记录必须连通并以 \(S\) 为全部顶点；空记录只允许 singleton。所有整数 current 的偶/奇计数已经求和，不能另插一套 cosh 因子；缺席 crossing 奇边的权为一。这条完整分量因子化及以下条件根权归旧 NCP，不计为本稿新结构定理。

因此，每个正概率 \(\partial\xi=\varnothing\) 的记录恰对应物理 \(\mathcal E\)，条件根满足
\[
Q_{R,H}(a=x\mid S,\xi)
 =\frac{w_R(x)^2}{W_2(S)},\qquad
W_2(S)=\sum_{y\in S}w_R(y)^2 .
\tag{NRK12}
\]
此处“对应”指本原两源实验中的完整根记录；其他未观测的偶分量已经在 NRK11 中求和。不同物理 marks 的源不能落入这个偶根分量记录。

给 NRK5 的核 \(J\)，写 \(k_J(x,S)=\sum_{y\in S}J(x-y)\)。在原 \(\mathcal A_R\) 上，\(W_2(S)\le N\) 且 \(w_R(x)^2\ge m_0^2\)，所以对同一个 \(S,\xi\)，
\[
E[k_J(a,S)/N\mid S,\xi]
\ge \frac{m_0^2}{N^2}\sum_{x\in S}k_J(x,S)
=\frac{m_0^2\mathcal K_J(S)}{N^2}.
\]
乘原记录概率，再仅在原事件上使用 \(N>n_R\)，得到
\[
E_{Q_{R,H}}\left[
 \mathbf1_{\mathcal A_R}\mathbf1_{\mathcal E}
 \frac{\mathcal K_J}{N^2}\right]
\le m_0^{-2}E_{Q_{R,H}}
 [\mathbf1_{\mathcal A_R}\mathbf1_{\mathcal E}k_J(a,S)/N]
\le\frac{m_0^{-2}}{n_R}
 E_{Q_{R,H}}[\mathbf1_{\mathcal E}k_J(a,S)] .
\tag{NRK13}
\]
第一步仍保留同一样本的随机 \(N^{-2}\) 与实际条件权；第二步付出明确的 \(n_R^{-1}\)。没有生成一个新的 size-biased 分量法。NCP 对非对角 marks 给的是两个合法奇端点上的权，它不允许在 \(\mathcal E^{\mathrm c}\) 复制 NRK12。

## 4. 有限双 vacuum 只控制分子，原分母不变

在有限 \(H\) 中，以 \(\mathbf P_H^\varnothing\) 表示原零源整数 current 法。对两个独立该法的 currents \(n_1,n_2\)，经典 switching 给
\[
\mathbf P_H^{\varnothing,\varnothing}
 (x\leftrightarrow y\text{ in }n_1+n_2)=G_H(x,y)^2 .
\tag{NRK14}
\]
这条经典身份的特例可直接核算：固定总多重图，把每条带标签边分配给第一或第二 current。若 \(x,y\) 连通，选择只依赖总图的一条路径，交换该路径的颜色，便把第一 current 的空奇边界与 \(x\triangle y\) 奇边界一一对应；第二 current 同时改变相同边界。若不连通，后者没有配置。阶乘权变为总图权乘这些带标签分配的个数，因此未归一化等式为 \((Z_H^{x\triangle y})^2=(Z_H^\varnothing)^2\,\mathbf P_H^{\varnothing,\varnothing}(x\leftrightarrow y)\)。对 \(x=y\)，连接为真，归一化式 NRK14 两边均为一。这里使用的是 classical switching，并非新图不等式。

一条零源 current 的 marked odd component 包含于其与独立 vacuum 的完整正支撑并集根分量，所以
\(\mathbf P_H^\varnothing(y\in S_x)\le G_H(x,y)^2\)。
包含关系只用于 \(k_J\) 的非负局部分子。NRK13 中的分母始终是原 native \(N\)，没有改成 augmented 质量。

在原 pair prior 的 \(\mathcal E\) 部分，根 \(a\) 的未归一化权恰为 \(w_R(a)^2/V_{R,H}\)，而给定该根所抽 current 是同一 \(\mathbf P_H^\varnothing\)。因此 NRK13–14 给完整有限界
\[
\begin{aligned}
E_{Q_{R,H}}\left[
 \mathbf1_{\mathcal A_R}\mathbf1_{\mathcal E}
 \frac{\mathcal K_J}{N^2}\right]
&\le \frac{m_0^{-2}}{n_RV_{R,H}}
  \sum_{a\in H}w_R(a)^2
       \sum_{y\in H}J(a-y)G_H(a,y)^2\\
&\le \frac{m_0^{-2}W_{2,R}}{n_RV_{R,H}}
              \sum_zJ(z)G_c(z)^2 .
\end{aligned}
\tag{NRK15}
\]
最后使用自由域单调性 \(G_H(a,y)\le G_c(a-y)\)；完整 Gaussian 和 \(W_{2,R}\) 有限。没有在有限盒内使用平移不变的 \(G_H\)，也没有对条件多源 current 施加一个原两源估计。

现在固定实 \(R\) 和有限支持 \(J\)，先令 \(H\uparrow\mathbb Z^3\)。左侧是完整 marked native 记录的有界函数，因为 \(0\le\mathcal K_J/N^2\le\|J\|_\infty\)；旧 NKA/NLA/NOM 的 complete-record TV passage 因而适用，包括源 marks 相等及原事件的指标。右侧 \(V_{R,H}\to V_R>0\)，且旧 Gaussian 比较给 \(W_{2,R}/V_R\le C/\lambda_R\)。由此
\[
E_{Q_R}\left[
 \mathbf1_{\mathcal A_R}\mathbf1_{\mathcal E}
 \frac{\mathcal K_J}{N^2}\right]
\le\frac{C}{n_R\lambda_R}
                  \sum_zJ(z)G_c(z)^2,
\tag{NRK16}
\]
即 NRK5。整个证明不需要定义新的无限双 vacuum 条件法，也不需要对所有 \(R,J\) 一致的 TV。

## 5. 原核、on-site 与真实 near-window 的后果

在已经固定的 \(R\) 取
\(J_R(z)=\mathbf1_{\{|z|_\infty<R\}}G_c(z)\)。
它确为有限支持确定核，原临界 \(G_c\) 没有改变。乘回原 \(R^3/\lambda_R\)，NRK16 直接给
\[
E_{Q_R}[\mathbf1_{\mathcal A_R}\mathbf1_{\mathcal E}D_R]
\le C\frac{R^3\mathcal T_R^{(3)}}{n_R\lambda_R^2}
=C'\frac{R^3\mathcal B_R\mathcal T_R^{(3)}}{\lambda_R^3}
\le C\frac{R^3(1+\log R)}{\lambda_R^{5/2}}
\le C R^{-1/3}(1+\log R).
\tag{NRK17}
\]
这完成 NRK4 的支付。若只取核的 on-site 部分 \(J=\mathbf1_{\{0\}}\)，同一式还显示
\[
E_{Q_R}\left[
 \mathbf1_{\mathcal A_R}\mathbf1_{\mathcal E}
 \frac{R^3}{\lambda_RN}\right]
\le C\frac{R^3\mathcal B_R}{\lambda_R^3}
\le C R^{-1/3}\longrightarrow0 .
\tag{NRK18}
\]
这一行没有涉及 \(\mathcal E^{\mathrm c}\) 中的 on-site 项；后者仍在未付原核里。所有 singleton 依原事件本身处理，没有删掉零奇边记录。

为与原 NKA19 逐项对齐，令
\(\beta(u)=\operatorname{arctanh}(e^{-u}\tanh\beta_c)\)。
\(Q_{R,u},V_{R,u}\) 是该耦合下完整 Gaussian 的原物理 pair/native 实验。沿旧局部定义，
\[
d_\beta(S)=(\cosh\beta)^{|\mathcal I(S)|}
 E_{\mu_\beta^{\mathrm f}}
 \exp\left[-\beta\sum_{xy\in\mathcal I(S)}\sigma_x\sigma_y\right],
\qquad \kappa_u(S)=d_{\beta_c}(S)/d_{\beta(u)}(S),
\]
其中 \(\mathcal I(S)\) 是至少一个端点在 \(S\) 中的全部 lattice edges。它是固定有限 \(S\) 的局部因子，非无限 partition quotient。
旧 NKA9/12 的完整记录 RN 对同一原 marks 指标限制仍成立，故
\[
\begin{split}
&E_{Q_R}[\mathbf1_{\mathcal A_R}\mathbf1_{\mathcal E}D_R]\\
&\quad=\frac{9R^3}{\lambda_RV_R}
\int_0^\infty uV_{R,u}\,
 E_{Q_{R,u}}\left[
 \mathbf1_{\mathcal A_R}\mathbf1_{\mathcal E}\mathcal K_R
 e^{-u(3N-M)}\kappa_u(S)\right]du .
\end{split}
\tag{NRK19}
\]
原 \(N^{-2}=9\int_0^\infty ue^{-3uN}\,du\)、\(V_{R,u}/V_R\)、\(e^{uM}\)、\(\kappa_u\) 均原样保留。积分内核、事件阈值及 \(\lambda_R\) 全为原临界量，辅助法的物理 marks prior 则用它自己的 \(G_u,V_{R,u}\)。该身份的机制归 NKA，不计作本稿新 RN。

各项非负，所以对任意确定可测 \(I_R\subset(0,\infty)\)，
\[
\frac{9R^3}{\lambda_RV_R}
\int_{I_R}uV_{R,u}E_{Q_{R,u}}\left[
 \mathbf1_{\mathcal A_R}\mathbf1_{\mathcal E}\mathcal K_R
 e^{-u(3N-M)}\kappa_u\right]du
\le C R^{-1/3}(1+\log R).
\tag{NRK20}
\]
特别可以取旧原 near-window \(0<u<u_R^{(a)}\)。这不是用温度窗外估计控制窗内，而是 NRK17 已付整个重复-marks 部分后，限制同一个非负积分。其余 near-window 不因本式而获得额外控制。每个 \(R\) 先通过自由盒，然后使用原完整记录身份和 Tonelli，最后才取全实 \(R\to\infty\)；没有在有限盒中交换临界或缩窗极限。

原 law 下 \(Q_R(\mathcal E)=W_{2,R}/V_R\le C/\lambda_R\)。因此
\[
\begin{gathered}
E_{Q_R}[\mathbf1_{\mathcal A_R}D_R]
=E_{Q_R}[\mathbf1_{\mathcal A_R}\mathbf1_{\mathcal E^{\mathrm c}}D_R]
 + O\!\left(R^{-1/3}(1+\log R)\right),\\
Q_R(\mathcal A_R\cap\mathcal E^{\mathrm c})
\ge\eta_0-C/\lambda_R .
\end{gathered}
\tag{NRK21}
\]
误差在这里非负且有 NRK17 的上界。没有把第二行改作抽样规则或替换原事件。第一项仍含随机 \(N^{-2}\)、全部有序点对与全部 on-site；其一致一阶常数没有在本稿支付。除以原 \(Q_R(\mathcal A_R)\ge\eta_0\) 也给同一事件下重复-marks 贡献趋零，仍不是改法后的总均值。

## 6. 来源、实际读深、形成与剩余目标

本阶段先重读 NNJC 163 LF 和 NOM 390 LF，检查一般局部条件化与无条件矩的接口；随后独立选择重复物理 marks 的原条件结构。没有为未付多源平均再造一个静态 cut 费用反例。NRK13–17 是本段真正的原均值估计；NRK6 的先行二点不等式、NRK11–12 的旧条件根权、NRK14 的经典 switching、NRK19 的旧完整 RN 都明确归于已有来源。

本阶段对 DCP v2 的可见 HTML 实际完成 §1 与完整 Ising §2 到 Remark 2.6，行 0–429/696；一次聚合返回曾截断，随后单独补回有限 switching 与 370–389 等缺段。没有把其 §3 的 Griffiths–Simon/\(\varphi^4\) 证明或所有被引祖先算为已读。Theorem 1.3 的前提和完整证明、Theorem 1.2 的整个 Ising 证明是实际核到的数学范围；不采用仅在指数存在时陈述的 Theorem 1.5。没有保存或归档宽的外部论文 web-return。

本 unit 的旧主稿实际读域及各精确身份在 author-freeze 逐项列出；旧审票与实际接收保持历史，不增加新票。必要合同是 NCP 的完整条件根权、NSM 的真实红外/MMS 包络、NKA 的 Gaussian 比较与完整 native 通道、NOM 的原事件定义。NMT 的质量结论只作上下文；本稿没有重新用 Hölder 付一般能量。

只读查重还打开了固定 b3cddb66e954447dce8a98ee83b06b10bcc31025 的 peer 3.3.7 SPB 主稿 255 LF，Git blob 186009d35da8017fa6f219a4d8ed55508e6dc164，全文完整返回。它研究固定 plane bond 的条件响应严格正性及证书的尺度成本，所用物理 law 和本原 native 核不同；未读它的完整审票或实际接收，不作本稿前提或正式采用。其同为“对角”的用词不构成对象相同。这里不作全库或全球首创断言；3.3.4 cubic-shell、UMT/UG41 等新导航未被采用。

Parent 只给原 native/原正幅度目标、允许窄的原均值支付和公开来源导航，未给 NRK 公式、证明或修补。形成中的内容未交任何潜在审者；直到新主稿和 author-freeze 本人最终全文自读、完整保护核验完成后，才交精确身份，由 parent 再决定是否指定审者。NNJC、NOM、CCS 及所有旧件不动，也不倒填本次结论到其形成史。

全部数学以解析推导完成，没有数学程序、枚举、数值测试、CAS 或模拟；uv Python 仅用于文本、JSON、实际时钟与字节身份。只写新的 scratch 文件，不改 repo、stage、remote、其他 unit、共享文件或任何冻结对象，不读取 AGENTS2。

**原 NE7 的总一致常数、原不同物理 marks 的近窗联合平均、原规范化第四振幅正下界和完整 input/problem.md 仍 OPEN。** 原题固定纯幂、全部实 mesh、所有实 Schwartz 混合矩、非 Gaussian、OS/cluster、光滑分离核与完整有限像 Möbius/SCT 的量词都不改变。NRK17 是一项已写出完整证明、尚待新独审的正向 sector 支付，不代表这些全题目标的解决。

[DCP]: https://arxiv.org/html/2404.05700v2
