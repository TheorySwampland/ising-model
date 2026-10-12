# Ising 3.3.9：第十四批独立研究报告

日期：2026-10-12 UTC。负责人：root，Lacia。数学 intake：e7ac6a699f3cf6bf3d5c5ded392327cae8baad10；本 unit 已发表基线：58345c9f1b9f4d0b1bf0fc713d33808713947726。

**完整三维非高斯共形标度极限仍为 OPEN。本批支付了实际单 current 的微观偶边尺度和全组件有限性，并把非高斯机制进一步收紧为实际支持几何的正频率问题。** 同时得到真实集体磁响应的精确幅度接口，以及近临界完整易感率端点的定量逃逸；在同一个原磁化窗口中，端点尺度至少为 \(N^{5/4}\)，两温度的真实磁化与压力之比趋于一。共同响应的上幅度和多奇源接触的正概率尚未取得。

本批四条分支已各有唯一指定非作者完整数学审查，全部 PASS，作者已完整读票并接受。本文汇编其适用范围，不新增第五个数学审票。精确身份及逐位作者／审查者的来源阅读范围见 [source-14.json](../input/source-14.json)，汇编冻结见 [assembly-scope-14.md](../msg/assembly-scope-14.md)，最终范围检查见 [review-batch-14.md](../msg/review-batch-14.md)。

## 1. 原题与本批实际问题

原题始终是规定的 \(\mathbb Z^3\) 最近邻、单位耦合、临界零场无限自由 Ising 态。需要证明存在一个固定 \(c>0\) 和一个固定 \(\Delta_\sigma\in(1/2,1)\)，使
\[
\Phi_a(f)=c\,a^{3-\Delta_\sigma}\sum_{x\in\mathbb Z^3}f(ax)\sigma_x
\]
在所有实 \(a\downarrow0\) 上有题目所需的 \(\mathcal S'\) 概率律及全部实 Schwartz 混合矩极限，并具有非高斯见证、完整 OS/聚类、分离点光滑核、精确二点规范和包含特殊共形变换的完整有限像 Möbius 协变。本批没有把目标改成子序列、有限体积或自适应方差归一化。

方差规范
\[
Y_N=M_N/\sqrt{V_N},\qquad
M_N=\sum_x f(x/N)\sigma_x,\qquad V_N=E_{\mu_c}M_N^2
\]
只是已有 Lee–Yang／真实响应证书使用的中间坐标。对固定非零非负 Schwartz 源，继承的原尺度为
\[
V_N\asymp_f N^3\chi_{\lceil N\rceil}^c,\qquad
\chi_n^c\longrightarrow\infty,\qquad \chi_n^c\le Cn^2.
\]
不能由这个自适应规范下的一条误差界推断题目固定纯幂存在。

上批已经证明真实单奇源组件在增长格点尺度逃逸。本批首先问：这种长组件中的奇偶结构，能否产生至少三个实际 ghost 奇点共同附着？并行问题是：实际线性迹场的集体磁响应，是否可分离出仍可能保留宏观幅度的部分？近临界路线则从谱底界推进到完整易感率所承载的空间概率。

## 2. 实际完整支持上的半耦合机制

证明、交接与指定审查：[CC 主稿](../work/component-contact.md)、[作者交接](../msg/component-contact.md)、[root 审票](../work/component-contact-review.md)。

### 2.1 奇边与正偶边的两种条件律

先在有限自由图上写两条精确公式；在原无限律中，第二条条件律逐个用于实际有限组件，其传递由 §2.4 的构造支付。令 \(n\) 是物理整数 current，\(B\) 是可容许物理源，所用归一化分母严格正，并定义
\[
O=\{e:n_e\text{ 为奇数}\},\quad
E_{\rm ev}=\{e:n_e>0\text{ 且为偶数}\},\quad
F=O\sqcup E_{\rm ev}.
\]
根组件始终用全部 \(F\)，没有丢掉正偶边。取 \(u_z=\tanh b_z\)，其实际物理边际为
\[
\mathbb R_b^B(n)\propto w_J(n)u^{\partial n\triangle B}.
\]

给定完整奇边 \(O\)，其余计数独立，且
\[
E_{\rm ev}=\xi\setminus O,\qquad
\xi_e\text{ 独立},\qquad
P(\xi_e=1)=1-\operatorname{sech}J_e.
\]
这是精确支持耦合，适用于原场分母可能很小的情形，也承受关于 \(O\) 与根的可容许偏置。实际 response-root 律和真正 odd-incidence 律仍按各自分母处理。

给定完整正支持 \(F\) 时，条件律有所不同。令
\[
\Theta=\partial F\triangle B,\qquad v_e=\tanh(J_e/2).
\]
对 \(\delta\subseteq F\)，直接求和所有正计数得
\[
P(E_{\rm ev}=\delta\mid F)
=\frac{\displaystyle\prod_{e\in\delta}v_e\,
u^{\Theta\triangle\partial\delta}}
{\displaystyle W_\Theta(F,u)}.
\]
这个多项式是同一场 \(b\)、半耦合 \(J/2\)、实际源 \(\Theta\) 的高温展开。源通常不空，\(W_\Theta\) 不能换成无源分母。一个单边例子已经说明：当外场趋零，在已知该边正的条件下，它为偶边的概率可以趋于一。

### 2.2 独立支付的微观尺度

使用此前独立核验的 \(\beta_c<51/200\)，有
\[
1-\operatorname{sech}J_e\le J_e^2/2<1/30.
\]
对整数 \(r\ge1\)，简单路径计数立即给
\[
P(\text{从 }z\text{ 有长度 }r\text{ 的正偶边路径})
\le\frac65\,6^{-r},
\qquad E|K_{\rm ev}(z)|\le\frac{31}{25}.
\]
因此在体积 \(O(N^3)\) 的确定窗口内，取
\[
r_N=\left\lceil5\log N/\log6\right\rceil
\]
即可将任一偶组件的远行误差控制为 \(O(N^{-2})\)。这个误差对所有 \(t>0\)、可容许源和有限外图一致，不需要保留方差下界或完整临界核心。

在已知 \(F\) 的条件下，源比另以 GKS 支付：
\[
P(\gamma:z\to y\subseteq E_{\rm ev}\mid F)
\le\frac{\prod_{e\in\gamma}\tanh(J_e/2)}{u_zu_y}.
\]
对于 \(f\) 的固定正内部 patch 和任意固定 \(\alpha\ge0\)，原场 \(b_{N,t}=t f(\cdot/N)/\sqrt{V_N}\) 在 \(t\ge N^{-\alpha}\) 时具有 \(u_{\min}\ge c_fN^{-5/2-\alpha}\)。取
\[
\widehat r_N=
\left\lceil\frac{(10+2\alpha)\log N}{\log(80/51)}\right\rceil
\]
仍可获得 \(O(N^{-2})\) 的条件误差。这里无上端 \(t\) 限制；更小的场则保留前一无条件加法界。

### 2.3 可用的接触几何，以及长组件的具体阻断

实际 ghost 奇点集满足
\[
A_B=\Theta\triangle\partial E_{\rm ev}.
\]
每个有限完整偶组件只能在自身内部搬移奇性。若根组件中的 \(\Theta\) 含三个奇基数组 \(T_1,T_2,T_3\)，每组与该组件其余 \(\Theta\) 相距超过 \(2r_N\)，且各组位于确定窗口 \(W_N\)，则除去 \(O(N^{-2})\) 的坏事件，每组的偶组件闭包中都必须有一个实际 ghost 奇点。三个奇点同属原根组件。

将该支持几何事件记为 \(\mathcal G_{3,r_N,W_N}\)，有
\[
\mathsf Q_{N,t}^{\rm resp}(|A_x\cap C_x|\ge3)
\ge
\mathsf Q_{N,t}^{\rm resp}(\mathcal G_{3,r_N,W_N})
-C_fN^{-2}.
\]
所用根权正是实际 \(b_xm_b(x)\) 响应权。几何事件依赖实际源造成的支持律；其正频率仍未证明。

反方向现在有了真实概率上界。若
\[
\left|(\partial F\cap C_x)\triangle\{x\}\right|=1,
\]
则半耦合模型的零场行和至多 \(451/145<4\)。GHS 和完整的单 ghost occurrence 分母给
\[
P(|A_x\cap C_x|\ge3\mid F)
\le2\sum_{z\in C_x}b_z^2.
\]
其原尺度平均贡献至多 \(C_ft^2/\chi_{\lceil N\rceil}^c\)，在整个 \(0<t\le T_N\)、\(T_N^2=o(\chi_{\lceil N\rceil}^c)\) 窗口趋零。任意长路径、Eulerian 组件、根为两奇度点之一并附着任意多圈的组件都在此类中。没有证明这些类在实际律中常见，但它们不能单凭长直径提供所需正幅度。

### 2.4 固定可和场下，单 current 的所有完整组件有限

本批另完整支付了此前未采用的无限组件步骤：
\[
\mathbb R_b^B(\text{每个完整物理组件有限})=1
\]
对规定临界态、每个固定 \(b\in\ell^1_+\) 及可容许有限源 \(B\) 成立。

证明先使用并独立展开 Lupu–Werner 的经典有限耦合：无源 current 加独立 Bernoulli\((1-e^{-J_e})\) 后的支持并集恰是 FK\((q=2,p_e=1-e^{-2J_e})\)。已采用的临界 \(m^+(\beta_c)=0\) 排除其无限 FK 组件。对于有限偶源，在有限路径集上做 \(2k\leftrightarrow2k+1\) 奇偶翻转；权比虽不有界，但固定边指数矩给统一可积，分母有 \(\prod_{e\in P}\tanh J_e>0\) 下界。最后按所有有限总 ghost 计数记录作可数混合，\(\ell^1\) 尾和正分母把它识别为实际无限 current 律。

由此单源根组件的 ghost 奇点数为正奇数，“至少两个”与“至少三个”事件几乎处处相同。这个结论只针对单 current、固定可和场和有限源；不涉及两个 currents 的支持并集，也不涉及非零无限恒场，更没有组件直径的一致上界。

## 3. 同行聚集证书现已核准到原四阶幅度

负责人完整阅读了 Ising 3.3.2 的 OIA 正文及其完整已发表审票，并从本 unit 的真实 double-current 公式重新核对所用有限切换与所有系数。采用范围和原件身份见 [aggregation-adoption-14.md](../msg/aggregation-adoption-14.md)。

本次采用限于原完整 Gaussian Schwartz 源 \(f(x)=e^{-|x|^2/2}\)。写
\[
D_N=3-EY_N^4,\qquad
q_N(u)=\mathsf Q_{N,u}^{\rm resp}(|A_x\cap C_x|\ge2).
\]
OIA 的原规范亏损是 \(D_N/2\)。正确换算给
\[
q_N(u)\le\frac{D_Nu^2}{3}
\left(1+\frac{D_Nu^2}{6}\right),
\qquad
\int_0^Uq_N(u)\frac{du}{u}
\le\log\left(1+\frac{D_NU^2}{6}\right).
\]
有限盒先按自身方差使用 Lee–Yang 乘积，再在固定可和源极限中恢复原 \(V_N\)。保留两份 even-ghost 因子后，实际切换权由 \(2b/\sinh(2b)\le1\) 支付；没有额外凭空消去的小场误差。

现在 CC 的有限性定理使阈值二等于阈值三。若将来固定 \(u_0>0\) 的实际几何频率满足
\[
\liminf_N\mathsf Q_{N,u_0}^{\rm resp}
(\mathcal G_{3,r_N,W_N})\ge q_0>0,
\]
便会得到
\[
\liminf_ND_N\ge
\frac3{u_0^2}\left(\sqrt{1+2q_0}-1\right)>0.
\]
这条转换已支付；上式的正频率前提仍缺。不能将附近成对缺陷的数量或一个长组件代入该前提。采用记录另由 magnetic_upper 完成独立范围核对，实际读域与 root 的全文原件阅读分开记录。

## 4. 真实迹场：剩余幅度必须来自集体响应

证明与审查：[TA 主稿](../work/trace-amplitude.md)、[作者交接](../msg/trace-amplitude.md)、[指定审票](../work/trace-amplitude-review.md)。

取密度 \(1/7\) 的固定剩余类
\[
S=\{x:x_1+2x_2+3x_3=0\pmod7\},\qquad Q=\mathbb Z^3\setminus S.
\]
给定全部 \(Q\) 后，\(S\) 自旋在原实际状态下条件独立。对沿用原方差的真实线性迹场
\[
X_N=\frac7{\sqrt{V_N}}\sum_{s\in S}f(s/N)\sigma_s
\]
写 \(\epsilon_N=\sum_s[7f(s/N)/\sqrt{V_N}]^2\asymp_f1/\chi_{\lceil N\rceil}^c\)、\(v_N=\operatorname{Var}X_N=1+O_f(\chi^{-1/2})\)。这里 \(\epsilon_N\) 是源平方和，与后节温度差不是同一个量。

记 \(Y_t=E_t(X_N\mid Q)\)，\(\pi_t\) 为实际 \(tX_N\) 倾斜后的 \(Q\) 边缘。条件产品给
\[
\log E(e^{tX_N}\mid Q)=tY_0+R_t,\qquad
0\le R_t\le\epsilon_Nt^2/2.
\]
如果 \(\rho_t\) 仅用 \(e^{tY_0}\) 倾斜原 \(Q\) 边缘，则
\[
D(\pi_t\Vert\rho_t),\ D(\rho_t\Vert\pi_t)
\le\epsilon_N^2t^4/32,\qquad
d_{\rm TV}(\pi_t,\rho_t)\le\epsilon_Nt^2/8.
\]
实际边缘 \(\pi_t\) 必须保留临界关联，不能用独立 \(Q\) 模型替换。

真实 log-mgf \(p_N(t)=\log Ee^{tX_N}\) 的曲率满足
\[
p_N''(t)=E_{\pi_t}C_t+\operatorname{Var}_{\pi_t}Y_t,
\qquad 0\le C_t\le\epsilon_N,
\]
\[
\left|p_N''(t)-\operatorname{Var}_{\pi_t}Y_0\right|
\le\epsilon_N+\sqrt{v_N}\epsilon_N|t|
+\epsilon_N^2t^2/4.
\]
实际边缘下的比较因此允许 \(T_N=o(\chi_{\lceil N\rceil}^c)\)；换成冻结边缘 \(\rho_t\) 的曲率还需要 \(T_N^2=o(\chi_{\lceil N\rceil}^c)\)。两个窗口不能混用。

更直接的响应损失在每个 \(t>0\) 上只有 \(O(\epsilon_N)\) 误差。令
\[
\kappa=E_{\mu_c}\operatorname{sech}^2
\left(\beta_c\sum_{y\sim0}\sigma_y\right),\qquad
\mathcal K_N(t)=\operatorname{Var}Y_0-
\frac{E_{\pi_t}Y_0}{t}.
\]
则实际线性源的 Lee–Yang 乘积给
\[
-\kappa_4(X_N)
\ge\frac6{t^2}
\big[\mathcal K_N(t)-(1-\kappa)\epsilon_N\big]_+.
\]
原场与线性迹场的已审四阶转移误差为 \(O_f(\chi^{-1/2})\)。因此固定 \(t_0\) 的 \(\mathcal K_N(t_0)\) 正下极限会给原 \(D_N\) 的正下极限；该集体输入尚未证明。

本批还逐项保留总四阶累积量中的全部混合项，证明条件独立噪声对四阶的总贡献只有 \(O_f(\chi^{-1})\)。原模型中真实可能出现的邻居图案，使单点条件四阶累积量同时有正号和负号。微观 \(\tanh\) 的非线性因此不能直接充当宏观正幅度。条件中心化另给线性迹场至 \(Y_0\) 的固定复域 mgf 和固定有号源混合矩误差 \(O_f(\chi^{-1})\)；这没有提高原场到线性迹场的旧误差率，也没有给 nonlinear \(Y_0\) 自动赋予 Lee–Yang 性质。

## 5. 真实磁化的温度转移与零场替代的确切失败

证明与审查：[MUI 主稿](../work/magnetic-upper-input.md)、[作者交接](../msg/magnetic-upper-input.md)、[指定审票](../work/magnetic-upper-input-review.md)。

记 \(M_\beta(h)\) 为均匀无量纲场系数 \(h>0\) 下每点磁化，\(P_\beta(h)\) 为每点压力增量。每条无向近邻键在 Gibbs 指数中计一次，温度变化时 \(h\) 保持不变。设 \(\varepsilon=\beta_c-\beta\) 和
\[
\eta=6\varepsilon\,M_\beta(h)/h.
\]
在严格 \(\eta<1\) 时，
\[
1\le\frac{M_c(h)}{M_\beta(h)}\le\frac1{1-\eta},
\qquad
1\le\frac{P_c(h)}{P_\beta(h)}\le\frac1{1-\eta},
\]
\[
0\le P_c(h)-P_\beta(h)
\le\frac{3\varepsilon M_\beta(h)^2}{1-\eta}.
\]
也可用更强的压力条件 \(12\varepsilon P_\beta(h)/h^2<1\)。证明在有限 torus 先用 GHS 得 \(0\le\partial_\beta m\le6m^2/h\) 和 \(0\le\partial_\beta P\le3m^2\)，积分后才取体积极限。等磁化线的思想归属 Aizenman–Fernández 的经典来源；本稿支付原规范常数和实际端点应用。

在原固定非零非负 \(C_c^\infty\) 源上，令 \(A=\|f\|_\infty\)、\(W_N=\sum_xf(x/N)\)、\(h_N=Au/\sqrt{V_N}\)，并写
\[
q_N^{\rm mag}(u)=
\frac{W_NM_{\beta_N}(h_N)}{u\sqrt{V_N}},
\qquad
\theta_N=\frac{6\varepsilon_NV_N}{AW_N}
\asymp_f\varepsilon_N\chi_{\lceil N\rceil}^c.
\]
在 \(\theta_Nq_N^{\rm mag}(u)<1\) 的同一严格条件下，原真实空间源的响应上界为
\[
\frac{p_{\rm orig,N}'(u)}u
\le\frac{q_N^{\rm mag}(u)}
{1-\theta_Nq_N^{\rm mag}(u)}.
\]
当 \(\varepsilon_N\chi_{\lceil N\rceil}^c\to0\) 时，一个独立的固定 \(q_*<1\) 上界就足以产生非高斯响应缺陷。这个正场上界没有得到。

把实际磁化替换成零场线性上界 \(h\chi_\beta\) 无法验证上述严格门槛，因为已审微分不等式给
\[
6\varepsilon\chi_\beta\ge1.
\]
事实上，若原比较量保持有界，必须有
\[
\rho_N(u):=\frac{M_{\beta_N}(h_N)}
{h_N\chi_{\beta_N}}
=O(\varepsilon_N\chi_{\lceil N\rceil}^c).
\]
这是路线成功所需的真实非线性压低，不能由小零场质量代替。固定 \(N\) 再令 \(u\downarrow0\) 会恢复线性比较量，所以没有对整个 \(0<u\le T_N\) 自动成立的有界上界。

## 6. 完整易感率端点与共同原场窗口

证明与审查：[TE 主稿](../work/thermal-endpoint.md)、[作者交接](../msg/thermal-endpoint.md)、[指定审票](../work/thermal-endpoint-review.md)。

对原零场均匀亚临界模型，\(\beta_c/2\le\beta<\beta_c\)、全部实 \(N\ge1\)，设
\[
a_{\beta,N}=6C_*(\beta_c-\beta)\chi_N^c,\qquad
\lambda_N=2(1-\cos(1/N)).
\]
这里 \(\chi_N^c\) 的空间 cutoff 使用整数部分。之前 TMI 已证明的轴向谱界不仅控制谱底，还对每个 \(c>0\) 给完整易感率归一化谱概率
\[
\pi_\beta([c\lambda_N,\infty])
\le(1+c^{-1})a_{\beta,N}.
\]
常数 transfer 项被保留成 \(\pi_\beta\) 在无穷远的原子；没有假设未加权谱测度有限。

实际空间端点概率是
\[
P_\beta(X_\beta=x)=G_\beta(x)/\chi_\beta.
\]
正 transfer 使每个坐标边缘成为归一化双边几何分布的混合。因此对 \(R\ge0\)，
\[
P_\beta(|(X_\beta)_j|\le R)
\le
\left[\left(1+
\frac{(2\lfloor R\rfloor+1)^2\lambda_N}{4}\right)
a_{\beta,N}\right]^{1/2}.
\]
当 \(a_{\beta,N}\le1/256\) 时，
\[
P_\beta\!\left(
\min_{j=1,2,3}|(X_\beta)_j|
>\frac{N}{16\sqrt{a_{\beta,N}}}
\right)\ge\frac58.
\]
这是完整概率的固定正份额，不是一个可能权重趋零的谱底原子。各坐标没有被假定独立。每个固定正阶矩长度和固定正分位长度同样有这个尺度下界；严格的 \(\sqrt\varepsilon\) 质量改进仍保留其额外临界易感率前提。

与 MUI 可以在同一紧支撑源上组成一个无条件窗口。对固定 \(u>0\)、固定 \(K<\infty\)，选择任意
\[
0<\varepsilon_N\le K h_N,\qquad h_N=A u/\sqrt{V_N}.
\]
原方差上下界给
\[
\varepsilon_N\chi_{\lceil N\rceil}^c
\le C_{f,u,K}N^{-1/2}.
\]
另一方面，临界连续性与真实磁化转移使
\[
\frac{M_c(h_N)}{M_{\beta_c-\varepsilon_N}(h_N)}
\longrightarrow1,\qquad
\frac{P_c(h_N)}{P_{\beta_c-\varepsilon_N}(h_N)}
\longrightarrow1
\]
在该温度区间上一致成立。TE 因而给实际零场端点至少 \(5/8\) 的概率落在三个坐标都超过 \(c_{f,u,K}N^{5/4}\) 的区域；固定正阶矩和固定正分位长度也至少为这个量级。严格亚临界 \(\varepsilon_N>0\) 是端点概率可归一化的条件；只有比值定理可以包含 \(\varepsilon_N=0\)。

这个共同窗口使“接近临界”和“原源场尺度”有了同一套明确量词，但比值趋一仍是在比较两个未知的共同幅度。并且
\[
\chi_\beta/\chi_N^c\ge
1/[6\varepsilon\chi_N^c]\longrightarrow\infty
\]
说明完整零场易感率远大于原 cutoff。不能据此推断正场上界。此段使用 \(C_c^\infty\) 源，上一 OIA 新采用段使用完整正 Gaussian 源，二者尚未做跨源扩展。

## 7. 原始来源、同行信用与失败记录

本批的来源检查围绕实际需要的原参数与证明展开：

| 来源 | 实际核读与采用 | 保留的边界 |
|---|---|---|
| Lupu–Werner，arXiv:1511.05524v1 | CC 作者与 reviewer 均核读完整 §1 的有限 current+Bernoulli=FK 证明；实际查看 PDF 页 2–3 | 经典耦合不宣称为新恒等式，不采用 §2 的 loop-soup/GFF 结论 |
| Ott，arXiv:1810.06869v2 | CC 作者读实际页 6、26 与完整 A.1；root 完整读所需 A.1 文本 | p.6 旧印刷缺项由作者再看图核清，所有新比值从 factorial weights 重建；不采用无限恒场混合定理 |
| Aizenman–Fernández，JSP 44 (1986) | MUI 作者与 reviewer 核读原场约定、Appendix B 的 Lemma B.1 及实际印刷页 445–447 | 原文省略的初等计算在新稿补出，不采用高维磁化上幅度 |
| Romain Panis，arXiv:2608.24868v1 | 核读 Proposition 3.11 完整证明及 §§5–6 所需公式；审查者实际查看页 11、16、17、22、25、26 | \(\bar\gamma\) 是探索／擦除边集；(5.20) 使用的磁化 Theorem 2.7 要求 \(d\ge4\)。三维直接预算 \(O(n),O(n),O(a^2n)\) 不能闭合所列估计，未据此宣称一般不可能 |
| ADCS、ADC、FSS、GKS/GHS/Lee–Yang | 依照本 unit 已审原模型合同继承，精确使用范围写入各分支 | 没有把旧页图或旧证书计作本批新原始阅读；ADCS 只给临界连续性，不给衰减率；未使用 ADC 那条未采用的总质量印刷界 |
| Ising 3.3.2 OIA | root 完整读正文与完整审票，独立重建本批采用的有限公式；另有指定范围核查 | 只采用明确的 Gaussian 源接触证书，不把整个祖先链或未采用段自动纳入 |
| Ising 3 native-spectral-response | root 完整读正文与当前 README，据此提出全谱权重问题 | 更强的无条件 square-root 结论所需长 Coulomb／rigidity 来源链未完整审读，不作 TE 前提 |

所有失败访问、文本截断与补读、源缓存身份、author 与 reviewer 的不同读域已保留。下载成功不等于读过全文，摘要不等于证明。TA 的一次并列发现搜索没有产生新采用定理；Newman 等旧未完成原件没有在无新线索时重复访问。

## 8. 交付、复核与继续投入的标准

四条主稿共 1,564 LF，四份作者交接共 512 LF，四份指定审票共 884 LF。root 完整接收四个分支的正文、交接和正式审票；每位作者也已完整读取指定审票并接受。CC 的 root 审查明确披露协调讨论，不声称盲审；其他分支的共享经典来源不增加独立物理输入数。

本批没有运行数学模拟、枚举、符号程序、证明助手或旧数值证书。新增文件的 UTF-8、链接、散列及 Git Merkle 检查只验证交付身份与并发保留。计划新增 18 个文件，仅更新既有 README；250 个旧非 README 文件及 README 从第十三批起的完整历史尾部保留原字节。发布使用新 parent 的完整子树和非强制 expected-head 更新，实际提交及所有并发 siblings 的验证放在出版回执中，不预写发布成功。

接下来优先投入三项真正缺少的输入：

1. **实际支持几何的正频率。** 在正确 response-root 律下，证明三个相隔对数尺度的奇基数组出现的固定正概率，或其原场 \(du/u\) 积分下界。局部奇性搬移成本与有限组件奇偶已支付。
2. **实际集体磁响应的正损失。** 在 \(\pi_{t_0}\) 下证明 \(\mathcal K_N(t_0)\) 或相应集体方差积分的正下极限。可继续分析真实 \(Q\) 边缘的局部有效作用量，但不能先假定该边缘高温或多自旋系数铁磁。
3. **共同温度窗口中的正场上界。** 寻找原 \(q_N^{\rm mag}\) 或压力比较量的严格上裕度。所需 \(\rho_N=O(\varepsilon_N\chi_N^c)\) 已明确，零场线性替代已被排除为本判据的验证手段。

任何方向只有补上这些概率、积分或幅度中的一项，才足以升级非高斯证书。更长的单路径、更多微观局部噪声或再次确认 Lee–Yang 符号，都不替代这一输入。完整原题其余极限、核与共形量词也仍需各自完成。
