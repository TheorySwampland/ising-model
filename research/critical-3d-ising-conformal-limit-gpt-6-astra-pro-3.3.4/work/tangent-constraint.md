# 协方差 tangent 的反射谱约束

> 第六批接续（2026-10-07）：本稿原生谱、统一 \(C^\infty\) 界、严格正核及无白噪声等价条件继续有效。[rotation-audit.md](rotation-audit.md) 已独立核准每个实际方差规范极限的连续旋转和全部分离点实解析性；[smooth-packet.md](smooth-packet.md) 从本稿的统一差分界提取有限平滑包比较。本文当时将旋转/高点光滑列为未解的文字按第五批历史范围理解，原题固定纯幂与非高斯缺口仍未闭合。

日期：2026-10-07。状态：已由 [独立复核](review-tangent-constraint.md) 核准。本文只研究指定三维临界自由最近邻 Ising 态的实际块方差规范极限；没有证明原题的全序列纯幂极限或非高斯性。

本批的主增量是：用穿点对角反射构造正 transfer 谱，推出每个协方差极限的离零核实际上属于 \(C^\infty\)；进一步证明该核非零时处处严格为正。结合已证尺度轨道，排除白噪声 tangent、全部协方差无接触、固定分离块在所有大尺度保持正相关，以及块方差在倍尺度处有统一严格增长，成为等价问题。这些等价条件尚未无条件证明。

最后另给两个范围清楚的结论：全部协方差唯一性若另证，Duminil-Copin--Panis 的定理将条件指数范围收紧到 \(\Delta\in[1/2,3/4]\)；已有混质量 Gaussian 例仍满足该文点态乘积下界的连续尺度类似式，并有真实白噪声 tangent，因此仅靠这些协方差不等式不能消去坏尺度。

## 1. 设定与已有输入

始终使用同一个无限临界自由态，记
\[
 G(z)=\mathbb E[\sigma_0\sigma_z],\qquad
 \chi_R=\sum_{\|z\|_\infty\le R}G(z),\qquad
 \Gamma_L^2=\operatorname{Var}\sum_{x\in Q_L}\sigma_x,
 \quad Q_L=\{0,\ldots,L-1\}^3,
\]
\[
 \Psi_L(f)=\Gamma_L^{-1}\sum_x\sigma_x f(x/L).
 \tag{1.1}
\]
从 [two-point-kernel.md](two-point-kernel.md)、[scale-orbit.md](scale-orbit.md) 使用下列已经独立复核的结论：

- \(\Gamma_L^2\asymp L^3\chi_L\)，且 \(\chi_R\le C(R/L)^2\chi_L\) 对 \(R\ge L\) 成立；
- 所有场极限组成非空紧集 \(\mathcal K\)，共同控制全部固定 Schwartz 混合矩；
- 每个场子序列 \(\Psi_{L_j}\Rightarrow P\) 唯一确定正位移协方差测度
  \[
  \mu_P=c_P\delta_0+k_P(z)\,dz,\qquad
  c_P\ge0,\quad k_P\ge0,\quad
  k_P\in C_{\rm loc}^{0,1}(\mathbb R^3\setminus\{0\}),
  \tag{1.2}
  \]
  并且 \(K_L(z/L)=L^6G(z)/\Gamma_L^2\) 的多线性插值沿同一子序列局部一致收敛于 \(k_P\)；
- 写 \(\theta(z)=\prod_{i=1}^3(1-|z_i|)_+\)，有
  \[
  c_P+\int\theta k_P=1,\qquad
  r_P(t)^2=t^3\left[c_P+\int\theta(z/t)k_P(z)\,dz\right],
  \tag{1.3}
  \]
  其中 \(r_P(t)=\lim_j\Gamma_{\lfloor tL_j\rfloor}/\Gamma_{L_j}\)，且 \(P\mapsto r_P(t)\) 连续；
- 纯接触协方差在此 Ising 极限类中恰给单位 Gaussian 白噪声 \(W\)；若某个 \(c_P>0\)，则其反向尺度轨道趋向 \(W\)，因而 \(W\in\mathcal K\)。

MMS 的来源是 [ADC v4, §5.1, Proposition 5.1](https://arxiv.org/html/1912.07973v4#S5.SS1)。该文明确列出坐标和对角反射平面；本稿对所需正谱另给完整构造，没有把轴向 transfer 算子直接搬到对角方向。

## 2. 对角反射的正谱

### 2.1 有限自由体积的反射正性

取
\[
 v=e_i+\varepsilon e_j,\qquad i\ne j,\quad\varepsilon\in\{-1,1\},
 \qquad B_a=\{x\in\mathbb Z^3:x\cdot v=a\}.
\]
这里 \(|v|^2=2\)。对整数 \(a\)，欧氏反射准确为
\[
 \vartheta_a x=x+(a-x\cdot v)v.
 \tag{2.1}
\]
它保持格点和最近邻边；例如 \(v=e_1+e_2\) 时，将前两坐标送到 \(a-x_2,a-x_1\)。法向平移 \(x\mapsto x+v\) 使水平 \(x\cdot v\) 增加二。公式中没有把这一步误记为增加一。

对一个关于 \(B_a\) 对称的有限自由体积，边只能使 \(x\cdot v\) 改变零或一，故 \(B_a\) 两个严格半侧之间没有直接边。给定 \(B_a\) 自旋后，两侧独立且互为反射。对支持在闭正半侧的任意实局部函数 \(F\)，
\[
 \mathbb E_\Lambda[F\,\vartheta_a F]
 =\mathbb E_\Lambda\!\left[
       \big(\mathbb E_\Lambda[F\mid\sigma_{B_a}]\big)^2
                         \right]\ge0.
 \tag{2.2}
\]
取关于该平面对称且穷尽格点的自由体积，将有限局部多项式的期望传递到临界自由态，即得无限态反射正性。这里仅传递有限个局部自旋矩，不交换增长的条件 sigma 代数。有限自由偶矩的 GKS 体积单调性保证该极限与既定自由态一致；奇矩因 spin-flip 对称为零。

坐标法向 \(v=e_i\) 所需的反射平面为 \(x_i=0\) 与 \(x_i=-1/2\)。前者也由给定平面自旋后的独立性证明。后者把跨平面边成对切开：逐边展开
\[
 e^{\beta\sigma_x\sigma_{\vartheta x}}
 =\cosh\beta\,[1+\tanh\beta\,\sigma_x\sigma_{\vartheta x}]
\]
后，每项为非负系数乘一个平方，故同样反射正。临界自由态的 passage 完全相同。

### 2.2 两个 Hankel 型与正收缩构造

固定上述法向之一，令 \(A=\sum_{y\in B_0}a_y\sigma_y\)，系数实且只有有限个非零。令 \(\tau_{nv}\) 表示平移，并定义
\[
 q_n=\mathbb E[A\,\tau_{nv}A],\qquad n=0,1,\ldots.
 \tag{2.3}
\]
平移不变性与普通 Cauchy--Schwarz 给 \(|q_n|\le q_0<\infty\)。

对 \(\sum_{i\ge0}b_i\tau_{iv}A\) 应用 \(B_0\) 反射正性，得到
\[
 \sum_{i,j}b_i b_j q_{i+j}\ge0.
 \tag{2.4}
\]
对角情形再用 \(B_{-1}\)：由于 \(A\) 支持 \(B_0\)，
\[
 \vartheta_{-1}\tau_{iv}A=\tau_{-(i+1)v}A.
\]
所以
\[
 \sum_{i,j}b_i b_j q_{i+j+1}\ge0.
 \tag{2.5}
\]
坐标情形改用 \(x_i=-1/2\)，给出同一个式子。两个反射都把 \(i\ge0\) 的有限观测量放在同一个闭半侧，因此适用条件成立。

下面从 (2.4)--(2.5) 自含构造所需谱。对实多项式令
\[
 \langle s^i,s^j\rangle=q_{i+j}.
\]
这是半内积。对任意多项式 \(p\)，数列
\[
 a_n=\|s^n p\|^2
\]
非负有界，因为 \(|q_m|\le q_0\)。Cauchy--Schwarz 给
\[
 a_{n+1}^2\le a_n a_{n+2}.
 \tag{2.6}
\]
若 \(a_0>0\) 且 \(a_1>a_0\)，这些比值的 log-convex 性会使 \(a_n\) 至少几何增长，矛盾。若 \(a_0=0\)，(2.6) 直接给 \(a_1=0\)。因此乘法 \(Tp=sp\) 对半范数收缩，保持零空间，且在商空间完备化上延拓成有界自伴收缩。(2.5) 还给 \(\langle p,Tp\rangle\ge0\)，故 \(0\le T\le I\)。

取常数多项式的谱测度即得
\[
 \boxed{\qquad
 q_n=\int_{[0,1]}s^n\,d\nu_A(s),\qquad
 \nu_A\ge0,\quad \nu_A([0,1])=q_0.
 \qquad}
 \tag{2.7}
\]
没有借用对角层转移矩阵的未证明公式，也不需要假定所有点态横向协方差本身是正测度的 Laplace 变换。

### 2.3 点态交叉协方差的全部法向差分

固定 \(y\in B_0\)，设
\[
 u_n=G(nv),\qquad w_n=u_n+G(nv+y).
\]
\(A=\sigma_0\) 给 \(u_n\) 的正谱。对 \(A=\sigma_0+\sigma_y\)，反射 \(B_0\) 及 \(G(z)=G(-z)\) 给
\[
 q_n=2G(nv)+G(nv+y)+G(nv-y)=2w_n.
\]
因而 \(w_n\) 也有正谱，含 \(y=0\) 时仍是同一个准确因子二。

此外
\[
 0\le G(nv+y)\le u_n,\qquad n\ge0.
 \tag{2.8}
\]
下界是 GKS。上界是相应反射半内积中的 Cauchy--Schwarz：对角情形用 \(B_{-n}\)，将 \(B_0\) 平面送到 \(B_0-nv\)；坐标情形用平面 \(x_i=-n/2\)。两个对角范数都等于 \(u_n\)。

令 \(\Delta_M b_n=b_{n+M}-b_n\)，其中 \(M\ge1\) 整数。若 \(b_n\) 具有正谱，则对 \(n\ge2\)、\(m\ge1\)，取 \(k=\lfloor n/2\rfloor\)，有
\[
 \begin{aligned}
 |\Delta_M^m b_n|
 &=\int s^n(1-s^M)^m\,d\nu(s)\\
 &\le m!\left(\frac{2M}{n}\right)^m b_k.
 \end{aligned}
 \tag{2.9}
\]
证明可令 \(s=e^{-a}\)：\(1-e^{-Ma}\le Ma\)，并用
\[
 \sup_{a\ge0}a^m e^{-(n-k)a}
 =\left(\frac{m}{e(n-k)}\right)^m
 \le \frac{m!}{(n-k)^m}.
\]
\(s=0\) 的原子在 \(n\ge2\) 时没有贡献。

将 (2.9) 应用于 \(w,u\)，再用 (2.8)，得到
\[
 \boxed{\quad
 |\Delta_{Mv}^m G(nv+y)|
 \le 3m!\left(\frac{2M}{n}\right)^m
                   G(\lfloor n/2\rfloor v),
 \qquad y\cdot v=0.
 \quad}
 \tag{2.10}
\]
这里 \(\Delta_{Mv}\) 是格点上沿 \(Mv\) 的前向差分。它控制所有阶，且适用于大步长 \(M\)，是后续物理尺度差商所需的形式。

MMS 再给，对充分大的 \(k\)，
\[
 G(kv)\le G(ke_i)\le C\chi_k/k^3
 \tag{2.11}
\]
（坐标法向的第一步为等号）。最后一个不等式通过在轴向距离固定比例以内的立方体平均得到，与 [two-point-kernel.md, (1.5)](two-point-kernel.md) 相同。

## 3. 每个离零二点核都是光滑函数

**定理 3.1。** 对每个 \(P\in\mathcal K\)，
\[
 \boxed{\qquad
 k_P\in C^\infty(\mathbb R^3\setminus\{0\}).
 \qquad}
 \tag{3.1}
\]
该结论不增加对子序列的选择，也不改变可能的 \(c_P\delta_0\)。

### 3.1 奇偶截面和连续差分的 passage

固定一个法向 \(v\)，以及一个相对紧开集 \(U\)，使 \(x\cdot v\ge a>0\) 对 \(x\in U\) 成立。对角情形先只在偶截面使用 (2.10)：任意 \(x\in U\) 可选格点 \(z_j\) 满足
\[
 z_j/L_j\longrightarrow x,\qquad z_j\cdot v\in2\mathbb Z,
\]
且舍入误差至多固定个格距。于是
\[
 z_j=n_jv+y_j,\qquad n_j=(z_j\cdot v)/2,\quad y_j\cdot v=0.
\]
\(n_j/L_j\) 有一个仅依赖 \(U,v\) 的正下界和有限上界。坐标法向没有奇偶限制，令 \(n_j=z_j\cdot v\)。

给定 \(h>0\)，取 \(M_j=\max(1,\lfloor hL_j\rfloor)\)。由 (2.10)，乘以 \(L_j^6/\Gamma_{L_j}^2\)，并使用 (2.11)、\(\Gamma_L^2\asymp L^3\chi_L\) 和 sliding 上界，得到
\[
 \left|\frac{L_j^6}{\Gamma_{L_j}^2}
          \Delta_{M_jv}^mG(z_j)\right|
 \le A_U\,m!\left(B_U\,\frac{M_j}{L_j}\right)^m.
 \tag{3.2}
\]
常数与 \(j,m,h\) 无关；\(A_U,B_U\) 依赖 \(U,v\)。可以取一个稍大的紧集来同时容纳每次有限个差分点。

已有局部一致收敛保证，(3.2) 左侧沿指定场子序列收敛到 \(|\Delta_{hv}^m k_P(x)|\)。偶截面在连续极限中是稠密的，舍入误差由局部一致收敛消除；没有声称奇截面本身具有同一正谱。因此
\[
 |\Delta_{hv}^m k_P(x)|\le A_Um!(B_Uh)^m.
 \tag{3.3}
\]
将差分除以 \(h^m\)，对紧支撑平滑测试积分，再令 \(h\downarrow0\)。离散分部求和给分布导数 \(D_v^m k_P\)，而右侧给 \(L^\infty\) 范数界：
\[
 \|D_v^m k_P\|_{L^\infty(U)}
 \le A_Um!B_U^m,\qquad m\ge1.
 \tag{3.4}
\]
这是弱导数意义；下一步才推出全部经典偏导数。

### 3.2 三个自适应法向和混合导数

固定 \(x_0\ne0\)。利用坐标置换及符号反射，可设
\[
 x_{0,1}=\|x_0\|_\infty=r>0.
\]
取 \(s_i\in\{-1,1\}\) 使 \(s_ix_{0,i}=|x_{0,i}|\)，零坐标任选符号，并令
\[
 v_1=e_1,\qquad v_2=e_1+s_2e_2,\qquad
 v_3=e_1+s_3e_3.
 \tag{3.5}
\]
三向量线性独立，且 \(x_0\cdot v_i\ge r\)。故在 \(x_0\) 的一个固定小邻域中，三个法向投影均有正下界，(3.4) 对三方向的每个阶数同时成立。这个选择不要求全旋转不变性。

给出从纯方向导数到全部光滑性的直接傅里叶论证，避免把它当成未经解释的混合导数假设。以三列 \(v_i\) 作线性坐标变换，令 \(F(y)=k_P(x_0+\sum_i y_iv_i)\)。在一个小开盒中，所有纯导数 \(\partial_i^mF\) 都属于 \(L^\infty\)。取紧支撑平滑截断 \(\zeta\)，在更小盒上等于一。Leibniz 公式给
\[
 \partial_i^m(\zeta F)
 =\sum_{\ell=0}^m {m\choose\ell}
       (\partial_i^\ell\zeta)(\partial_i^{m-\ell}F)
 \in L^2.
\]
于是 Plancherel 以及
\[
 (1+|\xi|^2)^m\le C_m\left(1+\sum_i|\xi_i|^{2m}\right)
\]
表明 \(\zeta F\in H^m\)，对每个 \(m\) 都成立。对任意给定导数阶 \(q\)，再取 \(m>q+3/2\)，加权 Cauchy--Schwarz 使 \(|\xi|^q\widehat{\zeta F}\) 可积，傅里叶反演给所有 \(q\) 阶连续偏导数。因 \(q\) 任意，(3.1) 成立。∎

本论证只主张光滑性。没有把纯方向的阶乘界直接当成未经核准的全混合实解析估计，也没有由此推出高阶 Schwinger 核的全部分离点光滑性。

## 4. 非白噪声的二点核处处为正

**定理 4.1（二点二择一）。** 每个 \(P\in\mathcal K\) 满足恰好一个情形：

1. \(k_P\equiv0\)，此时 \(P=W\) 是单位 Gaussian 白噪声；
2. \(k_P(x)>0\) 对每个 \(x\ne0\) 成立。

**证明。** 令 \(u(t)=k_P(te_1)\)，\(t>0\)。轴向正谱、非负性和已有局部一致收敛给 \(u\) 非负且不增。正谱的 Cauchy--Schwarz 还给连续 log-convex 不等式
\[
 u((s+t)/2)^2\le u(s)u(t),\qquad s,t>0.
 \tag{4.1}
\]
准确 passage 可先将两个整数轴向指标舍入到相同奇偶，使其中点为整数，再用局部一致收敛。所有舍入误差都是 \(O(L_j^{-1})\)。

若 \(u(t_0)=0\)，单调性先给 \(u=0\) 于 \([t_0,\infty)\)。对 \(t_0/2<a<t_0\)，在 (4.1) 取端点 \(2a-t_0>0,t_0\)，得 \(u(a)=0\)。反复将起点减半，即得 \(u\equiv0\) 于 \((0,\infty)\)。

MMS (5.3) 沿格点近似传递成
\[
 u(\|x\|_\infty)\ge k_P(x)\ge u(\|x\|_1),
 \qquad x\ne0.
 \tag{4.2}
\]
如果某个 \(k_P(x_0)=0\)，右不等式给 \(u(\|x_0\|_1)=0\)，于是 \(u\equiv0\)，左不等式给 \(k_P\equiv0\)。纯接触的 Gaussian 识别已在 [two-point-kernel.md, §5](two-point-kernel.md) 证明。反过来，若核不恒为零，上述论证排除任何离零零点。∎

这里的严格正性没有给不同 \(P\) 之间的统一下界，也没有排除 \(W\in\mathcal K\)。它与 [block-correlation.md](block-correlation.md) 在共同正则尺度上的定量正相关结论不同：后者无条件产生一些非白噪声极限；本节描述全部既有极限的二点形状。

## 5. 白噪声排除与全尺度增长的等价条件

以下均针对同一个实际临界模型，且均仍是待证条件。固定任意一对非零、非负 \(f,g\in C_c^\infty(\mathbb R^3)\)，其支持不交并有正距离。

**定理 5.1。** 下列条件等价：

- (A) \(W\notin\mathcal K\)。
- (B) 每个 \(P\in\mathcal K\) 都有 \(c_P=0\)。
- (C) 对至少一对上述固定分离探针，
  \[
  \liminf_{L\to\infty}\mathbb E[\Psi_L(f)\Psi_L(g)]>0.
  \tag{5.1}
  \]
- (D) 对每一对上述固定分离探针，(5.1) 都成立，常数可依赖探针。
- (E) 存在固定 \(b>1\)，使
  \[
  \liminf_{L\to\infty}
      \frac{\Gamma_{\lfloor bL\rfloor}^2}{b^3\Gamma_L^2}>1.
  \tag{5.2}
  \]
- (F) 对每个固定 \(b>1\)，(5.2) 都成立。
- (G) 亚宏观易感率质量一致消失：
  \[
  \lim_{\epsilon\downarrow0}\limsup_{L\to\infty}
       \frac{\chi_{\lfloor\epsilon L\rfloor}}{\chi_L}=0.
  \tag{5.3}
  \]

**证明。**

(A) 与 (B) 等价：若某个 \(c_P>0\)，已有反向尺度轨道定理使 \(W\in\mathcal K\)；反向显然，因为 \(c_W=1\)。

若 (A) 成立，定理 4.1 使每个 \(P\in\mathcal K\) 的 \(k_P\) 处处正，故该 \(f,g\) 的协方差严格为正。固定探针协方差在 \(\mathcal K\) 上连续，因为共同高矩界使场律弱收敛可传递二阶矩。紧性于是给严格正的最小值。任何令实际协方差趋近其 liminf 的尺度序列都有场子序列，故 (D) 成立。(D) 蕴涵 (C)。(C) 则排除白噪声子序列，因为不交支持在 \(W\) 中的协方差是零。

对固定 \(b>1\)，(1.3) 给
\[
 \frac{r_P(b)^2}{b^3}-1
 =\int[\theta(z/b)-\theta(z)]\,k_P(z)\,dz.
 \tag{5.4}
\]
方括号非负。如果 \(P\ne W\)，定理 4.1 使被积式在一个开集严格为正，故右侧大于零。\(P\mapsto r_P(b)\) 的连续性与 \(\mathcal K\) 紧性给统一严格正下界，再由准确尺度轨道 passage 得 (F)。(F) 蕴涵 (E)。若 (E) 成立而 \(W\in\mathcal K\)，沿该白噪声场子序列准确比值趋于 \(b^3\)，矛盾。

最后，位移测度满足
\[
 \mu_L([-\epsilon,\epsilon]^3)
 =\frac{L^3\chi_L}{\Gamma_L^2}
    \frac{\chi_{\lfloor\epsilon L\rfloor}}{\chi_L},
 \qquad
 1\le\frac{L^3\chi_L}{\Gamma_L^2}\le64.
 \tag{5.5}
\]
若 (B) 成立但 (G) 失败，可选 \(L_j\to\infty,\epsilon_j\downarrow0\)，使左侧至少为某个固定 \(\delta>0\)，再抽场极限 \(P\)。对任意固定 \(R>0\)，充分大 \(j\) 有 \(\epsilon_j<R\)，且 \(\mu_{L_j}\) 在该固定立方体的质量趋于 \(\mu_P([-R,R]^3)\)：边界离零且极限在那里有密度，故是连续集。因此该质量至少 \(\delta\)。令 \(R\downarrow0\) 得 \(c_P\ge\delta\)，矛盾。反之，(G) 与相同固定半径 passage 直接使每个 \(c_P=0\)。∎

**定量后果。** 若这些条件另获证明，取 (F) 中 \(b=2\)，可选 \(\delta>0,L_0\) 使
\[
 \Gamma_{2L}^2\ge 8(1+\delta)\Gamma_L^2,\qquad L\ge L_0.
 \tag{5.6}
\]
令 \(\eta=\log_2(1+\delta)>0\)。对 \(N\ge M\ge L_0\)，迭代整数倍二并用箱包含，得到
\[
 \frac{\Gamma_N^2}{\Gamma_M^2}
 \ge 2^{-(3+\eta)}(N/M)^{3+\eta}.
\]
与 \(\Gamma_L^2\asymp L^3\chi_L\) 合并，
\[
 \boxed{\qquad
 \frac{\chi_M}{\chi_N}\le C(M/N)^\eta,
 \qquad N\ge M\ge L_0.
 \qquad}
 \tag{5.7}
\]
这把无接触条件转成一个真实全比例增长输入；它没有被原有绝对幂界证明。尤其共同正则尺度中的正相关不等于 (C)，因为 (C) 的 liminf 包括所有大尺度。

## 6. 协方差唯一性下的条件指数加强

**命题 6.1。** 如果全部 \(P\in\mathcal K\) 的协方差相同，则在 [scale-orbit.md, §5.2](scale-orbit.md) 的记号中
\[
 \boxed{\qquad
 h\in[9/4,5/2],\qquad
 \Delta=3-h\in[1/2,3/4].
 \qquad}
 \tag{6.1}
\]
该命题不证明唯一性、严格端点或纯幂幅度收敛。

**证明。** 已有轨道定理在这个明确前提下给 \(\Gamma_L\) 正规变化，指数 \(h\in[2,5/2]\)，共同协方差齐次。由接触变换与 \(h>3/2\)，共同 \(c_P=0\)。箱规范使 \(k\not\equiv0\)，所以定理 4.1 给 \(k(e_1)>0\)。

每个场子序列的局部一致协方差核极限都是这个相同的 \(k\)。协方差紧性遂给整个整数序列
\[
 \frac{n^6}{\Gamma_n^2}G(ne_1)\longrightarrow k(e_1)>0.
 \tag{6.2}
\]
正规变化以及箱规范的单调性给 \(\Gamma_n=n^{h+o(1)}\)：也可直接把固定倍二的比值极限沿 dyadic 链累加，再用相邻 dyadic 箱包含控制中间整数。因此
\[
 G(ne_1)=n^{2h-6+o(1)}
        =n^{-(1+\eta)+o(1)},\qquad \eta=5-2h.
 \tag{6.3}
\]
更明确地，令整数 \(n=\|x\|_\infty\)。MMS 给 \(G(3ne_1)\le G(x)\le G(ne_1)\)，所以 (6.3) 将同一个对数指数传递到所有 \(\|x\|_\infty\to\infty\) 的格点方向，而不只沿坐标轴。在此处才确认临界二点指数实际存在，满足下述定理的完整前提。于是可应用
[Duminil-Copin--Panis v2, Theorem 1.5](https://arxiv.org/html/2404.05700v2#S1.SS2)：在 \(d=3\)，存在的 \(\eta\) 满足 \(\eta\le1/2\)。故 \(h\ge9/4\)，与已有上界 \(h\le5/2\) 合并即得 (6.1)。∎

这没有把 Duminil-Copin--Panis 的条件指数结论重述成无条件 \(G(x)\gtrsim |x|^{-3/2}\)。正规变化中可能存在的慢变化振幅仍然保留。

## 7. 为什么点态乘积下界仍不能单独排除白噪声尺度

本节是其他模型的明确反例，不是针对题面 Ising 态的否定。

取 [block-correlation.md, §6](block-correlation.md) 中已经构造并核准的混质量 Gaussian 场：
\[
 C(x)=\frac1{4\pi|x|}\sum_{j\ge1}a_j e^{-|x|/R_j},
 \qquad R_{j+1}=R_j^2,\quad R_1>16,\quad
 a_j=R_j^{-1/3}.
 \tag{7.1}
\]
该例平移、旋转、反射正，协方差正且离零光滑；Gaussian GHS/Lebowitz 累积量不等式取等号。其 \(\chi(R)/R^2\) 不增，并有 \(\chi(R)\ge cR^{10/7}\)。

### 7.1 Duminil-Copin--Panis 点态乘积的连续尺度类似式

该文 [Theorem 1.3](https://arxiv.org/html/2404.05700v2#S1.SS1) 在三维给实际格点的
\[
 G(ne_1)\left[\chi_{4n}
       +n\sum_{0\le k\le4n}(k+2)G(ke_1)\right]\ge c.
 \tag{7.2}
\]
它由更强的反射 current 式推出。这里只检查 (7.2) 的连续尺度乘积结构，不声称 (7.1) 满足该原始 current 式。

令
\[
 J(R)=\int_1^{4R}(s+2)C(se_1)\,ds.
\]
积分从一开始，避免把连续 Green 核的原点奇性当作格点自相关。对 \(R_j\le R\le R_j^2\)，第 \(j+1\) 项给
\[
 C(Re_1)\ge cR_j^{-2/3}/R.
\]
而在 \(s\in[R_j/2,R_j]\) 只保留第 \(j\) 项，给
\[
 J(R)\ge c a_j R_j=cR_j^{2/3}.
\]
因此
\[
 \boxed{\qquad
 C(Re_1)\,[\chi(4R)+R J(R)]\ge c
 \qquad(R\ge R_1).
 \qquad}
 \tag{7.3}
\]
这里准确抵消的是 \(a_ja_{j+1}R_j=1\)。所以连同正谱、离零光滑性与强绝对易感率增长，单独增加这种乘积下界仍不自动产生 §5 的全尺度严格增长。

### 7.2 该例确有白噪声 tangent

此处给比原稿跨块去相关更完整的 Gaussian 极限核算。连续箱规范记为
\[
 \widetilde\Gamma_L^2
 =\iint_{Q_L\times Q_L} C(x-y)\,dx\,dy,\qquad
 \widetilde\Psi_L(f)
 =\widetilde\Gamma_L^{-1}\Phi(f(\cdot/L)).
\]
取 \(L_j=R_j^{13/12}\)，并记
\[
 T_j=\sum_{s\le j}a_sR_s^2\sim R_j^{5/3}.
\]
每一质量项 \(a_s e^{-|z|/R_s}/(4\pi|z|)\) 的全空间积分准确为 \(a_sR_s^2\)。前 \(j\) 项的第一绝对矩是常数倍 \(\sum_{s\le j}a_sR_s^3\)，因而除以 \(L_jT_j\) 后为 \(O(R_j/L_j)\to0\)。其归一化位移质量在尺度 \(L_j\) 下集中到原点。

后续项在每个固定物理位移盒内的总质量至多
\[
 C_A L_j^2\sum_{s\ge j+1}a_s
 \le C_A L_j^2R_j^{-2/3}
 =O(T_jR_j^{-1/6}).
 \tag{7.4}
\]
由于 \(0\le\theta\le1\)、\(\theta(0)=1\) 且 Lipschitz，
\[
 \widetilde\Gamma_{L_j}^2/L_j^3
 =\int \theta(z/L_j)C(z)\,dz
 =T_j(1+o(1)).
 \tag{7.5}
\]
于是规范位移协方差测度在每个紧集上趋于 \(\delta_0\)。

Schwartz 尾部同样受控。对前 \(j\) 项，全部归一化质量有界；对后续项，在物理半径 \(A\) 的质量由 (7.4) 控制为 \(C(1+A)^2\)，与 \(j\) 无关。该共同多项式增长将紧支撑协方差极限延拓到所有 Schwartz 测试。

这些场本来就是 Gaussian，故协方差收敛给全部有限维场评价和全部固定混合矩收敛。场紧性可按 [variance-field.md](variance-field.md) 的正协方差箱分割与 Hermite 方法取得：连续箱也有同样的 \(L^2\) 三角估计，Gaussian 高矩则由协方差界给出。因此
\[
 \widetilde\Psi_{L_j}\Rightarrow W
\]
作为随机 tempered distribution 成立。这个明确的白噪声 tangent 与该例另一些尺度上的非接触 covariance 完全相容。

该模型是混合质量的 Gaussian 场，单场有效协方差不是题面的一个最近邻 Ising Gibbs 相互作用。它只界定抽象协方差方法的能力，没有排除利用真实自旋约束、原始反射 current 式或偶通道四点几何继续突破。

## 8. 接续入口与失败边界

实际模型的新增无条件结论是 (3.1) 的全部离零二点光滑性，以及定理 4.1 的严格正性二择一。原有可能接触项、场子序列选择和尺度 cocycle 继续保留。

定理 5.1 将一个具体而尚未解决的临界输入定位为
\[
 \liminf_{L\to\infty}
      \frac{\Gamma_{2L}^2}{8\Gamma_L^2}>1.
\]
若能获得它，无接触与所有固定分离块的全尺度正协方差将同时解决，并有 (5.7) 的定量亚宏观质量抑制。已有共同正则尺度下界、绝对 \(\chi_L\) 幂增长、正谱和连续乘积式 (7.3) 都尚未给出它。

本稿没有以 Gaussian 二点形状代替真实 Ising 非高斯证明；也没有由 \(C^\infty\) 二点核推出全旋转、全部高点光滑性、Ward 恒等式或 Möbius 协变。条件指数加强 (6.1) 仍依赖全协方差唯一性，纯幂有限正幅度仍须单独控制。

## 来源与复核接口

- [ADC, arXiv:1912.07973v4, §5.1](https://arxiv.org/html/1912.07973v4#S5.SS1)：实际最近邻的坐标/对角反射及 MMS (5.3)--(5.4)。本稿 §2 另证对角正谱和准确平移单位；§3 使用已核准的 \(d>2\) sliding bound。
- [Duminil-Copin--Panis, arXiv:2404.05700v2](https://arxiv.org/html/2404.05700v2)：Theorem 1.3 的点态乘积式、Theorem 1.5 的指数存在前提，均直接核对原文；没有使用高维结论替代三维输入。
- [two-point-kernel.md](two-point-kernel.md)、[scale-orbit.md](scale-orbit.md)、[block-correlation.md](block-correlation.md)：沿既有场子序列的协方差识别、正接触轨道、共同正则尺度及 Gaussian 比较例。
- 关键独立复核应检查：对角 \(B_{-1}\) 的 shifted Hankel 指标；有界 log-convex 数列推出收缩的方向；正二次谱的因子二；偶截面到物理差分的极限次序；三个法向的局部同时可用性；定理 5.1 使用的是完整场极限集合的紧性而不是单条尺度轨道。
- [独立复核记录](review-tangent-constraint.md) 已逐项重建以上关键环节，并另核准 §6 的 MMS 全空间指数 passage 与 §7 的 Gaussian 白噪声 tangent；审查结论及剩余范围均在该记录中保存。
