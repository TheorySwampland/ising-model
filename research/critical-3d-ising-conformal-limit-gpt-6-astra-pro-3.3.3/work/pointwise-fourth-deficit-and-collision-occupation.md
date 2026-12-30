# 原四源条件法则的逐点亏量、占据与实体标记密度

第60批经[完整非作者审稿](review-pointwise-fourth-deficit-and-collision-occupation.md)采用，数学正文保持；下文待审状态属于原作者冻结阶段。root 保持作者身份。[来源、历史与精确范围](../input/pointwise-occupation-source-audit.md)。

2026-10-08 UTC。Ising 3.3.3。作者 current_six_degree_continuation；root 对两次平移平均的证明作了作者侧预核，并建议保留标记弱极限的准确范围和内 core 测试函数论证。这些不是独立审稿。新稿待完整非作者复核；此前 checkpoint、LQ、AQ、其他 unit 与旧 frozen 文件均不修改。

在同一个固定非负 Schwartz 源的原四源碰撞条件法则下，本文证明一个实体标记对应的三线性第四亏量 \(q_R(z)\) 满足全空间 \(q_R(z)/D_R\le C_fR^{-3}\)，并在固定有缓冲的正 core 内有反向界。由实际 occupation 恒等式得到逐点占据概率与确定小区域预算；各固定实体标记的宏观位置分布紧，其任意弱极限具有受控 Lebesgue 密度。这里没有构造自旋场或随机占据测度的标度极限，也没有从单标记边缘推断随机标记间距。

## 1. 同一无限态、源与原条件实验

使用规定的三维最近邻、零场、均匀临界耦合的无限 free Ising state。以下平移比较都在每个固定实数 \(R\) 的原 free outer-volume passage 完成以后进行，不把有限 free box 或随机删点补域当作平移不变。

固定非零 \(f\in\mathcal S(\mathbb R^3)\)、\(f\ge0\)，并记
\[
 \begin{gathered}
 f_R(x)=f(x/R),\quad X_R=\sum_xf_R(x)\sigma_x,\quad
 V_R=E X_R^2,\quad D_R=-\kappa_4(X_R,X_R,X_R,X_R),\\
 q_R(z)=-\kappa_4(X_R,X_R,X_R,\sigma_z),\qquad
 F_R(z)=E[X_R\sigma_z],\\
 B_s=[-s,s]^3\cap\mathbb Z^3,\quad
 G(z)=E[\sigma_0\sigma_z],\quad
 \chi_s=\sum_{z\in B_s}G(z).
 \end{gathered}
 \tag{OI1}
\]
每个固定 \(R\) 的源在 lattice \(\ell^1\)，所有自旋矩及三线性核均有绝对收敛意义。四个物理标签完全重复也保留。特别是 \(K_4(a,b,c,d)=-\kappa_4(\sigma_a,\sigma_b,\sigma_c,\sigma_d)\)，且 \(K_4(x,x,x,x)=2\)，所以充分大 \(R\) 时
\(D_R\ge2\sum_xf_R(x)^4>0\)。

原未条件法则 \(Q_R\) 先按
\(\prod_{j=1}^4 f_R(x_j)G(x_1-x_2)G(x_3-x_4)/V_R^2\)
选择 ordered physical tuple，再取原 sources
\((\{x_1\}\triangle\{x_2\},\{x_3\}\triangle\{x_4\})\)
的两条 currents。按四个实体标记全部相连的事件 \(E_4\) 条件化，得到 \(\widehat Q_R\)，共同完整分量为 \(K\)，且
\[
 \delta_R=Q_R(E_4)=\frac{D_R}{2V_R^2}.
 \tag{OI2}
\]
这是 SX 已建立的固定 \(R\) 完整 marked-category mixture；其分量几乎处处有限。非紧源表示有限物理 tuple 的可数混合，不是一个 current 带无限 parity sources。以下所有 current 结论都保留该 law 和 normalizer。

## 2. 正锥比较及任意固定尺度 cube 的亏量

对非负 \(\ell^1\) 源 \(a\)，记 \(D(a)=-\kappa_4(X_a,X_a,X_a,X_a)\)、\(Q(a)=D(a)^{1/4}\)、\(q_a(z)=-\kappa_4(X_a,X_a,X_a,\sigma_z)\)。SX7 的已证正锥 Minkowski、非负四核以及整数平移不变性给
\[
 Q(a+b)\le Q(a)+Q(b),\quad
 a\le b\Longrightarrow q_a(z)\le q_b(z),\quad
 q_{\tau_u a}(z+u)=q_a(z),
 \quad (\tau_u a)(x)=a(x-u).
 \tag{OI3}
\]
对 \(Q(a+t b)\) 在 \(t=0+\) 求导，四次齐次导数中的因子 4 与第四根导数相消，得到
\[
 \sum_z b_zq_a(z)
 \le D(a)^{3/4}D(b)^{1/4}\qquad(a,b\ge0,\ a,b\in\ell^1).
 \tag{OI4}
\]
零源情形直接成立。其余情形的 \(D(a)>0\) 来自对角贡献。无限源求导由 \(\ell^1\) 自旋矩连续性支付；这不是任意 signed multilinear Hölder 断言。

对每个固定 \(c>0\)，有
\[
 D(\mathbf1_{B_{cR}})\asymp_{f,c}D_R,\qquad
 D(h_R)\le C_{f,h}D_R
 \quad\text{若 }0\le h(u)\le C(1+|u|)^{-N},\ N>3.
 \tag{OI5}
\]
第二式是 SX11–12 的实际整数铺砌结论，辅助 \(h\) 不必光滑。为明确第一式的反向界，令 \(k=\lfloor cR\rfloor\)、\(\ell=2k+1\)；诸 cube \(\ell j+B_k\) 精确铺满 \(\mathbb Z^3\)。取 \(a_{j,R}=\sup_{x\in\ell j+B_k}f(x/R)\)，则
\(a_{j,R}\le C_{f,c,N}(1+|j|)^{-N}\)，系数和一致有界，且
\(f_R\le\sum_j a_{j,R}\tau_{\ell j}\mathbf1_{B_k}\)。
该和在固定 \(R\) 的 \(\ell^1\) 中收敛。OI3 给 \(D_R^{1/4}\le C D(\mathbf1_{B_k})^{1/4}\)。另一方向在第二式取 \(h=\mathbf1_{[-c,c]^3}\) 即得。所有位移是整数；不要求 \(R\)、\(cR\) 或正 core 的中心为整数。

## 3. 全空间的 rooted fourth deficit 上界

取固定整数 \(N\ge4\)，选足够大的 \(A_f\)，使固定多项式包络
\[
 H(u)=A_f(1+|u|^2)^{-N}
 \quad\text{满足}\quad
 f(u-\theta)\le H(u)\quad(\|\theta\|_\infty\le1).
 \tag{OI6}
\]
Schwartz 衰减与紧的平移参数集保证这样的 \(A_f\) 存在。于是对每个整数 \(u\in B_R\)，都有 \(\tau_u f_R\le H_R\)。固定任意 \(z\in\mathbb Z^3\)，利用 OI3 后对这些 \(u\) 平均，再用 OI4，得
\[
 \begin{aligned}
 |B_R|q_R(z)
 &\le\sum_{w\in z+B_R}q_{H_R}(w)\\
 &\le D(H_R)^{3/4}D(\mathbf1_{z+B_R})^{1/4}
 \le C_fD_R.
 \end{aligned}
 \tag{OI7}
\]
最后一步用 OI5 与整数平移下的 \(D\) 不变性。因为 \(|B_R|\asymp R^3\)，遂有
\[
 \boxed{\quad 0\le\frac{q_R(z)}{D_R}\le\frac{C_f}{R^3}
 \quad\text{对每个 }z\in\mathbb Z^3.\quad}
 \tag{OI8}
\]
常数与 \(z\) 无关。这里先比较 \(q\) 和 \(D\) 本身；尚未引入 susceptibility、源标记的 \(f_R(z)\) 因子或任何新 current law。

## 4. 有缓冲正 core 内的反向平移平均

固定 \(z_0\in\mathbb R^3\)、\(r,m>0\)，使
\(f\ge m\) 于 \(z_0+[-4r,4r]^3\)，并置
\[
 \Omega_R=(Rz_0+[-rR,rR]^3)\cap\mathbb Z^3,\qquad
 k=\lfloor rR\rfloor.
 \tag{OI9}
\]
充分大 \(R\) 时 \(k\asymp_r R\)。对 \(z\in\Omega_R\)，令
\(\psi_z=\mathbf1_{z+B_k}\)、\(\phi_z=\mathbf1_{z+B_{2k}}\)。
它们位于声明的原正 core 内，且 \(f_R\ge m\phi_z\)。

若 \(w\in z+B_k\)，则 \(\tau_{z-w}\psi_z\) 支持于 \(z+B_{2k}\)。所以
\[
 q_{\psi_z}(w)
 =q_{\tau_{z-w}\psi_z}(z)
 \le q_{\phi_z}(z)\le m^{-3}q_R(z).
 \tag{OI10}
\]
对 \(w\in z+B_k\) 求和，左边严格等于 \(D(\psi_z)\)。OI5 给 \(D(\psi_z)\ge c_{f,r}D_R\)，从而
\[
 \boxed{\quad
 \frac{c_{f,r,m}}{R^3}
 \le\frac{q_R(z)}{D_R}\le\frac{C_f}{R^3}
 \qquad(z\in\Omega_R).\quad}
 \tag{OI11}
\]
例如 \(z+B_{2k}\) 位于 \(Rz_0+[-3rR,3rR]^3\)；这直接处理非整数 \(Rz_0\) 和半径 rounding。没有假定个别 \(q_R(z)\) 的空间单调性或径向形状。

## 5. 原 occupation 与实体标记边缘的不同归一化

SX8 对 singleton observer 的实际全标签比较是
\[
 \frac{F_R(z)q_R(z)}{D_R}
 \le\widehat Q_R(z\in K)
 \le\frac{4F_R(z)q_R(z)}{D_R}.
 \tag{OI12}
\]
这由有限图 localization 与 fixed-\(R\) 全记录 passage 得到；不是从一个更容易的事件单调性外推。SX13 给 \(\sup_zF_R(z)\le C_f\chi_R\)。在 \(\Omega_R\) 上，源含有 \(m\mathbf1_{z+B_k}\)，故
\(F_R(z)\ge m\chi_k\ge c_f\chi_R\)，其中最后一步为 SX10 的所有实尺度固定倍数比较。结合 OI8、OI11，得到
\[
 \boxed{\begin{aligned}
 \widehat Q_R(z\in K)&\le\frac{C_fF_R(z)}{R^3}
                    \le\frac{C'_f\chi_R}{R^3}
                    &&(z\in\mathbb Z^3),\\
 \widehat Q_R(z\in K)&\ge\frac{c_f\chi_R}{R^3}
                    &&(z\in\Omega_R).
 \end{aligned}}
 \tag{OI13}
\]
这里 \(K\) 始终为原两色 currents 的共同完整分量，未换成 native 第一色 odd set 或某个删后 vacuum 分量。

另一方面，固定第一个物理标签 \(x_1\) 时，原四源 switching 直接给其条件边缘
\[
 \widehat Q_R(x_1=z)=\frac{f_R(z)q_R(z)}{D_R}.
 \tag{OI14}
\]
理由是固定四个 ordered physical labels 的未归一化 joining 权重为
\(\prod_jf_R(x_j)K_4(x_1,x_2,x_3,x_4)/2\)，全 joining 权重是 \(D_R/2\)。固定 \(x_1=z\) 后求其余三标签，分子为 \(f_R(z)q_R(z)/2\)。两个 \(1/2\) 消去，没有额外的 2 或 4。重复物理标签从未去掉。四核的标签对称性还给每个固定 occurrence \(x_j\) 相同的边缘。

因此
\[
 \widehat Q_R(x_j=z)\le\frac{C_ff_R(z)}{R^3}
 \quad(z\in\mathbb Z^3),\qquad
 \widehat Q_R(x_j=z)\ge\frac{c_f}{R^3}
 \quad(z\in\Omega_R),\quad j=1,2,3,4.
 \tag{OI15}
\]
OI12 的占据概率与 OI14 的单标记概率不同；\(q_R\) 是三次源收缩的四核，单标记概率另带 \(f_R(z)\)，占据比较另带 \(F_R(z)\)。

## 6. 确定小区域、平面片与单标记弱极限

对任意确定有限 \(S\subset\mathbb Z^3\)，OI13 和 Tonelli 给
\[
 \begin{gathered}
 E_{\widehat Q_R}|K\cap S|
 \le C_f\chi_R\frac{|S|}{R^3},\\
 \widehat Q_R\{|K\cap S|\ge\varepsilon\chi_R\}
 \le\frac{C_f|S|}{\varepsilon R^3}\quad(\varepsilon>0).
 \end{gathered}
 \tag{OI16}
\]
若 \(S\subset\Omega_R\)，第一式还有反向 \(c_f\chi_R|S|/R^3\)。对任意非负 summable observer \(b\)，更细的上界是
\[
 E_{\widehat Q_R}\sum_{z\in K}b_z
 \le\frac{C_f}{R^3}\sum_z b_zF_R(z).
 \tag{OI17}
\]
常数不依赖 \(S\)、\(b\) 或 \(R\)。这些集必须确定；由 realized current 或随机标签选择的区域不能直接代入。

例如，位于 \(\Omega_R\) 内、含有 \(\asymp R^2\) 个格点的 coordinate plane 片具有期望占据 \(\asymp\chi_R/R\)，且任一固定实体标记落在该片的概率 \(\asymp R^{-1}\)。在固定 \(O(R)\) 窗口内，厚度为 \(\ell_R\) 个 lattice layers 的确定 slab 至多含 \(C R^2(\ell_R+1)\) 点，所以其期望占据至多 \(C_f\chi_R(\ell_R+1)/R\)。这不涉及整个无界平面，也不是 bulk/plane 自旋二点函数的 trace 定理。特别是任何 \(|S_R|=o(R^3)\) 的确定集合捕获 \(\varepsilon\chi_R\) 个 \(K\) 顶点的条件概率趋于零。

最后只讨论已有实体标记的位置概率测度
\[
 \lambda_{j,R}=\sum_z\widehat Q_R(x_j=z)\,\delta_{z/R}.
 \tag{OI18}
\]
全空间 OI15 与 Schwartz 尾的格点和给 \(\{\lambda_{j,R}:R\ge R_0\}\) 的紧性：先用
\(\lambda_{j,R}(|u|>L)\le C_fR^{-3}\sum_{|z|>LR}f(z/R)\)，再令 \(L\to\infty\)，右边一致趋零。对任意趋于无穷的实尺度弱收敛子列 \(\lambda_{j,R_n}\Rightarrow\lambda_j\)，任意非负 \(\varphi\in C_c(\mathbb R^3)\) 满足
\[
 \int\varphi\,d\lambda_j\le C_f\int\varphi(u)f(u)\,du.
 \tag{OI19}
\]
这是弱收敛及 Riemann sums 的直接极限。若 \(\varphi\) 的紧支撑位于开内 core
\(\Omega^\circ=z_0+(-r,r)^3\)，OI15 的下界同样给
\(\int\varphi\,d\lambda_j\ge c_f\int\varphi\,du\)。
由测试函数和 Radon 测度正则性，
\[
 \lambda_j\ll du,\qquad
 c_f\mathbf1_{\Omega^\circ}(u)
 \le\frac{d\lambda_j}{du}(u)\le C_ff(u)
 \quad\text{Lebesgue 几乎处处}.
 \tag{OI20}
\]
没有对 core 边界的点值作断言。这个结果只描述每个固定 physical occurrence 的平均边缘分布；没有断言四标记 joint density、碰撞标签可忽略、随机标记间距、随机占据测度无原子性或任何自旋场极限。

## 7. 来源交集与剩余边界

直接输入为 peer 3.3.2 的 [SX1–15](https://github.com/TheorySwampland/ising-model/blob/4bfe526073b4ebd0e62311300de114f03e05a41a/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/schwartz-self-source-mass-budget.md)：原全标签固定-\(R\) law、非负四核、正锥 Minkowski、实际 occupation 常数 1 与 4、整数 cube 铺砌、全空间 potential 与固定倍数 susceptibility。其 canonical 作者 295 LF 与[完整审稿 250 LF](https://github.com/TheorySwampland/ising-model/blob/4bfe526073b4ebd0e62311300de114f03e05a41a/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/review-schwartz-self-source-mass-budget.md) 在此次 continuation 均全文重读；原主证明和本次三线性比较也分别重构。本文未复述为一次新的祖先 primary 全文审计；精确来源和既有读取深度在 ledger 保留。

按 root 要求，对 OC、MS、PC 的三个精确源先各做了全文只读比较：OC 已给 core 的 \(F\) 界和积分 occupation liminf；MS 给固定倍数 susceptibility 及 ordinary-fold 的近标签误差，其分母为 \(V^2\)；PC 给正锥及固定 profile 的标量亏量比较，并有不同的 pair-plus-vacuum clock。SX 自身给全空间 \(F\) 和混合收缩。这四个已读对象未写出 OI8、OI11 的单个 \(q_R(z)/D_R\) 双向式。这个限定的交集说明不宣称穷尽所有 unit 历史或外部文献，也不按 unit 名称或层级判断结论。

辅助 \(H_R\) 与 cube 只用于同一无限自旋态的确定系数比较，原 \(\widehat Q_R\) 从未改源。回到未条件 \(Q_R\) 时，涉及 \(E_4\) 的概率仍乘 \(\delta_R\)。本稿没有支付真实 current 二阶质量或自适应补域二阶预算，没有证明 native mass/capacity、宏观跨度、正 Binder 幅度、完整 mixed-moment 收敛或原三维非高斯共形标度极限。新增的是原条件四源实验的可用逐点空间预算。
