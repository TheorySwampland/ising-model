# 可逆刷新、Gaussian 接触与剩余慢场

日期：2026-10-07，第十批。研究对象仍为固定三维、零场、最近邻、单位耦合的临界无限自由态 \(\mu_c\)。本稿采用实际单点 heat-bath 动力学作为证明工具；未改变要研究的静态 Gibbs law。

**状态：DR1–DR47 已通过 root 的[独立复核](review-contact-law-response.md)。** 本稿没有证明原始中心键场全部 Gaussian，没有证明其平方一致可积，也没有证明磁化场的非 Gaussian 共形全极限。新增的是一族可以反复使用的实际刷新、它的确定 Gaussian 方差预算，以及同一原配置上渐近独立的接触减项。不可交换的长时间与大体积极限被保留成一个准确的非负谱原子。

## 1. 既有成果、输入与新结论

定义
\[
B_i(x)=\sigma_x\sigma_{x+e_i},\quad
K_i(x)=\tfrac12[B_i(x)+B_i(x-e_i)],\quad
P=I-\boldsymbol1\boldsymbol1^{\mathsf T}/3,\quad Q=PK,
\]
\[
F_N(h)=\mathcal Q_N(h)=N^{-3/2}\sum_x h(x/N)^{\mathsf T}Q(x),
\qquad h\in\mathcal S(\mathbb R^3;\mathbb R^3),\quad N\ge1.
\tag{DR1}
\]
\(N\) 可以为任意实数。为简化公式，源可始终替换为 \(Ph\)。

全文重读本单元 [contact-noise.md](contact-noise.md) 与 [energy-descendant.md](energy-descendant.md)。已批准的实际输入是
\[
G(x)\le C(1+|x|)^{-1},\qquad
\operatorname{Var}Q(a)\le C\|Pa\|_{\ell^2}^2,
\tag{DR2}
\]
以及 [symmetric-contact.md](symmetric-contact.md) 已独立重建的全双源 (HQ)。特别是
\[
\mathbb E[F_N(h)F_N(g)]
=\kappa\langle Ph,Pg\rangle_{L^2}+O_{h,g}(N^{-2}),\qquad \kappa>0.
\tag{DR3}
\]
这里是预极限二阶等式，不能仅凭 law 收敛传递等号。

本批在固定 ref
\[
713d2ff2239603eeda2f7e7d6db992c04ad1352b
\]
全文读取两项 peer 进展，并分别重算其所用机制：

- 3.3.3 的 [block-normalized-contact-noise.md](https://github.com/TheorySwampland/ising-model/blob/713d2ff2239603eeda2f7e7d6db992c04ad1352b/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/block-normalized-contact-noise.md)，blob b763c0fb03a74d37efa377ed6abba899c8b4c798，已将联合独立性推广到 \(N^3\lambda_N^2\to0\) 的磁化规范，包含实际块方差规范。该推广不计为本稿新成果。
- 3.3.4 的 [contact-law-control.md](https://github.com/TheorySwampland/ising-model/blob/713d2ff2239603eeda2f7e7d6db992c04ad1352b/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/contact-law-control.md)，blob ec5d3a76d16888a135f585f53540df350906e17b，及其 [独审](https://github.com/TheorySwampland/ising-model/blob/713d2ff2239603eeda2f7e7d6db992c04ad1352b/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/review-contact-law-control.md)，blob 7501820d5ef98b3403c8013460d95665e2ae3671。其固定周期条件投影已给确定强度 \(\tau\) 的全尺度 Gaussian innovation、全部有限矩、对外部 sigma-field 的定量独立、精确 OS-null 和分离线性响应保持，以及残余 UI 等价。其 \(\kappa\ge2\tau>0\) 与第二区块家族也已有证明。本文不重新主张这些结论。

本稿改用可重复任意有限时间的可逆局部刷新。令 \(P_t\) 为下面实际构造的 heat-bath 半群。结论为：

**刷新定理。** 存在确定连续函数
\[
\tau(0)=0,\quad 0<\tau(T)\le\kappa\ (T>0),\quad
\tau(T)\nearrow\tau_\infty\le\kappa ,
\tag{DR4}
\]
以及有限正测度 \(\nu\) 于 \([0,\infty)\)，使
\[
\kappa_T:=\kappa-\tau(T)
=\int_{[0,\infty)}e^{-2T\lambda}\,\nu(d\lambda),\quad
\nu([0,\infty))=\kappa,\quad
q_\infty:=\lim_{T\to\infty}\kappa_T=\nu(\{0\}).
\tag{DR5}
\]

1. 对每个固定 \(T>0\)，在实际平稳动力学上，
   \[
   I_{N,T}(h)=F_N(h)(\sigma_T)-P_TF_N(h)(\sigma_0)
   \tag{DR6}
   \]
   沿全部实 \(N\to\infty\) 收敛为强 \(\mathcal S'\) 白噪声 \(W_{\tau(T)}\)，全部有限 Schwartz 混合矩也收敛。其条件特征函数在 \(L^1(\mu_c)\) 中趋于确定 Gaussian 特征函数，故渐近独立于任意有 law 极限的初始配置可测随机变量。
2. 可选一个确定、充分慢、趋于无穷的整数时间 \(T_N\le\log(2+N)\)，在**同一原配置空间**上定义
   \[
   R_N(h)=P_{T_N}F_N(h),\qquad
   D_N(h)=(I-P_{T_N})F_N(h),\qquad F_N=R_N+D_N.
   \tag{DR7}
   \]
   则 \(D_N\Rightarrow W_{\tau_\infty}\) 于强 \(\mathcal S'\)，每个 \(D_N(h)^2\) 一致可积，且
   \[
   \mathbb E D_N(h)D_N(g)\to\tau_\infty\langle Ph,Pg\rangle,\quad
   \mathbb E R_N(h)R_N(g)\to q_\infty\langle Ph,Pg\rangle,\quad
   \mathbb E R_N(h)D_N(g)\to0.
   \tag{DR8}
   \]
   \(R_N\) 强紧；沿它的每一个 law 子列，
   \[
   (R_N,D_N)\Rightarrow(Y,W_{\tau_\infty}),\qquad W_{\tau_\infty}\perp Y.
   \tag{DR9}
   \]
3. 对任一**预先给定**规范 \(\lambda_N\) 满足 \(N^3\lambda_N^2\to0\)，可进一步放慢 \(T_N\)，使 (DR9) 的白噪声同时独立于每个已有磁化联合 law 极限。时间选择允许依赖该规范，未声称对所有收敛速度存在一个共同选择。
4. 对固定正物理间隙中的紧支源，\(P_{T_N}F_N\) 可由同一正半空间中的有限 cylinder 超多项式精度局部化；\(D_N\) 对另一侧有界观测量的线性配对超多项式趋零。任何预先固定的幂次再规范保持这个结论。这里没有逐尺度精确 OS-null 或全部非线性响应等号的宣称。
5. 若进一步能证明这个**实际定义**的谱测度满足 \(\nu(\{0\})=0\)，则原始 \(\mathcal Q_N\) 全尺度 law 是强度 \(\kappa\) 的 Gaussian 白噪声，所有二阶矩收敛且平方 UI。本文尚未排除该原子。

## 2. 实际可逆动力学及局部传播

### 2.1 从有限更新集构造

在每个格点放置独立速率一的 Poisson 钟与独立均匀标记；钟响时按当前六个邻居的 Gibbs 条件概率重新抽取该自旋。等价的翻转生成元为
\[
Lf(\sigma)=\sum_x r_x(\sigma)\delta_xf(\sigma),\quad
\delta_xf=f(\sigma^x)-f(\sigma),\quad
r_x=\tfrac12[1-\sigma_x\tanh(\beta_c\sum_{y\sim x}\sigma_y)].
\tag{DR10}
\]
于是
\[
0<r_*:=\tfrac12[1-\tanh(6\beta_c)]\le r_x\le1.
\]

先只更新有限集合 \(\Lambda\)，外部固定。每个单点核由有限集 DLR 满足关于 \(\mu_c\) 的 detailed balance，因此有限更新过程以 \(\mu_c\) 为不变 law，且其 \(L^2(\mu_c)\) 半群自伴收缩。不要求 \(\mu_c\) 唯一或动态遍历。

一个有限时空观测的向后依赖路径，每一步仅走到六个近邻之一。长度 \(n\) 的有序更新时间积分至多为 \(T^n/n!\)，路径数至多 \(6^n\)。令
\[
K_t(z)=\sum_{n\ge0}\frac{t^n}{n!}(A^n)_{0z},
\quad A_{xy}=\boldsymbol1_{\{x\sim y\}},\quad
\Psi_T(R)=\sum_{n\ge\lfloor R\rfloor}\frac{(6T)^n}{n!}.
\tag{DR11}
\]
则 \(\sum_zK_t(z)=e^{6t}\)，且 \(\sum_{|z|_1\ge R}K_t(z)\le\Psi_T(R)\)。任意固定 \(T\) 下，这些核的所有距离矩有限。由同一 Poisson 图形耦合，
\[
\operatorname{osc}_x(P_tf)
\le\sum_yK_t(y-x)\operatorname{osc}_y(f),\quad 0\le t\le T.
\tag{DR12}
\]
忽略差异的消失只增大右端，所以不用高温收缩条件。

有限更新集向全空间穷竭时，(DR11) 使每个 cylinder 的图形定义和半群一致收敛；在 \(L^2(\mu_c)\) 中由 contraction 延拓，得到强连续、自伴 Markov 半群 \(P_t=e^{-tH}\)、\(H\ge0\)。所有后续概率公式可先在有限更新集、有限源成立，再由这些有界传播估计及源 cutoff 传递。没有在无限周期条件集上直接假定乘积 law。

其能量形式为
\[
\mathcal E(f,g):=\langle f,Hg\rangle
=\tfrac12\sum_x\mathbb E[r_x\,\delta_xf\,\delta_xg].
\tag{DR13}
\]
有限源和本稿的准局部源均在所需形式域：后文给出右端的绝对可和估计。

### 2.2 不同局部环境的可核对混合界

使用 peer CL5 的四个 FKG 组合，若 \(f,g\) 为实 cylinder，且
\(c_x(f)=\operatorname{osc}_x(f)/2\)，则
\[
|\operatorname{Cov}(f,g)|
\le\sum_{x,y}c_x(f)c_y(g)G(x-y).
\tag{DR14}
\]
证明是将 \(\sum_xc_x(f)\sigma_x\pm f\) 与对应的 \(g\) 函数组成四对单调函数并相加。它不要求偶变量关联，也不需要新的甚至更强的偶-cylinder 衰减定理。

(DR14) 通过一致 cylinder 逼近传给具有可和振荡的准局部函数。如果
\[
\sum_x(1+|x|)\,c_x(f)<\infty,\qquad
\sum_x(1+|x|)\,c_x(g)<\infty,
\]
则实际红外界及
\((1+|r+z|)^{-1}\le(1+|z|)/(1+|r|)\) 给
\[
|\operatorname{Cov}(f\circ\tau_x,g\circ\tau_y)|
\le C_{f,g}(1+|x-y|)^{-1}.
\tag{DR15}
\]
这一步只是二次变差自平均的输入，不是对 \(Q_N\) 使用一个不适用的 CLT。

## 3. 确定的刷新协方差

### 3.1 平坦源的局部翻转系数

对 \(t\ge0\) 定义实际有界准局部向量
\[
a_t(\sigma)=\sum_{z\in\mathbb Z^3}\delta_0P_tQ(z)(\sigma).
\tag{DR16}
\]
这不是未定义的无限常源总和：每个分量的**翻转差**先取出，再由 (DR12) 绝对、一致求和。\(Pa_t=a_t\)。

在 \(0\le t\le T\) 中，存在对称非负核 \(j_T\)，有所有距离矩且尾由 (DR11) 的有限平移控制，使
\[
|\delta_xP_tQ_i(z)|\le j_T(z-x).
\]
当 \(y\ne0\) 时，两次自旋翻转交换，\(\delta_y\delta_0=\delta_0\delta_y\)，故
\[
\operatorname{osc}_y(a_t)
\le C\sum_z\min\{j_T(z),j_T(z-y)\}
\le C\sum_{|z|\ge |y|/2-C}j_T(z).
\tag{DR17}
\]
在 \(y=0\) 用有界性补足。因此 \(a_t\) 的振荡具有任意固定加权可和性，对固定 \(T\) 一致。向后路径尾也证明其对 \(t\) 的一致连续性。

令
\[
\mathsf B_t(\sigma)=r_0(\sigma)a_t(\sigma)a_t(\sigma)^{\mathsf T}.
\tag{DR18}
\]
这是有界正矩阵准局部函数。有限距离的 \(r_0\) 及 (DR17) 使每个矩阵元适用 (DR15)，常数对 \(t\in[0,T]\) 一致。

原态、动力学与中心 \(Q\) 对坐标置换协变；\(\mathbb E\mathsf B_t\) 是实对称矩阵，与全部坐标置换交换，并满足 \(P\mathbb E\mathsf B_tP=\mathbb E\mathsf B_t\)。所以存在确定连续 \(b(t)\ge0\)，使
\[
\mathbb E\mathsf B_t=b(t)P,\qquad
\tau(T)=\int_0^T b(t)\,dt.
\tag{DR19}
\]
这里方向向量的内积和三个方向已经全部包含在 \(P\) 中，无额外方向因子。

### 3.2 原始源的翻转差及带权自平均

记 \(k=Ph\)，并使用
\(p_{r,m}(h)=\max_{|\alpha|\le m}\sup_u(1+|u|)^r|\partial^\alpha h(u)|\)。
(DR12)、Schwartz 均值定理和 \(j_T\) 的加权一阶矩给
\[
\delta_xP_tF_N(h)
=N^{-3/2}k(x/N)^{\mathsf T}a_t(\tau_x\sigma)+e_{N,t,x}(h),
\]
\[
|e_{N,t,x}(h)|
\le C_Tp_{4,1}(h)N^{-5/2}(1+|x|/N)^{-4},
\quad
|\delta_xP_tF_N(h)|
\le C_Tp_{4,0}(h)N^{-3/2}(1+|x|/N)^{-4}.
\tag{DR20}
\]
例如比较 \(k(z/N)\) 与 \(k(x/N)\) 时，多出的
\(|z-x|(1+|z-x|)^4\) 由 \(j_T\) 求和吸收。常数允许依赖固定 \(T\)。

由 (DR20)，
\[
\sum_x r_x\,\delta_xP_tF_N(h)\delta_xP_tF_N(g)
=N^{-3}\sum_x k(x/N)^{\mathsf T}
 \mathsf B_t(\tau_x\sigma)\ell(x/N)+O_{T,h,g}(N^{-1}),
\tag{DR21}
\]
余项对全部配置一致，\(\ell=Pg\)。左端平方情形还有确定上界
\(C_Tp_{4,0}(h)^2\)。

(DR15) 给中心化主和的方差 \(O_{T,h,g}(N^{-1})\)。具体的维数计数为：系数 \(N^{-3}\)、总权和 \(O(N^3)\)、与 \((1+|x|)^{-1}\) 的加权卷积上界 \(O(N^2)\)，故
\(N^{-6}N^3N^2=N^{-1}\)。期望的 Riemann 和误差为 \(O(N^{-1})\)。得到
\[
\left\|
\sum_x r_x\,\delta_xP_tF_N(h)\delta_xP_tF_N(g)
-b(t)\langle Ph,Pg\rangle
\right\|_2
\le C_{T,h,g}N^{-1/2}.
\tag{DR22}
\]
它对固定 \(T\) 内全部 \(t\) 一致；没有用有限 \(N\) 的普通二阶界偷换剩余场的 UI。

### 3.3 严格正的最初耗散

若 \(u\perp\boldsymbol1\)，则直接收集触及原点的六条边，
\[
u^{\mathsf T}a_0
=-2\sigma_0\sum_i u_i(\sigma_{e_i}+\sigma_{-e_i}).
\]
六个邻点所接 Hamiltonian 边不超过三十六条。有限能量使其条件 law 相对均匀六自旋 law 的密度至少为 \(e^{-72\beta_c}\)。均匀 law 下六个单自旋正交，故
\[
u^{\mathsf T}\mathbb E\mathsf B_0u
\ge8r_*e^{-72\beta_c}|u|^2.
\tag{DR23}
\]
因此 \(b(0)>0\)，连续性给每个 \(T>0\) 的 \(\tau(T)>0\)。常数很粗，但完全来自实际有限能量。

## 4. 固定刷新时间的条件 Gaussian law 和全部矩

在平稳过程上，固定 \(T\) 及实 Schwartz \(h\)，
\[
M_t=P_{T-t}F_N(h)(\sigma_t)-P_TF_N(h)(\sigma_0),
\quad0\le t\le T,
\]
是起点零的平方可积 martingale。其终值是 (DR6)，可预见二次变差为
\[
A_{N,T}(h,g)
=\int_0^T\sum_xr_x(\sigma_s)
 \delta_xP_{T-s}F_N(h)(\sigma_s)
 \delta_xP_{T-s}F_N(g)(\sigma_s)\,ds .
\tag{DR24}
\]
平稳性使 (DR22) 适用于每个积分时刻。先用积分的 \(L^2\) 三角不等式，再积分固定 \(T\) 的常数，得到
\[
\|A_{N,T}(h,g)-\tau(T)\langle Ph,Pg\rangle\|_2
\le C_{T,h,g}N^{-1/2}.
\tag{DR25}
\]
(DR20) 同时给确定预算
\[
\sup_{s,x}|\Delta M_s|\le C_{T,h}N^{-3/2},\qquad
A_{N,T}(h,h)\le C_{T,h}.
\tag{DR26}
\]

以下直接证明所需条件特征函数，而非只引用无条件 martingale CLT。对单个线性组合，记跳幅上界为 \(\varepsilon_N\)、二次变差上界为 \(B\)。跳跃补偿公式应用到
\(\exp(iuM_t+u^2A_t/2)\)：
二阶项恰抵消，余项绝对值不超过
\[
C_{u,B}\int_0^T\sum_xr_x|\Delta_xM_s|^3\,ds
\le C_{u,B}\varepsilon_N B.
\]
乘任意起始配置可测的 \(|Z_N|\le1\) 不改变这个估计。由 (DR25) 替换 \(A_T\) 为确定极限，再利用条件期望的 \(L^1\) 对偶性，得到对任意固定有限测试族
\[
\boxed{
\left\|
\mathbb E\!\left[
 e^{i\sum_a t_a I_{N,T}(h_a)}\mid\sigma_0\right]
-\exp\!\left[-\frac{\tau(T)}2
 \left\|\sum_a t_aPh_a\right\|_2^2\right]
\right\|_{L^1}
\le C_{T,h,t}N^{-1/2}.
}
\tag{DR27}
\]
指数补偿中的模由 \(e^{u^2B/2}\) 确定控制，不存在未控制的复 martingale 可积性问题。有限更新集的公式由 (DR20)、(DR26) 传到无限过程。

对实 \(u\)，同一补偿估计中使用
\(e^{ua}-1-ua\le u^2a^2e^{|u|\varepsilon_N}/2\)，给
\[
\mathbb E[e^{uI_{N,T}(h)}\mid\sigma_0]
\le
\exp\{u^2e^{|u|C_{T,h}}C_{T,h}/2\}.
\tag{DR28}
\]
对每个固定 \(u,T,h\)，右端与 \(N\ge1\) 无关。因此所有固定有限混合矩一致可积，且与 Gaussian 极限矩相同。这里不宣称右侧在 \(u\) 上是统一 quadratic Gaussian 界，也不把它传给整个 \(F_N\) 或 \(P_TF_N\)。

Markov 收缩和 martingale 正交性给
\[
\mathbb E|P_TF_N(h)|^2\le\mathbb EF_N(h)^2,\qquad
\mathbb E|I_{N,T}(h)|^2
=\mathbb EF_N(h)^2-\mathbb E|P_TF_N(h)|^2.
\tag{DR29}
\]
这些界对 \(T\ge0\) 一致。依本单元已核对的 Hermite 估计
\(p_4(\psi_\alpha)\le C\lambda_\alpha^3\)，每个相关字段有共同
\(\mathsf H^{-5}\) 二阶矩界；其球在 \(\mathsf H^{-6}\) 中紧，且后者连续注入强 \(\mathcal S'\)。因此 (DR27) 确实识别完整强分布 law，不只识别有限维柱投影。固定 \(T\) 的 (DR28) 和 Hölder 传递全部有限混合矩。

## 5. 一个实际慢谱测度

由 (DR3)、(DR24)、(DR25)、(DR29)，对所有 Schwartz \(h,g\)，
\[
\lim_{N\to\infty}
\langle P_TF_N(h),P_TF_N(g)\rangle
=\kappa_T\langle Ph,Pg\rangle,\quad
\kappa_T=\kappa-\tau(T)\ge0.
\tag{DR30}
\]
非负的 \(b(t)\) 使 \(\tau\) 单调并不超过 \(\kappa\)。这是预极限 Hilbert 内积的直接极限；未由残余 law 推二阶等号。

取一个 \(\|Ph\|_2=1\) 的固定实测试，定义 \(H\) 的实际谱测度
\[
\nu_N^h(E)=\langle F_N(h),\boldsymbol1_E(H)F_N(h)\rangle .
\]
其总质量趋于 \(\kappa\)。初始 (DR22) 与 (DR13) 给
\[
\sup_N\int\lambda\,\nu_N^h(d\lambda)<\infty
\]
（有限有界 \(N\) 区间由 Schwartz 采样补足），故质量不能逃至无穷频率。任意弱子极限由 (DR30) 满足
\[
\int e^{-2T\lambda}\nu(d\lambda)=\kappa_T,\qquad T\ge0.
\]
Laplace 唯一性可将 \(z=e^{-2\lambda}\) 化为 \([0,1]\) 上多项式稠密性。于是全序列谱极限唯一，并与所选单位测试无关。这证明 (DR5)。

特别地，
\[
\tau_\infty=\kappa-\nu(\{0\})>0.
\tag{DR31}
\]
大于零来自 (DR23)。另由谱表示，\(b(T)=2\int\lambda e^{-2T\lambda}\nu(d\lambda)\) 对 \(T>0\) 成立，并趋零。

实际动态遍历即使另有证明，也不能在这里排除 \(\nu(\{0\})\)。每个有限 \(N\) 的谱测度在零点无原子，仍允许它们在尺度极限集中到零附近。例如 \(\delta_{1/N}\Rightarrow\delta_0\)。这一提醒只针对极限次序，不是 Ising 反例。

## 6. 同一原配置上的慢时间分拆

### 6.1 为什么单纯减去条件 Gaussian innovation 还不够

固定 \(T\) 的 \(I_{N,T}\) 使用动态随机性；而 \(D_{N,T}=(I-P_T)F_N\) 是原配置函数，二者不是同一个随机变量。借助平稳双边过程，把创新写在时间区间 \([-T,0]\)：
\[
I^-_{N,T}=F_N(\sigma_0)-P_TF_N(\sigma_{-T}).
\]
其条件 Gaussian 结论独立于整个 \(\sigma_{-T}\)。反过来
\[
D_{N,T}=F_N(\sigma_0)-P_TF_N(\sigma_0).
\]
自伴性、平稳性和半群律给精确误差
\[
\begin{aligned}
\mathbb E|I^-_{N,T}(h)-D_{N,T}(h)|^2
&=2\{\|P_TF_N(h)\|_2^2-\|P_{3T/2}F_N(h)\|_2^2\}\\
&\longrightarrow
2(\kappa_T-\kappa_{3T/2})\|Ph\|_2^2.
\end{aligned}
\tag{DR32}
\]
右端在随后 \(T\to\infty\) 时趋零。这是把动态辅助噪声落回同一原配置的关键；没有把固定 \(T\) 的原空间差直接宣布 Gaussian。

同样直接计算
\[
\begin{aligned}
\operatorname{Cov}(D_{N,T}(h),D_{N,T}(g))
&\to[\kappa+\kappa_T-2\kappa_{T/2}]\langle Ph,Pg\rangle,\\
\operatorname{Cov}(P_TF_N(h),D_{N,T}(g))
&\to[\kappa_{T/2}-\kappa_T]\langle Ph,Pg\rangle.
\end{aligned}
\tag{DR33}
\]

### 6.2 完整实尺度的确定慢对角

取实 Schwartz 中一个可数、在有理系数下线性闭合的稠密集合，例如有限个实 Hermite 基函数的有理系数组合及其向量分量。对每个整数 \(m\)，选择阈值 \(N_m\) 严格递增，使全部实 \(N\ge N_m\) 时：

- 对前 \(m\) 个测试、前 \(m\) 个有理特征参数及时间 \(1,\ldots,m\)，(DR27) 误差至多 \(m^{-1}\)；
- 对同样测试、时间 \(j/2,j,3j/2\)，\(1\le j\le m\)，(DR30) 及其偏极化误差至多 \(m^{-1}\)。

每一级只有有限条件，所有固定时间的结论均沿全实尺度成立，故阈值存在。可增加 \(N_m\) 使 \(m\le\log(2+N_m)\)。令 \(m(N)\) 为已达到的最高级，选整数
\[
T_N\to\infty,\qquad T_N\le m(N).
\tag{DR34}
\]
未达到第一级的有界尺度区间令 \(T_N=0\)。

对可数族，(DR27)、(DR32)、(DR33) 立即给 (DR8) 和 \(D_N\) 的 Gaussian 特征极限。谱收缩
\[
\|P_tF_N(h)\|_2\le\|F_N(h)\|_2,\qquad
\|(I-P_t)F_N(h)\|_2\le\|F_N(h)\|_2
\tag{DR35}
\]
以及 (DR2) 的共同 Schwartz 界，将结论由稠密族传到每个 Schwartz 测试，不需要对慢时间增长作未证统一常数假设。Hermite 紧容纳集进一步给完整强 law。

为验证独立性，(DR27) 的起点可测因子取
\(\exp(i\sum_b s_bP_{T_N}F_N(g_b)(\sigma_{-T_N}))\)；
(DR32) 同时把它换成时间零的残余，并把 \(I^-_{N,T_N}\) 换成 \(D_N\)。这些替换均在 \(L^2\) 中趋零。因此
\[
\mathbb E e^{i\sum s_bR_N(g_b)+i\sum t_aD_N(h_a)}
-\mathbb E e^{i\sum s_bR_N(g_b)}
 e^{-\tau_\infty\|\sum t_aPh_a\|_2^2/2}\to0.
\tag{DR36}
\]
这对每个既有残余 law 子列给同一个独立 Gaussian 因子。

此外，(DR8) 的 \(D_N(h)\) 二阶矩恰收敛到该 Gaussian law 的二阶矩。非负随机变量的截断论证于是给 \(D_N(h)^2\) UI：用有界连续截断先传 law，再由总二阶矩极限控制尾部。有界 \(N\) 区间由 Markov \(L^\infty\) 收缩和有界自旋覆盖。高阶矩未由此自动推出。

### 6.3 先给定磁化规范，再选时间

设 \(\Phi_N(f)=\lambda_N\sum_xf(x/N)\sigma_x\)，并假定
\(\rho_N=N^3\lambda_N^2\to0\)。对其固定 \(N\) 源，
\[
\mathcal E(\Phi_N(f),\Phi_N(f))
\le C\lambda_N^2\sum_x|f(x/N)|^2\le C_f\rho_N,
\]
其中 \(C_f\) 只依赖固定 \(f\) 的 Schwartz 半范数。
谱不等式 \(1-e^{-T\lambda}\le T\lambda\) 给
\[
\mathbb E|\Phi_N(f)(\sigma_0)-\Phi_N(f)(\sigma_{-T})|^2
\le C_fT\rho_N.
\tag{DR37}
\]
故可在 (DR34) 中再要求 \(T_N\rho_N\to0\)，例如将 \(m(N)\) 与
\(\lfloor\rho_N^{-1/2}\rfloor\) 取最小值；\(\rho_N=0\) 时不加限制。

在 (DR36) 的起点可测因子中再乘磁化特征函数，由 (DR37) 把它传回时间零，得到每个已有联合 law 的
\[
(\Phi_N,R_N,D_N)\Rightarrow(\Phi,Y,W_{\tau_\infty}),
\qquad W_{\tau_\infty}\perp(\Phi,Y).
\tag{DR38}
\]
磁化既有 law 是显式前提；其规范范围由 peer 3.3.3 首先推广，本稿新增的是慢时间原空间分拆。没有为了得到 (DR38) 偷加磁化全二阶矩有界。

## 7. 固定空间间隙的响应与局部化

本节只处理线性分离配对；root 的非线性条件积分另有独立主稿。

取 \(h\in C_c^\infty\)，其源支撑距离一个原生反射平面至少 \(\rho N\)，位于正侧。把有限格距的键端点偏移吸入间隙常数。若 \(A_N\) 是负半空间的有界 cylinder，则由 (DR13)
\[
\langle(P_T-I)F_N(h),A_N\rangle
=-\int_0^T\mathcal E(P_sF_N(h),A_N)\,ds.
\]
只有负半空间格点可有 \(\delta_xA_N\ne0\)。其振荡不超过 \(2\|A_N\|_\infty\)；(DR12) 对源的有限支集求和，得
\[
|\langle(P_T-I)F_N(h),A_N\rangle|
\le C_h\,T\,N^{3/2}\|A_N\|_\infty\,\Psi_T(c\rho N).
\tag{DR39}
\]
估计不随 \(A_N\) 的支撑体积恶化。对负半空间的有界可测量，由 cylinder 条件期望和 \(L^2\) 稠密性延拓。

对于 \(T_N\le\log(2+N)\)，阶乘尾使
\[
N^pT_N\Psi_{T_N}(c\rho N)\to0
\quad\text{对每个固定 }p.
\tag{DR40}
\]
例如当 \(R\ge12T\) 时，尾由
\(C(6eT/R)^R\) 控制。故允许 \(\|A_N\|_\infty\) 有任意预先固定的多项式增长，也允许源乘任意预先固定的 \(N^s\)。

\(P_TF_N\) 本身准局部，不能直接当作严格正半空间 cylinder。令 \(\Lambda_N\) 为原源支撑的 \(c\rho N\) 邻域，仍位于正侧，并将外部自旋固定为任意确定值，定义局部化 \(R_N^{\rm loc}\)。逐点振荡求和给
\[
\|R_N-R_N^{\rm loc}\|_\infty
\le C_hN^{3/2}\Psi_{T_N}(c'\rho N).
\tag{DR41}
\]
于是 \(D_N^{\rm loc}=F_N-R_N^{\rm loc}\) 是合法正侧 cylinder，且与 \(D_N\) 超多项式接近。将 (DR39) 中的 \(A_N\) 取为其反射，注意
\(\|D_N^{\rm loc}\|_\infty\le C_hN^{3/2}\)，得到
\[
0\le\|D_N^{\rm loc}\|_\theta^2=o(N^{-p})
\quad\text{对每个固定 }p.
\tag{DR42}
\]
因此原空间 Gaussian 接触减项的普通方差严格非零，却在固定正间隙的实际 OS 商中渐近消失。该过程可保留任何给定多项式规范的分离线性响应；没有构造原题所需的非零响应，也没有改善原始 \(Q\) 的已知 \(O(N)\) 未归一化 OS 范数上界。

\(R_N\) 是原配置上的准局部复合观测量，通常不是另一个最近邻键耦合 profile。若指数化 \(R_N\)，对应的源变形已改变；本节不声称有限 tilt 或高阶同源响应与原始耦合一致。

## 8. 剩余慢场与二阶 UI 的准确缺口

由 (DR8)、(DR9)、一阶 UI 及 Portmanteau，每个残余 law \(Y\) 中心化，并满足
\[
0\le\mathbb E Y(h)^2\le q_\infty\|Ph\|_2^2.
\tag{DR43}
\]
所以所有原场候选 law 都有共同强度 \(\tau_\infty\) 的独立 Gaussian 成分。预极限方差可能损失的全部预算不超过 \(q_\infty\)；未证明剩余 law 具有这个上界的等号。

因为 \(D_N(h)^2\) 已 UI，原空间精确等式 (DR7) 和平方截断不等式给
\[
\{F_N(h)^2\}\text{ UI}
\quad\Longleftrightarrow\quad
\{R_N(h)^2\}\text{ UI}.
\tag{DR44}
\]
这在形式上呼应 peer 的一次条件投影判据，但这里的剩余项已历经趋于无穷、仍远小于宏观尺度的实际刷新。

这种残余确是慢变量。对任意固定 \(s>0\)，谱计算给
\[
\mathbb E|R_N(h)(\sigma_s)-R_N(h)(\sigma_0)|^2
=2\{\|P_{T_N}F_N(h)\|_2^2
-\|P_{T_N+s/2}F_N(h)\|_2^2\}\to0.
\tag{DR45}
\]
不需将新时间加入对角清单：固定 \(s\) 时，充分大的 \(T_N\) 有
\(T_N+s/2\le3T_N/2\)，半群谱单调性由已控制的两端夹住。

若 \(q_\infty=0\)，则每个残余测试趋零于 \(L^2\)。由共同 Hermite 系数支配，还得到
\(\mathbb E\|R_N\|_{\mathsf H^{-5}}^2\to0\)。
(DR9) 遂给原 \(\mathcal Q_N\) 的全尺度 Gaussian law；(DR3) 和正确的 Gaussian 方差给原平方 UI 及全部混合二阶收敛。即使在这个条件下，全部更高原矩也仍需额外尾控制，不在本稿自动结论中。

\(q_\infty=0\) 是这条路线的充分判据；\(q_\infty>0\) 不证明剩余 law 非 Gaussian，也不证明平方 UI 失败。一个慢的 Gaussian 部分同样可能占据该方差预算。

为何没有直接证明 \(q_\infty=0\)：

- 原始 (HQ) 控制静态有符号二次源；刷新后的 \(P_TQ\) 包含更一般的准局部偶观测量，不能在其全部生成空间上继续宣称相同 (HQ) 或统一 Poincaré 下界。
- 有限能量给 \(b(0)>0\)，不提供 \(\inf_{T\ge0}b(T)/\kappa_T>0\)。后者若成立才会强迫全部耗散完毕。
- (DR29) 给所有 \(T\) 的普通有界二阶预算，但不控制残余罕见尾。
- 未把协方差 \(r^{-5}\) 的绝对可和性称为 CLT；未把多个边界面的条件预测范数相加以估计全部外部条件预测。
- 未使用任何已撤回的 actual-spectator 高阶界，亦未引入高温 Dobrushin 条件。

## 9. 与已有周期噪声的相容性

已有 peer 的两组区块创新记为 \(E_N^{(1)}+E_N^{(2)}=:J_N\)，其方差趋于
\(2\tau\|Ph\|_2^2\)，且 \(\langle F_N,J_N\rangle=\|J_N\|_2^2\)。
本稿的动态可抽取强度至少覆盖它们：
\[
\tau_\infty\ge2\tau.
\tag{DR46}
\]

证明不假定两个不同 OS 形式可乘。给定两个有限区块家族的共同外部，区块是四态概率的有限乘积，且每态概率有统一有限能量下界。对任意 \(f\)，逐区块 Efron–Stein，再沿一个区块的最多两次翻转连接四态，给
\[
\mathbb E\operatorname{Var}(f\mid\mathcal F_N^{\rm union})
\le C_\beta\sum_x\mathbb E[r_x|\delta_xf|^2]
=2C_\beta\mathcal E(f,f).
\tag{DR47}
\]
只把所选有限区块内的翻转计入时已成立，增加其余格点只增大右端。对准局部 \(f\) 由 cylinder 逼近传递。

由于 \(J_N=F_N-\mathbb E[F_N\mid\mathcal F_N^{\rm union}]\)，
\[
|\langle P_TF_N,J_N\rangle|
\le [2C_\beta\mathcal E(P_TF_N,P_TF_N)]^{1/2}\|J_N\|_2.
\]
先对 \(N\) 取上极限，(DR22) 将右端控制为 \(C\sqrt{b(T)}\|Ph\|_2^2\)。对非零测试除以 \(\|Ph\|_2^2\)，再对 \((I-P_T)F_N\) 与 \(J_N\) 用 Cauchy–Schwarz 及 (DR33)，得到
\[
2\tau\le
\sqrt{2\tau\,[\kappa+\kappa_T-2\kappa_{T/2}]}
+C\sqrt{b(T)}.
\]
随后 \(T\to\infty\) 给 \((2\tau)^2\le\tau_\infty(2\tau)\)，证明 (DR46)。这里不要求对每个固定 \(T\) 的混合内积另有极限。

这不是无穷多个不相交区块家族的断言；比较的是一个有限条件投影与同一个可逆半群的耗散。没有重新计算或重新归属 peer 的 \(\tau\)。

## 10. 来源与可接续记录

来源固定清单见 [contact-law-response-source.json](../input/contact-law-response-source.json)。本稿新证明使用的概率步骤均已写出：有限更新集的 detailed balance、传播路径阶乘尾、实际 FKG 振荡比较、带权二次变差自平均、指数补偿的条件特征函数，以及慢对角和谱原子识别。未将动态遍历、谱隙或慢模衰减作为隐含输入。

独立复核宜优先检查：

1. (DR17) 的两个翻转差最小值估计与 (DR20) 的带权误差；
2. (DR27) 对任意起点可测有界因子的 \(L^1\) 条件极限；
3. (DR32) 的 \(3T/2\) 时间及 (DR33) 的 \(T/2\) 时间；
4. (DR34) 同时涵盖所有小于当前级别的整数时间，允许按预先给定磁化规范再放慢；
5. 原配置 \(D_N\) 的平方 UI 来自准确二阶极限，未由动态噪声高阶矩直接偷传；
6. (DR41) 先局部化，再调用实际 OS 正性；
7. (DR47) 是有限条件乘积 Poincaré，不是临界全空间谱隙。

本稿将“剩余场仍未知”推进为一个实际动态结构：共同 Gaussian 接触强度至少 \(2\tau\)，原空间可实现的渐近独立减项，及其余接触预算的唯一慢谱原子 \(q_\infty\)。排除该原子或直接控制其残余尾，仍是下一项实际估计；它们均不替代原题磁化场的非零固定幂全极限、严格非 Gaussian 幅度及特殊共形协变。

