# 原 native 质量的线性下尾、低阶逆矩与短程能量

Ising 3.3.9。数学作者：/root/overlap_subdivision_review。2026-10-12 UTC。作者候选 NMT-author-v1；全文及作者自读记录冻结前没有交给指定非作者审者。固定同伴导航 head 为 33001d7c06465afb1673ad18b630f437c10499d0，根 tree 为 7055c0991eee027cdae9a9c14d0229105bd741c8。较早直接来源保留其实际固定 ref；§10 与配套 author-freeze JSON 记录精确身份和读深。

## 1. 场论意义与本次结论

**本稿加强原始 native 奇边分量的随机质量结论；没有取得固定正第四振幅。** 旧 NSR 已经给出全 Gaussian 源、全部充分大实尺度上的固定正概率局域容量事件。本稿从旧 native Laplace 比较和同温度 susceptibility 微分不等式出发，以同一个 Gaussian 尺度的临界二点资料控制辅助亚临界 bubble，证明原 native 质量在尺度 \(\lambda_R/\mathcal B_R\) 上的线性下尾。因此，每个严格低于一阶的相应逆质量矩一致有界；原局域容量事件可以达到预先指定的任意置信度 \(1-\epsilon\)。容量水平仍是旧 NSR 的 \(\lambda_R^2/(R^3\mathcal B_R^3)\)。

还可对旧 NE7 中**保留随机 \(|S|^{-2}\)、有序点对和 on-site 项**的实际近距能量，证明严格低于 \(1/3\) 阶的分数矩估计，但其前面仍有明确的旧尺度因子 \(R^3\mathcal B_R^3/\lambda_R^2\)。这不是 NE7 所需的一阶统一常数，也不蕴含固定正 Binder 下界。

本次增量是：不假设临界纯幂包络、selected SQ 序列或正振幅，以固定 Gaussian 尺度得到 bubble/response 估计，再支付原 native 法的线性小质量尾。NL 的详细记录因子分解、NO 的同温度微分不等式、CT 的滑动红外界和 all-real 包含、NSR 的试探能量与容量接口均有明确先行归属。NO 在附加幂律下的量化质量结果，本来就可通过调常数改变分位置信度；本文不把这一一般操作当作首次发现。

## 2. 原始模型、源、记录法与陈述

始终采用题定 \(\mathbb Z^3\) 最近邻、零场、临界耦合 \(\beta_c>0\) 的无限体积自由态 \(\mu_c\)。每条 present lattice edge 的原采样耦合均为 \(\beta_c\)。记 \(G_c(z)=E_c\sigma_0\sigma_z\)，\(Q_s=\{x\in\mathbb Z^3:|x|_\infty\le s\}\)；实半径依此定义取格点。对每个实 \(R\ge R_*\)，固定**未经整体再乘常数**的完整正 Gaussian 模板
\[
\begin{gathered}
 w_R(x)=e^{-|x|_2^2/(2R^2)},\quad W_R=\sum_xw_R(x),\quad
 F_R=G_c*w_R,\quad \lambda_R=F_R(0),\\
 V_R=\sum_{a,b}w_R(a)w_R(b)G_c(a-b),\qquad
 \mathcal B_R=\sum_z e^{-|z|_2^2/(4R^2)}G_c(z)^2,\\
 h_R=\frac{\lambda_R}{R^2},\quad
 \ell_R=\frac{\lambda_R}{\mathcal B_R},\quad
 b_R=\frac{R^3\mathcal B_R}{\lambda_R^2},\quad
 K_R=\frac{R^3\mathcal B_R^3}{\lambda_R^2}=\mathcal B_R^2b_R .
\end{gathered}
\tag{NMT1}
\]
这里 \(\ell_R\) 是确定性质量尺度，\(b_R\) 是能量尺度，\(K_R\) 是仍待控制的费用尺度；均不是概率密度。全部量在固定 \(R\) 有限，且 \(\lambda_R,V_R,\mathcal B_R>0\)、\(\mathcal B_R\ge1\)。

原实验先选择有序物理 marks，再抽原 pair-source current：
\[
 \pi_R(a,b)=\frac{w_R(a)w_R(b)G_c(a-b)}{V_R},
 \qquad \partial n=\{a\}\mathbin{\triangle}\{b\}.
 \tag{NMT2}
\]
保留 \(a\) 的完整 marked odd-edge component 的顶点集 \(S\) 和奇边集 \(\xi\)，完整 native 记录是 \(\mathscr N=(a,b,S,\xi)\)，其法记 \(Q_R\)。定义 \(N_R=|S|\)、\(M_R=|\xi|\)。旧完整记录构造给 \(1\le N_R<\infty\) 几乎处处；格点度数六给 \(M_R\le3N_R\)。\(a=b\) 的 marks 保留，奇图为空时仍有 marked singleton，\(M_R=0,N_R=1\)。

只在引用已证比较时把同一原 current 与一份独立全域 vacuum 耦合，得到完整 positive-union component \(C\)，有 \(S\subseteq C\)。所有最终概率和期望仍在上述 \(Q_R\) 下；没有换成 \(C\)、FK、原 current 的全部正边分量，或四源碰撞条件法。

写 \(X_R=\sum_xw_R(x)\sigma_x\)。对非空有限集合 \(A\) 定义正容量，另置 \(c_R(\varnothing)=0\)。原标准化第四 deficit、容量及既有比较为
\[
\begin{gathered}
 \delta_R=\frac{3V_R^2-E_cX_R^4}{2V_R^2},\qquad
 B_R^{(4)}=3-E_c(X_R/\sqrt{V_R})^4=2\delta_R,\\
 c_R(A)=\frac1{V_R}
 \sup_{\substack{v\ge0,\ v\ne0\\\operatorname{supp}v\subseteq A}}
 \frac{(F_R\cdot v)^2}{v^{\mathsf T}G_cv},\qquad
 0\le c_R(A)\le1,\\
 E_{Q_R}c_R(S)\le 2\delta_R-\delta_R^2\le2\delta_R .
\end{gathered}
\tag{NMT3}
\]
\(G_c\) 是原全态协方差在 \(A\) 上的子矩阵，绝不是删域协方差。容量先对确定集合计算，再代入随机 \(S\)。最后一行是 NSR6–7 经其 NP 接口得到的结果，本稿没有新建该比较。源整体乘正数不改变 \(\pi_R,Q_R,c_R,\delta_R\)，但 NMT1 的 \(\lambda_R\) 永远指所显示的未再归一化模板。

定义同一记录上的旧 NSR 质量和试探能量：
\[
\begin{gathered}
 m_R(S)=\lambda_R^{-1}\sum_{x\in S}w_R(x),\qquad
 I_R(S)=\frac{V_R}{\lambda_R^2}
       \sum_{x,y\in S}\frac{w_R(x)w_R(y)G_c(x-y)}
                            {F_R(x)F_R(y)},\\
 c_R(S)\ge\frac{m_R(S)^2}{I_R(S)},\qquad
 E_{Q_R}I_R(S)\le C_E b_R,\qquad
 Q_R(S\not\subset Q_{MR})\le C_{\rm CT}/M\quad(M\ge4).
\end{gathered}
\tag{NMT4}
\]
求和有序且包含 \(x=y\)。\(m_R(S),I_R(S)>0\)。NMT4 分别采用 NSR29–30、NSR22 和其 CT9 来源；均是实际无限原法、全 Gaussian、全部充分大实 \(R\) 的已证式。

**定理 NMT。** 存在模型常数 \(C_*\ge1,R_*\ge2\)，使每个实 \(R\ge R_*\) 和 \(a>0\) 满足
\[
 \boxed{\quad Q_R(N_R\le a\ell_R)\le\min\{1,C_*a\}.\quad}
 \tag{NMT5}
\]
因此每个固定 \(0<\alpha<1\) 都有
\[
 \boxed{\quad
 E_{Q_R}\left(\frac{\ell_R}{N_R}\right)^\alpha
 \le\frac{C_*^\alpha}{1-\alpha},\qquad R\ge R_* .
 \quad}
 \tag{NMT6}
\]
对每个固定 \(\epsilon\in(0,1)\)，存在只依赖 \(\epsilon\) 和模型的 \(M_\epsilon\ge4,c_\epsilon>0\)，使
\[
 \boxed{\quad
 Q_R\left(S\subset Q_{M_\epsilon R},\quad
          c_R(S)\ge \frac{c_\epsilon}{K_R}\right)\ge1-\epsilon .
 \quad}
 \tag{NMT7}
\]
最后定义旧 NE1 的同一近距能量
\[
 D_R(S)=\frac{R^3}{\lambda_RN_R^2}
       \sum_{\substack{x,y\in S\\|x-y|_\infty<R}}G_c(x-y).
\]
对每个固定 \(M\ge4\)、\(0<\theta<1/3\)，有
\[
 \boxed{\quad
 E_{Q_R}\left[
   \mathbf1_{\{S\subset Q_{MR}\}}
   \left(\frac{D_R(S)}{K_R}\right)^\theta\right]
 \le C_{\theta,M}<\infty,\qquad R\ge R_* .
 \quad}
 \tag{NMT8}
\]
NMT8 的随机 \(N_R^{-2}\) 完全留在原样本内，且包含对角贡献 \(R^3/(\lambda_RN_R)\)。没有以均值代替随机质量。以下逐式证明。

## 3. 直接采用的临界与亚临界输入

### 3.1 同一 Gaussian 尺度的确定性比较

CT3–4 与 NSR21 给固定模型常数，在所有实 \(R\ge R_*\) 上，
\[
\begin{gathered}
 G_c(z)\le\frac{C h_R}{1+|z|_\infty}\quad(|z|_\infty\ge R),\\
 W_R\asymp R^3,\qquad
 \lambda_R w_R(x)\le F_R(x)\le\lambda_R,\qquad
 cR^3\lambda_R\le V_R\le CR^3\lambda_R .
\end{gathered}
\tag{NMT9}
\]
CT3 的前提是其已证 MMS/滑动 IR 组合；它没有 selected SQ 或临界幂律假设。本文实际读到 CT1–9 的完整证明，不继承其未读后段的审查。

另有两个直接 Gaussian 估计：
\[
 \lambda_R^2\le C R^3\mathcal B_R,\qquad
 h_R^3\le C\mathcal B_R .
 \tag{NMT10}
\]
第一式由 Cauchy–Schwarz 得到：
\[
 \lambda_R
 =\sum_z
 \bigl(e^{-|z|_2^2/(8R^2)}G_c(z)\bigr)
 e^{-3|z|_2^2/(8R^2)},\qquad
 \sum_z e^{-3|z|_2^2/(4R^2)}\le CR^3.
\]
又因 \(G_c\le1\)，\(\lambda_R\le W_R\le CR^3\)。故
\[
 \frac{h_R^3}{\mathcal B_R}
 =\frac{\lambda_R^2}{R^3\mathcal B_R}\frac{\lambda_R}{R^3}
 \le C.
\]
所有求和包含 \(z=0\)。

### 3.2 已证同温度微分不等式及自由态临界发散

对原最近邻模型的辅助亚临界自由态，记
\[
 G_\beta(z)=E_{\beta}^{\rm free}\sigma_0\sigma_z,\qquad
 \chi_\beta=\sum_zG_\beta(z),\qquad B_\beta=\sum_zG_\beta(z)^2.
\]
亚临界 \(\chi_\beta<\infty\)。采用 NO 式 (6) 及其完整旧审票所证明的
\[
 \boxed{\quad
 \beta B_\beta\chi_\beta'\ge\chi_\beta(\chi_\beta-B_\beta),
 \qquad 0<\beta<\beta_c .
 \quad}
 \tag{NMT11}
\]
NO 后续的幂律 bubble 估计有附加包络条件；**NMT11 本身没有该条件**。其正文和审票直接从有限非负源局部不等式、保留两个无向边端点的计数推导出同温度形式。固定 \(\beta<\beta'<\beta_c\) 的 Lebowitz/GKS 可求和上界正当化 \(\chi_\beta'\) 的无限求导及局部连续性。本稿采用这个已证接口，没有把另一论文的临界 supremum bubble 换成 \(B_\beta\)，也不声称重审 NO 的全部祖先。

为明确这里需要的边界状态，临界**自由态** susceptibility 发散可由 sharpness 的有限集合判据直接得到。[Duminil-Copin–Tassion v3，§2.1、§2.2/Proposition 2.2 的证明][DCT] 给
\[
 \phi_{\beta_c}(Q_n)
 =\tanh\beta_c
   \sum_{\substack{x\in Q_n,\ y\notin Q_n\\x\sim y}}
       G_{Q_n,\beta_c}(0,x)\ge1 .
\]
有限自由相关不超过 \(G_c\)；每个越界边的内端点在 \(|x|_\infty=n\)，每点至多六个越界邻居。因此
\[
 \sum_{|x|_\infty=n}G_c(x)\ge\frac1{6\tanh\beta_c}\quad(n\ge1).
\]
逐个不交整数壳求和即得 \(\sum_xG_c(x)=\infty\)。这里没有把该文 Proposition 2.2 的 plus-state 表述直接当作 free/plus 相等；所用是其有限判据和上述自由态壳求和。

有限图对 \(\beta\) 连续、自由耗尽与 GKS 还给
\[
 G_c(z)=\sup_HG_{H,\beta_c}(0,z)
       =\sup_H\sup_{\beta<\beta_c}G_{H,\beta}(0,z)
       =\sup_{\beta<\beta_c}G_\beta(z),
 \qquad \chi_\beta\uparrow\infty\quad(\beta\uparrow\beta_c).
 \tag{NMT12}
\]
这正是 NO 的双 supremum 论证，现已把它需要的自由态临界发散单独核明。亚临界 finite susceptibility 可由同一 DCT Theorem 2.1(2) 控制；其 plus 上界也控制自由态。本文不采用外场临界指数或新的近临界标度假设。

## 4. 固定 Gaussian 尺度的 bubble 估计与响应积分

### 4.1 临界局部 bubble 加远端 susceptibility

**引理 1。** 对每个实 \(R\ge R_*\) 和每个 \(0<\beta<\beta_c\)，
\[
 \boxed{\quad
 B_\beta\le C\bigl(\mathcal B_R+h_R^{3/2}\sqrt{\chi_\beta}\bigr).
 \quad}
 \tag{NMT13}
\]
常数不依赖 \(R,\beta\)。特别地，此处没有把 \(\mathcal B_R\) 与辅助温度的实际 \(B_\beta\) 视为同一个对象。

证明。GKS 给 \(0\le G_\beta\le G_c\)。在 \(Q_R\) 内，
\[
 \sum_{z\in Q_R}G_\beta(z)^2
 \le \sum_{z\in Q_R}G_c(z)^2
 \le e^{3/4}\mathcal B_R .
\]
对任意实 \(L\ge R\)，NMT9 与三维壳计数给
\[
\begin{aligned}
 \sum_{R<|z|_\infty\le L}G_\beta(z)^2&\le C h_R^2 L,\\
 \sum_{|z|_\infty>L}G_\beta(z)^2
 &\le \sup_{|z|_\infty>L}G_c(z)\sum_zG_\beta(z)
 \le C h_R\chi_\beta/L .
\end{aligned}
\tag{NMT14}
\]
当 \(\chi_\beta\ge h_RR^2=\lambda_R\)，取
\(L=(\chi_\beta/h_R)^{1/2}\ge R\)，两项均至多
\(C h_R^{3/2}\sqrt{\chi_\beta}\)。
当 \(\chi_\beta<\lambda_R\)，直接取 \(L=R\)：中间区域为空，只有
\[
 C h_R\chi_\beta/R
 \le C h_R^{3/2}\sqrt{\chi_\beta}.
\]
这一分支没有额外留下 \(h_R^2R\) 项。三维壳计数对实 \(L,R\) 的取整只改变模型常数。两种分支合并即 NMT13。证毕。

### 4.2 积分时保留两个费用项

**引理 2。** 对每个实 \(R\ge R_*\)、\(\beta_c/2\le\beta<\beta_c\)，令 \(d=\beta_c-\beta\)，则
\[
 \boxed{\quad
 \chi_\beta\le C\left(\frac{\mathcal B_R}{d}
              +\frac{h_R^3}{d^2}\right)
 =C\left(\frac{\mathcal B_R}{d}
              +\frac{\lambda_R^3}{R^6d^2}\right).
 \quad}
 \tag{NMT15}
\]

证明。在本段固定 \(R\)，简记 \(B=\mathcal B_R\)、\(h=h_R\)，二者在整个 \(\beta\) 积分中不变。NMT10、NMT13 允许选择与 \(R\) 无关的 \(A_0\)，使
\[
 \chi_\beta\ge A_0B
 \quad\Longrightarrow\quad
 B_\beta/\chi_\beta
 \le C/A_0+C\sqrt{h^3/(A_0B)}
 \le1/2 .
\]
于是 NMT11 给
\[
 \chi_\beta'\ge
 \frac{\chi_\beta^2}
 {2\beta_c C(B+h^{3/2}\sqrt{\chi_\beta})}.
\]
设
\[
 \Psi_R(t)=\frac Bt+\frac{2h^{3/2}}{\sqrt t},\qquad
 -\Psi_R'(t)=\frac{B+h^{3/2}\sqrt t}{t^2}.
\]
从而在此区间
\[
 \frac d{d\beta}\Psi_R(\chi_\beta)\le-c,\qquad
 d\le C\left(\frac B{\chi_\beta}
             +\frac{h^{3/2}}{\sqrt{\chi_\beta}}\right).
 \tag{NMT16}
\]
第二式是在 \([\beta,\beta_c)\) 积分并用 NMT12 得到的。若起点满足阈值，\(\chi\) 的单调性保证后续一直满足；终点 \(\Psi_R(\chi)\to0\)，因此不等号方向如上。

NMT16 右侧两项至少一项不小于 \(d/(2C)\)，分别推出
\(\chi_\beta\le CB/d\) 或 \(\chi_\beta\le Ch^3/d^2\)，故有 NMT15 的和式上界。如果起点 \(\chi_\beta<A_0B\)，因 \(0<d\le\beta_c/2\)，直接以 \(CB/d\) 吸收即可。证毕。

这个估计只分析比较用的辅助自由态。它没有给原采样 current 降温，也没有改变临界源 prior。

## 5. 旧 Laplace 恒等式与新原法响应界

### 5.1 全边 attenuation 的精确参数

取固定小常数 \(u_*>0\)，使
\[
 \beta(u)=\operatorname{arctanh}(e^{-u}\tanh\beta_c)\ge\beta_c/2
 \quad(0<u\le u_*).
\]
由直接积分或连续正导数，
\[
 c u\le\beta_c-\beta(u)\le C u,\qquad
 \chi_{\beta(u)}
 \le C\left(\frac{\mathcal B_R}{u}+\frac{h_R^3}{u^2}\right).
 \tag{NMT17}
\]
\(e^{-u}\) 乘的是每条边的 \(\tanh\beta_c\)，不是直接把 \(\beta_c\) 乘 \(e^{-u}\)。第二式为 NMT15 的代入。

### 5.2 NL 的旧有限图比较，完整保留原源

为便于审查，此处重现采用的旧 NL 计数；不列作新引理。固定有限自由图 \(H\)、同一个非负源 \(w\ne0\)，把每条高温边参数 \(t_e\) 乘 \(s\in(0,1]\)。记偶子图分区为 \(Z_A^{\rm ev}(s)\)，
\[
 J_A(s)=Z_A^{\rm ev}(s)/Z_A^{\rm ev}(1).
\]
在给定详细 marked component \((a,b,S,\xi)\) 时，所有 crossing 奇边缺席，两 marks 均在 \(S\)，其余奇图恰为 \(H\setminus S\) 上的无源图。因此，内部因子为 \(s^{|\xi|}\)，外部因子为 \(J_{H\setminus S}(s)\)，同一 \(w_aw_b\) 全程保留：
\[
 \frac{V_{H,s}(w)}{V_{H,1}(w)}
 =\frac{E_{Q_{H,w}}\bigl[s^{|\xi|}
                     J_{H\setminus S}(s)\bigr]}{J_H(s)}.
 \tag{NMT18}
\]
\(a=b\)、marked singleton、空外域也在该计数内，没有额外 endpoint normalizer。

NL 的 sourceless 比较为 \(J_A(s)\ge J_H(s)\)。其有限证明是：在当前边参数 \(t\) 下，
\[
 P_A^{\rm ev}(e\text{ 奇占据})
 =\frac{t\,[G_A(e^- ,e^+)-t]}{1-t^2}.
\]
在相同存活耦合下，GKS 使该量随 induced domain 扩大而不减。求和得到
\(\partial_s\log Z_A^{\rm ev}(s)\le
  \partial_s\log Z_H^{\rm ev}(s)\)，
从 \(s\) 到 \(1\) 积分得到所述 \(J\) 的方向。缺失或零参数边贡献零。代入 NMT18：
\[
 E_{Q_{H,w}}s^{|\xi|}\le V_{H,s}(w)/V_{H,1}(w).
\]
这里仅使用**无源外部**的 domain 比较，不主张 sourced marked component 关于温度或 domain 的随机单调性。

固定实 \(R\) 和 \(u>0\)，令 \(s=e^{-u}\)，在自由外图 \(H\uparrow\mathbb Z^3\) 用 \(w=w_R\mathbf1_H\)。NSR §6 的完整 marked record TV 包含 native pushforward；\(e^{-u|\xi|}\) 有界，因此左侧收敛到实际 \(Q_R\) 的 Laplace transform。右侧用不变全源的两点绝对求和收敛。得到
\[
 \boxed{\quad
 E_{Q_R}e^{-uM_R}\le
       \frac{V_{\beta(u)}(w_R)}{V_R}.
 \quad}
 \tag{NMT19}
\]
全边 attenuation 在有限图上先定义；这个 passage 只需要辅助态的 spin 方差，不需要构造一个新的无限降温 complete-current density。源截断是固定 \(R\) 的求和逼近，最终源为完整 Gaussian。

### 5.3 同一源的方差响应

亚临界协方差的 row-sum/Young 界给
\(V_\beta(w_R)\le\chi_\beta\|w_R\|_2^2\)，且
\(\|w_R\|_2^2\le CR^3\)。配合 NMT9、NMT17、NMT19，
\[
 \boxed{\quad
 E_{Q_R}e^{-uM_R}
 \le\min\left\{1,
 C\left(\frac{\mathcal B_R}{\lambda_Ru}
        +\frac{\lambda_R^2}{R^6u^2}\right)\right\},
 \qquad0<u\le u_* .
 \quad}
 \tag{NMT20}
\]
左侧始终是临界原记录法；右侧的辅助温度已被同一尺度的原临界数据估计，不附加 near-critical scaling 假设。

## 6. 线性小质量尾与逆矩

对任意实 \(n\ge1\)，取 \(u=u_*/n\)。若 \(N_R\le n\)，度数计数给 \(M_R\le3n\)，故 \(e^{-uM_R}\ge e^{-3u_*}\)。由 NMT20，
\[
 Q_R(N_R\le n)\le
 \min\left\{1,
 C\left(\frac{\mathcal B_R n}{\lambda_R}
        +\frac{\lambda_R^2 n^2}{R^6}\right)\right\}.
 \tag{NMT21}
\]
这里没有使用简单路径来替代完整分量，也没有把零奇边记录删去。

令 \(x=\mathcal B_Rn/\lambda_R=n/\ell_R\)。NMT10 给
\[
 \frac{\lambda_R^2 n^2/R^6}{x^2}
 =\frac{\lambda_R^4}{R^6\mathcal B_R^2}\le C .
 \tag{NMT22}
\]
当 \(x\le1\)，NMT21 至多 \(C(x+x^2)\le C_*x\)；当 \(x>1\)，用概率不超过 \(1\le C_*x\)。令 \(n=a\ell_R\)，即得 NMT5。若该实阈值小于 \(1\)，事件为空，同一结论仍成立。所有常数只取决于模型。

设 \(Y_R=\ell_R/N_R\)。由 NMT5，
\[
 Q_R(Y_R>t)\le\min\{1,C_*/t\},\qquad Y_R\le\ell_R .
 \tag{NMT23}
\]
对 \(0<\alpha<1\)，按层积分并在 \(t=C_*\) 分段：
\[
 E Y_R^\alpha
 \le \alpha\int_0^{C_*}t^{\alpha-1}\,dt
   +\alpha C_*\int_{C_*}^{\infty}t^{\alpha-2}\,dt
 =\frac{C_*^\alpha}{1-\alpha}.
\]
这证明 NMT6。相同尾界在一阶只给
\[
 E Y_R\le C(1+\log_+\ell_R),\qquad
 E Y_R^2\le C(1+\ell_R);
\]
并没有由本证明获得这两个阶数的统一常数。

质量尺度本身确实趋于无穷，但这一性质不另作 native 几何新发现。由 NMT12，\(\lambda_R\uparrow\infty\)。Gaussian 卷积与 NMT9 给
\[
 \lambda_{\sqrt2R}\le C\lambda_R .
 \tag{NMT24}
\]
具体地，
\[
 (w_R*w_R)(z)
 =e^{-|z|_2^2/(4R^2)}
       \sum_y e^{-|y-z/2|_2^2/R^2}
 \ge cR^3w_{\sqrt2R}(z),
\]
其对 \(G_c\) 的和为 \(V_R\le CR^3\lambda_R\)，故得 NMT24。把 NMT9 的远界固定在某个 \(R=R_*\)，可知 \(G_c(z)\to0\)。对固定整数 \(L\)，
\[
 \frac{\mathcal B_R}{\lambda_R}
 \le\frac{|Q_L|}{\lambda_R}
  +\sup_{z\notin Q_L}G_c(z)
           \frac{\lambda_{\sqrt2R}}{\lambda_R}.
\]
先 \(R\to\infty\)，后 \(L\to\infty\)，便得
\(\mathcal B_R/\lambda_R\to0\)，即 \(\ell_R\to\infty\)。本论证仍不假设临界幂指数。

## 7. 同一原法上指定置信度的局域容量事件

固定 \(\epsilon\in(0,1)\)，选
\[
 M_\epsilon\ge\max\{4,3C_{\rm CT}/\epsilon\},\qquad
 a_\epsilon=\epsilon/(3C_*),\qquad
 e_\epsilon=e^{-3M_\epsilon^2/2}.
\]
考虑一个同时保留原 native 质量和实际试探能量的事件
\[
 \mathcal H_{R,\epsilon}=
 \left\{
 S\subset Q_{M_\epsilon R},\quad
 N_R>a_\epsilon\ell_R,\quad
 I_R(S)\le(3C_E/\epsilon)b_R
 \right\}.
 \tag{NMT25}
\]
由 NMT4 的包含界、NMT5 的下尾、NMT4 的期望及 Markov，三个坏事件各至多 \(\epsilon/3\)。无需独立性，union bound 即给
\(Q_R(\mathcal H_{R,\epsilon})\ge1-\epsilon\)。

在此事件上 \(w_R(x)\ge e_\epsilon\) 对所有 \(x\in S\) 成立，因此
\[
 m_R(S)\ge e_\epsilon N_R/\lambda_R
 >\frac{e_\epsilon a_\epsilon}{\mathcal B_R},\qquad
 c_R(S)\ge
 \frac{e_\epsilon^2\epsilon^3}{27C_*^2C_E}
            \frac{\lambda_R^2}{R^3\mathcal B_R^3}.
 \tag{NMT26}
\]
取 \(c_\epsilon=e_\epsilon^2\epsilon^3/(27C_*^2C_E)>0\)，即得 NMT7。

\(\epsilon,M_\epsilon,c_\epsilon\) 在考察 \(R\) 前固定；\(c_\epsilon\) 可随 \(\epsilon\downarrow0\) 很快衰减。没有对移动 \(\epsilon_R\) 或固定 \(M\) 宣称概率趋 \(1\)。提升的是同一 native 事件可选的置信度范围，而非容量的尺度阶数。

## 8. 保留随机逆平方的短程能量：支付到什么阶数

固定 \(M\ge4\)，令 \(E_M=\{S\subset Q_{MR}\}\)、\(e_M=e^{-3M^2/2}\)。在 \(E_M\) 上，\(w_R(x)\ge e_M\)、\(F_R(x)\le\lambda_R\)；NMT9 给 \(V_R\ge cR^3\lambda_R\)。于是有样本内的下界
\[
 I_R(S)\ge
 c e_M^2\frac{R^3}{\lambda_R^3}
       \sum_{x,y\in S}G_c(x-y).
\]
原短程和不超过这个全点对和，因此
\[
 \mathbf1_{E_M}\frac{D_R(S)}{K_R}
 \le C_M\mathbf1_{E_M}
       \left(\frac{I_R(S)}{b_R}\right)
       \left(\frac{\ell_R}{N_R}\right)^2 .
 \tag{NMT27}
\]
核对尺度：先得到 \(D_R\le C_M\lambda_R^2I_R/N_R^2\)，再用
\(\lambda_R^2/N_R^2=\mathcal B_R^2(\ell_R/N_R)^2\) 与
\(K_R=\mathcal B_R^2b_R\)。正向使用 NMT27 没有倒转能量上界，也没有把全和与短程和等同。

取 \(0<\theta<1/3\)，令
\[
 p=1/\theta,\qquad q=1/(1-\theta),\qquad
 \alpha_\theta=\frac{2\theta}{1-\theta}<1 .
\]
在**同一原 \(Q_R\)** 下 Hölder 给
\[
\begin{aligned}
 E\left[\mathbf1_{E_M}(D_R/K_R)^\theta\right]
 &\le C_M^\theta
       \left(E[I_R/b_R]\right)^\theta
       \left(EY_R^{\alpha_\theta}\right)^{1-\theta}\\
 &\le C_M^\theta C_E^\theta
       \left(\frac{C_*^{\alpha_\theta}}
                    {1-\alpha_\theta}\right)^{1-\theta}.
\end{aligned}
\tag{NMT28}
\]
此处不要求 \(I_R\) 与 \(N_R\) 独立；分母在 NMT27 和 Hölder 以前都留在原样本内。NMT28 证明 NMT8。所有 on-site 项都经过同一非负求和；没有先删掉 \(G_c(0)=1\) 再声称原能量有界。

## 9. NE7、第四振幅与极限顺序的精确边界

旧未审候选 [NE][NE] 定义了已由 NSR28 支付的固定事件
\[
 \mathcal A_R=
 \{S\subset Q_{M_0R},\quad
   m_R(S)>b_0/\mathcal B_R\},\qquad
 Q_R(\mathcal A_R)\ge\eta_0>0,
\]
并提出
\[
 \sup_{R\ge R_*}E_{Q_R}
       [\mathbf1_{\mathcal A_R}D_R(S)]<\infty
 \quad\text{（旧 NE7，仍未证明）}.
 \tag{NMT29}
\]
NMT8 是分数阶且保留 \(K_R\)，不是 NMT29。一阶逆质量上界只到对数，更不控制能量与小质量的联合尾。

仅从 NMT5 不能越过这一阶数边界：抽象地令 \(N\) 均匀分布在 \(\{1,\ldots,m\}\)，取 \(\ell=m\)，则
\(P(N\le a\ell)\le\min(1,a)\)，但
\[
 E(\ell/N)=\sum_{k=1}^m k^{-1},\qquad
 E(\ell/N)^2=m\sum_{k=1}^m k^{-2}.
\]
这是说明尾条件逻辑强度的抽象例子，**不是原 Ising native 法的反例**。本稿没有证明原一阶或二阶逆矩实际发散。

从 NMT3、NMT7 只得到与旧 NSR 同尺度的下界
\[
 B_R^{(4)}=2\delta_R
 \ge E_{Q_R}c_R(S)
 \ge (1-\epsilon)c_\epsilon/K_R .
 \tag{NMT30}
\]
若另加两侧纯幂 \(G_c(z)\asymp(1+|z|)^{-p}\)，则旧壳计算给
\[
\begin{array}{c|c|c}
 &1<p<3/2&p=3/2\\ \hline
 \ell_R &\asymp R^p&\asymp R^{3/2}/\log(2+R)\\
 K_R &\asymp R^{6-4p}&\asymp\log(2+R)^3 .
\end{array}
\tag{NMT31}
\]
这些已见于 NO/NSR 的条件尺度，不是本稿的新 Binder 指数；本稿本身不假设该幂律。NMT30 的水平可能趋零，没有取得原临界 3D 规范化第四振幅的固定正下界。

全部无限法使用的顺序是：先固定实 \(R\)、实际全源模板以及 \(u\) 或阈值 \(n\) 和局域参数；有限自由外图上用原 source normalization 证明 NL 比较；通过已有 complete native record TV 和固定源 spin 求和极限进入题定无限自由态；随后使用常数一致的估计考察所有实 \(R\ge R_*\)。可以先固定 \(a,\alpha,\epsilon,M,\theta\) 再让实 \(R\) 增大。没有要求一个对增长的 \(R\) 一致的有限外图归一化下界，没有任取子列，也没有交换全源恢复与临界场缩放。

本稿的 Gaussian 是原任务正振幅路线的固定原态探针。原 input/problem.md 的全部实 Schwartz 混合矩并未被缩减。固定 \(c>0\)、纯幂 \(\Delta\in(1/2,1)\) 归一化、全实 mesh 无子列极限、唯一非 Gaussian 场、OS 与 cluster、分离点光滑核、规定二点归一化，以及完整有限定义域 Möbius/SCT 协变均仍在原 OPEN 目标中；这里没有声称建立这些结论。

## 10. 实际来源范围、形成角色与可复核材料

### 10.1 直接采用来源与先行归属

下表每个路径是已缓存的真实文件。完整正文读过不意味着其每个祖先都重新全文读过；一个他人的 PASS 状态也不变成本人的新增独审票。详细 bytes/LF/SHA256 由配套 author-freeze JSON 对缓存实际重算并记录。

| ID / 来源 | 实际固定来源与 Git blob | 本人的真实阅读和本稿采用范围 |
|---|---|---|
| NSR 主稿 | 93a401730c0d8262bf7eeeee05d8dd5cc145657a；33001 导航确认同 blob 9c8cc1e49bb6b2d27d25e730c8225e567921865b | [缓存全文][NSR] 499 LF，前轮全文，本轮又分 1–220、221–410、411–499 全文核读。采用 NSR6–7、20–22、29–30 与 §6 原法 passage；其他全文阅读只作已读事实。 |
| NSR 最终审票 | 93a401…；613a684cac8687883b5c3f3e448aa4c054345a80 | [缓存][NSRR] 420 LF 前轮全文。本轮不重复票。实际审者为 peer native_review，数学作者为 peer native_route。 |
| NSR scope / 接收 | 93a401…；ac070ae69b7efc55fb8e892d0681343621e1b0fc | [缓存][NSRS] 100 LF 前轮全文，实际作者接收范围；不是新数学输入。 |
| NSR source | 93a401…；ff6f4be1dfca8c92eededa037c66bc99e27aac1f | [缓存][NSRJ] 175 LF 前轮全部字段，固定数学版到当前状态版的既有记录。旧数学 blob 666c9631245d3bfe7e665104914cd39eb83f324c 曾请求返回 404；未声称本人完成该旧版逐字反演。 |
| CT | 93a401… 缓存；2b6493be12992cd915ec327625fee959b443fab1 | [缓存][CT] 243 LF 文件，实际前轮 1–145、本轮 1–150；CT1–9 完整，包括证明、原 augmented 法和 all-real 范围。未全文读该文件后半，也未读其独立审票或接收。只采用 CT3/4/9，并用 NSR 同法投影。 |
| NO | 33001…；d8858772a223bf7af54f63be08e167327b2c9697 | [缓存][NO] 267 LF 全文，本轮重读。采用式 (6) 及无限求导与双 supremum 证明。其附加幂律部分只用于界定先行结果，不作本稿前提。 |
| NO 旧审票 | 33001…；fd1ccc8d175ef38251d1a72f7e66e73c0ca21ba8 | [缓存][NOR] 153 LF 全文。其自述为 independent algebra and limit audit，正文作者与审票显示名均为 Lacia；本稿不由这一个显示名推定其具备本团队新增“指定非作者”角色。没有定位或采用另名作者接收。 |
| NL | 19160e9dede421565ba20ad4490b228bbfda5ea0 的精确 blob；5a655cef5f95786339d43bf84fb954cc78f46f44 | [缓存][NL] 254 LF 全文。采用并在 §5 重现式 (3)/(5)/(8) 的详细原记录计数。未直接读 NL 独立审票或作者接收，不继承其祖先阅读。 |
| NT | 同 19160… 精确 blob；061dd86b6e29d1aa0fbcb857847657b730da735a | [缓存][NT] 291 LF 全文，含 dated square-root supplement。用于原记录密度、局部与全局 attenuation 区别的查重；本稿实际 Laplace 证明只需 NL。未读 NT 审票/接收。 |
| 原 NE 候选 | scratch 原冻结；75d39f5daf4901c0fd90d7eeca48bb3f86bc4605 | [原冻结件][NE] 245 LF 前轮形成、全文自读，本轮又全文读；parent 已全文读，但 0 独审票。本文只引用其 NE7 精确未付对象；旧文件未修改。 |
| OE 接口 | 93a401…；bf4bbfe71cf89deeeff27189ce5060a77aa0820f | [缓存][OE] 240 LF 前轮全文，本轮未重读，不是 NMT5–8 的额外前提。 |
| DCT 主文 | arXiv:1502.03050v3，2018-01-23 PDF | 直接读 §2.1 Theorem 2.1(2)–(3)、有限 \(\phi\) 判据、§2.2 Proposition 2.2 及证明；本次又核取对应 PDF 文字段。只用有限 susceptibility 与临界判据，不声称全文读或重新证明整个 sharpness。 |

CT 的 MMS 与滑动 IR、NSR 的 NP/ND/FE/ID/SPC、NO 的 finite response scope 等祖先，若未在上表本人直接读到，就只按直接主稿已证接口采用；没有扩为本人的完整祖先审查。NSR 的既有 numerical capacity/Binder floor 归属 SPC/NA，本文也不重新认领。

### 10.2 fixed 33001… 的有限查重与导航

下表都是这次实际新读的缓存；这些导航结果不作 NMT5–8 的证明前提，直接采用的接口已在 §10.1 列明。

| 缓存 / Git blob | 实际读深 | 对路线的具体用途 |
|---|---|---|
| ne7-source-33001/ng24-report.md；6f89e63cdba95996bea0e3f722f6bbc0e1830684 | 3.3.8 batch24 报告 194 LF 全文；未读对应主稿/审票/接收 | 原 Gaussian prefix entropy 的已付上界不被当作 native 逆质量能量支付。 |
| ne7-source-33001/cf23-report.md；404218e5b72c0edf7a742c928ccd203e4c16b941 | 3.3.8 batch23 报告 256 LF 全文；未读主稿/审票/接收 | cavity one-query floor 的自身 law、条件与总费用仍需按其原合同，未转作 NE7。 |
| ne7-source-33001/lts-report.md；71a6c21907e1dc6cefc130912b3a6e2cecba3139 | 3.3.3 报告 67 LF 全文 | 引导到实际 local thermal scores 主稿。 |
| ne7-source-33001/lts-main.md；0f12d27ea09eae4597d030bfe1104fa65e853765 | 275 LF 全文 | 精确原 colored law 的 thermal score 与 variance-gap 范围，未支付 native 近距随机分母。 |
| ne7-source-33001/lts-review.md；0e4c580fa442b5ffeea12e3b725385e7b8118f7c | 189 LF 全文；初次截断的 149–末尾已另行补读 | 仅接收旧审所审范围，无新审票。 |
| ne7-source-33001/lts-index.md；456eae7089c3a7fa590b07559c985d5272a101c9 | 15 LF 全文 | 身份导航。 |
| ne7-source-33001/lts-acceptance.md；e581ef5c2751ebc3367fd37119dee7d9de64526c | 54 LF 实际作者接收全文 | 只记录其真实旧接收，不扩大到本稿。 |
| ne7-source-33001/wr113-report.md；576344afe83e93d2df876da5258b7d8f54ee5d41 | 3.3.2 batch113 报告 98 LF 全文；未读完整证明/审票/接收 | 原 weighted-response 测度与 pool-gate 移除接口的导航。 |
| ne7-source-33001/p66-synthesis.md；b06b5f42b9b07e51e33e6d065c964fed3699ef1f | pro P66 synthesis 139 LF 全文；未读 constituent 主证/审票/接收 | Ungated prediction 与 boundary covariance gap 的已付范围，不能代 native 能量。 |
| ne7-source-33001/native-localized-mass.md；748d8fc3cafa259c3e38aab30c877504c037a2c6 | unit-2 121 LF 全文；未读其独审/接收 | 旧 NO 幂律质量与 spatial localization 的已有组合，不作 unconditional 新结果认领。 |
| ne7-source-33001/native-adaptive-cover-mass-lines1-180.md；原 11cbf42d195f9d7c043238bbdbcaf39ee78b4436 | 仅正文 1–180；缓存也仅此 prefix | NC1–13 的 upper concentration / selected SQ 范围；未读后部，不作前提。 |
| ne7-source-33001/affine-native-component-block-penalties-lines1-180.md；原 f7bbb2df5a3564f5a1886cceb7c6ca329ee80406 | 仅正文 1–180，AF1–14 与 §4.1 开始；缓存也仅此 prefix | 避免重新命名旧 block penalties；未读后部，不作前提。 |
| ne7-source-33001/native-gaussian-convolution-obstruction.md；4eae57179211bd18988db6198775a22d4c5444af | 344 LF 全文件缓存；实际语义阅读仅 §§1–5 与 §§6–7 的部分，初次显示截断，未补成全文 | 仅部分查重，不能由此声称该稿未含所有类似推论；不作前提。 |

另直接浏览 arXiv:2404.05700v2 的模型、式 (1.3)、IR (1.6)、Simon 下界及 Theorem 1.2–1.3 附近叙述和短证明；没有全文读该论文。本稿需要的远端界已由 CT3 明确提供，故不另从该主文采用新定理。3.3.3 当前 README 只精确补读顶部 1–31 作导航，其他初次显示部分不计全文；文件树和提交 metadata 只作定位。源码树导航中的传输失败没有被解释为“没有成果”。

本稿不作全库优先权断言。核心新增组合为 NMT13–17 的固定 Gaussian 尺度响应及 NMT20–28 的原 native 后果，和已读 NO 的附加幂律、NL 的尚需 variance drop、NSR 的固定正概率事件逐项区别如上。

### 10.3 形成、自读与审查角色

本稿全部新增解析推导由 /root/overlap_subdivision_review 形成。Parent 提供原 NE7 路线、固定 peer head 和“不以未闭合探索拖发布”的范围指令，并收到过仅含结论层级的进度；没有在冻结前阅读或参与本稿证明。没有向待审者提供形成步骤。其他作者的 OGM 工作、SFA 工作及未冻结三矩/size/core 稿均没有作为本稿新前提，本人没有为本稿打开那些未冻数学对象。

使用工具只为读取已冻结来源、检索固定树、写本文与计算 bytes/LF/SHA256/Git blob。所有数学论证均为解析推导；没有数值拟合、模拟、枚举或形式证明器。Python 如使用仅经 uv run，承担元数据和保存，不作为数学正确性的凭证。旧 NE、OGM 包和其他冻结对象均保留原字节。

本文新增 NMT1–31 及全部未编号文字在最终写定后由数学作者完整实际回读；具体读段、时间、保护对象复核和精确身份另见同 basename 的 author-freeze JSON。该作者自读不是独立审票，本文提交时新增指定非作者审票数为 0。任何需要改正文的独审意见须产生另版并保留本冻结件。

[NSR]: native-short-source-93a401/native-spatial-response.md
[NSRR]: native-short-source-93a401/batch20-native-spatial-review.md
[NSRS]: native-short-source-93a401/review-batch20-scope.md
[NSRJ]: native-short-source-93a401/batch20-source.json
[CT]: native-short-source-93a401/component-containment-and-reflected-hilbert-tails.md
[NO]: ne7-source-33001/native-offcritical-mass.md
[NOR]: ne7-source-33001/native-offcritical-mass-review.md
[NL]: ne7-source-33001/native-component-laplace.md
[NT]: ne7-source-33001/native-thermal-stability.md
[OE]: native-short-source-93a401/occupied-energy-and-native-prediction-interface.md
[NE]: peer-native-short-range-candidate-93a401.md
[DCT]: https://arxiv.org/pdf/1502.03050v3

