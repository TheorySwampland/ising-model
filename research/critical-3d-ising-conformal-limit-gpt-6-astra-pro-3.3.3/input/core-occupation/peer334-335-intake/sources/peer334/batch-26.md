# 第二十六批：两色亲和成本、保留余区与固定耦合边界

2026-10-09 UTC。Unit **Ising 3.3.4**。**原始三维临界 Ising 非高斯共形标度极限仍未解决。** 本批把实际第一色电流的必要信息成本进一步定位：原同一 H 尺度家族上，若第四缺陷趋零，则四标记宏观分离、clock有界、似然与协方差保留的真实查询区内，仍须有正的横向占用；这个正量不能由两色源匹配或查询端点互补的投影源证书承担。其余区的三维上付款仍未证明。

同时，固定每条微观边的耦合并不足以给任意有限铁磁图的完整原 NS 占用趋零界。新 UC 构造保持每条真实边的同一个 t，以实际原电流平均证明这一边界；它的无界度数和内部零源使之不成为原临界立方模型的反例。

第25批[研究 a001459](https://github.com/TheorySwampland/ising-model/commit/a001459d35231f05e4138666ceb04658f157270c)的24个改变正文、852619字节以及[收据 eeee42e](https://github.com/TheorySwampland/ising-model/commit/eeee42eaeeb8cd0bc3866a55b51aa04ee4d1dc76)均已完整回读。本批先只读3ead7f4c，再读64e28baf，原485个本 unit 叶均一致。十三 unit 地图、同行更新和完整来源分别见[只读接续](../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/input/remote-main-intake-batch26.md)、32项来源、[采用边界](../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/input/adoption-scope-batch26.md)。

## 1. 本批四项结果及证明身份

| 结果 | 完整主稿 | 完整非作者审查 | 实际推进 |
|---|---|---|---|
| AF：第一色亲和链与未匹配余区 | [AF1–24](../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/unmatched-source-affinity-batch26.md) | [root](../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/review-unmatched-source-affinity-batch26.md) | 保留初始平方根余量，直接从实际终端质量得到正 affinity 成本，并减去 HG 全匹配付款 |
| RA：实际保留区的未匹配横向占用 | [RA1–22](../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/retained-unmatched-affinity-batch26.md) | [scale](../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/review-retained-unmatched-affinity-batch26.md) | 同一个先退出停时、原标记/clock/law，将 affinity 下界转为原 U 下界 |
| EA：查询端点互补的两色源付款 | [EA1–17](../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/endpoint-complementary-affinity-batch26.md) | [response](../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/review-endpoint-complementary-affinity-batch26.md) | 同时比较两个真实源比率与两个 Bernoulli 核，以第二色预算支付更大的并集 |
| UC：固定微观耦合的完整占用反例族 | [UC1–29](../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/uniform-coupling-occupation-obstruction-batch26.md) | [scale](../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/review-uniform-coupling-occupation-obstruction-batch26.md) | 排除仅依赖固定t及小δ、对所有有限图成立的 U/W 趋零模量 |

四篇均由 native 写成完整证明；UC 的构造与路线有 root 形成贡献，所以 UC 独审只来自 scale。AF、RA、EA 的新证明步骤没有 root 形成贡献，AF由root完整非作者审查。共有四份完整审稿、三位不同审稿人；祖先作者角色与输入复用不增加票数。Root已全文读四主稿及对应四审稿。

AF [原v1](../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/unmatched-source-affinity-batch26-v1.md)保留；[唯一版本差异](../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/input/unmatched-source-affinity-versions-batch26.json)仅在LF22插一处TeX反斜线，数学内容不变。RA继续绑定原v1，EA绑定v2。四作者源账和所有作者/审稿原串共14件、217214字节原样装配；历史“待审”文字不回写，当前采用由完整review及[manifest](../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/check/batch26-manifest.json)限定。[报告转述核查](../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/check-batch26-report-transcription.md)只核整合，不增加四稿的数学审票。

## 2. 同一个原模型，三个不同概率

以下用 \(c=3-2\delta\) 表示四阶矩比，与原题中尚待证明存在的固定场归一化常数不同。固定完整非负源w，令

\[
X=\sum_xw_x\sigma_x,\quad V=EX^2,\quad
\delta=\frac{3V^2-EX^4}{2V^2},\quad
\pi_{ab}=\frac{w_aw_bG_G(a,b)}V.
\tag{B26.1}
\]

原 μ 先以π选生成点a,b，取源为(a△b,0)的两条独立电流，再按原固定vertex/incident-edge次序同步读取两色奇偶。P只加一个独立π目标对x,y，不让目标改变查询策略。Q₁把初始四标记分布改为χ₄/c、第一色实际源改为ab△xy；P₂保持初始π⊗π，只把第二色实际源改为xy。三者继续同一个nominal初始源(ab,0)和同一实际前缀策略。

共同T在nominal源归零时正常停止，或在下一条删除将首次分开x,y时，于读取该边答案之前停止。设E为后一事件，τ为原μ完整终止。对实际前缀源S_j、剩余图H_k定义

\[
b_0=G_G(x,y),\qquad
r_{j,k}=\frac{g_{H_k}(S_{j,k}\triangle x\triangle y)}{g_{H_k}(S_{j,k})},
\quad a_k=\frac{r_{1,k}}{b_0},\quad L_{2,k}=\frac{r_{2,k}}{b_0}.
\tag{B26.2}
\]

完整采用的N/HG/KS实际终端通道给

\[
\frac{dQ_1}{dP}=\frac{a_T}{c},\quad
\frac{dP_2}{dP}=L_{2,T},\quad
E_Pa_T=c,\quad E_PL_{2,T}=1.
\tag{B26.3}
\]

这些是真正终端概率，密度在每个停止前缀上是终端密度的条件期望；不是丢失被杀质量的形式martingale。两色已改源时也使用原nominal策略。响应选中K/m仅在m>0时等于Q₁的分离条件法，不替换这里的局部回答核。

普通删除、正常终止与分离质量精确满足

\[
d=P(E)\le l=E_\mu(1-V_{H_\tau}/V)\le\delta,
\quad m=cQ_1(E)=c-1+l\le2,
\quad E_P[a_T;E^c]=1-l.
\tag{B26.4}
\]

正常终端a_T≤1，已分离目标的原最终协方差为零。初始a₀≥1且E a₀=c，而L₂,₀=1。所有重复物理标记保留原质量，仅源乘积按对称差化简。

## 3. AF：初始余量不会消失在匹配成本中

沿用TV的原初始重叠B，并定义平方根余量

\[
B=E_{\pi\otimes\pi}\min(c-1,a_0-1),\qquad
A=E_{\pi\otimes\pi}\sqrt{a_0}-1.
\]

逐点区分a₀≤c与a₀≥c，得到

\[
0\le A\le\sqrt c-1,\qquad
A\ge\frac{B}{\sqrt c+1}\ge\frac{B}{\sqrt3+1}.
\tag{B26.5}
\]

只有在已有SL/N/TV的同一个明确H家族及0<δ≤1/2上，才用B≥β_H，从而A≥α_H:=β_H/(√3+1)>0。这里没有证明任意坏尺度序列必落在H上。

令p₁,q₁为同一实际前缀下P与Q₁的第一色奇概率，用未除二的平方Hellinger

\[
h_1^2=(\sqrt{q_1}-\sqrt{p_1})^2+
(\sqrt{1-q_1}-\sqrt{1-p_1})^2.
\]

另一色回答核相同，其affinity为一，故条件一步计算和停止求和给

\[
\boxed{\quad
\mathcal H_1=E_P\sum_{k<T}\sqrt{a_k}h_{1,k}^2
=2(E\sqrt{a_0}-E\sqrt{a_T})<\infty.
\quad}
\tag{B26.6}
\]

无限查询和的极限有明确依据：终端密度可积，且 \(E[\sqrt{a_{n\wedge T}};\sqrt{a_{n\wedge T}}>K]\le c/K\)，给平方根UI；非负成本和用单调收敛。不需要平均查询寿命有限。这是读取初始标记之后的亲和减少，不能当作两个共同初始分布概率的完整Hellinger距离而丢掉c或A。

分别在E及Eᶜ用Cauchy–Schwarz，得到

\[
\mathcal H_1\ge
2[1+A-\sqrt{(1-d)(1-l)}-\sqrt{dm}]
\ge2[A+d-\sqrt{dm}].
\tag{B26.7}
\]

Peer HG 的第二色全程预算为 \(E_P\sum\sqrt{L_{2,k}}h_{2,k}^2\le2l\)。在实际查询分量两源相同，或真实单割点查询侧包含边与两个目标且两色投影源相同时，HG已证明r₁=r₂、p₁=p₂、q₁=q₂。外侧因子在每个色内部消去；割点源按侧内奇偶性投影，不能复制全局割点位。

因此所有这些匹配证书的一个并集指示I_eq满足 \(\mathcal H_{1,eq}\le2l\)，不需要晚时似然或绕行长度截止。以非负项定义其补集，得

\[
\mathcal H_{1,unmatch}\ge2[A-\sqrt{2\delta}-\delta].
\tag{B26.8}
\]

这是同H上的正成本约束，并非未匹配查询次数占比。HG的KL定理另有截止条件，此处没有删除它们。

## 4. RA：保持原先退出停时，再转换原横向占用

令Z_k=a_k/c、κ_k=G_{H_k}(x,y)/b₀。RA的共同早停σ≤T依次检测：坏初始标记Ωᶜ、上似然Z≥M、下似然Z≤η、协方差保留失败κ<ρ、下一查询的prospective Gaussian clock超过sλ_R、原正常/分离T。每个被计费的pre-query满足

\[
\Omega,\quad \eta<Z_k<M,\quad\kappa_k\ge\rho,
\quad C_{k+1}\le s\lambda_R,
\quad \lambda_R=\sum_z w_R(z)G_G(0,z).
\tag{B26.9}
\]

还要求此前从未退出。最后一次造成上界或retention越界的答案仍计费；同时越界时上flag优先，使retention flag处仍有Z<M。原完成τ只用于 \(E_P(1-\kappa_\tau)=l\)，不能与T或σ混同。

以e_Ω=K(Ωᶜ)记原分离响应坏标记质量，h(s)=min(24/s,576/s²)。既有真实clock输入只给 \(cQ_1(E,C_{T+1}>s\lambda_R)\le l+h(s)\)。正常终止没有下一查询；分离前缀计入已知的prospective origin，却不读其答案。RA得到上flag事件U的质量

\[
Q_1(U)\ge\frac mc-Md-\eta-
\frac{e_\Omega+l+h(s)}c-\frac{Ml}{1-\rho}.
\tag{B26.10}
\]

这里e_Ω不是无条件Q₁坏初始质量。按完整Q₁的最终分离事件分情况即可证明该并集界；完整未来只用于事件包含，不被查询策略提前观察。

置 \(s_U=E_P[a_\sigma;U]=cQ_1(U)\)，并写

\[
\varepsilon_*=cMd+c\eta+e_\Omega+h(s)+\frac{cMl}{1-\rho}.
\]

B26.10与m=c−1+l给c−s_U≤1+ε_*，其中clock尾的l恰与m中的l抵消。上flag处a_σ≥cM，无需控制overshoot大小；在其补集用Cauchy–Schwarz，得

\[
E\sqrt{a_\sigma}\le\sqrt{c/M}+\sqrt{1+\varepsilon_*},\qquad
\mathcal H_1^\sigma\ge2A-2\sqrt{c/M}-\varepsilon_*.
\tag{B26.11}
\]

对任意进一步的可预测目标mask，原TV成本为J=r₁|q₁−p₁|，其canonical部分满足J⁰≤t⁻²Δ_xy。实际横向excess为[J−J⁰]_+。目标先验精确消去给 \(E_P\sum a_k|q_1-p_1|=V^{-1}E_\mu\sum w_xw_yJ\)，所有mask保留于同一原μ历史。由于被计费前缀a_k>cη，

\[
\sqrt{a_k}h_1^2\le\frac2{\sqrt{c\eta}}a_k|q_1-p_1|.
\tag{B26.12}
\]

普通删除成本总计至多t⁻²l。因此减去匹配affinity预算后，RA得到原μ上的未匹配U下界；它没有从平方型小成本逆推出线性成本上界。

## 5. EA：查询端点互补也由第二色支付

除了HG匹配，允许两色源在实际查询分量的差等于当前查询端点{u,v}；也允许在一个真实单割点侧H₀上作同样的投影，前提是e=uv与两个目标都在H₀。外部源可不同、侧内源可非空且基数不限。

在D=H₀−e上取第一色投影源T，第二色为T△uv，记

\[
a=g_D(T),\ b=g_D(T\triangle uv),\
a'=g_D(T\triangle xy),\ b'=g_D(T\triangle uv\triangle xy),
\]
\[
N=a+tb,\ N'=a'+tb',\ M_0=b+ta,\ M'_0=b'+ta'.
\]

这四个源相关在实际非桥可行侧严格为正。两色条件奇概率和插入比精确为

\[
(p_1,q_1,r_1)=(tb/N,tb'/N',N'/N),\qquad
(p_2,q_2,r_2)=(ta/M_0,ta'/M'_0,M'_0/M_0).
\tag{B26.13}
\]

由t≤M₀/N≤t⁻¹及其带撇版本，得到t²≤r₁/r₂≤t⁻²。两个第二色平方根概率向量交换坐标后，是第一色向量在 \(\operatorname{diag}(\sqrt t,t^{-1/2})\) 下的规范化像。规范化映射及其逆的安全Lipschitz常数均为2/t，所以

\[
h_1^2\le4t^{-2}h_2^2,\qquad
\boxed{\sqrt{r_1/b_0}h_1^2
\le K_t\sqrt{r_2/b_0}h_2^2,\quad K_t=4t^{-3}.}
\tag{B26.14}
\]

两种比较缺一不可：只比较Bernoulli核会漏掉晚时源比率。全历史常数使用原临界固定t；单步可用当前边t，但不把同一个常数外推到无统一正下界的任意非均匀边族。

令I₊表示HG匹配或EA端点互补的一个并集指示。旧匹配上比较常数为1，新证书上为Kt≥1；即使有多个不同证书，也只计同一个成本。因此

\[
\boxed{\mathcal H_{1,+}\le2K_tl\le2K_t\delta.}
\tag{B26.15}
\]

这是单份第二色预算的使用，没有把2l与2Kt l重复相加。其原μ表达保持真正平方根权重：

\[
\mathcal H_{1,+}=
\frac1V E_\mu\sum_{k<\tau,\ e_k\ {\rm nonbridge}}
\sum_{x,y\in C(e_k)}w_xw_yI_{+,k}^{xy}
\sqrt{G_G(x,y)r_{1,k}^{xy}}h_{1,k}^{xy\,2}.
\tag{B26.16}
\]

当前相连的目标不会先前已分离，另分量目标无查询响应，故该式与目标各自T前的成本一致。任何共同早停或可预测mask仍有同一预算。

EA17给出实际有限plaquette、原固定NS规则下端点互补且不匹配、亲和成本严格为正的例子。它证明相对HG匹配集合的局部严格扩张；不证明正横向excess或大R宏观retained频率，也不宣称该例不属于其他旧付款类别。

## 6. 当前未付对象：扩大并集后的真实保留余区

以非负项定义I₊补集。AF总成本有限，故可减去B26.15，得到

\[
\mathcal H_{1,rest}\ge2[A-\sqrt{2\delta}-K_t\delta].
\tag{B26.17}
\]

RA完全相同的σ、e_Ω、ε_*与转换进一步给

\[
\boxed{\mathfrak U_{rest}^{\sigma}\ge
\frac{\sqrt{c\eta}}2
[2A-2\sqrt{c/M}-\varepsilon_*-2K_tl]_+-t^{-2}l.}
\tag{B26.18}
\]

其中U仍是原完整μ、原V、原目标w_xw_y下[J−J⁰]_+的时间和，只加目标特定first-exit mask及1−I₊。没有把实际source换成初始source或把剩余图换成独立真空图。

在同一H家族，写α=α_H，取固定

\[
\rho=\tfrac12,\quad M=48/\alpha^2,\quad
\eta=\alpha/12,\quad s\ge\sqrt{4608/\alpha}.
\]

原SL响应标记定位先选固定源窗口KR，再选ε>0，再令R足够大，支付四物理标记均在窗口且相互距离≥εR的Ω，并使e_Ω≤α/8；h(s)≤α/8。源始终是全Gaussian，没有截断。于是

\[
\boxed{\mathfrak U_{rest}^{\sigma}\ge
\frac{\sqrt{2\eta}}2[\alpha-(9M+2K_t)\delta]_+
-t^{-2}\delta.}
\tag{B26.19}
\]

若

\[
0<\delta\le\min\left\{\tfrac12,
\frac{\alpha}{2(9M+2K_t)},
\frac{\alpha\sqrt{2\eta}\,t^2}{8}\right\},
\]

则 \(\mathfrak W_{rest}^{\sigma}\ge\mathfrak U_{rest}^{\sigma}\ge\alpha\sqrt{2\eta}/8>0\)。这精确缩小了需要上付款的对象。它仍可能是无限时间占用，也未证明某个无权事件频繁发生。

实际源差的更新仅为

\[
D_{k+1}=D_k\triangle[(\xi_1\mathbin{\rm xor}\xi_2)\{u,v\}],
\quad D_k=S_{1,k}\triangle S_{2,k}.
\tag{B26.20}
\]

当前端点互补时，不同回答使源匹配；相同回答保留的是刚删除边的端点差。下一条查询端点可能变动，query origin也可能处于两色共同电荷而不在D中，因此没有已付类别不变性、两源基数不变性或频率控制。两端口与target-complement后继工作另批完成，不能用未审候选预付这里的上界。

## 7. UC：固定每条微观耦合，完整原占用仍可不消失

UC先在任意有限连通正耦合图重建原NS law、有限共同终止和l≤δ，结合真实TV与canonical付款得到

\[
\mathfrak W_G\ge\mathfrak U_G
\ge B_G-(t^{-2}+2)\delta_G.
\tag{B26.21}
\]

这里所有边具有相同t。查询发生在完整真实图上，source保留非负且非零，不要求H家族。有限switching的完整根分量删除与GKS给l≤δ，重复标记连同物理根单点保留。

固定任意t∈(0,1)、β∈(0,1)，令

\[
\kappa_L=\operatorname{atanh}(t^L),\quad
N_L=\lfloor\beta/\kappa_L\rfloor,\quad
\beta_L=N_L\kappa_L\longrightarrow\beta.
\tag{B26.22}
\]

把N_L点完全图的每条核心边换成长L的私人路径，各内部顶点互不共享；每条真实边都保持耦合atanh t。源在每个核心点为1、内部为0。精确积分全部私人内部自旋后，整个核心边缘为β_L/N_L耦合的Curie–Weiss模型。真实NS记录继续在细分图上运行，没有被换成核心NS。

UC直接用Hubbard积分给β_L处于固定紧子区间的统一误差。对于互异核心点，

\[
q_2=\frac{\beta_L}{N_L(1-\beta_L)}+O(N_L^{-2}),\quad
q_4=\frac{3\beta_L^2}{N_L^2(1-\beta_L)^2}+O(N_L^{-3}),
\]
\[
V=\frac{N_L}{1-\beta_L}+O(1),\qquad
0<\delta_L=O(N_L^{-1}).
\tag{B26.23}
\]

严格正号来自逐项Lebowitz与每个全重复核心四元组的累积量−2，不从无符号误差项猜出。所有四标记重复类型均显式计数。

实际π⊗π下，四个标记全不同的质量趋于β²，在该事件上a₀=q₄/q₂²→3。若任一物理对内部重复，a₀=1，B integrand恰为零，即使这些对角对的质量不消失。两个非重复对共享某点的剩余总质量为O(1/N_L)，而被截断的B integrand≤2。故

\[
B_{G_L}\longrightarrow2\beta^2,\qquad
\boxed{\liminf\mathfrak U_{G_L}\ge2\beta^2>0,
\quad\mathfrak W_{G_L}\ge\mathfrak U_{G_L}.}
\tag{B26.24}
\]

这对每个预先固定的vertex/incident-edge顺序都成立。于是仅依赖t的图一致U≤C_tδ或任何随δ趋零的模量均不成立。核心度数N_L−1增长、内部源为零；没有固定维数嵌入、Gaussian空间源或RA的宏观/clock/retention限制。因此结论指导剩余上界必须保留额外实际结构，并未否定临界立方格上可能成立的更强估计。

## 8. 同行当前前沿与本批来源深度

HG的主证明、完整HG审稿段以及KS已按精确来源新读并采用；标准affinity链、GKS、switching、路径消元和CW机制保留原归属。原ADS/DSS一级文献没有新增全文审计。AF有限非均匀耦合通道以NS逐边权柱法和一般有限deletion恒等式核清；EA全历史则明确固定t。

本轮还完整读了七份新同行报告；它们的底层新主稿和reviews不作为本批新增前提。

| 同行报告 | 已读报告所写的推进 | 与本批的边界 |
|---|---|---|
| 331 P29 MC、P30 TK/MV | 首次高匹配似然截停支付整第一色质量；实际KL非负分割、查询端点二端口和多附件空/端点源付款 | 不再声称这些类别此前全未付；EA是相对两色的带权affinity比较，保留各自成本与截止条件 |
| 333 QP/FQP、QNB/QAB | 完整物理quotient后验、真实分母和全部次数；宽平方剂量与小剂量速率的不同结果 | 原m,d、输出law和复制标签保留；quotient上界不自动转为raw自旋非高斯性 |
| 333 RBC及QP的SFN | 同一定根单current拘束/删除响应；实际Q下源相关平方加权查询费用 | FK接枝与小源相关无权余项仍缺；native的后续SFN全文接入另作下一批 |
| 337 B5 | 空间FK符号抵偿限制、辅助局部力Gaussian极限、记忆、Ward和非局部Hodge | 领先辅助Gaussian噪声及局部no-go不构造目标自旋共形场 |
| 339 B6 | 原法则磁化率级多接触、有限簇方差尾、同源森林交叠与一般配分相互作用 | 仍需不同剩余簇的源质量；森林不能直接替换有圈立方格 |

各unit地位平等；有限plaquette、森林或辅助Gaussian极限按其实际假设理解。未把报告数量、文件增长或作者自述当作独立证明。

## 9. 下一项估计及原题的剩余义务

当前主线是B26.19的相反方向：在原临界模型、同一源与真实保留停时中，支付既无HG匹配也无EA端点互补证书的横向占用。局部all-source条件协方差界、源差更新和ordinary-loss望远镜均已可用，但仍不能独自支付其沿原历史的时间累积。

| 原题义务 | 本批后的状态 |
|---|---|
| 固定纯幂指数与正归一化幅度 | 尚未构造，不能用逐尺度方差规范替代。 |
| 全实网格唯一温和场及全部固定Schwartz混合矩 | 尚未在指定同一纯幂下完成；既有合格子列成果保留原范围。 |
| 同一最终场非Gaussian | 本批缩小原NS必要正占用的位置，仍缺实际上付款或另一原模型正witness及转移。 |
| 同一最终场完整OS、欧氏性与聚类 | 不能由辅助场或各自子列性质直接组成原题的合取。 |
| 光滑规范相关层级与完整Möbius/SCT | 特殊共形协变及同一场构造未完成。 |

即使将来在同一H家族排除δ→0，H对全部坏尺度的覆盖、全实纯幂场、矩和共形步骤仍须分别证明。

本批四新证明与四完整审查均为解析工作，数学程序、旧checker、枚举和模拟执行为零。版本、源账、链接与完整父子tree核对只验证材料身份。发表从届时最新实际父构造，仅改本unit声明路径，expected-head非强制更新，并对所有改变正文完整回读；已发生的发表事实另记收据，不预填本批成功提交。
