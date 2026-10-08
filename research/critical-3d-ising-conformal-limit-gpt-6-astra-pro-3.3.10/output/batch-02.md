# 第二批：实际键细分、局域 Ward 与反射半导数

日期：2026-10-09（Asia/Shanghai；UTC 2026-10-08）。研究负责人：Lacia。
研究时固定远端为 78f6b73a64659dce9db4ea8d816ecd09305727e4；发布另以当时最新远端为父提交。

**本批最强的实际模型结论**：在题面指定的三维临界自由态上，真正细分最近邻键、加入新 Ising 自旋，并校准耦合、插点位置和自旋幅度后，新旧场的差在每个有限 $L^p$ 中有

$$
\|\Psi_a^{\rm dec}(f)-\Psi_a(f)\|_p
\le C_{p,f}|b_a|a^{-3/2}.
\tag{B2.1}
$$

取题面的 $b_a=c a^{3-\Delta}$，误差为 $O(a^{3/2-\Delta})$。这个差估计本身不需要先有标度极限或目标归一化矩界；它保持原自由态作为精确边缘。它在一个固定负阶 Hermite Hilbert 范数中也趋零，故能传递已经存在的分布极限。传递多项式混合矩还需原场相应的统一矩，不能从差的小量推得原场自身有界。

第二项实际结论是反射奇局域插入在原自由态中的**两条外腿半导数界**。本批还给出两轨铁磁 Ising 的严格交换子障碍，以及在一般正转移模型中饱和半阶的例子。因此不能仅从反射奇性或真空消失，把一个插入写成有统一有界原像的完整应力导数。

完整题面仍未解决。本批没有构造原三维模型的对称应力，没有证明目标纯幂的全网格场极限，也没有证明完整特殊共形协变。下文的局域 Ward 恒等式定位了这些缺口，未把恒等式的存在等同于其期望趋零。

## 1. 实际图细分怎样获得临界小量

完整证明见 [series-decoration](../work/series-decoration.md)；[主定理独立复核](../work/review-series-decoration.md) 与 [参数响应独立复核](../msg/review-series-characteristic.md) 分开保存。

### 1.1 原模型中的有符号源预算

设 $L=\nabla^*\nabla$ 为未归一化最近邻格点 Laplacian，每条无向边只计一次。FILS 的经典 Gaussian domination 给偶周期盒中零总荷源的完整指数矩上界。用 ADS 的三维最近邻临界唯一性，把周期子极限识别为题面自由态；再用扩散到大盒的补偿荷去掉零总荷限制，得到对每个实有限支持源 $j$：

$$
\mathbb E_{\mu_{\beta_c}^{\rm f}}e^{t\sum_xj_x\sigma_x}
\le
\exp\!\left\{\frac{t^2}{2\beta_c}\mathfrak E(j)\right\},
\qquad
\mathfrak E(j)=
\int_{[-\pi,\pi]^3}
\frac{|\widehat j(k)|^2}
{2\sum_i(1-\cos k_i)}\,\frac{dk}{(2\pi)^3}.
\tag{B2.2}
$$

补偿荷的能量为 $O(R^{-1})$，其自旋平均由零磁化及 mixing 在 $L^2$ 中趋零；固定源的指数有确定性界，故可传递整个指数矩。这里不能只引用二阶红外界，或把指数矩不等式逐系数比较。原始来源及实际阅读范围见 [来源清单](../input/batch02-source.json) 和主稿 §8。

由 (B2.2) 得每个有限 $p$ 的有符号线性源界。特别地，

$$
\left\|\sum_x(\nabla^*B)_x\sigma_x\right\|_p
\le C_p\|B\|_2.
\tag{B2.3}
$$

一个非负局域平均核 $A$，若行和为一、列和至多 $\kappa$、格点作用范围至多 $M$，则立方体 Poincaré 与无限格点变分原理给

$$
\mathfrak E((A^T-I)f)
\le C(1+\kappa)M^2\|f\|_2^2.
\tag{B2.4}
$$

不要求 $A$ 平移不变或随位置缓慢变化。独立复核指出，任意非平移不变核不能不加检查地周期化；正文已改用完整无限格点变分证明，避开该缺口。

### 1.2 通用有界局域通道及真正 Ising 实现

给定原自旋后，令新变量条件独立、统一有界，且
$\mathbb E[\zeta_x\mid\sigma]=\sum_yA_{xy}\sigma_y$。
其实际采样点 $z_x$ 距 $ax$ 不超过 $aM$，并假设 $aM\le1$。条件噪声、局域平均差、实际位置差分别由条件 Hoeffding、(B2.4) 和完整有符号源界控制，得

$$
\left\|b_a\sum_x\zeta_xf(z_x)-\Psi_a(f)\right\|_p
\le C_{p,\kappa}|b_a|M a^{-3/2}p_8(f),
\tag{B2.5}
$$

其中 $p_8$ 是主稿明确给定的 Schwartz 半范数。这是实际临界自由态上的无条件差估计。

为实现 $M=1$ 的真正 Ising 图形变，把每条 $e_1$ 方向的原键 $x\!-\!(x+e_1)$ 删除，插入新顶点 $\tau_x$ 和两条键；另外两个方向保持原键。令

$$
t=\tanh\beta_c,\quad u_x=\tanh K_{1,x},\quad
v_x=\tanh K_{2,x},\quad u_xv_x=t.
$$

逐个求和新自旋后，原自旋的 Gibbs 权精确恢复。对任意 $\theta_x\in(0,1)$，取

$$
u_x^2=
t\,\frac{1-(1-t)\theta_x}{t+(1-t)\theta_x},
\qquad v_x=t/u_x,\qquad q_x=\frac{u_x+v_x}{1+t}.
$$

则耦合有限且严格正，$q_x$ 有统一正下界，并且

$$
\mathbb E[\tau_x/q_x\mid\sigma]
=(1-\theta_x)\sigma_x+\theta_x\sigma_{x+e_1}.
\tag{B2.6}
$$

把这个校准后的新自旋放在 $a(x+\theta_xe_1)$，即得 (B2.1)。约定是每个原格胞取一个校准新自旋，不能把新旧所有顶点不加权相加后仍声称同一个幅度。

标准串联求和恒等式并非本 unit 的历史首创；Defect unit 已在另一用途下使用它。本批独立重导所用两边情形，新增的可接续内容是和原临界有符号源预算结合后的实际位置、所有有限 $L^p$、分布耦合及参数响应误差。未采用 Defect unit 的有符号能量乘积结论或更长证明链。

### 1.3 参数响应也有直接上界

沿保持 $u_xv_x=t$ 的可微路径，在一个共同参数开区间内假设
$\varepsilon\le\theta_x(s)\le1-\varepsilon$、
$|\dot\theta_x(s)|\le B$，对 $x,a,s$ 一致。通过固定原自由态上的条件乘积核微分，保留显式的 $q_x^{-1}$ 归一化导数，可得旧自旋探针配对的响应界。

更强地，对任意依赖旧自旋、可以依赖 $a$、但独立于 $s$ 的可测 $H$，若 $|H|\le1$，则

$$
\left|\partial_s\mathbb E\!\left[
H e^{i\Psi_a^{\rm dec}(f)}\right]\right|
\le C_f\left(|b_a|a^{-3/2}+b_a^2a^{-3}\right).
\tag{B2.7}
$$

这包括新旧场的每个固定有限联合特征泛函，不需旧场矩界。证明直接微分条件特征函数乘积，从未除以可能为零的单点特征函数，也没有微分未指定耦合下的随机自旋路径。

### 1.4 这项结果的定量边界

通用平均定理允许

$$
M_a=o(a^{\Delta-3/2}),
\quad\text{等价于}\quad
aM_a=o(a^{\Delta-1/2}).
\tag{B2.8}
$$

有限非平凡共形映射一般移动点一个固定物理距离，对应 $M_a\asymp a^{-1}$；现有预算变成 $O(a^{1/2-\Delta})$，在题面区间不消失。这只说明上界不能覆盖该情形，不是实际响应的下界。

也不能直接把单步细分重复 $O(a^{-1})$ 次：每一步重新选出的核心图，其边缘律尚未证明仍是同一个均匀立方最近邻临界模型。因此没有可无限次复用的 Gaussian-domination 预算。本批已经取得一个真实微观形变比较，尚缺宏观形变或应力抵消机制。

## 2. 从真实局域置换得到什么源运动

完整证明、方向约定及归一化见 [exchange-stress](../work/exchange-stress.md)；[独立复核](../work/review-exchange-stress.md)。

本节的混合插入极限和误差预算保留第一批的统一 Schwartz 矩半范数前提；有限置换及密度比恒等式不需要这个前提。

相邻两点交换的精确 Radon–Nikodym 得分满足
$\langle(R_e-1)F\rangle=\langle F\circ\tau_e-F\rangle$。
其作用支持为十二点。平滑加权求和后，两个端点的领先一阶运动相消：
在 $a^{-1}$ 归一化下作用趋零；在自然的 $a^{-2}$ 归一化下产生
$\sum_i\partial_i(c_i\partial_i f)$，即扩散型二阶源算符。
这条交换不能直接承担平移 Ward 的一阶输运。

有向四点 plaquette 置换则不同。正反环流的得分差 $S_{ij}$ 支持二十点；取

$$
\mathcal A_{ij,a}(h)=\frac1{2a^2}
\sum_xh(\text{plaquette center})S_{ij}(x),
\qquad
v_h=(\partial_jh)e_i-(\partial_ih)e_j.
$$

在第一批的统一 Schwartz 矩半范数前提下，对所有固定、允许重叠的探针，

$$
\langle\mathcal A_{ij,a}(h)F_a\rangle
=\sum_r\left\langle
\Psi_a(v_h\cdot\nabla f_r)
\prod_{s\ne r}\Psi_a(f_s)\right\rangle
+O(a^2+b_a^2a^{-3}).
\tag{B2.9}
$$

这里 $\operatorname{div}v_h=0$。因而有向环流确实给一个可用于检验剪切响应的局域一阶源接口；所有有限置换仍保存常数自旋源，不能独自生成 SCT 所需的 $(3-\Delta)\omega f$ 乘法项。

另一项严格限制是：这些局域置换的原始能量跳跃通常为 $O(1)$。不能因宏观测试权缓慢变化就把 $e^{\delta H}-1$ 换成 $\delta H$；其余项需要真实混合插入控制。它正是下一步连接环流得分与双线性应力候选的实际估计之一。

## 3. Weyl 源接触与同一个应力的迹

完整证明见 [weyl-contact](../work/weyl-contact.md)；[独立复核](../work/review-weyl-contact.md)。本节的基本 $W_x$ 已出现在 native unit 的一般 signed-flip 构造中，本批不重复主张其首创。

以下高阶混合插入与碰撞误差使用原场相应的统一矩；精确有限 flip 恒等式、真实叶通道和 $W$ 的原始方差结论不依赖目标归一化矩假设。

令 $h_x=\beta_c\sum_{y\sim x}\sigma_y$，则

$$
W_x=\frac{1-e^{-2\sigma_xh_x}}2,\qquad
\langle W_xF\rangle
=\left\langle\frac{F-F\circ\mathrm{flip}_x}{2}\right\rangle.
\tag{B2.10}
$$

这是每个点上的精确场数目接触。对不同点单项式它给相应计数；重合点会出现由 $\sigma_x^2=1$ 强制的接触修正。全部固定重叠探针的修正为 $O(b_a^2a^{-3})$，题面归一化下趋零。

本批还证明：非零紧支 $\omega$ 下，原始
$\mathcal W_a(\omega)=\sum_x\omega(ax)W_x$
的方差为 $\Theta(a^{-3})$。这排除了它自身的统一普通 $L^2$ 界，不能单凭方差发散声称概率意义不紧。精确接触插入的正确作用方式仍是与自旋源配对。

真正的悬挂叶自旋给一个局域源衰减实现：$0\le p_x\le1$ 时，条件均值为 $p_x\sigma_x$ 的独立新自旋保留旧边缘律；其中 $p_x=1$ 是无限叶耦合的确定性端点。沿 $p_x(t)=e^{-t\omega_x}$、$\omega_x\ge0$ 的衰减路径，概率得分为 $-\sum_x\omega_xW_x$，生成泛函还有明确的重合接触。SCT 的有符号 $\omega$ 不能解释成负翻转率；主稿另列有符号代数切向量及有限多自旋指数倾斜。这样的源幅度响应没有自动成为度量应力。$W_x$ 的 Walsh 展开含非零六邻点项
$-\frac12\sinh(2\beta_c)^6\prod_{y\sim x}\sigma_y$，
所以任何仅由最近邻双自旋耦合变化和常数组成的有限精确切向量，都不可能与它逐配置相等；周期求和再加有限散度也不能消除此项。这不排除连续极限中的算符混合抵消。

令 $\omega_v=\operatorname{div}v/3$，保留维数四的平移得分
$\mathcal P_a(v)=a^{-1}\sum v_jP_j$。有

$$
\mathcal C_a(v)=\mathcal P_a(v)+\Delta\mathcal W_a(\omega_v),
$$

其混合插入给标量主场的源作用
$-\sum_r\Psi_a(v\cdot\nabla f_r+(3-\Delta)\omega_vf_r)$
及上述接触余项。对于在紧支探针邻域等于所考察 SCT 或其他共形 Killing 场的紧支延拓，**尚须控制连接区域并证明相应总源作用趋零**。一般紧支向量场的响应无需为零；这里没有主张任意局域微分同胚都是平直空间相关函数的对称性。

为直接定位同一个候选对称应力 $Q^a$ 的义务，本批采用中心差分：

$$
\begin{aligned}
(\delta^{\rm sym}Q)_j(x)&=
\tfrac12\sum_i[Q_{ij}(x+e_i)-Q_{ij}(x-e_i)],\\
\mathcal R_a^{\rm div}(v)&=
a^{-1}\sum_{x,j}v_j(ax)[P_j(x)+(\delta^{\rm sym}Q^a)_j(x)],\\
\mathcal R_a^{\rm tr}(\omega)&=
\sum_x\omega(ax)[\operatorname{tr}Q^a(x)+\Delta W_x].
\end{aligned}
$$

则有逐配置恒等式

$$
\mathcal C_a(v)=
\sum_xQ_{ij}^a(x)
[D^{\rm sym}_{i,a}v_j(ax)-\omega_v(ax)\delta_{ij}]
+\mathcal R_a^{\rm div}(v)
+\mathcal R_a^{\rm tr}(\omega_v).
\tag{B2.11}
$$

对真正二次 SCT 向量场，中心差分恰等于导数，第一项在完整差分邻域内由对称性和共形 Killing 方程逐点为零。紧支延拓会留下连接区域的应力插入。因此不能只调迹项：必须对**同一个** $Q^a$ 控制散度余项、迹余项及连接区域的有符号应力。

这一约定与第一批的前向键散度不同。若实际候选定义在前向边上，必须保留相应位移的测试和接触分析，不能未经估计互换差分。

## 4. 反射奇性：已支付半阶，完整导数另有谱义务

见 [reflection-stress-gap](../work/reflection-stress-gap.md) 与 [独立复核](../work/review-reflection-stress-gap.md)。

在原自由态的 OS Hilbert 空间中，$T$ 是沿一个坐标方向平移一步的正压缩。对支于厚度 $\ell$ slab、关于其中平面反射变号的有界实局域量 $F$，把其插入记作 $W_F$。有限横截面上的严格正转移矩阵、Perron 归一化和可逆端点核给

$$
\begin{aligned}
|(f,W_Fg)|\le\frac{\|F\|_\infty}{\sqrt2}
\big[
\|(I-T^\ell)^{1/2}f\|\,\|g\|
+\|f\|\,\|(I-T^\ell)^{1/2}g\|
\big].
\end{aligned}
\tag{B2.12}
$$

通过自由 GKS 单调穷竭返回题面无限态，不假设未经构造的无限平面 Markov 密度。真空一侧还得到实际二阶矩常数：

$$
W_F\Omega=(I-T^\ell)^{1/2}q,\qquad
\|q\|^2\le\tfrac12\langle F^2\rangle.
\tag{B2.13}
$$

固定正物理间隙对应 $m,n\asymp a^{-1}$，谱上
$\sup_{0\le\lambda\le1}(1-\lambda)^{1/2}\lambda^m=O(m^{-1/2})$，
所以单次局域插入获得 $O(a^{1/2})$ 的外腿改善。它不能支付三维应力的体积求和、实际混合态范数或缺失的另半阶。

本批的两个严格例子分别定位不同限制：

| 例子 | 已证内容 | 不允许外推的结论 |
|---|---|---|
| 两轨铁磁 Ising，反射奇且全局自旋偶的插入 | 在退化本征块内插入非零，故不存在 $W=[T,Q]$；所有耦合严格正且近退化时，任何这样的 $Q$ 范数至少按 $1/\sinh J$ 发散。另有 $W\Omega=0$ 而真实自旋包夹矩非零 | 不是三维临界题面的反例，也不否定经过特殊调谐的应力候选 |
| 有正转移矩阵的有限循环模型 | (B2.13) 半阶界等号饱和；任意更高阶原像的统一范数都可发散 | 只说明一般 RP/正转移工具的极限，不声称该循环模型为 Ising |

完整导数要求额外的逆平方谱矩，或一般插入中控制本征值差倒数的二变量谱预算；RP 自动支付的只是逆一次谱矩。只核对真空向量远远不够，因为 Ward 问题涉及所有外自旋状态。

## 5. 对下一步投入的判断

第一批留下的一个正 bump 目标归一化二阶矩界仍有独立价值：它一旦成立，就同时支付所有固定 Schwartz 矩与七点星 virial 消去所需 bubble 小量。本批没有证明这个目标纯幂预算；Gaussian domination 的端点界也没有把它提高成 $\Delta>1/2$ 的自旋场紧性。

按当前证据，优先做两个实际连接中的一个：

1. **环流到剪切应力。** 给出实际局域或受控粗粒化的 $Q^a$，并在正确归一化下，证明有向 plaquette 得分与该应力剪切响应之差的混合插入趋零；保留非线性的 Gibbs 密度比余项。这比重复导出 (B2.9) 有新的动力学内容。
2. **同一应力的迹与散度。** 用 (B2.11) 固定全部接触与差分约定，对同一候选同时控制两种余项，随后只估计 SCT 连接区域的三个有符号第一球谐模式。不能借七点星的维数二消失删掉维数四平移接触，也不能借半导数单独声称完整应力原像。

若尝试宏观实际重采样，应首先提供对变化核心律可迭代的估计；现有单步细分不够。增长支持的平均核结果可作为辅助预算，但不是宏观共形比较本身。

使用紧支 SCT 延拓时，应令探针的紧支持 $K$ 严格包含于真正 SCT 区域 $U$，并在离散邻点和应力实际支持半径 $r_a$ 上保留
$a+r_a<\operatorname{dist}(K,U^c)$。
一般 Schwartz 探针还要证明截断尾的统一控制。极限顺序继续固定为：题面自由无限体积、固定物理截断下网格趋零、需要时再移去截断。

## 6. 团队、核验和记录范围

四份主稿由 root、exchange_stress、reflection_stress、weyl_contact 分支完成。主稿均经 root 通读。交叉复核为：reflection_stress 审查细分主定理；weyl_contact 独审细分特征泛函响应及交换/反射主稿；exchange_stress 审查 Weyl 主稿。reflection_stress 参与了特征响应的推导，故明确不把该部分自检称为独立复核。

复核实际修正了任意平均核的周期化论证、参数区间的一致量词、旧自旋非局域探针的条件核微分、SCT 支撑间隙，以及 plaquette 重叠探针误差。这些修订与未成功路径保留在审查记录中。

另做一次 [综合范围审查](../msg/review-batch02-scope.md)，就近补足交换/碰撞的矩前提，限定共形 Killing 延拓的总作用目标，并区分真实叶衰减的符号范围。该审查只核对新综合文字，没有重导或重跑已复核主稿。

四个有限检查脚本及 JSON 结果均已通过：

| 核验 | 覆盖范围 |
|---|---|
| [键细分](../check/series_decoration.json) | 精确有理数端点求和、条件回归、位置参数反解、耦合得分、校准导数及自由方格边缘；总计 252 个相应检查 |
| [交换与环流](../check/exchange_stress.json) | 4,096 个交换 Ward、4,096 个条件得分、10,000 个 plaquette Ward、20,000 个密度比方向及 144 个多项式 stencil 检查 |
| [Weyl 接触](../check/weyl_contact.json) | 七自旋自由星上的精确 flip、重合接触、真实噪声、叶自旋、Walsh 系数及局域方差系数检查 |
| [反射与谱](../check/reflection_stress_gap.json) | 13 组精确两轨参数检查及 6 个有限循环三角公式核验；共同标量重缩放的有限矩阵与正文 Perron 归一化有明确区分 |

这些程序不检验临界指数、无限体积或尺度极限；相关断言由正文解析证明及列明的原始定理承担。本批没有因为整理文档而重跑已通过的算术。来源固定、已读范围、未采纳结论和团队归属见 [batch02-source](../input/batch02-source.json)。第一批证明、消息及发布记录完整保留。
