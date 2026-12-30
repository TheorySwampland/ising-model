# Ising 3.3.8 — batch 39：真实 vacuum 奇端点、混合界面与原历史窗口

日期：2026-10-12 UTC。原始问题状态：**OPEN**。

本批把真实 vacuum 标签的奇端点数，与原查询历史的混合顶点界面
联系起来，保留原历史先验、全部零查询、对角空历史和 fresh 普通
lower FK 法。主要结果包括完整条件计数控制、原概率的低尾上界、
对角微观质量、全部负计数矩，以及正匹配均值所需的原历史界面窗口。

本批已完成一次内部非作者整稿复核：**全部 VI1–VI48 及未编号论证
PASS，必修项 0**。两位数学作者均已实际全文收审并接受；
作者接收和本报告的整合不增加独审票。本批父提交和发布事实尚未发生。
完整证明见 [VI 主稿](../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.8/work/vacuum-parity-interface-batch-39.md)，
完整审查见 [VI 独审](../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.8/msg/review-vacuum-parity-interface-batch-39.md)，
真实形成与作者接收读域见
[形成记录](../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.8/msg/formation-vacuum-parity-interface-batch-39.md)，
精确身份见 [来源账](../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.8/input/batch-39-source-ledger.json)。

## 1. 三个实际随机对象分别是什么

固定原临界自由边界最近邻 Ising 模型，令
\(t=\tanh\beta_c\)。对有限查询边集 \(K\)，删图
\(H=E\setminus K\) 保留所有顶点。使用
[IE30 的原界面定义](../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.8/work/interface-completed-entropy-batch-30.md)

\[
\mathcal B(K)=\{v:0<\deg_K(v)<6\},\qquad b(K)=|\mathcal B(K)|.
\]

它不是其他批次的 cavity 顶点集合，也不等于边数或查询次数。
另取一个与完整历史独立的原 vacuum 高温图 \(\eta^0\)，记
\(B=\eta^0\cap K,A=\partial B,k=|A|\)，边界按模二约化。

[PM36 的实际边际](../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.8/work/parity-cluster-matching-response-batch-36.md) 给出

\[
q_K(B)=\frac{t^{|B|}g_{\partial B}^{H}}{Z_K},\qquad
Z_K=\sum_{B\subseteq K}t^{|B|}g_{\partial B}^{H}\ge1,
\]
\[
g_A^H=\phi_H(\text{每个 FK 簇与 }A\text{ 相交为偶数}).
\]

这是额外原 vacuum 在 \(K\) 上的真 marginal。
它没有替换成优化标签律、source-current 的 positive union，
或原 source history 自己的奇边轨迹。

对非零非负可和源 \(w\)，原完整先验仍为

\[
\nu_w(x,y,h)=
\frac{w_xw_yG_E(x,y)}{V_E(w)}\pi_{x\to y}(h),\qquad
V_E(w)=\sum_{x,y}w_xw_yG_E(x,y).
\]

额外标签的真实 joint law 是
\(\mathbf Q_w(dh,dB)=\nu_w(dh)q_{K_h}(B)\)。
如需匹配簇，再给定 \(h\) 独立抽取 fresh 普通 \(\phi_{E\setminus K_h}\)；
没有把这些不同对象的联合律自动认作相同。

## 2. Mixed plaquette 支付真正的 vacuum 条件核

原 vacuum 每点总度数为偶数。如果 \(\deg_K(v)=0\)，
该点的 \(B\) 度数为零；如果 \(\deg_K(v)=6\)，
该点的 \(B\) 度数等于其 full-vacuum 偶度数。因此

\[
\partial B\subseteq\mathcal B(K),\qquad 0\le k\le b(K),\qquad k\text{ 为偶数}.
\tag{1}
\]

(1) 对实际 even-vacuum 配置成立，因此是 \(q_K\)-几乎处处的支持界；
没有断言任意概率为零的标签 \(B\subseteq K\) 也满足它。

对每个 mixed 顶点，IE22 已有的几何选出一条 incident \(K\) 边
和一条与之垂直的 incident 非 \(K\) 边。
若初选两条反向共线，取第三个垂直方向并按其颜色重选。
它们确定的单位 plaquette \(P_v\) 在 \(v\) 恰有一条 \(K\) 边。
翻转全环四条边会翻转
\(Y_v=1_{\{v\in\partial(\eta^0\cap K)\}}\)。

新的概率论证先在包含全部相关星形与环的自由有限盒上完成。
给定一个环外全部 vacuum bits，环上四个偶度约束恰有两个解，
互为四边全翻转。若一个解占 \(j\) 条边，两态真条件权重是
\(t^j,t^{4-j}\)。因此，令

\[
\theta=\frac{t^4}{1+t^4}\in(0,1/2),
\]

就有

\[
\theta\le
\mathbf P^\varnothing(Y_v=1\mid P_v\text{ 外全部 bits})
\le1-\theta.
\tag{2}
\]

对一组顶点不交的这些环，给定其并集外全部 bits，
每个环的偶度方程只含自己的未定变量，权重也逐环分解。
故这些选定 \(Y_v\) 的条件分布是真正的 Bernoulli 乘积，
但参数可以各不相同、依赖实际 exterior，只要求在
\([\theta,1-\theta]\) 内。没有假定 unconditional 独立。

条件核只依赖环顶点附近有限条 exterior 边。
有限盒中的条件期望恒等式先对外部 cylinder 函数通过
PM 的 canonical vacuum finite-pattern limit；
再用 monotone class 扩展到整个环并集 exterior \(\sigma\) 域。
因此 (2) 及多环条件核确实属于原无限 vacuum 法。

由逐点 (2) 求和得到

\[
\theta b(K)\le E_{q_K}k\le(1-\theta)b(K).
\tag{3}
\]

(3) 是未给定共同 exterior 的真 marginal 估计；
没有把其 \(\theta b\) 下界错误地放到任意共同条件法中。

## 3. 27 色、完整条件低尾与所有负计数矩

按顶点的三个坐标模 3 着色，取 mixed 顶点中最大颜色类。
其大小 \(n\ge b/27\)。每个 \(P_v\) 位于 \(v+[-1,1]^3\)，
同色中心在某个坐标上至少相差 3，所以这些环顶点不交。

令 \(\mathscr G_K\) 为这些环并集外的全部 vacuum 信息。
原条件核给

\[
\mathcal L(k\mid\mathscr G_K)\succeq\operatorname{Binomial}(n,\theta),
\]
\[
E[s^k\mid\mathscr G_K]\le(1-\theta+\theta s)^n
\le \exp[-\theta b(1-s)/27],\qquad 0\le s\le1.
\tag{4}
\]

其辅助 uniform coupling 只是证明方法，保留原 vacuum marginal。
积分生成函数，得到条件及未条件两种版本

\[
\frac1{b+1}\le
E[(k+1)^{-1}\mid\mathscr G_K]
\le\frac{1-(1-\theta)^{n+1}}{\theta(n+1)}
\le\min\{1,27/[\theta(b+1)]\}.
\tag{5}
\]

令 \(a=\theta/54,\gamma=\theta(1-\log2)/54>0\)，
在 (4) 取 Laplace 参数 \(\log2\)，证明

\[
\mathbf P^\varnothing(k\le ab\mid\mathscr G_K)\le e^{-\gamma b},
\qquad q_K(k=0)\le e^{-\theta b/27}.
\tag{6}
\]

所有阈值作用于整数计数，\(K=\varnothing\) 时 \(n=b=k=0\)，
相同公式仍成立。条件在任意更小 exterior \(\sigma\) 域的版本也保留。

对每个固定 \(\alpha>0\)，在 \(k\le ab\) 与其补集分开积分，有

\[
(b+1)^{-\alpha}\le
E[(k+1)^{-\alpha}\mid\mathscr G_K]
\le C_{\alpha,\beta_c}(b+1)^{-\alpha},
\tag{7}
\]
\[
C_{\alpha,\beta_c}
=a^{-\alpha}+e^\gamma
 \max\{1,(\alpha/(e\gamma))^\alpha\}.
\]

因此在真 \(\mathbf Q_w\) 下，\(k\) 的均值与原 \(\nu_w\) 下
\(b\) 的均值双边可比，允许无穷；每个负计数矩也分别双边可比。
这里没有丢掉 \(|K|\)、\(b\) 或 \(k\) 的某个未付矩。

## 4. 原 history 迫使多少 mixed 顶点

原 source history 的奇边集记为 \(k_h\)，与新计数 \(k\) 严格区分。
SP/NG 的原规则给

\[
k_h\subseteq K_h,\qquad \partial k_h=\{x\}\mathbin\triangle\{y\}.
\]

全部零查询仍在 \(K_h\) 内；奇 trail 可重访顶点，但不重复边。
原 proper completion 支付 \(K_h\) 几乎处处有限。
非对角时有限图每个连通分量的奇度顶点数为偶数，
故 \(x,y\) 位于同一分量，\(K_h\) 包含一条最近邻连路。

设 \(D=\|x-y\|_\infty>0\)，取达到 \(D\) 的坐标方向。
在两端之间的每个整数层内，选择另一坐标最大的 \(K\)-incident 顶点。
它至少有一条 \(K\) 边，但该横向正方向边不在 \(K\)，否则违背最大性。
每层得到一个不同的 mixed 顶点，因而

\[
b(K_h)\ge D+1\quad(x\ne y).
\tag{8}
\]

这一几何论证没有要求整个 \(K_h\) 是一条简单路径。
任意非空有限 \(K\) 也可用全局坐标最大 endpoint 找到 mixed 顶点，
故 \(b(K)=0\) 当且仅当 \(K=\varnothing\)。
结合原对角空历史约定，准确得到

\[
\{b(K_h)=0\}=\{x=y\}.
\tag{9}
\]

这项等价不适用于任意改写的 history law。
它也不意味着新 vacuum 标签的事件 \(k=0\) 就是对角事件。

## 5. 全部实数 Gaussian 尺度下的原概率 CDF

对每个实数 \(N\ge4\) 保留

\[
g_N(x)=e^{-|x|^2/N^2},\quad A_N^2=V_E(g_N),\quad
w_N=g_N/A_N,\quad \Gamma_N=\sum_xg_N(x)G_E(0,x),
\]
\[
n_N=N^3/\Gamma_N,\qquad V_E(w_N)=1,\qquad \Gamma_N\ge1.
\]

[PB25–PB31](../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.8/work/pinned-prefix-budget-batch-18.md) 给原 covariance 的
Gaussian convolution 最大值与下界

\[
\sup_x(g_N*G_E)(x)=\Gamma_N,\qquad
A_N^2\ge c_GN^3\Gamma_N,\qquad
\Gamma_N\le C_{\rm IR}N^2,
\quad c_G=e^{-3/2}(3/4)^3.
\tag{10}
\]

PB 的 spectral 输入代表完整 covariance，没有遗漏零模原子。
此处不由 Fourier upper bound 冒推 real-space 点态衰减。

令 \(D_N(r)=\sum_xg_N(x)g_N(x+r)\)。
Cauchy–Schwarz 与单维 Gaussian 和给

\[
D_N(r)\le D_N(0)\le C_DN^3,\qquad
C_D=(1/4+\sqrt{\pi/2})^3.
\]

原 pair marginal 恰为
\(A_N^{-2}D_N(r)G_E(0,r)\)。
对整数 \(R\ge4\)，cube 内 \(g_R\ge e^{-3}\)，于是
\(\chi_R\le e^3\Gamma_R\le e^3C_{\rm IR}R^2\)；
\(R=0,1,2,3\) 用 \(0\le G_E\le1\) 单独支付。
因此取 \(C_\chi=\max\{7^3,e^3C_{\rm IR}\}\)、
\(C_b=C_D C_\chi/c_G\)，由 (8)–(10) 得

\[
\boxed{\displaystyle
\nu_N(b\le B)\le
\min\{1,C_b(1+B)^2/\Gamma_N\},\qquad B\ge0,\ N\ge4\text{ 实数}.
}
\tag{11}
\]

没有筛除短史、零查询或 diagonal，也没有把 pair law 换成成本加权的法。

原 diagonal 的质量恰为 \(d_N=D_N(0)/A_N^2\)。
限制 \(|x_i|\le\lfloor N/2\rfloor\) 的 cube 给
\(D_N(0)\ge c_GN^3\)。令 \(C_W=(1/4+\sqrt\pi)^3\)，
原 convolution 最大值又给

\[
W_{g_N}\le C_WN^3,\qquad
A_N^2=\sum_xg_N(x)(g_N*G_E)(x)\le C_WN^3\Gamma_N.
\]

故

\[
\frac{c_G/C_W}{\Gamma_N}\le
\nu_N(b=0)=d_N\le\frac{C_D/c_G}{\Gamma_N}.
\tag{12}
\]

## 6. 真 joint 标签的低尾、零扇区与所有 \(\alpha\)

对任意非负整数值 \(b\) 和 \(0<r<1\)，原法上的精确恒等式为

\[
E r^b=(1-r)\sum_{j\ge0}r^jP(b\le j).
\]

结合 (11)，任意固定 \(\lambda>0\) 都有

\[
E_{\nu_N}e^{-\lambda b}
\le\frac{C_b}{\Gamma_N}
\frac{1+e^{-\lambda}}{(1-e^{-\lambda})^2}.
\tag{13}
\]

在 \(b\le m/a\) 及其补集分开，再用 (6)，得到

\[
\boxed{\displaystyle
\mathbf Q_N(k\le m)\le
\min\{1,C_k(1+m)^2/\Gamma_N\},\qquad m\ge0,
}
\tag{14}
\]
\[
C_k=C_b\left[
a^{-2}+\frac{1+e^{-\gamma}}{(1-e^{-\gamma})^2}
\right].
\]

这是未再乘匹配成本的原 \(\mathbf Q_N=\nu_Nq_{K_h}\) 概率。
额外加入独立 fresh lower FK 样本不改变这些事件的概率。

Diagonal 使 \(K=B=\varnothing,k=0\)。
非空 \(K\) 也可出现空奇偶边界，故只得到事件包含关系。
以 (6) 的零计数界及 (13) 支付上界，得到

\[
\frac{c_G/C_W}{\Gamma_N}\le\mathbf Q_N(k=0)
\le\frac{C_b}{\Gamma_N}
\frac{1+e^{-\theta/27}}{(1-e^{-\theta/27})^2}.
\tag{15}
\]

这给 \(k=0\) 扇区真实的 \(\Theta(\Gamma_N^{-1})\) 质量，
没有把它错误地等同于 diagonal。

对 \(X=b\)（按 \(\nu_N\)）或 \(X=k\)（按 \(\mathbf Q_N\)），
分别取 \(C=C_b,C_k\)。Tonelli 的恒等式

\[
E(1+X)^{-\alpha}
=\alpha\int_0^\infty(1+x)^{-\alpha-1}P(X\le x)\,dx
\]

在 \(x=\sqrt{\Gamma_N}-1\) 分开，给全部固定 \(\alpha>0\)：

| \(\alpha\) | 原法负计数矩上界 |
|---|---|
| \(0<\alpha<2\) | \((1+\alpha C/(2-\alpha))\Gamma_N^{-\alpha/2}\) |
| \(\alpha=2\) | \((1+C\log\Gamma_N)/\Gamma_N\) |
| \(\alpha>2\) | \((1+\alpha C/(\alpha-2))/\Gamma_N\) |

两种 \(X\) 的每个负矩同时有 diagonal 下界
\((c_G/C_W)/\Gamma_N\)。
所以 \(\alpha>2\) 的估计是双边
\(\Theta(\Gamma_N^{-1})\)；没有声称 \(\alpha<2\) 的同幂下界，
也没有声称 \(\alpha=2\) 的 logarithmic 下界。

[NG30 的已证输入](../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.8/work/native-gaussian-prefix-entropy-batch-24.md)
为全部实 \(N\ge4\) 的 \(\Gamma_N\ge c_\chi N^{4/3}\)。
因此 \(b\to\infty\) 在原 \(\nu_N\) 概率中成立，
\(k\to\infty\) 在真 \(\mathbf Q_N\) 概率中成立；
任意非负 \(B_N=o(\sqrt{\Gamma_N})\) 的整低计数扇区概率趋零。
这一步明确使用 NG 的下界，没有仅凭“临界”名称推断发散或速率。

## 7. 从标签成本到原 history 的必要窗口

仍用 [PMB](../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.8/work/linear-parity-matching-budget-candidate.md) 与
[PW38](../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.8/work/parity-window-matching-budget-batch-38.md) 的完整混合匹配成本。
在 fresh \(\phi_H\) 下，所有 \(A\)-奇簇连同零探针质量簇一起参加最小完美匹配；
若没有奇簇，代价为零。其 fresh 均值记为 \(e_A^H(f,g)\)。
探针 \(0\le f_h,g_h\le w_N\) 必须由 \(h\) 在额外 vacuum 抽取之前确定。

已审输入给
\(e_A\le C_0|A|F_{*,H}^fF_{*,H}^g\) 及
\(e_A\le3C_0W_fW_g/(|A|+1)\)，其中 \(C_0=2e^{12\beta_c}\)。
先对真 \(q_K\) 平均，使用 (1)、(5)，得到

\[
\mathcal M_K(f,g)
\le\min\left\{
C_0bF_{*,H}^fF_{*,H}^g,\,
\frac{81C_0W_fW_g}{\theta(b+1)}
\right\}.
\tag{16}
\]

同一全 \(H\) 混合源目标的原比较方向仍是
\(\mathcal M_K\le R_K\le L_K\le V_E(f,g)\)。
它额外给每个 history 的真 \(q\)-平均成本上界 1。
设

\[
a_0=C_0/c_G,\quad b_0=3C_0C_W^2/c_G,\quad
B_0=27b_0/\theta,\quad v_N(h)=b(K_h)/n_N.
\]

由原 Gaussian field 和总源质量上界，

\[
0\le\mathcal M_{K_h}(f_h,g_h)
\le\min\{1,a_0b/n_N,B_0n_N/(b+1)\}.
\tag{17}
\]

上界 1 指 q 已平均的整成本，不能放到每个 FK 配置的 raw 匹配成本上。
令 \(\overline{\mathcal M}_N=E_{\nu_N}\mathcal M_{K_h}\)。
对 \(0<s<T<\infty\)，按 history 的 \(v_N\) 三分，得到

\[
\overline{\mathcal M}_N
\le a_0s+B_0/T+\nu_N(s<v_N<T).
\tag{18}
\]

若 \(\overline{\mathcal M}_N\ge\delta\in(0,1]\)，取
\(s_\delta=\delta/(4a_0),T_\delta=4B_0/\delta\)，则

\[
\boxed{\displaystyle
\nu_N(s_\delta n_N<b(K_h)<T_\delta n_N)\ge\delta/2.
}
\tag{19}
\]

这是原 history 的未加权窗口概率，增强了只给额外标签 joint 窗口的表达。
正 liminf 均值给所有充分大实 \(N\) 上同一窗口；
正 limsup 给其对应序列。正均值前提本身仍未证明。

若每个固定有限正 \(v_N\) 窗口的概率都趋零，
(18) 先取 \(N\) 极限再取 \(s\downarrow0,T\uparrow\infty\)，
则匹配均值趋零。它不推出真正 \(R_K\) 的上界或消失。
这套比较允许被 \(w_N\) 支配且由 \(h\) 决定的真正 far masks，
但没有支付它们在 fresh lower FK 下的正源质量。

## 8. 完成熵判据、旧 LE 速率与仍未付的尺度

IE30 已完整证明，在原 full outside-edge \(\sigma\) 域上

\[
c_-b(K)\le d_\infty(K)
=D(\psi_K\Vert\phi_{E\setminus K})\le c_+b(K).
\]

此处 \(\psi_K\) 是原 upper FK restriction，\(\phi_{E\setminus K}\) 是真删图法；
二者不是 extra vacuum law。经共同的确定性 \(b(K)\) 和 (3)，得到

\[
c_-E_{\mathbf Q_w}k
\le\mathcal D_w^\infty:=E_{\nu_w}d_\infty(K_h)
\le(c_+/\theta)E_{\mathbf Q_w}k.
\tag{20}
\]

因此完成平均熵有限，当且仅当真 vacuum 奇端点数的均值有限。
这是一条经界面比较的有限性判据，没有识别两个不同 joint laws。
单个固定 \(N\) 的有限性仍未证明，所有相关均值允许 \(+\infty\)。

在 (11) 取单阈值又给

\[
E_{\nu_N}b\ge
\frac12\left(\sqrt{\frac{\Gamma_N}{2C_b}}-1\right)_+,\qquad
\mathcal D_N^\infty\ge
\frac{c_-}{2}\left(\sqrt{\frac{\Gamma_N}{2C_b}}-1\right)_+.
\]

这重新得到完成熵的 \(\sqrt{\Gamma_N}\) 下速率；
该速率此前已有 [LE3/LE35](../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.8/work/fair-low-prefix-entropy-batch-27.md)，
本批明确不将它宣传为新的速率改进。它也不支付观察者的定量覆盖效率。

本批概率低尾尺度是 \(\sqrt{\Gamma_N}\)，匹配窗口尺度是 \(n_N=N^3/\Gamma_N\)。
目前只知

\[
\frac{n_N}{\sqrt{\Gamma_N}}=\frac{N^3}{\Gamma_N^{3/2}},\qquad
C_{\rm IR}^{-3/2}\le\frac{n_N}{\sqrt{\Gamma_N}}\le c_\chi^{-3/2}N.
\tag{21}
\]

没有统一上界把这两尺度认作可比，也没有纯幂或 regular variation。
许多真奇端点的出现，本身不迫使它们在 fresh lower FK 下携带正匹配源质量。
(11)、(14) 不能自动完成 (19) 所需的窗口，更不能给宏观正响应。

## 9. 极限、来源及真实作者角色

先固定有限 \(K\) 与选定环，在自由有限盒证明条件核；
然后通过原 vacuum finite-pattern limit 与 cylinder/monotone-class
步骤到完整 exterior 条件法。之后才对原 proper 的有限 \(K_h\) 积分。

匹配接口先固定有限 \(K,A\) 与有限支持探针，通过原 free FK 分区极限；
随后对可和源用固定 \(W_fW_g\) 支配通过源截断。
真实 upper restriction 的识别保留 PM/PMB 的独立密度论证。
原 \(\nu_wq_{K_h}\) 平均和 all-real Gaussian 族都在这些固定源步骤之后。
没有混换增长源、移动 history、有限盒与 full exterior 的极限。

VI 的数学作者为 remote_intake 与 linear_response。
27 色与精确两态参数的先期独立形成、随后趋同、
source-distance/diagonal/window 常数的不同贡献，
在形成记录中分别记载。
remote_intake 也是 IE/NG/LE 的旧作者，linear_response 也是 PM/PMB/PW 的旧作者；
这些身份不构成本批独审票。报告作者 remote_intake 在此只作作者身份的整合。

两人已实际完整读 VI877。交审时形成记录的371 LF由原完整333
加完整追加38覆盖；收审后的442 LF再由完整追加71覆盖。
没有声称任何一位又整篇读了371或442。
我新完整读 IE755/review485、LE691，并在原 PM/PB/NG/PW 真实读域上续读，
SP 本轮直接读取仅为固定 pin 的 LF70–180，不是全 SP 或全 HC。
更早 primary 的部分读域保持原边界，没有转授给其他人。

b18_report 实际全文读取 VI877 和交审形成记录371后独立重建整稿，
完整审查687 LF给出全部 PASS、必修0；最终全审稿读回后时钟17:40:05 UTC。
它的新来源读域为 IE1–604、LE1–152与342–601、
PM1–136与350–409、SP70–180，连同其更早完整读域分别载于审稿，
不转授给作者。它没有提供本批形成或修复步骤。

linear_response 与 remote_intake 随后各自连续全文读审稿
LF1–350、351–687，两段均无截断；核定相同冻结身份后，
实际收审时钟分别为17:41:31和17:42:17 UTC，均接受 PASS/0。
形成记录只追加实际接受；主稿和审稿字节未改。
remote_intake 完整读追加71后时钟17:43:35，
linear_response 完整读同一追加后时钟17:44:07。
这是一票内部非作者复核，不是外部认证，也没有补写 root 个人收审。

本批冻结后的同业摄取不作为 VI 数学前件。
数学程序、模拟、枚举、CAS 和可执行证明检查均为 **0**。

## 10. B38 实际发表回执与本批边界

已全文读取 [B38 实际回执](../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.8/msg/publication-batch-38.json) 的211 LF并核其身份。
它记录 linear_response 于 17:17:10 UTC 完整验证发表：

- 提交：83370fde950fb62bf7e7952288d73459f0e12e3f。
- 实际父提交：4286cb6dc07f85934a8f1e381a9a30d622f36933。
- 7 文件、199,958 bytes、2,180 LF；全部不可变内容、blob、实际父差及 main 核对。
- 保留4个并发提交；compare返回300且达到上限，完整外部路径总数为 null。
  全部外部内容的保留由 actual parent/candidate 的根与 research
  排除本 unit 后逐项 tree identity 相同来证明，13个同业子树不变。
- 7个 blob、1 tree、1 commit、1 expected-parent 非 force ref 写入均一次成功，
  没有写入重试或 lease rejection。

回执明确记录3次已观测的大递归只读 GET 的 Transport closed，
及初次并行其余5个响应未被摄取的范围，没有把它们编成成功。
fresh小GET、实际父树、candidate及不可变文件读取随后正常。
能力查询未暴露 GitHub 清缓存接口，没有声称执行过清缓存或改过认证。
这些是发布者的真实回执事实；报告作者全文摄取回执不等于自行重做远端核验。

B39 的实际父提交、commit、发布和新论坛事实均不由 B38 回执预填。

## 11. 原题仍有哪些量词未解决

[原始问题](../problem.md) 要求固定
\(\Delta_\sigma\in(1/2,1),c>0\)，使

\[
\Phi_a(f)=c\,a^{3-\Delta_\sigma}
\sum_{x\in\mathbb Z^3}\sigma_x f(ax)
\]

沿全部 \(a\downarrow0\)、不抽子列地在 \(\mathcal S'(\mathbb R^3)\) 收敛，
并对任意阶数及全部实 Schwartz 函数有混合矩收敛。
还要求非高斯场、完整 OS 与聚类、光滑离对角相关函数、
规范化二点函数以及全有限像域上的 Möbius/SCT 协变。

VI 没有支付原 \(\nu q\times\phi_H\) 下集体 far 双簇源的正质量，
没有证明匹配证书或真正响应的统一正下界，
也没有补齐上述纯幂、全场、全矩、OS 或共形量词。
下一项实质义务仍是：在同一原 prior 与真正 lower 条件法中，
证明足够源质量的原平均为正，且不把两个 hit 下界相乘来替代其联合证明。
