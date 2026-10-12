# 原 native 局部第四占据矩与随机逆平方核平均

2026-10-12 UTC；Ising 3.3.9。唯一新数学作者：/root/overlap_subdivision_review。本文是 NKA-v2 完整审查及本人实际接收闭合之后独立形成的新候选。作者全文自读冻结与后继指定非作者审查分别记账；作者冻结时本候选有 0 张审票，尚未由 parent 采用。所有旧冻结对象保持原字节。

## 1. 正向结果、原事件及其明确费用

**本文支付同一原 native 事件上的一个更细一阶核平均，以及局部点对／随机质量的联合上界；没有支付 NE7 的一致常数。** 新步骤把已经闭合的有限 QFM 第四占据矩保留为局部谱范数与原源收缩，再在同一样本内处理局部点对和与原 \(N^{-2}\)。独立 vacuum 只用于有限图中局部分子矩的上界，最终分母始终是原 native 的质量。

沿用 NKA1–3 的全部合同。对所有充分大实 \(R\)，
\[
\begin{gathered}
w_R(x)=e^{-|x|_2^2/(2R^2)},\quad F_R=G_c*w_R,\quad
\lambda_R=F_R(0),\quad V_R=w_R^{\mathsf T}G_cw_R,\\
\mathcal B_R=\sum_z e^{-|z|_2^2/(4R^2)}G_c(z)^2,\quad
\ell_R=\lambda_R/\mathcal B_R,\quad n_R=b_0\ell_R,\\
\chi_s=\sum_{|z|_\infty\le s}G_c(z).
\end{gathered}
\tag{NLA1}
\]
\(G_c\) 属题定三维最近邻零场临界无限自由态，每条 lattice edge 的耦合仍为 \(\beta_c\)。原 \(Q_R\) 选择有序物理 marks，概率为 \(w_R(a)w_R(b)G_c(a-b)/V_R\)，再抽边界为 \(\{a\}\mathbin{\triangle}\{b\}\) 的原 sourced current。\(S\) 是含物理根的完整 odd-edge component，\(N=|S|\ge1\)；完整奇边记录记为 \(\xi\)，\(M=|\xi|\)。重复 marks 不删除，零奇边记录为 marked singleton。

没有另选事件。旧固定 \(M_0,b_0,\eta_0>0\) 仍给
\[
\begin{gathered}
\mathcal A_R=\left\{S\subset Q_{M_0R},\
             \sum_{x\in S}w_R(x)>b_0\ell_R\right\},
\qquad Q_R(\mathcal A_R)\ge\eta_0,\\
\mathcal K_R(S)=
\sum_{\substack{x,y\in S\\|x-y|_\infty<R}}G_c(x-y),
\qquad D_R=\frac{R^3\mathcal K_R(S)}{\lambda_R N^2},\\
P_r(S)=\sum_{x,y\in S}\mathbf1_{\{|x-y|_\infty<r\}},
\qquad P_1(S)=N .
\end{gathered}
\tag{NLA2}
\]
所有点对有序，onsite 全部保留。\(Q_s=\{|x|_\infty\le s\}\)。下面的 \(P_r/N^2\) 只是原记录上的一个可观测量；没有把物理 marks 改抽成计数点对，也没有调用 NCP 中另一联合 law 的原根公式。

定义两个确定性尺度
\[
s_R=\frac{n_R^{2/3}}{\lambda_R^{1/6}}
   =b_0^{2/3}\frac{\sqrt{\lambda_R}}{\mathcal B_R^{2/3}},
\qquad
\mathcal U_R=\frac{R^3\mathcal B_R^{2/3}}{\lambda_R^{3/2}}.
\tag{NLA3}
\]
本稿证明，对所有实 \(R\ge R_*\)、\(1\le r\le2R\)，
\[
\boxed{\quad
E_{Q_R}\!\left[\mathbf1_{\mathcal A_R}\frac{P_r(S)}{N^2}\right]
\le\min\left\{1,\
\frac{C\lambda_R^{1/3}\chi_{6r}}{n_R^{4/3}}\right\}
\le\min\{1,C(r/s_R)^2\},
\qquad
E_{Q_R}[\mathbf1_{\mathcal A_R}D_R]\le C\mathcal U_R .
\quad}
\tag{NLA4}
\]
常数只依赖固定模型及旧事件常数。除以真实 \(Q_R(\mathcal A_R)\ge\eta_0\) 还给同一原事件下的条件均值界，代价至多 \(\eta_0^{-1}\)。第 7 节与旧 \(K_R,\mathcal H_R\) 精确比较；不假定新费用有界，也不宣称真实三维模型已经满足严格改善所需的尺度比极限。

## 2. 形成与先行归属

QFM 的唯一数学作者是 /root/source_split_review，完整指定非作者非盲审者是 /root；实际作者接收已经闭合。QFM15 保留 \(\|\bar A\|_{\rm op}^2\) 的那一行和 QFM14、16–18、24、28 是本稿有限引理的直接来源。本文不把有限第四矩、1504／200／48 常数、原 root/source trace 或 ordinary Hölder 重计为新的先行发现。QTM 的原有限 covariance identity、恒定平方 cancellation 与原二阶迹也保持旧 RP/QTM 归属。

本稿新的有限组合是：在原零场 law 不变的条件下，用一个局部测试权提取 QFM 已有谱范数行；作原有序 pair 混合；通过原 native 的完整记录法；以局部四次占据总和与同一 native 质量作样本内插值，支付 NLA4。NKA 的完整 RN 和原近窗对象、NSM 的红外包络与旧费用、NCP 的 marks 障碍均原样保留。

Parent 只分配 NKA19 的原联合平均方向与范围，未给本稿公式或证明。作者先尝试将 NMT 的亚临界 susceptibility 界代入旧 NKA17，发现目前的尺度上界仍只恢复旧费用；随后独立转向局部多访问矩。source_split_review 在本段只回复已经冻结的 QTM/QFM 文件路径，明确没有重新定位条号、重核 hash 或提供任何新公式；这条旧源导航不是本稿数学形成步骤，也没有预指定其为本稿审者。未打开其他人的形成中稿。

本稿是在 NKA 的实际接收完成之后形成；不回填 NKA、NSM、NMT、NCP 或 QFM 的历史。这里只做有限已缓存来源查重，没有全库或全球首创断言，也没有新远端抓取。没有数学程序、CAS、模拟、枚举或旧 checker；uv Python 仅用于文本、身份与 JSON 管理。

## 3. 从已审 QFM 保留实际局部谱范数

### 3.1 一条齐次的有限后果

先固定任意有限自由零场 pair ferromagnet，耦合有限非负。为下述应用取整个有限图上的严格正源 \(w\)，令 \(F=Gw\)、\(V=w^{\mathsf T}Gw\)。原 \(Q_k\) 的另一端点概率仍为 \(w_aG_{ak}/F_k\)，然后抽 sourced current 加独立 vacuum，取保留根 \(k\) 的完整 positive-union 分量 \(C\)。\(Q_k\) 的定义不含下面的测试权 \(q\)。

对一个满足旧 QFM 适配及谱条件的确定性测试权 \(q\)，使用旧记号
\[
\begin{gathered}
q_i\ge0,\quad q_iF_i\le w_i,\quad Q=\operatorname{diag}(q),\\
A=\sqrt QG\sqrt Q,\quad \rho=\|A\|_{\rm op}\le1,\quad
f_i=\sqrt{q_i}F_i,\quad v_i=\sqrt{q_i}G_{ki},\\
B_C=A-\bar A_C,\quad
S_C=\sum_{i\in C}q_i,\quad \tau_C=\operatorname{tr}B_C^2,\qquad
\theta_j=\frac{v^{\mathsf T}A^jf}{F_k}.
\end{gathered}
\tag{NLA5}
\]
\(\bar A_C\) 是真正补域 covariance 的零延拓，\(0\le\bar A_C\le A\) 仅逐项成立；不使用 \(B_C\succeq0\)。所有 roots 的 \(F_k>0\)，允许 \(q_k=0\)。

只把 QFM15 中最后一次 \(\rho\le1\) 的放松撤回：
\[
\begin{gathered}
J_C\ge-2\operatorname{tr}(B_C\bar A_CB_C\bar A_C)
       \ge-2\rho^2\tau_C,\\
V_C^{\rm jet}\ge-8\operatorname{tr}(B_CA^3),\qquad
E_{Q_k}\operatorname{tr}(B_CA^3)\le\theta_3,\\
-\Delta^3\Phi_k(0)=F_kE_{Q_k}\mathcal D_C,\qquad
0\le-\Delta^3\Phi_k(0)\le1504F_k\theta_3 .
\end{gathered}
\tag{NLA6}
\]
\(V_C^{\rm jet}\) 是 QFM 的六阶 jet 收缩，不是源方差。第一行的完整理由是
\(\operatorname{tr}[(B\bar A)^2]\le\|B\bar A\|_{\rm HS}^2
\le\|\bar A\|_{\rm op}^2\|B\|_{\rm HS}^2\le\rho^2\tau\)；
\(\|\bar A\|_{\rm op}\le\rho\) 来自对称非负矩阵的逐项比较。QFM 的其他两项费用和完整四内边收缩没有变化。

QFM14 的全部其余项非负，因此
\(\mathcal D_C\ge8S_C^4+48\tau_C^2
-96\operatorname{tr}(B_CA^3)-192\rho^2\tau_C\)。
将 NLA6 代回并除以原 \(8F_k\)，再用 QTM23／QFM28 的原精确二阶迹，得到
\[
\boxed{\quad
E_{Q_k}[S_C^4+6\tau_C^2]
\le200\theta_3+24\rho^2E_{Q_k}\tau_C
\le200\theta_3+48\rho^2\theta_1,\qquad
E_{Q_k}[S_C^2+\tau_C]=2\theta_1 .
\quad}
\tag{NLA7}
\]
这是一条从已审有限证明直接保留的齐次后果，不需要第五阶、全阶 cumulant 耦合单调性或指数矩。第一项常数仍为 \((1504+96)/8=200\)，第二项为 \(192/8=24\)。没有重新证明或增加一张 QFM 票。

### 3.2 局部测试权可以消去，物理源与 prior 不变

给定非空有限测试集 \(D\)，令
\(\mathsf G_D=(G(i,j))_{i,j\in D}\)、\(F_D=(F_i)_{i\in D}\)，
\(g_{k,D}=(G(k,i))_{i\in D}\)、\(\rho_D=\|\mathsf G_D\|_{\rm op}\)。
**\(\mathsf G_D\) 是全图相关矩阵的限制，不是诱导图 \(D\) 自己的 Ising 相关函数。**
取任一足够小的 \(\epsilon>0\)，使
\(\epsilon F_i\le w_i\) 对 \(i\in D\) 成立，且 \(\epsilon\rho_D\le1\)。
这因有限图上 \(w_i>0\)、\(F_i>0\) 而可行。将 \(q_i=\epsilon\mathbf1_D(i)\) 仅作为 NLA5 的场微分测试权。

这不改变 \(Q_k\) 的任何 current 耦合、完整分量、物理 root 或另一端点 prior。测试权也不是一次新观察实验。此时 \(S_C=\epsilon|C\cap D|\)、\(\rho=\epsilon\rho_D\)，并且
\(\theta_3=\epsilon^4 g_{k,D}^{\mathsf T}\mathsf G_D^3F_D/F_k\)、
\(\theta_1=\epsilon^2 g_{k,D}^{\mathsf T}\mathsf G_DF_D/F_k\)。
NLA7 的第四矩预算各项均有同一个 \(\epsilon^4\)。消去它，得到
\[
E_{Q_k}|C\cap D|^4
\le\frac{200}{F_k}g_{k,D}^{\mathsf T}\mathsf G_D^3F_D
 +\frac{48\rho_D^2}{F_k}g_{k,D}^{\mathsf T}\mathsf G_DF_D .
\tag{NLA8}
\]
若 \(D=\varnothing\)，按零矩阵约定两侧为零，另行处理即可。没有将一个大的局部率硬塞进 QFM 的适配条件；小测试权的选择先合法完成，再精确消去。根在 \(D\) 外时 \(q_k=0\) 的原 QFM 范围是必需的。

将 NLA8 按原有序 pair 实验的 root 权 \(w_kF_k/V\) 混合。由于
\(\sum_kw_kg_{k,D}=F_D\)，每项保持原源，得到
\[
\boxed{\quad
E_{\mathcal Q}|C\cap D|^4
\le\mathfrak m_4(D):=
\frac{200F_D^{\mathsf T}\mathsf G_D^3F_D
 +48\rho_D^2 F_D^{\mathsf T}\mathsf G_DF_D}{V}.
\quad}
\tag{NLA9}
\]
\(\mathcal Q\) 在有限图上先按 \(w_aw_bG(a,b)/V\) 选择有序 pair，再抽原 sourced-plus-vacuum。这里所有重复指标、重复 physical marks、正偶数占据与 singleton 都已由 QFM 保留。

令 \(L_D=\max_{i\in D}\sum_{j\in D}G(i,j)\)，\(F_*=\max_{i\in D}F_i\)。
对称性给 \(\rho_D\le L_D\)，逐项非负的矩阵乘积给
\[
\mathfrak m_4(D)\le
\frac{248F_*^2}{V}|D|L_D^3 .
\tag{NLA10}
\]
这个 bound 对 root/source 作完原混合后才使用，没有丢掉 \(F_k\) 分母或任意替换 marks。\(248=200+48\) 也不声称最优。

## 4. 真正返回原 native 法：有限分子比较与固定尺度通过

固定实 \(R\)，先在自由外盒 \(H\) 使用原样限制的 \(w_R\mathbf1_H\)，令 \(S_H\) 是原 sourced current 的完整 odd component。给同一个 finite 实验独立加一个 vacuum，令 \(C_H\) 是两色正支持的完整根分量。逐样本有 \(S_H\subseteq C_H\)，而被保留的分母仍是 \(|S_H|\)。

这里只对非负局部分子应用包含关系：
\[
E_{Q_{R,H}}|S_H\cap D|^4
\le E_{\mathcal Q_{R,H}}|C_H\cap D|^4
\le \mathfrak m_{4,R,H}(D),
\tag{NLA11}
\]
其中右侧使用本盒实际 \(G_H,F_{R,H},V_{R,H}\)。固定有限 \(D\) 后取 \(H\) 最终包含 \(D\)。临界原 native 完整记录的 TV 通过由已采用 NKA §4／旧 NSR 合同给出；函数 \(|S\cap D|^4\le|D|^4\) 有确定上界，所以左侧真实收敛，不需要新四阶 UI。右侧仅含有限矩阵 \(\mathsf G_{H,D}\)，其 entries、有限维谱范数和 \(F_{R,H}|_D\) 收敛；\(V_{R,H}\to V_R>0\) 来自固定可和 Gaussian 的原两点求和。

因此原无限 native 法满足
\[
E_{Q_R}|S\cap D|^4\le\mathfrak m_{4,R}(D)
\le C\frac{\lambda_R}{R^3}|D|
\left(\max_{i\in D}\sum_{j\in D}G_c(i-j)\right)^3 .
\tag{NLA12}
\]
最后一步只用旧 \(F_R\le\lambda_R\) 和 \(V_R\ge cR^3\lambda_R\)。这不是把 \(|C_H|\) 或其均值放进 \(N^{-2}\)，也不需要另造无限 positive-union 密度、同时对所有 \(D,R\) 一致的 TV 或随机补域核的 UI。

同一有限证明也可对每个固定 \(u>0\) 的
\(\beta(u)=\operatorname{arctanh}(e^{-u}\tanh\beta_c)\) 使用。
NKA8–9 已给该原辅助 native 记录法的真实通过，所以将 NLA9 中 \(G,F,V\) 全部换为自己的 \(G_u,F_{R,u},V_{R,u}\)，给
\(E_{Q_{R,u}}|S\cap D|^4\le\mathfrak m_{4,R,u}(D)\)。
此句保留该 law 自己的 pair prior；原临界事件阈值与原临界核没有随之换掉。

## 5. 局部四次矩支付同一样本内的点对密集度

固定 \(1\le r\le2R\)，取整数 \(m=\lceil r\rceil\)。以
\[
B_j=mj+\{0,\ldots,m-1\}^3,\quad
\widetilde B_j=mj+\{-m,\ldots,2m-1\}^3,\quad
\mathcal J_{R,m}=\{j:B_j\cap Q_{M_0R}\ne\varnothing\}
\tag{NLA13}
\]
作确定格点分块。若 \(x\in B_j\)、\(|x-y|_\infty<r\)，则
\(y\in\widetilde B_j\)。每个格点恰属于 27 个扩大盒；有限子族的覆盖重数至多 27。
令 \(a_j=|S\cap\widetilde B_j|\)、
\(X_r(S)=\sum_{j\in\mathcal J_{R,m}}a_j^4\)。

有 \(\#\mathcal J_{R,m}\le C_{M_0}(R/m+1)^3\)，
\(|\widetilde B_j|=(3m)^3\)，且 \(m\le2r\)、\(m\le2R+1\)。
盒内点差的 \(\ell^\infty\) 长度小于 \(3m\le6r\)，故其 row sum 至多 \(\chi_{6r}\)。对每个扩大盒用 NLA12，再求和，得到
\[
E_{Q_R}X_r
\le C_{M_0}\lambda_R\chi_{6r}^3 .
\tag{NLA14}
\]
这里只求有限个盒的期望；没有将临界全空间的 \(\sum_xF_R(x)^2\) 当成有限。扩大盒可超出旧事件核心，这不改变完整源，也不要求 current 留在其中。

在同一个 realized \(S\) 上，若 \(\mathcal A_R\) 发生，则
\[
\begin{aligned}
P_r(S)&\le\sum_{j\in\mathcal J_{R,m}}a_j^2\\
&\le
\left(\sum_{j\in\mathcal J_{R,m}}a_j\right)^{2/3}
\left(\sum_{j\in\mathcal J_{R,m}}a_j^4\right)^{1/3}
\le(27N)^{2/3}X_r(S)^{1/3}.
\end{aligned}
\tag{NLA15}
\]
第二行是对 \((a_j^{2/3})(a_j^{4/3})\) 的 Hölder，指数为 \(3/2\) 与 3。所有计数都允许 singleton。事件上 \(w_R\le1\) 给真实 \(N>n_R\)，于是
\[
\begin{aligned}
E_{Q_R}\!\left[\mathbf1_{\mathcal A_R}\frac{P_r}{N^2}\right]
&\le27^{2/3}n_R^{-4/3}E_{Q_R}X_r^{1/3}\\
&\le27^{2/3}n_R^{-4/3}(E_{Q_R}X_r)^{1/3}
\le C\lambda_R^{1/3}n_R^{-4/3}\chi_{6r}.
\end{aligned}
\tag{NLA16}
\]
最后的 Jensen 是无条件原 \(Q_R\) 下对非负 \(X_r\) 的应用，没有质量／占据独立性。与逐点 \(P_r/N^2\le1\) 合并，得到 NLA4 的第一层。旧 NSM7 给 \(\chi_{6r}\le Cr^2\)（\(r\ge1\)），遂得第二层。

这项联合控制区别于仅有 \(E X_r\) 或仅有 \(N>n_R\)：它先在同一样本上保留 \(N^{-2}\)，把点对与第四次局部计数插值，再取原期望。没有对事件条件后的 current 声称 QFM 仍直接成立，也没有给均匀计数根赋予物理根 law。

## 6. 原短程核与 NKA 近窗的实际支付

旧 NSM7 的 \(G_c(z)\le C/(1+|z|_\infty)\) 给有序分解
\[
\mathcal K_R(S)
\le N+C\sum_{\substack{j\ge0\\2^j<R}}
 2^{-j}P_{2^{j+1}}(S).
\tag{NLA17}
\]
这里 \(N\) 就是 onsite；每个非零位移属于一个半开 dyadic 壳，其对应半径 \(2^{j+1}\le2R\)，完全处于 NLA16 的范围。按 NLA16 取期望，得到
\[
E_{Q_R}\!\left[\mathbf1_{\mathcal A_R}
             \frac{\mathcal K_R}{N^2}\right]
\le C\left[
\min\{1,s_R^{-2}\}
+\sum_{\substack{j\ge0\\2^j<R}}
 2^{-j}\min\{1,C(2^{j+1}/s_R)^2\}\right]
\le\frac{C}{s_R}.
\tag{NLA18}
\]
最后的数值级数在 \(2^j\le s_R\) 部分至多
\(Cs_R^{-2}\sum2^j\le C/s_R\)，其余是 \(\sum2^{-j}\le C/s_R\)；
若 \(s_R<1\) 用整段几何和直接吸收。实际充分大 \(R\) 上，旧 NKA13 给
\(\mathcal B_R\le C\sqrt{\lambda_R}\)、\(\lambda_R\ge cR\)，所以
\(s_R\ge c\lambda_R^{1/6}\to\infty\)；旧 \(\lambda_R\le CR^2\) 和 \(\mathcal B_R\ge1\) 又给 \(s_R\le CR\)。
乘回原 \(R^3/\lambda_R\) 就证明 NLA4 的一阶均值。

特别地，原对角项始终是
\(\mathbf1_{\mathcal A_R}R^3/(\lambda_R N)\)。
它在 NLA17–18 中由 \(P_1=N\) 明确计入；没有借 \(G_c(0)=1\) 去掉它。

令 \(\mathscr J_R^{\rm near}\) 为旧 NKA19 的精确对象，窗口仍为
\(u_R^{(a)}=(a+4)\log R/(3n_R)\)，固定 \(a>0\)。
由原完整 RN 及非负性，而不是一次新的 source 变换，
\[
0\le\frac{9R^3}{\lambda_RV_R}\mathscr J_R^{\rm near}
\le E_{Q_R}[\mathbf1_{\mathcal A_R}D_R]\le C\mathcal U_R,
\qquad
\mathscr J_R^{\rm near}\le C\lambda_R^2\mathcal U_R .
\tag{NLA19}
\]
这不是把 NKA19 的等价重写算作支付：新的右侧来自 NLA7–18 的实际局部矩与原核估计。旧窗外 \(O_a(R^{-a})\) 已由 NKA16 支付，仍按原范围沿用。

为保留后续可用的真实辅助联合因子，仍取 NKA7–9 用有限局部 spin observable 定义的 \(\kappa_u(S)\)，其完整记录密度是
\[
\frac{dQ_R}{dQ_{R,u}}(a,b,S,\xi)
=\frac{V_{R,u}}{V_R}e^{uM}\kappa_u(S).
\]
写
\[
W_u(S,\xi)=e^{-u(3N-M)}\kappa_u(S),\qquad
\mathfrak X_{R,u}(r)=
\sum_{j\in\mathcal J_{R,m}}\mathfrak m_{4,R,u}(\widetilde B_j).
\]
这里 \(\mathfrak m_{4,R,u}\) 保留 NLA9 的完整 \(F_{R,u}\)、\(\mathsf G_{u,D}\)、\(\rho_{u,D}\) 和 \(V_{R,u}\)。NLA15 与 Hölder 另给
\[
\boxed{\quad
V_{R,u}E_{Q_{R,u}}[\mathbf1_{\mathcal A_R}P_rW_u]
\le27^{2/3}V_{R,u}\mathfrak X_{R,u}(r)^{1/3}
\left(E_{Q_{R,u}}[
  \mathbf1_{\mathcal A_R}N
  e^{-\frac32u(3N-M)}\kappa_u(S)^{3/2}]
\right)^{2/3}.
\quad}
\tag{NLA20}
\]
这是 \(X_r^{1/3}\) 与 \(\mathbf1_{\mathcal A_R}N^{2/3}W_u\) 的一次正确 Hölder，不要求独立。每个固定 \(u>0\) 上 NKA11 保证第二期望有限。若将 NLA17 的 dyadic 系数保留为该壳中原临界 \(G_c\) 的 supremum，则此式同时保留临界核与亚临界局部矩；它没有把二者替成同温度核。

NLA20 只是附带的原联合控制接口，**没有在 NLA4 之外再支付任何 \(\kappa\) 的额外渐近增益**。本稿的显式 \(\mathcal U_R\) 直接在临界原法上证明；NKA 的全部 \(\kappa_u\) 在 NLA19 的精确积分身份中保留。第二期望的更细近窗估计仍可研究，不能把它的各因子分别平均后当成乘积。

## 7. 与原已付费用的精确比较和停止点

沿用旧
\[
K_R=\frac{R^3\mathcal B_R^3}{\lambda_R^2},\quad
\mathcal P_R=\frac{R^3\mathcal B_R^{1/3}}{\lambda_R^{4/3}},
\quad
\mathcal T_R=\frac{R^3\mathcal B_R}{\lambda_R^{3/2}},
\quad
\mathcal H_R=\min(\mathcal P_R,\mathcal T_R),\quad
\eta_R=\frac{\lambda_R}{\mathcal B_R^2},\
\xi_R=\frac{\lambda_R}{\mathcal B_R^4}.
\]
直接代数给
\[
\frac{\mathcal U_R}{\mathcal P_R}=\eta_R^{-1/6},\qquad
\frac{\mathcal U_R}{\mathcal T_R}=\mathcal B_R^{-1/3},\qquad
\frac{\mathcal U_R}{K_R}
=\frac{\lambda_R^{1/2}}{\mathcal B_R^{7/3}}
=\frac{\xi_R^{1/2}}{\mathcal B_R^{1/3}} .
\tag{NLA21}
\]
旧 NKA13 只给 \(\eta_R\ge c>0\)，不声称它向上有界或趋于无穷。
因为 \(\mathcal B_R\ge1\)，新费用不比旧 \(\mathcal H_R\) 差一个无界因子。
同一原事件下可确定性地选择较小上界：
\[
\boxed{\quad
E_{Q_R}[\mathbf1_{\mathcal A_R}D_R]
\le C\min\{K_R,\mathcal H_R,\mathcal U_R\}
\le C\min\{K_R,\mathcal U_R\}.
\quad}
\tag{NLA22}
\]
右端同样只差固定常数就不大于旧 \(\min(K_R,\mathcal H_R)\)。这里的选择依赖确定 \(R\) 与原二点函数，不依赖抽出的记录或 marks。

严格改善必须按真实尺度比理解。例如，沿任何满足
\(\eta_R\to\infty\)、\(\xi_R\le1\) 的尺度子族，旧代数量最小值为
\(\mathcal P_R\)，新 \(\mathcal U_R/\mathcal P_R\to0\)；本文没有证明原临界三维数据满足这两个额外条件。如果 \(\xi_R\ge1\)，旧 \(K_R\) 最小，而是否改善由 NLA21 的第三个准确比值判断，不能只看 \(\mathcal U_R/\mathcal T_R\)。

局部联合控制也有同样明确的意义：任何确定实 \(r_R\ge1\) 满足
\(r_R=o(s_R)\) 时，原
\(E[\mathbf1_{\mathcal A_R}P_{r_R}/N^2]\to0\)。
由于 \(s_R\le CR\)，这些 \(r_R\) 最终在已证范围内。旧逐点体积排布使用的尺度是 \(n_R^{1/3}\)，而
\(s_R/n_R^{1/3}=b_0^{1/3}\eta_R^{1/6}\)。
没有将这种计数平均的结论改写成 physical marks 的条件分布。

\(\mathcal U_R\) 不是常数。事实上，旧
\(\lambda_R^2\le CR^3\mathcal B_R\) 与 \(\lambda_R\le CR^2\)
已经给 \(\mathcal U_R\ge cR^{2/3}\)；这只是对所列上界尺度的核对，不是原均值的下界，更不构造新的静态费用反例。NLA22 中的最小值也不能因此被宣称发散或有界。

## 8. 极限、范围及实际来源阅读账

极限顺序始终为：固定实 \(R\)、固定有限测试集 \(D\)，以及需要辅助法时的固定 \(u>0\)；先取真正自由外盒极限；再在已构造的原 native law 上作有限分块、非负点对和及期望；最后才考虑全部实 \(R\to\infty\)。选择 \(m=\lceil r\rceil\) 和 dyadic 壳仅用于估计，不把原尺度限制到整数或子序列。有限图小测试权在通过之前已经精确消去。

没有删除原 \(N^{-2}\)、onsite、重复 marks、真空通道或完整奇边分量。没有用 \(E N\) 代替随机 \(N\)，没有 conditioning current 后重新施加 QFM，没有免费 counting-pair／physical-mark 迁移，没有一般 root-component FKG 或 PSD 删域序。辅助 vacuum 只出现在 NLA11 的有限局部分子比较中。

**未付项仍是 \(\sup_R E_{Q_R}[\mathbf1_{\mathcal A_R}D_R]<\infty\)，等价的 NKA19 原近窗常数，以及原规范化第四振幅正下界。** 本文实际改善原均值的已付上界，未完成这些常数。全 Gaussian 是当前路线的固定探针；原 input/problem.md 仍要求固定纯幂归一化、全部实 mesh 的唯一非 Gaussian \(\mathcal S'\) 场、全部实 Schwartz 混合矩、OS／cluster、光滑分离核和完整有限像 Möbius／SCT。原题 OPEN。

下表只记录本段本人实际阅读；完整五身份与旧件保护表另在配套 author freeze 中。source_split 的文件路径回复未替代本人阅读。QFM 与 QTM 文内列出的其他作者源账没有被复制为我的新全文。

| 固定对象 | 实际 Git blob | 本段实际阅读及采用 |
|---|---|---|
| NKA-v2 主稿 | bf702e69f0b7d4ea26a3446945ce555c4b6c69cb | 新全文 1–170、171–340。原 law、事件、RN、实际 TV、旧费用与近窗；原作者角色。 |
| NKA 最终完整票／实际接受／delivery | c5be069b06de9dbef49f4dc2e69d3a0d2856c432 / 693c19c593ecdb55f45d78967f9973ccb67676d1 / af1f856dc9f39363b30ee45fbdcea51f97eda5a2 | 本新任务开始前本人已实际全文读 272／93／63 LF 并完成真实接受；本段不重计新阅读或票。NKA author freeze 是自己的已全文冻结记录，不在本段重称新全文。 |
| QFM 主稿 | 9ab176a4ae374e0260e6349207fcc313a6499e85 | 本段新全文 1–155、155–365、366–412；采用已闭合有限证明中准确保留的谱范数及源收缩。 |
| QFM 完整审票／实际作者接受／freeze | a7d9c8bab22d97dccccee35aa9b98cd88a36871d / 1a12f498997cb3d24e149fd317d3cfcc3f841c9f / 2887c01a2e317e4043b9bbd1a6b727bc81e79b42 | 本段分别新全文 205／81／201 LF；接受其已闭合有限范围，不增加新 QFM 审票，也不继承其作者或审者的外部 primary 阅读。 |
| QTM 主稿 | d2c2d13b9574f837e7350e869320bfdd1e511b44 | 本段 1–170、170–330、331–446；末段输出中的截断已用 380–415 完整补回。全文 446 LF；QTM23 原二阶恒等式和 QFM 的有限输入。QTM 的旧审票／接收本段仅身份核对，没有新全文读取。 |
| NSM 自己的旧主稿 | aecdbcb60a4e69e9aaf3e136673261de6bc8b415 | 本段新读 1–150、200–315／398 LF；旧 IR、原费用及 marks 范围。旧作者全文／完整票接收保持原记录。 |
| NMT 自己的旧主稿 | 5ad7e458f64370f09736db1a2f332cbbea56b368 | 本段新读 260–360／596 LF；最初热积分尝试的 susceptibility 接口，未从该尝试得到新费用。其已采用基础由 NKA／NSM 承继。 |
| NCP 自己的旧主稿 | 927ae2636b0ccf5376c764bfde22bc1b9783519c | 本段新读 261–280／311 LF 及有限关键词返回，核 MB 与 marks 的范围；没有新 NCP 票。 |
| C4D-v2 主稿 | e62b83ade1ab2e403894fc1f5cbbf1f2c6847295 | 仅新读 1–185／373 LF，辨认旧完整源／pair 混合和 infinite augmented 范围。没有新读其审票／接收；本稿 NLA11 的有界 native 通过自行说明，不采用未读后半。 |
| 自己的 batch27 intake | 48aefc4b0dc78da9fe970e32462ffa76ac466db9 | 仅针对 MB 的关键词返回作查重；没有新全文 277 LF，也没有新读 MB 主稿／审票／接收。 |

本稿无新审者预先参与，完整冻结后再由 parent 指定未参与本新形成者全文审查。任何源摄取、作者自读、后继采用或出版都不增加审票数。只写新的 scratch 主稿及来源／自读冻结；repo、remote、其他 unit、共享文件、所有旧候选和审票均不修改，AGENTS2 未读。
