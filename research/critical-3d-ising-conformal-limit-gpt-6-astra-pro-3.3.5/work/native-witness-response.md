# 原 current 删除响应与 Gaussian 信息预算

日期：2026-10-08 UTC。单元 Ising 3.3.5，第十五批。作者：native_witness。状态：作者证明完成，完整非作者复核待做。固定只读来源为 472fd74f18c1200ea51e901e61199aec39289567；精确身份和实际读取范围见 [source](../input/native-witness-source.json)。原非高斯共形全标度极限仍未解决。

本稿沿原生信息见证方向，保留两个不同的几何律：一个原 sourced current 的完整 marked odd component 是 native 记录；另一条独立、原 source-plus-vacuum current 的完整分量用于 hitting 与删除预算。它们的 normalizer、记录和作用均不互换。

新增的主要定量结果是：在同一 SQ 的原完整 Gaussian 源上，原 source-plus-vacuum 分量所造成的协方差删除，其加权 Hilbert–Schmidt 平方的原平均至多为 \(C\sqrt{\delta_N}\)。还给出 complete Gaussian posterior 的精确 current／似然分解、原硬记录缺口中的负平方项，以及 Gaussian 背景下的 native 新增信息预算。一般指定命中子和的一次 pin 曲率仍未证明；有限筛查不升级为该符号的证据。

## 1. 原有限模型和采用的分量恒等式

取有限图 \(\Lambda\)，原自旋律为零场、有限非负两体耦合 \(J_e\) 的 free Ising。令
\[
X=\sum_{x\in\Lambda}b_x\sigma_x,\quad b_x\ge0,\quad
V=E X^2>0,\quad F_i=E(X\sigma_i),\quad
\delta=-\frac{\kappa_4(X)}{2V^2}.
\tag{NW1}
\]
所有对角和重复 physical labels 均保留。使用归一化 partition
\[
Z_U(h)=2^{-|U|}\sum_{\sigma_U}
\exp\left(\sum_{e\subset U}J_e\sigma_e+\sum_{i\in U}h_i\sigma_i\right),
\quad Z_\varnothing=1.
\]
令 \(W_{xy}(C)\) 为诱导 \(C\) 内 sources \((x\triangle y,\varnothing)\) 的两条 current 权重，限制其 union 连通整个 \(C\)。当 \(x=y\) 时，标记顶点仍在分量中，特别地 \(W_{xx}(\{x\})=1\)。置
\[
W_X(C)=\sum_{x,y\in C}b_xb_yW_{xy}(C),\quad
a_C=\frac{Z_{\Lambda\setminus C}(0)}{Z_\Lambda(0)},\quad
w_C=W_X(C)a_C^2,\quad {\cal Q}_X(C)=\frac{w_C}{V}.
\tag{NW2}
\]
这是原 ordered source-pair-plus-vacuum 律：端点密度为 \(b_xb_yG_{xy}/V\)，随后使用 sources \((xy,\varnothing)\)。\(W_X(C)\ge0\)，但不假定单个矩阵 \(W(C)\) 半正定。

采用并重建 CL1–CL6 的有限 signed-field component identity：
\[
\operatorname{Var}_h X
=\sum_C W_X(C)r_C(h)^2,\qquad
r_C(h)=\frac{Z_{\Lambda\setminus C}(h)}{Z_\Lambda(h)}.
\tag{NW3}
\]
这里分子只限制原外场。其 finite proof 是带一枚 ghost 的 switching：允许 signed ghost couplings，先以绝对值级数保证有限图的绝对收敛，再在固定 total current 下 switching。相减后留下不连 ghost 的完整 \(C\)，内部权为 \(W_{xy}(C)\)，外部为平方 \(Z_{\Lambda\setminus C}(h)^2\)。这不赋予 signed currents 概率解释。零场时 NW3 给 \(\sum_Cw_C=V\)。

## 2. 完整 Gaussian 记录及正确的删除输出律

固定观察集 \(I\subseteq\Lambda\)、率 \(q_i\ge0\)，在同一原自旋样本上观测
\[
Y_i(t)=\sqrt{tq_i}\,\sigma_i+Z_i,\quad i\in I,\quad
h_i(t)=\sqrt{tq_i}\,Y_i(t),\quad q(C)=\sum_{i\in C\cap I}q_i.
\tag{NW4}
\]
全部 \(Z_i\) 独立标准正态，且独立于 spins。零率坐标可保留为纯噪声。记其完整输出律为 \(P_t\)。

对每个固定 \(C\)，定义另一输出律 \(P_{C,t}^{\,0}\)：在原诱导 \(\Lambda\setminus C\) 的零场 free Ising 上，对 \(I\setminus C\) 使用同一 Gaussian channel；在 \(I\cap C\) 使用独立标准纯噪声。这里被删坐标的信号是零，不能换成独立公平 spins 的信号。该 alternative 只定义似然；NW2 的几何律与原目标没有改变。

以标准 Gaussian 输出密度为共同参照，直接求和给
\[
p_t(y)=\varphi_I(y)e^{-t\sum_Iq_i/2}\frac{Z_\Lambda(h)}{Z_\Lambda(0)},\qquad
p_{C,t}^{\,0}(y)=\varphi_I(y)e^{-t\sum_{I\setminus C}q_i/2}
\frac{Z_{\Lambda\setminus C}(h)}{Z_{\Lambda\setminus C}(0)}.
\]
故精确密度为
\[
\boxed{\quad
D_C(t)=\frac{dP_{C,t}^{\,0}}{dP_t}(Y(t))
=e^{tq(C)/2}\frac{r_C(h(t))}{a_C},\qquad E_{P_t}D_C(t)=1 .
\quad}
\tag{NW5}
\]
所有 finite Gaussian mixtures 有正密度；所需的每个固定阶密度矩有限。后文只使用明确写出的二阶矩。

定义
\[
\Xi_C^G(t)=E_{P_t}D_C(t)^2
=1+\chi^2(P_{C,t}^{\,0}\Vert P_t).
\tag{NW6}
\]
方向始终是 alternative 相对于原输出。它包含坐标 \(I\cap C\) 的纯噪声改变及外部删边改变。

## 3. 实际完整后验的精确分解

NW5 和 NW3 立即给
\[
E\,r_C(h(t))=a_Ce^{-tq(C)/2},\qquad
E\operatorname{Var}(X\mid Y(t))
=\sum_Cw_Ce^{-tq(C)}\Xi_C^G(t).
\tag{NW7}
\]
令 \(P_G(t;X)=E|E[X\mid Y(t)]|^2\)。将每个 second moment 拆成均值平方和方差，得到
\[
\boxed{\quad
P_G(t;X)=V E_{{\cal Q}_X}\!\left[1-e^{-tq(C)}\right]
-\sum_CW_X(C)\operatorname{Var}_{P_t}r_C(h(t)).
\quad}
\tag{NW8}
\]
所以 \(0\le P_G(t;X)\le V E_{\cal Q}(1-e^{-tq(C)})\)。这是带精确余项的 Gaussian soft-hit 上界，不是把 actual prior 换成 Gaussian spins。

还有一个有限但通常代价过大的上界。对固定外部 spins，在均匀 \(C\)-spin 平均下，所有 incident-edge 项及 \(C\) 内场项的平均为零；Jensen 因而给 \(Z_\Lambda(h)\ge Z_{\Lambda\setminus C}(h)\)。所以 \(0<r_C(h)\le1\)，从而
\[
w_Ce^{-tq(C)}
\le E[W_X(C)r_C(h(t))^2]
\le \frac{w_C}{a_C}e^{-tq(C)/2}.
\tag{NW9}
\]
左边是 Jensen，右边用 \(r_C^2\le r_C\)。因子 \(a_C^{-1}\) 是原 partition 删除成本，不能省略。

### 完整 hard-minus-Gaussian 缺口

令 \(P_H(I;X)=E|E[X\mid\sigma_I]|^2\)。对 \(C\cap I=\varnothing\)，CL 的同一原 observable
\[
L_C=\exp\left(-\sum_{e:e\cap C\ne\varnothing}J_e\sigma_e\right)
\]
满足 \(r_C(h(t))=E[L_C\mid Y(t)]\) 和 \(r_C^I=E[L_C\mid\sigma_I]\)。因为给定 \(\sigma_I\) 后 Gaussian noises 不再携带有关 \(L_C\) 的信息，真正的嵌套是 \(Y\subset(Y,\sigma_I)\)，且 \(E[r_C^I\mid Y]=r_C(h(t))\)。由 CL6 与正交投影，
\[
\boxed{\begin{aligned}
P_H(I;X)-P_G(t;X)
&=\sum_{C:C\cap I\ne\varnothing}w_Ce^{-tq(C)}\Xi_C^G(t)\\
&\quad-\sum_{C:C\cap I=\varnothing}W_X(C)
E\!\left[(r_C^I-r_C(h(t)))^2\right].
\end{aligned}}
\tag{NW10}
\]
第二行是不可无故删去的非正项。丢掉它可得原预算上界；这仍要求控制实际 \(\Xi_C^G\)，或保留并支付该抵消。对有同支持正线性 envelope 的 Lipschitz 目标 \(f\)，HG9–HG10 的 conditional FKG argument 将其缺口上界化为这个 \(X\) 的缺口；不把支持移入观察域。

## 4. Gaussian filtering 中的 current 权重补偿

使用时间一致的等价记录 \(dO_i(u)=\sqrt{q_i}\sigma_i\,du+dB_i(u)\)。终点 \(O_i(u)/\sqrt u\) 给 NW4。置 \(h_i(u)=\sqrt{q_i}O_i(u)\)，\(m_i(h)=E_h\sigma_i\)，并令
\[
\widetilde m_i^C(h)=
\begin{cases}E_{\Lambda\setminus C,h}\sigma_i,&i\notin C,\\0,&i\in C,\end{cases}
\qquad d_i^C(h)=\widetilde m_i^C(h)-m_i(h).
\]
有限 Bayes formula 给 innovations \(W_i\) 和 \(dh_i=q_im_i\,du+\sqrt{q_i}\,dW_i\)。在同一 filtration 下，
\[
\boxed{\quad
dr_C=r_C\sum_i\sqrt{q_i}\,d_i^C\,dW_i-\frac12q(C)r_C\,du,
\qquad dD_C=D_C\sum_i\sqrt{q_i}\,d_i^C\,dW_i .
\quad}
\tag{NW11}
\]
这是直接 Itô 计算：在 \(i\notin C\) 时，
\(\partial_i\log r_C=\widetilde m_i^C-m_i\)、
\(\partial_i^2\log r_C=(1-(\widetilde m_i^C)^2)-(1-m_i^2)\)，漂移相消；在 \(i\in C\) 时，分子无该场，剩下 \(-q_i r_C/2\)。删除坐标的 variance 也是零，不能错误地当成公平 spin 的一。

置 \(\rho_C=W_X(C)r_C^2\)，则
\[
d\rho_C=2\rho_C\sum_i\sqrt{q_i}\,d_i^C\,dW_i
+\rho_C\left[\sum_iq_i(d_i^C)^2-q(C)\right]du.
\tag{NW12}
\]
所有 \(r_C\le1\)、\(|d_i^C|\le2\)，有限率和使固定有限时间上的期望与积分合法。特别地，
\[
\frac{d}{du}\Xi_C^G(u)=E[D_C(u)^2\sum_iq_i(d_i^C)^2].
\tag{NW13}
\]
它定位了几何衰减 \(q(C)\) 必须支付的真实似然二阶增长。

### 指定命中子和与仍未证的符号

对确定 \(T\)，令 \({\cal H}_h(T)=\sum_{C:C\cap T\ne\varnothing}\rho_C(h)\)。其期望的漂移为
\[
{\cal A}_{T,q}(h)=
\sum_{C:C\cap T\ne\varnothing}\rho_C(h)
\left[\sum_{i\notin C}q_i(\widetilde m_i^C-m_i)^2
-\sum_{i\in C}q_i(1-m_i^2)\right].
\tag{NW14}
\]
这是 CL18 的连续版本。固定一个 \(i\)，令其它场不变，用 \(m_i\) 参数化 \(h_i\)，CL19 表明 \({\cal H}_h(T)=A_2m_i^2+A_1m_i+A_0\)。NW14 中该 \(q_i\) 项精确为 \(q_i(1-m_i^2)^2A_2\)。因此一般条件 \(A_2\le0\) 若成立，会使全部 Gaussian local observations 下的这份子和成为 supermartingale；本稿没有证明该条件。

当 \(T=\Lambda\)，总协方差过滤恒等式给严格的已证符号
\[
\sum_C\rho_C\big((d_i^C)^2-\mathbf1_{\{i\in C\}}\big)
=-\operatorname{Cov}_h(X,\sigma_i)^2.
\tag{NW15}
\]
它是完整子和的恒等式，不能替代 NW14 中指定命中的子和。零场时所有 \(d_i^C=0\)，NW14 非正；该初始符号也不能延拓成一般场结论。

## 5. 原 native 硬记录在 Gaussian 背景后的新增信息

另按原 ordered-source law \(b_ab_bG_{ab}/V\) 抽一条 sourced current，取其完整 marked odd component，顶点集为 \(S\)。当 \(a=b\) 时保留两重 physical marks，根可孤立。该 native 几何及其全部 metadata 独立于新的原自旋样本和 Gaussian noises。它与 NW2 的 source-plus-vacuum 分量不是同一几何。

对任意固定 signed field \(h\)，CL6 的 proof 仍给
\[
\operatorname{Var}_h(E_h[X\mid\sigma_S])\le {\cal H}_h(S).
\]
为明确这个 extension，在同一 \(\mu_h\) 上使用
\(L_{C,h}=\exp(-\sum_{e:e\cap C\ne\varnothing}J_e\sigma_e-\sum_{i\in C}h_i\sigma_i)\)。
当 pins 避免 \(C\) 时，它的 conditional expectation 正是相应的 partition ratio；总方差与 ratio 方差的 CL6 分解原样成立。

记
\[
J_{\rm nat,G}(t)=E\left|E[X\mid S,\sigma_S,Y(t)]-E[X\mid Y(t)]\right|^2.
\]
先固定 \(S\)，再条件于 \(Y\) 的实际 signed-field law，得到
\[
\boxed{\quad
J_{\rm nat,G}(t)
\le E_S E_{P_t}{\cal H}_{h(t)}(S)
=V E_{S,C\sim{\cal Q}_X}
\left[\mathbf1_{\{C\cap S\ne\varnothing\}}e^{-tq(C)}\Xi_C^G(t)\right].
\quad}
\tag{NW16}
\]
这里 \(S,C\) 在取样阶段独立，平均仍是它们各自的原 law。Gaussian 记录没有删到 native 坐标。

采用 NPR8／NI16 的完整 original native/augmented comparison，初始平均为
\(E_S{\cal H}_0(S)\le(2\delta-\delta^2)V=\theta V\)。因此
\[
\frac{J_{\rm nat,G}(t)}V
\le \theta+\frac1V\int_0^tE_S E_{P_u}{\cal A}_{S,q}(h(u))\,du
\le \theta+\frac1V\int_0^tE_S E_{P_u}[{\cal A}_{S,q}(h(u))]_+\,du .
\tag{NW17}
\]
控制最后这个真实原平均是一个充分条件；现在仍开放。NI 已支付的 weighted initial magnetization cost 是不同的量，不能把它直接宣布为 NW17 的正漂移预算。OP24–OP28 的 complete-to-native 线性删除损失也没有消失。

## 6. 原 current 平均下的删除协方差：精确四阶与两次访问余项

以下全部是在零场。将诱导 complement covariance 补零到 \(\Lambda\)，定义
\[
B_C(i,j)=G_{ij}-G^{\Lambda\setminus C}_{ij}.
\]
原铁磁 domain comparison 给 \(0\le B_C(i,j)\le G_{ij}\)。不声明 \(B_C\) 半正定。

在 NW3 对 \(h_i,h_j\) 微分。零场 spin-flip symmetry 使每个 \(r_C\) 的一阶导数为零；二阶导数为
\(\partial_i\partial_jr_C(0)=-a_CB_C(i,j)\)。因此
\[
\boxed{\quad
E_{{\cal Q}_X}B_C(i,j)
=-\frac{\kappa_4(X,X,\sigma_i,\sigma_j)}{2V}.
\quad}
\tag{NW18}
\]
允许 \(i=j\)，也允许它们与 X 的任意源标签重复。用 \(b_ib_j\) 收缩即得
\[
E_{\cal Q}\big[V-V_{\Lambda\setminus C}(b)\big]=\delta V,
\quad V_{\Lambda\setminus C}(b)=
\sum_{i,j\notin C}b_ib_jG^{\Lambda\setminus C}_{ij}.
\tag{NW19}
\]
这是原四阶缺陷的精确 variance-deletion 平均，不要求分量的典型大小或正容量。

还可以保留已知 augmented 两次访问上界的精确余项。对任意有限非负率 \(q\)，置 \(D_q=\operatorname{diag}(q_i)\)、
\(\Gamma_C(q)=\|\sqrt{D_q}B_C\sqrt{D_q}\|_{\rm HS}^2\)。由 NW12 在 \(u=0\) 再求一次平均导数，
\[
\frac{d^2}{du^2}E\rho_C(h(u))\bigg|_{u=0}
=w_C\left[q(C)^2+\Gamma_C(q)\right].
\]
理由是 \(d_i^C(0)=0\)、\(\partial_jd_i^C(0)=-B_C(i,j)\)，故
\(\frac{d}{du}E(d_i^C)^2|_0=\sum_jq_jB_C(i,j)^2\)。
另一方面实际 posterior covariance
\(c_i(u)=\operatorname{Cov}(X,\sigma_i\mid Y(u))\)
的 drift 为 \(-\sum_jq_j c_j\operatorname{Cov}(\sigma_i,\sigma_j\mid Y)\)；
其 diffusion coefficient 是第三 cumulant，在零场初始时为零。
因而 \(-P_G''(0;X)=2F^\mathsf T D_qGD_qF\)。两边相等给
\[
\boxed{\quad
E_{\cal Q}\left[q(C)^2+\Gamma_C(q)\right]
=\frac{2F^\mathsf T D_qGD_qF}{V}.
\quad}
\tag{NW20}
\]
比较非负率的二次多项式系数，得到更精确的逐点式
\[
\boxed{\quad
{\cal Q}_X(i,j\in C)+E_{\cal Q}B_C(i,j)^2
=\frac{2F_iG_{ij}F_j}{V}.
\quad}
\tag{NW21}
\]
对角上 \(B_C(i,i)=\mathbf1_{\{i\in C\}}\)，所以 NW21 恰给
\({\cal Q}_X(i\in C)=F_i^2/V\)。
非对角上丢掉第二项才是 PC22 中使用的 two-visit 上界。这里保留其删除协方差余项，不改变原访问律。

## 7. 同 SQ 的 \(C\sqrt\delta\) 删除信息预算

使用原完整 Gaussian 源和同一 SQ：
\[
w_i=e^{-|i|^2/(2N^2)},\quad W=\sum_iw_i,\quad
\lambda=(G*w)_0,\quad V=E(\sum_iw_i\sigma_i)^2,\quad
a=\lambda/W,\quad \eta^2=V/(W\lambda),\quad q_i=w_i/\lambda.
\tag{NW22}
\]
既有原模型输入是 \(W\asymp N^3\)、\(c\le\eta^2\le1\)、\(F_i\le\lambda\)，以及同一 SQ 的
\[
G_{ij}\le Ca K_N(i,j),\quad
K_N(i,j)=\max\left\{1,\left(\frac{N}{1+|i-j|_\infty}\right)^{3/2}\right\}.
\]
另有实际 critical infrared bound \(G_{ij}\le C/(1+|i-j|_\infty)\)。这些均保留 PC20–PC21／SB/SQ 的来源与范围；没有另选序列或输入两侧纯幂律。

先在有限模型进行证明，随后按下一节的原 outer-box 次序应用。置
\[
\bar B(i,j)=E_{\cal Q}B_C(i,j),\quad
c(i,j)=\bar B(i,j)/a,\quad \mu(i)=w_i/W.
\]
NW18、GKS 对 \(X^2\) 与 \(\sigma_i\sigma_j\) 的 covariance 非负，给
\[
0\le\bar B(i,j)
=\frac{VG_{ij}+2F_iF_j-E[X^2\sigma_i\sigma_j]}{2V}
\le\frac{F_iF_j}{V},\qquad
0\le c(i,j)\le\eta^{-2},\quad
\sum_{i,j}\mu(i)\mu(j)c(i,j)=\eta^2\delta.
\tag{NW23}
\]
GKS 的使用包括所有重复标签：\(X^2\) 展开成非负系数的偶 spin products，常数项贡献零 covariance。

Gaussian lattice probabilities 有 \(\sup_i\mu(i)\le CN^{-3}\)。因此在乘积 \(\mu\otimes\mu\) 下
\[
\Pr\{K_N>L\}\le CL^{-2}\quad(L\ge1),\qquad
E[K_N\mathbf1_{\{K_N>L\}}]\le C/L.
\tag{NW24}
\]
证明仅数 \(1+|i-j|_\infty<N L^{-2/3}\) 的格点。当右端小于一时集合为空；否则球内点数至多 \(CN^3L^{-2}\)。对角质量与最大值 \(N^{3/2}\) 一并保留。第二式是 layer-cake 的 \(L\Pr\{K_N>L\}+\int_L^\infty\Pr\{K_N>s\}\,ds\)。

因为 \(B_C^2\le G B_C\) 逐项，
\[
E_{\cal Q}\Gamma_C(q)
\le\sum_{i,j}\frac{w_iw_j}{\lambda^2}G_{ij}\bar B(i,j)
\le C\int K_Nc\,d\mu^{\otimes2}
\le C(L\delta+L^{-1}).
\]
取 \(L=\delta^{-1/2}\)；\(\delta=0\) 时直接用 NW23。于是
\[
\boxed{\quad E_{\cal Q}\Gamma_C(q)\le C\sqrt\delta.\quad}
\tag{NW25}
\]
另以 \(G/a\le C/[a(1+|i-j|)]\) 的 weak-\(L^3\) 尾做同样截断，令 \(\rho=N^2/\lambda\)，可得
\[
\boxed{\quad
E_{\cal Q}\Gamma_C(q)
\le C\min\left\{\sqrt\delta,\ \frac{N^2}{\lambda}\delta^{2/3}\right\}.
\quad}
\tag{NW26}
\]
具体地 \(\Pr\{G/a>L\}\le C\min\{1,\rho^3L^{-3}\}\)；取 \(L=\rho\delta^{-1/3}\)，两部分都至多 \(C\rho\delta^{2/3}\)。这不是删去 trace budget 中的 \(\log N\)：它控制的是原分量平均的 covariance difference，利用了原四阶质量。

### Gaussian covariance 参照的一个严格后果

在任一有限观察窗令
\(A=I+t\sqrt{D_q}G\sqrt{D_q}\)、
\(A_C=I+t\sqrt{D_q}G^{\Lambda\setminus C}\sqrt{D_q}\)。
两者及其直线插值均至少为 \(I\)。对 \(-\log\det\) 沿线积分 Hessian，
\[
D_{\rm KL}\big(N(0,A_C)\Vert N(0,A)\big)
\le\frac14t^2\Gamma_C(q).
\tag{NW27}
\]
所以 NW25 给原 \({\cal Q}\) 平均的该 KL 至多 \(Ct^2\sqrt\delta\)，并由 Pinsker 给平均 TV 平方同阶上界。此处比较的是明确的 Gaussian covariance 参照；NW6 的真实 Ising 输出 \(\chi^2\) 尚未被它替代。平均 Hilbert–Schmidt 小量也不能自行控制该 \(\chi^2\) 的指数尾。

## 8. 真实 critical free state 的极限次序

NW1–NW21 是有限图恒等式，不用 critical 输入。NW25–NW26 有一个只依赖原 spin moment convergence 的安全实际模型表述：固定实数 \(N\)，在真实 free outer boxes \(\Lambda_L\uparrow\mathbb Z^3\) 上取同一完整 Gaussian 源的限制 \(w|_{\Lambda_L}\)，使用原 \({\cal Q}_{N,L}\) 及其删除图。率一直取规定无限态的 \(q_i=w_i/\lambda_N\)，而非重新选择更有利的归一化。

令 \(B_{L,C}=G_L-G_{\Lambda_L\setminus C}\)，补零到盒外。原 free covariance 满足 \(G_L\le G\)，且 \(F_{L,i}\le F_i\le\lambda_N\)。固定 \(N\) 时，Gaussian summability 给 \(V_{N,L}\to V_N\) 与 \(\delta_{N,L}\to\delta_N\)，所以所有充分大的 outer boxes 有 \(V_{N,L}\ge V_N/2\)。在 NW23 用
\[
c_L(i,j)=\frac{E_{{\cal Q}_{N,L}}B_{L,C}(i,j)}{\lambda_N/W_N}
\]
替代 \(c\)。则其上界仍为统一常数，而
\(\int c_L\,d\mu_N^{\otimes2}=\delta_{N,L}V_{N,L}/(W_N\lambda_N)\)。
因此同一截断证明给真正原平均的结论
\[
\boxed{\quad
\limsup_{L\to\infty}
E_{{\cal Q}_{N,L}}
\|\sqrt{D_{q_N}}B_{L,C}\sqrt{D_{q_N}}\|_{\rm HS}^2
\le C\min\left\{\sqrt{\delta_N},\frac{N^2}{\lambda_N}\delta_N^{2/3}\right\}
\quad(N\in{\rm SQ}).
\quad}
\tag{NW28}
\]
outer threshold 可以依赖 \(N\)。这项结论不需要新构造 infinite nonlocal component law，也不需要交换 current limit 与尺度极限。如果另使用已构造的完整 infinite augmented component law，必须保留其 fixed-source localization 前提，再逐有限观察窗通过；本稿不把这个额外 passage 当成新的无前提定理。

对 NW10 的实际 hard-minus-Gaussian gap，先固定 \(N,t\)、有限观察 \(I\) 和有限目标，在 free outer boxes 应用未归一化预算。finite spin atoms 与 finite Gaussian mixtures 的 energies 收敛，因此极限 gap 至多为右边正预算的 \(\liminf_L\)。随后恢复固定 \(N\) 的可和源，并在同一噪声 coupling 下令有限观察窗增加；hard 和 Gaussian 两个 projector 分别在 \(L^2\) 收敛。二者差未必随窗口单调，安全上界保留相应的依次 \(\liminf\)。尺度 \(N\) 最后变化。

NW16–NW17 的明确新结论保持在原 finite native experiment；若用于完整 infinite native record，则还需采用 NPR／NI 所记的 fixed-source current localization、summable endpoint mixture 与独立自旋样本 passage。其缺少的实质输入仍是 NW17 的 positive-drift 原平均，不是一个尚未命名的独立掩码或已被证明的 native recovery。

## 9. 计算、失败记录和研究意义

精确作者检查在 scratch 的 batch15_native_witness_check.py 中完成，使用 uv run Python 与 Fraction。由 normalized zero-field spin partitions 对全部子集递推 \(W_X(C)\)，没有截断 integer-current counts。10 个有限正源 fixtures 覆盖单点、单边、三点路径、三角形和四圈；78 个逐点四阶恒等式、78 个 actual filtering generator 恒等式、10 个 NW20 二次和式均完全相等。654 个指定子和符号也在这些 fixtures 中通过，但不作为一般符号证明。

另两次浮点探索共检查 2,386 个 3–7 顶点 signed-field 背景，目的是寻找 CL18 的反例。最大正数约 \(1.8\times10^{-15}\)，没有产生可精确重建的正反例。该筛查没有给出一般定理，且没有临界 box 或尺度外推；两个脚本和原结果均按作者探索记录保存。

两个可解析核对的失败界限：

1. 单个独立公平 spin，\(C=I\)，删边后的公平-spin channel 与原 channel 相同；若误用它替代 NW5 的纯噪声 alternative，会把 residual energy 写成 \(e^{-tq}\)。真实 residual 是 \(k(tq)=e^{-tq/2}E\operatorname{sech}(\sqrt{tq}Z)>e^{-tq}\)（正强度时纯噪声输出与 BPSK mixture 不同，NW6 的 \(\chi^2>0\)）。因此 zero signal 的区别不可省略。
2. 三点路径，目标为中点 spin，\(I\) 为两端，\(\tanh J=1/3\)。\(P_H=1/5\)，原 augmented hit mass 为 \(17/81\)，CL／NW10 的 \(t=0\) 负平方差为 \(4/405>0\)。任意有限正 Gaussian 强度下，端点乘积的两种值仍有正 posterior probability，因此对应 negative square 仍严格正。缺口不是单独一个未加权 miss probability。

CL 已证明固定耦合 comb 的单分量 hard-output likelihood 可指数增长；HG 已证明零场 exterior envelope 的 inverse-precision 预算在完整 Gaussian strip 上发散；UE 的 all-strength 能量闭合明确要求目标的 observable support。它们与本稿一致地保留了 hard exterior recovery 的未证范围。

这里新增的可接续信息是：真实 Gaussian current 权重的漂移可精确列账；原四阶缺陷控制了 averaged deletion covariance；已有 two-visit 上界有一个明确的非负删除余项。下一步可以攻 NW17 的指定命中正漂移，或把 NW28 的平均协方差控制升级为真实 deleted-output 似然控制。单独的 covariance-参照 KL、有限曲率筛查、PC 的 \(N^{-1/2}\) floor 均未给正 native 见证。原固定纯幂、全部实网格 full law、所有 Schwartz moments、严格非高斯幅度、应力 Ward closure 与完整 Möbius 协变仍未解决。
