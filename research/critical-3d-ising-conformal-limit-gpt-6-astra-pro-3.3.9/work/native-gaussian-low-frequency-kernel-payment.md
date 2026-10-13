# 原 native 同记录中心化核的 Gaussian 低频支付

2026-10-13 UTC，Ising **3.3.9**。唯一数学作者：**/root/overlap_subdivision_review**。候选 **NGL-author-v1**；当前 **0 完整审票，未来审者未指定，0 接收／parent 采用**。本稿另立，不修改已冻结 NGP、NOM、NKA 或旧未闭合 local-chain 节点。

本件的窄增量是：在原完整 native 记录上，保留同一个事件、随机 \(N^{-2}\)、全部 ordered/onsite 和临界 \(G_c\)，支付中心化能量的一个非负 Gaussian 低频部分，费用为明确常数乘原事件概率；并推出每个固定 \(R^{-1}\) 频率球的原中心化贡献有界。证明使用旧源势上界及经典正谱平滑，不声称新的随机几何控制。**完整高频剩余量、原 \(\Theta_R\) 一致均值及正第四振幅仍未支付；NOM 的总费用没有因本件而降低。**

## 1. 完整原律、原事件和旧中心化接口

使用题定三维最近邻零场临界无限自由态，所有物理耦合仍为 \(\beta_c\)，原 covariance 为 \(G_c(x-y)\)。对全部充分大实 \(R\)，并取 \(R\ge2\)，保持
\[
w_R(x)=e^{-|x|_2^2/(2R^2)},\qquad
F_R=G_c*w_R,\quad \lambda_R=F_R(0),\quad
V_R=w_R^{\mathsf T}G_cw_R .
\tag{NGL1}
\]
旧 NMT/NSR/NGP 的确定性输入为 \(0\le G_c\le1\)、\(G_c(0)=1\)、平移不变、有限测试 PSD、\(F_R\le\lambda_R\) 与 \(\lambda_R\ge1\)。不假设某个临界纯幂或数值指数。

原 \(Q_R\) 按 \(w_R(a)w_R(b)G_c(a-b)/V_R\) 抽取有序 physical marks，再抽一条边界 \(a\triangle b\) 的原 sourced integer current。保留完整 marked odd 记录
\[
\omega=(a,b,S,\xi),\qquad
N=|S|\ge1,\quad M=|\xi|,\qquad \mu_\omega=\mathbf1_S/N .
\tag{NGL2}
\]
重复 marks 的物理根不删；只有空 odd 图使用 marked singleton，一般重复 marks 的非空偶分量仍保留。没有添加 vacuum、size bias、均匀重抽物理 marks 或另选一个分量。概率电荷 \(\mu_\omega\) 只是这个原记录的函数。

沿用原固定 \(M_0,b_0,\eta_0\)、\(\mathcal B_R=\sum_z e^{-|z|_2^2/(4R^2)}G_c(z)^2\)、\(n_R=b_0\lambda_R/\mathcal B_R\) 及
\[
\begin{gathered}
\mathcal A_R=\{S\subset Q_{M_0R},\ \sum_{x\in S}w_R(x)>n_R\},
\qquad Q_R(\mathcal A_R)\ge\eta_0>0,\\
D_R(S)=\frac{R^3}{\lambda_RN^2}
\sum_{\substack{x,y\in S\\|x-y|_\infty<R}}G_c(x-y),
\qquad \Theta_R(E)=E_{Q_R}[\mathbf1_ED_R].
\end{gathered}
\tag{NGL3}
\]
\(Q_s=\{|x|_\infty\le s\}\)。\(E\) 是任意原记录事件，尤其可以保持 \(E=\mathcal A_R\)。它不必平移不变；本稿不重新条件化 shape 后更改其分布。

令 \(p=Q_R(E)>0\)、\(m_E=E_{Q_R}[\mathbf1_E\mu_\omega]/p\)，这是原临界法中的确定概率电荷。对实 \(\ell^1\) 系数 \(v\)，\(\|v\|_K^2=\sum_{x,y}v_xK(x-y)v_y\)。旧 NGP14–19 已闭合
\[
\begin{gathered}
\mathcal V_R(E)=\frac{R^3}{\lambda_R}
E_{Q_R}\left[\frac{\mathbf1_E}{N^2}
\|\mathbf1_S-Nm_E\|_{G_c}^2\right]\ge0,\\
\Theta_R(E)=\mathcal V_R(E)+b_R(E)-t_R(E),\qquad
0\le b_R(E)\le C_G,\quad0\le t_R(E)\le C_Mp,\\
C_G=8e^{15/8},\qquad C_M=27e^{1/6}.
\end{gathered}
\tag{NGL4}
\]
这里 \(t_R\) 是原 \(|x-y|_\infty\ge R\) 远距部分；硬截断核没有被称为 PSD。\(p=0\) 时所有事件贡献约定为零，不定义 \(q_E/p\) 或除以零。下面非平凡论证均在 \(p>0\) 域。

## 2. 一个确定性 Gaussian 谱分解及其自足依据

置
\[
W_R=\sum_{z\in\mathbb Z^3}w_R(z),\qquad
g_R=w_R/W_R,\qquad
\mathsf L_R=g_R*G_c=F_R/W_R,\qquad
\mathsf H_R=G_c-\mathsf L_R .
\tag{NGL5}
\]
\(g_R\) 是分析用平滑核；原 source、physical marks prior、current 和事件全部仍为 NGL1–3。不能把 \(g_R\) 当作另一条 current 的根分布。

为不要求一个有界的无限 \(\ell^2\) covariance 算子，下面直接用有限正谱测度。在 torus \(\mathbb T^3=[-\pi,\pi)^3\) 上，存在总质量一的正测度 \(\nu\)，使
\[
G_c(x)=\int_{\mathbb T^3}e^{ik\cdot x}\nu(dk),\qquad
\|v\|_{G_c}^2=\int_{\mathbb T^3}|\widehat v(k)|^2\nu(dk),
\quad \widehat v(k)=\sum_xv_xe^{ik\cdot x}.
\tag{NGL6}
\]
这是经典 Herglotz 表示，可在本合同内如下核对。对有限立方体 \(B_n=\{0,\ldots,n-1\}^3\)，以
\((2\pi)^{-3}|B_n|^{-1}E_{\mu_c}|\sum_{x\in B_n}\sigma_xe^{ik\cdot x}|^2\)
作为 Lebesgue 密度，得到非负总质量一的测度 \(\nu_n\)。其第 \(h\) 个 Fourier 系数为 \(G_c(h)\prod_i(1-|h_i|/n)_+\)。紧 torus 上取弱收敛子列，逐个 Fourier 系数极限是 \(G_c(h)\)；三角多项式稠密给唯一性。对 \(\ell^1\) 的 \(v\)，Fourier 级数一致收敛、二重和绝对收敛，故 NGL6 由有限测试通过。实偶 \(G_c\) 也使 \(\nu\) 偶。此经典构造不是本稿新定理归属。

离散 Gaussian 的 Fourier 变换满足
\[
\widehat w_R(k)
=(2\pi)^{3/2}R^3
\sum_{m\in\mathbb Z^3}e^{-R^2|k+2\pi m|_2^2/2}>0,
\qquad
0<\widehat g_R(k)=\widehat w_R(k)/W_R\le1 .
\tag{NGL7}
\]
可直接验证该 Poisson 公式：右边是连续、绝对一致收敛的 periodized Gaussian，其第 \(x\) 个 Fourier 系数由整个 \(\mathbb R^3\) Gaussian 积分算得 \(e^{-|x|^2/(2R^2)}\)。左边绝对收敛且有相同系数，故相等。上界一来自 \(g_R\) 的概率质量和三角不等式；实性来自偶性。

有限正测度与绝对可和卷积现在给
\[
\|v\|_{\mathsf L_R}^2
=\int\widehat g_R(k)|\widehat v(k)|^2\nu(dk),\qquad
\|v\|_{\mathsf H_R}^2
=\int[1-\widehat g_R(k)]|\widehat v(k)|^2\nu(dk).
\tag{NGL8}
\]
因此 \(0\preceq\mathsf L_R,\mathsf H_R\preceq G_c\) 作为实 \(\ell^1\) 二次型，且两者相加为 \(G_c\)。不主张 \(\mathsf H_R(x)\) entrywise 非负；不对原硬截断核套此谱顺序。

## 3. 逐原记录和同记录中心化低频部分的统一支付

由旧 \(F_R\le\lambda_R\) 及非负性，
\[
0\le\mathsf L_R(x)\le\lambda_R/W_R .
\tag{NGL9}
\]
所以任意非负概率电荷 \(\mu\)，无论其支撑、几何或与事件如何相依，都满足
\[
0\le\|\mu\|_{\mathsf L_R}^2
\le\frac{\lambda_R}{W_R}\Big(\sum_x\mu_x\Big)^2
=\lambda_R/W_R .
\tag{NGL10}
\]
这正可用于每一条原记录 \(\mu_\omega=\mathbf1_S/N\)，没有将同一样本中的随机点偷换成独立点。

对所有实 \(R\ge2\)，立方体 \(|x|_\infty\le R/2\) 至少有 \(R^3/8\) 个格点，其上 \(w_R(x)\ge e^{-3/8}\)。故取明确绝对常数
\[
W_R\ge e^{-3/8}R^3/8,\qquad
C_0=8e^{3/8},\qquad R^3/W_R\le C_0 .
\tag{NGL11}
\]
该粗格点计数用 \(2\lfloor R/2\rfloor+1\ge R/2\)，不要求整数 \(R\)。于是逐记录就有 \(R^3\|\mu_\omega\|_{\mathsf L_R}^2/\lambda_R\le C_0\)。

定义原中心化能量的两个非负部分
\[
\mathcal V_R^{\rm lo}(E)=\frac{R^3}{\lambda_R}
E_{Q_R}\left[\frac{\mathbf1_E}{N^2}
\|\mathbf1_S-Nm_E\|_{\mathsf L_R}^2\right],\qquad
\mathcal V_R^{\rm hi}(E)=\frac{R^3}{\lambda_R}
E_{Q_R}\left[\frac{\mathbf1_E}{N^2}
\|\mathbf1_S-Nm_E\|_{\mathsf H_R}^2\right].
\tag{NGL12}
\]
全程保留同一个原随机 \(N^{-2}\)。由 NGL8，
\(\mathcal V_R=\mathcal V_R^{\rm lo}+\mathcal V_R^{\rm hi}\)。
对低频核作 Hilbert 均值—方差恒等式，交叉项因 \(E[\mathbf1_E(\mu_\omega-m_E)]=0\) 消失，得到
\[
\boxed{
0\le\mathcal V_R^{\rm lo}(E)
=\frac{R^3}{\lambda_R}
\left(E[\mathbf1_E\|\mu_\omega\|_{\mathsf L_R}^2]
      -p\|m_E\|_{\mathsf L_R}^2\right)
\le \frac{pR^3}{W_R}\le C_0p .}
\tag{NGL13}
\]
所有期望都在原 \(Q_R\)。这不是 NGP13 的独立双记录交叉量；这里用的是同一原记录的二阶平方，再减其同法均值。若只把它写为原条件期望，则除以 \(p\) 后仍至多 \(C_0\)；该说明仅是已证式的算术商，没有改成另一个实际实验。

NGL13 是本稿实际支付的有限增量。它甚至适用于任意随机概率电荷：这一普适性说明证明没有支付 native shape 的额外高频随机几何，不能据其“同记录”措辞扩大成整个原能量有界。

全部 onsite 仍在。未中心化核的对角准确为
\[
\mathsf L_R(0)=\lambda_R/W_R,\qquad
\mathsf H_R(0)=1-\lambda_R/W_R,\qquad
\sum_x\mu_\omega(x)^2=1/N .
\tag{NGL14}
\]
两个对角系数相加仍为原 \(G_c(0)=1\)。中心化时其共同系数矩阵仍是旧 \(\Gamma_E\)；对角和也按这两系数拆分。不能从一个完整 PSD 平方的上界额外推出每个 signed 展开项的独立上界。

## 4. 精确频率范围和真实未付剩余量

NGL4 与 NGL12–13 只给
\[
\boxed{
\mathcal V_R^{\rm hi}(E)-C_Mp
\le\Theta_R(E)
\le\mathcal V_R^{\rm hi}(E)+C_G+C_0p .}
\tag{NGL15}
\]
因此在同一 \(\mathcal A_R\) 上，高频剩余量的一致界仍等价于原 NE7 均值的一致界。这一等价本身不算第二项支付，也不证明费用发散。

令 \(T_zv(x)=v(x-z)\)。对每个实 \(\ell^1\) 电荷，偶 \(g_R\) 与平移不变性给
\[
\|v\|_{\mathsf H_R}^2
=\frac12\sum_zg_R(z)\|v-T_zv\|_{G_c}^2 .
\tag{NGL16}
\]
展开两平方项，用 \(\|T_zv\|_{G_c}=\|v\|_{G_c}\)，交叉项的 \(g_R\) 平均恰为 \(\|v\|_{\mathsf L_R}^2\)，即得该式。绝对交换由 \(\|v\|_1^2<\infty\) 与 \(g_R\) 质量一保证。这里是同一个已抽出电荷的分析用平移，并非新 current、新的 physical marks 或独立记录。原事件不平移后重抽。

记原 Fourier 方差
\[
\mathfrak v_R^E(k)=
E_{Q_R}[\mathbf1_E|\widehat\mu_\omega(k)-\widehat m_E(k)|^2]\ge0 .
\]
非负 Tonelli 使 NGL12 等价于
\[
\mathcal V_R^{\rm lo}(E)=\frac{R^3}{\lambda_R}
\int\widehat g_R\,\mathfrak v_R^E\,d\nu,\qquad
\mathcal V_R^{\rm hi}(E)=\frac{R^3}{\lambda_R}
\int(1-\widehat g_R)\mathfrak v_R^E\,d\nu .
\tag{NGL17}
\]
行和零只使 \(\mathfrak v_R^E(0)=0\)，并不控制非零频率。这一同记录方差不能以 NGP 已付的一阶计数势替代。

下面给低频范围的明确含义。定义有限绝对常数
\[
C_*=\left(1+2\sum_{j\ge1}e^{-\pi^2(2j-1)^2}\right)^3 .
\]
对 \(R\ge2\) 以及 torus 的最短坐标代表 \(k\)，NGL7 给双侧估计
\[
C_*^{-1}e^{-R^2|k|_2^2/2}
\le\widehat g_R(k)
\le C_*e^{-R^2|k|_2^2/4}.
\tag{NGL18}
\]
证明：分母在去除共同 \((2\pi)^{3/2}R^3\) 后是
\(D_R=\sum_m e^{-2\pi^2R^2|m|^2}\)，满足 \(1\le D_R\le C_*\)；后者由 \(R\ge2\) 和 \(8j^2\ge(2j-1)^2\) 逐坐标比较。分子取 \(m=0\) 给下界。对上界，每坐标 \(|k_i+2\pi m_i|\ge|k_i|\)，把指数等分为两半并提取 \(e^{-R^2|k|^2/4}\)；剩余和不超过 \(\sum_m e^{-|k+2\pi m|^2}\le C_*\)，因为非零整数 \(m_i\) 给 \(|k_i+2\pi m_i|\ge\pi(2|m_i|-1)\)。没有数值计算。

故对任意**固定** \(A>0\)，原同记录中心化频率球满足真正的统一界
\[
\boxed{
\frac{R^3}{\lambda_R}
\int_{|k|_2\le A/R}\mathfrak v_R^E(k)\nu(dk)
\le C_*e^{A^2/2}\mathcal V_R^{\rm lo}(E)
\le C_0C_*e^{A^2/2}p .}
\tag{NGL19}
\]
球是 torus 上按上述最短代表定义的可测集；即使某个有限 \(R\) 下它覆盖全部 torus，式子仍合法。但常数随 \(A\) 增长，不允许 \(A\to\infty\) 后保留同一常数。

反向地取 \(A_*=2\sqrt{\log(2C_*)}\)，则 \(|k|_2\ge A_*/R\) 上 \(1-\widehat g_R\ge1/2\)，所以
\[
\mathcal V_R^{\rm hi}(E)\ge
\frac{R^3}{2\lambda_R}
\int_{|k|_2\ge A_*/R}\mathfrak v_R^E(k)\nu(dk).
\tag{NGL20}
\]
这只精确定位仍保留的原频率预算，不是该预算发散或有界的证据。高频核一般有 signed 空间条目；不能将其逐项正部套一个被删去 onsite 的核。

## 5. 原完整 RN 与近窗中的已付部分

保留旧 NKA/NGP 的辅助 \(\tau_u=e^{-u}\tanh\beta_c\)、\(\beta(u)=\operatorname{arctanh}\tau_u\) 及其真实原 Gaussian law \(Q_{R,u}\)。其 own physical prior 用 \(G_u,V_{R,u}\)。对每固定 \(u>0\)，完整记录 RN 为
\[
\frac{dQ_R}{dQ_{R,u}}(a,b,S,\xi)
=\frac{V_{R,u}}{V_R}e^{uM}\kappa_u(S),\qquad
\kappa_u(S)=d_{\beta_c}(S)/d_{\beta(u)}(S)>0 .
\tag{NGL21}
\]
\(d_\beta(S)\) 是 NKA7 的有限 incident-edge spin 可观测量，绝非无限 partition quotient。这里的核 \(\mathsf L_R,\mathsf H_R\)、中心 \(m_E\)、事件 \(E\)、阈值和 \(\lambda_R\) 全按原临界法固定，不随 \(u\) 改名。

对 \(K=\mathsf L_R\) 或 \(\mathsf H_R\)，置 \(Z_{K,E}=\|\mathbf1_S-Nm_E\|_K^2\)，并分别记 \(\mathcal V_R^K=\mathcal V_R^{\rm lo}\) 或 \(\mathcal V_R^{\rm hi}\)。NGL8 保证 \(0\le Z_{K,E}\le4N^2\)。使用同一原 \(N^{-2}\) 的非负 Laplace 积分和完整 NGL21，
\[
\mathcal V_R^K(E)=\frac{9R^3}{\lambda_RV_R}
\int_0^\infty uV_{R,u}
E_{Q_{R,u}}\left[
\mathbf1_E Z_{K,E}e^{-u(3N-M)}\kappa_u(S)\right]\,du .
\tag{NGL22}
\]
所有 record 函数的 \(u\)-可测性和同正支持沿用已闭合 NKA9；可数空间与非负性准许 Tonelli。固定 \(R\) 时原左侧至多 \(4R^3/\lambda_R\)，所以积分有限。这一身份不省略任一 RN 因子，也不是对整个 infinite spin law 作绝对连续变换。

令 \(\mathcal J_R^{K,\mathrm{near}}(E;U)\) 为 NGL22 积分只取 \(0<u<U\) 后、连同原前因子的完整量。对任意确定 \(U\in(0,\infty]\)，非负性和**已证 NGL13**直接给
\[
0\le\mathcal J_R^{\mathsf L,\mathrm{near}}(E;U)
\le\mathcal V_R^{\rm lo}(E)\le C_0p .
\tag{NGL23}
\]
这是原 near-window 的一个明确非负中心化谱部分的实际支付；不是把热身份本身算支付。对 \(\mathsf H_R\) 没有类似一致界。

若 \(E\subseteq\mathcal A_R\)，令旧 \(U_R^{(\alpha)}=(\alpha+4)\log R/(3n_R)\)，其中固定 \(\alpha>0\)；它与谱测度 \(\nu\) 是不同对象。回到原 \(Q_R\) 并精确积分 \(u\ge U\)，任何这两个核的尾满足
\[
\mathcal V_R^K(E)-\mathcal J_R^{K,\mathrm{near}}(E;U)
=\frac{R^3}{\lambda_R}E_{Q_R}\left[
\mathbf1_E\|\mu_\omega-m_E\|_K^2(1+3UN)e^{-3UN}\right]
\le\frac{4pR^3}{\lambda_R}(1+3Un_R)e^{-3Un_R}.
\tag{NGL24}
\]
旧 \(n_R\ge c\sqrt R\) 给窗口趋零，代入得旧 \(O_\alpha(R^{-\alpha})\) 尾机制。本稿不重计它为新尾定理；真正新增统一部分是 NGL13／19／23。余下 \(\mathsf H_R\) 的近窗仍含完整 \(Z,N,M,\kappa_u\) 的同法联合期望。

## 6. finite-first、真实增量及来源形成范围

固定实 \(R\)，先用旧 complete-record TV \(Q_{R,H}\to Q_R\)。上述 \(\mathsf L_R,\mathsf H_R,G_c\) 作为原无限临界**确定测试核**可直接评价有限记录，不把有限盒 covariance 换成平移不变对象。所有概率电荷的核二次型有固定有限界；\(\|E_{Q_{R,H}}\mathbf1_E\mu_\omega-E_{Q_R}\mathbf1_E\mu_\omega\|_1\le2d_{\rm TV}\)，故 \(p>0\) 时其条件中心也在 \(\ell^1\) 中收敛。相应中心化能量由有界核、\(\ell^1\) 控制和 TV 在固定 \(R\) 通过。先固定 \(R,u>0\) 的辅助通过，再在可数记录上积分，最后研究全部实 \(R\)；没有交换未证明的 volume／\(u\)／scale 联合极限。

经典正谱表示、Gaussian Poisson 公式、Hilbert 方差分解、谱乘子和 Laplace/Tonelli 不归本稿首创。旧 NSR/NMT/NGP 拥有 \(F_R\le\lambda_R\)，旧 NGP 拥有原平均项／远距项和中心化接口，旧 NKA 拥有完整 RN 与窗外支付。新有限组合只把**同一原中心化二阶量的一个确定非负谱部分**付成 \(C_0p\)，并明确其 fixed-band 和原热近窗含义。NGL15–17／20–22 的接口部分不被另计为支付。

已闭合 NOM4–5／22／25 的原总均值与近窗仍保持其明确尺度费用；本稿没有证明比它更小的完整费用。没有从 paid low 部分的存在推定它占原能量的非消失比例，没有证明剩余 high 部分较小，没有把这两个名字当作额外假设来关闭原问题。原 \(\Theta_R(\mathcal A_R)\)、NE7／NKA19 一致常数、非消失原响应、正第四幅度及完整三维 conformal-limit 目标均 **OPEN**。完整 Gaussian 是 route 的 probe，原题全部实 Schwartz、固定纯幂、全实 mesh、非 Gaussian、OS／cluster 和全部有限像 Möbius／SCT 要求不缩减。

形成时本人先独立保存 115 LF Gaussian-frequency forming 节点，随后因 parent 正式指定而暂停，完成无关 MOP 的唯一完整非作者审票并正式交付后才恢复本稿。Parent 始终只给目标范围与定性元状态要求，没有读 forming 正文、给出本稿公式／证明／修补或预选审者。MOP 作者后到的接收仅收到身份消息，本人此形成段没有打开其接收正文；MOP 的数学不是 NGL 前提。没有向潜在审者发送形成公式，或打开他人 forming 稿。

本次实际读深如下；精确路径／七身份见 companion freeze。旧作者身份和旧接受是历史，不自动变为新全文阅读或新票。

| 来源 | 本形成段实际范围与用途 |
|---|---|
| 自己的 115 LF forming 节点 | 本段单次全文读 2577b5；保留初次暂存状态，不回填为当时已冻结 |
| NGP main | 本段新全文 1–220 fa591b、221–317 b533bd；前暂停段也曾完整读 ee98bd／9f938c；直接原 law、中心化／远距、RN／限序 |
| NGP final complete review | 本段新全文 1–170 8bddd7、171–313 c0a94b；不继承该审者所列 primary／祖先读深，不增旧票 |
| NGP actual author acceptance | 本段新全文全部 90 LF，c0a94b；旧真实接收及范围 |
| NGP freeze／delivery／input guard／root adoption | 行政 JSON 与身份保护；本段不称新全文语义读取这些正文 |
| NKA-v2 main | 本段新读 1–155 /340 LF，b533bd；原记录、有限局部因子、RN 与 fixed-u TV；其余本稿所需尾合同由全文已读 NGP 承载 |
| NOM main | 本段新读 1–90、240–368 /390 LF，c9fad3；准确旧总费用和近窗，不重算全阶矩为新结果 |
| NIP main | 暂停前新读 1–225 /340 LF，dd34f7；有限原路径查重，不作本低频 lemma 前提 |
| NSM／NLA／NOM／NE 及有限旧缓存关键词 | 只记有限导航；含截断的 0d7c1c 不记全文，也不据未命中宣称全库无先行结果 |
| 旧 local-chain 两件及 MOP 两个本人最终件 | 仅身份保护与角色时序，不是本候选数学前提 |

没有新远端全库或全球优先性主张；没有新读或复制整篇外部论文、没有把他人来源读账冒充本人阅读。上述经典 Fourier 工具已在 §2 给出本合同内所需解析证明，MMS 仅通过旧 NGP 已审范围使用，不重审其 primary。

只用手工解析；没有数学程序、数值/CAS、图枚举、模拟、旧 checker 或 received helper。uv Python 只作自写文本、JSON、路径、时间及 byte identities。仅新写 scratch，所有旧冻结件、repo、stage、remote、peer/shared 与其他 unit 原样保留，AGENTS2 未读。完整主稿与 source freeze 须各自实际最终全文自读并守卫后才正式交付；未来完整非作者审查、真实作者接收、parent 采用均未预签。
