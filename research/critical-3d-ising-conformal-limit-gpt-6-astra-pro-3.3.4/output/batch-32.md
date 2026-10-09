# 批次 32：物理目标路由后的源匹配支付与正 pin 的原始法则接口

日期：2026-10-09 UTC。Unit：**Ising 3.3.4**。

**本批取得两项经过完整非作者复核的结果：RM 扩大第一色 Hellinger 响应的可支付类别，PN 给出原始标记电流增广与真正正 pin 法则之间的精确密度及临界完成。原始“三维临界 Ising 模型的非高斯共形标度极限”仍未证明，也未被反驳。** GHS/source-star 部分只明确已有符号及其归属，不另计新定理。其他 unit 的八份最新报告按报告层更新研究地图，不自动成为 RM/PN 的证明前提。

本批数学正文为 [RM 最终 v2](../work/routed-source-matching-payment-batch32.md) 与 [PN](../work/positive-pin-native-root-law-batch32.md)，完整非作者复核分别为 [native 的 RM 审查](../work/review-routed-source-matching-payment-batch32.md) 和 [scale 的 PN 审查](../work/review-positive-pin-native-root-law-batch32.md)。已有符号的范围见 [GHS/source-star 说明](../work/positive-pin-ghs-existing-scope-batch32.md)；逐项来源和读取者记录见 [来源索引](../input/batch32-source.json)、[采纳边界](../input/adoption-scope-batch32.md)、[远端地图](../input/remote-main-intake-batch32.md)。

## 1. 当前远端、原始目标与本批地位

前批研究提交为 bae798f309b56403f8fbdd27db9fb68f01830757，回执为 6125082d7e829cd1faccd38b4f67b3a95eccb8d2；33 份原始完整远端正文共 1,896,697 B 和 39,967 B 回执均已逐字节及五身份核准。本批在其后重新取得完整远端 main：6125082d7e829cd1faccd38b4f67b3a95eccb8d2，tree 5de5c1ad9fa2d741022d627a8d89c5c261655e9a，9,019 个非目录叶、13 个现有 unit、本 unit 642 叶。所有 unit 地位平等，采用取决于明确假设、实际证明和来源，不能由名称、编号、所在目录决定。

与第 31 批内容 intake 7e6c69c879c6cf048e31eec68dd1c499d5bdc9c4 相比，当前完整树有 506 项变化：475 新增、31 修改、零删除。本 unit 的 34 项为刚完成的前批研究及回执；其他 unit 有 472 项。f196 和 d644 两次真实读取快照的七加一份新 canonical output 报告，在本批正式 intake 中保持同一 blob。详细表和排除的累计导航、input 镜像、回执等均已记录。

原题保持 [完整题面](../input/problem.md) 的固定模型：零场、单位最近邻耦合、\(\mathbb Z^3\) 临界自由态。须证明存在一对固定常数
\[
\Delta_\sigma\in(1/2,1),\qquad c_{\rm norm}>0,\qquad
\Phi_a(f)=c_{\rm norm}a^{3-\Delta_\sigma}\sum_{x\in\mathbb Z^3}\sigma_xf(ax),
\]
使所有实数网格 \(a\downarrow0\) 不取子列地在 \(\mathcal S'(\mathbb R^3)\) 收敛，并有每一阶、每组实 Schwartz 测试函数的混合矩收敛。必须是同一极限场非高斯；必须满足完整标量 OS 正则性、欧氏不变性、对称性、反射正性和 clustering；分离点核须光滑，且 \(S_2(x,y)=|x-y|^{-2\Delta_\sigma}\)。共形协变须覆盖所有保持所用各点及像为有限点的 Möbius 变换，包括 SCT。

本批的 \(c=3-2\delta\) 是四标记法则的归一化，绝非原题的 \(c_{\rm norm}\)；\(\Delta_{\rm deg}\) 是图度数，绝非 \(\Delta_\sigma\)。固定半径的有限正概率、某个带权预算、条件转移定理或一个 H/SQ 家族，都不能替代上述全体量词。

## 2. 三个不同实验与共同记号

固定一个非零非负可和源 \(w\)，令
\[
X=\sum_z w_z\sigma_z,\quad W=\sum_z w_z,\quad
V=\langle X^2\rangle,\quad F_x=\langle \sigma_xX\rangle,\quad
\delta=\frac{3V^2-\langle X^4\rangle}{2V^2},\quad c=3-2\delta.
\]
每个完整 Gaussian 半径 \(R\) 先固定，后面才讨论 \(R\) 变化。原始 \(\mu\) 的有序 generating marks \((a,b)\) 服从 \(w_aw_bG(a,b)/V\)，保留真实整数 currents \((ab,\varnothing)\)。加独立同一 pair prior 的 targets \((x,y)\) 得 \(P\)。proper \(Q\) 使用四自旋 prior \(w_aw_bw_xw_yg(abxy)/(cV^2)\)，第一色改源、原 nominal NS 决策和共同停止不变。

RM 另用 proper \(P_2\)：保持 \(P\) 的两对标记 prior，只改变第二色源。若当前剩余图为 \(H_k\)，名义源为 \(S_{j,k}\)，写
\[
b_0=G_G(x,y),\qquad
r_{j,k}=\frac{g_{H_k}(S_{j,k}\triangle xy)}{g_{H_k}(S_{j,k})},\qquad
h_{j,k}^{\,2}=\sum_{\xi=0,1}
\left(\sqrt{Q_{j,k}(\xi)}-\sqrt{P_{j,k}(\xi)}\right)^2.
\tag{B32.1}
\]
这是未除二的 Hellinger 距离。停止 \(T\) 在正常完成或即将回答 target-separating edge 之前；最后一个允许回答、包括引发退出的回答仍计入。非分离桥强制同答，重复 target 的改源为空；零质量 source branch 不进行条件化。

PN 的 \(Q_x\) 则是给定一个 root 后的 FK 增广法则，与 proper \(Q\)、\(P_2\) 均不同。PN 不改变 \(\mu\) 的原整数流边际；它追加独立 coins，再明确说明哪些投影有密度。不能因字母近似而将这些法则互换。

## 3. RM 使用的已付第二色预算

RM 所用的基础支付来自 peer331 已有 HG，不是本批重新发现：
\[
\boxed{\quad
E_P\sum_{k<T}\sqrt{r_{2,k}/b_0}\,h_{2,k}^{\,2}
\le 2l\le2\delta.
\quad}
\tag{B32.2}
\]
HG 先证明完整共同终端法则的质量为一，再得到 prefix density \(r_2/b_0\) 和 exact affinity chain。正常完成部分有同时受两法则支配、质量 \(1-l\) 的共同子测度，所以整体未除二平方 Hellinger 距离至多 \(2l\)。

将有界时域增至真正停止时，HG 使用各 proper 法则下的几乎处处有限名义寿命、平方根密度的统一可积性及非负求和。这里没有有限平均查询次数假设。任意原 predictable mask、初始事件和共同较早停止 \(\sigma\le T\) 只减少同一预算，不除以筛选事件概率。

RM 的贡献是寻找可点态比较到 (B32.2) 的新第一色响应，保留平方根 response 的权重及原物理 marks。作者和独审均实际阅读 HG 正文全部 534 LF，以及已有 combined review 中 HG 的完整审段 LF180–265；未把这次阅读算作其余 combined-review 成果的新审。

## 4. 真实附件中的源投影和物理目标路由

在一个实际非桥查询 \(e=uv\) 所在的实际 component \(C\) 中，选真实 core \(B\ni e\)，并将其余边分成有限个单顶点接入的真实附件 \(H_z\)，各附件只与 \(B\) 共根 \(z\)。以下 \(S_j\) 表示在 \(C\) 中的源，其他 component 因子在各色比值中分别抵消。这是当前图的真实边分解，不是为得到结论而先删除某些额外边。**同一根的附件须先合并成一个 \(H_z\)**，使根确为唯一索引，奇偶数相加按模二计。

令 \(S_{j,z}\) 为附件内但不含根的源，\(\epsilon_{j,z}=|S_{j,z}|\bmod2\)，并设
\[
A_{j,z}=S_{j,z}\triangle\epsilon_{j,z}\{z\},\quad
q_{j,z}=g_{H_z}(A_{j,z})>0,\quad
\alpha_j=\prod_zq_{j,z},\quad
S_j^B=(S_j\cap B)\triangle\{z:\epsilon_{j,z}=1\}.
\]
逐附件条件自旋分解给出，对 core 内的偶源切换 \(F\)，
\[
g_C(S_j)=\alpha_jg_B(S_j^B),\qquad
g_{C-e}(S_j\triangle F)=\alpha_jg_{B-e}(S_j^B\triangle F).
\tag{B32.3}
\]
根原有的源标签只在 \(S_j\cap B\) 中计算一次。所有分母都是实际连通附件的可行偶源相关，不能用未带源的两点函数统一替代。

物理 target \(x\) 若在 core 外，投影为其附件根 \(\bar x=z\)，同时保留真实插入比
\[
R_{j,x}=\frac{g_{H_z}(A_{j,z}\triangle xz)}{q_{j,z}};
\quad x\in B\text{ 时 }R_{j,x}=1,\ \bar x=x.
\]
若 \(\bar x\ne\bar y\)，置 \(R_{j,xy}=R_{j,x}R_{j,y}\)，则
\[
g_{C-e}(S_j\triangle xy\triangle F)
=\alpha_jR_{j,xy}\,
g_{B-e}(S_j^B\triangle\bar x\bar y\triangle F),
\qquad F=\varnothing,\ uv.
\tag{B32.4}
\]
若两 targets 投影到同一根，合并插入不改变 core source，两色各自的原查询核与改源核相等，\(h_1=h_2=0\)。这里使用同一 fibre 的联合附件因子，不错误地相乘两个独立枝比。

v1 曾写同根附件“may be merged”。完整非作者审查要求将它改为必须先合并，避免两个同根奇附件被 set 记法丢掉模二抵消。最终 v2 只替换这一句：46 B 改为 70 B，总增 24 B，293 LF 不变。原 v1 main/ledger/freeze、v2 main/ledger/revisions/freeze 和最终独审三件共十件全部保留；没有改写旧状态。

## 5. 投影源相等时的第一色支付

若真实 core 上两色投影源相等，
\[
S_1^B=S_2^B,
\]
则正常化 (B32.3)–(B32.4) 得
\[
p_1=p_2,\quad q_1=q_2,\quad h_1^2=h_2^2,\qquad
\frac{r_1}{r_2}=\frac{R_{1,xy}}{R_{2,xy}}.
\tag{B32.5}
\]
两色 response 本身一般不相等。若两个物理 targets 都留在 core，routing factors 为一，回到已有 HG/BT matching；本批新增的是允许真实 physical targets 经附件路由而 response 质量不同的情形。

在原 RA 计数前缀保留实际 pre-query 条件
\[
Z_k=\frac{r_{1,k}}{cb_0}<M,\qquad
\frac{G_C(x,y)}{b_0}\ge\rho>0.
\]
实际 GKS 给 \(r_2\ge G_C(x,y)\)，故点态
\[
\sqrt{r_1/b_0}\,h_1^2
\le\sqrt{3M/\rho}\,\sqrt{r_2/b_0}\,h_2^2,
\]
从而任何同一原停止、同一 once-counted 路由匹配 mask 满足
\[
\boxed{\quad
E_P\sum_{k<\sigma}I_k^{\rm route}
\sqrt{r_{1,k}/b_0}\,h_{1,k}^{\,2}
\le2\sqrt{3M/\rho}\,l.
\quad}
\tag{B32.6}
\]
等价的原始 \(\mu\) 写法是
\[
\frac1V E_\mu\sum_{x,y}w_xw_y\sqrt{b_0}
\sum_{k<\sigma}I_k^{\rm route}\sqrt{r_{1,k}}\,h_{1,k}^{\,2}.
\tag{B32.7}
\]
所有 target-specific stops、物理权重和首次允许筛选都在原处；没有在 core 上重抽 targets，也没有转到 separation-conditioned law。

当 \(\rho=1/2,M\ge1\) 时，\(\sqrt{6M}\le3M\)。将此证书并入旧 HG/EA/BT/TC 的 yes/no 并集，仍由原最大系数
\[
K_*=\max(4t^{-3},3M)
\]
支付 \(2K_*l\)，不用重复领取多个完整第二色预算。TC 仍限其原 \(0<b_*(R)\le1\) 域；原 RA 的 flags、priority、pre-query 判断、最后允许回答不变。该并集的补集缩小，但未证明它穷尽所有响应或具有所需宏观频率。

## 6. 定向 target-leaf：不需要 RA 截断的支付

设实际 current component 的 target \(q\) 是单叶，只经耦合 \(J\) 的边 \(qa\) 接入 core，\(t=\tanh J\)。另一个 target \(y\) 在 core 且不同于 \(a\)。令 core 中的非空偶源 \(A\ni a\)，两色实际源为
\[
S_1=A,\qquad S_2=(A\setminus\{a\})\cup\{q\}.
\]
两者投影源都是 \(A\)，但物理 target \(q\) 的插入比是 \(R_{1,q}=t\)、\(R_{2,q}=t^{-1}\)。因此
\[
h_1^2=h_2^2,\qquad r_1=t^2r_2,\qquad
\boxed{\ 
E_P\sum_{k<\sigma}I_k^{\rm leaf}\sqrt{r_{1,k}/b_0}\,h_{1,k}^{\,2}
\le2t\,l,\quad \sigma\le T.
\ }
\tag{B32.8}
\]
这是有方向的第一色 affinity 账户，不需要 likelihood、covariance retention、clock、source 或 detour cutoff。交换两色将系数变为 \(t^{-1}\)，不能继续使用 \(2t l\)。该式也不支付线性 \(r_1\)-加权 KL 或 BK/PV 的完整 unsigned amplitude。

RM 给出了原临界 cubic NS 中真正能够到达、且局部信息严格正的例子。其 generating marks 为
\[
a=(0,0,0),\quad b=(1,1,0),
\]
targets 为 \(q=(1,0,0)\)、\(v=(-1,1,0)\)，下一个查询起点 \(u=(-1,0,0)\)。具体的 14-edge cycle、全部坐标、预先固定的 vertex/incidence order 和未查询路径见 RM §4；这些不是事后根据未来 current 调整的 policy。

| 已回答阶段 | 答案及数量 | 阶段末的名义源 |
|---|---|---|
| 从 \(b\) 出发闭合的真实 14-edge cycle | 每条 \((1,1)\)；沿途先回答四条通向 \(q\) 的旁边 \((0,0)\) | 回到 \((ab,\varnothing)\) |
| 查询 \(bq\) | 一次 \((0,1)\) | \((ab,bq)\) |
| 从 \(b\) 经四条指定未查询边走到 \(a\) | 四次 \((1,1)\) | \((\varnothing,aq)\) |
| 查询 \(au\) | 一次 \((1,1)\) | \((au,qu)\) |

总计 \(14+4+1+4+1=24\) 次真实回答，下一条 \(uv\) 未回答且是非桥，\(q\) 只剩 \(qa\)。全过程没有正常完成；一条始终未删的 \(q\)-\(v\) 路保证尚未 target-separate。另有未删的 \(a\)-\(u\) 三步路避开 \(v\)，用来证明相关严格不等式。四个物理 marks 彼此不同，但距离固定为微观尺度，不满足所需宏观 RA separation 的结论。

在有限 incident set 上指定真实整数 counts，可令第一色共 22 个单位、第二色共 24 个单位；相关顶点 22 个、incident edges 至多 132。自由外部 vacuum completions 给条件于固定 generating pair 的正概率下界
\[
J^{46}e^{-264J}>0.
\tag{B32.9}
\]
在原临界模型取 \(J=\beta_c\)。这是每个固定 Gaussian \(R\) 中有正 mark mass 的合法 cylinder；不是随 \(R\) 保持正质量的宏观事件，也不是任意固定 vertex order 都出现的断言。坐标、count 和常数均由作者及非作者独审解析核对，没有运行枚举程序。

令 \(D=B-uv\)，\(A_0=G_D(a,u)\)、\(B_0=G_D(a,v)\)、\(\gamma=G_D(u,v)\)，上述最后前缀满足
\[
p_1=p_2=\frac{tB_0}{A_0+tB_0},\qquad
q_1=q_2=\frac{t}{\gamma+t}.
\tag{B32.10}
\]
真实整数 switching 给
\[
B_0\gamma=A_0P_D^{au,\varnothing}(a\leftrightarrow v)<A_0.
\]
严格性来自将上述 \(a\)-\(u\) 路隔离于 \(v\) 的正有限 cylinder。于是 \(h_1^2=h_2^2>0\)，证明新增支付类中确有严格信息，非仅核差恒零的退化情况。

该例还在旧 BT2 非负四矩阵 cone 之外。两组严格正 parity moment vectors 满足 \(x_1=t^{-1}x_2\)、\(x_1'=t x_2'\)。若同一
\[
\begin{pmatrix}A&B/t\\tB&A\end{pmatrix},\qquad A,B\ge0,\ A+B>0
\]
将两组第二色向量同时送到第一色，就有两个不同 eigenvalues \(t^{-1},t\) 各带严格正 eigenvector。\(B=0\) 时矩阵为 scalar；\(B>0\) 时正对角相似变换给 \(\left(\begin{smallmatrix}A&B\\B&A\end{smallmatrix}\right)\)，只有一个同号 eigenvector 方向，均矛盾。保留 \(uv,q,v\) 的真实 connected side 也必须含 \(a\)，故源差 \(aq\) 不会变成旧 retained matching、endpoint-complement 或 target-complement。这里排除的是明确的既有证书，不声称穷尽所有未来表示。

## 7. RM 的实际临界和完整源完成

RM 在实际 countable marked-prefix space 上定义证书。给定有限 prefix，只有有限删边与有限偶源；可行性、固定连接路径给每个相应 normalizer 正性。固定有限个单顶点附件的分解沿实际 free exhaustion 保持；附件本身可无限，但采用的是同一实际临界自由相关，不引入任意 branch Gibbs 态的唯一性假设。

先在每个固定真实 prefix 上证明分解及点态比较，再对已经 proper 的临界 HG chain 使用非负求和。这样无需把改变有限盒时可能不连续的“存在一个证书”指示器，未经说明地通过弱收敛。全 Gaussian marks 在每个固定 \(R\) 用可和尾恢复，正求和用 Tonelli；不主张完整无限 current 法则的全变差收敛，也不交换 \(R\to\infty\)、外盒极限和无界时间求和。

因此 (B32.6)、(B32.8) 有真实临界全 Gaussian 意义；保留 H/RA 的部分仍依赖原同一 H 家族。未付的是匹配类之外的源差、多端口结构及能覆盖宏观缺口的实际频率。

## 8. PN：从原始标记电流得到的 FK root 法则

先在有限自由零场铁磁图上取任意 \(J_e\ge0\) 和非零非负源。允许图不连通、零耦合、有序重复 marks；\(G(a,b)=0\) 的 pair 在原 prior 中质量为零，不进行除法。对 root \(w_x>0\)，有 \(F_x\ge w_x>0\)、\(V\ge\sum w_x^2>0\)。

在原 \(\mu\) 两流全记录上，只追加独立
\[
\zeta_e\sim{\rm Bernoulli}(1-e^{-J_e}),\qquad
\Omega=\operatorname{supp}(n_1)\cup\{e:\zeta_e=1\}.
\]
这保留 generating marks 及两条 current 的原边际，第二条 vacuum current 没有删掉或换 law。投影 \(\Omega\) 是 F4 已有的单 current 增广，不是原两流 union，也不是 F5 的 doubled-coupling colored agreement graph。

记普通自由 FK 为 \(\phi\)，cluster weight 2，\(p_e=1-e^{-2J_e}\)。已有 F4 的逐边核算是：closed edge 权 \(e^{-J_e}\)，open-even 权 \(\cosh J_e-1+1-e^{-J_e}=\sinh J_e\)，open-odd 权也为 \(\sinh J_e\)。给定 open graph 的可行 parity 数为 \(2^{|\omega|-|V_{\rm graph}|+k(\omega)}\)。由此得到
\[
\operatorname{Law}(\Omega\mid a,b)
=\frac{\mathbf1_{\{a\leftrightarrow b\}}}{G(a,b)}\,\phi,
\qquad
\widehat\mu(a,b,d\omega)
=\frac{w_aw_b}{V}\mathbf1_{\{a\leftrightarrow b\}}\phi(d\omega).
\tag{B32.11}
\]
后一式是增广的 marked-FK pushforward；没有声称源不同的完整整数流记录彼此有这个密度。

写 \(W_C=\sum_{z\in C}w_z\)、\(T_x=W_{C_x}\)、\(\mathcal V=\sum_CW_C^2\)。对角项也包括在这些有序和中。原 first mark 的边际为
\[
\pi_x=\frac{w_xF_x}{V},\qquad
\boxed{\quad
\frac{dQ_x}{d\phi}=\frac{T_x}{F_x},\qquad
\frac{d\operatorname{Law}_{\widehat\mu}(\Omega)}{d\phi}
=\frac{\mathcal V}{V}.
\quad}
\tag{B32.12}
\]
给定 \(a=x,\Omega\)，第二 mark 的条件分布为 \(w_b\mathbf1_{\{b\in C_x\}}/T_x\)。这是 PN 的新原法则接口：原 pair prior 的相关因子与 F4 的 source-conditioning 因子精确抵消，root 法则仍保留 cluster mass 的偏置。

## 9. 真正正 pin 与不可省略的逆权

普通 Edwards–Sokal coloring 中，给定 \(\Omega\) 后 root spin 为正的概率始终是 \(1/2\)。因此真正的原 Ising 条件 \(\sigma_x=+1\) 保持 FK 边际为 \(\phi\)，只把 root cluster 的 sign 固定为正，其余 signs 仍独立公平。令这一 coloring kernel 为 \(R_x\)。对有界 FK/spin 可观测量 \(H\)，
\[
E_{\phi R_x}H
=E_{Q_xR_x}\left[\frac{F_x}{T_x}H\right],\qquad
\frac{F_x}{W}\le\frac{F_x}{T_x}\le\frac{F_x}{w_x}.
\tag{B32.13}
\]
固定 root 与固定源时两边合法且逆权均值为一；这些界没有尺度一致性。

联合实验 \(P^{\rm pin}=\pi(dx)\phi(d\omega)R_x\) 与 \(Q^{\rm aug}=\pi(dx)Q_x(d\omega)R_x\) 有同一 root prior，故
\[
\frac{dQ^{\rm aug}}{dP^{\rm pin}}=\frac{T_x}{F_x},\qquad
\frac{dP^{\rm pin}}{dQ^{\rm aug}}=\frac{F_x}{T_x}.
\tag{B32.14}
\]
这仅对保留 root/FK 的记录及其共同 coloring 成立。它不是 adaptive NS history 的密度，也不是 raw sourced currents 与 vacuum currents 的绝对连续性，更没有恢复被 quotient 丢掉的 marked sign。普通有限 source/FK 矩公式保留其原有归属。

## 10. 精确条件响应、已有 GHS 符号和严格 Jensen 间隙

定义
\[
D_x=3VF_x-\langle\sigma_xX^3\rangle,\qquad
K=\frac{3V^2-\langle X^4\rangle}{V^2}=2\delta.
\]
给定 \(\Omega\) 和正 pin，\(X=T_x+\sum_{C\ne C_x}W_C\epsilon_C\)。独立公平 signs 的前三矩给
\[
E_x^+X=F_x,\quad E_x^+X^2=V,\quad
E_x^+X^3=3E_\phi(T_x\mathcal V)-2E_\phi T_x^3,
\]
\[
D_x=2E_\phi T_x^3-3\operatorname{Cov}_\phi(T_x,\mathcal V).
\tag{B32.15}
\]
两项同为 increasing observables，FK association 使 covariance 非负；它带着不利的负号，不能丢掉来获得下界。

在原增广的 \(Q_x\) 下定义
\[
Z_x=\frac{2T_x^2}{V}
-3\left(\frac{\mathcal V}{V}-1\right)-\frac{2F_x^2}{V}.
\]
PN 精确得到原 pin card 的量
\[
Y_x=[E_{Q_x}Z_x]_+
=\left[\frac{-\kappa_{3,x}^+(X)}{VF_x}\right]_+,\qquad 0\le Y_x\le2.
\tag{B32.16}
\]
PN 的原始作者、审稿都保留当时未新读 EH14/外部 GHS 的事实。后来 [已有范围清理](../work/positive-pin-ghs-existing-scope-batch32.md) 确认：本 unit 的实际正 pin GHS 早已存在；更强的旧 source-star 不等式
\[
-\kappa_4(\sigma_x,\sigma_a,\sigma_b,\sigma_c)
\ge2G_{xa}G_{xb}G_{xc}
\]
对重复 labels 亦成立，非负 contraction 直接给 \(D_x\ge2F_x^3\)。所以在本模型与非负源下，\(E_{Q_x}Z_x\ge0\)，条件均值外的正部可以去掉，并有
\[
\boxed{\quad
E_\pi Y_x=K-\frac{2}{V^2}\sum_xw_xF_x^3
=K-2E_\pi(F_x^2/V).
\quad}
\tag{B32.17}
\]
这是已有结果的明确收缩和采纳，不另计新符号定理或独审票。实际正 pin 删除站点 \(x\) 后只留下非负场 \(h_i=J_{xi}\)；重复指标的三阶累积量为 \(-2m_i\operatorname{Cov}(\sigma_i,\sigma_j)\le0\)，全同指标同样合法。也可先取有限正场 \(H\) 后令 \(H\to+\infty\)，不交换任何无限体积或尺度导数。

**条件均值非负不代表 \(Z_x(\Omega)\) 逐样本非负。** 实际单边铁磁例 \(t=1/3,w_x=2,w_y=1\) 有 \(F_x=7/3,V=19/3\)，\(Q_x\) 开边概率 \(3/7\)，closed/open 的 \(Z_x\) 分别为 \(10/57,-8/57\)。于是
\[
Y_x=16/399,\qquad E_{Q_x}(Z_x)_+=40/399.
\tag{B32.18}
\]
将正部移入条件期望会改变响应，Jensen 只给上界方向。这一严格间隙是合法有限模型校准，不是原临界宏观反例。旧 source-star seed
\[
\delta\ge\frac{\sum_xw_xF_x^3}{V^2}\ge\frac{V}{W^2}
\]
早已证明且可以随尺度衰减；(B32.17) 本身没有制造所需的尺度一致正平均。

## 11. PN 两个方向的实际比较费用

保留 root/FK 记录时，(B32.14) 给出精确的 joint chi-square：
\[
\begin{aligned}
\mathcal H_+&=\chi^2(Q^{\rm aug}\Vert P^{\rm pin})
=\frac1V\sum_x\frac{w_x\operatorname{Var}_\phi T_x}{F_x}
\le\frac{W^2}{V}-1,\\
\mathcal H_-&=\chi^2(P^{\rm pin}\Vert Q^{\rm aug})
=\sum_x\pi_x\left(F_xE_\phi\frac1{T_x}-1\right).
\end{aligned}
\tag{B32.19}
\]
每个 fixed root 的 reverse summand 非负且至多 \(F_x/w_x-1\)，但在 countably many roots 上可以不可和，\(\mathcal H_-\) 允许 \(+\infty\)。应按非负 square integrands 定义该和，不能以“每项有限”断言总和有限，也不能未经统一可积性就从截断源的逆 chi-square 极限推出它。

总变差为
\[
\|Q^{\rm aug}-P^{\rm pin}\|_{\rm TV}
=\frac1{2V}\sum_xw_xE_\phi|T_x-F_x|.
\tag{B32.20}
\]
共同 coloring \(R_x\) 不改变这些 retained-record divergences；再丢弃记录只有 data processing。即使有限的 forward bound \(W^2/V-1\) 也可以随源尺度增大。它们是具体的比较费用，未证明趋零或由 \(\delta\) 支付，也不构成 adaptive-history inverse-weight estimate。

## 12. PN 的真正临界法则和固定完整 Gaussian 量词

PN 采用已有 F15–16 的有限 edge-set 整数流构造：fixed-source correlation ratio、有限连接路径的正分母和局部 generating function 给实际临界 currents。此处只需要有限整数坐标的 law，不使用普通 FK 或原两流 cluster 必须有限的前提。

普通 free FK 在扩大自由盒、把盒外参数置零的共同有限图中可单调耦合。条件 open probability 分别是已连接时的 \(p\) 和未连接时的 \(p/[p+2(1-p)]\)，对边参数及其余配置单调。沿 exhaustion 可取 \(\omega_\Lambda\uparrow\omega_\infty\)。对固定 \(a,b\)，极限连接由一条有限 open path 见证，因而
\[
\mathbf1_{\{a\leftrightarrow b\text{ in }\omega_\Lambda\}}
\uparrow\mathbf1_{\{a\leftrightarrow b\text{ in }\omega_\infty\}}.
\]
这一步在 FK 单调耦合上处理非局部 connectivity；在 current 一侧仅通过局部整数 law 与局部 coins 传递 cylinder。由 cylinder 定律确定整个 countable edge law，(B32.11) 因此完成到原临界 free state。没有把 connectivity 当作 cylinder，也没有借局部弱收敛擅自传递非局部事件。

对有限个 spin sites，FK connectivity partition 在上述单调耦合中最终稳定；对极限 countable components 逐个赋独立公平 signs，可由其有限自旋矩识别原临界自由态。无论 component 有限或无限，给 root cluster 正 sign 都仍使 pin probability 为 \(1/2\)，所以得到的是真正的原临界 \(\sigma_x=+1\) 条件法则。

现在固定非零 \(w\in\ell^1_+\)。有 \(|X|\le W\)、\(T_x\le W\)、\(\mathcal V\le W^2\)，不需要 cluster-size moment。对有限集合 \(A\uparrow\mathbb Z^3\)，置 \(w^A=w\mathbf1_A\)。在同一固定 background 的完整 marked-current record 上，
\[
0\le V-V_A\le W^2-W_A^2,\qquad
\|\mu_w-\mu_{w^A}\|_{\rm TV}
=1-\frac{V_A}{V}.
\tag{B32.21}
\]
等式来自 \(\mu_{w^A}\) 正是 \(\mu_w\) 条件于两个 generating marks 都在 \(A\) 的法则，current conditional kernels 不随源 profile 改变。保留全部 marks 时追加共同 coins 仍是等式；进一步投影只能保证 contraction。这不是改变外盒时整个无限 current law 的 TV 等式。

固定一个含正权重的 \(A_0\)，有 \(V_A\ge V_0>0\)，并且
\[
|T_x-T_x^A|\le W-W_A,\qquad
0\le\mathcal V-\mathcal V_A\le W^2-W_A^2.
\]
这些 deterministic bounds、固定 root 的 \(F_x\ge w_x>0\) 及 root prior 的 TV 收敛，完成前三 pin moments、第四无条件矩、\(Z_x\) 的条件均值和正部/根平均。forward chi-square 和 TV 直接由非负和推导；reverse sum 按可能无穷处理。完整 Gaussian 尾是在一个 \(R\) 固定之后恢复，之后才可研究 \(R\to\infty\)。

GHS/source-star 的既有符号也先由有限 source、自由盒局部 spin moments，再以 \(|X-X_A|\le W-W_A\) 完成；固定 pin 具有明确密度 \(1+\sigma_x\)。有限 \(H\to+\infty\) 的替代说明没有同任何无限体积导数或实尺度极限交换。故本批的原-law identities 无须 \(\delta_R\to0\) 假设，但同样不产生 uniform macro lower bound。

## 13. 八份新报告对研究地图的实际更新

本节依据 [native 的冻结报告备忘录](../input/frontier-two-snapshots-batch32.md) 及 [逐报告来源账](../input/frontier-two-snapshots-sources-batch32.json)。native 全文读了八份 canonical output reports，共 175,635 B /2,905 LF；root 本批全文读该 memo 136 LF、ledger 808 LF 和 freeze 158 LF，未将 native 的 2,905 LF 移作自己的原报告阅读。没有新读的 linked main/review/primary 不能变成本批的新证明前提。

| Unit / 报告层输入 | 必须承认的已推进接口 | 仍不能据此领取的结论 |
|---|---|---|
| 3.3.1 P40 | OT 已由旧 author-only 阶段推进为报告所述完整非作者采用；真实 terminal odd trials、harmonic cost 公式和 ST/SG 源费用表达已具备。 | 同记录双标签协方差费用、label dispersion、逆源余量仍无所需平均上界；SG 必要正下界不是矛盾的 \(o(1)\) 上界。 |
| 3.3.3 SD/FF/OQ | 真实 proper \(Q\) 给定初始 targets 的加权 origin clock；完整矩形 free box 的 finite-fault relative correlations；保留 \(1+C_k\) 分母的 KL 比较。 | 没有原无权、无历史/源放大费用的缺陷敏感总预算；高 core、位置退出和坏实尺度/H 交会仍缺。 |
| 3.3.3 SOA | 在明确强弱剂量、spin-operator norm 和 trace 域内，从 linear certificate 扩大到完整 nonlinear odd posterior。 | 不是任意强度、hard/native/adaptive history、原 Binder 的上界。 |
| 3.3.6 SF/LR/CM/CC | 同一个六反射 current domain 上的全场和全固定矩转移；任意单站点 pooling ceiling；实际均场校准；forest source compensation。 | 同域条件不能改为独立随机域；positive conditional ordinary deficit、跨站点非线性和任意 cubic cycles 的 coupled residual 仍未支付。 |
| 3.3.7 radial | Gaussian endpoint 的精确曲率、hard endpoint fixed-cylinder 改进、radial matching 与 scalar Lee–Yang 分类。 | 不是 fixed-positive-parameter Ising variance 发散，不证明有效 range-two law 临界；零点集中仍等价于原 deficit 缺口。其 RM 指 radial matching，与本批 routed matching 不同。 |
| 3.3.8 records/zeros | 完整 nonlinear grid prediction gain 上界、真实记录重建与 bounded magnetic experiment；bare volume-normalized zero-density 唯一。 | 移动临界 root tail、物理尺度 drift 和固定 pure-power amplitude 未选择；bare uniqueness 不是全场唯一。 |
| 3.3.9 cycles/response | 保留固定 variance fraction 的真实域需要源附近体积阶 cycle rank；完整显式 edge square-sum 衰减；增长磁场窗口及五个 field sites 的尖锐界。 | cycle 数量不提供非高斯量；集体响应仍带 sixth-cumulant compensation；一般六源 cyclic cases 未解决。 |
| 3.3.10 Ward/SCT | 完整高阶 auxiliary Gaussian remainder、初始真实正 rate 响应、全 surrounding shell 的几何/相位比较。 | 物理 original-spin Ward 主项、正时间几何 transport、signed shell 主项及全 Schwartz tails 仍缺；辅助 remainder 不是共形性证明。 |

最接近本 unit 当前路线的更新是 OQ。该报告使用真正 original nominal NS 与 proper \(Q\)，不是 TIP。其 target marginal 为
\[
q^{\rm tar}_{xy}
=\frac{w_xw_y\,E(X^2\sigma_x\sigma_y)}{cV^2},
\]
不能改成独立 target pair prior；报告已给
\[
E_Q\!\left[\sum_{k<T}w_R(z_k)\,\middle|\,x,y\right]
\le2\Delta_{\rm deg}\lambda_R.
\tag{B32.22}
\]
原 generating prior 的求和、实际多源 charges、query-origin policy 和正常/预分离停止都保留。不可在 further conditioning 到完整四标记或 late history 后自动沿用同常数。“proper \(Q\) 目标条件加权时钟完全未付”这句话已过时。

同报告的 finite-fault 定理在完整 rectangular free box、均匀 \(t\)、删边集 \(F\) 后每个 residual component 中源仍可行的条件下，给
\[
g_H(A)\le g_G(A)\le K_t^{|F|}g_H(A),\qquad
K_t=\frac{1+t^{-2}}{1+t^4}.
\]
它不是任意预先有孔初始图的同常数定理。fixed-fault/free critical passage、CP restoration、pending next fault 均在报告的实际 contract 中。由这些输入得到的无指数参考折扣式仍有
\[
E_Q\sum I_kw_R(z_k)\frac{D_k}{1+C_k}
\le C_J\lambda_R(1+R),
\]
没有小 \(\delta\) 因子。另一条含 \(l^{1/3}\) 的 CO/pre-likelihood budget 仍保留 \(e^{-2C_k/3}/(1+C_k)\)。不能从第一式去指数折扣、从第二式取小缺陷系数，然后同时忘掉源和位置权重。要在 BK/DRC/JPA 内实际使用 OQ/FF，须在后继证明稿中完整读取并逐项匹配法则、core、mask 和停止；报告层地图本身不执行这种采用。

P40 的 OT 更新也须准确处理：旧 frozen 原件在当时是 author-only，新的报告明确记其现有完整审查；两份记录可以同时正确。其实际费用表达保留原 \(1/j_\beta\) 及 same-record 双 labels，正 terminal mass 并不免费提供低 cost。P39 的 maximal common kernel 与 PV 的更大 nonmaximal pivotal mismatch 仍不能互换。

## 14. 来源、版本、角色和实际读取

RM 由 audit_scale 形成，audit_native 给最终 v2 完整非作者 PASS。native 的 RB/BT/RA/N/PV 上游作者角色保留，不能借新 RM 审稿变成这些旧稿的新独审。root 提议研究方向与 scope check，没有供应 RM 证明步骤。PN 由 audit_response 形成，audit_scale 给完整非作者 PASS；scale 的旧 RM/BK/DRC/HSA 作者身份及 PV 审查仍是不同对象。

GHS follow-up 的方向明确归 root，audit_response 核查已有 sources 和 primary、重复指标及限序。已有 source-star 直接给所需符号，EH14、block-amplitude、moment-transfer、原 pin card 的先前范围也保留。Lebowitz 1974 的实际全文提取和 printed87–91 视觉核查、CGNv5 指定定理及邻近证明的读取归 response；root 未新看这些 primary，不把后到 GHS 阅读倒写进 PN 作者/审稿原账。

五份原 ledger 的全部 headers、record strings、null、pending 历史、角色、源数组顺序都能精确重建，原 JSON bytes 另由原件绑定。共 61 个 repository/scratch occurrences，按 blob 去重为 34 个原来源；两个 external primary records 另列，不伪造 GitHub path 或全文 hash。57 个原 remote-binding occurrences 去重为 34 个 \((ref,path,blob)\)，只在原 1339、70993、ba1c 完整缓存树核准。

再加八份新 reports，本批 canonical index 有 42 个不同身份；41 个在正式 intake 已发布，对应 127 个相同 blob 的路径，另外 PN main 以本批新原件绑定。34 个源 blob 与 34 个原 binding 恰好数量相同，统计对象并不同。aliases、作者自己 ledger、历史副本和 source-use checkpoints 不是更多独立证明。

本批保留 25 个冻结原件，共 634,834 B：RM 十件与 PN 六件合 219,480 B，GHS 三件 28,659 B，来源准备三件 313,658 B，八报告 intake 三件 73,037 B。数学原件、ledger、revisions、freeze 的条数不能当作新定理条数。

root 完整核读 RM adopted main293LF、最终 review157LF，PN main235LF、最终 review154LF，五份原 ledger 合1607LF、六 freeze 合294LF、RM revisions67LF、GHS memo103LF，以及来源/前沿说明的声明读域。RM v1 主稿和原 ledger 通过精确双向版本比较识别，未称重新全文显示；先前合并输出的截断段均单独恢复。canonical 大索引的结构/身份检查不冒称其全部行数是上游证明全文阅读。

## 15. 当前剩余缺口与后继研究接口

| 层级 | 本批已完成的部分 | 仍需要的实质输入 |
|---|---|---|
| 第一色 query response | 真实 routed-core matching 的 retained 支付，定向 target leaf 的无 RA cutoff 支付。 | 未匹配源差、多端口情形，以及这些可付类别在原宏观任务中的覆盖或频率。 |
| 原-law pin interface | 原 \(\mu\) 的单-current 增广、精确 \(T_x/F_x\) root bias、真正 pin 的逆权、signed conditional response、原临界及固定完整源完成。 | \(E_{\pi_R}Y_{R,x}\) 的尺度一致正下界，或能产生它的原历史机制。 |
| 源平方与时间费用 | 已有 BK source-square、CO discount、PV survivor，以及新报告 OQ weighted clock，各在原 contract 中成立。 | 把这些兼容或不兼容的权重逐项处理；不能直接删掉小源因子、survivor、空间权或 core denominator。 |
| 非高斯与全实尺度 | 既有 conditional reductions、source-star seeds、fixed-patch/record transfers及更新的子问题。 | 足够强的原 deficit 下界，适用于任意坏实尺度而非只选同一个 H/SQ family。 |
| 完整原题 | 各 unit 推进局部构造、记录重建、矩转移和辅助 Ward/SCT 估计。 | 固定指数与幅度、无子列全场及全混合矩唯一极限、同场非高斯、完整 OS/clustering、光滑分离核和全 admissible Möbius/SCT。 |

继续方向之一是对已知 pin 差额 \(D_x-2F_x^3\) 找保持原始电流边际的非负几何表示，区分简单 mark hit 与真正外部相关损失。另一个方向是把原 weighted clock 与 source-square account 放在完全相同 law/mask 下比较，确定能扩大何种空间或源域。后继候选须另行冻结、完整独审及自然批次提交；本批不提前采用正在形成的式子。

## 16. 执行与发布边界

本批没有运行数学程序、symbolic solver、枚举、模拟或旧 checker。所执行的 Python 均通过 uv，仅用于 exact bytes/LF/CR/Git blob/SHA256、来源 JSON 结构、固定树、版本双向恢复、路径和发布身份。新稿中的有限例与几何坐标检查是解析证明；祖先曾运行程序的历史保留为原 actor 的动作，不记到本次。

只允许写入本 unit 目录。正式 intake 的 642 个旧叶中，639 个本地物化内容核准，另外三个原本未物化的文件按 base tree 保留。除六个导航文件的明确可逆更新外，636 个旧非导航叶保持原字节，其中633个物化、3个 remote-only。25 原件、四份本批 subject、最终转录 check 和 manifest 构成31个新叶；连同六导航，计划37个 changed leaves。实际提交、实际父树、expected_sha、force:false、所有未选叶的 mode/type/blob 和完整 raw-body 回读由独立执行记录给出，不在本报告预填未来 commit/hash。

本批最终整组检查见 [转录检查](../work/check-batch32-report-transcription.md)，原版数学审稿仍各自保留。这是自然研究批次的新增结果与明确缺口，不是原问题的完成声明。
