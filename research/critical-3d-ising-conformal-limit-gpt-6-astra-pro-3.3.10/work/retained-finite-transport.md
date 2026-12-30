# 保留自旋的有限几何输运：有限 Hall 构造、完整 RN 与条件均值桥

日期：2026-10-09 UTC。Ising 3.3.10，第七批。作者：/root/retained_transport。
研究基线：[c709611](https://github.com/TheorySwampland/ising-model/commit/c7096116896b587e2d19d4882a231cc704618627)，tree `c1c89942cf83c679827e43ea863d083e3d840b15`。
状态：RF1–RF33 已由不同作者 /root/spectral_boundary [全文独审通过](review-retained-finite-transport.md)；作者已全文读回独审并核对其重建，无未修数学问题。批准不依赖有限 checker。本稿没有证明 RW30 的统一非零应力幅度或其消失。

## 0. 新结果及其准确范围

对每个在紧集外恒等的光滑保体积微分同胚 F，下面在每个实网格 a 上构造**有限支持的原奇自旋置换**，将每个奇格点移动到距 F 的像 O(a) 的位置。全部 log cosh 作用量差保留在一个真实正 RN 密度中。由原态 rough signed-source 界，有限几何源误差为
\[
\epsilon_a=|b_a|a^{-3/2}.
\tag{RF1}
\]
对目标纯幂 b_a=c a^(3−Δ)、1/2<Δ<1，此量趋零。构造是有限 Hall 匹配的独立证明；并非声称经典测度保持置换逼近是新定理。

进一步，独立匹配偶子格可把它补成原两色自旋的有限置换。原 NN 成对能量给出的完整 RN 经偶自旋条件期望后，**准确等于**奇子格 log cosh RN。这还给出正确的变形条件均值 Ψ^π，并支付它在真实改变律下与线性奇子格场 Ξ 的误差。不能把 Ψ^π 偷换成原条件均值函数 Ψ。

这是从第六批单个微观循环到固定宏观有限变换的一步。并未证明这些密度的宏观响应消失；一般紧支保体积变形也不是题面要求的场对称性。反过来，均匀权重的格点置换若一致逼近一个微分同胚，该微分同胚必保体积。因此本构造本身不能实现一般压缩型 SCT。

## 1. 状态、已付输入与固定基本胞

沿用原临界自由态 μ、β=β_c、偶子格 E、奇子格 O、ν=μ|_O、Π=E_μ[·|O]。令
\[
 H_e(\omega)=\sum_{y\sim e}\omega_y,\quad m_e=\tanh(\beta H_e),\quad
 \Phi_a(f)=b_a\sum_x\sigma_xf(ax),\quad \Psi_a(f)=\Pi\Phi_a(f),\quad
 \Xi_a(f)=2b_a\sum_{x\in O}\omega_xf(ax).
\tag{RF2}
\]
f 是固定实 Schwartz 函数；各和在每个固定 a>0 逐配置绝对收敛。采用已独审 [retained-transport-response.md](retained-transport-response.md) RT13：对全部固定 1≤p<∞，
\[
 \|\Phi_a(f)-\Xi_a(f)\|_{L^p(\mu)}+
 \|\Psi_a(f)-\Xi_a(f)\|_{L^p(\nu)}\le C_{p,f}\epsilon_a.
\tag{RF3}
\]
此处把 Ξ 提升到原配置空间。RF3 只用于**原律**，没有假定任意改变律也满足此界。

记 L=E 为指标二子格；取列向量 (1,1,0)、(1,0,1)、(0,1,1) 组成矩阵 A，则 |det A|=2。固定
\[
 P=A[-1/2,1/2)^3,\quad |P|=2,\quad
 \sup_{p\in P}|p|\le D=\sqrt3,\qquad
 C_{a,x}=ax+aP\quad(x\in O).
\tag{RF4}
\]
这些半开胞分割 R³，边界零测；每胞体积 2a³。对偶子格同样成立。基本胞不随 F 或 a 的算术性质改变。

## 2. 有限闭合的 Hall 构造及其误差

设 F:R³→R³ 为 C^∞ 微分同胚，det DF=1，且在一个紧集 K 外恒等。可增大 K，不要求 K 光滑。由单射性 F(K)=K：若 x∈K、F(x)=y∉K，则 F(y)=y，迫使 x=y，矛盾；对 F^(-1) 同理。令
\[
 I_a=\{x\in O:\overline{C_{a,x}}\cap K\ne\varnothing\},\qquad
 V_a=\bigcup_{x\in I_a}C_{a,x}.
\tag{RF5}
\]
I_a 有限，K⊂V_a，|I_a|≤C_K a^(−3) 对 0<a≤1 成立。因为 K 不出 K、K 外逐点固定，**F(V_a)=V_a**，即使 V_a 的边界不平滑。此观察支付有限支持构造的闭合条件；不能先截断无限双随机矩阵再忽略漏出的质量。

定义有限非负矩阵
\[
 W_{xy}=\frac{|F(C_{a,x})\cap C_{a,y}|}{2a^3},\qquad x,y\in I_a.
\tag{RF6}
\]
F 保体积、胞分割和 F(V_a)=V_a 分别给每行及每列之和均为一。对任意 S⊂I_a，其正项邻居 N(S) 满足
\[
 |S|=\sum_{x\in S,y\in N(S)}W_{xy}\le |N(S)|.
\tag{RF7}
\]

这里给出有限匹配证明，以免引入未读的外部逼近定理。取正项二部图的最大匹配；若存在未匹配行 r，从 r 沿未匹配的行到列边、再沿匹配的列到行边做交替可达搜索。若碰到未匹配列，翻转该路径增加匹配，矛盾。因此所有可达列 T 已匹配，其匹配行恰为除 r 外的可达行 R；而可达行的所有邻居均在 T（其自身匹配边也在 T）。于是 N(R)=T、|R|=|T|+1，违反 RF7。匹配必满；行列等势使其为双射。

故存在 π_a:I_a→I_a，W_(x,π_a x)>0；在 O\I_a 上置 π_a x=x。选 w∈C_(a,x)，F(w)∈C_(a,π_a x)，得到
\[
 \boxed{\quad
 \sup_{x\in O}|a\pi_a x-F(ax)|
 \le C_F a,\qquad C_F=D(1+\operatorname{Lip}F).
 \quad}
\tag{RF8}
\]
正交叠体积保证所需点存在；边界是否取到不影响不等式。外部 x 的两边均为 ax。反向误差也已支付：
\[
 \sup_{y\in O}|a\pi_a^{-1}y-F^{-1}(ay)|
 \le (\operatorname{Lip}F^{-1})C_F a.
\tag{RF9}
\]
证明对**全部实** 0<a≤1 成立，不取 dyadic 或任何新子列。对具有共同 K、统一双向 Lipschitz 界的 F 家族，常数一致；若还需高阶 Schwartz 源常数，则相应导数界也应一致。

## 3. 真实原自旋的有限源输运

固定主动输运约定
\[
 (P_\pi\omega)_{\pi x}=\omega_x,
 \qquad (P_\pi\omega)_y=\omega_{\pi^{-1}y}.
\tag{RF10}
\]
因此 Ξ_a(f)∘P_π=2b_aΣ_(x∈O)ω_x f(aπx)。记 d_x=f(aπx)−f(F(ax))。它在 I_a 外为零，且 |d_x|≤C_F a||∇f||_∞。原格点源 j_x=2b_a 1_O(x)d_x 满足 rough envelope |j_x|≤C_(F,K,f)|b_a|a(1+|ax|)^(−N)，任取固定 N>3。

采用 [series-decoration.md](series-decoration.md) SD6、SD8、SD11–12：
\[
 \mathfrak E(j)\le C[a\|j\|_1^2+a^{-2}\|j\|_2^2]
 \le C_{F,f}b_a^2a^{-3}.
\tag{RF11}
\]
故全部固定 p 有
\[
 \boxed{\quad
 \|\Xi_a(f)\circ P_\pi-\Xi_a(f\circ F)\|_{L^p(\nu)}
 \le C_{p,F,f}\epsilon_a.
 \quad}
\tag{RF12}
\]
没有把匹配产生的 d_x 或 1_O 当光滑源，也没有离散自旋链式法则。F 在 K 外恒等，所以 f∘F 仍是 Schwartz；全部匹配误差有固定紧支撑。任意 Schwartz 尾无需切断、也没有新增尾极限。

相同论证在偶子格上独立构造 π_E，在奇子格记 π_O=π。将两者合为整个格点上的有限置换 \(\widetilde\pi\)，它逐色保持，且在所有格点都满足 RF8。则
\[
 \|\Phi_a(f)\circ P_{\widetilde\pi}-\Phi_a(f\circ F)\|_{L^p(\mu)}
 \le C_{p,F,f}\epsilon_a.
\tag{RF13}
\]
证明只是把 RF11 的源换为 b_a[f(a\widetildeπx)−f(F(ax))]，不需新的不等式。

RF12、RF13 的常数可由固定 Schwartz 半范数控制，也给出一个固定 S′ 耦合拓扑中的误差。具体地，对 Hermite 基 e_n 选择 s_0 使该半范数 p(e_n)≤C(1+|n|)^(s_0)，再取 s>s_0+3/2，定义 ||T||²_(-s)=Σ_n(1+|n|)^(−2s)|T(e_n)|²，则
\[
 E\|\text{RF12 或 RF13 的误差场}\|_{-s}^2\le C\epsilon_a^2.
\tag{RF14}
\]
三维多指标级数收敛；固定 a 的所有场均温和。这里只耦合已有场及其有限变换，不证明原场本身的 tightness 或非零极限。

## 4. 准确保留作用量、RN 方向与外部记录

令 J=supp π⊂I_a，B_E={e∈E:N(e)∩J≠∅}。给定 O\J，真实保留态在 J 上的有限条件权重正比于 exp K_J，其中
\[
 K_J(\omega)=\sum_{e\in B_E}\log[2\cosh(\beta H_e(\omega))].
\tag{RF15}
\]
这是原 bipartite DLR 消去偶自旋的有限差式，不写不存在的无限总作用量。

换元 RF10 的推前密度为
\[
 \boxed{\quad
 R_\pi(\omega)=\frac{d(P_\pi)_*\nu}{d\nu}(\omega)
 =\exp\{K_J(P_{\pi^{-1}}\omega)-K_J(\omega)\}.
 \quad}
\tag{RF16}
\]
注意作用量里是**反向配置**，其 y 位为 ω_(πy)。有限条件求和立即给
\[
 \nu[R_\pi A]=\nu[A\circ P_\pi],\quad
 E_\nu[R_\pi\mid O\setminus J]=1,\quad R_\pi>0,
 \qquad |\log R_\pi|\le12\beta|J|.
\tag{RF17}
\]
最后的界来自 log cosh 的 β-Lipschitz 性，每个变动奇自旋进入六个星且变化至多二。它可随 a 膨胀至 exp(Ca^(−3))，本稿没有一致 L^q 密度界，也没有把 R_π 当作趋一的随机变量。

对 |H|≤1 的任意 O-measurable 有界记录（可随 a 变），真实公式及 RF12 为
\[
 \left|\nu[R_\pi H e^{i\Xi_a(f)}]
 -\nu[(H\circ P_\pi)e^{i\Xi_a(f\circ F)}]\right|
 \le C_{F,f}\epsilon_a.
\tag{RF18}
\]
只有 H∘P_π=H 时才能保留同一 H；例如 H 只依赖 O\J。任意其他记录必须一起输运。本式不将 RN 加权估计偷换为原律估计，而是先准确换元，再在原律中使用 RF12。联合特征函数归入 f=Σ_j t_jf_j，适用全部固定实 t_j。

两次置换的正确 cocycle 为
\[
 R_{\pi_2\pi_1}(\omega)
 =R_{\pi_2}(\omega)
 R_{\pi_1}(P_{\pi_2^{-1}}\omega).
\tag{RF19}
\]
这是 P_(π₂π₁)=P_(π₂)P_(π₁) 的推前密度公式，也由 RF16 的作用量差望远镜相消验证。

## 5. 原两色成对 RN 与保留 RN 完全相容

取 RF13 的逐色置换 \(\widetilde\pi\)。原态的有限自旋换元给
\[
 R_{\rm full}(\sigma)
 =\frac{d(P_{\widetilde\pi})_*\mu}{d\mu}(\sigma)
 =\exp\left\{\beta\sum_{\{x,y\}\in\mathcal E_{NN}}
 [\sigma_{\widetilde\pi x}\sigma_{\widetilde\pi y}-\sigma_x\sigma_y]\right\}.
\tag{RF20}
\]
只有与有限 supp \(\widetilde\pi\) 相交的原边有非零差。密度来自原 Gibbs 条件权重与有限双射，不要求任何新 Gibbs 唯一性或改变律的 RP。新成对图是原图的同构像，仍二部、度六；对原 NN 边，像端点的物理距离≤(Lip F+2C_F)a。但一般不再是原嵌入的 NN 边，也不保原态。

奇边缘的推前显然是 (P_(π_O))*ν。对任意有界 O-measurable A，
\[
 \mu[R_{\rm full}A]=\mu[A\circ P_{\widetilde\pi}]
 =\nu[A\circ P_{\pi_O}]=\nu[R_{\pi_O}A],
 \qquad \boxed{\Pi R_{\rm full}=R_{\pi_O}.}
\tag{RF21}
\]
还可直接检查全部 cosh 因子：取有限偶集 A_E=supp π_E∪B_E，它在 π_E 下不变。给定奇记录，原偶权重是独立的 exp(βσ_eH_e)/(2cosh βH_e)。乘 RF20 后旧能量消掉，求和偶自旋、按 π_E 重排分子，得到
\[
 \Pi R_{\rm full}
 =\prod_{e\in A_E}
 \frac{\cosh[\beta H_e(P_{\pi_O^{-1}}\omega)]}
 {\cosh[\beta H_e(\omega)]}=R_{\pi_O}.
\tag{RF22}
\]
e∉B_E 的比值为一。此公式表明奇 RN 不依赖如何补选偶匹配，不漏偶条件归一化。

## 6. 正确的变形条件均值及改变律下的已付误差

记 μ'=(P_(\widetildeπ))*μ、ν'=(P_(π_O))*ν。真实 μ' 中给定奇记录 ω' 的偶自旋仍条件独立，其条件均值为
\[
 m_u^\pi(\omega')=
 \tanh\left[\beta\sum_{y\sim\pi_E^{-1}u}\omega'_{\pi_O y}\right],
 \qquad u\in E.
\tag{RF23}
\]
所以应定义新的条件均值函数
\[
 \Psi_a^\pi(f)(\omega')=
 b_a\sum_{y\in O}\omega'_yf(ay)+b_a\sum_{u\in E}m_u^\pi(\omega')f(au).
\tag{RF24}
\]
它精确满足
\[
 \Psi_a^\pi(f)\circ P_{\pi_O}
 =\Pi[\Phi_a(f)\circ P_{\widetilde\pi}],
 \quad
 \|\Psi_a^\pi(f)\circ P_{\pi_O}-\Psi_a(f\circ F)\|_{L^p(\nu)}
 \le C_{p,F,f}\epsilon_a.
\tag{RF25}
\]
第二式来自 RF13 与原 Π 的 L^p 收缩。用 RF12、RF3 再拉回原律，得到真实改变律下的结论
\[
 \boxed{\quad
 \|\Psi_a^\pi(f)-\Xi_a(f)\|_{L^p(\nu')}
 \le C_{p,F,f}\epsilon_a.
 \quad}
\tag{RF26}
\]
这是由具体变换证明的定向估计，不是断言 RF3 对任意 tilted law 成立。一般没有证明 ||Ψ_a(f)−Ξ_a(f)||_(L^p(ν'))≤Cε_a；原 Ψ 的邻居关系与 RF23 不同。第六批 RT31 的配置反例说明不能用虚假的连续自旋链式法则抹掉这种区别。

被消去的噪声也可直接核查：给定 ω'，偶中心噪声独立中心化、绝对值≤2；Hoeffding 给其 p 阶界 C_p|b_a|(Σ_(u∈E)f(au)²)^(1/2)≤C_(p,f)ε_a。因此 Φ_a(f)−Ψ_a^π(f) 在 μ' 下亦为 O_(L^p)(ε_a)，不需要对 R_full 作 Hölder 或控制其 q 阶矩。

## 7. 有限特征响应、乘积与 FT 符号

RF3、RF12、RF17 得到全实网格的真实原自旋响应公式
\[
 \boxed{\quad
 \mu[e^{i\Phi_a(f\circ F)}]-\mu[e^{i\Phi_a(f)}]
 =\nu[(R_{\pi_O}-1)e^{i\Xi_a(f)}]+O_{F,f}(\epsilon_a).
 \quad}
\tag{RF27}
\]
同一左边也等于 μ[(R_full−1)e^(iΦ_a(f))]+O(ε_a)，由 RF13。左右有限变换绝非假定为零。这两种真实密度响应的差为 O(ε_a)；原 conditional scalar Ψ 的特征响应也可替换 RF27 左边，误差仍 O(ε_a)。但 RF27 右边使用 Ξ；若要在改变律项使用条件均值，RF25 给的是 ν[R_π e^(iΨ_a^π(f))]，不是 ν[R_π e^(iΨ_a(f))]。

固定 m 和固定 Schwartz f_1,…,f_m 时，若已知原场在所用阶数的一致矩界（本 unit 的原态假设 M 可供给），并且 sup_a ε_a<∞，RF3、RF12、RF13、RF25 用乘积望远镜和 Hölder 给
\[
 \mu\!\left[\prod_{j=1}^m\Phi_a(f_j\circ F)\right]
 -\mu\!\left[\prod_{j=1}^m\Phi_a(f_j)\right]
 =\nu\!\left[(R_{\pi_O}-1)\prod_{j=1}^m\Xi_a(f_j)\right]
 +O_{F,\mathbf f,m}(\epsilon_a).
\tag{RF28}
\]
明确支付方式：先将加权乘积准确换元为 ∏[Ξ_a(f_j)∘P_π]，再分别写成 Ξ_a(f_j∘F)+误差，最后用 RF3 换回原 Φ。由原一致矩与这些 L^p 误差得到每个中间因子的所需一致矩；没有从一个特征函数误差推断多项式矩，没有假设 RN 有一致 L^q 界。对 Ψ^π、μ'、ν' 的相应乘积也通过相同耦合得到。没有 M 时，本稿只宣称 RF12–14、RF18、RF25–27 这些误差/特征结论，不宣称所有乘积均消失。

与 [finite-conformal-transport.md](finite-conformal-transport.md) FT15 的约定必须对齐。若 F_s 是保体积紧支向量场的流，则
\[
 U_{s,\Delta}f=J_{F_{-s}}^{1-\Delta/3}f\circ F_{-s}=f\circ F_{-s}.
\tag{RF29}
\]
所以实现 FT 的正参数 s 必须取本稿 F=F_(-s)。若匹配 F_s，则实现的是 U_(-s,Δ)。RF16 作用量中的反向配置与此测试函数的负时间是两项不同约定，均不可丢弃。

匹配可对每个 s 独立选择。即便流及误差常数在 |s|≤T 一致，也只得到 sup_s||error_s||_p≤Cε_a，未得到 ||sup_s|error_s|||_p、匹配对 s 的连续性或可微性。有限复合 π_Gπ_F 逼近 G∘F，误差≤(C_G+Lip G·C_F)a，且 RN 依 RF19 精确复合；匹配不必满足流的群律。因此不能从本稿直接微分得到统一应力幅度的 Ward 恒等式。

## 8. 半空间、外部记录与非保体积的计数障碍

若 F 的活动紧集 K 与某反射面有固定正物理距离，并全在该面的一个开半空间内，则小 a 时所有活动胞亦在该半空间，π_O、π_E 在另一侧逐点恒等。那里支撑的外部记录 H 不变；RF18 可保留同一 H。若一个变换及所用探针的整个有限变换范围保持固定正间隙，则 O(a) 匹配 collar 不破坏分离。

任意 Schwartz 函数通常没有这样的半空间支持；要作严格分离 OS 论证，探针应为该侧紧支函数，或实际支撑在该侧且留正间隙的 Schwartz 函数。一般 F 会把支撑送过反射面。有限置换本身不给 μ' 的 RP，也不给任意外部记录一个不变性；本稿不扩大先前已审 stress–phase OS 替换的适用范围。

下面给出本构造的必要限制，不只说它“可能无法”处理压缩。设某些全奇子格双射 π_a（此处甚至不必有限支持）满足
\[
 \delta_a:=\sup_{x\in O}|a\pi_a x-F(ax)|\longrightarrow0
\tag{RF30}
\]
且 F 为一个固定紧集外恒等的光滑微分同胚。对任意 φ∈C_c^∞，双射给出精确计数恒等式
\[
 2a^3\sum_{x\in O}\phi(a\pi_a x)
 =2a^3\sum_{x\in O}\phi(ax).
\tag{RF31}
\]
当 δ_a≤1 时，φ(aπ_ax)−φ(F(ax)) 只在一个固定有界 F^(-1)(supp φ 的 1-neighborhood) 内的原格点上非零；至多 Ca^(−3) 点，每项≤||∇φ||_∞δ_a。对子格基本胞作 Riemann 求和（固定光滑紧支函数的误差 O(a)）得
\[
 \left|\int\phi(Fz)\,dz-\int\phi(z)\,dz\right|
 \le C_{F,\phi}(a+\delta_a).
\tag{RF32}
\]
令 a→0，得到 F_*Leb=Leb，等价于 |det DF|=1；紧集外恒等使取向为正，所以 det DF=1。若 F 不保体积，选择检测其 Jacobian 的某个 φ，左边为正固定数 d_φ，则对 δ_a≤1 有
\[
 \delta_a\ge d_\phi/C_{F,\phi}-a.
\tag{RF33}
\]
因此不可能均匀 o(1) 逼近。一个在开放集上具有非单位 Jacobian 的 dilation/SCT 的紧支几何延拓，也受此障碍约束。这只排除固定格点、等权、自旋置换这一机制；不排除加权源、重采样或已有 FT 的辅助变量有限流，不是题面的反证。

## 9. 来源、核验与仍开放的内容

本稿采用的仓库来源均为自身 unit、在当前 baseline 上读取并核对已审证明范围：

| 来源及固定 Git blob | 本稿采用范围 |
|---|---|
| `retained-transport-response.md`，`e04b2f5ee8aae8b1ed64feb409148bf0cbddc031`；独审 `efefa21a601e7f35b6630333609f0f2da977465b` | RT1–4 原律条件结构，RT12–15 rough odd-mask 及全 Lp 标量桥，RT20–31 的有限 RN 方向与失败记录；未从其单循环结论推断有限宏观输运 |
| `series-decoration.md`，`be3dce2f1442ee4f6cfee069f8ab645d820a5343` | §2 的 SD6、SD8、SD11–12，SD19–22 的分布拓扑/乘积证明方法；所有 domination 均在原临界自由态 |
| `finite-conformal-transport.md`，`c9177deb3b535858ea102077a23b7bb092d6484d` | 阅读 FT2–19；只采用 FT15 已定义的负时间测试密度约定；不把辅助流 RN 等同于本稿自旋 RN |
| `ENTRY.md`、`input/problem.md`、`input/README.md`、`open-estimate.md` §12 | 已完整阅读本批必读范围；完整题面、原 normalization/全 mesh 及 RW30 的开放状态仍约束本稿 |

经典来源与读取范围：P. Hall, “On Representatives of Subsets”, *J. London Math. Soc.* s1-10(1) (1935), 26–30，DOI [10.1112/jlms/s1-10.37.26](https://londmathsoc.onlinelibrary.wiley.com/doi/pdf/10.1112/jlms/s1-10.37.26)。已读取出版社原文 Hall 全篇，尤其 p.27 Theorem 1 及 pp.27–29 证明；RF7 后给出的是另一个自足有限增广路证明。P. D. Lax, “Approximation of measure preserving transformations”, *Commun. Pure Appl. Math.* 24(2) (1971), 133–135，DOI [10.1002/cpa.3160240204](https://onlinelibrary.wiley.com/doi/10.1002/cpa.3160240204)。此次只成功取得出版社 metadata/abstract，未取得全文；仅作历史背景，不采用其未读定理或证明。本稿不依赖二手 Lax theorem 转述。

独立有限代数核查：[check/retained_finite_transport.py](../check/retained_finite_transport.py) 以 β=log 2 的 3×2×2 自由边界 NN 图作精确有理枚举，非对合的奇/偶置换独立选取。[记录](../check/retained_finite_transport.json) 为 PASS：4096 个完整状态上 12293 项 RN 方向/cocycle/矩检查，192 项 odd marginal–cosh 检查，1344 项变形偶条件一/二矩检查，128 项 predictor/拉回检查；所选 profile 的全部 64 个奇记录中，旧 predictor 均与正确变形 predictor 不同。另以一个七阶有理双随机矩阵检查 127 个 Hall 子集及增广算法。该检查采用该有限图的真实边界度，未冒充无限格点六度计算；不验证临界极限、连续几何交叠或密度响应消失，解析证明仍分别是 RF5–14、RF16–26。

新增而未被旧单循环结果支付的是：有限支持 Hall 闭合与所有原格点的 O(a) 几何逼近、任意固定宏观保体积 F 的 rough-source 误差、两色原 RN 的准确边缘化、以及正确变形 predictor 的改变律误差。仍没有原密度响应趋零、同一 finite nonzero Z_T 的 mixed stress cancellation、压缩方向的自旋实现、SCT Ward、唯一/非高斯标度极限。RF30–33 是当前自旋置换路线的已证明限制，保留作为可接续失败记录。
