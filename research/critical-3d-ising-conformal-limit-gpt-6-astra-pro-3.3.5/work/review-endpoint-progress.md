# 完整倾斜、增长奇源及远端正外场的独立复核

日期：2026-10-07。第九批。固定原题的三维最近邻、零场、临界自由 Ising 态。本稿只写本 unit；所有同行稿只读、地位平等。

本次完整读取 3.3.2 的有限倾斜主稿、独立推导和最终复核，以及 3.3.3 的增长奇源主稿和最终复核。有限倾斜的矩阵输入、全部常数、实际均值及完成空间独立重建通过；增长奇源的新增组合、归一化代数、观测记录和指数预算通过。定量奇源结论仍明确使用其此前的临界 pair exterior、桥和规则环带定理，本次没有把所有历史依赖重新认证一遍。

第 4–5 节在已明确列出的实际 pair 输入下给本次独立继续：重建有限奇源数的相对预算并细化其小量区间余项；将之求和为任意远端非负有限方差源的完整实倾斜磁化比估计。提交前新同步来源显示，相对 multiplicity 省去一个源数因子的机制已有同行证明；本稿保留其归属，并在第 8 节记录平行结果与准确差别。第 6 节说明为何用正缺陷总量的绝对可积性来关闭尺度积分，会把同一个探针推向 Gaussian，而不能制造严格非高斯振幅。

这些结果不证明固定纯幂幅度、全场唯一性、严格四阶振幅或特殊共形协变。新推论 R11–R27 已由独立分支完成第二次审查，见 [review-exterior-tilt.md](review-exterior-tilt.md)。其批准范围包括显示的源数常数与倾斜极限，不把历史 pair／bridge 长链重新认证，也不涵盖本稿第 2、6 节。

第 2、6 节另经非作者完整核算，见 [review-tilt-scale.md](review-tilt-scale.md)；批准的定义域、实际均值及 same-scalar 极限范围均与正文一致。§8 的晚到来源比对由本分支与另一分支分别阅读完成；root 另读回全稿及两份独审。

## 1. 固定来源与读取边界

仓库：TheorySwampland/ising-model。以下均在提交
\[
\texttt{731a34cea511eda2cdbad84cda6fa59755af6209}
\]
通过 GitHub connector 读取；递归 tree 未截断，文件返回的 blob 与 tree 相同。路径前缀分别为：

- U2：research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/；
- U3：research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/。

| 路径 | Git blob | 本次读取 |
| --- | --- | --- |
| U2/work/finite-tilt-endpoint-response.md | 415f7e1f84f41b008b0abd9bc1652aef60f71051 | 全文，主公式 FT1–FT27。 |
| U2/work/finite-tilt-independent-derivation.md | 425b90a3848c35a103e9d052a9fb01d8ae09d9e4 | 全文，保留其旧／新结果区分。 |
| U2/work/review-finite-tilt-endpoint-response.md | e0d6ff767b398c9f3613e91604a48d84a42db7ad | 全文，与主稿实际 blob 核对。 |
| U3/work/growing-odd-source-factorization.md | 2268ef099a200e597928b4e40fbc6f11e1f01a4e | 全文，GO1–GO44、来源和极限次序。 |
| U3/work/review-growing-odd-source-factorization.md | 1f82c14da71f851899b1fc4f4aef8a9214a8f887 | 全文；其批准限于固定源数，不直接借作本稿增长源数的批准。 |
| U2/work/fourth-cumulant-matrix-and-field-comparison.md | 0737ca3d32e3fbb2078b86e61830b2560bdb92c7 | 全文；本稿重算 DSS Hessian、两点钉扎 Schur 及增广图。 |
| U3/work/source-multiplicity-response.md | ed714c80d02efcaac1d3136261465a64e5869dd6 | 完整读取 §1–4 所需有限源证明；后段只作范围检查。 |
| U2/work/positive-tilt-radial-response.md | b86671f0a7d0681870606e3a19af40c890f6781e | §1–3 及其后章节的结论／范围检查，用于避免重复 Gaussian 源的既有结果。 |
| U2/work/positive-tilt-source-multiplicity.md | 61db9d730820f9b51ea61623ea0a2c796170acb7 | 定义、Taylor 归一化、章节及最终范围检查；未再认证整个旧长证明。 |

增长奇源稿调用而本次未完整重审的两项关键历史来源，在同一 ref 下为：

- U3/work/quadratic-annular-source-comparison.md，blob
  \(\texttt{69250e88477e475c0659aa22615b92fb5910a8e0}\)；
- U3/work/regular-annuli-susceptibility-upgrade.md，blob
  \(\texttt{c952f5895a4d4627b8a140022169b56ca6ddb574}\)。

本次重新直接打开一级来源：
[Ding–Song–Sun v3](https://arxiv.org/html/2107.09243v3)，Theorem 1.1 / Corollary 1.3；
[ADC v4](https://arxiv.org/html/1912.07973v4)，§3.2、footnote 3、式 (3.10) 的固定有限源无限体积范围；
[Panis v1](https://arxiv.org/html/2406.15243v1)，Theorem 3.1 的 \(d\ge3\) 定性 IIC。
后者不是下述逆对数定量率的文献来源。没有使用 ADC 的字面 actual-spectator 高阶上界。

## 2. 完整有限倾斜的独立重建

### 2.1 Loewner 输入需要两点钉扎，不能从逐项比较推出

在有限零场铁磁图上，DSS 给任意有符号场 \(tr\) 下
\(\operatorname{Cov}_{tr}(\sigma_a,\sigma_b)\le G_{ab}\)。
零点处的二阶 Hessian 因此满足
\[
-\kappa_4(\sigma_a,\sigma_b,r\cdot\sigma,r\cdot\sigma)\ge0.
\tag{R1}
\]
它对任意实 \(r\) 成立，所以固定标记 \(a,b\) 的矩阵
\(D^{ab}_{ij}=-\kappa_4(\sigma_i,\sigma_j,\sigma_a,\sigma_b)\)
为半正定。

若 \(a\ne b\) 且 \(g=G_{ab}\in(0,1)\)，在两个标记坐标上的块为
\[
2g\begin{pmatrix}1&g\\g&1\end{pmatrix}.
\]
写 \(u_i=G_{ia},v_i=G_{ib}\)。其 Schur 补的减去项为
\[
\frac{2g}{1-g^2}
\{u_iu_j+v_iv_j-g(u_iv_j+v_iu_j)\}.
\]
将条件均值
\((u_i\pm v_i)/(1\pm g)\) 及条件二点
\((G_{ij}\pm G_{ijab})/(1\pm g)\) 代入，准确得到
\[
\mathscr S=\frac{1-g^2}{2}(C^- -C^+)\succeq0.
\tag{R2}
\]
对给定有限字段 \(H\ge|h|\)，另加两点 \(a,b\)，分别以
\((H_i+h_i)/2,(H_i-h_i)/2\) 铁磁耦合到原顶点；加一条正的 \(ab\) 边保证 \(0<g<1\)。
两种钉扎在原图上产生 \(h,H\)，故
\[
C_h\succeq C_H\qquad(H\ge|h|).
\tag{R3}
\]
特别地，对非负源 \(f\) 有 \(0\preceq C_{tf}\preceq G\)，负 \(t\) 用整体翻转。这里没有断言任意混号场的协方差都在 Loewner 意义小于 \(G\)。

### 2.2 replica 下界与中心方向的准确改善

取 \(X=f\cdot\sigma\)，\(f\ge0\)，\(\mathbb EX^2=1\)，
\(M(t)=\mathbb Ee^{tX}\)。对任何与 \(X\) 同时翻转变号的 \(Y\in L^2\)，两个独立副本给
\[
\operatorname{Var}_tY
=\frac{\mathbb E[(Y_1-Y_2)^2
          \cosh(t(X_1+X_2))]}{2M(t)^2}
\ge \frac{\mathbb EY^2}{M(t)^2}.
\tag{R4}
\]
若再有 \(\mathbb EXY=0\)，令
\(H_t(Y)=\mathbb E[Y^2(\cosh(tX)-1)]\)。
利用
\[
|\sinh u-u|\le\cosh u-1
\]
和带权 Cauchy–Schwarz，
\[
|\mathbb E[Y\sinh(tX)]|^2
\le H_t(Y)(M(t)-1).
\]
因此
\[
\boxed{\operatorname{Var}_tY
\ge \frac{\mathbb EY^2}{M(t)}
      +\frac{H_t(Y)}{M(t)^2}.}
\tag{R5}
\]
实际倾斜均值保留在方差中，没有被当作零。这个改善只在原始协方差正交方向成立；单自旋源方向的方差为 \(M^{-2}\)，不能把全空间系数擅自升成 \(M^{-1}\)。

由 (R3) 积分 \((\log M)''\le1\)，得到 \(M(t)\le e^{t^2/2}\)。
主稿该部分无需 Lee–Yang。

### 2.3 端点算子与压缩的因子

在实际概率
\[
\pi(u,v)=f_uf_vG_{uv},\qquad \nu(u)=f_u(Gf)_u
\]
上，\(K\) 为可逆 partner 核，\(0\le K\le I\)，\(K1=1\)。
写 \(Y_r=\sum f_ur_u\sigma_u\)，\(Jr(u,v)=r_u+r_v\)，则
\[
A_r=\|r\|_\nu^2,\quad B_r=\mathbb EY_r^2=\langle r,Kr\rangle_\nu,
\quad \|Jr\|_\pi^2=2(A_r+B_r).
\tag{R6}
\]
真实倾斜协方差定义 \(K_t\)，而
\[
A_z=K-\frac1z\int_0^zK_t\,dt,\qquad
b_f(z)=1-\frac1z\int_0^zM(t)^{-1}\,dt.
\]
由 (R5)，对 \(\mathbb E_\nu r=0\)，
\[
0\le \langle r,A_zr\rangle
\le b_f(z)B_r-\mathcal E_z(r),\qquad
\mathcal E_z(r)=\frac1z\int_0^z\frac{H_t(Y_r)}{M(t)^2}\,dt.
\tag{R7}
\]
按照主稿实际定义
\(\langle Jr,T_zJs\rangle_\pi=2\langle r,A_zs\rangle_\nu\)，
准确的余量为
\[
\frac{b_f(z)}2\|Jr\|_\pi^2-\langle Jr,T_zJr\rangle_\pi
\ge b_f(z)(A_r-B_r)+2\mathcal E_z(r).
\tag{R8}
\]
所以 \(0\le T_z\le b_f(z)I/2\)，\((I-T_z)^{-1}\) 的范数小于 2。拉回坐标后的
\((I+K_0)^{-1}Q_0A_z\) 不可交换因子；自伴性属于拉回的 pair 度量。
独立两自旋 \(X=(\sigma_1+\sigma_2)/\sqrt2\)、
\(Y=(\sigma_1-\sigma_2)/\sqrt2\) 满足 \(XY=0\)，使 (R8) 两项损失同时为零，核准 \(b_f/2\) 的准确系数。

本次也核对了固定源 Taylor 系数 \(A_z=(z^2/6)D_f+O_f(z^4)\)；
实际 Gaussian 源下以正路径下界证明 Hilbert–Schmidt 紧性；
先固定源／尺度再去有限体积和源截断；
以及 \(r\in L^2(\nu)\) 通过 \(\mathbb EY_r^2\le\|r\|_\nu^2\) 的完成。
这些步骤均未提供随源尺度统一的严格谱隙。一般源路径必须另有
\(a=f'/f\in L^2(\nu)\)，不能从 \(f'\in\ell^1\) 推出。

## 3. 增长奇源主稿的作用和依赖

该稿已不是固定根窗口的定性重述。它在实际临界模型中给：

1. 固定奇数 \(k\) 个任意远端 ports，根窗口 \(n\le N^\delta\)、\(\delta<1/108\) 时，局部完整整数单 current 律与 pair-current/IIC 的 TV 误差为 \(C_{k,\delta}/\sqrt{\log N}\)。
2. 根窗口 \(h=N^a\)、\(a<1/36\)，选一个更大的幂次缓冲后，奇源 spin ratio、根 multiplicity 及完整 exterior-total/marked-partition 联合记录为 \(C_{k,a}/\log N\)。

两个观测空间不能合成一个未经证明的局部／外部独立性结论。第二项的 exterior 含所有 crossing edges；第一项只观察固定有限局部边集中的全部整数 counts。

新增 rooted reflected escape 中，固定 folded strands 后切换一条从实际源到镜面的确定路径，将源 \(a\) 变为镜像 \(\theta a\)，保留所有 factorial 权重。目标两源在镜面两侧，故 folded hit 自动成立。这给原始单 current 的
\[
G_{ab}\,\mu_{ab}(C_a\not\subset\Lambda_S)\le C/S.
\]
与经典 \(G_{ab}\ge cH^{-2}\) 相合为 \(\rho_H(S)\le CH^2/S\)。
既有 quadratic exterior 定理另有一个 \(g_*(H)^{-1}\)；
正确代价是 \(CH^4/S\)，没有漏掉第二个分母。

本稿第 4–5 节准确采用的两个定量输入为：对固定
\(0<\kappa<1/3,\ 0<\nu<1/6\)，
\[
\eta(h,N):=\sup_{\substack{u,v\in\Lambda_h\\p\notin\Lambda_N}}
\left|\frac{G_{vp}}{G_{up}}-1\right|
\le C_\kappa h(N-h)^{-\kappa},
\tag{R9}
\]
这里从源稿的 log-ratio 界转成 ratio 界，只在
\(h(N-h)^{-\kappa}\) 小于固定常数的范围使用；下文选择的幂次满足这一条件。
\[
\mathfrak m_h(s):=
\sup_{\substack{u,v\in\Lambda_h\\p\notin\Lambda_s}}
\operatorname{TV}(\mu_{up}|_{\mathcal E_{\Lambda_s}},
                  \mu_{vp}|_{\mathcal E_{\Lambda_s}})
\le C_\nu/\log s,\qquad h\le s^\nu.
\tag{R10}
\]
(R10) 是该稿 GO15，来自既有 quadratic 比较、上述 rooted 代价和规则环带。参数需要
\(\nu<d,\ \gamma>3/2,\ \gamma d<e<1/4\)；
存在性正是 \(\nu<1/6\)。本次核准该代入和量词，没有另将早期规则环带的全部证明链标成独立重证。

从有限 multiplicity 混合到 GO23 不丢任何源配分函数。随后
\(a<\nu b,\ b<\kappa/2\) 给 \(a<1/36\)；
局部 IIC 还需 \(2\delta<\alpha,\ \gamma\alpha<a\)，
故 \(\delta<1/108\)。这些都是严格端点。共同 annular mixture 比较使最后一次 pair-to-IIC 使用原 \(N\)，没有在更小 marker 半径重新付一个尺度损失。

无限体积次序亦正确：先固定全部源与缓冲，应用有限 marked-component 截断和固定有限局部 parity-to-count 核，再改变外部尺度。没有用局部弱收敛声称整个 exterior 的有限体积 TV 收敛。

## 4. 独立并行重建：相对源数预算与小量区间细化

本节只用源稿的有限恒等式、(R9)–(R10) 及已经显式带源数的 nonroot hit 估计。不把其固定 \(k\) 的最终常数直接当成增长 \(k\) 一致常数。

令 \(P\subset\Lambda_N^c\) 是任意有限奇数源集，\(|P|=k\)，
\(u,v\in\Lambda_h\)，\(W=\Lambda_s\)，\(2h\le s\le N/2\)。
按源稿定义
\[
F_x=g_{\{x\}\cup P},\quad
S_x=\sum_{p\in P}G_{xp}g_{P\setminus\{p\}},\quad
\Omega_x=S_x/F_x,
\]
\[
\alpha_{x,p}=G_{xp}g_{P\setminus\{p\}}/S_x.
\]
\(\nu_x\) 是 vacuum 加 \(\{x\}\cup P\) sourced current 的 total 律；
\(\lambda_x\) 是按 \(\alpha_{x,p}\) 混合的
\((xp,P\setminus\{p\})\) 两 current total 律。有限 switching 给
\[
\frac{d\lambda_x}{d\nu_x}=\frac{K_x}{\Omega_x},
\qquad 1\le K_x,\Omega_x\le k.
\tag{R11}
\]

令 \(\widehat K_W\) 为仅由 exterior crossing record 可见的入窗 port 数。
其与根 multiplicity 的准确差为 nonroot port 数 \(M_W^{x,P}\)。
于是同一个 exterior 函数 \(H_W=1/\max(1,\widehat K_W)\) 在两律支持上取值于 \([1/k,1]\)，并且
\[
A_x:=\mathbb E_{\lambda_x}H_W
=\frac{1-e_x}{\Omega_x},\qquad
e_x=\mathbb E_{\nu_x}\frac{M_W^{x,P}}{\widehat K_W}.
\tag{R12}
\]
此处 \(A_x\) 是标量，勿与第 2 节算子 \(A_z\) 混淆。

写 \(\eta=\eta(h,N)<1/2\)，并令
\[
d=\mathfrak m_h(s)+\frac{\eta}{1-\eta},\qquad
\varepsilon=s^2(N-s)^{-\kappa}.
\]
比较 mixture weights 和相同的附加独立 current，
\[
\operatorname{TV}(\lambda_u^{\rm ext},\lambda_v^{\rm ext})\le d,
\qquad |A_v-A_u|\le(1-1/k)d.
\tag{R13}
\]
逐 port-port 对的 root-excluding switch、GKS 系数上界 1 和边界计数独立给
\[
0\le e_x\le\beta_x:=\nu_x(M_W^{x,P}>0)
\le C_\kappa\binom{k}{2}\varepsilon.
\tag{R14}
\]
这里没有隐藏更大的 \(k\) 常数：先对每个 \(s,t\in P\) 作两次 switching，排除 root 项，再用同一个二点桥常数，最后作 \(\binom{k}{2}\) 个对与 \(O(s^2)\) 个边界点的和。

**相对 multiplicity 引理。** 若 \(e_v<1\)，则
\[
\boxed{
\left|\frac{\Omega_u}{\Omega_v}-1\right|
\le\frac{(k-1)d+e_u+e_v}{1-e_v}.}
\tag{R15}
\]
证明：设 \(t=\Omega_u/\Omega_v\)，由 (R12) 准确得到
\[
(t-1)(1-e_v)=\Omega_u(A_v-A_u)-e_u+e_v.
\]
使用 \(\Omega_u\le k\) 和 (R13) 即得。这个步骤直接估计比值，避免先控制 \(|\Omega_u-\Omega_v|\) 再用粗下界 \(\Omega_v\ge1\)。

又有 \(S_v/S_u\in[1-\eta,1+\eta]\)，故
\[
\left|\frac{F_v}{F_u}-1\right|
\le \eta+(1+\eta)\frac{(k-1)d+e_u+e_v}{1-e_v}.
\tag{R16}
\]
主稿的共同 wired partition 比较仍给
\[
\operatorname{TV}\bigl(
\mathcal L_{\nu_u}(N^{\rm ext},\mathcal R_u),
\mathcal L_{\nu_v}(N^{\rm ext},\mathcal R_v)\bigr)
\le2(\beta_u+\beta_v)+kd.
\tag{R17}
\]
而原绝对 multiplicity 预算除以 \(k\) 给
\[
\frac{|\Omega_u-\Omega_v|}{k}
\le(k-1)d+e_u+e_v.
\tag{R18}
\]

因此存在不依赖 \(k\)、源位置或根位置的 \(C_\kappa\)，在
\(C_\kappa k^2\varepsilon\le1/2\) 时，
\[
\boxed{
\left|\frac{F_v}{F_u}-1\right|
\ +\ \frac{|\Omega_u-\Omega_v|}{k}
\ +\ \operatorname{TV}(\text{同一 joint exterior record})
\le C_\kappa(kd+k^2\varepsilon).}
\tag{R19}
\]
纯 spin source ratio 比先用 GO20 的绝对 multiplicity 差再代入 GO21 少付一个 \(k\)。这不是本稿首先提出的机制：提交前新同步的 LC11–LC14 已明确继承 U2 的 complete-odd-annular-bound.md OA6–OA9；第 8 节固定来源并记录本次独立并行重建的边界。
该旧相对界给 \(C(kd+k^3\varepsilon)\)，无 \(k^2\varepsilon\) 小量前提；(R15) 吸收误差后的细化是在 \(Ck^2\varepsilon\le1/2\) 范围保留 \(C(kd+k^2\varepsilon)\)。
exterior TV 本来就有这里保留的阶数，本节只将其源数依赖显式追出。绝对 multiplicity 差本身没有被误称也得到同样改进。

固定 \(a<1/36\)，按 GO24 选 \(\kappa,\nu,b\) 使
\[
a<\nu b,\qquad b<\kappa/2,\qquad
h\le N^a,\quad s=\lfloor N^b\rfloor .
\]
则 \(d\le C_a/\log N\)，\(\varepsilon\le C_aN^{-(\kappa-2b)}\)。
所以 (R19) 对 \(k=k_N=o(\log N)\) 一致趋零。源数随 \(N\) 增长，但每次仍有限。
没有在此推出增长 \(k\) 的局部 single-current IIC：它还需要 annular 二阶比较中全部 \(k\) 常数的另一次追踪。

## 5. 独立继续：任意远端正外场的完整倾斜比

### 5.1 精确声明

采用 (R9)–(R10) 的实际临界输入。固定 \(0<a<1/36\)、\(Z<\infty\)。
对所有充分大 \(N\)，任取非零 \(f\ge0\)、\(f\in\ell^1(\mathbb Z^3)\)，满足
\[
\operatorname{supp}f\subset\Lambda_N^c,\qquad
0<\mathbb E Y^2\le1,\qquad Y=\sum_xf_x\sigma_x.
\tag{R20}
\]
源允许随 \(N\) 改变，不要求平滑、连通、有限直径或方位限制。
令
\[
m_u(t;f)=\frac{\mathbb E[\sigma_u e^{tY}]}{\mathbb Ee^{tY}}.
\]
则
\[
\boxed{
\sup_{\substack{u,v\in\Lambda_{\lfloor N^a\rfloor}\\0<|t|\le Z}}
\left|\frac{m_v(t;f)}{m_u(t;f)}-1\right|
\le \frac{C_{a,Z}}{\log N}.}
\tag{R21}
\]
常数对满足 (R20) 的全部源一致。\(t=0\) 时将比值定义为两种线性响应的比，结论亦保持。它是实际离散倾斜，不是假设存在的连续边界迹或 Gaussian 条件场。

### 5.2 odd moment 的相对包络

先取有限支撑 \(f\)。记
\[
c_u=\mathbb E(\sigma_uY)>0,\qquad
H_u(t)=\mathbb E[\sigma_u\sinh(tY)].
\]
零场 GKS 使 \(H_u\) 的全部 odd Taylor 系数非负，故
\[
H_u(t)\ge t c_u\quad(t>0).
\tag{R22}
\]
普通带重复标签的 Wick 上界，把标记 \(\sigma_u\) 配给 \(2m+1\) 个 \(Y\) 标签中的一个，给
\[
0\le\mathbb E[\sigma_uY^{2m+1}]
\le(2m+1)!!\,c_u(\mathbb EY^2)^m
\le(2m+1)!!\,c_u .
\tag{R23}
\]
这是相对于同一个稀有 first moment 的界；没有用绝对误差除以一个未控制的小磁化。

对每个 ordered remote label list，重复标签按 spin algebra 模二约去，留下正的奇数个 remote sources，个数至多 \(2m+1\)。把 (R19) 的第一项按正系数相加，得到在
\(C_\kappa(2m+1)^2\varepsilon\le1/2\) 时
\[
\left|
\mathbb E[\sigma_vY^{2m+1}]
-\mathbb E[\sigma_uY^{2m+1}]
\right|
\le C_\kappa\{(2m+1)d+(2m+1)^2\varepsilon\}
\,\mathbb E[\sigma_uY^{2m+1}].
\tag{R24}
\]
这是固定 \(k\) 最终定理本身不能直接提供的、显式可求和预算。

### 5.3 求和、尾部与完整配分函数

取 \(J=\lceil\log N\rceil\)，对 \(m\le J\) 使用 (R24)。
由于 \(\varepsilon\) 是严格负幂，全部这些阶数最终同时合法。
令 \(\lambda=t^2/2\)。由 (R23)，低阶和除以 \(t c_u\) 后至多
\[
C_\kappa e^\lambda\left[
(1+2\lambda)d+
(1+8\lambda+4\lambda^2)\varepsilon\right].
\tag{R25}
\]
这里准确使用
\[
\sum_{m\ge0}(2m+1)\frac{\lambda^m}{m!}
=e^\lambda(1+2\lambda),
\]
\[
\sum_{m\ge0}(2m+1)^2\frac{\lambda^m}{m!}
=e^\lambda(1+8\lambda+4\lambda^2).
\]
同时 (R9) 对非负 \(f\) 求和给 \(c_v/c_u\le1+\eta\)。
因此高阶差的绝对值除以 \(t c_u\) 后至多
\[
(2+\eta)\sum_{m>J}\frac{\lambda^m}{m!}
\le(2+\eta)e^\lambda\frac{\lambda^{J+1}}{(J+1)!}.
\tag{R26}
\]
对 \(0<t\le Z\) 一致，这个尾小于 \(1/\log N\)，充分大 \(N\) 后成立。
用 (R22) 除以真正的 \(H_u(t)\) 只会改善界。

最后，
\[
\frac{m_v(t;f)}{m_u(t;f)}
=\frac{H_v(t)}{H_u(t)}
\tag{R27}
\]
因为两者使用完全相同的 \(M_f(t)=\mathbb Ee^{tY}\)。完整 tilted normalizer 精确抵消；既未删去 higher source orders，也没有另造一套 source ensemble。
(R25)–(R27) 证明正 \(t\) 的 (R21)，整体 spin flip 给负 \(t\)。

一般 \(\ell^1\) 源用保持支撑位置的有限非负截断逼近。固定 \(N,f,t\) 时 \(\ell^1\) 尾给确定性 \(Y\) 误差，所有指数倾斜和分母收敛；截断方差不超过原方差，且 \(c_u>0\) 保证最终比值有定义。所有估计常数与源无关，所以极限后保留同一 (R21)。这里不需要 \(\|f\|_1\) 对 \(N\) 一致有界。

### 5.4 归属与适用边界

正 Taylor 重求和、odd first-moment 包络和稀有源归一化抵消已经见于 U2 的 positive-tilt-source-multiplicity.md。本节不将这些思想据为新结果。
U2 的 positive-tilt-radial-response.md PR14 已对实际平滑 Gaussian 源证明更强的
\(O_Z(|u-v|/N)\) 的归一化剖面 \(\rho,\Omega\) 界。
本次独立接口是：从定量 odd exterior theorem 追出 (R19) 的源数预算，进而对所有远端、非负、可粗糙的源统一得到 (R21)。它不是 Gaussian 源剖面定理的改进，也不把“完整倾斜”或 Taylor 重求和本身称作首次结果。第 8 节还比对新同步的完整 Gaussian Taylor 标记记录输运。

源必须远离根窗口；任意有符号源的 Taylor 系数没有所需正性；tilt 参数限于固定紧区间。该结论不控制条件于任意稀有外部事件的 law，不等于一般 deleted-domain 混合，也没有给 macroscopically separated source windows 的全场独立性。

## 6. 尺度绝对预算的非高斯障碍

对一个局部 \(C^1(\ell^1)\) 的实际方差一正源路径 \(f_\tau\)，设
\(f'_\tau=a_\tau f_\tau\)，\(a_\tau\in L^2(\nu_\tau)\)，\(\mathbb E_{\nu_\tau}a_\tau=0\)，
\(\sup_\tau\operatorname{Var}_0Y_{a_\tau}<\infty\)。
有限倾斜稿的精确 forcing 是
\[
\partial_\tau L_\tau(z)
=-z^2\langle a_\tau,A_{\tau,z}1\rangle_{\nu_\tau}.
\tag{R28}
\]
记 \(B_\tau=3-\mathbb EX_\tau^4\in[0,2]\)。
Lee–Yang 乘积 \(M_\tau(z)=e^{g_\tau z^2/2}\prod_j(1+\lambda_{\tau,j}z^2)\)
给
\[
q_\tau(z):=\langle1,A_{\tau,z}1\rangle
=2z^2\sum_j\frac{\lambda_{\tau,j}^2}{1+\lambda_{\tau,j}z^2},
\qquad B_\tau=12\sum_j\lambda_{\tau,j}^2 .
\tag{R29}
\]
因此每个固定 \(z\ne0\) 有 \(q_\tau(z)\asymp_z B_\tau\)，常数对路径尺度一致。
还可直接积分或使用 \(u^2/[2(1+u)]\le u-\log(1+u)\le u^2/2\)，得到
\[
\frac{B_\tau z^4}{24(1+z^2\sqrt{B_\tau/12})}
\le \frac{z^2}{2}-L_\tau(z)
\le\frac{B_\tau z^4}{24}.
\tag{R30}
\]

由 (R7)、正算子 Cauchy–Schwarz 和 (R29)，
\[
|\partial_\tau L_\tau(z)|\le C_z\sqrt{B_\tau}.
\tag{R31}
\]
这确实给一个充分的绝对 Cauchy 条件
\(\int^\infty\sqrt{B_\tau}\,d\tau<\infty\)，但它也强迫同一个探针的极限为方差一 Gaussian：
该积分条件给 \(L_\tau(z)\) 收敛，并给某个 \(\tau_j\to\infty\) 上 \(B_{\tau_j}\to0\)；
(R30) 唯一确定极限 \(L(z)=z^2/2\)。统一方差给标量 law 紧性，统一次 Gaussian 指数矩使任一极限保留这个矩母函数，因此整个标量族趋向方差一 Gaussian。
若另引用 U2 既有正包络定理来加强成
\(|\partial_\tau L_\tau(z)|\le C_z B_\tau\)，
则 \(\int^\infty B_\tau d\tau<\infty\) 同样只能给这个 Gaussian scalar 极限。
后一个更强包络输入未在本次重新完整审查。

反过来，若同一探针的极限具有 \(B_\infty>0\)，则对每个固定 \(z\ne0\)，
\(\int^\infty q_\tau(z)d\tau=\infty\)。
所以真正需要的是 (R28) 中中心 score 的有符号 primitive、可抵消结构或与极限正 profile 的差，而不是把正总质量 \(q\) 本身证明为可积。静态压缩范数小于 \(1/2\) 没有提供这种尺度结构。

这个障碍只涉及所选同一个正探针；没有从一个 Gaussian scalar 极限推断整个随机场 Gaussian。
此外，全部端点算子用方差一源构造，不能自行识别
\(\log V_{e^\tau}-(6-2\Delta)\tau\) 的有限极限。
新的 (R21) 也只有微观根窗口上的剖面比较；沿宏观尺度累积其 \(1/\log N\) 误差既没有可积性，也没有耗散符号。

## 7. 本批可以继续使用的内容

可直接复用的是完整实倾斜的准确正响应算子和有符号 score forcing；以及实际固定奇源的增长窗口比较。第 4–5 节给出有明确历史输入和完整有限代数的源预算／重求和接口；第二次独审已通过其 R11–R27 的准确范围。

没有把 source-static resolvent 当作重整化尺度转移，没有把局部 IIC 与外部 total record 合并成独立性，没有用增长源数预算替换 original marked current 的条件 law，也没有把临界二点或四阶非负性升级为统一严格正振幅。

本次没有增加镜像实现的数值测试。矩阵 Schur、双自旋校准、全部组合系数和尾部估计采用解析重算；Git blob、字节／行信息只固定来源，不是数学真实性证据。原题仍需新的实际严格输入。

## 8. 提交前新同步来源：归属、平行重证与不同观测量

本批证明和独审完成后，远端新增提交
[c8122636e77087a92b4aa7dbf967804f406776ad](https://github.com/TheorySwampland/ising-model/commit/c8122636e77087a92b4aa7dbf967804f406776ad)。
以下文件通过 GitHub connector 在该固定 ref 只读取得；本节不改变 R11–R27 已独审的公式，也不将新同行稿替换成本批证明的未审前提。

| 路径（沿用 U2/U3 前缀） | Git blob | 本次读取 |
| --- | --- | --- |
| U3/work/logarithmic-source-cardinality.md | b964a223878dfb7cbfdf886f0ae898a0207956e2 | 全文，LC1–LC34 与归属。 |
| U3/work/review-logarithmic-source-cardinality.md | 2899cb244ad849fb8f9b360c732cece419cb7719 | 全文；未将其 review 标签视为本 unit 的长链独审。 |
| U2/work/complete-odd-annular-bound.md | e914ebde3788557dea94110e54ba1e09b63390a3 | §§1–3，直接重算 OA1–OA14 的相对 multiplicity 和 source coefficient。 |
| U2/work/complete-taylor-source-transport.md | 8f52c29be9ef00bdf634bb3d78fb57a28c0dfa95 | 全文；独立分支另作适用范围比对。 |
| U2/work/review-complete-taylor-source-transport.md | 7a812738a4d45d90dff418cde3facf0e3455927e | 全文，用于核准 CT 观测记录与精确率，不扩大其批准边界。 |

### 8.1 相对 multiplicity 的旧机制与本次小量细化

U2 的 OA3 已有同一全源恒等式
\(A_x=(1-e_x)/\Omega_x\)。其 OA6–OA9 直接估计相对 multiplicity，而不先估计绝对差。U3 的 LC10–LC14 重现并明确归属这一步：若 \(R=\Omega_v/\Omega_u\)，
\[
R-1=\Omega_v(A_u-A_v)+R e_u-e_v
\le(k-1)d+k e_u.
\tag{R32}
\]
因此 leading exterior 代价已是 \(kd\)。结合 \(e_u\le Ck^2\varepsilon\) 得 \(C(kd+k^3\varepsilon)\)，没有 \(k^2\varepsilon\) 小量前提。

本稿 (R15) 是同一恒等式的独立并行重建，并将含 \(R e\) 的误差吸收到左边。在 \(Ck^2\varepsilon\le1/2\) 时，这保留二次余项而不增加第三个 \(k\)。这是一个准确的小量区间细化；没有首次发现 relative multiplicity 思想，也没有在全部源数范围优于无需小量条件的旧界。

U3 的新 LC2 比本稿第 4 节保留的 exterior 接口更进一步：对
\(n\le N^\delta\)、\(\delta<1/108\)、任意有限奇数远端源集，给原始单 current 的完整局部整数记录
\[
\operatorname{TV}
 (\mu_{\{u\}\cup P}|_{E(\Lambda_n)},\mu_{u\infty}|_{E(\Lambda_n)})
\le\min\{1,C_\delta[\sqrt{k/\log N}+k^2N^{-c_\delta}]\}.
\tag{R33}
\]
常数和尺度阈值在其声明中独立于 \(k\)，故 \(k=o(\log N)\) 成为 local IIC 的充分窗口。其证明还追踪了完整 annular 二阶比较：leading variance 为 \(Ck/L\)，source-bearing 非根修正为三次源数预算，再作共同 mixture 比较。该部分正是本稿此前未推进的路线，不能把它误记为仍只知 fixed \(k\)。

本次已全文读取 LC 正文和复核，但没有独立重建其全部有限 deleted-component 二命中证明、规则环带历史链和 IIC 输入。因此 (R33) 记录为**已读取、可继续独审的实际同行输入**，没有进入本批 R11–R27 或接触噪声定理的前提。

### 8.2 完整 Gaussian Taylor 输运与 (R21) 的准确区别

U2 的 CT1–CT7 使用原实际方差一 Gaussian 源，允许所有空间标签，包括根附近与重复出现的位置。输出的记录包括完整奇 Taylor 阶数、ordered labels、exterior total 的全部整数 counts，以及用原标签索引的 root-marked partition。它是这些完整 law 的比较，不是仅有一个人工抽样的有限源 mixture。

其 root window 为 \(N^\zeta\)、\(0<\zeta<1/54\)，center 满足 \(|x_0|\le AN\)，tilt 满足 \(0<z\le Z\)。先固定 order cutoff \(K\)，再令 \(N\to\infty\)，最后令 \(K\to\infty\)，得到定性 \(o(1)\) 的 TV 输运。准确误差保留
\[
C_{K,a,r}/\log N+2T_Z(K)
+C_{A,Z}[N^{2r-4/3}+N^{3r-3}+N^{-4/3}],
\quad r<2/3.
\tag{R34}
\]
其中 repeated-pair 概率通过先求和后准确消掉同一个 \(H_u\) 分母控制；原来发生重复的 labels 最终没有从被比较的完整 law 中永久删去。因为固定阶数常数依赖 \(K\)，CT 正文和 review 均没有将 (R34) 宣称为 all-order \(C_Z/\log N\)。review 还通过 order 的一致可积性传递 multiplicity 与 response row 的小窗口 \(o(1)\) 后果。

(R21) 的源类是任意非零、非负、可粗糙的远端 \(\ell^1\) 源，\(0<\operatorname{Var}Y\le1\)，\(\operatorname{supp}f\subset\Lambda_N^c\)；root 范围 \(N^a\)、\(a<1/36\)，结论是实际完整磁化比的 \(C_{a,Z}/\log N\)。它没有 CT 的 near-source labels，也没有声称控制原 ordered-marked exterior law。

因此两个结论不互相包含：CT 的观测量更丰富、Gaussian 源遍及全空间；(R21) 的远端源类更广，并保留显式率。两者共享已有正 Taylor 包络、实际 rare-normalizer 处理及 odd-source 机制。本稿保留独立证明及已核范围，不以“完整倾斜”为新颖性标签。

两篇新来源都保留原始缺口：单尺度小 root window 的比较不能累积成宏观径向有符号 forcing 的 Cauchy primitive；它们也不提供初始严格非高斯振幅、固定纯幂全尺度规范或特殊共形协变。本批不因同步新增结果而修改这些原目标的状态。
