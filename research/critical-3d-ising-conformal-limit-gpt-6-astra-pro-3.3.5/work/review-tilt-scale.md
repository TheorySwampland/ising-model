# Independent review of finite tilt and the scale budget

日期：2026-10-07。第九批。固定原题三维临界、零场、最近邻自由 Ising 态。

**结论：通过本次明确范围内的局部推导。** 独立核算对象为
[review-endpoint-progress.md](review-endpoint-progress.md) §§2、6：
R1–R8、R28–R31，以及它们所用的完成空间、实际均值和标量极限量词。
本次读取快照为 22,553 字节、491 行，Git blob
\(e321d6f54dfa0f3324c06127c18aa9a601e999ce\)。
未发现必须修正的数学错误。

本稿不重新批准历史 pair／bridge／IIC 长链、Gaussian 源在尺度上的全部旧估计，或最后提及的更强 \(C_zB_\tau\) 正包络。
第 6 节已经把 score 的定义域和其零场方差一致界作为假设；本稿检查这些假设足以支持所写结论。
本次也不从一个 Gaussian scalar 极限推出全场 Gaussian。

## 1. 固定来源

下列 U2 文件均从提交
[731a34cea511eda2cdbad84cda6fa59755af6209](https://github.com/TheorySwampland/ising-model/commit/731a34cea511eda2cdbad84cda6fa59755af6209)
通过 GitHub connector 取得完整正文；路径前缀为
research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/。

| 文件 | Git blob | 当前核对范围 |
| --- | --- | --- |
| finite-tilt-endpoint-response.md | 415f7e1f84f41b008b0abd9bc1652aef60f71051 | 全文读取；重新推导 FT2–FT17、FT19–FT25 和固定源完成。 |
| fourth-cumulant-matrix-and-field-comparison.md | 0737ca3d32e3fbb2078b86e61830b2560bdb92c7 | 完整取得；§§1–3 的 DSS Hessian、Schur 补与增广图逐式核算。 |
| lee-yang-coordinates.md | e64f4b3b11d5f903731956b11d696d02ab1435d2 | 完整取得；§2 的配对乘积和闭包独立核算。其零点速度与整个尺度长链不进入当前证明。 |

完整原文已读取并逐字核对 blob；固定来源和读取范围见
[source-pins.json](../input/tilt-scale-source.json)。

直接重新打开的一级来源为
[Ding–Song–Sun v3](https://arxiv.org/html/2107.09243v3)，Theorem 1.1、Corollary 1.3，
以及 [Srivastava–Szegedy v1](https://arxiv.org/html/1407.5991v1)，Theorem 2。
前者给有限图、任意实场的逐对协方差上界；后者给连通有限图同侧 fugacity 的无零点区域，足以沿非负源取得加权 Lee–Yang 性质。
当前不重做这两篇文献定理的完整证明，也不借用其未涉及的临界定量估计。

## 2. DSS 到两点钉扎：系数与方向都正确

在有限零场铁磁图上，对任意实向量 \(r\)，DSS 给
\[
F_r(t):=\operatorname{Cov}_{tr}(\sigma_a,\sigma_b)
\le F_r(0).
\]
有限配分函数实解析，故 \(F_r''(0)\le0\)。因此
\[
D^{ab}_{ij}:=-\kappa_4(\sigma_i,\sigma_j,\sigma_a,\sigma_b),
\qquad r^{\mathsf T}D^{ab}r\ge0.
\tag{TS1}
\]
这里 \(r\) 可以有符号，正是取得矩阵半正定性所需的量词。
这一步没有把逐项矩阵比较当成 Loewner 比较。

设 \(a\ne b\)、\(g=G_{ab}\in(0,1)\)，并记
\(u_i=G_{ia}\)、\(v_i=G_{ib}\)。
带重复标签的真实 spin algebra 给
\[
D_{\{a,b\},\{a,b\}}
=2g\begin{pmatrix}1&g\\g&1\end{pmatrix},
\qquad
D_{W,\{a,b\}}=2g(u,v),
\]
其中 \(W=V\setminus\{a,b\}\)。
所以 Schur 补准确为
\[
\mathscr S_{ij}
=gG_{ij}-G_{ijab}
-\frac{2g}{1-g^2}(u_iu_j+v_iv_j)
+\frac{1+g^2}{1-g^2}(u_iv_j+v_iu_j).
\tag{TS2}
\]

对 \((\sigma_a,\sigma_b)=(+,+)\) 和 \((+,-)\) 两种钉扎，条件一、二阶矩分别为
\[
m_i^\pm=\frac{u_i\pm v_i}{1\pm g},
\qquad
E^\pm(\sigma_i\sigma_j)
=\frac{G_{ij}\pm G_{ijab}}{1\pm g}.
\]
展开 \(C^\pm=E^\pm(\sigma_i\sigma_j)-m_i^\pm m_j^\pm\)，得到
\[
\boxed{\mathscr S=\frac{1-g^2}{2}(C^- -C^+).}
\tag{TS3}
\]
独立检查的两个敏感系数是
\(-2g/(1-g^2)\) 和 \((1+g^2)/(1-g^2)\)；两边一致。
因此 R2 的 \(1/2\)、\(1-g^2\) 与协方差差的顺序均正确。

对给定 \(H_i\ge|h_i|\)，在原图外加两个顶点，耦合为
\((H_i+h_i)/2\)、\((H_i-h_i)/2\)，再加正的有限 \(ab\) 边。
后者保证 \(0<g<1\)，而在固定 pins 下只贡献配分函数常数。
两种 pins 准确产生 \(H\)、\(h\)，所以
\[
C_h\succeq C_H.
\tag{TS4}
\]
取 \(h=0\)、\(H=tf\ge0\)，得到 \(0\preceq C_{tf}\preceq G\)；
负 \(t\) 用整体翻转。任意混号场相对于零场的 Loewner 上界未被推断。
重复 marks 可直接算得 \(D^{aa}=2G_{\cdot a}G_{\cdot a}^{\mathsf T}\)；
增广图的主论证不需要在 \(g=0\) 或 \(g=1\) 上作奇异 Schur 运算。

## 3. replica 与中心下界：均值没有丢失

固定非负 \(\ell^1\) 源，\(X=f\cdot\sigma\)、\(EX^2=1\)；
\(X\) 在每个固定源上有界。
对 spin-flip odd 的实 \(Y\in L^2\)，两个独立副本给
\[
\operatorname{Var}_tY
=\frac{E[(Y_1-Y_2)^2\cosh(t(X_1+X_2))]}{2M(t)^2}
\ge\frac{EY^2}{M(t)^2}.
\tag{TS5}
\]
第一等式是实际 tilted variance 的两副本恒等式；
同时翻转两个副本才将指数替换为 cosh。
最后使用 \(EY=0\)，并非假设 \(E_tY=0\)。

若另有 \(EXY=0\)，设
\(B=EY^2\)、\(H=E[Y^2(\cosh(tX)-1)]\)，则
\[
E[Y\sinh(tX)]=E[Y(\sinh(tX)-tX)].
\]
由 \(|\sinh u-u|\le\cosh u-1\)，带权 Cauchy–Schwarz 给
\[
|E[Y\sinh(tX)]|^2\le H(M-1).
\]
在权为零处把商取零即可，那里分子也为零。
因此从包含实际均值的准确式子出发，
\[
\operatorname{Var}_tY
=\frac{B+H}{M}-\frac{|E[Y\sinh(tX)]|^2}{M^2}
\ge\frac B M+\frac H{M^2}.
\tag{TS6}
\]
这核准 R5。源方向不能自动使用此改善：\(X=Y=\sigma\) 时
\(\operatorname{Var}_tY=M^{-2}\)，一般小于 \(M^{-1}\)。

由 (TS4)，\(L''(t)=\operatorname{Var}_tX\le1\)。
结合 \(L(0)=L'(0)=0\) 得 \(M(t)\le e^{t^2/2}\)；
这个结论及上述两个下界均不需要 Lee–Yang 乘积。

## 4. pair 压缩的 \(1/2\) 与拉回顺序

在实际方差一源下，
\[
\pi(u,v)=f_uf_vG_{uv},\qquad \nu(u)=f_u(Gf)_u
\]
都是概率对象。只在 \(f_u>0\) 上定义 partner 核 \(K\)。
零场 covariance Gram 给 \(K\succeq0\)，可逆 Markov 性和 Jensen 给 \(K\preceq I\)。
令 \(Y_r=\sum f_ur_u\sigma_u\)，则
\[
B_r=EY_r^2=\langle r,Kr\rangle_\nu,\quad
A_r=\|r\|_\nu^2,\quad
EXY_r=E_\nu r,\quad
J^*J=2(I+K).
\tag{TS7}
\]
特别地 \(\|Jr\|_\pi^2=2(A_r+B_r)\ge2\|r\|_\nu^2\)，
\(J\) 的像闭合；\(E_\pi Jr=2E_\nu r\) 正确识别中心子空间。

真实 covariance 定义 \(K_t\)，
\(\mathsf A_z=K-z^{-1}\int_0^zK_t\,dt\succeq0\)。
对中心 \(r\)，积分 (TS6) 给
\[
\langle r,\mathsf A_zr\rangle_\nu
\le b_f(z)B_r-\mathcal E_z(r).
\]
按实际定义
\(\langle Jr,T_zJs\rangle_\pi=2\langle r,\mathsf A_zs\rangle_\nu\)，因此
\[
\begin{aligned}
\frac{b_f}2\|Jr\|_\pi^2-\langle Jr,T_zJr\rangle_\pi
&=b_f(A_r+B_r)-2\langle r,\mathsf A_zr\rangle_\nu\\
&\ge b_f(A_r-B_r)+2\mathcal E_z(r).
\end{aligned}
\tag{TS8}
\]
故在闭合的中心 additive pair 空间上
\(0\le T_z\le b_f(z)I/2\)，
\[
\|(I-T_z)^{-1}\|
\le(1-b_f(z)/2)^{-1}
\le(1-b_*(z)/2)^{-1}<2.
\]
负 \(z\) 按偶延拓处理，\(z=0\) 时相关缺陷算子取零。

设 \(Q_0\) 为中心投影，则从双线性型直接解得
\[
J^{-1}T_zJ=(I+K_0)^{-1}Q_0\mathsf A_z|_{L^2_0(\nu)}.
\tag{TS9}
\]
逆算子必须放在所示左侧。自伴性属于 \(J\) 拉回的 pair 度量
\(2\langle r,(I+K_0)s\rangle_\nu\)，并不要求显示的两因子交换。

两独立自旋、\(X=(\sigma_1+\sigma_2)/\sqrt2\)、
\(Y=(\sigma_1-\sigma_2)/\sqrt2\) 时，
\(XY=0\)、\(K_0=I\)、\(A_r=B_r\)、\(\mathcal E_z=0\)。
\(M(t)=\cosh^2(t/\sqrt2)\)，直接得到
\[
\|T_z\|=\frac12\left[1-\frac{\sqrt2}{z}\tanh(z/\sqrt2)\right]
=\frac12b_f(z),
\]
确认 \(1/2\) 是此有限铁磁类的准确常数。

完成空间也没有遗漏：由 \(B_r\le A_r\)，有限 probe 在零场 spin \(L^2\) 收敛。
固定源上 \(X\) 有界，tilted density 有界，均值、二阶矩和 \(H_t\) 随之收敛；
固定紧 \(t\) 区间的积分由同一固定源界支配。
此过程没有许诺随源尺度一致的有界密度。
固定源 Taylor 的二阶系数为
\(K_t=K-t^2D_f/2+O_f(t^4)\)，积分确给
\(\mathsf A_z=z^2D_f/6+O_f(z^4)\)。

## 5. score 的定义域与 forcing

设 \(\tau\mapsto f_\tau\) 在尾区间上局部 \(C^1(\ell^1)\)，
\(f_\tau\ge0\)、\(E X_\tau^2=1\)，并明示
\[
f_\tau'=a_\tau f_\tau,\qquad
a_\tau\in L^2(\nu_\tau),\qquad
C_0:=\sup_\tau E Y_{a_\tau}^2<\infty.
\tag{TS10}
\]
score 只需在 \(f_\tau>0\) 的支撑上定义；
一个内点时间的零坐标在非负 \(C^1\) 路径上导数为零。
由于 \(|G_{uv}|\le1\)，方差可在 \(\ell^1\) 中微分，给
\[
0=\tfrac12\partial_\tau E X_\tau^2
=\sum_u f_\tau'(u)(Gf_\tau)_u
=E_{\nu_\tau}a_\tau.
\]
因此中心性确由实际规范产生。

局部 \(C^1(\ell^1)\) 还使 \(X_\tau\) 在配置上一致可微，故
\[
\partial_\tau L_\tau(z)=zE_{\tau,z}Y_{a_\tau}.
\]
由实际磁化导数 \(m_t'=C_tf_\tau\) 及 \(m_0=0\)，
\[
(\mathsf A_{\tau,z}1)(u)
=1-\frac{m_{\tau,z}(u)}{z(Gf_\tau)_u}.
\]
把中心 score 代入，准确得到
\[
\boxed{\partial_\tau L_\tau(z)
=-z^2\langle a_\tau,\mathsf A_{\tau,z}1\rangle_{\nu_\tau}.}
\tag{TS11}
\]
符号与 \(z^2\) 都正确；没有微分随尺度变化的 resolvent。

\(\ell^1\) 可微性足以支持前面的有界 spin sum 微分，
但不能替代 (TS10) 的 \(L^2(\nu)\) 条件。
例如沿一条晶格射线取 \(f_n=e^{-n^2}\) 及 \(h_n=n^{-2}\)，在原点另取正权。
路径 \(f_n(t)=f_n[1+\tanh(th_n/f_n)]\) 局部 \(C^1(\ell^1)\)，
因为导数由可和 \(h_n\) 支配。
然而 \(G(n,0)\ge(\tanh\beta_c)^n\) 的路径下界给
\[
\sum_n \left(\frac{h_n}{f_n}\right)^2\nu_n
\ge c\sum_n n^{-4}e^{n^2}(\tanh\beta_c)^n=\infty.
\]
再按其实际方差规范，score 仅减去一个有限常数，仍不属于 \(L^2(\nu)\)。
这个例子只解释为何被审稿已经补明的定义域条件不可删除；
不作为新的临界尺度估计。

## 6. Lee–Yang 归一化及 R29–R30 的常数

一级 Lee–Yang 输入沿非负源将有限图 mgf 的全部零点限制到虚轴。
零源坐标允许 fugacity 在单位圆上；至少一个正源坐标在实部非零时严格离开单位圆。
对有限支持源的自由态极限，局部一致收敛及 Hurwitz 保留无零点半平面。
固定 \(\ell^1\) 源再由确定性尾控制通过。

有限尺度的 \(X\) 有界，mgf 为偶的指数型 entire 函数；
配对 \(\pm i\rho_j\) 的 Hadamard 因子后，归一化给
\[
M(z)=\prod_j(1+\lambda_jz^2),\qquad
\lambda_j\ge0,\qquad 2\sum_j\lambda_j=1.
\]
这里 \(\lambda_j=\rho_j^{-2}\)，零点指已规范化的 \(X\)。

为包含仅有统一次 Gaussian 界的尺度极限，可以取有序坐标闭包：
\(\lambda_j\le1/(2j)\)，
\(\sum_{j>J}\lambda_j^2\le1/[4(J+1)]\)。
把尾乘积替换为同方差的指数，误差在每个复紧集上由
\(C_z\sum_{j>J}\lambda_j^2\) 控制。
于是闭包形式为
\[
M(z)=e^{g z^2/2}\prod_j(1+\lambda_jz^2),\qquad
g\ge0,\qquad g+2\sum_j\lambda_j=1.
\tag{TS12}
\]
当前只使用整个 \(M\) 来自实际 law；
没有把任意残余乘积宣布为 characteristic function 或独立 Gaussian 分解。

对实 \(z\)，正分母及 \(\sum\lambda_j<\infty\) 允许逐项求导。
由 \(\langle1,\mathsf A_z1\rangle=1-L'(z)/z\)，
\[
q(z)=2z^2\sum_j\frac{\lambda_j^2}{1+\lambda_jz^2},
\qquad
B=-\kappa_4(X)=12\sum_j\lambda_j^2.
\tag{TS13}
\]
因此 R29 的两个系数分别为 \(2\)、\(12\)。
\(EX^4\ge(EX^2)^2=1\) 给 \(B\le2\)，乘积给 \(B\ge0\)。
又 \(\lambda_j\le\sqrt{B/12}\)，所以
\[
\frac{Bz^2}{6(1+z^2\sqrt{B/12})}
\le q(z)\le\frac{Bz^2}{6}.
\tag{TS14}
\]
固定 \(z\ne0\) 时可取尺度一致下常数
\(z^2/[6(1+z^2/\sqrt6)]\)。

方差项精确抵消后，
\[
\frac{z^2}{2}-L(z)
=\sum_j[\lambda_jz^2-\log(1+\lambda_jz^2)].
\]
对 \(u\ge0\)，把
\(u-\log(1+u)=\int_0^u t/(1+t)\,dt\)
上下夹住，得到
\(u^2/[2(1+u)]\le u-\log(1+u)\le u^2/2\)。
于是
\[
\boxed{
\frac{Bz^4}{24(1+z^2\sqrt{B/12})}
\le\frac{z^2}{2}-L(z)\le\frac{Bz^4}{24}.}
\tag{TS15}
\]
R30 的 \(24\) 正确。\(B=0\) 或 \(z=0\) 都给相应零等式，无须除以它们。

## 7. 绝对尺度预算的确只关闭同一 scalar family

正算子 Cauchy–Schwarz、中心界 (TS8) 和 (TS14) 给
\[
\begin{aligned}
|\partial_\tau L_\tau(z)|^2
&\le z^4q_\tau(z)
\langle a_\tau,\mathsf A_{\tau,z}a_\tau\rangle_{\nu_\tau}\\
&\le z^4q_\tau(z)b_{f_\tau}(z)C_0\\
&\le \frac{C_0|z|^6}{6}B_\tau.
\end{aligned}
\tag{TS16}
\]
因此 R31 可以使用明确常数
\(|z|^3\sqrt{C_0/6}\)，与尺度无关。
若保留 \(b_*(z)\) 可进一步缩小该常数，但当前结论不需要。

现在只作条件推论。若
\(\int_{\tau_0}^\infty\sqrt{B_\tau}\,d\tau<\infty\)，则对每个固定实 \(z\)，
局部 \(C^1\) 及 (TS16) 给
\[
|L_{\tau_2}(z)-L_{\tau_1}(z)|
\le |z|^3\sqrt{C_0/6}
\int_{\tau_1}^{\tau_2}\sqrt{B_\tau}\,d\tau.
\tag{TS17}
\]
所以 \(L_\tau(z)\) 是 tail-Cauchy。
同一积分条件还给一列 \(\tau_j\to\infty\) 满足 \(B_{\tau_j}\to0\)；
不要求 \(B\) 单调或预先存在全极限。
(TS15) 在这一列上强迫 \(L_{\tau_j}(z)\to z^2/2\)，
故整个同一 scalar family 的 \(L_\tau(z)\to z^2/2\)。

最后的 law 识别没有暗用矩收敛：
\(EX_\tau^2=1\) 给紧性；
对固定实 \(z\)，
\(E e^{2zX_\tau}\le e^{2z^2}\)
给 \(e^{zX_\tau}\) 的统一可积性。
每个弱子极限因此保留 mgf \(e^{z^2/2}\)，只能是 \(N(0,1)\)。
唯一子极限推出整个标量族弱收敛；相同指数矩界再给所有标量矩收敛。

若反而这个同一探针已有非高斯极限且 \(B_\infty>0\)，
统一指数矩先保证 \(B_\tau\to B_\infty\)，
(TS14) 再使任意固定 \(z\ne0\) 的
\(\int^\infty q_\tau(z)\,d\tau\) 发散。
这核准被审稿的反向障碍表述。

以上证明不产生新的场联合分布识别、固定纯幂幅度或共形 Ward 恒等式。
更强的 \(|\partial_\tau L_\tau(z)|\le C_zB_\tau\) 只保留为另有来源的旧输入，
未在本次重新批准；若单独假设它，其积分条件的 Gaussian scalar 结论可按同一逻辑推出。

