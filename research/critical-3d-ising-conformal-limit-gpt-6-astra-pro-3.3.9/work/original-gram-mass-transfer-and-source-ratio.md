# 原 Gram 分量质量的三阶转移与未支付源比

Ising 3.3.9；2026-10-12 UTC。唯一新数学形成作者：/root/source_split_review。**本稿是完整作者候选，等待一张指定非作者、非盲完整审查；作者自查不是独审。** 原 QTM、QFM、NMT 及其冻结／审查／实际接收文件均未修改。原三维临界非 Gaussian 共形全标度极限仍 OPEN。

## 1. 物理问题、结果与边界

原共同输出 Gram 预算需要按原初始四阶响应的平方加权。把原完整根电流律 \(Q_k\) 的占据量四阶矩用于这个 Gram 律，需要核对相应权和分母费用。本稿准确保留两个分量的权 \(g=\langle B_C,B_D\rangle\)、原根权、全部观察坐标和原 \(T_0\)，从已闭合 QFM 提取一个原质量和的三阶转移估计，并确定真正平方质量 UI 所等价的投影张量尾条件。

具体地，设 \(W=q(C)+q(D)\)，并定义
\[
c_*=\frac{\sqrt3}{4\,2^{1/4}},\qquad
u=(200A^4+48A^2)f,\qquad
\mathfrak R=\frac{\|u\|_2}{\sqrt{T_0}}.
\tag{GMR1}
\]
下文在全部原有限适配条件下证明
\[
E_{\Pi_0}W^3\le16c_*\mathfrak R.
\tag{GMR2}
\]
因此 \(\mathfrak R\) 在某指定模型族上统一有界，是该族原 \(W^2\) 一致可积的一个充分支付；本稿另给原张量的相对三次截断误差。

然而，在真实有限 Curie–Weiss 模型中，可以同时保持原 canonical 率 \(q_i=w_i/\max_jF_j\)、每点 \(q_iF_i=w_i\) 和 \(\rho=1\)，却令 \(\mathfrak R\to\infty\)。这是对**自动统一支付 GMR1 这一充分费用**的严格障碍。它不是 \(E_{\Pi_0}W^3\) 发散或 \(W^2\) 非 UI 的证明，也不否定更精确投影估计。新结果不含一般原 \(\Pi_0\) 三阶统一界、正参数指数矩、完整正时间 Gram 上界或原三维临界定理。

旧 GM/HM/DC 已有原 \(\Pi_0\) 一、二阶质量预算及其各自明示输入；这里不把旧二阶界蕴含的低阶 UI 重新算作新结论。RP9–10 也已有指定中心根的 Jensen 损失比障碍，它不计算本稿对全部原根求和的 GMR1 费用；这一先行区别保留。GE 控制的是其另一个静态 Gaussian/SQ 律；本稿未用它替换 \(\Pi_0\)。KH 的单个后验分量核障碍和已有路径阈值也不被重复计数。准确阅读范围列于 §9。

## 2. 原有限模型、完整根律与全部对角

给定有限 loopless 图 \(\Lambda\)、自由边界、零外场、有限非负 pair 耦合 \(J_e\)。保留原非负源、原率和原协方差：
\[
X=\sum_xw_x\sigma_x,\quad w_x\ge0,\quad
G_{ij}=E_0\sigma_i\sigma_j,\quad F=Gw,\quad
q_i\ge0,\quad q_iF_i\le w_i,\quad
A=\sqrt QG\sqrt Q,\quad \rho=\|A\|_{\rm op}\le1.
\tag{GMR3}
\]
这里 \(Q=\operatorname{diag}(q)\)；矩阵和张量允许在全部 \(\Lambda\) 上求和，零率坐标自然为零。没有 \(\sum_iq_i\le1\) 的假设。对任何 \(F_k>0\)，原根律先以 \(w_xG_{xk}/F_k\) 选源端点 \(x\)，再取两个独立原整数 current，边界分别为 \(\{x\}\triangle\{k\}\) 和空集。\(C\) 是正支持联合中含根的完整分量，保留偶数正占据、内部支路、真空通道与所有重复物理标记。

为使概率完全明确，取 \(Z_U=2^{-|U|}\sum_{\sigma_U}\exp(\sum_{e\subset U}J_e\sigma_e)\)、\(Z_\varnothing=1\)。令 \(W_{xk}(C)\) 为诱导图 \(C\) 上两条 current 的总权，其边界如上，正支持联合连通且包含两个标记；单条权为 \(\prod_eJ_e^{n_e}/n_e!\)。于是已闭合 ALB9／QFM2 的同一律为
\[
Q_k(C)=\frac{\sum_xw_xW_{xk}(C)}{F_k}
       \left(\frac{Z_{\Lambda\setminus C}}{Z_\Lambda}\right)^2,
\qquad W_{kk}(\{k\})=1.
\tag{GMR4}
\]
零权源扇区只在未归一化和中贡献零，不形成其零分母条件律。

令 \(\bar A_C\) 为原诱导补域协方差乘同一原率并在 \(C\) 上零延拓，置
\[
B_C=A-\bar A_C,\qquad
S_C=\operatorname{tr}B_C=\sum_{i\in C}q_i,\qquad
\tau_C=\|B_C\|_{\rm HS}^2.
\tag{GMR5}
\]
零场自由域二点比较给 \(0\le B_C\le A\) 逐项；\(B_C\) 对称，未假定它为 PSD。对角恒等式来自每个未删自旋平方为一、每个零延拓的已删 observable 为零。

写 \(s_i=\sqrt{q_i}\sigma_i\)、\(f_i=\sqrt{q_i}F_i\)，并保留原有序响应 tensor
\[
a_{kij}=-\kappa_{4,0}(X,s_k,s_i,s_j)
       =2f_kE_{Q_k}B_{C,ij}\quad(f_k>0),\qquad
T_0=\sum_{k,i,j}a_{kij}^2.
\tag{GMR6}
\]
第二个等号是原 RP1 在零场的已付恒等式，由 ALB15–16 和 QFM 的原律输入继承。主动根集合为 \(\mathcal K=\{k:f_k>0\}\)。不在 \(\mathcal K\) 的整条根 fiber 为零；涉及 \(F_k=0\) 时不使用 \(Q_k\)。确切地，正耦合图的不同连通块之间自旋律分解，非负源下 \(F_k=0\) 表示该块无正源。其一源 cumulant 为零，主动根分量不能进入它，其删域差也为零。这只是零项说明，没有改换完整源、观察或 spin law。

若 \(\mathcal K\ne\varnothing\)，对任意 \(k\in\mathcal K\) 及其支持的 \(C,D\)，重复平方直接给
\[
a_{kkk}=2q_kf_k>0,\qquad
g_k(C,D):=\langle B_C,B_D\rangle_{\rm HS}\ge q_k^2>0,
\]
\[
\Pi_0(k,C,D)=
\frac{4f_k^2}{T_0}Q_k(C)Q_k(D)g_k(C,D).
\tag{GMR7}
\]
第一式可直接由 \(\kappa_4(X,s_k,s_k,s_k)=q_kf_k-3q_kf_k\) 核得；第二式保留了共同根的 \(kk\) 项，其余内积项非负。由 GMR6，两份独立 \(Q_k\) 的均值仍在平方内部，故 GMR7 总和恰为一。所有 \(k,i,j\) 都作有序求和，包括三者相同及恰两者相同。以下仅在 \(\mathcal K\ne\varnothing\) 时形成比值；否则 \(T_0=0\)，不定义 \(\Pi_0\)、\(\mathfrak R\) 或任何归一化断言。

## 3. 保留原 \(g\) 的精确张量接口

对非负函数 \(h\)，只定义一个记账用的标记子响应：
\[
a^{[h]}_{kij}=2f_kE_{Q_k}[h(S_C)B_{C,ij}]
\quad(k\in\mathcal K),
\tag{GMR8}
\]
并把其他根 fiber 定义为零。这里不改变原源、率、\(Q_k\)、\(T_0\) 或实际观察实验；不把 \(a^{[h]}\) 解释成某个新源的 cumulant。有限图上的质量取值有限，以下所用函数均有限。

对任意这类 \(h,\ell\)，原两个独立根分量在显式 Gram 加权前给
\[
E_{\Pi_0}[h(S_C)\ell(S_D)]
 =\frac{\langle a^{[h]},a^{[\ell]}\rangle_{\rm HS}}{T_0}.
\tag{GMR9}
\]
证明是在每个根上展开
\(4f_k^2\langle E[h(S_C)B_C],E[\ell(S_D)B_D]\rangle\)，然后对根和两个分量作有限求和。这正好恢复 GMR7 中的一次 \(g_k(C,D)\)，没有产生 \(g^2\)。特别地，\(a^{[1]}=a\)，故一侧标记期望是投影比 \(\langle a^{[h]},a\rangle/T_0\)，两侧相同标记期望才是 \(\|a^{[h]}\|^2/T_0\)。

令
\[
a_{2,L}=a^{[s\mapsto s^2\,1_{\{s>L\}}]},\qquad
\Xi_2(L)=\frac{\langle a_{2,L},a\rangle}{T_0}
        =E_{\Pi_0}[S_C^2\,1_{\{S_C>L\}}].
\tag{GMR10}
\]
由于 GMR7 对 \(C,D\) 对称，且两质量非负，
\[
\Xi_2(L)\le E_{\Pi_0}[W^2\,1_{\{W>L\}}],
\qquad
E_{\Pi_0}[W^2\,1_{\{W>2L\}}]\le8\Xi_2(L).
\tag{GMR11}
\]
第一式逐点成立。第二式使用 \(W^2\le4\max(S_C,S_D)^2\)，并在 \(W>2L\) 上有 \(\max(S_C,S_D)>L\)，所以逐点至多为
\(4S_C^2 1_{\{S_C>L\}}+4S_D^2 1_{\{S_D>L\}}\)。

因此，对任何指定的原有限适配模型族 \(\mathcal F\)，真正平方质量 UI 的准确必要且充分接口是
\[
\lim_{L\to\infty}\sup_{\mathcal F}
 E_{\Pi_0}[W^2\,1_{\{W>L\}}]=0
\quad\Longleftrightarrow\quad
\lim_{L\to\infty}\sup_{\mathcal F}
 \frac{\langle a_{2,L},a\rangle}{T_0}=0.
\tag{GMR12}
\]
这保留了与原响应的投影。把分子换成全 Hilbert 范数只能给一个充分条件，不能未经证明称为必要条件。

类似地，令 \(a_3=a^{[s\mapsto s^3]}\)，则
\[
\Xi_3:=\frac{\langle a_3,a\rangle}{T_0}
       =E_{\Pi_0}S_C^3,\qquad
2\Xi_3\le E_{\Pi_0}W^3\le8\Xi_3.
\tag{GMR13}
\]
下界保留 \(S_C^3+S_D^3\)；上界由
\((x+y)^3\le4(x^3+y^3)\)。所以第三矩的统一有界性与 \(\Xi_3\) 统一有界等价，但它比 GMR12 要求的平方 UI 更强。

## 4. QFM 给出的有限三阶转移

这里只采用已经完整审查且本人实际接收的 QFM25–28 较强预算，不再调用一般 CJN 单调性。其原根二阶恒等式和第四预算合并为
\[
E_{Q_k}[S_C^4+6\tau_C^2+24S_C^2]
 \le200\theta_{3,k}+48\theta_{1,k},
\qquad
\theta_{r,k}=\frac{v_k^{\mathsf T}A^rf}{F_k},
\quad (v_k)_i=\sqrt{q_i}G_{ki}.
\tag{GMR14}
\]
原逐项适配给 \(Af\le f\)。在主动根上 \(q_k>0\)，且
\(v_k^{\mathsf T}=A_{k,\cdot}/\sqrt{q_k}\)，因此
\[
\theta_{3,k}=\frac{(A^4f)_k}{f_k},\qquad
\theta_{1,k}=\frac{(A^2f)_k}{f_k},\qquad
f_kE_{Q_k}[S_C^4+6\tau_C^2]\le u_k.
\tag{GMR15}
\]
没有在零根率处作这次除法。因为 \(A\ge0\)、\(Af\le f\)，对所有 \(j\ge1\) 有 \(0\le A^jf\le f\)，故 \(u\) 在非主动根上也是零，并有 \(0\le u\le248f\)。这并不提供 \(\|u\|/\sqrt{T_0}\) 的统一上界。

对所有 \(S,\tau\ge0\)，有准确的标量上界
\[
S^3\sqrt\tau\le c_*(S^4+6\tau^2).
\tag{GMR16}
\]
当 \(S=0\) 时显然。否则除以 \(S^4\)，令 \(z=\tau/S^2\)，所求最大值为 \(\sqrt z/(1+6z^2)\)。其导数符号为 \(1-18z^2\)，在 \(z=1/(3\sqrt2)\) 达到
\(\sqrt3/(4\,2^{1/4})\)；端点值为零。这只证明所写标量 envelope 的最佳常数，不声称物理矩界的常数最优。

每个主动根上，由三角不等式和 GMR15–16，
\[
\|a_{3,k}\|_{\rm HS}
\le2f_kE_{Q_k}[S_C^3\sqrt{\tau_C}]
\le2c_*u_k.
\]
对根平方求和，再与原 \(a\) 作 Cauchy–Schwarz，得到
\[
\|a_3\|_{\rm HS}\le2c_*\|u\|_2,\qquad
\Xi_3\le2c_*\mathfrak R,\qquad
E_{\Pi_0}W^3\le16c_*\mathfrak R.
\tag{GMR17}
\]
这证明 GMR2。整个推导使用同一 \(Q_k\) 的 \(S^4\) 与 \(\tau^2\) 联合费用；未把 \(B_C\) 当成 PSD，未用 current support 的 FKG，也未将根电流换成 FK。

对 \(L>0\)、\(0<p<3\)，逐点 \(W^p1_{\{W>L\}}\le L^{p-3}W^3\)，故
\[
E_{\Pi_0}[W^p1_{\{W>L\}}]
 \le16c_*\mathfrak R L^{p-3}.
\tag{GMR18}
\]
若某指定族额外支付 \(\sup\mathfrak R<\infty\)，则获得该族所有 \(0<p<3\) 的真实 UI，特别是 \(W^2\) 的 \(O(L^{-1})\) 尾费用。原一般有限适配假设本身是否支付 GMR12，仍是另一个问题；§7 只排除由这些假设统一界住本充分费用的捷径。

## 5. 保留均值平方的相对张量截断

设
\[
a_{\le L}=a^{[1_{\{s\le L\}}]},\qquad
a_{>L}=a-a_{\le L}=a^{[1_{\{s>L\}}]}.
\]
这些是同一原响应按原分量质量划分的子和。GMR9 准确给
\[
\frac{\|a_{>L}\|^2}{T_0}=\Pi_0(S_C>L,S_D>L),\qquad
1-\frac{\|a_{\le L}\|^2}{T_0}
 =\Pi_0(S_C>L\ \text{或}\ S_D>L).
\tag{GMR19}
\]
没有用 \(E\|B_C\|^2\) 替换 \(\|EB_C\|^2\)，没有丢掉 \(C=D\) 或相同观察指标。

在每个根上用 \(1_{\{S_C>L\}}\le S_C^3/L^3\)，重复 GMR17 的第一步，得
\[
\frac{\|a-a_{\le L}\|_{\rm HS}}{\sqrt{T_0}}
\le\frac{2c_*\mathfrak R}{L^3},\qquad
0\le1-\frac{\|a_{\le L}\|^2}{T_0}
\le\frac{4c_*\mathfrak R}{L^3}.
\tag{GMR20}
\]
后一式也由两个对称事件的 union bound 和
\(E_{\Pi_0}S_C^3=\Xi_3\le2c_*\mathfrak R\) 直接得到。GMR20 是带明示费用的相对截断估计；由于此费用不自动有界，它不能冒充优于旧质量二阶预算的无条件统一新尾界。

## 6. 保持全部条件的有限 Curie–Weiss 校准

以下只检验 GMR1 的充分费用，不估计这一族的真实 \(\Xi_3\) 或 \(\Xi_2(L)\)。取任意 \(N\ge3\) 和固定 \(0<\beta<1\)，在完整图的每条非自环边上置 \(J_{ij}=\beta/N\)，取原源 \(w_i=1\)、\(M_N=\sum_i\sigma_i=X\)。记
\[
\chi_N=\frac{E_\beta M_N^2}{N},\qquad
r_N=E_\beta\sigma_i\sigma_j\quad(i\ne j),\qquad
\chi_N=1+(N-1)r_N.
\tag{GMR21}
\]
交换对称性和非负相关给 \(F_i=\chi_N\ge1\)。对每个完整有限实例，最初就选择原 canonical 率
\[
q_i=\frac{w_i}{\max_jF_j}=\frac1{\chi_N}.
\]
此率不在取分量、换根或做 Gram 加权后改动。对每个有限 \(N,\beta\)，准确有
\[
q_iF_i=w_i=1,\qquad
A=G/\chi_N,\qquad \rho=1,\qquad
f=\sqrt{\chi_N}{\bf1},\quad Af=f,\quad
u=248f,\quad
\mathfrak R=248\sqrt{\frac{N\chi_N}{T_0}}.
\tag{GMR22}
\]
其中 \(G=(1-r_N)I+r_N{\bf1}{\bf1}^{\mathsf T}\)。它的两个特征值为 \(\chi_N\) 与 \(1-r_N\)；协方差 PSD 和 \(r_N\ge0\) 说明除以 \(\chi_N\) 后的算子范数恰为一。所有边耦合有限且正，所有率、根均正；没有删去任何观察坐标。

设 \(\kappa_N=\kappa_4(M_N)=E_\beta M_N^4-3(E_\beta M_N^2)^2\)。四阶 cumulant 的定义及 \(\sigma_i^2=1\) 给
\[
\begin{aligned}
\kappa_4(M_N,\sigma_i,\sigma_i,\sigma_i)&=-2\chi_N,\\
\kappa_4(M_N,\sigma_i,\sigma_j,\sigma_j)&=-2\chi_Nr_N
\quad(i\ne j).
\end{aligned}
\tag{GMR23}
\]
第一式为 \(\chi_N-3\chi_N\)。第二式中，首项
\(E[M_N\sigma_i\sigma_j^2]=\chi_N\)
与配对项 \(E[M_N\sigma_i]E\sigma_j^2=\chi_N\) 相消，其余两个配对各为 \(\chi_Nr_N\)。第四 cumulant 对其四个实参数对称，所以所有恰两者相同的观察三元组取同一个值。

当 \(i,j,k\) 全异时令
\(\gamma_N=\kappa_4(M_N,\sigma_i,\sigma_j,\sigma_k)\)。
把三个观察参数都对全图求和，由多线性得到
\[
\kappa_N=-2N\chi_N-6N(N-1)\chi_Nr_N
          +N(N-1)(N-2)\gamma_N,
\]
\[
\gamma_N=
\frac{\kappa_N/N+6\chi_N^2-4\chi_N}{(N-1)(N-2)}.
\tag{GMR24}
\]
三个类别的准确有序重数分别是 \(N\)、\(3N(N-1)\)、\(N(N-1)(N-2)\)，总数为 \(N^3\)。于是原初始能量恰为
\[
T_0=\chi_N^{-3}\!
\left\{4N\chi_N^2
 +12N(N-1)\chi_N^2r_N^2
 +N(N-1)(N-2)\gamma_N^2\right\}.
\tag{GMR25}
\]
因 \(a_{kij}^2\) 中的三个观察率乘积为 \(q^3=\chi_N^{-3}\)，这里既未改源 \(M_N\)，也未以另一 tensor 或删对角范数代替 \(T_0\)。特别是第一项始终严格正。

## 7. 解析极限与充分费用的严格无界性

先固定每一个 \(\beta<1\)，只令 \(N\to\infty\)。令 \(\nu_N\) 为 \(N\) 个独立公平 Rademacher 自旋，\(Z_N=M_N/\sqrt N\)。原完整图自旋律相对 \(\nu_N\) 的密度正比于 \(e^{\beta Z_N^2/2}\)，因为
\(\sum_{i<j}(\beta/N)\sigma_i\sigma_j=\beta M_N^2/(2N)-\beta/2\)。
常数 \(e^{-\beta/2}\) 在原归一化中抵消。

以下配对计数给需要的矩极限，无需导入温度窗口定理。设 \(d_m=(2m-1)!!\)、\(d_0=1\)。展开 \(E_{\nu_N}M_N^{2m}\) 后，只有每个物理标签出现偶数次的有序 \(2m\)-元组存留。每个这样的元组至少兼容一个相等标签配对；对全部 \(d_m\) 个配对各选 \(m\) 个标签，给上界 \(d_mN^m\)。恰有 \(m\) 个不同标签、每个出现两次的元组恰有一个这样的配对，给下界 \(d_m(N)_m\)。所以对固定 \(m\) 且 \(N\ge m\)，
\[
d_m\frac{(N)_m}{N^m}\le E_{\nu_N}Z_N^{2m}\le d_m,\qquad
E_{\nu_N}Z_N^{2m}\longrightarrow d_m.
\tag{GMR26}
\]
上界对所有 \(m,N\) 均成立，足以控制下面的无穷正项和。

对这里只需的 \(j=0,1,2\)，正项展开和逐项支配给
\[
\begin{aligned}
E_{\nu_N}[Z_N^{2j}e^{\beta Z_N^2/2}]
&=\sum_{r\ge0}\frac{(\beta/2)^r}{r!}
     E_{\nu_N}Z_N^{2(r+j)}\\
&\longrightarrow
\sum_{r\ge0}\frac{(\beta/2)^r}{r!}d_{r+j}
=d_j(1-\beta)^{-j-1/2}.
\end{aligned}
\tag{GMR27}
\]
支配级数有限：若 \(Z\) 是密度 \((2\pi)^{-1/2}e^{-z^2/2}\) 的辅助实变量，分部积分给 \(EZ^{2m}=d_m\)，故该正项和恰为
\(E[Z^{2j}e^{\beta Z^2/2}]\)。
缩放 Gaussian 积分得到 GMR27 的末值，且 \(\beta<1\) 保证可积。这是独立自旋计数与一个辅助积分；没有假定任何原三维 Gaussian 标度律，没有用形式展开冒充实际矩过限。

将 \(j=1,2\) 的极限除以 \(j=0\) 的严格正极限，得到原有限自旋律的真实矩极限
\[
\chi_N\longrightarrow\chi_\beta=(1-\beta)^{-1},\qquad
\frac{\kappa_N}{N^2}\longrightarrow0.
\tag{GMR28}
\]
固定 \(\beta\) 时，GMR24 因而给 \(N\gamma_N\to0\)。把 GMR25 除以 \(N\chi_N\)，三个完整类别分别给
\[
\frac{T_0}{N\chi_N}
 =\frac4{\chi_N^2}
  +\frac{12(N-1)r_N^2}{\chi_N^2}
  +\frac{(N-1)(N-2)\gamma_N^2}{\chi_N^4}
 \longrightarrow4(1-\beta)^2,
\]
\[
\mathfrak R\longrightarrow\frac{124}{1-\beta}.
\tag{GMR29}
\]
第二项趋零因为 \(r_N=(\chi_N-1)/(N-1)\)，第三项趋零因为 \(N\gamma_N\to0\)。因此 GMR29 恰保留了完整对角的主项，而非先删去它再声称小分母。

最后取 \(\beta_m=1-1/m\)、\(m\ge2\)。对每个固定的 \(\beta_m\)，先按 GMR29 选择一个充分大的有限 \(N_m\ge3\)，并可递增选择，使
\[
\mathfrak R(N_m,\beta_m)\ge62m\longrightarrow\infty.
\tag{GMR30}
\]
这只用“每个固定 \(\beta\) 先取 \(N\) 极限，再作有限对角选择”，没有假定一个未付的近临界统一逼近率。每个被选实例都准确满足 GMR22，不只是渐近满足。这证明在 GMR3 的原有限适配类上，\(\sup\mathfrak R=\infty\)。

这些图度数增长，耦合随图改变，源为常数。它们不是固定最近邻三维临界模型，也不是其完整 Gaussian 源的过限。它们只在本稿声明的“一切有限适配模型”问题中检验一个充分费用。

## 8. 对下一项输入的准确结论

本稿把 QFM 根概率预算转成了 GMR17–20 的原 Gram 有限估计。要从这一路线得到一个指定模型族的平方质量 UI，可以支付 GMR12 的投影尾比，或用更强的 GMR13 第三投影比，或进一步用 GMR1 的充分费用。这三种要求不能互换成同一个必要条件。

GMR30 证明最后一种费用无法仅由一般有限适配统一支付。它没有计算这一族的 \(\Xi_3\)、没有证明 \(\Xi_2(L)\) 缺乏统一趋零，也没有从某个充分上界的发散推出真实矩发散。更精确的质量—删域响应相关结构仍可能给原投影比一个统一上界；本稿不作肯定或否定。

即使将来支付了 GMR12 或真正第三矩，完整共同输出还含原实际输出密度的共同分母及移动 posterior tensor。这些正时间费用不等于初始质量尾；这里没有用标量质量替换它们。原一般 \(\Pi_0\) 第三矩、平方质量 UI、正参数指数矩和一般正时间 Gram 支付仍各自 OPEN。已有一、二阶结论不因此被撤回。

## 9. 来源、采用与有界去重

直接输入的精确版本如下；字节身份与额外导航／去重对象在本稿配套作者 freeze 中逐件记录。来源正文的历史待审句保持原样，当前采用状态由其实际完整审查与作者接收链确定。

| 输入 | 实际阅读与采用范围 | 精确主对象 |
| --- | --- | --- |
| ALB | 已在先前任务全文读主稿493 LF、完整审票297 LF及实际接收58 LF；本轮重读 ALB9、ALB15–16。只采用原完整根律、原物理观察上的删域矩阵与原 Gram 接口；没有采用其未付一般正时间上界。 | 主稿 Git 3f4efc6588e650fe86d9045d9a61c4f114cc09f0；SHA256 b4400e54db9bed08ecfa766231e6488c273d8264ae899311c7a035834e33d169 |
| RP | 已全文读主稿266 LF，本轮重读1–103及175–266 LF；不声称新读其完整独审或祖先全文。GMR6–7 的有限身份同时由已闭合 ALB／QFM 输入支付。RP9–10 的指定中心根 Jensen 比障碍作为已有范围明确归属，不转写为本稿全部根的原 \(T_0\) 结论。 | Git 016dbf0d0bddadbda6910aa0f24852657732f497；SHA256 58a07c1d99e17b5ab0afa396c79b827fa08987cefa3ac94c9b82f77ca62c5bcf |
| QFM | 本人是主稿412 LF的作者，已全文自读主稿和freeze；已亲自全文读 root 的205 LF指定完整非作者非盲审票，写成并全文自读81 LF实际接收。本稿只取原 QFM25–28 的已付有限费用，不重审或增加 QFM 票数。 | 主稿 Git 9ab176a4ae374e0260e6349207fcc313a6499e85；SHA256 54716153521e45987b2a2d654bc4a78baab4a94367b3d2a8beb174149d44ba97 |

QFM 审票的 SHA256 为 6cada8b9bce0b475d881d65678ee7c194be4859499b98c289eb8e986a5490200、Git 为 a7d9c8bab22d97dccccee35aa9b98cd88a36871d；本人实际接收的 SHA256 为 a849f10dc7ab39617d4348ddb4c02a3890a595a8b9335329f1d916f3e93d6deb、Git 为 1a12f498997cb3d24e149fd317d3cfcc3f841c9f。本稿没有把 QFM 的四内边证明升级成一般全阶收缩，也不采用一般 CJN 命题。

| 已读去重对象 | 确切用途与未采用范围 |
| --- | --- |
| GM245 LF、HM386 LF、DC153 LF、GO352 LF | 四个主稿均在本后继形成前全文读过；本轮重读 GM 原合同及 DC，并核 HM 的质量二阶范围。GM 已有一阶支付，HM／DC 在其各自明示第四比较输入下已有质量二阶与平方尾；不是本稿新结论。没有新读或声称这些对象的完整审查／接收；不把其中 qualified CJN 证明作为本稿前提。 |
| SB258 LF、ED234 LF、GE241 LF | 正文均全文读过。SB§2 给一份独立于 qualified 全阶 CJN 的第四比较来源；其审票及 CLK 祖先未在本次全文读，且此比较不进入 GMR 证明。ED 的零时刻有限余项与 GE 的另一静态 Gaussian/SQ 律费用用于辨别范围，不用作新的原 \(\Pi_0\) 尾支付。 |
| KH319 LF，Git 1ef076b7b482cf292b887e88fffdd1e751031a5e | 本轮完整读取已固定正文并补回截断末段；未读它的完整独审／接收。其小分量质量、单个后验核大值的星族及有限贡献边界不等于本稿的原源比问题，未重做或计作新反例。 |
| GCV236 LF，Git 0c4761b4d7522d223a55bf22239ac72d1452e5c8 | 本轮在新推导 checkpoint 落盘后首次全文读正文，分两段1–120、121–236且无截断。其§4已有实际 Curie–Weiss Gaussian 积分分析；其新主题是 colored-FK 方差与较小 coloring-only 方差的差异。它没有原观察率的 \(T_0\) 或 GMR1 比值结论。本稿明确承认该 Gaussian 校准先行来源，另在 GMR26–28 自足证明所需固定 \(\beta\) 矩极限；不采用 GCV 的随机图大分量定理、其外部证明或 colored-FK 律作为 \(Q_k\)。未读 GCV 独审／接收或其外部随机图全文。 |

GCV 固定正文来自 research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/curie-weiss-gaussian-field-and-colored-variance-gap.md；本地逐字节副本为22,626 B／236 LF，SHA256 92dbc0c1068422b86f88f540e52ef34f979054deddf0e798526b896ec59272b2。其模型里作为重叠自旋的字母 \(q\) 不是本稿的观察率 \(q_i\)，两种 law 未混同。

旧助手仅提供限定的四篇正文／248条标题去重记录 gram-next-bounded-dedup-note.md；本人全文读该199 LF记录与旧暂停笔记。标题导航不等于正文阅读，未读的条目不作采用。这个查重范围不支持全库或全球首创断言，也不排除其他 unit 已有更强结果。

## 10. 形成、执行和待审范围

Root 仅布置“原 \(\Pi_0\)、原 \(g\)、原率、原 \(T_0\)”问题并限定目标，冻结前收到范围摘要，没有提供 GMR 公式、证明步骤或修补。全部新投影接口、QFM 转移、原有序 \(T_0\) 计算与充分费用障碍由 /root/source_split_review 形成。旧 tpa_algebra_check 子任务只做上述有界去重，不是新数学共同作者或独审者。本人为 QTM／QFM 作者和 NMT 指定非作者审者；这些既有角色没有增加本稿审票数。

本次完整原 \(T_0\) 校准与转移公式先记录在 original-gram-mass-transfer-exploration.md，6,921 B／140 LF，SHA256 1441ef7757f6c09d3da1d1dfb4c3e2697a28d0e6c4794c5a3bbfa1ab033edfd9，Git 76eee24590b43fb06f09c2cf88184405e1a0f5ca；当时 GCV 已取回缓存但尚未语义阅读。首次全文读 GCV 后，为减少不必要外部过限前提，本稿改用自足的 GMR26–27 配对级数论证。实际获读先后只记录形成隔离，不判定不同作者或 unit 的历史优先性。旧未冻结后继笔记和旧冻结件没有被回写。

所有数学推导均为解析手工。没有执行数学程序、模拟、枚举脚本、CAS、收到的 helper 或旧 checker。Python 仅以 uv run --no-project python 处理文本、字节数与哈希。没有向其他 unit、canonical、共享文件或远端写入。

请求的指定完整审查范围为 GMR1–30、全部未编号证明、零根合同、重复标签重数、实际原 \(g/T_0\) 律、固定 \(\beta\) 后有限对角选择、来源与边界文字，以及配套 freeze 的身份和角色记录。数学结论尚待这一张新票和本人实际全文接收；作者自读、root 包装或旧票都不算新的完整独审。原一般第三 Gram 矩和平方质量 UI 未在本稿中宣称解决。
