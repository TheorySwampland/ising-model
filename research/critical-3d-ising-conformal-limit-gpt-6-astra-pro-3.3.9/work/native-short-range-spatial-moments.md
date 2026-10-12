# 原 native 短程能量的空间矩界

Ising 3.3.9。数学作者：/root/overlap_subdivision_review。2026-10-12 UTC。作者候选 NSM-author-v1，接续已经闭合的 NMT 四链；不是对旧稿的修订或新审票。有限查重固定在 main daffe5c864d86f952614a616d006c610fd778533，直接数学输入另按实际冻结身份绑定。本文和作者自读记录完整冻结后才交指定非作者审者。

## 1. 场论意义与本次实际增量

**原 NE7 的一阶统一常数仍未支付。本稿支付同一原 native 能量的更高阶矩，并保留不同于旧费用的明确尺度。** 在题定临界三维格点上，逐样本使用二点函数的空间排布，能将随机逆平方分母与点对和直接结合。无需先以全局试探能量和逆质量作 Hölder，便得到全 Gaussian 源、全部充分大实尺度、没有包含事件指标的严格低于三阶能量矩界。其费用是下文的 \(\mathcal P_R\)，并非自动等于旧 \(K_R\)。一个截断平方核估计另给严格低于二阶的费用 \(\mathcal T_R\)。特别地，真正一阶均值已经有明确上界 \(C\min(\mathcal P_R,\mathcal T_R)\)，但这个确定性上界尺度自身趋于无穷，不能称为 NE7 的常数。

还有一个保留原 marks 的加强：旧源距离机制与 NMT 下尾结合，给逆质量尾的两项最小值。它把上述矩进一步延伸到严格低于六阶、四阶，所需的 \(\eta_R\) 因子或端点对数完整列出。这里没有把一阶以上逆质量矩说成在 NMT 的尺度上统一有界。

三维点集排布和源距离机制是已有基本方法。特别是已读的旧 native-path-capacity-anchor §5.1 已使用原源距离与红外界得到 \(\sqrt{\chi_R}\) 的内禀分离尺度；本文不将该机制认领为新 current 比较。有限新增组合是：以已经审定的原 NMT 下尾为输入，在同一个随机 \(S\) 上直接估计旧 NE1 的完整有序短程和，给出两套尾界、矩范围和与 \(K_R\) 的精确费用比较。旧 NSR、OE、SMC 的容量原则或 SQ 事件均不重新计为新增。

## 2. 原始法、全源模板和已证输入

始终使用题定 \(\mathbb Z^3\) 最近邻、零场、临界耦合 \(\beta_c>0\) 的无限体积自由态 \(\mu_c\)。每条 present lattice edge 的原采样耦合都是 \(\beta_c\)。记 \(G_c(z)=E_c\sigma_0\sigma_z\)、\(Q_s=\{z:|z|_\infty\le s\}\)。对实 \(R\ge R_*\) 定义未经整体再乘常数的完整正 Gaussian 模板：
\[
\begin{gathered}
w_R(x)=e^{-|x|_2^2/(2R^2)},\quad F_R=G_c*w_R,\quad
\lambda_R=F_R(0),\quad V_R=w_R^{\mathsf T}G_cw_R,\\
\mathcal B_R=\sum_z e^{-|z|_2^2/(4R^2)}G_c(z)^2,\quad
\ell_R=\lambda_R/\mathcal B_R,\quad
K_R=R^3\mathcal B_R^3/\lambda_R^2 .
\end{gathered}
\tag{NSM1}
\]
原 Gaussian 探针的方差 \(V_R\) 是本路线的实际标准化分母；这里没有证明它等于原题所需的某个固定纯幂。

原实验先选择有序物理 marks：
\[
\pi_R(a,b)=\frac{w_R(a)w_R(b)G_c(a-b)}{V_R},
\qquad \partial n=\{a\}\mathbin{\triangle}\{b\}.
\tag{NSM2}
\]
随后抽这一原 pair-source current，保留含 \(a\) 的完整 marked odd-edge component \(S\) 及其奇边记录。法仍记为 \(Q_R\)。既有 complete-record 构造给 \(1\le N_R:=|S|<\infty\) 几乎处处。若 \(a\ne b\)，奇偶约束强制 \(b\in S\)；若 \(a=b\)，物理 mark 仍保留，空奇图对应 marked singleton。本文不换成 positive-union 分量、不加碰撞条件、不按质量偏置，也不随机改变源。

研究对象就是旧 NE1：
\[
D_R(S)=\frac{R^3}{\lambda_R N_R^2}
\sum_{\substack{x,y\in S\\|x-y|_\infty<R}}G_c(x-y),
\qquad
D_R^{\rm onsite}(S)=\frac{R^3}{\lambda_R N_R}.
\tag{NSM3}
\]
点对有序、\(x=y\) 全部保留。以下每一步都先对同一 realized \(S\) 计算；\(N_R^{-2}\) 没有被换成均值的平方。由于 \(0\le G_c\le1\)，固定 \(R\) 上还恒有 \(0<D_R(S)\le R^3/\lambda_R\)，所以任何固定阶矩在固定尺度都有限。

本稿直接采用已审 NMT5–6、NMT9–10 及其 §6 的确定性极限：
\[
\begin{gathered}
Q_R(N_R\le a\ell_R)\le\min(1,C_*a)\quad(a>0),\\
E_{Q_R}(\ell_R/N_R)^\alpha\le C_*^\alpha/(1-\alpha)
\quad(0<\alpha<1),\\
cR^3\lambda_R\le V_R\le CR^3\lambda_R,\qquad
\lambda_R^2\le CR^3\mathcal B_R,\qquad \mathcal B_R\ge1,\\
\lambda_R\longrightarrow\infty,\qquad \ell_R\longrightarrow\infty
\quad\text{沿全部实 }R\longrightarrow\infty .
\end{gathered}
\tag{NSM4}
\]
\(C_*\) 和所有模型常数固定。本文不重作 NMT 的 offcritical 比较、原 native Laplace 证明或其独立审查。

需要区分的四个确定性量是
\[
\mathcal P_R=\frac{R^3\mathcal B_R^{1/3}}{\lambda_R^{4/3}},
\qquad
\mathcal T_R=\frac{R^3\mathcal B_R}{\lambda_R^{3/2}},
\qquad
\eta_R=\frac{\lambda_R}{\mathcal B_R^2},
\qquad
\xi_R=\frac{\lambda_R}{\mathcal B_R^4}.
\tag{NSM5}
\]
\(\mathcal P_R,\mathcal T_R\) 是费用；\(\eta_R,\xi_R\) 是尺度比，不是概率或密度。除非另写条件，均不假定它们有界。

## 3. 逐样本空间估计：直接处理随机逆平方

### 3.1 从实际 CT 输入得到全局红外包络

直接读到的 CT2 是
\[
G_c(z)\le C\chi_r/r^3\quad(r=|z|_\infty\ge r_0),
\qquad
\chi_n/n^2\le C\chi_m/m^2\quad(n\ge m\ge1),
\qquad \chi_n=\sum_{z\in Q_n}G_c(z).
\tag{NSM6}
\]
滑动式应用于整数半径。固定 \(m=1\)，\(\chi_1\le |Q_1|\)，得到 \(\chi_n\le Cn^2\)。带回第一式，有限个小半径再用 \(G_c\le1\) 吸收，便有
\[
G_c(z)\le \frac{C_{\rm IR}}{1+|z|_\infty},
\qquad
\chi_s\le C(1+s)^2,
\qquad
\lambda_R\le CR^2\quad(R\ge1).
\tag{NSM7}
\]
最后一式对 Gaussian 加权和按整数 \(\ell^\infty\) 壳求和：第 \(k\) 壳至多 \(C(1+k)^2\) 个点，其总贡献至多 \(C(1+k)e^{-k^2/(2R^2)}\)，总和为 \(O(R^2)\)。这使用同一实际 \(G_c\)，没有加入未经证明的临界纯幂。

### 3.2 格点排布界

对任意非空有限集合 \(A\subset\mathbb Z^3\)，令 \(n=|A|\)。对任意 \(x\in\mathbb Z^3\) 和实 \(L\ge1\)，NSM7 与三维壳计数给
\[
\begin{aligned}
\sum_{y\in A}G_c(x-y)
&\le C_{\rm IR}
\left[
\sum_{|z|_\infty\le L}(1+|z|_\infty)^{-1}
{}+\frac{n}{1+L}
\right]\\
&\le C(L^2+n/L).
\end{aligned}
\tag{NSM8}
\]
取 \(L=n^{1/3}\)，对 \(x\in A\) 再求和。近距和不超过全和，故
\[
\sum_{\substack{x,y\in A\\|x-y|_\infty<R}}G_c(x-y)
\le\sum_{x,y\in A}G_c(x-y)
\le Cn^{5/3}.
\tag{NSM9}
\]
集合无需连通或位于宏观盒内。壳 \(z=0\) 明确包含；整数舍入只改变固定常数。

另一个估计保留同一 \(R\) 的平方核。对每个 \(x\)，Cauchy–Schwarz 直接给
\[
\begin{aligned}
\sum_{\substack{y\in A\\|x-y|_\infty<R}}G_c(x-y)
&\le \sqrt n
\left(\sum_{|z|_\infty<R}G_c(z)^2\right)^{1/2}\\
&\le e^{3/8}\sqrt{n\mathcal B_R}.
\end{aligned}
\tag{NSM10}
\]
最后一步因为该截断内 \(|z|_2^2<3R^2\)，Gaussian 权至少 \(e^{-3/4}\)。这仍包含对角。由 NSM9–10 得到同一样本内的核心支付：
\[
\boxed{\quad
D_R(S)\le C\mathcal P_R Y_R^{1/3},
\qquad
D_R(S)\le e^{3/8}\mathcal T_R Y_R^{1/2},
\qquad Y_R=\ell_R/N_R .
\quad}
\tag{NSM11}
\]
例如第一式的右侧费用正好是 \(CR^3/(\lambda_RN_R^{1/3})\)，第二式是 \(e^{3/8}R^3\sqrt{\mathcal B_R}/(\lambda_R\sqrt{N_R})\)。原 \(N_R^{-2}\) 与同一集合的点对计数在样本内结合，并非先改采样法。若 \(S\) 是 singleton，第一式在常数外恢复 \(D_R=R^3/\lambda_R\)，第二式因 \(\mathcal B_R\ge1\) 也覆盖该值。

## 4. 原 marks 的小距离尾及逆质量改进

本节完整写出旧源距离机制在当前 full Gaussian 法下所需的形式。它不使用 augmented 占据或附加 current 单调性。

令
\[
A_R(z)=\sum_a w_R(a)w_R(a+z)
=e^{-|z|_2^2/(4R^2)}
\sum_a e^{-|a+z/2|_2^2/R^2}
\le CR^3e^{-|z|_2^2/(4R^2)}.
\tag{NSM12}
\]
最后的平移 Gaussian 和对所有平移一致为 \(O(R^3)\)：逐坐标分成距平移中心的单位间隔，或按距离壳求和即可。这是确定性源自卷积，未对 marks 另行重采样。

若 \(a\ne b\)，在 \(S\) 内选择一条简单奇边路径，其长度至多 \(N_R-1\)；\(a=b\) 时同样有 \(N_R\ge1\)。因此始终
\[
N_R\ge1+|a-b|_\infty.
\]
对实 \(n\ge1\)，使用原有序 marks 的实际边际和 \(V_R\ge cR^3\lambda_R\)，得到
\[
\begin{aligned}
Q_R(N_R\le n)
&\le \frac1{V_R}\sum_{|z|_\infty\le n}G_c(z)A_R(z)\\
&\le C\chi_n/\lambda_R
\le C n^2/\lambda_R.
\end{aligned}
\tag{NSM13}
\]
把 \(n-1\) 放宽为 \(n\) 只扩大事件上界。对于 \(0<n<1\)，左侧为零。\(z=0\) 的重复 marks 项没有删除。NSM13 不是在“marks 已分离”事件上条件化后的估计。

与 NMT5 合用，同一原概率满足
\[
\boxed{\quad
Q_R(N_R\le n)\le
\min\left\{1,\frac{C\mathcal B_R n}{\lambda_R},
                 \frac{C n^2}{\lambda_R}\right\}\quad(n>0).
\quad}
\tag{NSM14}
\]
第二项归于 NMT；第三项是刚重现的源距离估计。用一个较大的固定 \(C\) 同时覆盖常数。令 \(Y_R=\ell_R/N_R\)，则
\[
\boxed{\quad
Q_R(Y_R>t)\le
\min\{1,C/t,C\eta_R/t^2\}\quad(t>0),\qquad Y_R\le\ell_R .
\quad}
\tag{NSM15}
\]
这里只在同一概率空间取两条合法上界的较小者，没有假设质量与源距离独立。

对 \(0<\alpha<2\)，定义
\[
\mathfrak M_\alpha(\eta)=
\begin{cases}
1,&0<\alpha<1,\\
1+\log_+\eta,&\alpha=1,\\
\max(1,\eta)^{\alpha-1},&1<\alpha<2,
\end{cases}
\qquad \log_+\eta=\max(0,\log\eta).
\tag{NSM16}
\]
则存在 \(C_\alpha<\infty\)，在全部实 \(R\ge R_*\) 上
\[
\boxed{\quad E_{Q_R}Y_R^\alpha\le C_\alpha\mathfrak M_\alpha(\eta_R).
\quad}
\tag{NSM17}
\]
完整证明如下。使用非负变量的层积分
\(E Y^\alpha=\alpha\int_0^\infty t^{\alpha-1}Q(Y>t)\,dt\)。
若 \(\alpha<1\)，NMT6 已直接给常数。若 \(\alpha=1\)，令 \(A=\max(1,\eta_R)\)：在 \((0,1)\) 用 1，在 \((1,A)\) 用 \(C/t\)，在 \((A,\infty)\) 用 \(C\eta_R/t^2\)，得到 \(1+C\log A+C\eta_R/A\)。若 \(1<\alpha<2\)，相同分段给
\[
E Y_R^\alpha
\le 1+\frac{C\alpha}{\alpha-1}(A^{\alpha-1}-1)
       +\frac{C\alpha}{2-\alpha}\eta_R A^{\alpha-2}
\le C_\alpha A^{\alpha-1}.
\tag{NSM18}
\]
所有积分均在原 \(Q_R\) 下，不通过另一个极限法定义。在 \(\alpha=1\) 的新对数里只出现 \(\eta_R\)，并未宣布原一阶逆矩一致有界；\(\eta_R\) 可以增大。严格上端 \(\alpha<2\) 也没有被删除。固定尺度的 \(Y_R\le\ell_R\) 保证端点及更高阶本来有限，这与一致费用是不同陈述。

## 5. 支付的能量尾、矩范围和一阶费用

**定理 NSM。** 存在固定模型常数 \(C,R_*\)，使所有实 \(R\ge R_*\)、\(u>0\) 满足
\[
\boxed{\quad
Q_R(D_R>\mathcal P_R u)
\le\min\{1,Cu^{-3},C\eta_Ru^{-6}\},
\quad}
\tag{NSM19}
\]
\[
\boxed{\quad
Q_R(D_R>\mathcal T_R u)
\le\min\{1,Cu^{-2},C\eta_Ru^{-4}\}.
\quad}
\tag{NSM20}
\]
相应地，每个固定 \(0<\theta<6\) 有第一式，每个固定 \(0<\theta<4\) 有第二式：
\[
\boxed{\quad
E_{Q_R}(D_R/\mathcal P_R)^\theta
   \le C_\theta\mathfrak M_{\theta/3}(\eta_R),\qquad
E_{Q_R}(D_R/\mathcal T_R)^\theta
   \le C_\theta\mathfrak M_{\theta/2}(\eta_R).
\quad}
\tag{NSM21}
\]
这些是无限原 native 法的无条件期望；没有 \(S\subset Q_{MR}\) 指标，没有 SQ 限制。

证明只需 NSM11、NSM15 和 NSM17。例如 \(D_R>\mathcal P_Ru\) 强制 \(Y_R>(u/C)^3\)，代入 NSM15 即为 NSM19；第二式以二次幂同理。把 NSM11 提到 \(\theta\) 次，再直接用 NSM17，便得 NSM21。没有涉及全局试探能量 \(I_R\) 的 Hölder，也无需质量与能量独立。

为避免把费用误读成统一常数，NSM21 展开如下：

| 归一化费用 | 无额外 \(R\) 因子的范围 | 中间端点 | 更高阶但保留费用的范围 |
|---|---|---|---|
| \(\mathcal P_R\) | \(0<\theta<3\) | \(\theta=3\)：\(C[1+\log_+\eta_R]\) | \(3<\theta<6\)：\(C_\theta\max(1,\eta_R)^{\theta/3-1}\) |
| \(\mathcal T_R\) | \(0<\theta<2\) | \(\theta=2\)：\(C[1+\log_+\eta_R]\) | \(2<\theta<4\)：\(C_\theta\max(1,\eta_R)^{\theta/2-1}\) |

尤其不使用 NSM13 的源距离加强，仅 NMT6 与空间排布也已给
\[
E(D_R/\mathcal P_R)^\theta\le
\frac{C^\theta C_*^{\theta/3}}{1-\theta/3}
\quad(0<\theta<3).
\tag{NSM22}
\]
对应平方核式有分母 \(1-\theta/2\)，范围 \(0<\theta<2\)。这清楚区分高于旧 \(1/3\) 的基本增量和源距离尾带来的进一步增量。

令 \(\mathcal H_R=\min(\mathcal P_R,\mathcal T_R)\)。对每个固定 \(0<\theta<2\)，由确定性地选取较小的费用，
\[
\boxed{\quad
E_{Q_R}(D_R/\mathcal H_R)^\theta\le C_\theta,\qquad
E_{Q_R}D_R\le C\mathcal H_R.
\quad}
\tag{NSM23}
\]
选择只依赖固定 \(R\) 的二点函数，不依赖抽出的记录。具体地，当 \(\mathcal H_R=\mathcal P_R\) 用 NSM22，否则用平方核式，取两常数较大者。这个一阶界无条件成立，因而也适用于旧 NE7 的同一事件。相比 \(D_R\le R^3/\lambda_R\) 的逐点上界，至少支付了明确趋零的相对因子：
\[
\mathcal H_R\le\mathcal P_R
=\frac{R^3}{\lambda_R}\ell_R^{-1/3},
\qquad \ell_R^{-1/3}\longrightarrow0 .
\tag{NSM24}
\]
这是相对粗上界的实际改进；它不是原物理能量 \(D_R\) 本身趋零的结论。

## 6. 与旧 \(K_R\) 的比较及未付的一阶常数

精确代数给
\[
\frac{\mathcal P_R}{K_R}=\xi_R^{2/3},\qquad
\frac{\mathcal T_R}{K_R}=\xi_R^{1/2},\qquad
\frac{\mathcal H_R}{K_R}
=\min(\xi_R^{2/3},\xi_R^{1/2}).
\tag{NSM25}
\]
因此，新费用可以比旧 \(K_R\) 小，也可以大。若另能证明 \(\sup_R\xi_R<\infty\)，则 NSM22 确实将原 \(K_R\) 归一化的无条件矩支付到每个 \(\theta<3\)。本文没有证明该尺度比较。没有这个额外条件，不能将 NMT 的同一 \(K_R\)、\(\theta<1/3\) 边界直接改写为同费用的 \(\theta<3\)。

所以，对原问题的准确回答是：\(1/3\) 并不是原能量在任意明确归一化下的内在矩上限；逐样本空间几何可以绕过那次 Hölder 损失。它是否只是旧 \(K_R\) 下的证明损失，本稿仍未完全判定。

新增一阶费用自身确实发散。NSM7、\(\mathcal B_R\ge1\) 与 NSM4 的 Gaussian Cauchy–Schwarz 分别给
\[
\mathcal P_R\ge cR^{1/3},\qquad
\mathcal T_R
=\frac{R^3\mathcal B_R}{\lambda_R^{3/2}}
\ge c\sqrt{\lambda_R},\qquad
\mathcal H_R\ge c\min(R^{1/3},\sqrt{\lambda_R})
\longrightarrow\infty .
\tag{NSM26}
\]
这里证明发散的是列明的确定性付款尺度，而不是 \(E D_R\)。增大的上界不证明原均值发散；它只说明不能把 NSM23 的右侧称为一致常数。

### 6.1 仅作条件校准的两侧幂律

若额外假设 \(G_c(z)\asymp(1+|z|_\infty)^{-p}\)，\(1<p\le3/2\)，壳求和给下表。该假设不用于 NSM6–26；本文不确定原临界指数。

| 确定性量 | \(1<p<3/2\) | \(p=3/2\) |
|---|---|---|
| \(\lambda_R\) | \(R^{3-p}\) | \(R^{3/2}\) |
| \(\mathcal B_R\) | \(R^{3-2p}\) | \(\log(2+R)\) |
| \(K_R\) | \(R^{6-4p}\) | \(\log(2+R)^3\) |
| \(\mathcal P_R\) | \(R^{2p/3}\) | \(R\log(2+R)^{1/3}\) |
| \(\mathcal T_R\) | \(R^{(3-p)/2}\) | \(R^{3/4}\log(2+R)\) |
| \(\eta_R\) | \(R^{3p-3}\) | \(R^{3/2}/\log(2+R)^2\) |
| \(\xi_R\) | \(R^{7p-9}\) | \(R^{3/2}/\log(2+R)^4\) |

每个表格项表示 \(\asymp\)，不是等式。前两行由三维壳权分别为 \(r^{2-p}\)、\(r^{2-2p}\) 得到，后五行只是代入定义。在这个附加假设内，\(p<9/7\) 时新一阶费用 \(\mathcal H_R\) 比 \(K_R\) 少一个正幂；\(9/7<p\le3/2\) 时反而更大。\(p=9/7\) 为同阶。这个分界说明为什么不能省略 NSM25 的实际二点尺度比较。

## 7. 原 NE7、第四振幅与全部实尺度

旧 NE7 所用的原事件仍是
\[
\mathcal A_R=
\left\{S\subset Q_{M_0R},\quad
\lambda_R^{-1}\sum_{x\in S}w_R(x)>b_0/\mathcal B_R\right\},
\qquad Q_R(\mathcal A_R)\ge\eta_0>0,
\tag{NSM27}
\]
其中 \(M_0,b_0,\eta_0\) 已由旧 NSR28 固定。本文没有替换这个事件。NSM23 给
\[
E_{Q_R}[\mathbf1_{\mathcal A_R}D_R]\le C\mathcal H_R,
\qquad
\sup_{R\ge R_*}E_{Q_R}[\mathbf1_{\mathcal A_R}D_R]<\infty
\quad\text{仍未证明}.
\tag{NSM28}
\]
旧 NE5 的远距约化、NSR 的原正容量比较和 NE7 到 Binder 的充分方向保留其旧归属。本稿不再制造另一项未付的容量条件，也没有取得原
\[
B_R^{(4)}
=3-E_c\left(\frac{\sum_xw_R(x)\sigma_x}{\sqrt{V_R}}\right)^4
=2\delta_R,\qquad
\delta_R=\frac{3V_R^2-E_c(\sum_xw_R(x)\sigma_x)^4}{2V_R^2}
\]
的固定正下界。

所有无限法均先固定实 \(R\) 与完整源模板，按已有 finite-free complete-record 与 summable-source passage 得到原 \(Q_R\)。NSM8–11 对每个有限集合直接成立；NSM12–13 使用这一原 law 的精确 endpoint 边际。随后才在已构造的同一 law 上积分尾，最后让 \(R\) 遍历全部充分大实数。若需要回到有限外图验证固定尺度的能量 passage，可先用 \(0\le D_R\le R^3/\lambda_R\) 和 complete-record TV，再对每个有限记录使用有限点二点函数收敛；不需无界能量的未经控制极限交换。本文没有宣称 translation-invariant 红外界直接作用于有限盒的自身 \(\lambda_{R,H}\)，也没有要求一个对增长 \(R\) 一致的外图阈值。

Gaussian 是当前正振幅路线的固定正源探针。原 input/problem.md 对全部实 Schwartz 混合矩的要求没有缩减。固定 \(c>0\)、固定纯幂 \(\Delta\in(1/2,1)\)、全部正实 mesh 的无子列唯一非 Gaussian 场极限、OS、cluster、光滑分离核、规定二点规范化以及完整有限定义域 Möbius/SCT 协变仍属于原 OPEN 联合目标。

## 8. 实际来源、查重和形成角色

### 8.1 直接输入及已闭合 NMT 四链

下表记录实际阅读，而不是把来源的祖先账目转作本人的阅读。精确本地路径、bytes/LF/SHA256 和 Git blob 全部由配套 author-freeze JSON 绑定。

| 来源 | Git blob | 真实读深和本文用途 |
|---|---|---|
| NMT 主稿 | 5ad7e458f64370f09736db1a2f332cbbea56b368 | 本人作为旧稿作者已全文自读全部 596 LF；本轮又读 1–155、396–596。采用 NMT5–6、9–10、§6 的 \(\lambda_R,\ell_R\to\infty\)，并对照 NMT27–31 的旧矩费用与 OPEN 范围。 |
| NMT author-freeze | 980aa4c9e9bf49132ab6d9caf9d53b36f62de467 | 旧稿最终全部 624 LF 实际自读，保留其 24 件来源与保护件原账。本文不重列成新增全文祖先阅读。 |
| NMT 完整最终审票 | 539946c98bb037f269db8c680631ba2e52880add | 本人已亲自全文读最终 489 LF 并实际接受；原审者 /root/source_split_review 为 NMT 非贡献者，虽是 QTM/QFM 作者，角色已披露。该票只审 NMT，不是本文的新票。 |
| NMT 实际作者接收 | 7dddda07081fafadf8cc76fbbc1e237fb2a1bbf7 | 本人所写并完整自读的最终 101 LF；parent 已全文采用四链，0 额外票。本轮未修改任一件。 |
| CT 主稿 | 2b6493be12992cd915ec327625fee959b443fab1 | 已有直接范围 1–150／243 LF，本轮完整重读同一 1–150。采用 CT2 的 MMS/滑动 IR 和 CT4 的 Gaussian 比较；CT1–9 完整在这个范围。后半、CT 独审和接收未全文读，不扩大。 |
| NSR 主稿 | 9c8cc1e49bb6b2d27d25e730c8225e567921865b | 前轮与 NMT 形成期已全文 499 LF；本轮重新读 156–230 并作定向检索。NSR17 的 \(p=1\) 未归一化占据上界不是 NSM21 的归一化能量矩。原事件、法与容量接口按旧完整已读合同。 |
| NSR 审票／scope／source | 613a684cac8687883b5c3f3e448aa4c054345a80；ac070ae69b7efc55fb8e892d0681343621e1b0fc；ff6f4be1dfca8c92eededa037c66bc99e27aac1f | 前轮分别全文 420／100／175 LF，含真实修订与作者接收。此轮只复核身份，不重复票；旧数学 blob 的既有 404 限制不被抹去。 |
| 旧 NE 候选 | 75d39f5daf4901c0fd90d7eeca48bb3f86bc4605 | 本人旧形成／自读，本轮又完整读 245 LF。它至今不是一张独立审定票；只精确标识原 NE1/NE7 与旧确定性远距推论。 |
| OE/NP 接口 | bf4bbfe71cf89deeeff27189ce5060a77aa0820f | 前轮全文 240 LF；本轮读 95–142 并定向检索。IW8 的 \(r<1/3\) 为 augmented/occupied 的 SQ 极限归一化 Riesz 能量；不搬给本法、不当作新结果。 |

CT 的 ADC/MMS 原始论文及 NMT 的 NO/NL 等祖先本轮没有重新打开。实际使用的 CT2 合同已直接读到；NSM7 给出的只是该合同的短推论。未将他人的 primary-source 审读转成自己的新全文阅读。

### 8.2 固定 daffe5c… 的定向查重

新 GET 只读 3.3.10 与 3.3.2 的直接 work tree；3.3.3 work tree 沿用刚冻结 intake 的已取 metadata。它们的树身份分别为 165b64ea1f37da84256c5c3667a315f6642d141f、847d38ced6984fd55b032654cdb9acab28056b1a、777fdeee0722d14c177433eabf92d44ce8aaf5c8，均未截断。文件名筛选只用于导航，不作未读数学结论。

| 新只读缓存 | exact Git blob | 本人的新阅读与限定比较 |
|---|---|---|
| same-sq-native-mass-and-capacity.md | a2945c8e5a903866bf181d972cb46f701180bded | 全文 315 LF，分 1–170、171–315。SMC4/19–21 的 native mass/实际容量试验与旧 SQ 费用均明确；没有把其 SQ 事件当作 all-real 矩。其独审和实际接收本轮未读。 |
| signed-native-energy-geometric-obstruction.md | 14084a4d111471ea6214b54fd8a2af88fd424c72 | 全文 307 LF，分 1–170、171–307。SE 的实际 signed predictor clump 上界及附加幂律下可容许记录，不能推出原随机 \(D_R\) 的概率反例。其 row-sum/非负测试先行归属保留；独审和实际接收本轮未读。 |
| native-path-capacity-anchor.md | 8dc8f628fd6fa2c43707e0d29645d638d53ac6fd | 连续 1–305／477 LF；另见过定向搜索的若干后段行，不称全文。§§1–5.1 完整，尤其原 marks、路径、IR 和 \(\sqrt{\chi_R}\) 源距离机制；本文将这一先行机制重现为 NSM13，不声称新发现。其余完整证明、独审、实际接收未新读。 |

三件缓存保持远程原 bytes，路径位于 nsm-source-daffe5c/。表内主稿的顶部采用状态不被转换成本文已经读过其审票或新增一票。新稿的数学依赖为 NMT 与已直接读到的 CT 接口；三件 peer 主稿用于具体查重和归属，未采用未读的附加结论。旧 NE 中只有 1–120 LF 的 unit-2 native-energy-independence 阅读也未扩大。

本次不是全库或文献优先权检索。在上述明确范围，NSR/SMC 已有试探能量、容量和 native 质量事件，OE 已有另一 law/SQ 范围的归一化分数矩，PC 已有原源距离证书。本文只把 NSM11、14–26 的同法直接能量尾、显式矩费用与比较作为当前新增推导；其中使用的格点壳计数、Cauchy–Schwarz、层积分本身当然不是新一般工具。

### 8.3 形成、自读与执行边界

全部 NSM 新推导由 /root/overlap_subdivision_review 独立形成。Parent 指定原 NE1/NE7、随机逆平方、ordered/onsite、full Gaussian、all-real 与不得改旧件的范围，并提出检查旧 Hölder 损失；未在冻结前打开正文或提供本文证明步骤。先前给 repeated_sector_bounds 的 CM 三件身份仅为已发表来源定位，与本文形成无关。没有请求其他作者参与推导。

本稿形成发生在 NMT 完整独审和实际作者接收闭合以后，不向 NMT 形成历史回填本文的源距离或空间矩步骤。NMT 四链、旧 NE、两个 batch26 intake 冻结件和 repo／remote 均保留原字节。没有读取未冻 size/core、source_split_review 的未冻稿、TCP/C4D 正文或作者的新 cycle 稿。

数学核查是以上完整解析推导和手工尺度代数；没有模拟、枚举、CAS、数值拟合或形式证明器。Python 仅经 uv run --no-project python 用于保存和字节身份。作者在正文写定后实际完整回读，再生成配套 freeze；其最后全部字段亦实际回读。作者自读不是独审票；本候选送审时指定非作者新票数为 0。任何需改正文的后续意见应产生另版，保留这两件冻结对象。
