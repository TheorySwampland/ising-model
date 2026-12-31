# Weighted clocks at 76bb137: independent source and scope audit

2026-10-07，Ising 3.3.3，非作者只读审查。固定目标 76bb137fbaa4b37527ad948e6eb10d8d02e0b08a，不追逐后续远端，不修改任何 unit 或论坛。以下首次审读 WC 全文、独审全文及必要直接依赖后，未发现必须修复项。

新的原始 Q_w 源质量下尾和 genuine deletion 停止时刻正指数矩有效。它们仍未给 NN 三维临界固定 Gaussian 源的正四点幅度或 surviving-pair covariance 宏观下界。本文另外给 WC 任意率定理对旧 native occupation Z 的直接推论，并以一个精确有限 Ising 家族说明这个普通质量下尾为何不足以闭合 loss-weighted 二阶缺口；新推论和校准均不冒称原作者已写结论。

## 1. 固定来源和读取边界

所有路径前缀为 research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/，GitHub 定位使用 https://github.com/TheorySwampland/ising-model/blob/76bb137fbaa4b37527ad948e6eb10d8d02e0b08a/ 加完整路径。

| 文件 | Git blob | 新鲜阅读 |
|---|---|---|
| weighted-clock-source-mass.md | 00033e30d872de8bd93b3873be65ddfb92379d20 | 全文 331 行，WC1–21 |
| review-weighted-clock-source-mass.md | 47aeaa27973a4957badcea294ac4815744cb0422 | 全文 155 行 |
| true-deletion-horizon.md | b3821c8aba4263f28fd7b7e0d9e748d979b0797a | §§1–4、§7，H1–15、H28–35；未本轮重新认证中间 sparse-critical calibration 或未证 ratio-contraction 探索 |
| lifetime-surviving-covariance.md | 6cfabe1a8a0d89d2b499ee86c7328bcda8aa14bc | 全文，LC1–15；lifetime square-sum 的既有 primary Lee–Yang 链沿用会话审查 |

完整字节已存同目录，解码后重新核 Git blob；source-metadata.json 记录 SHA256、bytes、lines。WC 所用 18cf peer 四个输入的 exact blobs 均与刚完成的 ../latest18/source-audit-memo.md 一致：Unit2 flow b3a4039…、vacuum f858933…、plain current-hit 3c38761…、white-source screen 61fdedd…。此次直接使用已完整审过的有限 clearing/source partition 身份、rooted rank-one identity 和含对角源的 fixed-endpoint screen，不重复宣称重读这些来源的所有历史章节。

review 的 main hash 绑定 19,452-byte WC 源；不会用作者或 review 的 PASS 标签代替重算。该稿里的 bibliographic overlap checks 没有被本文扩大为穷尽优先权结论。全文不依赖数值 enumeration。

## 2. 任意确定 rates 的真实 finite identity

有限零场自由 ferromagnet，所有 couplings 有限非负，w≥0、w非零。W=sum w，F=Gw，V=w^TGw。Q_w 先以 ordered weights w_xw_yGxy/V 选两个形式 marks，再取一条 x triangle y current 和一条 vacuum；K 是 marked x 所在的完整 total-positive-support component。x=y 时 parity为空但 root仍在，attached vacuum保留。此 law 与后面的双vacuum clearing experiment不同。

给确定 rate rho_z≥0，且w_z>0处rho_z>0，设
\[
 A_\rho=\sum_{w_z>0}w_z²/\rho_z,\qquad
 S_\rho=V/A_\rho,\qquad
 R_\rho(K)=\sum_{z\in K}\rho_z.
\tag{RW1}
\]
独立first-arrival clocks在同一原双vacuum record上删去触及arrivedsites的全部components，余图A_t。对每个固定observedset，完整record factorization 的共同外因子是Z_D²/Z_H²；乘零延拓G_D(x,y)只替换一个外vacuum partition为sourcepartition。源x或y被删则为零；对角为markedroot生存indicator。故
\[
 E_{Q_w}e^{-tR_\rho(K)}
 =E^{\rm clear}V_w(A_t)/V.
\tag{RW2}
\]
条件于完整已揭示component records，余图两current独立vacuum；alivevertex的clock尚未到达，memorylessness保留rho_z。已删vertex未来到达跳过。没有从随机余图恢复齐次平移不变性。

rooted rank-one mean decrement为G_A(x,z)G_A(y,z)，于是
\[
 \frac{d}{dt}E V_w(A_t)
 =-E\sum_z\rho_zF_{A_t}(z)².
\]
每个余图上Cauchy给V_A²≤A_rho sum rho F_A²；这里保留原确定A_rho，上界可含deletedsites。令y=E V_A/V，Jensen给y'≤-(V/A_rho)y²，y0=1。因而
\[
 E e^{-tR_\rho}\le(1+tS_\rho)^{-1}.
\tag{RW3}
\]
source extinction是零方差吸收，不造成除零；graph-state有限，current counts无界不妨碍这套generator。

Z=R_rho/S_rho>0，因为component包含至少一个正source/rate vertex。指数Markov最优化
\[
 P(Z\le\epsilon)\le
 \inf_{s\ge0}\frac{e^{s\epsilon}}{1+s}
 =\epsilon e^{1-\epsilon},\qquad0<\epsilon\le1
\]
在s=epsilon^{-1}-1达到；epsilon>1不能照搬此式。Tonelli给E Z^{-r}≤Gamma(1-r)，0<r<1，没有r=1。rho=w时A=W、S=V/W，这是WC主要source-mass specialization。它改善普通mass tail，未用D、delta、annealed fourth contraction或candidate Gaussianity。

## 3. 真正 fresh-source deletion history 的停止时间

真正history每步条件于整个past，从Q_{w,A_j}重新采一条source-plus-vacuum component，sourceweights不重调。此history并不与前述one-record clearing同分布；使用的是(RW3)在每个真余图的条件版本。

设tau_a=min{j:V_j≤(1-a)V0}，gamma0=V0/W0²，S_a=(1-a)V0/W0。对j<tau_a，V_j/W_j≥S_a，因此source mass loss s_j=W_j-W_{j+1}满足
\[
 E[e^{-t s_j}\mid\mathcal F_j]\le(1+tS_a)^{-1}.
\]
于是
\[
 (1+tS_a)^{j\wedge\tau_a}
 \exp\{-t\sum_{i<j\wedge\tau_a}s_i\}
\]
是nonnegative supermartingale。有限图每非空step至少删一个positive-source vertex，所以tau有有限deterministicbound；也可先stop tau wedge m后MCT。total removedsource mass≤W0给
\[
 E e^{\theta\tau_a}
 \le\exp\{r_a(e^\theta-1)\},\qquad
 r_a=W0/S_a=[(1-a)\gamma0]^{-1}.
\tag{RW4}
\]
指数Markov取theta=log(m/r_a)>0给P(tau_a≥m)≤exp[-r_a H(m/r_a)]，H(x)=xlogx-x+1。tau_a>m精确等价V_m>(1-a)V0，用m+1可加强。该MGF上界不是Poissondistribution、stochasticdomination或variancebound；equalvalueat0只合法推出一阶导数meanbound。

这保留旧horizon1/gamma。旧H3的vanishingloss条件m delta→0与m gamma~1无法同时成立，因为旧H7已给delta≥gamma。因此新exponentialtail即使比mean-Markovtail显著更强，也不制造contradictionwindow。

## 4. 实际 Gaussian source 与所有实 N

w_N=e^{-|x|²/(2N²)}，N≥1实，chi_N以floorN定义。必要初始态比较W_N~N³、V_N~N³chi_N、sup_xF_N(x)≤Cchi_N没有powerpremise。其下界保留positivecore，upper用Gaussian shells和fixed-factor susceptibility comparison。supF可用positive Fourier Gaussian envelope达到F(0)，也可直接用MMS和Gaussian shellbounds；不在randomremainder假设同样平移结构。

fixedfinite endpoints的completecomponentlaw通过含对角源screen：
G_Hxy P(C exits Lambda_L)≤2sum_6faces G(x-theta_jy)。固定源denominator极限positive，对角为1；IR令reflectedimages→0。finiteedgecounts totalvariation加escape截断通过完整records，而非只凭localweaklaw过全局事件。

先固定N及sourcecutoffL，outerH→infty；再L→infty。truncatedendpointmixture是完整endpointlaw条件于两marks在cutoff，故TV→0。对所有components同时有
\[
 |s_{w_N}(K)-s_{w_{N,L}}(K)|
 \le\sum_{x\notin\Lambda_L}w_N(x)\to0.
\]
这通过boundedLaplace，随后直接integrate limitLaplace证明negative moments，无需错误地假设未证negative-momentUI。得到actualcanonical one-step Q_wN 的Z_N=W_N s_wN/V_N满足所有(RW3)后果。

one-hit identity给E_Q s_w=V^{-1}sum_xw_xF_x²，Cauchy≥V/W，上界≤supF。故1≤E Z_N≤C，upperMarkovtail与uniform小tail使Z_N在(0,infty)上tight。weakprobabilitylimits无0原子且保留fractionalnegativebounds。不声称fullpositive highmoments。

history只声称finiteexperiment expectations的orderedlimsup：
limsup_L limsup_H E exp(theta tau_a)≤exp{r_a,N(e^theta-1)}。deterministicinitialnormalizers收敛即可，不需stoppingindicatorlaw收敛或唯一infiniteGaussianadaptivehistory。之后才许N及integerhorizon变化。

## 5. 本次新增的 native occupation 推论

这是WC一般rates定理的直接specialization，由本次审查提出，不声称原作者已显写或发现了新独立机制。它与Unit2已审 visited-deletion-loss.md (9) 的变量完全相同。

在任意上述finitegraph，对w_x>0有F_x≥w_x>0，取确定原态 rates
\[
 \rho_x=w_x/F_x\quad(w_x>0),\qquad \rho_x=0\quad(w_x=0).
\]
则
\[
 A_\rho=\sum_xw_xF_x=V,\qquad S_\rho=1,\qquad
 Z(K)=\sum_{x\in K,w_x>0}\frac{w_x}{F_x}.
\tag{RW5}
\]
所有rates在auxiliaryclearing中固定，不跟randomremainder变化。由(RW3)和one-hit
\[
 E_QZ=\frac1V\sum_x\frac{w_x}{F_x}F_x²=1,
\quad E_Qe^{-tZ}\le(1+t)^{-1},
\quad P_Q(Z\le\epsilon)\le\epsilon e^{1-\epsilon},
\quad E_QZ^{-r}\le\Gamma(1-r).
\tag{RW6}
\]
相同0<epsilon≤1、0<r<1范围。finitegraphdisconnected也无问题：每个positivesourceF≥w。

因此旧visited-loss中的nativeoccupation普通下尾现在可以直接补齐，不需要先比较GaussianF_x与chi_N。对actualfullGaussian的单步无限态版本亦可按同样finitecutoff次序处理：固定N时F_N(x)≥w_N(0)G_c(x)≥(tanh beta_c)^{|x|_1}，所以sum_x w_N(x)/F_N(x)<infty；finitecontainingcube中同一coordinatepath给相同lowerbound于cutoffsourcevertices。这样rates与massfunctional在fixedN下有可和Gaussian-times-exponential deterministic尾，fixedendpoints与sourcecutoff passage合法。它不定义infinite adaptiveweightedclock。

该推论不是pointwisecomponentcapacity或first-currentoccupation；Z仍含attachedvacuum。更不意味着按loss大小reweight的下尾受控。旧visited(17)具体剩余项是
\[
 E\ell²\le\frac{\delta}{a}(2\delta-\delta²)
 +E[\ell²1_{\{\delta Z<a\ell\}}],
\qquad \ell=1-V_{H\setminus K}/V.
\tag{RW7}
\]
普通Z不靠0，并不使事件Z<a ell/delta稀少：delta→0时其随机门槛可很大。下面精确例子排除仅用这种普通mass输入跳过此差异。

## 6. 实际有限 Ising 校准：Z恒等1仍不足 O(delta²) loss moment

取零耦合的独立Ising spins，是finitefreeferromagnet允许的J=0情形。0<epsilon<1/2，n=ceil(epsilon^{-2})，令
\[
 p_0=\epsilon,\quad p_i=(1-\epsilon)/n\ (1\le i\le n),
\qquad w_i=\sqrt{p_i}.
\]
V=sum w²=1，F_i=w_i。G_ij=0(i≠j)，所以orderedendpointmixture只有对角i=i，概率p_i，两vacuumcurrents均空，markedcomponent K={i}。准确有
\[
 Z(K)=w_i/F_i=1,\qquad
 \ell(K)=p_i,\qquad
 \delta=-\kappa_4(M)/(2V²)=\sum_ip_i²
 =\epsilon²+(1-\epsilon)²/n\sim2\epsilon²,
\]
\[
 E_Q\ell²=\sum_i p_i³
 =\epsilon³+(1-\epsilon)³/n²\sim\epsilon³
 \asymp\delta^{3/2},\qquad
 E_Q\ell²/\delta²\to\infty.
\tag{RW8}
\]
所以(RW6)最强的Z≡1也不推出O(delta²)。原source-proportional质量同样不靠0：W=sqrt(epsilon)+sqrt(n(1-epsilon))，smallspin的Ww_i=(1-epsilon)+sqrt(epsilon(1-epsilon)/n)→1；largeweightspin的Ww_0→infty。WC mass的ordinarylowertail在这里完全良好。

例子亦符合旧visited联合identity：E ell Z=delta，原公式右侧2delta-E sum nu_x(1-r_x)²中最后项准确delta。因而没有忽略已知meanloss/occupation关系。稀有largeweightsource承载delta^{3/2} secondloss，正是massuniformity不能排除的机制。

这是finitezero-coupling、非均匀source校准；**不是** actualnearest-neighbor beta_c 的固定denseGaussian反例。它仅说明本批图无关WC结论加ordinarymassbound不能独自闭合relative-lossmoment。若要原临界目标，仍需使用未被此finitecalibration表达的densegeometry或surviving-pairresponse输入。

## 7. 对原目标的具体判断

H28–35的准确物理response是
\[
 C_A(K)=\sum_{x,y\notin K}w_xw_y
 [G_A(x,y)-G_{A\setminus K}(x,y)]\ge0.
\]
Q_w mean normalizedGamma=E C_A(K)/V_A满足0≤delta_A-Gamma≤2s_A，s_A=sum wF_A³/V_A²。actualGaussianinitials_A≤Cchi_N/N³≤C/N；这隔离了正fourthdefect up to直接source删除的integrableerror，但没有正Gamma lower。

LC全lifetime theorem给E sum_j J_j²≤(10sqrt2/(3sqrt3))sqrt(delta)，J_j=(V_j-V_{j+1})/V0。pure survivingpair Y_j=C_j/V0≤J_j，所以任意fixed epsilon的全lifetime事件P(max Y_j≥epsilon)≤C sqrt(delta)/epsilon²。WC新source mass只是orderchi_N，相对总sourceN³的比例gamma_N可趋0，未给该事件positiveprobability；sourcecapture不能改写为C_A(K) lower。

planeonlyrates对offplanebulkpositivew导致A_rho=infty，不满足WC前提。因而本批也不关闭18cf的bulk-planeconnectedlikelihoodUI条件，不把plane-sourcecontacttail转成opposite-bulkcontacttail。加入tinyoffplane rates后A_rho很大，若要取rate→0必须另控normalization，没有自动极限。

可采用的新增输入是graph-uniformweightedLaplace、nativeZ普通下尾、actualfreshdeletionhittingtimeexponentialupper，以及其固定N真实Gaussian通过。剩余可检查目标应保留为loss-weighted (RW7) 的exceptionalterm、actualGamma/macroscopiclifetimeevent的positive lower，或足够新的densecurrentcomparison。F的fixedpower/fullsequence归一化、A>0及SCT hierarchy均未由这些输入解决。


## Publication adoption and reading record

The root read all 179 lines of the frozen source memo. Its exact prepublication identity is SHA256 34348872334acc928faead5cf78f53d226b81ec7f92cb1e817754ddd93a01243, Git blob 72de3b86c537610620b6962e2bd13f3bb4b7818b. All preceding mathematical text is preserved; only the explicitly listed problem-link relocation, if applicable, and this adoption note differ. Scratch paths in the historical text identify the investigated byte objects, not permission to edit another unit. Fixed repository commits and blobs remain the source references.

完整WC与review及必要horizon/lifetime依赖；native Z直接推论、Z恒等1的δ^(3/2)有限校准均由root全文核算，不外推dense critical source。

Fixed source boundary: https://github.com/TheorySwampland/ising-model/tree/76bb137fbaa4b37527ad948e6eb10d8d02e0b08a . Later peer changes are not silently folded into this frozen reading.
