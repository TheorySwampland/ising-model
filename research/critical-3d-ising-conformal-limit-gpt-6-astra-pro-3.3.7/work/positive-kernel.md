# Gaussian 正条件核的刚性与实际有限磁源试验

Ising **3.3.7**，batch **013**，2026-10-12 UTC。作者：positive_kernel013。**作者冻结 v1；待非贡献者完整独审。完整原题 OPEN。**

## 1. 结论、贡献归属与适用范围

在上一批 RO 的同一 H2＋Gaussian bulk 分支 G 下，完整微观平面上有限个固定离面源的实际 likelihood，确实有比二阶 Gram 更强的必要极限：
\[
 \bigl(\Lambda_{a,u}\bigr)_{u\in K}
 \ \Longrightarrow\
 \bigl(e^{u^{\mathsf T}G-\frac12u^{\mathsf T}C^{\rm ref}u}\bigr)_{u\in K},
 \qquad G\sim N(0,C^{\rm ref}).
 \tag{PK1}
\]
这里 \(K\) 是任意固定有限参数立方体；收敛在每个固定 \(C^k(K)\) 拓扑中成立，并沿**全部实数** \(a\downarrow0\)。还可在原概率空间证明
\[
 E_\pi\sup_{u\in K}
 \left|\Lambda_{a,u}
 -e^{u^{\mathsf T}m_a-\frac12u^{\mathsf T}C^{\rm ref}u}\right|^p
 \longrightarrow0,\qquad
 m_a=E_\mu[\mathbf U_a\mid\mathcal B],
 \tag{PK2}
\]
对每个有限 \(p\ge1\) 成立。因而这个**实际非线性条件均值向量**对该固定有限源族渐近充分；相应紧参数试验与 Gaussian shift 试验的双向 Markov 总变差缺陷趋零。

这不由二阶 Gram 的 Hilbert 因子分解单独推出。关键额外结构是：真实 likelihood 来自同一个随机**概率测度**的条件矩母函数。概率正性使每个条件差分律具有非负 Fourier 变换，足以触发 Hardy 临界刚性。

**外部定理归属。** 本方向最初检验正核非唯一反例；实际检索发现 Zheng–Zhou 的原始预印本 [ZZ, arXiv:2606.25976v1] 已证明“一对 Gaussian 的无限交换列必整体 Gaussian”，并给有限维向量扩展。本稿不把该一般刚性算作本 unit 新发现。§3–4 按全文读过的原证明，以随机条件测度的形式重建它；§5–8 的网格随机核紧性、指数目标过程传递、实际 Ising 有限磁源的充分统计量和紧参数试验转移由本作者完成。主稿初版完成后，root 提出“能否同时识别与固定 smooth trace 的联合极限”这一范围问题，未提供推导；作者随后完整补读 BS／LS 作者稿与 review，并独立形成 §9 的联合特征函数证明。这个提问来源明确保留，独审资格由协调者按整个实际贡献范围另行安排。证明中不加入条件无限可分性、四页 Gaussianity 或未知平面观察代数的收敛假设。

PK1–PK2 仍是 **H2＋G 的条件必要结论**。没有证明 H2、没有排除 G，没有把原非 Gaussian 共形极限目标缩成有限源命题。也没有认定整个原平面自旋空间或所有可能扰动组成一个 Gaussian 试验。

## 2. 原模型和真正已具备的输入

始终使用题面指定的三维最近邻、单位耦合、临界、零外场、无限体积自由态
\[
 \mu=\mu_{\beta_c}^{\rm f},\qquad
 \Phi_a(f)=ca^{3-\Delta}\sum_{x\in\mathbb Z^3}f(ax)\sigma_x,
 \quad c>0,\quad \tfrac12<\Delta<1.
 \tag{PK3}
\]
固定 \(c,\Delta\)，不加入慢变修正。H2 是对所有实紧支撑光滑 \(f,g\) 的
\[
 E\Phi_a(f)\Phi_a(g)\longrightarrow
 Q(f,g)=\iint f(x)g(y)|x-y|^{-2\Delta}\,dx\,dy
 \tag{PK4}
\]
沿全部实网格成立。G 另假定所有固定有限 Schwartz bulk 向量沿全部实网格有 centered Gaussian 法则极限，协方差为 \(Q\)。这两个前提在原模型中仍未证明。

固定任意有限个实测试
\[
 f_1,\ldots,f_r\in C_c^\infty(\{t>0\}\times\mathbb R^2),
 \qquad \mathbf U_a=(\Phi_a(f_1),\ldots,\Phi_a(f_r)).
\]
联合支撑与平面有严格正距离。本稿不需要源的线性独立性，因而允许后续矩阵退化。令 \(\theta(t,z)=(-t,z)\)，
\[
 V_{ij}=Q(f_i,f_j),\qquad C_{ij}=C^{\rm ref}_{ij}=Q(f_i,\theta f_j).
 \tag{PK5}
\]
这里的 \(C\) 此后专指反射协方差，不是 RO18 中的有限 trace 协方差矩阵。

令 \(\mathcal B=\sigma(\sigma_{(0,z)}:z\in\mathbb Z^2)\)，\(\pi\) 为其在标准 Borel 空间 \(E=\{-1,1\}^{\mathbb Z^2}\) 上的法则。真实有限源 tilt 及平面 likelihood 为
\[
 Z_a(u)=E_\mu e^{u^{\mathsf T}\mathbf U_a},\qquad
 \frac{d\mu_{a,u}}{d\mu}=\frac{e^{u^{\mathsf T}\mathbf U_a}}{Z_a(u)},
 \qquad
 \Lambda_{a,u}=\frac{E_\mu[e^{u^{\mathsf T}\mathbf U_a}\mid\mathcal B]}{Z_a(u)}.
 \tag{PK6}
\]
源仅改变严格上半空间有限格点的外场。完整平面基准法 \(\pi\) 不随 \(a\) 变化。

采用并完整核对过原证明及 review 的 RO 输入是：

1. **实际条件乘积。** IF1–IF3 及 LS-review §9 支付原无限态两侧在完整平面条件下的反射条件 iid。每个固定 \(a\) 的源有有限支撑，故可先在原态使用此定理，再取网格极限。
2. **任意强度的指数包络。** RO10–RO12 对绝对源包络作配对矩控制。在 \(|x|_1=\sum_j|x_j|\) 记号下，它们给每个 \(b<\infty\)
   \[
    \sup_{0<a\le a_0}E_\mu e^{b|\mathbf U_a|_1}<\infty.
    \tag{PK7}
   \]
   例如取 RO 的 \(g\ge\sum_j|f_j|\) 与 \(V_g\)，则
   \[
    E e^{b|\mathbf U_a|_1}
    \le\sum_{\varepsilon\in\{\pm1\}^r}
       E e^{b\varepsilon^{\mathsf T}\mathbf U_a}
    \le 2^r e^{b^2rV_g/2}.
   \]
   始终使用绝对包络方差；没有把 signed 源自身方差误放进正源专用界。
3. **真实两页 bulk 极限。** G 给
   \[
    (\mathbf U_a,\theta\mathbf U_a)
    \Longrightarrow
    N\!\left(0,
      \begin{pmatrix}V&C\\ C&V\end{pmatrix}\right).
    \tag{PK8}
   \]
   反射后的全部测试仍是固定 Schwartz 测试。

RO14 已由这些输入证明 \(E_\pi\Lambda_{a,u}\Lambda_{a,v}\to e^{u^{\mathsf T}Cv}\)。本稿采用更底层、且同样已具备的随机概率核：
\[
 \mathsf M_a(\tau)=\mathcal L_\mu(\mathbf U_a\mid\mathcal B)(\tau)
       \in\mathcal P(\mathbb R^r).
 \tag{PK9}
\]
采用常规弱拓扑赋予 \(\mathcal P(\mathbb R^r)\) Polish 结构。有限网格下 \(\mathbf U_a\) 有界；可选一个共同版本，使 \(\mathsf M_a(e^{u^{\mathsf T}x})\) 对所有 \(u\) 同时是其整矩母函数。准确地，
\[
 E_\pi\mathsf M_a=\mathcal L_\mu(\mathbf U_a),\qquad
 E_\pi[\mathsf M_a\otimes\mathsf M_a]
   =\mathcal L_\mu(\mathbf U_a,\theta\mathbf U_a).
 \tag{PK10}
\]
第二式是概率测度的等式，先对有界乘积测试使用实际条件乘积，再由单调类推广。它比任意抽象 likelihood 的二阶数值 Gram 多保留了正条件分布结构。

## 3. Hardy 输入及正差分测度的刚性

使用 Fourier 约定 \(\widehat\nu(t)=\int e^{itx}\nu(dx)\)，并写 \(\gamma_s=N(0,s)\)。

**经典分析输入 H（Hardy）。** 若 \(s>0\)，可积函数 \(h\) 满足
\[
 |h(x)|\le A e^{-x^2/(2s)},\qquad
 |\widehat h(t)|\le B e^{-st^2/2}
 \tag{PK11}
\]
则
\(h(x)=\kappa e^{-x^2/(2s)}\) 几乎处处。此为 Hardy 1933 Theorem 2 的匹配 Gaussian 临界情形；[ZZ, Theorem 2.1、Remark 2.2] 给本 Fourier 约定下的原文陈述。

**经典概率输入 C（Cramér）。** 若两个独立实随机变量的和是 Gaussian，则两者都 Gaussian，允许退化 Gaussian。这里实际只用“独立同分布 \(X,X'\) 的差 Gaussian，则其共同法 Gaussian”这一特例。[ZZ, Proposition 3.3] 明确调用 Cramér 1936 原定理。

本稿完整重建以下对 H、C 的调用和全部随机核推导；不把这两项经典定理的长证明冒称为本批新证。实际原始来源读取层次见 §13。

**引理 PK-A（正性与正 Fourier 的临界交会；归属 ZZ）。** 若有限正 Borel 测度 \(\nu\) 满足
\[
 0\le\nu\le\gamma_s,\qquad
 0\le\widehat\nu(t)\le e^{-st^2/2}\quad(t\in\mathbb R),\qquad s>0,
 \tag{PK12}
\]
则 \(\nu=\nu(\mathbb R)\gamma_s\)。

**证明。** 实空间支配使 \(\nu(dx)=h(x)dx\)，可选 \(0\le h(x)\le (2\pi s)^{-1/2}e^{-x^2/(2s)}\) 的版本。第二个条件给其 Fourier 变换的匹配界。H 迫使 \(h\) 是同一 Gaussian 的常数倍；积分识别常数。没有使用仅对一般正测度成立的虚假 Fourier 点序。这里 Fourier 点序是单独的假设。 \(\square\)

**引理 PK-B（随机条件差分律确定；归属 ZZ）。** 设 \(\mathsf M\) 为随机概率测度，\(\widetilde{\mathsf M}(A)=\mathsf M(-A)\)。若
\[
 E[\mathsf M*\widetilde{\mathsf M}]=\gamma_s,\qquad s\ge0,
 \tag{PK13}
\]
则 \(\mathsf M*\widetilde{\mathsf M}=\gamma_s\) 几乎处处。

**证明。** 若 \(s=0\)，右侧在 \(\mathbb R\setminus\{0\}\) 的质量为零；左侧是非负随机质量的期望，故该质量几乎处处为零，结论成立。

设 \(s>0\)。对任意 \(A\in\sigma(\mathsf M)\)，定义事件局部化的有限测度
\[
 \nu_A(D)=E[\mathbf1_A(\mathsf M*\widetilde{\mathsf M})(D)].
 \tag{PK14}
\]
概率正性直接给 \(0\le\nu_A\le\gamma_s\)。关键的第二个正性为
\[
 \widehat{\nu_A}(t)
 =E[\mathbf1_A|\widehat{\mathsf M}(t)|^2]
 \in[0,E|\widehat{\mathsf M}(t)|^2]
 =[0,e^{-st^2/2}].
 \tag{PK15}
\]
因此 PK-A 给 \(\nu_A=P(A)\gamma_s\)。固定一个 Borel 集 \(D\) 后，对所有 \(A\in\sigma(\mathsf M)\) 的该等式意味着
\((\mathsf M*\widetilde{\mathsf M})(D)=\gamma_s(D)\) 几乎处处。最后只对有理端点半直线这个可数测度决定族取零集的并，即得同一个满概率集上的测度等式。 \(\square\)

这一步只需要**两页差分**的 Gaussian 法律，不需要已有三页或四页 Gaussian 法律。其力量来自随机条件测度的真实正性，不来自一个形式上的正半定 Gram 矩阵。

## 4. Gaussian 条件概率核的唯一分解

**定理 PK-C（ZZ 刚性的条件核形式）。** 设随机概率测度 \(\mathsf M\in\mathcal P(\mathbb R^r)\) 满足
\[
 E[\mathsf M\otimes\mathsf M]
 =N\!\left(0,\begin{pmatrix}V&C\\C&V\end{pmatrix}\right).
 \tag{PK16}
\]
则 \(0\preceq C\preceq V\)，并且
\[
 \mathsf M=N(G,V-C)\quad\text{几乎处处},\qquad G\sim N(0,C).
 \tag{PK17}
\]
\(G\) 就是 \(\mathsf M\) 的条件均值 \(\int x\,\mathsf M(dx)\)；退化矩阵也允许。

**证明。**

**第一步：矩和矩阵序。** PK16 的一个边缘给 \(E\mathsf M=N(0,V)\)，因此
\(E\int|x|^2\mathsf M(dx)<\infty\)。令 \(G=\int x\mathsf M(dx)\)，则 Jensen 保证 \(G\in L^2\)。对条件 iid 两页 \(X,X'\) 有
\[
 \operatorname{Cov}(X,X')=\operatorname{Cov}(G)=C,\qquad
 V-C=E\operatorname{Cov}(X\mid\mathsf M)\succeq0.
 \tag{PK18}
\]
从而 \(C\succeq0\)。也可直接对 PK16 的 \(xy^{\mathsf T}\) 积分得到同式。

**第二步：每个实投影。** 固定 \(q\in\mathbb R^r\)，令 \(\mathsf M_q\) 为 \(x\mapsto q^{\mathsf T}x\) 的推前。Gaussian 两页差分给
\[
 E[\mathsf M_q*\widetilde{\mathsf M_q}]
 =N(0,\,2q^{\mathsf T}(V-C)q).
\]
PK-B 使这个差分律几乎处处确定。固定这样的条件测度，采样两个独立同法变量，输入 C 迫使该条件测度是 Gaussian；它的均值、方差分别是
\[
 q^{\mathsf T}G,\qquad q^{\mathsf T}(V-C)q.
 \tag{PK19}
\]
方差为零时也可直接由条件差几乎处处为零推出条件测度为点质量，无需除以这个方差。

**第三步：共同零集和向量 law。** 对可数稠密集 \(q\in\mathbb Q^r\) 同时采用 PK19。满概率集上，
\[
 \widehat{\mathsf M}(q)
 =e^{iq^{\mathsf T}G-\frac12q^{\mathsf T}(V-C)q}.
\]
特征函数两侧对 \(q\) 连续，故等式延至所有 \(\mathbb R^r\)。特征函数唯一性给 \(\mathsf M=N(G,V-C)\)。

**第四步：随机均值。** 再对 \(\mathsf M\) 平均，
\[
 e^{-\frac12q^{\mathsf T}Vq}
 =E e^{iq^{\mathsf T}G-\frac12q^{\mathsf T}(V-C)q}.
\]
Gaussian 因子严格为正，可除去；得 \(Ee^{iq^{\mathsf T}G}=e^{-\frac12q^{\mathsf T}Cq}\)，即 \(G\sim N(0,C)\)。 \(\square\)

**与抽象 likelihood 约束的准确对应。** 若在一个基准概率空间上，正归一化族 \(\Lambda_u\) 有一个共同概率核表示
\[
 e^{\frac12u^{\mathsf T}Vu}\Lambda_u
       =\int e^{u^{\mathsf T}x}\mathsf M(dx)
 \quad\text{对所有 }u\in\mathbb R^r,
 \qquad E\Lambda_u=1,
 \tag{PK20}
\]
且 \(E\Lambda_u\Lambda_v=e^{u^{\mathsf T}Cv}\)，则非负 Tonelli 及矩母函数唯一性给 PK16，进而
\[
 \Lambda_u=e^{u^{\mathsf T}G-\frac12u^{\mathsf T}Cu}
 \quad\text{对所有 }u\text{ 同时成立，几乎处处}.
 \tag{PK21}
\]
同时版本由核的矩母函数表示和可数稠密参数集上的有限性获得。没有把“正、归一化、解析”三个口头条件自动等同于 PK20：PK20 包含所有多参数条件矩阵正性及一个真正概率 law 的存在。原 Ising 在每个网格通过 PK9 真实具备这种结构；下一节负责证明它在极限中不丢失。

## 5. 随机条件测度的紧性与所有实网格的识别

**定理 PK-D（两页 Gaussian 极限决定整个条件核极限）。** 设 \(\mathsf M_n\in\mathcal P(\mathbb R^r)\) 是随机概率测度，概率空间可随 \(n\) 改变。若
\[
 E[\mathsf M_n\otimes\mathsf M_n]
 \Longrightarrow N\!\left(0,\begin{pmatrix}V&C\\C&V\end{pmatrix}\right),
 \tag{PK22}
\]
则
\[
 \mathsf M_n\Longrightarrow N(G,V-C)
 \quad\text{于 }\mathcal P(\mathbb R^r),\qquad G\sim N(0,C).
 \tag{PK23}
\]
右边是一个**随机概率测度**，不是两层 Gaussian 积分后的单一边缘 \(N(0,V)\)。

**证明。**

**紧性。** \(\mu_n:=E\mathsf M_n\) 是 PK22 的一个边缘，故是一致紧的概率族。给定 \(\delta>0\)，可选越来越大的闭球 \(K_j\)，使
\(\sup_n\mu_n(K_j^c)\le\delta 4^{-j}\)。定义
\[
 \mathscr K_\delta=
 \{m\in\mathcal P(\mathbb R^r):m(K_j^c)\le2^{-j}
                  \text{ 对所有 }j\ge1\}.
 \tag{PK24}
\]
因 \(K_j^c\) 开，映射 \(m\mapsto m(K_j^c)\) 下半连续，故该集合闭；质量条件又使它一致紧，所以由 Prokhorov 定理它在弱拓扑下紧。Markov 不等式及可数并界给
\[
 P(\mathsf M_n\notin\mathscr K_\delta)
 \le\sum_{j\ge1}2^j E\mathsf M_n(K_j^c)
 \le\delta\sum_{j\ge1}2^{-j}=\delta.
 \tag{PK25}
\]
因此随机测度的**法律**在 \(\mathcal P(\mathcal P(\mathbb R^r))\) 中紧。这里只用了平均边缘紧性，没有假定逐平面图样的一致尾界。

**聚点识别。** 取任意子列极限 \(\mathsf M_{n_k}\Rightarrow\mathsf M\)。对 \(F\in C_b((\mathbb R^r)^2)\)，
\[
 m\longmapsto\int F(x,y)m(dx)m(dy)
 \tag{PK26}
\]
是有界连续函数。连续性可先将弱收敛测度限制到共同高质量紧集，在该紧集上用有限和 \(f_i(x)g_i(y)\) 一致逼近 \(F\)，再控制补集；故没有对不连续或无界的测试裸传极限。PK22 因而传至
\(E\mathsf M\otimes\mathsf M=N(0,\left(\begin{smallmatrix}V&C\\C&V\end{smallmatrix}\right))\)。
PK-C 将 \(\mathsf M\) 的法律唯一识别为 PK23 的右端。紧性加所有聚点相同证明整列收敛。 \(\square\)

**原模型推论。** 对任意实数序列 \(a_n\downarrow0\)，PK10 与 PK8 支付 PK22，故 PK23 沿该序列成立，且极限与序列无关。若原全部实 \(a\downarrow0\) 的结论不成立，弱拓扑的一个邻域或有界连续测试会给一条趋零但不收敛的网格序列，与以上结论矛盾。因此
\[
 \boxed{\quad
 \mathsf M_a\Longrightarrow N(G,V-C),\qquad G\sim N(0,C),
 \quad a\downarrow0\text{ 沿全部实网格}.
 \quad}
 \tag{PK27}
\]
证明过程中取子列用于识别聚点，结论不是“可选子列存在”；没有缩小原网格量词。

一个有用副产物是：对每个固定整数 \(\ell\)，映射 \(m\mapsto m^{\otimes\ell}\) 的同一连续性给
\[
 E_\pi\mathsf M_a^{\otimes\ell}
 \Longrightarrow
 \mathcal L(G+\xi_1,\ldots,G+\xi_\ell),
 \quad \xi_i\stackrel{\rm iid}{\sim}N(0,V-C),\quad \xi_i\perp G.
 \tag{PK28}
\]
这是从两页结构**证明出来**的多页极限，没有预设人工书页 geometry 是原三维空间中的 \(\ell\) 个物理半空间。其基准平面律仍是原 \(\pi\)，不能将 PK28 冒充一个未指定边界权重的齐次 \(\ell\) 页 Ising 模型。

## 6. 指数目标、参数导数和混合矩

弱测度极限本身不能直接测试 \(e^{u^{\mathsf T}x}\)。本节单独支付这个步骤。

对 \(0<T<\infty\) 令 \(K_T=[-T,T]^r\)。固定 \(k\ge0\)，以通常的导数上确界范数赋予 \(C^k(K_T)\) 拓扑，函数均定义在 \(K_T\) 的邻域。写
\[
 F_a(u)=\mathsf M_a(e^{u^{\mathsf T}x}).
\]
取 \(0\le\chi_R\le1\) 的光滑 cutoff，在 \(|x|_1\le R\) 为一，在 \(|x|_1\ge R+1\) 为零（用紧集与开集之间的光滑截断即可，无须对一范数求导），并令
\(F_{a,R}(u)=\mathsf M_a(\chi_R e^{u^{\mathsf T}x})\)。
对固定 \(R\)，随机测度到 \(F_{\cdot,R}\in C^k(K_T)\) 的映射连续：每阶导数的被积函数是有界连续的 \(x^\alpha\chi_R(x)e^{u^{\mathsf T}x}\)，而在紧参数集上由共同紧 \(x\)-支撑给等度连续性；有限参数网遂把逐参数收敛提升为导数一致收敛。

另一方面，存在仅依赖 \(k\) 的常数，使
\[
 \|F_a-F_{a,R}\|_{C^k(K_T)}
 \le C_{k,r}\,
 \mathsf M_a\!\left[
 (1+|x|_1^k)e^{T|x|_1}\mathbf1_{\{|x|_1>R\}}\right].
 \tag{PK29}
\]
PK7 对每个强度有效。用
\((1+s^k)e^{Ts}\mathbf1_{\{s>R\}}
\le C_k e^{-R}e^{(T+2)s}\)
及条件 Jensen，得到 PK29 右侧对 \(a\) 的一致 \(L^p(\pi)\) 消失，适用于每个有限 \(p\)。对 \(p>1\)，先将整个被积函数提升到 \(p\) 次，再用更大的固定指数包络即可。极限随机核从其平均 Gaussian 边缘继承同类尾控制。

先固定 \(R\) 用 PK27，之后去 \(R\)，得
\[
 F_a\Longrightarrow
 \left(u\mapsto e^{u^{\mathsf T}G+\frac12u^{\mathsf T}(V-C)u}\right)
 \quad\text{于每个 }C^k(K_T).
 \tag{PK30}
\]
边缘弱收敛与同一尾控制还给确定性 \(Z_a\to e^{u^{\mathsf T}Vu/2}\) 的 \(C^k(K_T)\) 一致收敛。原零场翻转对称及 Jensen 使 \(Z_a(u)\ge1\)，故取倒数及相乘安全。这证明 PK1。

这里还得到每个固定 \(p,k,T\) 的
\[
 \sup_{a\le a_0}E_\pi\|\Lambda_a\|_{C^k(K_T)}^p<\infty.
 \tag{PK31}
\]
分子导数由 \(\mathsf M_a[(1+|x|_1^k)e^{T|x|_1}]\) 控制；分母及其有限阶导数由 PK7 控制，倒数下界已付。此高矩控制使后续分布收敛可传递所需的有限矩。

**全部固定阶 likelihood 混合矩。** 对任何固定 \(\ell\ge1\) 和 \(u_1,\ldots,u_\ell\in\mathbb R^r\)，PK1、PK31 及 Hölder 的一致可积性给
\[
 \boxed{\quad
 E_\pi\prod_{j=1}^\ell\Lambda_{a,u_j}
 \longrightarrow
 \exp\!\left\{\sum_{1\le i<j\le\ell}u_i^{\mathsf T}Cu_j\right\}.
 \quad}
 \tag{PK32}
\]
在固定紧参数集上同样一致：可先用 PK31 的一阶参数导数和 Hölder 给等度连续性，再取有限参数网。没有用 lognormal 矩的决定性反推法则；法则先由随机概率核刚性获得，矩是之后的推论。

**条件均值与条件 cumulant。** 因 \(E\mathbf U_a=0\)，
\(\nabla\Lambda_a(0)=m_a=\int x\mathsf M_a(dx)\)。PK1 的 \(C^1\) 版本给 \(m_a\Rightarrow G\)。同一 cutoff 方法对条件原始矩适用；对 log-mgf 在零点取有限阶导数，再用 PK31 及条件原始矩的多项式表达，得到对每个有限 \(p\ge1\)
\[
 \operatorname{Cov}_\mu(\mathbf U_a\mid\mathcal B)
     \longrightarrow V-C \quad\text{于 }L^p(\pi),
 \tag{PK33}
\]
而每个固定三阶或更高的条件联合 cumulant 趋零于 \(L^p(\pi)\)。理由是这些变量先依 PK30 收敛于所示确定常数，随后由条件 Jensen 和任意高阶边缘矩界升级为 \(L^p\) 收敛。每个有限网格的条件 law 仍是离散 law；这里只描述其固定源尺度极限。

## 7. 同一原概率空间上的 likelihood 近似

定义
\[
 \lambda_u^C(m)=e^{u^{\mathsf T}m-\frac12u^{\mathsf T}Cu}.
 \tag{PK34}
\]
从 \(C^1(K_T)\) 到 \(C(K_T)\) 的映射
\[
 f\longmapsto\left(u\mapsto f(u)-\lambda_u^C(\nabla f(0))\right)
\]
连续。PK1 的极限函数满足 \(\nabla f(0)=G\)，其映像为零。因此
\[
 \sup_{u\in K_T}|\Lambda_{a,u}-\lambda_u^C(m_a)|
       \longrightarrow0\quad\text{于概率}.
 \tag{PK35}
\]
为升级到 \(L^p\)，注意条件 Jensen 给
\[
 E e^{b|m_a|_1}\le E e^{b|\mathbf U_a|_1}\le C_b,
 \qquad
 \sup_{u\in K_T}\lambda_u^C(m_a)\le e^{T|m_a|_1}.
 \tag{PK36}
\]
后一式用了 \(C\succeq0\)。PK31 与 PK36 使 PK35 的左侧有任意固定更高阶矩的一致界。故 PK35 在每个有限 \(L^p\) 中成立，证明 PK2。

该结论在原 \((E,\pi)\) 空间比较两个实际随机量，而非只给两个互不相关概率空间上相同的二阶能量。但 \(m_a\Rightarrow G\) 仍是**法则**收敛；本文没有声称能在原平面空间预先选一个固定 \(G\)，使 \(m_a\to G\) 几乎处处或 \(L^2\)。

## 8. 有限源充分统计量与紧参数 Gaussian shift 试验

固定 \(K_T\)，令
\[
 \mathcal E_a^{K_T}=\{\pi_{a,u}:u\in K_T\},\qquad
 \frac{d\pi_{a,u}}{d\pi}=\Lambda_{a,u}.
\]
令 \(\mathcal S_a^{K_T}\) 是实际统计量 \(m_a:E\to\mathbb R^r\) 的源法族，记其法为 \(q_{a,u}\)。Gaussian 比较试验是
\[
 \mathcal G_C^{K_T}=\{\gamma_{C,u}:u\in K_T\},\qquad
 \gamma_{C,0}=N(0,C),\qquad
 \gamma_{C,u}(dg)=\lambda_u^C(g)\gamma_{C,0}(dg)=N(Cu,C).
 \tag{PK37}
\]
奇异 \(C\) 无须求逆；这些 Gaussian 法都在同一支持子空间上，显示的 tilt 仍有效。

采用 \(\|P-Q\|_{\rm TV}=\sup_A|P(A)-Q(A)|\)，及
\[
 \delta(\mathcal E,\mathcal F)
 =\inf_{\mathsf K}\sup_{u\in K_T}\|P_u\mathsf K-Q_u\|_{\rm TV},
 \qquad
 \Delta(\mathcal E,\mathcal F)=
       \max\{\delta(\mathcal E,\mathcal F),\delta(\mathcal F,\mathcal E)\}.
 \tag{PK38}
\]
同一个 Markov 核必须服务所有 \(u\in K_T\)，允许依赖 \(a,T\)。

**定理 PK-E。** 在原 H2＋G 分支上，
\[
 \Delta(\mathcal E_a^{K_T},\mathcal S_a^{K_T})\to0,\qquad
 \Delta(\mathcal E_a^{K_T},\mathcal G_C^{K_T})\to0.
 \tag{PK39}
\]

**证明第一式：实际 score 渐近充分。** 从完整平面到 \(m_a\) 是准确的确定观察。反向核选零源下的正则条件分布
\(\mathsf R_a(m,d\tau)=\pi(d\tau\mid m_a=m)\)，它不依赖 \(u\)。粗化试验的 likelihood 为
\(\Gamma_{a,u}(m_a)=E_\pi[\Lambda_{a,u}\mid m_a]\)。
将粗化源法经 \(\mathsf R_a\) 恢复后，其相对 \(\pi\) 的密度恰为 \(\Gamma_{a,u}(m_a)\)。因此
\[
 \begin{split}
 \|\ q_{a,u}\mathsf R_a-\pi_{a,u}\ \|_{\rm TV}
 &=\tfrac12E_\pi|\Lambda_{a,u}-\Gamma_{a,u}(m_a)|\\
 &\le E_\pi|\Lambda_{a,u}-\lambda_u^C(m_a)|.
 \end{split}
 \tag{PK40}
\]
第二行由条件 \(L^1\) 收缩得到，两项各贡献一次相同误差。对 \(u\) 取上确界，再用 PK2 即得第一式。核的存在只用标准 Borel 性。

**证明第二式：一个共同耦合给双向核。** 沿任意实网格序列 \(a_n\downarrow0\)，\(m_{a_n}\Rightarrow G\) 于 \(\mathbb R^r\)。Skorokhod 表示给其基准法与 \(N(0,C)\) 的耦合 \((M_n,G)\)，使 \(M_n\to G\) 几乎处处，其中同一个极限 \(G\sim N(0,C)\)。PK36 的指数高矩保证
\[
 E\sup_{u\in K_T}
 |\lambda_u^C(M_n)-\lambda_u^C(G)|\longrightarrow0.
 \tag{PK41}
\]
连续性给概率收敛，高矩给一致可积性；没有假定 \(m_a\) 的法则本身以 TV 收敛到 Gaussian。

把这个耦合经 \(\pi(d\tau\mid m_{a_n}=M_n)\) 提升为 \((\tau,G)\) 的联合基准法 \(\rho_n\)，两边缘为 \(\pi,\gamma_{C,0}\)。PK2 和 PK41 给
\[
 E_{\rho_n}\sup_{u\in K_T}
 |\Lambda_{a_n,u}(\tau)-\lambda_u^C(G)|\longrightarrow0.
 \tag{PK42}
\]
将 \(\rho_n\) 分别沿两坐标解体为条件 Markov 核 \(\mathsf K_n:E\to\mathbb R^r\) 和 \(\mathsf L_n:\mathbb R^r\to E\)。两个方向的源法 TV 误差都至多
\[
 \tfrac12E_{\rho_n}
 |\Lambda_{a_n,u}(\tau)-\lambda_u^C(G)|.
 \tag{PK43}
\]
这是把 \(\rho_n\) 上两个密度的 \(L^1/2\) 距离向相应边缘作收缩；两个核均由同一个**基准耦合**给出，不随参数改变。对 \(u\) 取上确界，PK42 证明沿该序列的第二式。因为每个趋零实网格序列均如此，得到全部实 \(a\downarrow0\) 的结论。infimum 不必达到。 \(\square\)

这使“Gaussian shift”具有明确的统计含义，超出给 likelihood 矩阵换一个名字；同时它只涵盖预先固定的有限 bulk 源族与紧参数域。没有建立带网格依赖源、无限参数族或全体平面磁扰动的试验等价。

## 9. 固定光滑迹的联合极限与独立 Gaussian 余量

本节是主稿初版完成后，对 root 提出的联合范围问题所作的独立推导。除 H2＋G 外没有增加假设；新增采用的旧定理均已完整读过原稿及 review。

固定任意有限实 Schwartz 平面测试 \(h_1,\ldots,h_m\)，令
\[
 Y_a=(T_{a,0}(h_1),\ldots,T_{a,0}(h_m)),\qquad
 S_{ij}=Q^{\rm pl}_{0,0}(h_i,h_j),\qquad
 A_{ij}=\lim_{a\downarrow0}E[U_{a,i}Y_{a,j}].
 \tag{PK44}
\]
BS4 的法向 \(L^2\) 近似及其完整 review 在 G 下给 \((\mathbf U_a,Y_a)\) 的联合 Gaussian 极限，covariance 为
\(\left(\begin{smallmatrix}V&A\\A^{\mathsf T}&S\end{smallmatrix}\right)\)。\(Y_a\) 是原平面可测；这点是下面联合识别的必要结构。

**定理 PK-F（联合核与 trace）。** 在每个固定 \(C^k(K_T)\) 的 likelihood 坐标上，也在随机弱测度坐标上，有
\[
 (\mathsf M_a,Y_a)
 \Longrightarrow (N(G,V-C),Y),\qquad
 (m_a,Y_a)\Longrightarrow(G,Y),
 \tag{PK45}
\]
其中 \((G,Y)\) 联合 centered Gaussian，covariance 为
\[
 \begin{pmatrix}C&A\\A^{\mathsf T}&S\end{pmatrix}.
 \tag{PK46}
\]
特别，\((\Lambda_a,Y_a)\Rightarrow(\lambda^C(G),Y)\)。这仍只涉及固定有限 trace 坐标。

**证明。** 两个边缘已紧，故联合族紧。任取聚点 \((\mathsf M,Y)\)。PK27 使 \(\mathsf M=N(G,V-C)\) 几乎处处。对实向量 \(t\in\mathbb R^r,v\in\mathbb R^m\)，因 \(Y_a\) 平面可测，
\[
 E_\pi[\widehat{\mathsf M_a}(t)e^{iv^{\mathsf T}Y_a}]
 =E_\mu e^{it^{\mathsf T}\mathbf U_a+iv^{\mathsf T}Y_a}.
 \tag{PK47}
\]
左边是 \((\mathsf M_a,Y_a)\) 的有界连续测试，右边由 BS4 收敛。因此
\[
 e^{-\frac12t^{\mathsf T}(V-C)t}
 E e^{it^{\mathsf T}G+iv^{\mathsf T}Y}
 =
 e^{-\frac12t^{\mathsf T}Vt-t^{\mathsf T}Av-\frac12v^{\mathsf T}Sv}.
\]
除去严格正的确定 Gaussian 因子，得到 PK46 的联合特征函数。其正半定性也因此自动成立，无须另外假定 \(S\) 可逆。因为 \(\mathsf M\) 是 \(G\) 的确定函数，这唯一识别所有联合聚点。§6 的尾截断对附加 \(Y_a\) 坐标仍成立，故同时传递条件均值与 likelihood 过程，证明 PK45。全实网格次序仍用 §5 的任意序列论证。 \(\square\)

**原非线性余量的分布。** 现在采用 LS33–LS36 的已证显式线性解码器
\[
 p_f(z)=\int_{t>0}\int_{\mathbb R^2}
 f(t,w)\frac{1-\Delta}{\pi}
       \frac{t^{2-2\Delta}}{(t^2+|z-w|^2)^{2-\Delta}}\,dw\,dt,
 \qquad Z_{a,i}=T_{a,0}(p_{f_i}).
\]
其 \(O((1+|z|)^{-(4-2\Delta)})\) 衰减及 BS22 允许选
\(2<b<4-2\Delta\)，先作光滑紧截断，再以一致 \(L^2\) 尾界去截断。故 PK-F 同时适用于加入这些 \(Z_{a,i}\) 后的有限联合极限。记 \(Z_i=T(p_{f_i})\)，
\[
 L_{ij}=E Z_iZ_j,\qquad R=C-L,\qquad N=G-Z.
\]
LS 的 covariance normal equation 给
\[
 E G_iZ_j=E U_iZ_j=L_{ij},\qquad
 E G_iY_j=E U_iY_j=E Z_iY_j=A_{ij}.
\]
前一组等式由 PK47 的混合协方差识别及上述 cutoff 延拓支付。因 \((G,Z,Y)\) 联合 Gaussian，得到
\[
 N\sim N(0,R),\qquad N\ \text{与 }(Z,Y)\text{ 独立}.
 \tag{PK48}
\]
令 \(\mathcal L\) 为全部原平面单自旋的闭线性包，并令
\(N_a=m_a-P_{\mathcal L}\mathbf U_a\)（逐坐标投影）。LS36 给
\(\|P_{\mathcal L}\mathbf U_a-Z_a\|_2\to0\)，所以
\[
 (N_a,Y_a)\Longrightarrow(N,Y),\qquad
 E_\pi N_aN_a^{\mathsf T}\longrightarrow R.
 \tag{PK49}
\]
二矩极限由 LS38–LS39 的准确投影恒等式及极化给出。本稿不从这个 \(L^2\) 近似自动声称最优线性投影残差的所有更高矩收敛。若源线性独立，LS40–LS44 的 strict signed 结论给 \(R\succ0\)；一般源族只需 \(R\succeq0\)。

因此旧 LS46 的“正能量但与每个固定有限光滑响应渐近正交”，在 G 分支上可加强为**与每个固定有限 Gaussian trace 向量独立的 Gaussian 余量**。这是新增的法则识别；LS 的正余量及其 strict signed 证明仍归旧稿。对该联合极限，likelihood 恰分解为
\[
 \lambda_u^C(G)
 =e^{u^{\mathsf T}Z-\frac12u^{\mathsf T}Lu}\,
  e^{u^{\mathsf T}N-\frac12u^{\mathsf T}Ru}.
 \tag{PK50}
\]
两个因子独立，第二个因子也独立于所选任意固定有限 trace 向量。这里没有建造一个全部微观平面 sigma-field 的连续极限；固定有限范围不可去掉。

## 10. 对旧恢复障碍的作用与没有闭合的接口

RO29 证明，固定有限光滑 trace 加固定正 Gaussian 噪声的试验，不能恢复完整平面的同一有限源试验。PK39 使用的观察是
\[
 m_a=E[\mathbf U_a\mid\mathcal B],
\]
它是从**全部微观平面**计算的、可随网格改变的非线性条件响应，不是已经证明能由固定光滑 trace 加正噪声得到的统计量。因此两项结论相容。

在场论语言中，本稿识别了 G 分支中原平面对固定离面磁源的完整响应法则：其极限以 covariance \(Q(f_i,\theta f_j)\) 的 Gaussian 响应向量承载，有限源 likelihood 是相应 Wick 指数。旧 RO 的较小光滑观察试验仍有较少的可用响应协方差；如何从指定光滑观察恢复这个完整响应，仍需要新的原模型估计。

PK27、PK33 还明确约束了 G 分支的 quenched bulk 源法：完整微观平面条件下的固定源 covariance 必须趋于确定的 \(V-C\)，固定更高 cumulant 必须消失。若以后能在**这些相同实际条件核**中证明一个不消失的条件高 cumulant 或条件方差波动，就可排除 G。本文没有给这样的下界。

不能用 PK39 直接断言原模型的完整非 Gaussian 极限。Gaussian 隐藏响应自身完全可以与 Gaussian bulk 分支共存；新的结论只是把此前未识别的有限源响应法则识别出来。它也没有移除 RO 中固定正噪声和网格先取极限的限制，更没有给网格依赖的对角光滑观察恢复率。

## 11. 非唯一候选、失败与机制边界

本作者的初始独立候选是：从 Gaussian/Mehler 二阶核的 Hilbert 因子分解出发，在潜变量空间作非平凡等距变换，寻找保留 Gram 而改变三阶及更高结构的正条件核。一个具体尝试方向是在潜变量的紧区域旋转有限秩分量，再由 Gaussian 平滑维持正性。

这没有产生有效反例。Gaussian 核在无界尾部没有统一正下界，微小的有符号 Hilbert 扰动也不能由一个形式上的“小范数”保证所有实源参数下的正条件 law。仅给有限参数或有限阶矩上的正性校准不能补上这个缺口；本批没有为它做有限数值枚举。

随后原始检索发现 Newman 的二点猜想及其四点／条件无限可分性版本，再找到 Zheng–Zhou 对二点猜想的解答。全文核对后，PK15 的双重正性显示：在本任务真实的条件概率核类别内，所寻找的非唯一反例受到一般定理排除。因而停止该反例分支，转向支付它与原网格条件核之间的严格传递。

仍需区分：

- 任意抽象正解析 likelihood 家族是否仅由其 Gaussian Gram 决定，不是本文单独解决的命题；本稿使用了 PK20 或等价的真实概率核条件。
- 一个有限交换向量的两两 Gaussian 并不自动提供同一条件核的无限 iid 扩展。原 \(\mathsf M_a\) 可按乘积核生成任意多页，故没有这个可扩展性缺口。
- 本稿无需额外假设 \(\mathsf M_a\) 或其极限条件 law 无限可分。有限 Ising 自旋和的条件 law 一般离散，直接新增该假设本来就不合适。
- 本稿没有从弱收敛交换条件 sigma-field。先将条件 law 本身视为随机概率测度，证明其法律紧性并识别聚点，之后才测试指数函数。
- 没有从 lognormal 全部矩单独反推法则，没有宣称固定微观平面在一个既定连续观察代数中收敛。
- 所有估计只给定性极限；Hardy 的临界结论本身在这里未被量化，因此没有网格误差率。

## 12. 原题状态

本稿在明确 H2＋G 分支下补上的是 **有限离面源的正条件核刚性、likelihood 法则及紧参数试验识别**。这是一项条件结构定理，不是完整临界 Ising 标度极限的构造或否定。

题面要求的原指定临界自由态、固定纯幂归一化、全部实网格的 \(\mathcal S'(\mathbb R^3)\) 场律极限、全部 Schwartz 混合矩、严格非 Gaussian 性、完整 OS 公理及聚类、分离点光滑 Schwinger 函数，以及所有有限像 Möbius／SCT 协变，均未由本稿证明或否定。**完整原题仍 OPEN。**

## 13. 实际来源、读取范围与执行

### 13.1 真正采用的原始外部来源

- **[ZZ] Y. Zheng and Q. Zhou**, *Gaussian rigidity for infinite exchangeable sequences*, arXiv:2606.25976v1，提交日期 2026-06-24。[官方记录](https://arxiv.org/abs/2606.25976)、[本次读取的官方 HTML v1](https://arxiv.org/html/2606.25976v1)。本作者读取了全文 §1–4、Theorems 1.1／2.1／4.1、Corollary 2.3、全部中间证明及参考文献。web open 对 arXiv 返回 DisabledError；随后普通 curl 成功取得官方 HTML，标准库解析保留每个公式的原 alttext。临时原文与解析文本的原字节身份在作者交接记录。
- **[H] G. H. Hardy**, *A theorem concerning Fourier transforms*, J. London Math. Soc. (1) 8 (1933), 227–231，Theorem 2。[原出版 DOI](https://doi.org/10.1112/jlms/s1-8.3.227)。本次检索核对原论文身份；出版页面 open 返回 403。实际使用的精确缩放陈述完整读于 [ZZ] §2.1，未将 Hardy 原长证明标成已全文读取。
- **[C] H. Cramér**, *Über eine Eigenschaft der normalen Verteilungsfunktion*, Math. Z. 41 (1936), 405–414。[原论文 DOI](https://doi.org/10.1007/BF01180430)、[EuDML 原文目录](https://eudml.org/doc/168674)。本次检索核对原论文身份；目录 open 返回 403。实际使用的分解特例及退化处理完整读于 [ZZ] Proposition 3.3，未宣称本次重审完整 1936 年证明。

Newman arXiv:2606.18654 的原文公开页面只用于记录问题形成与候选转折；实际看了摘要及开头到四点定理／条件无限可分性版本的说明，没有采用它的两个定理作为前提。搜索返回的博客、聚合摘要、自动综述及论坛问答没有被当成技术依据。

### 13.2 仓库实际输入

先全文读本地 AGENTS.md、当前 unit 的 ENTRY.md、input/problem.md、input/README.md，以及 root 提供的 remote 完整 guide／inputs JSON；本地与 remote guide 的兼容措辞差别只读保留，未读 AGENTS2。全文读取并实际采用的本 unit 结果：

| 文件 | 本次采用界面 |
| --- | --- |
| work/recovery-obstruction.md | RO1–RO14 的模型、全强度指数尾、真实有限源 likelihood 与二阶 Gram；RO29 的旧观察范围 |
| work/review-recovery-obstruction.md | 上项冻结稿的完整非贡献者 review，逐项重建其所用界面 |
| work/information-flow.md | IF1–IF3 原无限平面条件 iid 的完整有限比较与极限证明 |
| work/review-linear-screening.md | §9 对 IF 原无限平面适用性；后为 §9 新推论采用其完整 LS36／strict signed 审查 |
| work/boundary-screening.md 与 work/review-boundary-screening.md | BS4 的原 bulk／固定有限 trace 联合 Gaussian 极限，BS22 的多项式尾控制及对应完整审查 |
| work/linear-screening.md | LS33–LS36 显式解码器与完整微观线性投影的 \(L^2\) 近似、LS40–LS44 strict signed 余量；主稿全文读完 |

没有把 RO/IF 的历史 DSS、ADS、BS、CP 祖先全部重新列为本批原始阅读；本稿采用上述明确导出的定理界面及其完整证明／review。其他 unit 没有新增读写，旧 checker 没有重跑。

**本分支数学程序 0；模拟 0；exact finite calibration 0；旧 checker 重跑 0。** 下载、文本抽取、文件读取和字节／普通 blob 身份计算属于来源或元数据操作；包括抽取依赖缺失一次、web open 失败与输出截断补读，均在作者交接如实记录。本作者不自签独立 PASS，不作 Git／Forum 发布；冻结后的完整非贡献者审查由 root 另组织。
