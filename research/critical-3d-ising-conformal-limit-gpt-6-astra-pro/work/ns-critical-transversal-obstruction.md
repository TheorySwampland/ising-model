# 原始 critical NS 的长 core、残图容量与一个真实 cubic cylinder

2026-10-08，Ising 3.3.1，P18 研究稿。继承资料读取快照为 `82493f8bc3a68db1e1cbff2ad6d7195f9ac1cb04`；另使用 P17 已冻结 GP / RC 的原始概率律和实际删边预算。本文没有证明正的原始 NS 平均，也没有假设 Binder floor 或 pure power。

## 1. 本轮选择的具体估计

选择的是两个真实 NS ports 的 **positive-cone capacity 与实际删边保留率的联合平均**。下面会证明：原始 Gaussian source 的宏观端点事件具有尺度一致的正概率；该事件强迫两条 macroscopic exposed paths；这些路径给一个完全保留 `H=Z^3\F` 的有限、可测 capacity 证书。但仅从一条长路径得到的保证系数本身趋于零。

同时给出一个原始 critical cubic NS 的严格正概率 cylinder。其两个 exposed cores 都是长的连通路径，四个 sources 宏观分离；实际残图中每个 port 除最后一个顶点外都成为孤立自旋，故三个优化 port 统计都等于最后两个顶点的 squared correlation，并趋零。这个 cylinder 的原始质量指数趋零，因此只是逐记录几何桥的限制，不能据此估计整个原始平均。

最后还证明，在未删边的真实临界模型里，两条宏观分离的平行直线作为完整 ports 时，优化非负 target 的 **完整条件预测比** 也趋零。该上界使用 HP 的 hitting union inequality 与正系数 Toeplitz variance 下界；它给直线形状的实质限制，但仍不控制原始 NS 的随机 ports 平均。

## 2. 固定的原始模型、source 与二点输入

始终取实际最近邻、零场、自由临界 Ising 状态在连通 `Z^3` 上，coupling 为 `beta_c`。记

\[
G(x)=\langle\sigma_0\sigma_x\rangle_{\beta_c}^{\rm f},\qquad
g(j)=G(je_1),\qquad
\chi_R=\sum_{x\in\Lambda_R}G(x),\qquad
w_L(x)=e^{-|x|_2^2/(2L^2)},
\tag{NC1}
\]

\[
V_L=\left\langle\left(\sum_xw_L(x)\sigma_x\right)^2\right\rangle,
\qquad
\delta_L=-\kappa_4(M_{w_L})/(2V_L^2).
\]

`P_L^NS` 是原始两次独立 ordered pair law `w_L(a)w_L(b)G(a-b)/V_L`，各取原始 sourced current，再按 NS4 的预先固定顺序同步查询两色 parity，并加 NS9–NS11 的独立 queried padding。其真实 record 为 `omega=(alpha,xi)`，真实 residual graph 为 `H_omega=Z^3\F_alpha`；所有顶点保留。`J` 表示 padding 后两个 marked groups 已连通的分支，在该分支 GP 的 `r_+`, `eta_lin`, `eta_pred` 均按定义为一。其他分支的 ports 记 `T_-`,`T_+`。

当前使用的二点输入精确为

\[
g(0)=1,\quad g(j+1)\le g(j),\qquad
g(\|z\|_1)\le G(z)\le g(\|z\|_\infty),\qquad
g(j)\le C_{\rm IR}/j\quad(j\ge1).
\tag{NC2}
\]

MMS 的 primary 位置是 Aizenman–Duminil-Copin, [arXiv:1912.07973v4, Proposition 5.1, (5.3)](https://arxiv.org/html/1912.07973v4#S5.SS1)。为明确所需 infrared 推导，直接采用同文 Theorem 5.6, (5.24) 的声明：对最近邻 `d>2` 与 `beta<=beta_c`，`chi_r/r^2<=(C/beta)chi_1`。当 `n>=3`，取 `r=floor(n/3)`；MMS 给

\[
(2r+1)^3g(n)\le\sum_{x\in\Lambda_r}G(x)=\chi_r
\le(C/\beta_c)r^2\chi_1\le(27C/\beta_c)r^2.
\]

这里 `||x||_1<=3r<=n`，故 `G(x)>=g(n)`，且 Ising 的 `chi_1<=27`。这给 NC2 的 `g(n)<=C_IR/n`，小 n 由增大常数覆盖。该结论也与原文 (1.23)、(5.37) 的 pointwise statement 一致，但本稿不依赖 HTML 中 (5.35)–(5.36) 的中间转录行。所用 MMS 与 sliding-infrared theorem 声明已经重新打开；完整 spectral / reflection-positivity 历史证明没有在本轮重新审阅。没有使用原文的四维 triviality 或 mixing theorem。

在 GP30 的同一个 unbounded regular dyadic radius 集合上，取固定 `K=8` 与 `R=KL`。由 ADC Definition 5.11 的 P1/P4、Theorem 5.12，以及 GP31 的已重建组合，存在固定 `a_*>0` 使

\[
G(z)\ge m_R:=a_*\chi_R/R^3
\quad\text{当 }\|z\|_1\le R.
\tag{NC3}
\]

特别 `m_R<=g(R)`。使用该式时 L 仅取对应的同一 regular 集合；没有把它与任意 vanishing subsequence 的交集视为无穷。

## 3. 宏观端点在原始概率律下确有正概率

令四个固定中心为

\[
z_1=0,\quad z_2=e_1,\quad z_3=3e_2,\quad z_4=e_1+3e_2.
\tag{NC4}
\]

取 `f_i` 为非零、非负 compact smooth bump，支持在 `z_i+(-1/10,1/10)^3` 中且在中心为正。令 `A_{i,L}={x:f_i(x/L)>0}`，并定义只读 sources 的事件

\[
E_L=\{a\in A_{1,L},\ b\in A_{2,L},\ c\in A_{3,L},\ d\in A_{4,L}\}.
\tag{NC5}
\]

写 `W(u)=e^{-|u|^2/2}`、`c_i=sup(f_i/W)<infinity`、`a_i=(1/2) integral f_i>0`、`p_W=sum_z sup_{z+[0,1]^3}W<infinity`。GP32 和 RC15b 给

\[
\frac{\langle M_{f_{i,L}}M_{f_{j,L}}\rangle}{V_L}
\ge\frac{a_*K^{-3}a_i a_j}{p_W^2}.
\]

因为 `f_{i,L}<=c_iw_L`，一次原始 ordered pair 落入 `A_{i,L} x A_{j,L}` 的概率至少为

\[
q_{ij}:=\frac{a_*K^{-3}a_i a_j}{c_ic_jp_W^2}>0.
\]

两组 source pairs 独立，因此在所有足够大的同一 regular L 上

\[
\boxed{P_L^{\rm NS}(E_L)\ge p_0:=q_{12}q_{34}>0.}
\tag{NC6}
\]

此处保留完整 `V_L^2`；没有 collision 条件化，也没有四源 connected mass 的再归一化。事件 E_L 中每一对的端点 sup-distance 至少 `4L/5`，四个 source occurrences 均不同。

另外，原始 NS 恒等式 `delta_L=E_L^NS h` 与 joined 分支上的 `h=1` 给 `P_L^NS(J)<=delta_L`。所以

\[
P_L^{\rm NS}(E_L\cap J^c)\ge p_0-\delta_L.
\tag{NC6a}
\]

若 `delta_L->0` 沿该同一 regular 集合的某个子列发生，则该子列充分大时，宏观端点且未 joined 的记录具有至少 `p_0/2` 的原始质量。下面的两条 macroscopic exposed paths 因而确实存在于这样的正质量事件上；后面的稀少 cylinder 用于审查逐记录推断，不承担这条正概率结论。

## 4. 实际 exposed paths 与真实 H 中的 transversal 证书

取 `r=floor(L/4)`、`k=r+1`，L 足够大使 r>=1。NS5 给 `partial eta_1=a triangle b`、`partial eta_2=c triangle d`。所以在每个 E_L record，第一色的 exposed odd graph 包含从 a 到 b 的最近邻路径，第二色包含从 c 到 d 的路径。这是 **已经查询的 parity graph** 的路径，不是从尚未读出的 vacuum remainder 里选成功 reserve path。

对每色按固定规则选择一条简单 exposed path，取其首次离开起点半径 r 的 sup-ball 之前的段。对 `j=0,...,r` 选其首次达到 sup-radius j 的顶点 `x_j^-` 或 `x_j^+`。反三角不等式给

\[
\|x_i^\pm-x_j^\pm\|_\infty\ge|i-j|.
\tag{NC7}
\]

记 `S_±={x_0^±,...,x_r^±}`。在非 joined 分支，`S_- subset T_-`、`S_+ subset T_+`，因为 NS 的各色 exposed paths 属于相应 marked B-component。令

\[
U_{-,L}=L[-2/5,2/5]^3\cap\mathbb Z^3,\qquad
U_{+,L}=3Le_2+U_{-,L}.
\]

两个 transversal 分别在这些确定窗口里；任意两个窗口内顶点的 l1-distance 至多 `27L/5<8L=R`。定义

\[
\mathcal L_r=1+2\sum_{j=1}^r g(j),\qquad
C_0(\omega)=\sum_{x\in S_-}\sum_{y\in S_+}G(x-y),\qquad
C_H(\omega)=\sum_{x\in S_-}\sum_{y\in S_+}G_{H_\omega}(x,y).
\tag{NC8}
\]

从 NC2、GKS 和 NC7 得到实际 H 中的两个 variance 上界

\[
V_{H_\omega}(\mathbf1_{S_\pm})
\le k+2\sum_{j=1}^r(k-j)g(j)
\le k\mathcal L_r.
\tag{NC9}
\]

NC3 给 `C_0>=k^2m_R`。保留真实删边损失

\[
\lambda_{\rm tr}(\omega)
=\frac{C_0(\omega)-C_H(\omega)}{C_0(\omega)}\in[0,1].
\tag{NC10}
\]

所以在 E_L 的非 joined 分支，真实 positive port correlation obeys

\[
\boxed{
r_+(H_\omega;T_-,T_+)
\ge A_L^2(1-\lambda_{\rm tr}(\omega))^2,
\qquad A_L=\frac{k m_R}{\mathcal L_r}.
}
\tag{NC11}
\]

推导是用 `1_{S_-},1_{S_+}` 作实际 H 的合法非负试验 sources：numerator 为真实 `C_H=(1-lambda_tr)C_0`，而两个真实 variances 的乘积至多 `k^2 L_r^2`。只有 denominator 被合法放大为 undeleted bound；numerator 的删除损失完整保留。

### 4.1 这个几何保证系数必然趋零

由 `m_R<=g(R)<=g(r)`，

\[
0\le A_L\le\frac{(r+1)g(r)}{1+2\sum_{j=1}^r g(j)}\longrightarrow0.
\tag{NC12}
\]

证明不需要 power law。若 `sum_j g(j)=infinity`，NC2 给 `(r+1)g(r)<=2C_IR`，而 denominator 趋无穷。若该级数收敛，单调性给
`floor(r/2)g(r)<=sum_{j=ceil(r/2)}^r g(j)->0`，故 numerator 趋零。

NC12 **只说明 NC11 从一条长路径得到的保证系数趋零**，不把 infrared upper bound 当成 `r_+`、`eta_lin` 或 `eta_pred` 的一般上界。即使能另外证明 `lambda_tr=0`，这条 certificate 本身也不给正的 limiting floor。

### 4.2 已有原始总预算支付到该 sparse witness 时的精确尺度损失

两个确定窗口内 Gaussian 有固定下界 `w_L>=c_U>0`。把两个 transversal indicators 在 `E_L cap J^c` 外设零，它们是随 record 变化但逐记录受 `c_U^{-1}w_L` 支配的非负 probes。GKS 的 entrywise loss 与 RC4 因此逐记录给

\[
E_L^{\rm NS}[\mathbf1_{E_L\cap J^c}\lambda_{\rm tr}]
\le\frac{c_U^{-2}V_L(2\delta_L-s_{2,L})}{k^2m_R}
\le C L^4\delta_L.
\tag{NC13}
\]

这里只把 RC13 的同一个 entrywise envelope proof 用到 record-measurable probes；没有把它们移进 annealed PSD order。最后一步用 `V_L<=p_W^2L^3chi_R`、`k asymp L`、`m_R=a_*chi_R/(K^3L^3)`。额外的 `L^4` 是把一个 bulk-scale 总 covariance 预算用于两个稀疏路径之间的量时真实出现的尺度比，不能删除它。假设仅 `delta_L->0` 不使 NC13 的右侧趋零。

## 5. 选择保留的一个具体 residual joint mean

为避免把 uniform transversal 当成唯一可能的 port source，定义确定 full-critical kernel 的非负 capacity

\[
\operatorname{Cap}_G(T)
=\left(\min_{\substack{a\ge0,\ \sum a=1\\\operatorname{supp}a\subseteq T}}
a^{\mathsf T}Ga\right)^{-1}
\quad(T\ne\varnothing).
\tag{NC14}
\]

对 E_L 的非 joined record 取 `T_±^U=T_± cap U_±,L`。两个集合包含各自 transversal，均有限且非空。有限 principal Gram 严格正定，simplex 紧，故存在唯一 minimizing weights `a_ω,b_ω`，由已读 record 可测选择。定义

\[
\kappa_\pm(\omega)=m_R\operatorname{Cap}_G(T_\pm^U)\in(0,1],
\qquad
\lambda_*(\omega)
=1-\frac{a_\omega^{\mathsf T}G_{H_\omega}b_\omega}
{a_\omega^{\mathsf T}Gb_\omega}\in[0,1].
\tag{NC15}
\]

`kappa<=1` 是因为各窗口内所有 full correlations 至少为 m_R；normalized positive source 的 full variance 因而至少 m_R。跨窗口 full covariance 的分母同样至少 m_R，所以没有零分母。

以这两个 weights 在实际 H 中试验，并用 `a^T G_H a<=a^T G a`，得到

\[
\boxed{
r_+(H_\omega;T_-,T_+)
\ge\kappa_-(\omega)\kappa_+(\omega)(1-\lambda_*(\omega))^2.
}
\tag{NC16}
\]

因此，对任何一个 GP port statistic `eta in {r_+,eta_lin,eta_pred}`，

\[
\boxed{
E_L^{\rm NS}\eta
\ge P_L^{\rm NS}(J)+\mathcal B_L,\qquad
\mathcal B_L:=E_L^{\rm NS}\!\left[
\mathbf1_{E_L\cap J^c}\kappa_-\kappa_+(1-\lambda_*)^2\right].
}
\tag{NC17}
\]

这是本轮保留的一个具体充分 lower lemma：若在本文同一 regular scale class 内证明 `liminf B_L>0`，NC17 与 GP26 将给该类尺度上的正原始 port mean 与正 defect 下界。它同时包含两侧实际 port 的空间容量和实际 queried-edge covariance 保留，未将它们分开后假定有正概率交集。这并不直接证明 GP34 对所有实尺度的 `liminf`；从该 regular class 到全尺度的 transfer，以及所需的原始全矩极限，仍是独立义务。若后者另获证明，该类上的下界可用于排除 Gaussian 极限候选。NC17 是充分条件，未声称是 GP34 的必要等价式。

已证明的 endpoint event 只给 NC6，connected paths 只给 `kappa_±>=A_L`；NC12 说明这一下限趋零。现有结果没有证明 `B_L` 的正下界，也没有控制 capacity-optimal record weights 的 `lambda_*`。取得更厚的 source-compatible port capacity 与其实际残图保留的正概率**联合**估计，才会超出当前一维路径证书。

## 6. 真实 cubic NS 的明确 small-energy cylinder

本节在同一个 original critical connected Z^3 模型上构造 record；H 可以因 NS 查询而断开。整数 L>=1，四个精确 marks 为

\[
a=(0,0,0),\quad b=(L,0,0),\quad
c=(0,3L,0),\quad d=(L,3L,0).
\tag{NC18}
\]

定义平行路径顶点集

\[
P_- =\{(j,0,0):0\le j\le L\},\qquad
P_+ =\{(j,3L,0):0\le j\le L\},
\quad I_-=P_-\setminus\{b\},\quad I_+=P_+\setminus\{d\}.
\tag{NC19}
\]

### 6.1 整个实验开始前固定的合法顺序

顶点按 `(x_1,x_2,x_3)` 的 increasing lexicographic order 排序；有限外盒使用它的限制。NS 每次只从有限 residual charged set 取最小元素，因此不要求整条 infinite lexicographic order 是 well-order。每个顶点的 incident direction order 同一固定为

\[
-e_1,\ -e_2,\ +e_2,\ -e_3,\ +e_3,\ +e_1.
\tag{NC20}
\]

该顺序在看到 endpoints 或 currents 以前已固定，也不依赖 L，不按 record 改序。P17 的 NS 定理允许任意这样的固定顺序。本例限制这一合法顺序下、或要求统一涵盖所有合法顺序的逐记录几何桥；不排除另选顺序争取正的原始平均。

在两条路径上指定：第一色 parity 只在 P_- 的 L 条路径边为一；第二色 parity 只在 P_+ 的 L 条路径边为一。将在本算法查询到的其他边上，两色 parity 全为零。下面直接重放该 cylinder 的实际 NS4 查询，确定它的 F；没有预先把一个任意边集假充合法 stopping set。

### 6.2 查询顺序与所有 incident edges

最初 charged vertices 是 a,b,c,d。fronts 从 a,c 开始；未完成的一条路径总有一个 x_1<L 的 charged front，而它的 terminal 初始 source charge 位于 x_1=L。因此 terminals 不会在 front 到达前被选作 query origin。

在初始 front，除 +e_1 外的五条 incident edges 按 NC20 先查询，全部读到 double zero；最后查询 +e_1 路径边，读到对应色的 odd parity，charge 移到下一个顶点。在内部 front，-e_1 路径边已经由前一个顶点查询；另外四条侧边先读零，然后 +e_1 路径边使 charge 前移。两条线相距 3L>=3，不存在连接两个非terminal集合的边。lexicographic order 因而使 origins 逐层为
`(0,0,0),(0,3L,0),(1,0,0),(1,3L,0),...,(L-1,0,0),(L-1,3L,0)`，每个 origin 连续查询其所需的零边与最后的 forward odd edge。

到达 b 或 d 时，入边的相应色 parity 恰好抵消该 terminal 的初始 source charge；terminal 随即 uncharged，从未作为 query origin。最后两个 residual source vectors 都为空，算法停止。

所以真实查询集精确为

\[
F_L=\{e:e\cap(I_-\cup I_+)\ne\varnothing\}.
\tag{NC21}
\]

单条线有 L 个非terminal顶点，degree sum 为 6L，内部边 L-1 被重复计数，因此 `|F_line|=5L+1`。两条线的这些边集不交，给

\[
|F_L|=10L+2,\qquad
|O_\alpha|=2L,\qquad
|F_L\setminus O_\alpha|=8L+2.
\tag{NC22}
\]

所有非terminal的每一条 incident edge 都确实删除；端点 b,d 各有一条 incoming queried edge，其他 incident edges 均保留。

### 6.3 Padding 与原始严格正的 cylinder 质量

在上述 stopping record 的每条 queried double-zero edge 上，指定 NS padding `xi_e=0`。这是允许的独立 Bernoulli cylinder，概率 `(1-t^2)^(8L+2)>0`，其中 `t=tanh beta_c in(0,1)`。由此 padded B 只有两条路径，ports **恰为** `T_-=P_-`、`T_+=P_+`；不是仅保留两个 terminals 的修改实验。

记完整事件为 `C_L`。在含 F_L 所有端点的有限自由外盒 Lambda 中，source 为 w_L 在该盒的真实限制，NS6 给其精确原始质量

\[
P_{\Lambda,L}^{\rm NS}(C_L)
=\frac{e^{-10}\,t^{2L}(1-t^2)^{8L+2}}{V_{\Lambda,L}^2}
\left(\frac{\mathcal Z_0(H_{\Lambda,L})}
{\mathcal Z_0(\Lambda)}\right)^2.
\tag{NC23}
\]

这里 `mathcal Z_0` 是 NS1 的 high-temperature parity partition，`H_{Lambda,L}=Lambda\F_L` 保留全部顶点。四个 Gaussian source 系数的乘积确为 `e^{-10}`。没有任何 delta 分母。

令 beta=beta_c。对固定 L，partition ratio 有有限局部 spin density 表示

\[
\rho_{\Lambda,L}
:=\frac{\mathcal Z_0(H_{\Lambda,L})}{\mathcal Z_0(\Lambda)}
=(\cosh\beta)^{|F_L|}
\left\langle\exp\left(-\beta\sum_{e\in F_L}\sigma_e\right)\right\rangle_\Lambda,
\tag{NC24}
\]

因此

\[
(e^{-\beta}\cosh\beta)^{|F_L|}\le\rho_{\Lambda,L}\le1.
\]

下界来自 bounded local density；上界来自 parity partition 的非负项 expansion。固定 L 的真实自由外盒极限存在且严格正；Gaussian source 绝对可和，原始 V 同时收敛。于是无限原始 Gaussian law 中

\[
\boxed{
m_L:=P_L^{\rm NS}(C_L)
=\frac{e^{-10}t^{2L}(1-t^2)^{8L+2}}{V_L^2}\rho_L^2>0.
}
\tag{NC25}
\]

`rho_L` 是 NC24 中 fixed-L local expectation 的无限自由状态版本。因 `V_L>=w_L(a)^2=1` 与 `rho_L<=1`，还有 `m_L<=e^{-10}t^{2L}->0`。这显式说明该 cylinder 可以极稀少；不把“每个 L 正概率”偷换为正的 scale-uniform probability。

## 7. 所有孤立 port spins 保留时的精确完整预测

在 `C_L` 上，实际 `H_L=Z^3\F_L` 的 `I_-` 和 `I_+` 共 2L 个顶点全为孤立自旋，独立、对称，并独立于其余自旋场。b,d 在非孤立部分里；例如 `x_1=L,x_3=0` 上从 b 到 d 的竖直路径未被删除。

两个 ports 的 covariance Gram 均为 `(L+1)` 阶单位阵，唯一可能非零的跨 port covariance 是

\[
u_L:=G_{H_L}(b,d).
\tag{NC26}
\]

对任意支持在完整 P_+ 上的非负 target coefficients v，有

\[
V_{H_L}(M_v)=\sum_{y\in P_+}v_y^2,\qquad
E_{H_L}[M_v\mid\sigma_{P_-}]=v_d u_L\sigma_b.
\tag{NC27}
\]

因为所有 target 的非terminal自旋独立且均值零，而 observer 中所有非terminal自旋也独立于剩余场；只剩 `E[sigma_d|sigma_b]=u_L sigma_b`。所以完整 nonlinear conditional expectation 也不能借这些额外孤立 observations 增加预测。

于是两个方向的完整预测比均不超过 u_L^2，取 target `v=1_{d}`、observer `sigma_b` 达到它。线性预测与两侧非负 correlation 优化给同一个值：

\[
\boxed{
\eta_{\rm pred}(H_L;P_-,P_+)
=\eta_{\rm lin}(H_L;P_-,P_+)
=r_+(H_L;P_-,P_+)
=u_L^2.
}
\tag{NC28}
\]

同样，H_L 中一个 vacuum component 若要连接两个完整 ports，只可能连接 b 与 d；其他 port spins 都是孤立单点。因此 NS 的 conditional hit `h=u_L^2`，由 double-vacuum singleton switching 得到。

GKS 与 NC2 给

\[
0<u_L\le G(b-d)=g(3L)\le C_{\rm IR}/(3L),\qquad
\eta_{\rm pred}=\eta_{\rm lin}=r_+=h\le C/L^2\longrightarrow0.
\tag{NC29}
\]

这里 eta 的上界来自该合法 record 的明确 Gram / conditional law 计算，而不是把 NC12 的 certificate 衰减误当目标上界。严格正的 u_L 也可由未删竖直路径的 GKS 下界 `u_L>=t^{3L}` 校准。

## 8. 直线的完整 positive capacity 确实可小，但不能推出 NS 平均小

为核查 capacity 路线的几何边界，不仅计算 uniform source：对长度 L 的实际 critical straight segment，设 p 为其任意非负 normalized coefficients，X,Y 独立且 law=p。令 `S_L^g=sum_{j=0}^L g(j)`。把 segment 分成长度 r+1 的连续小块，Cauchy–Schwarz 给

\[
P(|X-Y|\le r)\ge\frac1{\lceil(L+1)/(r+1)\rceil}
\ge\frac{r+1}{2(L+1)}\quad(0\le r<L).
\]

对递减 g 作有限 summation by parts，

\[
E g(|X-Y|)
=g(L)+\sum_{r=0}^{L-1}[g(r)-g(r+1)]P(|X-Y|\le r)
\ge\frac{S_L^g}{2(L+1)}.
\]

配合 uniform weights 的上界，得到完整 nonnegative-cone capacity 的两侧式

\[
\boxed{
\frac{L+1}{\mathcal L_L}
\le\operatorname{Cap}_G(P_\pm)
\le\frac{4(L+1)}{\mathcal L_L}.
}
\tag{NC30}
\]

这使用实际 critical axial g，不是假设的 power kernel。在同一 regular R=8L 上，`m_R Cap_G(P_±)<=4(L+1)g(L)/L_L->0`，由 NC12 的同一个分析证明。NC15 的 restricted sets 更小，capacity 也不更大；事实上本 cylinder 中两个 U 窗口均不含各自 terminal，故它们只含孤立 port spins，`lambda_*=1`。因而 macroscopic endpoints 和一条 connected core 并不逐记录强迫正的 scaled positive capacity 或该 residual certificate。

但是所有上述 thin-core 计算都不能替代原始平均。精确地，任取三个 GP 统计之一 eta，

\[
E_L^{\rm NS}\eta
=m_Lu_L^2+E_L^{\rm NS}[\eta;C_L^c].
\tag{NC31}
\]

第一项至多 `Cm_L/L^2`；第二项在本轮仍未控制，其事件质量 `1-m_L` 趋于一。这个 record 不否定正的 GP34 原始均值，也不否定临界三维非高斯性。它只说明：证明原始平均需要概率性的 thick-core / residual retention 信息，不能把端点分离和每个 core 的连通性当成逐记录正 floor。

NC17 的具体残项 `B_L` 完整保留这种联合信息。NC6、NS5–NS8 与已知 regular two-point geometry 没有关闭它；RC4 的总体预算用于两个 path witnesses 时留下 NC13 的 `L^4 delta_L` 费用。以上结论不改变 GP34、ordinary-fold Gamma 正性或原始 dense-count entropy 的未解状态。

### 8.1 未删临界模型中，平行直线完整 ports 的预测上界

本小节只取确定的 undeleted critical kernel G，令 `A=P_-`、`B=P_+`、`N=L+1`，L 为正整数。这里没有 NS 条件化；本小节的 G 也不替代前文真实 residual kernel `G_H`。

固定任意非零的非负 target coefficients v，支持在 B，记 `v_1=sum_{u in B}v_u>0`，并令

\[
e_v^G(A)=E_G\!\left[E_G(M_v\mid\sigma_A)^2\right].
\]

先在包含 A、B 的有限自由外盒 Lambda 中使用 HP (14)、(15)、(18)。记 `mathsf H_v^Lambda(A)` 为 HP 的 sourced-current hitting quadratic form；它与本稿的残图 H 是不同对象。由于 v 非负，source-pair union bound 可以逐项相加，得到

\[
\begin{aligned}
e_v^\Lambda(A)
&\le\mathsf H_v^\Lambda(A)
\le\sum_{s\in A}\mathsf H_v^\Lambda(\{s\})\\
&=\sum_{s\in A}\left(\sum_{u\in B}v_uG_\Lambda(s,u)\right)^2.
\end{aligned}
\tag{NC32}
\]

左侧始终是给定全部 `sigma_A` 的完整条件期望，未限制为 observer 的线性预测。非负 target 条件在 HP 的 entrywise remainder 和 union 加权中使用，不能在这一步删去。

保持 L、A、B 与 v 固定，先取真实自由外盒极限。左侧是有限 joint spin law 的连续函数：对每种边界值 tau，其项为 `E[M_v 1_{sigma_A=tau}]^2/P(sigma_A=tau)`，绝对值至多 `v_1^2 P(sigma_A=tau)`，故分母趋零时也连续延拓为零。右侧只有有限个二点函数。因此 NC32 在极限中给

\[
e_v^G(A)
\le\sum_{s\in A}\left(\sum_{u\in B}v_uG(s-u)\right)^2
\le N g(3L)^2 v_1^2.
\]

最后一步用所有跨线位移均满足 `||s-u||_infinity=3L` 与 MMS。此 passage 只用有限 spin marginals；无需给无限 current hitting event 另取极限，也无需 NS localization。

在已经取得的 translation-invariant infinite kernel 中，对 `p_j=v_{(j,3L,0)}/v_1` 应用 NC30 前的正系数 partition / summation-by-parts 论证，得

\[
V_G(M_v)=v_1^2\sum_{i,j=0}^{L}p_i p_j g(|i-j|)
\ge\frac{S_L^g}{2N}v_1^2.
\]

因而该方向的预测比对每个合法 v 都不超过 `2N^2 g(3L)^2/S_L^g`。两条线交换后证明相同，故对 GP21 的两个方向及全部非负 target 作优化，

\[
\boxed{
\eta_{\rm pred}(G;P_-,P_+)
\le\min\!\left\{1,
\frac{2(L+1)^2 g(3L)^2}{S_L^g}\right\}
\longrightarrow0.
}
\tag{NC33}
\]

这里先对每个 v 完成 fixed-L passage，再用与 v 无关的同一个 bound 作 supremum；没有交换 supremum 与外盒极限。

若 `S_L^g->infinity`，IR 给 `(L+1)g(3L)` 一致有界，NC33 的右侧趋零。若 `sum_j g(j)<infinity`，轴向单调性给 `n g(n)->0`，因为 `floor(n/2)g(n)<=sum_{j=ceil(n/2)}^n g(j)->0`；于是同一个右侧仍趋零。这个二分法不要求任何固定幂率，也不要求选择 regular 尺度。

因此这两个确定完整直线 ports 的 `eta_lin` 与 `r_+` 也趋零。NC33 是对这些 ports 的优化完整预测上界；它没有给任意 transversal 或随机 NS ports 的上界。对实际 H，target variance 也随删边改变，不能把上面的 undeleted Toeplitz lower bound 直接代入。HP 的 `e<=hitting mass` 方向也不允许从 NC33 反推两个集合的 vacuum hitting probability 趋零。原始 NS 平均中的 NC31 补事件和 NC17 联合残项仍未控制。

## 9. 来源、实际阅读范围与本批边界

本批没有修改 P17 冻结稿，也没有新增 finite enumeration。cylinder 的查询、partition factor 与 full posterior 均由上面解析式直接重建，供独立审阅。

继承文件的 immutable baseline 为 [82493f8](https://github.com/TheorySwampland/ising-model/tree/82493f8bc3a68db1e1cbff2ad6d7195f9ac1cb04/research)。本批数学采用与实际阅读范围如下。

- peer [native-two-parity-stopping-batch14.md](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/native-two-parity-stopping-batch14.md)：前批已读 NS1–NS23 的全部采用范围；本批重新完整读 NS1–NS13。NC20–NC25 直接重放 NS4、计算 NS6，并保留 NS9–NS12 的 padding 和全部 ports。
- own [stopped-source-hit-comparison.md](stopped-source-hit-comparison.md)：P17 已冻结稿 GP1–GP36；本批依赖 GP21 的三个优化统计与 GP30–GP33 的 regular block estimates。own [ns-residual-covariance-budget.md](ns-residual-covariance-budget.md)：P17 frozen author hash `883b9768a4c08c960cd77edca5dceb545d0fbdef7d672ce531c62928366b386f`，依赖 RC4、RC13、RC15a/b 和固定源 passage。
- own [native-path-capacity-defect.md](native-path-capacity-defect.md)：本轮全文 §§1–7；采用其 first-exit transversal 的完整有限论证，不把其 native/independent-augmented contact law 换成 NS law。该已有稿明确指出 path capacity 仍缺几何厚度。
- peer [native-path-capacity-anchor.md](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/native-path-capacity-anchor.md)：本轮 §§1–3 及 §4 的定义开头；只用其 nonnegative capacity 与径向 first-visit 证明。未声称本轮完整复审其后半部分的 all-scale source-distance lower theorem。
- peer [current-hit-prediction.md](../../critical-3d-ising-conformal-limit/work/current-hit-prediction.md)：本轮完整读有限 conventions / signed-field Cauchy–Schwarz / posterior remainder 直到 (15b)，并读 (15c)–(19) 与完整 exhaustion (20)–(23)。NC32 实际采用 (14) 的非负 target 比较、(15) 的 hitting union bound、(18) 的 singleton switching 等式；fixed-L passage 采用 (20) 的有限 spin continuity 论证。未声称本轮阅读全文后续的 reflected-separator 与更后部分。
- ADC [arXiv:1912.07973v4](https://arxiv.org/html/1912.07973v4)：本轮重新打开 Proposition 5.1、Theorem 5.6 声明 (5.24)、(1.23)、(5.36)–(5.37)、Definition 5.11、Theorem 5.12 及其证明。实际使用的轴向 upper 由 §2 的 inner-cube 求和从 MMS 与 (5.24) 重新推出；不使用 (5.35)–(5.36) 的 HTML 中间转录行作为证明。没有借该文 §6 的四维交会论证证明三维 original NS mean；没有假设所有大尺度都 regular。

NC1–NC31 的主推导由本轮协作代理 `survey_332_333` 写出，`survey_334_335` 对该范围独立重建，根代理另行全文审阅。新增 NC32–NC33 的平行直线完整预测上界由 `survey_334_335` 提出，`survey_332_333` 重新读取 HP 证明后以非作者角色独立重构，根代理另行独立验证；所以 `survey_334_335` 对这两式属于作者自检，不能将其称作整稿无参与作者的独立审阅。审阅标签本身不增加命题强度，结论仍取决于上述假设、证明及来源。

本稿的 fixed-L infinite NS objects 沿用 NS / P17 已明确采用的 critical localization 与 complete-record total-variation passage；NC23–NC25 的特定有限 cylinder 另外用 bounded local spin density 直接通过，Gaussian V 的尾部在固定 L 由 l1 控制。NC32–NC33 只需固定有限 supports 的 spin passage。任何 L→infinity 的讨论均在这些 fixed-L 定义之后。以上没有完成原始 O1–O5 中任何一项。
