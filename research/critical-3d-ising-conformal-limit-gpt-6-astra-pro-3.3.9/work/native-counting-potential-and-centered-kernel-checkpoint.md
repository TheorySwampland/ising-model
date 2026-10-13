# 原 native Gaussian 计数势与同记录中心化核：一项有限支付及保留余项

2026-10-13 UTC。唯一数学作者 /root/overlap_subdivision_review；Ising 3.3.9。NGP-author-v1。此件在 NIP 冻结之后独立形成，NIP 最终整票到达时先完成本人实际接收，再恢复研究。当前 0 张 NGP 独立审票，未来审者尚未指定，parent 尚未采用本件。全部旧稿及 76 LF 形成 checkpoint 保持原字节。

**本件证明了整个原 native law 下的归一化计数电荷的一阶势一致界。** 它覆盖任意原事件所贡献的平均电荷，并支付同记录完整核能量中由该平均电荷给出的确定项。完整能量减去这个已付项后，仍有同一原记录的非负中心化方差；该方差没有得到一致上界。因此本件没有改善 NOM 的原短程总均值费用，没有支付 NKA19 的整个近窗，没有证明原正第四振幅。下面把新的一阶界、经典分解及未付二阶量分别完整写出。

## 1. 原合同与所用旧接口

题定最近邻三维临界零场自由态记为 \(\mu_c\)，其原相关为 \(G_c(x-y)=E_{\mu_c}\sigma_x\sigma_y\)。所有边保持原 \(\beta_c\)。固定
\[
\begin{gathered}
w_R(x)=e^{-|x|_2^2/(2R^2)},\quad F_R=G_c*w_R,\quad
\lambda_R=F_R(0),\quad V_R=w_R^{\mathsf T}G_cw_R,\\
\mathcal B_R=\sum_z e^{-|z|_2^2/(4R^2)}G_c(z)^2,\qquad
n_R=b_0\lambda_R/\mathcal B_R .
\end{gathered}
\tag{NGP1}
\]
\(R\) 遍历全部充分大实数，并取 \(R\ge2\)。没有另乘源幅度、删除 Gaussian 尾或改选临界归一化。旧 NMT9 / NSR21 的确定性输入是 \(0\le G_c\le1\)、\(G_c(0)=1\)、\(F_R\le\lambda_R\)、\(V_R\asymp R^3\lambda_R\)。\(G_c\) 是平移不变的正半定核，\(\lambda_R\ge1\)。本件只在这些已采用接口有效的同一实尺度范围工作，不引入指定临界幂。

原 \(Q_R\) 先按有序物理 prior \(w_R(a)w_R(b)G_c(a-b)/V_R\) 抽 \(a,b\)，再抽一条原 sourced integer current，保留完整 marked odd-edge record
\[
\omega=(a,b,S,\xi),\qquad
N=|S|\ge1,\quad M=|\xi|,\qquad
\mu_\omega(x)=\frac{\mathbf1_{\{x\in S\}}}{N}.
\tag{NGP2}
\]
\(\mu_\omega\) 是原记录的概率电荷函数，不是新的物理 marks 法。重复 marks 保留；空 odd 图使用 marked singleton，非空 even 根分量仍完整保留。这个实验没有额外 vacuum、没有 size bias、没有另外抽选一个分量。

沿用旧 NE4 / NKA2 的同一事件与同一核：
\[
\begin{gathered}
\mathcal A_R=\{S\subset Q_{M_0R},\ \sum_{x\in S}w_R(x)>n_R\},
\qquad Q_R(\mathcal A_R)\ge\eta_0>0,\\
D_R(S)=\frac{R^3}{\lambda_R}
 \sum_{x,y}\mu_\omega(x)\mu_\omega(y)
       G_c(x-y)\mathbf1_{\{|x-y|_\infty<R\}},\qquad
\Theta_R(E)=E_{Q_R}[\mathbf1_E D_R].
\end{gathered}
\tag{NGP3}
\]
\(Q_s=\{|x|_\infty\le s\}\)。所有求和有序，全部 onsite \(x=y\) 保留；原分母始终为同一 \(N^2\)。以下 \(E\) 可以是任意原记录的可测事件，包括 \(\mathcal A_R\) 或 NIP 的原剩余事件与它的交集；不会用事件名称改变 law。

## 2. 原完整记录的 Gaussian 平移条件法

使用旧闭合 NKA5、7、9 的实际无限完整记录式：
\[
Q_R(a,b,S,\xi)=\frac{w_R(a)w_R(b)}{V_R}\,
                 \tau_c^{M}d_c(S),\qquad \tau_c=\tanh\beta_c,
\tag{NGP4}
\]
对兼容的有限记录成立。这里
\[
d_c(S)=(\cosh\beta_c)^{|\mathcal I(S)|}
 E_{\mu_c}\exp\!\left[-\beta_c
       \sum_{xy\in\mathcal I(S)}\sigma_x\sigma_y\right]>0
\]
是有限局部 spin observable，\(\mathcal I(S)\) 为至少一端在 \(S\) 的所有原格边。它平移不变。其存在及 NGP4 先由固定 \(R\) 的实际 finite-free complete-record TV 通过取得，不能解释为两个无限 partition functions 的商。

以真实第一 mark 为锚定义
\[
\sigma=(h,T,\zeta)=(b-a,S-a,\xi-a).
\tag{NGP5}
\]
这里只在本节用 \(\sigma\) 表示 marked shape，与上一节 spin 随机变量的记号按下标和语境区分。可取的有限 marked shapes 是可数的；\(0,h\in T\)，\(\zeta\) 具有原兼容奇边界。每个原记录唯一对应一对 \((a,\sigma)\)。即使 \(h=0\) 或图有平移/反射对称，也没有额外 multiplicity：锚是记录中原已保留的第一 mark。

固定一个有正概率的 \(\sigma=(h,T,\zeta)\)。NGP4 中除 \(w_R(a)w_R(a+h)\) 外的系数仅依赖 \(\sigma\)，且为正。因此条件概率精确为
\[
Q_R(a=z\mid\sigma)=
 \frac{w_R(z)w_R(z+h)}{\sum_x w_R(x)w_R(x+h)}
 =
 \frac{e^{-|z+h/2|_2^2/R^2}}
      {\sum_xe^{-|x+h/2|_2^2/R^2}} .
\tag{NGP6}
\]
完整平方产生的 \(e^{-|h|_2^2/(4R^2)}\) 在此条件商内取消，没有从未条件化的 shape 权重中删除它。分母有限且正。没有在有自由边界的有限盒内声称平移不变的 NGP6。

唯一写 \(h/2=m+s\)，其中 \(m\in\mathbb Z^3\)、\(s\in\{0,1/2\}^3\)。定义
\[
Z_R(s)=\sum_z e^{-|z+s|_2^2/R^2},\qquad
g_{R,s}(z)=\frac{e^{-|z+s|_2^2/R^2}}{Z_R(s)} .
\tag{NGP7}
\]
NGP6 及 \(S=a+T\) 给
\[
E_{Q_R}[\mu_\omega(x)\mid\sigma]
 =\frac1{|T|}\sum_{v\in T}g_{R,s}(x-v+m).
\tag{NGP8}
\]
所以无条件均值 \(q_R(x)=E_{Q_R}\mu_\omega(x)\) 是这八类 lattice Gaussian 的整数平移的概率混合。先混合 \(v\in T\)，再按原 shape law 混合，两个混合的总质量均为一。没有把 shape 按 \(N\) 或 \(N^2\) 加权，也没有用物理根边际替代 counting 根边际。

## 3. 一阶计数势的明确一致支付

对实 \(R\ge2\)，在立方体 \(|z|_\infty\le R/2\) 中至少有 \(R^3/8\) 个格点，且 \(|z+s|_2^2/R^2\le27/16\)。又由逐坐标平方不等式，
\[
Z_R(s)\ge e^{-27/16}R^3/8,\qquad
|z+s|_2^2\ge |z|_2^2/2-|s|_2^2,\qquad
|s|_2^2/R^2\le3/16 .
\]
因此可以固定
\[
C_G=8e^{15/8},\qquad
0\le g_{R,s}(z)\le C_G R^{-3}w_R(z),\qquad
\sup_zg_{R,s}(z)\le C_G R^{-3}.
\tag{NGP9}
\]
格点下界对非整数 \(R\) 一样成立；所用计数只是每坐标 \(2\lfloor R/2\rfloor+1\ge R/2\)，不依赖整数尺度子列。

因为 \(G_c\ge0\) 且 \(F_R\le\lambda_R\)，
\[
\sup_x (G_c*g_{R,s})(x)
 \le C_G R^{-3}\sup_xF_R(x)
 \le C_G\lambda_R/R^3 .
\]
整数平移不改变这个上界。对 NGP8 的概率混合使用非负 Tonelli，得到本件的原律一阶结论：
\[
\boxed{\quad
\sum_xq_R(x)=1,\qquad
\sup_xq_R(x)\le C_G/R^3,\qquad
\sup_x E_{Q_R}\!\left[\frac1N\sum_{y\in S}G_c(x-y)\right]
 =\sup_x(G_cq_R)(x)\le C_G\lambda_R/R^3 .
\quad}
\tag{NGP10}
\]
其中 \(x\) 是确定测试点；定理没有许可将 \(x\) 换成由同一 \(S\) 决定的随机点。这个限制决定了后面仍需保留二阶量。

## 4. 任意原事件的平均电荷与独立交叉量

对原可测 \(E\)，令
\[
p_E=Q_R(E),\qquad
q_E(x)=E_{Q_R}[\mathbf1_E\mu_\omega(x)] .
\tag{NGP11}
\]
逐点 \(0\le q_E\le q_R\)，且 \(\sum_xq_E(x)=p_E\)。即使 \(E\) 破坏所有平移对称，也由这个逐点比较及 NGP10 得
\[
\sup_x(G_cq_E)(x)\le C_G\lambda_R/R^3,\qquad
q_E^{\mathsf T}G_cq_E\le C_Gp_E\lambda_R/R^3 .
\tag{NGP12}
\]
没有声称条件于 \(E\) 后仍有 NGP6 的 Gaussian translation law。

作为用途边界的明确比较，对两个独立原记录 \(\omega,\omega'\sim Q_R\) 和各自原事件 \(E,F\)，
\[
E\!\left[\mathbf1_E(\omega)\mathbf1_F(\omega')
 \sum_{x,y}\frac{\mathbf1_{\{x\in S\}}\mathbf1_{\{y\in S'\}}}
 {NN'}G_c(x-y)\right]
 =q_E^{\mathsf T}G_cq_F
 \le C_G\min(p_E,p_F)\lambda_R/R^3 .
\tag{NGP13}
\]
等式由独立性与 Tonelli，两个上界分别用 \(\sup G_cq_E\) 或 \(\sup G_cq_F\)。点对仍有序，包含 \(x=y\)。分母是两个独立样本的 \(NN'\)，故 NGP13 不是原同记录 \(N^{-2}\) 的支付。

## 5. 同一原记录的已付平均项和未付中心化方差

设 \(p_E>0\)，定义确定概率电荷 \(m_E=q_E/p_E\)。它由原临界 \(Q_R,E\) 定义；这里并未将后面的实际期望改成另一个抽样 law。对 \(\ell^1\) 系数 \(v\)，记
\(\|v\|_{G_c}^2=\sum_{x,y}v_xG_c(x-y)v_y\)。
这是非负二次型：可在独立的一份原 spin \(L^2(\mu_c)\) 中解释为 \(\|\sum_xv_x\sigma_x\|_2^2\)。绝对收敛来自 \(G_c\le1\)；\(\ell^1\) 尾在 \(L^2\) 中趋零，无须一个有界的无限维 \(G_c\) 算子。

令
\[
b_R(E)=\frac{R^3}{\lambda_R}p_E\|m_E\|_{G_c}^2,\qquad
\mathcal V_R(E)=\frac{R^3}{\lambda_R}
 E_{Q_R}\!\left[
 \mathbf1_E\,\frac{\|\mathbf1_S-Nm_E\|_{G_c}^2}{N^2}\right].
\tag{NGP14}
\]
\(\mu_\omega-m_E=(\mathbf1_S-Nm_E)/N\)，原随机 \(N^{-2}\) 没有被均值替代。Hilbert 空间的均值—方差恒等式给
\[
\frac{R^3}{\lambda_R}
 E_{Q_R}[\mathbf1_E\|\mu_\omega\|_{G_c}^2]
 =b_R(E)+\mathcal V_R(E),\qquad
0\le b_R(E)\le C_G,\quad \mathcal V_R(E)\ge0 .
\tag{NGP15}
\]
交叉项为零，因为 \(E[\mathbf1_E(\mu_\omega-m_E)]=0\)。上界用 NGP12：
\(b_R(E)=R^3q_E^{\mathsf T}G_cq_E/(\lambda_Rp_E)\le C_G\)。
因此它是**原未重归一化事件均值**中的一致常数；条件均值 \(R^3\|m_E\|_{G_c}^2/\lambda_R\) 只能在这里得 \(C_G/p_E\)。不省掉这个区别。

若需逐坐标展示同一记录关系，定义
\[
\begin{gathered}
\Gamma_E(x,y)
 =E[\mathbf1_E\mu_\omega(x)\mu_\omega(y)]
       -p_Em_E(x)m_E(y),\\
\Gamma_E\succeq0,\qquad
\sum_y\Gamma_E(x,y)=0,\qquad
\sum_{x,y}|\Gamma_E(x,y)|\le2p_E,\qquad
\mathcal V_R(E)=\frac{R^3}{\lambda_R}\sum_{x,y}G_c(x-y)\Gamma_E(x,y).
\end{gathered}
\tag{NGP16}
\]
正半定性指每个有限测试向量的二次型，由
\(E[\mathbf1_E(\mu_\omega-m_E)(\mu_\omega-m_E)^{\mathsf T}]\) 得到；它不表示每个 \(\Gamma_E(x,y)\) 都非负。行和为零用每条概率电荷总质量一；绝对和的界来自两项非负矩阵各有总质量 \(p_E\)。所有相应交换因此有绝对收敛依据。

特别地，原 onsite 项精确为
\[
E[\mathbf1_E D_R^{\rm on}]
 =\frac{R^3}{\lambda_R}E[\mathbf1_E/N]
 =\frac{R^3}{\lambda_R}
   \left(p_E\sum_xm_E(x)^2+\sum_x\Gamma_E(x,x)\right).
\tag{NGP17}
\]
它没有被删去或变成另一个源。以上中心化是分析用的有符号系数，不是向原 physical experiment 加一个 signed source。\(p_E=0\) 时所有事件贡献定义为零，后述公式按此退化约定理解。

## 6. 旧远距支付与原硬截断核的准确关系

使用 NBS5 的旧 MMS 比较，正确原文定位是 Aizenman–Duminil-Copin，arXiv:1912.07973v4，§5.1 / Proposition 5.1 / (5.4)：
\(|y|_\infty\ge3|x|_\infty\Rightarrow G_c(x)\ge G_c(y)\)。
这条三维应用与旧 NE 的远距约化保持先行归属，不算 NGP 的新空间比较定理。

若 \(|z|_\infty\ge R\)，每个 \(x\in Q_{\lfloor R/3\rfloor}\) 都满足 MMS 前提，且 \(w_R(x)\ge e^{-1/6}\)。该盒至少有 \(R^3/27\) 个点，因此
\[
G_c(z)\le C_M\lambda_R/R^3\quad(|z|_\infty\ge R),
\qquad C_M=27e^{1/6}.
\tag{NGP18}
\]
这里直接用
\(\lambda_R\ge e^{-1/6}|Q_{\lfloor R/3\rfloor}|G_c(z)\)。
格点计数 \(2\lfloor R/3\rfloor+1\ge R/3\) 对全部实 \(R\ge2\) 有效。此处不需要新滑动幂律，也不需要 \(S\) 局域于 \(\mathcal A_R\) 的盒内。

令
\[
t_R(E)=\frac{R^3}{\lambda_R}
 E_{Q_R}\!\left[\mathbf1_E
 \sum_{|x-y|_\infty\ge R}\mu_\omega(x)\mu_\omega(y)G_c(x-y)\right].
\]
由 \(\sum\mu_\omega=1\)，\(0\le t_R(E)\le C_Mp_E\)。NGP15 因而精确给
\[
\boxed{\quad
\Theta_R(E)=\mathcal V_R(E)+b_R(E)-t_R(E),\qquad
\mathcal V_R(E)-C_Mp_E\le\Theta_R(E)\le\mathcal V_R(E)+C_G .
\quad}
\tag{NGP19}
\]
在 \(E=\mathcal A_R\) 上，原 NE7 的一致均值等价于 \(\sup_R\mathcal V_R(\mathcal A_R)<\infty\)。**这个等价关系本身不计作新增支付。** 本件已付的是 NGP10、12、15 的一阶/平均项；没有给 \(\mathcal V_R\) 一致上界。对 NIP 保留非消失概率的原剩余事件，同样只有这个明确范围，不能把 NIP 稀有已付分支移作它的预算。

## 7. 原完整 RN、同一个中心化量及仍未付的近窗

为完整保留原核平均的辅助法合同，设 \(p_E>0\)，始终固定由原临界 law 定义的 \(m_E\)。用旧 NKA4、9：
\(\tau_u=e^{-u}\tau_c\)、\(\beta(u)=\operatorname{arctanh}\tau_u\)，\(Q_{R,u}\) 的物理 prior 使用自己的 \(G_u,V_{R,u}\)，完整有限局部因子
\(\kappa_u(S)=d_c(S)/d_{\beta(u)}(S)\)。对每个固定 \(u>0\)，
\[
\frac{dQ_R}{dQ_{R,u}}(a,b,S,\xi)
 =\frac{V_{R,u}}{V_R}e^{uM}\kappa_u(S).
\tag{NGP20}
\]
原 \(m_E,E,G_c,w_R,\lambda_R\) 不随 \(u\) 重定义；\(E\) 作为同一个记录事件在辅助 law 下评价。

记 \(Z_E(S)=\|\mathbf1_S-Nm_E\|_{G_c}^2\)。由正半定性及 \(\|\mu_\omega-m_E\|_1\le2\)，\(0\le Z_E(S)\le4N^2\)。对 \(N^{-2}=9\int_0^\infty u e^{-3uN}\,du\) 使用完整 NGP20，得到
\[
\mathcal V_R(E)=\frac{9R^3}{\lambda_RV_R}
 \int_0^\infty u V_{R,u}
 E_{Q_{R,u}}\!\left[
 \mathbf1_E Z_E(S)e^{-u(3N-M)}\kappa_u(S)\right]\,du .
\tag{NGP21}
\]
被积函数非负；记录空间可数，旧 NKA 的逐点有限记录通过给 \(u\)-可测性，Tonelli 因而合法。左侧至多 \(4R^3/\lambda_R\)，固定 \(R\) 的积分有限。没有丢 \(\kappa\)、变成辅助临界核、改变 physical marks，或把 \(N\) 换成其均值。

若 \(E\subseteq\mathcal A_R\)，对任意固定 \(\nu>0\) 取旧窗口
\[
U_R^{(\nu)}=\frac{(\nu+4)\log R}{3n_R}\longrightarrow0 .
\]
趋零只继承旧 NKA13–14 的 \(n_R\ge c\sqrt R\)。把 NGP21 限到 \([U,\infty)\) 并逐 \(u\) 返回原 \(Q_R\)，精确尾项为
\[
\frac{R^3}{\lambda_R}
 E_{Q_R}\!\left[
 \mathbf1_E\|\mu_\omega-m_E\|_{G_c}^2
       (1+3UN)e^{-3UN}\right]
 \le \frac{4p_ER^3}{\lambda_R}
       (1+3Un_R)e^{-3Un_R}.
\tag{NGP22}
\]
使用 \(N>n_R\) 和 \((1+x)e^{-x}\) 在 \(x\ge0\) 递减。代入 \(U_R^{(\nu)}\)、\(\lambda_R\ge1\)，尾为 \(O_\nu(R^{-\nu})\)。这只是旧 NKA 尾机制对一个明确非负分子的应用，不当作又一次完整近窗支付。

近窗 \(0<u<U_R^{(\nu)}\) 中同一 \(Z_E(S),N,M,\kappa_u(S)\) 和临界 kernel 的实际联合均值仍未控制。NGP10 的确定测试点界不对这个随机、同记录并带完整密度的被积量给免费上界。本件既没有得到更小的原 \(\Theta_R\) 费用，也没有反证将来可能得到它。

## 8. finite-first、同一样本与原题范围

全部新概率式先在已存在的原完整记录概率空间上写。固定实 \(R\)，原有限自由盒 law \(Q_{R,H}\) 先经旧完整记录 TV 收敛到 \(Q_R\)；这以后才用无限自由态的平移不变性取得 NGP6。不要求某个有限盒有 NGP6，不先令 \(R\to\infty\)。

这个顺序也控制所需均值通过。把有限记录嵌入同一个可数空间，\(\mu_\omega\) 总质量一，故
\(\|E_{Q_{R,H}}\mathbf1_E\mu_\omega-q_E\|_1\le2\,d_{\rm TV}(Q_{R,H},Q_R)\)。
完整或截断的归一化二次型均在 \([0,1]\)，因此对应原均值在固定 \(R\) 直接通过；没有新增 \(N\) 的一致矩或删掉 onsite。当 \(p_E>0\)，条件平均电荷也在 \(\ell^1\) 中收敛。有限盒中的测试核、事件阈值及归一化仍按已固定的原无限临界合同评价。

辅助 law 则按旧 NKA 在每个固定 \(R,u>0\) 先完成自己的 finite-free passage，之后在可数记录空间上作非负积分，最后才考虑所有实 \(R\to\infty\)。不交换未证明的 \(H,u,R\) 联合极限，也没有构造无限 \(\Pi_0\) 或转移某个 source-plus-vacuum susceptibility row。

Gaussian 平移平均能平滑计数电荷的均值，但固定形状的同记录 \(G_c\)-能量本身平移不变。这就是当前证明到 NGP10 后不能把确定测试点换成同一 \(S\) 内随机点的具体原因；这里没有给一般不可能性或一个新的静态充分费用反例。旧 NCP 的 counting marks/physical marks 联合法区分继续成立。

原 NE7、NKA19、一般分离 marks 的原总均值、非消失概率的原宏观响应和正规范化第四振幅仍 OPEN。即使日后支付 NE7，也只经旧 NE 容量桥梁推进当前完整正 Gaussian 探针的第四振幅。input/problem.md 仍要求固定纯幂归一化、全部实网格、全部实 Schwartz 混合矩、非 Gaussian、OS/cluster 与完整有限像 Möbius/SCT；本件不缩减这个题面。

## 9. 先行归属、实际读深与形成顺序

NGP4 和 finite-first 原法来自已闭合 NKA，确定性源势来自旧 NMT9 / NSR21，MMS 与远距约化归旧 NBS / NE。完成平方、条件概率消去平移不变系数、Hilbert 均值—方差恒等式、Tonelli 与 Laplace 积分均是经典方法。有限新增组合是对原完整 native 记录直接作 Gaussian 平移分解，得到 counting 电荷的整个原 law 一阶势支付，并把同一样本原能量的已付项和仍未付项准确隔开；不作全库或全球首创声称。

本作者是 NKA、NE、NMT、NSM、NCP、NOM、NIP 等旧 native 文稿的实际作者，也曾是其他 Gram 路线稿的指定非作者审者。旧角色不增加本 NGP 的票。Root 只给原总均值目标、独立形成范围和公开来源导航；在本稿冻结前只收到了 76 LF 节点的路径、身份与定性已付/未付状态，未收到正文公式、未提供推导或修补。没有向潜在审者发送 forming 证明、没有预选审者，没有打开别人的形成中稿。

NIP 最终整票到达时，本人先核并全文读 128 LF 最终 review 和 219 LF delivery，逐项实际接受，再写并全文自读 81 LF acceptance；00:47:42.073428 UTC 对 94 路径末守卫后正式交付。这条接收只闭合原 NIP 一票，不是 NGP 新票。之后继续本独立形成。76 LF checkpoint 在 00:59:48.091310 UTC 守卫后只交元身份，保持原字节；本稿另命名，不回填或修改旧历史。后来收到 NIP root-adoption 元身份，本段没有新读该采用正文，也不把它列成数学前提。

| 固定来源 | 本形成段实际阅读与用途 |
|---|---|
| NKA-v2，Git bf702e69f0b7d4ea26a3446945ce555c4b6c69cb | 新读 1–234、301–340 /340 LF；1–175 曾完整返回并再次回读，174–234、301–340 分别完整返回。中间 235–300 本段未新全文读。直接用完整记录、局部因子、RN、原尾窗及限序；旧最终整票/实际接受是本作者的已闭合历史，本段不抄成新全文读。 |
| NMT，Git 5ad7e458f64370f09736db1a2f332cbbea56b368 | 新读 105–139 /596 LF，NMT9 源势及旧确定性接口；另有有限关键词返回。旧作者全文和已接收旧票保持历史，不增本段读深。 |
| NBS main，Git 1c8daa0310d0975e3e34ff39c5711f098faf5790 | 新读 75–147 /322 LF，采用旧 NBS5 MMS。其 final review 新读 120–145 /402 LF，actual acceptance 新读 25–59 /124 LF；正确 locator 明确为 §5.1 / Proposition 5.1 / (5.4)。本段没有重新取得外部整篇论文，也没有新全读 NBS freeze 或 delivery。 |
| 旧 NE，Git 75d39f5daf4901c0fd90d7eeca48bb3f86bc4605 | 新读 1–182 /245 LF，含原律、事件、远距及 NE7/NE8 条件桥梁。以前的原作者全文不是本段新的 245 LF 全文。 |
| NOM，Git fe114cffc76425a5d4bdb79090b584ea2e20247b | 本段实际全文新读 390 LF，作现有总费用查重；没有声称本段新全文读其审票/实际接收，也没有把提高矩阶重计为新结果。 |
| NIP，Git 6714cf2b01a529aeeff39308680e5aae55745e76 | 本段实际全文新读 main 340 LF，最终票 128 LF、delivery 219 LF 与本人 acceptance 81 LF 均实际全文读。freeze 本段新读 1–95 /156 LF，另外完整行政解析/身份保护，不称再全读 156 LF。只用其已限定的原剩余事件语义，未借稀有分支得正响应。 |
| NNJC，Git c4332c69ce4877d2231157908e2dee120925b893 | 本段新全文读 163 LF，保留原 joint conditioning 未闭合范围；不是新定理前提。 |
| NSM，Git aecdbcb60a4e69e9aaf3e136673261de6bc8b415 | 新读 58–122 /398 LF，加有限关键词命中；本件未调用其新的几何费用改善。 |
| NCP，Git 927ae2636b0ccf5376c764bfde22bc1b9783519c | 本段仅有限关键词返回，旧原作者/已接受整票是历史；不称本段新全文，不把旧联合法障碍回填为本件新证明。 |
| MB main，Git 6ebf543af7c58663a87b643431afdc22c71e4cc8 | 本段新全文读缓存全部 408 LF。其 physical root/history 命中与 surface-cost 预算属于不同记录；本段未读其 review/reception，不当作本件定理前提，也不把 MB19 物理根密度自动移为 counting 根密度。 |
| OC main，Git c4cbc0c1d3b02cab35718207508a6427d76f2d9a | 本段单次返回有中段截断，只按可见 law/后段导航记部分阅读，不记 477 LF 全文或采用。它的 susceptibility endpoint/source-plus-vacuum 法不填原 native 余项。 |
| own ENTRY / input/problem / input/README、AGENTS.md | 本段分别全文读 67 /18 /23 LF；AGENTS.md 经 GitHub plugin 按固定 blob 0f0b092d419aeb62b1cccce22a8c66929b38e05a 全文读取。AGENTS2 未读。 |

配套 author-freeze 逐件给精确路径与七身份，保护项仅表明 byte 未变，不意味着全文阅读或新增前提。没有数学程序、图枚举、数值实验、CAS、模拟或收到的 helper；所有证明手工解析，uv Python 仅作文本、JSON、路径、时间及身份 bookkeeping。只新写 scratch；repo、stage、remote、其他 unit 和全部旧件保持。

本件须完成作者实际最终全文自读、freeze 全文自读和全绑定身份末守卫之后才正式交付。这个创建时要求不是预签其未来完成，更不预签未来审票、实际作者接收、root 采用或发布。
