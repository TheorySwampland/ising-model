# 原 Curie–Weiss Gram 质量的精确约化与指数矩支付

Ising 3.3.9；2026-10-12 UTC。唯一新数学形成作者：/root/source_split_review。作者候选 CGE-author-v1，等待一张指定非作者、非盲完整审查；作者自读不是独审。Root 只指定研究真正原 \(\Pi_0\) 的质量矩/UI，并建议先考察已审 Curie–Weiss 家族，没有提供本稿的新公式、证明或修补。旧 GMR、NSM 及全部冻结来源保持原字节。

## 1. 对原 Gram 问题的增量

**旧 GMR 的充分源比可以发散，而真正原 \(\Pi_0\) 质量仍有一致指数矩。** 本稿在原有限 Curie–Weiss 家族中证明这一严格区别。每个实例保留全源、原 canonical 全率、完整 sourced-plus-vacuum 根分量、一次 Gram 内积、全部有序重复标签、正对角与原 \(T_0\)。没有把好行为建立在另一个根分布或重缩放后的观察实验上。

首先，对每个有限 \(N,\beta\)，给出原 \(\Pi_0\) 单侧质量边际的一维精确公式；其输入只是有限 Curie–Weiss partition sums 和准确连通 current 系数。其次，对每个固定 \(0<\beta<1\)，证明真实 \(\Pi_0\) 的两个分量大小趋于独立正整数 geometric，并支付对应原质量 \(W\) 的全部固定正阶矩及每个 \(0\le\lambda<1\) 的实际指数矩收敛。

最后确定性选择 \(\beta_m=1-1/m\) 与有限递增 \(N_m\)，得到同一原质量和 \(W=q(C)+q(D)\) 上
\[
\sup_{m\ge2}E_{\Pi_0^{(m)}}e^{W/2}\le5,\qquad
E_{\Pi_0^{(m)}}W^3\longrightarrow24,
\]
并有 \(L\ge4\) 上的统一平方尾 \(5L^2e^{-L/2}\)，同时旧 GMR 的充分费用仍至少为 \(62m\)。因此该充分费用不是原平方质量 UI，甚至不是这个统一正参数指数矩的必要条件。

本稿不证明所有有限 \(N\) 与 \(0<\beta<1\) 的联合一致界，也不证明一般有限适配模型的原 \(\Pi_0\) 三阶矩或平方 UI。所选维数依赖临界参数的阈值是存在性选择，没有冒称已付的近临界统一误差率。完整图度数增长，边耦合随 \(N\) 改变；这些结论不是固定最近邻三维临界模型、正第四振幅或原非 Gaussian 共形缩放极限的定理。

## 2. 原有限实验、适配与 Gram 分母

取 \(N\ge3\)、\(0<\beta<1\)，在 \(K_N\) 的每条非自环边上置 \(J=\beta/N\)。自由边界、零场、原源 \(w_i=1\)，记
\[
\begin{gathered}
M_N=\sum_{i=1}^N\sigma_i,\qquad
\chi_N=\frac{E_\beta M_N^2}{N},\qquad
r_N=E_\beta\sigma_i\sigma_j\ (i\ne j),\\
\chi_N=1+(N-1)r_N,\qquad
F_i=\chi_N,\qquad
q_i=q=\frac1{\chi_N},\qquad
A=qG,\quad f=\sqrt{\chi_N}\mathbf1 .
\end{gathered}
\tag{CGE1}
\]
这里率在取 root/current/Gram 权之前即按原 canonical 规则 \(q_i=w_i/\max_jF_j\) 固定。每个有限实例严格 \(q_iF_i=w_i=1\)、\(Af=f\)、\(\rho=\|A\|_{\rm op}=1\)。因为 \(G=(1-r_N)I+r_N\mathbf1\mathbf1^{\mathsf T}\)，其特征值为 \(\chi_N\) 和 \(1-r_N\)，相关非负且 \(G\) 为协方差，故上述算子范数等式成立。全部源、率和根均为正，未删去任何观察坐标。

原 \(Q_k\) 先以 \(G_{xk}/\chi_N\) 选端点 \(x\)，再取边界 \(x\triangle k\) 的原整数 current 和一份独立全域 vacuum current。\(C\) 是两份 current 正支撑联合中包含物理根 \(k\) 的完整分量。\(x=k\) 保留其空奇源扇区和物理根；偶数正计数、环、内部支路、全部真空通道都保留。

令 \(\bar A_C\) 为原诱导补图协方差乘同一个 \(q\)，并在 \(C\) 上零延拓。沿用已闭合 GMR 的原张量和实验：
\[
\begin{gathered}
B_C=A-\bar A_C,\quad
S_C=\operatorname{tr}B_C=q|C|,\quad
g(C,D)=\langle B_C,B_D\rangle_{\rm HS},\\
a_{kij}=-\kappa_4(M_N,\sqrt q\,\sigma_k,\sqrt q\,\sigma_i,\sqrt q\,\sigma_j)
=2\sqrt{\chi_N}\,E_{Q_k}B_{C,ij},\\
T_0=\sum_{k,i,j}a_{kij}^2,\qquad
\Pi_0(k,C,D)=\frac{4\chi_N}{T_0}Q_k(C)Q_k(D)g(C,D),\\
W=S_C+S_D=\frac{|C|+|D|}{\chi_N}.
\end{gathered}
\tag{CGE2}
\]
所有观察指标有序求和，含三重重复、恰两重重复以及 \(C=D\)。\(B_C\) 对称且逐项 \(0\le B_C\le A\)，未把它当成 PSD。共同根给 \(g(C,D)\ge q^2>0\)，\(T_0>0\)，所以原分母无退化。本稿从不将 \(g\) 改成 \(g^2\)。

## 3. 完整整数计数的原法生成函数

### 3.1 精确根分母

对 \(n\) 点完全图、同一每边耦合 \(J\)，记
\[
\mathcal Z_n(J)=2^{-n}\sum_{\sigma}
 e^{J\sum_{i<j}\sigma_i\sigma_j},\qquad
\mathcal Z_0(J)=1.
\]
当参数按 ambient size 记时，置
\[
Z_N(b)=\mathcal Z_N(b/N),\qquad
\Theta_N(b)=\chi_N(b)Z_N(b)^2.
\tag{CGE3}
\]
删除 \(m\) 个顶点后的 partition function 总是 \(\mathcal Z_{N-m}(\beta/N)\)，不是把剩余边重新改成 \(\beta/(N-m)\)。

一条 current 的权为 \(\omega_J(n)=\prod_e J^{n_e}/n_e!\)。记其源集合 partition sum 为 \(Z^A\)，则 \(Z^\varnothing=Z_N(\beta)\)、\(Z^{x\triangle k}=G_{xk}Z_N(\beta)\)。因此底层原有序端点与两 current 的联合概率质量恰为
\[
\frac{G_{xk}}{\chi_N}\,
\frac{\omega_J(n_1)}{Z^{x\triangle k}}\,
\frac{\omega_J(n_2)}{Z^\varnothing}
=\frac{\omega_J(n_1)\omega_J(n_2)}{\Theta_N(\beta)},
\quad
\partial n_1=x\triangle k,\quad\partial n_2=\varnothing .
\tag{CGE4}
\]
当前 \(\beta>0\) 的完整图使各端点扇区正常；\(x=k\) 时同样成立。对 \(x,n_1,n_2\) 求和恢复总质量一，根分母 \(\chi_N\) 没有丢失。

令完整底层记录的总整数计数为 \(\mathcal L=\sum_e(n_{1,e}+n_{2,e})\)。对 \(s\ge0\)，直接将每个 factorial 权乘 \(e^{s\mathcal L}\)，得到
\[
E_{Q_k}^{\rm full}e^{s\mathcal L}
=\frac{\Theta_N(\beta e^s)}{\Theta_N(\beta)}.
\tag{CGE5}
\]
该式对每个有限 \(N,s\) 精确成立，因为改变耦合后的全部有序源和为 \(\sum_x Z^{x\triangle k}(\beta e^s)Z^\varnothing(\beta e^s)=\chi_N(\beta e^s)Z_N(\beta e^s)^2\)，仍含 \(x=k\)。右边只是在 partition sum 中评价改变耦合后的数值；原取样 law、\(q\)、\(C\)、\(T_0\) 和最终 \(W\) 都未被替换。

完整根分量至少有 \(|C|-1\) 条正占据边，每条贡献至少一个整数计数。分量外计数非负，故在原样本上
\[
|C|\le1+\mathcal L,\qquad
E_{Q_k}e^{s|C|}
\le e^s\frac{\Theta_N(\beta e^s)}{\Theta_N(\beta)}.
\tag{CGE6}
\]
这不是 native 奇边数估计：完整 sourced-plus-vacuum 的全部偶占据和外部计数都在原式中。

### 3.2 实际有限 spin sums 的支配

对独立公平 Rademacher 自旋 \(\nu_N\)，令 \(Y_N=M_N/\sqrt N\)，
\[
A_{N,j}(b)=E_{\nu_N}[Y_N^{2j}e^{bY_N^2/2}].
\]
原自旋密度正比于 \(e^{bY_N^2/2}\)，于是
\[
Z_N(b)=e^{-b/2}A_{N,0}(b),\quad
\chi_N(b)=\frac{A_{N,1}(b)}{A_{N,0}(b)},\quad
\Theta_N(b)=e^{-b}A_{N,0}(b)A_{N,1}(b).
\tag{CGE7}
\]

这里采用已闭合 GMR26–28，并重述所需正项控制。令 \(d_j=(2j-1)!!\)、\(d_0=1\)。展开独立 spin moments，所有存留标签都出现偶数次。每个存留项至少容许一种相等标签配对，而每种配对有 \(N^j\) 个标签赋值，给出上界。另一方面，选 \(j\) 个不同标签、每个恰出现两次的项，给下界 \(d_j(N)_j/N^j\)（\(N\ge j\)），其中 \((N)_j=N(N-1)\cdots(N-j+1)\)。于是
\[
E_{\nu_N}Y_N^{2j}\le d_j,\qquad
E_{\nu_N}Y_N^{2j}\longrightarrow d_j
\quad(j\ \hbox{固定}).
\]
因此对 \(0\le b<1\)、\(j=0,1,2\)，正项展开和可积 Gaussian 级数给
\[
\begin{gathered}
A_{N,j}(b)\le d_j(1-b)^{-j-1/2},\\
A_{N,j}(b)\longrightarrow d_j(1-b)^{-j-1/2}
\quad(N\to\infty,\ b\ \hbox{固定}),\\
\chi_N(b)\longrightarrow(1-b)^{-1},\qquad
\kappa_4(M_N)/N^2\longrightarrow0 .
\end{gathered}
\tag{CGE8}
\]
具体支配项为 \((b/2)^r d_{r+j}/r!\)，总和正是辅助标准 Gaussian 的 \(E[Z^{2j}e^{bZ^2/2}]\)。这不是形式展开；每个级数绝对可积。若 \(b_N\to b<1\)，以固定 \(b_*<1\) 包住充分大的 \(b_N\)，同一正项支配也证明该移动参数版本。

Jensen 在独立 spins 下给 \(Z_N(b)\ge1\)，铁磁相关给 \(\chi_N(b)\ge1\)，故 \(\Theta_N(b)\ge1\)。又有 \(A_{N,0}\ge1\)。从 CGE7–8 得
\[
\begin{gathered}
1\le\chi_N(\beta)\le C_\beta:=(1-\beta)^{-3/2},\\
E_{Q_k}e^{s|C|}
\le\frac{e^s}{(1-\beta e^s)^2}
\quad\text{whenever }\beta e^s<1 .
\end{gathered}
\tag{CGE9}
\]
此上界对全部有限 \(N\ge3\) 一致，但允许依赖固定 \(\beta,s\)。没有使用一般 CJN、高阶外场单调性或尚未付的五内边边界。


## 4. 完整根分量大小的有限约化

### 4.1 连通 current 系数与准确补图

对一个含固定根的 \(m\) 点完全图、同一每边耦合 \(J\)，定义 \(\mathcal C_m(J)\) 为所有端点 \(x\) 及两 current 的联合权之和，边界分别为 \(x\triangle k\)、空集，要求正支撑联合连通并覆盖这 \(m\) 点。\(\mathcal C_1(J)=1\)。

记 \(\widehat\chi_m(J)=E_JM_m^2/m\)（\(m\ge1\)），\(\mathcal Z_0(J)=1\)。按完整根分量拆解全部底层记录，得到
\[
\widehat\chi_m(J)\mathcal Z_m(J)^2
=\sum_{\ell=1}^m{m-1\choose\ell-1}
 \mathcal C_\ell(J)\mathcal Z_{m-\ell}(J)^2.
\tag{CGE10}
\]
跨分量边在两色均为零；内部分量承载原两个标记，外部两 current 都为空奇源。故外部因子正是 \(\mathcal Z_{m-\ell}^2\)，不缺一份 vacuum，也没有不正确的全局 connectivity 条件。

CGE10 与 \(\mathcal C_1=1\) 递归确定全部连通系数。其正性由原 current 和定义保证；不把代数减法本身当作正性证明。所有 spin 量均有有限 binomial 表达：
\[
\mathcal Z_m(J)=2^{-m}\sum_{\ell=0}^m{m\choose\ell}
 e^{J((m-2\ell)^2-m)/2},
\]
\[
\widehat\chi_m(J)
=\frac{\sum_{\ell=0}^m{m\choose\ell}(m-2\ell)^2
                 e^{J((m-2\ell)^2-m)/2}}
       {m\sum_{\ell=0}^m{m\choose\ell}
                 e^{J((m-2\ell)^2-m)/2}} .
\]
这些是准确有限公式，没有执行数值递推或枚举。

原 GMR4 的分量律现在成为
\[
p_{N,\beta}(m):=Q_k(|C|=m)
={N-1\choose m-1}
 \frac{\mathcal C_m(\beta/N)}{\chi_N(\beta)}
 \left(\frac{\mathcal Z_{N-m}(\beta/N)}{Z_N(\beta)}\right)^2,
\quad1\le m\le N.
\tag{CGE11}
\]
每个根的大小律相同。条件于大小，\(C\) 在含 \(k\) 的 \(m\) 点子集中均匀。剩余 \(N-m\) 点的有效 CW 参数是 \(\beta(N-m)/N\)，每边仍是原 \(\beta/N\)；未对补图重设采样率。

### 4.2 最低计数系数及真实大小极限

对固定 \(m>1\)，连通联合至少占据 \(m-1\) 条边，所以总整数计数至少 \(m-1\)。等号时正图是树，每条边总计数恰为一。树上具有空奇边界的真空色子图只能为空（逐叶删除即得），因此所有边都属于 sourced 色。

若两个物理标记相同，空奇源不能容纳这棵非空树；该扇区在更高阶正项中仍保留。若标记不同，树恰有两个奇度顶点。非路径树至少有三个叶子，都会是奇度顶点，因此这里只有以 \(k,x\) 为两个端点的 Hamiltonian 路径。固定根起步的其余顶点排列共有 \((m-1)!\) 个，没有另除去二或乘二。

在固定 \(m\) 上，所有 current 权的绝对和由有限边集的 \(e^{2|J|\binom m2}\) 控制，因此连通和有绝对收敛幂级数。最低系数的计数给
\[
\mathcal C_m(J)=(m-1)!J^{m-1}+O_m(J^m)
\quad(J\to0,\ m>1\text{ 固定}).
\tag{CGE12}
\]
\(m=1\) 使用准确的 \(\mathcal C_1=1\)。余项包含全部环、额外支路、重复标记及偶数正计数；没有在抽样前把原分量换成路径，也没有对随 \(N\) 增长的 \(m\) 声称这个余项一致。

固定 \(0<\beta<1\)。由 CGE8，\(\chi_N\to p^{-1}\)、\(Z_N(\beta)\to e^{-\beta/2}p^{-1/2}\)，其中 \(p=1-\beta\)。对固定 \(m\)，移动参数版同样给 \(\mathcal Z_{N-m}(\beta/N)\) 的相同正极限。因而 CGE11–12 导出
\[
p_{N,\beta}(m)\longrightarrow p\beta^{m-1}\quad(m\ge1),
\qquad
\|p_{N,\beta}-\operatorname{Geom}_+(p)\|_{\rm TV}\longrightarrow0 .
\tag{CGE13}
\]
这里 \(\operatorname{Geom}_+(p)\) 取值 \(1,2,\ldots\)。TV 收敛由逐点概率收敛和极限总质量一直接得到；可先截在有限 \(m\) 区间再令区间增大。CGE9 另行提供真实指数支配，不以 TV 本身代替高矩控制。

## 5. 一次原 Gram 内积的精确支付

### 5.1 原张量、重复标签和平均删除矩阵

沿用 GMR23–25 的完整有序计算。令
\(\kappa_N=\kappa_4(M_N)\)，当 \(i,j,k\) 全异时记
\(\gamma_N=\kappa_4(M_N,\sigma_k,\sigma_i,\sigma_j)\)。自旋平方恒为一给
\(\kappa_4(M_N,\sigma_i,\sigma_i,\sigma_i)=-2\chi_N\)，恰两种观察标签时给 \(-2\chi_Nr_N\)。对三个观察坐标求和，
\[
\begin{gathered}
\gamma_N=
\frac{\kappa_N/N+6\chi_N^2-4\chi_N}{(N-1)(N-2)},\\
T_0=\chi_N^{-3}
\{4N\chi_N^2+12N(N-1)\chi_N^2r_N^2
                  +N(N-1)(N-2)\gamma_N^2\}.
\end{gathered}
\tag{CGE14}
\]
三种观察类别的有序重数为 \(N\)、\(3N(N-1)\)、\(N(N-1)(N-2)\)，总计 \(N^3\)。第一项保持严格正，未用无对角范数替代原分母。

设 \(d_N=-\gamma_N/(2\chi_N)\)。由 CGE2，固定根 \(k\) 的平均矩阵满足
\[
\frac{(E_{Q_k}B_C)_{ij}}q=
\begin{cases}
1,&i=j=k,\\
r_N,&i=j\ne k\ \text{或恰一个 }i,j=k,\\
d_N,&i,j,k\text{ 全异}.
\end{cases}
\tag{CGE15}
\]
逐项非负性也给 \(d_N\ge0\)。这一步只是原重复平方/cumulant 恒等式，不使用新的多点单调性。

### 5.2 正对角使原 Gram 密度趋于一

定义用于比较的原根乘积法
\(P_N(k,C,D)=N^{-1}Q_k(C)Q_k(D)\)。交换对称性使原 \(\Pi_0\) 的根边际同样均匀。令
\[
\begin{gathered}
H(C,D)=g(C,D)/q^2,\qquad
1\le H(C,D)\le |C\cap D|+N(N-1)r_N^2,\\
D_N:=E_{P_N}H
=\frac{\chi_NT_0}{4N}
=1+3(N-1)r_N^2+(N-1)(N-2)d_N^2,\\
\mathfrak R=248\sqrt{N\chi_N/T_0}
=\frac{124\chi_N}{\sqrt{D_N}}.
\end{gathered}
\tag{CGE16}
\]
上界用每个对角 \(B_{C,ii}=q1_{\{i\in C\}}\)，以及每个非对角 \(0\le B_{C,ij}\le qr_N\)。共同根给下界一。\(D_N\) 是原 \(T_0\) 除以正确共同根对角尺度，不是另选 normalizer。\(\mathfrak R\) 的等式使用原 canonical 下 \(Af=f\)、GMR 的 \(u=248f\)，这里只记录已有充分费用。

准确密度及其后果为
\[
\frac{d\Pi_0}{dP_N}=\frac{H}{D_N},
\qquad
\|\Pi_0-P_N\|_{\rm TV}
\le1-\frac1{D_N}\longrightarrow0
\quad(\beta<1\text{ 固定},\ N\to\infty).
\tag{CGE17}
\]
证明如下。由 \(H\ge1\)，若 \(D_N>1\)，\((H-1)/(D_N-1)\) 是相对 \(P_N\) 的概率密度，故
\(\Pi_0=D_N^{-1}P_N+(1-D_N^{-1})R_N\)；若 \(D_N=1\)，两法直接相同。固定 \(\beta\) 时 CGE8 给 \(\chi_N\) 有界，故 \((N-1)r_N^2\to0\)；CGE14 给 \(N\gamma_N\to0\)，所以其最后平方项也趋零，\(D_N\to1\)。

两法比较发生在每个有限 \(N\) 的同一个样本空间，之后才投影到分量大小。\(P_N\) 只用于准确比较，最终定理仍关于 \(\Pi_0\)。全图共同根正对角恰是此处的主项，不能删去后继续使用这个论证。

### 5.3 全有限 \(N\) 的一维原质量边际

固定原 \(J=\beta/N\)。令 \(r_n(J)\) 为 \(n\) 点诱导补图在同一每边耦合 \(J\) 下的非对角二点函数；当 \(n\ge2\)，
\(r_n(J)=(\widehat\chi_n(J)-1)/(n-1)\)；\(n=0,1\) 时约定乘 \(n(n-1)\) 的项为零。

对任何包含根 \(k\)、大小 \(m\) 的 \(C\)，令 \(n=N-m\)。使用 CGE15，对全部有序条目求内积得到
\[
\begin{aligned}
\psi_N(m)
&:=q^{-2}\langle B_C,E_{Q_k}B_D\rangle\\
&=1+r_N(m-1)+2(N-1)r_N^2\\
&\quad+d_N\{(N-1)(N-2)r_N-n(n-1)r_n(J)\}.
\end{aligned}
\tag{CGE18}
\]
第一项是共同根对角；第二项是其余 \(m-1\) 个已删对角；第三项是根的两向非对角行列。其余 nonroot ordered pairs 总数为 \((N-1)(N-2)\)，其中保留在补图的有 \(n(n-1)\) 项，删除差为 \(q(r_N-r_n(J))\)。这给最后一项的准确重数。对补图始终用原 \(q\)，没有改成 \(1/\widehat\chi_n(J)\)。

于是原 \(\Pi_0\) 的一侧大小边际完全约为
\[
\Pi_0(|C|=m)=
p_{N,\beta}(m)\frac{\psi_N(m)}{D_N},
\qquad
\sum_{m=1}^Np_{N,\beta}(m)\psi_N(m)=D_N.
\tag{CGE19}
\]
此公式对每个有限实例精确成立。所有量均由 CGE10–11、原 finite spin sums 和 CGE14 确定，全部 current 记录已经准确积分。特别地，
\[
\begin{gathered}
E_{\Pi_0}S_C^3=
\frac{\sum_{m=1}^Nm^3p_{N,\beta}(m)\psi_N(m)}
     {\chi_N^3D_N},\\
E_{\Pi_0}[S_C^2\,1_{\{S_C>L\}}]=
\frac{\sum_{m>\chi_NL}m^2p_{N,\beta}(m)\psi_N(m)}
     {\chi_N^2D_N}.
\end{gathered}
\tag{CGE20}
\]
结合已闭合 GMR11–13，这给原 \(W^3\) 的等价有界接口以及 \(W^2\) UI 的必要充分尾接口，仍是一次原 Gram 投影。没有用整体 Hilbert 范数替换它。此处未证明 CGE20 在整个 \(N,\beta\) 家族上的统一尾；特别没有假设补图 susceptibility 关于点数的未证凸性。


## 6. 原 \(\Pi_0\) 的实际指数矩与固定温度极限

### 6.1 保留原密度的有限指数支付

固定 \(\beta<1\)，令
\[
K_N=N(N-1)r_N^2
=\frac N{N-1}(\chi_N-1)^2
\le K_\beta:=2(C_\beta-1)^2 .
\]
对于 \(\lambda\ge0\) 记 \(a_N=\lambda/\chi_N\)。CGE16–17 的准确密度、\(D_N\ge1\) 及 \(|C\cap D|\le|C|\) 给
\[
\begin{aligned}
E_{\Pi_0}e^{\lambda W}
&=D_N^{-1}E_{P_N}[H e^{a_N(|C|+|D|)}]\\
&\le E_{Q_k}[(|C|+K_N)e^{a_N|C|}]
       E_{Q_k}e^{a_N|C|}.
\end{aligned}
\tag{CGE21}
\]
这里最后一步使用同一根下的两份独立 \(Q_k\)；它们的大小分布不依赖根，所以原根平均也保持此式。不是把 \(\Pi_0\) 换成乘积法，而是支付它的准确密度。源正对角已在 \(D_N\ge1\) 中给出原 \(T_0\) 的下界。

若
\[
a_N<s<-\log\beta ,
\]
则对每个非负实数 \(x\)，
\(xe^{a_Nx}\le[e(s-a_N)]^{-1}e^{sx}\)。结合 CGE9 与 CGE21，
\[
E_{\Pi_0}e^{\lambda W}
\le
\left(K_\beta+\frac1{e(s-\lambda/\chi_N)}\right)
\frac{e^{2s}}{(1-\beta e^s)^4}.
\tag{CGE22}
\]
这是明确的有限 \(N,\beta,\lambda,s\) 充分支付，适用条件也完全显示在式中。可用 \(K_N\) 及 CGE6 的准确 \(\Theta_N\) 比替换右边较粗项；本稿所需结论不要求这样优化。若某有限 \(N\) 不满足这个 \(s\) 条件，CGE22 不被强行使用；该单个有限实例仍有 \(W\le2N/\chi_N\)，故其所有指数矩有限。

### 6.2 固定 \(\beta\) 的 UI 必须另付

固定 \(0<\beta<1\) 与 \(0\le\lambda<1\)，令 \(p=1-\beta\)。因为
\(\lambda p<-\log\beta\)，可选
\(\lambda p<a<s<-\log\beta\)。CGE8 使充分大的 \(N\) 上 \(a_N<a\)。CGE22 于是给该尾段的统一常数，其余有限多个 \(N\) 用上述有限支撑界处理。因此
\[
\begin{gathered}
\sup_{N\ge3}E_{\Pi_0^{N,\beta}}e^{\lambda W}<\infty,\\
\mathcal L_{\Pi_0^{N,\beta}}(|C|,|D|)
 \xrightarrow{\rm TV}\operatorname{Geom}_+(p)^{\otimes2},\\
W\xrightarrow{\rm law}p(G_1+G_2),
\qquad G_1,G_2\ {\rm independent}\ 
       \operatorname{Geom}_+(p).
\end{gathered}
\tag{CGE23}
\]
第二行由 CGE13、CGE17 以及概率推前不增加 TV 得到；乘积大小法的误差至多两倍单侧 TV。最后一行还使用确定性的 \(\chi_N\to p^{-1}\)，没有将尺度随 \(N\) 改变的 \(W\) 法错误地断言为 TV 收敛。

指数矩收敛需要多于第一行在同一个 \(\lambda\) 上的有界性。若 \(0<\lambda<1\)，先选 \(\lambda<\lambda'<1\)，把上段应用于 \(\lambda'\)。这使 \(e^{\lambda W}\) 在原法下 UI，例如其 \(1+\epsilon\) 次矩在选定的 \((1+\epsilon)\lambda<\lambda'\) 上一致有界。对于每个固定实数 \(r>0\)，采用 \(\lambda'=1/2\) 的界；因
\[
\sup_{x>L}x^re^{-x/2}\longrightarrow0 ,
\]
\(W^r\) 也在原法下 UI。每一步均关于实际 \(\Pi_0^{N,\beta}\)，未仅凭 CGE23 的 TV/弱收敛交换无界函数。

计算正整数 geometric 的生成函数，遂得
\[
\begin{aligned}
\lim_{N\to\infty}E_{\Pi_0^{N,\beta}}e^{\lambda W}
&=F_\beta(\lambda)
:=\left(\frac{p e^{\lambda p}}
              {1-\beta e^{\lambda p}}\right)^2\\
&\le(1-\lambda)^{-2},
\qquad 0\le\lambda<1 .
\end{aligned}
\tag{CGE24}
\]
分母为正，因为 \(\lambda p<-\log\beta\)。最后一个不等式是
\(e^{-\lambda p}-\beta\ge1-\lambda p-(1-p)=p(1-\lambda)\)。
注意 CGE24 控制固定 \(\beta\) 的极限值；它没有从极限反推所有有限 \(N,\beta\) 的共同指数界。

所有固定正阶矩也收敛到 \(p(G_1+G_2)\) 的对应矩。特别是
\[
\lim_{N\to\infty}E_{\Pi_0^{N,\beta}}W^3
=8+14\beta+2\beta^2 .
\tag{CGE25}
\]
为核对该常数，\(EG=p^{-1}\)、\(EG^2=(1+\beta)p^{-2}\)、
\(EG^3=(1+4\beta+\beta^2)p^{-3}\)，所以
\(p^3 E(G_1+G_2)^3=
2(1+4\beta+\beta^2)+6(1+\beta)\)。
这是原 \(\Pi_0\) 的三阶质量矩，而非只在比较乘积法下的计算。

## 7. 一个充分源比发散、原质量仍有指数支付的家族

### 7.1 先于样本选定的有限维数

令 \(\beta_m=1-1/m\)，\(m=2,3,\ldots\)。对每个固定的 \(m\)，前节以 \(\beta=\beta_m\) 适用。确定性选择严格递增的有限 \(N_m\ge3\)，使在对应的原 canonical 实例中同时有
\[
\begin{gathered}
\left\|\mathcal L_{\Pi_0^{N_m,\beta_m}}(|C|,|D|)
     -\operatorname{Geom}_+(1/m)^{\otimes2}\right\|_{\rm TV}
 <\frac1m,\\
|\chi_{N_m}(\beta_m)-m|<\frac1m,\\
\left|E_{\Pi_0^{N_m,\beta_m}}e^{W/2}
               -F_{\beta_m}(1/2)\right|<\frac1m,\\
\mathfrak R_{N_m,\beta_m}\ge62m.
\end{gathered}
\tag{CGE26}
\]
这些要求可同时满足：前三条分别由 CGE23、CGE8、CGE24 给出固定参数的最终区间，最后一条由 CGE16–17 的
\(\mathfrak R_{N,\beta_m}\to124m\) 给出。取这些最终阈值的最大值，再要求 \(N_m>N_{m-1}\) 即可。也可在满足这些有限实例性质的整数中取最小者；没有根据 current 样本、\(C,D\)、观察输出或未来事件选维数。

此处只使用确定性的对角选取。未声称任何具体 \(N_m\) 增长率，未把固定 \(\beta\) 证明当成对 \(\beta\uparrow1\) 已一致的误差估计。每个所选模型仍严格满足原 \(qF=w=1\)、\(\rho=1\)，没有小参数重缩放原 \(q\)。

### 7.2 实际 Gamma 极限及统一指数支付

令 \(G_m,G'_m\) 为独立 \(\operatorname{Geom}_+(1/m)\)。对 \(x\ge0\)，
\[
P(G_m/m>x)=(1-1/m)^{\lfloor mx\rfloor}\longrightarrow e^{-x}.
\]
故 \(G_m/m\) 与 \(G'_m/m\) 联合趋于两个独立 rate-one exponential；卷积密度为 \(xe^{-x}1_{\{x\ge0\}}\)。CGE26 第一条使原两大小法与这对 geometric 的 TV 误差趋零，第二条给 \(\chi_{N_m}/m\to1\)，因此
\[
W_m:=\frac{|C|+|D|}{\chi_{N_m}(\beta_m)}
 \xrightarrow[\Pi_0^{N_m,\beta_m}]{\rm law}
 \operatorname{Gamma}(2,1).
\tag{CGE27}
\]
共同物理根和全部重复对角一直保留；它们在有限 \(N_m\) 的 Gram 密度中存在，不是先将两个分量改成无交集对象再取极限。

由 CGE24 的 \(F_{\beta_m}(1/2)\le4\) 和 CGE26 的实际期望条件，
\[
\begin{gathered}
\sup_{m\ge2}E_{\Pi_0^{N_m,\beta_m}}e^{W_m/2}\le5,\qquad
E_{\Pi_0^{N_m,\beta_m}}e^{W_m/2}\longrightarrow4,\\
E_{\Pi_0^{N_m,\beta_m}}W_m^r
 \longrightarrow\Gamma(r+2)\quad(r>0\text{ 固定}),\\
E_{\Pi_0^{N_m,\beta_m}}W_m^3\longrightarrow24,\qquad
\mathfrak R_{N_m,\beta_m}\ge62m\longrightarrow\infty .
\end{gathered}
\tag{CGE28}
\]
界 \(5\) 是方便的显式常数，未主张最优。第二个指数矩结论直接使用 CGE26 中比“有界”更强的期望接近条件，以及
\(F_{\beta_m}(1/2)\to4\)；没有仅由同一参数的有界指数矩和弱收敛推它。所有正阶多项式矩的 UI 则由第一个界真实支付，再结合 CGE27 得到 Gamma 积分
\(\int_0^\infty x^{r+1}e^{-x}\,dx=\Gamma(r+2)\)。

对于实际平方质量尾，当实数 \(L\ge4\) 时，\(x^2e^{-x/2}\) 在 \(x\ge L\) 递减。因此同一原家族满足
\[
\sup_{m\ge2}
 E_{\Pi_0^{N_m,\beta_m}}
 [W_m^2\,1_{\{W_m>L\}}]
 \le5L^2e^{-L/2}\longrightarrow0 .
\tag{CGE29}
\]
这也支付每一侧 \(S_C^2,S_D^2\) 的 UI。旧 HM/DC 已有的一二矩结论及各自明示输入保持原范围，不被重报为新成果；这里的新量是原密度下的显式正参数指数支付、全部固定矩的实际极限及保持旧充分费用发散的同一有限适配家族。

## 8. 结论的边界与留下的问题

CGE18–20 是全有限 CW 的严格可用约化；CGE22 是带显示适用条件的有限指数费用。CGE23–25 是固定 \(0<\beta<1\)、\(N\to\infty\) 的定理。CGE26–29 是从这些已支付结果确定性选择的一条近临界 family，而不是所有 \(N,\beta\) 同时的一致结果。

这个 family 表明：GMR 的 Hilbert 范数充分接口可能损失足够多信息，使 \(\mathfrak R\) 发散，即使真正的一次 Gram 权下质量平方尾和正参数指数矩均已付。原 \(\Pi_0\) 的正根对角在 CGE16–17 中提供准确比较，后续再用完整 current 总整数计数的原分母比支付其余密度。因而不能把旧充分费用的反例再表述成原 \(\Pi_0\) 三阶矩或 UI 的反例。

仍未解决的是一般有限适配模型的原 \(\Pi_0\) 三阶质量与平方 UI、全部 finite CW 参数的联合一致指数支付，以及把这些质量界转成一般正时间 actual Gram \(L(t)\) 所需的其它张量费用。旧 KH/GMR 已记录分量质量本身不足以支付某些逐 pair 后验费用；本稿没有改变该区分。

本稿也不从 CGE24/28 推出所选 family 在 \(\lambda>1/2\) 上的指数 UI；更没有证明 \(\lambda=1\) 为这个 Gram 问题的最佳阈值。旧 WPT 的路径根分量阈值属于不同的原根质量法。本稿不重复该反例，也不把 WPT 的边界迁移到当前 \(\Pi_0\)。

从场论目标看，这是一个有限适配模型中排除错误反例机制的严格比较：一个充分矩阵费用的失控不能单独否定真实 Gram 质量的尾控制。它不提供固定三维原 Gaussian 源模型的统一费用、不提供正第四振幅、不假定 CFT 或临界指数，也没有补上原非 Gaussian 共形缩放极限仍开放的步骤。


## 9. 来源、实际形成和审查边界

### 9.1 本稿的直接数学输入

唯一运算前提是已闭合 GMR 中的原有限律与响应恒等式（GMR3–13）、CW 有序重复标签计算及固定参数正项 spin-sum 控制（GMR23–28）。本作者是 GMR 的实际数学作者，曾全文形成并自读其主稿／冻结表；随后实际全文读 root 的指定非作者、非盲完整审票全部 284 LF，另写并全文自读真实作者接收全部 81 LF。root 已完成该接收的采用阅读。故本稿采用的是已经闭合的 GMR 范围，未把其主稿保存的历史“等待审查”句当作当前未接收状态。

| GMR 直接冻结对象 | bytes / LF | SHA256 | Git blob |
|---|---:|---|---|
| original-gram-mass-transfer-and-source-ratio.md | 24,101 / 371 | 7cca44f2d04f41cdefb1d3133806b16c6c10228eeb9381c32a81225e616aff7e | 6006694882a25fe14d5e4143d47b60e77251f276 |
| original-gram-mass-transfer-and-source-ratio-author-freeze.json | 18,660 / 339 | b71158d05ba3e57d3811290ff9b1c27705d0a12c0f75cbfa3bb31a4683439a4f | bfdddba3e47adf2f25dddfeeb1384be9b5d923f7 |
| original-gram-mass-transfer-and-source-ratio-review.md | 19,617 / 284 | ae3cb85eb53adfcdfb2fbce813851305787bcbcd9e4fd7a655fb367df1124e30 | 6c9b903ba4eeb867b60e7527fcd7fc85bc71b346 |
| original-gram-mass-transfer-and-source-ratio-acceptance.md | 8,678 / 81 | 0d048109550e12bd078910dc9d5a029ef66d9cb099177d0b9188729e6cf6f613 | 3d25d12f4d2badbeaca37f856d0691d195be9882 |

本次 CW 续作另实际回读 GMR 主稿 1–190、200–334 的直接范围，并再次回读 1–150；不把这些部分回读写成一次新的 371 LF 全文阅读。GMR26–28 所需的正项配对控制已在本稿 §3.2 重建；GMR 的 ALB/RP/QFM 祖先只按原闭合采用范围继承，不声称本次重新全文审过全部祖先。本文出现 \(\mathfrak R=124\chi/\sqrt D\) 是记录原充分接口，而本稿新的正向证明没有调用一般 CJN、HM 高阶场单调性或五内边扩展。

### 9.2 先行信用与实际查重范围

| 旧来源或记录 | 实际阅读／采用范围 | 与本稿的关系 |
|---|---|---|
| gram-mass-reference-curie-weiss-colored-gap.md（GCV，/root/selected_spin_route，3.3.3） | GMR 形成期已全文读 236 LF；本次仅回读 1–35、77–115。准确身份另绑定在本稿冻结表。 | 保留旧 CW spin 方法及另一实际 colored-FK 法的障碍信用。该文的 colored 法、近临界随机图结果与其外部祖先没有被迁移成当前 \(\Pi_0\) 的前提。 |
| gram-next-bounded-dedup-note.md | 旧阶段已全文读 199 LF；本次只是相关行导航。 | 保留 GM/HM/DC 已有原 \(\Pi_0\) 一二矩及各自明示输入，不把其结论重算为本稿新成果。它是限定查重记录，不是一张额外独审票。 |
| batch24-work-title-inventory.json | 仅固定 604f48fa9ea582e9ca6f7bfa635d894f74d118e9 的标题／blob 导航，相关检索；不是其列出正文的阅读。 | 未凭标题认定其它单元没有相同结论，也未采用未打开的正文。没有宣称全局首次。 |
| weighted-current-path-threshold.md（WPT） | 本作者旧稿，此前已完整形成／自读并闭合；本次只核身份，没有重新正文阅读。 | 旧路径根质量的 Exp(1) 阈值与当前 CW 一次 Gram 加权的 Gamma(2,1) 极限分开记录，不扩张旧票。 |
| gram-mass-reference-kernel-obstruction.md（KH） | GMR 形成期已全文读 319 LF；本次只作相关行导航。 | 质量 cutoff 不自动支付某些逐 pair 后验核的既有障碍继续有效；本稿不把质量界写成一般正时间 \(L(t)\) 的结论。 |

root 曾在较早任务中提供另一旧文献线索 current-certificate-exponential-tail-and-density-cost.md（MCE，3.3.3，固定 ref 604f48fa9ea582e9ca6f7bfa635d894f74d118e9、blob a9f7d7894a63cdb9e1a93a2b29c556be119ec767），明确其法与被控量不同。本作者此次没有打开或采用该正文；CGE4–6 的原 total-count 恒等式在本稿从 factorial 权及原根分母直接推得。该线索的存在如实记录，但未据此冒称 MCE 的阅读、审查或定理迁移。

### 9.3 新形成身份与待审状态

本稿 CGE1–29 与全部未编号新证明由 /root/source_split_review 独立形成。root 只给目标范围和已审 CW 家族的方向，在冻结前仅接收 checkpoint 的身份和限定摘要，未阅读其数学正文，也没有提供新公式、推导或修补。旧 GMR、QTM、QFM 与 WPT 的作者身份如实保留；这些依赖／历史关系不被包装成与整个证明链毫无关系的研究者。

先形成的 curie-weiss-original-gram-mass-checkpoint.md 是 11,250 B / 229 LF，SHA256 bf8da9afebadff3cad0df31229dd64929e39d9da50b51a902a4ed20ad5247e3d、Git blob d5b2a9003a747fb85bbee94d0da4419cc57e9f19；它已由本人全文回读，之后保持该身份。它只是形成 checkpoint，零独审票，不与正式主稿一起重复计数。未证明的补图 susceptibility 随点数凸性尝试没有作为本稿前提；实际采用的是 CGE5、CGE16 和 CGE21 的直接支付。

同队另一个代理只与本作者互报了各自研究主题、已读旧来源与避免重叠的范围；没有参与此稿形成，也没有开放其尚未冻结的新稿给本作者。本稿没有运行模拟、数值矩检验或数学程序；仅使用 uv run --no-project python 处理文本身份、字节数和冻结 JSON 等行政事项。

本稿需要一张新指定的非作者、非盲完整审查，覆盖 CGE1–29、全部未编号论证、真实原 law／分母／源和观察范围、固定温度与对角选择的 UI、来源阅读和冻结表。当前为作者自读后的候选，尚无这张新票，不能将 GMR、NSM 或其它旧审票累计为 CGE 的审查。实际非作者审票交付后，由本作者本人全文阅读并另写真实接收；不得仅凭摘要签收。



