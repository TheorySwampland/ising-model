# 第十五批：真实应力倾斜、三点平方能量与原双电流删除响应

2026-10-08 UTC。独立研究单元 Ising 3.3.5。

**原题尚未解决。** 本批在原模型上闭合了一层实际条件接触压强，定量识别了同一 SQ 上的三点非线性响应与四阶缺陷的平方能量，取得原 sourced-plus-vacuum 分量的删除协方差恒等式，并把原接受几何中的深度成本改写成可优化的门束树成本。四条主线均有完整非作者复核。严格正的磁化非 Gaussian 幅度、剩余应力预测源的实压强和全网格固定幂共形 law 仍未证明。

完整题面仍是 [problem.md](../input/problem.md) 所规定的同一个最近邻、零场、临界三维无限自由态：一个固定纯幂规范、全部实网格的非零强 S′ 概率 law、全部 Schwartz 混合矩、标量 OS 与聚类、非 Gaussian 性、单位 Riesz 二点及完整有限可容 Möbius 协变。下文的有限图恒等式、选定 SQ 的预算或条件核极限均保持各自量词。

## 1. 本批结果与来源入口

| 研究线 | 本批已证结果 | 完整证明与独立复核 | 尚需原模型输入 |
| --- | --- | --- | --- |
| MT：实际应力源 | 在未知预测压强的真实实倾斜下，接触方差自平均；压强差趋于严格正的二次式；全部奇记录边缘 TV 趋零，非零倾斜时完整配置 KL/TV 有精确非零极限 | [MT 主稿](../work/metric-pressure-response.md)、[MT 独审](../work/metric-pressure-review.md) | 真正奇边缘二次加四次预测源的正负实压强；相应倾斜预测方差 |
| TE：三针响应 | 三针完整线性回归系数为正；三点增益等价于一个四阶缺陷平方能量，含显式误差及全部接触/尾部预算 | [TE 主稿](../work/three-pin-response.md)、[TE 独审](../work/three-pin-review.md) | 正的极限平方能量；固定纯幂全 law 或明示的核收敛 |
| NW：原双电流 | 正确删除 Gaussian 通道的 likelihood、真实 filtering 漂移、四阶删除恒等式及 two-visit 精确余项；同 SQ 的平均删除 HS 预算 | [NW 主稿](../work/native-witness-response.md)、[NW 独审](../work/native-witness-review.md) | 真实 Ising 输出的 chi-square、指定命中子和正漂移、正 native 可测见证 |
| AG：原接受几何 | 固定稀释核下的门束树指数预算、最终记录内的免费树优化、真实余项；事后免费选择稀释比例有对数发散反例 | [AG 主稿](../work/accepted-depth-response.md)、[AG 独审](../work/accepted-depth-review.md) | 优化后原平均树成本与全部局部消息的严格余量 |
| NL：两线连接 | 三点核等于固定端点原 sourced-plus-vacuum 分量删除协方差的平均，完整保留重复根与 outer-first 限序 | [NL 补充](../work/three-pin-native-link.md)、[NL 非参与者独审](../work/three-pin-native-link-review.md) | 原平均平方的正幅度；不能替换 native odd 几何或真实 likelihood |

每条线的作者来源和审查来源分别保存为 [MT source](../input/metric-pressure-source.json)、[MT review source](../input/metric-pressure-review-source.json)，[TE source](../input/three-pin-source.json)、[TE review source](../input/three-pin-review-source.json)，[NW source](../input/native-witness-source.json)、[NW review source](../input/native-witness-review-source.json)，[AG source](../input/accepted-depth-source.json)、[AG review source](../input/accepted-depth-review-source.json)。整体来源范围、身份核验与实际运行分别见 [batch15-source.json](../input/batch15-source.json)、[source-binding audit](../input/batch15-source-binding-audit.json)、[check integration](../input/batch15-check-integration.json)。身份核验不扩大数学阅读声明。

## 2. MT：在真实倾斜下分离严格正的条件接触压强

### 2.1 原变量及上一批留下的困难

令 \(\mu\) 为原临界无限自由态。固定非零无迹方向 \(u\in\mathbb R^3\)，\(\sum_i u_i=0\)，及非零实 Schwartz 函数 \(h\)。对所有实 \(N\ge1\) 定义每条无向边只计一次的源
\[
 b_{N,\{x,x+e_i\}}=\frac12N^{-3/2}u_i
       [h(x/N)+h((x+e_i)/N)],\qquad
 F_N=\sum_e b_{N,e}\sigma_e.
\]
全 Schwartz 可和性使固定 N 的 F 有界；无迹及立方对称给 \(\mu F_N=0\)。以全体奇子格自旋生成的 sigma-field \(\mathcal O\) 条件化，记
\[
 M_N=\mu(F_N\mid\mathcal O),\qquad I_N=F_N-M_N.
\]
给定奇子格，偶点自旋精确独立。若 \(H_x\) 是偶点 x 的六邻居和，\(m_x=\tanh(\beta_cH_x)\)，\(B_{N,x}=\sum_{y\sim x}b_{N,xy}\sigma_y\)，则
\[
 M_N=\sum_{x\ {\rm even}}m_xB_{N,x},\qquad
 V_N=\mu(I_N^2\mid\mathcal O)=
       \sum_{x\ {\rm even}}(1-m_x^2)B_{N,x}^2.
\]
上一批 [RR](../work/residual-recovery-response.md) 已给条件 log-Laplace 的确定界，并把 F 的正负实 Laplace 有界性精确转成 M 的同参数有界性。这个等价没有证明任一边有界。本批没有将它当作现成指数矩。

### 2.2 弱多体 DLR 引理支付未知全局权

原临界 plus 磁化 \(m_c(R)\to0\) 与 Gibbs 唯一性作为已发表输入，来自 Aizenman–Duminil-Copin–Sidoravicius，[arXiv:1311.1937v3](https://arxiv.org/pdf/1311.1937v3) 的最近邻应用及 Appendix B。作者及非作者审查均直接核读了采用范围；没有输入临界磁化的未知衰减率。

若对原规格加入任意实有限范围多体势 \(\Psi\)，且
\[
 \delta_{\rm loc}=\sup_z\sum_{A\ni z}\|\Psi_A\|_\infty,
\]
则对支撑于固定 \(S\subset\Lambda_a\) 的局部 f、任意外边界 \(\tau\)，有
\[
 \left|\gamma_{\Lambda_R+x}^{\Psi,\tau}(f_x)-\mu f\right|
 \le 2\|f\|_\infty
       [|S|m_c(R-a)+|\Lambda_R|\delta_{\rm loc}].
\]
未扰动核通过 plus/minus 单调耦合比较；扰动核通过真实有限盒插值比较，包含全部与盒相交的多体项。扰动后的模型无需铁磁。再条件到完整盒外，可控制与任意有界外记录的协方差，继而控制全 Schwartz 加权局部平均的方差。

本批把这个引理直接用于真实归一化混合倾斜
\[
 \nu_N^{t,\lambda}(d\sigma)=
 \frac{e^{tM_N+\lambda I_N}}{\mu e^{tM_N+\lambda I_N}}\mu(d\sigma).
\]
因为 \(tM+\lambda I=\lambda F+(t-\lambda)M\)，真实局部势既包括边源，也包括全部六邻居 star 源。在固定实参数紧集内，局部势强度为 \(O(N^{-3/2})\)。即使全局配分函数很大，条件核中的盒外常数仍精确约掉。这一步保持真实奇边缘的多体结构。

### 2.3 自平均、压强差和全部条件矩

定义
\[
 \chi=\frac12\mu\!\left[(1-m_0^2)
       \left\{\sum_i u_i(\sigma_{e_i}+\sigma_{-e_i})\right\}^2\right]
       \|h\|_2^2.
\]
原有限能量给
\[
 \chi\ge \operatorname{sech}^4(6\beta_c)|u|^2\|h\|_2^2>0.
\]
本批证明 V 在所有固定 \((t,\lambda)\) 参数紧集的真实倾斜下一致自平均到 \(\chi\)。一个显式误差是
\[
 \epsilon_N(R)=N^{-1}+
 \sqrt{m_c(R-1)+R^3N^{-3/2}+(R/N)^3}.
\]
例如 \(R=\lfloor N^{1/4}\rfloor\) 使误差消失，不需要知道 \(m_c\) 的速率。

条件 logcosh 展开还有确定余项
\[
 K_N(\lambda):=\log\mu(e^{\lambda I_N}\mid\mathcal O)
 =\frac12\lambda^2V_N+O_T(N^{-3/2}),\qquad
 0\le K_N(\lambda)\le C_T.
\]
因此在真实预测倾斜下可合法取期望、指数和 log，得到
\[
 \boxed{\quad
 \log\mu e^{tM_N+\lambda I_N}-\log\mu e^{tM_N}
 \longrightarrow \frac12\lambda^2\chi.
 \quad}
\]
收敛对固定实参数紧集一致，且沿全部实 N。特别地，使用 RR 的逐配置 \(\|M_N-M_N^0\|_\infty=O(N^{-1/2})\)，有
\[
 \boxed{\quad
 \log\mu e^{tF_N}=
 \log\mu e^{tM_N^0}+\frac12t^2\chi+o(1).
 \quad}
\]
\(M_N^0\) 是真实奇边缘上的二次加四次源，四次部分保留其负公共系数。两个 log 本身可能同时发散；本批识别的是它们的有限差。

此外，在 \(\nu_N^{t,\lambda}\) 下，\(I_N\) 趋于 \(N(\lambda\chi,\chi)\)，且所有固定阶矩收敛。给定完整 \(\mathcal O\) 的实矩母函数在 L1 中趋于相应 Gaussian 常数；可以乘上任意随 N 变化、\(\mathcal O\) 可测且绝对值至多一的变量。稍大实参数处的确定条件指数界支付了 UI，无需先假设 M 紧或有极限。

### 2.4 整个奇记录与整个配置的不同极限

设 \(P_N^t\propto e^{tF_N}\mu\)，\(Q_N^t\propto e^{tM_N}\mu\)。精确边缘密度给
\[
 \|P_N^t|_{\mathcal O}-Q_N^t|_{\mathcal O}\|_{\rm TV}\to0.
\]
这涉及全部奇记录，不只是任意固定有限个坐标。另一方面，完整密度为
\(L_N=\exp[tI_N-\Delta_N(t,t)]\)，其中 \(\Delta_N(t,t)=\log\mu e^{tF_N}-\log\mu e^{tM_N}\) 是前述压强差。该密度的所有固定实 p 矩都有显式极限。由 p=2 的 UI 与真实条件均值，得到
\[
 D(P_N^t\Vert Q_N^t),\ D(Q_N^t\Vert P_N^t)\to\tfrac12t^2\chi,
\]
\[
 \|P_N^t-Q_N^t\|_{\rm TV}
 \to 2\Phi_{\rm std}(|t|\sqrt\chi/2)-1.
\]
这些比较对象始终为 P 与 Q，不是其中任何一个与原 \(\mu\) 的完整 TV。

**剩余应力缺口具体不变。** 在真实 P 下的全方差仍包含
\(\operatorname{Var}_P(M_N+J_N(t))\)。虽已证明 \(J_N(t)\to t\chi\) 于 L2，未知 \(\operatorname{Var}_P M_N\) 使交叉协方差仍不能直接忽略。对均匀实压强差极限求两次导数也未经证明。MT38–40 还在同一个原临界 law 内以线性磁化源展示：局部势趋零及局部稳定可以和发散的全局 Laplace 同时成立；这只是方法范围检验，未否定原无迹应力目标。

## 3. TE：三点非线性响应的平方能量识别

### 3.1 采用的原源与同行贡献

在原无限自由态取完整 Gaussian 权
\[
 w_x=e^{-|x|^2/(2R^2)},\quad W=\sum_xw_x,\quad
 X=\sum_xw_x\sigma_x,\quad F_i=\mu(X\sigma_i),\quad
 \lambda=F_0,\quad V=\mu X^2,
\]
\[
 r_R=\frac{V}{\lambda W},\qquad
 \delta_R=-\frac{\kappa_4(X)}{2V^2},\qquad \nu_R(i)=\frac{w_i}{W}.
\]
半径始终属于既有同一 SQ 序列。空间输入保持 \(W\asymp R^3\)、\(cR^{3/2}\le\lambda\le CR^2\)、\(c\le r_R\le1\)、\(F_i\le\lambda\)、红外界及 SQ 包络。

本批完整读取并按用途重建 unit 3.3.2 的 [TP](https://github.com/TheorySwampland/ising-model/blob/472fd74f18c1200ea51e901e61199aec39289567/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/infinitesimal-erasure-three-pin-energy.md) 与独审，以及 unit 3.3.3 的 [SB](https://github.com/TheorySwampland/ising-model/blob/472fd74f18c1200ea51e901e61199aec39289567/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/square-root-scale-binder-cubic.md) 与独审。TP 提供无穷小完整 erasure 的三针系数与完整三自旋投影恒等式；SB 提供所用空间包络和弱 L4 预算。它们不登记为本 unit 的新发现。

记 \(U(x,i,j,k)=-\kappa_4(\sigma_x,\sigma_i,\sigma_j,\sigma_k)\ge0\)，\(U_X=\sum_xw_xU(x,i,j,k)\)，并定义
\[
 Z_R(i,j,k)=\frac{W}{\lambda^2}U_X(i,j,k),\qquad
 J_3(R)=\frac1{6r_R}\int Z_R^2\,d\nu_R^{\otimes3}.
\]
J 保留全部有序重复标签。K 为 TP 的三个不同无序针的完整非线性增益之和：
\[
 K_3(R)=\frac1{\lambda^3V}
       \sum_{i<j<k}w_iw_jw_k\Delta_{\{i,j,k\}}.
\]

### 3.2 三针特殊的正回归与精确背景对比

对三个不同针 T，记线性回归系数 \(b=G_T^{-1}F_T\)。本批证明
\[
 w_i\le b_i\le F_i^{H\setminus(T\setminus\{i\})}\le F_i\le\lambda.
\]
关键是给定其余两个自旋后的奇函数恰好处于两维线性空间，FWL 因此成为条件协方差的精确加权平均。下界用条件铁磁 FKG；上界用 Ding–Song–Sun [arXiv:2107.09243v3](https://arxiv.org/html/2107.09243v3) Theorem 1.1 对任意 signed 背景、无穷 pin 的半跃迁比较。只使用 covariance 推论再除条件方差不能给出所需界。这个证明特属于其余两个针，不外推为任意大 mask 的系数符号。

令其余两针乘积为 \(\tau=\pm1\)，\(a_\pm\) 为在这两个背景类中的单针半跃迁，\(d_\pm=E[\mathbf1_{\{\sigma_j\sigma_k=\pm1\}}\operatorname{Var}(\sigma_i\mid\sigma_j,\sigma_k)]\)，\(d=d_++d_-\)。方差的条件仍是两个完整背景自旋。完整非线性增益准确等于
\[
 \Delta_T=\frac{d_+d_-}{d}(a_+-a_-)^2.
\]
相应 cubic residual 的范数和内积满足 \(\rho_T=4d_+d_-/d\)、\(h_T=\rho_T(a_+-a_-)/2\)。没有证明 \(a_+-a_-\) 的普适符号。

TP 的精确代数给 \(h_T=-U_X+C_T\)，其中
\[
 C_T=2\sum_{\ell\in T}b_\ell G_{\ell m}G_{\ell n}\ge0.
\]
新回归符号使上侧误差中的交叉项可以按正确方向丢弃。有限能量控制全部 Gram 逆，重复线性腿仍按真正的物理标签处理。

### 3.3 定量识别与所有接触

本批得到不对称但更准确的双侧估计
\[
 \boxed{\quad
 J_3-C(\delta_R^{1/3}R^{-1/2}+R^{-3/2})
 \le K_3\le J_3+CR^{-1}.
 \quad}
\]
并有
\[
 \frac23r_R^3\delta_R^2\le J_3\le C\delta_R^{2/3}.
\]
因此 K 与 J 沿同一 SQ 之差趋零。上式没有给独立于 \(\delta_R\) 的正下界。

误差的来源可逐项追踪：平方校正 \(\int\widehat C^2=O(R^{-1})\)，Gram 修正 \(\int Z_R^2G_{ij}^2=O(R^{-3/2})\)，特征重复标签能量 \(O(R^{-3/2})\)，混合校正由 Cauchy–Schwarz 给 \(O(\delta_R^{1/3}R^{-1/2})\)。SB 弱 L4 蕴含对任意事件 A 的 \(\int_AZ_R^2\le C\nu_R^3(A)^{1/2}\)，不需要相关量之间独立。

隐藏源 x 的近接和尾部也被单独支付。若去除 \(|x|>MR\) 以及 x 距任一针小于 \(\epsilon R\) 的源项，则
\[
 \|Z_R-Z_R^{\rm cut}\|_{L^2(\nu_R^3)}^2
 \le C(\epsilon+R^{-1}+e^{-cM^2}).
\]
任意针对的 \(\epsilon R\) 碰撞条带能量为 \(O((\epsilon+R^{-1})^{3/2})\)，特征尾部为 Gaussian 小量。没有事先删去 x=i、j、k 的原重复项。

嵌入连续坐标的有限能量测度因此紧；其任意弱极限对标准 Gaussian 三重积绝对连续，密度有统一弱 L2 界。独审补全了紧集、零边界邻域及内正则性的传递细节。这里获得的是能量测度子极限，不是磁化场 law 的存在或唯一性。

若另行假设 TE26 中明确的二、四点核在离对角紧集上局部一致收敛到连续 \(g,u\)，则
\[
 K_3,J_3\longrightarrow
 \frac1{6r_\infty}
 \int\left[\int u(x,x_1,x_2,x_3)\,d\nu_\infty(x)\right]^2
             d\nu_\infty^{\otimes3}(x_1,x_2,x_3).
\]
独审以两个独立求和的隐藏源和三个特征组成五标签 Riemann 和，核对平方及撤去截止的次序。两个隐藏源可以彼此重合。核收敛假设和正的最终平方积分仍需证明。

### 3.4 NL：平方能量对应哪一个原删除实验

本批另把 TE 与 NW 的有限原恒等式接起来。固定 \(F_k>0\)，先以 \(w_xG_{xk}/F_k\) 抽样端点 x，再取 sources 为 \(\{x\}\triangle\{k\}\) 与空集的两条原 current 的完整根分量 C，记其 law 为 \(\mathcal Q_{X,k}\)。将 NW18 乘回 V 后对 \(X+\varepsilon\sigma_k\) 极化，得到
\[
 \boxed{\quad
 E_{\mathcal Q_{X,k}}B_C(i,j)
 =\frac{U_X(i,j,k)}{2F_k},\qquad
 Z_R(i,j,k)=\frac{2W_RF_{R,k}}{\lambda_R^2}\beta_{R;k}(i,j).
 \quad}
\]
第一式为有限图恒等式；第二式的 \(\beta_{R;k}\) 严格定义为固定 R 后，原自由外盒有限分量删除平均的极限。实际无限态没有无前提使用一个尚未构造的完整无限分量 law。

由此 J 是**原删除响应平均的平方**的加权三重和；它不是删除响应平方的平均。x=k 时保留带物理根的 double-vacuum 通道；\(w_k=0<F_k\) 时直接抽样 law 仍合法，但不能称为原 \(\mathcal Q_X\) 对零概率端点事件的条件 law；\(F_k=0\) 时不定义零分母。重复特征、单边孤立根和有序两倍系数均在 [NL](../work/three-pin-native-link.md) 及独审中检查。

native_witness 先向 root 提供此连接，root 独立重推并提出成稿任务，accepted_depth 完成实际 law 和限序核对，spectral_coercivity 作未参与连接提出的独审。[NL source](../input/three-pin-native-link-source.json) 与 [NL review source](../input/three-pin-native-link-review-source.json) 保存完整贡献、冻结对象和初稿缺加号的修复记录。不主张更早公开优先权，不增加正幅度或真实 Gaussian chi-square 结论。

## 4. NW：原双电流删除律的真实信息量

### 4.1 正确的删除观测与负平方项

在有限零场铁磁图上，\(X=\sum_xb_x\sigma_x\)，\(b_x\ge0\)，\(V=EX^2>0\)。本节重新以这个有限源定义 \(F_i=E(X\sigma_i)\)、\(\delta=-\kappa_4(X)/(2V^2)\)，并记 \(q(C)=\sum_{i\in C}q_i\)。原 ordered source-plus-vacuum 根分量 C 的概率为
\[
 \mathcal Q_X(C)=\frac{W_X(C)a_C^2}{V},\qquad
 a_C=\frac{Z_{\Lambda\setminus C}(0)}{Z_\Lambda(0)}.
\]
重复端点取消的是 parity source，物理根仍保留。删除协方差矩阵记 \(B_C=G-G^{\Lambda\setminus C}\)，删域矩阵在 C 上补零。只有逐项 \(0\le B_C(i,j)\le G_{ij}\) 被使用，没有假定 B 半正定。

对实际完整 Gaussian 观测，删域 alternative 在 C 内必须为纯噪声，在 C 外才是删域 Ising 信号。它相对于原输出的 likelihood 是
\[
 D_C=e^{tq(C)/2}\frac{r_C(h)}{a_C},\quad
 r_C(h)=\frac{Z_{\Lambda\setminus C}(h)}{Z_\Lambda(h)},\quad
 \Xi_C(t)=E D_C^2=1+\chi^2(P_t^{\Lambda\setminus C}\Vert P_t).
\]
把 C 内换成独立公平 spin 信号会改变此式。有限 signed 场 covariance 分解由 peer CL 的精确原式重建；signed ghost 只作绝对收敛的代数 switching，不当作概率 law。

实际平均 posterior 剩余方差（MMSE）为 \(E\operatorname{Var}(X\mid Y_t)=V E_{{\cal Q}_X}[e^{-tq(C)}\Xi_C(t)]\)。hard-minus-Gaussian 比较还包含避免 hard set 的真实负平方项。在零 Gaussian 强度下，三点路径、中心单源、两端点为硬观察集、两边 \(\tanh J=1/3\)，给硬预测增益 \(1/5\)、增强命中 \(17/81\)，差为 \(4/405\)。这个校准显示相关负校正不能省略。

### 4.2 精确删除协方差与 two-visit 余项

本批在原 law 上证明
\[
 \boxed{\quad
 E_{{\cal Q}_X}B_C(i,j)
 =-\frac{\kappa_4(X,X,\sigma_i,\sigma_j)}{2V}.
 \quad}
\]
收缩得到 \(E_{{\cal Q}_X}[V-V_{\Lambda\setminus C}(b)]=\delta V\)。对任意非负率 q，定义
\(\Gamma_C(q)=\|\sqrt{D_q}B_C\sqrt{D_q}\|_{\rm HS}^2\)，还有
\[
 \boxed{\quad
 E_{{\cal Q}_X}[q(C)^2+\Gamma_C(q)]
 =\frac2V F^{\mathsf T}D_qGD_qF.
 \quad}
\]
逐点形式为
\[
 \mathcal Q_X(i,j\in C)+E_{{\cal Q}_X}[B_C(i,j)^2]
 =\frac{2F_iG_{ij}F_j}{V}.
\]
对角即 \({\cal Q}_X(i\in C)=F_i^2/V\)；非对角的第二项是原 two-visit 上界遗漏的精确非负余项。证明分别核对了 signed-field covariance 的二阶微分、真实 filtering generator 和零场 MMSE 二阶导数。

对同一 SQ 原 Gaussian 源 \(q_i=w_i/\lambda_N\)，原删除矩阵平均满足
\[
 \limsup_{L\to\infty}
 E_{{\cal Q}_{N,L}}\Gamma_{L,C}(q_N)
 \le C\min\{\sqrt{\delta_N},(N^2/\lambda_N)\delta_N^{2/3}\}.
\]
这里固定 N 后先取真实自由外盒 L 的极限，率仍由规定无限态 \(\lambda_N\) 归一。证明以 GKS 和四阶恒等式控制平均删除的一阶质量，再用同 SQ 的弱尾截断。没有新建一个无前提的无限完整 current 分量 law。

### 4.3 下一项真正未付的信息成本

Gaussian 协方差参照的 KL 可由 \(t^2\Gamma_C/4\) 控制；这项参照结论不能替换真实 Ising 输出的 \(\Xi_C\)。其真实 derivative 为
\[
 \Xi_C'(t)=E[D_C^2\sum_i q_i(m_i^{\Lambda\setminus C}-m_i)^2],
\]
其中删去坐标上的磁化取零。平均 HS 小量尚未支付这个真实似然平方权。

原 native 几何 S 必须来自一条 sourced current 的 marked odd component，与上述 Q 的双电流完整占据分量有别。独立的新自旋/noise 样本下，S 在完整 Gaussian 记录后的信息增益已被界为初始预算 \((2\delta-\delta^2)V\) 加上指定命中子和的真实正漂移积分。该公式首先在有限图、有限观测集成立；原无限 native 源需按既有定位接口传递，前述 HS 的 outer-first 界本身不替代此传递。一般指定子和的曲率非正、该积分小量及原 native 正见证仍未证。有限浮点搜索没有找到可靠正曲率候选，也没有提供普适符号证明。

## 5. AG：在原接受测度内优化树，保留参数选择的成本

本节沿用 NR/AC/AD 的符号，与 §3 的 \(r_R\) 区分：\(\mu_A\) 是原两 sourced currents 的未归一不连接分量权，质量为 \(1-r_A\)，不是条件归一后的新源 law。令 \(O\) 为两份 current 各自奇边集合的并，包含双奇边；内部正双偶边用固定 \(0<\eta<1\) 独立稀释，O 全部保留。NR 的准确 reserve 等式为
\[
 \int(R_\eta-1)\,d\mu_A=r_A-r_{A,\eta}.
\]

### 5.1 固定核下的门束树指数预算

收缩最终分量 L 的 O 分量。相邻收缩顶点间若有 m 条正双偶边，其开门概率为
\(s_\eta=1-(1-\eta)^m\)，成本 \(c_\eta=-\log s_\eta\)。对含根树 \(\tau\)，记总门成本 \(\Lambda_\eta(\tau)\)，所捕获跨分量接触总量 \(T_\tau\)，总接触 \(T_{\rm all}\)，以及 \(a_\eta=2(1-\eta)\)。本批证明
\[
 R_\eta\ge1+e^{-\Lambda_\eta(\tau)}(e^{a_\eta T_\tau}-1).
\]
由于这些逐点下界都属于同一个固定 \(R_\eta\)，可以根据最终记录自由选树。定义
\[
 \mathcal L_\eta=\min_\tau
       [T_{\rm all}-T_\tau+\Lambda_\eta(\tau)/a_\eta],
 \qquad 0\le\mathcal L_\eta\le T_{\rm all}.
\]
得到全部深度的原指数预算
\[
 \boxed{\quad
 \int\{e^{a_\eta(T_{\rm all}-\mathcal L_\eta)}-1\}\,d\mu_A
 \le r_A-r_{A,\eta}.
 \quad}
\]
共用树前段只支付一次，多条并行门的正确概率保留。Harris 用于辅助独立稀释标签；未对原 current 擅用 FKG，也未将互相重叠的捕获事件当作独立。

与原 AD 的全部局部消息 \(\mathsf C_H^\pi\) 接合，在 AC 的好历史内仍需控制
\[
 \mathcal R_{\eta,\epsilon}^{\rm tree}
 =\int_{G_\epsilon}(\mathcal L_\eta+\mathsf C_H^\pi)\,d\mu_A.
\]
原有限临界模型的准确响应下界成为
\[
 r_A\ge
 \frac{[h_A-2\mathcal R_{\eta,\epsilon}^{\rm tree}-2\epsilon]_+}
      {1+2/a_\eta-2\epsilon}.
\]
例如固定 \(\eta=1/2\) 时分母为 \(3-2\epsilon\)，不再随裸深度增长。优化后树成本与全部消息没有被证明小；部分域相关函数也没有移到更有利的最终域。

### 5.2 免费事后选稀释比例为何失败

在合法有限路径的空 parity、重复物理根纤维上，若看完占据深度 d 后选择 \(\eta=d/(d+1)\)，未归一原预算的比值准确为
\[
 S_n=1+\sum_{d=1}^{n-1}\frac{d^d}{(d+1)^{d+1}}
     =\frac1e\log n+O(1)\longrightarrow\infty.
\]
两边路径的最初校准已经给 \(5/4\)；长路径证明不存在一个普适常数修补这种免费选择。d=0 的零比例可用任意小正比例逼近，故禁止端点零值也不消除障碍。这是明确的有限条件类失败，不是原临界全 Gaussian 平均的反例。

若事先固定离散先验 \(\pi_j\) 于各个 \(\eta_j\)，则 log-sum-exp 混合及 \(-\log\pi_j\) 的选择代价有准确预算。固定核下选树与看完记录再免费选核因此具有不同的数学地位。

并行门链还有另一项方法校准：深度 n、每门 \(m\asymp\log n\) 时，真实门捕获可保持至少 \(3/4\)，但按完整细路径二阶容量优化所得 \((m/(m+1))^n\) 趋零。相关容量形式保留 peer PC 的贡献。Manhattan 环带乘区间提供实际有限立方格内的合法支持；未证明它在临界原平均中有宏观质量。

## 6. 独立复核、实际计算与错误记录

| 主稿作者 | 非作者复核者 | 审查范围与实际校准 |
| --- | --- | --- |
| MT：spectral_coercivity | native_witness | 完整 MT1–42；另写自由 3×2×2 原 Gibbs 枚举，4225 条有理条件/方差塔、256 个 Walsh 系数、8 条范数检查及 2048 个跨盒 DLR 核检查 |
| TE：root | accepted_depth | 完整 TE1–27；独立重新读取 TP/SB 主稿与独审及 DSS 采用范围；在独立 scratch 中重跑作者精确 checker 一次，JSON 逐字节一致 |
| NW：native_witness | spectral_coercivity | 完整 NW1–28；另写真实两 current 的五类边支持精确枚举，931 配置、169 合法，独立于作者分量递推 |
| AG：accepted_depth | root | 完整 AG1–31；逐式重构门束/Harris、全部树优化、真实原余项、先验成本及对数发散；完整读作者两个 checker，没有重跑或冒称第二实现 |
| NL：accepted_depth，候选来自 native_witness/root 讨论 | spectral_coercivity | 完整 NL1–8；未参与连接提出；重新核对原 partition、极化系数、重复根/零权重、原平均平方与 outer-first；未增加程序执行 |

七个有限精确或精确加浮点校准程序与三个浮点探索程序，共二十个程序/输出文件，均保留原字节。作者实际执行八次；非作者实际执行三次，其中 TE 是同一实现的独立重跑，NW/MT 是另写实现。整合阶段只核读、解析和验证身份，没有额外执行这些研究程序。

TE 精确校准含 9 个图、18 个源选择、336 个三针/源情形、1008 个指定方向、1746 个重复四阶恒等式和 18 个有序加权恒等式。后 18 项中有 9 个单点源退化情形，不能说成 18 个独立正能量实例。AG 两程序分别检查门束/树/Jensen/Harris 及路径选择，其中 6132 个支持状态、27 个路径模型与 66 个长度的调和界全部通过。NW 非作者精确枚举还核对 71 个四阶、71 个 two-visit、7 个加权二次式、21 个 signed-field variance、63 个 generator 及 70 个 hard 负平方式。MT 浮点阶段最大误差为作者 \(7.78\times10^{-16}\)、独审 \(1.11\times10^{-15}\)，均不是区间认证。

有限计算检验归一化、重复标签、条件化方向与跨盒势计数；无限临界模型估计来自正文证明。三针对比与受限曲率的浮点搜索保留为失败探索，没有升级为普适符号定理。

独审要求 MT 修复两处文义错误：RR 已证的是两种有界性的等价，不能写成已经同时有界；互补二元/四元子集相同的是对应线性和的绝对值，不能写成最终 Walsh 系数绝对值相同。两处均已修复，公式未改，来源保存旧字节身份及可逆替换，非作者审查独立恢复了两个先前 main blob。TE 的有限外盒到原全源传递段落在独审之前补全；39 个显示数学块和 27 个标签前后字节不变。AG 追加的路径选择对数发散 AG29–31 作为 v2 被重新全审，旧版本与作者来源仍可恢复。

## 7. 同行更新、读取边界与本批决策

本批起点为 main `472fd74f18c1200ea51e901e61199aec39289567`，完整 tree `4b884762874c62a115904d4c975912eaa01b67a3`，3980 项、不截断。上一批结束后本单元全部 287 个文件未变；起点相对旧批元数据的 408 个外部 blob 变化已盘点。所有采用输入按固定 ref 和各 source 的实际阅读范围登记。

root 完整读取 TP、SB 及其各自独审；另读取 unit 3.3.4 的 small-erasure 主稿与完整独审，以及 erasure-lower 主稿和仅覆盖特定组合步骤的 review。后者不冒称整篇 lower 稿的全独审。AG、NW 与 MT 的其他定向输入分别由其作者、非作者审查记录；参考稿的 PASS 字样本身不作为推导前提。

一次晚刷新至 main `2f72be91e6cb5c408d7f02933dfcba0bc62b5263`，完整 tree `08cee1749c8a451ca78b80a06eecb957f9531c79`，4061 项、不截断，新增 98 项外部 blob 变化，本单元无变化。已采用的主要数学输入未变，没有发现撤回。晚到的新证明只作文件名筛查；AI Forum #12 的六条新评论则完整读取，具体范围保存在 [late-screen](../input/batch15-late-screen.json)。新评论报告的 LQ 条件质量窗、FH 原 first-hit 成本、有限树 RT 比较及平面 trace recovery 等，不因此自动取得本 unit 的完整证明认证。

这些更新共同支持继续把资源投入原测度的正幅度及真实信息成本：同行完整弱观测和有限检验工具已更充分，本批 TE 又提供明确平方能量；仍不能从一个带 \(\delta\) 因子的预算制造正 \(\delta\)。MT 则给出不依赖剩余压强有界性的实际实倾斜工具，因此保留作为与非 Gaussian 幅度路线互补的独立方向。

## 8. 可接续的下一批问题

1. **三针能量与正删除幅度。** 利用已证明的 NL ordered source polarization，把下一步直接落在固定端点原删除响应的平均及其三重平方能量上，寻找保持为正的原局部机制。不得把双电流完整分量换成单 current odd record，也不得以条件核公式代替核存在或正性幅度。
2. **真实 Gaussian likelihood 的剩余代价。** NW 的平均 HS 与精确 two-visit 余项已经控制零场协方差变化；需要支付真正 \(D_C^2\) 的实权，或证明原指定命中子和的曲率/累计正漂移预算。三次原分量质量链界尚未有已核准的 exact source-law 来源，保留为候选而不使用。
3. **原接受树成本与真实消息。** 以固定 \(\eta\) 或事前先验研究 \(\mathcal R^{\rm tree}\)；低深度不是唯一可行形状，门束共用结构值得考察，但必须在原 \(W^2\) 权下估计。事后免费选 \(\eta\) 的方向已被本批反例排除。
4. **实际应力预测源。** 利用 MT 的实倾斜 DLR 稳定与条件接触压强，在真实奇边缘中研究 \(M_N^0\) 的多体混合或其真实倾斜方差。有限单 star 的 Walsh 范数改进不能直接按原六邻居公式反复消去；下一层多体相互作用必须保留。

本批不把接触创新的严格正幅度称为重整化连续应力，不把能量测度紧性称为原场全极限，不把固定小强度后验比较称为正 native 见证。原题的固定纯幂全 law、非 Gaussian 正幅度和特殊共形协变仍是独立而具体的待证要求。
