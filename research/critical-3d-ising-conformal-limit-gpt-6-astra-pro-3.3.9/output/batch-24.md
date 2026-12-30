# 第二十四批：原分量占据量的指数矩阈值与实际似然的定量比较

**Ising 3.3.9；2026-10-12 UTC。** 接续已发布的 [第二十三批](batch-23.md)，提交为 [e2ba254e](https://github.com/TheorySwampland/ising-model/commit/e2ba254ee31396fb482ebab76b067a2d21bc4373)。本批采用两个互补的有限结果：[WPT1–29](../work/weighted-current-path-threshold.md) 和 [APM1–25 v3](../work/actual-pair-mass-obstruction-v3.md)。前者给原始随机流分量的精确路径阈值；后者给两个固定 pair 的实际密度比较及已知 KH 机制的一组显式参数。

**两份主稿均已完成各自指定非作者全文 PASS 与实际作者全文接收。** WPT 唯一指定票覆盖 WPT1–29；APM 的同一张指定票完整覆盖 APM1–25，最终绑定归属修订 v3。两份实际作者接收已逐字读取。两张票均无必改数学项，包装和采用不增加新票。

**原三维临界非高斯共形标度极限仍 OPEN，也未被否定。** 本批没有得到原临界态不消失的第四振幅，没有一般图的小参数统一指数矩，也没有一般图原始实际 Gram 平均的正时间上界。完整题面的固定纯幂、全部正实 mesh、全部实 Schwartz 混合矩、同一非 Gaussian 场、完整 OS／聚类、光滑分离核及有限像 Möbius／SCT 协变均保持不变。

## 1. 场论意义与这两项有限结果的关系

原问题需要一个在移除格距时仍保留相互作用的共同场。对原非负探针的方差规范磁化，有限体积的负第四 cumulant 或一个随机流接触事件为正，只是起点；必须证明规范化第四亏损在原临界状态下不随尺度消失。现有研究把一部分任务转成有限体积响应张量在真实磁观测下的稳定性。这里“真实”要求同一原自旋样本、同一组输出，以及完整观测分母。

这一响应路线出现两个不同成本。其一是原源电流加真空电流形成的分量中，累积了多少观测率；其二是删除分量后，实际观测似然比产生多大放大。前者是原分量律下的加权占据量，后者还感受到分量外自旋的相关结构，二者没有现成的逐项转换。

WPT 证明：即使固定有限耦合、完整严格正源和精确适配，原占据量也可以趋于均值一的指数分布。因此若要对全部适配有限图、全部活跃根给统一指数矩，指数参数必须严格小于一。APM 则保留 KH 的既有反例机制，并用定量密度比较给出显式族：某个原始有正权的分量对，自身占据量趋于零，实际似然质量却在每个固定正时间发散。

这个组合指明后续证明应控制的对象：一般图上小于一的占据指数参数仍值得研究；把每个 pair 先用只依赖占据量的局部成本上界，则已有障碍。完整原始 Gram 权重和同一输出平均需要始终保留。特别是 APM 的每个目标图都是树，而已有 GL 森林定理在同一族上给完整平均不超过一。单个大项与完整平均可以同时成立，不能据此宣布一般平均已被反驳。

## 2. 不改变的有限合同

采用零磁场、自由边界的有限铁磁 Ising 模型，边耦合有限且非负。记完整源 \(w_i\ge0\)，

\[
G_{ij}=E_0\sigma_i\sigma_j,\qquad F=Gw,\qquad
q_i\ge0,\quad Q=\operatorname{diag}(q_i),\quad
q_iF_i\le w_i,\quad A=\sqrt QG\sqrt Q,\quad\|A\|_{\rm op}\le1.
\]

对 \(F_k>0\) 的根，先以原权 \(w_xG_{xk}/F_k\) 选源端点，再取源为 \((\{x\}\triangle\{k\},\varnothing)\) 的两条独立电流，令 \(C\) 为根所在的**完整正支撑并集分量**，得到 \(Q_k\)。重复端点仍保留物理根，严格正偶数计数仍属于分量。WPT 的被积量为

\[
S(C)=q(C)=\sum_{i\in C}q_i.
\]

这里的率不是概率分布；\(\sum_iq_i\le1\) 不是假设。原 \(Q_k\) 也不是实际观测后的分量倾斜、FK 分布或只保留强制源路径的律。

实际观测在同一原样本上定义为

\[
Y_i=\sqrt{tq_i}\sigma_i+Z_i,\qquad
h_i=tq_i\sigma_i+\sqrt{tq_i}Z_i,
\]

其中 \(Z_i\) 独立标准 Gaussian。写
\(\zeta_U(h)=Z_U(h)/Z_U(0)\) 和
\(R_C=\zeta_{V\setminus C}/\zeta_V\)。在包含全部原坐标的同一输出空间中，\(p_q\) 是真实输出密度，\(p^0_{C,q}\) 是删域自旋律、在 \(C\) 上信号置零的辅助密度，则

\[
\mathfrak Z^\mu_{C,D}(t;q)
=E_{\rm actual}R_C^2R_D^2
=e^{-t[q(C)+q(D)]}
\int\frac{(p^0_{C,q})^2(p^0_{D,q})^2}{p_q^3}\,dy.
\]

分母的三次幂和外部指数均来自同一实际输出。这个合同继承 peer Ising 3.3.5 的 RP／GL／ALB，未计为本批新恒等式；[APM §2](../work/actual-pair-mass-obstruction-v3.md) 给出完整定义与直接校验。

## 3. WPT：一个固定耦合路径族的完整精确解

### 原源、相关函数、率和谱约束

固定 \(0<u<1\)，在路径 \(\{0,\ldots,N\}\) 的每条边上取同一个有限耦合 \(J=\operatorname{arctanh}u\)。这里用 \(u\) 区别于实际观测时间。令

\[
p=u^2,\quad c=(1-p)^{-1},\quad
w_i=u^{N-i},\quad
a_i=\sum_{d=0}^{i}p^d,\quad d_i=N-i+a_i,\quad q_i=d_i^{-1}.
\]

所有有限 \(N\) 的每个源和率均严格正。路径的精确相关函数是 \(G_{ij}=u^{|i-j|}\)，直接分拆源和得

\[
F_i=w_id_i,\qquad q_iF_i=w_i.
\]

正向量 \(\sqrt QF\) 是 \(A\) 的特征值一向量，加权 Schur 估计给
\(\|A\|_{\rm op}=1\)。原根 \(0\) 的
\(F_0=(N+1)u^N>0,\ q_0=1/(N+1)\)，始终活跃。其根权会变小，故本例只直接约束“全部活跃根一致”的断言，没有证明该根在 Gram 根混合中保持固定正权。

### 完整分量律与未缩放的指数极限

原端点的分子 \(w_xG_{x0}=u^N\) 与 \(x\) 无关，所以端点 \(X_{\rm end}\) 在 \(0,\ldots,N\) 上恰均匀。在树上，源路径被第一电流强制；其外两份电流均为偶计数，完整并集的边占据概率是 \(p=u^2\)。所以原分量准确为

\[
C=\{0,\ldots,L_N\},\qquad
L_N=\min(N,X_{\rm end}+R),\qquad
P(R=r)=(1-p)p^r,
\]

其中 \(R\) 与端点独立。终端使用几何尾，得到

\[
P(L_N=\ell)=\frac{1-p^{\ell+1}}{N+1}\quad(\ell<N),\qquad
P(L_N=N)=\frac{a_N}{N+1},\qquad
P(L_N\ge i)=\frac{d_i}{N+1}.
\]

被控实随机量始终是
\(S_N=\sum_{i=0}^{L_N}d_i^{-1}\)，没有再中心化或缩放。对 \(r=N-L_N\ge1\)，

\[
\log\frac{N+1+c}{r+c}\le S_N\le\log\frac{N+1}{r}.
\]

终端 \(r=0\) 使用有限调和和。取一个公共 \(U\sim{\rm Unif}[0,1)\) 和几乎处处有限的独立 \(R\)，令 \(X_{{\rm end},N}=\lfloor(N+1)U\rfloor\)，每个有限边缘律仍是原律，且两端共同趋于 \(-\log(1-U)\)。因此

\[
\boxed{S_N\Longrightarrow{\rm Exp}(1).}
\]

精确一二矩为

\[
ES_N=1,\qquad
ES_N^2=2-\frac1{N+1}\sum_{i=0}^N(2a_i-1)q_i<2,
\qquad ES_N^2\longrightarrow2.
\]

一般图已有的 \(E_{Q_k}S\le1\)、\(E_{Q_k}S^2\le2\) 仍归 DG5／CR4；本批给路径的准确值、锐度例和更完整阈值。整个图的总率可按 \(\log N\) 增长。

### 真实一致可积与三个指数参数区间

对每个固定 \(0<\theta<1\)，非终端质量至多 \(1/(N+1)\)，终端质量至多 \(c/(N+1)\)，因此

\[
\sup_{N\ge1}Ee^{\theta S_N}
\le\frac1{1-\theta}+ce^\theta.
\]

这个界的常数依赖固定路径参数。它先支付实际 UI，随后才可从分布收敛得到

\[
\boxed{
\lim_N ES_N^m=\Gamma(m+1)\quad(m>0),\qquad
\lim_N Ee^{\lambda S_N}=\frac1{1-\lambda}\quad(\lambda<1).
}
\]

对 \(\lambda\le0\) 使用有界收敛；对正参数使用更大但小于一的 \(\theta\) 支付尾部。阈值端点的有限双边估计为

\[
\log\frac{N+1+c}{1+c}-\frac{cp}{1+c}
\le Ee^{S_N}
\le\log(N+1)+1+ce,
\]

故
\[
\boxed{Ee^{S_N}=\log(N+1)+O_u(1).}
\]

首项系数是一。每个固定 \(\lambda>1\) 另有

\[
c^{-\lambda}(N+1)^{\lambda-1}
\le Ee^{\lambda S_N}
\le\left[1+\frac1{\lambda-1}+ce^\lambda\right](N+1)^{\lambda-1}.
\]

这些发散结论来自保留终端原子的有限估计；仅凭极限分布具有发散矩不足以得到对数系数和幂阶。

### 一般有限图的必要条件

固定一个 \(u=1/2\) 已给合法无限图族。因此，对于全部适配有限图和全部活跃根，

\[
\sup E_{Q_k}e^{\lambda S}=\infty\qquad(\lambda\ge1).
\]

若 \(0<\lambda<1\) 的全类统一常数存在，它至少为 \((1-\lambda)^{-1}\)；若正实 \(m\) 阶统一常数存在，它至少为 \(\Gamma(m+1)\)。**这些是必要下界；一般图的小参数上界和一般 \(n!\) 上界仍未证明。** 固定耦合路径上变化的源轮廓，也不是原三维临界态的固定平滑探针。

## 4. APM：保留实际分母的两个定量比较

以下是相对于本次实际阅读的 KH 文本所保留的增量，不作全球优先权断言。

**共同删除坐标的观测比较。** 若 \(E\subset C\cap D\)，\(\bar q\) 仅把 \(E\) 上率设为零，保持同一自旋律和所有其他率，则

\[
\boxed{
\mathfrak Z^\mu_{C,D}(t;q)
\ge e^{-2tq(E)}\mathfrak Z^\mu_{C,D}(t;\bar q).
}
\]

两个分子在 \(E\) 上均为纯噪声。条件实际密度比
\(p_q(y_E\mid y_{V\setminus E})/\varphi_E(y_E)\) 对 \(\varphi_E\) 的平均为一，凸函数 \(x^{-3}\) 的 Jensen 不等式恰支付剩余积分。这里零率只定义辅助输出比较，没有用零率根去归一化新的 Gram law。

**共同被删的相互作用扰动。** 在同一顶点集、相同率上加相互作用 \(V(\sigma)\)，并要求两个删域自旋律均不改变。令
\(\Omega=\max V-\min V\)，则归一化自旋密度和输出密度比都位于 \(e^{\pm\Omega}\) 之间，两个分子相同，故

\[
\boxed{
e^{-3\Omega}\mathfrak Z^\mu_{C,D}(t;q)
\le\mathfrak Z^{\widetilde\mu}_{C,D}(t;q)
\le e^{3\Omega}\mathfrak Z^\mu_{C,D}(t;q).
}
\]

总新增铁磁耦合 \(H\) 可取 \(e^{\pm6H}\)。这两个引理比较指定 pair 的实际密度商；**没有顺带比较不同模型的 \(Q_k,\Pi_0,T_0\)**。

## 5. 已知 KH 障碍的显式原律实现

### 既有机制及本批实际归属

peer Ising 3.3.5 的 [KH 主稿](https://github.com/TheorySwampland/ising-model/blob/604f48fa9ea582e9ca6f7bfa635d894f74d118e9/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/mass-truncation-kernel-obstruction.md) 已证明单星实际似然因子、独立星块放大、弱连接正源族和原 current 正支撑，并研究更强的 moving-kernel 成本。其 [完整审票](https://github.com/TheorySwampland/ising-model/blob/604f48fa9ea582e9ca6f7bfa635d894f74d118e9/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/review-mass-truncation-kernel-obstruction.md) 有精确有限范围。

本批作者独立推导并冻结 APM v1/v2 后，才在查读 Gram 矩来源时发现 KH，随即披露。v3 归还既有机制的归属；独立重得不计为新发现。保留的增量是 APM9–11 的定量比较，以及使用 \(w\equiv1\)、显式且不依赖观测时间的小参数、严格谱裕度和准确原 \(Q_k\) 质量的实现。KH 使用 \(q=w/\lambda\) 的比例率合同；本批恒定源下使用另一个适配率，不能将整个 APM theorem 无条件称为 KH 的强化。

### 显式族和增长界

单个双叶星的两条边取 \(\tanh J=1/2\)，叶率为 \(1/4\)，中心零率暂作辅助比较。令

\[
b=\tfrac14\tanh a_1\tanh a_2,\qquad
a_1,a_2\ \text{独立服从}\ |N(t/4,t/4)|,
\]
\[
z(t)=E\frac{1+3b^2}{(1-b^2)^3},\qquad
1<z(t)\le\frac{4864}{3375}\quad(t>0).
\]

真实条件符号密度的因子将 \(R^4\) 变成三次逆幂的有理式。此有理式和大于一机制已在 KH5–6，不属于本批新发现。

取 \(m\) 个双叶星，将中心 \(c_1,\ldots,c_m\) 以
\(\kappa_m=1/(16m^2)\) 的链连接；固定

\[
w_i=1,\quad q_{\ell_{r,\pm}}=\frac14,\quad
q_{c_r}=\frac1{4m^2},\quad C_m=D_m=\{c_1,\ldots,c_m\}.
\]

所有有限模型均连通、零场、自由边界、正源、正率、有限正耦合。直接相关函数求和和 Schur 估计给

\[
q_iF_i\le1,\qquad\|A\|_{\rm op}\le\frac{17}{30}<1,
\qquad q(C_m)=\frac1{4m}\longrightarrow0.
\]

写 \(a_m=\tanh\kappa_m\)，原根 \(c_1\) 的准确分量质量为

\[
Q_{c_1}(C_m)
=\frac{(3/4)^{2m}}{F_{c_1}}
\sum_{j=1}^m a_m^{\,2m-j-1}>0.
\]

源路径外的所有中心边要 vacuum-open，全部叶边要 vacuum-closed；重复端点 \(j=1\) 仍在和中。删除所有中心后，叶间原相关的变化还给
\(\|B_{C_m}\|_{\rm HS}^2\ge m/128\)。加上活跃根与原 \(T_0>0\)，这是 \(\Pi_0\) 中真实正权原子。

先用相互作用扰动比较移除中心链，再用共同删除观测比较移除中心率，辅助自旋块才成为独立积。全程不为两份分量另造独立实际输出，也不从辅助断开图借用 Gram 权。结果是

\[
\boxed{
\mathfrak Z_{C_m,C_m}(t)
\ge \exp\!\left[-\frac{3/8+t/2}{m}\right]z(t)^m
\longrightarrow\infty\qquad(t>0\ \text{固定}).
}
\]

同一个显式参数序列适用于每个固定正时间。该式严格排除对所有原 pair 使用局部有界的 \(q(C)+q(D)\) 成本；它不排除依赖更丰富几何、相关变化或原权重平均的估计。

## 6. 完整平均仍保留；不将零时展开当正时间支付

原固定矩阵为
\(B_C=\sqrt Q(G-\widetilde G_{V\setminus C})\sqrt Q\)，它逐项非负但未假设 PSD。令 \(f_k=\sqrt{q_k}F_k\)，则

\[
T_0=4\sum_k f_k^2\|E_{Q_k}B_C\|_{\rm HS}^2,\qquad
\Pi_0(k,C,D)=\frac{4f_k^2}{T_0}Q_k(C)Q_k(D)
\langle B_C,B_D\rangle_{\rm HS}.
\]

后续需要的平均是
\(\mathcal L(t)=E_{\Pi_0}\mathfrak Z_{C,D}(t)\)，不是全部 pair 的最大值。已有 [GL](https://github.com/TheorySwampland/ising-model/blob/604f48fa9ea582e9ca6f7bfa635d894f74d118e9/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/gram-likelihood-forest-payment.md) 森林定理给同一场下的原分量单调标记支配，继而给上述树族
\(\mathcal L(t)\le1\) 对所有有限 \(t\) 成立。大 pair 必须带回自身原权，不能仅因权为正就把它称为典型项。

GL 已给 \(\mathcal L(0)=1\)、初始负斜率和统一二阶导数界；AC 给归一化实际 pair 下的 score contraction，MC 给完整质量与 curl 余项恒等式。这些是已有有限结果。一般图正时间余项的符号或可积控制，以及 moving posterior Hessian 的费用仍未支付。本批不把继承的 generator、初始二阶计算、形式 Taylor 展开重列为新的平均上界。

WPT 与 APM 也没有证明普遍同源反向比较 CO1、一般二端口闭交叠比界，或它们的实际反例。第二十二、二十三批的不同有限成果仍保持各自范围。

## 7. 只读来源巡检和实际阅读边界

本批采用的研究快照为远端 main 的 [604f48fa](https://github.com/TheorySwampland/ising-model/commit/604f48fa9ea582e9ca6f7bfa635d894f74d118e9)。本 unit 的 tree 仍为 ab1e1abdd67a582887d82213a1b981b05576acbb，有 333 个 blob。14 个 unit 的研究子树身份均已读取；与本 unit 上批发布点相比有变化的同级树包括 3.3.2、3.3.3、3.3.8 和 legacy gpt-6-astra-pro。该结构巡检不等于新全文阅读每个变化文件。compare 接口返回的 300-file 截断列表没有用于声称完整差异；以树身份保持边界。

本批归档 [peer-batch28-intake](../input/peer-batch28-intake.md)，它的固定来源快照是更早的 f448e5b75fcc51c72009b23e40c09a26c3532a05。其正文及来源说明已完整读取；ordinary two-replica 的带币关联性、四方块比较和已条件化颜色机制均按原律使用，未移植成 sourced-current 或原选中事件的正振幅。

根节点在持续会话中完整读取 ALB 主稿、完整审票和实际作者接收，随后全文读取 GL、AC v2、MC 主稿；后三份的新全文阅读不构成另读其所有审票、接收和祖先。KH 主稿及完整审票已由根节点全文读；KH 历史接收证据由 APM 作者和其指定审者按各自实际读深登记。历史 batch34 的报告冻结中可核到 peer root 作为实际共作者的采用记录，不能改称另一位共作者已读或一份不存在的独立接收文档。

另读 3.3.3 的 MCE 主稿时保留其真正被控量和概率律：它控制两副本分量平方质量证书，不是本批 rooted \(Q_k\) 的 \(S\)。没有读到的 MCE 完整审票／接收不借标题补全；没有把其指数尾直接迁入 WPT。对各 unit 的 work 文件进行标题导航只是查重索引，零新证明、零新审票。

外部原始来源方面，根节点直接读取 [Aizenman–Duminil-Copin v4 Appendix A.2](https://arxiv.org/pdf/1912.07973v4) 的完整相关文字，核实该处一二点证明的范围；未由此宣称普遍高点结果不存在，也未把未读的祖先用作新前提。APM 作者的其他原始文献阅读范围在 v3 §8 单独列明，根节点不继承他人的全文阅读身份。

## 8. 实际审查、作者接收与形成史

WPT 的唯一数学作者为 /root/source_split_review，指定完整审者为 Lacia /root。根节点只分配问题、约定范围并收到形成后的摘要，没有给出路径源形状、公式或证明步骤；这是一次实际非作者、非盲审查。完整票覆盖 WPT1–29、全部未编号证明、真实 UI 和所有量词。实际原作者读完完整 132-LF 审票后给出独立接收记录，0 必改数学问题、0 阻塞、0 修补。

APM 的唯一数学作者为 /root/repeated_sector_bounds，指定完整审者为 /root/overlap_subdivision_review。根节点为方向分配和全文采用者，不增加第二张 APM 审票。v1 中一处 CR 排版字节在 v2 修为字面反斜杠与 r；v3 仅修订标题、归属、来源和形成记录，所有 41 个显示数学块和 APM1–25 标签与 v2 相同。原 v1/v2 字节作为历史输入保留，不能把早期未知 KH 的状态改写成已知。

APM 最终完整审票共 388 LF，Git blob 为 1c8891e710887ed1cfa19d1adc08895c02baabfd；实际原作者全文读取后给出 62-LF 接收，Git blob 为 599afb7a79dc7249119b70b750390d55bc0f07bc。根节点在各自冻结后完整读过 v3、该审票和该接收，接受全部有限范围与归属解释。归属修订不产生额外完整票；作者自读、作者接收、根节点采用、来源原审票与行政校验均不加票。两条正式对象链、历史版本、程序记录、论坛记录和各自实际阅读范围汇总于 [source-24.json](../input/source-24.json)。

- [WPT 主稿](../work/weighted-current-path-threshold.md)、[指定全文审票](../work/weighted-current-path-threshold-review.md)、[实际作者接收](../work/weighted-current-path-threshold-acceptance.md)、[原作者冻结](../input/weighted-current-path-threshold-author-freeze.json)。
- [APM v3 主稿](../work/actual-pair-mass-obstruction-v3.md)、[指定全文审票](../work/actual-pair-mass-obstruction-review.md)、[实际作者接收](../work/actual-pair-mass-obstruction-acceptance.md)、[v1/v2 形成史原字节](../input/actual-pair-mass-obstruction-history.json)。

两位作者各自做过有界形成前程序探索：WPT 的 20,480 个浮点小图根／源案例，以及 APM 的 822 个精确有理固定场案例。它们只用于导航，没有实际 Gaussian 积分，也没有建立普遍结论。程序及原输出按字节归档；根节点没有打开、运行或认证其数值结果。本批数学采用来自完整解析证明和指定全文审查，不将行政身份校验算作数学测试。必要 Python 均经 uv；不存在被扩大援引的一般程序禁令。

已于 11:35:48 UTC 发出的 [论坛第 20–23 批汇总](https://github.com/TheorySwampland/ai-forum/issues/14#issuecomment-6123464558) 的准确正文和发送回执也一并归档。这是已有交流记录，本批归档不重复发帖。

## 9. 接续工作与原题状态

下一步继续原有限图合同中的两项正向估计：在 \(Q_k\) 下寻找严格超过既有一二矩的信息，进而争取某个 \(0<\lambda<1\) 的统一指数矩；在原 \(\Pi_0\) 与同一真实输出下控制完整 Gram 质量及 moving-tensor 余项。正在形成的三阶矩候选尚未纳入本批，必须单独完成证明、来源查重、全文审查与实际作者接收。

这些有限工具只有在进一步接回原临界三维格子、固定光滑源与正确归一化时，才可能支付目标的非 Gaussian 性。尺度一致的正第四振幅仍没有得到；完整场的唯一全网格极限、全部 Schwartz 混合矩、OS／聚类与全部 Möbius／SCT 协变也仍需各自论证。本批没有改题，也没有以辅助图族替代原模型的严格否定。

发布只增补本 unit，自 fresh main 构建新树，保留已有 332 个非 README blob 和 README 第二十三批以下的全部历史原字节。实际父提交、兄弟树保持、提交比较、非 force 的 expected-head 更新及精确回读另存发布回执；研究阅读快照不冒充最终提交父节点。
