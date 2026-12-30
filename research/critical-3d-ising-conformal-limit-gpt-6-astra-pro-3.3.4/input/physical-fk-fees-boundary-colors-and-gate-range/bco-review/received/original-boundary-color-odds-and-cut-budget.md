# 原始边界簇对的条件颜色律与割边费用

Ising 3.3.4；BCO-v1 作者候选；2026-10-12 UTC。唯一新证明作者：/root/explore_activation。Root 只提出剩余接口问题和来源导航，没有提供下述新公式、推导或修补。此稿尚无独立非作者审票；作者自检不是审票。原始三维临界非高斯共形标度极限问题仍为 **OPEN**。

## 1. 本稿解决的有界问题

[BCR 全文][BCR] 及其[完整独审][BCR-R] 已在原双 prior、实际普通完成与完整物理核中，将根响应归约为触及根边界的两个互异同色外部 augmented 分量的质量；根自项和线性项有消失误差。BCR 明确保留给定未着色外部图后颜色不独立的事实。本稿进一步确定这个条件颜色律，并给同色概率一个可在原选择权重中使用的、带显式割边费用的下界。

有限图上，条件颜色律是未着色 augmented 分量商图上的零场反铁磁 Ising 律；这是从既有 CFK 局部自旋／coin 构造作出的直接计算，不是新的 current-to-FK 耦合。翻转一个仅由该图决定的分量并集，给出同色概率的两侧界。临界无限图上只使用有限集的局部翻色恒等式，不写无限图的 Gibbs 归一化分母。随后保持实际 \(Z=jW_E/\lambda_B\)，得到原 pool 响应的一个充分条件及该割边下界证书自身的准确限制。

下文没有证明所需原选择权重下的割边受控簇对质量为正。特别是，正的 \(E_Pj\) 仍不能替代这个带 pool 和 boundary-pair 因子的积分。新下界证书不足、或其某种粗化趋零，都不成为实际 pool 响应的上界。

## 2. 原实验与三种概率参数

先取 BCR 的有限连通、无自环、自由零场图 \(G\)，所有边的共同耦合为有限 \(J>0\)，非零非负源为 \(w\)。记
\[
 W_A=\sum_{z\in A}w_z,\quad
 V=\mu_G(M_w^2)>0,\quad
 \pi_w(a,b)=w_aw_bG_G(a,b)/V,\qquad
 P=\pi_w(a,b)\pi_w(x,y)P_G^{a\triangle b,\varnothing}.
 \tag{BCO1}
\]
两组 ordered prior 均为原 prior；目标对不换成删图 prior。重复物理 marks、对角、零 prior 分支均按 BCR1 保留。完整 raw 根 \(K\) 是 \(n_1+n_2\) 的带标记正支撑分量，包含生成 marks。原 NS 普通完成、proper exclusion、全部 queried integers、真实 answered decrements、cap／guard／late／retained masks 都不改变。

令 \(\mathscr K\) 保存 \(K\) 的整个有限顶点集、全部内部两份整数 current、双零边界及四个 marks。BCR5 在这个完整条件化之后给外部 \(H=G\setminus K\) 两份独立真 vacuum，并给实际 \(Z\) 的可测性。对 BCR3 指定的 \(j^\chi,j^{\min}\) 及其已准许 coarse restrictions，取 \(0\le j\le B\)，定义
\[
 Z=jW_E/\lambda_B,\qquad
 Z_\Lambda=Z1_{\{W_E\le\Lambda\lambda_B\}},
 \quad 0<\Lambda\le\infty .
 \tag{BCO2}
\]
有限图中的 \(\lambda_B>0\) 是固定比较单位；实际临界应用始终为 \(\lambda_{B,R}=(G*w_R)(0)\)，不与 \(V_R/\sum w_R\) 换名。\(Z,Z_\Lambda\) 在 \(\mathscr K\) 可测。恒等式层面可用 BCR4 已允许的非负、可积、完整根字段可测权重；进入原 pool 的 padding 下界时仍只用 BCR3 的指定 selector 范围。

对固定 \(K\)，\(\mathcal B_H\) 是真实外部双 vacuum 后接原限制物理核的联合 \((q,\Omega)\) 律。其等价局部构造由 [CFK §1、F5–11][CFK] 给出：先取独立 \(\sigma,\tau\sim\mu_H\)，令 \(q=\sigma\tau\)；边在两份自旋都沿该边相同时，以 \(1-e^{-4J}\) 独立打开，否则关闭。区分
\[
 p_1=1-e^{-2J},\qquad
 p_2=1-e^{-4J},\qquad
 p_{\rm D}=\tanh^2 J .
 \tag{BCO3}
\]
\(p_1\) 是原两-current 核的 augmentation 及恢复根的跨边 coin；\(p_2\) 是已经积分外部 vacuum 后的局部双自旋构造参数；\(p_{\rm D}\) 是 genuine ordinary parity padding 参数。第一 current 的 \(1-e^{-J}\) 辅助 coin 不进入本稿。

## 3. 有限图的准确条件颜色律

固定 \(H\) 的一个未着色边图 \(\omega\)。给定 \((\sigma,\tau)\) 后，把边 Boltzmann 权重与其 coin 结果相乘。在边 \(uv\) 上，所得因子为
\[
 \begin{cases}
 (e^{2J}-e^{-2J})
   1_{\{\sigma_u=\sigma_v,\ \tau_u=\tau_v\}},& uv\in\omega,\\
 e^{-2J},&uv\notin\omega,\ q_u=q_v,\\
 1,&uv\notin\omega,\ q_u\ne q_v .
 \end{cases}
 \tag{BCO4}
\]
例如 closed、同 \(q\) 时，若 \(\sigma\) 同号，因子是 \(e^{2J}e^{-4J}\)；若 \(\sigma\) 异号，因子是 \(e^{-2J}\)。两者完全相同。这一步保留 closed-edge likelihood，而不是只保留 open-edge 的同色约束。

所有 \(\omega\)-分量上的 \(q\) 必须恒定。对此类 \(q\)，第一自旋可在每个分量取两个常值符号。若 \(\mathcal Z_{\rm spin}(H)\) 是有限图的自旋配分函数，准确联合权重为
\[
 \mathcal B_H(q,\omega)=
 \frac{2^{k(\omega)}}{\mathcal Z_{\rm spin}(H)^2}
 (e^{2J}-e^{-2J})^{|\omega|}
 \prod_{\substack{uv\in E(H)\setminus\omega\\q_u=q_v}}e^{-2J}
 \,1_{\{q\text{ 在每个 }\omega\text{-分量恒定}\}} .
 \tag{BCO5}
\]
这里包含所有顶点和 isolates；空图也适用。\(\mathcal Z_{\rm spin}\) 不是 BCR 的 current 配分函数 \(Z_0\)。此式只在有限图上使用。

以 \(D\) 表示 \(\omega\) 的分量，令 \(m_\omega(D,D')\) 为原 \(H\) 中连接两个不同分量的边数。这样的边一定 closed。分量内部 closed edges 的因子与颜色无关，而
\(e^{-2J1_{\{q_D=q_{D'}\}}}=e^{-J}e^{-Jq_Dq_{D'}}\)。
因此
\[
 \mathcal B_H(q\mid\Omega=\omega)
 =
 \frac{\exp[-J\sum_{D<D'}m_\omega(D,D')q_Dq_{D'}]}
 {\sum_{\widetilde q}
  \exp[-J\sum_{D<D'}m_\omega(D,D')\widetilde q_D\widetilde q_{D'}]} .
 \tag{BCO6}
\]
这是分量商图的反铁磁颜色律；分量之间可有多条边，即使原图是简单图。一般既不是独立公平分量颜色，也不是对颜色的 ferromagnetic FKG 输入。BCR 对同色事件的保留正是必要的。

## 4. 由未着色图决定的有限割边费用

若 \(S\subseteq V(H)\) 是若干完整 \(\omega\)-分量之并，令 \(q^S\) 翻转 \(S\) 内颜色。记
\[
 c_H(S)=|\partial_H S|,\qquad
 \partial_H S=\{uv\in E(H):u\in S,\ v\notin S\}.
\]
这些边全为 closed，并且只计 \(H\) 的边，不计连接到已删除 \(K\) 的根跨边。BCO6 给
\[
 \frac{\mathcal B_H(q^S\mid\omega)}
 {\mathcal B_H(q\mid\omega)}
 =\exp\!\left(2J\sum_{uv\in\partial_H S}q_uq_v\right)
 \in[e^{-2Jc_H(S)},e^{2Jc_H(S)}].
 \tag{BCO7}
\]

对不同的分量 \(D,D'\)，在只由 \(\omega\) 决定的候选 \(S\) 中取最小割边数
\[
 c_\omega(D,D')=
 \min\{c_H(S): S\text{ 是完整 }\omega\text{-分量的有限顶点并集},
 \ 1_{\{D\subset S\}}+1_{\{D'\subset S\}}=1\}.
 \tag{BCO8}
\]
有限图上所有并集都是有限的。无限图上继续采用这个有限并集定义。只要 \(D,D'\) 有限且 \(H\) 局部有限，候选集合非空，取 \(S=D\) 或 \(D'\) 即可；非负整数值的下确界必被取到。固定一个有限顶点集的可数枚举，以第一项实现者选 \(S\)，保证选择只依赖 \(\omega\)，没有偷看颜色。

设 \(\ell_J(t)=(1+e^{2Jt})^{-1}\)，\(t\ge0\)。翻色把 \(q_D=q_{D'}\) 与其补事件一一互换。对 BCO7 分别求和，得到
\[
 \boxed{\quad
 \ell_J(c_\omega(D,D'))\le
 \mathcal B_H(q_D=q_{D'}\mid\Omega=\omega)
 \le1-\ell_J(c_\omega(D,D')) .
 \quad}
 \tag{BCO9}
\]
这保留一个共同的真实颜色律。若 \(c_\omega(D,D')=0\)，两侧都为 \(1/2\)；一般的正割边数不能被设成零，也不能把下界免费改为 \(1/2\)。

## 5. 临界无限图上只用局部翻色

本节采用 BCR §9 与 CFK F15–23 的原固定源、完整 finite raw／augmented component、fixed-hole 和完整源传递合同。先在给定的 supported 有限 \(K\)、其完整内部整数、双零边界和四 marks 的 atom 上工作；\(H=\mathbb Z^3\setminus K\) 的外部是实际自由双 vacuum 及其限制核。这里不是 growing-hole 的统一正条件概率主张。

无需假定给定整个无限 \(\Omega\) 存在一个由 BCO6 无限求和定义的全局密度。对任意固定有限顶点集 \(S\)，在事件 \(\{\Omega\cap\partial_H S=\varnothing\}\) 上，局部双自旋／coin 构造给出翻转 \(\tau\) 于 \(S\)、同时保持 \(\sigma,\Omega\) 的 Radon–Nikodym 因子。Ising 的有限集 Gibbs 权重和 closed-edge coin 因子相乘，正好是 BCO4 的四种边界情形，因而该因子为
\(\exp(2J\sum_{\partial_H S}q_uq_v)\)，与未积分的 \(\sigma\) 无关。

这个局部恒等式由有限自由体积得到，也直接是有限程 Gibbs 规格与局部独立 coins 的恒等式。只涉及有限条边，权重有界于 \(e^{\pm2Jc_H(S)}\)。对其余变量的 cylinder 函数先成立，再由单调类传到任意有界可测测试函数；不需要整个无限图的颜色 atom 有正概率。积分第一自旋后，准确表述为
\[
 E_{\mathcal B_H}\!\left[
 1_{\{\Omega\cap\partial_H S=\varnothing\}}F(q^S,\Omega)\right]
 =
 E_{\mathcal B_H}\!\left[
 1_{\{\Omega\cap\partial_H S=\varnothing\}}
 F(q,\Omega)e^{2J\sum_{\partial_H S}q_uq_v}\right].
 \tag{BCO10}
\]
固定 \(\Omega\) 的 regular conditional law 中得到对应的有限翻色比例；通过条件期望或在任意 \(\Omega\)-可测事件上测试即可，而不是逐个零概率无限图 atom 相除。

按 CFK/BCR 的完整组件合同，所有相关 exterior augmented 分量几乎处处有限。对有限 \(S\) 的可数族同时取满概率集合，再按 BCO8 的仅图可测选择分割该集合，就得到临界实际外部律中的 BCO9。随机分量对也可用固定顶点枚举命名，再作可数交；因此对触及 \(\partial_{\rm out}K\) 的有限批分量对同时成立。

该局部比值没有比较两个 sourced current law，也没有改变 \(j\) 或向原 Gaussian 观察者披露 \(K,\Omega,q\)。全部原 marks 和整数先保留在 \(\mathscr K\)；颜色比较只发生在其正确的 conditional exterior marginal 中。

## 6. 原选择权重中的不含颜色的簇对量

现在固定每个实 \(R\ge1\) 的原临界 Gaussian
\[
 w_R(z)=e^{-|z|_2^2/(2R^2)},\qquad
 \lambda_{B,R}=\sum_z w_R(z)G(0,z),\qquad
 V_R=\mu_G(M_{w_R}^2).
 \tag{BCO11}
\]
依 BCR §9，先构造固定 \(R\) 的完整原 current／物理核，再恢复两个原 ordered priors 和全部源，最后才让 \(R\) 增大。记 \(\mathcal B_{H_K}^{\Omega}\) 为真实外部 joint law 的未着色图 marginal；没有改采另一种普通 FK 图。

设 \(\mathcal D_\partial(K,\omega)\) 为触及 \(\partial_{\rm out}K\) 的完整 \(\omega\)-分量集合。它有限。对 \(t\ge0\) 定义
\[
 \begin{split}
 \mathcal U_R^\Lambda(t)
 &=E_P\!\left[\frac{Z_\Lambda}{V_R}
 E_{\mathcal B_{H_K}^{\Omega}}
 \sum_{\substack{D<D'\\D,D'\in\mathcal D_\partial}}
 W_DW_{D'}\,1_{\{c_\Omega(D,D')\le t\}}\right],\\
 \mathcal L_R^{{\rm col},\Lambda}
 &=E_P\!\left[\frac{Z_\Lambda}{V_R}
 E_{\mathcal B_{H_K}^{\Omega}}
 \sum_{\substack{D<D'\\D,D'\in\mathcal D_\partial}}
 W_DW_{D'}\,\ell_{\beta_c}(c_\Omega(D,D'))\right].
 \end{split}
 \tag{BCO12}
\]
令 \(\mathcal U_R^\Lambda(\infty)\) 表示去掉割边限制的同一个无序 pair sum。符号 \(\Lambda\) 只表示原 pool gate，\(t\) 只表示外部割边门槛；二者不混用。所有量不按 \(m=E_Pj\) 再归一。\(m=0\) 或选择权重为零时全为零；没有对零质量作除法。

这是原 \(P\) 上的条件积分：外层仍含两原 prior、完整 \(K\) 内 integers、实际 \(j\)、实际 \(W_E\)。可以等价地用实际 \(E_P[Z_\Lambda\mid K]\) 作几何权重，但没有把该条件期望换成 \(E_Pj\)、常数或删图 source prior。特别是，不含颜色的量也不等于不带选择权重的几何量。

将 BCO9 乘以图可测的非负 pair weight 并积分。BCR21 的同一 gate 量 \(\Xi_R^\Lambda\) 因而满足
\[
 \mathcal L_R^{{\rm col},\Lambda}
 \le \Xi_R^\Lambda
 \le \mathcal U_R^\Lambda(\infty)
       -\mathcal L_R^{{\rm col},\Lambda},
 \qquad
 \ell_{\beta_c}(t)\mathcal U_R^\Lambda(t)
 \le\mathcal L_R^{{\rm col},\Lambda}.
 \tag{BCO13}
\]
证明没有在 \(\Omega\) 固定后重抽独立颜色。它先使用原 \(\mathscr K\) 下的真实 exterior joint，再对该 joint 中的 \(\Omega\) 条件化；\(Z_\Lambda\) 可合法取出正是 BCR5 的完整字段结论。

对触边分量，BCR10 给 \(p_1\le h_D\le1\)。结合 BCR18、22 的非负三项分解，得到
\[
 \mathcal R_R^\Lambda
 \ge \mathcal B_R^{\partial,\Lambda}
 \ge p_1^2\Xi_R^\Lambda
 \ge p_1^2\mathcal L_R^{{\rm col},\Lambda}
 \ge p_1^2\ell_{\beta_c}(t)\mathcal U_R^\Lambda(t).
 \tag{BCO14}
\]
这里的 \(p_1=1-e^{-2\beta_c}\) 与 exterior cut 的 \(\ell_{\beta_c}\) 是两项不同的真实费用。

只有对 BCR3 指定且已审可用的 selectors，才再用 [RPF 同 gate padding][RPF] 得
\[
 \boxed{\quad
 \mathcal J_R^\Lambda
 \ge p_{\rm D}^2p_1^2\mathcal L_R^{{\rm col},\Lambda}
 \ge p_{\rm D}^2p_1^2
       \ell_{\beta_c}(t)\mathcal U_R^\Lambda(t).
 \quad}
 \tag{BCO15}
\]
\(\mathcal J_R^\Lambda\) 仍是 BCR23 的原完整物理核、原 \(j\)、原 \(\lambda_{B,R}V_RW_E\) 分母，乘原 pool gate 的混合响应。一般完整根字段可测权重只得到 BCO13–14 的条件比较，不自动取得 BCO15。任意 actual attachment 密度若没有 BCR3 的可测性／padding 合同，本稿不补发该合同。

## 7. 已有原矩能支付多少无颜色质量

下述尺度一致常数只在 BCR 的原临界 Gaussian 与固定 \(B\) 合同上采用，不向任意有限图移植。固定 \((K,\Omega,q)\)，令
\(T_h=\sum_{D\in\mathcal D_\partial}h_DW_D\)。
BCR14 已证明其真实外部平均满足 \(E T_h^2\le4V_R\bar Y(K)\)。因为 \(h_D\ge p_1\)，逐点有
\[
 \sum_{\substack{D<D'\\D,D'\in\mathcal D_\partial}}W_DW_{D'}
 \le p_1^{-2}\sum_{D<D'}h_Dh_{D'}W_DW_{D'}
 \le (2p_1^2)^{-1}T_h^2 .
 \tag{BCO16}
\]
此步只是已审 BCR14 的非负质量推论；不把去掉同色约束误当成下界。乘回 \(Z_\Lambda/V_R\)，用 BCR19 在同一原 \(P\) 下的 \(E[Z_\Lambda\bar Y]\le c_pB315^{1/4}\)，其中 \(c_p=\sqrt2/p_{\rm D}\)，得到
\[
 0\le\mathcal U_R^\Lambda(\infty)\le
 M_B:=\frac{2c_pB315^{1/4}}{p_1^2},
 \qquad
 0\le\mathcal L_R^{{\rm col},\Lambda}\le M_B/2 .
 \tag{BCO17}
\]
不对两个有相关性的随机量分别取均值；整个估计在原 \(Z_\Lambda\,dP\) 权重里进行。\(B=0\) 时结论为零质量恒等式。

因此所有 \(t\ge0\) 有以下明确截断费用：
\[
 \ell_{\beta_c}(t)\mathcal U_R^\Lambda(t)
 \le\mathcal L_R^{{\rm col},\Lambda}
 \le \tfrac12\mathcal U_R^\Lambda(t)
       +M_B\ell_{\beta_c}(t).
 \tag{BCO18}
\]
右侧是把 \(c\le t\) 区域用 \(\ell(c)\le1/2\) 控制，\(c>t\) 区域用 \(\ell(c)\le\ell(t)\) 控制。它是这个加权割边证书的尾预算，而不是 \(\Xi\) 或 \(\mathcal J\) 的尾预算。

沿任一已经指定、在同一原 law／selector 合同下的无界尺度族 \(\mathscr R\)，允许任意指定的 deterministic pool gates \(\Lambda_R\)。若
\(\mathcal L_R^{{\rm col},\Lambda_R}\ge\eta>0\) 最终成立，选固定有限整数 \(t\) 使 \(M_B\ell_{\beta_c}(t)\le\eta/2\)，BCO18 给
\(\mathcal U_R^{\Lambda_R}(t)\ge\eta\) 最终成立。反过来，固定 \(t\) 上 \(\mathcal U_R^{\Lambda_R}(t)\ge u>0\) 保证 \(\mathcal L_R^{{\rm col},\Lambda_R}\ge\ell_{\beta_c}(t)u\)。所以
\[
 \liminf_{\mathscr R}\mathcal L_R^{{\rm col},\Lambda_R}>0
 \quad\Longleftrightarrow\quad
 \text{某个固定 }t<\infty\text{ 满足 }
 \liminf_{\mathscr R}\mathcal U_R^{\Lambda_R}(t)>0 .
 \tag{BCO19}
\]
这是该具体割边证书的充要条件，没有把右侧列为实际响应正性的必要条件；实际颜色概率可以严格大于有限割边下界。

粗化为单一增长门槛 \(t_R\to\infty\) 的下界，则始终满足
\[
 0\le
 \ell_{\beta_c}(t_R)\mathcal U_R^{\Lambda_R}(t_R)
 \le M_B\ell_{\beta_c}(t_R)\longrightarrow0 .
 \tag{BCO20}
\]
因此固定 \(B\) 下，单靠“门槛最终覆盖更多 pair”不能保住这个最坏割边费用的正下界。BCO20 不意味着 \(\mathcal L^{\rm col}\) 趋零，更不意味着 \(\Xi,\mathcal R,\mathcal J\) 趋零。

真正可用的充分接口是：若同一实际族、原 priors、原 \(j_R\) 和指定 gates 满足
\[
 \liminf_{\mathscr R}\mathcal U_R^{\Lambda_R}(t_0)\ge u_0>0
 \quad\text{对某固定 }t_0<\infty,
 \quad\text{则}\quad
 \liminf_{\mathscr R}\mathcal J_R^{\Lambda_R}
 \ge
 \frac{p_{\rm D}^2p_1^2u_0}{1+e^{2\beta_c t_0}}>0 .
 \tag{BCO21}
\]
这里仍须有 BCR3 的 padding 范围。该假设包含真实选择质量与边界几何的相关性；本稿没有证明它。它不需要新增 Binder collapse 假设，但也不制造这样的正质量尺度族、与任何既有 collapse 族的交集或 native Gaussian 正信号。

## 8. 费用的有限图精确校准与已排除的捷径

取 \(H\) 为两条各有 \(m\) 个顶点的轨道及 \(m\) 条对应横档组成的有限 ladder，全部边耦合为同一 \(J>0\)。事件 \(\Omega=\omega\) 为两条轨道全部打开、横档全部关闭，具有正概率；此时 \(\omega\) 恰有两个分量。商图是两个顶点间的 \(m\) 条边，最小割边数为 \(m\)，BCO6 直接给
\[
 \mathcal B_H(q_{D_1}=q_{D_2}\mid\Omega=\omega)
 =\frac{2e^{-Jm}}{2e^{-Jm}+2e^{Jm}}
 =\ell_J(m).
 \tag{BCO22}
\]
这是两个同色赋值与两个异色赋值的手算，不是枚举程序。它说明 BCO9 的下界在这个有限图类别内精确，且即使固定 \(J>0\)，也不存在只删除颜色条件、完全不付代价的通用同色下界常数。Ladder 是简单、最近邻格点可嵌入图；但将它取 \(J=\beta_c\) 仍只是有限自由图校准，绝不成为原无限临界模型或实际 IRM 保留族的反例。该特定 \(\Omega\) 事件的原概率也没有尺度一致下界。

这排除了三个未经支付的推法：给定 \(\Omega\) 后把颜色重抽成独立公平币；对 BCO6 直接使用 ferromagnetic 正相关；只凭两个不同的大触边分量就声称它们有无费用的同色质量。后一几何信息仍可在 BCO12 中使用，但需要实际割边费用，或另一份对真实条件颜色律更强的证明。

本稿的下界并不排除别的结构条件，例如多分量质量分散时由两种颜色的确定性计数得到的下界。BCR12–14 已含相应同色二次型代数；本稿不把那种直接重排重命名成新定理。割边证书也未必最优：真实同色概率可大于 \(\ell_J(c)\)，所以缺少固定割边受控质量不是实际正响应不可能的证明。

## 9. 原法、完整源和推论方向的最后检查

BCO5 只在外部有限自由图使用自旋配分函数；原 selected 根的权重仍是 BCR24–25 的真实分解。生成 prior 只按 BCR 的源配分恒等式取消一次，目标 prior 不变，内部 integers 与 \(j,W_E\) 在积分中保留。临界应用使用实际条件期望，不写无限 current 或 spin 配分比。

固定 \(R\) 下 \(\sum_z w_R(z)<\infty\)，每个 realized \(K\) 有限，触边分量数量有限，各 pair 和至多 \(W_R^2/2\)，且 \(Z\le BW_R/\lambda_{B,R}\)。因此有限 component／source subsums、原双 prior 的恢复及上述正积分均有固定尺度支配。BCO10 在已经构造的 limiting original exterior law 中证明，\(j_R\) 也在这个原 law 上按原规则定义；没有声称随有限盒变化的 cap／guard 等号事件连续。只有恢复完整支持与原 source normalization 后，才在 BCO17–21 中使用 BCR 的原全实尺度矩。

如需保留 BCR 的误差比较，在同一 gate 上由 BCR20、22 与 BCO13 仅得根路线的
\[
 \mathcal R_R^{\Lambda_R}
 \le \mathcal U_R^{\Lambda_R}(\infty)
       -\mathcal L_R^{{\rm col},\Lambda_R}+\varepsilon_R,
 \qquad \varepsilon_R=O(BR^{-1/6}).
 \tag{BCO23}
\]
该式没有上界 \(\mathcal J_R\)，而 BCO15 是相反方向的充分下界。原全 pool 中其他分量、最优 Gaussian predictor 和 selected \(E_NU^2\) 没有被舍弃成根响应。

观察者仍只有原 \(\beta\) 和原 \(E_\beta\) 上的两份 Gaussian 记录。原 \(\alpha_R\)、unit noise、实际源强与 \(\lambda_{B,R}\) 都不改变，\(K,\Omega,q\) 不加入观察信息。BCO21 是混合响应系数的条件下界，不是新 Gaussian projection 定理；尤其 \(\alpha_R=0\) 时不由它主张正观察信号。归一到 \(jP/m\) 只允许 \(m>0\)，且必须把质量 \(m\) 乘回原未归一化费用；本文没有以这样的归一化消除任何成本。

## 10. 归属、独审请求与未解决目标

旧 CFK 负责原 current-to-color-to-spin 的耦合、等价局部双自旋构造与完整临界通行；BCR 负责原完整根条件化、真实 exterior law、加权边界 pair、原实际 selector 范围及两个消失误差；RPF 负责同一观察实验中的 genuine parity padding。它们的完整正文／匹配审稿按本人实际读域采用；来源作者或旧审者的更深读域不转给我。

本稿的新工作是把该真实 joint law 的 closed-edge 权重完整保留，得到 BCO4–10 的条件颜色律与有限割边 odds；把它放回原 \(Z_\Lambda/V_R\) 权重得到 BCO12–15；再以已审原预算得到 BCO17–21 对这个具体证书的量化条件与限制。有限 Gibbs 翻色和非负积分是通用初等工具；不作全仓库或文献优先权声明。BCO16、23 是旧 BCR 合同在当前量上的明确推论，没有新增祖先票。

独立非作者审查应完整覆盖 BCO1–23 及全部未编号论证，特别检查：

1. 原双 priors、重复 marks、完整 \(\mathscr K\)、真实 \(Z_\Lambda\) 与只限 BCR3 的 pool padding 适用域。
2. BCO4 各 closed/open edge 因子、BCO5 的第一自旋计数及 BCO6 的符号和参数。
3. BCO7 的翻色方向、BCO8 的有限并集／可测选择、BCO9 的两侧 odds 和 finite-ladder 精确性。
4. BCO10 的无限图局部 Gibbs／coin 比值、零概率全图条件化的处理及完整组件前提。
5. 同一个实际 exterior marginal 与原选择权重的积分顺序、无序 pair 和两种独立的费用 \(p_1^2,\ell_{\beta_c}\)。
6. BCO16–20 的非负上界、常数 \(M_B\)、增长割边门槛和充要条件只针对本证书的量词。
7. 固定／变化 pool gates、完整 Gaussian 与原 \(\lambda_B\)、全实尺度及仍然条件性的正响应接口。
8. 全部退化、支持、历史／角色、来源归属与禁止反用下界证书的非结论。

这份作者稿还没有独立 verdict。尺度一致的实际 \(\mathcal U_R^\Lambda(t_0)\) 正质量、该路线是否能支付真实 attachment 选择、native conversion、正第四亏损、固定纯幂指数、唯一 full-mesh 非高斯场及完整共形协变仍未解决。对 DGT 没有访问；BFV/WPV 只在已接收 BCR 的旧索引／scope 文字中见到名称，未读取其候选或推导。原题 **OPEN**。

[BCR]: ../sources/BCR-main.md
[BCR-R]: ../sources/BCR-review.md
[CFK]: ../sources/CFK-main.md
[CFK-R]: ../sources/CFK-review.md
[RPF]: ../sources/RPF-main.md
[RPF-R]: ../sources/RPF-review.md
