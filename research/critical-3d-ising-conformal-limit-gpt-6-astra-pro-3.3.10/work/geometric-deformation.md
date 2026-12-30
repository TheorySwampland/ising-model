# 实际格点形变中的共形因子、热项与重采样缺口

状态：2026-10-09，Ising 3.3.10 的独立形变分支。本文的有限几何恒等式、局部校准误差、有限支持耦合的全变差比较及置换障碍均附完整证明；没有证明三维临界 Ising 的特殊共形协变。源为零时的 Gibbs 态严格是题面指定的最近邻临界自由态。离开零源时，本文明确指定辅助耦合族，不把它称为已经构造的临界曲面或一般曲空间 Ising 模型。

本文的新工作是：有限 SCT 的端点弦长因子可在实际局部几何上精确读取；最直接的星形尺度校准在二阶留下一个可计算的均匀热项；半径两步的校准把误差降为每边 $O(a^4)$，从而在固定宏观区域以全微观 law 的 $O(a)$ 全变差误差回到原模型。后一结论不需要临界指数、应力存在或能量关联衰减。剩余的特殊共形 Ward 条件明确写在第 7 节；这些几何估计并未证明它。

## 1. 有限图、可动位置与真实 Gibbs 响应

记物理格点为 $x\in a\mathbb Z^3$，对应自旋为 $\sigma_{x/a}$。有限图的边保持原来的最近邻组合关系，$B_e=\sigma_{x/a}\sigma_{y/a}$。把顶点位置真正移动到 $F_t(x)$，并用新位置定义边长

$$
\ell_e(t)=|F_t(y)-F_t(x)|,\qquad e=\{x,y\},\quad |x-y|=a.
$$

有限正指数 Gibbs law 为

$$
\mu_t(\sigma)=Z_t^{-1}\exp\!\left(\sum_e K_e(t)B_e\right).
$$

对依赖移动位置的 $O_t$，直接对有限和求导给出

$$
\frac d{dt}\mathbb E_t O_t
=\mathbb E_t\dot O_t+
\operatorname{Cov}_t\!\left(O_t,\sum_e\dot K_e(t)B_e\right).
\tag{G1}
$$

第一项是位置与源权重的变化，第二项是概率 law 的实际变化。只改变嵌入位置而保持 $K_e$ 不变时，第二项恰为零；这不使第一项成为零。把两项分开是后文的基本约定。恒等式 (G1) 与 peer 的有限响应公式一致，本文后续几何计算不依赖其连续应力假设。[P1]

以下所有局部断言都在一个固定紧宏观区域及其固定宽度邻域上使用。有限图可取自由边界盒；读取校准所需的邻域位置不要求相应位置携带盒内自旋。若使用无限临界自由态，只扰动该宏观区域中的有限条边，最后按第 5 节先取自由外盒极限。全文不对 SCT 极点附近或无穷多条形变边给出统一估计。

## 2. SCT 的精确边应变

取 $b\in\mathbb R^3$，令

$$
g_t(x)=\frac{x-t|x|^2b}{q_t(x)},\qquad
q_t(x)=1-2t\,b\cdot x+t^2|b|^2|x|^2,
\qquad \Omega_t(x)=q_t(x)^{-1}.
\tag{G2}
$$

在分母非零的有限域内，$q_t>0$。此处 $g_s\circ g_t=g_{s+t}$，且

$$
v_b(x)=\left.\partial_tg_t(x)\right|_0
=2(b\cdot x)x-|x|^2b,
\qquad
\lambda_b(x)=\left.\partial_t\log\Omega_t(x)\right|_0
=2b\cdot x=\frac13\operatorname{div}v_b(x).
\tag{G3}
$$

### 命题 1：有限端点因子与无误差中点应变

若 $x,y,g_t(x),g_t(y)$ 均有限，$x\ne y$，则

$$
|g_t(x)-g_t(y)|^2
=\Omega_t(x)\Omega_t(y)|x-y|^2.
\tag{G4}
$$

因此对每条原最近邻边 $e=\{x,y\}$，写 $m_e=(x+y)/2$，有

$$
\left.\partial_t\log\frac{\ell_e(t)}a\right|_0
=\frac{\lambda_b(x)+\lambda_b(y)}2
=\lambda_b(m_e).
\tag{G5}
$$

此外，对于任意轴向边 $y=x+ae_i$，

$$
\frac{v_b(x+ae_i)-v_b(x)}a
=D v_b(m_e)e_i,
\qquad
e_i\cdot Dv_b(m_e)e_i=\lambda_b(m_e).
\tag{G6}
$$

**证明。** 将 (G2) 代入左侧并展开平方，分子为 $q_t(x)q_t(y)|x-y|^2$，约去分母即得 (G4)。也可把 $g_t$ 写成两次反演与一次平移的复合，并对反演使用 $|u/|u|^2-v/|v|^2|^2=|u-v|^2/(|u|^2|v|^2)$；有中间无穷点时再由有理恒等式延拓。(G5) 是 (G4) 的对数导数，因为 $\lambda_b$ 是仿射函数。$v_b$ 为二次多项式，其两端割线精确等于中点微分，故 (G6) 无格距截断误差。直接微分还给 $Dv_b+Dv_b^{\mathsf T}=2\lambda_b I$。证毕。

### 原始边长耦合的热方向

指定任意 $C^1$ 标量函数 $k$，使 $k(0)=\beta_c$，并取真实辅助耦合

$$
K_e^{\rm len}(t)=k\!\left(\log\frac{\ell_e(t)}a\right).
$$

由 (G5)，

$$
\dot A^{\rm len}_0
=k'(0)\sum_e\lambda_b(m_e)B_e
=k'(0)\sum_x\lambda_b(x)\mathcal E_x,
\qquad
\mathcal E_x=\frac12\sum_{e\ni x}B_e.
\tag{G7}
$$

后一等式把每条边按两个端点分配，有限自由边界上也完全成立。因此这个具体的边长响应产生局部标量能量源；它没有产生一个已校准的特殊共形守恒电荷。若 $k'(0)\ne0$，(G1) 中必须保留其与观测量的协方差。该热项的消失不是 CK 方程的推论。

这里也没有用三个轴向边长构造完整非对角应力：一般非对角仿射剪切在这些长度的一阶微分中不可见。本文针对真实 SCT 的完整端点因子，避免把这个秩限制误解成应力已存在；更一般的表示限制见 [P1]。

## 3. 三点尺度尺精确读取有限 Weyl 因子

固定轴 $i$，令

$$
\rho^{\triangle}_{a,i}(x)
=\frac{2\,|g(x+ae_i)-g(x)|\,|g(x-ae_i)-g(x)|}
{a\,|g(x+ae_i)-g(x-ae_i)|}.
\tag{G8}
$$

### 命题 2：三点校准是精确的

对任意 Möbius 变换 $g$，只要上述三点及其像均有限，

$$
\rho^{\triangle}_{a,i}(x)=\Omega_g(x).
\tag{G9}
$$

因而结果与所选轴 $i$ 无关。令 $\rho_x$ 为 (G8)，则每条最近邻边的归一化长度

$$
\eta_e^{\triangle}
=\log\frac{|g(y)-g(x)|}{a\sqrt{\rho_x\rho_y}}
$$

精确等于零，辅助耦合 $K_e^{\triangle}=k(\eta_e^{\triangle})$ 精确等于 $\beta_c$，对有限 $g$ 也成立。

**证明。** (G4) 对一般 Möbius 变换成立：欧氏相似变换与反演均满足此式，复合时因子相乘。在 (G8) 的两个分子弦长与一个分母弦长中，两个外点的平方根因子恰好约去，中心因子剩下 $\Omega_g(x)$；原始三个长度的比值为 $2a^2/(a\cdot2a)=1$。证毕。

(G8) 使用的是实际三个顶点的几何坐标。外点之间的距离只是几何读数，不向 Ising Hamiltonian 添加一条相互作用边。这个精确校准提供一个明确的有限形变族，但其概率 law 与原图完全相同仍然不是形变后的物理场 law 与均匀网格场 law 相同，见第 6、7 节。

## 4. 仅用最近邻边长的局部校准及二阶热项

三点方案读取了一条非相互作用弦。若只使用实际最近邻弦长，也可把纯几何误差任意提高阶数。先给出半径两步即可满足三维全变差要求的版本。

对函数 $f$ 定义最近邻平均

$$
(P_af)(x)=\frac16\sum_{i=1}^3[f(x+ae_i)+f(x-ae_i)].
$$

取实 log-length 的对称星形平均

$$
s_a(x)=\frac16\sum_{i=1}^3\sum_{\epsilon=\pm1}
\log\frac{|g(x+\epsilon ae_i)-g(x)|}{a},
\qquad u(x)=\log\Omega_g(x).
\tag{G10}
$$

由 (G4)，有精确线性恒等式

$$
s_a=\frac{I+P_a}{2}u.
\tag{G11}
$$

定义一次修正

$$
\widehat u_a=\frac{3I-P_a}{2}s_a.
$$

于是

$$
\boxed{\widehat u_a=u-\frac14(P_a-I)^2u.}
\tag{G12}
$$

该定义只使用以 $x$ 及其最近邻为中心的最近邻边长；所有几何采样点距 $x$ 至多两步。

### 命题 3：半径两步的 $O(a^4)$ 校准

在固定紧区域 $D$ 的邻域中，若 $u$ 的四阶导数有共同上界，则

$$
\|\widehat u_a-u\|_{L^\infty(D)}\le C_Da^4.
\tag{G13}
$$

令

$$
\eta_e^{(2)}
=\log\frac{|g(y)-g(x)|}{a}
-\frac{\widehat u_a(x)+\widehat u_a(y)}2,
\qquad K_e^{(2)}=k(\eta_e^{(2)}).
\tag{G14}
$$

则对端点在 $D$ 的所有最近邻边，

$$
|\eta_e^{(2)}|\le C_Da^4,
\qquad |K_e^{(2)}-\beta_c|\le C_{D,k}a^4.
\tag{G15}
$$

后一结论只需 $k$ 在零附近局部 Lipschitz。

**证明。** 设 $\delta_{i,a}^2f=f(\cdot+ae_i)-2f+f(\cdot-ae_i)$。则

$$
P_a-I=\frac16\sum_i\delta_{i,a}^2,
\qquad
(P_a-I)^2=\frac1{36}\sum_{i,j}\delta_{i,a}^2\delta_{j,a}^2.
$$

由一维两次积分，$\delta_{i,a}^2f(x)=\int_{-a}^a(a-|r|)\partial_i^2f(x+re_i)\,dr$，故每项 $\delta_{i,a}^2\delta_{j,a}^2u$ 的绝对值不大于 $a^4\sup|\partial_i^2\partial_j^2u|$。代入 (G12) 得 (G13)，例如可取 $C_D=\max_{i,j}\sup|\partial_i^2\partial_j^2u|/16$，上确界在两步邻域内取。最后由 (G4)，$\eta_e^{(2)}$ 正是两个端点的 $u-\widehat u_a$ 平均；局部 Lipschitz 性给 (G15)。证毕。

### 命题 4：简单星形校准的二阶响应是均匀热项

沿真正的 SCT 流 (G2)，定义简单校准

$$
\eta_e^{(1)}(t)
=\log\frac{\ell_e(t)}a-\frac{s_a(t,x)+s_a(t,y)}2,
\qquad K_e^{(1)}(t)=k(\eta_e^{(1)}(t)).
$$

则精确地

$$
(\eta_e^{(1)})'(0)=0,
\qquad
(\eta_e^{(1)})''(0)=\frac{a^2|b|^2}{3},
\qquad
(K_e^{(1)})''(0)=k'(0)\frac{a^2|b|^2}{3}.
\tag{G16}
$$

该二阶耦合在每条边上相同。相反，修正方案 (G14) 满足

$$
\partial_t^j\eta_e^{(2)}(0)=0
\quad (j=1,2,3),
\qquad
\partial_t^j K_e^{(2)}(0)=0
\quad (j=1,2,3)
\tag{G17}
$$

（后一式要求 $k$ 有相应阶可微性）。

**证明。** 记 $B=b\cdot x$、$C=|b|^2|x|^2$。由 $u_t=-\log(1-2tB+t^2C)$，

$$
u'_0=2B,\qquad u''_0=4B^2-2C,
\qquad u'''_0=16B^3-12BC.
\tag{G18}
$$

$P_a-I$ 消去仿射函数。在二次多项式上，$P_a-I=(a^2/6)\Delta$，而 $\Delta u''_0=-4|b|^2$。所以

$$
s''_a(0,x)-u''_0(x)
=\frac12(P_a-I)u''_0(x)
=-\frac{a^2|b|^2}{3}.
$$

两个端点误差相同，得到 (G16)。每次 $P_a-I$ 将多项式次数至少降低二，因此 $(P_a-I)^2$ 消去次数不超过三的全部多项式；(G12)、(G18) 给 (G17)。证毕。

这个二阶热项说明一阶校准相同不能决定高阶响应，但它也是一个可以严格去掉的几何伪差。它不是无限体积临界曲率的计算，不是热算符已被动力学排除。若把路径误写为线性插值 $x+t v_b(x)$，二阶时该路径已不再共形，不能沿用 (G16)。

还可直接检查它不代表形变后指标的实际曲率。对真正的 SCT，三维中

$$
|\nabla u_t|^2=\frac{4t^2|b|^2}{q_t},\qquad
\Delta u_t=-\frac{2t^2|b|^2}{q_t},\qquad
2\Delta u_t+|\nabla u_t|^2=0.
$$

从坐标拉回得到的 $g_t^*\delta=e^{2u_t}\delta$ 本来就是平坦指标。简单星形却有 $s_a-u_t=(a^2/12)\Delta u_t+O(a^4)=-(a^2/24)|\nabla u_t|^2+O(a^4)$；它留下的是不完整的局部尺度采样误差。两步校准直接去掉该误差，不要求先识别一个曲率耦合或热算符匹配系数。

### 任意阶的局部版本

令 $A_a=(P_a-I)/2$，则 $s_a=(I+A_a)u$。对 $m\ge1$，

$$
\widehat u_a^{(m)}
=\sum_{j=0}^{m-1}(-A_a)^js_a
=u-(-A_a)^m u.
\tag{G19}
$$

在有界 $2m$ 阶导数条件下，误差为 $O(a^{2m})$，使用半径 $m$ 的最近邻几何。三维只需 $m=2$ 即有 $2m>3$。沿 SCT 流，$u_t$ 在 $t=0$ 的第 $j$ 阶导数为 $x$ 的 $j$ 次齐次多项式，故校准耦合前 $2m-1$ 阶导数精确为零。这个有限阶改进不解决不均匀网格与均匀网格之间的概率匹配。

## 5. 对真实临界 Gibbs law 的全变差控制

### 命题 5：固定宏观支持中的校准误差可无条件控制

设 $E_a(D)$ 是一个固定有界宏观区域中的最近邻边集，$|E_a(D)|\le C_Da^{-3}$。只在这些边上使用 (G14)，其他边保持 $\beta_c$。令

$$
\delta K_{a,e}=K_e^{(2)}-\beta_c,
\qquad
H_a(\sigma)=\sum_{e\in E_a(D)}\delta K_{a,e}B_e,
\qquad
\epsilon_a=\sum_{e\in E_a(D)}|\delta K_{a,e}|.
$$

则 $\epsilon_a\le Ca$，而有限自由盒和无限临界自由态上的实际扰动 law 均满足

$$
\frac{d\mu_a^{(2)}}{d\mu_c}
=\frac{e^{H_a}}{\mathbb E_{\mu_c}e^{H_a}},
\qquad
e^{-2\epsilon_a}\le\frac{d\mu_a^{(2)}}{d\mu_c}
\le e^{2\epsilon_a}.
\tag{G20}
$$

特别地，对全微观配置空间的 TV 约定 $\|\mu-\nu\|_{\rm TV}=\tfrac12\|d\mu-d\nu\|_1$，

$$
\boxed{\|\mu_a^{(2)}-\mu_c\|_{\rm TV}
\le\tfrac12(e^{2\epsilon_a}-1)=O(a).}
\tag{G21}
$$

对任意 $\mu_c$ 可积的 $O_a$，还同时有

$$
|\mathbb E_{\mu_a^{(2)}}O_a-\mathbb E_{\mu_c}O_a|
\le(e^{2\epsilon_a}-1)\,\mathbb E_{\mu_c}|O_a|.
\tag{G22}
$$

**证明。** (G15) 与边数给 $\epsilon_a=O(a)$，而 $|B_e|=1$ 给逐配置 $|H_a|\le\epsilon_a$。归一化指数密度因此满足 (G20)，积分即得 (G21)、(G22)。对无限态，在固定 $a$ 时 $H_a$ 只依赖有限多自旋；先对包含这些边的自由外盒使用有限公式，再取其指定自由极限，即得 (G20)。密度上下界与外盒无关。证毕。

这个比较不需要小参数 Gibbs 展开，也不需要正、负能量源的指数矩定理。$g_t$ 可在任何固定紧参数集合中变化，只需所有相关几何点与极点保持统一正距离，使 $u_t$ 的四阶导数一致有界。充分小 $a$ 时辅助耦合也自动仍为正。三点校准则给 $H_a=0$，TV 精确为零。$m$ 阶方案在维数 $d$ 的相同证明给 $O(a^{2m-d})$。

**范围。** (G21) 比较两个 law 在相同自旋标签空间中的差。没有把一个形变后位置的场与原来均匀位置的场当成相同观测量；那个差在下一节保留。也没有把固定 $D$ 上的估计无代价扩展到 $D\uparrow\mathbb R^3$ 或让极点接近 $D$。

## 6. 几何权重的误差与尚未取得的物理结论

固定候选 $\Delta\in(1/2,1)$ 与 $c>0$，仅用于定义题面要求的场归一化，未声称这两个常数已经被构造。对一个局部可容许的 Möbius 变换 $g$，令 $f\in C_c^\infty$ 的支集避开 $g(\infty)$，且 $g^{-1}(\operatorname{supp}f)$ 位于前述固定紧区域。定义

$$
(U_g f)(x)=\Omega_g(x)^{3-\Delta}f(gx),
\tag{G23}
$$

精确地，取固定紧区域 $D_0$，使上述拉回支集包含在其内部，且 $D_0$ 有一个固定无极点邻域；所有两步几何采样均在此邻域内。先在该邻域定义 (G23)，再把 $U_gf$ 在 $D_0$ 外延为零。因为非零支集紧含于 $D_0$，这个延拓光滑紧支，避免在 $g$ 的极点上书写 $0$ 乘未定义因子。后面的全格 $\Phi_a(U_gf)$ 使用此延拓。

以及在移动网格上的几何加权场

$$
\Psi_a^g(f)
=c a^{3-\Delta}\sum_{x\in a\mathbb Z^3\cap D_0}
e^{(3-\Delta)\widehat u_a(x)}\sigma_{x/a}f(gx).
\tag{G24}
$$

其中 $e^{3\widehat u_a}$ 是本文选择的局部几何密度，$e^{-\Delta\widehat u_a}$ 是本文选择的场权重；它们在零形变时均为一。此处没有宣称该密度精确等于形变单元的实际有限体积。

由 (G13) 和有界自旋，逐配置有

$$
|\Psi_a^g(f)-\Phi_a(U_g f)|\le C_f a^{4-\Delta}.
\tag{G25}
$$

三点校准把这条式子改善为精确等式。简单星形校准则给 $O(a^{2-\Delta})$。证明只需每项系数的 $O(a^4)$ 误差乘以 $O(a^{-3})$ 个非零格点，不使用临界正则性。

若相应有限组原场涂抹具有统一的绝对矩上界，则由 Hölder、(G22)、(G25)，对每个固定 $n$，

$$
\mathbb E_{\mu_a^{(2)}}\prod_{r=1}^n\Psi_a^g(f_r)
=\mathbb E_{\mu_c}\prod_{r=1}^n\Phi_a(U_gf_r)+O(a).
\tag{G26}
$$

矩上界是此处明确的额外前提；(G21) 的 bounded-observable 结论本身不需要它。奇数矩由零场自旋反演对称精确为零。

**(G26) 尚未等于特殊共形协变。** 需要比较的另一个量是 $\mathbb E_{\mu_c}\prod_r\Phi_a(f_r)$。两个量的测试函数分别是 $U_gf_r$ 与 $f_r$。若把“重新嵌入后自旋 law 不变”当作这两个量自动相等，就恰好丢掉了要证明的命题。

在一个已有适当矩极限的分支上，真正的模型估计可以写为

$$
\mathbb E_{\mu_a^{(2)}}\prod_r\Psi_a^g(f_r)
-\mathbb E_{\mu_c}\prod_r\Phi_a(f_r)\longrightarrow0.
\tag{M}
$$

由 (G26)，它等价于该分支在紧支涂抹上的有限 Möbius 矩不变性。本文没有对 (M) 给出新的趋零证明；其价值在于把它从全部热校准误差中分离出来，确认局部几何 Taylor 误差可以控制，而物理重采样比较仍未闭合。

## 7. 精确的一阶源测试与特殊共形 Ward 缺口

取固定紧支 $f_1,\dots,f_n$；在一个统一小的实 $t$ 邻域内，令 $g_t^{-1}(\bigcup_r\operatorname{supp}f_r)$ 都留在同一紧区域并远离极点。由 (G3)、(G23)，

$$
\left.\partial_tU_{g_t}f\right|_0
=\mathcal A_b f,
\qquad
\mathcal A_b f
=v_b\cdot\nabla f+2(3-\Delta)(b\cdot x)f.
\tag{G27}
$$

简单星形、修正星形和三点校准均有 $\dot K_e(0)=0$，而校准尺度的一阶导数精确等于 $\lambda_b$。所以 (G1) 在每个固定格距直接给出

$$
\boxed{
\left.\frac d{dt}\right|_0
\mathbb E_{\mu_{a,t}^{(2)}}\prod_r\Psi_a^{g_t}(f_r)
=\sum_{r=1}^n\mathbb E_{\mu_c}
\left[\Phi_a(\mathcal A_b f_r)
\prod_{s\ne r}\Phi_a(f_s)\right].}
\tag{G28}
$$

这是普通有限求和对移动源的求导，不是对自旋使用连续链式法则；$f_r$ 的支集可以相交。由于真正改变了测试函数在连续坐标中的取值，(G28) 不需要把格点置换群对参数微分，也没有中心差分的 $O(a^2)$ 余项。

明确的原模型待证估计是：对每个这样的固定 $n,b,\mathbf f$，

$$
\mathcal D_{a,b}(\mathbf f)
:=\sum_r\mathbb E_{\mu_c}
\left[\Phi_a\!\left(v_b\cdot\nabla f_r
+2(3-\Delta)(b\cdot x)f_r\right)
\prod_{s\ne r}\Phi_a(f_s)\right]\longrightarrow0.
\tag{W}
$$

目前本文只定义和精确识别 (W)，没有证明它。它与既有源输运/格点 Ward 残差在极限中的目标相同，不应把重新命名当作新动力学结果。[P2]

在足以传递这些紧支矩的既有极限上，(W) 给出的分布 Ward 关系，若对应离碰撞点核 $S_n$ 已光滑，则是

$$
\sum_r\left[v_b(x_r)\cdot\nabla_{x_r}
+2\Delta(b\cdot x_r)\right]S_n(\mathbf x)=0.
\tag{G29}
$$

符号可直接核对：$\mathcal A_b^*=-v_b\cdot\nabla-\Delta\lambda_b$，因为 $\operatorname{div}v_b=3\lambda_b$。从 (G29) 到允许域内有限 Möbius 协变还须合法积分生成元，并结合相似变换协变与跨极点配置域的处理。本文不把这些极限及全题其他部分设为已经证明。

## 8. 同密度格点置换不能近似一般 SCT

### 命题 6：固定盒上的置换近似强迫保体积

令 $D\subset\mathbb R^3$ 为有界盒，$V_a=D\cap a\mathbb Z^3$，$g:\overline D\to\overline D$ 为 $C^1$ 微分同胚，且在边界邻域为恒等。若存在 $V_a$ 的置换 $\pi_a$ 使

$$
\max_{x\in V_a}|\pi_a(x)-g(x)|\longrightarrow0,
\tag{G30}
$$

则 $g$ 保持 Lebesgue 测度，因而 $|\det Dg|=1$。

**证明。** 对任意连续 $\varphi$，置换恒等式与一致连续性给

$$
a^3\sum_{x\in V_a}\varphi(x)
=a^3\sum_{x\in V_a}\varphi(\pi_a(x))
=a^3\sum_{x\in V_a}\varphi(g(x))+o(1).
$$

两个 Riemann 和分别收敛到 $\int_D\varphi(y)\,dy$ 与 $\int_D\varphi(g(x))\,dx$。对全部 $\varphi$ 相等恰好表示推前测度不变。$C^1$ 换元公式给 Jacobian 结论。证毕。

更定量地，若某个 Lipschitz $\varphi$ 有 $c_\varphi=|\int_D\varphi\circ g-\int_D\varphi|>0$，则任何这样的置换均满足

$$
\liminf_{a\downarrow0}\max_{x\in V_a}|\pi_a(x)-g(x)|
\ge\frac{c_\varphi}{|D|\operatorname{Lip}(\varphi)}>0.
$$

把 $v_b$ 乘以在 $D$ 内紧支的 cutoff，再选一个紧含于 cutoff 等于一的区域的内域；令时间足够小，使该内域出发的轨道始终留在 cutoff 等于一的区域。所得流满足盒边界条件，并在该内域等于真正 SCT 流。当内域包含 $b\cdot x\ne0$ 的点时，$\det Dg_t=\Omega_t^3$ 在该内域非恒为一。因此 (G30) 不可能成立。

这里必须保留“同一个有界盒的置换”条件。只假定无限格上正向局部一致逼近不足以排除远处格点填补目标密度；不能未经控制就把上述证明搬到那个情形。也可用同时控制正、逆映射及不逃逸的假设得到相应局部版本。

这个障碍进一步解释了 (M)：一般 SCT 改变局部顶点密度。把网格真正换回均匀间距，需要增删/粗粒化自由度或其他概率模型比较；在同一有限自旋集合上作一个精确置换不会完成这个任务。源中的 Weyl 密度因子没有证明这一步。

## 9. 来源、核验与接续方向

本稿的几何与响应结论均在上文推导，不以连续 CFT 应力张量、共形幺正界、临界面正则性或 operator matching 为前提。[整数/有理核验脚本](../check/geometric_deformation.py) 已实际运行通过，完整输出见 [geometric_deformation.json](../check/geometric_deformation.json)。从仓库根运行：

```bash
uv run --no-project python research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.10/check/geometric_deformation.py
```

核验从有理 SCT 坐标直接计算弦长平方，并以独立形式幂级数读取 log-length 与校准，不把 (G4) 当作计算弦长的输入。实际覆盖 28 对有限弦长、8 次群复合、24 个三点尺度尺、24 条边至四阶的校准级数，以及 20 个次数不超过三的单项式的 160 次差分检验。随后在八自旋、十二边自由立方体上枚举全部 256 个配置，直接展开配分和，验证 (G16) 的非零能量响应与 (G17) 的前三阶消去。基准参数为 $\beta_0=(\log2)/2$，不是 $\beta_c$ 的估计。

例如在脚本使用的 $a=1/4$、$b=(1/3,-2/5,1/7)$ 下，简单校准的 $\eta_e''(0)=1607/264600$，有限盒 $\operatorname{Var}(\mathcal E)=4352/225$，二阶能量响应为 $874208/7441875$，正是两者乘积。修正校准的前三阶能量响应精确为零，第四阶为非零负数；这也检查了“提高误差阶数”没有被误写成“全部参数阶数均为零”。一般恒等式的依据仍是上文证明。该脚本不验证临界指数、无限体积极限或 (M)、(W)。

只读 peer 基线为 `b8490728fd7e6368fde0f9ba0a750b19ee18b92c`：

* [P1] [Ising 3.3.5 的 anisotropic-response.md](https://github.com/TheorySwampland/ising-model/blob/b8490728fd7e6368fde0f9ba0a750b19ee18b92c/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/anisotropic-response.md)，用于比较有限 Gibbs 求导、二阶耦合路径歧义及 NN 剪切秩限制；本稿独立给出了其实际 SCT 几何特化，不采用其未证临界曲面假设。
* [P2] [native lattice-ward-route.md](https://github.com/TheorySwampland/ising-model/blob/b8490728fd7e6368fde0f9ba0a750b19ee18b92c/research/critical-3d-ising-conformal-limit/work/lattice-ward-route.md)，及 [Ising 3.3.5 的 ward-bridge.md](https://github.com/TheorySwampland/ising-model/blob/b8490728fd7e6368fde0f9ba0a750b19ee18b92c/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/ward-bridge.md)。用于核对“精确接触/源恒等式不是残差趋零”的既有边界；没有把其原始应力概率紧性或连续 Ward 前提设为已知。
* [P3] [Ising 3.3.5 的 thermal-trace-response.md](https://github.com/TheorySwampland/ising-model/blob/b8490728fd7e6368fde0f9ba0a750b19ee18b92c/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/thermal-trace-response.md)，提供已研究的 $a^2$ 热/各向异性窗口背景。本稿 (G21) 使用 $a^4$ 的确定性绝对能量预算，不依赖该稿的能量指数矩、红外界或有符号键方差定理。

接续优先级：几何校准本身已经有有限精确方案，不值得反复验证一阶 CK 代数。新的投入应落到能证明 (W) 的原模型有符号源输运估计，或能把非均匀顶点密度下的移动场与均匀网格场比较的真实粗粒化定理。若转向应力路线，仍需接触校准与真正的迹/virial 控制；本文不能以几何校准替代它们。
