# SPB030 完整非贡献者独审：原临界态的严格平面边响应

Ising **3.3.7**；2026-10-12 UTC；独立审者 **peer032**。这是对下面两个已冻结作者 v1 对象的一次新的完整数学审查。作者为 **root＋audit_response**，审者未参与本对象形成。本文件不改动作者稿、交接、任何旧源或旧审稿，也不记录尚未发生的作者接受或发布。

## 1. 结论、绑定对象与审查角色

**PASS；没有必须修改项。** 主稿全部九节、SPB1–24 及所有未编号证明，与全部作者交接，均已实际全文阅读。有限辅助法则、逐项符号、原无限态识别、全部非负可和源与各个归一化系数形成一条完整证明。结论是：同一个预先指定的物理平面边，对每个确定性非零非负 \(\ell^1\) 上半空间源，都给出严格的原条件方差响应。

| 作者冻结对象 | bytes / LF | Git blob | SHA-256 |
|---|---:|---|---|
| `work/strict-plane-bond-response.md` | 21439 / 255 | `186009d35da8017fa6f219a4d8ed55508e6dc164` | `9e7452f5eed2fb4509d26622e1247870213ebfa1d64d414334a48502930a1258` |
| `msg/strict-plane-bond-response.md`，审前交接 | 14810 / 84 | `4449c2dc9dff2d680fcf8a22a5d3e5a236a5ae5f` | `6800dc3a6aadda6b11ebca62d80d1ae84ff34c3e868a02ce846beee8703bc3c3` |

两件均为 UTF-8、0 CR、末尾有 LF。本审查只绑定这些字节。主稿实际全文读域为 **1–90、91–175、176–255**；交接为 **1–84**。这是第一次对 SPB 的新完整独审，没有 v1 修订为 v2 的往返，也没有第二张或沿用其他对象的数学审票。

审者此前形成过 DBM、CWR、MIO、MISR、IDF 等不同对象，审过 MSC、MSIL、FQE、CDG、MCI 等不同对象；也承担过 PK 来源核查、PSB027 行政组装核查和 bounded peer intake。这些角色均不延伸为 SPB 形成或旧来源的新独审。尤其：PSB 的旧完整数学票属于其指定审者；本人的027组装核对不是那张票。**本次没有打开 IDU029 主稿、审稿或交接，不以 IDU 旧审查代替 SPB 的有限 GKS 证明。** 作者在交接中报告其 IDU 阅读，只作为作者形成记录。

## 2. 本人实际来源读域与前件边界

下列 own 路径相对于本 unit。本文采用的是实际读到的原证明；源元数据和 hash 只识别字节，不算阅读。此前的实际读域仅在明确标记时保留，不伪装成本次 fresh whole read。

| 来源 | 身份与本次实际读取 | 本次采用范围 |
|---|---|---|
| CC，`work/conditional-cumulant.md` | 32822 B / 475 LF；blob `0f31bc91afb452a16bf23c863f7caef3dbb7d0ac`；本次 **1–112、113–205、369–475** | §§1–5 中完整所需证明：物理 fold、CC8 分区函数引理、CC9 FKG、相反 domain 单调性、CC12–16 原态识别；另读来源与剩余尺度段。没有声称重审其全部475 LF。 |
| IF，`work/information-flow.md` | GitHub plugin 固定 `fb22c4ebe822a3ba4c148fbdf56de3b2516a333e`；12473 B / 159 LF；blob `aa38b75deb4bfb22ef40f08631ab311bac009acb`；本次重新完整 **1–100、101–159** | §2 的实际全平面条件产品定理与完整 IF1–3 证明。其 IHR 继承归属保留；不重计该祖先的票。 |
| FCS，`work/folded-cluster-source-law.md` | 37217 B / 422 LF；blob `b27882ccca618b9bbcddd89154c21323a71d9fd4`；本次 **225–338** | FCS20–30 的原响应、删除减真实 reflection-edge 补偿和全源法则界面；仅核 SPB 没有宣称支付它的宏观幅度。 |
| PSB，`work/plane-source-bayes-score.md` | 35648 B / 486 LF；blob `84eea3e0c63918bf4d0e652444211a74d2337c6c`；本次 **17–63、176–199** | PSB1–3 与 PSB16–17 的实际物理 tilt、plane RN 和 TV 系数。SPB 自行支付新的固定 \(\ell^1\) passage。 |
| 旧本人来源记录，`msg/positive-kernel-source-audit-027.md` | 21821 B / 236 LF；blob `37ef07789635a57e7b88a2f462e0ff8c6cf79e85`；本次 **1–116** | 只恢复本人旧 PK/IF/CC 读域和未找到 bounded 旧 PK author ACCEPT 的边界；不是 SPB 的 Gaussian 前件。 |

对应 SHA-256 为：CC `f15e3df6d24a65f4d1de1518dfb9f7153486c3bc19f7d40345af33b695c2b838`；IF `6297624f8f8a45a6cef0ebcf642ee2eb132f8da2e3ed48fae54f75de584361ae`；FCS `1f9809d26e2a380bf40b3a95272726d56a9a2747ee71f256e12ca0b8cf33b1be`；PSB `2e56c63a7f62103a8aaf1642e2a375ec0eacac7a70afb15c7a798f17a7205d68`；旧本人记录 `b834f9da24f4cbb2a40e622b334eceb41fd3ff69be1db2e727cafdd23d072065`。本次实际重算这些身份；IF 的完整 base64 经 plugin 取得，解码只用于文档显示与 hash，没有写入额外源缓存。

此前027组装时本人实际全文读过 PSB main 1–125、126–245、246–365、366–486，review 1–85、86–165、166–246，accepted handoff 1–80、81–167。本次只保留该真实历史读域，不把这次局部重读升级为新的 PSB 数学票。旧 PK 来源核查实际读过 IF 全159 LF、CC305–340；这不能代替本次新读的 CC 所需 §§1–5。

为独立核 IF 使用的原参数范围，本次另实际打开以下官方 PDF 的可读文本：

- [Ding–Song–Sun，arXiv:2107.09243](https://arxiv.org/pdf/2107.09243)，封面 v3，2022-03-28。实际采用 extracted **0–128** 的模型、式(1.1)、Theorem 1.1 和任意 signed background 条件。所需式为 \(\langle\sigma_o\rangle_{g+h}-\langle\sigma_o\rangle_{g-h}\le\langle\sigma_o\rangle_h-\langle\sigma_o\rangle_{-h}\)，有限图、非负耦合、\(h\ge0\)。不是仅对正 \(g\) 的 GHS 结论。未宣称读完该论文全证明。
- [Aizenman–Duminil-Copin–Sidoravicius，作者 PDF](https://www.unige.ch/~duminil/publi/Ising3d.pdf)，封面 2014-02-20。实际采用 extracted **0–166、243–316、354–446** 的模型、free/plus 定义及临界连续性应用，尤其原最近邻三维情形。没有将此作者 PDF 当作另一个出版版本的同一字节，也没有声称重读全33页证明。

这些访问是官方 web PDF **文本**读取，没有本地 PDF 字节身份或页面像素检查声明。DSS 的一般 signed-field 定理和 ADS 的三维原最近邻临界磁化连续性，足以核 IF 的具体使用；本次不递归重审 IHR、DSS 全文、ADS 全文、Lebowitz 全文或整个源仓库。CC 的分区/FKG 推导和 SPB 的有限 GKS 推导已在实际读到的稿件里完整给出。Grimmett、Friedli–Velenik、原 Kelly–Sherman 的作者读取范围不被冒充为本人本次的新读取。

## 3. 原对象、观察函数与定理量词：SPB1–6

这里的 \(\mu\) 始终是未稀释的三维单位最近邻、零场、原 \(\beta_c\) canonical free state。每条无序物理边的 Boltzmann 系数为 \(\beta_c\)，没有把状态换成 \(2\beta_c\) 的齐次模型。\(H=\{x_1>0\}\)、\(P=\{x_1=0\}\)，条件 sigma-field 包含 **P 的全部微观自旋**。

\(e=\{i,j\}\subset P\) 是预先指定的一条最近邻边。观察函数
\[
W_e=\frac{1+\sigma_i\sigma_j}{2}
=\mathbf1_{\{\sigma_i=\sigma_j\}}
=\left(\frac{\sigma_i+\sigma_j}{2}\right)^2
\]
在 \([0,1]\) 内，属于实际非负系数偶平面观察锥。它不是自旋坐标偏序下的 increasing 函数，证明也没有对它直接使用这种偏序的 FKG。常数项对 covariance 没有贡献。

源 \(w:H\to[0,\infty)\) 确定、非零、\(\ell^1\) 可和；\(S_w=\sum_xw_x<\infty\)。因此 \(U_w\) 是确定上界 \(S_w\) 的随机变量，\(v_w\) 非负有界，\(B_e(w)=-\operatorname{Cov}_\pi(v_w,W_e)\) 完全合法。同一个 e 适用于每个这样的 w，e 不是观察自旋后选出的随机边。

\(n_e(x)=2L+|z-i'|_1+|z-j'|_1\) 是两条实际路径的总边数；\(\epsilon_c=(1+e^{12\beta_c})^{-1}\)、\(t_c=\tanh(2\beta_c)\) 均在 \((0,1)\)，所以
\[
b_e(x)=\epsilon_c^{\,n_e(x)+2}t_c^{\,n_e(x)}>0.
\]
在 \(z=i'\) 时，因为 e 为最近邻边，\(n_e=2L+1\)，SPB6 的 \(\epsilon_c^{2L+3}t_c^{2L+1}\) 正确。这里只断言每个固定源严格，绝无对所有源大小、位置或网格的一致正下界。

## 4. 辅助产品法则完全归一化：SPB7–8

令有限原模型的两份独立样本为 \(\sigma,\sigma'\)，并定义 \(\tau_v=\sigma_v\sigma'_v\)。变换 \((\sigma,\sigma')\leftrightarrow(\sigma,\tau)\) 是一一对应，因而
\[
\mu_\Lambda^{\otimes2}(\sigma,\tau)
=\frac{\exp\{\sum_eJ_e(1+\tau_{e_-}\tau_{e_+})\sigma_{e_-}\sigma_{e_+}\}}
       {Z_\Lambda^2}.
\]
先对 \(\sigma\) 求和恰给 \(Z_\Lambda(\tau)/Z_\Lambda^2\)，再对 \(\tau\) 求和恰给1。这里保留了实际全分区函数，未把每个环境分母错误移到外面，也没有使 \(\tau\) iid。

固定 \(\tau\) 的条件模型为同一有限顶点集上的 free ferromagnet，耦合为0或 \(2J_e\)。它不是 CC 的反射 disagreement-set law，也不是 FCS 的实际平方源倾斜；这些不同法则在正文和交接均分清。

对任意有限顶点集 A、B，独立性及 \(\sigma'_B=\tau_B\sigma_B\) 给
\[
E[\sigma_A(\sigma_B-\sigma'_B)]
=\operatorname{Cov}(\sigma_A,\sigma_B)
=E_{\rho_\Lambda}\big[(1-\tau_B)
      \mu^\tau_\Lambda(\sigma_{A\triangle B})\big].
\]
这用了一个差，**没有额外 \(1/2\)**。若使用两个差的乘积才会有该半因子；本文没有混用。重复物理标签通过对称差约去，身份不需要暗含互异前提。

有限 first GKS 的展开是自含的：每个边因子写成 \(\cosh J_e(1+\sigma_{e_-}\sigma_{e_+}\tanh J_e)\)，各系数非负，求和后奇次顶点项消失，保留项非负，分母严格正。因此每个 \(\mu^\tau_\Lambda(\sigma_{A\triangle B})\ge0\)，而 \(1-\tau_B\in\{0,2\}\)。SPB8 从而证明所需 finite second GKS。再对一条边强度求导，导数就是相应 monomial covariance，所以删去非负边不会增加该 monomial 的期望。此推导没有循环使用待证严格性。

## 5. 一次有限能量成本：SPB9–10

有限最近邻图每个顶点度数不超过6，条件局部场绝对值不超过 \(6\beta\)。原 law 的单点条件概率两种符号均至少
\[
\epsilon_\beta=(1+e^{12\beta})^{-1}.
\]
通过 tower，此界对只条件于部分其他自旋也成立。对 N 个互异顶点依次暴露，任一指定图样的概率至少 \(\epsilon_\beta^N\)，且对 box、边界缺边和指定符号一致。

需要的 \(\tau\) 图样事件是 \(\sigma_v=\eta_v\sigma'_v\)。条件于整份独立 \(\sigma'\) 后，右边只是一个确定原自旋图样，\(\sigma\) 仍服从原 \(\mu_{\Lambda,\beta}\)。所以原图样界可直接积分得到 \(\rho_\Lambda(\tau|_S=\eta)\ge\epsilon_\beta^N\)。没有再规定 \(\sigma'\) 的图样，故不出现第二次 \(\epsilon_\beta^N\)。

这里使用原 \(\beta\) 的有限能量，而随后链期望使用条件模型的 \(2\beta\)。两个参数各在合法位置，没有把倍温 finite-energy 概率或错误 iid 产品概率混入原 \(\rho_\Lambda\)。

## 6. 两条不相交链与固定路径自由极限：SPB11–15

对四个互异端点 a、b、i、j，两条 simple vertex-disjoint 路径的顶点总数为 \(\ell_++\ell_-+2\)。令第一条路径的所有 \(\tau\) 为正，第二条为负：指定没有冲突，\(\tau_i\tau_j=-1\)，两条链内部每条边都取得条件耦合 \(2\beta\)。

固定这样的 \(\tau\)，删去链外全部边是合法的 GKS 降耦合。剩余模型为两条独立 free chains 加孤立点。链上由一个首端自旋和各边乘积构成的变量变换是一一对应，边乘积独立且均值为 \(\tanh(2\beta)\)。所以四端点 monomial 的期望恰为 \(\tanh(2\beta)^{\ell_++\ell_-}\)；孤立点分区因子在归一化中抵消。原条件模型期望至少此值。

SPB8 在所保留事件的乘子为2；事件外所有项非负。结合上一节给
\[
\operatorname{Cov}_{\mu_{\Lambda,\beta}}
 (\sigma_a\sigma_b,\sigma_i\sigma_j)
\ge 2\epsilon_\beta^{\,\ell_++\ell_-+2}
        \tanh(2\beta)^{\,\ell_++\ell_-}.
\]
这个系数和每个幂次均正确；不是在一个未经规范化的 selected-path prior 下计算。

对 \(x=(L,z)\)，上路径在高度 L 沿 tangential shortest route 到 \((L,i')\) 后垂直到 i；下路径在高度 \(-L\) 到 \((-L,j')\) 后到 j。\(L\ge1\) 保证各内部位于不同开半空间，两条只在各自不同端点碰到平面；即使投影重叠也没有共享顶点。各自简单，长度总和恰为 \(n_e(x)\)。

先固定 x、e 和路径，再取包含它们的对称 free boxes。被比较的二点、四点矩都是固定 cylinder moments，canonical free 极限直接保留与 box 无关的下界，得到 SPB15。没有构造无限 \(\tau\)-条件 \(2\beta_c\) state，也没有交换 growing path 与 volume limit。mesh 应用同样是每个 mesh 先完成这一 passage。

## 7. 原全平面条件 iid 与严格单点响应：SPB16–17

IF 所支付的不是“有限盒有 Markov 性，故无限两半自动独立”。固定整平面 pattern 后，有限上半盒受到共同 signed field g 和远外层 field b，后者夹在 \(\pm h_N\) 内。单调 coupling 把固定局部目标的 TV 误差界为单点上下磁化差之和的一半；DSS Theorem 1.1 去掉共同 signed g，零场翻转抵消该半因子。加回缺失图和 plus 外层后，误差被 \(\sum_{x\in K}m^+_{Q_N}(x)\) 控制，ADS 给固定 K 时趋于0。

该误差对整平面和远外层 pattern 一致。先在有限 DLR 产品核中替换两侧，再平均可能相关的远外层；计数 cylinder algebra 给共同事件和可测 half-space kernel。故原 \(\mu\) 下条件于全部 \(\mathcal B\)，两侧确为反射同分布的独立核。以上是本人此次完整阅读的 IF 原证明，不从审稿摘要代取。

于是对 \(m_x=E(\sigma_x\mid\mathcal B)\)，
\[
E(\sigma_x\sigma_{\theta x}\mid\mathcal B)=m_x^2,
\qquad v_x=1-m_x^2.
\]
因 \(W_e\) 平面可测，
\[
-\operatorname{Cov}_\pi(v_x,W_e)
=\operatorname{Cov}_\mu(\sigma_x\sigma_{\theta x},W_e)
=\frac12\operatorname{Cov}_\mu
  (\sigma_x\sigma_{\theta x},\sigma_i\sigma_j)
\ge b_e(x).
\]
这里的半因子仅来自 \(W_e\)，正好抵消 SPB15 的2。既没有把无条件独立 replicas 当成实际反射 halves，也没有为原 full-plane kernel 假设 Gaussian、H2 或新的临界速率。

## 8. 真正使用的是逐项符号：SPB18 与 CC 原证明

对任意 x、y，CC3 可取 U、V 分别为两个 nonnegative singleton sources；重复 \(x=y\) 同样允许。取 even plane set \(\{i,j\}\)，并计入 W 的半因子，便得
\[
a_e(x,y)=-\operatorname{Cov}_\pi
 \big(\operatorname{Cov}(\sigma_x,\sigma_y\mid\mathcal B),W_e\big)\ge0.
\]
这是 **每个矩阵元素** 的符号。单有源索引矩阵 PSD 不够：例如向量 \((1,-1)\) 的外积是 PSD 而有负的非对角元。主稿没有用 PO 的较弱 matrix statement 偷换所需 entrywise premise。

本人核过 CC 的完整必要证明。其物理 fold 来自同一原自旋配置，q/t 上半边强度 \(2K\)，上半至 plane 的 t 边 \(2K\)，plane 内边仍为 K。精确 set law 是
\[
\rho_\Lambda(D)\propto
 Z_q(D)Z_t((H_\Lambda\setminus D)\cup P_\Lambda).
\]
这与 SPB7 的独立产品法则不同，物理平面既没有计两次，也没有把 plane marginal 平方。

CC8 的 \(Z(A)Z(B)\le Z(A\cup B)Z(A\cap B)\) 证明保留全部自旋数目因子：先去掉 \(A\setminus B\) 与 \(B\setminus A\) 的 cross edges，再把各侧求和所得的非负 monomial 展开在交集 Ising law 下用 GKS；恢复 cross edges 只增分区函数。对 q、t 两个固定 ambient graph 分别使用，即得真实 \(\rho_\Lambda\) 的 FKG 格条件。

条件 q 源两点函数随 D 增加，含对角的 activity 指标；even plane monomial 的 t 期望随 D 减少。sector independence 把 covariance 化为这两个相反单调函数的 covariance，FKG 给非正。固定有限 cylinder free passage 后，IF 条件 iid 的 \(E(Q_UQ_V\mid\mathcal B)=v_{UV}/2\) 恰识别成上述原响应。全程没有对固定 signed plane field 的条件 Ising 模型擅用 GHS，也没有删去 repeated-label activity。这正是可供 SPB 使用的 CC entrywise sign，归属仍是原 CC 与其经典来源。

## 9. 同一响应的全对角和与 \(\ell^1\) 极限：SPB19–20

有限 F 上，条件 covariance 的双线性给
\[
B_e(w\mathbf1_F)=\sum_{x,y\in F}w_xw_y a_e(x,y).
\]
所有 w 和全部 a 元素非负，故可舍弃 **这个同一响应** 的非对角项，再由上一严格单点估计得到 \(\sum_{x\in F}w_x^2b_e(x)\)。这不是把若干互不正交的 full-complement 方差下界相加。

在计数多个 x、y 的共同满测集上，conditional Cauchy–Schwarz 给 \(|c_{xy}|\le1\)；由 \(0\le W_e\le1\)，粗界 \(|a_e(x,y)|\le2\) 足以支付双重级数绝对收敛：
\[
\sum_{x,y}w_xw_y|a_e(x,y)|\le2S_w^2.
\]
令 \(r_n=\sum_{x\notin F_n}w_x\)。均匀截断误差 \(\|U-U_n\|_\infty\le r_n\)；条件二阶矩和条件均值平方的误差分别不超过 \(2S_wr_n\)，所以 SPB20 的 \(\|v-v_n\|_\infty\le4S_wr_n\) 正确。由此真实响应收敛，且等于绝对收敛双级数，与 exhaustion 无关。

非负对角部分以单调方式趋于全部 \(\sum_xw_x^2b_e(x)\)，其和至多 \(S_w^2\)。非零非负 w 至少有一个严格正系数，与该点 \(b_e(x)>0\) 相乘就证明严格性。对每个确定 w 上述构造成立；不需要为随机的、观察自旋后选定的源提供版本，主稿也没有那种断言。固定源的均匀界不是在 \(a\downarrow0\) 时对 \(S_{w_a}\) 作无根据的一致假设。

## 10. 先支付 normalizer，再给 TV 和方差：SPB21–22

若 \(Z_w=E_\pi v_w=0\)，非负 \(v_w\) 必然 a.s. 为零，响应也为零，矛盾于已证明的 SPB5。因此 \(Z_w>0\) 在使用密度前已经支付，不是循环假设。

\(\ell^1\) 截断给 U 与其反射的均匀极限，IF 条件产品恒等式可按有界收敛传递。因此
\[
E(Q_w^2\mid\mathcal B)=v_w/2,\quad
z_w=EQ_w^2=Z_w/2,\quad
\frac{d\pi_w}{d\pi}=\frac{v_w}{Z_w},
\quad
B_e(w)=Z_w[\pi(W_e)-\pi_w(W_e)].
\]
这是实际全自旋 \(Q_w^2/z_w\) tilt 的 plane marginal，系数与 PSB、FCS 完全一致。没有关于 tilt 后 q-colors 仍公平、完整 \(Q_w^2/z_w\) 密度在 scaling family 上一致有界或 hidden-set density 下界的新主张。

TV 使用 \(\sup_A|\pi_w(A)-\pi(A)|\) 约定。这里 W 本身就是一个指标，因此无需找全平面非局部 Bayes optimizer，
\[
\|\pi_w-\pi\|_{\rm TV}
\ge B_e(w)/Z_w
\ge Z_w^{-1}\sum_xw_x^2b_e(x)>0.
\]
没有多一个2。另一方面 covariance Cauchy–Schwarz 给
\(B_e(w)^2\le\operatorname{Var}(v_w)\operatorname{Var}(W_e)\le\operatorname{Var}(v_w)/4\)，故 SPB22 的
\(\operatorname{Var}(v_w)\ge4(\sum_xw_x^2b_e(x))^2\) 正确。所有量对固定源有限。不能从该正数反推 scaling family 上 \(Z_w\) 有固定下界，或 TV / variance 有统一正 floor。

## 11. 证书的尺度费用及全部实网格：SPB23–24

\(\lambda_c=-\log(\epsilon_ct_c)>0\) 恰给
\(b_e(x)=\epsilon_c^2e^{-\lambda_c n_e(x)}\)。若原候选源
\(w_{a,x}=ca^{3-\Delta}f(ax)\)，固定 \(c>0\)、\(\Delta\in(1/2,1)\)、\(0\le f\in C_c^\infty\) 非零且支撑离 plane 至少 h，则每个用到的 \(x_1=L\ge h/a\)。所以对明确的保证量
\[
\mathcal L_a(e):=\sum_xw_{a,x}^2b_e(x)
\le \epsilon_c^2e^{-2\lambda_ch/a}\,
       c^2a^{6-2\Delta}\sum_xf(ax)^2
=O_f(a^{3-2\Delta}e^{-2\lambda_ch/a}).
\]
常数可以依赖固定 c、\(\beta_c\)、\(\Delta\)、f、h；并未让它依赖正在趋零的 a。紧 smooth 支撑的 Riemann 和给全实 \(a>0\) 足够小时的一致界。非零非负 smooth f 在一个开球内严格正，故所有足够细实网格都含一个非零源点；因此 \(\mathcal L_a>0\) 的量词也成立。

正确的不等式方向是 **实际响应 \(\ge\mathcal L_a\)**，同时 **这个显式保证量 \(\mathcal L_a\le\) 上式且趋零**。两式绝不推出实际响应有该指数上界，也不推出它一定趋零。不能凭“每个 mesh 严格”排除某个 Gaussian limit。本文已明确这种方向，不需要修订。

这个费用只用路径距离和源格点数，不需要 H2、\(E_\Delta\)、G 或幂律上界。它也没有支付固定物理高度源的 order-one 响应、Gaussian/Binder 模数的速率、反映在原宏观 source normalizer 下的正 variance floor，或任意 growing-support 的极限交换。

## 12. 已得原 law 入口与仍欠的补偿幅度

新结果的具体作用是：它给出预先指定、有限、属于实际 positive-even cone 的 \(W_e\)，并证明它对每个非零非负 summable source 有严格原响应。这个结论属于原 \(\mu\)，不是 iid dilution、独立 marked-comparator、random-current source prior 或换耦合实验。

同时，FCS22 的实际公式仍是删除贡献减去真实 reflection-edge repair 的平均。两项分别非负，不允许为了求下界而删掉第二项；本稿没有这样做。SPB 的图样事件用于一个准确的非负 **有限 spin covariance** 积分，不能直接搬到 FCS 的有补偿 selected-cluster 和式里。新的微观严格性不等于已控制 FCS25 或 FCS30 的宏观量，也不是一个新 non-Gaussian 证明。

作者明确继承 GKS/Percus–Lebowitz 方法、CC 的符号和 IF 的条件产品归属。本文无需接受世界性优先权断言；作者只报告 bounded 比较范围，在实际已读域内未发现相同显式无限原态全非负源证书。旧 CC 的有限 exploration 未重跑，也不作本证明证据。SAC030 intake、文献 screen、028/029 其他对象均未进入本审查的数学前件。

原目标中的固定纯幂 c、全部正实网格的同一 \(\mathcal S'\) law、全部实 Schwartz 混合矩、非 Gaussian、完整 scalar OS（含 clustering）、分离点光滑 Schwinger kernels、单位 Riesz 二点规范和完整 finite-image Möbius/SCT covariance 仍 **OPEN**。本审查不证明它们、不反驳它们，也不将条件或固定源结论当作原完整题的解答。

## 13. 审查处置、完整覆盖与冻结流程

本次逐项覆盖：§§1–2 的原模型/定理与 SPB1–8；§§3–4 的有限能量及两链 SPB9–13；§5 的固定 free passage 与真实 plane 识别 SPB14–17；§6 的 entrywise sign、全部源对角和及 \(\ell^1\) SPB18–20；§7 的 normalizer、TV/variance、证书成本 SPB21–24；§§8–9 的来源、形成归属、未读范围和原 OPEN。全部未编号说明和完整84 LF handoff 也纳入这张新票。

**最终数学处置：PASS，无必须修改项，无阻断问题，无要求作者解冻重写的事项。** 这里允许采用的只是作者明确写出的固定源严格定理、它的显式定量证书和合法 Bayes 后果；不能延伸为实际宏观正下界、Gaussian 排除或新条件 kernel 的独立性假设。

本审稿只用手推、实际文本阅读和文档身份操作；未运行数学程序、CAS、simulation、枚举或旧 checker，Python 仅经 uv run 用于文档/base64/hash。未读 AGENTS2.md。创建前实际确认唯一授权 review 路径不存在。所有作者对象、旧源、peer 和 shared 文件只读，未生成报告、README、source、manifest 或发布动作。

本文件保存后，审者将实际全文读回，再重核作者 main、审前 handoff 和本审稿的完整身份，最后另取读后 clock。只有完成这些真实操作后才发送正式冻结身份；该将来式不提前记录完成。作者随后必须亲自完整读取本审稿再接受或提出异议，本文件不预记其接受。此前或其他对象的票均不替代此流程。

