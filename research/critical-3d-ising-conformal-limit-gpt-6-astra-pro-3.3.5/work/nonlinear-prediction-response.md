# 原生自旋记录的非线性预测预算

日期：2026-10-08。单元 Ising 3.3.5，第十二批。作者：nonlinear_frontier。状态：作者证明完成，交叉复核待接续。原三维临界 Ising 非高斯共形全标度极限未解决。

本稿把已发表的原 native 磁化预测界接到完整非线性目标上，并给一个实际有限最近邻铁磁图中的反例：即使一个确定线性 score 精确保留指定正磁化的完整条件均值，也可能丢掉该磁化的偶 Lipschitz 条件响应。因此，真正的嵌套自旋记录与有限线性 coarsening 具有不同的可用结论。

所有原模型推论使用题面的无限临界自由态、原完整 Gaussian 源和原 native current 取样。自旋样本与用于选择观察集的 current 记录独立；没有把它们换成一个未定义的联合 spin–current 条件律。出处和读取范围见 [source](../input/nonlinear-prediction-source.json)。

## 1. 采用的输入和本稿的新组合

源快照为 c371505fb782c56d8dc9994101c4b30b297c3179。

| 名称 | 实际读取及用途 |
|---|---|
| [NP][NP] 与 [NP review][NPR] | 全文读取。重建 NP1–NP15 的确定集合 hitting／posterior 比较、原 native／augmented 密度及 §7 的固定源极限次序。NP17–NP30 的两 hub 应用也已读取，但本稿不采用其新增 gluing 上界。 |
| [CP][CP] 与 [CP review][CPR] | 全文读取。重建条件投影连续性、固定噪声 passage、CP15 及其没有证明 CP17 的边界。 |
| [BL][BL] | 全部 207 行读取。单调热浴耦合、二进制 reveal 和有限网格的条件 law 升级是明确复用的方法。BL 的 DSS／CR 预算不是本稿新引理的前提。 |
| [本单元 scalar-contact](scalar-contact.md) §2 | 带重复标签的有限 Wick 上界重建；只用该有限不等式，不采用其条件连续核结论。 |
| [Aizenman 2022][A22] Proposition 7.2 | 重开原文，核对普通 Wick 上界及其剩余因子的地位。本稿只使用左侧不等式。 |
| [Duminil-Copin–Panis][DCP] (1.1)–(1.6) | 重开原文，核对原自由态定义和三维实际点态红外上界。 |

NP 对 HP／NA 的有限恒等式、固定源 current 构造及双真空无无限分量输入有清楚的前提链。本稿直接核对 NP 的证明及限域使用，不将 HP、NA、SV、原 DSS 的所有历史稿件登记为本次重新全文审查。BL 的耦合方法和 NP 的物理四阶桥接均予以信用；这里不主张历史首创。

本稿新增的可复核内容是：

1. 在同一 pin history 上保留真实线性 martingale 增量，得到不含 DSS 上预算的非线性投影收缩；
2. 与原 native 预测定理组合，得到整个磁化 posterior law、全部固定 posterior 矩及非线性 witness 的四阶预算；
3. 一个适用于实际完整 Gaussian 源的少量微观自旋观察预算；
4. 正磁化、连通六顶点最近邻铁磁树上的确定线性 score 反例，以及有符号目标的四圈反例。

## 2. 同一自旋记录中的精确 martingale 收缩

先取任意有限两体铁磁 Ising 图，所有耦合有限且非负；外场可有任意符号。对确定观察集 T，记

\[
P_TU=E[U\mid\sigma_T].
\]

令正线性目标为 X=\(\sum_x v_x\sigma_x\)，其中 \(v_x\ge0\)。若 \(f:\mathbb R\to\mathbb R\) 为 L-Lipschitz，则对所有确定 \(T\subseteq U\)，

\[
\boxed{
\|P_Uf(X)-P_Tf(X)\|_2^2
\le L^2\|P_UX-P_TX\|_2^2.
}
\tag{NPR1}
\]

常数恰为一；f 不必单调、奇或有界。有限图上 X 有界，所以涉及的随机变量均可积。

### 2.1 有序耦合和真正的线性跳跃

先观察 T，再按任一确定顺序观察 U 中余下的自旋。在某一步，固定已经看到的全部 pin pattern，下一自旋为 \(\sigma_i\)。把两个剩余 Gibbs law 分别条件于 \(\sigma_i=+1\) 和 \(-1\)。

用同一个站点选择和同一个 uniform 数驱动热浴更新。单点 plus 概率

\[
\frac{1+\tanh(h_x+\sum_yJ_{xy}\sigma_y)}2
\]

随每个相邻自旋增加。共同的混合正负 pins 不破坏这个顺序。有限链的任一平稳耦合极限因而给 \(\sigma^+\ge\sigma^-\) 的耦合。由 \(v\ge0\)，

\[
\begin{split}
|E[f(X)\mid +,\mathrm{past}]
 -E[f(X)\mid -,\mathrm{past}]|
&\le L E|X(\sigma^+)-X(\sigma^-)|\\
&=L\{E[X\mid +,\mathrm{past}]
       -E[X\mid -,\mathrm{past}]\}.
\end{split}
\tag{NPR2}
\]

最后一项是同一个实际条件 law 的正线性跳跃。此处没有将其放大成未 pin 的二点势。

记两个条件半差为 \(b_f,b_X\)。给定过去，下一步 Bernoulli 概率为 p，条件均值为 \(m=2p-1\)，则

\[
\Delta_f=b_f(\sigma_i-m),\qquad
\Delta_X=b_X(\sigma_i-m),\qquad
|b_f|\le Lb_X.
\tag{NPR3}
\]

所以两个 Doob martingale 有可预见的逐步关系
\(\Delta_f=c_i\Delta_X\)，\(|c_i|\le L\)；在 \(b_X=0\) 时二者增量都为零。条件平方后求和，利用不同 martingale 增量的正交性，恰得 NPR1。这里不调用额外的 martingale 变换不等式。

同一证明允许一个只依赖既见 pins 及独立随机种子的有限自旋 reveal 算法。它不允许先偷看未观察自旋，再利用选择集合本身编码那部分信息。

### 2.2 有限向量与正包络

令 \(X_j=\sum_x a_{j,x}\sigma_x\)，系数可有符号。若

\[
|F(u)-F(v)|\le\sum_j\ell_j|u_j-v_j|,
\qquad
\sum_j\ell_j|a_{j,x}|\le C v_x,
\tag{NPR4}
\]

则同一有序耦合给

\[
\boxed{
\|P_UF(X_1,\ldots,X_m)-P_TF(X_1,\ldots,X_m)\|_2^2
\le C^2\|P_UX-P_TX\|_2^2.
}
\tag{NPR5}
\]

取绝对系数发生在底层自旋耦合之后。右端保留正包络 X 的实际条件投影，不能换成某个有符号目标的真实方差。

若一对随机集合 \(T\subseteq U\) 与自旋独立，则先条件于这对集合，再积分，NPR1 和 NPR5 原样成立。额外记录决定集合的完整独立几何信息，也不会改变自旋条件 law。

## 3. 原 native 记录与四阶缺陷

现在回到原无限临界自由态。对每个实数 \(N\ge1\)，固定

\[
w_{N,x}=e^{-|x|^2/(2N^2)},\qquad
M_N=\sum_xw_{N,x}\sigma_x,\qquad
V_N=E M_N^2,\qquad X_N=M_N/\sqrt{V_N}.
\tag{NPR6}
\]

\[
\delta_N=\frac{3-E X_N^4}{2},\qquad
B_N=2\delta_N,\qquad
\theta_N=2\delta_N-\delta_N^2\in[0,1].
\tag{NPR7}
\]

NPR6 是逐尺度真实方差规范，不是原题所要求的固定纯幂规范。

按原有序端点律 \(w_{N,a}w_{N,b}G_{ab}/V_N\)（包括 \(a=b\)）抽取一个 sourced current，并保留其完整带物理 marks 的 odd component。其顶点集记 S_N，完整记录记 C_N。这个是 NP 的原 native law Q；它不是两个 sourced-plus-vacuum 分量的交集律。

这里的 native 分量取自第一 current 的 odd-edge 图；当 \(a=b\) 时，保留同一物理根上的两重 marks，并取该根的完整连通分量。根允许孤立，不要求图中存在奇度顶点；marks 的 parity 抵消后，空 parity／真空源通道仍保留。该约定与 [NA 的原定义和 physical avoidance 段](https://github.com/TheorySwampland/ising-model/blob/c371505fb782c56d8dc9994101c4b30b297c3179/research/critical-3d-ising-conformal-limit-2/msg/native-augmented-collision.md) 一致，不把 odd-edge 分量换成正支撑或 augmented 分量。

在一个独立的原自旋样本上观察

\[
\mathcal R_N=\sigma(C_N,\sigma_{S_N}).
\]

既然 current 记录独立于这份自旋，\(E[X_N\mid\mathcal R_N]\) 就是先对确定集合 S 计算的原自旋 predictor，再代入 S=S_N。NP 给

\[
a_N:=E\left|E[X_N\mid\mathcal R_N]\right|^2
\le\theta_N.
\tag{NPR8}
\]

这里采用 NP 的完整非线性条件均值上界，并不是把其 Schur 线性最优值当成完整 posterior。

为便于独立核对该桥接，NP 的有限结构为

\[
\mathcal P_v(T)\le v^{\mathsf T}H(T)v,\qquad v\ge0,
\]

其中 \(H_{ab}(T)=G_{ab}\mathbb P^{ab,\varnothing}(K\cap T\ne\varnothing)\)。差为逐项非负的条件配分比方差和；只在非负端点权下求和。给定一个 native 记录，设 \(s=V_{H\setminus S}/V_H\)，则实际 augmented hit 概率 h 与实际两 sourced current 的物理 meeting 概率 \(\rho\) 满足

\[
1-h=sE a^2,\qquad
1-\rho=sE(ab),\qquad 0<a\le b\le1.
\]

故 \(h\le2\rho-\rho^2\)，墓地支路 s=0 时二者都是一。按原 Q 平均并用 Jensen，得到 NPR8。两种完整 inside-record 密度 s a² 与 s ab 没有互换。

将 NPR1 取空集作为起点，条件于 C_N 后积分，得到本稿主要非线性结论：

\[
\boxed{
E\left|E[f(X_N)\mid\mathcal R_N]-E f(X_N)\right|^2
\le \operatorname{Lip}(f)^2a_N
\le \operatorname{Lip}(f)^2\theta_N.
}
\tag{NPR9}
\]

它覆盖偶目标，如 \(|X_N|\)、\(\cos(tX_N)\) 和固定裁剪后的平方；不要求 f 是观察 spins 的低次多项式。

### 非线性 witness

对任意 \(\mathcal R_N\)-可测实随机变量 Z，\(\operatorname{Var}Z\le1\)，以及 \(\operatorname{Lip}(f)\le L>0\)，

\[
|\operatorname{Cov}(f(X_N),Z)|^2\le L^2\theta_N.
\]

因此，设 \(r_N=|\operatorname{Cov}(f(X_N),Z)|^2/L^2\)，则

\[
\boxed{
\delta_N\ge1-\sqrt{1-r_N}\ge r_N/2.
}
\tag{NPR10}
\]

任意实际一致正的这种协方差 witness 足够给原 B_N 一致正下界。其存在尚未证明。允许 Z 含全部原 native 几何和全部被观察 spins；没有把几何记录本身与自旋耦合。

## 4. 完整 posterior law 和全部固定 posterior 矩

令 \(\nu_N^{\mathcal R}\) 为 X_N 给定 \(\mathcal R_N\) 的条件 law，\(\nu_N\) 为 X_N 的无条件 law。

普通带重复标签 Wick 上界与零场对称性给

\[
E X_N^{2k}\le(2k-1)!!,\qquad
E e^{tX_N}\le e^{t^2/2},\qquad
P(|X_N|>u)\le2e^{-u^2/2}.
\tag{NPR11}
\]

例如 mgf 由非负的 cosh 级数逐项求和得到；固定 N 的完整源先用绝对可和截断。这里没有假定 X_N 已有 Gaussian 极限。

### 4.1 一个明确的 Wasserstein 预算

对 \(0<\theta_N\le1\)，有绝对常数 C，使

\[
\boxed{
E W_1(\nu_N^{\mathcal R},\nu_N)
\le C\{\theta_N\log(e/\theta_N)\}^{1/4}.
}
\tag{NPR12}
\]

在 \(\theta_N=0\) 时右端按连续方式定义为零。

证明使用一维 CDF 公式并保留随机 supremum 的次序。取独立 uniform 随机数 U 于 [-1,1]。把两 law 都卷积 hU，卷积引起的两个 \(W_1\) 误差之和至多 h。对每个实 t，

\[
f_{t,h}(x)=P(x+hU\le t)
\]

是 \(1/(2h)\)-Lipschitz。NPR9 因而控制两平滑 CDF 的差的期望绝对值为 \(\sqrt{\theta_N}/(2h)\)。在 [-R,R] 内积分，并用条件 law 的平均正好等于原 law，得到

\[
\begin{split}
E W_1(\nu_N^{\mathcal R},\nu_N)
&\le h+\frac{R\sqrt{\theta_N}}h
 +2E(|X_N|+h-R)_+ .
\end{split}
\tag{NPR13}
\]

这是确定的 CDF 积分估计，没有把每个固定 Lipschitz test 的 L² 界直接交换成随机选择 test 的界。由 NPR11，最后一项至多
\(4\int_{R-h}^{\infty}e^{-u^2/2}du\)（当 \(R>h\)）。

当 \(\theta_N\) 充分小时，取
\(R=4\sqrt{\log(e/\theta_N)}\)、
\(h=\sqrt R\,\theta_N^{1/4}\le1\)。
前两项相等到常数，尾项更小，得到 NPR12；余下紧参数区间用
\(E W_1\le2E|X_N|\le2\) 放大统一常数即可。

所以若 \(\delta_N\to0\)，整个原 native 磁化 posterior law 在平均 \(W_1\) 中退化到无条件 law，而不仅是一个条件均值退化。

对任何有限或可数 action 集、统一有界且一-Lipschitz 的实损失 \(\ell(a,x)\)，条件 Bayes 值取可测的下确界。观察 \(\mathcal R_N\) 相比完全不观察的 Bayes 风险收益满足

\[
0\le \mathrm{Risk}_{\varnothing}-\mathrm{Risk}_{\mathcal R_N}
\le E W_1(\nu_N^{\mathcal R},\nu_N).
\tag{NPR14}
\]

这给非线性决策形式的正幅度充分 witness；它不涉及任意微观不连续损失或两个实验的原始记录 TV。

### 4.2 固定幂次

对每个固定整数 \(k\ge1\)，

\[
\boxed{
E\left|E[X_N^k\mid\mathcal R_N]-E X_N^k\right|^2
\le C_k\theta_N\{\log(e/\theta_N)\}^{k-1}.
}
\tag{NPR15}
\]

\(\theta_N=0\) 时同样使用连续零值约定。

证明把 \(x^k\) 替换成
\(f_{k,R}(x)=\operatorname{clip}_{[-R,R]}(x)^k\)，其 Lipschitz 常数为 \(kR^{k-1}\)。由 NPR11，

\[
E e^{X_N^2/4}\le\sqrt2,\qquad
\|X_N^k-f_{k,R}(X_N)\|_2^2
\le C_ke^{-R^2/8}.
\]

第一式可另取标准 Gaussian Z，写成 \(E_ZE_Xe^{ZX_N/\sqrt2}\) 后使用 mgf 界。条件期望收缩和均值的同一个 L² 误差给

\[
\|P_{\mathcal R_N}X_N^k-E X_N^k\|_2
\le kR^{k-1}\sqrt{\theta_N}+C_ke^{-R^2/16}.
\]

取 \(R^2=16\log(e/\theta_N)\) 后平方即得 NPR15。这里 k 固定；不声称任何随 N 增长的观察自旋多项式次数尾估计。

## 5. 一族原磁化 probe 的条件 law

对固定 \(f\in C_c^\infty(\mathbb R^3)\)，定义同源规范

\[
\Psi_N(f)=V_N^{-1/2}\sum_x f(x/N)\sigma_x,\qquad
c_f=\sup_{u\in\mathbb R^3}|f(u)|e^{|u|^2/2}<\infty.
\tag{NPR16}
\]

于是 \(|f(x/N)|\le c_fw_{N,x}\)。对一个有限向量
\(\Psi_N(f_1),\ldots,\Psi_N(f_m)\)，NPR5 和 NPR8 给

\[
E\left|P_{\mathcal R_N}F(\Psi_N(f_1),\ldots,\Psi_N(f_m))
 -EF(\Psi_N(f_1),\ldots,\Psi_N(f_m))\right|^2
\le\left(\sum_j\ell_jc_{f_j}\right)^2\theta_N.
\tag{NPR17}
\]

这包含有符号的紧支磁化 probe，但其预算使用同一个正 Gaussian 包络。

更具体地，选一个确定可数 probe 族 \(f_j\)，以及
\(a_j>0,\ \sum_ja_j\le1,\ C_0=\sum_ja_jc_{f_j}<\infty\)。
令

\[
Y_N=(\tanh\Psi_N(f_j))_{j\ge1}\in[-1,1]^{\mathbb N},
\qquad d(y,y')=\sum_ja_j|y_j-y_j'|.
\tag{NPR18}
\]

这个是固定紧度量空间。其一-Lipschitz、在零点取零的函数类具有每个精度 \(\eta>0\) 的有限一致网格；记其大小 \(M_\eta\)。先截断坐标，再用 NPR17，然后取坐标数极限，得到每个该类 test 的条件均值方差至多 \(C_0^2\theta_N\)。

若 \(\mathcal D\) 是这个紧空间上的 Lipschitz 概率度量，则同 BL 的有限网格步骤给

\[
\boxed{
E\mathcal D(\operatorname{Law}(Y_N\mid\mathcal R_N),
                    \operatorname{Law}(Y_N))^2
\le8\eta^2+2M_\eta C_0^2\theta_N.
}
\tag{NPR19}
\]

固定网格再取尺度极限，最后 \(\eta\downarrow0\)。故 \(\delta_N\to0\) 时，整个声明的可数 probe 坐标的 posterior law 丧失信息。若 \(Z_N\) 是任一由 \(\mathcal R_N\) 可测获得的固定 Polish 空间坐标，且 \((Y_N,Z_N)\) 沿某子列联合收敛，则极限 Y 与 Z 独立：先用 NPR19 对固定 Lipschitz test 和有界连续 \(g(Z_N)\) 分解，再用紧空间上的一致逼近。

这里没有构造完整 \(\mathcal S'\) law 或证明其唯一性。一般 Schwartz f 未必逐点被一个 Gaussian profile 支配，不能把 NPR16 的具体正包络条件省略。原题的全部 Schwartz 强拓扑义务仍在本稿之外。

## 6. 少量微观 spins 的实际观察预算

这一项使用原模型实际三维红外上界 \(G(z)\le C/(1+|z|)\)，没有 \(\delta_N\to0\) 假设。

写 \(F_N(x)=\sum_yw_{N,y}G(x-y)\)。G 是正定函数，离散 Gaussian 的 Fourier 变换非负；卷积的谱测度为 \(\widehat w_N\,d\widehat G\)，故 \(F_N\) 正定。因此

\[
0\le F_N(x)\le F_N(0)\le CN^2.
\tag{NPR20}
\]

最后一步是三维壳层的红外求和。Gaussian 卷积精确给

\[
\begin{split}
V_N
&=\sum_rG(r)e^{-|r|^2/(4N^2)}
          \sum_xe^{-|x+r/2|^2/N^2}\\
&\ge cN^3\sum_rG(r)e^{-|r|^2/(2N^2)}
=cN^3F_N(0).
\end{split}
\tag{NPR21}
\]

中间的 theta 和对所有实 N≥1 及中心平移一致下界为 cN³；逐坐标取距中心至多 N 的整数即可。正 Fourier 性也可由 Gaussian Fourier 积分周期化直接验证。

对任何确定有限观察集 T，NP 的 hitting 上界与 singleton 恒等式给

\[
\operatorname{Var}(E[X_N\mid\sigma_T])
\le\min\left\{1,\frac1{V_N}\sum_{z\in T}F_N(z)^2\right\}
\le\min\{1,C|T|/N\}.
\tag{NPR22}
\]

首个不等式只是同一完整 rooted component 的 hitting 并集界，每个 singleton 的质量是 \(F_N(z)^2\)。重复端点已留在源和里。

若 T_N 由一个独立 current 几何记录选择（不必包含在 native 中），再观察其中的 spins，则 NPR9 的同一证明给

\[
\boxed{
E|P_{(T_N,\sigma_{T_N})}f(X_N)-Ef(X_N)|^2
\le C\operatorname{Lip}(f)^2
          E\min\{1,|T_N|/N\}.
}
\tag{NPR23}
\]

额外的独立几何信息可保留在记录中。当 \(|T_N|/N\to0\) 依概率时，右端趋零，不需要 \(|T_N|\) 的一致可积性。因此固定个数或 o(N) 个微观自旋无法产生本稿所需的一致正非线性 witness；必须保留更集体的观察内容。

这不是对固定个数宏观 coarsened 变量的障碍：一个宏观边界平均可以包含很多微观自旋。CP 的有限坐标数与这里的微观 spin 个数不能混用。

## 7. 原生观察与实际分离边界之间仍差什么

令 \(\Gamma_N\) 为一个确定有限格点边界，并取
\(T_N=S_N\cap\Gamma_N\)。把独立 C_N 附加到完整边界记录；这不改变其自旋条件期望。对一个由 NPR4 的正包络控制的目标 U_N，设包络常数为 C，定义

\[
e_{\Gamma,N}=\operatorname{Var}(E[U_N\mid\sigma_{\Gamma_N}]),
\quad
r_N=\left\|E[U_N\mid\sigma_{\Gamma_N}]
       -E[U_N\mid C_N,\sigma_{T_N}]\right\|_2^2.
\]

真正的嵌套投影和 T_N⊂S_N 给

\[
\boxed{
r_N\ge e_{\Gamma,N}-C^2\theta_N.
}
\tag{NPR24}
\]

当 \(C>0\) 时，等价地，一个实际严格正的恢复差
\((e_{\Gamma,N}-r_N)/C^2\) 通过
\(\delta_N\ge1-\sqrt{1-(e_{\Gamma,N}-r_N)/C^2}\)
给正四阶幅度。\(C=0\) 时目标是常量，没有正恢复差，故不作此除法。该恢复差本身就是 T_N 所保留的实际正能量；它尚未有新的正下界。

若 \(\Gamma_N\) 确实分离 U_N 的内侧源与另一个外侧目标 W_N，有限格点 Markov 性和 Cauchy–Schwarz 给

\[
e_{\Gamma,N}\ge
\frac{\operatorname{Cov}(U_N,W_N)^2}{\operatorname{Var}W_N}.
\]

由此得到显式的必要恢复误差

\[
r_N\ge
\frac{\operatorname{Cov}(U_N,W_N)^2}{\operatorname{Var}W_N}
-C^2\theta_N.
\tag{NPR25}
\]

分母为零时不取商。一般完整 Gaussian X_N 同时覆盖内外区域，不能直接把它称为这里的内侧目标；应使用 NPR16 的确在内侧支撑的 probe 和它的正包络常数。

NPR24–NPR25 解释了 CP 的未证项：native record 本身不具分离域的 Markov 性。即使 \(\delta_N\to0\) 使其对声明的磁化坐标完全丧失信息，也未把完整分离边界的 posterior 传到这些坐标上。若实际边界仍有严格正的预测能量，那么它与 native 子记录的恢复误差必须保持正，除非先获得正四阶幅度。

## 8. 两个实际有限图的失效例

### 8.1 有符号源不能替换正包络

取四圈 \(0\!-\!1\!-\!2\!-\!3\!-\!0\)，共同耦合 \(\tanh J=1/3\)，零场。令
\(X=\sigma_0-\sigma_2\)，观察 \(T=\{1,3\}\)。两未观察 spins 具有相同的条件均值，因此

\[
E[X\mid\sigma_T]=0.
\]

但 \(f(x)=|x|\) 是一-Lipschitz，并且

\[
\operatorname{Var}(E[|X|\mid\sigma_T])
=\frac{1296}{42025}>0.
\tag{NPR26}
\]

直接计算如下。若两观察 spins 相同，则两个未观察 spins 独立、共同均值为 \(\pm\tanh(2J)=\pm3/5\)，所以
\(E[|X|\mid\mathrm{same}]=16/25\)；若相反，该值为一。两类概率为 \(25/41\) 与 \(16/41\)，给出 NPR26。

这是一个有限最近邻正耦合图。它排除把 NPR1 的右端任意换成有符号 X 的真实条件均值增量；没有反驳保留正包络的 NPR5。

### 8.2 确定最优线性 score 也能遗漏偶 posterior

取 \(\mathbb Z^3\) 的以下六顶点诱导子图：

\[
u=(0,0,0),\ v=(1,0,0),\
a=(0,1,0),\ b=(0,0,1),\
c=(1,-1,0),\ d=(1,0,-1).
\]

边恰为 \(uv,ua,ub,vc,vd\)，是连通最近邻树。所有边具有共同 J>0。正目标为
\(X=\sigma_u+\sigma_v\)，观察四叶边界
\(\Gamma=\{a,b,c,d\}\)。

令
\(s_L=\sigma_a+\sigma_b,\ s_R=\sigma_c+\sigma_d\)、
\(Z=s_L+s_R\)。
条件内部场是 \(h_L=Js_L,h_R=Js_R\)。两个内部 spins 的直接四态求和给

\[
E[X\mid\sigma_\Gamma]
=\frac{2e^J\sinh(JZ)}
       {e^J\cosh(JZ)+e^{-J}\cosh(J(s_L-s_R))}.
\tag{NPR27}
\]

这个条件均值只依赖 Z：Z=0 时分子为零；Z=±2 时
\(|s_L-s_R|=2\)；Z=±4 时其差为零。因此

\[
E[X\mid\sigma_\Gamma]=E[X\mid Z],
\qquad
\|P_\Gamma X-P_ZX\|_2^2=0.
\tag{NPR28}
\]

并且 Z 只是确定的线性 score。事实上，设 \(t=\tanh J\)，四叶协方差矩阵的每个行和是 \(1+t^2+2t^3\)，其与 X 的每个协方差是 \(t+t^2\)，故精确最优线性预测器为

\[
L_\Gamma=
\frac{t+t^2}{1+t^2+2t^3}\,Z.
\]

非零系数保证 \(\sigma(L_\Gamma)=\sigma(Z)\)，所以 NPR28 对原精确最优线性 score 的 sigma-field 也成立。它保留的是指定正线性目标 X 的完整条件均值。

另一方面，

\[
E[|X|\mid\sigma_\Gamma]
=\frac{2e^J\cosh(JZ)}
       {e^J\cosh(JZ)+e^{-J}\cosh(J(s_L-s_R))}.
\tag{NPR29}
\]

在 Z=0 的同一 score fiber 中，两个叶对各自平衡时
\(s_L=s_R=0\)，而相反的同号叶对给
\(s_L=-s_R=\pm2\)。这两类的 NPR29 值严格不同。因此，一-Lipschitz 偶目标 \(|X|\) 的完整 posterior 不是 Z 的函数。

在 \(t=1/3\) 时，两类总概率分别为 \(16/81,11/81\)，posterior 值分别为 \(4/3,32/33\)。其他 Z-fiber 上它恒定。

此时最优线性系数为 \(3/8\)，而正目标的完整条件均值在 \(Z=0,\pm2,\pm4\) 上依次为 \(0,\pm4/5,\pm10/7\)。所以该完整条件均值与 Z 也确实生成同一个有限分区。准确损失为

\[
\boxed{
\|P_\Gamma|X|-P_{L_\Gamma}|X|\|_2^2
=\frac{256}{24057}>0,\qquad
\|P_\Gamma X-P_{L_\Gamma}X\|_2^2=0.
}
\tag{NPR30}
\]

因此 NPR1 不能推广到任意嵌套 sigma-field，甚至当较小 sigma-field 由原最优确定线性 score 生成时也不行。该反例发生在固定有限图，不依赖弱极限中消失坐标的编码。

它没有否定 CP15：CP15 只控制原正线性目标。它明确排除了一个可能的后续推断——先验证单个正磁化的 score 恢复，再直接把它当作全部 Lipschitz 目标的 CP17 恢复。NPR28 已将单个目标的恢复误差降到严格零，NPR30 仍保留严格正的偶响应损失。对真正的 spin 子记录，NPR1 的结论继续有效。

## 9. 极限次序、计算和剩余估计

NPR1–NPR5 先在有限图证明。对固定有限观察集及固定可和源，先穷尽自由外盒；有限 pin 原子的概率在极限严格正，因此条件期望逐个收敛。随后用目标的确定 \(\ell^1\) 尾去掉源截断。随机 native 观察集在每个固定 N 几乎必然有限，使用 NP §7 的有限源记录局部化和 TV passage，再去掉源截断。所有步骤完成后才让实数 N 趋于无穷；没有要求依赖源尺度的一致 arm 速率。

条件 law 的 Wasserstein 与固定幂矩 passage 由 NPR11 的统一尾支付；不是从一般弱收敛直接推条件期望收敛。countable compact 坐标的投影界先固定坐标截断和网格。native 几何记录始终与另取的原 spin 样本独立。

作者在 scratch 使用仅含标准库的 Fraction 精确计算：

- 枚举全部 64 个四顶点简单图，两种外场（包括混合符号）、两个非负目标系数、三个一-Lipschitz 目标，以及每例全部 81 对嵌套观察集；
- 共检验 62,208 项 NPR1 不等式，45,968 项严格，16,240 项取等；
- 精确检查 NPR26；
- 对连通六顶点树的全部 64 自旋配置重建全部条件原子，得到 NPR30 的 \(256/24057\)。脚本直接检查精确 full-target posterior mean 的 coarsening；NPR27 的分类证明另说明其与确定线性 Z 生成同一个分区，最优线性系数由上面的协方差行和独立算出。

脚本与 JSON 的准确字节身份在 source 中；计算仅复核有限恒等式，不给实际 \(\beta_c\) 的任何新定量振幅。

本稿关闭了“原 native 线性目标预算是否只对线性观察有用”的限制：它控制完整 Lipschitz 目标和声明的 posterior law。同时，有限线性 score 不能自行供给 CP17 的 nonlinear 恢复，这个失败现在有实际最近邻模型的精确例子。

尚缺的物理输入仍是原 native 记录中的一个实际一致正非线性预测／决策收益，或一个有严格正差的完整边界恢复估计。少量微观 pins、单个目标的无损线性 score、原 sourced-plus-vacuum 占据分支及完整独立 mask 的另一个 posterior，均不能直接替代该输入。原固定纯幂全场极限、严格非 Gaussian 幅度、同一 law 的完整共形性仍未解决。

[NP]: https://github.com/TheorySwampland/ising-model/blob/c371505fb782c56d8dc9994101c4b30b297c3179/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/native-prediction-hit-kernel.md
[NPR]: https://github.com/TheorySwampland/ising-model/blob/c371505fb782c56d8dc9994101c4b30b297c3179/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/review-native-prediction-hit-kernel.md
[CP]: https://github.com/TheorySwampland/ising-model/blob/c371505fb782c56d8dc9994101c4b30b297c3179/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/conditional-boundary-projection-continuity.md
[CPR]: https://github.com/TheorySwampland/ising-model/blob/c371505fb782c56d8dc9994101c4b30b297c3179/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/review-conditional-boundary-projection-continuity.md
[BL]: https://github.com/TheorySwampland/ising-model/blob/c371505fb782c56d8dc9994101c4b30b297c3179/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/bounded-lipschitz-posterior-pruning.md
[A22]: https://arxiv.org/pdf/2112.04248v3
[DCP]: https://arxiv.org/html/2404.05700v2
